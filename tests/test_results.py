"""Results beyond the energy. The ORCA texts here are written after the format of the manual and of ORCA 6/7 outputs; no ORCA runs."""
import dataclasses
import json
import math
import os
import time

import numpy as np
import pytest

from orcaapp import protocols, results, runner, structure
from orcaapp.settings import Settings

END = '\n****ORCA TERMINATED NORMALLY****\n'
IR = '''
-----------
IR SPECTRUM
-----------

 Mode   freq       eps      Int      T**2         TX        TY        TZ
       cm**-1   L/(mol*cm) km/mol    a.u.
----------------------------------------------------------------------------
  6:   1650.02   0.014000   70.75  0.002648  (-0.000000 -0.051457 -0.000000)
  7:   3800.10   0.000800    4.04  0.000066  ( 0.000000  0.008100  0.000000)
  8:   3900.50   0.011000   55.60  0.000880  ( 0.029700  0.000000  0.000000)

* The epsilon (eps) is given for a Dirac delta lineshape.
'''
RAMAN = '''
--------------
RAMAN SPECTRUM
--------------

 Mode    freq (cm**-1)   Activity   Depolarization
-------------------------------------------------------------------
   6:      1650.02      1.200000      0.700000
   7:      3800.10    110.500000      0.050000
   8:      3900.50     40.300000      0.750000

'''


def thermo(e, g):
    return f'FINAL SINGLE POINT ENERGY      {e:.12f}\nTotal enthalpy                    ...  {g + 0.03:.8f} Eh\nFinal Gibbs free energy         ...  {g:.8f} Eh\n'


def hess():
    x = structure.from_smiles('O', 'water')[0]; structure.build3d(x, n_confs=1); m = np.linalg.qr(np.random.default_rng(1).normal(size=(9, 9)))[0]
    t = '$orca_hessian_file\n\n$vibrational_frequencies\n9\n' + ''.join(f'    {i}   {f:.6f}\n' for i, f in enumerate([0] * 6 + [1650.02, 3800.1, 3900.5])) + '\n$normal_modes\n9 9\n'
    for cols in (range(0, 5), range(5, 9)):
        t += '    ' + ' '.join(str(c) for c in cols) + '\n' + ''.join(f'  {r}  ' + ' '.join(f'{m[r, c]:.10E}' for c in cols) + '\n' for r in range(9))
    return t + '\n$atoms\n3\n' + ''.join(f' {el}  15.999  {a / results.BOHR:.10f} {b / results.BOHR:.10f} {c / results.BOHR:.10f}\n' for el, a, b, c in x.xyz) + '\n$end\n', x, m


def cube(path, n=28):
    """A p orbital"""
    g = np.linspace(-3, 3, n); X, Y, Z = np.meshgrid(g, g, g, indexing='ij'); v = Z * np.exp(-(X ** 2 + Y ** 2 + Z ** 2)); h = g[1] - g[0]
    path.write_text(f'title\nx\n   -1  -3.0 -3.0 -3.0\n {n} {h} 0 0\n {n} 0 {h} 0\n {n} 0 0 {h}\n  8 8.0 0 0 0\n  1  4\n' + '\n'.join(' '.join(f'{x:.5E}' for x in v.ravel()[i:i + 6]) for i in range(0, v.size, 6)) + '\n'); return v


def write_job(folder, name, steps, texts, **meta):
    d = folder / name; d.mkdir(parents=True); now = int(time.time())
    (d / 'job.json').write_text(json.dumps({**dict(name=name, created=now, molecule='water', formula='H2O', smiles='O', charge=0, mult=1, geometry='test', launcher='setsid', unit='', calc={}, steps=[dict(name=s, title=t) for s, t in steps]), **meta}))
    (d / 'status.log').write_text(f'{now} QUEUED\n' + ''.join(f'{now} START {s}\n{now} OK {s}\n' for s, _ in steps) + f'{now} DONE\n')
    for f, t in texts.items():
        (d / f).write_text(t)
    return d


