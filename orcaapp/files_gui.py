"""files_gui.py - the files of this computer beside those of a machine: copy by dragging or with the arrows, rename, delete, edit."""
import dataclasses
import os
import posixpath
import stat
import threading
import time

from PyQt6 import QtCore, QtGui, QtWidgets

import win_shell

from . import machines, remote, runner, theme, safe
from .background import background
from .editor import InputEditor
from .machines import Entry, MachineError

MIME = 'application/x-manta-files'
MAX_EDIT = 5 * 2**20


class LocalFiles:
    """This computer, with the same calls as machines.SftpFiles."""
    join, parent, base = staticmethod(os.path.join), staticmethod(os.path.dirname), staticmethod(os.path.basename)

    def home(self):
        return os.path.expanduser('~')

    def list(self, path):
        out = []
        with os.scandir(path) as it:
            for e in it:
                try:
                    st = e.stat()
                    if not getattr(st, 'st_file_attributes', 0) & (stat.FILE_ATTRIBUTE_HIDDEN | stat.FILE_ATTRIBUTE_SYSTEM):
                        out.append(Entry(e.name, e.is_dir(), st.st_size, st.st_mtime, e.is_symlink()))
                except OSError:
                    pass
        return out

    def exists(self, path):
        return os.path.lexists(path)

    def read(self, path):
        with open(path, 'rb') as f:
            return f.read()

    def write(self, path, data):
        with open(path + '.manta-tmp', 'wb') as f:
            f.write(data)
        safe.replace(path + '.manta-tmp', path)

    def mkdir(self, path):
        os.mkdir(path)

    def rename(self, a, b):
        if os.path.lexists(b) and os.path.normcase(a) != os.path.normcase(b):
            raise MachineError(f'{os.path.basename(b)} is there already.')
        os.rename(a, b)

    def remove(self, path):
        if not QtCore.QFile.moveToTrash(path)[0]:
            raise MachineError(f'{path} could not be moved to the Recycle Bin.')

    def close(self):
        pass


def size_text(n):
    for unit in ('B', 'KB', 'MB', 'GB'):
        if n < 1024 or unit == 'GB':
            return f'{n:.0f} {unit}' if unit == 'B' or n >= 100 else f'{n:.1f} {unit}'
        n /= 1024


class Cancelled(Exception):
    pass


def transfer(src, dst, items, folder, tell, cancelled):
    """Copies items [(path, Entry)] of src into a folder of dst. tell(name, done, total); links to folders are left out. Returns the count."""
    count, local = 0, isinstance(src, LocalFiles)

    def one(path, e, to):
        nonlocal count
        if cancelled():
            raise Cancelled
        name = e.name
        if not local and os.name == 'nt' and (any(ch in name for ch in '<>:"/\\|?*') or name.endswith(('.', ' '))):
            raise MachineError(f'Windows does not allow the name "{name}". Rename it on the machine first.')
        target = (dst.join if hasattr(dst, 'join') else posixpath.join)(to, name)
        if e.folder:
            if e.link:
                return
            if not dst.exists(target):
                dst.mkdir(target)
            for x in src.list(path):
                one((src.join if hasattr(src, 'join') else posixpath.join)(path, x.name), x, target)
            return

        def progress(done, total):
            if cancelled():
                raise Cancelled
            tell(name, done, total)
        if local:
            part = target + '.manta-tmp'
            try:
                dst.put(path, part, progress); dst.replace(part, target)
            except BaseException:
                try:
                    dst.drop(part)
                except Exception:
                    pass
                raise
        else:
            part = target + '.manta-tmp'
            try:
                src.get(path, part, progress); safe.replace(part, target); os.utime(target, (time.time(), e.mtime or time.time()))
            finally:
                if os.path.exists(part):
                    os.remove(part)
        count += 1
    for path, e in items:
        one(path, e, folder)
    return count


