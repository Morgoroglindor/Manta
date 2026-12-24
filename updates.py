"""
updates.py - is a newer Manta out? Asks GitHub for the latest published release, at most once a day, and sends nothing but
the request itself. Offline, a private repository or any other failure: no message (only the menu command says so).
"""
import json
import os
import re
import threading
import time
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


def parse(v):
    """'v1.10.2' -> (1, 10, 2); () when there is no version in the text."""
    m = re.search(r'\d+(?:\.\d+)*', str(v or ''))
    return tuple(int(x) for x in m.group(0).split('.')) if m else ()


def newer(a, b):
    a, b = parse(a), parse(b); n = max(len(a), len(b))
    return bool(a) and a + (0,) * (n - len(a)) > b + (0,) * (n - len(b))


def latest(timeout=6):
    """dict(version, url) of the latest release; raises when it cannot be read."""
    req = urllib.request.Request(API, headers={'User-Agent': 'Manta', 'Accept': 'application/vnd.github+json'})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        d = json.load(r)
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
    asked also 'same' and 'failed'."""
    from PyQt6 import QtCore
    box = {}

    def work():
        try:
            box['r'] = (fetch or latest)()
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
        a = menu.addAction('Check for updates automatically'); a.setCheckable(True); a.setChecked(str(settings().value('update_auto', 'true')).lower() != 'false'); a.toggled.connect(lambda on: settings().setValue('update_auto', 'true' if on else 'false'))
        win.addToolBarBreak(); self.bar = b = QtWidgets.QToolBar('Update'); b.setMovable(False); b.setObjectName('updateBar'); b.toggleViewAction().setVisible(False); self.label = QtWidgets.QLabel(); self.label.setContentsMargins(8, 0, 12, 0); b.addWidget(self.label)
        for text, fn in (('Open the download page', self.open), ('Skip this version', self.skip), ('Later', b.hide)):
            q = QtWidgets.QPushButton(text); q.clicked.connect(lambda _=False, fn=fn: fn()); b.addWidget(q)
        win.addToolBar(b); b.hide()

    def check(self, asked=False):
        if asked or due(self.settings()):
            self.timer = check(self.answer, self.settings(), asked)

    def answer(self, kind, info):
        if kind == 'new':
            self.found = info; self.label.setText(f"Manta {info['version'].lstrip('vV')} is out. You have {__version__}."); self.bar.show()
        elif kind == 'same':
            self.win.statusBar().showMessage(f'Manta {__version__} is the newest version.', 8000)
        else:
            self.win.statusBar().showMessage("The list of versions can't be read now: no connection, or nothing is published yet.", 8000)

    def open(self):
        from PyQt6 import QtCore, QtGui
        QtGui.QDesktopServices.openUrl(QtCore.QUrl(self.found['url'])); self.bar.hide()

    def skip(self):
        self.settings().setValue('update_skip', self.found['version']); self.bar.hide()
