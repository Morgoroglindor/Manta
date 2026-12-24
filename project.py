"""
project.py - one file (.khm) for one compound, sample or reaction, shared by Diakris, Xpectra, Kekulex and Spinora: the structure, the data
files (each opened in its own program), the results each program added, and the compound report made from them.

Each program has an identical copy of this file, of project_dialog.py and of project_docx.py (tests/test_project.py checks it). The data files stay where they are:
the project keeps their paths, relative to itself when they are on the same drive, so a folder can be moved or copied whole.
"""
import base64
import datetime
import glob
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import tempfile

EXT = '.khm'
FORMAT = 'khemeia-project'
PROGRAMS = {'Diakris': 'diakris.py', 'Xpectra': 'spectra_viewer.py', 'Kekulex': 'kekulex.py', 'Spinora': 'spinora.py',
            'Manta': 'manta_app.py'}
OTHER = 'Other'
_BY_EXT = {'Diakris': '.lcd .qgd .cdf .mzml .raw .dx .dks .lcvs', 'Kekulex': '.sed .cdxml .cdx .mol .sdf .sd .smi .smiles .xyz',
           'Xpectra': '.dsw .bsw .bsk .fbsw .fdsw .jws .spc .spa .jdx .dpt .xrdml .ras .rasx .uxd .brml .xy .xye .sp .asc .wdf .out .spectrum .pdz .csv .txt .dat .xlsx .spvs',
           'Spinora': '.mnova .fid .spn'}
EXT_PROGRAM = {e: p for p, es in _BY_EXT.items() for e in es.split()}
# the order of an experimental section
ORDER = ['Synthesis', '1H NMR', '13C NMR', '19F NMR', '31P NMR', '2D NMR', 'HRMS', 'MS', 'LC', 'IR', 'UV-vis', 'Fluorescence', 'Purity', 'Calculation', 'Other']
MONO = {'H': 1.00782503207, 'B': 11.0093054, 'C': 12.0, 'N': 14.0030740048, 'O': 15.99491461956, 'F': 18.99840322, 'Na': 22.9897692809, 'Si': 27.9769265325, 'P': 30.97376163,
        'S': 31.972071, 'Cl': 34.96885268, 'K': 38.96370668, 'Fe': 55.9349375, 'Cu': 62.9295975, 'Zn': 63.9291422, 'Se': 79.9165213, 'Br': 78.9183371, 'I': 126.904473, 'Li': 7.01600455}
AVERAGE = {'H': 1.008, 'B': 10.81, 'C': 12.011, 'N': 14.007, 'O': 15.999, 'F': 18.998, 'Na': 22.990, 'Si': 28.085, 'P': 30.974, 'S': 32.06, 'Cl': 35.45, 'K': 39.098, 'Fe': 55.845,
           'Cu': 63.546, 'Zn': 65.38, 'Se': 78.971, 'Br': 79.904, 'I': 126.904, 'Li': 6.94}
ELECTRON = 0.00054857990946


# ------------------------------------------------------------------------------------------------- formulas
def parse_formula(text):
    """({element: count}, charge) of 'C18H16N2O8', 'C24H27N2O13+' or 'C2H3O2-'. ValueError when it is not one."""
    t = (text or '').strip().translate(str.maketrans('₀₁₂₃₄₅₆₇₈₉⁺⁻−', '0123456789+--')); m = re.fullmatch(r'((?:[A-Z][a-z]?\d*)+)(?:(\d*)([+-]))?', t)
    if not m:
        raise ValueError(f'{text!r} is not a molecular formula')
    counts = {}
    for e, n in re.findall(r'([A-Z][a-z]?)(\d*)', m.group(1)):
        if e not in MONO:
            raise ValueError(f'{e}: this element is not in the table')
        counts[e] = counts.get(e, 0) + int(n or 1)
    return counts, 0 if not m.group(3) else int(m.group(2) or 1) * (1 if m.group(3) == '+' else -1)


def masses(formula):
    """[(name, value text)] of a formula: molar mass, exact mass and the common ions."""
    c, q = parse_formula(formula); mono = sum(MONO[e] * n for e, n in c.items()); out = [('Molar mass', f'{sum(AVERAGE[e] * n for e, n in c.items()):.2f} g/mol'), ('Exact mass', f'{mono:.4f}')]
    if q:
        return out + [('m/z', f'{(mono - q * ELECTRON) / abs(q):.4f}')]
    p = MONO['H'] - ELECTRON
    return out + [('[M+H]+', f'{mono + p:.4f}'), ('[M+Na]+', f"{mono + MONO['Na'] - ELECTRON:.4f}"), ('[M-H]-', f'{mono - p:.4f}')]