def test_vibrations(tmp_path):
    assert results.ir(IR + END)[0] == (6, 1650.02, 70.75) and results.raman(RAMAN)[1] == (7, 3800.10, 110.5)
    t, x, m = hess(); p = tmp_path / 'a.hess'; p.write_text(t); h = results.hess(str(p)); assert np.allclose(h['modes'], m) and h['freq'][8] == 3900.5 and np.allclose([a[1:] for a in h['atoms']], [a[1:] for a in x.xyz], atol=1e-6)
    f = results.frames(h, 7); move = np.linalg.norm(f[6] - f[0], axis=1).max(); assert len(f) == 24 and move == pytest.approx(0.6)
    p.write_text(t[:len(t) // 2]); assert results.hess(str(p)) is None                      # a file that is still being written
    a, y = results.lorentz([(1000, 5)], 10, 900, 1100, 2001, 0.95); assert a[y.argmax()] == pytest.approx(950) and y.max() == pytest.approx(5)


def test_path_and_scan():
    neb = 'PATH SUMMARY FOR NEB-TS\n---\nAll forces in Eh/Bohr. Global forces for TS.\n\nImage     E(Eh)   dE(kcal/mol)  max(|Fp|)  RMS(Fp)\n  0    -14.45993     0.00       0.00011   0.00004\n  1    -14.41132    30.50       0.00075   0.00027\n TS    -14.40562    34.08       0.00033   0.00013 <= TS\n  2    -14.45988     0.03       0.00013   0.00006\n'
    p = results.path(neb); assert [(a, e, t) for a, _, e, t in p] == [('0', 0.0, False), ('1', 30.5, False), ('TS', 34.08, True), ('2', 0.03, False)]
    irc = 'IRC PATH SUMMARY\n---\nStep        E(Eh)      dE(kcal/mol)  max(|G|)   RMS(G)  SDispl.\n  20  -116.083576  -0.207397  0.004093  0.001206  -0.099423\n  21  -116.083245   0.000000  0.000013  0.000007   0.000000 <= TS\n  22  -116.083760  -0.322844  0.008663  0.002427   0.099633\n'
    assert [(x, t) for _, x, _, t in results.path(irc)] == [(-0.099423, False), (0.0, True), (0.099633, False)]
    s = "The Calculated Surface using the 'Actual Energy'\n   1.50000000  -5.070000\n   2.00000000  -5.030000\n\nThe Calculated Surface using the SCF energy\n   1.5 -5.0\n"; assert results.scan(s) == [(1.5, -5.07), (2.0, -5.03)]


def test_free_energies():
    E = lambda g: dict(E=g - .01, H=g + .02, G=g, method='B3LYP')
    r = results.reaction([(-1, E(-100.0), 'C2H4O', 0), (1, E(-60.0), 'CO', 0), (1, E(-40.01), 'CH4', 0)]); assert r['dG'] == pytest.approx(-0.01 * results.KCAL + 1.89, abs=0.01) and not r['notes']
    r = results.reaction([(-1, E(-1.0), 'CH4', 0), (1, dict(E=-1.0, method='PBE0'), 'CH3-', -1)]); assert 'dG' not in r and any('H -1' in n and 'charge -1' in n for n in r['notes']) and any('Different methods' in n for n in r['notes'])
    assert results.redox(-10.0, -10.0 - 5.28 / results.EV) == pytest.approx(1.0) and results.redox(-10.0, -10.0 - 5.28 / results.EV, ref=0.241) == pytest.approx(0.759)
    f = results.R * results.T0 * math.log(10); assert results.pka(0, -results.PROTON / results.KCAL + 5 * f / results.KCAL) == pytest.approx(5) and results.pka(0, 1, (0, 1 - f / results.KCAL, 4.76)) == pytest.approx(5.76)
    w = results.weights([-1.0, -1.0 + results.R * results.T0 * math.log(4) / results.KCAL]); assert w == pytest.approx([0.8, 0.2])


def test_ecd_area():
    pts = results.delta_epsilon([(1, 3.0, 413.3, 22.97)], 0.1, 380, 450, 4001); e = 1239.84198 / np.array([p[0] for p in pts]); y = np.array([p[1] for p in pts]) / e
    assert abs(np.sum((y[1:] + y[:-1]) / 2 * np.diff(e))) == pytest.approx(1, rel=0.01)      # the integral of delta-eps / E gives R back


def test_orbital_surface(tmp_path):
    p = tmp_path / 'homo.cube'; v = cube(p); atoms, o, ax, w = results.cube(str(p)); assert atoms[0][0] == 8 and np.allclose(v, w, atol=1e-5)
    lv = results.level_for(w, 0.8); assert (w[np.abs(w) > lv] ** 2).sum() / (w ** 2).sum() == pytest.approx(0.8, abs=0.01)
    g = np.linspace(-2, 2, 41); X, Y, Z = np.meshgrid(g, g, g, indexing='ij'); t = results.surface(4 - np.sqrt(X ** 2 + Y ** 2 + Z ** 2), 2.5, np.array([-2.0] * 3), np.eye(3) * 0.1)
    area = np.linalg.norm(np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]), axis=1).sum() / 2; assert np.abs(np.linalg.norm(t, axis=2) - 1.5).max() < 0.02 and area == pytest.approx(4 * math.pi * 1.5 ** 2, rel=0.01)
    up, down = results.surface(w, lv, o, ax), results.surface(w, -lv, o, ax); assert up[..., 2].min() > 0 > down[..., 2].max()
    (tmp_path / 'x.cube').write_text('a\nb\n1 2'); pytest.raises(ValueError, results.cube, str(tmp_path / 'x.cube'))