class Tree(QtWidgets.QTreeWidget):
    def __init__(self, pane):
        super().__init__(); self.pane = pane; self.setHeaderLabels(['Name', 'Size', 'Changed']); self.setRootIsDecorated(False); self.setUniformRowHeights(True)
        self.setSelectionMode(self.SelectionMode.ExtendedSelection); self.setDragEnabled(True); self.setAcceptDrops(True); self.setSortingEnabled(True); self.sortByColumn(0, QtCore.Qt.SortOrder.AscendingOrder)
        self.header().setStretchLastSection(False); self.header().setSectionResizeMode(0, QtWidgets.QHeaderView.ResizeMode.Stretch); self.setContextMenuPolicy(QtCore.Qt.ContextMenuPolicy.CustomContextMenu)
        self.setColumnWidth(1, 100); self.header().setSectionResizeMode(2, QtWidgets.QHeaderView.ResizeMode.ResizeToContents); self.setEditTriggers(self.EditTrigger.NoEditTriggers)

    def startDrag(self, actions):
        if self.pane.selected():
            d = QtGui.QDrag(self); m = QtCore.QMimeData(); m.setData(MIME, self.pane.side.encode())
            if self.pane.side == 'here':
                m.setUrls([QtCore.QUrl.fromLocalFile(p) for p, _ in self.pane.selected()])
            d.setMimeData(m); d.exec(QtCore.Qt.DropAction.CopyAction)

    def ok(self, e):
        m = e.mimeData(); side = bytes(m.data(MIME)).decode() if m.hasFormat(MIME) else ''
        return side != self.pane.side if side else m.hasUrls()

    def dragEnterEvent(self, e):
        e.acceptProposedAction() if self.ok(e) else e.ignore()
    dragMoveEvent = dragEnterEvent

    def dropEvent(self, e):
        if not self.ok(e):
            e.ignore(); return
        e.setDropAction(QtCore.Qt.DropAction.CopyAction); e.accept(); it = self.itemAt(e.position().toPoint()); entry = it.data(0, QtCore.Qt.ItemDataRole.UserRole) if it else None
        folder = self.pane.join(self.pane.path, entry.name) if entry and entry.folder else self.pane.path
        if e.mimeData().hasFormat(MIME):
            self.pane.page.copy(self.pane.other, folder)
        else:
            self.pane.page.copy_urls([u.toLocalFile() for u in e.mimeData().urls() if u.isLocalFile()], self.pane, folder)

    def keyPressEvent(self, e):
        K = QtCore.Qt.Key; p = self.pane
        {K.Key_Delete: p.delete, K.Key_F2: p.rename, K.Key_F5: p.reload, K.Key_Backspace: p.up, K.Key_Return: p.open_item, K.Key_Enter: p.open_item}.get(e.key(), lambda: QtWidgets.QTreeWidget.keyPressEvent(self, e))()


class Item(QtWidgets.QTreeWidgetItem):
    def __lt__(self, o):                                    # folders first, whichever way it is sorted
        a, b = (x.data(0, QtCore.Qt.ItemDataRole.UserRole) for x in (self, o)); t = self.treeWidget(); c = t.sortColumn()
        if a.folder != b.folder:
            return a.folder == (t.header().sortIndicatorOrder() == QtCore.Qt.SortOrder.AscendingOrder)
        return (a.name.lower() < b.name.lower()) if c == 0 else (a.size < b.size) if c == 1 else a.mtime < b.mtime


