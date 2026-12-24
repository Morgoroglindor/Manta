"""Checks of the parts without Qt: 3D building, the inputs the presets write, the run script, output parsing."""
import math
import os

import numpy as np

from orcaapp import parse, protocols, runner, settings, structure

CALC = os.path.expanduser('~/calculations/Betalains/BeetBlue/zwitterion')


def test_build3d_charge_and_spin():
    s = structure.from_smiles('O=C/C=C1/C=C(C(=O)[O-])N[C@H](C(=O)[O-])C1', 'dianion')[0]
    structure.build3d(s)
    assert s.charge == -2 and s.mult == 1 and len(s.xyz) == 22 and not s.check_spin()
    s.mult = 2
    assert s.check_spin()


def test_split_fragments():
    assert len(structure.from_smiles('CCO.O', 'mix')) == 2


def test_presets_write_orca7_inputs():
    for name in protocols.PRESETS:
        steps = protocols.steps(protocols.preset(name))
        assert steps, name
        for st in steps:
            first = st.text.splitlines()[0]
            assert first.startswith('!') and ' TDA' not in first   # ORCA 7 refuses TDA on the ! line
            assert '* xyzfile' in st.text


def test_geometry_chain_and_esd():
    steps = protocols.steps(protocols.preset('Vibronic absorption band (ESD)'))
    names = [s.name for s in steps]
    assert names == ['1_xtb_opt', '2_opt', '3_freq', '4_tddft', '5_esd']
    assert '1_xtb_opt.xyz' in steps[1].text and '2_opt.xyz' in steps[4].text
    assert steps[4].before == ['cp 3_freq.hess gs.hess']
    assert 'hyb_gga_xc_b3lyp5' in steps[4].text and 'HessFlag VG' in steps[4].text
    assert 'def2/J def2-TZVPD/C' in steps[3].text              # double hybrid


def test_run_script_restarts_opt_after_segfault():
    s = settings.Settings(system='Linux', orca_dir='/opt/orca', mpi_dir='/usr/bin')
    sh = runner.script(s, protocols.steps(protocols.Calc()))
    assert 'run_step 2_opt 1' in sh and 'run_step 3_tddft 0' in sh and '_restart.xyz' in sh


def test_parse_real_outputs():
    if not os.path.isdir(CALC):
        return
    r = parse.step_result(CALC, '3_tddft_b2plyp')
    assert r['ok'] and abs(r['states'][0][2] - 555.6) < 0.1
    assert parse.step_result(CALC, '4_freq')['imaginary'] == [-35.9]
    vert, e00, top = parse.step_result(CALC, '5_esd')['esd']
    assert vert > top > e00


def test_approximations():
    c = protocols.Calc(ri='RI-JK', grid='DefGrid3', opt_conv='TightOpt', scf_conv='VeryTightSCF', scf_solver='SmartSCF')
    st = protocols.steps(c)
    opt, td = st[1].text.splitlines()[0], st[2].text.splitlines()[0]
    assert all(k in opt for k in ('RIJK def2/JK', 'DefGrid3', 'TightOpt', 'VeryTightSCF', 'SmartSCF'))
    assert 'def2/JK def2-TZVPD/C' in td and 'AutoAux' not in td and 'TightOpt' not in td
    gpu = protocols.Calc(gpu=True, tddft=False)
    assert 'UseGPU true' in protocols.steps(gpu)[1].text and 'RIJK' in protocols.steps(gpu)[1].text
    rs = protocols.Calc(gpu=True, opt_functional='CAM-B3LYP', tddft=False)     # wrong energies on the GPU: CPU
    assert 'UseGPU' not in protocols.steps(rs)[1].text and 'RIJCOSX' in protocols.steps(rs)[1].text


