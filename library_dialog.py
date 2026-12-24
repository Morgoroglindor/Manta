"""
library_dialog.py - the library of projects (project_library.py) and the list of what a project lacks for a paper; the same in Diakris, Xpectra, Kekulex and Spinora.
The program's host (project_host.py) can give queries() -> [(label, kind, text)]: what is open in it, ready to be searched for.
"""
import os

from PyQt6 import QtCore, QtGui, QtWidgets

import project_library as library
import project as pj
import project_dialog as pd
import theme
from project_dialog import tr

Role = QtCore.Qt.ItemDataRole.UserRole
pd.PT.update({
    'Library of projects': 'Biblioteca de projetos', 'Folders…': 'Pastas…', 'Folders searched, with the folders in them:': 'Pastas pesquisadas, com as pastas dentro delas:', 'Add a folder': 'Adicionar uma pasta',
    'Name or text': 'Nome ou texto', 'Mass (m/z)': 'Massa (m/z)', 'NMR shifts (ppm)': 'Deslocamentos de RMN (ppm)', 'UV-vis maximum (nm)': 'Máximo de UV-vis (nm)', 'Structure (SMILES)': 'Estrutura (SMILES)',
    'Search for': 'Procurar', 'From {p}': 'Do {p}', 'Match': 'Semelhança', 'Data in it': 'Dados que tem', 'Missing for a paper': 'Falta para um artigo', 'Read again': 'Ler de novo', 'Open the project': 'Abrir o projeto',
    '{n} of {t} projects': '{n} de {t} projetos', 'Reading… {n} projects': 'Lendo… {n} projetos', '{n} files could not be read': '{n} arquivos não puderam ser lidos',
    'No projects yet. Choose the folders where yours are, or make one with File > Project.': 'Nenhum projeto ainda. Escolha as pastas onde os seus estão, ou crie um em File > Project.',
    'Nothing open in {p} can be searched for.': 'Nada do que está aberto no {p} pode ser procurado.', 'Copy the table': 'Copiar a tabela',
    'A mass is compared as exactly as it is typed: 551.1 finds more than 551.1508.': 'A massa é comparada com a exatidão digitada: 551.1 encontra mais que 551.1508.',
    'What is missing for a paper': 'O que falta para um artigo', 'What': 'O quê', 'State': 'Situação', 'Remark': 'Comentário', 'there': 'tem', 'missing': 'falta', 'look at it': 'conferir', 'optional': 'opcional',
    'It checks that the data are there and agree with the formula, not that the spectra are right. Journals differ: read the author guidelines too.':
    'Confere se os dados existem e concordam com a fórmula, não se os espectros estão certos. As revistas variam: leia também as instruções aos autores.',
    'Nothing is missing.': 'Não falta nada.', 'Missing: {n}. To look at: {m}.': 'Falta: {n}. A conferir: {m}.', 'Structure': 'Estrutura', 'Save the supporting information anyway': 'Salvar o material suplementar assim mesmo'})
NAMES = {'name': 'Name or text', 'formula': 'Formula', 'mass': 'Mass (m/z)', 'nmr': 'NMR shifts (ppm)', 'uv': 'UV-vis maximum (nm)', 'structure': 'Structure (SMILES)'}
HINTS = {'name': 'betanin', 'formula': 'C24H26N2O13', 'mass': '551.1508', 'nmr': '7.24 6.77 4.79', 'uv': '535', 'structure': 'c1ccc2[nH]ccc2c1'}
STATES = {'ok': ('✓', 'there', 'ok'), 'missing': ('✗', 'missing', 'err'), 'look': ('!', 'look at it', 'accent_fg'), 'optional': ('–', 'optional', 'muted')}


def folders():
    v = pd.shared().value('library_folders', []) or []; v = [v] if isinstance(v, str) else list(v); last = str(pd.shared().value('last', '') or '')
    return v or ([os.path.dirname(last)] if last and os.path.isdir(os.path.dirname(last)) else [])


def _cell(text, tip='', data=None):
    it = QtWidgets.QTableWidgetItem(text); it.setFlags(QtCore.Qt.ItemFlag.ItemIsSelectable | QtCore.Qt.ItemFlag.ItemIsEnabled); it.setToolTip(tip or text); it.setData(Role, data); return it


