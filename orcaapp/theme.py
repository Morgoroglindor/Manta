"""theme.py - Manta's look: the ocean palette, the Qt style sheet, the app icon, the header bar and the matplotlib style."""
import os

from PyQt6 import QtCore, QtGui, QtWidgets

APP_NAME = 'Manta'
TAGLINE = 'quantum chemistry with ORCA, from drawing to spectrum'
ABYSS, OCEAN, TEAL, FOAM, CORAL = '#0B2540', '#1E5A8A', '#14B8A6', '#E6F7F5', '#F97362'
TEAL_DARK, TEAL_LIGHT, CORAL_DARK, CORAL_LIGHT = '#085041', '#9FE1CB', '#993C1D', '#FAECE7'
BG, CARD, LINE, MUTED, TEXT = '#F3F6F9', '#FFFFFF', '#D8E0E8', '#5B6B7B', '#13263A'
ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets')
STATE_COLOURS = {                                           # job state: (text, background)
    'running': (TEAL_DARK, FOAM), 'queued': ('#0C447C', '#E6F1FB'), 'done': ('#27500A', '#EAF3DE'),
    'failed': (CORAL_DARK, CORAL_LIGHT), 'stopped': (CORAL_DARK, CORAL_LIGHT), 'new': (MUTED, '#EEF1F4')}

QSS = f"""
QMainWindow, QDialog {{ background: {BG}; }}
QWidget {{ color: {TEXT}; font-size: 10pt; }}
QGroupBox {{ background: {CARD}; border: 1px solid {LINE}; border-radius: 10px; margin-top: 14px; padding: 12px 10px 10px 10px; }}
QGroupBox::title {{ subcontrol-origin: margin; left: 12px; padding: 0 4px; color: {ABYSS}; font-weight: 600; }}
QTabWidget::pane {{ border: none; background: {BG}; }}
QTabBar::tab {{ background: transparent; color: {MUTED}; padding: 8px 18px; border: none; border-bottom: 2px solid transparent; }}
QTabBar::tab:selected {{ color: {ABYSS}; border-bottom: 2px solid {TEAL}; font-weight: 600; }}
QTabBar::tab:hover {{ color: {ABYSS}; }}
QTabWidget#inputs QTabBar::tab {{ padding: 5px 12px; }}
QPushButton {{ background: {CARD}; border: 1px solid {LINE}; border-radius: 7px; padding: 6px 14px; color: {ABYSS}; }}
QPushButton:hover {{ border-color: {OCEAN}; background: {FOAM}; }}
QPushButton:pressed {{ background: {TEAL_LIGHT}; }}
QPushButton#primary {{ background: {OCEAN}; color: white; border: none; font-weight: 600; padding: 7px 26px; }}
QPushButton#primary:hover {{ background: {ABYSS}; }}
QPushButton#danger {{ color: {CORAL_DARK}; }}
QLineEdit, QComboBox, QSpinBox, QDoubleSpinBox, QPlainTextEdit, QTextBrowser, QListWidget, QTableWidget {{
    background: {CARD}; border: 1px solid {LINE}; border-radius: 6px; padding: 4px 6px;
    selection-background-color: {TEAL_LIGHT}; selection-color: {ABYSS}; }}
QLineEdit:focus, QComboBox:focus, QSpinBox:focus, QDoubleSpinBox:focus, QPlainTextEdit:focus {{ border-color: {TEAL}; }}
QComboBox::drop-down {{ border: none; width: 18px; }}
QSpinBox, QDoubleSpinBox {{ padding-right: 18px; }}
QSpinBox::up-button, QDoubleSpinBox::up-button, QSpinBox::down-button, QDoubleSpinBox::down-button {{
    subcontrol-origin: border; width: 16px; border: none; background: transparent; }}
QSpinBox::up-button, QDoubleSpinBox::up-button {{ subcontrol-position: top right; }}
QSpinBox::down-button, QDoubleSpinBox::down-button {{ subcontrol-position: bottom right; }}
QSpinBox::up-arrow, QDoubleSpinBox::up-arrow {{ image: url(ASSETS/up.svg); width: 10px; height: 6px; }}
QSpinBox::down-arrow, QDoubleSpinBox::down-arrow {{ image: url(ASSETS/down.svg); width: 10px; height: 6px; }}
QComboBox::down-arrow {{ image: url(ASSETS/down.svg); width: 10px; height: 6px; }}
QGroupBox {{ padding-top: 18px; }}
QGroupBox::title {{ subcontrol-position: top left; top: 6px; }}
QHeaderView::section {{ background: {BG}; color: {MUTED}; border: none; border-bottom: 1px solid {LINE}; padding: 6px; font-weight: 600; }}
QTableWidget {{ gridline-color: transparent; }}
QTableWidget::item {{ padding: 4px; border-bottom: 1px solid #EEF2F6; }}
QTableWidget::item:selected {{ background: {FOAM}; color: {ABYSS}; }}
QListWidget::item {{ padding: 6px; border-bottom: 1px solid #EEF2F6; }}
QListWidget::item:selected {{ background: {FOAM}; color: {ABYSS}; }}
QCheckBox::indicator {{ width: 15px; height: 15px; }}
QSplitter::handle {{ background: transparent; width: 8px; height: 8px; }}
QMenuBar {{ background: {ABYSS}; color: white; }}
QMenuBar::item:selected {{ background: {OCEAN}; }}
QMenu {{ background: {CARD}; border: 1px solid {LINE}; }}
QMenu::item:selected {{ background: {FOAM}; color: {ABYSS}; }}
QLabel#note {{ color: {CORAL_DARK}; }}
QLabel#muted {{ color: {MUTED}; }}
QToolTip {{ background: {ABYSS}; color: white; border: none; padding: 5px; }}
""".replace('ASSETS', ASSETS.replace(os.sep, '/'))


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


