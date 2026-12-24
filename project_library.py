"""
project_library.py - every project (.khm, project.py) of the chosen folders as one list that can be searched, and what a project still lacks for a paper.
The same file in Diakris, Xpectra, Kekulex and Spinora (tests/test_library.py checks it); library_dialog.py has the windows.

search(entries, kind, text) -> ([(entry, how it matches)], message). Kinds: name (name, notes and every result), formula, mass (a measured m/z of [M]+,
[M+H]+, [M+Na]+, [M+NH4]+, [M-H]- or the exact mass), nmr (shifts in ppm of 1H or 13C, looked for in the lines of the results), uv (a maximum in nm),
structure (SMILES: the part searched for; needs RDKit, which only Kekulex carries: elsewhere the text itself is compared).

checklist(project) -> [(what, state, remark)], state 'ok' | 'missing' | 'look' | 'optional'. It checks that the data are there and agree with the formula:
the number of H and C, the mass and its error. It does not judge the spectra, and journals differ: read the author guidelines too.
"""
import os
import re

import project as pj

KINDS = ('name', 'formula', 'mass', 'nmr', 'uv', 'structure')
SKIP = {'node_modules', '__pycache__', 'appdata', '$recycle.bin', 'pdata'}
HRMS_PPM = 5.0
IONS = (('exact mass', 0.0, 0), ('[M+H]+', pj.MONO['H'], 1), ('[M+Na]+', pj.MONO['Na'], 1), ('[M+NH4]+', pj.MONO['N'] + 4 * pj.MONO['H'], 1), ('[M-H]-', -pj.MONO['H'], -1))


# ------------------------------------------------------------------------------------------------- finding the projects
def walk(folders, most=20000):
    """The .khm files below the folders, one at a time; None between folders, so that a window can go on meanwhile."""
    todo = [os.path.abspath(f) for f in folders if f]; seen, met = set(), set(); n = 0
    while todo and n < most:
        d = todo.pop(0); k = os.path.normcase(os.path.realpath(d)); n += 1
        if k in seen:
            continue
        seen.add(k)
        try:
            with os.scandir(d) as it:
                items = sorted(it, key=lambda e: e.name.lower())
        except OSError:
            continue
        for e in items:
            try:
                if e.is_dir(follow_symlinks=False):
                    if not e.name.startswith('.') and e.name.lower() not in SKIP and not e.name.lower().endswith(('.d', '.raw')):
                        todo.append(e.path)
                elif e.name.lower().endswith(pj.EXT) and os.path.normcase(e.path) not in met:
                    met.add(os.path.normcase(e.path)); yield e.path
            except OSError:
                continue
        yield None


class Entry:
    def __init__(self, path, project=None):
        self.path = path; self.p = project or pj.Project.load(path); d = self.p.data; s = d['structure']; self.name = str(d['name'] or os.path.splitext(os.path.basename(path))[0])
        self.formula = str(s.get('formula') or ''); self.smiles = str(s.get('smiles') or ''); self.png = s.get('png') or ''; self.kinds = list(dict.fromkeys(str(r.get('kind') or 'Other') for r in self.p.ordered()))
        self.text = '\n'.join([self.name, str(d['notes'] or '')] + [str(r.get(k) or '') for r in d['results'] for k in ('line', 'source')] + [os.path.basename(str(f['path'])) + ' ' + str(f.get('note') or '') for f in d['files']]).lower()
        self.shifts = {n: sorted({x for r in d['results'] if r.get('kind') == n + ' NMR' for x in shifts(str(r.get('line') or ''))}, reverse=True) for n in ('1H', '13C')}
        self.uv = [x for r in d['results'] if r.get('kind') == 'UV-vis' for x in maxima(str(r.get('line') or ''))]
        try:
            c, self.q = pj.parse_formula(self.formula); self.mono = sum(pj.MONO[e] * n for e, n in c.items()); self.counts = c
        except ValueError:
            self.counts, self.q, self.mono = None, 0, None


# ------------------------------------------------------------------------------------------------- reading the lines
def _bare(line):
    """What follows δ, without the parentheses (J values, counts, atoms)."""
    t = line.split('δ', 1)[1] if 'δ' in line else line.split(')', 1)[-1] if re.match(r'\s*\d+[A-Z]', line) else line
    while re.search(r'\([^()]*\)', t):
        t = re.sub(r'\([^()]*\)', ' ', t)
    return t


def shifts(line):
    """The shifts of an NMR line; a multiplet given as a range counts at its middle."""
    t = _bare(line).replace('−', '-').replace('–', '-'); out = []
    for m in re.finditer(r'(?<![\d.])(-?\d+\.\d+)(?:\s*-\s*(\d+\.\d+))?', t):
        a = float(m.group(1)); out.append((a + float(m.group(2))) / 2 if m.group(2) else a)
    return out


def hydrogens(line):
    """The H counted in a 1H line; 0 when it gives none."""
    return sum(int(n) for part in re.findall(r'\(([^()]*(?:\([^()]*\)[^()]*)*)\)', line.split('δ', 1)[-1]) for n in re.findall(r'(?<![\w.])(\d+)\s?H\b(?!z)', part))