def test_forbidden_combinations():
    B = protocols.blockers
    assert B(protocols.Calc(ri='RI-JK', aux='def2/J'))                      # RI-JK needs /JK
    assert B(protocols.Calc(aux='def2/JK'))                                 # RIJCOSX with a /JK basis
    assert B(protocols.Calc(extra_keywords='RIJK'))                         # RI keyword typed twice
    assert B(protocols.Calc(extra_keywords='DefGrid3'))
    assert B(protocols.Calc(extra_keywords='VeryTightSCF'))
    assert B(protocols.Calc(extra_keywords='D4'))                           # second dispersion
    assert B(protocols.Calc(ri='none (NoRI)', steom=True))
    assert B(protocols.Calc(nprocs=12, maxcore=4000), 15704)                # more than the RAM
    assert B(protocols.Calc(steom=True, nprocs=12, maxcore=1000), 15704)
    assert B(protocols.Calc(gpu=True, opt_functional='CAM-B3LYP', td_functional='wB97X-D3'))
    assert not B(protocols.Calc(), 15704)                                   # the defaults run
    assert not B(protocols.Calc(extra_keywords='TightPNO KDIIS'), 15704)
    st = protocols.steps(protocols.Calc(opt_functional='wB97X-D3'))          # no D3BJ on top of -D3
    assert 'D3BJ' not in st[1].text.splitlines()[0]
    st = protocols.steps(protocols.Calc(ri='none (NoRI)'))                   # the double hybrid still gets /C
    assert 'NoRI def2-TZVPD/C' in st[2].text
    for kw in (dict(aux='AutoAux'), dict(td_basis='ma-def2-TZVP')):          # asked for, or no matching /C set
        c = protocols.Calc(**kw)
        assert 'AutoAux' in protocols.steps(c)[2].text and any('AutoAux' in n for n in protocols.notes(c))
    assert not any('AutoAux' in n for n in protocols.notes(protocols.Calc()))
    assert 'RIJCOSX' in protocols.steps(protocols.Calc(ri='RI-JK', steom=True, tddft=False))[-1].text


def test_open_shell():
    tempo = structure.from_smiles('CC1(C)CCCC(C)(C)N1[O]', 'tempo')[0]
    assert tempo.mult == 2 and tempo.is_open_shell() and 'doublet' in tempo.shell() and 'O' in tempo.shell()
    benz = structure.from_smiles('c1ccccc1', 'benzene')[0]
    assert benz.mult == 1 and 'Closed shell' in benz.shell()
    c = protocols.Calc(mult=2)
    assert all('UKS' in st.text.splitlines()[0] for st in protocols.steps(c)[1:])
    assert 'UKS' not in protocols.steps(protocols.Calc())[1].text
    assert protocols.blockers(protocols.Calc(mult=2, steom=True, tddft=False))      # DLPNO-STEOM: closed shell only
    assert not protocols.blockers(protocols.Calc(mult=2))                          # UKS TDDFT is fine


def test_manual_render():
    from orcaapp import mdview
    h = mdview.to_html('# **2.1 T**\n\n### ℹ **Note**\n\nUse _RIJCOSX_ .\n\n! B3LYP def2-SVP %tddft nroots 5 end * xyz 0 1')
    assert '<h1>2.1 T</h1>' in h and '<i>RIJCOSX</i>.' in h and 'Note' in h and '<pre>' in h
    assert '%tddft\n  nroots 5\nend' in h


def test_manual_audit():
    B, N = protocols.blockers, protocols.notes
    assert B(protocols.Calc(nprocs=12, maxcore=1300), 15704) and not B(protocols.Calc(nprocs=12, maxcore=1000), 15704)
    assert not any('TDA' in n for n in N(protocols.Calc(tda=True)))         # (D) works with TDA too (manual 5.7.10)
    c = protocols.Calc(steom=True, tddft=False)
    assert 'def2-TZVPD def2-TZVPD/C def2/J' in protocols.steps(c)[-1].text
    assert any('ground state only' in n for n in N(c))
    c.solvent = ''
    assert not any('ground state only' in n for n in N(c))


