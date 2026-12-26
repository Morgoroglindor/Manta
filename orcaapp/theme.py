"""theme.py - Manta's look: the ocean palette, the Qt style sheet, the app icon, the header bar and the matplotlib style."""
import os
import sys

from PyQt6 import QtCore, QtGui, QtWidgets

APP_NAME = 'Manta'
FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts')
# One accent (the Manta navy), neutral surfaces, and red kept for things that stop a run.
NAVY, NAVY_SOFT = '#0B2540', '#E8EDF3'
BG, CARD, LINE, LINE_SOFT = '#F5F5F3', '#FFFFFF', '#DEDDD8', '#ECEBE7'
TEXT, MUTED, FAINT = '#1A1A1A', '#5F5E5A', '#8A8984'
RED, RED_BG, GREEN, AMBER = '#B42318', '#FDF1EF', '#1E7B3A', '#9A5B00'
ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')
STATE_COLOURS = {                                           # job state: (text, marker); text stays readable alone
    'running': (NAVY, '#257DE0'), 'queued': (MUTED, FAINT), 'done': (GREEN, GREEN),
    'failed': (RED, RED), 'stopped': (RED, RED), 'new': (MUTED, FAINT)}
SIZE = 12                                                   # base point size; View menu changes it
MIN_SIZE, MAX_SIZE = 9, 20

