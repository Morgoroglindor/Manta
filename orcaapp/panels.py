"""panels.py - tabs beside the results of a job, each shown only when the job has something for it: progress, ECD, vibrations, orbitals,
reaction path, NMR shieldings."""
import csv
import glob
import os
import re
import subprocess
import sys

import numpy as np
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from PyQt6 import QtCore, QtWidgets

from . import parse, results, theme
from .background import background
from .molview import MolView

_cache = {}


def cached(fn, path):
    """fn(path), again only when the file changed."""
    try:
        st = os.stat(path)
    except OSError:
        return None
    k = (fn, path); v = _cache.get(k)
    if v is None or v[0] != (st.st_mtime_ns, st.st_size):
        if len(_cache) > 60:
            _cache.clear()
        v = _cache[k] = ((st.st_mtime_ns, st.st_size), fn(path))
    return v[1]


def of_text(fn):
    """fn on a file's text, remembered under fn's own name"""
    f = _text.get(fn)
    if f is None:
        f = _text[fn] = lambda path: fn(parse.read(path).replace('\r', ''))
    return f


_text = {}


def outs(d, meta):
    return [(st, os.path.join(d, st['name'] + '.out')) for st in meta.get('steps', []) if os.path.exists(os.path.join(d, st['name'] + '.out'))]


def program(name):
    """Another program of the pack as a command, or None: installed for this user or for everybody."""
    for base in (os.environ.get('LOCALAPPDATA', '') + r'\Programs', os.environ.get('ProgramFiles', '')):
        p = os.path.join(base, name, name + '.exe')
        if base and os.path.exists(p):
            return [p]
    return None


class Plot(FigureCanvasQTAgg):
    def __init__(self, n=1):
        self.fig = Figure(figsize=(5, 2.8), layout='constrained'); super().__init__(self.fig); self.axes = [self.fig.add_subplot(n, 1, k + 1) for k in range(n)]; self.setMinimumHeight(170)

    def start(self, k=0, x='', y=''):
        ax = self.axes[k]; ax.clear(); theme.style_axes(ax); f = dict(family=theme.FAMILY, fontsize=theme.SIZE - 1); ax.set_xlabel(x, **f); ax.set_ylabel(y, **f); return ax


def row(*w):
    q = QtWidgets.QWidget(); l = QtWidgets.QHBoxLayout(q); l.setContentsMargins(0, 0, 0, 0)
    for x in w:
        l.addStretch(1) if x is None else l.addWidget(QtWidgets.QLabel(x) if isinstance(x, str) else x)
    return q


def table(head):
    t = QtWidgets.QTableWidget(0, len(head)); t.setHorizontalHeaderLabels(head); t.verticalHeader().setVisible(False); t.setShowGrid(False)
    t.setEditTriggers(t.EditTrigger.NoEditTriggers); t.setSelectionBehavior(t.SelectionBehavior.SelectRows); t.horizontalHeader().setStretchLastSection(True); return t


def fill(t, rows):
    t.setRowCount(len(rows))
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            t.setItem(i, j, QtWidgets.QTableWidgetItem(str(v)))
    t.resizeColumnsToContents()


class Panel(QtWidgets.QWidget):
    title = ''

    def __init__(self):
        super().__init__(); self.lay = QtWidgets.QVBoxLayout(self); self.lay.setContentsMargins(0, 6, 0, 0); self.d = None

    def show_job(self, d, meta, state):
        """Fills the tab; False when the job has nothing for it."""
        raise NotImplementedError