def test_unconverged_optimisation_stops_the_job(tmp_path):
    """Runs the real run.sh with a stand-in for ORCA."""
    import subprocess
    done, conv = 'echo "ORCA TERMINATED NORMALLY"', 'echo "THE OPTIMIZATION HAS CONVERGED"'
    for case, bad, last in (('ok', 'none', 'DONE'), ('dft', '2_opt.inp', 'FAILED 2_opt not converged'),
                            ('xtb', '1_xtb_opt.inp', 'DONE')):
        d = tmp_path / case
        d.mkdir()
        orca = d / 'orca'
        orca.write_text(f'#!/bin/bash\n[ "$1" = {bad} ] || {conv}\n{done}\n')
        orca.chmod(0o755)
        sh = runner.script(settings.Settings(system='Linux', orca_dir=str(d), mpi_dir='/usr/bin'),
                           protocols.steps(protocols.Calc())).replace(runner.QUEUE_LOCK, str(d / 'lock'))
        (d / 'run.sh').write_text(sh)
        subprocess.run(['bash', str(d / 'run.sh')], timeout=20)
        assert (d / 'status.log').read_text().splitlines()[-1].split(' ', 1)[1] == last
        assert (d / '3_tddft.out').exists() == (case != 'dft')


def _fake_job(d, orca_body):
    import subprocess
    orca = d / 'orca'
    orca.write_text('#!/bin/bash\ns=${1%.inp}\necho "$s" >> calls\n' + orca_body)
    orca.chmod(0o755)
    steps = protocols.steps(protocols.Calc(nprocs=4))
    for st in steps:
        (d / (st.name + '.inp')).write_text(st.text)
    (d / 'run.sh').write_text(runner.script(settings.Settings(system='Linux', orca_dir=str(d), mpi_dir='/usr/bin'),
                                            steps).replace(runner.QUEUE_LOCK, str(d / 'lock')))

    def run():
        (d / 'calls').write_text('')
        subprocess.run(['bash', str(d / 'run.sh')], timeout=20)
        return (d / 'calls').read_text().split()
    return run


def test_restart_skips_finished_steps_and_resumes(tmp_path):
    run = _fake_job(tmp_path, """
echo 1 > $s.xyz
[ -e good ] || [ $s != 2_opt ] && echo "THE OPTIMIZATION HAS CONVERGED"
[ $s = 3_tddft ] && [ ! -e better ] && { touch $s.big.tmp.0; echo "some error"; exit 1; }
echo "ORCA TERMINATED NORMALLY"
""")
    assert run() == ['1_xtb_opt', '2_opt']                                  # stops: not converged
    (tmp_path / 'good').touch()
    assert run() == ['2_opt', '3_tddft']                                    # goes on from the last geometry
    assert '2_opt_restart.xyz' in (tmp_path / '2_opt.inp').read_text()
    assert not (tmp_path / '3_tddft.big.tmp.0').exists()                    # scratch files of the failed step
    (tmp_path / 'better').touch()
    assert run() == ['3_tddft'] and (tmp_path / 'status.log').read_text().endswith('DONE\n')
    assert run() == []


def test_clean_scratch_keeps_results(tmp_path):
    for n in ('a.PNO.tmp.0', 'a.V.tmp', 'a.out', 'a.gbw', 'a.tmpl'):
        (tmp_path / n).write_text('x')
    assert runner.clean_scratch(str(tmp_path)) == 2
    assert sorted(os.listdir(tmp_path)) == ['a.gbw', 'a.out', 'a.tmpl']


def test_double_hybrid_tddft_gets_memory():
    st = protocols.steps(protocols.Calc(nprocs=12, maxcore=900), 15704)
    assert 'nprocs 12' in st[1].text and '%maxcore 1500\n%pal nprocs 6 end' in st[2].text
    assert 'nprocs 4' in protocols.steps(protocols.Calc(nprocs=4), 15704)[2].text
    st = protocols.steps(protocols.Calc(nprocs=12, maxcore=900, td_functional='CAM-B3LYP'), 15704)
    assert 'nprocs 12' in st[2].text


