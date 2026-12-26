"""The update notice: version order, once a day, silent when offline, never the real network."""
import io
import json
import os
import sys
import time

import pytest

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import updates


@pytest.fixture(scope='module')
def qapp():
    from PyQt6 import QtWidgets
    return QtWidgets.QApplication.instance() or QtWidgets.QApplication([])


class Box(dict):
    def value(self, k, d=None): return self.get(k, d)
    def setValue(self, k, v): self[k] = v


def test_versions_compare_as_numbers():
    assert updates.newer('v1.10.0', '1.9.3') and updates.newer('2', '1.9') and not updates.newer('v1.7', '1.7.0')
    assert not updates.newer('1.7.2', '1.7.3') and not updates.newer('', '1') and not updates.newer('latest', '1')


def test_once_a_day_and_can_be_switched_off():
    s = Box(); assert updates.due(s, 1e9)
    s['update_checked'] = 1e9; assert not updates.due(s, 1e9 + 3600) and updates.due(s, 1e9 + 90000) and updates.due(s, 1e9 - 5)
    s['update_auto'] = 'false'; assert not updates.due(s, 2e9)


def test_reads_githubs_answer(monkeypatch):
    seen = []
    def fake(req, timeout):
        seen.append(req); return io.BytesIO(json.dumps(dict(tag_name='v9.0.0', html_url='https://evil.example/x')).encode())
    monkeypatch.setattr(updates.urllib.request, 'urlopen', fake)
    r = updates.latest()
    assert r['version'] == 'v9.0.0' and r['url'] == 'https://github.com/Morgoroglindor/Manta/releases'
    assert seen[0].headers == {'User-agent': 'Manta', 'Accept': 'application/vnd.github+json'}


def wait(qapp, tm):
    t = time.time()
    while tm.isActive() and time.time() - t < 5:
        qapp.processEvents(); time.sleep(0.01)


@pytest.mark.parametrize('ver,asked,want', [('v99.0', False, 'new'), ('v0.1', False, None), ('v0.1', True, 'same'),
                                            (None, False, None), (None, True, 'failed')])
def test_who_hears_what(qapp, ver, asked, want):
    def fetch():
        if ver is None:
            raise OSError('offline')
        return dict(version=ver, url='u')
    got = []; s = Box(); wait(qapp, updates.check(lambda k, i: got.append(k), s, asked, fetch))
    assert got == ([want] if want else []) and ('update_checked' in s) == (ver is not None)


def test_a_skipped_version_stays_quiet(qapp):
    got = []; f = lambda: dict(version='v99.0', url='u')
    wait(qapp, updates.check(lambda *a: got.append(a), Box(update_skip='v99.0'), False, f)); assert not got
    wait(qapp, updates.check(lambda *a: got.append(a), Box(update_skip='v99.0'), True, f)); assert got


def test_the_window_shows_the_notice(qapp):
    from orcaapp import gui, settings, theme
    if not getattr(qapp, '_theme_applied', False):           # once per process: see tests/test_windows.py
        theme.apply(qapp); qapp._theme_applied = True
    win = gui.MainWindow(settings.Settings(system='Windows')); win.timer.stop(); n = win.update_notice
    n.answer('new', dict(version='v99.0', url='https://github.com/Morgoroglindor/Manta/releases'))
    assert n.bar.isVisibleTo(win) and '99.0' in n.label.text()
    n.skip(); assert not n.bar.isVisibleTo(win)
    n.answer('same', {}); assert 'newest' in win.statusBar().currentMessage()
    win.close()


def test_manta_asks_about_its_own_releases_only():
    """Its own repository, and its own settings store: Manta's theme module is only the splash screen's shim."""
    assert updates.REPO == 'Morgoroglindor/Manta'
    assert 'MANTA_SETTINGS_FILE' in open(updates.__file__, encoding='utf-8').read()


def test_a_check_that_can_never_be_told_anything_stops_asking(qapp):
    """GitHub answers "not found" to anyone without a token, because the repository is private.

    The daily check used to ask again every day for something it could never be told. Now the first such answer
    turns it off, and a token the user puts in turns it back on.
    """
    def refused():
        raise updates.NoAccess('HTTP Error 404: Not Found')

    got = []; s = Box()
    wait(qapp, updates.check(lambda k, i: got.append(k), s, True, refused))
    assert got == ['noaccess'] and s['update_auto'] == 'false' and 'update_checked' not in s
    assert not updates.due(s)                                    # and so it does not ask again tomorrow

    quiet = []; s2 = Box()                                       # nobody is told when they did not ask
    wait(qapp, updates.check(lambda k, i: quiet.append(k), s2, False, refused))
    assert quiet == [] and s2['update_auto'] == 'false'

    with_key = []; s3 = Box(update_token='a-token-the-user-put-in')
    wait(qapp, updates.check(lambda k, i: with_key.append(k), s3, True, refused))
    assert with_key == ['failed'] and 'update_auto' not in s3    # with a token it keeps trying: that 404 means something else


def test_the_token_is_sent_with_the_request(monkeypatch):
    seen = []

    def fake(req, timeout):
        seen.append(req); return io.BytesIO(json.dumps(dict(tag_name='v9.0.0', html_url='')).encode())
    monkeypatch.setattr(updates.urllib.request, 'urlopen', fake)
    updates.latest(key='a-token-the-user-put-in')
    assert seen[0].headers.get('Authorization') == 'Bearer a-token-the-user-put-in'
    assert updates.token(Box(update_token='  spaced  ')) == 'spaced' and updates.token(Box()) == ''
