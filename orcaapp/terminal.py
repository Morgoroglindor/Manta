"""terminal.py - a terminal in a tab: PowerShell, WSL or an SSH machine. pyte keeps the screen; Windows' own console (ConPTY), a Linux pty or
the SSH connection is behind it."""
import os
import re
import shlex
import shutil
import sys
import threading

import pyte
from PyQt6 import QtCore, QtGui, QtWidgets

from . import machines, theme
from .background import background

# The 16 colours programs ask for (pyte's names: brown is yellow), for a dark and for a light background.
ON_DARK = dict(black='#33475E', red='#FF8A80', green='#7BD88F', brown='#FFD166', blue='#82B1FF', magenta='#E0A6FF', cyan='#7FE0E6', white='#E6EDF5',
               brightblack='#8FA3B8', brightred='#FFB0A8', brightgreen='#A8EDB5', brightbrown='#FFE49A', brightblue='#ADCBFF', brightmagenta='#EFC9FF',
               brightcyan='#B0F0F4', brightwhite='#FFFFFF')
ON_LIGHT = dict(black='#1A1A1A', red='#B42318', green='#1E7B3A', brown='#8A5A00', blue='#1F4FB8', magenta='#8A2E9E', cyan='#0E6872', white='#5F5E5A',
                brightblack='#6B6B66', brightred='#C8302A', brightgreen='#2A8545', brightbrown='#946200', brightblue='#2D5CC8', brightmagenta='#9C3AB2',
                brightcyan='#11727D', brightwhite='#3A3A36')
#: name: (background, text, cursor, selection, text on the selection); the 16 colours follow from the background
SCHEMES = {
    'Navy': ('#0B2540', '#E6EDF5', '#F2A600', '#9CC3F0', '#0B2540'),
    'Black': ('#0C0C0C', '#D6D6D6', '#F2F2F2', '#9CC3F0', '#0C0C0C'),
    'Paper': ('#FBFBF8', '#1A1A1A', '#1F4FB8', '#B9D4F5', '#1A1A1A'),
    'Phosphor': ('#0B1408', '#9CE89A', '#CFFFC8', '#2F5A2A', '#E8FFE4'),
}
MATCH, OWN = 'Match the window', 'Your own colours'
SCHEME = 'Navy'
BACK = FORE = CURSOR = SELECT = ON_SELECT = CURSOR_IDLE = ''
NAMED = {}


def is_dark(colour):
    c = QtGui.QColor(colour)
    return 0.2126 * c.redF() + 0.7152 * c.greenF() + 0.0722 * c.blueF() < 0.5


def use_scheme(name='Navy', own=None):
    """The terminals' colours: one of SCHEMES, MATCH (the window's own theme, light or dark) or OWN, with own a
    dict of back, fore and cursor. Nothing is repainted here: TerminalPage.recolour() does that."""
    global SCHEME, BACK, FORE, CURSOR, SELECT, ON_SELECT, CURSOR_IDLE, NAMED
    own = own or {}
    if name == MATCH:
        back, fore, cursor = theme.CARD, theme.TEXT, theme.NAVY_TEXT
        select, on_select = theme.NAVY_SOFT, theme.TEXT
    elif name == OWN and own.get('back') and own.get('fore'):
        back, fore = own['back'], own['fore']
        cursor = own.get('cursor') or fore
        select, on_select = ('#9CC3F0', back) if is_dark(back) else ('#B9D4F5', '#1A1A1A')
    else:
        name = name if name in SCHEMES else 'Navy'
        back, fore, cursor, select, on_select = SCHEMES[name]
    SCHEME = name
    BACK, FORE, CURSOR, SELECT, ON_SELECT = back, fore, cursor, select, on_select
    NAMED = dict(ON_DARK if is_dark(back) else ON_LIGHT)
    NAMED['bfightmagenta'] = NAMED['brightmagenta']           # pyte's own spelling of it
    if name == 'Phosphor':                                    # a green screen: what is white is its own green
        NAMED.update(white=fore, brightwhite='#E8FFE4')
    mix = QtGui.QColor(back)                                  # the cursor when the terminal is not in use
    mix = QtGui.QColor.fromRgbF(*(0.75 * a + 0.25 * b for a, b in zip(mix.getRgbF()[:3], QtGui.QColor(fore).getRgbF()[:3])))
    CURSOR_IDLE = mix.name()