def test_epsilon_area_and_match():
    pts = parse.epsilon([(1, 2.5, 495.9, 1.0)], 0.3)
    assert 60000 < max(y for _, y in pts) < 100000              # f = 1 with 0.3 eV width
    cm = [(1e7 / nm, y) for nm, y in pts]
    area = sum((a[0] - b[0]) * (a[1] + b[1]) / 2 for a, b in zip(cm, cm[1:]))
    assert abs(4.319e-9 * area - 1) < 0.01                      # the area gives f back
    states = [(1, 2.6, 477, 0.00001), (2, 4.9, 253, 0.00002), (3, 5.5, 225, 0.3)]
    assert parse.match_state(states, 430)[0] == 1 and parse.match_state(states)[0] == 3
    assert abs(parse.compare([('a', 430.5, 473)])[1] - 0.26) < 0.01


def test_comparison_reads_saved_experiment(tmp_path):
    d = tmp_path / 'j'
    d.mkdir()
    (d / '3_tddft.out').write_text('ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS\n'
                                   '  0-1A  ->  1-1A    2.880000   23228.8   430.5   1.200000000  17.0\n\n'
                                   'ORCA TERMINATED NORMALLY\n')
    runner.write_meta(str(d), {'name': 'j', 'created': 1, 'steps': [{'name': '3_tddft', 'title': 'TDDFT'}]})
    assert runner.comparison(str(tmp_path)) == []
    runner.set_experiment(str(d), 473.0)
    assert runner.comparison(str(tmp_path)) == [('j', 430.5, 473.0, 1.2, 'TDDFT')]


def test_goat_step_feeds_the_optimisation():
    st = protocols.steps(protocols.Calc(conformers=True))
    assert [s.name for s in st] == ['1_goat', '2_opt', '3_tddft']
    assert '1_goat.globalminimum.xyz' in st[1].text and 'FreezeCisTrans true' in st[0].text
    out = """ # Final ensemble info #
 Conformer     Energy     Degen.   % total   % cumul.
        0     0.000\t     1      39.95      39.95
        1     0.345\t     1      22.34      62.29
"""
    assert parse.ensemble(out) == [(0.0, 39.95), (0.345, 22.34)]


def test_edited_input_survives_other_options(monkeypatch):
    import pytest
    monkeypatch.setenv('QT_QPA_PLATFORM', 'offscreen')
    gui = pytest.importorskip('orcaapp.gui')
    app = gui.QtWidgets.QApplication.instance() or gui.QtWidgets.QApplication([])
    w = gui.MainWindow(settings.Settings.load() or settings.Settings())
    w.timer.stop()
    last = w.editors[-1]
    last.setPlainText(last.toPlainText() + '# mine')
    w.opt_conv.setCurrentIndex(1)                               # touches only the optimisation
    assert w.editors[-1].toPlainText().endswith('# mine')
    w.nroots.setValue(w.nroots.value() + 1)                     # touches this input: replaced, and said so
    assert '# mine' not in w.editors[-1].toPlainText() and 'were replaced' in w.stale_label.text()
    w.close()
    del app


def test_open_stereo_is_reported():
    s = structure.build3d(structure.from_smiles('CC=[NH+]C')[0])
    assert 'C2=N3 built as' in s.guessed and '?' not in s.guessed
    assert structure.build3d(s).guessed                                 # still open after building again
    assert structure.build3d(structure.from_smiles('C/C=[NH+]/C')[0]).guessed == ''
    assert ' S' in (t := structure.build3d(structure.from_smiles('CC(N)C(=O)O')[0]).guessed) or ' R' in t
    assert structure.build3d(structure.from_smiles('CCO')[0]).guessed == ''


def test_conjugated_chain_is_built_extended():
    from rdkit.Chem import rdMolTransforms as T
    s = structure.build3d(structure.from_smiles('c1ccccc1/[NH+]=C/C=C1/C=C(C(=O)[O-])N[C@H](C(=O)[O-])C1')[0])
    c = s.mol.GetConformer(s.mol.GetConformers()[0].GetId())
    h = s.mol.GetSubstructMatch(structure.CHAIN)
    x = {i: s.xyz[i][1:] for i in h}
    from rdkit.Geometry import Point3D
    for i, p in x.items():
        c.SetAtomPosition(i, Point3D(*p))
    assert abs(T.GetDihedralDeg(c, *h)) > 175 and 'extended' in s.method
    assert 'extended' not in structure.build3d(structure.from_smiles('CC(=O)NC')[0]).method