class LibraryDialog(QtWidgets.QDialog):
    def __init__(self, host, parent, open_project):
        super().__init__(parent); self.host, self.open_project = host, open_project; self.entries, self.bad, self.shown = [], [], []; self.setWindowTitle(tr('Library of projects')); self.resize(1040, 640)
        self.setWindowFlag(QtCore.Qt.WindowType.WindowMaximizeButtonHint, True); v = QtWidgets.QVBoxLayout(self); r = QtWidgets.QHBoxLayout(); v.addLayout(r); r.addWidget(QtWidgets.QLabel(tr('Search for')))
        self.kind = QtWidgets.QComboBox()
        for k in library.KINDS:
            self.kind.addItem(tr(NAMES[k]), k)
        self.text = QtWidgets.QLineEdit(); self.text.setClearButtonEnabled(True); r.addWidget(self.kind); r.addWidget(self.text, 1)

        def button(row, text, fn):
            b = QtWidgets.QPushButton(text); b.setAutoDefault(False); b.clicked.connect(lambda _c=False: fn()); row.addWidget(b); return b
        self.b_from = button(r, tr('From {p}').format(p=host.name), self.from_program); button(r, tr('Folders…'), self.choose); button(r, tr('Read again'), self.read); sp = QtWidgets.QHBoxLayout(); v.addLayout(sp, 1)
        self.table = QtWidgets.QTableWidget(0, 5); self.table.setHorizontalHeaderLabels([tr(x) for x in ('Name', 'Formula', 'Match', 'Data in it', 'Missing for a paper')]); self.table.verticalHeader().setVisible(False)
        self.table.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectionBehavior.SelectRows); self.table.setSelectionMode(QtWidgets.QAbstractItemView.SelectionMode.SingleSelection); self.table.horizontalHeader().setStretchLastSection(True)
        for c, w in enumerate((170, 110, 130, 150)):
            self.table.setColumnWidth(c, w)
        sp.addWidget(self.table, 1); self.pic = QtWidgets.QLabel(); self.pic.setFixedSize(220, 160); self.pic.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter); self.pic.setStyleSheet('background: white; border: 1px solid #999'); sp.addWidget(self.pic, 0, QtCore.Qt.AlignmentFlag.AlignTop)
        self.note = QtWidgets.QLabel(); self.note.setWordWrap(True); v.addWidget(self.note); r = QtWidgets.QHBoxLayout(); v.addLayout(r); self.count = QtWidgets.QLabel(); r.addWidget(self.count, 1)
        button(r, tr('Copy the table'), self.copy); self.b_open = button(r, tr('Open the project'), self.open); button(r, tr('Close'), self.accept)
        self.kind.currentIndexChanged.connect(self._kind); self.text.returnPressed.connect(self.fill); self._typing = QtCore.QTimer(self, singleShot=True, interval=250, timeout=self.fill); self.text.textChanged.connect(lambda: self._typing.start())
        self.table.itemSelectionChanged.connect(self._row); self.table.cellDoubleClicked.connect(lambda *_a: self.open()); self._step = QtCore.QTimer(self, interval=0, timeout=self._read_some); theme.register_window(self); self._kind(); self.read()

    def _kind(self):
        k = self.kind.currentData(); self.text.setPlaceholderText(HINTS[k]); self.text.setToolTip(tr('A mass is compared as exactly as it is typed: 551.1 finds more than 551.1508.') if k == 'mass' else ''); self.fill()

    # ---- reading: a few folders at a time, so that the window stays alive
    def read(self):
        self.entries, self.bad = [], []; self._walk = library.walk(folders()); self._step.start()

    def _read_some(self):
        t = QtCore.QElapsedTimer(); t.start()
        while t.elapsed() < 30:
            try:
                p = next(self._walk)
            except StopIteration:
                self._step.stop(); self.fill(); return
            if p:
                try:
                    self.entries.append(library.Entry(p))
                except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
                    self.bad.append((p, str(e)))
        self.count.setText(tr('Reading… {n} projects').format(n=len(self.entries)))

    def finish(self):
        while self._step.isActive():
            self._read_some()

    # ---- searching
    def look_for(self, kind, text):
        self.kind.setCurrentIndex(self.kind.findData(kind)); self.text.setText(text); self._typing.stop(); self.fill()

    def fill(self):
        self._typing.stop(); hits, msg = library.search(self.entries, self.kind.currentData(), self.text.text()); self.shown = hits; t = self.table; t.setRowCount(len(hits))
        for i, (e, how) in enumerate(hits):
            miss = ', '.join(tr(x) for x in library.lacking(e.p))
            for c, x in enumerate((e.name, e.formula, how, ', '.join(e.kinds), miss)):
                t.setItem(i, c, _cell(x, e.path if c == 0 else ''))
        if not self._step.isActive():
            self.count.setText(tr('{n} of {t} projects').format(n=len(hits), t=len(self.entries)))
        if self.bad:
            msg = (msg + '  ' if msg else '') + tr('{n} files could not be read').format(n=len(self.bad)); self.note.setToolTip('\n'.join(f'{p}: {w}' for p, w in self.bad[:20]))
        if not self.entries and not self._step.isActive():
            msg = tr('No projects yet. Choose the folders where yours are, or make one with File > Project.')
        self.note.setText(msg); self.note.setVisible(bool(msg))
        if hits:
            t.selectRow(0)
        self._row()

    def _row(self):
        i = self.table.currentRow(); e = self.shown[i][0] if 0 <= i < len(self.shown) else None; self.b_open.setEnabled(e is not None); px = QtGui.QPixmap()
        if e is not None and e.png:
            px.loadFromData(QtCore.QByteArray.fromBase64(e.png.encode()))
        self.pic.setPixmap(px.scaled(210, 150, QtCore.Qt.AspectRatioMode.KeepAspectRatio, QtCore.Qt.TransformationMode.SmoothTransformation) if not px.isNull() else px)

    def from_program(self):
        q = self.host.queries() if hasattr(self.host, 'queries') else []
        if not q:
            self.note.setText(tr('Nothing open in {p} can be searched for.').format(p=self.host.name)); self.note.show(); return
        if len(q) == 1:
            self.look_for(*q[0][1:]); return
        m = QtWidgets.QMenu(self)
        for label, kind, text in q:
            m.addAction(label).triggered.connect(lambda _c=False, k=kind, t=text: self.look_for(k, t))
        m.exec(self.b_from.mapToGlobal(QtCore.QPoint(0, self.b_from.height())))

    def open(self):
        i = self.table.currentRow()
        if 0 <= i < len(self.shown):
            self.open_project(self.shown[i][0].path)

    def copy(self):
        rows = [[self.table.horizontalHeaderItem(c).text() for c in range(5)]] + [[self.table.item(i, c).text() for c in range(5)] for i in range(self.table.rowCount())]
        QtWidgets.QApplication.clipboard().setText('\n'.join('\t'.join(r) for r in rows))

    def choose(self):
        d = QtWidgets.QDialog(self); d.setWindowTitle(tr('Folders…').rstrip('…')); d.resize(560, 300); v = QtWidgets.QVBoxLayout(d); v.addWidget(QtWidgets.QLabel(tr('Folders searched, with the folders in them:'))); l = QtWidgets.QListWidget(); l.addItems(folders()); v.addWidget(l); r = QtWidgets.QHBoxLayout(); v.addLayout(r)

        def add():
            f = QtWidgets.QFileDialog.getExistingDirectory(d, tr('Add a folder'), l.item(l.count() - 1).text() if l.count() else os.path.expanduser('~'))
            if f and os.path.normcase(os.path.abspath(f)) not in [os.path.normcase(l.item(i).text()) for i in range(l.count())]:
                l.addItem(os.path.abspath(f))
        for t, fn in ((tr('Add a folder…'), add), (tr('Remove'), lambda: l.takeItem(l.currentRow()))):
            b = QtWidgets.QPushButton(t); b.setAutoDefault(False); b.clicked.connect(lambda _c=False, fn=fn: fn()); r.addWidget(b)
        r.addStretch(1); bb = QtWidgets.QDialogButtonBox(QtWidgets.QDialogButtonBox.StandardButton.Ok | QtWidgets.QDialogButtonBox.StandardButton.Cancel); bb.accepted.connect(d.accept); bb.rejected.connect(d.reject); r.addWidget(bb)
        if d.exec():
            pd.shared().setValue('library_folders', [l.item(i).text() for i in range(l.count())]); self.read()

    def done(self, r):
        self._step.stop(); super().done(r)


