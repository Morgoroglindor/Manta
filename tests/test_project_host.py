"""Manta as a project host: the structure it is looking at, the job folders it opens, and the calculation rows it
adds to a project. Nothing real is run; the example job of the guided tour stands in for a finished one."""
import os
import sys

import pytest

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from PyQt6 import QtWidgets                                                     # noqa: E402

import project as pj                                                           # noqa: E402
import project_host                                                            # noqa: E402
from orcaapp import gui, settings, structure, theme                            # noqa: E402


@pytest.fixture
def win(tmp_path, monkeypatch):
    a = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
    if not getattr(a, '_theme_applied', False):
        theme.apply(a)
        a._theme_applied = True
    monkeypatch.setattr(settings.Settings, 'save', lambda self, path='': None)
    w = gui.MainWindow(settings.Settings(system='Windows', jobs_dir=str(tmp_path / 'jobs'), ram_mb=16000))
    w.timer.stop()
    yield w
    _done(w)


def _done(w):
    """Closing is not enough: Qt keeps the window, and its dead matplotlib canvases crash a later test that runs
    processEvents (tests/test_windows.py does)."""
    w.close()
    w.deleteLater()
    QtWidgets.QApplication.processEvents()


def test_the_shared_project_files_are_the_same_as_the_other_programs(monkeypatch):
    """project.py, project_dialog.py and the rest are one file copied into every program."""
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    other = os.path.join(os.path.dirname(here), 'Spinora')
    if not os.path.isdir(other):
        pytest.skip('the other programs are not beside this one')
    for name in ('project.py', 'project_dialog.py', 'library_dialog.py', 'project_docx.py'):
        mine = open(os.path.join(here, name), encoding='utf-8', newline='').read()
        theirs = open(os.path.join(other, name), encoding='utf-8', newline='').read()
        assert mine == theirs, f'{name} drifted from the shared copy'


def test_a_job_folder_belongs_to_manta():
    assert pj.PROGRAMS['Manta'] == 'manta_app.py'


def test_manta_gives_a_project_its_calculations(win, tmp_path):
    import tour_steps
    files = tour_steps.make(str(tmp_path / 'examples'))         # a finished example job, outputs and all
    win.s.jobs_dir = files['jobs_dir']
    win.refresh_jobs()
    host = project_host.Host(win)
    assert host.name == 'Manta'

    rows = host.collect(None)
    assert len(rows) == 1
    row = rows[0]
    assert row['kind'] == 'Calculation' and row['source'] == 'azulene-example'
    assert 'C10H8' in row['line'] and '-385.812346 Eh' in row['line']
    assert 'λmax 340 nm' in row['line']                          # the strongest band of the two it can see
    assert row['png'].startswith('data:image/png;base64,') or len(row['png']) > 500

    assert win.select_job(files['job']) is True                  # a project can bring one to the front
    assert host.current_paths() == [files['job']]
    assert pj.program_for(files['job']) == 'Manta'

    win.set_molecules(structure.load(files['xyz']))
    s = host.structure()
    assert s and s['formula'] == 'C10H8'
    assert host.queries() == [('azulene', 'formula', 'C10H8')]


def test_nothing_finished_means_nothing_to_add(win, tmp_path):
    """A job folder with no output is not reported as a result."""
    from orcaapp import protocols, runner
    s = structure.from_smiles('O', 'water')[0]
    structure.build3d(s, n_confs=1)
    runner.prepare(win.s, s, protocols.steps(protocols.Calc()), 'water', calc=protocols.Calc())
    win.refresh_jobs()
    assert project_host.Host(win).collect(None) == []
