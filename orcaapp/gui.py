"""gui.py - the window: Structure (open a Kekulex drawing, MOL/SDF, SMILES or XYZ; build 3D), Calculation (a preset,
its options, the inputs it will write), Jobs (the queue and the results of a job, with the spectrum)."""
import csv
import math
import os
import subprocess
import time

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from PyQt6 import QtCore, QtGui, QtWidgets

from . import mdview, manual as manual_mod, parse, protocols, runner, settings as settings_mod, structure, theme
from .editor import InputEditor

COLOURS = {'H': '#d9d9d9', 'C': '#404040', 'N': '#3050f8', 'O': '#ff2010', 'S': '#e0c030', 'F': '#90e050',
           'Cl': '#1ff01f', 'Br': '#a62929', 'P': '#ff8000', 'B': '#ffb5b5', 'I': '#940094'}


def _row(*widgets):
    w = QtWidgets.QWidget()
    lay = QtWidgets.QHBoxLayout(w)
    lay.setContentsMargins(0, 0, 0, 0)
    for x in widgets:
        if isinstance(x, str):
            lay.addWidget(QtWidgets.QLabel(x))
        elif x is None:
            lay.addStretch(1)
        else:
            lay.addWidget(x)
    return w


def _combo(items, current='', editable=False):
    c = QtWidgets.QComboBox()
    c.addItems(items)
    c.setEditable(editable)
    if current:
        c.setCurrentText(current)
    return c


def _spin(lo, hi, value):
    s = QtWidgets.QSpinBox()
    s.setRange(lo, hi)
    s.setValue(value)
    return s


def _wrap(text):
    lab = QtWidgets.QLabel(text)
    lab.setWordWrap(True)
    return lab


class SettingsDialog(QtWidgets.QDialog):
    """Where ORCA and MPI are, the system, cores and memory. Opens by itself on the first run."""

    def __init__(self, s, parent=None):
        super().__init__(parent)
        self.setWindowTitle(f'{theme.APP_NAME} settings')
        self.resize(760, 460)
        form = QtWidgets.QFormLayout(self)
        self.system = _combo(settings_mod.SYSTEMS, s.system)
        self.orca_dir = QtWidgets.QLineEdit(s.orca_dir)
        self.mpi_dir = QtWidgets.QLineEdit(s.mpi_dir)
        self.mpi_version = QtWidgets.QLabel(s.mpi_version or '–')
        self.libs = QtWidgets.QLineEdit(';'.join(s.extra_libs))
        self.kekulex = QtWidgets.QLineEdit(s.kekulex_dir)
        self.jobs = QtWidgets.QLineEdit(s.jobs_dir)
        self.nprocs = _spin(1, os.cpu_count() or 64, s.nprocs)
        self.maxcore = _spin(200, 64000, s.maxcore)
        self.maxcore.setSuffix(' MB per core')
        self.ram = s.ram_mb
        self.msgs = _wrap('')
        self.msgs.setObjectName('note')

        def browse(edit):
            b = QtWidgets.QPushButton('…')
            b.setFixedWidth(32)
            b.clicked.connect(lambda: self._browse(edit))
            return _row(edit, b)
        detect = QtWidgets.QPushButton('Detect everything again')
        detect.clicked.connect(self.detect)
        form.addRow('Operating system', self.system)
        form.addRow('ORCA folder', browse(self.orca_dir))
        form.addRow('OpenMPI folder (mpirun)', browse(self.mpi_dir))
        form.addRow('OpenMPI version', self.mpi_version)
        form.addRow('Extra library folders (;)', self.libs)
        form.addRow('Kekulex folder (.sed files)', browse(self.kekulex))
        form.addRow('Jobs folder', browse(self.jobs))
        form.addRow('Cores', _row(self.nprocs, QtWidgets.QLabel(f'({settings_mod.physical_cores()} physical, '
                                                               f'{os.cpu_count()} logical)'), None))
        form.addRow('Memory', _row(self.maxcore, QtWidgets.QLabel(f'(RAM {s.ram_mb} MB)'), None))
        form.addRow(detect)
        form.addRow(self.msgs)
        bb = QtWidgets.QDialogButtonBox(QtWidgets.QDialogButtonBox.StandardButton.Save |
                                        QtWidgets.QDialogButtonBox.StandardButton.Cancel)
        bb.accepted.connect(self.accept)
        bb.rejected.connect(self.reject)
        form.addRow(bb)
        for w in (self.orca_dir, self.mpi_dir, self.libs):
            w.editingFinished.connect(self.check)
        self.nprocs.valueChanged.connect(self.check)
        self.maxcore.valueChanged.connect(self.check)
        self.check()

    def _browse(self, edit):
        d = QtWidgets.QFileDialog.getExistingDirectory(self, 'Choose a folder', edit.text() or os.path.expanduser('~'))
        if d:
            edit.setText(d)
            if edit is self.mpi_dir:
                self.mpi_version.setText(self._mpi_version(d))
            self.check()

    @staticmethod
    def _mpi_version(d):
        try:
            out = subprocess.run([os.path.join(d, 'mpirun'), '--version'], capture_output=True, text=True,
                                 timeout=20).stdout
            return out.splitlines()[0] if out else '–'
        except (OSError, subprocess.TimeoutExpired, IndexError):
            return 'mpirun not found here'

    def detect(self):
        s = settings_mod.detect()
        self.system.setCurrentText(s.system)
        self.orca_dir.setText(s.orca_dir)
        self.mpi_dir.setText(s.mpi_dir)
        self.mpi_version.setText(s.mpi_version or 'not found')
        self.libs.setText(';'.join(s.extra_libs))
        self.kekulex.setText(s.kekulex_dir)
        self.nprocs.setValue(s.nprocs)
        self.maxcore.setValue(s.maxcore)
        self.check()

    def result_settings(self):
        ver = self.mpi_version.text()
        m = __import__('re').search(r'(\d+\.\d+\.\d+)', ver)
        return settings_mod.Settings(
            system=self.system.currentText(), orca_dir=self.orca_dir.text().strip(),
            mpi_dir=self.mpi_dir.text().strip(), mpi_version=m.group(1) if m else '',
            extra_libs=[p for p in self.libs.text().split(';') if p.strip()], kekulex_dir=self.kekulex.text().strip(),
            jobs_dir=self.jobs.text().strip(), nprocs=self.nprocs.value(), maxcore=self.maxcore.value(),
            ram_mb=self.ram)

    def check(self):
        s = self.result_settings()
        msgs = s.problems() + s.warnings()
        self.msgs.setText('\n'.join('• ' + m for m in msgs) if msgs else 'Everything needed was found.')


