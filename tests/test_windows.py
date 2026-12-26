"""Manta's window with machines: a job sent from it, signing in to a server, the two file lists, the terminals. Nothing real is reached."""
import os
import sys
import time

import pytest

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
from PyQt6 import QtCore, QtGui, QtTest, QtWidgets                              # noqa: E402

from orcaapp import files_gui, gui, machines, remote, runner, safe, settings, structure, terminal, theme       # noqa: E402
from orcaapp.machines import Machine                                            # noqa: E402
from sshserver import PASSWORD, serve                                           # noqa: E402
from test_machines import BASH, WIN, bash, machine, place                       # noqa: E402,F401

B = QtWidgets.QMessageBox.StandardButton


@pytest.fixture
def app():
    a = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
    if not getattr(a, '_theme_applied', False):              # once per process: setting the whole style sheet again
        theme.apply(a); a._theme_applied = True              # and again, with windows of earlier tests still about,
    yield a                                                  # crashed Qt when the five test files ran together


def until(f, seconds=30):
    end = time.time() + seconds
    while time.time() < end:
        QtWidgets.QApplication.processEvents()
        if f():
            return True
        time.sleep(0.02)
    return False


@pytest.fixture
def win(app, tmp_path, monkeypatch):
    """window(machines) with settings, machines and jobs in the test folder; said collects every question and message."""
    monkeypatch.setattr(machines, 'CONFIG', str(tmp_path / 'machines.json')); monkeypatch.setattr(machines, 'CONFIG_DIR', str(tmp_path)); monkeypatch.setattr(machines, 'KNOWN_HOSTS', str(tmp_path / 'known'))
    monkeypatch.setattr(settings.Settings, 'save', lambda self, path='': None); monkeypatch.setattr(machines, 'distros', lambda: ['none']); said = []
    for n in ('question', 'warning', 'information'):
        monkeypatch.setattr(QtWidgets.QMessageBox, n, staticmethod(lambda p, title, text, *a: said.append(text) or B.Yes))
    monkeypatch.setattr(QtWidgets.QMessageBox, 'exec', lambda self: said.append(self.text() + ' ' + self.informativeText()) or B.Yes); made = []

    def make(ms):
        machines.save(ms); w = gui.MainWindow(settings.Settings(system='Windows', jobs_dir=str(tmp_path / 'here'), ram_mb=16000)); w.timer.stop(); w.said = said; made.append(w); return w
    yield make
    for w in made:
        w.close()


def names(pane):
    return sorted(pane.tree.topLevelItem(i).text(0) for i in range(pane.tree.topLevelItemCount()))


def choose(pane, *which):
    pane.tree.clearSelection()
    for i in range(pane.tree.topLevelItemCount()):
        pane.tree.topLevelItem(i).setSelected(pane.tree.topLevelItem(i).text(0) in which)


def water(w):
    s = structure.from_smiles('O', 'water')[0]; structure.build3d(s, n_confs=1); w.set_molecules([s])


@bash
def test_job_from_the_window(win, place):
    w = win([machine(place)]); water(w); w.job_name.setText('first'); w.submit(run=True)
    assert until(lambda: w.table.rowCount() == 1 and not w.syncing), w.said
    d = runner.jobs(w.s.jobs_dir)[0]; assert until(lambda: remote.read(d)), w.said

    def look():
        w.last_sync.clear(); w.tick(); return runner.status(d)[0] == 'done'
    assert until(look) and until(lambda: not w.syncing); w.refresh_jobs(); assert 'done' in w.table.item(0, 2).text() and w.table.item(0, 5).text() == 'test' and not w.said
    w.table.selectRow(0); assert '-1.500000' in w.result_text.toPlainText()
    w.restart_job(); assert until(lambda: 'first' not in w.syncing) and until(look)       # goes on where it was
    m = w.machines[0]; m2 = Machine(**{**m.__dict__, 'name': 'renamed'}); remote.rename_machine(w.s.jobs_dir, {'test': 'renamed'}); w.set_machines([m2]); assert w.job_machine(d) == (True, m2)
    w.set_machines([]); assert w.job_machine(d) == (True, None) and 'not in File' in w.said[-1]


def test_no_machine_and_wrong_settings(win):
    w = win([]); opened = []; w.edit_machines = lambda: opened.append(1); water(w); w.submit(run=True); assert opened and 'Add the machine' in w.status.warn.text()
    w.set_machines([Machine(name='s', host='h', user='u')]); w.submit(run=True); assert 'ORCA was not found on s' in w.said[-1] and not runner.jobs(w.s.jobs_dir)