use_scheme()
K = QtCore.Qt.Key
KEYS = {K.Key_Up: 'A', K.Key_Down: 'B', K.Key_Right: 'C', K.Key_Left: 'D', K.Key_Home: 'H', K.Key_End: 'F'}
TILDE = {K.Key_Insert: 2, K.Key_Delete: 3, K.Key_PageUp: 5, K.Key_PageDown: 6, K.Key_F5: 15, K.Key_F6: 17, K.Key_F7: 18, K.Key_F8: 19, K.Key_F9: 20,
         K.Key_F10: 21, K.Key_F11: 23, K.Key_F12: 24}
PLAIN = {K.Key_Return: '\r', K.Key_Enter: '\r', K.Key_Backspace: '\x7f', K.Key_Tab: '\t', K.Key_Backtab: '\x1b[Z', K.Key_Escape: '\x1b',
         K.Key_F1: '\x1bOP', K.Key_F2: '\x1bOQ', K.Key_F3: '\x1bOR', K.Key_F4: '\x1bOS'}
APP_CURSOR, PASTE = 1 << 5, 2004 << 5                       # pyte keeps private modes shifted


class Local:
    """A program of this computer in a console of its own."""

    def __init__(self, argv, cols, rows, cwd=None):
        cwd = cwd or os.path.expanduser('~')
        if sys.platform == 'win32':
            import winpty
            self.p = winpty.PtyProcess.spawn(argv, cwd=cwd, dimensions=(rows, cols))
        else:
            import fcntl
            import pty
            import subprocess
            import termios
            m, s = pty.openpty(); self.fd = m; self.p = None; self.size(cols, rows)
            self.q = subprocess.Popen(argv, cwd=cwd, stdin=s, stdout=s, stderr=s, env={**os.environ, 'TERM': 'xterm-256color'},
                                      preexec_fn=lambda: (os.setsid(), fcntl.ioctl(0, termios.TIOCSCTTY, 0))); os.close(s)

    def read(self):
        if self.p:
            return self.p.read(65536)
        b = os.read(self.fd, 65536)
        if not b:
            raise EOFError
        return b

    def write(self, text):
        self.p.write(text) if self.p else os.write(self.fd, text.encode())

    def size(self, cols, rows):
        if self.p:
            self.p.setwinsize(rows, cols)
        else:
            import fcntl
            import struct
            import termios
            fcntl.ioctl(self.fd, termios.TIOCSWINSZ, struct.pack('HHHH', rows, cols, 0, 0))

    def close(self):
        if self.p:
            self.p.terminate(force=True)
        else:
            self.q.terminate(); os.close(self.fd)


class Remote:
    def __init__(self, channel):
        self.ch = channel

    def read(self):
        b = self.ch.recv(65536)
        if not b:
            raise EOFError
        return b

    def write(self, text):
        self.ch.sendall(text.encode())

    def size(self, cols, rows):
        self.ch.resize_pty(cols, rows)

    def close(self):
        self.ch.close()


class Screen(pyte.HistoryScreen):
    answer = None

    def write_process_input(self, data):                    # what programs ask the terminal (cursor position, its kind)
        if self.answer:
            self.answer(data)

    def select_graphic_rendition(self, *attrs, private=False, **k):
        if not private:
            super().select_graphic_rendition(*attrs)


