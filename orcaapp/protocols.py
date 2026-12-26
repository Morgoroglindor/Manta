"""protocols.py - what to compute, as a chain of ORCA 7 inputs. A Calc says which steps to run (xTB pre-optimisation,
DFT optimisation, frequencies, TDDFT, vibronic band, DLPNO-STEOM-CCSD) and with what; steps() turns it into inputs that
read the geometry the step before them made. ORCA 7 details learned the hard way are built in:
  - TDA goes in the %tddft block (ORCA 7 refuses it on the ! line);
  - double hybrids need a /C basis (ready-made when there is one, else AutoAux); their TDDFT applies a (D) correction;
  - ESD needs the LibXC form of the functional for the excited-state gradient, consumes (renames) the ground-state
    Hessian file it is given, and HessFlag VG is the robust choice (AHAS gave unphysical frequencies with SMD).
No Qt here."""
import re
from dataclasses import dataclass, field, replace

from .settings import RAM_SHARE

SOLVENTS = {                                                # shown name: (ORCA CPCM/SMD name, xTB ALPB name)
    'water': ('water', 'water'), 'methanol': ('methanol', 'methanol'), 'ethanol': ('ethanol', 'ethanol'),
    'acetonitrile': ('acetonitrile', 'acetonitrile'), 'DMSO': ('DMSO', 'dmso'), 'acetone': ('acetone', 'acetone'),
    'chloroform': ('chloroform', 'chcl3'), 'dichloromethane': ('CH2Cl2', 'ch2cl2'), 'THF': ('THF', 'thf'),
    'toluene': ('toluene', 'toluene'), 'hexane': ('hexane', 'hexane'),
}
FUNCTIONALS = ('B3LYP', 'PBE0', 'CAM-B3LYP', 'wB97X-D3', 'wB97X', 'M062X', 'r2SCAN-3c', 'BP86', 'B2PLYP', 'wB2PLYP',
               'SOS-wPBEPP86', 'PBE0-DH')

#: functionals ORCA has no Becke-Johnson damped D3 parameters for. Asking for D3BJ with one of these does not warn and
#: carry on: ORCA stops after the SCF with "Non-parameterized functional used for dispersion correction", so the
#: correction has to become the zero-damped form instead. The Minnesota functionals are the family this applies to.
NO_D3BJ = ('M062X', 'M06', 'M06L', 'M06-L', 'M052X', 'M05', 'MN15', 'MN15L', 'MN15-L', 'M08HX', 'M11', 'M11L')

#: these are fitted on a dense grid and ORCA warns about it; the manual says the same of the Minnesota family (2.11).
#: Nothing here acts on it - blockers() turns Run off, which would be wrong for a combination that works - but it is
#: the list to use if an advisory channel is ever added beside it.
GRID_SENSITIVE = NO_D3BJ
DOUBLE_HYBRIDS = ('B2PLYP', 'WB2PLYP', 'SOS-WPBEPP86', 'PBE0-DH', 'DSD-PBEP86', 'DSD-BLYP', 'PWPB95', 'WB97X-2',
                  'B2GP-PLYP', 'RSX-QIDH')
COMPOSITE = ('R2SCAN-3C', 'B97-3C', 'PBEH-3C', 'HF-3C', 'WB97X-3C')
BASES = ('def2-SVP', 'def2-TZVP', 'def2-TZVPD', 'def2-TZVPP', 'def2-QZVP', 'ma-def2-TZVP', 'aug-cc-pVDZ', 'cc-pVTZ')
LIBXC = {'B3LYP': 'hyb_gga_xc_b3lyp5', 'PBE0': 'hyb_gga_xc_pbeh', 'CAM-B3LYP': 'hyb_gga_xc_cam_b3lyp'}


@dataclass
class Calc:
    charge: int = 0
    mult: int = 1
    nprocs: int = 4
    maxcore: int = 1000
    solvent: str = 'water'                                  # '' = gas phase
    smd: bool = True                                        # SMD (else plain CPCM)
    conformers: bool = False              # GOAT conformer search with xTB before everything else
    xtb_preopt: bool = True
    optimise: bool = True
    freq: bool = False
    tddft: bool = True
    esd: bool = False
    steom: bool = False
    opt_functional: str = 'B3LYP'
    opt_basis: str = 'def2-TZVP'
    dispersion: str = 'D3BJ'                                # '' for none
    td_functional: str = 'B2PLYP'
    td_basis: str = 'def2-TZVPD'
    nroots: int = 5
    tda: bool = False
    steom_basis: str = 'def2-TZVPD'
    extra_keywords: str = ''                                # added to every DFT ! line
    ri: str = 'RIJCOSX'                                     # one of RI_MODES
    aux: str = 'auto'                                       # one of AUX_CHOICES
    grid: str = ''                                          # '' = ORCA's default (DefGrid2), or DefGrid1 / DefGrid3
    scf_conv: str = 'TightSCF'                              # one of SCF_CONV
    opt_conv: str = ''                                      # '' = normal, or LooseOpt / TightOpt / VeryTightOpt
    scf_solver: str = ''                                    # '' = ORCA's default, SmartSCF, or a legacy SlowConv
    raman: bool = False                                     # with the frequencies
    nmr: bool = False                                       # shieldings on the final geometry
    nmr_functional: str = 'PBE0'
    nmr_basis: str = 'pcSseg-2'
    orbitals: bool = False                                  # frontier orbitals and density as grids
    path: str = ''                                          # one of PATHS: how to find a transition state
    scan: str = ''                                          # B 0 1 = 1.5, 3.0, 12
    irc: bool = False
    redox: str = ''                                         # one of REDOX: the molecule with an electron less or more too
    acid: bool = False                                      # the molecule without its most acidic H too
    gpu: bool = False                                       # NVIDIA cuEST (only with RI-JK; wrong for range-separated)


