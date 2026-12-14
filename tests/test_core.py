"""Checks of the parts without Qt: 3D building, the inputs the presets write, the run script, output parsing."""
import os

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
    assert 'AutoAux' in steps[3].text                         # double hybrid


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
    assert 'AutoAux' in td and 'def2/JK' not in td and 'TightOpt' not in td     # double hybrid: AutoAux covers /C
    gpu = protocols.Calc(gpu=True, opt_functional='CAM-B3LYP', tddft=False)
    assert 'UseGPU true' in protocols.steps(gpu)[1].text and 'RIJK' in protocols.steps(gpu)[1].text
    assert any('range-separated' in n for n in protocols.notes(gpu))
    assert 'RIJCOSX' in protocols.steps(protocols.Calc(ri='RI-JK', steom=True, tddft=False))[-1].text
