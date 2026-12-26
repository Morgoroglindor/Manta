"""
updates.py - is a newer Manta out? Asks GitHub for the latest published release, at most once a day, and sends nothing but
the request itself. Offline or any other failure: no message (only the menu command says so).

The repositories are private, so GitHub answers "not found" to anyone without a token, and for a long while this
check was asking every day for something it could never be told. Now a token the user puts in (Help menu) is sent
with the request, and without one the first "not found" turns the daily check off instead of repeating it forever.
"""
import json
import os
import re
import threading
import time
import urllib.error
import urllib.request

from version import __version__


def settings():
    """Where Manta remembers when it last looked and which version was skipped. Manta's theme module is only the
    shim the splash screen asks for, so this is Manta's own store, not the one shared with the other programs.
    MANTA_SETTINGS_FILE=path.ini keeps them in that file instead (the tests use it to stay off the real settings)."""
    from PyQt6.QtCore import QSettings
    ini = os.environ.get('MANTA_SETTINGS_FILE')
    if ini:
        return QSettings(ini, QSettings.Format.IniFormat)
    return QSettings('Manta', 'Manta')

REPO = 'Morgoroglindor/Manta'
API = f'https://api.github.com/repos/{REPO}/releases/latest'
DAY = 24 * 3600


class NoAccess(Exception):
    """GitHub will not say what the latest release is: the repository is private and no token was given, or nothing
    has been published yet. Asking again tomorrow cannot help, so the daily check turns itself off."""


def token(settings=None):
    """The GitHub token the user put in, or ''. Releases of a private repository cannot be read without one."""
    try:
        return str((settings.value('update_token', '') if settings is not None else '') or '').strip()
    except Exception:
        return ''


def parse(v):
    """'v1.10.2' -> (1, 10, 2); () when there is no version in the text."""
    m = re.search(r'\d+(?:\.\d+)*', str(v or ''))
    return tuple(int(x) for x in m.group(0).split('.')) if m else ()


def newer(a, b):
    a, b = parse(a), parse(b); n = max(len(a), len(b))
    return bool(a) and a + (0,) * (n - len(a)) > b + (0,) * (n - len(b))