class Preview3D(FigureCanvasQTAgg):
    """Ball-and-stick view of the current geometry (drag to turn it)."""

    def __init__(self):
        self.fig = Figure(figsize=(4, 3.4), tight_layout=True)
        super().__init__(self.fig)
        self.ax = self.fig.add_subplot(projection='3d')
        self.show_structure(None)

    def show_structure(self, s):
        ax = self.ax
        ax.clear()
        ax.set_axis_off()
        if s is None or not s.xyz:
            ax.text2D(0.5, 0.5, 'No 3D geometry yet', ha='center', transform=ax.transAxes, color=theme.MUTED,
                      family=theme.FAMILY, fontsize=theme.SIZE)
            self.draw_idle()
            return
        xs, ys, zs = zip(*[(x, y, z) for _, x, y, z in s.xyz])
        if s.mol is not None and s.mol.GetNumAtoms() == len(s.xyz):
            for b in s.mol.GetBonds():
                i, j = b.GetBeginAtomIdx(), b.GetEndAtomIdx()
                ax.plot([xs[i], xs[j]], [ys[i], ys[j]], [zs[i], zs[j]], color='#9AA8B6', lw=1.8)
        ax.scatter(xs, ys, zs, c=[COLOURS.get(el, '#ff69b4') for el, *_ in s.xyz],
                   s=[25 if el == 'H' else 70 for el, *_ in s.xyz], edgecolors='black', linewidths=0.4, depthshade=False)
        span = max(max(v) - min(v) for v in (xs, ys, zs)) / 2 or 1
        for setter, v in ((ax.set_xlim, xs), (ax.set_ylim, ys), (ax.set_zlim, zs)):
            mid = (max(v) + min(v)) / 2
            setter(mid - span, mid + span)
        self.draw_idle()


