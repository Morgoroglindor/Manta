"""theme.py - Manta's look: light and dark, six accent colours, the Qt style sheet, the app icon and the plot style.

The colours are module names (theme.TEXT, theme.NAVY...) that the rest of Manta reads when it draws; use() swaps
them all for another mode or accent, and the window redraws what had fixed a colour (MainWindow.retheme)."""
import os
import sys

from PyQt6 import QtCore, QtGui, QtWidgets

APP_NAME = 'Manta'
FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts')
# One accent, neutral surfaces, and red kept for things that stop a run.
#   NAVY        the accent as a fill (primary button, selected tab, progress); ON_NAVY is text on it
#   NAVY_TEXT   the accent as text or a line on the page (links, the ! line, focus rings)
#   NAVY_SOFT   selected rows and menu items, behind TEXT
# The names stay NAVY... whatever the accent: the rest of Manta has always said theme.NAVY.
SURFACES = {
    'light': dict(BG='#F5F5F3', CARD='#FFFFFF', LINE='#DEDDD8', LINE_SOFT='#ECEBE7', TEXT='#1A1A1A', MUTED='#5F5E5A',
                  FAINT='#8A8984', RED='#B42318', RED_BG='#FDF1EF', GREEN='#1E7B3A', AMBER='#9A5B00', CODE_BG='#F4F4F1',
                  FOUND='#FFE9A8', TIP_BG='#1A1A1A', TIP_FG='#FFFFFF', RUNNING='#257DE0', ARROW='#5B6B7B'),
    'dark': dict(BG='#15181C', CARD='#1D2126', LINE='#363C44', LINE_SOFT='#282D33', TEXT='#E8EAED', MUTED='#A9B0B9',
                 FAINT='#7D8590', RED='#FF8A7A', RED_BG='#3A201D', GREEN='#72D08F', AMBER='#E8B866', CODE_BG='#252A30',
                 FOUND='#6B5718', TIP_BG='#2E343B', TIP_FG='#E8EAED', RUNNING='#7DB4F5', ARROW='#AEB6C0'),
}
#: name: {mode: (fill, fill when pointed at, text on the fill, as text on the page, selection behind TEXT)}
ACCENTS = {
    'Navy': {'light': ('#0B2540', '#163A5F', '#FFFFFF', '#0B2540', '#E8EDF3'),
             'dark': ('#8DB8EA', '#A8C9F0', '#0B2540', '#8DB8EA', '#22344A')},
    'Teal': {'light': ('#0E5E5A', '#177A75', '#FFFFFF', '#0E5E5A', '#E2F1EF'),
             'dark': ('#62C9C0', '#82D6CF', '#0A2B29', '#6FD0C8', '#1B3634')},
    'Plum': {'light': ('#6B2456', '#86326F', '#FFFFFF', '#6B2456', '#F3E7F0'),
             'dark': ('#DA9DC8', '#E6B6D8', '#3A1230', '#E0A8D0', '#3A2535')},
    'Forest': {'light': ('#2D5A27', '#3B7334', '#FFFFFF', '#2D5A27', '#E8F1E6'),
               'dark': ('#92CC87', '#A9D99F', '#15301A', '#9AD28F', '#25331F')},
    'Rust': {'light': ('#963312', '#B3431C', '#FFFFFF', '#963312', '#F7EAE4'),
             'dark': ('#F0A27C', '#F5B798', '#3D1608', '#F2AB88', '#3A2820')},
    'Graphite': {'light': ('#333A44', '#4A525E', '#FFFFFF', '#333A44', '#EBEDF0'),
                 'dark': ('#C5CCD4', '#D7DCE2', '#1D2126', '#C9D0D8', '#2F353C')},
}
MODES = ('light', 'dark', 'system')                         # 'system': as Windows is set, and it follows a change
MODE, ACCENT, DARK = 'light', 'Navy', False                 # in use now (MODE never 'system')
ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')


