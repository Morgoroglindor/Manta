"""Any steps ticked together give inputs that run: none breaks the chain, none is passed over without a word."""
import itertools
import os
import re
from dataclasses import replace

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
import pytest
from PyQt6 import QtWidgets

from orcaapp import machines, protocols as P, theme
from orcaapp.settings import Settings

PATHS = [dict(), dict(path='ts'), dict(path='neb'), dict(path='scan', scan='B 0 1 = 1.5, 3.0, 12'), dict(redox='ox'), dict(acid=True)]


def every_calc():
    for bits in itertools.product((False, True), repeat=len(P.STEP_FLAGS)):
        for extra in PATHS:
            c = P.without_unused(replace(P.Calc(), **dict(zip(P.STEP_FLAGS, bits)), **extra))
            if not P.blockers(c):
                yield c


def test_nmr_with_the_steps_after_it():
    """The shieldings took over the name of the step counter, so the step after them stopped on 'Calc + 1'."""
    c = replace(P.Calc(), nmr=True, orbitals=True, tddft=True, esd=True, freq=True, steom=True)
    names = [s.name for s in P.steps(c, 16000, homo=10)]
    assert [int(n.split('_')[0]) for n in names] == list(range(1, len(names) + 1))
    assert any('nmr' in n for n in names) and any('orbitals' in n for n in names) and any('tddft' in n for n in names)
    orbitals = next(s for s in P.steps(c, 16000, homo=10) if 'orbitals' in s.name).text
    assert 'MO("homo.cube", 10, 0)' in orbitals and 'MO("lumo.cube", 11, 0)' in orbitals


def test_every_combination_builds_a_chain_that_reads_only_what_came_before():
    tried = 0
    for c in every_calc():
        tried += 1
        made = {'start.xyz', 'product.xyz', 'base.xyz'}
        for s in P.steps(c, 16000, homo=10):
            made.update(new for _, new in s.copies)
            for line in s.before:
                src, dst = re.match(r'cp (\S+) (\S+)', line).groups()
                assert src in made, (c, s.name, line)
                made.add(dst)
            for f in re.findall(r'xyzfile \S+ \S+ (\S+)', s.text):
                assert f in made, (c, s.name, f)
            if s.makes_geometry:
                made.add(s.name + '.xyz')
            if 'Freq' in s.text.split('\n')[0]:
                made.add(s.name + '.hess')
            if 'GOAT' in s.text:
                made.add(s.name + '.globalminimum.xyz')
    assert tried > 1000


def test_what_stays_ticked_is_what_runs():
    shows = {'conformers': 'goat', 'xtb_preopt': 'xtb_opt', 'nmr': 'nmr', 'orbitals': 'orbitals', 'tddft': 'tddft',
             'esd': 'esd', 'steom': 'steom', 'irc': 'irc'}
    for c in every_calc():
        st = P.steps(c, 16000, homo=10)
        for flag, part in shows.items():
            assert getattr(c, flag) == any(part in s.name for s in st) or flag == 'xtb_preopt' and not c.xtb_preopt, (flag, c)
        first = [s.text.split('\n')[0] for s in st]
        if c.freq:
            assert any('Freq' in f for f in first), c
        if c.raman:
            assert any('Raman' in f for f in first), c       # with a transition state too: it had no Raman


def test_a_step_that_cannot_run_says_why():
    why = P.unused(replace(P.Calc(), path='scan', nmr=True))
    assert 'scan' in why['nmr'] and 'conformers' not in why
    assert 'frequencies' in P.unused(replace(P.Calc(), freq=False, raman=True))['raman']
    assert 'transition state' in P.unused(P.Calc())['irc']
    assert 'conformer' in P.unused(replace(P.Calc(), conformers=True))['xtb_preopt']


@pytest.fixture
def win(tmp_path, monkeypatch):
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication(['t']); theme.apply(app)
    monkeypatch.setattr(machines, 'load', lambda *a: []); monkeypatch.setattr(machines, 'save', lambda *a: None)
    from orcaapp import gui
    s = Settings(); s.jobs_dir = str(tmp_path / 'jobs'); os.makedirs(s.jobs_dir); s.system = 'Windows'
    w = gui.MainWindow(s); w.timer.stop(); w.show(); yield w; w.timer.stop(); w.close(); w.deleteLater()