# ------------------------------------------------------------------------------------------------- the project
class Project:
    def __init__(self, path=''):
        self.path = path; self.data = dict(format=FORMAT, version=1, name='', notes='', structure={}, files=[], results=[]); self._stamp = None

    # ---- reading and writing
    @classmethod
    def load(cls, path):
        p = cls(os.path.abspath(path)); p.reload(); return p

    def reload(self):
        with open(self.path, 'rb') as fh:
            raw = fh.read()
        try:
            d = json.loads(raw.decode('utf-8'))
        except ValueError as e:
            raise ValueError('This file is damaged or is not a project') from e
        if not isinstance(d, dict) or d.get('format') != FORMAT:
            raise ValueError('This is not a project file')
        if d.get('version', 1) > 1:
            raise ValueError('This project was made by a newer version of the programs')
        for k, v in (('name', ''), ('notes', ''), ('structure', {}), ('files', []), ('results', [])):
            if not isinstance(d.get(k), type(v)):
                d[k] = v
        d['files'] = [f for f in d['files'] if isinstance(f, dict) and f.get('path')]; d['results'] = [r for r in d['results'] if isinstance(r, dict)]
        self.data = d; self._stamp = hashlib.md5(raw).hexdigest()

    def changed_on_disk(self):
        """Whether the file now holds something other than what this program last read or wrote.

        It compares the bytes, not the time of the last change: two programs that save within the same tick of the
        file system's clock get the same timestamp, and the second would then overwrite the first without noticing.
        The file is small and update() is about to read it anyway.
        """
        try:
            with open(self.path, 'rb') as fh:
                return hashlib.md5(fh.read()).hexdigest() != self._stamp
        except OSError:
            return False

    def save(self):
        """Written whole beside the file, then put in its place."""
        raw = json.dumps(self.data, ensure_ascii=False, indent=1).encode('utf-8')
        tmp = self.path + '.tmp'
        with open(tmp, 'wb') as fh:
            fh.write(raw)
        os.replace(tmp, self.path); self._stamp = hashlib.md5(raw).hexdigest()

    def update(self, change):
        """change(data) on the newest version of the file: another program may have written to it meanwhile."""
        if self.changed_on_disk():
            self.reload()
        out = change(self.data); self.save(); return out

    # ---- files
    @property
    def folder(self):
        return os.path.dirname(self.path)

    def _store(self, path):
        path = os.path.abspath(path)
        try:
            rel = os.path.relpath(path, self.folder).replace(os.sep, '/')
        except ValueError:                                  # another drive
            rel = ''
        return dict(path=path, rel=rel)

    def resolve(self, f):
        """The file's path now: beside the project first, then where it was. '' when it is in neither place."""
        for p in ((os.path.normpath(os.path.join(self.folder, f['rel'])) if f.get('rel') else ''), f['path']):
            if p and os.path.exists(p):
                return p
        return ''

    def add_files(self, paths):
        """The number added (one already there is left alone)."""
        def go(d):
            have = {os.path.normcase(self.resolve(f) or f['path']) for f in d['files']}; n = 0
            for p in paths:
                q = os.path.normcase(os.path.abspath(p))
                if q not in have:
                    have.add(q); d['files'].append(dict(self._store(p), program=program_for(p), note='')); n += 1
            return n
        return self.update(go)

    # ---- results
    def add_results(self, results):
        """One result for each program, kind and source: a newer one takes the older one's place."""
        now = datetime.datetime.now().isoformat(timespec='seconds')

        def go(d):
            for r in results:
                r = dict(dict(program='', kind='Other', source='', line='', detail='', png=''), **r, time=now); key = (r['program'], r['kind'], r['source'])
                old = next((i for i, o in enumerate(d['results']) if (o.get('program'), o.get('kind'), o.get('source')) == key), None)
                if old is None:
                    d['results'].append(r)
                else:
                    d['results'][old] = r
        self.update(go)

    def ordered(self):
        k = {n: i for i, n in enumerate(ORDER)}
        return sorted(self.data['results'], key=lambda r: k.get(r.get('kind'), len(ORDER)))


def png_text(data):
    return base64.b64encode(data).decode('ascii') if data else ''


# ------------------------------------------------------------------------------------------------- looking inside a project
#: what find() looks through, in the order the hits come back
FIELDS = ('name', 'notes', 'structure', 'files', 'results', 'history')


