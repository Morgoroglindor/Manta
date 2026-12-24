"""tools.py - what uses several jobs: many calculations at once, reaction energies, redox potentials and pKa, spectra averaged over conformers."""
import csv
import dataclasses
import os
import re

from PyQt6 import QtCore, QtWidgets

from . import parse, protocols, results, runner, structure, theme
from .panels import Plot, fill, row, table

ELECTRODES = {'Hydrogen (SHE)': 0.0, 'Calomel (SCE)': 0.241, 'Ag/AgCl, saturated KCl': 0.197, 'Ferrocene, in acetonitrile': 0.624}


def finished(jobs_dir):
    """[(folder, meta)] of the finished jobs, newest first"""
    return [(d, m) for d in runner.jobs(jobs_dir) if (m := runner.read_meta(d)) and runner.status(d)[0] == 'done']


def files_for(c, mol, product=None, acid_h=None):
    """What the inputs read besides start.xyz; ValueError when something is missing."""
    out = {}
    if c.path == 'neb':
        if product is None:
            raise ValueError('Choose the product structure: NEB goes from this structure to it.')
        if [a[0] for a in product.xyz] != [a[0] for a in mol.xyz]:
            raise ValueError('The product needs the same atoms in the same order as the starting structure. Make it from the same 3D file: '
                             'save the .xyz, move the atoms and save it under another name.')
        out['product.xyz'] = product.xyz_text()
    if c.acid:
        h = acid_h if acid_h is not None else next((i for i, _ in mol.acid_hydrogens()), None)
        if h is None:
            raise ValueError('No acidic hydrogen was found in this structure (it needs bonds: open a drawing or SMILES, not an .xyz).')
        out['base.xyz'] = mol.without(h)
    return out


def steps_for(c, mol, ram):
    other = structure.Structure.lowest_mult(mol.electrons() + (-1 if c.redox == 'ox' else 1)) if c.redox else None
    return protocols.steps(c, ram, structure.double_bonds(mol), homo=mol.homo() if mol.xyz else None, ox_mult=None if c.mult > 2 else other)


class Dialog(QtWidgets.QDialog):
    def __init__(self, win, title, size=(900, 600)):
        super().__init__(win); self.win = win; self.setWindowTitle(title); self.resize(*size); self.lay = QtWidgets.QVBoxLayout(self)

    def text(self, t, name=''):
        l = QtWidgets.QLabel(t); l.setWordWrap(True); l.setObjectName(name); self.lay.addWidget(l); return l