class Terminal(QtWidgets.QWidget):
    got = QtCore.pyqtSignal(object)
    ended = QtCore.pyqtSignal(str)

    def __init__(self, opener, first=''):
        """opener(cols, rows) gives the Local or Remote behind it (called in the background); first: typed once it is there."""
        super().__init__()
        self.setFocusPolicy(QtCore.Qt.FocusPolicy.StrongFocus); self.setAttribute(QtCore.Qt.WidgetAttribute.WA_OpaquePaintEvent); self.setAttribute(QtCore.Qt.WidgetAttribute.WA_InputMethodEnabled)
        self.setCursor(QtCore.Qt.CursorShape.IBeamCursor); self.opener, self.first, self.link, self.dead = opener, first, None, ''
        self.screen = Screen(100, 30, history=5000, ratio=0.15); self.screen.set_mode(pyte.modes.LNM); self.screen.reset_mode(pyte.modes.LNM); self.screen.answer = self.send
        self.stream, self.decode = pyte.Stream(self.screen), __import__('codecs').getincrementaldecoder('utf-8')('replace').decode
        self.a = self.b = None; self.set_font(); self.got.connect(self.feed); self.ended.connect(self.over); self.started = False
        self.wait = QtCore.QTimer(self, singleShot=True, interval=80, timeout=self.resized)

    # ---- the program behind
    def start(self, conn=None):
        self.started = True; cols, rows = self.grid(); self.screen.resize(rows, cols); self.feed('Connecting…\r\n' if conn else '')

        def opened(link):
            self.link = link; self.screen.reset()
            try:
                link.size(*self.grid())
                if self.first:
                    link.write(self.first)
            except Exception:                               # a program that ended the moment it started
                pass

            def read():
                try:
                    while True:
                        self.got.emit(link.read())
                except Exception:                           # whatever the console, the pty or the connection raises
                    try:
                        self.ended.emit('')
                    except RuntimeError:
                        pass
            threading.Thread(target=read, daemon=True).start()
        background(self, lambda: self.opener(cols, rows), opened, lambda t: self.over(t or 'Not connected.'), conn=conn)

    def feed(self, data):
        try:
            self.stream.feed(data if isinstance(data, str) else self.decode(data))
        except Exception:                                   # a sequence pyte does not know must not end the terminal
            self.stream = pyte.Stream(self.screen)
        self.update()

    def over(self, text):
        self.dead = text or 'The terminal has ended.'; self.link = None; self.feed(f'\r\n{self.dead} Press Enter to open it again.\r\n')

    def send(self, text):
        if self.link:
            try:
                self.link.write(text)
            except Exception:                               # the program behind may have ended a moment ago
                pass

    def close_link(self):
        link, self.link = self.link, None
        if link:
            try:
                link.close()
            except Exception:
                pass

    # ---- looks
    def set_font(self):
        self.font_ = theme.mono_font(); fm = QtGui.QFontMetricsF(self.font_); self.cw, self.lh, self.up = fm.horizontalAdvance('M'), round(fm.height() + 1), fm.ascent()
        if hasattr(self, 'wait'):
            self.wait.start()
        self.update()

    def grid(self):
        return max(20, int((self.width() - 16) / self.cw)), max(5, int((self.height() - 12) / self.lh))

    def resizeEvent(self, e):
        self.wait.start()

    def resized(self):
        cols, rows = self.grid()
        if (cols, rows) != (self.screen.columns, self.screen.lines):
            self.bottom(); self.screen.resize(rows, cols); self.a = self.b = None
            if self.link:
                try:
                    self.link.size(cols, rows)
                except Exception:
                    # Telling a console that has just closed about its new size raises, and each kind of console
                    # raises its own sort of error: Windows' own gives WinptyError, an SSH channel a paramiko one,
                    # and neither is an OSError. This runs from a timer, so anything let through here leaves a Qt
                    # slot: Manta's crash handler then put an error on the screen for something the person could do
                    # nothing about, and where no handler is installed, as in the tests, Qt ends the program.
                    pass
        self.update()

    def colour(self, c, default, bold=False):
        if c == 'default':
            return default
        if bold and c in NAMED and 'bright' + c in NAMED:
            c = 'bright' + c
        return NAMED.get(c) or ('#' + c if re.fullmatch('[0-9a-fA-F]{6}', c) else default)

    def paintEvent(self, e):
        p = QtGui.QPainter(self); p.fillRect(self.rect(), QtGui.QColor(BACK)); s, sel = self.screen, self.selection(); cursor = None
        if self.link and not s.cursor.hidden and s.history.position == s.history.size:
            cursor = (s.cursor.y, min(s.cursor.x, s.columns - 1))
        for y in range(s.lines):
            line, x = s.buffer[y], 0
            while x < s.columns:
                c = line[x]; on = sel and sel[0] <= (y, x) < sel[1]; key = (c.fg, c.bg, c.bold, c.reverse, c.underscore, c.italics, on, (y, x) == cursor); x0, text = x, ''
                while x < s.columns:
                    c = line[x]; on = sel and sel[0] <= (y, x) < sel[1]
                    if (c.fg, c.bg, c.bold, c.reverse, c.underscore, c.italics, on, (y, x) == cursor) != key:
                        break
                    text += c.data; x += 1
                fg, bg = self.colour(key[0], FORE, key[2]), self.colour(key[1], BACK)
                if key[3]:
                    fg, bg = bg, fg
                if key[6]:
                    fg, bg = ON_SELECT, SELECT
                if key[7]:
                    fg, bg = (BACK, CURSOR) if self.hasFocus() else (CURSOR, CURSOR_IDLE)
                r = QtCore.QRectF(8 + x0 * self.cw, 6 + y * self.lh, (x - x0) * self.cw, self.lh)
                if bg != BACK:
                    p.fillRect(r, QtGui.QColor(bg))
                if text.strip():
                    f = QtGui.QFont(self.font_); f.setBold(key[2]); f.setItalic(key[5]); f.setUnderline(key[4]); p.setFont(f); p.setPen(QtGui.QColor(fg)); py = 6 + y * self.lh + self.up
                    if text.isascii():
                        p.drawText(QtCore.QPointF(r.x(), py), text)
                    else:                                   # letter by letter: another font may be wider
                        for k in range(x0, x):
                            if line[k].data.strip():
                                p.drawText(QtCore.QPointF(8 + k * self.cw, py), line[k].data)

    # ---- keys
    def event(self, e):
        if e.type() == QtCore.QEvent.Type.ShortcutOverride and self.link:      # Ctrl+O, Ctrl+Q ... belong to the program in the terminal
            m = e.modifiers() & ~QtCore.Qt.KeyboardModifier.KeypadModifier
            if m == QtCore.Qt.KeyboardModifier.ControlModifier and K.Key_A <= e.key() <= K.Key_Z:
                e.accept(); return True
        if e.type() == QtCore.QEvent.Type.KeyPress and e.key() in (K.Key_Tab, K.Key_Backtab):
            self.keyPressEvent(e); return True
        return super().event(e)

    def keyPressEvent(self, e):
        M = QtCore.Qt.KeyboardModifier; key, m = e.key(), e.modifiers() & ~M.KeypadModifier
        if self.dead:
            if key in (K.Key_Return, K.Key_Enter):
                self.dead = ''; self.restart()
            return
        if m == M.ControlModifier | M.ShiftModifier and key == K.Key_C or m == M.ControlModifier and key == K.Key_C and self.selection():
            self.copy(); return
        if m == M.ControlModifier | M.ShiftModifier and key == K.Key_V or m == M.ShiftModifier and key == K.Key_Insert or m == M.ControlModifier and key == K.Key_V:
            self.paste(); return
        if m == M.ShiftModifier and key in (K.Key_PageUp, K.Key_PageDown):
            self.scroll(1 if key == K.Key_PageUp else -1, 5); return
        code = 1 + (1 if m & M.ShiftModifier else 0) + (2 if m & M.AltModifier else 0) + (4 if m & M.ControlModifier else 0)
        if key in KEYS:
            t = f'\x1b[1;{code}{KEYS[key]}' if code > 1 else ('\x1bO' if APP_CURSOR in self.screen.mode else '\x1b[') + KEYS[key]
        elif key in TILDE:
            t = f'\x1b[{TILDE[key]};{code}~' if code > 1 else f'\x1b[{TILDE[key]}~'
        elif key == K.Key_Backspace and m == M.ControlModifier:
            t = '\x17'
        elif key in PLAIN:
            t = PLAIN[key]
        elif m == M.ControlModifier and K.Key_A <= key <= K.Key_Z:
            t = chr(key - K.Key_A + 1)
        elif m == M.ControlModifier and key == K.Key_Space:
            t = '\0'
        else:
            t = e.text()
            if t and m == M.AltModifier:
                t = '\x1b' + t
        if t:
            self.bottom(); self.a = self.b = None; self.send(t); self.update()

    def inputMethodEvent(self, e):                          # accents typed with a dead key
        if e.commitString():
            self.bottom(); self.send(e.commitString())
        e.accept()

    def restart(self):
        self.screen.reset(); self.start(self.conn if hasattr(self, 'conn') else None)

    def focusNextPrevChild(self, _):
        return False

    # ---- scrolling, selecting
    def scroll(self, way, n=1):
        for _ in range(n):
            self.screen.prev_page() if way > 0 else self.screen.next_page()
        self.a = self.b = None; self.update()

    def bottom(self):
        while self.screen.history.position < self.screen.history.size:
            self.screen.next_page()

    def wheelEvent(self, e):
        if e.angleDelta().y():
            self.scroll(e.angleDelta().y())

    def cell(self, pos):
        return min(max(0, int((pos.y() - 6) / self.lh)), self.screen.lines - 1), min(max(0, round((pos.x() - 8) / self.cw)), self.screen.columns)

    def mousePressEvent(self, e):
        self.setFocus()
        if e.button() == QtCore.Qt.MouseButton.LeftButton:
            self.a = self.b = self.cell(e.position()); self.update()

    def mouseMoveEvent(self, e):
        if e.buttons() & QtCore.Qt.MouseButton.LeftButton and self.a:
            self.b = self.cell(e.position()); self.update()

    def mouseDoubleClickEvent(self, e):
        y, x = self.cell(e.position()); t = ''.join(self.screen.buffer[y][k].data or ' ' for k in range(self.screen.columns))
        for w in re.finditer(r'[^\s"\'()<>|]+', t):
            if w.start() <= x <= w.end():
                self.a, self.b = (y, w.start()), (y, w.end())
        self.update()

    def selection(self):
        return tuple(sorted((self.a, self.b))) if self.a and self.b and self.a != self.b else None

    def selected(self):
        sel = self.selection()
        if not sel:
            return ''
        (y0, x0), (y1, x1) = sel; out = []
        for y in range(y0, y1 + 1):
            out.append(''.join(self.screen.buffer[y][x].data for x in range(x0 if y == y0 else 0, x1 if y == y1 else self.screen.columns)).rstrip())
        return '\n'.join(out)

    def copy(self):
        if self.selected():
            QtWidgets.QApplication.clipboard().setText(self.selected()); self.a = self.b = None; self.update()

    def paste(self):
        t = QtWidgets.QApplication.clipboard().text().replace('\r\n', '\n').replace('\x1b', '')
        if not t:
            return
        if PASTE in self.screen.mode:
            t = '\x1b[200~' + t.replace('\n', '\r') + '\x1b[201~'
        else:                                               # each line would run as it arrives
            B = QtWidgets.QMessageBox.StandardButton
            if '\n' in t.strip('\n') and QtWidgets.QMessageBox.question(self, 'Paste', f'Paste {t.strip().count(chr(10)) + 1} lines? The terminal runs each one as it arrives.') != B.Yes:
                return
            t = t.replace('\n', '\r')
        self.bottom(); self.send(t)

    def contextMenuEvent(self, e):
        m = QtWidgets.QMenu(self); a = m.addAction('Copy', self.copy); a.setEnabled(bool(self.selection())); m.addAction('Paste', self.paste); m.exec(e.globalPos())

    def text(self):
        return '\n'.join(l.rstrip() for l in self.screen.display)