def _hit(text, *parts):
    """Whether every word of text is somewhere in these parts, which are read as one.

    A result, a file or a line of history is one thing with several fields, so "purity 254" has to find the purity
    measured at 254 nm even though one word is in the kind and the other in the line. Returns the first part that is
    worth showing, so the caller has something to put in the table.
    """
    words = text.lower().split()
    if not words:
        return ''
    whole = ' '.join(str(p or '') for p in parts).lower()
    if not all(w in whole for w in words):
        return ''
    for part in parts:
        if str(part or '').strip():
            return str(part)
    return ''


def find(data, text, fields=FIELDS):
    """Everywhere in one project that mentions text: [(field, what, detail), ...].

    A project ends up holding a lot that is written once and never looked at again - the note on a file, the line a
    program left behind, what somebody wrote in the history two months ago. This looks through all of it at once, so
    the answer to "where did I see that" does not mean opening every tab. The hits say which part they came from, so
    the window that shows them can take you there.

    Only what is readable as words is searched: a structure by its SMILES and formula, a file by its name and note, a
    result by its line and detail. Pictures and snapshots are skipped.
    """
    text = (text or '').strip()
    if not text or not isinstance(data, dict):
        return []
    out = []
    if 'name' in fields and _hit(text, data.get('name')):
        out.append(('name', str(data.get('name')), ''))
    if 'notes' in fields:
        for line in str(data.get('notes') or '').splitlines():
            if _hit(text, line):
                out.append(('notes', line.strip(), ''))
    if 'structure' in fields:
        s = data.get('structure') or {}
        if isinstance(s, dict):
            for k in ('smiles', 'formula', 'name', 'inchi'):
                if _hit(text, s.get(k)):
                    out.append(('structure', str(s.get(k)), k))
    if 'files' in fields:
        for f in data.get('files') or []:
            if not isinstance(f, dict):
                continue
            where = os.path.basename(str(f.get('path') or ''))
            got = _hit(text, where, f.get('note'), f.get('path'), f.get('program'))
            if got:
                out.append(('files', where or got, str(f.get('note') or f.get('program') or '')))
    if 'results' in fields:
        for r in data.get('results') or []:
            if not isinstance(r, dict):
                continue
            got = _hit(text, r.get('line'), r.get('detail'), r.get('kind'), r.get('source'), r.get('program'))
            if got:
                out.append(('results', str(r.get('line') or got),
                            ' / '.join(x for x in (r.get('program'), r.get('kind'), r.get('source')) if x)))
    if 'history' in fields:
        for row in data.get('history') or []:
            if not isinstance(row, dict):
                continue
            got = _hit(text, row.get('what'), row.get('detail'), row.get('program'))
            if got:
                when = ''
                try:
                    when = datetime.datetime.fromtimestamp(float(row.get('when'))).strftime('%Y-%m-%d %H:%M')
                except (TypeError, ValueError):
                    pass
                out.append(('history', str(row.get('what') or got),
                            ' '.join(x for x in (when, str(row.get('program') or '')) if x)))
    return out


def find_in_file(path, text, fields=FIELDS):
    """The same, for a project on disk that is not open: (its name, the hits).

    The name comes back with the hits because a window listing them wants to say which project each came from, and
    the name inside the file reads better than the file's own: "Theobromine", not "theobromine.khm". A file that
    cannot be read as a project is not an error here - a folder of projects may hold anything.
    """
    try:
        p = Project.load(path)
    except (OSError, ValueError):
        return '', []
    name = str(p.data.get('name') or '') or os.path.splitext(os.path.basename(path))[0]
    return name, find(p.data, text, fields)


# ------------------------------------------------------------------------------------------------- which program opens a file
def program_for(path):
    if os.path.isdir(path):
        if os.path.isfile(os.path.join(path, 'job.json')):
            return 'Manta'
        names = set(os.listdir(path))
        if names & {'acqus', 'procpar', 'fid', 'ser'}:
            return 'Spinora'
        if path.lower().rstrip('/\\').endswith(('.d', '.raw')):
            return 'Diakris'
        return 'Spinora' if any(os.path.isfile(os.path.join(path, n, 'acqus')) for n in names) else OTHER
    base = os.path.basename(path).lower()
    if base in ('fid', 'ser', '1r', '2rr', 'acqus'):
        return 'Spinora'
    return EXT_PROGRAM.get(os.path.splitext(base)[1], OTHER)