class Progress(Panel):
    title = 'Progress'

    def __init__(self):
        super().__init__(); self.plot = Plot(2); self.lay.addWidget(self.plot)

    def show_job(self, d, meta, state):
        pick = None
        for st, path in outs(d, meta):
            pr = cached(of_text(results.progress), path)
            if pr and (len(pr['opt']) > 1 or state == 'running' and (pr['opt'] or pr['scf'])):
                pick = (st, pr)                             # the last step that has steps to show
        if pick is None:
            return False
        st, pr = pick; a = self.plot.start(0, '', 'E − lowest (kcal/mol)'); b = self.plot.start(1, 'Optimisation step', 'Largest gradient')
        if len(pr['opt']) > 1:
            low = min(e for _, e in pr['opt']); a.plot([n for n, _ in pr['opt']], [(e - low) * results.KCAL for _, e in pr['opt']], '-o', ms=3.5, lw=1.6, color=theme.PLOT_COLOURS[0])
            a.set_title(f'{st["name"]}: {len(pr["opt"])} steps', family=theme.FAMILY, fontsize=theme.SIZE - 1, color=theme.MUTED, loc='left')
            if pr['grad']:
                b.semilogy([n for n, *_ in pr['grad']], [max(g, 1e-9) for _, g, _ in pr['grad']], '-o', ms=3.5, lw=1.6, color=theme.PLOT_COLOURS[1]); lim = pr['grad'][-1][2]
                b.axhline(lim, color=theme.TEXT, ls=(0, (4, 3)), lw=1); b.annotate('converged below', (pr['grad'][0][0], lim), xytext=(0, 3), textcoords='offset points', fontsize=theme.SIZE - 2, family=theme.FAMILY, color=theme.MUTED)
        else:
            a = self.plot.start(0, 'SCF iteration', 'Energy change (Eh)'); a.set_title(f'{st["name"]}: first point', family=theme.FAMILY, fontsize=theme.SIZE - 1, color=theme.MUTED, loc='left')
            if pr['scf']:
                a.semilogy([n for n, _ in pr['scf']], [max(e, 1e-12) for _, e in pr['scf']], '-o', ms=3.5, lw=1.6, color=theme.PLOT_COLOURS[0])
        self.plot.axes[1].set_visible(len(pr['opt']) > 1); self.plot.draw_idle(); return True


class Ecd(Panel):
    title = 'ECD'

    def __init__(self):
        super().__init__(); self.plot = Plot(); self.lay.addWidget(self.plot, 1); self.mirror = QtWidgets.QCheckBox('Other enantiomer'); self.width_ev = QtWidgets.QDoubleSpinBox()
        self.width_ev.setRange(0.05, 1); self.width_ev.setSingleStep(0.05); self.width_ev.setValue(0.3); self.width_ev.setSuffix(' eV FWHM'); self.states = []
        self.mirror.toggled.connect(self.draw); self.width_ev.valueChanged.connect(self.draw); self.lay.addWidget(row('Broadening', self.width_ev, self.mirror, None))

    def show_job(self, d, meta, state):
        self.states = []
        for st, path in outs(d, meta):
            if 'esd' not in st['name'] and (s := cached(of_text(results.cd), path)):
                self.states = s
        if max((abs(r[3]) for r in self.states), default=0) < 0.5:      # an achiral molecule has none
            return False
        self.draw(); return True

    def draw(self, *_):
        if not self.states:
            return
        k = -1 if self.mirror.isChecked() else 1; lo, hi = min(s[2] for s in self.states) - 40, max(s[2] for s in self.states) + 110
        pts = results.delta_epsilon(self.states, self.width_ev.value(), max(120, lo), hi); ax = self.plot.start(0, 'Wavelength (nm)', 'Δε (L mol⁻¹ cm⁻¹)')
        ax.axhline(0, color=theme.MUTED, lw=1); ax.plot([p[0] for p in pts], [k * p[1] for p in pts], color=theme.PLOT_COLOURS[0], lw=2)
        top = max(abs(p[1]) for p in pts) or 1; big = max(abs(s[3]) for s in self.states); ax.vlines([s[2] for s in self.states], 0, [k * s[3] / big * top for s in self.states], color=theme.FAINT, lw=1.2); self.plot.draw_idle()