def test_new_presets():
    P = protocols.PRESETS; ts = protocols.steps(protocols.preset('Transition state between two structures (NEB-TS)')); assert [s.name for s in ts] == ['1_neb', '2_ts', '3_irc']
    assert ts[1].copies == [(('1_neb_NEB-TS_converged.xyz', '1_neb.xyz'), 'ts_guess.xyz')] and 'OptTS Freq' in ts[1].text and 'ts_guess.xyz' in ts[1].text and '"ts.hess"' in ts[2].text and 'Product "product.xyz"' in ts[0].text
    c = protocols.preset('Transition state from a scan'); assert protocols.blockers(c); c = dataclasses.replace(c, scan='B 0 1 = 1.5, 3.0, 12'); assert not protocols.blockers(c) and 'B 0 1 = 1.5, 3.0, 12' in protocols.steps(c)[0].text
    assert protocols.blockers(dataclasses.replace(c, scan='D 0 1 = 1.5, 3.0, 12')); s = protocols.steps(protocols.preset('Redox potential')); assert [x.name for x in s] == ['1_xtb_opt', '2_opt', '3_oxidised_opt'] and '* xyzfile 1 2 2_opt.xyz' in s[2].text
    s = protocols.steps(protocols.preset('pKa')); assert '* xyzfile -1 1 base.xyz' in s[2].text; s = protocols.steps(protocols.preset('Orbitals and electron density'), homo=4); assert 'MO("homo.cube", 4, 0)' in s[-1].text and 'MO("lumo+1.cube", 6, 0)' in s[-1].text
    assert 'Opt Freq Raman' in protocols.steps(protocols.preset('IR and Raman spectrum'))[1].text and ' NMR ' in protocols.steps(protocols.preset('NMR shifts'))[-1].text and len(P) == 15


def test_acid_and_homo():
    s = structure.from_smiles('OC(=O)Cc1ccc(O)cc1', 'acid')[0]; structure.build3d(s, n_confs=1); h = s.acid_hydrogens(); assert h[0][1].startswith('carboxylic') and any('phenol' in t for _, t in h)
    t = s.without(h[0][0]).splitlines(); assert int(t[0]) == len(s.xyz) - 1 == len(t) - 2 and s.homo() == s.electrons() // 2 - 1
    i = structure.from_smiles('CI', 'iodide')[0]; structure.build3d(i, n_confs=1); assert i.homo() == (62 - 28) // 2 - 1       # def2 leaves 28 electrons of iodine out


def test_the_run_script_copies(tmp_path):
    import subprocess
    from test_machines import BASH
    if not BASH or not os.path.exists(BASH):
        pytest.skip('needs bash')
    orca = tmp_path / 'orca'; orca.mkdir(); (orca / 'orca').write_text('#!/bin/bash\ns=${1%.inp}; [ $s = 1_neb ] && echo neb > 1_neb.xyz; grep -q ts_guess $1 && cat ts_guess.xyz\n[ $s = 2_ts ] && echo h > 2_ts.hess && echo x > 2_ts.xyz\necho THE OPTIMIZATION HAS CONVERGED; echo "ORCA TERMINATED NORMALLY"\n', newline='\n')
    st = protocols.steps(protocols.preset('Transition state between two structures (NEB-TS)')); d = tmp_path / 'j'; d.mkdir(); s = Settings(); s.orca_dir = '../orca'; s.mpi_dir = ''; s.extra_libs = []
    for x in st:
        (d / f'{x.name}.inp').write_text(x.text, newline='\n')
    (d / 'run.sh').write_text(runner.script(s, st, lock=''), newline='\n'); subprocess.run([BASH, '-c', 'chmod +x ../orca/orca; ORCA=../orca/orca bash run.sh'], cwd=d); log = (d / 'status.log').read_text()
    assert log.rstrip().endswith('DONE') and (d / 'ts_guess.xyz').read_text() == 'neb\n' and (d / 'ts.hess').read_text() == 'h\n'
