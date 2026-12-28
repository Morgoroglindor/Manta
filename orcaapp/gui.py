"""gui.py - the window: Structure (open a Kekulex drawing, MOL/SDF, SMILES or XYZ; build 3D), Calculation (a preset,
its options, the inputs it will write), Jobs (the queue and the results of a job, with the spectrum)."""
import csv
import dataclasses
import math
import os
import re
import subprocess
import sys
import time

import win_shell

import numpy as np
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from PyQt6 import QtCore, QtGui, QtWidgets

from . import machines, mdview, manual as manual_mod, parse, protocols, results as parse_results, remote, runner, settings as settings_mod, structure, theme
from .background import background
from .editor import InputEditor
from .files_gui import FilesPage
from .machines_gui import MachinesDialog
from .molview import MolView
from .panels import PANELS
from .terminal import TerminalPage
from .tools import Average, Batch, Reaction, RedoxPka, files_for, potential, redox_pka, steps_for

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


def _shrinkable(widget, letters=7):
    """Lets every drop-down list inside widget be narrower than its longest entry.

    A QComboBox will not, by default, be narrower than the longest thing in its list, and the rows of the
    calculation options put two of them side by side: with the basis sets and methods spelled out in full
    those rows alone came to 611 pixels, and the window would not go below 2053 on any screen. Now a list
    shows what fits and the full entry when it is opened, and on hover says its whole choice when that was
    cut short, above whatever explanation the list already gave.
    """
    for c in widget.findChildren(QtWidgets.QComboBox):
        c.setSizeAdjustPolicy(QtWidgets.QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon)
        c.setMinimumContentsLength(letters)
        c.view().setTextElideMode(QtCore.Qt.TextElideMode.ElideNone)
        c.installEventFilter(_FULL_CHOICE)


def _cut_short(c):
    """Whether a drop-down is too narrow to show the whole of what is chosen in it."""
    opt = QtWidgets.QStyleOptionComboBox()
    c.initStyleOption(opt)
    room = c.style().subControlRect(QtWidgets.QStyle.ComplexControl.CC_ComboBox, opt,
                                    QtWidgets.QStyle.SubControl.SC_ComboBoxEditField, c).width()
    return c.fontMetrics().horizontalAdvance(c.currentText()) > room


def full_choice_tip(c):
    """What hovering over a drop-down shows: its own explanation, and the whole choice first when that was cut.

    Asked at the moment of hovering, so a preset that changes the choice without a signal is still told right,
    and a list's own tooltip is never written over.
    """
    own = c.toolTip()
    text = c.currentText()
    if text and _cut_short(c):
        return text + ('\n\n' + own if own else '')
    return own


class _FullChoice(QtCore.QObject):
    def eventFilter(self, obj, e):
        if e.type() == QtCore.QEvent.Type.ToolTip and isinstance(obj, QtWidgets.QComboBox):
            tip = full_choice_tip(obj)
            if tip:
                QtWidgets.QToolTip.showText(e.globalPos(), tip, obj)
            else:
                QtWidgets.QToolTip.hideText()
            return True
        return False


_FULL_CHOICE = _FullChoice()


def _scrolled(widget, least=300):
    """widget in a scroll area: a column that cannot be squeezed scrolls instead of making the window wider.

    The calculation page set its three columns side by side at their full width, so the window could not be
    narrower than all three together: 2053 pixels, when a 2560 x 1600 screen at 150 % leaves 1707 and a
    1366 x 768 laptop leaves 1366. Past what fits, the parts of the window that did not fit were simply lost
    off the edge of the screen.
    """
    area = QtWidgets.QScrollArea()
    area.setWidgetResizable(True)                            # as large as the room, when there is room
    area.setFrameShape(QtWidgets.QFrame.Shape.NoFrame)
    area.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarPolicy.ScrollBarAsNeeded)
    area.setVerticalScrollBarPolicy(QtCore.Qt.ScrollBarPolicy.ScrollBarAsNeeded)
    area.setWidget(widget)
    area.setMinimumWidth(min(least, widget.minimumSizeHint().width() + 20))
    return area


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
        self.manual = QtWidgets.QLineEdit(s.manual_dir)
        self.manual.setPlaceholderText(manual_mod.find() or 'not found: say where the manual folder is')
        self.jobs = QtWidgets.QLineEdit(s.jobs_dir)
        self.nprocs = _spin(1, os.cpu_count() or 64, s.nprocs)
        self.maxcore = _spin(200, 64000, s.maxcore)
        self.maxcore.setSuffix(' MB per core')
        self.ram = s.ram_mb
        self.msgs = _wrap('')
        self.msgs.setObjectName('note')

        def browse(edit):
            b = QtWidgets.QPushButton('…')
            b.setFixedWidth(36)
            b.setObjectName('mini')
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
        form.addRow('ORCA manual folder', browse(self.manual))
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
        if s.system == 'Windows':                           # ORCA belongs to the machines there (File > Machines)
            for w in (self.system, self.orca_dir.parentWidget(), self.mpi_dir.parentWidget(), self.mpi_version, self.libs, self.nprocs.parentWidget(),
                      self.maxcore.parentWidget(), detect, *([self.kekulex.parentWidget()] if getattr(sys, 'frozen', False) else [])):
                form.setRowVisible(w, False)
            self.resize(760, 200)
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
        self.manual.setText(s.manual_dir)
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
            manual_dir=self.manual.text().strip(),
            jobs_dir=self.jobs.text().strip(), nprocs=self.nprocs.value(), maxcore=self.maxcore.value(),
            ram_mb=self.ram)

    def check(self):
        s = self.result_settings()
        msgs = s.problems() + s.warnings()
        self.msgs.setText('Where ORCA is and what it may use is set for each machine in File > Machines.' if s.system == 'Windows' else
                          '\n'.join('• ' + m for m in msgs) if msgs else 'Everything needed was found.')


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