@bash
def test_signing_in_files_and_terminal(win, place, tmp_path, monkeypatch):
    root = tmp_path / 'srv'; home = root / 'home' / 'tester'; (home / 'data' / 'in').mkdir(parents=True); (home / 'data' / 'in' / 'a.inp').write_bytes(b'! HF\n'); (home / 'x.inp').write_bytes(b'! B3LYP\n'); (home / 'bad.bin').write_bytes(b'\0\1')
    here = tmp_path / 'pc'; (here / 'sub').mkdir(parents=True); (here / 'sub' / 'b.txt').write_bytes(b'b' * 70000); port, stop = serve(BASH, str(root)); answers = ['wrong', PASSWORD]
    monkeypatch.setattr(QtWidgets.QInputDialog, 'getText', staticmethod(lambda *a, **k: (answers.pop(0), True)))
    try:
        w = win([machine(place, kind='ssh', name='server', host='127.0.0.1', port=port, user='tester')]); w.resize(1300, 800); w.show(); w.tabs.setCurrentWidget(w.files); p, q = w.files.here, w.files.there
        w.files.combo.setCurrentIndex(0); w.files.pick(); assert until(lambda: names(q) == ['bad.bin', 'data', 'x.inp']), (w.said, q.note.text())
        assert 'SHA256:' in w.said[0] and not answers and q.path == '/home/tester'
        p.go(str(here)); assert until(lambda: names(p) == ['sub'])
        choose(p, 'sub'); w.files.copy(p, q.path); assert until(lambda: 'sub' in names(q)) and (home / 'sub' / 'b.txt').read_bytes() == b'b' * 70000
        choose(q, 'data', 'x.inp'); w.files.copy(q, p.path); assert until(lambda: names(p) == ['data', 'sub', 'x.inp']) and (here / 'data' / 'in' / 'a.inp').read_bytes() == b'! HF\n'
        n = len(w.said); (here / 'x.inp').write_bytes(b'! newer\n'); choose(p, 'x.inp'); w.files.copy(p, q.path); assert until(lambda: not w.files.stop) and 'Replace' in w.said[n] and (home / 'x.inp').read_bytes() == b'! newer\n'
        assert not [f for f in list(home.rglob('*')) + list(here.rglob('*')) if 'manta-tmp' in f.name]
        e = w.files.edit(q, '/home/tester/x.inp', b'! newer\n'); e.edit.setPlainText('! PBE é\n'); e.save(); assert until(lambda: 'Saved' in e.note.text()) and (home / 'x.inp').read_bytes() == '! PBE é\n'.encode()
        (home / 'x.inp').write_bytes(b'other'); n = len(w.said); e.edit.setPlainText('mine'); e.save(); assert until(lambda: safe.read_text(home / 'x.inp') == 'mine') and 'something else' in w.said[n]; e.close()
        assert w.files.edit(q, 'b', b'\0\1') is None
        monkeypatch.setattr(q, 'ask_name', lambda *a: 'y.inp'); q.reload(); until(lambda: 'x.inp' in names(q)); choose(q, 'x.inp'); q.rename(); assert until(lambda: 'y.inp' in names(q))
        monkeypatch.setattr(w.files, 'live_dirs', lambda side: ['/home/tester/data/in']); choose(q, 'data'); q.delete(); assert 'running' in w.said[-1] and (home / 'data').exists()       # a running job is not deleted
        monkeypatch.setattr(w.files, 'live_dirs', lambda side: []); choose(q, 'data'); q.delete(); assert until(lambda: not (home / 'data').exists()) and 'for good' in w.said[-1]
        t = w.terminals.open_machine(w.machines[0]); assert until(lambda: 'fake$' in t.text()); QtTest.QTest.keyClicks(t, 'hello'); assert until(lambda: 'hello' in t.text())
        t.link.close(); assert until(lambda: t.dead); QtTest.QTest.keyClick(t, QtCore.Qt.Key.Key_Return); assert until(lambda: 'fake$' in t.text() and not t.dead)       # opened again
        w.terminals.close_tab(0); assert not w.terminals.tabs.count()
    finally:
        stop()


