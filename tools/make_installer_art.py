"""
make_installer_art.py - draws the installer's pictures from the loading window's (splash_art.py) into installer_art/:
panel_*.png (left side of the first and last page) and small_*.png (top right of the others), for screens at 100-250 %.

    .venv\\Scripts\\python tools\\make_installer_art.py
"""
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen' if sys.platform != 'win32' else 'windows')

from PyQt6.QtCore import QPointF, QRectF, Qt                                            # noqa: E402
from PyQt6.QtGui import QColor, QFont, QIcon, QImage, QLinearGradient, QPainter         # noqa: E402
from PyQt6.QtWidgets import QApplication                                                # noqa: E402

import splash                                                                           # noqa: E402
import splash_art                                                                       # noqa: E402
import theme                                                                            # noqa: E402

PANEL, SMALL = (164, 314), 58
SCALES = (100, 125, 150, 175, 200, 225, 250)


def panel(art, pct):
    w, h = PANEL
    im = QImage(round(w * pct / 100), round(h * pct / 100), QImage.Format.Format_ARGB32)
    p = QPainter(im)
    p.setRenderHints(QPainter.RenderHint.Antialiasing | QPainter.RenderHint.SmoothPixmapTransform)
    p.scale(im.width() / w, im.height() / h)
    c = art['dark']
    g = QLinearGradient(QPointF(0, 0), QPointF(w * 0.4, h))
    g.setColorAt(0, QColor(c['bg'][0]))
    g.setColorAt(1, QColor(c['bg'][1]))
    p.fillRect(QRectF(0, 0, w, h), g)
    wide, left = art['panel']
    tall = wide * splash.H / splash.W
    p.save()
    p.translate(-left * wide, h - tall * 0.98)
    art['draw'](p, wide, tall, c, True)
    p.restore()
    p.drawPixmap(QRectF(16, 18, 44, 44), QIcon(theme.resource(art['icon'])).pixmap(256, 256), QRectF())
    p.setPen(QColor(c['text']))
    p.setFont(splash.font(23, QFont.Weight.DemiBold, -0.2))
    p.drawText(QRectF(16, 68, w - 20, 32), Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter, art['name'])
    p.end()
    return im


def small(art, pct):
    n = round(SMALL * pct / 100)
    im = QImage(n, n, QImage.Format.Format_ARGB32)
    im.fill(Qt.GlobalColor.transparent)
    p = QPainter(im)
    p.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
    p.drawPixmap(QRectF(0, 0, n, n), QIcon(theme.resource(art['icon'])).pixmap(256, 256), QRectF())
    p.end()
    return im


if __name__ == '__main__':
    app = QApplication(sys.argv)
    out = os.path.join(HERE, 'installer_art')
    os.makedirs(out, exist_ok=True)
    for pct in SCALES:
        panel(splash_art.pick(['']), pct).save(os.path.join(out, f'panel_{pct}.png'))
        small(splash_art.pick(['']), pct).save(os.path.join(out, f'small_{pct}.png'))
    print('written to', out)