class Vibrations(Panel):
    title = 'Vibrations'

    def __init__(self):
        super().__init__(); self.plot = Plot(); self.view = MolView('Choose a vibration'); self.list = table(['cm⁻¹', 'IR km/mol', 'Raman Å⁴/amu']); self.list.setMinimumWidth(300); self.list.setMaximumWidth(380); self.h = None; self.key = None
        self.scale = QtWidgets.QDoubleSpinBox(); self.scale.setRange(0.8, 1.1); self.scale.setDecimals(3); self.scale.setSingleStep(0.005); self.scale.setValue(0.965)
        self.scale.setToolTip('Calculated harmonic frequencies are too high: about 0.965 for B3LYP with a triple-zeta basis'); self.kind = QtWidgets.QComboBox(); self.kind.addItems(['Infrared', 'Raman'])
        self.hwidth = QtWidgets.QDoubleSpinBox(); self.hwidth.setRange(1, 100); self.hwidth.setValue(12); self.hwidth.setSuffix(' cm⁻¹ wide'); save = QtWidgets.QPushButton('Save as CSV…'); save.clicked.connect(self.save)
        s = QtWidgets.QSplitter(); s.addWidget(self.list); s.addWidget(self.view); s.setStretchFactor(1, 1); v = QtWidgets.QSplitter(QtCore.Qt.Orientation.Vertical); v.addWidget(self.plot); v.addWidget(s); self.lay.addWidget(v, 1)
        self.lay.addWidget(row(self.kind, 'Scale', self.scale, self.hwidth, None, save)); self.list.itemSelectionChanged.connect(self.chosen)
        self.scale.valueChanged.connect(self.draw); self.kind.currentIndexChanged.connect(self.draw); self.hwidth.valueChanged.connect(self.draw)

    def show_job(self, d, meta, state):
        found = None
        for st, path in outs(d, meta):
            i = cached(of_text(results.ir), path)
            if i:
                found = (path, i, cached(of_text(results.raman), path) or [])
        if not found:
            self.key = None; return False
        path, self.ir, self.ram = found; hf = os.path.splitext(path)[0] + '.hess'; self.h = cached(results.hess, hf) if os.path.exists(hf) else None
        key = (path, os.stat(path).st_mtime_ns, self.h is not None)
        if key != self.key:                                 # the list keeps its choice while the window refreshes
            self.key = key; ra = {k: a for k, _, a in self.ram}; ii = {k: v for k, _, v in self.ir}
            freq = {k: f for k, f, _ in self.ir}
            if self.h is not None:                          # imaginary modes are not in the IR table
                freq.update({k: float(f) for k, f in enumerate(self.h['freq']) if f < -1})
            self.modes = sorted(freq, key=lambda k: freq[k]); self.freq = freq
            fill(self.list, [(f'{freq[k]:.1f}' + (' imaginary' if freq[k] < 0 else ''), f'{ii[k]:.1f}' if k in ii else '', f'{ra[k]:.1f}' if k in ra else '') for k in self.modes])
            self.list.setColumnHidden(2, not self.ram); self.kind.setEnabled(bool(self.ram)); self.view.set_atoms([], []); self.view.empty = 'Choose a vibration' if self.h else 'The vibrations are in the .hess file, which is not here yet'; self.draw()
        return True

    def curve(self):
        sticks = [(f, i) for _, f, i in (self.ram if self.kind.currentIndex() and self.ram else self.ir)]; return results.lorentz(sticks, self.hwidth.value(), 0, max(f for f, _ in sticks) * 1.08, scale=self.scale.value()), sticks

    def draw(self, *_):
        if self.key is None:
            return
        (x, y), sticks = self.curve(); raman = self.kind.currentIndex() and self.ram; ax = self.plot.start(0, 'Raman shift (cm⁻¹)' if raman else 'Wavenumber (cm⁻¹)', 'Raman activity' if raman else 'IR intensity')
        ax.plot(x, y, color=theme.PLOT_COLOURS[0], lw=1.6); ax.vlines([f * self.scale.value() for f, _ in sticks], 0, [i for _, i in sticks], color=theme.FAINT, lw=1); ax.set_xlim(x[-1], 0); ax.set_ylim(0, None); k = self.mode()
        if k is not None:
            ax.axvline(self.freq[k] * self.scale.value(), color=theme.PLOT_COLOURS[1], lw=1.2)
        self.plot.draw_idle()

    def mode(self):
        r = self.list.currentRow(); return self.modes[r] if self.list.selectedItems() and 0 <= r < len(self.modes) else None

    def chosen(self):
        k = self.mode(); self.draw()
        if k is not None and self.h is not None:
            self.view.set_atoms([a[0] for a in self.h['atoms']], results.frames(self.h, k), keep_view=True, note=f'{self.freq[k]:.1f} cm⁻¹ calculated, {self.freq[k] * self.scale.value():.0f} scaled'); self.view.play()

    def save(self):
        path, _ = QtWidgets.QFileDialog.getSaveFileName(self, 'Save the spectrum', 'spectrum.csv', 'CSV (*.csv)')
        if path:
            (x, y), _ = self.curve()
            with open(path, 'w', newline='', encoding='utf-8') as f:
                csv.writer(f).writerows([['Wavenumber (cm-1)', 'Raman' if self.kind.currentIndex() else 'IR'], *((f'{a:.2f}', f'{b:.4f}') for a, b in zip(x, y))])