class CheckDialog(QtWidgets.QDialog):
    """What the project lacks. Accepted: go on to the supporting information."""
    def __init__(self, project, parent=None):
        super().__init__(parent); self.setWindowTitle(tr('What is missing for a paper') + (f" – {project.data['name']}" if project.data['name'] else '')); self.resize(760, 520); v = QtWidgets.QVBoxLayout(self); rows = library.checklist(project)
        self.table = QtWidgets.QTableWidget(len(rows), 3); self.table.setHorizontalHeaderLabels([tr('What'), tr('State'), tr('Remark')]); self.table.verticalHeader().setVisible(False); self.table.horizontalHeader().setStretchLastSection(True); v.addWidget(self.table, 1)
        for i, (what, state, why) in enumerate(rows):
            sign, word, col = STATES[state]; its = [_cell(tr(what)), _cell(f'{sign}  {tr(word)}'), _cell(why)]
            if col in theme.T:
                its[1].setForeground(QtGui.QColor(theme.T[col]))
            for c, it in enumerate(its):
                self.table.setItem(i, c, it)
        self.table.setColumnWidth(0, 140); self.table.setColumnWidth(1, 120); n, m = (sum(s == k for _w, s, _y in rows) for k in ('missing', 'look'))
        self.summary = QtWidgets.QLabel(tr('Missing: {n}. To look at: {m}.').format(n=n, m=m) if n or m else tr('Nothing is missing.')); v.addWidget(self.summary)
        l = QtWidgets.QLabel(tr('It checks that the data are there and agree with the formula, not that the spectra are right. Journals differ: read the author guidelines too.')); l.setWordWrap(True); v.addWidget(l)
        r = QtWidgets.QHBoxLayout(); v.addLayout(r); r.addStretch(1); b = QtWidgets.QPushButton(tr('Supporting information…') if not (n or m) else tr('Save the supporting information anyway')); b.setAutoDefault(False); b.clicked.connect(self.accept); r.addWidget(b)
        b = QtWidgets.QPushButton(tr('Close')); b.clicked.connect(self.reject); r.addWidget(b); theme.register_window(self)


def show(host, parent, open_project):
    d = getattr(parent, '_library_dialog', None)
    if d is None or not d.isVisible():
        d = parent._library_dialog = LibraryDialog(host, parent, open_project)
    d.show(); d.raise_(); d.activateWindow(); return d