def _swatch(back, fore):
    """A small picture of a scheme for its menu entry: its background with a line of its text colour."""
    pix = QtGui.QPixmap(18, 14); pix.fill(QtGui.QColor(back))
    p = QtGui.QPainter(pix); p.fillRect(3, 6, 12, 2, QtGui.QColor(fore)); p.end()
    return QtGui.QIcon(pix)


def contrast(a, b):
    """WCAG contrast of two colours (1 to 21)."""
    def lum(c):
        c = QtGui.QColor(c)
        v = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in (c.redF(), c.greenF(), c.blueF())]
        return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]
    x, y = lum(a), lum(b)
    return (max(x, y) + 0.05) / (min(x, y) + 0.05)


class OwnColours(QtWidgets.QDialog):
    """Background, text and cursor of the terminals, each from the colour picker, with a sample to judge them by."""

    def __init__(self, own, parent=None):
        super().__init__(parent); self.setWindowTitle('Your own terminal colours')
        self.chosen = {'back': own.get('back') or BACK, 'fore': own.get('fore') or FORE, 'cursor': own.get('cursor') or CURSOR}
        form = QtWidgets.QFormLayout(); self.buttons = {}
        for key, label in (('back', 'Background'), ('fore', 'Text'), ('cursor', 'Cursor')):
            b = QtWidgets.QPushButton(); b.clicked.connect(lambda _=False, k=key: self.pick(k)); self.buttons[key] = b; form.addRow(label, b)
        self.sample = QtWidgets.QLabel(); self.sample.setFont(theme.mono_font()); self.sample.setMinimumHeight(64)
        self.warn = QtWidgets.QLabel(); self.warn.setObjectName('muted'); self.warn.setWordWrap(True)
        ok = QtWidgets.QDialogButtonBox(QtWidgets.QDialogButtonBox.StandardButton.Ok | QtWidgets.QDialogButtonBox.StandardButton.Cancel)
        ok.accepted.connect(self.accept); ok.rejected.connect(self.reject)
        lay = QtWidgets.QVBoxLayout(self); lay.addLayout(form); lay.addWidget(self.sample); lay.addWidget(self.warn); lay.addWidget(ok)
        self.show_them()

    def pick(self, key):
        c = QtWidgets.QColorDialog.getColor(QtGui.QColor(self.chosen[key]), self, 'Terminal colour')
        if c.isValid():
            self.chosen[key] = c.name(); self.show_them()

    def show_them(self):
        for key, b in self.buttons.items():
            b.setText(self.chosen[key].upper()); b.setIcon(_swatch(self.chosen[key], self.chosen[key]))
        back, fore, cur = self.chosen['back'], self.chosen['fore'], self.chosen['cursor']
        self.sample.setText(f'<div style="background:{back}; color:{fore}; padding:8px;">PS C:\\orca-jobs&gt; orca water.inp'
                            f'<span style="background:{cur}; color:{back};">&nbsp;</span></div>')
        r = contrast(back, fore)
        self.warn.setText('' if r >= 4.5 else f'The text stands out {r:.1f} times from the background: '
                          'hard to read. 4.5 or more reads well.')


