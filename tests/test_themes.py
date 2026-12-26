"""Light, dark and as the system is, in six colours: readable in each, switched while the window is open, remembered."""
import json
import os

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
import pytest
from PyQt6 import QtGui, QtWidgets

from orcaapp import editor, machines, theme
from orcaapp.settings import Settings


def _lum(h):
    c = [int(h.lstrip('#')[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    a, b = _lum(a), _lum(b)
    return (max(a, b) + .05) / (min(a, b) + .05)


PAIRS = [('TEXT', 'CARD', 4.5), ('TEXT', 'BG', 4.5), ('MUTED', 'CARD', 4.5), ('MUTED', 'BG', 4.5), ('FAINT', 'CARD', 3),
         ('ON_NAVY', 'NAVY', 4.5), ('ON_NAVY', 'NAVY_HOVER', 4.5), ('NAVY_TEXT', 'CARD', 4.5), ('NAVY_TEXT', 'CODE_BG', 4.5),
         ('TEXT', 'NAVY_SOFT', 4.5), ('RED', 'CARD', 4.5), ('RED', 'RED_BG', 4.5), ('GREEN', 'CARD', 4.5),
         ('TIP_FG', 'TIP_BG', 4.5), ('TEXT', 'FOUND', 4.5)]


@pytest.fixture(autouse=True)
def back_to_light():
    yield
    app = QtWidgets.QApplication.instance()
    if app is not None:
        theme.set_theme(app, 'light', 'Navy')                # the other tests expect the light look


@pytest.mark.parametrize('mode', ['light', 'dark'])
@pytest.mark.parametrize('accent', list(theme.ACCENTS))
def test_every_colour_is_readable_in_both_modes(mode, accent):
    theme.use(mode, accent)
    for a, b, least in PAIRS:
        got = contrast(getattr(theme, a), getattr(theme, b))
        assert got >= least, f'{mode} {accent}: {a} on {b} is {got:.2f}:1, needs {least}'
    for name, (light, dark) in editor.INPUT_COLOURS.items():
        assert contrast(dark if mode == 'dark' else light, theme.CARD) >= 4.5, (mode, name)


@pytest.fixture
def win(tmp_path, monkeypatch):
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication(['t']); theme.apply(app, None, 'light')
    monkeypatch.setattr(machines, 'load', lambda *a: []); monkeypatch.setattr(machines, 'save', lambda *a: None)
    from orcaapp import gui
    s = Settings(); s.jobs_dir = str(tmp_path / 'jobs'); os.makedirs(s.jobs_dir); s.system = 'Windows'
    saved = []
    monkeypatch.setattr(Settings, 'save', lambda self, *a: saved.append((self.theme, self.accent)))
    w = gui.MainWindow(s); w.timer.stop(); w.show(); w.saved = saved
    yield w
    w.timer.stop(); w.close(); w.deleteLater()


def test_dark_reaches_the_whole_window_while_it_is_open(win):
    app = QtWidgets.QApplication.instance()
    win.steps_box['tddft'].setChecked(True); QtWidgets.QApplication.processEvents()
    win.change_theme(pref='dark')
    assert theme.MODE == 'dark' and win.saved[-1] == ('dark', 'Navy') and win.theme_actions['dark'].isChecked()
    assert app.palette().color(QtGui.QPalette.ColorRole.Window).name().upper() == theme.BG.upper()
    assert 'down-dark.svg' in app.styleSheet()                  # the arrows are light on dark
    bang = win.editors[0].document().firstBlock().layout().formats()[0].format
    assert bang.foreground().color().name().upper() == theme.NAVY_TEXT.upper()   # the inputs' colours, redone
    assert theme.CODE_BG in win.man_view.document().defaultStyleSheet()
    fig = win.plot.fig
    assert fig.get_facecolor()[:3] == pytest.approx(QtGui.QColor(theme.CARD).getRgbF()[:3], abs=0.01)
    win.change_theme(accent='Plum')
    assert theme.ACCENT == 'Plum' and win.accent_actions['Plum'].isChecked() and win.saved[-1] == ('dark', 'Plum')
    win.change_theme(pref='light', accent='Navy')
    assert 'down-dark.svg' not in app.styleSheet() and theme.BG == '#F5F5F3'


def test_a_plot_drawn_in_light_takes_the_dark_colours(win):
    import matplotlib.colors as mc
    ax = win.plot.ax
    win.plot.show([('a', [(300, 0.1), (400, 1.0), (500, 0.2)])])
    win.change_theme(pref='dark')
    tick = ax.get_xticklabels()[0].get_color()
    assert mc.to_hex(tick).upper() == theme.MUTED.upper()
    assert mc.to_hex(ax.get_facecolor()).upper() == theme.CARD.upper()


def test_follow_system_takes_the_systems_mode(win, monkeypatch):
    app = QtWidgets.QApplication.instance()
    monkeypatch.setattr(theme, 'system_mode', lambda app: 'dark')
    win.change_theme(pref='system')
    assert theme.PREF == 'system' and theme.MODE == 'dark'
    monkeypatch.setattr(theme, 'system_mode', lambda app: 'light')
    theme.follow_system(app, win.retheme)
    theme._following()                                        # Windows switched back to light
    assert theme.MODE == 'light'


def test_the_choice_is_kept_and_an_old_or_odd_settings_file_still_loads(tmp_path):
    p = tmp_path / 'settings.json'
    p.write_text(json.dumps({'nprocs': 4}))                    # written before there were themes
    s = Settings.load(str(p))
    assert s.theme == 'system' and s.accent == 'Navy'
    p.write_text(json.dumps({'theme': 'purple', 'accent': 'Neon'}))
    s = Settings.load(str(p))
    theme.use(s.theme, s.accent)                               # unknown values fall back, they do not stop Manta
    assert theme.MODE == 'light' and theme.ACCENT == 'Navy'


def test_the_shared_windows_have_what_they_ask_of_mantas_theme(win, tmp_path, monkeypatch):
    """The project and library windows stopped with AttributeError: Manta's theme had no settings(), T or register_window()."""
    monkeypatch.setenv('LCV_SETTINGS_FILE', str(tmp_path / 's.ini'))
    import sys
    sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
    import theme as shared
    assert shared.settings().value('language', 'en') == 'en'
    assert 'err' in shared.T and shared.T['err'] == theme.RED
    assert shared.register_window(win) is win
    win.change_theme(pref='dark')
    assert shared.resolve(shared.load_pref()) == 'dark' and shared.T['err'] == theme.RED and shared.mpl_rc()['text.color'] == theme.TEXT
    from PyQt6 import QtCore
    for opener in (lambda: win.open_project(str(tmp_path / 'x.khm')), win.open_library):
        QtCore.QTimer.singleShot(200, lambda: [d.close() for d in QtWidgets.QApplication.topLevelWidgets()
                                               if isinstance(d, QtWidgets.QDialog) and d.isVisible()])
        opener()