def use(mode='light', accent='Navy'):
    """Make the module's colours those of this mode ('light' or 'dark') and accent. Nothing is redrawn here."""
    global MODE, ACCENT, DARK, NAVY, NAVY_HOVER, ON_NAVY, NAVY_TEXT, NAVY_SOFT, STATE_COLOURS
    mode = 'dark' if mode == 'dark' else 'light'
    accent = accent if accent in ACCENTS else 'Navy'
    MODE, ACCENT, DARK = mode, accent, mode == 'dark'
    globals().update(SURFACES[mode])
    NAVY, NAVY_HOVER, ON_NAVY, NAVY_TEXT, NAVY_SOFT = ACCENTS[accent][mode]
    STATE_COLOURS = {                                       # job state: (text, marker); text stays readable alone
        'running': (NAVY_TEXT, RUNNING), 'queued': (MUTED, FAINT), 'done': (GREEN, GREEN),
        'failed': (RED, RED), 'stopped': (RED, RED), 'new': (MUTED, FAINT)}


use()
SIZE = 12                                                   # base point size; View menu changes it
MIN_SIZE, MAX_SIZE = 9, 20

def qss():
    ICONS = '-dark' if DARK else ''                         # the arrows and the tab cross, light on dark
    return f"""
QMainWindow, QDialog {{ background: {BG}; }}
QWidget {{ color: {TEXT}; font-size: {SIZE}pt; }}
QWidget:disabled {{ color: {FAINT}; }}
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
QTabBar::tab:selected {{ color: {TEXT}; border-bottom: 2px solid {NAVY_TEXT}; font-weight: 600; }}
QTabBar::tab:hover {{ color: {TEXT}; }}
QTabWidget#inputs QTabBar::tab {{ padding: 6px 2px; margin-right: 18px; }}
QPushButton {{ background: {CARD}; border: 1px solid {LINE}; border-radius: 4px; padding: 7px 16px; color: {TEXT};
    min-height: 20px; }}
QPushButton:hover {{ border-color: {FAINT}; }}
QPushButton:pressed {{ background: {LINE_SOFT}; }}
QPushButton:focus {{ border-color: {NAVY_TEXT}; }}
QPushButton:disabled {{ color: {FAINT}; border-color: {LINE_SOFT}; }}
QPushButton#primary {{ background: {NAVY}; color: {ON_NAVY}; border: 1px solid {NAVY}; font-weight: 600;
    padding: 7px 30px; }}
QPushButton#primary:hover {{ background: {NAVY_HOVER}; border-color: {NAVY_HOVER}; }}
QPushButton#primary:disabled {{ background: {LINE}; border-color: {LINE}; color: {FAINT}; }}
QPushButton#danger {{ color: {RED}; }}
QPushButton#mini {{ padding: 7px 2px; }}
QScrollArea, QScrollArea > QWidget > QWidget#plain {{ background: transparent; border: none; }}
QTabBar::close-button {{ image: url(ASSETS/close{ICONS}.svg); width: 14px; height: 14px; subcontrol-position: right; }}
QTabBar::close-button:hover {{ background: {LINE}; border-radius: 3px; }}
QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox, QPlainTextEdit, QTextBrowser, QListWidget, QTreeWidget, QTableWidget {{
    background: {CARD}; border: 1px solid {LINE}; border-radius: 4px; padding: 5px 7px;
    selection-background-color: {NAVY_SOFT}; selection-color: {TEXT}; }}
QLineEdit:focus, QComboBox:focus, QSpinBox:focus, QDoubleSpinBox:focus, QPlainTextEdit:focus {{
    border-color: {NAVY_TEXT}; }}
QLineEdit:disabled, QComboBox:disabled, QSpinBox:disabled, QDoubleSpinBox:disabled {{ background: {BG};
    border-color: {LINE_SOFT}; }}
QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox {{ min-height: 22px; }}
QComboBox::drop-down {{ border: none; width: 20px; }}
QComboBox QAbstractItemView {{ background: {CARD}; border: 1px solid {LINE}; selection-background-color: {NAVY_SOFT};
    selection-color: {TEXT}; padding: 2px; }}
QSpinBox, QDoubleSpinBox {{ padding-right: 20px; }}
QSpinBox::up-button, QDoubleSpinBox::up-button, QSpinBox::down-button, QDoubleSpinBox::down-button {{
    subcontrol-origin: border; width: 18px; border: none; background: transparent; }}
QSpinBox::up-button, QDoubleSpinBox::up-button {{ subcontrol-position: top right; }}
QSpinBox::down-button, QDoubleSpinBox::down-button {{ subcontrol-position: bottom right; }}
QSpinBox::up-arrow, QDoubleSpinBox::up-arrow {{ image: url(ASSETS/up{ICONS}.svg); width: 10px; height: 6px; }}
QSpinBox::down-arrow, QDoubleSpinBox::down-arrow {{ image: url(ASSETS/down{ICONS}.svg); width: 10px; height: 6px; }}
QComboBox::down-arrow {{ image: url(ASSETS/down{ICONS}.svg); width: 10px; height: 6px; }}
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
QToolTip {{ background: {TIP_BG}; color: {TIP_FG}; border: 1px solid {LINE}; padding: 6px 8px; }}
QStatusBar {{ background: {CARD}; border-top: 1px solid {LINE}; color: {MUTED}; }}
QStatusBar QLabel {{ color: {MUTED}; padding: 0 10px; }}
QStatusBar QLabel#warn {{ color: {RED}; font-weight: 600; }}
QPlainTextEdit, QTextBrowser {{ selection-background-color: {NAVY_SOFT}; }}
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


PREF = 'system'                                             # what was chosen: 'light', 'dark' or 'system'
_applied = False                                            # apply() has run: PREF is the person's choice
_following = None                                           # the hook on Windows' own light/dark setting


def system_mode(app):
    """Light or dark, as the operating system is set (Qt 6.5+); light when it cannot say."""
    try:
        return 'dark' if app.styleHints().colorScheme() == QtCore.Qt.ColorScheme.Dark else 'light'
    except AttributeError:
        return 'light'


def _scheme(app, pref):
    """Tells Qt the scheme in use, so the title bar and the native dialogs are dark or light with the window
    (Qt 6.8+). 'system' hands it back to the operating system: Unknown, then Qt reports Windows' own setting."""
    want = {'light': QtCore.Qt.ColorScheme.Light, 'dark': QtCore.Qt.ColorScheme.Dark}.get(pref, QtCore.Qt.ColorScheme.Unknown)
    try:
        app.styleHints().setColorScheme(want)
    except AttributeError:
        pass