class Batch(Dialog):
    """The calculation of the window for many molecules, many methods or every conformer of a search."""

    def __init__(self, win):
        super().__init__(win, 'Many calculations'); self.mols = []; self.group = ''
        self.text('Runs the calculation set in the main window for every molecule below. With methods filled in, each molecule gets one job for each method.')
        add, smi, conf, rem = (QtWidgets.QPushButton(t) for t in ('Add files…', 'Add SMILES…', 'Add conformers of a job…', 'Remove')); add.clicked.connect(self.add_files); smi.clicked.connect(self.add_smiles); conf.clicked.connect(self.add_conformers); rem.clicked.connect(self.remove)
        self.lay.addWidget(row(add, smi, conf, rem, None)); self.t = table(['Molecule', 'Formula', 'Charge', 'Multiplicity', 'Geometry']); self.lay.addWidget(self.t, 1)
        self.methods = QtWidgets.QLineEdit(); self.methods.setPlaceholderText('one method: as set in the main window.   Several: B3LYP, PBE0, wB97X-D3'); self.which = QtWidgets.QComboBox(); self.which.addItems(['geometry functional', 'excited states functional', 'solvent'])
        self.lay.addWidget(row('Methods', self.methods, 'replace the', self.which)); self.info = self.text('', 'muted'); b = QtWidgets.QDialogButtonBox(); self.go = b.addButton('Run all', b.ButtonRole.AcceptRole); self.go.setObjectName('primary'); b.addButton(b.StandardButton.Cancel)
        b.accepted.connect(self.run); b.rejected.connect(self.reject); self.lay.addWidget(b); self.methods.textChanged.connect(self.show_all); self.show_all()

    def names(self):
        return [m for m in (x.strip() for x in self.methods.text().split(',')) if m] or ['']

    def show_all(self, *_):
        fill(self.t, [(m.name, m.formula(), m.charge, m.mult, m.method or 'will be built') for m in self.mols]); n = len(self.mols) * len(self.names()); self.go.setEnabled(n > 0); self.go.setText(f'Run {n} jobs' if n != 1 else 'Run 1 job')
        self.info.setText('They wait for each other on a single computer; a cluster runs them as its queue allows.')

    def add(self, items):
        self.mols += items; self.show_all()

    def add_files(self):
        paths, _ = QtWidgets.QFileDialog.getOpenFileNames(self, 'Add structures', os.path.expanduser('~'), 'Structures (*.sed *.mol *.sdf *.sd *.smi *.smiles *.xyz);;All files (*)'); bad = []
        for p in paths:
            try:
                self.add(structure.load(p, self.win.s.kekulex_dir))
            except Exception as e:
                bad.append(f'{os.path.basename(p)}: {e}')
        if bad:
            QtWidgets.QMessageBox.warning(self, 'Not read', '\n'.join(bad))

    def add_smiles(self):
        t, ok = QtWidgets.QInputDialog.getMultiLineText(self, 'SMILES', 'One molecule a line: SMILES, then its name if you like'); bad = []
        for k, line in enumerate(l for l in t.splitlines() if l.strip()) if ok else []:
            p = line.split(None, 1)
            try:
                self.add(structure.from_smiles(p[0], p[1].strip() if len(p) > 1 else f'molecule {len(self.mols) + 1}'))
            except ValueError:
                bad.append(line)
        if bad:
            QtWidgets.QMessageBox.warning(self, 'SMILES', 'Not read:\n' + '\n'.join(bad))

    def ensembles(self):
        out = []
        for d, m in finished(self.win.s.jobs_dir):
            for st in m.get('steps', []):
                p = os.path.join(d, st['name'] + '.finalensemble.xyz')
                if os.path.exists(p):
                    out.append((m, p))
        return out

    def add_conformers(self):
        e = self.ensembles()
        if not e:
            QtWidgets.QMessageBox.information(self, 'Conformers', 'No finished job has a conformer search yet. Tick Conformer search (GOAT) in a calculation first.'); return
        name, ok = QtWidgets.QInputDialog.getItem(self, 'Conformers', 'Conformer search', [m['name'] for m, _ in e], 0, False)
        if not ok:
            return
        n, ok = QtWidgets.QInputDialog.getDouble(self, 'Conformers', 'Those within this energy of the lowest (kcal/mol)', 3.0, 0.1, 20, 1)
        if ok:
            m, p = next(x for x in e if x[0]['name'] == name); self.add_ensemble(m, p, n)

    def add_ensemble(self, meta, path, window):
        geos = results.read_xyz(path); es = [results.comment_energy(c) for c, _ in geos]; low = min((e for e in es if e is not None), default=0)
        kept = [g for (_, g), e in zip(geos, es) if e is None or (e - low) * results.KCAL <= window]; self.group = self.group or f'conformers of {meta["name"]}'
        self.add([structure.Structure(name=f'{meta["molecule"]}_conf{k + 1}', xyz=g, charge=meta['charge'], mult=meta['mult'], method=f'conformer {k + 1} of {meta["name"]}') for k, g in enumerate(kept)])

    def remove(self):
        rows = {i.row() for i in self.t.selectedItems()}; self.mols = [m for i, m in enumerate(self.mols) if i not in rows]; self.show_all()

    def run(self):
        c0 = self.win.calc(); m = self.win.ready_machine()
        if m is False:
            return
        ram = self.win.ram(); made, bad = [], []; field = ('opt_functional', 'td_functional', 'solvent')[self.which.currentIndex()]; QtWidgets.QApplication.setOverrideCursor(QtCore.Qt.CursorShape.WaitCursor)
        try:
            for mol in self.mols:
                try:
                    if not mol.xyz:
                        structure.build3d(mol)
                    if mol.check_spin():
                        raise ValueError(mol.check_spin())
                    for name in self.names():
                        c = dataclasses.replace(c0, charge=mol.charge, mult=mol.mult, **({field: name} if name else {})); stop = protocols.blockers(c, ram)
                        if stop:
                            raise ValueError(stop[0])
                        made.append(runner.prepare(self.win.s, mol, steps_for(c, mol, ram), mol.name + (f'_{name}' if name else ''), c, machine=m, files=files_for(c, mol), group=self.group or 'batch'))
                except Exception as e:
                    bad.append(f'{mol.name}: {e}')
        finally:
            QtWidgets.QApplication.restoreOverrideCursor()
        if bad:
            QtWidgets.QMessageBox.warning(self, 'Not everything can run', f'{len(made)} jobs are ready. Left out:\n\n' + '\n'.join(bad))
        self.win.run_all(m, made); self.accept()