class Orbitals(Panel):
    title = 'Orbitals'
    NAMES = {'homo-1': 'HOMO−1', 'homo': 'HOMO', 'lumo': 'LUMO', 'lumo+1': 'LUMO+1', 'density': 'Electron density', 'spin': 'Spin density'}

    def __init__(self):
        super().__init__(); self.view = MolView('Choose an orbital'); self.pick = QtWidgets.QComboBox(); self.share = QtWidgets.QSlider(QtCore.Qt.Orientation.Horizontal); self.share.setRange(20, 98); self.share.setValue(80)
        self.level = QtWidgets.QLabel(); b = QtWidgets.QPushButton('Copy picture'); b.clicked.connect(lambda: QtWidgets.QApplication.clipboard().setImage(self.view.picture())); self.files, self.data = [], None
        self.lay.addWidget(self.view, 1); self.lay.addWidget(row(self.pick, 'Size of the lobes', self.share, self.level, None, b)); self.pick.currentIndexChanged.connect(self.load); self.share.sliderReleased.connect(self.draw)

    def show_job(self, d, meta, state):
        rank = list(self.NAMES); stem = lambda p: os.path.splitext(os.path.basename(p))[0]
        files = sorted(glob.glob(os.path.join(glob.escape(d), '*.cube')), key=lambda p: (rank.index(stem(p)) if stem(p) in rank else 99, p))
        if not files or state == 'running':
            self.files = []; return False
        if files != self.files:
            self.files = files; self.pick.blockSignals(True); self.pick.clear(); self.pick.addItems([self.NAMES.get(stem(p), stem(p)) for p in files]); self.pick.setCurrentIndex(next((i for i, p in enumerate(files) if stem(p) == 'homo'), 0))
            self.pick.blockSignals(False); self.data = None; self.view.set_atoms([], []); self.view.empty = 'Reading the orbital…'; self.wanted = True
            if self.isVisible():
                self.load()
        return True

    def showEvent(self, _):
        if self.files and self.data is None:
            self.load()

    def load(self, *_):
        path = self.files[self.pick.currentIndex()]

        def done(c):
            if self.files and path == self.files[self.pick.currentIndex()]:
                self.data = (path, *c); self.draw()
        background(self, lambda: results.cube(path), done, lambda t: (setattr(self.view, 'empty', str(t)), self.view.set_atoms([], [])), quiet=True)

    def draw(self):
        if self.data is None:
            return
        path, atoms, origin, axes, v = self.data; dens = 'density' in path or v.min() > -1e-9
        lv = results.level_for(np.sqrt(np.abs(v)) if 'density' in os.path.basename(path) else v, self.share.value() / 100); lv = lv ** 2 if 'density' in os.path.basename(path) else lv
        self.level.setText(f'{lv:.3g} a.u., {self.share.value()} % inside'); self.view.set_atoms([_s(a[0]) for a in atoms], np.array([a[1:] for a in atoms]), keep_view=True)
        self.view.set_surfaces([results.surface(v, lv, origin, axes), np.zeros((0, 3, 3)) if dens else results.surface(v, -lv, origin, axes)])


def _s(z):
    from .molview import symbol
    return symbol(z)


