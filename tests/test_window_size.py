"""Manta's window fits the screen it opens on, with nothing lost off the edge.

The calculation page put its three columns side by side at full width, so the window would not be narrower than
2053 pixels on any screen: a 2560 x 1600 screen at 150 % leaves 1707, and what did not fit was simply off the edge.
"""
import os

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
import pytest
from PyQt6 import QtCore, QtGui, QtWidgets

from orcaapp import machines, theme
from orcaapp.settings import Settings

# room for a window, in logical pixels, with the taskbar taken off
SCREENS = {
    '2560 x 1600 at 150 %': (1707, 1019),
    '1920 x 1080 at 100 %': (1920, 1032),
    '1920 x 1080 at 125 %': (1536, 816),
    '1920 x 1080 at 150 %': (1280, 672),
    '1366 x 768 laptop': (1366, 720),
}


class Screen:
    def __init__(self, w, h):
        self.room = QtCore.QRect(0, 0, w, h)

    def availableGeometry(self):
        return self.room


@pytest.fixture
def make(tmp_path, monkeypatch):
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication(['t'])
    theme.apply(app)
    monkeypatch.setattr(machines, 'load', lambda *a: [])
    monkeypatch.setattr(machines, 'save', lambda *a: None)
    from orcaapp import gui
    made = []

    def build(w, h):
        monkeypatch.setattr(QtGui.QGuiApplication, 'primaryScreen', staticmethod(lambda: Screen(w, h)))
        s = Settings(); s.jobs_dir = str(tmp_path / 'jobs'); os.makedirs(s.jobs_dir, exist_ok=True); s.system = 'Windows'
        win = gui.MainWindow(s); win.timer.stop(); win.show(); app.processEvents()
        made.append(win)
        return win
    yield build
    for win in made:
        win.timer.stop(); win.close(); win.deleteLater()


@pytest.mark.parametrize('screen', SCREENS)
def test_the_window_opens_inside_the_screen_and_can_be_made_to_fit(make, screen):
    W, H = SCREENS[screen]
    win = make(W, H)
    least = win.minimumSizeHint()
    assert least.width() <= W and least.height() <= H, f'{screen}: it will not go below {least.width()} x {least.height()}'
    assert win.width() <= W and win.height() <= H, f'{screen}: it opens at {win.width()} x {win.height()}'
    for i in range(win.tabs.count()):                         # and no page on its own is wider than the screen
        page = win.tabs.widget(i).minimumSizeHint()
        assert page.width() <= W and page.height() <= H, f'{screen}: the {win.tabs.tabText(i)} page needs {page.width()} x {page.height()}'


def test_a_longer_calculation_does_not_make_the_window_wider(make):
    win = make(1707, 1019)
    before = win.minimumSizeHint().width()
    win.stale_label.setText(' → '.join(['xTB pre-optimisation', 'B3LYP-D3BJ/def2-TZVP optimisation', 'frequencies',
                                        'B2PLYP/def2-TZVPD TDDFT (5 states)', 'DLPNO-STEOM-CCSD', 'NMR shieldings'] * 3))
    QtWidgets.QApplication.processEvents()
    assert win.minimumSizeHint().width() == before            # it wraps downward instead


def test_a_long_jobs_folder_shortens_in_the_status_bar(make):
    win = make(1707, 1019)
    path = 'C:\\' + '\\'.join(['a very long folder name for the calculations'] * 8)
    win.status.set_items([f'jobs in {path}'], 'Add the machine that has ORCA in File > Machines')
    QtWidgets.QApplication.processEvents()
    assert win.status.minimumSizeHint().width() < 600          # the bar gives way: it was 920 and grew with the path
    assert path in win.status.left.toolTip()                  # and the whole of it is still there, on hover
    assert win.status.left.text() == f'jobs in {path}'         # the label still says all of it to whoever asks
    shown = QtWidgets.QLabel.text(win.status.left)
    assert len(shown) < len(f'jobs in {path}') and '…' in shown


