"""
home_window.py - the window that opens in front of all five programs: the projects you had open lately, the other
programs, and what each of them is for. One identical copy in every program, as of project.py.

    show(host, win, open_project)   the window (modal); returns the path it opened, or ''

Everything it lists comes from shared.py, which every program writes to: open a project in Kekulex and it is at the
top of this list in Spinora.
"""
import datetime
import os

from PyQt6 import QtCore, QtGui, QtWidgets

import project as pj
import shared
import theme

WHAT = {'Diakris': 'Chromatograms and mass spectra: LC, LC-MS, GC-MS, quantification, method development.',
        'Xpectra': 'UV-vis, fluorescence, IR, Raman, CD, XRD and plate readers.',
        'Kekulex': 'Structures, reactions, properties, libraries and spectra predicted from a drawing.',
        'Spinora': 'NMR: processing, multiplets, 2D, DOSY, relaxation and structure checking.',
        'Manta': 'ORCA calculations: geometries, spectra, energies, over SSH or on this computer.'}


def _when(t):
    try:
        d = datetime.datetime.fromtimestamp(float(t))
    except (TypeError, ValueError, OSError):
        return ''
    days = (datetime.datetime.now() - d).days
    return 'today' if days == 0 else ('yesterday' if days == 1 else (f'{days} days ago' if days < 14 else d.strftime('%Y-%m-%d')))