class Reaction(Dialog):
    """ΔE, ΔH and ΔG between finished jobs."""

    def __init__(self, win):
        super().__init__(win, 'Reaction energy', (860, 560)); self.text('Give each job its place in the reaction: negative numbers for starting materials, positive for products or the transition state.')
        self.jobs = [(d, m, t) for d, m in finished(win.s.jobs_dir) if (t := results.job_thermo(d, m))]; self.t = table(['Coefficient', 'Job', 'Formula', 'E (Eh)', 'G (Eh)', 'Method']); self.lay.addWidget(self.t, 1)
        fill(self.t, [('', m['name'], f"{m.get('formula', '')}  {m.get('charge', 0):+d}", f"{t['E']:.6f}", f"{t['G']:.6f}" if 'G' in t else 'no frequencies', t['method']) for _, m, t in self.jobs]); self.spins = []
        for i in range(len(self.jobs)):
            s = QtWidgets.QDoubleSpinBox(); s.setRange(-20, 20); s.setDecimals(1); s.valueChanged.connect(self.work); self.t.setCellWidget(i, 0, s); self.spins.append(s)
        self.t.setColumnWidth(0, 110); self.sol = QtWidgets.QCheckBox('Free energies for solutions of 1 mol/L (otherwise gases at 1 atm)'); self.sol.setChecked(True); self.sol.toggled.connect(self.work); self.lay.addWidget(self.sol); self.out = self.text(''); self.out.setTextInteractionFlags(QtCore.Qt.TextInteractionFlag.TextSelectableByMouse); self.work()

    def work(self, *_):
        rows = [(s.value(), t, m.get('formula', ''), m.get('charge', 0)) for s, (_, m, t) in zip(self.spins, self.jobs) if s.value()]
        if not rows:
            self.out.setText('No finished job with an energy yet.' if not self.jobs else ''); self.r = {}; return
        r = self.r = results.reaction(rows, self.sol.isChecked()); parts = [f'<b>Δ{k} = {r["d" + k]:.1f} kcal/mol</b> ({r["d" + k] * 4.184:.0f} kJ/mol)' for k in 'EHG' if 'd' + k in r]
        if 'K' in r:
            parts.append(f'K = {r["K"]:.2g} at 25 °C')
        self.out.setText('<br>'.join(parts + [f'<span style="color:{theme.RED}">{n}</span>' for n in r['notes']]))


def redox_pka(jobs_dir):
    """[dict: job, kind 'redox' or 'pka', first and second G]: finished jobs with the free energies of both forms."""
    out = []
    for d, m in finished(jobs_dir):
        g = {st['name'].split('_', 1)[1]: results.thermo(parse.read(os.path.join(d, st['name'] + '.out'))).get('G') for st in m.get('steps', []) if 'opt' in st['name'] and 'xtb' not in st['name']}
        c = m.get('calc') or {}
        for key, kind in (('oxidised_opt', 'ox'), ('reduced_opt', 'red'), ('base_opt', 'pka')):
            if g.get('opt') is not None and g.get(key) is not None:
                out.append(dict(name=m['name'], kind=kind, g=(g['opt'], g[key]), method=(c.get('opt_functional'), c.get('opt_basis'), c.get('solvent'))))
    return out


