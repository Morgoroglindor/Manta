"""results.py - what comes after the energy, read from ORCA 7 files: progress of a running job, vibrations (IR, Raman, normal modes),
NMR shieldings, reaction paths, thermochemistry, CD, orbital grids; and what is worked out from several jobs: reaction energies,
redox potentials, pKa, spectra averaged over conformers. No Qt here."""
import math
import os
import re

import numpy as np

from .parse import NM_EV, read

KCAL = 627.509474                                           # kcal/mol in a hartree
EV = 27.211386
R = 0.0019872043                                            # kcal/(mol K)
T0 = 298.15
CONC = R * T0 * math.log(24.4654)                           # 1 atm -> 1 mol/L, for each molecule: +1.89 kcal/mol
SHE = 4.28                                                  # V, absolute potential of the hydrogen electrode in water ...
PROTON = -270.29                                            # kcal/mol, G of H+ in water at 1 mol/L (-6.28 - 265.9 + 1.89), the same scale
BOHR = 0.529177210903
NUM = r'(-?\d+\.\d+(?:[eE][-+]?\d+)?)'


# ---------------------------------------------------------------------------------------------------------------- a job that runs
def progress(text):
    """{'opt': [(cycle, energy)], 'grad': [(cycle, max gradient, its limit)], 'scf': [energy change of every iteration of the last SCF]}"""
    opt, grad = [], []
    parts = re.split(r'GEOMETRY OPTIMIZATION CYCLE\s+(\d+)', text)
    for n, body in zip(parts[1::2], parts[2::2]):
        e = re.search(r'FINAL SINGLE POINT ENERGY\s+' + NUM, body)
        if e:
            opt.append((int(n), float(e.group(1))))
        g = re.search(r'^\s*MAX gradient\s+' + NUM + r'\s+' + NUM + r'\s+(?:YES|NO)', body, re.M)
        if g:
            grad.append((int(n), abs(float(g.group(1))), float(g.group(2))))
    scf = []
    for line in text[max(0, text.rfind('SCF ITERATIONS')):].splitlines() if 'SCF ITERATIONS' in text else []:
        m = re.match(r'\s*(\d+)\s+(-\d+\.\d{6,})\s+' + NUM, line)
        if m:
            scf.append((int(m.group(1)), abs(float(m.group(3)))))
    return {'opt': opt, 'grad': grad, 'scf': scf}


# ---------------------------------------------------------------------------------------------------------------- vibrations
def _table(text, title, columns):
    """Rows 'mode: numbers' of the last table with this title: [(mode, [numbers])]."""
    i = max((m.start() for m in re.finditer(r'^\s*' + title + r'\s*$', text, re.M)), default=-1)
    out = []
    for line in text[i:].splitlines()[1:] if i >= 0 else []:
        m = re.match(r'\s*(\d+):\s+(.*)', line)
        if m:
            v = re.findall(r'-?\d+\.\d+(?:[eE][-+]?\d+)?', m.group(2))
            if len(v) >= columns:
                out.append((int(m.group(1)), [float(x) for x in v]))
        elif out:
            break
    return out


def ir(text):
    """[(mode, cm-1, km/mol)]"""
    return [(k, v[0], v[2]) for k, v in _table(text, 'IR SPECTRUM', 3)]


def raman(text):
    """[(mode, cm-1, activity in A^4/amu)]"""
    return [(k, v[0], v[1]) for k, v in _table(text, 'RAMAN SPECTRUM', 2)]


def _block(text, name):
    m = re.search(r'^\$' + name + r'\s*$(.*?)(?=^\$|\Z)', text, re.M | re.S)
    return m.group(1).strip().splitlines() if m else []


def hess(path):
    """An ORCA .hess file: {'atoms': [(symbol, x, y, z in Angstrom)], 'freq': array, 'modes': array (3N, 3N), one column a mode,
    'ir': [(mode, cm-1, km/mol)], 'raman': [...]}; None when it cannot be read."""
    text = read(path).replace('\r', '')
    at, fr, nm = _block(text, 'atoms'), _block(text, 'vibrational_frequencies'), _block(text, 'normal_modes')
    if not (at and fr and nm):
        return None
    try:
        atoms = []
        for line in at[1:1 + int(at[0])]:
            p = line.split()
            atoms.append((p[0], *(float(x) * BOHR for x in p[-3:])))
        freq = np.array([float(l.split()[1]) for l in fr[1:1 + int(fr[0])]])
        n = int(nm[0].split()[0])
        modes, cols = np.zeros((n, n)), []
        for line in nm[1:]:
            p = line.split()
            if all(re.fullmatch(r'\d+', x) for x in p):
                cols = [int(x) for x in p]
            else:
                modes[int(p[0]), cols] = [float(x) for x in p[1:]]
    except (ValueError, IndexError):
        return None
    if n != 3 * len(atoms) or len(freq) != n:
        return None
    return {'atoms': atoms, 'freq': freq, 'modes': modes}


