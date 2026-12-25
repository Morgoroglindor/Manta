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


# ------------------------------------------------------- the name a run is known by has to differ between runs
def test_two_runs_of_one_job_get_different_names():
    """Found on Linux: a restart inside the same second reused the name, and the new run read as the old one.

    Twenty thousand in a tight loop is far more than anyone will start, and that is the point: it leaves no doubt
    about the margin. A first attempt with a two-byte tail failed this about one run in three.
    """
    from orcaapp import runner
    names = {runner.new_unit('It is a job') for _ in range(20000)}
    assert len(names) == 20000, 'two starts in quick succession must not share a unit name'


def test_the_name_says_which_job_it_belongs_to():
    from orcaapp import runner
    u = runner.new_unit('It is a job')
    assert u.startswith('manta-') and runner.safe_name('It is a job') in u


def test_the_name_is_usable_as_a_systemd_unit():
    import re
    from orcaapp import runner
    assert re.fullmatch(r'[A-Za-z0-9_.\-]+', runner.new_unit('a/b c:d*e'))


def test_later_runs_sort_after_earlier_ones():
    """The time is still in there, so the names of one job still read in the order they ran."""
    import time
    from orcaapp import runner
    first = runner.new_unit('job')
    time.sleep(0.01)
    assert runner.new_unit('job') > first
