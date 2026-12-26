"""molview.py - a molecule in 3D drawn with QPainter (no graphics driver needed): balls and sticks, orbital and density surfaces, and
geometries played one after another (vibrations, reaction paths). Drag turns, wheel zooms, double-click starts again."""
import math

import numpy as np
from PyQt6 import QtCore, QtGui, QtWidgets
from rdkit import Chem

from . import theme

COLOURS = {'H': '#E4E8EC', 'C': '#4A545E', 'N': '#3B62F0', 'O': '#E8352B', 'S': '#E0B92E', 'F': '#5CC04E', 'Cl': '#36B336', 'Br': '#A5412F', 'I': '#8A2BB8',
           'P': '#F08A24', 'B': '#F2A9A0', 'Si': '#C9A36B', 'Fe': '#D9672B'}
LOBES = ('#257DE0', '#F47230')                              # positive, negative
MAX_TRIANGLES = 16000
_PT = Chem.GetPeriodicTable()


def symbol(z):
    return _PT.GetElementSymbol(int(z)) if z else 'X'


def bonds(symbols, xyz):
    r = np.array([_PT.GetRcovalent(s) if s != 'X' else 0.5 for s in symbols])
    d = np.linalg.norm(xyz[:, None] - xyz[None], axis=2); i, j = np.where(np.triu(d < 1.25 * (r[:, None] + r[None]), 1)); return list(zip(i, j))


def _look(xyz):
    """A turn that shows the molecule flat: its long side across, its thin side to the eye."""
    if len(xyz) < 2:
        return np.eye(3)
    _, _, v = np.linalg.svd(xyz - xyz.mean(0), full_matrices=True)
    if np.linalg.det(v) < 0:
        v[2] *= -1
    return v