class Path(Panel):
    title = 'Reaction path'
    use = QtCore.pyqtSignal(list, str)                      # a geometry to calculate on

    def __init__(self):
        super().__init__(); self.plot = Plot(); self.view = MolView('The geometries are not here yet'); self.k = QtWidgets.QSlider(QtCore.Qt.Orientation.Horizontal); play = QtWidgets.QPushButton('Play'); play.setCheckable(True)
        b = QtWidgets.QPushButton('Use this geometry'); b.setToolTip('Takes it to the calculation page, for example as a guess for a transition state'); b.clicked.connect(self.send); self.key = None; self.pts, self.geo = [], []
        s = QtWidgets.QSplitter(); s.addWidget(self.plot); s.addWidget(self.view); s.setSizes([400, 400]); self.lay.addWidget(s, 1); self.lay.addWidget(row(play, self.k, b)); self.k.valueChanged.connect(self.moved); play.toggled.connect(self.view.play)

    def show_job(self, d, meta, state):
        best = None
        for st, path in outs(d, meta):
            base = os.path.splitext(path)[0]; name = st['name']
            if 'scan' in name and (s := cached(of_text(results.scan), path)):
                low = min(e for _, e in s); best = ('Coordinate (Å or °)', [(x, (e - low) * results.KCAL, False) for x, e in s], [base + '.allxyz'], name); top = max(range(len(s)), key=lambda i: s[i][1]); best[1][top] = (*best[1][top][:2], True)
            elif re.search('neb|irc', name) and (p := cached(of_text(results.path), path)):
                best = ('Path' if 'neb' in name else 'Displacement from the transition state', [(x, e, ts) for _, x, e, ts in p], [base + '_IRC_Full_trj.xyz'] if 'irc' in name else [base + '_MEP_trj.xyz', base + '_MEP.allxyz'], name)
        if best is None:
            self.key = None; return False
        x, pts, files, name = best; f = next((p for p in files if os.path.exists(p)), None); key = (d, name, len(pts), f and os.stat(f).st_mtime_ns)
        if key != self.key:
            self.key, self.pts, self.x = key, pts, x; self.geo = (cached(results.read_xyz, f) or []) if f else []
            if self.geo and len(self.geo) != len(pts):      # NEB-TS lists the transition state besides the images: pair by energy where there is one
                e = [results.comment_energy(c) for c, _ in self.geo]
                self.pts = [((i, (v - min(e)) * results.KCAL, v == max(e))) for i, v in enumerate(e)] if None not in e else [p for p in pts if not p[2]][:len(self.geo)] if len(pts) > len(self.geo) else pts
            if self.geo:
                self.view.set_atoms([a[0] for a in self.geo[0][1]], [np.array([a[1:] for a in g]) for _, g in self.geo])
            else:
                self.view.set_atoms([], [])
            top = next((i for i, p in enumerate(self.pts) if p[2]), 0); self.k.setRange(0, len(self.pts) - 1); self.k.setValue(top); self.moved(top)
        return True

    def moved(self, k):
        if not self.pts:
            return
        self.view.show_frame(k); ax = self.plot.start(0, self.x, 'kcal/mol'); ax.plot([p[0] for p in self.pts], [p[1] for p in self.pts], '-o', ms=4, lw=1.6, color=theme.PLOT_COLOURS[0])
        k = min(k, len(self.pts) - 1); ax.plot([self.pts[k][0]], [self.pts[k][1]], 'o', ms=9, color=theme.PLOT_COLOURS[1]); ax.set_title(f'{self.pts[k][1]:.1f} kcal/mol' + ('  (highest point)' if self.pts[k][2] else ''), family=theme.FAMILY, fontsize=theme.SIZE, color=theme.TEXT, loc='left'); self.plot.draw_idle()

    def send(self):
        if self.k.value() < len(self.geo):
            self.use.emit(self.geo[self.k.value()][1], f'point {self.k.value() + 1} of {self.key[1]}')


class Nmr(Panel):
    title = 'NMR'

    def __init__(self):
        super().__init__(); self.t = table(['Atom', 'Shielding (ppm)', 'Estimated shift (ppm)']); self.lay.addWidget(self.t, 1); self.b = QtWidgets.QPushButton('Compare in Spinora'); self.b.clicked.connect(self.open); self.path = None
        n = QtWidgets.QLabel('The estimate subtracts typical TMS shieldings of PBE0/pcSseg-2 (13C 188, 1H 31.6 ppm); ORCA counts atoms from 0. Spinora fits the shieldings to your measured shifts instead, which is more accurate.'); n.setWordWrap(True); n.setObjectName('muted'); self.lay.addWidget(n); self.lay.addWidget(row(self.b, None))

    def show_job(self, d, meta, state):
        for st, path in outs(d, meta):
            s = cached(of_text(results.shieldings), path)
            if s:
                ref = {'C': 188.0, 'H': 31.6} if 'PBE0' in st['title'] else {}
                if path != self.path or self.t.rowCount() != len(s):
                    self.path = path; fill(self.t, [(f'{el}{k}', f'{v:.2f}', f'{ref[el] - v:.1f}' if el in ref else '') for k, el, v in s])
                return True
        self.path = None; return False

    def open(self):
        cmd = program('Spinora')
        if not cmd:
            QtWidgets.QMessageBox.information(self, 'Spinora', 'Spinora is not installed on this computer. In Spinora, use Compare with shifts calculated by ORCA and choose:\n\n' + self.path); return
        subprocess.Popen([*cmd, self.path])


PANELS = (Progress, Vibrations, Ecd, Orbitals, Path, Nmr)
