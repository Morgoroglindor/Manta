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
