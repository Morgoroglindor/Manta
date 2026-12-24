"""The audit trail: who did what, and the sign-off that says the project was reviewed."""
import os

import pytest
from PyQt6 import QtWidgets

import history as hist
import project as pj
import shared_tools


@pytest.fixture(scope='module')
def app():
    return QtWidgets.QApplication.instance() or QtWidgets.QApplication([])


@pytest.fixture
def project(tmp_path):
    p = pj.Project(str(tmp_path / 'p.khm'))
    p.data['name'] = 'Caffeine batch 3'
    p.save()
    return p


def test_every_line_says_who_made_it(project):
    hist.note(project, 'Opened the run', 'Diakris')
    row = hist.entries(project)[0]
    assert row['who'] == hist.whoami()
    assert row['who'], 'the account that is logged in should be on the line'


def test_a_project_starts_unsigned(project):
    assert hist.state(project) == ('unsigned', None)
    assert hist.signatures(project) == []


def test_signing_records_who_in_what_role_and_why(project):
    hist.sign(project, role='Reviewer', why='Checked the integration', program='Xpectra')
    how, last = hist.state(project)
    assert how == 'signed'
    assert last['who'] == hist.whoami() and last['role'] == 'Reviewer'
    assert last['detail'] == 'Checked the integration' and last['program'] == 'Xpectra'
    assert last['kind'] == 'signature'


def test_a_change_after_signing_shows_up(project):
    hist.sign(project, 'Analyst', '', 'Diakris')
    assert hist.state(project)[0] == 'signed'
    project.data['notes'] = 'something written afterwards'
    project.save()
    assert hist.state(project)[0] == 'changed since it was signed'


def test_writing_more_history_does_not_break_a_signature(project):
    """Signing writes a line itself, so a signature that covered the history could never hold."""
    hist.sign(project, 'Analyst', '', 'Diakris')
    hist.note(project, 'Looked at it again', 'Xpectra')
    hist.snapshot(project, 'A point to come back to', 'Xpectra')
    assert hist.state(project)[0] == 'signed', 'more history should not look like a change to the project'


def test_signing_again_after_a_change_makes_it_good_again(project):
    hist.sign(project, 'Analyst', '', 'Diakris')
    project.data['notes'] = 'changed'; project.save()
    assert hist.state(project)[0] == 'changed since it was signed'
    hist.sign(project, 'Analyst', 'Checked once more', 'Diakris')
    assert hist.state(project)[0] == 'signed'
    assert len(hist.signatures(project)) == 2, 'both sign-offs stay in the trail'


def test_the_digest_leaves_the_history_out_but_covers_the_rest(project):
    before = hist.digest(project)
    hist.note(project, 'A line', 'Diakris')
    assert hist.digest(project) == before, 'the history is not part of what is signed'
    project.data['results'] = [dict(program='Diakris', kind='Purity', line='99 %')]
    assert hist.digest(project) != before, 'a result is'


def test_the_trail_as_text_names_who_signed(project):
    hist.note(project, 'Opened the run', 'Diakris')
    hist.sign(project, 'Supervisor', 'Released', 'Diakris')
    text = hist.text(project)
    assert hist.whoami() in text and 'Supervisor' in text and 'Released' in text
    assert 'signed' in text.lower()


def test_an_account_that_cannot_be_read_is_not_an_error(project, monkeypatch):
    import getpass
    monkeypatch.setattr(getpass, 'getuser', lambda: (_ for _ in ()).throw(OSError('no account here')))
    assert hist.whoami() == ''
    hist.note(project, 'Ran somewhere with no account', 'Diakris')
    assert hist.entries(project)[0]['who'] == ''


def test_the_window_shows_who_and_whether_it_is_signed(project, app):
    hist.note(project, 'Opened the run', 'Diakris')
    d = shared_tools.HistoryDialog(None, project, me='Xpectra')
    assert [d.t.horizontalHeaderItem(i).text() for i in range(d.t.columnCount())][:3] == ['When', 'Who', 'Program']
    assert 'nobody has signed' in d.signed.text().lower()

    hist.sign(project, 'Reviewer', '', 'Xpectra'); d.draw()
    assert d.signed.text().lower().startswith('signed')
    assert 'sign-off' in [d.t.item(0, c).text() for c in range(d.t.columnCount()) if d.t.item(0, c)]

    project.data['notes'] = 'changed'; project.save(); d.draw()
    assert 'changed since' in d.signed.text().lower()
    d.deleteLater(); app.processEvents()


def test_the_sign_off_window_says_what_it_is_not(project, app, monkeypatch):
    """Somebody will be asked whether this is a legal signature; the window has to answer honestly."""
    seen = {}

    def fake_exec(self):
        labels = [w.text() for w in self.findChildren(QtWidgets.QLabel)]
        seen['text'] = ' '.join(labels)
        return QtWidgets.QDialog.DialogCode.Rejected

    monkeypatch.setattr(QtWidgets.QDialog, 'exec', fake_exec)
    d = shared_tools.HistoryDialog(None, project, me='Xpectra')
    d.sign_off()
    words = seen.get('text', '').lower()
    assert 'does not lock' in words and 'no password' in words
    assert 'rather than a legal signature' in words
    assert hist.state(project) == ('unsigned', None), 'cancelling must not sign anything'
    d.deleteLater(); app.processEvents()
