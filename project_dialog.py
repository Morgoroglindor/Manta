"""
project_dialog.py - File > Project: the window of a .khm project (project.py), the same in Diakris, Xpectra, Kekulex and Spinora. The program gives
host: an object with name, collect(project) -> [results], structure() -> dict(smiles, formula, png) or None, current_paths() -> [paths] and
open_path(path).
"""
import os

from PyQt6 import QtCore, QtGui, QtWidgets

import project as pj
import theme

Role = QtCore.Qt.ItemDataRole.UserRole
PT = {'Project': 'Projeto', 'Open…': 'Abrir…', 'New…': 'Novo…', 'Name': 'Nome', 'Formula': 'Fórmula', 'Notes': 'Notas', 'Data files': 'Arquivos de dados', 'File': 'Arquivo', 'Program': 'Programa', 'Note': 'Observação',
      'Add files…': 'Adicionar arquivos…', 'Add a folder…': 'Adicionar uma pasta…', 'Add a Manta job…': 'Adicionar um cálculo do Manta…', 'Remove': 'Remover', 'Open': 'Abrir', 'Open with': 'Abrir com',
      'Add the files open here': 'Adicionar os arquivos abertos aqui', 'Results': 'Resultados', 'Kind': 'Tipo', 'Text': 'Texto', 'Add the results of {p}': 'Adicionar os resultados do {p}',
      'Structure from {p}': 'Estrutura do {p}', 'Save the report…': 'Salvar o relatório…', 'Copy the experimental text': 'Copiar o texto experimental', 'Close': 'Fechar',
      'No project is open. Make a new one or open one.': 'Nenhum projeto aberto. Crie um novo ou abra um.', 'New project': 'Novo projeto', 'Open a project': 'Abrir um projeto', 'Projects': 'Projetos',
      'not found': 'não encontrado', 'The file was not found: {f}': 'O arquivo não foi encontrado: {f}', 'Manta jobs, newest first:': 'Cálculos do Manta, do mais novo ao mais antigo:',
      'No Manta jobs were found.': 'Nenhum cálculo do Manta foi encontrado.', 'There is nothing to add: open data in {p} first.': 'Não há nada a adicionar: abra dados no {p} primeiro.',
      'Results added: {n}': 'Resultados adicionados: {n}', 'Files added: {n}': 'Arquivos adicionados: {n}', 'Report saved: {f}': 'Relatório salvo: {f}', 'Copied.': 'Copiado.',
      'All projects…': 'Todos os projetos…', 'What is missing…': 'O que falta…', 'Open this compound in': 'Abrir este composto no', 'Its files of this program: {n}': 'Os arquivos dele neste programa: {n}', 'Its structure': 'A estrutura dele',
      'The project has no file of this program': 'O projeto não tem arquivo deste programa', 'What a journal usually asks for and this project does not have': 'O que uma revista costuma pedir e este projeto não tem',
      'Every project of your folders, searched by name, formula, mass, structure, NMR shifts or UV-vis maximum': 'Todos os projetos das suas pastas, por nome, fórmula, massa, estrutura, deslocamentos de RMN ou máximo de UV-vis',
      'Compound report': 'Relatório do composto', 'Experimental data': 'Dados experimentais', 'Spectra and tables': 'Espectros e tabelas', 'Molar mass': 'Massa molar', 'Exact mass': 'Massa exata',
      'The text can be edited. It goes into the experimental section of the report.': 'O texto pode ser editado. Ele vai para a parte experimental do relatório.',
      'The project could not be saved: {e}': 'O projeto não pôde ser salvo: {e}', 'Double-click a file to open it in its program.': 'Clique duas vezes em um arquivo para abri-lo no programa dele.',
      'Another program changed this project: it was read again.': 'Outro programa alterou este projeto: ele foi lido de novo.', 'Save the report': 'Salvar o relatório', 'Add files': 'Adicionar arquivos', 'Add a folder': 'Adicionar uma pasta',
      'Supporting information…': 'Material suplementar…', 'Supporting information': 'Material suplementar', 'This compound': 'Este composto', 'Several projects in one document…': 'Vários projetos em um documento…',
      'Choose the projects': 'Escolha os projetos', 'Save the supporting information': 'Salvar o material suplementar', 'Compound': 'Composto', 'Figure': 'Figura', 'Table': 'Tabela', 'of': 'de', 'values': 'valores',
      '{k} spectrum': 'Espectro de {k}', 'Chromatogram': 'Cromatograma', 'High-resolution mass spectrum': 'Espectro de massas de alta resolução', 'Mass spectrum': 'Espectro de massas', 'IR spectrum': 'Espectro de IV',
      'UV-vis spectrum': 'Espectro de UV-vis', 'Fluorescence spectrum': 'Espectro de fluorescência', 'Synthesis': 'Síntese', 'Purity': 'Pureza', 'Calculation': 'Cálculo', 'Data': 'Dados',
      'A Word document with the structure, the characterisation data and numbered figures': 'Um documento do Word com a estrutura, os dados de caracterização e figuras numeradas',
      'Supporting information saved, figures: {n}, tables: {t}. {f}': 'Material suplementar salvo, figuras: {n}, tabelas: {t}. {f}'}