class SpectrumPlot(FigureCanvasQTAgg):
    def __init__(self):
        self.fig = Figure(figsize=(5, 2.8), tight_layout=True)
        super().__init__(self.fig)
        self.ax = self.fig.add_subplot()

    def show(self, curves, sticks=(), exp_nm=None, absolute=False):
        """curves: [(label, [(nm, y)])]; sticks: [(nm, f)] for the first curve; exp_nm: a line at the experiment;
        absolute: y is a molar absorptivity, else it is relative with maximum 1."""
        ax = self.ax
        ax.clear()
        if not curves:
            ax.text(0.5, 0.5, 'No spectrum for this job yet', ha='center', transform=ax.transAxes, color=theme.MUTED,
                    family=theme.FAMILY, fontsize=theme.SIZE)
            ax.set_axis_off()
            self.draw_idle()
            return
        ax.set_axis_on()
        theme.style_axes(ax)
        if absolute:
            curves = [(lab, [(x, y / 1000) for x, y in pts]) for lab, pts in curves]
        height = (max((p[1] for _, pts in curves for p in pts), default=0) or 1) if absolute else 1
        for k, (label, pts) in enumerate(curves):
            col = theme.PLOT_COLOURS[k % len(theme.PLOT_COLOURS)]
            ax.plot([p[0] for p in pts], [p[1] for p in pts], label=label, color=col, lw=2,
                    solid_capstyle='round')
        if sticks:
            top = max(f for _, f in sticks) or 1
            for nm, f in sticks:
                ax.vlines(nm, 0, height * f / top, color=theme.FAINT, lw=1.2)
        if exp_nm:
            ax.axvline(exp_nm, color=theme.TEXT, ls=(0, (4, 3)), lw=1)
            ax.annotate(f'experiment {exp_nm:g} nm', (exp_nm, 1.04 * height), xytext=(5, 0), textcoords='offset points',
                        color=theme.TEXT, fontsize=theme.SIZE - 1.5, family=theme.FAMILY, va='center')
        ax.set_xlabel('Wavelength (nm)', family=theme.FAMILY, fontsize=theme.SIZE - 1)
        ax.set_ylabel('ε (10³ L mol⁻¹ cm⁻¹)' if absolute else 'Relative absorbance', family=theme.FAMILY, fontsize=theme.SIZE - 1)
        ax.set_ylim(0, 1.1 * height)
        if len(curves) > 1:                                 # one series needs no legend
            ax.legend(frameon=False, prop={'family': theme.FAMILY, 'size': theme.SIZE - 1.5}, loc='upper left')
        self.draw_idle()


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self, s):
        super().__init__()
        self.s = s
        self.mols = []
        self.mol = None
        self.steps, self.editors = [], []
        self.preview_stale = True
        self.setWindowTitle(theme.APP_NAME)
        self.setWindowIcon(theme.icon())
        self.resize(1440, 920)
        self.manual = manual_mod.Manual()
        self.status = theme.StatusBar()
        self.setStatusBar(self.status)
        tabs = QtWidgets.QTabWidget()
        tabs.setDocumentMode(True)
        tabs.addTab(self._calc_page(), 'Structure and calculation')
        tabs.addTab(self._jobs_page(), 'Jobs and results')
        tabs.addTab(self._manual_page(), 'ORCA manual')
        self.tabs = tabs
        central = QtWidgets.QWidget()
        cl = QtWidgets.QVBoxLayout(central)
        cl.setContentsMargins(0, 0, 0, 0)
        cl.setSpacing(0)
        body = QtWidgets.QWidget()
        bl = QtWidgets.QVBoxLayout(body)
        bl.setContentsMargins(20, 6, 20, 16)
        bl.addWidget(tabs)
        cl.addWidget(body, 1)
        self.setCentralWidget(central)
        m = self.menuBar().addMenu('&File')
        m.addAction('Open structure…', 'Ctrl+O', self.open_file)
        m.addAction('Settings…', self.edit_settings)
        m.addAction('Add Manta to the start menu', self.install_launcher)
        m.addSeparator()
        m.addAction('Quit', 'Ctrl+Q', self.close)
        v = self.menuBar().addMenu('&View')
        for text, keys, step in (('Larger text', ('Ctrl++', 'Ctrl+='), 1), ('Smaller text', ('Ctrl+-',), -1),
                                 ('Reset text size', ('Ctrl+0',), 0)):
            act = v.addAction(text)
            act.setShortcuts([QtGui.QKeySequence(k) for k in keys])
            act.triggered.connect(lambda _=False, st=step: self.change_text_size(st))
        self.timer = QtCore.QTimer(self, interval=5000, timeout=self.refresh_jobs)
        self.timer.start()
        self.apply_preset()
        self.refresh_jobs()

    # ---- structure and calculation page -------------------------------------------------------------------------
    def _calc_page(self):
        page = QtWidgets.QSplitter()
        # structure
        left = QtWidgets.QGroupBox('Structure')
        lay = QtWidgets.QVBoxLayout(left)
        open_b = QtWidgets.QPushButton('Open Kekulex drawing, MOL/SDF, SMILES or XYZ…')
        open_b.clicked.connect(self.open_file)
        self.smiles_in = QtWidgets.QLineEdit()
        self.smiles_in.setPlaceholderText('or paste a SMILES and press Enter')
        self.smiles_in.returnPressed.connect(self.use_smiles)
        self.mol_combo = QtWidgets.QComboBox()
        self.mol_combo.currentIndexChanged.connect(self.pick_molecule)
        self.info = _wrap('Open a structure to start.')
        self.charge = _spin(-10, 10, 0)
        self.mult = _spin(1, 9, 1)
        self.minimise = QtWidgets.QCheckBox('Minimise with MMFF94 (UFF when needed)')
        self.minimise.setChecked(True)
        self.nconfs = _spin(1, 500, 20)
        build = QtWidgets.QPushButton('Build 3D structure')
        build.clicked.connect(self.build)
        save = QtWidgets.QPushButton('Save .xyz…')
        save.clicked.connect(self.save_xyz)
        self.view = Preview3D()
        lay.addWidget(open_b)
        lay.addWidget(self.smiles_in)
        lay.addWidget(_row('Molecule', self.mol_combo))
        lay.addWidget(self.info)
        lay.addWidget(_row('Charge', self.charge, 'Multiplicity', self.mult, None))
        self.shell = _wrap('')
        self.shell.setObjectName('muted')
        lay.addWidget(self.shell)
        lay.addWidget(self.minimise)
        lay.addWidget(_row('Conformers to try', self.nconfs, None))
        lay.addWidget(_row(build, save))
        lay.addWidget(self.view, 1)
        self.charge.valueChanged.connect(self.charge_changed)
        self.mult.valueChanged.connect(self.mark_stale)
        # calculation options
        mid = QtWidgets.QGroupBox('Calculation')
        form = QtWidgets.QFormLayout(mid)
        self.preset = _combo(list(protocols.PRESETS))
        self.preset.currentIndexChanged.connect(self.apply_preset)
        self.preset_text = _wrap('')
        self.solvent = _combo(['gas phase'] + list(protocols.SOLVENTS), 'water')
        self.smd = QtWidgets.QCheckBox('SMD (else plain CPCM)')
        self.steps_box = {k: QtWidgets.QCheckBox(t) for k, t in (
            ('conformers', 'Conformer search (GOAT)'), ('xtb_preopt', 'xTB pre-optimisation'), ('optimise', 'DFT optimisation'), ('freq', 'Frequencies'),
            ('tddft', 'TDDFT excited states'), ('esd', 'Vibronic band (ESD)'), ('steom', 'DLPNO-STEOM-CCSD'))}
        grid = QtWidgets.QGridLayout()
        for k, (key, cb) in enumerate(self.steps_box.items()):
            grid.addWidget(cb, k // 2, k % 2)
        steps_w = QtWidgets.QWidget()
        steps_w.setLayout(grid)
        self.opt_fun = _combo(protocols.FUNCTIONALS, editable=True)
        self.opt_basis = _combo(protocols.BASES, editable=True)
        self.disp = _combo(['D3BJ', 'D4', 'D3ZERO', ''], editable=True)
        self.td_fun = _combo(protocols.FUNCTIONALS, editable=True)
        self.td_basis = _combo(protocols.BASES, editable=True)
        self.nroots = _spin(1, 50, 5)
        self.tda = QtWidgets.QCheckBox('TDA')
        self.extra = QtWidgets.QLineEdit()
        self.extra.setPlaceholderText('extra keywords for the ! line, e.g. DefGrid3')
        self.nprocs = _spin(1, os.cpu_count() or 64, self.s.nprocs)
        self.maxcore = _spin(200, 64000, self.s.maxcore)
        self.maxcore.setSuffix(' MB/core')
        # approximations (manual sections 2.8, 2.10, 2.11, 2.7)
        self.ri = _combo(list(protocols.RI_MODES))
        for k, (_, what) in enumerate(protocols.RI_MODES.values()):
            self.ri.setItemData(k, what, QtCore.Qt.ItemDataRole.ToolTipRole)
        self.aux = _combo(list(protocols.AUX_CHOICES), editable=True)
        self.aux.setToolTip('auto: def2/J (def2/JK for RI-JK), plus the matching /C set for double hybrids; AutoAux if there is none')
        self.grid = _combo(['ORCA default (DefGrid2)', 'DefGrid1', 'DefGrid2', 'DefGrid3'])
        self.grid.setToolTip('DefGrid1 is small and fast, DefGrid3 large and conservative (manual 2.11)')
        self.scf_conv = _combo(list(protocols.SCF_CONV), 'TightSCF')
        self.opt_conv = _combo(['normal'] + list(protocols.OPT_CONV[1:]))
        self.scf_solver = _combo(['ORCA default'] + list(protocols.SCF_SOLVERS[1:]))
        self.scf_solver.setToolTip('SmartSCF: the new ORCA 7 solver; SlowConv/VerySlowConv are legacy damping presets')
        self.gpu = QtWidgets.QCheckBox('GPU (NVIDIA cuEST, RI-JK only)')
        has_cuest = any('cuest' in d.lower() for d in self.s.extra_libs)
        self.gpu.setEnabled(has_cuest)
        self.gpu.setToolTip('Wrong energies with range-separated functionals in ORCA 7.0; fine for B3LYP, PBE0, HF'
                            if has_cuest else 'cuEST was not found (Settings > extra library folders)')
        approx = QtWidgets.QGroupBox('Approximations')
        approx.setObjectName('sub')
        af = QtWidgets.QFormLayout()
        af.addRow('Integrals', _row(self.ri, 'aux basis', self.aux))
        af.addRow('Grid', _row(self.grid, 'SCF solver', self.scf_solver))
        af.addRow('Convergence', _row(self.scf_conv, 'optimisation', self.opt_conv))
        af.addRow('', self.gpu)
        inner = QtWidgets.QWidget()
        inner.setLayout(af)
        al = QtWidgets.QVBoxLayout(approx)
        al.addWidget(inner)
        self.job_name = QtWidgets.QLineEdit()
        self.job_name.setPlaceholderText('job name (default: molecule_preset)')
        self.notes = _wrap('')
        self.notes.setObjectName('note')
        self.block_label = _wrap('')
        self.block_label.setObjectName('blocker')
        self.block_label.setVisible(False)
        form.addRow('Preset', self.preset)
        form.addRow(self.preset_text)
        form.addRow('Steps', steps_w)
        form.addRow('Solvent', _row(self.solvent, self.smd))
        form.addRow('Geometry method', _row(self.opt_fun, self.opt_basis, self.disp))
        form.addRow('Excited states', _row(self.td_fun, self.td_basis, 'roots', self.nroots, self.tda))
        form.addRow(approx)
        form.addRow('Extra keywords', self.extra)
        form.addRow('Resources', _row(self.nprocs, 'cores', self.maxcore, None))
        form.addRow('Job name', self.job_name)
        form.addRow(self.block_label)
        form.addRow(self.notes)
        for w in [self.solvent, self.opt_fun, self.opt_basis, self.disp, self.td_fun, self.td_basis, self.ri, self.aux,
                  self.grid, self.scf_conv, self.opt_conv, self.scf_solver]:
            w.currentTextChanged.connect(self.mark_stale)
        for w in [self.smd, self.tda, self.gpu, *self.steps_box.values()]:
            w.toggled.connect(self.mark_stale)
        for w in [self.nroots, self.nprocs, self.maxcore]:
            w.valueChanged.connect(self.mark_stale)
        self.extra.textChanged.connect(self.mark_stale)
        # inputs preview
        right = QtWidgets.QGroupBox('ORCA inputs (you can edit them before running)')
        rl = QtWidgets.QVBoxLayout(right)
        self.input_tabs = QtWidgets.QTabWidget()
        self.stale_label = QtWidgets.QLabel('')
        self.stale_label.setObjectName('muted')
        refresh = QtWidgets.QPushButton('Write the inputs again from the options')
        refresh.setToolTip('Drops your own edits')
        refresh.clicked.connect(lambda: self.make_preview(keep_edits=False))
        only = QtWidgets.QPushButton('Create job folder only')
        only.clicked.connect(lambda: self.submit(run=False))
        run = self.run_btn = QtWidgets.QPushButton('Run')
        run.setObjectName('primary')
        run.clicked.connect(lambda: self.submit(run=True))
        rl.addWidget(self.input_tabs, 1)
        rl.addWidget(self.stale_label)
        rl.addWidget(_row(refresh, None, only, run))
        page.addWidget(left)
        page.addWidget(mid)
        page.addWidget(right)
        page.setSizes([380, 470, 550])
        return page

    def show_settings_messages(self):
        msgs = self.s.problems()
        if msgs:
            QtWidgets.QMessageBox.warning(self, 'Settings', '\n'.join(msgs))

    def edit_settings(self):
        d = SettingsDialog(self.s, self)
        if d.exec():
            self.s = d.result_settings()
            self.s.save()
            self.nprocs.setValue(self.s.nprocs)
            self.maxcore.setValue(self.s.maxcore)
            self.refresh_jobs()
            self.update_header()

    def open_file(self):
        path, _ = QtWidgets.QFileDialog.getOpenFileName(
            self, 'Open a structure', os.path.expanduser('~'),
            'Structures (*.sed *.mol *.sdf *.sd *.smi *.smiles *.xyz);;All files (*)')
        if path:
            try:
                self.set_molecules(structure.load(path, self.s.kekulex_dir))
            except Exception as e:
                QtWidgets.QMessageBox.warning(self, 'Could not read the file', str(e))

    def use_smiles(self):
        try:
            self.set_molecules(structure.from_smiles(self.smiles_in.text().strip(), 'molecule'))
        except Exception as e:
            QtWidgets.QMessageBox.warning(self, 'SMILES', str(e))

    def set_molecules(self, mols):
        self.mols = mols
        self.mol_combo.blockSignals(True)
        self.mol_combo.clear()
        for m in mols:
            self.mol_combo.addItem(f'{m.name}: {m.formula()}' + (f'  ({m.smiles()})' if m.mol is not None else ''))
        self.mol_combo.blockSignals(False)
        self.pick_molecule(0)

    def pick_molecule(self, i):
        if not (0 <= i < len(self.mols)):
            return
        self.mol = self.mols[i]
        self.charge.setValue(self.mol.charge)
        self.mult.setValue(self.mol.mult)
        self.show_info()
        self.view.show_structure(self.mol)
        self.mark_stale()

    def charge_changed(self, *_):
        """A new charge changes the electron count: keep the multiplicity possible (singlet <-> doublet)."""
        if self.mol is not None:
            self.mol.charge = self.charge.value()
            if self.mol.check_spin():
                self.mult.blockSignals(True)
                self.mult.setValue(structure.Structure.lowest_mult(self.mol.electrons()))
                self.mult.blockSignals(False)
        self.mark_stale()

    def show_info(self):
        m = self.mol
        txt = [f'<b>{m.formula()}</b>', f'heavy atoms: {structure.heavy_atoms(m)}']
        if m.mol is not None and m.smiles():
            txt.append(f'SMILES: {m.smiles()}')
        txt.append('3D geometry: ' + (m.method if m.xyz else 'none yet (press Build 3D)'))
        txt += m.notes
        self.info.setText('<br>'.join(txt))

    def build(self):
        if self.mol is None or self.mol.mol is None:
            QtWidgets.QMessageBox.information(self, 'Build 3D', 'Open a structure with bonds first (an .xyz already '
                                                                'has its geometry).')
            return
        QtWidgets.QApplication.setOverrideCursor(QtCore.Qt.CursorShape.WaitCursor)
        try:
            structure.build3d(self.mol, minimise=self.minimise.isChecked(), n_confs=self.nconfs.value())
        except Exception as e:
            QtWidgets.QMessageBox.warning(self, 'Build 3D', str(e))
        finally:
            QtWidgets.QApplication.restoreOverrideCursor()
        self.show_info()
        self.view.show_structure(self.mol)
        self.mark_stale()

    def save_xyz(self):
        if self.mol is None or not self.mol.xyz:
            return
        path, _ = QtWidgets.QFileDialog.getSaveFileName(self, 'Save .xyz', self.mol.name + '.xyz', 'XYZ (*.xyz)')
        if path:
            with open(path, 'w') as f:
                f.write(self.mol.xyz_text())

    # ---- options -> inputs ----------------------------------------------------------------------------------------
    def apply_preset(self):
        name = self.preset.currentText()
        c = protocols.preset(name)
        self.preset_text.setText(protocols.PRESETS[name][0])
        for key, cb in self.steps_box.items():
            cb.blockSignals(True)
            cb.setChecked(getattr(c, key))
            cb.blockSignals(False)
        self.smd.setChecked(c.smd)
        self.opt_fun.setCurrentText(c.opt_functional)
        self.opt_basis.setCurrentText(c.opt_basis)
        self.disp.setCurrentText(c.dispersion)
        self.td_fun.setCurrentText(c.td_functional)
        self.td_basis.setCurrentText(c.td_basis)
        self.nroots.setValue(c.nroots)
        self.tda.setChecked(c.tda)
        self.mark_stale()

    def calc(self):
        solv = self.solvent.currentText()
        return protocols.Calc(
            charge=self.charge.value(), mult=self.mult.value(), nprocs=self.nprocs.value(),
            maxcore=self.maxcore.value(), solvent='' if solv == 'gas phase' else solv, smd=self.smd.isChecked(),
            opt_functional=self.opt_fun.currentText().strip(), opt_basis=self.opt_basis.currentText().strip(),
            dispersion=self.disp.currentText().strip(), td_functional=self.td_fun.currentText().strip(),
            td_basis=self.td_basis.currentText().strip(), nroots=self.nroots.value(), tda=self.tda.isChecked(),
            extra_keywords=self.extra.text().strip(), ri=self.ri.currentText(), aux=self.aux.currentText().strip(),
            grid='' if self.grid.currentIndex() == 0 else self.grid.currentText(),
            scf_conv=self.scf_conv.currentText(), opt_conv='' if self.opt_conv.currentIndex() == 0 else
            self.opt_conv.currentText(), scf_solver='' if self.scf_solver.currentIndex() == 0 else
            self.scf_solver.currentText(), gpu=self.gpu.isChecked(),
            **{k: cb.isChecked() for k, cb in self.steps_box.items()})

    def mark_stale(self, *_):
        self.preview_stale = True
        self.make_preview()

    def edited(self):
        """{step name: (text Manta wrote, text as edited)} of the inputs changed by hand."""
        return {st.name: (st.text, e.toPlainText()) for st, e in zip(self.steps, self.editors)
                if e.toPlainText().strip() != st.text.strip()}

    def make_preview(self, keep_edits=True):
        c = self.calc()
        mine, lost = self.edited() if keep_edits else {}, []
        own = protocols.has_own_dispersion(c.opt_functional)
        self.disp.setEnabled(not own)
        self.disp.setToolTip(f'{c.opt_functional} includes its own dispersion' if own else '')
        self.steps = protocols.steps(c, self.s.ram_mb, structure.double_bonds(self.mol) if self.mol else ())
        self.input_tabs.clear()
        self.editors = []
        for st in self.steps:
            wrote, now = mine.get(st.name, ('', ''))
            e = InputEditor(now if now and wrote == st.text else st.text, self.manual)
            if now and wrote != st.text:                    # the options changed this very input
                lost.append(st.name)
            e.lookup.connect(self.look_up)
            self.input_tabs.addTab(e, st.name)
            self.editors.append(e)
        notes = protocols.notes(c, self.s.ram_mb)
        if self.mol is not None:
            self.mol.charge, self.mol.mult = c.charge, c.mult
            spin = self.mol.check_spin()
            if spin:
                notes.insert(0, spin)
            if self.mol.guessed:
                notes.insert(0, self.mol.guessed)
            self.shell.setText(spin or self.mol.shell())
        self.check_blockers(c)
        self.notes.setText('\n'.join('• ' + n for n in notes))
        self.preview_stale = False
        self.stale_label.setText(' → '.join(st.title for st in self.steps) +
                                 (f'\nYour edits to {", ".join(lost)} were replaced: the options changed that input.'
                                  if lost else ''))

    def check_blockers(self, c=None):
        self.blocked = protocols.blockers(c or self.calc(), self.s.ram_mb)
        self.run_btn.setEnabled(not self.blocked)
        self.run_btn.setToolTip('\n'.join(self.blocked))
        self.block_label.setText('\n'.join('Cannot run: ' + b for b in self.blocked))
        self.block_label.setVisible(bool(self.blocked))

    def submit(self, run):
        if self.mol is None or not self.mol.xyz:
            QtWidgets.QMessageBox.information(self, 'No geometry', 'Open a structure and build its 3D geometry first '
                                                                   '(or open an .xyz).')
            return
        if not self.steps:
            QtWidgets.QMessageBox.information(self, 'Nothing to do', 'Choose at least one step.')
            return
        spin = self.mol.check_spin()
        if spin:
            QtWidgets.QMessageBox.warning(self, 'Charge and multiplicity', spin)
            return
        if run and getattr(self, 'blocked', None):
            QtWidgets.QMessageBox.warning(self, 'Cannot run', '\n'.join(self.blocked))
            return
        problems = self.s.problems()
        if run and problems:
            QtWidgets.QMessageBox.warning(self, 'Cannot run', '\n'.join(problems) + '\n\nFix it in File > Settings.')
            return
        for st, e in zip(self.steps, self.editors):          # the inputs as edited
            st.text = e.toPlainText()
        name = self.job_name.text().strip() or f'{self.mol.name}_{self.preset.currentText().split()[0]}'
        d = runner.prepare(self.s, self.mol, self.steps, name, self.calc())
        if run:
            try:
                how = runner.start(d)
            except Exception as e:
                QtWidgets.QMessageBox.warning(self, 'Could not start', str(e))
                return
            msg = f'Started in {d} ({how}). It keeps running if you close this window.'
            if self.s.system == 'WSL':
                msg += '\n\nManta holds WSL open until the queue is empty. Shutting down Windows or "wsl --shutdown" stops it.'
            QtWidgets.QMessageBox.information(self, 'Job started', msg)
        else:
            QtWidgets.QMessageBox.information(self, 'Job folder written', f'{d}\n\nRun it with: bash {d}/run.sh')
        self.refresh_jobs()
        self.tabs.setCurrentIndex(1)

    # ---- jobs page --------------------------------------------------------------------------------------------------
    def _jobs_page(self):
        page = QtWidgets.QSplitter(QtCore.Qt.Orientation.Vertical)
        top = QtWidgets.QWidget()
        tl = QtWidgets.QVBoxLayout(top)
        self.table = QtWidgets.QTableWidget(0, 6)
        self.table.setHorizontalHeaderLabels(['Job', 'Molecule', 'State', 'Step', 'Time', 'Folder'])
        self.table.horizontalHeader().setSectionResizeMode(5, QtWidgets.QHeaderView.ResizeMode.Stretch)
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectionBehavior.SelectRows)
        self.table.setEditTriggers(QtWidgets.QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.verticalHeader().setVisible(False)
        self.table.setShowGrid(False)
        self.table.itemSelectionChanged.connect(self.show_result)
        b_refresh = QtWidgets.QPushButton('Refresh')
        b_refresh.clicked.connect(self.refresh_jobs)
        b_run = QtWidgets.QPushButton('Start / continue')
        b_run.setToolTip('Finished steps are kept; an unfinished optimisation goes on from its last geometry')
        b_run.clicked.connect(self.restart_job)
        b_cancel = QtWidgets.QPushButton('Cancel')
        b_cancel.setObjectName('danger')
        b_cancel.clicked.connect(self.cancel_job)
        b_open = QtWidgets.QPushButton('Open folder')
        b_open.clicked.connect(self.open_folder)
        tl.addWidget(self.table)
        b_cmp = QtWidgets.QPushButton('Compare with experiment…')
        b_cmp.clicked.connect(self.compare_dialog)
        tl.addWidget(_row(b_refresh, b_run, b_cancel, b_open, b_cmp, None))
        bottom = QtWidgets.QSplitter()
        self.result_text = QtWidgets.QTextBrowser()
        plot_w = QtWidgets.QWidget()
        pl = QtWidgets.QVBoxLayout(plot_w)
        self.plot = SpectrumPlot()
        self.plot.show([])
        self.result_text.setHtml(f'<p style="color:{theme.MUTED}">Select a job above to see its energies, excited '
                                 'states and spectrum.</p>')
        self.exp_nm = QtWidgets.QDoubleSpinBox()
        self.exp_nm.setRange(0, 2000)
        self.exp_nm.setSuffix(' nm')
        self.exp_nm.setSpecialValueText('none')
        self.exp_nm.setKeyboardTracking(False)              # 4, 47, 473: only the finished number counts
        self.exp_nm.valueChanged.connect(self.experiment_changed)
        self.width_ev = QtWidgets.QDoubleSpinBox()
        self.width_ev.setRange(0.05, 1.0)
        self.width_ev.setSingleStep(0.05)
        self.width_ev.setValue(0.30)
        self.width_ev.setSuffix(' eV FWHM')
        self.width_ev.valueChanged.connect(self.show_result)
        pl.addWidget(self.plot, 1)
        pl.addWidget(_row('Experimental λmax', self.exp_nm, 'Broadening', self.width_ev, None))
        bottom.addWidget(self.result_text)
        bottom.addWidget(plot_w)
        bottom.setSizes([600, 700])
        page.addWidget(top)
        page.addWidget(bottom)
        page.setSizes([300, 550])
        return page

    def refresh_jobs(self):
        keep = self.selected_job()
        dirs = runner.jobs(self.s.jobs_dir)
        self.table.blockSignals(True)
        self.table.setRowCount(len(dirs))
        for r, d in enumerate(dirs):
            meta = runner.read_meta(d) or {}
            state, step, secs = runner.status(d)
            vals = [meta.get('name', ''), f"{meta.get('molecule', '')} {meta.get('formula', '')}", state, step,
                    time.strftime('%H:%M:%S', time.gmtime(secs)) if secs else '', d]
            for c, v in enumerate(vals):
                it = QtWidgets.QTableWidgetItem(v)
                it.setData(QtCore.Qt.ItemDataRole.UserRole, d)
                if c == 2:
                    fg, dot = theme.STATE_COLOURS.get(state, theme.STATE_COLOURS['new'])
                    it.setText(f'●  {v}')
                    it.setForeground(QtGui.QColor(fg))
                self.table.setItem(r, c, it)
            if d == keep:
                self.table.selectRow(r)
        self.table.blockSignals(False)
        self.table.resizeColumnsToContents()
        self.update_header(dirs)
        if keep:
            self.show_result()

    def selected_job(self):
        rows = self.table.selectionModel().selectedRows() if self.table.selectionModel() else []
        return self.table.item(rows[0].row(), 0).data(QtCore.Qt.ItemDataRole.UserRole) if rows else None

    def restart_job(self):
        d = self.selected_job()
        if d and runner.status(d)[0] not in ('running', 'queued'):
            if os.path.exists(os.path.join(d, 'status.log')):
                os.rename(os.path.join(d, 'status.log'), os.path.join(d, f'status.{int(time.time())}.log'))
            runner.start(d)
            self.refresh_jobs()

    def cancel_job(self):
        d = self.selected_job()
        if d and QtWidgets.QMessageBox.question(self, 'Cancel', f'Stop {os.path.basename(d)}?') == \
                QtWidgets.QMessageBox.StandardButton.Yes:
            runner.cancel(d)
            self.refresh_jobs()

    def open_folder(self):
        d = self.selected_job()
        if not d:
            return
        if self.s.system == 'WSL':
            win = subprocess.run(['wslpath', '-w', d], capture_output=True, text=True).stdout.strip()
            subprocess.Popen(['explorer.exe', win])
        else:
            QtGui.QDesktopServices.openUrl(QtCore.QUrl.fromLocalFile(d))

    def show_result(self, *_):
        d = self.selected_job()
        if not d:
            return
        meta = runner.read_meta(d) or {}
        state, step, secs = runner.status(d)
        html = [f"<h3>{meta.get('name')}</h3>",
                f"{meta.get('molecule')} {meta.get('formula')}, charge {meta.get('charge')}, "
                f"multiplicity {meta.get('mult')}<br>start geometry: {meta.get('geometry')}<br>"
                f"<b>{state}</b> {step}<br>"]
        curves, sticks, weak = [], [], None
        exp = meta.get('exp_nm')
        self.exp_nm.blockSignals(True)
        self.exp_nm.setValue(exp or 0)
        self.exp_nm.blockSignals(False)
        for st in meta.get('steps', []):
            r = parse.step_result(d, st['name'])
            html.append(f"<p><b>{st['name']}</b> – {st['title']}: ")
            if not r['ran']:
                html.append('not run yet</p>')
                continue
            html.append('finished' if r['ok'] else (f'<span style="color:{theme.RED}">' + (r['error'] or 'running or '
                                                                                         'stopped') + '</span>'))
            if r['energy'] is not None:
                html.append(f"<br>E = {r['energy']:.6f} Eh")
            if r.get('converged') is False and r['ok']:
                html.append('<br>did not fully converge (only a starting point for the DFT optimisation)'
                            if st['name'].endswith('xtb_opt') else
                            f'<br><span style="color:{theme.RED}">optimisation did not converge</span>: '
                            'the job goes on from its last geometry with Start / continue')
            geo = os.path.join(d, st['name'] + '.xyz')
            if 'converged' in r and r['ok'] and not st['name'].endswith('xtb_opt') and os.path.exists(geo):
                html += [f'<br><span style="color:{theme.RED}">Check the shape:</span> {n}'
                         for n in structure.shape_notes(meta.get('smiles'), geo)]
            if r.get('s2'):
                val, ideal = r['s2']
                bad = ideal is not None and val - ideal > 0.1
                html.append(f"<br>&lt;S²&gt; = {val:.4f}" + (f" (ideal {ideal:.4f})" if ideal is not None else '') +
                            (f' <span style="color:{theme.RED}">spin contaminated</span>' if bad else ''))
            if r['ensemble']:
                near = sum(1 for e, _ in r['ensemble'] if e < 1)
                html.append(f"<br>{len(r['ensemble'])} conformers, {near} within 1 kcal/mol; the lowest "
                            f"({r['ensemble'][0][1]:.0f} % of the population by xTB) goes on")
            if r['imaginary'] is not None:
                html.append('<br>imaginary modes: ' + (', '.join(f'{v:.1f}' for v in r['imaginary']) or 'none'))
            if r['states']:
                html.append('<table cellpadding=3><tr><th>state</th><th>eV</th><th>nm</th><th>f</th></tr>')
                for s_, ev, nm, f in r['states'][:10]:
                    html.append(f'<tr><td>{s_}</td><td>{ev:.3f}</td><td>{nm:.1f}</td><td>{f:.3f}</td></tr>')
                html.append('</table>')
                bright = parse.match_state(r['states'], exp)
                top = max(x[3] for x in r['states'])
                if exp:
                    err = bright[1] - parse.NM_EV / exp
                    html.append(f"state {bright[0]} ({bright[2]:.1f} nm, the strongest near the measured band) vs experiment {exp:g} nm: "
                                f"{err:+.2f} eV")
                if 'esd' not in st['name']:                 # the ESD run's own TDDFT is shown as its band
                    eps = parse.epsilon(r['states'], self.width_ev.value(), hi=max(800, r['states'][0][2] + 150))
                    peak = max(y for _, y in eps)
                    curves.append((st['title'].split(' (')[0], eps))
                    faint = bright if exp else r['states'][0]
                    if 1e-7 < faint[3] < 0.05 * top and not weak:      # a forbidden band would be a flat line
                        k = 10 ** round(math.log10(0.5 * top / faint[3]))
                        near = [(nm, y * k) for nm, y in
                                parse.epsilon([faint], self.width_ev.value(), hi=max(800, faint[2] + 150))]
                        weak = (f'state {faint[0]}, ×{k}', near)
                    sticks = sticks or [(nm, f) for _, _, nm, f in r['states']]
            if r.get('active'):
                low = [a for a in r['active'] if a < 96]
                html.append('<br>STEOM active character: ' + ', '.join(f'{a:.1f} %' for a in r['active']) +
                            (f' <span style="color:{theme.RED}">(below 96 %: not converged in the active space)</span>'
                             if low else ''))
            if r.get('esd'):
                vert, e00, top = r['esd']
                if vert and top:
                    html.append(f'<br>vertical {1e7 / vert:.1f} nm, 0-0 {1e7 / e00:.1f} nm, band maximum '
                                f'{1e7 / top:.1f} nm<br>vibronic shift (max − vertical) {(top - vert) / 8065.54:+.3f} '
                                'eV: add it to the TDDFT excitation energy')
                spec = r['spectrum']
                if spec:
                    m = max(v for _, v in spec) or 1
                    curves.append((st['title'].split(' (')[0].replace(' absorption band', ' band (ESD)'), [(1e7 / e, v / m) for e, v in spec if e > 0]))
            html.append('</p>')
        self.result_text.setHtml(''.join(html))
        tall = {lab: 0.02 * max((p[1] for p in pts), default=0) for lab, pts in curves}
        lo = min((p[0] for lab, pts in curves for p in pts if p[1] > tall[lab]), default=200)
        hi = max((p[0] for lab, pts in curves for p in pts if p[1] > tall[lab]), default=800)
        esd = any('(ESD)' in lab for lab, _ in curves)
        if weak and not esd:
            curves.append(weak)
            hi = max(hi, max((p[0] for p in weak[1] if p[1] > 0.02 * peak), default=hi))
        if esd:                                             # an ESD band has no absolute scale: compare shapes
            curves = [(lab, [(x, y / (max((q for _, q in pts), default=0) or 1)) for x, y in pts])
                      for lab, pts in curves]
        self.plot.show([(lab, [p for p in pts if lo - 30 <= p[0] <= hi + 30]) for lab, pts in curves], sticks, exp,
                       absolute=not esd)

    def experiment_changed(self, nm):
        d = self.selected_job()
        if d:
            runner.set_experiment(d, nm or None)
            self.show_result()

    def compare_dialog(self):
        rows = runner.comparison(self.s.jobs_dir)
        if not rows:
            QtWidgets.QMessageBox.information(self, 'Compare with experiment', 'No finished spectrum has a measured value '
                                              'yet. Select a job and fill in "Experimental λmax" below its spectrum.')
            return
        table = parse.compare([r[:3] for r in rows])[0]
        dlg = QtWidgets.QDialog(self)
        dlg.setWindowTitle('Compare with experiment')
        dlg.resize(980, 520)
        lay = QtWidgets.QVBoxLayout(dlg)
        head = ['Job', 'Calculated nm', 'Measured nm', 'Error eV', 'f', 'Shape', 'Method']
        notes = [runner.job_shape(os.path.join(self.s.jobs_dir, r[0])) for r in rows]
        good = [r[:3] for r, note in zip(rows, notes) if not note]
        _, mean, mae = parse.compare(good)
        cells = [[n, f'{c:.1f}', f'{e:g}', f'{err:+.2f}', f'{r[3]:.3f}', 'check' if note else '', r[4]]
                 for (n, c, e, err), r, note in zip(table, rows, notes)]
        t = QtWidgets.QTableWidget(len(cells), len(head))
        t.setHorizontalHeaderLabels(head)
        t.setEditTriggers(QtWidgets.QAbstractItemView.EditTrigger.NoEditTriggers)
        t.verticalHeader().setVisible(False)
        for i, row in enumerate(cells):
            for j, v in enumerate(row):
                t.setItem(i, j, QtWidgets.QTableWidgetItem(v))
                t.item(i, j).setToolTip(' '.join(notes[i]))
        t.resizeColumnsToContents()
        lay.addWidget(t, 1)
        average = (f'{len(good)} jobs: mean error {mean:+.2f} eV, mean absolute error {mae:.2f} eV. ' if good else '')
        lay.addWidget(_wrap(average + 'Positive: calculated too blue. These are vertical energies set against band maxima.' +
                            (' Rows marked "check" are left out of the average: another isomer, a folded or twisted chain or a stacked ring '
                             'can make good agreement an accident. Point at the row for the reason.' if any(notes) else '')))
        save = QtWidgets.QPushButton('Save as CSV…')

        def write():
            path, _ = QtWidgets.QFileDialog.getSaveFileName(dlg, 'Save comparison', 'comparison.csv', 'CSV (*.csv)')
            if path:
                with open(path, 'w', newline='') as f:
                    csv.writer(f).writerows([head] + cells)
        save.clicked.connect(write)
        lay.addWidget(_row(save, None))
        dlg.exec()

    # ---- manual page --------------------------------------------------------------------------------------------
    def _manual_page(self):
        page = QtWidgets.QSplitter()
        left = QtWidgets.QWidget()
        ll = QtWidgets.QVBoxLayout(left)
        ll.setContentsMargins(0, 0, 0, 0)
        self.man_query = QtWidgets.QLineEdit()
        self.man_query.setPlaceholderText('Search the ORCA 7.0 manual (e.g. HessFlag, STEOM, SMD solvent)')
        self.man_query.setClearButtonEnabled(True)
        self.man_query.returnPressed.connect(self.search_manual)
        self.man_results = QtWidgets.QListWidget()
        self.man_results.setWordWrap(True)
        self.man_results.currentItemChanged.connect(self.open_manual_hit)
        self.man_results.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.man_results.setWordWrap(True)
        self.man_info = QtWidgets.QLabel()
        self.man_info.setObjectName('muted')
        ll.addWidget(self.man_query)
        ll.addWidget(self.man_info)
        ll.addWidget(self.man_results, 1)
        self.man_view = QtWidgets.QTextBrowser()
        self.man_view.setOpenExternalLinks(True)
        self.man_view.document().setDefaultStyleSheet(mdview.stylesheet())
        page.addWidget(left)
        page.addWidget(self.man_view)
        page.setSizes([430, 1000])
        if self.manual.available():
            self.man_info.setText(f'{len(self.manual.sections)} sections, {len(self.manual.simple_keywords())} '
                                  'keywords indexed. Browse below or search.')
            for fn, title in self.manual.titles():
                it = QtWidgets.QListWidgetItem(title)
                it.setData(QtCore.Qt.ItemDataRole.UserRole, (fn, ''))
                self.man_results.addItem(it)
        else:
            self.man_info.setText('The Markdown manual was not found in docs/orca7-manual.')
        return page

    def search_manual(self, query=None, keyword=False):
        q = (query if isinstance(query, str) else self.man_query.text()).strip()
        self.man_results.clear()
        if not q:
            for fn, title in self.manual.titles():
                it = QtWidgets.QListWidgetItem(title)
                it.setData(QtCore.Qt.ItemDataRole.UserRole, (fn, ''))
                self.man_results.addItem(it)
            return
        first = []
        if keyword:                                         # sections whose example inputs use the keyword
            for sec in self.manual.keyword_sections(q):
                fn = sec + '.md'
                if fn in self.manual.sections:
                    first.append(fn)
                    it = QtWidgets.QListWidgetItem(f'★ {self.manual.sections[fn][0]}\nused in an example input')
                    it.setData(QtCore.Qt.ItemDataRole.UserRole, (fn, q))
                    self.man_results.addItem(it)
        hits = [h for h in self.manual.search(q) if h.file not in first]
        for h in hits:
            it = QtWidgets.QListWidgetItem(f'{h.title}\n{h.snippet[:190]}')
            it.setData(QtCore.Qt.ItemDataRole.UserRole, (h.file, q))
            self.man_results.addItem(it)
        self.man_info.setText(f'{self.man_results.count()} sections mention "{q}"')
        if self.man_results.count():
            self.man_results.setCurrentRow(0)

    def open_manual_hit(self, item, _=None):
        if item is None:
            return
        fn, q = item.data(QtCore.Qt.ItemDataRole.UserRole)
        self.man_view.setHtml(mdview.to_html(self.manual.text(fn)))
        if q:
            self.man_view.moveCursor(QtGui.QTextCursor.MoveOperation.Start)
            words = q.split()
            if not self.man_view.find(q):
                self.man_view.find(words[0])
            sel = []
            doc = self.man_view.document()
            for w in words:
                c = doc.find(w)
                n = 0
                while not c.isNull() and n < 300:
                    es = QtWidgets.QTextEdit.ExtraSelection()
                    es.cursor = c
                    es.format.setBackground(QtGui.QColor('#FFE9A8'))
                    sel.append(es)
                    c = doc.find(w, c)
                    n += 1
            self.man_view.setExtraSelections(sel)

    def look_up(self, word):
        word = word.strip()
        if not word:
            return
        self.tabs.setCurrentIndex(2)
        self.man_query.setText(word)
        self.search_manual(word, keyword=True)

    # ---- header and launcher ----------------------------------------------------------------------------------
    def update_header(self, dirs=None):
        dirs = runner.jobs(self.s.jobs_dir) if dirs is None else dirs
        ver = settings_mod.orca_version(self.s.orca_dir)
        items = [f'ORCA {ver}' if ver else 'ORCA not found', f'{self.s.nprocs} cores, {self.s.maxcore} MB per core',
                 f'jobs in {self.s.jobs_dir}']
        states = [runner.status(d)[0] for d in dirs[:30]]
        busy = [f'{states.count(k)} {k}' for k in ('running', 'queued') if k in states]
        if busy:
            items.insert(0, ', '.join(busy))
        probs = self.s.problems()
        self.status.set_items(items, (probs[0] + '  (File > Settings)') if probs else '')

    def change_text_size(self, step):
        size = 12 if step == 0 else theme.SIZE + step
        size = theme.set_size(QtWidgets.QApplication.instance(), size)
        self.s.font_size = size
        self.s.save()
        self.man_view.document().setDefaultStyleSheet(mdview.stylesheet())
        if self.man_results.currentItem():
            self.open_manual_hit(self.man_results.currentItem())
        self.make_preview()                                 # editors take the new monospace size
        self.show_result()                                  # plots take the new size
        self.status.showMessage(f'Text size {size} pt', 2500)

    def install_launcher(self):
        path = settings_mod.install_desktop_entry()
        QtWidgets.QMessageBox.information(
            self, theme.APP_NAME, f'Added {path}.\n\nOn WSL it appears in the Windows Start menu under your Linux '
                                  'distribution after a moment (it may need a WSL restart).')
