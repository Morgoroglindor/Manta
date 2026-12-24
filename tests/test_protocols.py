"""The ORCA keywords Manta writes: the spellings ORCA 7 accepts, and the dispersion each functional takes."""
from orcaapp import protocols as P

# ------------------------------------------------------------- M06-2X: the keyword, and the dispersion it accepts
def test_the_minnesota_functional_is_spelled_the_way_orca_accepts_it():
    """ORCA 7 stops on 'M06-2X' with UNRECOGNIZED KEYWORD; the accepted spelling has no hyphen (manual 3.3)."""
    assert 'M062X' in P.FUNCTIONALS
    assert 'M06-2X' not in P.FUNCTIONALS


def test_d3bj_becomes_zero_damping_for_a_functional_orca_has_no_bj_parameters_for():
    """With M062X and D3BJ, ORCA stops after the SCF: 'Non-parameterized functional ... Use D3zero instead!'"""
    assert P.dispersion_for('M062X', 'D3BJ') == 'D3ZERO'
    assert P.dispersion_for('m062x', 'D3BJ') == 'D3ZERO', 'the spelling in the list is not the only one'
    assert P.dispersion_for('M062X', 'D3') == 'D3ZERO'


def test_every_other_functional_keeps_the_dispersion_it_was_given():
    for fun in ('B3LYP', 'PBE0', 'CAM-B3LYP', 'BP86', 'B2PLYP'):
        assert P.dispersion_for(fun, 'D3BJ') == 'D3BJ'


def test_a_dispersion_that_was_not_asked_for_is_not_invented():
    assert P.dispersion_for('M062X', '') == ''
    assert P.dispersion_for('B3LYP', '') == ''


def test_d4_is_left_alone_because_nothing_says_it_fails():
    assert P.dispersion_for('M062X', 'D4') == 'D4'


def test_the_input_line_for_m062x_is_one_orca_7_runs():
    c = P.Calc(opt_functional='M062X', opt_basis='def2-SVP')
    line = P._dft_line(c, 'M062X', 'def2-SVP', 'Opt')
    assert 'M062X' in line and 'M06-2X' not in line
    assert 'D3ZERO' in line and 'D3BJ' not in line


def test_the_input_line_for_b3lyp_is_unchanged():
    line = P._dft_line(P.Calc(), 'B3LYP', 'def2-SVP', 'Opt')
    assert 'B3LYP' in line and 'D3BJ' in line


def test_m062x_does_not_turn_the_run_button_off():
    """The substitution is the fix; listing it as a blocker would stop a calculation that now works."""
    assert P.blockers(P.Calc(opt_functional='M062X', opt_basis='def2-SVP')) == []