def potential(j, ref=0.0):
    a, b = j['g']; return results.redox(b, a, ref=ref) if j['kind'] == 'ox' else results.redox(a, b, ref=ref)


class RedoxPka(Dialog):
    def __init__(self, win):
        super().__init__(win, 'Redox potentials and pKa', (760, 480)); self.jobs = redox_pka(win.s.jobs_dir); self.e = QtWidgets.QComboBox(); self.e.addItems(ELECTRODES); self.a = QtWidgets.QComboBox(); self.a.addItem('no reference acid')
        self.acids = [j for j in self.jobs if j['kind'] == 'pka']; self.a.addItems([j['name'] for j in self.acids]); self.known = QtWidgets.QDoubleSpinBox(); self.known.setRange(-20, 60); self.known.setValue(4.76)
        self.lay.addWidget(row('Potentials against', self.e, None, 'Reference acid', self.a, 'its measured pKa', self.known)); self.t = table(['Job', 'What', 'Result']); self.lay.addWidget(self.t, 1)
        self.text('Potentials assume 4.28 V for the hydrogen electrode in water; in another solvent or for a new kind of molecule, compare with one measured in the same way. '
                  'A pKa without a reference acid can be several units off; a reference of the same kind (a carboxylic acid for carboxylic acids) removes most of it.', 'muted')
        for w in (self.e, self.a):
            w.currentIndexChanged.connect(self.work)
        self.known.valueChanged.connect(self.work); self.work()

    def work(self, *_):
        ref = self.acids[self.a.currentIndex() - 1] if self.a.currentIndex() > 0 else None; rows = []
        for j in self.jobs:
            if j['kind'] == 'pka':
                ok = ref is None or ref['method'] == j['method']; rows.append((j['name'], 'pKa', f"{results.pka(*j['g'], (*ref['g'], self.known.value()) if ref else None):.1f}" if ok else 'another method than the reference'))
            else:
                rows.append((j['name'], 'oxidation' if j['kind'] == 'ox' else 'reduction', f'{potential(j, ELECTRODES[self.e.currentText()]):+.2f} V'))
        fill(self.t, rows or [('No finished job yet', '', 'choose the preset Redox potential or pKa')])