RI_MODES = {             # shown name: (! keywords, what it is) - manual section 2.10
    'RIJCOSX': ('RIJCOSX', 'RI for Coulomb, seminumerical exchange: ORCA\'s default for hybrids'),
    'RIJCOSX + COSX26': ('RIJCOSX COSX26', 'the same with the new, faster COSX implementation of ORCA 7'),
    'RI-JK': ('RIJK', 'RI for Coulomb and exchange: smooth energies, needs a /JK auxiliary basis; the GPU path'),
    'RIJONX': ('RIJONX', 'RI for Coulomb, exact exchange (slower)'),
    'RI-J only (pure DFT)': ('RI', 'RI-J: ORCA\'s default for non-hybrid functionals'),
    'none (NoRI)': ('NoRI', 'exact integrals: slow, for checking RI errors'),
    'ORCA default': ('', 'let ORCA choose'),
}
PATHS = {'': 'none', 'scan': 'Scan of a distance, angle or dihedral', 'neb': 'NEB between this and the product', 'ts': 'From a guess near the transition state'}
REDOX = {'': 'none', 'ox': 'Oxidation (one electron less)', 'red': 'Reduction (one electron more)'}
SCAN = re.compile(r'\s*([BAD])((?:\s+\d+){2,4})\s*=\s*(-?[\d.]+)\s*,\s*(-?[\d.]+)\s*,\s*(\d+)\s*$', re.I)
AUX_CHOICES = ('auto', 'AutoAux', 'def2/J', 'def2/JK', 'none')
# Ready-made /C sets. AutoAux with a diffuse basis turns linearly dependent on larger flat molecules and ORCA stops
# (manual 1.7.8; pentacene/def2-TZVPD), so it is only the fallback for bases that are not listed here.
CORR_AUX = {b.upper(): b + '/C' for b in ('def2-SVP', 'def2-TZVP', 'def2-TZVPP', 'def2-QZVPP', 'def2-SVPD',
                                          'def2-TZVPD', 'def2-TZVPPD', 'def2-QZVPPD')}
CORR_AUX['DEF2-QZVP'] = 'def2-QZVPP/C'
SCF_CONV = ('LooseSCF', 'NormalSCF', 'StrongSCF', 'TightSCF', 'VeryTightSCF', 'ExtremeSCF')
OPT_CONV = ('', 'LooseOpt', 'NormalOpt', 'TightOpt', 'VeryTightOpt')
GRIDS = ('', 'DefGrid1', 'DefGrid2', 'DefGrid3')
SCF_SOLVERS = ('', 'SmartSCF', 'SlowConv', 'VerySlowConv')
RANGE_SEPARATED = ('CAM-B3LYP', 'WB97X', 'WB97X-D3', 'WB97X-D3BJ', 'WB97X-D4', 'WB97M-V', 'LC-BLYP', 'WB2PLYP',
                   'SOS-WPBEPP86', 'WR2SCAN', 'WB97X-V', 'LC-PBE', 'WPBE', 'WPBEPP86')