def frames(h, mode, steps=24, size=0.6):
    """The atoms moving along a mode: [array (N, 3)] of one period; the atom that moves most goes size Angstrom away."""
    x = np.array([a[1:] for a in h['atoms']]); v = h['modes'][:, mode].reshape(-1, 3)
    v = v * size / (np.linalg.norm(v, axis=1).max() or 1)
    return [x + v * math.sin(2 * math.pi * k / steps) for k in range(steps)]


def lorentz(sticks, width, lo, hi, n=1800, scale=1.0):
    """Sticks [(x, height)] as Lorentzian bands of this full width: (x array, y array); scale multiplies the positions."""
    x = np.linspace(lo, hi, n); y = np.zeros(n); w = width / 2
    for c, h in sticks:
        y += h * w * w / ((x - c * scale) ** 2 + w * w)
    return x, y


# ---------------------------------------------------------------------------------------------------------------- NMR, CD
def shieldings(text):
    """[(atom number, symbol, isotropic shielding)] of the last summary"""
    i = text.rfind('CHEMICAL SHIELDING SUMMARY'); out = []
    for line in text[i:].splitlines()[1:] if i >= 0 else []:
        m = re.match(r'\s*(\d+)\s+([A-Z][a-z]?)\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)', line)
        if m:
            out.append((int(m.group(1)), m.group(2), float(m.group(3))))
        elif out:
            break
    return out


def cd(text):
    """[(state, eV, nm, rotatory strength in 1e-40 cgs)], velocity form (it does not depend on the origin), else length."""
    for title in ('CD SPECTRUM VIA TRANSITION VELOCITY DIPOLE MOMENTS', 'CD SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS'):
        i = max((m.start() for m in re.finditer(r'^\s*' + title, text, re.M)), default=-1); out = []
        for line in text[i:].splitlines()[1:200] if i >= 0 else []:
            m = re.match(r'\s*\S+\s*->\s*(\d+)-\S+\s+' + r'\s+'.join([NUM] * 4), line)
            if m:
                out.append((int(m.group(1)), float(m.group(2)), float(m.group(4)), float(m.group(5))))
            elif out and not line.strip():
                break
        if out:
            return sorted(out, key=lambda r: r[1])
    return []


def delta_epsilon(states, width_ev=0.30, lo=200, hi=800, n=600):
    """[(nm, L mol-1 cm-1)]: Gaussians whose area is the rotatory strength (R = 22.97e-40 x integral of delta-eps / E)."""
    s = width_ev / 2.3548; out = []
    for k in range(n):
        nm = lo + (hi - lo) * k / (n - 1); e = NM_EV / nm
        out.append((nm, sum(r * ev / (22.97 * s * math.sqrt(2 * math.pi)) * math.exp(-0.5 * ((e - ev) / s) ** 2) for _, ev, _, r in states)))
    return out


# ---------------------------------------------------------------------------------------------------------------- free energies
def thermo(text):
    """{'E', 'H', 'G' (hartree), 'T'} as far as they are there; E is the last energy."""
    out = {}
    for key, pat in (('E', r'FINAL SINGLE POINT ENERGY\s+'), ('H', r'Total enthalpy\s*\.\.\.\s*'), ('G', r'Final Gibbs free energy\s*\.\.\.\s*')):
        m = re.findall(pat + r'(-?\d+\.\d+)', text)
        if m:
            out[key] = float(m[-1])
    m = re.findall(r'^Temperature\s*\.\.\.\s*(\d+\.\d+)\s*K', text, re.M)
    if m:
        out['T'] = float(m[-1])
    return out


def job_thermo(d, meta):
    """The energies of a finished job: E of its last single point, H and G of its frequencies (corrected to that E when it is of a better
    method on the same geometry); 'method' says which."""
    last, fr = None, None
    for st in meta.get('steps', []):
        text = read(os.path.join(d, st['name'] + '.out'))
        if 'ORCA TERMINATED NORMALLY' not in text or re.search(r'xtb|goat|esd|nmr|scan|neb|irc|orbitals|oxidised|reduced|base', st['name']):
            continue
        t = thermo(text)
        if 'E' in t:
            last = (t['E'], re.sub(r' optimisation.*| frequencies.*| TDDFT.*| single point.*| transition state.*', '', st['title']))
        if 'G' in t:
            fr = (t, last[1])
    if last is None:
        return {}
    out = {'E': last[0], 'method': last[1]}
    if fr:
        shift = last[0] - fr[0]['E']
        out.update(H=fr[0].get('H', fr[0]['G']) + shift, G=fr[0]['G'] + shift, method=last[1] if last[1] == fr[1] else f'{last[1]} // {fr[1]}')
    return out


