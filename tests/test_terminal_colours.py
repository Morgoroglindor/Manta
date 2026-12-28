"""The terminals' colours: four schemes, one that matches the window, your own; readable, kept, and applied at once."""
import os

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
import pytest
from PyQt6 import QtWidgets

from orcaapp import machines, terminal as T, theme
from orcaapp.settings import Settings


@pytest.fixture(autouse=True)
def back_to_navy():
    yield
    T.use_scheme('Navy')
    app = QtWidgets.QApplication.instance()
    if app is not None:
        theme.set_theme(app, 'light', 'Navy')


@pytest.mark.parametrize('mode', ['light', 'dark'])
@pytest.mark.parametrize('name', [*T.SCHEMES, T.MATCH])
def test_every_scheme_reads_well(name, mode):
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication(['t'])
    theme.set_theme(app, mode); T.use_scheme(name)
    assert T.contrast(T.FORE, T.BACK) >= 7 and T.contrast(T.ON_SELECT, T.SELECT) >= 4.5 and T.contrast(T.CURSOR, T.BACK) >= 3
    for colour, value in T.NAMED.items():
        if colour not in ('black', 'bfightmagenta'):          # black on a dark screen is meant to be dim
            assert T.contrast(value, T.BACK) >= 3.5, (name, mode, colour)


def test_a_light_background_takes_dark_program_colours():
    T.use_scheme('Paper')
    assert T.NAMED['white'] == T.ON_LIGHT['white']            # white text would vanish on paper
    T.use_scheme(T.OWN, {'back': '#FFFFF0', 'fore': '#202020'})
    assert T.NAMED['green'] == T.ON_LIGHT['green'] and T.CURSOR == '#202020'
    T.use_scheme(T.OWN, {'back': '#101010', 'fore': '#E0E0E0', 'cursor': '#FF00FF'})
    assert T.NAMED['green'] == T.ON_DARK['green'] and T.CURSOR == '#FF00FF'


@pytest.fixture
def win(tmp_path, monkeypatch):
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication(['t']); theme.apply(app, None, 'light')
    monkeypatch.setattr(machines, 'load', lambda *a: []); monkeypatch.setattr(machines, 'save', lambda *a: None)
    from orcaapp import gui
    s = Settings(); s.jobs_dir = str(tmp_path / 'jobs'); os.makedirs(s.jobs_dir); s.system = 'Windows'
    s.terminal_colours = 'Phosphor'
    saved = []
    monkeypatch.setattr(Settings, 'save', lambda self, *a: saved.append((self.terminal_colours, dict(self.terminal_own))))
    w = gui.MainWindow(s); w.timer.stop(); w.show(); w.saved = saved
    yield w
    w.timer.stop(); w.close(); w.deleteLater()


def test_the_choice_comes_back_and_is_saved(win):
    assert T.SCHEME == 'Phosphor'                              # from the settings
    menu = win.terminals.colour_menu; menu.aboutToShow.emit()
    names = [a.text() for a in menu.actions() if a.text()]
    assert names[:5] == ['Navy', 'Black', 'Paper', 'Phosphor', T.MATCH] and names[-1].startswith(T.OWN)
    assert next(a for a in menu.actions() if a.text() == 'Phosphor').isChecked()
    next(a for a in menu.actions() if a.text() == 'Paper').trigger()
    assert T.SCHEME == 'Paper' and T.BACK == T.SCHEMES['Paper'][0] and win.saved[-1] == ('Paper', {})
    view = next(a.menu() for a in win.menuBar().actions() if a.text() == '&View')
    assert any(a.menu() is menu for a in view.actions())       # the same menu under View


def test_match_the_window_follows_a_theme_switch(win):
    win.terminals.set_colours(T.MATCH)
    light = T.BACK
    win.change_theme(pref='dark')
    assert T.BACK == theme.CARD != light


def test_your_own_colours_warn_when_hard_to_read(win, monkeypatch):
    from PyQt6 import QtGui
    picks = iter(['#202020', '#303030'])
    monkeypatch.setattr(QtWidgets.QColorDialog, 'getColor', staticmethod(lambda *a, **k: QtGui.QColor(next(picks))))
    monkeypatch.setattr(T.OwnColours, 'exec', lambda self: (self.pick('back'), self.pick('fore'), 1)[-1])
    win.terminals.choose_own()
    assert T.SCHEME == T.OWN and T.BACK == '#202020' and T.FORE == '#303030'
    assert win.saved[-1] == (T.OWN, {'back': '#202020', 'fore': '#303030', 'cursor': win.saved[-1][1]['cursor']})
    d = T.OwnColours({'back': '#202020', 'fore': '#303030'})
    assert 'hard to read' in d.warn.text()
    d = T.OwnColours({'back': '#000000', 'fore': '#FFFFFF'})
    assert d.warn.text() == ''


def test_cancelling_your_own_colours_does_not_destroy_the_menu_entry(win, monkeypatch):
    """The entry rebuilt the menu from inside its own triggered signal, which deleted the entry while Qt was still
    using it. The tick still has to go back to the scheme in use."""
    from PyQt6 import sip
    monkeypatch.setattr(T.OwnColours, 'exec', lambda self: 0)        # the person presses Cancel
    menu = win.terminals.colour_menu; menu.aboutToShow.emit()
    act = next(a for a in menu.actions() if a.text().startswith(T.OWN))
    act.trigger()
    assert not sip.isdeleted(act)                                    # not deleted inside its own signal
    assert T.SCHEME == 'Phosphor'
    QtWidgets.QApplication.processEvents()
    menu.aboutToShow.emit()
    assert next(a for a in menu.actions() if a.text() == 'Phosphor').isChecked()
    assert not next(a for a in menu.actions() if a.text().startswith(T.OWN)).isChecked()