class Average(Dialog):
    """UV-Vis and ECD of several conformers, weighted by Boltzmann."""

    def __init__(self, win):
        super().__init__(win, 'Average over conformers', (1000, 680)); self.jobs = []
        for d, m in finished(win.s.jobs_dir):
            for st in reversed(m.get('steps', [])):
                p = os.path.join(d, st['name'] + '.out')
                if 'tddft' in st['name'] and (x := parse.excitations(parse.read(p))):
                    self.jobs.append((m, results.job_thermo(d, m), x, results.cd(parse.read(p)))); break
        groups = list(dict.fromkeys(m['group'] for m, *_ in self.jobs if m.get('group', '').startswith('conformers'))); self.g = QtWidgets.QComboBox(); self.g.addItems(groups + ['jobs chosen below']); self.g.currentIndexChanged.connect(self.choose)
        self.by = QtWidgets.QComboBox(); self.by.addItems(['free energy G', 'energy E']); self.by.currentIndexChanged.connect(self.work); self.w = QtWidgets.QDoubleSpinBox(); self.w.setRange(0.05, 1); self.w.setSingleStep(0.05); self.w.setValue(0.3); self.w.setSuffix(' eV FWHM'); self.w.valueChanged.connect(self.work)
        self.lay.addWidget(row('Conformers', self.g, 'weights from the', self.by, self.w, None)); self.t = table(['Job', 'kcal/mol', '%']); self.lay.addWidget(self.t, 1); self.plot = Plot(2); self.lay.addWidget(self.plot, 2); self.note = self.text('', 'muted'); save = QtWidgets.QPushButton('Save as CSV…'); save.clicked.connect(self.save); self.lay.addWidget(row(save, None))
        fill(self.t, [(m['name'], '', '') for m, *_ in self.jobs])
        for i in range(len(self.jobs)):
            self.t.item(i, 0).setFlags(QtCore.Qt.ItemFlag.ItemIsEnabled | QtCore.Qt.ItemFlag.ItemIsUserCheckable); self.t.item(i, 0).setCheckState(QtCore.Qt.CheckState.Unchecked)
        self.curves = None; self.t.itemChanged.connect(self.work); self.choose()

    def choose(self, *_):
        g = self.g.currentText(); self.t.blockSignals(True)
        if g != 'jobs chosen below':
            for i, (m, *_) in enumerate(self.jobs):
                self.t.item(i, 0).setCheckState(QtCore.Qt.CheckState.Checked if m.get('group') == g else QtCore.Qt.CheckState.Unchecked)
        self.t.blockSignals(False); self.work()

    def work(self, *_):
        on = [i for i in range(len(self.jobs)) if self.t.item(i, 0).checkState() == QtCore.Qt.CheckState.Checked]; self.t.blockSignals(True); self.curves = None
        for i in range(len(self.jobs)):
            self.t.item(i, 1).setText(''); self.t.item(i, 2).setText('')
        jobs = [self.jobs[i] for i in on]; a, b = self.plot.start(0, '', 'ε (10³ L mol⁻¹ cm⁻¹)'), self.plot.start(1, 'Wavelength (nm)', 'Δε (L mol⁻¹ cm⁻¹)'); key = 'G' if self.by.currentIndex() == 0 and all('G' in j[1] for j in jobs) else 'E'
        kinds = {(j[0].get('formula'), j[0].get('charge'), j[1].get('method')) for j in jobs}; notes = []
        if jobs and len(kinds) > 1:
            notes = ['These jobs are not conformers of one molecule with one method, so they cannot be averaged.']
        elif jobs:
            es = [j[1][key] for j in jobs]; w = results.weights(es); hi = max(max(x[2] for x in j[2]) for j in jobs) + 150; lo = 180; wid = self.w.value()
            for i, e, k in zip(on, es, w):
                self.t.item(i, 1).setText(f'{(e - min(es)) * results.KCAL:.2f}'); self.t.item(i, 2).setText(f'{100 * k:.1f}')
            uv = [parse.epsilon(j[2], wid, lo, hi) for j in jobs]; cd = [results.delta_epsilon(j[3], wid, lo, hi) for j in jobs] if all(j[3] for j in jobs) else []
            for ax, cs, f in ((a, uv, 1e-3), (b, cd, 1)):
                for c in cs if len(cs) > 1 else []:
                    ax.plot([p[0] for p in c], [f * p[1] for p in c], color=theme.FAINT, lw=0.8)
                if cs:
                    m = results.average(cs, w); ax.plot([p[0] for p in m], [f * p[1] for p in m], color=theme.PLOT_COLOURS[0], lw=2)
            b.axhline(0, color=theme.MUTED, lw=1); self.curves = (results.average(uv, w), results.average(cd, w) if cd else None)
            if key == 'E' and self.by.currentIndex() == 0:
                notes.append('Weighted by energy: not every job has frequencies.')
            notes.append('Grey: the single conformers. Blue: the average at 25 °C.')
        self.note.setText(' '.join(notes)); self.plot.draw_idle(); self.t.blockSignals(False)

    def save(self):
        path, _ = QtWidgets.QFileDialog.getSaveFileName(self, 'Save the average', 'average.csv', 'CSV (*.csv)') if self.curves else ('', '')
        if path:
            uv, cd = self.curves
            with open(path, 'w', newline='', encoding='utf-8') as f:
                csv.writer(f).writerows([['nm', 'epsilon', 'delta epsilon'][:3 if cd else 2], *([f'{p[0]:.2f}', f'{p[1]:.2f}'] + ([f'{c[1]:.4f}'] if cd else []) for p, c in zip(uv, cd or uv))])