def palette():
    """Every role Fusion paints with: check boxes, placeholders, links and disabled text go by it, not the sheet."""
    P, G = QtGui.QPalette.ColorRole, QtGui.QPalette.ColorGroup
    pal = QtGui.QPalette()
    roles = {P.Window: BG, P.WindowText: TEXT, P.Base: CARD, P.AlternateBase: LINE_SOFT, P.Text: TEXT,
             P.Button: CARD, P.ButtonText: TEXT, P.BrightText: '#FFFFFF', P.Highlight: NAVY_SOFT,
             P.HighlightedText: TEXT, P.Link: NAVY_TEXT, P.LinkVisited: NAVY_TEXT, P.ToolTipBase: TIP_BG,
             P.ToolTipText: TIP_FG, P.PlaceholderText: FAINT, P.Light: CARD, P.Midlight: LINE_SOFT, P.Mid: LINE,
             P.Dark: FAINT, P.Shadow: '#000000', P.Accent: NAVY}
    for role, colour in roles.items():
        pal.setColor(role, QtGui.QColor(colour))
    for role in (P.WindowText, P.Text, P.ButtonText):
        pal.setColor(G.Disabled, role, QtGui.QColor(FAINT))
    pal.setColor(G.Disabled, P.Base, QtGui.QColor(BG))
    pal.setColor(G.Disabled, P.Button, QtGui.QColor(BG))
    return pal