def test_shape_notes_find_folded_chain_and_stacking(tmp_path):
    from rdkit.Chem import rdMolTransforms as T
    smi = 'c1ccccc1/[NH+]=C/C=C1/C=C(C(=O)[O-])N[C@H](C(=O)[O-])C1'
    s = structure.build3d(structure.from_smiles(smi)[0])
    f = tmp_path / 'a.xyz'
    f.write_text(s.xyz_text())
    assert structure.shape_notes(smi, str(f)) == []
    c = s.mol.GetConformer(s.mol.GetConformers()[0].GetId())
    for i, a in enumerate(s.xyz):
        c.SetAtomPosition(i, a[1:])
    T.SetDihedralDeg(c, *s.mol.GetSubstructMatch(structure.CHAIN), 10.0)
    s.xyz = structure.coords(s.mol, c.GetId())
    f.write_text(s.xyz_text())
    assert 'folded' in structure.shape_notes(smi, str(f))[0]
    # two benzenes face to face: stacked at 3.4 Å, apart at 5 Å
    ring = [(el, r * math.cos(k * math.pi / 3), r * math.sin(k * math.pi / 3)) for el, r in (('C', 1.39), ('H', 2.48))
            for k in range(6)]
    for gap, stacked in ((3.4, True), (5.0, False)):
        f.write_text('24\n\n' + ''.join(f'{el} {x:.4f} {y:.4f} {z}\n' for z in (0, gap) for el, x, y in ring))
        assert bool(structure.shape_notes('c1ccccc1.c1ccccc1', str(f))) == stacked
    assert structure.shape_notes('', str(f)) == [] and structure.shape_notes('CCO', str(f)) == []


def test_running_time_leaves_out_the_queue(tmp_path, monkeypatch):
    (tmp_path / 'job.json').write_text('{"launcher": "systemd", "unit": "x"}')
    (tmp_path / 'status.log').write_text('100 QUEUED\n1000 START 1_opt\n1060 FAILED cancelled\n'
                                         '2000 QUEUED\n5000 START 1_opt\n5030 OK 1_opt\n5030 DONE\n')
    monkeypatch.setattr(runner, 'alive', lambda *a: False)
    assert runner.status(str(tmp_path)) == ('done', '', 90)


def test_double_bonds_are_held_and_checked(tmp_path):
    smi = 'C/[NH+]=C/C=C1/C=C(C(=O)[O-])N[C@H](C(=O)[O-])C1'
    s = structure.build3d(structure.from_smiles(smi)[0])
    held = structure.double_bonds(s)
    assert len(held) == 2 and held[0][:3] == (0, 1, 2) and held[0][4] == 180            # iminium and exocyclic C=C
    text = protocols.steps(protocols.Calc(conformers=True), 0, held)[0].text
    assert text.count('{D ') == 2 and '{D 0 1 2 3 180 C}' in text
    f = tmp_path / 'a.xyz'
    f.write_text(s.xyz_text())
    assert structure.shape_notes(smi, str(f)) == []
    other = 'C/[NH+]=C/C=C1\\C=C(C(=O)[O-])N[C@H](C(=O)[O-])C1'                          # the exocyclic bond the other way
    assert 'another isomer' in structure.shape_notes(other, str(f))[0]


def test_build_keeps_the_drawn_isomer_of_a_zwitterion(tmp_path):
    smi = '[NH3+]c1ccc(/[NH+]=C/C=C2/C=C(C(=O)[O-])N[C@H](C(=O)[O-])C2)cc1'     # the ammonium pulls at a carboxylate
    f = tmp_path / 'a.xyz'
    f.write_text(structure.build3d(structure.from_smiles(smi)[0]).xyz_text())
    assert structure.shape_notes(smi, str(f)) == []