PRESETS = {                                                 # name: (description, changes to Calc)
    'UV-Vis, recommended (B3LYP opt -> B2PLYP TDDFT)': (
        'xTB pre-optimisation, B3LYP-D3BJ/def2-TZVP optimisation, B2PLYP/def2-TZVPD full TDDFT. Best of the tested '
        'protocols for betalain-type push-pull dyes (about 0.1-0.3 eV too blue).', {}),
    'UV-Vis, fast (B3LYP opt -> CAM-B3LYP TDDFT)': (
        'Cheaper TDDFT with a range-separated hybrid; good for trends, bluer in absolute terms.',
        {'td_functional': 'CAM-B3LYP'}),
    'UV-Vis on the given geometry (TDDFT only)': (
        'No optimisation: TDDFT on the structure as it is (use with a .xyz you trust).',
        {'xtb_preopt': False, 'optimise': False}),
    'Geometry optimisation + frequencies': (
        'xTB, then DFT optimisation and frequencies (checks for imaginary modes, gives thermochemistry).',
        {'freq': True, 'tddft': False}),
    'Single point energy': ('One DFT energy on the given geometry.',
                            {'xtb_preopt': False, 'optimise': False, 'tddft': False}),
    'Vibronic absorption band (ESD)': (
        'Optimisation, frequencies, then ORCA_ESD with a vertical-gradient (VG) model: band shape and the shift '
        'between the band maximum and the vertical excitation. Add the shift to the TDDFT value.',
        {'freq': True, 'esd': True}),
    'IR and Raman spectrum': (
        'Optimisation, then frequencies with IR and Raman intensities. The vibrations can be watched in the results.',
        {'freq': True, 'raman': True, 'tddft': False}),
    'NMR shifts': (
        'Optimisation, then PBE0/pcSseg-2 shieldings (GIAO). The results open in Spinora, which compares them with your spectrum.',
        {'nmr': True, 'tddft': False}),
    'Orbitals and electron density': (
        'Optimisation, then HOMO-1 to LUMO+1 and the density as grids, seen in 3D in the results.', {'orbitals': True, 'tddft': False}),
    'Transition state from a scan': (
        'Moves one distance, angle or dihedral in steps with xTB. The highest point is a guess for the next preset.',
        {'path': 'scan', 'tddft': False, 'optimise': False, 'xtb_preopt': False}),
    'Transition state between two structures (NEB-TS)': (
        'xTB finds the path from this structure to the product; DFT then optimises the transition state, checks its frequencies and follows '
        'it both ways (IRC). Both structures need the same atoms in the same order.',
        {'path': 'neb', 'irc': True, 'freq': True, 'tddft': False, 'optimise': False, 'xtb_preopt': False}),
    'Transition state from a guess': (
        'Optimises to the transition state from a geometry close to it, checks its frequencies and follows it both ways (IRC).',
        {'path': 'ts', 'irc': True, 'freq': True, 'tddft': False, 'optimise': False, 'xtb_preopt': False}),
    'Redox potential': (
        'Optimisation and frequencies of the molecule and of its oxidised or reduced form in the solvent; the potential against the hydrogen '
        'electrode is in the results. Expect errors of 0.1 to 0.3 V.', {'redox': 'ox', 'freq': True, 'tddft': False}),
    'pKa': (
        'Optimisation and frequencies of the acid and its base in water. The absolute value can be several units off; with a similar acid of '
        'known pKa as reference it is much better.', {'acid': True, 'freq': True, 'tddft': False}),
    'DLPNO-STEOM-CCSD excitations': (
        'Coupled-cluster excitation energies on the optimised geometry (hours; needs ~2 GB per core).',
        {'tddft': False, 'steom': True}),
}


def preset(name, **base):
    return replace(Calc(**base), **PRESETS[name][1])


@dataclass
class Step:
    name: str                                               # file stem, e.g. 2_opt
    title: str
    text: str                                               # the ORCA input
    makes_geometry: bool = False                            # an optimisation: name.xyz is the new geometry
    before: list = field(default_factory=list)              # shell lines to run first (in the job folder)
    after_files: list = field(default_factory=list)
    copies: list = field(default_factory=list)              # [(names to try in turn, new name)] before the step


def _is(fun, group):
    return fun.upper() in group


def _solv_block(c):
    if not c.solvent:
        return '', ''
    orca_name = SOLVENTS.get(c.solvent, (c.solvent, c.solvent))[0]
    if c.smd:
        return 'CPCM', f'%cpcm\n  smd true\n  SMDsolvent "{orca_name}"\nend\n'
    return f'CPCM({orca_name})', ''


