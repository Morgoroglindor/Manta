"""parse.py - numbers out of ORCA 7 output: did it finish, final energy, imaginary modes, excited states (TDDFT, the
(D)-corrected double-hybrid table, STEOM), and the ESD spectrum. No Qt here."""
import math
import os
import re

HARTREE_EV = 27.211386
NM_EV = 1239.84198


def read(path):
    try:
        with open(path, encoding='utf-8', errors='replace') as f:
            return f.read()
    except OSError:
        return ''


def terminated(text):
    return 'ORCA TERMINATED NORMALLY' in text


def error_line(text):
    """The first line that says why ORCA stopped, or ''."""
    for pat in (r'INPUT ERROR.*', r'.*Segmentation fault.*', r'ORCA finished by error termination in \w+',
                r'.*not enough memory.*', r'.*\[file .*\]: .*Error.*'):
        m = re.search(pat, text)
        if m:
            return m.group(0).strip()
    return ''


def final_energy(text):
    m = re.findall(r'FINAL SINGLE POINT ENERGY\s+(-?\d+\.\d+)', text)
    return float(m[-1]) if m else None


def opt_converged(text):
    return 'THE OPTIMIZATION HAS CONVERGED' in text


def imaginary(text):
    """Imaginary frequencies (cm-1, negative) of the last frequency table."""
    i = text.rfind('VIBRATIONAL FREQUENCIES')
    if i < 0:
        return None
    block = text[i:i + 20000]
    return [float(x) for x in re.findall(r'^\s*\d+:\s+(-\d+\.\d+) cm\*\*-1\s+\*\*\*imaginary', block, re.M)]


def excitations(text):
    """[(state, eV, nm, f)] from the last absorption table (for a double hybrid that is the (D)-corrected one),
    sorted by energy."""
    i = text.rfind('ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS')
    if i < 0:
        return []
    out = []
    for line in text[i:].splitlines()[1:200]:
        m = re.match(r'\s*\S+\s*->\s*(\d+)-\S+\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)\s+(-?\d+\.\d+)', line)
        if m:
            st, ev, cm, nm, f = m.groups()
            out.append((int(st), float(ev), float(nm), float(f)))
        elif out and not line.strip():
            break
    return sorted(out, key=lambda r: r[1])


def ensemble(text):
    """[(kcal/mol, % population)] of a GOAT conformer search, lowest first."""
    i = text.rfind('# Final ensemble info #')
    if i < 0:
        return []
    return [(float(e), float(p)) for e, p in
            re.findall(r'^\s*\d+\s+(\d+\.\d+)\s+\d+\s+(\d+\.\d+)\s+\d+\.\d+\s*$', text[i:], re.M)]


def steom_active(text):
    """Percentage active character of each STEOM root (the manual counts a root converged at >= 96 %)."""
    return [float(x) for x in re.findall(r'Percentage Active Character\s+(\d+\.\d+)', text)]


def esd_spectrum(path):
    """[(cm-1, intensity)] from an ORCA_ESD .spectrum file."""
    out = []
    for line in read(path).splitlines():
        p = line.split()
        if len(p) >= 2 and re.match(r'^\d', p[0]):
            out.append((float(p[0]), float(p[1])))
    return out


def esd_summary(text, spectrum):
    """(vertical cm-1, 0-0 cm-1, band maximum cm-1) or Nones."""
    vert = re.search(r'STATE\s+1:\s+E=\s+\S+ au\s+\S+ eV\s+(\d+\.\d+) cm', text)
    e00 = re.search(r'0-0 energy difference:\s+(\d+\.\d+)', text)
    top = max(spectrum, key=lambda r: r[1])[0] if spectrum else None
    return (float(vert.group(1)) if vert else None, float(e00.group(1)) if e00 else None, top)


def match_state(states, exp_nm=None, window_ev=0.8):
    """The state to compare with a measured band: the strongest within window_ev of it (else the nearest one), so a weak
    band is not mixed up with a strong one elsewhere. Without a measurement: the strongest of the lowest three."""
    if not states:
        return None
    if not exp_nm:
        return max(states[:3], key=lambda r: r[3])
    e = NM_EV / exp_nm
    near = [r for r in states if abs(r[1] - e) <= window_ev]
    return max(near, key=lambda r: r[3]) if near else min(states, key=lambda r: abs(r[1] - e))


def epsilon(states, width_ev=0.30, lo=200, hi=800, n=600):
    """[(nm, molar absorptivity in L mol-1 cm-1)]: one Gaussian per state whose area is its oscillator strength
    (f = 4.32e-9 x area over cm-1)."""
    fwhm = width_ev * 8065.54
    peak = 2 * math.sqrt(math.log(2) / math.pi) / fwhm / 4.319e-9
    pts = []
    for k in range(n):
        nm = lo + (hi - lo) * k / (n - 1)
        pts.append((nm, sum(f * peak * math.exp(-4 * math.log(2) * ((1e7 / nm - ev * 8065.54) / fwhm) ** 2)
                            for _, ev, _, f in states)))
    return pts


def compare(rows):
    """rows [(name, calculated nm, experimental nm)] -> ([(name, calc, exp, error eV)], mean error, mean |error|)."""
    out = [(n, c, e, NM_EV / c - NM_EV / e) for n, c, e in rows]
    k = len(out) or 1
    return out, sum(r[3] for r in out) / k, sum(abs(r[3]) for r in out) / k


def broaden(states, width_ev=0.25, lo=200, hi=800, n=600):
    """Gaussian-broadened spectrum on a nm grid: [(nm, relative intensity)] from [(state, eV, nm, f)]."""
    pts = []
    s = width_ev / 2.3548
    for k in range(n):
        nm = lo + (hi - lo) * k / (n - 1)
        e = NM_EV / nm
        pts.append((nm, sum(f * math.exp(-0.5 * ((e - ev) / s) ** 2) for _, ev, _, f in states)))
    top = max((v for _, v in pts), default=0) or 1
    return [(nm, v / top) for nm, v in pts]


def s2(text):
    """Last <S**2> expectation value and its ideal S(S+1), or None for closed shell."""
    vals = re.findall(r'Expectation value of <S\*\*2>\s*:\s*([\d.]+)', text)
    ideal = re.findall(r'Ideal value S\*\(S\+1\) for S=[\d.]+\s*:\s*([\d.]+)', text)
    if not vals:
        return None
    return float(vals[-1]), (float(ideal[-1]) if ideal else None)


def step_result(job_dir, step):
    """What one step produced, as a dict for the results table."""
    text = read(os.path.join(job_dir, step + '.out'))
    r = {'step': step, 'ran': bool(text), 'ok': terminated(text), 'error': '' if terminated(text) else error_line(text),
         'energy': final_energy(text), 'imaginary': imaginary(text), 'states': excitations(text),
         'active': steom_active(text), 's2': s2(text), 'ensemble': ensemble(text)}
    if 'opt' in step or step.endswith('_ts'):
        r['converged'] = opt_converged(text)
    spec = os.path.join(job_dir, step + '.spectrum')
    if os.path.exists(spec):
        r['spectrum'] = esd_spectrum(spec)
        r['esd'] = esd_summary(text, r['spectrum'])
    return r