def test_zwitterion_is_not_folded_by_the_force_field():
    smi = 'O=C([O-])C1=C/C(=C/C=[NH+]/c2ccc([NH3+])cc2)C[C@@H](C(=O)[O-])N1'
    s = structure.build3d(structure.from_smiles(smi, 'pNH3')[0])
    assert s.charge == 0 and 'without electrostatics' in s.method
    m, X = s.mol, np.array([r[1:4] for r in s.xyz], float)
    n = [a.GetIdx() for a in m.GetAtoms() if a.GetSymbol() == 'N' and a.GetTotalNumHs(includeNeighbors=True) == 3]
    o = [a.GetIdx() for a in m.GetAtoms() if a.GetSymbol() == 'O']
    assert len(n) == 1 and min(np.linalg.norm(X[n[0]] - X[j]) for j in o) > 4
    nitro = structure.build3d(structure.from_smiles('O=[N+]([O-])c1ccccc1', 'nitro')[0])
    assert 'without electrostatics' not in nitro.method


# ------------------------------------------------------------------- Manta in the pack: the shared version store
def test_manta_records_its_version_for_the_other_programs(tmp_path, monkeypatch):
    """Feature 18/19: the home window of the other four programs shows which version of Manta last ran."""
    monkeypatch.setenv('KHEMEIA_SHARED', str(tmp_path / 'shared.json'))
    import shared
    import update_all
    import version
    shared.record_version('Manta', version.__version__)
    assert shared.versions()['Manta'] == version.__version__
    rows = update_all.look(fetch=lambda p: dict(version='v9.9.9', url=f'https://github.com/Morgoroglindor/{p}/releases'))
    manta = next(r for r in rows if r['program'] == 'Manta')
    assert manta['state'] == 'newer' and version.__version__ in manta['says']
    assert 'Manta' in update_all.summary(rows)


AMMONIUM_XYZ = """8
methylammonium: a nitrogen with four bonds
N  0.000  0.000  0.000
C  1.480  0.000  0.000
H -0.350  0.930  0.180
H -0.350 -0.640  0.700
H -0.350 -0.290 -0.880
H  1.840  0.520  0.890
H  1.840  0.520 -0.890
H  1.880 -1.010  0.000
"""


def test_an_xyz_with_an_ammonium_nitrogen_is_read(tmp_path):
    """Bonds from distances leave every atom uncharged, and a nitrogen with four bonds then breaks RDKit."""
    from orcaapp import structure
    p = tmp_path / 'nh3.xyz'
    p.write_text(AMMONIUM_XYZ, encoding='utf-8')
    s = structure.load(str(p))[0]
    assert s.smiles() == 'C[NH3+]'                           # it used to raise AtomValenceException
    assert s.formula() == 'CH6N+'


def test_a_structure_rdkit_will_not_take_gives_no_smiles_and_no_crash():
    """Whatever the molecule, smiles() must answer: a job folder is written around it."""
    from rdkit import Chem

    from orcaapp import structure
    s = structure.Structure(name='odd', xyz=[('C', 0.0, 0.0, 0.0)])
    s.mol = Chem.MolFromSmiles('C', sanitize=False)
    bad = Chem.RWMol(Chem.MolFromSmiles('C', sanitize=False))
    for _ in range(5):                                       # carbon with five neighbours: no charge can mend it
        bad.AddAtom(Chem.Atom(9)); bad.AddBond(0, bad.GetNumAtoms() - 1, Chem.BondType.SINGLE)
    s.mol = structure.charge_the_obvious(bad.GetMol())
    assert s.smiles() == ''