def maxima(line):
    return [float(x) for x in re.findall(r'(?<![\d.])(\d{3,4}(?:\.\d+)?)(?![\d.])', line.split(':', 1)[-1].split('(')[0] if ':' in line else line) if 180 <= float(x) <= 3000]


def numbers(text):
    """The numbers of a query. 7,26 is read as 7.26 when no number has a point; a list is separated by spaces, ; or a comma and a space."""
    t = text.strip(); t = re.sub(r',(?=\s)', ' ', t)
    if '.' not in t:
        t = re.sub(r'(?<=\d),(?=\d)', '.', t)
    return [(float(x), len(x.split('.')[1]) if '.' in x else 0) for x in re.findall(r'-?\d+(?:\.\d+)?', t)]


# ------------------------------------------------------------------------------------------------- searching
def _pairs(want, have, tol):
    """How many of want have a partner of their own in have within tol, and their mean distance (greedy, nearest first)."""
    d = sorted((abs(a - b), i, j) for i, a in enumerate(want) for j, b in enumerate(have) if abs(a - b) <= tol); us, them, tot = set(), set(), 0.0
    for x, i, j in d:
        if i not in us and j not in them:
            us.add(i); them.add(j); tot += x
    return len(us), tot / len(us) if us else 0.0


def ions(e):
    """[(name, m/z)] a compound can show; a salt or cation as it is."""
    if e.mono is None:
        return []
    if e.q:
        return [('M' + ('+' if e.q > 0 else '-') * min(abs(e.q), 3), (e.mono - e.q * pj.ELECTRON) / abs(e.q))]
    return [(n, e.mono + d - z * pj.ELECTRON) for n, d, z in IONS]


def search(entries, kind, text):
    text = (text or '').strip(); out = []
    if not text:
        return [(e, '') for e in sorted(entries, key=lambda e: e.name.lower())], ''
    if kind == 'name':
        words = text.lower().split(); out = [(e, '') for e in entries if all(w in e.text or w in e.formula.lower() for w in words)]
        return sorted(out, key=lambda x: (words[0] not in x[0].name.lower(), x[0].name.lower())), ''
    if kind == 'formula':
        try:
            c, _q = pj.parse_formula(text)
        except ValueError as x:
            return [], str(x)
        return [(e, '') for e in entries if e.counts == c], ''
    if kind == 'structure':
        try:
            from rdkit import Chem, RDLogger
        except ImportError:
            return [(e, 'the same') for e in entries if e.smiles == text], 'Only Kekulex can search for a part of a structure. Here the SMILES has to be written the same way.'
        RDLogger.DisableLog('rdApp.*'); q = Chem.MolFromSmiles(text) or Chem.MolFromSmarts(text)
        if q is None:
            return [], 'The structure could not be read.'
        for e in entries:
            m = Chem.MolFromSmiles(e.smiles) if e.smiles else None
            if m is not None and m.HasSubstructMatch(q):
                same = m.GetNumAtoms() == q.GetNumAtoms() and q.HasSubstructMatch(m); stereo = same and Chem.MolToSmiles(m) == Chem.MolToSmiles(q)
                out.append((e, 'the same' if stereo else 'the same atoms and bonds, another stereochemistry or charge' if same else 'contains it'))
        return sorted(out, key=lambda x: (x[1] != 'the same', x[1] == 'contains it', x[0].name.lower())), ''
    ns = numbers(text)
    if not ns:
        return [], 'Type one or more numbers.'
    if kind == 'mass':
        for e in entries:
            hit = []
            for m, dec in ns:
                tol = max(0.5 * 10 ** -dec, m * 10e-6)      # as exact as it was typed, at least 10 ppm
                hit += [(abs(v - m), f'{n} {v:.4f} ({(m - v) / v * 1e6:+.1f} ppm)' if dec >= 3 else f'{n} {v:.4f}') for n, v in ions(e) if abs(v - m) <= tol]
            if hit:
                out.append((min(hit)[0], e, min(hit)[1]))
        return [(e, h) for _d, e, h in sorted(out, key=lambda x: (x[0], x[1].name.lower()))], ''
    if kind == 'uv':
        want = [n for n, _d in ns]
        for e in entries:
            k, d = _pairs(want, e.uv, 6.0)
            if k:
                out.append((-k, d, e))
        return [(e, f'{-k} of {len(want)}, {d:.0f} nm apart') for k, d, e in sorted(out, key=lambda x: (x[0], x[1], x[2].name.lower()))], ''
    want = [n for n, _d in ns]; nuc = '13C' if max(want) > 14.5 else '1H'; tol = 0.6 if nuc == '13C' else 0.06
    for e in entries:
        k, d = _pairs(want, e.shifts[nuc], tol)
        if k >= max(1, 0.6 * len(want)):
            out.append((-k, d, e))
    return [(e, f'{-k} of {len(want)} signals') for k, d, e in sorted(out, key=lambda x: (x[0], x[1], x[2].name.lower()))], ''