class Pane(QtWidgets.QWidget):
    def __init__(self, page, side):
        super().__init__(); self.page, self.side, self.fs, self.conn, self.path, self.lock = page, side, None, None, '', threading.Lock()
        self.where = QtWidgets.QLineEdit(); self.where.returnPressed.connect(lambda: self.go(self.where.text().strip())); self.tree = Tree(self); self.note = QtWidgets.QLabel(); self.note.setObjectName('muted'); self.note.setWordWrap(True)
        st = self.style(); SP = QtWidgets.QStyle.StandardPixmap; self.icons = st.standardIcon(SP.SP_DirIcon), st.standardIcon(SP.SP_FileIcon); row = QtWidgets.QHBoxLayout()
        for icon, tip, f in ((SP.SP_ArrowUp, 'Folder above (Backspace)', self.up), (SP.SP_DirHomeIcon, 'Home folder', lambda: self.go('')), (SP.SP_BrowserReload, 'Read again (F5)', self.reload)):
            b = QtWidgets.QToolButton(); b.setIcon(st.standardIcon(icon)); b.setToolTip(tip); b.setAutoRaise(True); b.clicked.connect(lambda _=False, f=f: f()); row.addWidget(b)
        row.addWidget(self.where, 1); self.head = QtWidgets.QHBoxLayout(); lay = QtWidgets.QVBoxLayout(self); lay.setContentsMargins(0, 0, 0, 0); lay.addLayout(self.head); lay.addLayout(row); lay.addWidget(self.tree, 1); lay.addWidget(self.note)
        self.tree.itemDoubleClicked.connect(lambda *_: self.open_item()); self.tree.customContextMenuRequested.connect(self.menu); self.tree.itemSelectionChanged.connect(self.count)

    @property
    def other(self):
        return self.page.there if self.side == 'here' else self.page.here

    def join(self, a, b):
        return os.path.join(a, b) if self.side == 'here' else posixpath.join(a, b)

    def locked(self, f):
        """One thing at a time on this pane's connection."""
        def g():
            with self.lock:
                return f()
        return g

    def run(self, f, done=None, failed=None):
        background(self, self.locked(f), done, failed, conn=self.conn)

    def set_files(self, fs, conn=None):
        self.fs, self.conn, self.path = fs, conn, ''; self.tree.clear(); self.where.clear()
        if fs:
            self.go('')

    def go(self, path):
        fs = self.fs
        if fs is None:
            return
        self.note.setText('Reading…')

        def work():
            p = path or fs.home()
            if p.startswith('~'):
                p = fs.home() + p[1:]
            p = os.path.abspath(p) if self.side == 'here' else posixpath.normpath(p if p.startswith('/') else posixpath.join(self.path or '/', p)); return p, fs.list(p)

        def done(r):
            if fs is not self.fs:
                return
            self.path = r[0]; self.where.setText(r[0]); self.tree.setSortingEnabled(False); self.tree.clear()
            for e in r[1]:
                it = Item([e.name, '' if e.folder else size_text(e.size), time.strftime('%Y-%m-%d %H:%M', time.localtime(e.mtime)) if e.mtime else '']); it.setData(0, QtCore.Qt.ItemDataRole.UserRole, e)
                it.setIcon(0, self.icons[0 if e.folder else 1]); it.setTextAlignment(1, QtCore.Qt.AlignmentFlag.AlignRight | QtCore.Qt.AlignmentFlag.AlignVCenter); it.setToolTip(0, e.name); self.tree.addTopLevelItem(it)
            self.tree.setSortingEnabled(True); self.count()

        def failed(t):
            if fs is self.fs:
                self.note.setText(t or 'Not connected. Press the reload button to try again.'); self.where.setText(self.path)
        self.run(work, done, failed)

    def reload(self):
        self.go(self.path)

    def up(self):
        if self.path:
            self.go(os.path.dirname(self.path) if self.side == 'here' else posixpath.dirname(self.path))

    def selected(self):
        return [(self.join(self.path, e.name), e) for e in (it.data(0, QtCore.Qt.ItemDataRole.UserRole) for it in self.tree.selectedItems())]

    def count(self):
        s = self.selected(); n = self.tree.topLevelItemCount(); self.note.setText(f'{len(s)} of {n} selected, {size_text(sum(e.size for _, e in s if not e.folder))}' if s else f'{n} items' if n else 'This folder is empty.')

    def menu(self, pos):
        s = self.selected(); m = QtWidgets.QMenu(self)
        if len(s) == 1:
            m.addAction('Open' if s[0][1].folder else 'Edit', self.open_item)
        if s:
            m.addAction(f'Copy to {self.other_name()}', lambda: self.page.copy(self, self.other.path)).setEnabled(bool(self.other.path)); m.addSeparator()
        if len(s) == 1:
            m.addAction('Rename…', self.rename)
        if s:
            m.addAction('Delete…', self.delete); m.addSeparator()
        m.addAction('New folder…', self.new_folder); m.addAction('New input file…', self.new_file); m.addAction('Open a terminal here', lambda: self.page.terminal.emit(self.side, self.path)); m.exec(self.tree.viewport().mapToGlobal(pos))

    def other_name(self):
        return 'this computer' if self.side == 'there' else self.page.combo.currentText() or 'the machine'

    def ask_name(self, title, text=''):
        name, ok = QtWidgets.QInputDialog.getText(self, title, 'Name', text=text); name = name.strip()
        if ok and name and ('/' in name or self.side == 'here' and '\\' in name or name in ('.', '..')):
            QtWidgets.QMessageBox.warning(self, title, 'A name cannot have slashes.'); return ''
        return name if ok else ''

    def new_folder(self):
        if self.path and (name := self.ask_name('New folder')):
            p = self.join(self.path, name); self.run(lambda: self.fs.mkdir(p), lambda _: self.reload(), self.sorry)

    def new_file(self):
        if self.path and (name := self.ask_name('New input file', 'job.inp')):
            p = self.join(self.path, name)
            self.run(lambda: self.fs.exists(p), lambda there: self.sorry(f'{name} is there already.') if there else self.page.edit(self, p, b''), self.sorry)

    def rename(self):
        s = self.selected()
        if len(s) == 1 and not self.live(s, 'renamed') and (name := self.ask_name('Rename', s[0][1].name)) and name != s[0][1].name:
            self.run(lambda: self.fs.rename(s[0][0], self.join(self.path, name)), lambda _: self.reload(), self.sorry)

    def live(self, s, what):
        """Whether a running job is in what is selected: then nothing is done."""
        busy = self.page.live_dirs(self.side); hit = next((p for p, _ in s for d in busy if (d + '/').replace('\\', '/').startswith((p + '/').replace('\\', '/')) or p.replace('\\', '/').startswith((d + '/').replace('\\', '/'))), None)
        if hit:
            QtWidgets.QMessageBox.warning(self, 'A job is running', f'{hit} belongs to a job that is running or waiting, so it is not {what}. Cancel the job first.')
        return bool(hit)

    def delete(self):
        s = self.selected(); B = QtWidgets.QMessageBox.StandardButton
        if not s or self.live(s, 'deleted'):
            return
        what = f'"{s[0][1].name}"' if len(s) == 1 else f'{len(s)} items'; inside = ' and everything in it' if len(s) == 1 and s[0][1].folder else ', folders with everything in them' if any(e.folder for _, e in s) else ''
        box = QtWidgets.QMessageBox(QtWidgets.QMessageBox.Icon.Warning, 'Delete', f'Delete {what}{inside}?', B.Yes | B.No, self); box.setDefaultButton(B.No)
        box.setInformativeText('It goes to the Recycle Bin.' if self.side == 'here' else f'It is deleted from {self.page.combo.currentText()} for good: there is no Recycle Bin there.')
        if box.exec() == B.Yes:
            self.note.setText('Deleting…'); self.run(lambda: [self.fs.remove(p) for p, _ in s], lambda _: self.reload(), lambda t: (self.sorry(t), self.reload()))

    def sorry(self, t):
        if t:
            QtWidgets.QMessageBox.warning(self, 'Files', t)

    def open_item(self):
        s = self.selected()
        if len(s) != 1:
            return
        p, e = s[0]
        if e.folder:
            self.go(p)
        elif e.size > MAX_EDIT:
            self.sorry(f'{e.name} has {size_text(e.size)}: too big to edit here. Copy it to this computer.')
        else:
            self.run(lambda: self.fs.read(p), lambda data: self.page.edit(self, p, data), self.sorry)