def test_a_job_folder_is_not_left_half_written_when_the_structure_cannot_be_described(tmp_path, monkeypatch):
    """prepare() works out the description before it makes the folder."""
    from orcaapp import protocols, runner, settings, structure
    p = tmp_path / 'nh3.xyz'
    p.write_text(AMMONIUM_XYZ, encoding='utf-8')
    s = structure.load(str(p))[0]
    s.charge, s.mult = 1, 1

    os.makedirs(str(tmp_path / 'jobs'), exist_ok=True)
    step = protocols.Step('1_opt', 'Optimisation', '! PBE0 def2-SVP\n* xyzfile 1 1 start.xyz\n', True)
    st = settings.Settings(system='Linux', orca_dir='/opt/orca', mpi_dir='/usr/bin')
    st.jobs_dir = str(tmp_path / 'jobs')
    d = runner.prepare(st, s, [step], 'ammonium')
    import json as _json
    meta = _json.loads(open(os.path.join(d, 'job.json'), encoding='utf-8').read())
    assert meta['smiles'] == 'C[NH3+]' and meta['charge'] == 1
    assert os.path.isfile(os.path.join(d, 'start.xyz'))


BENZENE_XYZ = """12
benzene
C  1.396  0.000  0.000
C  0.698  1.209  0.000
C -0.698  1.209  0.000
C -1.396  0.000  0.000
C -0.698 -1.209  0.000
C  0.698 -1.209  0.000
H  2.479  0.000  0.000
H  1.240  2.147  0.000
H -1.240  2.147  0.000
H -2.479  0.000  0.000
H -1.240 -2.147  0.000
H  1.240 -2.147  0.000
"""


def test_the_smiles_written_down_for_an_xyz_has_its_bond_orders(tmp_path):
    """Connectivity alone makes every bond single, so a job was labelled with radicals instead of a molecule."""
    from orcaapp import structure
    p = tmp_path / 'benzene.xyz'
    p.write_text(BENZENE_XYZ, encoding='utf-8')
    s = structure.load(str(p))[0]
    assert s.smiles() == '[CH]1[CH][CH][CH][CH][CH]1'        # what the distances alone say
    assert s.best_smiles() == 'c1ccccc1'                     # what goes into job.json


def test_the_manual_is_looked_for_outside_the_source_folder(tmp_path, monkeypatch):
    """It is ORCA's document, not ours: Manuals beside the programs, or wherever the setting points."""
    from orcaapp import manual
    places = manual.folders()
    assert any(os.path.join('Manuals', 'orca7-manual', 'sections') in p for p in places)
    assert places[-1].endswith(os.path.join('docs', 'orca7-manual', 'sections'))   # for anyone who keeps it there
    mine = tmp_path / 'my-manual' / 'sections'
    mine.mkdir(parents=True)
    assert manual.find(str(mine.parent)) != os.path.normpath(str(mine))  # named but empty: look in the next place
    (mine / '01_First.md').write_text('# First\n\nRIJCOSX is the default.\n', encoding='utf-8')
    assert manual.find(str(mine.parent)) == os.path.normpath(str(mine))  # the setting wins over everywhere else
    m = manual.Manual(str(mine))
    assert m.available() and m.search('RIJCOSX')[0].title == 'First'


def test_the_manual_is_not_handed_on_with_the_program(monkeypatch):
    """It is ORCA's document: the installer must not carry it, and a copy without it must say where to put one."""
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    bat = open(os.path.join(here, 'BUILD_INSTALLER.bat'), encoding='utf-8', errors='replace').read()
    assert 'orca7-manual' not in bat and 'Manuals' not in bat      # nothing of the manual goes into the build
    assert '--add-data' in bat                                     # the other data files still do

    from orcaapp import manual
    said = manual.where_to_put_it()
    assert 'does not come with' in said and 'Settings' in said
    for place in manual.folders():
        assert place in said                                       # it names every folder it looked in


def test_the_real_manual_is_where_it_was_moved_to():
    """The 129 files were moved to Manuals beside the programs; the program must still find them."""
    from orcaapp import manual
    found = manual.find()
    if not found:
        import pytest
        pytest.skip('no manual on this machine')
    assert 'Manuals' in found and len([f for f in os.listdir(found) if f.endswith('.md')]) > 100
    m = manual.Manual(found)
    assert m.available() and m.search('RIJCOSX')