# ------------------------------------------------------------------------------------------------- what is missing for a paper
def checklist(p):
    d = p.data; s = d['structure']; e = Entry(p.path or 'x.khm', p); c = e.counts or {}; out = []; by = {}
    for r in d['results']:
        by.setdefault(r.get('kind'), []).append(r)

    def add(what, state, why=''):
        out.append((what, state, why))

    def lines(kind):
        return [str(r.get('line') or '').strip() for r in by.get(kind, []) if str(r.get('line') or '').strip()]
    add('Structure', 'ok' if s.get('smiles') and e.counts else 'missing', '' if s.get('smiles') and e.counts else 'no structure' if not s.get('smiles') else 'no formula: the counts and the mass cannot be checked')
    add('Synthesis', 'ok' if lines('Synthesis') else 'missing', '' if lines('Synthesis') else 'no experimental procedure with amounts and yield')
    for nuc, el in (('1H', 'H'), ('13C', 'C'), ('19F', 'F'), ('31P', 'P')):
        kind = nuc + ' NMR'; ls = lines(kind)
        if el in 'FP' and not c.get(el):
            continue
        if not ls:
            add(kind, 'missing', 'the spectrum is there, its line is not' if by.get(kind) else ''); continue
        why = []
        if nuc == '1H' and c:
            n = max(hydrogens(l) for l in ls)
            if not n:
                why.append('no number of H is given')
            elif n > c.get('H', 0):
                why.append(f"{n} H in the line, {c.get('H', 0)} in the formula")
            elif n < c.get('H', 0):
                why.append(f"{n} H of {c.get('H', 0)}: right only if the others exchange (OH, NH) or are hidden")
        if nuc == '13C' and c:
            n = max(len(shifts(l)) for l in ls)
            if n > c.get('C', 0) and not c.get('F') and not c.get('P'):
                why.append(f"{n} signals for {c.get('C', 0)} C")
            elif n < 0.5 * c.get('C', 0):
                why.append(f"{n} signals for {c.get('C', 0)} C: right only if the molecule is symmetric")
        if not any(r.get('png') for r in by[kind]):
            why.append('no picture of the spectrum')
        add(kind, 'look' if why else 'ok', '; '.join(why))
    ls = lines('HRMS')
    if not ls:
        add('HRMS', 'missing', 'only a low-resolution mass: an elemental analysis can take its place' if by.get('MS') else 'or an elemental analysis')
    else:
        why = []; good = False
        for l in ls:
            m = re.search(r'calcd\.? for (\S+?),?\s+(\d+\.\d+).*?found:?\s+(\d+\.\d+)', l.replace('\n', ' '))
            if not m:
                why.append('the line gives no calculated and found mass'); continue
            calc, found = float(m.group(2)), float(m.group(3)); ppm = (found - calc) / calc * 1e6
            if abs(ppm) > HRMS_PPM:
                why.append(f'the error is {ppm:+.1f} ppm, over {HRMS_PPM:.0f}')
            elif len(m.group(2).split('.')[1]) < 4:
                why.append('fewer than four decimals')
            elif e.mono is not None and not any(abs(v - calc) < 0.002 for _n, v in ions(e)) and not any(abs(v - calc) < 0.002 for v in _others(e)):
                why.append(f'{calc:.4f} is not the mass of a common ion of {e.formula}')
            else:
                good = True
        add('HRMS', 'ok' if good else 'look', '' if good else '; '.join(dict.fromkeys(why)))
    pct = any(re.search(r'\d\s*%', l) for l in lines('Purity') + lines('LC'))
    add('Purity', 'ok' if pct else 'look' if by.get('LC') or by.get('Purity') else 'missing', '' if pct else 'a chromatogram is there, the purity in % is not' if by.get('LC') or by.get('Purity') else 'by LC, qNMR or elemental analysis; needed for tests on organisms')
    for kind, why in (('2D NMR', 'helps when the assignment is discussed'), ('IR', 'asked for by some journals'), ('UV-vis', 'for dyes and pigments')):
        add(kind, 'ok' if by.get(kind) else 'optional', '' if by.get(kind) else why)
    lost = [os.path.basename(str(f['path']).rstrip('/\\')) for f in d['files'] if not p.resolve(f)]
    add('Data files', 'missing' if not d['files'] else 'look' if lost else 'ok', 'none listed: the raw data are asked for more and more' if not d['files'] else 'not found: ' + ', '.join(lost[:4]) + (' …' if len(lost) > 4 else '') if lost else '')
    return out


def _others(e):
    """[M+K]+, [M+2H]2+, [2M+H]+, [M+HCOO]-, [M+Cl]-."""
    x, el, h = e.mono, pj.ELECTRON, pj.MONO['H']
    return [] if e.q else [x + pj.MONO['K'] - el, (x + 2 * h) / 2 - el, 2 * x + h - el, 2 * x + pj.MONO['Na'] - el, x + pj.MONO['C'] + h + 2 * pj.MONO['O'] + el, x + pj.MONO['Cl'] + el]


def lacking(p):
    """The names of what is missing, without the optional ones."""
    return [w for w, s, _why in checklist(p) if s == 'missing']