class Editor(QtWidgets.QDialog):
    """A text file, saved back where it came from."""

    def __init__(self, pane, path, data, manual=None):
        super().__init__(pane, QtCore.Qt.WindowType.Window); self.pane, self.path, self.data, self.fs, self.conn = pane, path, data, pane.fs, pane.conn; self.crlf = b'\r\n' in data
        try:
            text, self.code = data.decode('utf-8'), 'utf-8'
        except UnicodeDecodeError:
            text, self.code = data.decode('latin-1'), 'latin-1'
        self.resize(860, 720); self.name = path.replace('\\', '/').split('/')[-1]; self.setWindowTitle(f'{self.name}[*] - Manta'); text = text.replace('\r\n', '\n')
        self.edit = InputEditor(text, manual) if self.name.lower().endswith('.inp') else QtWidgets.QPlainTextEdit(text); self.edit.setFont(theme.mono_font()); self.edit.document().modificationChanged.connect(self.setWindowModified)
        self.note = QtWidgets.QLabel(path); self.note.setObjectName('muted'); self.b = QtWidgets.QPushButton('Save'); self.b.setObjectName('primary'); self.b.clicked.connect(lambda: self.save()); QtGui.QShortcut(QtGui.QKeySequence.StandardKey.Save, self, lambda: self.save())
        row = QtWidgets.QHBoxLayout(); row.addWidget(self.note, 1); row.addWidget(self.b); lay = QtWidgets.QVBoxLayout(self); lay.addWidget(self.edit, 1); lay.addLayout(row)

    def save(self, then=None):
        text = self.edit.toPlainText()
        try:
            new = (text.replace('\n', '\r\n') if self.crlf else text).encode(self.code)
        except UnicodeEncodeError:
            new = text.encode('utf-8')
        old = self.data; self.b.setEnabled(False); self.note.setText('Saving…')

        def work(force=False):
            if not force and (self.fs.read(self.path) if self.fs.exists(self.path) else b'') != old:
                return False
            self.fs.write(self.path, new); return True

        def done(ok):
            self.b.setEnabled(True); B = QtWidgets.QMessageBox.StandardButton
            if not ok:
                self.note.setText(self.path)
                if QtWidgets.QMessageBox.question(self, 'Changed meanwhile', f'{self.name} was changed by something else since you opened it. Save yours over it?') == B.Yes:
                    background(self, self.pane.locked(lambda: work(True)), done, failed, conn=self.conn)
                return
            self.data = new; self.edit.document().setModified(self.edit.toPlainText() != text); self.note.setText(f'Saved {self.path}'); self.pane.fs is self.fs and self.pane.reload()
            if then:
                then()

        def failed(t):
            self.b.setEnabled(True); self.note.setText(t or 'Not saved.')
        background(self, self.pane.locked(work), done, failed, conn=self.conn)

    def closeEvent(self, e):
        B = QtWidgets.QMessageBox.StandardButton
        if self.edit.document().isModified():
            a = QtWidgets.QMessageBox.question(self, 'Save', f'Save the changes to {self.name}?', B.Save | B.Discard | B.Cancel)
            if a == B.Save:
                self.save(self.close)
            if a != B.Discard:
                e.ignore(); return
        e.accept(); self.deleteLater()

    def reject(self):
        self.close()