class _NoRecovery:
    """Stands in when autosave.py is not there, so the window works without it."""
    path = None

    def write(self, save):
        pass

    def clear(self):
        pass


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self, s):
        super().__init__()
        self.s = s
        self.machines = machines.load()
        self.syncing, self.last_sync, self.offline = set(), {}, {}
        self.states, self.product, self.tray = None, None, None
        self.mols = []
        self.mol = None
        self.steps, self.editors = [], []
        self.preview_stale = True
        self._autosaved = None
        try:                                                # the recovery copy of unsent work
            import autosave
            self._recovery = autosave.Slot()
        except ImportError:
            self._recovery = _NoRecovery()
        self.setWindowTitle(theme.APP_NAME)
        self.setWindowIcon(theme.icon())
        self.resize(1440, 920)                              # a first guess: fit_screen() decides once the pages exist
        self.manual = manual_mod.Manual(manual_mod.find(s.manual_dir) or manual_mod.DEFAULT_DIR)
        self.status = theme.StatusBar()
        self.setStatusBar(self.status)
        tabs = QtWidgets.QTabWidget()
        tabs.setDocumentMode(True)
        tabs.addTab(self._calc_page(), 'Structure and calculation')
        tabs.addTab(self._jobs_page(), 'Jobs and results')
        self.files = FilesPage(lambda: self.machines, lambda: runner.jobs(self.s.jobs_dir), self.manual)
        self.files.start_in = self.s.jobs_dir
        self.terminals = TerminalPage(lambda: self.machines)
        self.terminals.set_colours(s.terminal_colours, s.terminal_own if isinstance(s.terminal_own, dict) else {})
        self.terminals.changed = self.terminal_colours_changed
        self.files.terminal.connect(self.terminal_in)
        tabs.addTab(self.files, 'Files')
        tabs.addTab(self.terminals, 'Terminal')
        self.manual_page = self._manual_page()
        tabs.addTab(self.manual_page, 'ORCA manual')
        self.tabs = tabs
        self.fit_screen()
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
        m.addAction('Open an ORCA output…', 'Ctrl+Shift+O', self.open_output)
        m.addAction('Open an ORCA input…', self.open_input)
        m.addAction('Settings…', self.edit_settings)
        m.addAction('Machines…', self.edit_machines)
        m.addSeparator()
        m.addAction('Start here (projects and programs)…', self.open_home)
        m.addAction('Project…', self.open_project)
        m.addAction('Find a project…', self.open_library)
        m.addAction('Find in projects…', self.find_in_projects)
        m.addAction('Samples: what each one has…', self.open_samples)
        if self.s.system != 'Windows':
            m.addAction('Add Manta to the start menu', self.install_launcher)
        m.addSeparator()
        m.addAction('Quit', 'Ctrl+Q', self.close)
        v = self.menuBar().addMenu('&View')
        for text, keys, step in (('Larger text', ('Ctrl++', 'Ctrl+='), 1), ('Smaller text', ('Ctrl+-',), -1),
                                 ('Reset text size', ('Ctrl+0',), 0)):
            act = v.addAction(text)
            act.setShortcuts([QtGui.QKeySequence(k) for k in keys])
            act.triggered.connect(lambda _=False, st=step: self.change_text_size(st))
        v.addSeparator()
        mode_menu = v.addMenu('Theme')
        group = QtGui.QActionGroup(self)
        self.theme_actions = {}
        for label, key in (('Light', 'light'), ('Dark', 'dark'), ('Follow system', 'system')):
            act = mode_menu.addAction(label)
            act.setCheckable(True)
            act.setChecked(key == theme.PREF)
            group.addAction(act)
            act.triggered.connect(lambda _=False, k=key: self.change_theme(pref=k))
            self.theme_actions[key] = act
        colour_menu = v.addMenu('Colour')
        group = QtGui.QActionGroup(self)
        self.accent_actions = {}
        for name in theme.ACCENTS:
            act = colour_menu.addAction(name)
            act.setCheckable(True)
            act.setChecked(name == theme.ACCENT)
            group.addAction(act)
            act.triggered.connect(lambda _=False, n=name: self.change_theme(accent=n))
            self.accent_actions[name] = act
        self.colour_menu = colour_menu
        self.swatches()
        v.addMenu(self.terminals.colour_menu)                # the same menu as the Colours button on the Terminal tab
        v.addSeparator()
        act = v.addAction('The look of every figure…', self.open_style)
        act.setToolTip('The figure style the five programs share. The plots here keep their own look; the style is used '
                       'where a figure is drawn again for saving (Export figure in Spinora, Figure for publication in '
                       'Xpectra).')
        t = self.menuBar().addMenu('&Tools')
        t.addAction('Many calculations…', lambda: Batch(self).exec())
        t.addSeparator()
        t.addAction('Compare with experiment…', self.compare_dialog)
        t.addAction('Reaction energy…', lambda: Reaction(self).exec())
        t.addAction('Redox potentials and pKa…', lambda: RedoxPka(self).exec())
        t.addAction('Average over conformers…', lambda: Average(self).exec())
        import shared_tools
        shared_tools.scripts_menu(self, self.menuBar().addMenu('S&cripts'), 'Manta')
        h = self.menuBar().addMenu('&Help')
        h.addAction('About Manta', self.about)
        try:                                                # the pack's guided tour, on example files it writes itself
            import tour
            tour.add_menu(self, h, 'Manta')
        except Exception:
            pass
        h.addAction('Updates of all the programs…', self.all_updates)
        h.addSeparator()
        h.addAction('Open the log folder', self.open_log_folder).setStatusTip(
            'The file to send along when something went wrong')
        try:                                                # is a newer Manta out: the same notice the other four show
            import updates
            self.update_notice = updates.Notice(self, h)     # main() asks; a window on its own never does
        except Exception:
            self.update_notice = None
        self.timer = QtCore.QTimer(self, interval=5000, timeout=self.tick)
        self.timer.start()
        self.files.set_machines()
        self.machine_changed()
        self.apply_preset()
        self.refresh_jobs()

    def open_home(self):
        """File: the projects you had open lately, and the other programs of the pack."""
        import home_window
        import project_host
        return home_window.show(project_host.Host(self), self, self.open_project)

    def open_project(self, path=''):
        """File: the project (.khm) of one compound or sample - its files, the results of all five programs, the
        report. Manta adds the calculations it has finished."""
        import project_dialog
        import project_host
        return project_dialog.show(project_host.Host(self), self, path if isinstance(path, str) else '')

    def find_in_projects(self):
        """File > Find in projects: a word anywhere in a project - notes, files, results, what was done to it."""
        import shared_tools
        d = shared_tools.find_dialog(self, self.open_project, 'Manta')
        d.exec()
        return d

    def open_library(self):
        """File: the projects you have, searched by what is in them."""
        import library_dialog
        import project_host
        return library_dialog.show(project_host.Host(self), self, self.open_project)

    def open_samples(self):
        """File: one row per project, one column per technique, across the five programs."""
        import shared_tools
        return shared_tools.SamplesDialog(self).exec()

    def open_style(self):
        """View: the one figure style all the programs share."""
        import shared_tools
        return shared_tools.StyleDialog(self).exec()

    def all_updates(self):
        """Help: is a newer version of Manta, Diakris, Xpectra, Kekulex or Spinora out."""
        import update_all
        rows = update_all.look()
        lines = [f"{r['program']}: {r['says']}" for r in rows]
        box = QtWidgets.QMessageBox(self)
        box.setWindowTitle('Updates')
        box.setText(update_all.summary(rows))
        box.setDetailedText('\n'.join(lines))
        box.exec()

    # ---- structure and calculation page -------------------------------------------------------------------------
    def _calc_page(self):
        page = QtWidgets.QSplitter()
        # structure
        left = QtWidgets.QGroupBox('Structure')
        lay = QtWidgets.QVBoxLayout(left)
        open_b = QtWidgets.QPushButton('Open a structure…')
        open_b.setToolTip('A Kekulex drawing, MOL or SDF, a SMILES or an XYZ file')
        open_b.clicked.connect(self.open_file)
        self.smiles_in = QtWidgets.QLineEdit()
        self.smiles_in.setPlaceholderText('or paste a SMILES and press Enter')
        self.smiles_in.returnPressed.connect(self.use_smiles)
        self.mol_combo = QtWidgets.QComboBox()
        self.mol_combo.currentIndexChanged.connect(self.pick_molecule)
        self.info = _wrap('Open a structure to start.')
        self.charge = _spin(-10, 10, 0)
        self.mult = _spin(1, 9, 1)
        self.minimise = QtWidgets.QCheckBox('Minimise with MMFF94')
        self.minimise.setToolTip('UFF instead when MMFF94 has no parameters for the molecule')
        self.minimise.setChecked(True)
        self.nconfs = _spin(1, 500, 20)
        build = QtWidgets.QPushButton('Build 3D structure')
        build.clicked.connect(self.build)
        save = QtWidgets.QPushButton('Save .xyz…')
        save.clicked.connect(self.save_xyz)
        self.view = MolView()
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
        form.setRowWrapPolicy(QtWidgets.QFormLayout.RowWrapPolicy.WrapLongRows)   # narrow: the fields go under the label
        self.preset = _combo(list(protocols.PRESETS))
        self.preset.currentIndexChanged.connect(self.apply_preset)
        self.preset_text = _wrap('')
        self.solvent = _combo(['gas phase'] + list(protocols.SOLVENTS), 'water')
        self.smd = QtWidgets.QCheckBox('SMD (else plain CPCM)')
        self.steps_box = {k: QtWidgets.QCheckBox(t) for k, t in (
            ('conformers', 'Conformers (GOAT)'), ('xtb_preopt', 'xTB pre-optimisation'), ('optimise', 'DFT optimisation'), ('freq', 'Frequencies'), ('raman', 'Raman intensities'),
            ('nmr', 'NMR shieldings'), ('orbitals', 'Orbitals and density'), ('irc', 'IRC from the TS'), ('acid', 'Base as well (pKa)'),
            ('tddft', 'TDDFT excited states'), ('esd', 'Vibronic band (ESD)'), ('steom', 'DLPNO-STEOM-CCSD'))}
        for key, tip in (('conformers', 'Conformer search with GOAT (xTB), before the DFT steps'),
                         ('orbitals', 'Orbitals and the electron density, as 3D cubes to look at'),
                         ('irc', 'The path down from the transition state to both sides (IRC)')):
            self.steps_box[key].setToolTip(tip)           # the long names made both columns of boxes 239 pixels wide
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
        af.setRowWrapPolicy(QtWidgets.QFormLayout.RowWrapPolicy.WrapLongRows)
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
        self.path = QtWidgets.QComboBox()
        for k, t in protocols.PATHS.items():
            self.path.addItem(t, k)
        self.scan = QtWidgets.QLineEdit()
        self.scan.setPlaceholderText('B 0 1 = 1.5, 3.0, 12')
        self.scan.setToolTip('B two atoms, A three, D four (counted from 0) = from, to, number of steps')
        self.b_product = QtWidgets.QPushButton('Product…')
        self.b_product.setToolTip('An .xyz with the same atoms in the same order')
        self.b_product.clicked.connect(self.choose_product)
        form.addRow('Transition state', _row(self.path, self.scan, self.b_product))
        self.redox = QtWidgets.QComboBox()
        for k, t in protocols.REDOX.items():
            self.redox.addItem(t, k)
        self.acid_h = QtWidgets.QComboBox()
        self.acid_h.setToolTip('The hydrogen the acid loses')
        form.addRow('Redox', self.redox)
        form.addRow('Acidic hydrogen', self.acid_h)
        self.form = form
        self.path.currentIndexChanged.connect(self.mark_stale)
        self.redox.currentIndexChanged.connect(self.mark_stale)
        self.scan.textChanged.connect(self.mark_stale)
        form.addRow(approx)
        form.addRow('Extra keywords', self.extra)
        self.machine = QtWidgets.QComboBox()
        self.machine.setMinimumWidth(200)
        self.fill_machines()
        self.machine.currentIndexChanged.connect(self.machine_changed)
        b_machines = QtWidgets.QPushButton('Machines…')
        b_machines.clicked.connect(self.edit_machines)
        form.addRow('Run on', _row(self.machine, b_machines, None))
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
        self.stale_label.setWordWrap(True)                   # one line per plan made the window wider with every step
        refresh = QtWidgets.QPushButton('Write the inputs again')
        refresh.setToolTip('From the options, as they are now. Drops your own edits.')
        refresh.clicked.connect(lambda: self.make_preview(keep_edits=False))
        only = QtWidgets.QPushButton('Create job folder only')
        only.clicked.connect(lambda: self.submit(run=False))
        run = self.run_btn = QtWidgets.QPushButton('Run')
        run.setObjectName('primary')
        run.clicked.connect(lambda: self.submit(run=True))
        rl.addWidget(self.input_tabs, 1)
        rl.addWidget(self.stale_label)
        rl.addWidget(_row(refresh, None, only, run))
        for pane in (left, mid, right):
            _shrinkable(pane)
        holder = QtWidgets.QWidget()                         # the options column: long, so it scrolls downwards too
        holder.setObjectName('plain')
        hl = QtWidgets.QVBoxLayout(holder)
        hl.setContentsMargins(0, 0, 0, 0)
        hl.addWidget(mid)
        for pane, least in ((left, 300), (holder, 380), (right, 320)):
            page.addWidget(_scrolled(pane, least))
        page.setChildrenCollapsible(False)                   # a column dragged narrow scrolls; it never vanishes
        page.setSizes([380, 470, 550])
        self.calc_split = page
        return page

    # ---- machines ---------------------------------------------------------------------------------------------------
    def fill_machines(self, pick=None):
        self.machine.blockSignals(True)
        keep = pick or self.machine.currentText()
        self.machine.clear()
        if self.s.system != 'Windows':
            self.machine.addItem('This computer', None)
        for m in self.machines:
            self.machine.addItem(m.name, m.name)
            self.machine.setItemData(self.machine.count() - 1, m.where(), QtCore.Qt.ItemDataRole.ToolTipRole)
        if not self.machine.count():
            self.machine.addItem('No machine yet', '')
        self.machine.setCurrentIndex(max(0, self.machine.findText(keep)))
        self.machine.blockSignals(False)

    def named(self, name):
        return next((m for m in self.machines if m.name == name), None)

    def target(self):
        """The machine chosen in Run on; None is this computer's own bash (Linux, macOS, Manta inside WSL)."""
        return self.named(self.machine.currentData())

    def ram(self):
        m = self.target()
        return (self.s.ram_mb if m is None else m.ram_mb if m.queue == 'none' else 0)      # a cluster's nodes are not its login computer

    def machine_changed(self, *_):
        m = self.target() or self.s
        here = self.target() is None or m.kind != 'ssh'
        self.nprocs.setMaximum(os.cpu_count() or 64 if here else 1024)
        self.maxcore.setMaximum(256000)
        self.nprocs.setValue(m.nprocs)
        self.maxcore.setValue(m.maxcore)
        has_cuest = any('cuest' in d.lower() for d in m.extra_libs)
        self.gpu.setEnabled(has_cuest)
        self.gpu.setChecked(self.gpu.isChecked() and has_cuest)
        self.gpu.setToolTip('Wrong energies with range-separated functionals in ORCA 7.0; fine for B3LYP, PBE0, HF'
                            if has_cuest else 'cuEST was not found on this machine')
        if hasattr(self, 'tabs'):
            self.mark_stale()
            self.update_header()

    def set_machines(self, items, pick=None):
        self.machines = items
        machines.save(items)
        self.offline.clear()
        self.fill_machines(pick)
        self.files.set_machines()
        self.machine_changed()

    def edit_machines(self):
        d = MachinesDialog(self.machines, self)
        if d.exec():
            if d.renamed:
                remote.rename_machine(self.s.jobs_dir, d.renamed)
            self.set_machines(d.items)
            self.refresh_jobs()

    def find_machines(self):
        """The first time on Windows: WSL with ORCA in it, or an ORCA for Windows, and the jobs that are there already."""
        def found(items):
            if self.machines:
                return
            if not items:
                self.status.showMessage('ORCA was not found in WSL or on this computer. Add a machine in File > Machines.', 15000)
                return
            self.set_machines(items)
            for m in items:
                if m.kind == 'wsl':
                    self.fetch_jobs(m, quiet=True)
        self.status.showMessage('Looking for ORCA in WSL and on this computer…', 15000)
        background(self, machines.first_machines, found, lambda e: None, quiet=True)

    def fetch_jobs(self, m, quiet=False):
        self.status.showMessage(f'Copying the jobs of {m.name}…', 60000)

        def done(n):
            self.status.showMessage(f'{n} new jobs from {m.name}' if n else f'No new jobs on {m.name}', 8000)
            self.refresh_jobs()
        background(self, lambda: remote.fetch(self.s.jobs_dir, m), done,
                   lambda t: (self.status.clearMessage(), None if quiet or not t else QtWidgets.QMessageBox.warning(self, m.name, t)),
                   conn=machines.connect(m), quiet=quiet)

    def fill_fetch(self):
        self.fetch_menu.clear()
        for m in self.machines:
            if m.kind != 'windows':
                self.fetch_menu.addAction(m.name, lambda m=m: self.fetch_jobs(m))
        if self.fetch_menu.isEmpty():
            self.fetch_menu.addAction('Add a machine…', self.edit_machines)

    def tick(self):
        self.refresh_jobs()
        self.sync_jobs()
        self.autosave()

    def autosave(self):
        """The work not yet written to a job folder into this program's recovery copy (autosave.py), when there is
        any and it changed. Never in the way: a failure goes to the log. True when a copy was written."""
        try:
            import autosave
        except ImportError:
            return False
        if not self.mols:                                   # nothing open: nothing to lose
            return False
        try:
            data = autosave.snapshot(self)
            keys = (data['preset'], data['calc'], data['mols'], data['edits'])
            if keys == getattr(self, '_autosaved', None):
                return False
            self._recovery.write(lambda p: autosave.write_session(p, data))
            self._autosaved = keys
            return True
        except Exception as e:
            import applog
            applog.log.warning('autosave: %s', e, exc_info=True)
            return False

    def offer_recovery(self):
        """At the start: work a crashed Manta left. Recover puts it back, Delete drops it, Later asks again next
        time. True when something was recovered."""
        import datetime

        import autosave
        B = QtWidgets.QMessageBox.ButtonRole
        for path, lock in autosave.orphans():
            try:
                data = autosave.read_session(path)
            except (OSError, ValueError):
                lock.unlock()
                continue
            when = datetime.datetime.fromtimestamp(os.path.getmtime(path)).strftime('%d/%m/%Y %H:%M')
            box = QtWidgets.QMessageBox(QtWidgets.QMessageBox.Icon.Question, 'Manta',
                                        f'Manta did not close properly. Recover the unsent work of {when}?', parent=self)
            box.setInformativeText(autosave.describe(data))
            b_yes = box.addButton('Recover', B.AcceptRole)
            b_del = box.addButton('Delete it', B.DestructiveRole)
            b_no = box.addButton('Later', B.RejectRole)
            box.setDefaultButton(b_yes)
            box.setEscapeButton(b_no)
            box.exec()
            got = box.clickedButton()
            if got is b_yes:
                try:
                    autosave.restore(self, data)
                except Exception as e:
                    QtWidgets.QMessageBox.warning(self, 'Manta', f'That work could not be put back: {e}')
                else:
                    autosave.remove(path)
                    lock.unlock()
                    return True
            elif got is b_del:
                autosave.remove(path)
            lock.unlock()
        return False

    def sync_jobs(self, asked=False):
        """Looks at the machines with jobs that still run. asked: the user pressed Refresh, so a password may be asked for and finished
        jobs are looked at too; by itself Manta only uses connections that need no answer."""
        by = {}
        for d in runner.jobs(self.s.jobs_dir):
            r = remote.read(d)
            if r and (asked or r.get('live')) and not (r.get('gone') and not asked):
                by.setdefault(r['machine'], []).append(d)
        for name, dirs in by.items():
            m = self.named(name)
            if m is None or name in self.syncing or not asked and (
                    name in self.offline and time.time() < self.offline[name][1] or time.time() - self.last_sync.get(name, 0) < (30 if m.kind == 'ssh' else 8)):
                continue
            self.syncing.add(name)

            def done(changed, name=name):
                self.syncing.discard(name)
                self.last_sync[name] = time.time()
                self.offline.pop(name, None)
                if changed:
                    self.refresh_jobs()

            def failed(e, name=name):
                self.syncing.discard(name)
                needs = isinstance(e, (machines.NeedPassword, machines.UnknownHost)) or e == ''
                self.offline[name] = ('press Refresh to connect' if needs else str(e), time.time() + (1e9 if needs else 120))
                self.update_header()
            background(self, lambda dirs=dirs, m=m: remote.sync(dirs, m), done, failed, conn=machines.connect(m), quiet=not asked)

    def refresh_asked(self):
        self.refresh_jobs()
        self.sync_jobs(asked=True)

    def terminal_in(self, side, path):
        self.tabs.setCurrentWidget(self.terminals)
        if side == 'there':
            self.terminals.open_machine(self.files.m, path)
        elif sys.platform == 'win32':
            self.terminals.open_local('PowerShell', ['powershell.exe', '-NoLogo'], path)
        else:
            self.terminals.open_local('Terminal', [os.environ.get('SHELL') or 'bash'], path)

    def closeEvent(self, e):
        if self.files.stop and QtWidgets.QMessageBox.question(self, 'Manta', 'Files are still being copied. Close anyway?') != \
                QtWidgets.QMessageBox.StandardButton.Yes:
            e.ignore()
            return
        self.timer.stop()
        self._recovery.clear()                              # closed on purpose: nothing was lost
        if self.tray is not None:
            self.tray.hide()
        self.terminals.close_all()
        machines.close_all()
        e.accept()

    def show_settings_messages(self):
        msgs = self.s.problems()
        if msgs:
            QtWidgets.QMessageBox.warning(self, 'Settings', '\n'.join(msgs))

    def edit_settings(self):
        d = SettingsDialog(self.s, self)
        was = self.s.manual_dir
        if d.exec():
            self.s = d.result_settings()
            self.s.save()
            if self.s.manual_dir != was:                    # the manual was put somewhere else: read it from there
                self.manual = manual_mod.Manual(manual_mod.find(self.s.manual_dir) or manual_mod.DEFAULT_DIR)
            self.machine_changed()
            self.refresh_jobs()
            self.update_header()

    def open_file(self):
        path, _ = QtWidgets.QFileDialog.getOpenFileName(
            self, 'Open a structure', os.path.expanduser('~'),
            'Structures (*.sed *.mol *.sdf *.sd *.smi *.smiles *.xyz);;All files (*)')
        if path:
            win_shell.remember(path)                        # Recent, on the taskbar button's right-click menu
            try:
                self.set_molecules(structure.load(path, self.s.kekulex_dir))
            except Exception as e:
                QtWidgets.QMessageBox.warning(self, 'Could not read the file', str(e))

    def open_input(self):
        path, _ = QtWidgets.QFileDialog.getOpenFileName(
            self, 'Open an ORCA input', os.path.expanduser('~'), 'ORCA input (*.inp);;All files (*)')
        if path:
            self.show_input(path)

    def show_input(self, path):
        """Shows an input file written elsewhere in a window of its own, with the keyword help Manta has.

        The job builder's editors belong to the steps of a job, so there was nowhere for someone else's input
        file to go, and double-clicking one did nothing.
        """
        win_shell.remember(path)                            # Recent, on the taskbar button's right-click menu
        d = QtWidgets.QDialog(self); d.setWindowTitle(os.path.basename(path)); d.resize(760, 560)
        e = InputEditor(parse.read(path), self.manual)
        note = QtWidgets.QLabel(os.path.dirname(path)); note.setObjectName('muted')
        box = QtWidgets.QDialogButtonBox(QtWidgets.QDialogButtonBox.StandardButton.Save |
                                         QtWidgets.QDialogButtonBox.StandardButton.Close)

        def save():
            try:
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(e.toPlainText())
                note.setText('Saved.')
            except OSError as ex:
                QtWidgets.QMessageBox.warning(d, 'Could not write the file', str(ex))
        box.accepted.connect(save); box.rejected.connect(d.close)
        lay = QtWidgets.QVBoxLayout(d); lay.addWidget(note); lay.addWidget(e, 1); lay.addWidget(box)
        d.show()
        return d

    def open_output(self):
        path, _ = QtWidgets.QFileDialog.getOpenFileName(
            self, 'Open an ORCA output', os.path.expanduser('~'), 'ORCA output (*.out *.log);;All files (*)')
        if path:
            self.show_output(path)

    def show_output(self, path):
        """Reads an ORCA output from anywhere - not only one of Manta's own jobs - and says what is in it.

        Double-clicking a .out file used to do nothing for Manta, even though it is the program for them, and a
        calculation someone else ran or an older one outside the jobs folder could not be looked at at all.
        """
        win_shell.remember(path)                            # Recent, on the taskbar button's right-click menu
        text = parse.read(path)
        if not text:
            QtWidgets.QMessageBox.warning(self, 'Could not read the file', path); return
        if 'O   R   C   A' not in text and not parse.terminated(text):
            QtWidgets.QMessageBox.warning(self, 'Not an ORCA output', 'This file does not look like one.'); return
        html = [f'<p><b>{os.path.basename(path)}</b><br>'
                f'<span style="color:{theme.MUTED}">{os.path.dirname(path)}</span></p><p>']
        if parse.terminated(text):
            html.append('Finished normally.')
        else:
            why = parse.error_line(text)
            html.append(f'<span style="color:{theme.RED}">Did not finish'
                        + (f': {why}' if why else ' (no reason given - it may still be running).') + '</span>')
        if parse.opt_converged(text):
            html.append('<br>The geometry optimisation converged.')
        t = parse_results.thermo(text)
        for key, label in (('E', 'energy'), ('H', 'enthalpy'), ('G', 'free energy')):
            if key in t:
                html.append(f'<br>{label} {t[key]:.6f} hartree')
        if t.get('T'):
            html.append(f' (at {t["T"]:g} K)')
        bad = parse.imaginary(text)
        if bad:
            one = len(bad) == 1
            html.append(f'<br><span style="color:{theme.RED}">{len(bad)} imaginary '
                        f'{"frequency" if one else "frequencies"}: '
                        + ', '.join(f'{v:.1f}' for v in bad) + ' cm-1 - not a minimum.</span>')
        s2 = parse.s2(text)
        if s2:
            html.append(f'<br>&lt;S²&gt; {s2[0]:.4f}' + (f' (expected {s2[1]:.4f})' if s2[1] is not None else ''))
        for name, rows in (('infrared', parse_results.ir(text)), ('Raman', parse_results.raman(text))):
            if rows:
                html.append(f'<br>{len(rows)} {name} bands, strongest at '
                            f'{max(rows, key=lambda r: r[2])[1]:.0f} cm-1')
        states = parse.excitations(text)
        if states:
            strongest = max(states, key=lambda s: s[3])
            html.append(f'<br>{len(states)} excited states, strongest at {strongest[2]:.1f} nm '
                        f'(f = {strongest[3]:.4f})')
        html.append('</p>')
        self.result_text.setHtml(''.join(html))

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
            smi = m.smiles() if m.mol is not None else ''
            self.mol_combo.addItem(f'{m.name}: {m.formula()}' + (f'  ({smi})' if smi else ''))
        self.mol_combo.blockSignals(False)
        self.pick_molecule(0)

    def pick_molecule(self, i):
        if not (0 <= i < len(self.mols)):
            return
        self.mol = self.mols[i]
        self.charge.setValue(self.mol.charge)
        self.mult.setValue(self.mol.mult)
        self.show_info()
        self.show_molecule()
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

    def show_molecule(self):
        m = self.mol
        self.view.set_atoms([a[0] for a in m.xyz], np.array([a[1:] for a in m.xyz], float)) if m.xyz else self.view.set_atoms([], [])
        keep = self.acid_h.currentText()
        self.acid_h.clear()
        for i, t in m.acid_hydrogens():
            self.acid_h.addItem(f'H{i} of the {t}', i)
        self.acid_h.setCurrentIndex(max(0, self.acid_h.findText(keep)))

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
        self.show_molecule()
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
        for w, v in ((self.path, c.path), (self.redox, c.redox)):
            w.blockSignals(True)
            w.setCurrentIndex(w.findData(v))
            w.blockSignals(False)
        self.mark_stale()

    def calc(self):
        """The calculation as it will run: steps that cannot go with the others are left out (see show_rows)."""
        return protocols.without_unused(self.ticked())

    def ticked(self):
        """The calculation exactly as the controls are set, greyed boxes included."""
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
            path=self.path.currentData(), scan=self.scan.text().strip(), redox=self.redox.currentData(),
            **{k: cb.isChecked() for k, cb in self.steps_box.items()})

    def set_calc(self, d):
        """The opposite of calc(): put a saved calculation back into the controls (recovery, and a project)."""
        if not d:
            return
        for key, w in (('charge', self.charge), ('mult', self.mult), ('nprocs', self.nprocs),
                       ('maxcore', self.maxcore), ('nroots', self.nroots)):
            if key in d:
                w.setValue(int(d[key]))
        if 'solvent' in d:
            self.solvent.setCurrentText(d['solvent'] or 'gas phase')
        for key, w in (('opt_functional', self.opt_fun), ('opt_basis', self.opt_basis), ('dispersion', self.disp),
                       ('td_functional', self.td_fun), ('td_basis', self.td_basis), ('ri', self.ri),
                       ('aux', self.aux), ('scf_conv', self.scf_conv)):
            if key in d:
                w.setCurrentText(str(d[key]))
        for key, w in (('grid', self.grid), ('opt_conv', self.opt_conv), ('scf_solver', self.scf_solver)):
            if key in d:                                    # these three have "ORCA's default" first, as an empty value
                w.setCurrentIndex(max(0, w.findText(str(d[key]))) if d[key] else 0)
        for key, w in (('smd', self.smd), ('tda', self.tda), ('gpu', self.gpu)):
            if key in d:
                w.setChecked(bool(d[key]))
        for key, cb in self.steps_box.items():
            if key in d:
                cb.blockSignals(True)
                cb.setChecked(bool(d[key]))
                cb.blockSignals(False)
        for key, w in (('path', self.path), ('redox', self.redox)):
            if key in d:
                w.blockSignals(True)
                w.setCurrentIndex(max(0, w.findData(d[key])))
                w.blockSignals(False)
        for key, w in (('extra_keywords', self.extra), ('scan', self.scan)):
            if key in d:
                w.setText(str(d[key]))
        self.make_preview(keep_edits=False)

    def apply_edits(self, edits):
        """Put inputs edited by hand back over the ones Manta just wrote (recovery). Names no longer there are
        dropped, because the options they belonged to are gone."""
        put = 0
        for st, e in zip(self.steps, self.editors):
            if st.name in edits:
                e.setPlainText(edits[st.name])
                put += 1
        return put

    def show_rows(self, c):
        self.scan.setVisible(c.path == 'scan')
        self.b_product.setVisible(c.path == 'neb')
        self.form.setRowVisible(self.acid_h, c.acid)
        why = protocols.unused(self.ticked())
        for k, cb in self.steps_box.items():
            own = cb.property('own_tip')
            if own is None:
                own = cb.toolTip()
                cb.setProperty('own_tip', own)
            cb.setEnabled(k not in why)                      # the tick is kept: it counts again once it can run
            cb.setToolTip(why.get(k, own))

    def choose_product(self):
        path, _ = QtWidgets.QFileDialog.getOpenFileName(self, 'The product', os.path.expanduser('~'), 'XYZ (*.xyz)')
        if path:
            try:
                self.product = structure.load(path)[0]
                self.b_product.setText(self.product.name)
            except Exception as e:
                QtWidgets.QMessageBox.warning(self, 'Could not read the file', str(e))

    def use_geometry(self, atoms, what):
        """A point of a path becomes the structure to calculate on."""
        meta = runner.read_meta(self.selected_job()) or {}
        self.set_molecules([structure.Structure(name=f"{meta.get('molecule', 'molecule')}_ts", xyz=atoms, charge=meta.get('charge', 0), mult=meta.get('mult', 1),
                                                method=f"{what} in {meta.get('name', '')}")])
        self.preset.setCurrentText('Transition state from a guess')
        self.tabs.setCurrentIndex(0)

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
        self.steps = steps_for(c, self.mol, self.ram()) if self.mol else protocols.steps(c, self.ram())
        self.show_rows(c)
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
        notes = protocols.notes(c, self.ram())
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
        self.blocked = protocols.blockers(c or self.calc(), self.ram())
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
        m = self.ready_machine(run)
        if m is False:
            return
        try:
            files = files_for(self.calc(), self.mol, self.product, self.acid_h.currentData())
        except ValueError as e:
            QtWidgets.QMessageBox.warning(self, 'Something is missing', str(e))
            return
        for st, e in zip(self.steps, self.editors):          # the inputs as edited
            st.text = e.toPlainText()
        name = self.job_name.text().strip() or f'{self.mol.name}_{self.preset.currentText().split()[0]}'
        d = runner.prepare(self.s, self.mol, self.steps, name, self.calc(), machine=m, files=files)
        if m is not None:
            self.start_on(m, d) if run else self.status.showMessage(f'Written in {d}. Start / continue runs it.', 10000)
            self.refresh_jobs()
            self.tabs.setCurrentIndex(1)
            return
        if run:
            try:
                how = runner.start(d)
            except Exception as e:
                QtWidgets.QMessageBox.warning(self, 'Could not start', str(e))
                return
            self._recovery.clear()                          # it is in the job folder now: nothing left to recover
            msg = f'Started in {d} ({how}). It keeps running if you close this window.'
            if self.s.system == 'WSL':
                msg += '\n\nManta holds WSL open until the queue is empty. Shutting down Windows or "wsl --shutdown" stops it.'
            QtWidgets.QMessageBox.information(self, 'Job started', msg)
        else:
            self._recovery.clear()
            QtWidgets.QMessageBox.information(self, 'Job folder written', f'{d}\n\nRun it with: bash {d}/run.sh')
        self.refresh_jobs()
        self.tabs.setCurrentIndex(1)

    def ready_machine(self, run=True):
        """Where the jobs go: a machine, None for this computer's own bash, False when it cannot run (the user was told why)."""
        m = self.target()
        if m is None and self.s.system == 'Windows':
            QtWidgets.QMessageBox.information(self, 'No machine', 'Add the machine that has ORCA first: WSL, a server over SSH or ORCA for Windows.')
            self.edit_machines()
            return False
        if m is not None:
            m = dataclasses.replace(m, nprocs=self.nprocs.value(), maxcore=self.maxcore.value())
        problems = self.s.problems() if m is None else m.problems()
        if run and problems:
            QtWidgets.QMessageBox.warning(self, 'Cannot run', '\n'.join(problems) + f'\n\nFix it in File > {"Settings" if m is None else "Machines"}.')
            return False
        return m

    def run_all(self, m, dirs):
        """Starts many jobs, one after another; they are in the list at once."""
        self.refresh_jobs()
        self.tabs.setCurrentIndex(1)
        if not dirs:
            return

        def work():
            bad = []
            for d in dirs:
                try:
                    remote.start(d, m) if m is not None else runner.start(d)
                except (machines.UnknownHost, machines.NeedPassword):
                    raise
                except Exception as e:
                    bad.append(f'{os.path.basename(d)}: {e}')
            return bad

        def done(bad):
            self.refresh_jobs()
            self.status.showMessage(f'{len(dirs) - len(bad)} jobs started', 10000)
            if bad:
                QtWidgets.QMessageBox.warning(self, 'Not all started', '\n'.join(bad) + '\n\nThey are in the list: Start / continue tries again.')
        self.status.showMessage(f'Starting {len(dirs)} jobs…', 60000)
        if m is None:
            done(work())
        else:                                               # the connection is tried first: a question must not come halfway
            background(self, lambda: (machines.connect(m).run('true') if m.kind != 'windows' else None, work())[1], done, conn=machines.connect(m) if m.kind != 'windows' else None)

    def start_on(self, m, d):
        """Sends the job to its machine and starts it there, without holding the window up."""
        name = os.path.basename(d)
        if name in self.syncing:
            return
        self.syncing.add(name)                              # one start at a time
        self.status.showMessage(f'Starting {name} on {m.name}…', 60000)

        def done(how):
            self.syncing.discard(name)
            stays = {'windows': 'It keeps running if you close Manta, but not if you turn the computer off.',
                     'slurm': 'It is in the queue: you can turn this computer off.', 'pbs': 'It is in the queue: you can turn this computer off.'}.get(
                how, 'It keeps running if you close Manta, but not if you turn the computer off.' if m.kind == 'wsl' else 'It runs there: you can turn this computer off.')
            self.status.showMessage(f'{name} started on {m.name}. {stays}', 15000)
            self.refresh_jobs()

        def failed(text):
            self.syncing.discard(name)
            self.status.clearMessage()
            self.refresh_jobs()
            QtWidgets.QMessageBox.warning(self, 'Not started', (text or f'Not connected to {m.name}.') +
                                          '\n\nThe job is in the list: Start / continue tries again.')
        background(self, lambda: remote.start(d, m), done, failed, conn=machines.connect(m))

    def job_machine(self, d):
        """(whether the job runs on a machine, the machine or None when it is no longer in the list)."""
        name = (remote.read(d) or {}).get('machine') or (runner.read_meta(d) or {}).get('machine')
        if name and self.named(name) is None:
            QtWidgets.QMessageBox.warning(self, name, f'{name} is not in File > Machines any more. Add it again with the same name.')
        return bool(name), self.named(name) if name else None

    def calc_needs(self):
        """How wide each column of the calculation page is with nothing cut off, and the page with all three."""
        sp = self.calc_split
        bar = self.style().pixelMetric(QtWidgets.QStyle.PixelMetric.PM_ScrollBarExtent)   # a tall column's own scroll bar
        needs = [sp.widget(i).widget().minimumSizeHint().width() + bar + 6 for i in range(sp.count())]
        return needs, sum(needs) + sp.handleWidth() * (sp.count() - 1)

    def fit_screen(self):
        """Opens as wide as the columns need, if the screen has that much, and never larger than the screen.

        It opened at a fixed 1440 x 920 and gave the columns fixed widths, so on a 2560 x 1600 screen at 150 %
        (1707 x 1019 of room) the calculation page scrolled sideways although there was room for all of it, and
        on a laptop the window ran off the edge of the screen.
        """
        screen = QtGui.QGuiApplication.primaryScreen()
        if screen is None:
            return
        room = screen.availableGeometry()
        _needs, page = self.calc_needs()
        chrome = 40                                          # the window's own frame and margins round the page
        want_w = max(1440, page + chrome)
        w = min(want_w, int(room.width() * 0.96))
        h = min(920, int(room.height() * 0.92))
        self.resize(max(w, self.minimumSizeHint().width()), max(h, self.minimumSizeHint().height()))
        self.share_columns(w - chrome)

    def share_columns(self, width):
        """Each column its full width when it fits, the rest shared out; else in proportion to what each needs."""
        needs, page = self.calc_needs()
        spare = width - page
        if spare >= 0:
            extra = [spare * f for f in (0.25, 0.35, 0.40)]   # the inputs and the options make most of more room
            sizes = [int(n + e) for n, e in zip(needs, extra)]
        else:
            room = max(width - self.calc_split.handleWidth() * 2, 300)
            sizes = [int(room * n / sum(needs)) for n in needs]
        self.calc_split.setSizes(sizes)

    # ---- jobs page --------------------------------------------------------------------------------------------------
    def _jobs_page(self):
        page = QtWidgets.QSplitter(QtCore.Qt.Orientation.Vertical)
        top = QtWidgets.QWidget()
        tl = QtWidgets.QVBoxLayout(top)
        self.table = QtWidgets.QTableWidget(0, 7)
        self.table.setHorizontalHeaderLabels(['Job', 'Molecule', 'State', 'Step', 'Time', 'Machine', 'Folder'])
        self.table.horizontalHeader().setSectionResizeMode(6, QtWidgets.QHeaderView.ResizeMode.Stretch)
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectionBehavior.SelectRows)
        self.table.setEditTriggers(QtWidgets.QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.verticalHeader().setVisible(False)
        self.table.setShowGrid(False)
        self.table.itemSelectionChanged.connect(self.show_result)
        b_refresh = QtWidgets.QPushButton('Refresh')
        b_refresh.clicked.connect(self.refresh_asked)
        b_run = QtWidgets.QPushButton('Start / continue')
        b_run.setToolTip('Finished steps are kept; an unfinished optimisation goes on from its last geometry')
        b_run.clicked.connect(self.restart_job)
        b_cancel = self.b_cancel = QtWidgets.QPushButton('Cancel')
        b_cancel.setObjectName('danger')
        b_cancel.setEnabled(False)                          # only a job that is running or waiting can be cancelled
        b_cancel.clicked.connect(self.cancel_job)
        b_open = QtWidgets.QPushButton('Open folder')
        b_open.clicked.connect(self.open_folder)
        self.b_there = QtWidgets.QPushButton('Files on the machine')
        self.b_there.clicked.connect(self.open_there)
        b_fetch = QtWidgets.QPushButton('Get jobs from')
        b_fetch.setToolTip('Copies the jobs a machine has and this list does not. Nothing is changed there.')
        self.fetch_menu = QtWidgets.QMenu(b_fetch)
        self.fetch_menu.aboutToShow.connect(self.fill_fetch)
        b_fetch.setMenu(self.fetch_menu)
        tl.addWidget(self.table)
        b_cmp = QtWidgets.QPushButton('Compare with experiment…')
        b_cmp.clicked.connect(self.compare_dialog)
        tl.addWidget(_row(b_refresh, b_run, b_cancel, b_open, self.b_there, b_cmp, None, b_fetch))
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
        self.result_tabs = QtWidgets.QTabWidget()
        self.result_tabs.setDocumentMode(True)
        self.result_tabs.addTab(plot_w, 'UV-Vis')
        self.panels = [P() for P in PANELS]
        for p in self.panels:
            self.result_tabs.setTabVisible(self.result_tabs.addTab(p, p.title), False)
            if hasattr(p, 'use'):
                p.use.connect(self.use_geometry)
        bottom.addWidget(self.result_text)
        bottom.addWidget(self.result_tabs)
        bottom.setSizes([600, 700])
        page.addWidget(top)
        page.addWidget(_scrolled(bottom, 600))               # a low window scrolls the results rather than growing past the screen
        page.setChildrenCollapsible(False)
        page.setSizes([300, 550])
        return page

    def refresh_jobs(self):
        keep = self.selected_job()
        dirs = runner.jobs(self.s.jobs_dir)
        known = {d: runner.status(d) for d in dirs}         # once per job: a running one is a question to the system
        self.announce({d: st[0] for d, st in known.items()})
        self.table.blockSignals(True)
        self.table.setRowCount(len(dirs))
        for r, d in enumerate(dirs):
            meta = runner.read_meta(d) or {}
            state, step, secs = known[d]
            vals = [meta.get('name', ''), f"{meta.get('molecule', '')} {meta.get('formula', '')}", state, step,
                    time.strftime('%H:%M:%S', time.gmtime(secs)) if secs else '', meta.get('machine') or (remote.read(d) or {}).get('machine') or 'This computer', d]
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
        self.update_header(dirs, known)
        if keep:
            self.show_result()

    def announce(self, states):
        """A notification for every job that ended since the last look."""
        old, self.states = self.states, states
        ended = [(d, s) for d, s in states.items() if old and old.get(d) in ('running', 'queued') and s in ('done', 'failed', 'stopped')]
        going = [d for d, s in states.items() if s in ('running', 'queued')]
        if going:
            win_shell.working(self)                         # the taskbar button says a calculation is going on
        else:
            win_shell.progress(self, 0, 0)
        if ended:
            win_shell.attention(self)                       # and it flashes: a calculation can take hours
        if not ended or not QtWidgets.QSystemTrayIcon.isSystemTrayAvailable():
            return
        if self.tray is None:
            self.tray = QtWidgets.QSystemTrayIcon(theme.icon(), self)
            self.tray.setToolTip('Manta')
            self.tray.messageClicked.connect(self.show_ended)
            self.tray.activated.connect(self.show_ended)
        self.tray.show()
        self.ended = ended[0][0]
        words = {'done': 'finished', 'failed': 'failed', 'stopped': 'stopped before the end'}
        icon = QtWidgets.QSystemTrayIcon.MessageIcon
        text = '\n'.join(f'{os.path.basename(d)} {words[s]}' for d, s in ended[:4]) + (f'\nand {len(ended) - 4} more' if len(ended) > 4 else '')
        self.tray.showMessage('Manta', text, icon.Information if all(s == 'done' for _, s in ended) else icon.Warning, 15000)

    def show_ended(self, *_):
        self.showNormal() if self.isMinimized() else self.show()
        self.raise_()
        self.activateWindow()
        self.tabs.setCurrentIndex(1)
        for r in range(self.table.rowCount()):
            if self.table.item(r, 0).data(QtCore.Qt.ItemDataRole.UserRole) == getattr(self, 'ended', None):
                self.table.selectRow(r)

    def selected_job(self):
        rows = self.table.selectionModel().selectedRows() if self.table.selectionModel() else []
        return self.table.item(rows[0].row(), 0).data(QtCore.Qt.ItemDataRole.UserRole) if rows else None

    def select_job(self, d):
        """Pick that job folder in the table (a project opening one of its calculations). True when it is there."""
        for r in range(self.table.rowCount()):
            it = self.table.item(r, 0)
            if it is not None and os.path.normpath(str(it.data(QtCore.Qt.ItemDataRole.UserRole))) == os.path.normpath(d):
                self.table.selectRow(r)
                return True
        return False

    def restart_job(self):
        d = self.selected_job()
        if d and runner.status(d)[0] not in ('running', 'queued'):
            away, m = self.job_machine(d)
            if away:
                if m:
                    self.start_on(m, d)
                return
            if sys.platform == 'win32':                     # written by Manta on another computer: run.sh needs bash
                QtWidgets.QMessageBox.information(self, os.path.basename(d), 'This job was written for a computer that '
                                                 'runs ORCA itself. Open it there, or write it again here for one of '
                                                 'your machines (File > Machines).')
                return
            if os.path.exists(os.path.join(d, 'status.log')):
                os.rename(os.path.join(d, 'status.log'), os.path.join(d, f'status.{int(time.time())}.log'))
            try:
                runner.start(d)
            except Exception as e:                          # no systemd and no bash, a folder gone, no permission
                QtWidgets.QMessageBox.warning(self, 'Could not start', str(e))
            self.refresh_jobs()

    def cancel_job(self):
        d = self.selected_job()
        if d and runner.status(d)[0] not in ('running', 'queued'):
            # cancelling writes FAILED into the log: on a job that has finished that would throw its result away
            self.status.showMessage(f'{os.path.basename(d)} is not running.', 6000)
            return
        if d and QtWidgets.QMessageBox.question(self, 'Cancel', f'Stop {os.path.basename(d)}?') == \
                QtWidgets.QMessageBox.StandardButton.Yes:
            away, m = self.job_machine(d)
            if away:
                if m:
                    background(self, lambda: remote.cancel(d, m), lambda _: self.refresh_jobs(), conn=machines.connect(m))
                return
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

    def open_there(self):
        d = self.selected_job()
        r = remote.read(d) if d else None
        if not r:
            self.status.showMessage('Select a job that was sent to a machine.', 6000)
            return
        _, m = self.job_machine(d)
        if m:
            self.tabs.setCurrentWidget(self.files)
            self.files.show_folder(m, r['dir'])

    def show_result(self, *_):
        d = self.selected_job()
        if not d:
            return
        meta = runner.read_meta(d) or {}
        state, step, secs = runner.status(d)
        self.b_cancel.setEnabled(state in ('running', 'queued'))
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
            if re.fullmatch(r'\d+_opt', st['name']) and r['ok'] and os.path.exists(geo):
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
                n, ts = len(r['imaginary']), st['name'].endswith('_ts')
                html.append('<br>imaginary modes: ' + (', '.join(f'{v:.1f}' for v in r['imaginary']) or 'none'))
                if r['ok'] and n != (1 if ts else 0):
                    html.append(f' <span style="color:{theme.RED}">' + ('a transition state has exactly one' if ts else 'not a minimum: its energy and spectrum are not of a stable structure') + '</span>')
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
        html += self.free_energies(d, meta, state)
        bar = self.result_text.verticalScrollBar()
        at = bar.value() if d == getattr(self, 'shown', None) else 0
        self.result_text.setHtml(''.join(html))
        bar.setValue(at)
        self.show_panels(d, meta, state, bool(curves))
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

    def show_panels(self, d, meta, state, uv):
        t, first = self.result_tabs, None
        for p in self.panels:
            on = p.show_job(d, meta, state)
            t.setTabVisible(t.indexOf(p), on)
            first = first or (p if on else None)
        t.setTabVisible(0, uv or first is None)
        if d != getattr(self, 'shown', None) or not t.isTabVisible(t.currentIndex()):      # another job: what matters most in it
            order = [p for p in self.panels if t.isTabVisible(t.indexOf(p))]
            best = next((p for p in reversed(order) if p.title in ('Reaction path', 'NMR', 'Orbitals', 'Vibrations')), None)
            t.setCurrentIndex(0 if uv else t.indexOf(best or first) if first else 0)
        self.shown = d

    def free_energies(self, d, meta, state):
        g = parse_results.job_thermo(d, meta)
        out = [f"<p>G = {g['G']:.6f} Eh at 25 °C ({g['method']})</p>"] if 'G' in g else []
        c = meta.get('calc') or {}
        if state == 'done' and (c.get('redox') or c.get('acid')):
            j = next((j for j in redox_pka(self.s.jobs_dir) if j['name'] == meta['name']), None)
            if j:
                out.append(f"<p><b>pKa {parse_results.pka(*j['g']):.1f}</b> without a reference acid: Tools > Redox potentials and pKa makes it better</p>" if j['kind'] == 'pka' else
                           f"<p><b>{'E(oxidation)' if j['kind'] == 'ox' else 'E(reduction)'} = {potential(j):+.2f} V</b> against the hydrogen electrode</p>")
        return out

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
        self.man_info.setWordWrap(True)
        self.man_pick = QtWidgets.QPushButton('Choose the manual folder…')
        self.man_pick.clicked.connect(self.choose_manual)
        self.man_pick.setVisible(False)
        ll.addWidget(self.man_query)
        ll.addWidget(self.man_info)
        ll.addWidget(self.man_pick)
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
            self.man_info.setText(manual_mod.where_to_put_it(self.s.manual_dir))
            self.man_info.setToolTip('\n'.join(manual_mod.folders(self.s.manual_dir)))
            self.man_pick.setVisible(True)
        return page

    def choose_manual(self):
        """The manual tab: say where ORCA's manual is, and read it from there at once."""
        d = QtWidgets.QFileDialog.getExistingDirectory(self, 'The folder holding the ORCA manual',
                                                       self.s.manual_dir or os.path.expanduser('~'))
        if not d:
            return
        found = manual_mod.find(d)
        if not found:
            QtWidgets.QMessageBox.information(
                self, 'ORCA manual',
                f'No Markdown sections of the manual were found in\n{d}\n\nThe folder wanted is the one holding the '
                '.md files, or the one with a "sections" folder in it.')
            return
        self.s.manual_dir = d
        self.s.save()
        self.manual = manual_mod.Manual(found)
        self.man_results.clear()
        for fn, title in self.manual.titles():
            it = QtWidgets.QListWidgetItem(title)
            it.setData(QtCore.Qt.ItemDataRole.UserRole, (fn, ''))
            self.man_results.addItem(it)
        self.man_info.setText(f'{len(self.manual.sections)} sections, {len(self.manual.simple_keywords())} '
                              'keywords indexed. Browse below or search.')
        self.man_pick.setVisible(False)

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
                    es.format.setBackground(QtGui.QColor(theme.FOUND))
                    es.format.setForeground(QtGui.QColor(theme.TEXT))
                    sel.append(es)
                    c = doc.find(w, c)
                    n += 1
            self.man_view.setExtraSelections(sel)

    def look_up(self, word):
        word = word.strip()
        if not word:
            return
        self.tabs.setCurrentWidget(self.manual_page)
        self.man_query.setText(word)
        self.search_manual(word, keyword=True)

    # ---- header and launcher ----------------------------------------------------------------------------------
    def update_header(self, dirs=None, known=None):
        """known: the states the list has just worked out, so they are not worked out again here."""
        dirs = runner.jobs(self.s.jobs_dir) if dirs is None else dirs
        m = self.target()
        t = m or self.s
        ver = settings_mod.orca_version(t.orca_dir)
        items = [(f'{m.name}: ' if m else '') + (f'ORCA {ver}' if ver else 'ORCA from its folder' if t.orca_dir else 'ORCA from its commands' if m and m.setup else 'ORCA not found'), f'{t.nprocs} cores, {t.maxcore} MB per core',
                 f'jobs in {self.s.jobs_dir}']
        states = [(known[d][0] if known and d in known else runner.status(d)[0]) for d in dirs[:30]]
        busy = [f'{states.count(k)} {k}' for k in ('running', 'queued') if k in states]
        if busy:
            items.insert(0, ', '.join(busy))
        probs = self.s.problems() if m is None else m.problems()
        warn = (probs[0] + f'  (File > {"Settings" if m is None else "Machines"})') if probs else ''
        if self.s.system == 'Windows' and not self.machines:
            items, warn = items[2:], 'Add the machine that has ORCA in File > Machines'
        for name, (why, _) in self.offline.items():
            warn = warn or f'{name}: {why}'
        self.status.set_items(items, warn)

    def about(self):
        try:
            from version import __version__ as v
        except ImportError:
            v = ''
        QtWidgets.QMessageBox.about(self, 'About Manta', f'<h3>Manta {v}</h3>ORCA calculations, from drawing to spectrum.<br><br>'
                                    'Manta writes the inputs and runs your own copy of ORCA; ORCA itself is not part of it.')

    def open_log_folder(self):
        """Help: the folder holding manta.log, the file to send when reporting a problem."""
        try:
            import applog
        except ImportError:
            QtWidgets.QMessageBox.information(self, 'Manta', 'This copy of Manta keeps no log file.')
            return
        os.makedirs(applog.LOG_DIR, exist_ok=True)
        QtGui.QDesktopServices.openUrl(QtCore.QUrl.fromLocalFile(applog.LOG_DIR))

    def change_text_size(self, step):
        size = 12 if step == 0 else theme.SIZE + step
        size = theme.set_size(QtWidgets.QApplication.instance(), size)
        self.s.font_size = size
        self.s.save()
        self.man_view.document().setDefaultStyleSheet(mdview.stylesheet())
        if self.man_results.currentItem():
            self.open_manual_hit(self.man_results.currentItem())
        self.make_preview()                                 # editors take the new monospace size
        self.terminals.set_font()
        self.show_result()                                  # plots take the new size
        self.status.showMessage(f'Text size {size} pt', 2500)

    def change_theme(self, pref=None, accent=None):
        """View > Theme / Colour: the whole window at once, remembered for next time."""
        app = QtWidgets.QApplication.instance()
        old = theme.colours()
        theme.set_theme(app, pref, accent)
        self.s.theme, self.s.accent = theme.PREF, theme.ACCENT
        try:
            self.s.save()
        except OSError:
            pass
        self.retheme(old)
        mode = {'light': 'Light', 'dark': 'Dark'}[theme.MODE]
        self.status.showMessage(f'{mode}, {theme.ACCENT}' + (' (as the system is set)' if theme.PREF == 'system' else ''), 2500)

    def terminal_colours_changed(self, scheme, own):
        self.s.terminal_colours, self.s.terminal_own = scheme, own
        try:
            self.s.save()
        except OSError:
            pass

    def swatches(self):
        """Each colour in the Colour menu shown as it looks now, light or dark."""
        for name, act in self.accent_actions.items():
            pix = QtGui.QPixmap(14, 14)
            pix.fill(QtGui.QColor(theme.ACCENTS[name][theme.MODE][0]))
            act.setIcon(QtGui.QIcon(pix))

    def retheme(self, old=None):
        """Redraws what keeps the colours it was made with: the inputs' colours, the manual, the job states, the
        molecule, and every plot open in the window. The style sheet and the palette did the rest."""
        from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as Canvas
        old = old or {}
        for key, act in self.theme_actions.items():
            act.setChecked(key == theme.PREF)
        for name, act in self.accent_actions.items():
            act.setChecked(name == theme.ACCENT)
        self.swatches()
        self.man_view.document().setDefaultStyleSheet(mdview.stylesheet())
        if self.man_results.currentItem():
            self.open_manual_hit(self.man_results.currentItem())
        for e in getattr(self, 'editors', []):              # the same text, the highlighter in the new colours
            e.hl.rehighlight()
        self.refresh_jobs()
        for canvas in self.findChildren(Canvas):
            theme.recolour(canvas.figure, old) if old else theme.style_figure(canvas.figure)
            canvas.draw_idle()
        self.show_result()
        self.terminals.recolour()                            # 'Match the window' follows the theme
        for w in self.findChildren(QtWidgets.QWidget):
            w.update()

    def install_launcher(self):
        path = settings_mod.install_desktop_entry()
        QtWidgets.QMessageBox.information(
            self, theme.APP_NAME, f'Added {path}.\n\nOn WSL it appears in the Windows Start menu under your Linux '
                                  'distribution after a moment (it may need a WSL restart).')