def job_file(folder, program):
    """The output of a Manta job to open: for Xpectra the last with a spectrum, for Kekulex the last optimised geometry."""
    try:
        with open(os.path.join(folder, 'job.json'), encoding='utf-8') as fh:
            names = [s['name'] for s in json.load(fh).get('steps', [])]
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        names = []
    outs = [p for p in (os.path.join(folder, n + '.out') for n in names) if os.path.isfile(p)] or sorted(glob.glob(os.path.join(folder, '*.out')))
    want = [p for p in outs if ('opt' if program == 'Kekulex' else 'tddft') in os.path.basename(p)]
    return (want or outs or [''])[-1]


def manta_jobs():
    """[(name, folder)] of Manta's jobs (~/orca-jobs, also in the WSL distributions of a Windows PC), newest first."""
    roots = [os.path.expanduser('~/orca-jobs')]
    if sys.platform == 'win32':
        try:
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r'Software\Microsoft\Windows\CurrentVersion\Lxss') as k:
                for i in range(winreg.QueryInfoKey(k)[0]):
                    with winreg.OpenKey(k, winreg.EnumKey(k, i)) as d:
                        roots += glob.glob(rf"\\wsl.localhost\{winreg.QueryValueEx(d, 'DistributionName')[0]}\home\*\orca-jobs")
        except OSError:
            pass
    out = {}                                                # Manta for Windows keeps copies of WSL's jobs: the job itself, read later, wins
    for r in roots:
        for j in glob.glob(os.path.join(r, '*', 'job.json')):
            try:
                with open(j, encoding='utf-8') as fh:
                    d = json.load(fh)
                t, n = float(d.get('created') or 0), str(d.get('name') or ''); out[(t, n) if t else j] = (t, n, os.path.dirname(j))
            except (OSError, ValueError, TypeError, AttributeError):
                continue
    return [(n or os.path.basename(p), p) for _t, n, p in sorted(out.values(), reverse=True)]


def command(program):
    """The command that starts a program: from the source folders when this one runs from source, else the installed one. None: not found."""
    here = os.path.dirname(os.path.abspath(__file__)); exe = program + ('.exe' if sys.platform == 'win32' else '')
    if not getattr(sys, 'frozen', False):
        for root in (os.path.dirname(here), os.path.join(os.path.expanduser('~'), 'Desktop', 'Programs')):
            d = os.path.join(root, program); script = os.path.join(d, PROGRAMS[program])
            for py in (os.path.join(d, '.venv', 'Scripts', 'pythonw.exe'), os.path.join(d, '.venv', 'bin', 'python')):
                if os.path.isfile(script) and os.path.isfile(py):
                    return [py, script]
    app = os.path.dirname(os.path.abspath(sys.executable))
    for d in (os.path.join(os.path.dirname(app), program), os.path.join(os.environ.get('LOCALAPPDATA', ''), 'Programs', program), os.path.join(os.environ.get('ProgramFiles', ''), program)):
        if os.path.isfile(os.path.join(d, exe)):
            return [os.path.join(d, exe)]
    if sys.platform == 'darwin' and os.path.isdir(f'/Applications/{program}.app'):
        return ['open', '-n', '-a', program, '--args']
    return None


def open_with(program, path, project=''):
    """Starts a program with a file. ValueError when it is not installed. project: the .khm it comes from, given in KHEMEIA_PROJECT (Diakris then goes to
    the compound's peak)."""
    c = command(program)
    if c is None:
        raise ValueError(f'{program} was not found on this computer')
    env = {k: v for k, v in os.environ.items() if k not in ('QT_PLUGIN_PATH', 'QT_QPA_PLATFORM_PLUGIN_PATH') and not k.startswith('_PYI')}
    env.pop('KHEMEIA_PROJECT', None); env.update(dict(KHEMEIA_PROJECT=project) if project else {})
    subprocess.Popen(c + ([path] if path else []), cwd=os.path.dirname(c[-1]) if os.path.isabs(c[-1]) else None, env=env)


def smiles_file(p):
    """The project's structure as a file Kekulex opens, in the folder for temporary files."""
    s = p.data['structure'].get('smiles', '')
    if not s:
        raise ValueError('The project has no structure')
    name = re.sub(r'[^\w\- ]', '_', p.data['name'] or 'structure')[:60]; path = os.path.join(tempfile.mkdtemp(prefix='khemeia_'), name + '.smi')
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(f"{s} {p.data['name']}\n")
    return path


# ------------------------------------------------------------------------------------------------- the compound report
def _sub(formula):
    return re.sub(r'(\d*)([+-])$', r'<sup>\1\2</sup>', re.sub(r'(?<=[A-Za-z])(\d+)(?![+-]$)', r'<sub>\1</sub>', html.escape(formula)))


