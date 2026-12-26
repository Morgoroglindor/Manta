"""The results tabs and the tools, in a window without a screen."""
import os

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
import numpy as np
import pytest
from PyQt6 import QtCore, QtWidgets

from orcaapp import machines, protocols, results, runner, structure, theme, tools
from orcaapp.settings import Settings
from test_results import END, IR, RAMAN, cube, hess, thermo, write_job


@pytest.fixture
def win(tmp_path, monkeypatch):
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication(['t']); theme.apply(app); monkeypatch.setattr(machines, 'load', lambda *a: []); monkeypatch.setattr(machines, 'save', lambda *a: None)
    from orcaapp import gui
    s = Settings(); s.jobs_dir = str(tmp_path / 'jobs'); os.makedirs(s.jobs_dir); s.system = 'Windows'; w = gui.MainWindow(s); w.timer.stop(); w.jobs = tmp_path / 'jobs'; w.show(); yield w; w.timer.stop(); w.close(); w.deleteLater()


def choose(w, name):
    w.refresh_jobs(); w.tabs.setCurrentIndex(1)
    for r in range(w.table.rowCount()):
        if w.table.item(r, 0).text() == name:
            w.table.clearSelection(); w.table.selectRow(r)
    QtWidgets.QApplication.processEvents(); return [w.result_tabs.tabText(i) for i in range(w.result_tabs.count()) if w.result_tabs.isTabVisible(i)]


def wait(f, n=100):
    for _ in range(n):
        QtWidgets.QApplication.processEvents(); QtCore.QThread.msleep(20)
        if f():
            return True
    return False


def test_tabs_of_the_jobs(win, tmp_path):
    h, _, _ = hess(); write_job(win.jobs, 'ir', [('1_opt', 'B3LYP/def2-TZVP optimisation + frequencies')], {'1_opt.out': 'THE OPTIMIZATION HAS CONVERGED\n' + IR + RAMAN + thermo(-76.4, -76.39) + END, '1_opt.hess': h})
    assert choose(win, 'ir') == ['Vibrations'] and 'G = -76.39' in win.result_text.toPlainText(); v = win.panels[1]; assert v.list.rowCount() == 3; v.list.selectRow(1); assert len(v.view.frames) == 24 and v.view.timer.isActive()
    win.refresh_jobs(); assert v.mode() == 7                                    # the choice stays while the window refreshes
    d = write_job(win.jobs, 'mo', [('1_orbitals', 'orbitals')], {'1_orbitals.out': thermo(-76.4, -76.3) + END}); cube(d / 'homo.cube'); cube(d / 'density.cube')
    assert choose(win, 'mo') == ['Orbitals']; o = win.panels[3]; assert o.pick.currentText() == 'HOMO' and wait(lambda: len(o.view.surfaces) == 2); assert not o.view.picture(1).isNull()
    geo = lambda k: f'3\nCoordinates from scan E {-5 + 0.01 * (k == 1):.6f}\nO 0 0 0\nH 0 0 {1 + 0.1 * k}\nH 0 1 0\n'
    write_job(win.jobs, 'scan', [('1_scan', 'xTB scan of B 0 1')], {'1_scan.out': "The Calculated Surface using the 'Actual Energy'\n 1.0 -5.00\n 1.1 -4.99\n 1.2 -5.00\n\n" + END, '1_scan.allxyz': geo(0) + '>\n' + geo(1) + '>\n' + geo(2)})
    assert choose(win, 'scan') == ['Reaction path']; p = win.panels[4]; assert p.k.value() == 1 and len(p.geo) == 3; p.send(); assert win.tabs.currentIndex() == 0 and win.mol.xyz[1][3] == 1.1 and win.path.currentData() == 'ts' and win.steps[0].name == '1_ts'
    write_job(win.jobs, 'nmr', [('1_nmr', 'PBE0/pcSseg-2 NMR shieldings')], {'1_nmr.out': 'CHEMICAL SHIELDING SUMMARY (ppm)\n\n  Nucleus  Element    Isotropic     Anisotropy\n  -------  -------  ------------   ------------\n      0       O          320.100         40.000\n      1       H           27.600         18.000\n' + END}); assert choose(win, 'nmr') == ['NMR'] and win.panels[5].t.item(1, 2).text() == '4.0'


def test_notification(win, monkeypatch):
    said = []; monkeypatch.setattr(QtWidgets.QSystemTrayIcon, 'isSystemTrayAvailable', staticmethod(lambda: True)); monkeypatch.setattr(QtWidgets.QSystemTrayIcon, 'showMessage', lambda self, *a: said.append(a))
    win.announce({'a/x': 'running', 'a/y': 'queued', 'a/z': 'done'}); assert not said; win.announce({'a/x': 'done', 'a/y': 'running', 'a/z': 'done'}); win.announce({'a/x': 'done', 'a/y': 'failed', 'a/z': 'done'}); assert ['x finished' in said[0][1], 'y failed' in said[1][1], len(said)] == [True, True, 2]


