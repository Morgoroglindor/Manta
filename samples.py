"""
samples.py - every sample in one list, with its chromatogram, its spectra, its NMR and its calculation side by side.
No Qt here.

    collect(folders, most=...)      [Row] - one row per project (.khm) found below the folders
    Row.cells                       {technique: [files]} - what that sample has, per technique
    missing(row, want)              the techniques a sample still needs
    csv_text(rows, want)            the list as a table
    open_file(path)                 which program opens that file (project.program_for)

A sample is a project: that is what the five programs already share. This window is the one place that answers "do I
have everything for compound 7?", because it reads the projects themselves, not a folder of file names.
"""
import os

import project as pj
import project_library as lib

TECHNIQUES = {
    'Structure': ('Kekulex',),
    'NMR': ('1H NMR', '13C NMR', '19F NMR', '31P NMR', '2D NMR'),
    'LC / MS': ('LC', 'MS', 'HRMS', 'Purity'),
    'UV / IR': ('UV-vis', 'IR', 'Fluorescence'),
    'Calculation': ('Calculation',),
}
DEFAULT_WANTED = ('Structure', 'NMR', 'LC / MS')
PROGRAM_OF = {'Structure': 'Kekulex', 'NMR': 'Spinora', 'LC / MS': 'Diakris', 'UV / IR': 'Xpectra', 'Calculation': 'Manta'}


class Row:
    def __init__(self, path, project=None):
        self.path = path
        self.p = project or pj.Project.load(path)
        d = self.p.data
        self.name = str(d.get('name') or os.path.splitext(os.path.basename(path))[0])
        s = d.get('structure') or {}
        self.formula = str(s.get('formula') or ''); self.smiles = str(s.get('smiles') or '')
        self.kinds = [str(r.get('kind') or '') for r in d.get('results', [])]
        self.files = [str(f.get('path') or '') for f in d.get('files', [])]
        self.cells = {t: [] for t in TECHNIQUES}
        for f in self.files:
            prog = pj.program_for(f)
            for t, who in PROGRAM_OF.items():
                if prog == who:
                    self.cells[t].append(f)
        if self.smiles or s.get('png'):
            self.cells['Structure'].append('(drawing in the project)')
        for t, kinds in TECHNIQUES.items():
            for k in self.kinds:
                if k in kinds and not self.cells[t]:
                    self.cells[t].append('(result in the project)')

    def has(self, technique):
        return bool(self.cells.get(technique))

    def count(self, technique):
        return len([f for f in self.cells.get(technique, []) if not f.startswith('(')])

    def says(self, want=DEFAULT_WANTED):
        gone = missing(self, want)
        return 'complete' if not gone else 'missing ' + ', '.join(gone)


def collect(folders, most=20000, on_step=None):
    """Every project below the folders, as rows. on_step() is called between folders so a window can breathe."""
    rows = []
    for path in lib.walk(folders, most):
        if path is None:
            if on_step:
                on_step()
            continue
        try:
            rows.append(Row(path))
        except (OSError, ValueError):
            continue
    rows.sort(key=lambda r: r.name.lower())
    return rows


def missing(row, want=DEFAULT_WANTED):
    return [t for t in want if not row.has(t)]


def complete(rows, want=DEFAULT_WANTED):
    return [r for r in rows if not missing(r, want)]


def summary(rows, want=DEFAULT_WANTED):
    if not rows:
        return 'No projects were found in these folders.'
    ok = len(complete(rows, want))
    return (f'{len(rows)} samples, {ok} of them complete for {", ".join(want)}. '
            + ('' if ok == len(rows) else f'{len(rows) - ok} still {"needs" if len(rows) - ok == 1 else "need"} something.'))


def csv_text(rows, want=DEFAULT_WANTED):
    import csv
    import io
    buf = io.StringIO()
    w = csv.writer(buf)
    cols = list(TECHNIQUES)
    w.writerow(['Sample', 'Formula'] + cols + ['Still needed', 'Project'])
    for r in rows:
        w.writerow([r.name, r.formula] + [len(r.cells[c]) and (str(r.count(c) or 'yes')) or '' for c in cols]
                   + ['; '.join(missing(r, want)), r.path])
    return buf.getvalue()


def open_file(path, project=''):
    """Open that file in the program it belongs to; returns the program's name.

    ValueError when that program is not installed (project.open_with raises it); '' when no program reads that kind."""
    prog = pj.program_for(path)
    if prog == pj.OTHER:
        return ''
    pj.open_with(prog, path, project)                        # raises ValueError when it is not on this computer
    return prog