class FilesPage(QtWidgets.QWidget):
    terminal = QtCore.pyqtSignal(str, str)
    told = QtCore.pyqtSignal(str, object, object)

    def __init__(self, get_machines, get_jobs, manual=None):
        super().__init__(); self.get_machines, self.get_jobs, self.manual, self.stop, self.m = get_machines, get_jobs, manual, None, None; self.here, self.there = Pane(self, 'here'), Pane(self, 'there'); lay = QtWidgets.QVBoxLayout(self); lay.setContentsMargins(0, 8, 0, 0)
        self.combo = QtWidgets.QComboBox(); self.combo.setMinimumWidth(220); self.combo.setPlaceholderText('Choose a machine'); self.combo.activated.connect(self.pick); t = QtWidgets.QLabel('This computer'); t.setMinimumHeight(self.combo.sizeHint().height()); self.here.head.addWidget(t); self.there.head.addWidget(self.combo); self.there.head.addStretch(1)
        mid = QtWidgets.QVBoxLayout(); mid.addStretch(1)
        for text, tip, a in (('→', 'Copy to the machine', 'here'), ('←', 'Copy to this computer', 'there')):
            b = QtWidgets.QPushButton(text); b.setFixedWidth(48); b.setToolTip(tip); b.setAccessibleName(tip); b.clicked.connect(lambda _=False, a=a: (p := getattr(self, a)) and self.copy(p, p.other.path)); mid.addWidget(b)
        mid.addStretch(1); row = QtWidgets.QHBoxLayout(); row.addWidget(self.here, 1); row.addLayout(mid); row.addWidget(self.there, 1); lay.addLayout(row, 1)
        self.bar = QtWidgets.QProgressBar(); self.bar.setRange(0, 1000); self.bar.setTextVisible(False); self.bar.setFixedHeight(8); self.label = QtWidgets.QLabel(); self.cancel = QtWidgets.QPushButton('Stop'); self.cancel.clicked.connect(lambda: self.stop and self.stop.set())
        self.foot = QtWidgets.QWidget(); f = QtWidgets.QHBoxLayout(self.foot); f.setContentsMargins(0, 0, 0, 0); f.addWidget(self.label, 1); f.addWidget(self.bar, 1); f.addWidget(self.cancel); lay.addWidget(self.foot); self.foot.hide(); self.told.connect(self.progress); self.first, self.start_in = True, ''

    def showEvent(self, e):
        super().showEvent(e)
        if self.first:
            self.first = False; self.here.fs = LocalFiles(); self.here.go(self.start_in if os.path.isdir(self.start_in) else '')

    def set_machines(self):
        keep = self.combo.currentText(); self.combo.clear(); self.combo.addItems([m.name for m in self.get_machines() if m.kind != 'windows']); self.combo.setCurrentIndex(self.combo.findText(keep))
        if self.combo.currentIndex() < 0:
            self.m = None; self.there.set_files(None); self.there.note.setText('Choose a machine above.' if self.combo.count() else 'Add a machine in File > Machines.')

    def pick(self, *_):
        self.m = next((m for m in self.get_machines() if m.name == self.combo.currentText()), None)
        if self.m:
            c = machines.connect(self.m); self.there.set_files(c.files(), c)

    def show_folder(self, m, path):
        self.combo.setCurrentIndex(self.combo.findText(m.name)); self.m = m; c = machines.connect(m); self.there.fs, self.there.conn = c.files(), c; self.there.go(path)

    def live_dirs(self, side):
        out = []
        for d in self.get_jobs():
            r = remote.read(d)
            if (r['live'] if r else runner.alive(d)):
                out.append(d if side == 'here' else r['dir'] if r and self.m and r['machine'] == self.m.name else None)
        return [d for d in out if d]

    def edit(self, pane, path, data):
        if b'\0' in data[:8000]:
            pane.sorry('This is not a text file.'); return
        w = Editor(pane, path, data, self.manual); w.show(); return w

    def copy(self, pane, folder):
        if pane.selected() and folder:
            self.start(pane, pane.selected(), folder)

    def copy_urls(self, paths, pane, folder):
        """Files dropped from Windows' own windows."""
        fs = LocalFiles(); items = []
        for p in paths:
            p = os.path.normpath(p); st = os.stat(p); items.append((p, Entry(os.path.basename(p), os.path.isdir(p), st.st_size, st.st_mtime)))
        if pane.side == 'here':
            QtWidgets.QMessageBox.information(self, 'Files', 'Drop the files on the machine\'s side. For a copy on this computer use Windows\' own folders.')
        elif items and folder:
            self.start(pane.other, items, folder, fs)

    def start(self, pane, items, folder, src=None):
        if self.stop:
            QtWidgets.QMessageBox.information(self, 'Files', 'A copy is still going on.'); return
        to = pane.other; conn = machines.connect(self.m) if self.m else None; make = lambda side: LocalFiles() if side == 'here' else conn.files(); self.stop = stop = threading.Event(); self.foot.show(); self.label.setText('Copying…'); self.bar.setValue(0); last = [0.0]

        def tell(name, done, total):
            if time.time() - last[0] > 0.1:
                last[0] = time.time(); self.told.emit(name, done, total)

        def look():                                         # its own connections, so the panes stay usable
            fs = make(to.side)
            try:
                return [e.name for _, e in items if fs.exists((os.path.join if to.side == 'here' else posixpath.join)(folder, e.name))]
            finally:
                fs.close()

        def work():
            a, b = src or make(pane.side), make(to.side)
            try:
                return transfer(a, b, items, folder, tell, stop.is_set)
            except Cancelled:
                return -1
            finally:
                a.close(); b.close()

        def end(text):
            self.stop = None; self.foot.hide(); to.path and to.reload()
            win_shell.progress(self.window(), 0, 0)           # the taskbar button goes back to how it was
            win_shell.attention(self.window())                # a copy to a machine takes a while: say when it is over
            if text:
                pane.sorry(text)

        def go(there):
            B = QtWidgets.QMessageBox.StandardButton
            if there and QtWidgets.QMessageBox.question(self, 'Copy', f'{", ".join(there[:5])}{" and more" if len(there) > 5 else ""} {"is" if len(there) == 1 else "are"} there already. Replace? '
                                                        'Folders are merged: only files with the same name are replaced.') != B.Yes:
                end(''); return
            background(self, work, lambda n: end('Stopped. What was copied before stays.' if n < 0 else ''), end, conn=conn)
        background(self, look, go, end, conn=conn)

    def progress(self, name, done, total):
        self.label.setText(f'{name}   {size_text(done)} of {size_text(total)}'); self.bar.setValue(int(1000 * done / total) if total else 0)
        win_shell.progress(self.window(), done, total)       # and on the taskbar button: copying can take a long time
