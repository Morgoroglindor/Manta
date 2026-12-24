"""
splash_art.py - what the loading window (splash.py) shows for Manta, and what it loads meanwhile.
The picture is a manta ray over the contour lines of a potential energy surface, with the path down to its minimum.
"""
import math

from PyQt6.QtCore import QPointF, Qt
from PyQt6.QtGui import QColor, QPainterPath, QPen


def draw(p, w, h, c, dark):
    k = w / 680
    cx, cy = w * 0.72, h * 0.60

    def col(name, alpha=1.0):
        q = QColor(c[name]); q.setAlphaF(alpha); return q
    for i in range(1, 15):                                  # the surface: contours that lose their dents outwards
        path, r = QPainterPath(), 24 * i * k
        for n in range(0, 121):
            t = 2 * math.pi * n / 120
            q = r * (1 + 0.16 * math.sin(2 * t + 0.6 + i * 0.12) + 0.07 * math.sin(3 * t - i * 0.25))
            pt = QPointF(cx + 1.35 * q * math.cos(t), cy + 0.82 * q * math.sin(t))
            path.lineTo(pt) if n else path.moveTo(pt)
        p.setPen(QPen(col('line', max(0.05, 0.40 - 0.026 * i)), 1.3 * k)); p.setBrush(Qt.BrushStyle.NoBrush); p.drawPath(path)
    p.save(); p.translate(cx, cy); p.rotate(-24); s = 3.3 * k; p.scale(s, s); p.translate(-50, -52)
    ray = QPainterPath(QPointF(50, 30))                     # the ray of the icon
    for a in ((40, 30, 26, 38, 10, 53), (22, 55, 36, 59, 44, 68)):
        ray.cubicTo(*a)
    ray.lineTo(50, 74); ray.lineTo(56, 68); ray.cubicTo(64, 59, 78, 55, 90, 53); ray.cubicTo(74, 38, 60, 30, 50, 30)
    p.setPen(Qt.PenStyle.NoPen); p.setBrush(col('front')); p.drawPath(ray); p.setBrush(Qt.BrushStyle.NoBrush)
    pen = QPen(col('front'), 2.6, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap)
    p.setPen(pen)
    for a, b in (((45, 31), (43, 25, 44, 21, 47, 21)), ((55, 31), (57, 25, 56, 21, 53, 21))):
        horn = QPainterPath(QPointF(*a)); horn.cubicTo(*b); p.drawPath(horn)
    pen.setWidthF(1.8); p.setPen(pen); tail = QPainterPath(QPointF(50, 74)); tail.cubicTo(50, 84, 53, 92, 49, 106); p.drawPath(tail)
    p.setPen(Qt.PenStyle.NoPen); p.setBrush(col('accent'))
    for x, y in ((44, 46), (56, 46), (50, 55)):
        p.drawEllipse(QPointF(x, y), 2.4, 2.4)
    p.restore()


MANTA = dict(
    name='Manta', tagline='ORCA calculations, from drawing to spectrum', icon='manta.ico', draw=draw, panel=(330, 0.47), app_id='Manta.ORCA',
    light=dict(bg=('#FFFFFF', '#DFEDF2'), text='#0B2540', muted='#4D6478', border='#BFD0DB', groove='#D3E1E8', accent='#14B8A6', line='#0B2540', front='#0B2540'),
    dark=dict(bg=('#123A5E', '#071A2E'), text='#FFFFFF', muted='#A9C3D6', border='#2B5478', groove='#1C4263', accent='#2DD4BF', line='#8FC7E0', front='#FFFFFF'),
    load=[('Loading the numerical library', ['numpy']),
          ('Loading the chemistry toolkit', ['rdkit.Chem', 'rdkit.Chem.AllChem', 'orcaapp.structure']),
          ('Loading the plots', ['matplotlib.figure', 'matplotlib.backends.backend_qtagg']),
          ('Loading the connections', ['paramiko', 'orcaapp.remote', 'orcaapp.terminal']),
          ('Loading the window', ['orcaapp.gui'])])


def pick(argv):
    return MANTA