def dh_tddft_cores(c, ram_mb):
    """(cores, MB per core) for double-hybrid TDDFT. Its (D) step needs more memory per process than an optimisation: a
    45-atom molecule with 12 x 1000 MB was killed on 16 GB of RAM and 6 x 1500 MB went through."""
    if not ram_mb or c.maxcore >= 1500:
        return c.nprocs, c.maxcore
    cores = min(c.nprocs, max(1, int(0.6 * ram_mb // 1500)))
    return (cores, 1500) if cores < c.nprocs else (c.nprocs, c.maxcore)


def _common(c, maxcore=None, method_lines=(), fun='', nprocs=None):
    lines = list(method_lines)
    if fun and gpu_ok(c, fun):
        lines.append('UseGPU true')
    method = '%method\n' + ''.join(f'  {l}\n' for l in lines) + 'end\n' if lines else ''
    return method + f'%maxcore {maxcore or c.maxcore}\n%pal nprocs {nprocs or c.nprocs} end\n'


RI_KEYWORDS = ('RIJCOSX', 'RIJK', 'RI-JK', 'RIJONX', 'NORI', 'COSX26', 'RI', 'NOCOSX')


def dispersion_for(fun, dispersion):
    """The dispersion keyword that this functional will actually accept.

    D3BJ is the right default for nearly everything, but ORCA has no Becke-Johnson parameters for the Minnesota
    functionals and stops the job rather than falling back. Zero damping is what it offers instead, and what its own
    error message asks for, so that is what a request for D3BJ becomes.
    """
    if not dispersion:
        return ''
    if dispersion.upper() in ('D3BJ', 'D3') and _is(fun, NO_D3BJ):
        return 'D3ZERO'
    return dispersion


def has_own_dispersion(fun):
    """wB97X-D3, B97-3c, wB97M-V, r2SCAN-3c...: the dispersion is part of the method."""
    f = fun.upper()
    return any(t in f for t in ('-D2', '-D3', '-D4', '-NL', '3C', 'B97-D', 'WB97X-D', 'WB97M-V', 'WB97X-V')) \
        or f.endswith('-V')


def corr_aux(basis):
    """The ready-made /C set (RI for the MP2 part of double hybrids) for an orbital basis, or '' if none matches."""
    return CORR_AUX.get(basis.strip().upper(), '')


def _ri_words(c, fun, basis):
    """The approximation keywords and the auxiliary basis for one ! line."""
    ri = 'RIJK' if gpu_ok(c, fun) else RI_MODES.get(c.ri, (c.ri, ''))[0]
    words = ri.split()
    fit = 'def2/JK' if 'RIJK' in words else 'def2/J'
    if _is(fun, DOUBLE_HYBRIDS):                            # the MP2 part cannot run without a /C basis
        corr = corr_aux(basis)
        if c.aux == 'AutoAux' or not corr:
            return words + ['AutoAux']
        return words + ([corr] if ri == 'NoRI' else [fit, corr])
    aux = c.aux
    if aux == 'auto':                                       # ORCA adds def2/J by itself
        aux = fit if fit == 'def2/JK' else ''
    if aux and aux != 'none' and ri != 'NoRI':
        words.append(aux)
    return words


def gpu_ok(c, fun):
    return c.gpu and not _is(fun, COMPOSITE) and fun.upper() not in RANGE_SEPARATED


def _dft_line(c, fun, basis, job='', disp=True):
    kw = [job, c.scf_conv]
    if job and 'Opt' in job and c.opt_conv:
        kw.append(c.opt_conv)
    if _is(fun, COMPOSITE):
        kw.append(fun)
    else:
        kw += [fun, basis]
        if c.dispersion and disp and not has_own_dispersion(fun):
            kw.append(dispersion_for(fun, c.dispersion))
        kw += _ri_words(c, fun, basis)
    kw += [c.grid, c.scf_solver]
    if c.mult > 1:
        kw.append('UKS')                                    # open shell: unrestricted Kohn-Sham
    solv, _ = _solv_block(c)
    if solv:
        kw.append(solv)
    if c.extra_keywords:
        kw.append(c.extra_keywords)
    return '! ' + ' '.join(k for k in kw if k) + '\n'


def _geom(c, path):
    return f'* xyzfile {c.charge} {c.mult} {path}\n'


def steps(c, ram_mb=0, double_bonds=(), homo=None, ox_mult=None):
    """The chain of Steps for Calc c. The first reads start.xyz. ram_mb lets memory-hungry steps use fewer cores.
    double_bonds: structure.double_bonds(), held as they are in the conformer search. homo: the number of the highest filled orbital
    (counted from 0). ox_mult: the multiplicity of the oxidised or reduced form."""
    out = []
    geom = 'start.xyz'
    n = 0
    _, block = _solv_block(c)

    def nxt(stem):
        nonlocal n
        n += 1
        return f'{n}_{stem}'

    alpb = f' ALPB({SOLVENTS.get(c.solvent, (c.solvent, c.solvent))[1]})' if c.solvent else ''
    if c.conformers:
        name = nxt('goat')
        # bonds are kept by default, cis/trans only when asked, and FreezeCisTrans misses the half-double bonds of a
        # delocalised cation (it turned an exocyclic C=C of a betaxanthin round), so each drawn one is held as well
        hold = ''.join(f'    {{D {i} {j} {k} {l} {v:.0f} C}}\n' for i, j, k, l, v in double_bonds)
        hold = f'%geom\n  Constraints\n{hold}  end\nend\n' if hold else ''
        text = (f'! GOAT XTB2{alpb}\n%goat\n  FreezeCisTrans true\nend\n{hold}%maxcore {c.maxcore}\n'
                f'%pal nprocs {c.nprocs} end\n' + _geom(c, geom))
        out.append(Step(name, 'conformer search (GOAT, xTB)', text))
        geom = name + '.globalminimum.xyz'
    if c.xtb_preopt and c.optimise and not c.conformers:
        name = nxt('xtb_opt')
        text = f'! XTB2 Opt{alpb}\n%geom maxiter 500 end\n' + _geom(c, geom)
        out.append(Step(name, 'xTB pre-optimisation', text, makes_geometry=True))
        geom = name + '.xyz'
    if c.path:
        name = nxt({'scan': 'scan', 'neb': 'neb'}.get(c.path, 'ts'))
        pal = f'%maxcore {c.maxcore}\n%pal nprocs {c.nprocs} end\n'
        if c.path == 'scan':
            m = SCAN.match(c.scan)
            kind, atoms, a, b, k = m.groups() if m else ('B', ' 0 1', '1.5', '3.0', '12')
            scan_text = f'%geom Scan\n    {kind.upper()} {" ".join(atoms.split())} = {a}, {b}, {k}\n  end\nend\n'
            out.append(Step(name, f'xTB scan of {kind.upper()} {" ".join(atoms.split())}', f'! XTB2 Opt{alpb}\n{scan_text}{pal}' + _geom(c, geom)))
            return out
        copies = []
        if c.path == 'neb':
            out.append(Step(name, 'xTB path to the product (NEB-TS)', f'! XTB2 NEB-TS{alpb}\n%neb\n  Product "product.xyz"\n  PreOpt true\nend\n{pal}' + _geom(c, geom)))
            copies = [((name + '_NEB-TS_converged.xyz', name + '.xyz'), 'ts_guess.xyz')]
            geom = 'ts_guess.xyz'; name = nxt('ts')
        text = _dft_line(c, c.opt_functional, c.opt_basis, 'OptTS Freq Raman' if c.raman else 'OptTS Freq') + '%geom\n  Calc_Hess true\nend\n' + _common(c, fun=c.opt_functional) + block + _geom(c, geom)
        out.append(Step(name, f'{c.opt_functional}/{c.opt_basis} transition state + frequencies', text, makes_geometry=True, copies=copies))
        ts, geom = name, name + '.xyz'
        if c.irc:
            name = nxt('irc')
            text = _dft_line(c, c.opt_functional, c.opt_basis, 'IRC') + '%irc\n  MaxIter 40\n  InitHess Read\n  Hess_Filename "ts.hess"\nend\n' + _common(c, fun=c.opt_functional) + block + _geom(c, geom)
            out.append(Step(name, f'{c.opt_functional}/{c.opt_basis} path down both sides (IRC)', text, copies=[((ts + '.hess',), 'ts.hess')]))
    if c.optimise:
        name = nxt('opt')
        job = 'Opt Freq' + (' Raman' if c.raman else '') if c.freq and not c.esd else 'Opt'
        text = _dft_line(c, c.opt_functional, c.opt_basis, job) + _common(c, fun=c.opt_functional) + block + _geom(c, geom)
        out.append(Step(name, f'{c.opt_functional}/{c.opt_basis} optimisation' + (' + frequencies' if 'Freq' in job
                                                                                 else ''), text, makes_geometry=True))
        geom = name + '.xyz'
        freq_name = name if 'Freq' in job else ''
    else:
        freq_name = ''
    if (c.freq and not freq_name and not c.path) or c.esd:
        if not freq_name:
            name = nxt('freq')
            text = _dft_line(c, c.opt_functional, c.opt_basis, 'Freq Raman' if c.raman else 'Freq') + _common(c, fun=c.opt_functional) + block + _geom(c, geom)
            out.append(Step(name, f'{c.opt_functional}/{c.opt_basis} frequencies', text))
            freq_name = name
    if not c.optimise and not c.tddft and not c.esd and not c.steom and not c.freq and not c.path and not c.nmr and not c.orbitals:
        name = nxt('sp')
        text = _dft_line(c, c.opt_functional, c.opt_basis, '') + _common(c, fun=c.opt_functional) + block + _geom(c, geom)
        out.append(Step(name, f'{c.opt_functional}/{c.opt_basis} single point', text))
    if c.redox or c.acid:                                   # the other form, relaxed in the same solvent with the same method
        o = replace(c, charge=c.charge + (1 if c.redox == 'ox' else -1), mult=c.mult if not c.redox else ox_mult or (2 if c.mult == 1 else c.mult - 1))
        what, start = ('oxidised form', geom) if c.redox == 'ox' else ('reduced form', geom) if c.redox else ('base', 'base.xyz')
        name = nxt({'ox': 'oxidised', 'red': 'reduced'}.get(c.redox, 'base') + '_opt')
        text = _dft_line(o, c.opt_functional, c.opt_basis, 'Opt Freq') + _common(c, fun=c.opt_functional) + block + _geom(o, start)
        out.append(Step(name, f'{c.opt_functional}/{c.opt_basis} optimisation + frequencies, {what}', text, makes_geometry=True))
    if c.nmr:
        # its own name for the changed Calc: `n` is the step counter nxt() adds to, and taking it over made every
        # step after the shieldings (orbitals, TDDFT, ESD, STEOM) stop on Calc + 1
        name = nxt('nmr'); for_nmr = replace(c, aux='AutoAux' if c.aux == 'auto' else c.aux)
        text = _dft_line(for_nmr, c.nmr_functional, c.nmr_basis, 'NMR', disp=False) + _common(c, fun=c.nmr_functional) + block + _geom(c, geom)
        out.append(Step(name, f'{c.nmr_functional}/{c.nmr_basis} NMR shieldings', text))
    if c.orbitals:
        name = nxt('orbitals'); grid = ''.join(f'  dim{k} 60\n' for k in (1, 2, 3))
        if homo is not None:
            grid += ''.join(f'  MO("{f}.cube", {k}, 0);\n' for f, k in (('homo-1', homo - 1), ('homo', homo), ('lumo', homo + 1), ('lumo+1', homo + 2)) if k >= 0)
        grid += '  ElDens("density.cube");\n' + ('  SpinDens("spin.cube");\n' if c.mult > 1 else '')
        text = _dft_line(c, c.opt_functional, c.opt_basis, '') + _common(c, fun=c.opt_functional) + block + f'%plots\n  Format Gaussian_Cube\n{grid}end\n' + _geom(c, geom)
        out.append(Step(name, f'{c.opt_functional}/{c.opt_basis} orbitals and density', text))
    if c.tddft:
        name = nxt('tddft')
        cores, mem = dh_tddft_cores(c, ram_mb) if _is(c.td_functional, DOUBLE_HYBRIDS) else (c.nprocs, c.maxcore)
        td = f'%tddft\n  Nroots {c.nroots}\n  TDA {"true" if c.tda else "false"}\nend\n'
        text = _dft_line(c, c.td_functional, c.td_basis, '', disp=False) + td + _common(c, mem, fun=c.td_functional, nprocs=cores) + block + _geom(c, geom)
        out.append(Step(name, f'{c.td_functional}/{c.td_basis} TDDFT ({c.nroots} states)', text))
    if c.esd:
        name = nxt('esd')
        fun = c.opt_functional
        line = _dft_line(c, fun, c.opt_basis, 'ESD(ABS)')
        method = []
        if fun.upper() in LIBXC:                            # excited-state gradient needs the LibXC functional
            line = line.replace(f' {fun} ', ' ', 1)
            method = [f'Functional {LIBXC[fun.upper()]}']
        esd = ('%tddft\n  Nroots 5\n  IRoot 1\n  TDA false\nend\n'
               '%esd\n  GSHessian "gs.hess"\n  HessFlag VG\n  DoHT false\n  Lines Voigt\n  LineW 50\n'
               '  InLineW 250\nend\n')
        text = line + esd + _common(c, method_lines=method, fun=fun) + block + _geom(c, geom)
        out.append(Step(name, f'{fun} vibronic absorption band (ESD, VG)', text,
                        before=[f'cp {freq_name}.hess gs.hess']))
    if c.steom:
        name = nxt('steom')
        solv = f' CPCM({SOLVENTS.get(c.solvent, (c.solvent,))[0]})' if c.solvent else ''
        nr = max(3, c.nroots if c.nroots < 10 else 4)
        scf = c.scf_conv if c.scf_conv in ('TightSCF', 'VeryTightSCF', 'ExtremeSCF') else 'TightSCF'  # a must for CC
        ri = 'RIJCOSX' if c.ri in ('ORCA default', 'RI-JK', 'RI-J only (pure DFT)') or c.gpu else \
            RI_MODES.get(c.ri, (c.ri,))[0]
        corr = corr_aux(c.steom_basis) or 'def2-TZVP/C'
        text = (f'! STEOM-DLPNO-CCSD {c.steom_basis} {corr} def2/J {ri} {scf} TightPNO{solv}\n'
                f'%tddft\n  nroots {nr}\nend\n'
                f'%mdci\n  nroots {nr}\n  DoRootWise true\n  OThresh 0.005\n  VThresh 0.005\n'
                f'  TCutPNOSingles 1e-11\n  NDAV 400\nend\n' + _common(c, max(c.maxcore, 2000))
                + _geom(c, geom))
        out.append(Step(name, f'DLPNO-STEOM-CCSD/{c.steom_basis} ({nr} states)', text))
    return out


STEP_FLAGS = ('conformers', 'xtb_preopt', 'optimise', 'freq', 'raman', 'nmr', 'orbitals', 'tddft', 'esd', 'steom', 'irc')


def unused(c):
    """{step: why} for the steps that are ticked or not but that this calculation would not run as it stands.

    steps() quietly passed over them - NMR with a scan, Raman without frequencies, IRC with no transition state -
    so a box stayed ticked for nothing, and Raman left ticked under a greyed box kept Run off with no way to untick it.
    The window greys these out with the reason and leaves them out of the calculation.
    """
    out = {}
    if c.path == 'scan':
        for k in STEP_FLAGS:
            if k != 'conformers':
                out[k] = 'A scan is a job of its own: only the conformer search can come before it.'
        return out
    if c.path:
        out['optimise'] = 'A transition state search optimises the structure itself.'
        out['xtb_preopt'] = 'A transition state search starts from the structure as it is.'
    elif c.conformers:
        out['xtb_preopt'] = 'The conformer search already gives an xTB geometry.'
    elif not c.optimise:
        out['xtb_preopt'] = 'The xTB pre-optimisation goes before the DFT optimisation: tick that too.'
    if not c.freq:
        out['raman'] = 'Raman intensities come with the frequencies: tick those too.'
    if c.path not in ('neb', 'ts'):
        out['irc'] = 'The IRC follows a transition state: choose one under Reaction path.'
    return out


def without_unused(c):
    """The calculation with the steps it would not run turned off, as the window sends it."""
    return replace(c, **{k: False for k in unused(c)})


def blockers(c, ram_mb=0):
    """Combinations that ORCA rejects or that give wrong numbers: Run stays off while any is listed."""
    out = []
    if c.path == 'scan' and not SCAN.match(c.scan):
        out.append('Write what to scan as B 0 1 = 1.5, 3.0, 12: a distance (B), angle (A) or dihedral (D), its atoms counted from 0, from, to, number of steps.')
    elif c.path == 'scan' and len(SCAN.match(c.scan).group(2).split()) != 'BAD'.index(c.scan.strip()[0].upper()) + 2:
        out.append('A distance needs 2 atoms, an angle 3, a dihedral 4.')
    if (c.redox or c.acid) and not (c.optimise and c.freq):
        out.append('Redox potentials and pKa need the optimisation and the frequencies.')
    if c.redox and c.acid:
        out.append('Redox potential and pKa: one at a time.')
    if c.acid and c.solvent != 'water':
        out.append('pKa: only in water, the energy of the proton is known there.')
    if c.path and (c.redox or c.acid or c.optimise):
        out.append('A transition state is searched for in a job of its own: turn off the optimisation, redox potential and pKa.')
    if c.raman and not c.freq:
        out.append('Raman needs the frequencies.')
    if c.aux == 'def2/J' and (c.ri == 'RI-JK' or c.gpu):
        out.append('RI-JK with def2/J: RI-JK fits exchange too and needs def2/JK or AutoAux.')
    if c.aux in ('def2/JK',) and c.ri in ('RIJCOSX', 'RIJCOSX + COSX26', 'RI-J only (pure DFT)', 'RIJONX') \
            and not c.gpu:
        out.append(f'{c.ri} with def2/JK: these fit only Coulomb; use def2/J, auto or AutoAux.')
    words = [w.upper() for w in c.extra_keywords.replace(',', ' ').split()]
    clash = [w for w in words if w in RI_KEYWORDS]
    if clash:
        out.append(f'Extra keywords {", ".join(clash)} clash with the Integrals choice: set it under Approximations.')
    for w, what in (('SCF', 'SCF convergence'), ('GRID', 'Grid'), ('OPT', 'optimisation convergence')):
        dup = [x for x in words if x.endswith(w) and x[:-len(w)] in ('LOOSE', 'NORMAL', 'STRONG', 'TIGHT', 'VERYTIGHT',
                                                                     'EXTREME', 'SLOPPY', 'DEF', 'REF')
               or (w == 'GRID' and x.startswith('DEFGRID'))]
        if dup:
            out.append(f'Extra keyword {dup[0]} duplicates the {what} under Approximations: set it there.')
    disp = [x for x in words if x in ('D3BJ', 'D3ZERO', 'D4', 'D3', 'D2', 'NL')]
    if disp and c.dispersion:
        out.append(f'Extra keyword {disp[0]} adds a second dispersion correction to {c.dispersion}.')
    if c.steom and c.mult > 1:
        out.append('DLPNO-STEOM-CCSD is only available for closed-shell molecules (manual, section 5.x STEOM): '
                   'use TDDFT for this open-shell molecule.')
    if c.ri == 'none (NoRI)' and c.steom:
        out.append('DLPNO-STEOM-CCSD is built on RI integrals: NoRI is not possible.')
    if c.gpu and c.opt_functional.upper() in RANGE_SEPARATED and c.td_functional.upper() in RANGE_SEPARATED:
        out.append('GPU with only range-separated functionals: ORCA 7.0 gives wrong energies and no step could use '
                   'the GPU. Turn the GPU off.')
    if ram_mb and c.nprocs * c.maxcore > RAM_SHARE * ram_mb:
        out.append(f'{c.nprocs} cores x {c.maxcore} MB = {c.nprocs * c.maxcore} MB is more than {RAM_SHARE:.0%} of the '
                   f'RAM ({ram_mb} MB), and ORCA can go past its limit (manual 2.5). Use at most '
                   f'{int(ram_mb * RAM_SHARE // c.nprocs)} MB per core.')
    if c.steom and ram_mb and c.nprocs * 2000 > RAM_SHARE * ram_mb:
        out.append(f'DLPNO-STEOM-CCSD needs at least 2000 MB per core: {c.nprocs} cores do not fit in {ram_mb} MB.')
    if c.nroots < 1 and (c.tddft or c.steom):
        out.append('Ask for at least one excited state.')
    return out


def notes(c, ram_mb=0):
    """Advice on a Calc before it runs."""
    out = []
    if c.td_functional.upper() == 'DSD-PBEP86' and c.tddft:
        out.append('ORCA applies DSD-PBEP86\'s (D) correction unscaled in TDDFT: results are unreliable.')
    if c.steom and ram_mb and c.nprocs > max(1, int(0.45 * ram_mb // 2000)):
        out.append('DLPNO-STEOM-CCSD uses at least 2000 MB per core and each process goes well past %maxcore (a '
                   '27-atom dye with 4 cores needed over 13 GB, with 2500 or 3000 MB per core): use '
                   f'{max(1, int(0.45 * ram_mb // 2000))} cores or fewer.')
    if c.steom and c.solvent:
        out.append('DLPNO-STEOM-CCSD: the solvent acts on the ground state only. The excited states get no solvent '
                   'response (ORCA 7 accepts DoSolv here but the energies do not change), so states whose dipole grows '
                   'on excitation come out too blue.')
    if c.steom:
        out.append('The manual recommends at least 8000 MB per core for coupled cluster; with less, ORCA batches the '
                   'work (slower) or stops asking for more MaxCore. Fewer cores with more memory each is safer.')
    rs = [f for f in {c.opt_functional, c.td_functional} if f.upper() in RANGE_SEPARATED]
    if c.gpu and rs:
        out.append(f'GPU with the range-separated {", ".join(rs)}: ORCA 7 gives wrong energies (manual 2.7 and '
                   'our own tests). Turn the GPU off for these.')
    if c.gpu:
        out.append('GPU: only steps with a supported functional use RI-JK on the GPU; composite (3c) and '
                   'range-separated steps stay on the CPU with the integrals chosen above.')
    if c.mult > 1 and (c.tddft or c.optimise):
        out.append('Open shell (UKS): check <S²> in the results; well above S(S+1) '
                   f'= {(c.mult - 1) / 2 * ((c.mult - 1) / 2 + 1):.2f} means spin contamination. Excited states of '
                   'an open-shell molecule are unrestricted TDDFT states, which can be spin contaminated too.')
    if c.esd and c.opt_functional.upper() not in LIBXC:
        out.append(f'ESD with {c.opt_functional}: tested here only with B3LYP, PBE0 and CAM-B3LYP (via LibXC); ORCA may '
                   'stop asking for a LibXC functional (third derivatives).')
    if c.ri == 'RI-J only (pure DFT)' and any(not _is(f, COMPOSITE) and f.upper() not in ('BP86', 'PBE', 'BLYP',
                                              'TPSS', 'R2SCAN', 'B97-D3') for f in (c.opt_functional,)):
        out.append('RI-J only with a hybrid functional: the exchange is then computed exactly (slow). '
                   'RIJCOSX is the usual choice for hybrids.')
    if c.ri == 'none (NoRI)':
        out.append('NoRI: exact integrals, many times slower; the manual does not recommend it except for checks.')
    if c.aux == 'def2/J' and c.ri == 'RI-JK':
        out.append('RI-JK needs an auxiliary basis for exchange too (def2/JK or AutoAux), not def2/J.')
    if c.tddft and _is(c.td_functional, DOUBLE_HYBRIDS) and (c.aux == 'AutoAux' or not corr_aux(c.td_basis)):
        out.append(f'{c.td_functional} with AutoAux: on larger flat molecules with a diffuse basis ORCA can stop with '
                   '"linear dependencies in the auxiliary basis". A def2 basis with auxiliary basis "auto" avoids it.')
    if c.grid == 'DefGrid1' and (c.freq or c.esd):
        out.append('DefGrid1 is a small grid: frequencies and ESD can pick up noise; DefGrid2 or 3 is safer.')
    if c.scf_conv in ('LooseSCF', 'NormalSCF') and (c.freq or c.esd or c.tddft or c.steom):
        out.append(f'{c.scf_conv} is loose for frequencies and excited states: TightSCF is recommended.')
    if c.esd and not c.optimise:
        out.append('ESD needs a true minimum: frequencies on a non-optimised geometry will have imaginary modes.')
    if c.mult > 1 and c.esd:
        out.append('ESD on an open-shell molecule: ORCA can do it with unrestricted TDDFT, but Manta\'s ESD settings '
                   'were tested only on closed-shell dyes.')
    return out