def test_raman_left_ticked_no_longer_keeps_run_off(win):
    """Raman greyed out with its tick still on stopped Run with 'Raman needs the frequencies', and could not be unticked."""
    win.steps_box['freq'].setChecked(True); win.steps_box['raman'].setChecked(True)
    win.steps_box['freq'].setChecked(False); QtWidgets.QApplication.processEvents()
    raman = win.steps_box['raman']
    assert not raman.isEnabled() and raman.isChecked() and 'frequencies' in raman.toolTip()
    assert not win.calc().raman and not any('Raman' in b for b in win.blocked)
    win.steps_box['freq'].setChecked(True); QtWidgets.QApplication.processEvents()
    assert raman.isEnabled() and win.calc().raman                  # the tick comes back into play


def test_nmr_ticked_in_the_window_writes_its_input(win):
    win.steps_box['nmr'].setChecked(True); win.steps_box['tddft'].setChecked(True); QtWidgets.QApplication.processEvents()
    tabs = [win.input_tabs.tabText(i) for i in range(win.input_tabs.count())]
    assert any('nmr' in t for t in tabs) and any('tddft' in t for t in tabs)
    assert 'NMR' in win.stale_label.text()


def test_a_scan_greys_out_the_steps_it_does_not_do(win):
    win.path.setCurrentIndex(win.path.findData('scan')); win.scan.setText('B 0 1 = 1.5, 3.0, 12')
    win.steps_box['nmr'].setChecked(True); QtWidgets.QApplication.processEvents()
    assert not win.steps_box['nmr'].isEnabled() and 'scan' in win.steps_box['nmr'].toolTip()
    assert win.steps_box['conformers'].isEnabled()
    win.path.setCurrentIndex(win.path.findData('')); QtWidgets.QApplication.processEvents()
    assert win.steps_box['nmr'].isEnabled() and win.steps_box['nmr'].toolTip() == ''
    assert win.steps_box['conformers'].toolTip().startswith('Conformer search')   # its own explanation is back


def test_a_job_with_nmr_and_steps_after_it_shows_all_its_results(win, tmp_path):
    """NMR with a later step could never be written before, so its results had never been seen together."""
    import sys
    sys.path.insert(0, os.path.dirname(__file__))
    from test_panels import choose
    from test_results import END, write_job
    from orcaapp import structure
    win.set_molecules(structure.from_smiles('O', 'water')); win.build()
    for k, cb in win.steps_box.items():
        cb.setChecked(k in ('optimise', 'nmr', 'orbitals', 'tddft'))
    QtWidgets.QApplication.processEvents()
    chain = [(s.name, s.title) for s in win.steps]
    assert [n.split('_', 1)[1] for n, _ in chain] == ['opt', 'nmr', 'orbitals', 'tddft']
    nmr = ('CHEMICAL SHIELDING SUMMARY (ppm)\n\n  Nucleus  Element    Isotropic     Anisotropy\n  -------  -------  ------------   ------------\n'
           '      0       O          320.100         40.000\n      1       H           27.600         18.000\n')
    uv = ('ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS\n---\n'
          '  0-1A  ->  1-1A    7.000000   56459.0   177.1   0.500000000   1.0   1.0 1.0 1.0\n\n')
    texts = {}
    for name, _ in chain:
        part = name.split('_', 1)[1]
        texts[name + '.out'] = {'opt': 'THE OPTIMIZATION HAS CONVERGED\nFINAL SINGLE POINT ENERGY -76.4\n', 'nmr': nmr,
                                'orbitals': 'FINAL SINGLE POINT ENERGY -76.4\n', 'tddft': uv}[part] + END
    write_job(tmp_path / 'jobs', 'water_all', chain, texts)
    win.s.jobs_dir = str(tmp_path / 'jobs')
    tabs = choose(win, 'water_all')
    assert 'NMR' in tabs and 'UV-Vis' in tabs, tabs
    assert win.panels[5].t.item(1, 2).text() == '4.0'                  # 31.6 - 27.6 for the hydrogen