class TerminalPage(QtWidgets.QWidget):
    def __init__(self, get_machines):
        super().__init__(); self.get_machines = get_machines
        self.tabs = QtWidgets.QTabWidget(); self.tabs.setObjectName('inputs'); self.tabs.setTabsClosable(True); self.tabs.setMovable(True); self.tabs.tabCloseRequested.connect(self.close_tab)
        self.empty = QtWidgets.QLabel('Open a terminal on this computer or on one of your machines.'); self.empty.setObjectName('muted'); self.empty.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        self.new = QtWidgets.QPushButton('New terminal'); self.menu = QtWidgets.QMenu(self.new); self.menu.aboutToShow.connect(self.fill); self.new.setMenu(self.menu)
        self.own = {}                                       # back, fore, cursor of Your own colours
        self.changed = None                                 # told (scheme, own) when the colours change: the window saves them
        self.colour_menu = QtWidgets.QMenu('Terminal colours', self); self.colour_menu.aboutToShow.connect(self.fill_colours)
        # filling the menu again from inside an entry's own triggered signal deletes that entry while Qt is still
        # using it, so Cancel in Your own colours asks for it through this timer, which dies with the page
        self.refill = QtCore.QTimer(self, singleShot=True, interval=0, timeout=self.fill_colours)
        self.colours = QtWidgets.QPushButton('Colours'); self.colours.setToolTip('The colours of the terminals'); self.colours.setMenu(self.colour_menu)
        row = QtWidgets.QHBoxLayout(); row.addWidget(self.new); row.addStretch(1); row.addWidget(self.colours); lay = QtWidgets.QVBoxLayout(self); lay.setContentsMargins(0, 8, 0, 0); lay.addLayout(row)
        lay.addWidget(self.tabs, 1); lay.addWidget(self.empty, 1); self.tabs.hide()

    def fill(self):
        self.menu.clear()
        if sys.platform == 'win32':
            self.menu.addAction('PowerShell', lambda: self.open_local('PowerShell', [shutil.which('pwsh') or 'powershell.exe', '-NoLogo']))
        else:
            self.menu.addAction('This computer', lambda: self.open_local('Terminal', [os.environ.get('SHELL') or 'bash', '-l']))
        for m in self.get_machines():
            if m.kind != 'windows':
                self.menu.addAction(m.name, lambda m=m: self.open_machine(m))

    def add(self, title, term, conn=None):
        term.conn = conn; self.empty.hide(); self.tabs.show(); self.tabs.setCurrentIndex(self.tabs.addTab(term, title)); term.setFocus()
        QtCore.QTimer.singleShot(0, lambda: term.start(conn)); return term

    def open_local(self, title, argv, cwd=None):
        return self.add(title, Terminal(lambda c, r: Local(argv, c, r, cwd)))

    def open_machine(self, m, folder=''):
        c = machines.connect(m); first = f'cd {shlex.quote(folder)}\r' if folder else ''
        if m.kind == 'wsl':
            return self.add(m.name, Terminal(lambda cols, rows: Local(c.shell(), cols, rows), first))
        return self.add(m.name, Terminal(lambda cols, rows: Remote(c.shell(cols, rows)), first), c)

    def close_tab(self, i):
        t = self.tabs.widget(i); B = QtWidgets.QMessageBox.StandardButton
        if t.link and QtWidgets.QMessageBox.question(self, 'Close the terminal', f'Close {self.tabs.tabText(i)}? What runs in it stops; Manta\'s jobs do not.') != B.Yes:
            return
        t.close_link(); self.tabs.removeTab(i); t.deleteLater()
        if not self.tabs.count():
            self.tabs.hide(); self.empty.show()

    def set_font(self):
        for i in range(self.tabs.count()):
            self.tabs.widget(i).set_font()

    # ---- colours
    def fill_colours(self):
        m = self.colour_menu; m.clear(); group = QtGui.QActionGroup(m)
        for name in (*SCHEMES, MATCH):
            back = SCHEMES[name][0] if name in SCHEMES else theme.CARD
            fore = SCHEMES[name][1] if name in SCHEMES else theme.TEXT
            act = m.addAction(_swatch(back, fore), name); act.setCheckable(True); act.setChecked(SCHEME == name); group.addAction(act)
            act.triggered.connect(lambda _=False, n=name: self.set_colours(n))
        m.addSeparator()
        act = m.addAction(_swatch(self.own['back'], self.own['fore']) if self.own.get('back') and self.own.get('fore') else QtGui.QIcon(), OWN + '…')
        act.setCheckable(True); act.setChecked(SCHEME == OWN); group.addAction(act); act.triggered.connect(self.choose_own)

    def set_colours(self, name, own=None):
        if own is not None:
            self.own = dict(own)
        use_scheme(name, self.own)
        self.recolour()
        if self.changed:
            self.changed(SCHEME, dict(self.own))

    def recolour(self):
        """Every open terminal in the colours of now (also after the window's theme changed, for MATCH)."""
        if SCHEME == MATCH:
            use_scheme(MATCH)
        for i in range(self.tabs.count()):
            self.tabs.widget(i).update()

    def choose_own(self):
        d = OwnColours(self.own or {'back': BACK, 'fore': FORE, 'cursor': CURSOR}, self)
        if d.exec():
            self.set_colours(OWN, d.chosen)
        else:
            self.refill.start()                             # the tick goes back where it was, once this signal is over

    def close_all(self):
        for i in range(self.tabs.count()):
            self.tabs.widget(i).close_link()