def formula_counts(f):
    out = {}
    for el, n in re.findall(r'([A-Z][a-z]?)(\d*)', re.sub(r'[+-]\d*$', '', f or '')):
        out[el] = out.get(el, 0) + int(n or 1)
    return out


def reaction(rows, one_molar=True):
    """rows [(coefficient (negative: starting material), thermo dict, formula, charge)] -> dict: dE, dH, dG in kcal/mol, K, notes."""
    out, notes = {}, []
    for k in 'EHG':
        if rows and all(k in t for _, t, _, _ in rows):
            out['d' + k] = KCAL * sum(n * t[k] for n, t, _, _ in rows)
    dn = sum(n for n, *_ in rows)
    if 'dG' in out:
        if one_molar:
            out['dG'] += CONC * dn
        out['K'] = math.exp(max(-700, min(700, -out['dG'] / (R * T0))))
    count = {}
    for n, _, f, q in rows:
        for el, k in formula_counts(f).items():
            count[el] = count.get(el, 0) + n * k
        count['charge'] = count.get('charge', 0) + n * q
    off = [f'{el} {k:+g}' for el, k in count.items() if abs(k) > 1e-9]
    if off:
        notes.append('Not balanced (products minus starting materials): ' + ', '.join(off))
    kinds = {t.get('method') for _, t, _, _ in rows}
    if len(kinds) > 1:
        notes.append('Different methods, so the difference means nothing: ' + '; '.join(sorted(str(k) for k in kinds)))
    if rows and 'dG' not in out:
        notes.append('ΔG needs frequencies in every job.')
    out['notes'] = notes
    return out


def redox(ox, red, n=1, ref=0.0):
    """Potential of ox + n e- -> red in V against the hydrogen electrode (ref: another electrode's potential against it). G in hartree."""
    return -(red - ox) * EV / n - SHE - ref


def pka(acid, base, known=None):
    """pKa from the free energies (hartree) of the acid and its base in water. known (acid G, base G, measured pKa): a similar acid with
    the same method; the difference to it cancels most of the error."""
    f = R * T0 * math.log(10)
    if known:
        return ((base - acid) - (known[1] - known[0])) * KCAL / f + known[2]
    return ((base - acid) * KCAL + PROTON) / f


# ---------------------------------------------------------------------------------------------------------------- conformers
def weights(energies, t=T0):
    """Boltzmann weights from energies in hartree."""
    e = np.asarray(energies, float) * KCAL; w = np.exp(-(e - e.min()) / (R * t)); return w / w.sum()


def average(curves, w):
    """Curves [[(x, y)]] on the same x with weights: [(x, y)]"""
    y = sum(k * np.array([p[1] for p in c]) for k, c in zip(w, curves)); return [(p[0], float(v)) for p, v in zip(curves[0], y)]


def read_xyz(path):
    """[(comment, [(symbol, x, y, z)])] of a file with one or many geometries (.allxyz with > between them too)."""
    lines = [l for l in read(path).splitlines() if l.strip() != '>']; out, i = [], 0
    while i < len(lines):
        try:
            n = int(lines[i].split()[0])
            atoms = [(p[0], float(p[1]), float(p[2]), float(p[3])) for p in (l.split() for l in lines[i + 2:i + 2 + n])]
        except (ValueError, IndexError):
            if lines[i].strip():
                break
            i += 1; continue
        if len(atoms) == n:
            out.append((lines[i + 1].strip(), atoms))
        i += 2 + n
    return out


def comment_energy(c):
    m = re.search(r'-?\d+\.\d{4,}', c); return float(m.group(0)) if m else None


# ---------------------------------------------------------------------------------------------------------------- reaction paths
def path(text):
    """The last path summary of NEB, NEB-TS or IRC: [(label, x, kcal/mol, is it the transition state)]"""
    i = max((m.start() for m in re.finditer(r'PATH SUMMARY', text)), default=-1); out = []
    irc = 'IRC PATH SUMMARY' in text[max(0, i - 10):i + 20]
    for line in text[i:].splitlines()[1:] if i >= 0 else []:
        m = re.match(r'\s*(TS|\d+)\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)\s+(\d+\.\d+)\s+(\d+\.\d+)(?:\s+(-?\d+\.\d+))?(.*)', line)
        if m:
            x = float(m.group(6)) if irc and m.group(6) else float(len(out))
            out.append((m.group(1), x, float(m.group(3)), '<=' in m.group(7)))
        elif len(out) > 1 and line.strip():
            break
    return out