@pytest.mark.parametrize('screen', SCREENS)
def test_a_warning_in_the_status_bar_stays_readable(make, screen):
    """The information line gives way first; a warning says what to do next, so it is never cut."""
    W, H = SCREENS[screen]
    win = make(W, H)
    warning = 'Add the machine that has ORCA in File > Machines'
    win.status.set_items(['ORCA 6.0.1', 'jobs in ' + 'C:\\' + 'x' * 200], warning)
    QtWidgets.QApplication.processEvents()
    assert QtWidgets.QLabel.text(win.status.warn) == warning, f'{screen}: shown as {QtWidgets.QLabel.text(win.status.warn)!r}'


def test_a_shortened_list_says_its_whole_choice_and_keeps_its_own_explanation(make):
    from orcaapp import gui
    win = make(1707, 1019)
    boxes = [c for c in win.tabs.widget(0).findChildren(QtWidgets.QComboBox) if c.count() > 1]
    assert boxes and all(c.sizeAdjustPolicy() == QtWidgets.QComboBox.SizeAdjustPolicy.AdjustToMinimumContentsLengthWithIcon
                         for c in boxes)
    grid = next(c for c in boxes if 'DefGrid' in c.toolTip())          # one that explains itself on hover
    own = grid.toolTip()

    grid.setFixedWidth(60); QtWidgets.QApplication.processEvents()   # far too narrow for 'ORCA default (DefGrid2)'
    tip = gui.full_choice_tip(grid)
    assert tip.startswith(grid.currentText()) and own in tip          # the whole choice first, its explanation kept
    assert grid.toolTip() == own                                     # and nothing was written over

    grid.setMinimumWidth(0); grid.setMaximumWidth(16777215); grid.setFixedWidth(600); QtWidgets.QApplication.processEvents()
    assert gui.full_choice_tip(grid) == own                          # room for all of it: just the explanation

    grid.blockSignals(True); grid.setCurrentIndex((grid.currentIndex() + 1) % grid.count()); grid.blockSignals(False)
    grid.setFixedWidth(60); QtWidgets.QApplication.processEvents()   # a preset changes it without a signal
    assert gui.full_choice_tip(grid).startswith(grid.currentText())


def _cut_sideways(page):
    """Controls whose right edge is past the right edge of what shows them: a scroll area's view, else the page."""
    out = []
    for c in page.findChildren(QtWidgets.QWidget):
        if not isinstance(c, (QtWidgets.QAbstractButton, QtWidgets.QComboBox, QtWidgets.QAbstractSpinBox, QtWidgets.QLineEdit)):
            continue
        if not c.isVisibleTo(page) or isinstance(c.parentWidget(), QtWidgets.QTabBar):
            continue
        holder, p = page, c.parentWidget()
        while p is not None and p is not page:
            if isinstance(p, QtWidgets.QAbstractScrollArea):
                holder = p.viewport(); break
            p = p.parentWidget()
        if c.mapTo(holder, QtCore.QPoint(c.width(), 0)).x() > holder.width() + 1:
            out.append(getattr(c, 'text', lambda: type(c).__name__)())
    return out


@pytest.mark.parametrize('screen', ['2560 x 1600 at 150 %', '1920 x 1080 at 100 %'])
def test_with_room_for_it_nothing_is_cut_off(make, screen):
    """Where the screen has room for all three columns, none of them scrolls sideways: everything shows."""
    W, H = SCREENS[screen]
    win = make(W, H)
    _needs, page = win.calc_needs()
    assert page + 40 <= W, f'the calculation page needs {page} on a {W}-wide screen'
    for i in range(win.tabs.count()):
        win.tabs.setCurrentIndex(i); QtWidgets.QApplication.processEvents()
        assert _cut_sideways(win.tabs.widget(i)) == [], f'{screen}: cut off on {win.tabs.tabText(i)}'