def test_the_taskbar_button_says_what_the_calculations_are_doing(win, monkeypatch):
    """A calculation runs for hours behind other windows: the button has to show it, and say when it is over."""
    import win_shell
    seen = []
    monkeypatch.setattr(win_shell, 'progress', lambda w, done, total, state=None: seen.append(('progress', done, total, state)))
    monkeypatch.setattr(win_shell, 'working', lambda w: seen.append(('working',)))
    monkeypatch.setattr(win_shell, 'attention', lambda w: seen.append(('flash',)))
    monkeypatch.setattr(QtWidgets.QSystemTrayIcon, 'isSystemTrayAvailable', staticmethod(lambda: False))

    win.announce({'a/x': 'running'})
    assert seen == [('working',)]                            # something is going on
    seen.clear()
    win.announce({'a/x': 'done'})
    assert ('progress', 0, 0, None) in seen and ('flash',) in seen   # over, and the button asks for a look
    seen.clear()
    win.announce({'a/x': 'done'})                            # nothing new: no second flash
    assert seen == [('progress', 0, 0, None)]


def test_many_calculations(win, tmp_path, monkeypatch):
    m = machines.Machine(name='pc', kind='wsl', distro='none', orca_dir='/o', ram_mb=16000); win.machines = [m]; win.fill_machines(); started = []; monkeypatch.setattr(win, 'run_all', lambda m, dirs: started.extend(dirs))
    win.preset.setCurrentText('Geometry optimisation + frequencies'); b = tools.Batch(win); b.add(structure.from_smiles('O', 'water') + structure.from_smiles('CO', 'methanol')); b.methods.setText('B3LYP, PBE0'); assert '4 jobs' in b.go.text(); b.run()
    assert len(started) == 4 and {runner.read_meta(d)['group'] for d in started} == {'batch'} and 'PBE0' in open(os.path.join(started[1], '2_opt.inp')).read()
    e = tmp_path / 'e.xyz'; e.write_text(''.join(f'1\n {-1 + k * 0.004:.6f} a\nHe 0 0 {k}\n' for k in range(3))); b = tools.Batch(win); b.add_ensemble(dict(name='g', molecule='he', charge=0, mult=1), str(e), 3.0); assert [x.name for x in b.mols] == ['he_conf1', 'he_conf2'] and b.group == 'conformers of g'
    win.set_molecules(structure.from_smiles('CC(=O)O', 'acetic')); win.build(); win.preset.setCurrentText('pKa'); assert win.acid_h.currentText().startswith('H') and not win.blocked and 'base.xyz' in tools.files_for(win.calc(), win.mol)
    win.preset.setCurrentText('Transition state between two structures (NEB-TS)'); pytest.raises(ValueError, tools.files_for, win.calc(), win.mol); assert win.b_product.isVisibleTo(win) and not win.scan.isVisibleTo(win)


def test_several_jobs(win):
    T = lambda e, g: thermo(e, g) + END; opt = 'B3LYP/def2-TZVP optimisation + frequencies'
    for n, f, e, q in (('acid', 'CH2O2', -100.0, 0), ('water', 'H2O', -50.0, 0)):
        write_job(win.jobs, n, [('1_opt', opt)], {'1_opt.out': T(e, e + .02)}, formula=f, charge=q)
    write_job(win.jobs, 'pk', [('2_opt', opt), ('3_base_opt', opt)], {'2_opt.out': T(-10, -10), '3_base_opt.out': T(-9.5, -9.55)}, calc=dict(acid=True)); write_job(win.jobs, 'ox', [('2_opt', opt), ('3_oxidised_opt', opt)], {'2_opt.out': T(-10, -10), '3_oxidised_opt.out': T(-9.8, -10 + 5.28 / results.EV)}, calc=dict(redox='ox'))
    r = tools.Reaction(win); names = [m['name'] for _, m, _ in r.jobs]; r.spins[names.index('acid')].setValue(-1); r.spins[names.index('water')].setValue(2); assert 'Not balanced' in r.out.text() and 'dG' in r.r
    q = tools.RedoxPka(win); rows = {q.t.item(i, 0).text(): q.t.item(i, 2).text() for i in range(q.t.rowCount())}; assert rows['ox'] == '+1.00 V' and float(rows['pk']) == pytest.approx((0.45 * results.KCAL + results.PROTON) / 1.3643, abs=0.1)
    q.a.setCurrentIndex(1); assert [q.t.item(i, 2).text() for i in range(q.t.rowCount()) if q.t.item(i, 1).text() == 'pKa'] == ['4.8']; choose(win, 'ox'); assert '+1.00 V' in win.result_text.toPlainText()
    tab = 'ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS\n---\n  0-1A  ->  1-1A    {0:.6f}   20000.0   {1:.1f}   0.500000000   1.0   1.0 1.0 1.0\n\n CD SPECTRUM VIA TRANSITION VELOCITY DIPOLE MOMENTS\n---\n  0-1A  ->  1-1A    {0:.6f}   20000.0   {1:.1f}   {2:.5f}  0.1 0.1 0.1\n\n'
    for k, (ev, rot) in enumerate(((2.5, 50.0), (3.0, -50.0))):
        write_job(win.jobs, f'conf{k}', [('1_tddft', 'B2PLYP TDDFT')], {'1_tddft.out': tab.format(ev, 1239.84 / ev, rot) + f'FINAL SINGLE POINT ENERGY {-1.0 + k * 0.001:.6f}\n' + END}, group='conformers of g')
    a = tools.Average(win); uv, cd = a.curves; top = max(uv, key=lambda p: p[1])[0]; assert top == pytest.approx(1239.84 / 2.5, abs=2) and max(p[1] for p in cd) > -min(p[1] for p in cd) > 0 and 'ECD' in choose(win, 'conf0')
