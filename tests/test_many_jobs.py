"""A folder with a hundred jobs in it, which is what a few weeks of work leaves behind.

Every look at the list asked whether each job was still running - two or three times per job, because the
notifications and the header worked the states out again. On Linux, WSL and macOS each question starts a systemctl
process: measured at about 10 ms on a loaded machine, so a folder of a hundred finished jobs costs seconds of
waiting every five, while ORCA is running. (On Windows the answer costs nothing: alive() looks at a process handle.)
A job whose log ends in DONE or FAILED has finished, so there is nothing to ask.
"""
import json
import os
import time

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
import pytest
from PyQt6 import QtWidgets

from orcaapp import machines, runner, theme
from orcaapp.settings import Settings


def make_job(root, name, log, launcher='systemd'):
    d = os.path.join(root, name)
    os.makedirs(d)
    json.dump({'name': name, 'molecule': name, 'formula': 'C6H6', 'launcher': launcher, 'unit': f'manta-{name}-1',
               'created': time.time(), 'steps': [{'name': '1_opt', 'title': 'optimisation'}]},
              open(os.path.join(d, 'job.json'), 'w'))
    open(os.path.join(d, 'status.log'), 'w').write(log)
    return d


DONE = '100 QUEUED\n110 START 1_opt\n160 OK 1_opt\n160 DONE\n'
FAILED = '100 QUEUED\n110 START 1_opt\n140 FAILED 1_opt\n'
RUNNING = '100 QUEUED\n110 START 1_opt\n'


@pytest.fixture
def asked(monkeypatch):
    """How many times the program asked the system whether a job is still running."""
    seen = []
    real = runner.alive
    monkeypatch.setattr(runner, 'alive', lambda d, meta=None: (seen.append(os.path.basename(d)), real(d, meta))[1])
    return seen


def test_a_finished_job_is_not_asked_about(tmp_path, asked):
    done, failed, running = (make_job(str(tmp_path), n, log) for n, log in
                             (('a_done', DONE), ('b_failed', FAILED), ('c_running', RUNNING)))
    assert runner.status(done)[0] == 'done' and runner.status(failed)[0] == 'failed'
    assert asked == []                                      # neither can still be running: nothing to ask
    runner.status(running)
    assert asked == ['c_running']                           # this one has to be looked up


@pytest.fixture
def win(tmp_path, monkeypatch):
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication(['t'])
    theme.apply(app, None, 'light')
    monkeypatch.setattr(machines, 'load', lambda *a: [])
    monkeypatch.setattr(machines, 'save', lambda *a: None)
    monkeypatch.setattr(Settings, 'save', lambda self, *a: None)
    from orcaapp import gui
    s = Settings(system='Linux', jobs_dir=str(tmp_path / 'jobs'))
    os.makedirs(s.jobs_dir)
    w = gui.MainWindow(s)
    w.timer.stop()
    yield w
    w.timer.stop()
    w.close()
    w.deleteLater()


def test_the_list_asks_about_each_job_once_at_most(win, asked):
    for k in range(40):
        make_job(win.s.jobs_dir, f'job{k:02d}', DONE if k % 3 else FAILED)
    make_job(win.s.jobs_dir, 'going', RUNNING)
    win.refresh_jobs()
    assert win.table.rowCount() == 41
    assert len(asked) <= len(set(asked)), 'the same job was looked up twice in one refresh'
    assert set(asked) <= {'going'}                           # the finished forty are not asked about at all


def test_a_finished_job_cannot_be_cancelled(win, monkeypatch):
    """Cancel wrote FAILED cancelled into any job's log, finished ones included: a calculation that had taken hours
    then read as failed and was left out of Many calculations, the reaction energies and the averages."""
    d = make_job(win.s.jobs_dir, 'already_done', DONE)
    going = make_job(win.s.jobs_dir, 'going', RUNNING)
    monkeypatch.setattr(runner, 'alive', lambda *a, **k: True)
    monkeypatch.setattr(QtWidgets.QMessageBox, 'question',
                        staticmethod(lambda *a, **k: QtWidgets.QMessageBox.StandardButton.Yes))
    win.refresh_jobs()
    win.select_job(d)
    assert not win.b_cancel.isEnabled()                      # nothing to cancel on a job that has finished
    win.cancel_job()
    assert runner.status(d)[0] == 'done'
    assert 'cancelled' not in open(os.path.join(d, 'status.log')).read()
    win.select_job(going)
    assert win.b_cancel.isEnabled()


def test_a_job_from_another_computer_is_not_started_with_bash(win, monkeypatch):
    """A jobs folder shared with the WSL or Linux Manta holds jobs with no machine. Start / continue ran their run.sh
    with bash, which Windows may not have, and the error reached the person as a crash."""
    import sys as _sys
    if _sys.platform != 'win32':
        return
    d = make_job(win.s.jobs_dir, 'from_linux', FAILED, launcher='setsid')
    said = []
    monkeypatch.setattr(QtWidgets.QMessageBox, 'information',
                        staticmethod(lambda *a, **k: said.append(a[2] if len(a) > 2 else '')))
    started = []
    monkeypatch.setattr(runner, 'start', lambda *a: started.append(a))
    win.refresh_jobs()
    win.select_job(d)
    win.restart_job()
    assert not started and said and 'runs ORCA itself' in said[0]
    assert os.path.exists(os.path.join(d, 'status.log'))      # its log is left as it is