@pytest.mark.skipif(not WIN, reason='Windows only')
def test_powershell_tab(win):
    w = win([]); w.resize(1200, 760); w.show(); w.tabs.setCurrentWidget(w.terminals); t = w.terminals.open_local('PowerShell', ['powershell.exe', '-NoLogo', '-NoProfile']); assert until(lambda: 'PS ' in t.text())
    QtTest.QTest.keyClicks(t, '"a" + "b" + (6*7)'); QtTest.QTest.keyClick(t, QtCore.Qt.Key.Key_Return); assert until(lambda: 'ab42' in t.text()), t.text()
    y = next(i for i, l in enumerate(t.screen.display) if l.startswith('ab42')); t.a, t.b = (y, 0), (y, 4); QtTest.QTest.keyClick(t, QtCore.Qt.Key.Key_C, QtCore.Qt.KeyboardModifier.ControlModifier)
    assert QtWidgets.QApplication.clipboard().text() == 'ab42' and not t.selection()
    QtWidgets.QApplication.clipboard().setText('"pas" + "ted"'); QtTest.QTest.keyClick(t, QtCore.Qt.Key.Key_V, QtCore.Qt.KeyboardModifier.ControlModifier); QtTest.QTest.keyClick(t, QtCore.Qt.Key.Key_Return); assert until(lambda: '\npasted' in t.text()), t.text()
    QtTest.QTest.keyClicks(t, '1..200'); QtTest.QTest.keyClick(t, QtCore.Qt.Key.Key_Return); assert until(lambda: '\n200' in t.text()); t.scroll(1, 5); assert '\n200' not in t.text(); t.bottom(); assert '\n200' in t.text()
    w.resize(900, 600); assert until(lambda: t.screen.columns == t.grid()[0]); t.grab(); QtTest.QTest.keyClicks(t, 'exit'); QtTest.QTest.keyClick(t, QtCore.Qt.Key.Key_Return); assert until(lambda: t.dead)


def test_machines_window(app, monkeypatch):
    from orcaapp.machines_gui import MachinesDialog
    monkeypatch.setattr(QtWidgets.QMessageBox, 'question', staticmethod(lambda *a: B.Yes)); monkeypatch.setattr(machines, 'distros', lambda: ['Debian']); old = Machine(name='a', host='h', user='u'); d = MachinesDialog([old])
    d.f['name'].setText('b'); d.f['queue'].setCurrentIndex(1); assert d.form.isRowVisible(d.f['walltime']); d.add(Machine(name='New server')); d.f['name'].setText('b'); d.accept(); assert 'name of its own' in d.note.text()

    def probe(m):
        m.orca_dir, m.ram_mb, m.queue = '/opt/orca_6_0_1', 64000, 'slurm'; return ['short', 'long']
    monkeypatch.setattr(machines, 'probe', probe); d.f['name'].setText('c'); d.check(); assert 'address' in d.note.text(); d.f['host'].setText('x'); d.f['user'].setText('y'); d.check(); assert until(lambda: 'Connected' in d.note.text())
    assert 'ORCA 6.0.1' in d.note.text() and 'short, long' in d.note.text() and d.f['orca_dir'].text() == '/opt/orca_6_0_1'
    d.add_wsl(); assert not d.form.isRowVisible(d.f['host']) and d.form.isRowVisible(d.f['distro']); d.remove(); d.accept()
    assert d.result() and [m.name for m in d.items] == ['b', 'c'] and d.renamed == {'a': 'b'} and d.items[1].queue == 'slurm' and old.name == 'a'


def test_deleting_here_uses_the_recycle_bin(tmp_path, monkeypatch):
    seen = []; monkeypatch.setattr(files_gui.QtCore.QFile, 'moveToTrash', staticmethod(lambda p: seen.append(p) or (True, ''))); files_gui.LocalFiles().remove(str(tmp_path / 'a')); assert seen == [str(tmp_path / 'a')]


def test_copy_can_be_stopped(tmp_path):
    (tmp_path / 'a').write_bytes(b'1' * 100); f = files_gui.LocalFiles(); items = [(str(tmp_path / 'a'), f.list(str(tmp_path))[0])]
    with pytest.raises(files_gui.Cancelled):
        files_gui.transfer(f, f, items, str(tmp_path), lambda *a: None, lambda: True)


