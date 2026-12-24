"""
si_paper.py - the supporting information of a whole paper in one Word file: a title page, the contents, the general
methods, then every compound, with the figures and tables numbered S1, S2 … straight through. No Qt here.

    write(path, projects, info, tr=...)     the document
    Info                                    title, authors, where it is being sent, the general methods
    METHODS                                 the paragraphs most papers need, as a starting text you then edit
    contents(projects)                      what the contents page will say

project_docx.py already writes one compound; this adds everything that makes those pages a document on their own: the
front page, the contents, the general methods (instruments, solvents, software), and a numbering that runs through
the whole file. The methods text is a draft with the instruments left as [ ] - the programs know your spectra, not
your laboratory.
"""
import datetime
from dataclasses import dataclass, field

import project as pj
import project_docx as dx
from project_docx import Document, para, runs

METHODS = {
    'General': 'Unless stated otherwise, reagents were used as received from the supplier. Solvents were dried over [ ] '
               'and reactions were followed by thin layer chromatography.',
    'NMR': '¹H and ¹³C NMR spectra were recorded on a [ ] MHz spectrometer at [ ] K. Chemical shifts are given in ppm '
           'against the residual solvent signal, and coupling constants in Hz. Multiplets are reported as s, d, t, q, m; '
           'the assignments follow the numbering of each structure.',
    'Mass spectrometry': 'Mass spectra were recorded on a [ ] instrument with electrospray ionisation in positive mode. '
                         'High-resolution masses are given for the ions stated, with the calculated value beside them.',
    'Chromatography': 'Purity was determined by HPLC on a [ ] column ([ ] × [ ] mm, [ ] µm) at [ ] °C, with a gradient of '
                      '[ ] at [ ] mL/min, with detection at [ ] nm. The purity given is the area of the peak as a '
                      'percentage of the total area.',
    'Spectroscopy': 'UV-vis spectra were recorded on a [ ] spectrophotometer in [ ] at [ ] °C in a 1 cm cell. Fluorescence '
                    'spectra were recorded on a [ ] with excitation at [ ] nm.',
    'Calculations': 'Geometries were optimised with ORCA [ ] at the [ ] level with the [ ] basis set, and confirmed as '
                    'minima by a frequency calculation. Energies include [ ] solvation.',
}


@dataclass
class Info:
    title: str = ''
    authors: str = ''
    affiliation: str = ''
    journal: str = ''
    methods: dict = field(default_factory=lambda: dict(METHODS))
    note: str = ''
    date: str = ''

    def when(self):
        return self.date or datetime.date.today().isoformat()


def contents(projects, start=1):
    """[(number, name, how many numbered figures that compound will have)] - what goes on the contents page.

    The drawing of the structure is not one of them: it stands at the top of the compound's page without a number, as
    project_docx.py writes it."""
    out = []
    for i, p in enumerate(projects, start):
        d = p.data
        figs = sum(1 for r in d.get('results', []) if r.get('png'))
        out.append((i, str(d.get('name') or f'Compound {i}'), figs))
    return out


def write(path, projects, info=None, tr=lambda s: s, language='en-US'):
    """One Word file for the whole paper. Returns (figures, tables, compounds)."""
    info = info or Info()
    d = Document(tr)
    e = pj.html.escape
    d.body.append(para(runs(e(tr('Supporting information'))), 'Title'))
    if info.title:
        d.body.append(para(runs(e(info.title), bold=True)))
    for line in (info.authors, info.affiliation, info.journal):
        if line:
            d.body.append(para(runs(e(line))))
    d.body.append(para(runs(e(info.when()))))
    if info.note:
        d.body.append(para(runs(e(info.note))))
    rows = contents(projects)
    if rows:
        d.body.append(para(runs(e(tr('Contents')), bold=True), 'Heading1'))
        for n, name, figs in rows:
            tail = tr('{n} figures').format(n=figs) if figs != 1 else tr('1 figure')
            d.body.append(para(runs(f'{n}. ') + runs(e(name)) + runs(f'  ({tail})' if figs else '')))
    methods = {k: v for k, v in (info.methods or {}).items() if str(v).strip()}
    if methods:
        d.body.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')
        d.body.append(para(runs(e(tr('General methods')), bold=True), 'Heading1'))
        for k, v in methods.items():
            d.body.append(para(runs(e(tr(k)) + '. ', bold=True) + runs(e(str(v)))))
    for p in projects:
        d.body.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')
        d.compound(p)
    d.save(path, info.title or tr('Supporting information'), language)
    return d.figures, d.tables, len(projects)