def tr(text):
    return PT.get(text, text) if str(theme.settings().value('language', 'en')) == 'pt' else text


def shared():
    """The project last open, the same for the four programs."""
    return QtCore.QSettings('Khemeia', 'Projects')


def document(project):
    """The compound report as a QTextDocument with its pictures."""
    images = {}; body = pj.report_html(project, tr, images); doc = QtGui.QTextDocument(); f = QtGui.QFont('Segoe UI'); f.setPointSizeF(10); doc.setDefaultFont(f)
    for n, data in images.items():
        img = QtGui.QImage.fromData(data)
        if not img.isNull():
            doc.addResource(QtGui.QTextDocument.ResourceType.ImageResource, QtCore.QUrl(n), img)
    doc.setHtml(body); return doc


def write_report(project, path):
    """.pdf, .odt (Word opens it) or .html."""
    ext = os.path.splitext(path)[1].lower()
    if ext == '.html':
        images = {}; body = pj.report_html(project, tr, images)
        for n, data in images.items():
            body = body.replace(f"src='{n}'", f"src='data:image/png;base64,{pj.png_text(data)}'")
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write('<!DOCTYPE html><meta charset="utf-8">' + body)
        return
    doc = document(project)
    if ext == '.odt':
        w = QtGui.QTextDocumentWriter(path); w.setFormat(b'odf')
        if not w.write(doc):
            raise OSError(f'could not write {path}')
        return
    w = QtGui.QPdfWriter(path); w.setPageSize(QtGui.QPageSize(QtGui.QPageSize.PageSizeId.A4)); w.setPageMargins(QtCore.QMarginsF(3, 3, 3, 3), QtGui.QPageLayout.Unit.Millimeter); w.setResolution(300)   # Qt's own page margin is 20 mm more
    doc.setPageSize(QtCore.QSizeF(0, 0)); doc.print(w)
    if not os.path.isfile(path) or not os.path.getsize(path):
        raise OSError(f'could not write {path}')