def _line(text):
    """A result's line in HTML: nuclei and ions written properly, J in italics."""
    t = html.escape(text); t = re.sub(r'\b(1H|13C|19F|31P|15N)(?=[ \-{]|$)', lambda m: re.sub(r'^(\d+)', r'<sup>\1</sup>', m.group(1)), t)
    t = re.sub(r'\b(?:CDCl3|CD3OD|D2O|C6D6|CD3CN|CD2Cl2)\b', lambda m: re.sub(r'(\d)', r'<sub>\1</sub>', m.group(0)), t); t = re.sub(r'(?<=[A-Za-z])-d(\d+)\b', r'-<i>d</i><sub>\1</sub>', t)
    t = re.sub(r'\bJ = ', '<i>J</i> = ', t); t = re.sub(r'\[M([^\]]*)\](\d*[+-])', r'[M\1]<sup>\2</sup>', t); return re.sub(r'\bC\d+H\d+[A-Za-z0-9]*', lambda m: _sub(m.group(0)), t).replace('\n', '<br>')


def experimental(p):
    """The experimental paragraph as plain text: name, formula and every result's line, in the usual order."""
    d = p.data; s = d['structure']; out = [' '.join(x for x in (d['name'], f"({s['formula']})" if s.get('formula') else '') if x)]
    out += [r['line'].strip() for r in p.ordered() if r.get('line', '').strip()]
    return '\n'.join(x for x in out if x)


def report_html(p, tr=lambda s: s, images=None):
    """The compound report. images: a dict that receives {name: PNG bytes}; the pictures are named in the HTML."""
    d, s = p.data, p.data['structure']; images = {} if images is None else images; e = html.escape; out = [f"<h1>{e(d['name'] or tr('Compound report'))}</h1>"]
    out.append(f"<p style='color:#666'>{e(tr('Compound report'))} · {datetime.date.today():%Y-%m-%d}</p>")

    def picture(name, data, width):
        try:
            images[name] = base64.b64decode(data); return f"<p><img src='{name}' width='{width}'></p>"
        except (ValueError, TypeError):
            return ''
    if s.get('png'):
        out.append(picture('structure.png', s['png'], 260))
    rows = []
    if s.get('formula'):
        rows.append((tr('Formula'), _sub(s['formula'])))
        try:
            rows += [(tr(n) if not n.startswith('[') else _line(n), v) for n, v in masses(s['formula'])]
        except ValueError:
            pass
    if s.get('smiles'):
        rows.append(('SMILES', e(s['smiles'])))
    if rows:
        out.append("<table cellpadding='3'>" + ''.join(f"<tr><td style='color:#666'>{a}</td><td>{b}</td></tr>" for a, b in rows) + '</table>')
    if d.get('notes'):
        out.append('<p>' + e(d['notes']).replace('\n', '<br>') + '</p>')
    rs = p.ordered(); lines = [r for r in rs if r.get('line', '').strip()]
    if lines:
        out.append(f"<h2>{e(tr('Experimental data'))}</h2>" + ''.join(f"<p>{_line(r['line'].strip())}</p>" for r in lines))
    figs = [r for r in rs if r.get('png') or r.get('detail', '').strip()]
    if figs:
        out.append(f"<h2>{e(tr('Spectra and tables'))}</h2>")
    for i, r in enumerate(figs):
        out.append(f"<h3>{_line(r['kind'])}</h3><p style='color:#666'>{e(r['program'])}{' · ' + e(r['source']) if r.get('source') else ''}</p>")
        if r.get('png'):
            out.append(picture(f'figure{i}.png', r['png'], 600))
        if r.get('detail', '').strip():
            out.append(_detail(r['detail'].strip()))
    if d['files']:
        out.append(f"<h2>{e(tr('Data files'))}</h2><ul>" + ''.join(f"<li>{e(f.get('rel') or f['path'])} ({e(f.get('program') or OTHER)}){': ' + e(f['note']) if f.get('note') else ''}</li>" for f in d['files']) + '</ul>')
    return '<html><body>' + '\n'.join(out) + '</body></html>'


def _detail(text):
    """Tab-separated lines as a table, others as text."""
    lines = text.split('\n')
    if sum('\t' in l for l in lines) >= max(2, len(lines) - 1):
        return "<table border='1' cellspacing='0' cellpadding='3'>" + ''.join('<tr>' + ''.join(f'<td>{html.escape(c)}</td>' for c in l.split('\t')) + '</tr>' for l in lines if l.strip()) + '</table>'
    return '<p>' + html.escape(text).replace('\n', '<br>') + '</p>'