def test_mantas_menus_open_the_windows_the_pack_shares(app, tmp_path, monkeypatch):
    """Start here, Samples and The look of every figure, the same windows the other four programs show."""
    monkeypatch.setenv('KHEMEIA_SHARED', str(tmp_path / 'shared.json'))
    import home_window
    import shared_tools

    class Me:
        name = 'Manta'
    d = home_window.HomeWindow(Me(), None)
    assert 'Manta' in d.windowTitle()
    assert d.does_projects is False                          # Manta has no projects of its own
    assert d.progs.topLevelItemCount() == 5                  # all five programs are listed
    d.open_chosen(); assert 'does not open projects' in d.say.text()
    for cls in (shared_tools.SamplesDialog, shared_tools.StyleDialog):
        w = cls(None); assert w.windowTitle()


def test_manta_opens_the_start_here_window_like_the_other_programs(app, tmp_path, monkeypatch):
    """On by default, held back when a file was given, and silent if the shared module is missing."""
    import home_window
    store = {}

    class Fake:
        def value(self, key, default=None):
            return store.get(key, default)

        def setValue(self, key, v):
            store[key] = v
    monkeypatch.setattr(home_window, 'settings', Fake)
    assert home_window.wanted() is True
    store['home_on_start'] = 'false'
    assert home_window.wanted() is False

    from orcaapp import __main__ as entry
    # the style sheet is applied once per process (applying it again over live windows crashes Qt), and it is not what
    # this test is about
    monkeypatch.setattr(entry.theme, 'apply', lambda *a, **k: None)
    opened = []
    monkeypatch.setattr(gui.MainWindow, 'open_home', lambda self: opened.append(True))
    monkeypatch.setattr(gui.MainWindow, 'find_machines', lambda self: None)
    monkeypatch.setattr(QtWidgets.QApplication, 'exec', lambda self: 0)
    monkeypatch.setattr(QtWidgets.QMessageBox, 'warning', lambda *a, **k: None)   # a missing file must not stop here
    # the window is asked for on the next turn of the loop; here it is called straight away, so that a figure another
    # test left behind cannot raise in processEvents and hide the answer
    monkeypatch.setattr(QtCore.QTimer, 'singleShot', staticmethod(lambda ms, fn: fn()))

    def run(argv):
        opened.clear()
        monkeypatch.setattr(sys, 'argv', argv)
        entry.main(show=lambda w: None)
        return bool(opened)

    store['home_on_start'] = 'true'
    assert run(['manta']) is True                                   # started on its own: the window comes up
    assert run(['manta', str(tmp_path / 'given.xyz')]) is False      # a file was given: straight to the molecule
    store['home_on_start'] = 'false'
    assert run(['manta']) is False                                  # turned off: it stays away


def test_manta_keeps_a_log_and_catches_what_nobody_caught(app, monkeypatch, tmp_path):
    """The other four programs log and show an unexpected error; Manta used to write a plain file on one entry point."""
    import importlib
    import applog
    monkeypatch.setattr(applog, 'LOG_DIR', str(tmp_path))
    monkeypatch.setattr(applog, 'LOG_FILE', str(tmp_path / 'manta.log'))
    monkeypatch.setattr(applog.log, '_lcv_setup', False, raising=False)
    for h in list(applog.log.handlers):
        applog.log.removeHandler(h)
    applog.setup()
    assert sys.excepthook is applog._excepthook                     # installed, so nothing vanishes
    shown = []
    monkeypatch.setattr(QtWidgets.QMessageBox, 'exec', lambda self: shown.append(self.text()))
    try:
        raise ValueError('a made-up failure')
    except ValueError:
        applog._excepthook(*sys.exc_info())
    text = (tmp_path / 'manta.log').read_text(encoding='utf-8')
    assert 'a made-up failure' in text and 'Traceback' in text      # the traceback is in the file
    assert shown and 'a made-up failure' in shown[0]                # and the user was told, not left guessing
    assert 'manta.log' in shown[0]
    importlib.reload(applog)                                        # leave the real paths behind for other tests