def apply(app):
    app.setStyle('Fusion')
    app.setStyleSheet(QSS)
    app.setWindowIcon(icon())
    f = app.font()
    for fam in ('Inter', 'Segoe UI', 'Noto Sans', 'DejaVu Sans'):
        if fam in QtGui.QFontDatabase.families():
            f.setFamily(fam)
            break
    app.setFont(f)


def mono_font():
    f = QtGui.QFontDatabase.systemFont(QtGui.QFontDatabase.SystemFont.FixedFont)
    for fam in ('JetBrains Mono', 'Cascadia Mono', 'DejaVu Sans Mono'):
        if fam in QtGui.QFontDatabase.families():
            f.setFamily(fam)
            break
    f.setPointSize(10)
    return f


def chip(text, fg, bg):
    lab = QtWidgets.QLabel(text)
    lab.setStyleSheet(f'background: {bg}; color: {fg}; border-radius: 9px; padding: 3px 11px; font-size: 9pt;')
    return lab


class Header(QtWidgets.QFrame):
    """The abyss-navy bar on top: icon, name, tagline and status chips."""

    def __init__(self):
        super().__init__()
        self.setStyleSheet(f'QFrame {{ background: {ABYSS}; }} QLabel {{ background: transparent; }}')
        lay = QtWidgets.QHBoxLayout(self)
        lay.setContentsMargins(18, 10, 18, 10)
        lay.setSpacing(12)
        logo = QtWidgets.QLabel()
        logo.setPixmap(icon().pixmap(40, 40))
        name = QtWidgets.QLabel(APP_NAME)
        name.setStyleSheet('color: white; font-size: 17pt; font-weight: 600;')
        tag = QtWidgets.QLabel(TAGLINE)
        tag.setStyleSheet(f'color: {TEAL_LIGHT}; font-size: 9pt;')
        words = QtWidgets.QVBoxLayout()
        words.setSpacing(0)
        words.addWidget(name)
        words.addWidget(tag)
        lay.addWidget(logo)
        lay.addLayout(words)
        lay.addStretch(1)
        self.chips = QtWidgets.QHBoxLayout()
        self.chips.setSpacing(8)
        lay.addLayout(self.chips)

    def set_chips(self, items):
        """items: [(text, kind)] with kind 'info', 'ok' or 'warn'."""
        while self.chips.count():
            w = self.chips.takeAt(0).widget()
            if w:
                w.deleteLater()
        colours = {'info': ('#E6F7F5', OCEAN), 'ok': ('#04342C', TEAL), 'warn': ('white', CORAL)}
        for text, kind in items:
            self.chips.addWidget(chip(text, *colours[kind]))


def style_axes(ax):
    for side in ('top', 'right'):
        ax.spines[side].set_visible(False)
    for side in ('left', 'bottom'):
        ax.spines[side].set_color(LINE)
    ax.tick_params(colors=MUTED, labelsize=8)
    ax.xaxis.label.set_color(MUTED)
    ax.yaxis.label.set_color(MUTED)


PLOT_COLOURS = [OCEAN, TEAL, '#7F77DD', '#BA7517', ABYSS]