def qss():
    return f"""
QMainWindow, QDialog {{ background: {BG}; }}
QWidget {{ color: {TEXT}; font-size: {SIZE}pt; }}
QGroupBox {{ background: {CARD}; border: 1px solid {LINE}; border-radius: 4px; margin-top: 30px;
    padding: 14px 14px 12px 14px; }}
QGroupBox::title {{ subcontrol-origin: margin; subcontrol-position: top left; left: 2px; top: 4px; padding: 0;
    color: {TEXT}; font-weight: 600; font-size: {SIZE + 1}pt; }}
QGroupBox#sub {{ background: transparent; border: none; border-top: 1px solid {LINE_SOFT}; border-radius: 0;
    margin-top: 26px; padding: 8px 0 0 0; }}
QGroupBox#sub::title {{ left: 0; top: 2px; font-size: {SIZE}pt; color: {MUTED}; }}
QTabWidget::pane {{ border: none; background: {BG}; }}
QTabBar {{ qproperty-drawBase: 0; }}
QTabBar::tab {{ background: transparent; color: {MUTED}; padding: 10px 2px; margin-right: 26px; border: none;
    border-bottom: 2px solid transparent; }}
QTabBar::tab:selected {{ color: {TEXT}; border-bottom: 2px solid {NAVY}; font-weight: 600; }}
QTabBar::tab:hover {{ color: {TEXT}; }}
QTabWidget#inputs QTabBar::tab {{ padding: 6px 2px; margin-right: 18px; }}
QPushButton {{ background: {CARD}; border: 1px solid {LINE}; border-radius: 4px; padding: 7px 16px; color: {TEXT};
    min-height: 20px; }}
QPushButton:hover {{ border-color: {FAINT}; }}
QPushButton:pressed {{ background: {LINE_SOFT}; }}
QPushButton:focus {{ border-color: {NAVY}; }}
QPushButton#primary {{ background: {NAVY}; color: white; border: 1px solid {NAVY}; font-weight: 600;
    padding: 7px 30px; }}
QPushButton#primary:hover {{ background: #163A5F; }}
QPushButton#primary:disabled {{ background: {LINE}; border-color: {LINE}; color: {FAINT}; }}
QPushButton#danger {{ color: {RED}; }}
QPushButton#mini {{ padding: 7px 2px; }}
QScrollArea, QScrollArea > QWidget > QWidget#plain {{ background: transparent; border: none; }}
QTabBar::close-button {{ image: url(ASSETS/close.svg); width: 14px; height: 14px; subcontrol-position: right; }}
QTabBar::close-button:hover {{ background: {LINE}; border-radius: 3px; }}
QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox, QPlainTextEdit, QTextBrowser, QListWidget, QTreeWidget, QTableWidget {{
    background: {CARD}; border: 1px solid {LINE}; border-radius: 4px; padding: 5px 7px;
    selection-background-color: {NAVY_SOFT}; selection-color: {TEXT}; }}
QLineEdit:focus, QComboBox:focus, QSpinBox:focus, QDoubleSpinBox:focus, QPlainTextEdit:focus {{
    border-color: {NAVY}; }}
QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox {{ min-height: 22px; }}
QComboBox::drop-down {{ border: none; width: 20px; }}
QComboBox QAbstractItemView {{ border: 1px solid {LINE}; selection-background-color: {NAVY_SOFT}; padding: 2px; }}
QSpinBox, QDoubleSpinBox {{ padding-right: 20px; }}
QSpinBox::up-button, QDoubleSpinBox::up-button, QSpinBox::down-button, QDoubleSpinBox::down-button {{
    subcontrol-origin: border; width: 18px; border: none; background: transparent; }}
QSpinBox::up-button, QDoubleSpinBox::up-button {{ subcontrol-position: top right; }}
QSpinBox::down-button, QDoubleSpinBox::down-button {{ subcontrol-position: bottom right; }}
QSpinBox::up-arrow, QDoubleSpinBox::up-arrow {{ image: url(ASSETS/up.svg); width: 10px; height: 6px; }}
QSpinBox::down-arrow, QDoubleSpinBox::down-arrow {{ image: url(ASSETS/down.svg); width: 10px; height: 6px; }}
QComboBox::down-arrow {{ image: url(ASSETS/down.svg); width: 10px; height: 6px; }}
QHeaderView::section {{ background: {CARD}; color: {MUTED}; border: none; border-bottom: 1px solid {LINE};
    padding: 7px 8px; font-weight: 600; }}
QTableWidget {{ gridline-color: transparent; padding: 0; }}
QTableWidget::item {{ padding: 6px 8px; border-bottom: 1px solid {LINE_SOFT}; }}
QTableWidget::item:selected {{ background: {NAVY_SOFT}; color: {TEXT}; }}
QListWidget::item {{ padding: 8px 6px; border-bottom: 1px solid {LINE_SOFT}; }}
QListWidget, QTreeWidget {{ outline: 0; }}
QTreeWidget {{ padding: 0; }}
QTreeWidget::item {{ padding: 4px 6px; }}
QTreeWidget::item:selected {{ background: {NAVY_SOFT}; color: {TEXT}; }}
QProgressBar {{ background: {LINE_SOFT}; border: none; border-radius: 4px; }}
QProgressBar::chunk {{ background: {NAVY}; border-radius: 4px; }}
QListWidget::item:selected {{ background: {NAVY_SOFT}; color: {TEXT}; }}
QCheckBox {{ spacing: 7px; }}
QCheckBox::indicator {{ width: 16px; height: 16px; }}
QSplitter::handle {{ background: transparent; width: 10px; height: 10px; }}
QMenuBar {{ background: {CARD}; border-bottom: 1px solid {LINE}; padding: 2px 6px; }}
QMenuBar::item {{ padding: 5px 10px; }}
QMenuBar::item:selected {{ background: {LINE_SOFT}; }}
QMenu {{ background: {CARD}; border: 1px solid {LINE}; padding: 4px; }}
QMenu::item {{ padding: 6px 22px; }}
QMenu::item:selected {{ background: {NAVY_SOFT}; color: {TEXT}; }}
QLabel#note {{ color: {MUTED}; }}
QLabel#blocker {{ color: {RED}; background: {RED_BG}; border-left: 3px solid {RED}; padding: 8px 10px; }}
QLabel#muted {{ color: {MUTED}; }}
QLabel#formula {{ font-size: {SIZE + 3}pt; font-weight: 600; }}
QToolTip {{ background: {TEXT}; color: white; border: none; padding: 6px 8px; }}
QStatusBar {{ background: {CARD}; border-top: 1px solid {LINE}; color: {MUTED}; }}
QStatusBar QLabel {{ color: {MUTED}; padding: 0 10px; }}
QStatusBar QLabel#warn {{ color: {RED}; font-weight: 600; }}
""".replace('ASSETS', ASSETS.replace(os.sep, '/'))


QSS = qss()


def icon():
    ic = QtGui.QIcon()
    for name, sizes in (('manta-small.svg', (16, 24, 32)), ('manta.svg', (48, 64, 128, 256))):
        path = os.path.join(ASSETS, name)
        for s in sizes:
            ic.addFile(path, QtCore.QSize(s, s))
    return ic


def png(path, size=256):
    """Writes the icon as a PNG (for the Linux/WSLg start-menu entry)."""
    icon().pixmap(size, size).save(path)


def load_fonts():
    """Inter (bundled, SIL OFL) for the interface; returns the family name that will be used."""
    for name in sorted(os.listdir(FONTS)) if os.path.isdir(FONTS) else []:
        if name.lower().endswith(('.ttf', '.otf')):
            QtGui.QFontDatabase.addApplicationFont(os.path.join(FONTS, name))
    try:                                                    # the same font in the plots
        from matplotlib import font_manager
        for name in os.listdir(FONTS):
            if name.lower().endswith('.ttf'):
                font_manager.fontManager.addfont(os.path.join(FONTS, name))
    except Exception:
        pass
    for fam in ('Inter', 'Inter Variable', 'Segoe UI', 'Noto Sans', 'DejaVu Sans'):
        if fam in QtGui.QFontDatabase.families():
            return fam
    return QtGui.QFont().family()