class HomeWindow(QtWidgets.QDialog):
    def __init__(self, host, win, open_project=None):
        super().__init__(win)
        self.host, self.win, self.opened = host, win, ''
        # a program that has no projects of its own (Manta) passes none: then the buttons that open one are not there
        self.open_project = open_project
        self.does_projects = callable(open_project)
        me = getattr(host, 'name', '')
        self.setWindowTitle(f'{me} — start here' if me else 'Start here')
        self.resize(940, 620)
        v = QtWidgets.QVBoxLayout(self)
        head = QtWidgets.QLabel(f'<b>{me}</b>' if me else '<b>Khemeia</b>')
        head.setTextFormat(QtCore.Qt.TextFormat.RichText); v.addWidget(head)
        sp = QtWidgets.QSplitter(); v.addWidget(sp, 1)

        left = QtWidgets.QWidget(); lv = QtWidgets.QVBoxLayout(left); lv.setContentsMargins(0, 0, 0, 0); sp.addWidget(left)
        lv.addWidget(QtWidgets.QLabel('Projects you had open lately' if self.does_projects else
                                      'Projects you had open lately (open one in the program it belongs to)'))
        self.list = QtWidgets.QTreeWidget(); self.list.setHeaderLabels(['Project', 'Folder', 'Opened'])
        self.list.setRootIsDecorated(False); self.list.setUniformRowHeights(True)
        self.list.itemActivated.connect(lambda *_: self.open_chosen())
        lv.addWidget(self.list, 1)
        r = QtWidgets.QHBoxLayout(); lv.addLayout(r)
        buttons = ([('Open', self.open_chosen), ('Open another…', self.open_other), ('New project…', self.new_project)]
                   if self.does_projects else [])         # Manta has no projects of its own: only the list, to see them
        for text, fn in buttons + [('Take it off the list', self.forget)]:
            b = QtWidgets.QPushButton(text); b.setAutoDefault(False); b.clicked.connect(lambda _c=False, f=fn: f()); r.addWidget(b)
        r.addStretch(1)

        right = QtWidgets.QWidget(); rv = QtWidgets.QVBoxLayout(right); rv.setContentsMargins(0, 0, 0, 0); sp.addWidget(right)
        rv.addWidget(QtWidgets.QLabel('The programs'))
        self.progs = QtWidgets.QTreeWidget(); self.progs.setHeaderLabels(['Program', 'What it is for', 'Version'])
        self.progs.setRootIsDecorated(False); self.progs.setUniformRowHeights(True)
        self.progs.itemActivated.connect(lambda *_: self.start_chosen())
        rv.addWidget(self.progs, 1)
        r2 = QtWidgets.QHBoxLayout(); rv.addLayout(r2)
        for text, fn in (('Start it', self.start_chosen), ('Check for updates of all of them…', self.updates)):
            b = QtWidgets.QPushButton(text); b.setAutoDefault(False); b.clicked.connect(lambda _c=False, f=fn: f()); r2.addWidget(b)
        r2.addStretch(1)
        sp.setSizes([520, 420])

        self.say = QtWidgets.QLabel(''); self.say.setWordWrap(True); v.addWidget(self.say)
        row = QtWidgets.QHBoxLayout(); v.addLayout(row)
        self.on_start = QtWidgets.QCheckBox('Show this window when the program starts')
        self.on_start.setChecked(wanted())
        self.on_start.toggled.connect(lambda on: settings().setValue('home_on_start', 'true' if on else 'false'))
        row.addWidget(self.on_start); row.addStretch(1)
        b = QtWidgets.QPushButton('Close'); b.clicked.connect(self.reject); row.addWidget(b)
        self.fill()
        dress(self)

    # ------------------------------------------------------------------------------------------------- filling
    def fill(self):
        self.list.clear()
        rows = shared.recent_projects()
        for r in rows:
            it = QtWidgets.QTreeWidgetItem([str(r.get('name') or ''), os.path.dirname(str(r['path'])), _when(r.get('when'))])
            it.setData(0, QtCore.Qt.ItemDataRole.UserRole, str(r['path'])); self.list.addTopLevelItem(it)
        for i in range(3):
            self.list.resizeColumnToContents(i)
        self.progs.clear()
        v = shared.versions()
        me = getattr(self.host, 'name', '')
        for p in shared.PROGRAMS:
            there = pj.command(p) is not None
            it = QtWidgets.QTreeWidgetItem([p + (' (this one)' if p == me else ''), WHAT.get(p, ''),
                                            v.get(p, '') or ('' if there else 'not on this computer')])
            it.setData(0, QtCore.Qt.ItemDataRole.UserRole, p)
            if not there:
                it.setForeground(0, QtGui.QBrush(QtGui.QColor('#888888')))
            self.progs.addTopLevelItem(it)
        self.progs.resizeColumnToContents(0)
        self.say.setText(f'{len(rows)} projects in the list.' if rows else
                         'No projects yet. A project (.khm) holds one sample: every program adds its own results to it.')

    # ------------------------------------------------------------------------------------------------- doing
    def _chosen(self):
        it = self.list.currentItem()
        return str(it.data(0, QtCore.Qt.ItemDataRole.UserRole)) if it else ''

    def open_chosen(self):
        if not self.does_projects:
            self.say.setText('This program does not open projects itself. Start one of the others from the list.'); return
        p = self._chosen()
        if not p:
            self.say.setText('Choose a project from the list first.'); return
        if not os.path.isfile(p):
            self.say.setText('That project is not where it was. It may have been moved or deleted.'); return
        self.opened = p
        self.accept()
        self.open_project(p)

    def open_other(self):
        p, _ = QtWidgets.QFileDialog.getOpenFileName(self, 'Open a project', '', f'Projects (*{pj.EXT})')
        if p:
            self.opened = p; self.accept(); self.open_project(p)

    def new_project(self):
        self.accept(); self.open_project('')

    def forget(self):
        p = self._chosen()
        if p:
            shared.forget_project(p); self.fill()

    def start_chosen(self):
        it = self.progs.currentItem()
        if not it:
            self.say.setText('Choose a program first.'); return
        name = str(it.data(0, QtCore.Qt.ItemDataRole.UserRole))
        if name == getattr(self.host, 'name', ''):
            self.say.setText('That is this program.'); return
        if pj.command(name) is None:
            self.say.setText(f'{name} is not installed on this computer.'); return
        try:
            pj.open_with(name, '')
            self.say.setText(f'{name} is starting…')
        except (ValueError, OSError) as e:
            self.say.setText(f'{name} could not be started ({e}).')

    def updates(self):
        import shared_tools
        shared_tools.UpdateAllDialog(self, getattr(self.host, 'name', '')).exec()
        self.fill()


def settings():
    """Where the programs keep their settings; Manta's theme module is a different one, so fall back to Qt's own."""
    get = getattr(theme, 'settings', None)
    return get() if callable(get) else QtCore.QSettings('Khemeia', 'Shared')


def dress(window):
    """Let the program's theme paint this window, where it can."""
    reg = getattr(theme, 'register_window', None)
    if callable(reg):
        reg(window)


def wanted():
    """True unless the user cleared 'Show this window when the program starts'.

    The window opens with the program by default: it is where a project is picked up and where the other programs are
    reached from, so it is the first thing most people want. The tick in the window itself turns it off."""
    return str(settings().value('home_on_start', 'true')).lower() == 'true'


def show(host, win, open_project=None):
    d = HomeWindow(host, win, open_project)
    d.exec()
    return d.opened