class ProjectDialog(QtWidgets.QDialog):
    def __init__(self, host, parent=None, path=''):
        super().__init__(parent); self.host = host; self.p = None; self._busy = False; self.resize(980, 720); v = QtWidgets.QVBoxLayout(self); self.b = {}
        self.setWindowFlag(QtCore.Qt.WindowType.WindowMaximizeButtonHint, True)

        def button(row, key, text, fn, needs=True):
            b = QtWidgets.QPushButton(text); b.setAutoDefault(False); b.clicked.connect(lambda _c=False: fn()); row.addWidget(b); self.b[key] = (b, needs); return b
        r = QtWidgets.QHBoxLayout(); v.addLayout(r); button(r, 'new', tr('New…'), self.new, False); button(r, 'open', tr('Open…'), self.open, False); button(r, 'library', tr('All projects…'), self.library, False).setToolTip(tr('Every project of your folders, searched by name, formula, mass, structure, NMR shifts or UV-vis maximum')); self.where = QtWidgets.QLabel(); r.addWidget(self.where, 1)
        self.body = QtWidgets.QWidget(); v.addWidget(self.body, 1); bv = QtWidgets.QVBoxLayout(self.body); bv.setContentsMargins(0, 0, 0, 0)
        top = QtWidgets.QHBoxLayout(); bv.addLayout(top); f = QtWidgets.QFormLayout(); top.addLayout(f, 1)
        self.name, self.formula, self.smiles, self.notes = QtWidgets.QLineEdit(), QtWidgets.QLineEdit(), QtWidgets.QLineEdit(), QtWidgets.QPlainTextEdit(); self.notes.setMaximumHeight(70)
        for l, w in ((tr('Name'), self.name), (tr('Formula'), self.formula), ('SMILES', self.smiles), (tr('Notes'), self.notes)):
            f.addRow(l, w)
        self.mass = QtWidgets.QLabel(); self.mass.setWordWrap(True); f.addRow('', self.mass); side = QtWidgets.QVBoxLayout(); top.addLayout(side)
        self.pic = QtWidgets.QLabel(); self.pic.setFixedSize(240, 150); self.pic.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter); self.pic.setStyleSheet('background: white; border: 1px solid #999'); side.addWidget(self.pic)
        button(side, 'structure', tr('Structure from {p}').format(p=host.name), self.take_structure); sp = QtWidgets.QSplitter(QtCore.Qt.Orientation.Vertical); bv.addWidget(sp, 1)
        r = QtWidgets.QHBoxLayout(); bv.insertLayout(1, r); r.addWidget(QtWidgets.QLabel(tr('Open this compound in')))
        for n in pj.PROGRAMS:
            button(r, 'to' + n, n, lambda n=n: self.hand_over(n))
        r.addStretch(1); box = QtWidgets.QGroupBox(tr('Data files')); sp.addWidget(box); g = QtWidgets.QVBoxLayout(box); self.files = self._table([tr('File'), tr('Program'), tr('Note')]); g.addWidget(self.files); r = QtWidgets.QHBoxLayout(); g.addLayout(r)
        button(r, 'here', tr('Add the files open here'), self.add_current); button(r, 'files', tr('Add files…'), self.add_files); button(r, 'folder', tr('Add a folder…'), self.add_folder)
        button(r, 'manta', tr('Add a Manta job…'), self.add_job); r.addStretch(1); button(r, 'openfile', tr('Open'), self.open_file); button(r, 'delfile', tr('Remove'), self.remove_file)
        self.files.setToolTip(tr('Double-click a file to open it in its program.'))
        box = QtWidgets.QGroupBox(tr('Results')); sp.addWidget(box); g = QtWidgets.QVBoxLayout(box); self.results = self._table([tr('Kind'), tr('Program'), tr('Text')]); g.addWidget(self.results); r = QtWidgets.QHBoxLayout(); g.addLayout(r)
        self.results.setToolTip(tr('The text can be edited. It goes into the experimental section of the report.'))
        button(r, 'collect', tr('Add the results of {p}').format(p=host.name), self.collect); r.addStretch(1); button(r, 'delresult', tr('Remove'), self.remove_result); sp.setSizes([250, 250])
        r = QtWidgets.QHBoxLayout(); v.addLayout(r); self.status = QtWidgets.QLabel(); self.status.setWordWrap(True); r.addWidget(self.status, 1)
        button(r, 'check', tr('What is missing…'), self.check).setToolTip(tr('What a journal usually asks for and this project does not have')); button(r, 'copy', tr('Copy the experimental text'), self.copy); m = QtWidgets.QMenu(self); m.addAction(tr('This compound')).triggered.connect(lambda _c=False: self.supporting()); m.addAction(tr('Several projects in one document…')).triggered.connect(lambda _c=False: self.supporting_many())
        si = button(r, 'si', tr('Supporting information…'), lambda: None); si.setMenu(m); si.setToolTip(tr('A Word document with the structure, the characterisation data and numbered figures')); button(r, 'report', tr('Save the report…'), self.report); button(r, 'close', tr('Close'), self.accept, False)
        button(r, 'history', tr('History…'), self.show_history).setToolTip(tr('What was done to this project, and the way back'))
        button(r, 'slides', tr('Slides…'), self.make_slides).setToolTip(tr('The figures of this project as a PowerPoint file whose text you can edit'))
        button(r, 'paper', tr('Paper SI…'), self.paper_si).setToolTip(tr('The supporting information of a whole paper: several compounds in one Word file'))
        for w in (self.name, self.formula, self.smiles):
            w.editingFinished.connect(self.save_fields)
        self._typing = QtCore.QTimer(self, singleShot=True, interval=800, timeout=self.save_fields); self.notes.textChanged.connect(lambda: None if self._busy else self._typing.start())
        self.files.cellDoubleClicked.connect(lambda _r, c: self.open_file() if c < 2 else None); self.files.itemChanged.connect(self._file_edited); self.results.itemChanged.connect(self._result_edited)
        self.files.setContextMenuPolicy(QtCore.Qt.ContextMenuPolicy.CustomContextMenu); self.files.customContextMenuRequested.connect(self._file_menu)
        for key, t in (('delfile', self.files), ('delresult', self.results)):
            t.itemSelectionChanged.connect(self._enable); QtGui.QShortcut(QtGui.QKeySequence.StandardKey.Delete, t, activated=self.b[key][0].click, context=QtCore.Qt.ShortcutContext.WidgetShortcut)
        self._watch = QtCore.QTimer(self, interval=1500, timeout=self.check_disk); self._watch.start(); theme.register_window(self)
        path = path or str(shared().value('last', '') or '')
        if path and os.path.isfile(path):
            self.load(path)
        else:
            self.fill()

    def _table(self, cols):
        t = QtWidgets.QTableWidget(0, len(cols)); t.setHorizontalHeaderLabels(cols); t.verticalHeader().setVisible(False); t.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectionBehavior.SelectRows)
        t.horizontalHeader().setStretchLastSection(True); t.setColumnWidth(0, 330 if len(cols) == 3 and cols[0] == tr('File') else 130); return t

    # ------------------------------------------------------------------------------------------- open and show
    def say(self, text):
        self.status.setText(text)

    def failed(self, e):
        QtWidgets.QMessageBox.warning(self, tr('Project'), str(e))

    def change(self, fn, show=True):
        """fn() writes to the project; False when it could not be written. show=False from a cell being edited: the table must not be
        rebuilt under it."""
        try:
            fn()
            if show:
                self.fill()
            return True
        except (OSError, ValueError) as e:
            self.failed(tr('The project could not be saved: {e}').format(e=e)); return False

    def start_dir(self):
        return self.p.folder if self.p else os.path.dirname(str(shared().value('last', '') or '')) or os.path.expanduser('~/Documents')

    def new(self, path=None):
        self.save_fields()
        if not path:
            path, _ = QtWidgets.QFileDialog.getSaveFileName(self, tr('New project'), self.start_dir(), f"{tr('Projects')} (*{pj.EXT})")
        if not path:
            return
        path = path if path.lower().endswith(pj.EXT) else path + pj.EXT; p = pj.Project(os.path.abspath(path)); p.data['name'] = os.path.splitext(os.path.basename(path))[0]
        try:
            p.save()
        except OSError as e:
            self.failed(e); return
        self.load(path)

    def open(self, path=None):
        self.save_fields()
        if not path:
            path, _ = QtWidgets.QFileDialog.getOpenFileName(self, tr('Open a project'), self.start_dir(), f"{tr('Projects')} (*{pj.EXT})")
        if path:
            self.load(path)

    def load(self, path):
        try:
            self.p = pj.Project.load(path); shared().setValue('last', self.p.path)
        except (OSError, ValueError) as e:
            self.failed(f'{os.path.basename(path)}: {e}')
        else:
            import shared as sh
            sh.remember_project(self.p.path, str(self.p.data.get('name') or ''))   # the home window of every program
        self.fill()

    def check_disk(self):
        if self.p and self.p.changed_on_disk() and not self._typing.isActive() and not self.isActiveWindow():
            try:
                self.p.reload(); self.fill(); self.say(tr('Another program changed this project: it was read again.'))
            except (OSError, ValueError):
                pass                                        # being written: next time

    def fill(self):
        self._busy = True; p = self.p; self.body.setEnabled(p is not None); self.setWindowTitle(tr('Project') + (f" – {p.data['name']}" if p else '')); d = p.data if p else pj.Project().data; s = d['structure']
        self.where.setText(p.path if p else tr('No project is open. Make a new one or open one.'))
        for w, t in ((self.name, d['name']), (self.formula, s.get('formula', '')), (self.smiles, s.get('smiles', ''))):
            w.setText(t)
        if self.notes.toPlainText() != d['notes']:
            self.notes.setPlainText(d['notes'])
        try:
            self.mass.setText('   '.join(f'{tr(n)} {v}' for n, v in pj.masses(s['formula'])) if s.get('formula') else '')
        except ValueError as e:
            self.mass.setText(str(e))
        px = QtGui.QPixmap()
        if s.get('png'):
            px.loadFromData(QtCore.QByteArray.fromBase64(s['png'].encode()))
        self.pic.setPixmap(px.scaled(230, 140, QtCore.Qt.AspectRatioMode.KeepAspectRatio, QtCore.Qt.TransformationMode.SmoothTransformation) if not px.isNull() else px)
        fixed = QtCore.Qt.ItemFlag.ItemIsSelectable | QtCore.Qt.ItemFlag.ItemIsEnabled
        self.files.setRowCount(len(d['files']))
        for i, f in enumerate(d['files']):
            real = p.resolve(f); name = os.path.basename(f['path'].rstrip('/\\'))
            if name.isdigit():                              # a Bruker experiment number says nothing alone
                name = os.path.basename(os.path.dirname(f['path'].rstrip('/\\'))) + ' / ' + name
            for c, t in enumerate((name + ('' if real else f"  ({tr('not found')})"), f.get('program') or pj.OTHER, f.get('note', ''))):
                it = QtWidgets.QTableWidgetItem(t); it.setToolTip(real or f['path'])
                if c < 2:
                    it.setFlags(fixed)
                if not real:
                    it.setForeground(QtGui.QColor(theme.T['err']))
                self.files.setItem(i, c, it)
        rs = p.ordered() if p else []; self.results.setRowCount(len(rs))
        for i, r in enumerate(rs):
            for c, t in enumerate((r.get('kind', ''), r.get('program', ''), r.get('line') or r.get('source', ''))):
                it = QtWidgets.QTableWidgetItem(t); it.setData(Role, (r.get('program'), r.get('kind'), r.get('source'))); it.setToolTip(r.get('source', ''))
                if c < 2:
                    it.setFlags(fixed)
                self.results.setItem(i, c, it)
        self._busy = False; self._enable()

    def _enable(self):
        for b, needs in self.b.values():
            b.setEnabled(self.p is not None or not needs)
        for n in pj.PROGRAMS:
            b = self.b['to' + n][0]; k = len(self._files_of(n)) if self.p else 0; smiles = n == 'Kekulex' and bool(self.p and self.p.data['structure'].get('smiles')); b.setEnabled(bool(k or smiles))
            b.setToolTip(tr('Its files of this program: {n}').format(n=k) if k else tr('Its structure') if smiles else tr('The project has no file of this program'))
        for k, t in (('openfile', self.files), ('delfile', self.files), ('delresult', self.results)):
            self.b[k][0].setEnabled(self.p is not None and bool(t.selectedIndexes()))

    # ------------------------------------------------------------------------------------------- fields
    def save_fields(self):
        if self._busy or not self.p:
            return
        self._typing.stop(); d = self.p.data; s = d['structure']; new = (self.name.text().strip(), self.formula.text().strip(), self.smiles.text().strip(), self.notes.toPlainText())
        if new == (d['name'], s.get('formula', ''), s.get('smiles', ''), d['notes']):
            return

        def go(x):
            x['name'], x['notes'] = new[0], new[3]; t = x['structure']
            if new[2] != t.get('smiles', ''):
                t.pop('png', None)                          # the picture is of the old structure
            t['formula'], t['smiles'] = new[1], new[2]
        self.change(lambda: self.p.update(go))

    def take_structure(self):
        s = self.host.structure()
        if not s:
            self.say(tr('There is nothing to add: open data in {p} first.').format(p=self.host.name)); return
        self.change(lambda: self.p.update(lambda d: d['structure'].update({k: v for k, v in s.items() if v})))

    # ------------------------------------------------------------------------------------------- files
    def _add(self, paths):
        paths = [p for p in paths if p]
        if paths:
            n = []; self.change(lambda: n.append(self.p.add_files(paths))); self.say(tr('Files added: {n}').format(n=n[0] if n else 0))

    def add_current(self):
        ps = [p for p in self.host.current_paths() if p and os.path.exists(p)]
        self._add(ps) if ps else self.say(tr('There is nothing to add: open data in {p} first.').format(p=self.host.name))

    def add_files(self):
        self._add(QtWidgets.QFileDialog.getOpenFileNames(self, tr('Add files'), self.start_dir())[0])

    def add_folder(self):
        self._add([QtWidgets.QFileDialog.getExistingDirectory(self, tr('Add a folder'), self.start_dir())])

    def add_job(self):
        jobs = pj.manta_jobs()
        if not jobs:
            self.say(tr('No Manta jobs were found.')); return
        names = [n for n, _p in jobs]; names = [n if names.count(n) == 1 else f'{n}  ({os.path.basename(p)})' for n, p in jobs]
        n, ok = QtWidgets.QInputDialog.getItem(self, 'Manta', tr('Manta jobs, newest first:'), names, 0, False)
        if ok:
            self._add([jobs[names.index(n)][1]])

    def _row(self, t):
        rows = sorted({i.row() for i in t.selectedIndexes()}); return rows

    def _change_file(self, f, fn, show=True):
        """fn(files, index) on the entry of f in the newest version of the file."""
        def go(d):
            i = next((i for i, x in enumerate(d['files']) if x['path'] == f['path']), None)
            if i is not None:
                fn(d['files'], i)
        self.change(lambda: self.p.update(go), show)

    def remove_file(self):
        for f in [self.p.data['files'][i] for i in self._row(self.files)]:
            self._change_file(f, lambda fs, i: fs.pop(i))

    def _file_edited(self, it):
        if not self._busy and it.column() == 2:
            f, t = self.p.data['files'][it.row()], it.text(); self._change_file(f, lambda fs, i: fs[i].update(note=t), show=False)

    def open_file(self, program=None):
        for i in self._row(self.files)[:8]:
            f = self.p.data['files'][i]; path = self.p.resolve(f); prog = program or f.get('program') or pj.OTHER
            if not path:
                self.say(tr('The file was not found: {f}').format(f=f['path'])); continue
            if os.path.isfile(os.path.join(path, 'job.json')):
                prog = prog if prog in pj.PROGRAMS else 'Xpectra'; path = pj.job_file(path, prog)
            try:
                if prog == self.host.name:
                    self.host.open_path(path)
                elif prog in pj.PROGRAMS:
                    pj.open_with(prog, path); self.say(f'{prog}: {os.path.basename(path)}')
                else:
                    QtGui.QDesktopServices.openUrl(QtCore.QUrl.fromLocalFile(path))
            except (OSError, ValueError) as e:
                self.failed(e)

    def _files_of(self, program):
        """The paths of the project's files that this program opens (a Manta job: its last fitting output)."""
        out = []
        for f in self.p.data['files']:
            path = self.p.resolve(f)
            if path and os.path.isfile(os.path.join(path, 'job.json')):
                q = pj.job_file(path, program) if program in ('Xpectra', 'Kekulex') else ''; out += [q] if q and ('opt' if program == 'Kekulex' else 'tddft') in os.path.basename(q) else []
            elif path and f.get('program') == program:
                out.append(path)
        return out

    def hand_over(self, program, most=8):
        """This compound in another program: its files there, or for Kekulex the structure when no drawing is listed."""
        self.save_fields(); paths = self._files_of(program)[:most]
        try:
            if not paths and program == 'Kekulex':
                paths = [pj.smiles_file(self.p)]
            for i, path in enumerate(paths):
                if program == self.host.name:
                    self.host.open_path(path)
                else:
                    pj.open_with(program, path, self.p.path)
            if program == self.host.name and paths and hasattr(self.host, 'show_compound'):
                self.host.show_compound(self.p)
            self.say(f"{program}: {', '.join(os.path.basename(p) for p in paths)}")
        except (OSError, ValueError) as e:
            self.failed(e)

    def library(self):
        import library_dialog
        self.save_fields(); return library_dialog.show(self.host, self.parent() or self, self.bring)

    def bring(self, path):
        self.open(path); self.show(); self.raise_(); self.activateWindow()

    def check(self):
        import library_dialog
        self.save_fields()
        if library_dialog.CheckDialog(self.p, self).exec():
            self.supporting()

    def _file_menu(self, pos):
        if self._row(self.files):
            m = QtWidgets.QMenu(self); s = m.addMenu(tr('Open with'))
            for n in pj.PROGRAMS:
                s.addAction(n).triggered.connect(lambda _c=False, n=n: self.open_file(n))
            m.addAction(tr('Remove')).triggered.connect(self.remove_file); m.exec(self.files.viewport().mapToGlobal(pos))

    # ------------------------------------------------------------------------------------------- results
    def collect(self):
        QtWidgets.QApplication.setOverrideCursor(QtCore.Qt.CursorShape.WaitCursor)
        try:
            rs = self.host.collect(self.p)
        except Exception as e:                              # whatever is open in the program could be half made
            rs = None; why = e
        finally:
            QtWidgets.QApplication.restoreOverrideCursor()
        if rs is None:
            self.failed(why); return
        if not rs:
            self.say(tr('There is nothing to add: open data in {p} first.').format(p=self.host.name)); return
        if self.change(lambda: self.p.add_results([dict(r, program=self.host.name) for r in rs])):
            self.say(tr('Results added: {n}').format(n=len(rs)))
            import history
            history.note(self.p, tr('Results added'), self.host.name,
                         ', '.join(sorted({str(r.get('kind') or '') for r in rs})))

    def _change_result(self, key, fn, show=True):
        def go(d):
            i = next((i for i, r in enumerate(d['results']) if (r.get('program'), r.get('kind'), r.get('source')) == tuple(key)), None)
            if i is not None:
                fn(d['results'], i)
        self.change(lambda: self.p.update(go), show)

    def remove_result(self):
        for k in [self.results.item(i, 0).data(Role) for i in self._row(self.results)]:
            self._change_result(k, lambda rs, i: rs.pop(i))

    def _result_edited(self, it):
        if not self._busy and it.column() == 2:
            t = it.text(); self._change_result(it.data(Role), lambda rs, i: rs[i].update(line=t), show=False)

    # ------------------------------------------------------------------------------------------- output
    def copy(self):
        QtWidgets.QApplication.clipboard().setText(pj.experimental(self.p)); self.say(tr('Copied.'))

    def report(self, path=None):
        self.save_fields()
        if not path:
            path, flt = QtWidgets.QFileDialog.getSaveFileName(self, tr('Save the report'), os.path.splitext(self.p.path)[0] + '.pdf', 'PDF (*.pdf);;Word / LibreOffice (*.odt);;HTML (*.html)')
            if path and not os.path.splitext(path)[1]:
                path += '.odt' if 'odt' in flt else '.html' if 'html' in flt else '.pdf'
        if path:
            try:
                write_report(self.p, path); self.say(tr('Report saved: {f}').format(f=path))
            except OSError as e:
                self.failed(e)

    def supporting(self, path=None, projects=None):
        """The supporting information of this project (or of these) as a Word document."""
        import project_docx
        self.save_fields(); ps = projects or [self.p]
        if not path:
            path, _ = QtWidgets.QFileDialog.getSaveFileName(self, tr('Save the supporting information'), os.path.splitext(ps[0].path)[0] + ' SI.docx' if len(ps) == 1 else os.path.join(self.start_dir(), tr('Supporting information') + '.docx'), 'Word (*.docx)')
        if path:
            path = path if path.lower().endswith('.docx') else path + '.docx'
            try:
                n, t = project_docx.write(path, ps, tr, 'pt-BR' if tr('Name') != 'Name' else 'en-US'); self.say(tr('Supporting information saved, figures: {n}, tables: {t}. {f}').format(n=n, t=t, f=path))
            except OSError as e:                            # open in Word, most often
                self.failed(e)

    def supporting_many(self, paths=None, path=None):
        self.save_fields(); paths = paths or QtWidgets.QFileDialog.getOpenFileNames(self, tr('Choose the projects'), self.start_dir(), f"{tr('Projects')} (*{pj.EXT})")[0]; ps = []
        for f in paths:
            try:
                ps.append(pj.Project.load(f))
            except (OSError, ValueError) as e:
                self.failed(f'{os.path.basename(f)}: {e}'); return
        if ps:
            self.supporting(path, ps)

    def closeEvent(self, e):
        self.save_fields(); super().closeEvent(e)

    # ------------------------------------------------------------------------------------ the shared windows
    def show_history(self):
        """What was done to this project, and the way back."""
        if not self.p:
            self.say(tr('Open a project first.')); return
        import shared_tools
        shared_tools.HistoryDialog(self, self.p, self.host.name, self.fill).exec()

    def make_slides(self):
        """The figures of this project as a PowerPoint file."""
        import shared_tools
        shared_tools.DeckDialog(self, self.p, (), self.host.name).exec()

    def paper_si(self):
        """Several compounds in one Word file: the supporting information of a paper."""
        import shared_tools
        folders = [os.path.dirname(self.p.path)] if self.p else []
        shared_tools.SiDialog(self, [self.p] if self.p else [], folders).exec()

    def done(self, r):
        self.save_fields(); self._watch.stop(); super().done(r)


def is_project(path):
    return str(path).lower().endswith(pj.EXT)


def show(host, parent, path=''):
    """The project window of a program: one, brought to the front when it is already open."""
    d = getattr(parent, '_project_dialog', None)
    if d is None or not d.isVisible():
        d = parent._project_dialog = ProjectDialog(host, parent, path)
    elif path:
        d.open(path)
    d.show(); d.raise_(); d.activateWindow(); return d