class MolView(QtWidgets.QWidget):
    def __init__(self, empty='No 3D geometry yet'):
        super().__init__()
        self.empty, self.symbols, self.frames, self.k = empty, [], [], 0
        self.surfaces, self.note, self.rot, self.zoom = [], '', np.eye(3), 1.0
        self.timer = QtCore.QTimer(self, interval=45, timeout=self.step); self.setMinimumSize(220, 180)
        self.setCursor(QtCore.Qt.CursorShape.OpenHandCursor)

    def set_atoms(self, symbols, frames, keep_view=False, note=''):
        """symbols and one geometry (N, 3) or several of them; several are played by play()."""
        frames = [np.asarray(f, float) for f in (frames if isinstance(frames, list) else [frames])] if len(symbols) else []
        same = list(symbols) == self.symbols and frames and self.frames
        self.symbols, self.frames, self.k, self.surfaces, self.note = list(symbols), frames, 0, [], note
        if frames:
            self.bonds = bonds(self.symbols, frames[0]); self.changing = len(frames) > 1
            self.centre = frames[0].mean(0); self.reach = max(np.linalg.norm(frames[0] - self.centre, axis=1).max() + 1.0, 2.0)
            if not (keep_view and same):
                self.rot, self.zoom = _look(frames[0]), 1.0
        if len(frames) < 2:
            self.timer.stop()
        self.update()

    def set_surfaces(self, triangles):
        """[(n, 3, 3) triangles of the positive lobe, of the negative one]"""
        self.surfaces = []
        for t, colour in zip(triangles, LOBES):
            if len(t):
                t = t[::len(t) // MAX_TRIANGLES + 1] if len(t) > 2 * MAX_TRIANGLES else t
                n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); l = np.linalg.norm(n, axis=1); ok = l > 1e-9
                self.surfaces.append((t[ok], n[ok] / l[ok][:, None], QtGui.QColor(colour)))
        if self.surfaces and self.frames:                   # the lobes fit too; a lone atom is turned so that they are seen from the side
            pts = np.concatenate([t.reshape(-1, 3) for t, _, _ in self.surfaces]) - self.centre; self.reach = max(np.linalg.norm(pts, axis=1).max() * 1.03, 1.5)
            if len(self.symbols) == 1 and self.zoom == 1.0:
                self.rot = _look(pts[::max(1, len(pts) // 4000)])
        self.update()

    def play(self, on=True):
        self.timer.start() if on and len(self.frames) > 1 else self.timer.stop()

    def show_frame(self, k):
        if self.frames:
            self.k = max(0, min(k, len(self.frames) - 1)); self.update()

    def step(self):
        if self.isVisible():
            self.k = (self.k + 1) % len(self.frames); self.update()

    def paintEvent(self, _):
        p = QtGui.QPainter(self); p.setRenderHint(p.RenderHint.Antialiasing); self.paint(p, self.width(), self.height())

    def paint(self, p, w, h):
        if not self.frames:
            p.setPen(QtGui.QColor(theme.MUTED)); p.drawText(QtCore.QRectF(0, 0, w, h), int(QtCore.Qt.AlignmentFlag.AlignCenter | QtCore.Qt.TextFlag.TextWordWrap), self.empty); return
        s = 0.47 * min(w, h) / self.reach * self.zoom; x = (self.frames[self.k] - self.centre) @ self.rot.T
        if min(w, h) < max(w, h) and self.zoom == 1.0:      # a long molecule uses the long side
            ext = np.abs(x[:, :2]).max(0) + 1.0; s = max(s, 0.47 * min(w / ext[0], h / ext[1])) if not self.surfaces else s
        at = lambda v: QtCore.QPointF(w / 2 + v[0] * s, h / 2 - v[1] * s)
        near, far = x[:, 2].max(), x[:, 2].min(); fog = lambda z: 0.35 * (near - z) / max(near - far, 3.0)
        # far atoms fade into what is behind them: the card of the theme, or white in a saved picture; and carbon,
        # dark grey, would vanish on a dark card, so it is a lighter grey there
        on_white = getattr(self, '_on_white', False)
        white = QtGui.QColor('white' if on_white else theme.CARD); items = []
        colours = dict(COLOURS, C='#9AA4AE') if theme.DARK and not on_white else COLOURS

        def mix(c, k):
            c = QtGui.QColor(c); return QtGui.QColor(*(int(a + (b - a) * k) for a, b in zip(c.getRgb()[:3], white.getRgb()[:3])))
        links = bonds(self.symbols, self.frames[self.k]) if getattr(self, 'changing', False) else self.bonds
        for i, j in links:
            m = (x[i] + x[j]) / 2
            for a in (i, j):
                items.append(((x[a][2] + m[2]) / 2 - 0.05, 'bond', x[a], m, mix(colours.get(self.symbols[a], '#D070B0'), fog(x[a][2]))))
        for i, el in enumerate(self.symbols):
            items.append((x[i][2], 'atom', x[i], (0.20 if el == 'H' else 0.33), mix(colours.get(el, '#D070B0'), fog(x[i][2]))))
        for t, n, colour in self.surfaces:
            q = (t - self.centre) @ self.rot.T; light = np.abs(n @ self.rot.T @ np.array([0.3, 0.4, 0.866])); xy = q[..., :2] * [s, -s] + [w / 2, h / 2]
            for z, pts, l in zip(q[..., 2].mean(1), xy, light):
                items.append((z, 'tri', pts, l, colour))
        items.sort(key=lambda i: i[0])
        for _, kind, a, b, c in items:
            if kind == 'bond':
                p.setPen(QtGui.QPen(c.darker(118), max(0.2 * s, 1.5), QtCore.Qt.PenStyle.SolidLine, QtCore.Qt.PenCapStyle.RoundCap)); p.drawLine(at(a), at(b))
            elif kind == 'atom':
                o = at(a); r = b * s; g = QtGui.QRadialGradient(o - QtCore.QPointF(0.35 * r, 0.35 * r), 1.35 * r); g.setColorAt(0, c.lighter(150)); g.setColorAt(1, c.darker(125))
                p.setPen(QtGui.QPen(c.darker(170), max(0.5, 0.02 * s))); p.setBrush(QtGui.QBrush(g)); p.drawEllipse(o, r, r)
            else:
                col = QtGui.QColor.fromHsvF(c.hsvHueF(), c.hsvSaturationF() * (1 - 0.25 * b), min(1.0, 0.55 + 0.45 * b), 0.42); p.setPen(QtCore.Qt.PenStyle.NoPen); p.setBrush(col)
                p.drawConvexPolygon(QtGui.QPolygonF([QtCore.QPointF(*v) for v in a]))
        if self.note:
            p.setPen(QtGui.QColor(theme.MUTED)); p.drawText(QtCore.QRectF(8, h - 28, w - 16, 24), int(QtCore.Qt.AlignmentFlag.AlignCenter), self.note)

    def picture(self, scale=3):
        img = QtGui.QImage(self.width() * scale, self.height() * scale, QtGui.QImage.Format.Format_ARGB32); img.fill(QtCore.Qt.GlobalColor.white)
        p = QtGui.QPainter(img); p.setRenderHint(p.RenderHint.Antialiasing); p.scale(scale, scale); self._on_white = True
        try:
            self.paint(p, self.width(), self.height())
        finally:
            self._on_white = False
        p.end(); return img

    def mousePressEvent(self, e):
        self.last = e.position()

    def mouseMoveEvent(self, e):
        d = e.position() - self.last; self.last = e.position(); a, b = d.x() * 0.01, d.y() * 0.01
        ca, sa, cb, sb = math.cos(a), math.sin(a), math.cos(b), math.sin(b)
        self.rot = np.array([[1, 0, 0], [0, cb, -sb], [0, sb, cb]]) @ np.array([[ca, 0, sa], [0, 1, 0], [-sa, 0, ca]]) @ self.rot; self.update()

    def wheelEvent(self, e):
        self.zoom = min(8.0, max(0.3, self.zoom * 1.0015 ** e.angleDelta().y())); self.update()

    def mouseDoubleClickEvent(self, _):
        if self.frames:
            self.rot, self.zoom = _look(self.frames[0]), 1.0; self.update()