def latest(timeout=6, key=''):
    """dict(version, url) of the latest release; raises when it cannot be read, NoAccess when there is nothing to read."""
    headers = {'User-Agent': 'Manta', 'Accept': 'application/vnd.github+json'}
    if key:
        headers['Authorization'] = 'Bearer ' + key               # a private repository answers only with one
    req = urllib.request.Request(API, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            d = json.load(r)
    except urllib.error.HTTPError as e:
        raise (NoAccess(str(e)) if e.code in (403, 404) else e) from e
    url = str(d.get('html_url') or '')
    if not url.startswith(f'https://github.com/{REPO}/'):    # only ever our own page is opened
        url = f'https://github.com/{REPO}/releases'
    return dict(version=str(d.get('tag_name') or ''), url=url)


def due(settings, now=None):
    if str(settings.value('update_auto', 'true')).lower() == 'false':
        return False
    try:
        last = float(settings.value('update_checked', 0) or 0)
    except (TypeError, ValueError):
        last = 0.0
    return not 0 <= (now or time.time()) - last < DAY


def check(callback, settings, asked=False, fetch=None):
    """Ask in the background; callback(kind, info) runs on the GUI thread: 'new' (info: version, url), and when the user
    asked also 'same', 'failed' and 'noaccess' (nothing published, or private and no token)."""
    from PyQt6 import QtCore
    box = {}

    key = token(settings)

    def work():
        try:
            box['r'] = fetch() if fetch else latest(key=key)
        except NoAccess as ex:
            box['noaccess'] = str(ex)
        except Exception as ex:
            box['err'] = str(ex)
    th = threading.Thread(target=work, daemon=True); th.start()
    tm = QtCore.QTimer(); tm.setInterval(100)

    def poll():
        if th.is_alive():
            return
        tm.stop(); r = box.get('r')
        if r:
            settings.setValue('update_checked', time.time())
        if 'noaccess' in box and not key:
            settings.setValue('update_auto', 'false')             # nothing to find: stop asking every day for nothing
            if asked:
                callback('noaccess', box)
            return
        if r and newer(r['version'], __version__):
            if asked or str(settings.value('update_skip', '')) != r['version']:
                callback('new', r)
        elif asked:
            callback('same' if r and parse(r['version']) else 'failed', box)
    tm.timeout.connect(poll); tm.start()
    return tm                                                # the caller keeps it alive


class Notice:
    """The Help menu entries and the line under the tool bar that says a newer version is out (hidden until then)."""
    def __init__(self, win, menu):
        from PyQt6 import QtWidgets
        self.win, self.found, self.timer, self.settings = win, None, None, settings; menu.addSeparator(); a = menu.addAction('Check for &updates now'); a.triggered.connect(lambda: self.check(True))
        self.auto = a = menu.addAction('Check for updates automatically'); a.setCheckable(True); a.setChecked(str(settings().value('update_auto', 'true')).lower() != 'false'); a.toggled.connect(lambda on: settings().setValue('update_auto', 'true' if on else 'false'))
        menu.addAction('Where updates come from…', self.ask_token)
        win.addToolBarBreak(); self.bar = b = QtWidgets.QToolBar('Update'); b.setMovable(False); b.setObjectName('updateBar'); b.toggleViewAction().setVisible(False); self.label = QtWidgets.QLabel(); self.label.setContentsMargins(8, 0, 12, 0); b.addWidget(self.label)
        for text, fn in (('Open the download page', self.open), ('Skip this version', self.skip), ('Later', b.hide)):
            q = QtWidgets.QPushButton(text); q.clicked.connect(lambda _=False, fn=fn: fn()); b.addWidget(q)
        win.addToolBar(b); b.hide()

    def ask_token(self):
        """Takes the GitHub token that lets the check read a private repository's releases, or clears it.

        Manta is in a private repository, so GitHub tells anyone without a token that there is nothing there at all,
        and for a long time the daily check was asking for something it could never be told.
        """
        from PyQt6 import QtWidgets
        s = self.settings()
        have = bool(token(s))
        key, ok = QtWidgets.QInputDialog.getText(
            self.win, 'Where updates come from',
            'Manta looks for its releases on GitHub, in a repository that is private, so the check needs a token\n'
            'to be told anything. Paste one here (it is kept with your other settings on this computer), or leave\n'
            'the box empty to stop checking.\n\n' + ('A token is set.' if have else 'No token is set.'),
            QtWidgets.QLineEdit.EchoMode.Password)
        if not ok:
            return
        key = key.strip()
        s.setValue('update_token', key)
        if key:
            s.setValue('update_auto', 'true'); self.auto.setChecked(True); self.check(True)
        else:
            self.win.statusBar().showMessage('No token: Manta will not look for newer versions.', 8000)

    def check(self, asked=False):
        if asked or due(self.settings()):
            self.timer = check(self.answer, self.settings(), asked)

    def answer(self, kind, info):
        if kind == 'new':
            self.found = info; self.label.setText(f"Manta {info['version'].lstrip('vV')} is out. You have {__version__}."); self.bar.show()
        elif kind == 'same':
            self.win.statusBar().showMessage(f'Manta {__version__} is the newest version.', 8000)
        elif kind == 'noaccess':
            self.win.statusBar().showMessage('Nothing is published to look at, or the repository is private and needs '
                                             'a token: Help > Where updates come from.', 12000)
        else:
            self.win.statusBar().showMessage("The list of versions can't be read now: no connection, or nothing is published yet.", 8000)

    def open(self):
        from PyQt6 import QtCore, QtGui
        QtGui.QDesktopServices.openUrl(QtCore.QUrl(self.found['url'])); self.bar.hide()

    def skip(self):
        self.settings().setValue('update_skip', self.found['version']); self.bar.hide()
