"""
tour.py - Help > Guided tour: example files the program writes itself, and a small window that goes through them step by step. The same file in the four
programs; what each one shows is in its own tour_steps.py:

    make(folder)   writes the example files, returns their paths
    steps(win, files)   [(title, text, text of the button or '', function or None)]
    PT             {English: Portuguese} of those texts

The examples are calculated, not measured, and say so: they are for learning the program, not for comparison with real data.
"""
import os

from PyQt6 import QtCore, QtWidgets

import theme

PT = {'Guided tour': 'Visita guiada', 'Back': 'Voltar', 'Next': 'Avançar', 'Finish': 'Concluir', 'Step {n} of {m}': 'Passo {n} de {m}', 'Guided tour with &example data…': 'Visita guiada com dados de &exemplo…',
      'Example data, calculated by the program (not measured), in {d}': 'Dados de exemplo, calculados pelo programa (não medidos), em {d}', 'The example files cannot be written: {e}': 'Os arquivos de exemplo não podem ser gravados: {e}', 'This step did not work: {e}': 'Este passo não funcionou: {e}'}


def language():
    get = getattr(theme, 'settings', None)                   # Manta's theme module is only the splash screen's shim
    return 'pt' if callable(get) and str(get().value('language', 'en')) == 'pt' else 'en'


def tr(text, more=None):
    return {**PT, **(more or {})}.get(text, text) if language() == 'pt' else text


def folder(program):
    d = QtCore.QStandardPaths.writableLocation(QtCore.QStandardPaths.StandardLocation.DocumentsLocation) or os.path.expanduser('~'); return os.path.join(d, 'Khemeia examples', program)


class Tour(QtWidgets.QDialog):
    def __init__(self, win, program, where=None):
        import tour_steps
        super().__init__(win); self.win, self.words, self.i = win, tour_steps.PT, 0; self.setWindowFlag(QtCore.Qt.WindowType.Tool, True); self.setWindowTitle(f"{program}: {tr('Guided tour')}"); self.setMinimumWidth(430); self.where = where or folder(program); os.makedirs(self.where, exist_ok=True); self.files = tour_steps.make(self.where); self.steps = tour_steps.steps(win, self.files)
        v = QtWidgets.QVBoxLayout(self); self.count = QtWidgets.QLabel(); self.count.setObjectName('tourCount'); self.head = QtWidgets.QLabel(); f = self.head.font(); f.setBold(True); f.setPointSizeF(f.pointSizeF() * 1.2); self.head.setFont(f); self.text = QtWidgets.QLabel(); self.text.setWordWrap(True); self.text.setMinimumHeight(110); self.text.setAlignment(QtCore.Qt.AlignmentFlag.AlignTop | QtCore.Qt.AlignmentFlag.AlignLeft); self.do = QtWidgets.QPushButton(); self.do.setAutoDefault(False); self.do.clicked.connect(self.act)
        for w in (self.count, self.head, self.text, self.do):
            v.addWidget(w)
        self.said = QtWidgets.QLabel(); self.said.setWordWrap(True); v.addWidget(self.said); q = QtWidgets.QLabel(tr('Example data, calculated by the program (not measured), in {d}').format(d=self.where)); q.setWordWrap(True); q.setEnabled(False); v.addWidget(q); r = QtWidgets.QHBoxLayout(); v.addLayout(r); r.addStretch(1); self.back = QtWidgets.QPushButton(tr('Back')); self.next = QtWidgets.QPushButton()
        for b, d in ((self.back, -1), (self.next, 1)):
            b.setAutoDefault(False); b.clicked.connect(lambda _c=False, d=d: self.go(d)); r.addWidget(b)
        theme.register_window(self) if hasattr(theme, 'register_window') else None; self.show_step()

    def show_step(self):
        t, x, b, fn = self.steps[self.i]; w = self.words; self.count.setText(tr('Step {n} of {m}').format(n=self.i + 1, m=len(self.steps))); self.head.setText(tr(t, w)); self.text.setText(tr(x, w)); self.do.setText(tr(b, w)); self.do.setVisible(fn is not None); self.said.setText(''); self.back.setEnabled(self.i > 0); self.next.setText(tr('Next' if self.i < len(self.steps) - 1 else 'Finish'))

    def go(self, d):
        if self.i + d >= len(self.steps):
            self.close(); return
        self.i = max(0, self.i + d); self.show_step()

    def act(self):
        try:
            self.steps[self.i][3]()
        except Exception as e:                              # a tour must not end in an error window
            self.said.setText(tr('This step did not work: {e}').format(e=str(e) or type(e).__name__))


def start(win, program, where=None):
    try:
        d = win._tour = Tour(win, program, where)
    except OSError as e:
        QtWidgets.QMessageBox.warning(win, program, tr('The example files cannot be written: {e}').format(e=e)); return None
    d.show(); g = win.frameGeometry(); d.move(max(0, g.right() - d.width() - 40), max(0, g.bottom() - d.height() - 60)); return d


def add_menu(win, menu, program):
    a = menu.addAction(tr('Guided tour with &example data…')); a.triggered.connect(lambda *_: start(win, program)); return a