FAMILY = 'Inter'


def apply(app, size=None):
    global FAMILY
    app.setStyle('Fusion')
    app.styleHints().setColorScheme(QtCore.Qt.ColorScheme.Light)     # Manta's colours are light ones, also on a dark Windows
    FAMILY = load_fonts()
    set_size(app, size or SIZE)
    app.setWindowIcon(icon())
    if sys.platform == 'win32':                            # its own taskbar button and icon, named as the shortcuts are:
        try:                                               # without this Windows gives a pinned icon and the running
            import ctypes                                  # window two separate buttons, and pinning makes a dead one
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID('Manta.ORCA')
        except Exception:
            pass


def set_size(app, size):
    """Changes the text size of the whole interface (the View menu)."""
    global SIZE
    SIZE = max(MIN_SIZE, min(MAX_SIZE, int(size)))
    f = QtGui.QFont(FAMILY, SIZE)
    f.setHintingPreference(QtGui.QFont.HintingPreference.PreferNoHinting)
    app.setFont(f)
    app.setStyleSheet(qss())
    return SIZE


def mono_font():
    f = QtGui.QFontDatabase.systemFont(QtGui.QFontDatabase.SystemFont.FixedFont)
    for fam in ('JetBrains Mono', 'Cascadia Mono', 'Consolas', 'DejaVu Sans Mono', 'Menlo', 'Courier New'):
        if fam in QtGui.QFontDatabase.families():
            f.setFamily(fam)
            break
    f.setPointSizeF(SIZE - 0.5)
    return f


class Shortened(QtWidgets.QLabel):
    """A one-line label that gives way: what does not fit is cut out of the middle, and the tooltip has it all.

    The status bar held the jobs folder's full path and a hint side by side, and a status bar will not be
    narrower than what is in it: 920 pixels on their own, more with a longer folder name.
    """

    def __init__(self, text='', keep=40):
        super().__init__()
        self.full = ''
        self.keep = keep                                     # never narrower than this, unless the text itself is
        self.setSizePolicy(QtWidgets.QSizePolicy.Policy.Ignored if keep <= 40 else QtWidgets.QSizePolicy.Policy.Preferred,
                           QtWidgets.QSizePolicy.Policy.Preferred)
        self.setText(text)

    def text(self):
        return self.full                                     # what it says, not what fits: callers mean the message

    def setText(self, text):
        self.full = text or ''
        self.setToolTip(self.full)
        self.updateGeometry()
        self._fit()

    def resizeEvent(self, e):
        super().resizeEvent(e)
        self._fit()

    def minimumSizeHint(self):
        natural = self.fontMetrics().horizontalAdvance(self.full) + 8
        return QtCore.QSize(min(natural, self.keep), super().minimumSizeHint().height())

    def sizeHint(self):
        return QtCore.QSize(self.fontMetrics().horizontalAdvance(self.full) + 8, super().sizeHint().height())

    def _fit(self):
        fitted = self.fontMetrics().elidedText(self.full, QtCore.Qt.TextElideMode.ElideMiddle, max(self.width() - 4, 20))
        QtWidgets.QLabel.setText(self, fitted)


class StatusBar(QtWidgets.QStatusBar):
    """Bottom line: ORCA version, resources, running jobs, settings problems. Plain text, no badges."""

    def __init__(self):
        super().__init__()
        self.setSizeGripEnabled(False)
        self.left = Shortened('')                            # the information gives way first...
        self.warn = Shortened('', keep=460)                  # ...a warning stays readable: it says what to do next
        self.warn.setObjectName('warn')
        self.addWidget(self.left, 1)
        self.addPermanentWidget(self.warn)

    def set_items(self, items, warning=''):
        self.left.setText('     ·     '.join(items))
        self.warn.setText(warning)
        self.warn.setVisible(bool(warning))


def style_axes(ax):
    """Recessive axes: no box, light horizontal grid, text in the text colours."""
    for side in ('top', 'right', 'left'):
        ax.spines[side].set_visible(False)
    ax.spines['bottom'].set_color(LINE)
    ax.tick_params(colors=MUTED, labelsize=SIZE - 1.5, length=0, pad=6)
    ax.grid(axis='y', color=LINE_SOFT, lw=1)
    ax.set_axisbelow(True)
    ax.xaxis.label.set_color(MUTED)
    ax.yaxis.label.set_color(MUTED)
    for t in ax.get_xticklabels() + ax.get_yticklabels():
        t.set_family(FAMILY)


# Validated categorical palette (dataviz reference slots 1-4), always in this order.
PLOT_COLOURS = ['#257DE0', '#F47230', '#00B894', '#F2A600']
