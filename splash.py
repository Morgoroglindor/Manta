"""
splash.py - the loading window: shown at once, before the slow imports, with the program's own picture, what is being
loaded and a progress bar. The same file in Diakris, Xpectra, Kekulex and Spinora; what differs is in splash_art.py.

    if __name__ == '__main__':          # top of the main file, before the heavy imports
        import splash
        splash.start(sys.argv)
    ...
    splash.show_window(win)             # in main(), instead of win.show()

Without start() (tests, the module imported by another program) show_window() only shows the window. It follows the
light / dark choice of the program. NO_SPLASH=1 in the environment turns it off.
"""
import importlib
import os
import sys
import time

from PyQt6.QtCore import QPointF, QRectF, Qt
from PyQt6.QtGui import QColor, QFont, QIcon, QLinearGradient, QPainter, QPainterPath, QPen, QPixmap
from PyQt6.QtWidgets import QApplication, QWidget

import splash_art
import theme

W, H = 680, 400
MIN_SECONDS = 1.2                                          # a quick start still shows it long enough to be read
_win = None
_app = None                                                # kept: without a reference Qt ends, and its windows with it


def font(px, weight=QFont.Weight.Normal, spacing=0.0):
    f = QFont('Segoe UI Variable Display' if sys.platform == 'win32' else 'Helvetica Neue')
    f.setFamilies([f.family(), 'Segoe UI', 'Helvetica Neue', 'Arial'])
    f.setPixelSize(px)
    f.setWeight(weight)
    if spacing:
        f.setLetterSpacing(QFont.SpacingType.AbsoluteSpacing, spacing)
    return f


def paint_picture(p, art, dark, w=W, h=H):
    """The background and the program's picture (also used for the installer's pictures)."""
    c = art['dark' if dark else 'light']
    g = QLinearGradient(QPointF(0, 0), QPointF(w * 0.4, h))
    g.setColorAt(0, QColor(c['bg'][0]))
    g.setColorAt(1, QColor(c['bg'][1]))
    p.fillRect(QRectF(0, 0, w, h), g)
    p.save()
    art['draw'](p, w, h, c, dark)
    p.restore()


def paint_still(p, art, dark, version):
    """Everything that does not change while loading."""
    c = art['dark' if dark else 'light']
    paint_picture(p, art, dark)
    ico = theme.resource(art['icon'])
    x = 36
    if ico:
        p.drawPixmap(QRectF(36, 34, 56, 56), QIcon(ico).pixmap(256, 256), QRectF())
        x = 108
    p.setPen(QColor(c['text']))
    p.setFont(font(36, QFont.Weight.DemiBold, -0.4))
    p.drawText(QRectF(x, 26, 420, 46), Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter, art['name'])
    p.setPen(QColor(c['muted']))
    p.setFont(font(14))
    p.drawText(QRectF(x + 1, 70, 500, 22), Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter, art['tagline'])
    p.setFont(font(13))
    p.drawText(QRectF(W - 236, 40, 200, 22), Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter,
               f'Version {version}')


class Splash(QWidget):
    def __init__(self, art, dark, version):
        super().__init__(None, Qt.WindowType.SplashScreen | Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setFixedSize(W, H)
        self.c = art['dark' if dark else 'light']
        self.setWindowTitle(art['name'])
        self.text, self.part, self.born = 'Starting', 0.0, time.monotonic()
        scr = QApplication.primaryScreen()
        self.move(scr.availableGeometry().center() - self.rect().center())
        r = scr.devicePixelRatio()
        self.still = QPixmap(round(W * r), round(H * r))
        self.still.setDevicePixelRatio(r)
        self.still.fill(Qt.GlobalColor.transparent)
        p = QPainter(self.still)
        p.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.SmoothPixmapTransform)
        paint_still(p, art, dark, version)
        p.end()

    def paintEvent(self, _e):
        p = QPainter(self)
        p.setRenderHint(QPainter.RenderHint.Antialiasing)
        shape = QPainterPath()
        shape.addRoundedRect(QRectF(0.5, 0.5, W - 1, H - 1), 10, 10)
        p.setClipPath(shape)
        p.drawPixmap(0, 0, self.still)
        p.setPen(QColor(self.c['muted']))
        p.setFont(font(13))
        p.drawText(QRectF(36, H - 40, W - 72, 20), Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter, self.text)
        p.fillRect(QRectF(0, H - 4, W, 4), QColor(self.c['groove']))
        p.fillRect(QRectF(0, H - 4, W * self.part, 4), QColor(self.c['accent']))
        p.setClipping(False)
        p.setPen(QPen(QColor(self.c['border']), 1))
        p.drawPath(shape)

    def step(self, text, part):
        self.text, self.part = text, part
        self.repaint()
        QApplication.processEvents()


def start(argv):
    """Shows the window and loads the program's modules one by one, so the bar moves with real progress."""
    global _win, _app
    art = splash_art.pick(argv)
    if art is None or os.environ.get('NO_SPLASH'):
        return
    from version import __version__
    app = _app = QApplication.instance() or QApplication(argv)
    if sys.platform == 'win32' and art.get('app_id'):      # before the first window: its own taskbar button
        try:
            import ctypes
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(art['app_id'])
        except Exception:
            pass
    ico = theme.resource(art['icon'])
    if ico:
        app.setWindowIcon(QIcon(ico))
    _win = Splash(art, theme.resolve(theme.load_pref(), app) == 'dark', __version__)
    _win.show()
    _win.step('Starting', 0.04)
    names = [(text, m) for text, mods in art['load'] for m in mods]
    for i, (text, m) in enumerate(names):
        _win.step(text, 0.04 + 0.76 * i / len(names))
        importlib.import_module(m)                         # an error here is the error the program would give anyway
    _win.step('Opening the window', 0.82)


def close():
    global _win
    if _win is not None:
        w, _win = _win, None
        w.close()
        w.deleteLater()


def show_window(win):
    """Shows the program's window and takes the loading window away."""
    if _win is not None:
        _win.step('Ready', 1.0)
        while time.monotonic() - _win.born < MIN_SECONDS:
            QApplication.processEvents()
            time.sleep(0.015)
    win.show()                                             # first: closing the only window would end the program
    if _win is not None:
        QApplication.processEvents()
        close()
        win.raise_()
        win.activateWindow()