def test_manta_keeps_a_recovery_copy_of_unsent_work(win, tmp_path, monkeypatch):
    """A crash used to lose the hand-edited inputs, which exist nowhere until the job is sent."""
    import autosave
    monkeypatch.setattr(autosave, 'folder', lambda: str(tmp_path / 'recovery'))
    w = win([])
    assert w.autosave() is False                                    # nothing open: nothing to write
    mols = structure.from_smiles('O', 'water')
    structure.build3d(mols[0])                                      # a geometry, as the user would build one
    w.set_molecules(mols)
    w.charge.setValue(-1)
    w.nroots.setValue(7)
    w.editors[0].setPlainText(w.editors[0].toPlainText() + '\n# my own line\n')
    assert w.autosave() is True                                     # there is something to lose now
    assert w.autosave() is False                                    # nothing changed since: no second copy
    path = w._recovery.path
    data = autosave.read_session(path)
    assert data['calc']['charge'] == -1 and data['calc']['nroots'] == 7
    assert data['mols'][0]['name'] == 'water' and len(data['mols'][0]['xyz']) == 3
    assert '# my own line' in list(data['edits'].values())[0]
    assert 'water' in autosave.describe(data) and 'edited by hand' in autosave.describe(data)

    other = win([])                                                 # a fresh window, as after a crash
    assert autosave.restore(other, data) is True
    assert other.charge.value() == -1 and other.nroots.value() == 7
    assert [m.name for m in other.mols] == ['water']
    assert '# my own line' in other.editors[0].toPlainText()         # the edit came back over the written input

    held = autosave.orphans()                                       # this program still holds its own file
    assert path not in [p for p, _ in held]
    for _, k in held:
        k.unlock()
    w._recovery.clear()
    assert not os.path.exists(path)                                 # closed on purpose: the copy is gone


def test_a_console_that_closed_mid_resize_does_not_end_manta(app):
    """Resizing the window while the shell behind a terminal ends: the error that raises must not leave the slot.

    The program behind a terminal goes on living in the widget's eyes until the reader thread's end reaches the
    main thread, and in that gap a resize still tells the console its new size. Windows' own console raises
    WinptyError there and an SSH channel raises a paramiko error, neither of which is an OSError, so both used to
    travel out of the resize timer's slot. Manta's own crash handler caught that and showed the person an error
    about an invalid handle, for something they could do nothing about; here, where no handler is installed, Qt
    ended the whole test run instead, with no message of any kind.
    """
    class Gone:
        def size(self, cols, rows):
            raise RuntimeError('invalid handle')             # as pywinpty and paramiko both do, in their own words

        def write(self, text):
            raise RuntimeError('invalid handle')

    t = terminal.Terminal(lambda cols, rows: Gone())
    t.resize(600, 400); t.link = Gone(); t.screen.resize(5, 20)
    t.resized()                                              # used to raise, and Qt turned that into a dead program
    t.send('whatever')
    assert t.screen.columns == t.grid()[0]                   # the screen still followed the window


def test_an_orca_output_from_anywhere_can_be_looked_at(win, tmp_path):
    """An output of a calculation Manta did not run: double-clicking one used to do nothing at all."""
    out = tmp_path / 'somebody_elses.out'
    out.write_text('\n'.join([
        '                   O   R   C   A',
        'THE OPTIMIZATION HAS CONVERGED',
        'FINAL SINGLE POINT ENERGY      -76.123456789',
        'Total enthalpy                 ...    -76.100000',
        'Final Gibbs free energy        ...    -76.150000',
        'Temperature                    ...    298.15 K',
        'VIBRATIONAL FREQUENCIES',
        '     6:      -42.123456 cm**-1 ***imaginary mode***',
        'ORCA TERMINATED NORMALLY',
    ]), encoding='utf-8')
    w = win([])
    w.show_output(str(out))
    said = w.result_text.toPlainText()
    assert 'somebody_elses.out' in said and 'Finished normally' in said
    assert 'converged' in said and '-76.123457' in said and '-76.150000' in said
    assert '1 imaginary frequency' in said and '-42.1' in said      # and so not a minimum

    other = tmp_path / 'shopping.txt'; other.write_text('milk\nbread\n', encoding='utf-8')
    w.show_output(str(other))
    assert 'Not an ORCA output' in ' '.join(w.said) or 'does not look like one' in ' '.join(w.said)


def test_an_orca_input_written_elsewhere_opens_in_a_window(win, tmp_path):
    """A .inp file of someone else's: the job builder's editors belong to a job, so there was nowhere for it to go."""
    f = tmp_path / 'theirs.inp'; f.write_text('! B3LYP def2-SVP Opt\n\n* xyz 0 1\nO 0 0 0\n*\n', encoding='utf-8')
    w = win([])
    d = w.show_input(str(f))
    try:
        e = d.findChild(QtWidgets.QPlainTextEdit)
        assert e is not None and 'B3LYP' in e.toPlainText()
        e.setPlainText('! PBE0 def2-TZVP\n')
        d.findChild(QtWidgets.QDialogButtonBox).button(QtWidgets.QDialogButtonBox.StandardButton.Save).click()
        assert f.read_text(encoding='utf-8') == '! PBE0 def2-TZVP\n'
    finally:
        d.close()