def plot_style():
    """matplotlib's own defaults in the theme's colours, for what is drawn from now on (legends, new figures)."""
    try:
        import matplotlib
    except ImportError:
        return
    matplotlib.rcParams.update({'figure.facecolor': CARD, 'axes.facecolor': CARD, 'savefig.facecolor': 'white',
                                'text.color': TEXT, 'axes.labelcolor': MUTED, 'axes.edgecolor': LINE,
                                'xtick.color': MUTED, 'ytick.color': MUTED, 'legend.labelcolor': TEXT})


def set_theme(app, pref=None, accent=None):
    """Light, dark or as the system is set, in one of the ACCENTS; the whole interface takes it at once.
    Returns the mode in use. The window redraws what keeps its own colours (MainWindow.retheme)."""
    global PREF
    PREF = pref if pref in MODES else PREF
    _scheme(app, PREF)
    use(system_mode(app) if PREF == 'system' else PREF, accent or ACCENT)
    app.setPalette(palette())
    app.setStyleSheet(qss())
    plot_style()
    return MODE


def follow_system(app, then=None):
    """While 'system' is chosen, a change of Windows' own setting changes Manta too; then() redraws the rest."""
    global _following

    def changed(*_):
        if PREF == 'system' and system_mode(app) != MODE:
            set_theme(app)
            if then:
                then()
    try:
        if _following is not None:
            app.styleHints().colorSchemeChanged.disconnect(_following)
        app.styleHints().colorSchemeChanged.connect(changed)
        _following = changed
    except (AttributeError, TypeError):
        pass


def apply(app, size=None, pref='system', accent='Navy'):
    global FAMILY, _applied
    app.setStyle('Fusion')
    FAMILY = load_fonts()
    set_theme(app, pref, accent)
    _applied = True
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


def style_figure(fig):
    """The figure and its plots on the card colour of the theme."""
    fig.set_facecolor(CARD)
    for ax in fig.axes:
        ax.set_facecolor(CARD)


def recolour(fig, old):
    """An already drawn figure in the colours of now, from those it was drawn in (old: a SURFACES/ACCENTS dict
    such as colours()). The panels redraw only when their job changes, so a theme switch has to reach in."""
    from matplotlib.colors import to_hex, to_rgba
    now = colours()
    swap = {}
    for k, v in old.items():
        if k in now and isinstance(v, str) and v != now[k]:
            swap.setdefault(to_hex(v).lower(), now[k])
    swap.setdefault('#000000', now['TEXT'])                 # matplotlib's own black, for what was left at its default

    def new(c):
        try:
            return swap.get(to_hex(to_rgba(c), keep_alpha=False).lower())
        except (ValueError, TypeError):
            return None
    for a in fig.findobj():
        for get, put in (('get_color', 'set_color'), ('get_edgecolor', 'set_edgecolor'),
                         ('get_facecolor', 'set_facecolor')):
            if not (hasattr(a, get) and hasattr(a, put)):
                continue
            try:
                c = getattr(a, get)()
            except Exception:
                continue
            if isinstance(c, str) or (hasattr(c, '__len__') and len(c) in (3, 4) and not hasattr(c[0], '__len__')):
                n = new(c)
                if n:
                    getattr(a, put)(n)
            elif hasattr(c, '__len__') and len(c) and hasattr(c[0], '__len__'):
                rows = [new(x) or to_hex(x, keep_alpha=True) for x in c]
                if any(new(x) for x in c):
                    getattr(a, put)(rows)
    style_figure(fig)


def colours():
    """The colours in use now, by name: to compare with later (recolour)."""
    return {k: globals()[k] for k in (*SURFACES['light'], 'NAVY', 'NAVY_HOVER', 'ON_NAVY', 'NAVY_TEXT', 'NAVY_SOFT')}


def style_axes(ax):
    """Recessive axes: no box, light horizontal grid, text in the text colours."""
    style_figure(ax.figure)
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
