"""The guided tour: the example files Manta writes itself, and every step driven on a real window. No ORCA runs."""
import os
import sys

import pytest

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PyQt6 import QtWidgets                                                     # noqa: E402

from orcaapp import gui, parse, runner, settings, theme                         # noqa: E402


@pytest.fixture(scope='module')
def qapp():
    a = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
    if not getattr(a, '_theme_applied', False):
        theme.apply(a)
        a._theme_applied = True
    return a


def test_the_example_files_are_a_real_job_manta_can_read(tmp_path):
    import tour_steps
    files = tour_steps.make(str(tmp_path))
    assert os.path.isfile(files['xyz'])
    assert runner.jobs(files['jobs_dir']) == [files['job']]          # a job folder Manta lists, not a loose folder
    meta = runner.read_meta(files['job'])
    assert meta['molecule'] == 'azulene' and meta['formula'] == 'C10H8'
    outs = [f for f in os.listdir(files['job']) if f.endswith('.out')]
    assert outs and len(outs) == len(meta['steps'])                  # one output per step
    text = open(os.path.join(files['job'], outs[-1]), encoding='utf-8').read()
    assert parse.terminated(text)
    both = ''.join(open(os.path.join(files['job'], o), encoding='utf-8').read() for o in sorted(outs))
    assert parse.final_energy(both) == pytest.approx(-385.812345678901)
    states = parse.excitations(both)
    assert [round(nm) for _, _, nm, _ in states][:2] == [580, 340]    # azulene's two measured bands, roughly
    assert 'not a real run' in both                                   # it says what it is, on every page
    assert tour_steps.make(str(tmp_path))['job'] == files['job']      # written once, not again


def test_every_step_of_the_tour_runs(qapp, tmp_path, monkeypatch):
    import tour
    import tour_steps
    monkeypatch.setattr(settings.Settings, 'save', lambda self, path='': None)
    mine = str(tmp_path / 'my-jobs')
    os.makedirs(mine)
    win = gui.MainWindow(settings.Settings(system='Windows', jobs_dir=mine, ram_mb=16000))
    win.timer.stop()
    try:
        d = tour.Tour(win, 'Manta', str(tmp_path / 'examples'))
        assert len(d.steps) >= 6
        for i in range(len(d.steps)):
            d.i = i
            d.show_step()
            if d.steps[i][3] is not None:
                d.act()
                assert d.said.text() == '', f'step {i} said: {d.said.text()}'    # no step ends in an error
        assert [m.name for m in win.mols] == ['azulene']
        assert '# my own line' in win.editors[0].toPlainText()
        assert win.s.jobs_dir == mine                                # the last step put the real folder back
        d.close()
        d.deleteLater()
    finally:
        win.close()
        win.deleteLater()
        QtWidgets.QApplication.processEvents()               # let Qt really drop them: a window kept alive with a
                                                             # dead canvas crashes a later test that runs events


def test_the_manual_tab_asks_for_the_manual_when_there_is_none(qapp, tmp_path, monkeypatch):
    """The installer carries no manual, so the tab must say where to put one and take the answer."""
    from orcaapp import manual as manual_mod
    monkeypatch.setattr(settings.Settings, 'save', lambda self, path='': None)
    monkeypatch.setattr(manual_mod, 'find', lambda setting='': '')            # as on a machine with no copy
    monkeypatch.setattr(manual_mod, 'DEFAULT_DIR', str(tmp_path / 'nothing'))
    win = gui.MainWindow(settings.Settings(system='Windows', jobs_dir=str(tmp_path), ram_mb=16000))
    win.timer.stop()
    try:
        assert not win.manual.available()
        assert not win.man_pick.isHidden()                                     # the button is offered
        assert 'does not come with' in win.man_info.text()
        assert win.man_results.count() == 0

        mine = tmp_path / 'my copy' / 'sections'                               # the user points at their own copy
        mine.mkdir(parents=True)
        (mine / '01_First.md').write_text('# First\n\nTDDFT needs nroots.\n', encoding='utf-8')
        monkeypatch.setattr(manual_mod, 'find', lambda setting='': str(mine) if setting else '')
        monkeypatch.setattr(QtWidgets.QFileDialog, 'getExistingDirectory',
                            staticmethod(lambda *a, **k: str(mine.parent)))
        win.choose_manual()
        assert win.manual.available() and win.man_results.count() == 1
        assert win.s.manual_dir == str(mine.parent)                            # remembered for the next start
        assert win.man_pick.isHidden()                                         # and taken away once it is found
        assert 'sections' in win.man_info.text()
    finally:
        win.close()
        win.deleteLater()
        QtWidgets.QApplication.processEvents()