def scan(text):
    """[(coordinate, hartree)] of a relaxed surface scan."""
    i = text.rfind("The Calculated Surface using the 'Actual Energy'"); out = []
    for line in text[i:].splitlines()[1:] if i >= 0 else []:
        m = re.match(r'\s*(-?\d+\.\d+)\s+(-?\d+\.\d+)\s*$', line)
        if m:
            out.append((float(m.group(1)), float(m.group(2))))
        elif out:
            break
    return out


# ---------------------------------------------------------------------------------------------------------------- orbitals
def cube(path):
    """A Gaussian cube: (atoms [(Z, x, y, z in Angstrom)], origin, axes (3, 3) in Angstrom, values (nx, ny, nz)); ValueError when it is not one."""
    with open(path, encoding='utf-8', errors='replace') as f:
        f.readline(); f.readline()
        try:
            p = f.readline().split(); n = int(p[0]); origin = np.array([float(x) for x in p[1:4]]) * BOHR
            ax, shape = [], []
            for _ in range(3):
                p = f.readline().split(); shape.append(abs(int(p[0]))); ax.append([float(x) * BOHR for x in p[1:4]])
            atoms = []
            for _ in range(abs(n)):
                p = f.readline().split(); atoms.append((int(p[0]), *(float(x) * BOHR for x in p[2:5])))
            rest = f.read().split(); size = shape[0] * shape[1] * shape[2]
            if n < 0:                                       # a line with the orbital's number comes first
                rest = rest[1 + int(rest[0]):]
            v = np.array(rest[:size], float).reshape(shape)
        except (ValueError, IndexError) as e:
            raise ValueError(f'{os.path.basename(path)} is not a cube file') from e
    return atoms, origin, np.array(ax), v


_TETS = np.array([[0, 5, 1, 6], [0, 1, 2, 6], [0, 2, 3, 6], [0, 3, 7, 6], [0, 7, 4, 6], [0, 4, 5, 6]])
_CORNER = np.array([[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0], [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1]])


def surface(v, level, origin, axes):
    """Triangles (n, 3, 3) of the surface v = level (level < 0: the negative lobe), by marching tetrahedra."""
    if level < 0:
        v, level = -v, -level
    inside = v > level; c = np.zeros([s - 1 for s in v.shape], int)
    for dx, dy, dz in _CORNER:
        c += inside[dx:v.shape[0] - 1 + dx, dy:v.shape[1] - 1 + dy, dz:v.shape[2] - 1 + dz]
    cells = np.argwhere((c > 0) & (c < 8))
    if not len(cells):
        return np.zeros((0, 3, 3))
    idx = cells[:, None] + _CORNER[None]                    # (cells, 8, 3)
    val = v[idx[..., 0], idx[..., 1], idx[..., 2]]
    P = idx[:, _TETS].reshape(-1, 4, 3).astype(float); V = val[:, _TETS].reshape(-1, 4)
    order = np.argsort(-V, axis=1); P = np.take_along_axis(P, order[..., None], 1); V = np.take_along_axis(V, order, 1); n = (V > level).sum(1)

    def cut(p, w, a, b):
        t = ((w[:, a] - level) / (w[:, a] - w[:, b]))[:, None]; return p[:, a] + t * (p[:, b] - p[:, a])
    out = []
    for k, edges in ((1, [(0, 1), (0, 2), (0, 3)]), (3, [(0, 3), (1, 3), (2, 3)])):
        p, w = P[n == k], V[n == k]; out.append(np.stack([cut(p, w, *e) for e in edges], 1))
    p, w = P[n == 2], V[n == 2]; q = [cut(p, w, *e) for e in ((0, 2), (0, 3), (1, 3), (1, 2))]
    out += [np.stack([q[0], q[1], q[2]], 1), np.stack([q[0], q[2], q[3]], 1)]
    return np.concatenate(out) @ axes + origin


def level_for(v, share=0.9):
    """The contour that holds this share of an orbital (of its square)."""
    s = np.sort((v ** 2).ravel())[::-1]; k = np.searchsorted(np.cumsum(s), share * s.sum()); return float(math.sqrt(s[min(k, len(s) - 1)]))
