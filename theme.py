"""theme.py - what the modules Manta shares with the other four programs ask of a program's theme: where its files
are, whether it is light or dark, its colours, its settings store.

Manta's own look is orcaapp/theme.py; this answers for it. It had only the splash's three questions, so the
project and library windows, which also ask for settings(), T and register_window(), stopped with an
AttributeError when opened from Manta.
"""
import os
import sys


def resource(name):
    p = os.path.join(getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__))), name)
    return p if os.path.exists(p) else ''


def _own():
    from orcaapp import theme as own
    return own


def load_pref():
    """'light', 'dark' or 'system', as chosen in Manta's View menu (read from its settings before the window exists)."""
    own = _own()
    if getattr(own, '_applied', False):
        return own.PREF
    try:
        from orcaapp.settings import Settings
        s = Settings.load()
        pref = getattr(s, 'theme', 'system') if s else 'system'
    except Exception:
        pref = 'system'
    return pref if pref in own.MODES else 'system'


def resolve(pref, app=None):
    if pref in ('light', 'dark'):
        return pref
    if app is None:
        from PyQt6 import QtWidgets
        app = QtWidgets.QApplication.instance()
    return _own().system_mode(app) if app is not None else 'light'


def is_dark():
    return _own().DARK


def settings():
    """Manta's per-user settings store for what the shared windows remember (the registry on Windows).
    LCV_SETTINGS_FILE=path.ini keeps them in that file instead, as for the other programs (the tests use it)."""
    from PyQt6.QtCore import QSettings
    ini = os.environ.get('LCV_SETTINGS_FILE')
    if ini:
        return QSettings(ini, QSettings.Format.IniFormat)
    return QSettings('Khemeia', 'Manta')


class _Colours:
    """theme.T of the other programs, answered from Manta's colours in use now."""

    def _now(self):
        o = _own()
        return {'err': o.RED, 'ok': o.GREEN, 'warn': o.AMBER, 'text': o.TEXT, 'muted': o.MUTED, 'border': o.LINE,
                'rule': o.LINE_SOFT, 'card': o.CARD, 'window': o.BG, 'base': o.CARD, 'link': o.NAVY_TEXT,
                'accent_fg': o.NAVY_TEXT, 'sel': o.NAVY_SOFT, 'fig_bg': o.CARD, 'fig_fg': o.TEXT,
                'fig_grid': o.LINE_SOFT, 'ink': o.TEXT, 'name': o.MODE}

    def __getitem__(self, key):
        return self._now()[key]

    def __contains__(self, key):
        return key in self._now()

    def get(self, key, default=None):
        return self._now().get(key, default)


T = _Colours()


def mpl_rc():
    """Matplotlib settings that put a plot in the theme's colours (the shared figure style lays them on top)."""
    o = _own()
    return {'figure.facecolor': o.CARD, 'axes.facecolor': o.CARD, 'text.color': o.TEXT, 'axes.edgecolor': o.LINE,
            'axes.labelcolor': o.MUTED, 'xtick.color': o.MUTED, 'ytick.color': o.MUTED, 'grid.color': o.LINE_SOFT,
            'legend.labelcolor': o.TEXT}


def register_window(window, colors=None):
    """The other programs style each window here; Manta styles the whole application at once, so nothing to do."""
    return window
