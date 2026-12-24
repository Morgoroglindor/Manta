"""Draws manta.ico from the icon's drawings (orcaapp/assets).   .venv\\Scripts\\python tools\\make_icon.py"""
import io
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')
from PIL import Image                                       # noqa: E402
from PyQt6 import QtCore, QtSvg, QtGui, QtWidgets           # noqa: E402

app = QtWidgets.QApplication([])
ims = []
for n in (256, 128, 64, 48, 32, 24, 16):
    im = QtGui.QImage(n, n, QtGui.QImage.Format.Format_ARGB32); im.fill(0); p = QtGui.QPainter(im)
    QtSvg.QSvgRenderer(os.path.join(HERE, 'orcaapp', 'assets', 'manta-small.svg' if n <= 32 else 'manta.svg')).render(p); p.end()
    b = QtCore.QBuffer(); b.open(QtCore.QIODevice.OpenModeFlag.ReadWrite); im.save(b, 'PNG'); ims.append(Image.open(io.BytesIO(bytes(b.data()))).copy())
ims[0].save(os.path.join(HERE, 'manta.ico'), append_images=ims[1:], sizes=[i.size for i in ims])
