"""
shared_tools.py - the windows the five programs have in common. One identical copy in each, as of project.py.

  UpdateAllDialog   is a newer version of any of the five out
  StyleDialog       one look for every figure of every program, with a preview
  SamplesDialog     every sample in one list: structure, NMR, LC/MS, UV/IR, calculation side by side
  DeckDialog        the figures of a project as a PowerPoint file whose text you can still edit
  HistoryDialog     what was done to this project, and the way back
  SiDialog          the supporting information of a whole paper in one Word file
"""
import base64
import os

from PyQt6 import QtCore, QtGui, QtWidgets

import figure_style as fstyle
import history as hist
import home_window
import numberbox
import project as pj
import project_library
import samples as smp
import shared
import si_paper
import theme
import update_all


def _png(text):
    """A picture kept in a project: base64 text back to bytes."""
    try:
        return base64.b64decode(str(text)) if not isinstance(text, bytes) else text
    except Exception:
        return b''


def _button(text, fn, parent=None):
    b = QtWidgets.QPushButton(text, parent); b.setAutoDefault(False)
    b.clicked.connect(lambda _c=False: fn()); return b


def _row(*items):
    w = QtWidgets.QWidget(); h = QtWidgets.QHBoxLayout(w); h.setContentsMargins(0, 0, 0, 0)
    for p in items:
        if p is None:
            h.addStretch(1)
        elif isinstance(p, str):
            h.addWidget(QtWidgets.QLabel(p))
        elif isinstance(p, tuple):
            h.addWidget(_button(p[0], p[1]))
        else:
            h.addWidget(p)
    return w


def _table(cols):
    t = QtWidgets.QTableWidget(0, len(cols)); t.setHorizontalHeaderLabels(cols)
    t.verticalHeader().setVisible(False); t.setEditTriggers(t.EditTrigger.NoEditTriggers)
    t.horizontalHeader().setStretchLastSection(True); return t


def _fill(t, rows):
    t.setRowCount(len(rows))
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            t.setItem(i, j, QtWidgets.QTableWidgetItem('' if v is None else str(v)))
    t.resizeColumnsToContents()


class Base(QtWidgets.QDialog):
    def __init__(self, win, title, size=(900, 600)):
        super().__init__(win); self.win = win; self.setWindowTitle(title); self.resize(*size)
        self.v = QtWidgets.QVBoxLayout(self)

    def note(self, text=''):
        q = QtWidgets.QLabel(text); q.setWordWrap(True); self.v.addWidget(q); return q

    def finish(self, *extra):
        self.v.addWidget(_row(*(list(extra) + [None, ('Close', self.accept)])))
        home_window.dress(self)                              # the program's theme, where it has one


# -------------------------------------------------------------------------------------------- 19. update them all
class UpdateAllDialog(Base):
    def __init__(self, win, me='', version='', fetch=None):
        super().__init__(win, 'Updates of all the programs', (760, 420))
        self.me, self.version, self.fetch = me, version, fetch
        self.note('This only looks: each program asks its own page on GitHub whether a newer version is published, and the '
                  'button opens that page. Nothing is downloaded and nothing is installed — that stays your decision. The '
                  'version you have is the one that program last recorded when it ran, so a program that has never run here '
                  'says so. A private repository answers only to someone signed in, and then the line says that instead of a '
                  'version.')
        self.t = _table(['Program', 'You have', 'Published', 'What it means'])
        self.t.itemDoubleClicked.connect(lambda *_: self.open_page())
        self.v.addWidget(self.t, 1)
        self.say = self.note('')
        self.rows = []
        self.finish(('Look again', self.look), ('Open the page of the chosen one', self.open_page))
        QtCore.QTimer.singleShot(0, self.look)

    def look(self):
        QtWidgets.QApplication.setOverrideCursor(QtCore.Qt.CursorShape.WaitCursor)
        try:
            here = (self.me, self.version) if self.me and self.version else None
            self.rows = update_all.look(fetch=self.fetch, here=here)
        finally:
            QtWidgets.QApplication.restoreOverrideCursor()
        _fill(self.t, [[r['program'], r['installed'] or '—', (r['latest'] or '—').lstrip('vV'), r['says']] for r in self.rows])
        for i, r in enumerate(self.rows):
            if r['state'] == 'newer':
                for j in range(4):
                    self.t.item(i, j).setForeground(QtGui.QBrush(QtGui.QColor('#B3261E')))
        self.say.setText(update_all.summary(self.rows))

    def open_page(self):
        i = self.t.currentRow()
        if 0 <= i < len(self.rows):
            QtGui.QDesktopServices.openUrl(QtCore.QUrl(self.rows[i]['url']))


# -------------------------------------------------------------------------------------------- 21. one figure style
class StyleDialog(Base):
    def __init__(self, win):
        super().__init__(win, 'The look of every figure', (840, 620))
        self.note('One setting for all the programs: a journal wants one column and small text, a talk wants large text and '
                  'thick lines. It reaches the figures that are drawn again when they are saved - Export figure in Spinora, '
                  'Figure for publication in Xpectra. A figure saved straight from a window keeps that window\'s own look, '
                  'and so do the screen and the pictures already kept in a project, which the slides and the paper SI use '
                  'as they are.')
        d = fstyle.style()
        self.preset = QtWidgets.QComboBox(); self.preset.addItems(list(fstyle.PRESETS))
        self.preset.setCurrentText(d['preset'] if d['preset'] in fstyle.PRESETS else 'Journal')
        self.preset.currentTextChanged.connect(self.take_preset)
        self.font = QtWidgets.QFontComboBox(); self.font.setCurrentFont(QtGui.QFont(d['font']))
        self.size = self._spin(4, 60, d['size'], ' pt text'); self.line = self._spin(0.2, 8, d['line'], ' pt lines')
        self.wide = self._spin(2, 60, d['width_cm'], ' cm wide'); self.high = self._spin(2, 60, d['height_cm'], ' cm high')
        self.dpi = QtWidgets.QSpinBox(); self.dpi.setRange(72, 2400); self.dpi.setValue(int(d['dpi'])); self.dpi.setSuffix(' dpi')
        self.grid = QtWidgets.QCheckBox('grid'); self.grid.setChecked(bool(d['grid']))
        self.box = QtWidgets.QCheckBox('box all round'); self.box.setChecked(bool(d['top_right_box']))
        self.bold = QtWidgets.QCheckBox('bold axis labels'); self.bold.setChecked(bool(d['bold_labels']))
        self.frame = QtWidgets.QCheckBox('frame round the legend'); self.frame.setChecked(bool(d['legend_frame']))
        self.v.addWidget(_row('Preset', self.preset, 'Font', self.font, self.size, self.line, None))
        self.v.addWidget(_row(self.wide, self.high, self.dpi, self.grid, self.box, self.bold, self.frame, None))
        from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
        from matplotlib.figure import Figure
        self.canvas = FigureCanvasQTAgg(Figure(figsize=(6, 3.4), layout='constrained')); self.v.addWidget(self.canvas, 1)
        self.say = self.note('')
        for w in (self.font,):
            w.currentFontChanged.connect(lambda *_: self.draw())
        for w in (self.size, self.line, self.wide, self.high):
            w.valueChanged.connect(lambda *_: self.draw())
        self.dpi.valueChanged.connect(lambda *_: self.draw())
        for w in (self.grid, self.box, self.bold, self.frame):
            w.toggled.connect(lambda *_: self.draw())
        self.finish(('Use these everywhere', self.save), ('Back to the built-in look', self.reset))
        self.draw()

    def _spin(self, lo, hi, v, suffix):
        s = numberbox.PointBox(); s.setRange(lo, hi); s.setDecimals(1); s.setValue(float(v))
        s.setSuffix(suffix); s.setKeyboardTracking(False); return s

    def take_preset(self, name):
        d = dict(fstyle.style(), **fstyle.PRESETS.get(name, {}))
        self.size.setValue(d['size']); self.line.setValue(d['line'])
        self.wide.setValue(d['width_cm']); self.high.setValue(d['height_cm']); self.dpi.setValue(int(d['dpi']))
        self.grid.setChecked(bool(d['grid'])); self.box.setChecked(bool(d['top_right_box']))
        self.bold.setChecked(bool(d['bold_labels'])); self.frame.setChecked(bool(d['legend_frame']))
        self.draw()

    def chosen(self):
        return dict(preset=self.preset.currentText(), font=self.font.currentFont().family(), size=self.size.value(),
                    line=self.line.value(), width_cm=self.wide.value(), height_cm=self.high.value(), dpi=int(self.dpi.value()),
                    grid=self.grid.isChecked(), top_right_box=self.box.isChecked(), bold_labels=self.bold.isChecked(),
                    legend_frame=self.frame.isChecked(), ticks_out=True, colours=list(fstyle.COLOURS))

    def draw(self):
        import matplotlib
        import numpy as np
        d = self.chosen()
        f = self.canvas.figure; f.clear()
        rc = getattr(theme, 'mpl_rc', None)
        with matplotlib.rc_context(fstyle.rc(rc() if callable(rc) else None, d)):
            ax = f.add_subplot(111)
            x = np.linspace(0, 10, 200)
            for k in range(3):
                ax.plot(x, np.exp(-((x - 3 - 2 * k) ** 2) / 0.6), label=f'compound {k + 1}')
            ax.set_xlabel('retention time (min)'); ax.set_ylabel('absorbance (mAU)'); ax.legend()
            fstyle.apply(ax, d)
        self.canvas.draw_idle()
        self.say.setText(fstyle.says(d) + '  A figure this size is ' +
                         f'{d["width_cm"] / 2.54 * d["dpi"]:.0f} × {d["height_cm"] / 2.54 * d["dpi"]:.0f} pixels when saved.')

    def save(self):
        fstyle.set_style(self.chosen())
        self.say.setText('Saved. Every program uses this from now on: ' + fstyle.says())

    def reset(self):
        fstyle.set_style(fstyle.BUILT_IN); self.take_preset('Journal')
        self.say.setText('Back to the built-in look.')


# -------------------------------------------------------------------------------------------- 20. every sample
class SamplesDialog(Base):
    def __init__(self, win, folders=(), open_project=None):
        super().__init__(win, 'Samples: everything each one has', (1040, 640))
        self.open_project = open_project
        self.note('One row per project, one column per technique. Double-click a cell to open that file in the program it '
                  'belongs to; double-click the name to open the project here.')
        self.folders = [f for f in folders if f] or [os.path.join(os.path.expanduser('~'), 'Desktop')]
        self.want = {}
        wrow = [QtWidgets.QLabel('Complete means it has:')]
        for t in smp.TECHNIQUES:
            c = QtWidgets.QCheckBox(t); c.setChecked(t in smp.DEFAULT_WANTED); c.toggled.connect(lambda *_: self.draw())
            self.want[t] = c; wrow.append(c)
        self.v.addWidget(_row(*(wrow + [None, ('Choose the folders…', self.choose), ('Look again', self.read)])))
        self.t = _table(['Sample', 'Formula'] + list(smp.TECHNIQUES) + ['Still needed'])
        self.t.itemDoubleClicked.connect(self.go)
        self.v.addWidget(self.t, 1)
        self.say = self.note('')
        self.rows = []
        self.finish(('Save the list as CSV…', self.save))
        QtCore.QTimer.singleShot(0, self.read)

    def wanted(self):
        return tuple(t for t, c in self.want.items() if c.isChecked())

    def choose(self):
        d = QtWidgets.QFileDialog.getExistingDirectory(self, 'Folder of projects', self.folders[0])
        if d:
            self.folders = [d]; self.read()

    def read(self):
        QtWidgets.QApplication.setOverrideCursor(QtCore.Qt.CursorShape.WaitCursor)
        try:
            self.rows = smp.collect(self.folders)
        finally:
            QtWidgets.QApplication.restoreOverrideCursor()
        self.draw()

    def draw(self):
        want = self.wanted()
        out = []
        for r in self.rows:
            cells = [(str(r.count(t)) if r.count(t) else ('yes' if r.has(t) else '')) for t in smp.TECHNIQUES]
            out.append([r.name, r.formula] + cells + [', '.join(smp.missing(r, want))])
        _fill(self.t, out)
        for i, r in enumerate(self.rows):
            if self.t.item(i, 0):
                self.t.item(i, 0).setData(QtCore.Qt.ItemDataRole.UserRole, r.path)
            if smp.missing(r, want):
                self.t.item(i, len(smp.TECHNIQUES) + 2).setForeground(QtGui.QBrush(QtGui.QColor('#B3261E')))
        self.say.setText(smp.summary(self.rows, want))

    def go(self, item):
        i = item.row()
        if not (0 <= i < len(self.rows)):
            return
        r = self.rows[i]
        if item.column() == 0 and self.open_project:
            self.accept(); self.open_project(r.path); return
        names = list(smp.TECHNIQUES)
        j = item.column() - 2
        if not (0 <= j < len(names)):
            return
        files = [f for f in r.cells[names[j]] if not f.startswith('(')]
        if not files:
            self.say.setText('Nothing of that kind is in this project.'); return
        try:
            prog = smp.open_file(files[0], r.path)
            self.say.setText(f'{os.path.basename(files[0])} is opening in {prog or "no program that knows it"}.')
        except (ValueError, OSError) as e:
            self.say.setText(f'That file could not be opened ({e}).')

    def save(self):
        p, _ = QtWidgets.QFileDialog.getSaveFileName(self, 'Save the list', 'samples.csv', 'CSV (*.csv)')
        if p:
            with open(p, 'w', encoding='utf-8-sig', newline='') as fh:
                fh.write(smp.csv_text(self.rows, self.wanted()))
            self.say.setText(f'Saved to {p}')


# -------------------------------------------------------------------------------------------- 22. slides
class DeckDialog(Base):
    def __init__(self, win, project=None, figures=(), me=''):
        """figures: [(title, png bytes, [notes])] the program hands over; the project's own figures are added to them."""
        super().__init__(win, 'Slides (PowerPoint)', (820, 560))
        self.me = me
        self.note('Every title, caption and bullet stays text you can edit in PowerPoint; the curves go in as pictures. '
                  'Choose what goes in, and in which order.')
        self.items = list(figures) + self._from_project(project)
        self.list = QtWidgets.QListWidget(); self.list.setSelectionMode(self.list.SelectionMode.ExtendedSelection)
        for title, _data, _notes in self.items:
            it = QtWidgets.QListWidgetItem(title); it.setCheckState(QtCore.Qt.CheckState.Checked); self.list.addItem(it)
        self.v.addWidget(self.list, 1)
        self.title = QtWidgets.QLineEdit((project.data.get('name') if project else '') or 'Results')
        self.sub = QtWidgets.QLineEdit(me)
        self.wide = QtWidgets.QCheckBox('16:9'); self.wide.setChecked(True)
        self.beside = QtWidgets.QCheckBox('notes beside the figure'); self.beside.setChecked(True)
        self.v.addWidget(_row('Title', self.title, 'Under it', self.sub, self.wide, self.beside, None,
                              ('Up', lambda: self.move(-1)), ('Down', lambda: self.move(1))))
        self.say = self.note(f'{len(self.items)} figures to choose from.' if self.items else
                            'This project has no figures in it yet, and the program handed none over: a deck would have only its title slide.')
        self.finish(('Save as .pptx…', self.save))

    def _from_project(self, project):
        out = []
        if project is None:
            return out
        d = project.data
        s = d.get('structure') or {}
        if s.get('png'):
            out.append((f"Structure of {d.get('name') or 'the compound'}", _png(s['png']), []))
        for r in d.get('results', []):
            if r.get('png'):
                notes = [x for x in [str(r.get('line') or '').strip()] if x]
                out.append((f"{r.get('kind', 'Data')} — {r.get('program', '')}", _png(r['png']), notes))
        return out

    def move(self, by):
        i = self.list.currentRow()
        j = i + by
        if 0 <= i < len(self.items) and 0 <= j < len(self.items):
            self.items[i], self.items[j] = self.items[j], self.items[i]
            it = self.list.takeItem(i); self.list.insertItem(j, it); self.list.setCurrentRow(j)

    def chosen(self):
        return [self.items[i] for i in range(self.list.count())
                if self.list.item(i).checkState() == QtCore.Qt.CheckState.Checked]

    def save(self):
        import pptx_out
        p, _ = QtWidgets.QFileDialog.getSaveFileName(self, 'Save the slides', (self.title.text() or 'slides') + '.pptx',
                                                     'PowerPoint (*.pptx)')
        if not p:
            return
        deck = pptx_out.Deck(self.title.text(), wide=self.wide.isChecked())
        deck.title_slide(self.title.text() or 'Results', self.sub.text())
        for title, png, notes in self.chosen():
            try:
                deck.picture(title, png, list(notes), beside=self.beside.isChecked())
            except ValueError as e:
                self.say.setText(f'{title}: {e}'); return
        deck.save(p, self.me or 'Khemeia')
        self.say.setText(f'{len(self.chosen()) + 1} slides written to {p}. Open it in PowerPoint and edit the text as you like.')


# -------------------------------------------------------------------------------------------- 23. history
class HistoryDialog(Base):
    def __init__(self, win, project, me='', after_restore=None):
        super().__init__(win, 'What was done to this project', (860, 520))
        self.project, self.me, self.after = project, me, after_restore
        self.note('Every program writes here what it added to the project, and who was logged in at the time. The lines '
                  'marked "can be gone back to" keep the whole project as it was then; going back keeps the state now '
                  'as well, so it can be undone.')
        self.t = _table(['When', 'Who', 'Program', 'What', 'Detail', ''])
        self.v.addWidget(self.t, 1)
        self.say = self.note('')
        self.signed = self.note('')
        self.finish(('Keep a point to come back to…', self.add_point), ('Go back to the chosen point', self.back),
                    ('Sign off…', self.sign_off))
        self.draw()

    def draw(self):
        rows = hist.entries(self.project)
        _fill(self.t, [[hist.when(r), r.get('who', ''), r.get('program', ''),
                        r.get('what', '') + (f" as {r['role']}" if r.get('role') else ''),
                        r.get('detail', ''),
                        'can be gone back to' if r.get('snapshot') is not None else
                        'sign-off' if r.get('kind') == 'signature' else ''] for r in rows])
        self.say.setText(f'{len(rows)} lines, {len(hist.points(self.project))} of them points to come back to.'
                         if rows else 'Nothing has been done to this project yet.')
        how, last = hist.state(self.project)
        if last is None:
            self.signed.setText('Nobody has signed this project off.')
        else:
            who = last.get('who', '') + (f" as {last['role']}" if last.get('role') else '')
            self.signed.setText(f'{how.capitalize()}: {who}, {hist.when(last)}.'
                                + (' Something in the project has changed since then.'
                                   if how.startswith('changed') else ''))

    def sign_off(self):
        """Put a sign-off in the trail: who is signing, in what role, and why.

        It records a review; it is not the electronic signature a regulated lab's rules ask for, and it does not lock
        the project. The dialog says so, because somebody will one day be asked whether it does.
        """
        d = QtWidgets.QDialog(self); d.setWindowTitle('Sign off')
        v = QtWidgets.QVBoxLayout(d)
        head = QtWidgets.QLabel(f'Signing as <b>{hist.whoami() or "this account"}</b>, the account logged in on this '
                                'machine. This writes a line in the trail and keeps a fingerprint of the project as it '
                                'stands, so a later change shows up. It does not lock the project, asks for no '
                                'password, and is a record of your review rather than a legal signature.')
        head.setWordWrap(True); v.addWidget(head)
        role = QtWidgets.QLineEdit(); role.setPlaceholderText('In what role (analyst, reviewer, supervisor…)')
        why = QtWidgets.QLineEdit(); why.setPlaceholderText('Why, in a few words (optional)')
        v.addWidget(role); v.addWidget(why)
        bb = QtWidgets.QDialogButtonBox(QtWidgets.QDialogButtonBox.StandardButton.Ok
                                        | QtWidgets.QDialogButtonBox.StandardButton.Cancel)
        bb.accepted.connect(d.accept); bb.rejected.connect(d.reject); v.addWidget(bb)
        home_window.dress(d)
        if d.exec() != QtWidgets.QDialog.DialogCode.Accepted:
            return
        hist.sign(self.project, role.text().strip(), why.text().strip(), self.me)
        self.draw()

    def add_point(self):
        text, ok = QtWidgets.QInputDialog.getText(self, 'A point to come back to', 'What is this point?')
        if ok:
            hist.snapshot(self.project, text or 'A point to come back to', self.me)
            self.draw()

    def back(self):
        rows = hist.entries(self.project)
        i = self.t.currentRow()
        if not (0 <= i < len(rows)) or rows[i].get('snapshot') is None:
            self.say.setText('Choose a line marked "can be gone back to".'); return
        if QtWidgets.QMessageBox.question(self, 'Go back', f"Go back to \"{rows[i].get('what', '')}\"? The project as it is "
                                          'now is kept as a point of its own, so this can be undone.') \
                != QtWidgets.QMessageBox.StandardButton.Yes:
            return
        index = len([r for r in hist.entries(self.project, newest_first=False)]) - 1 - i
        hist.restore(self.project, index, self.me)
        self.draw()
        if self.after:
            self.after()


# -------------------------------------------------------------------------------------------- 25. find in a project
WHERE = {'name': 'Name', 'notes': 'Notes', 'structure': 'Structure', 'files': 'File',
         'results': 'Result', 'history': 'History'}


class FindDialog(Base):
    """Find a word anywhere in this project - and, when asked, in every project in the library.

    A project collects a great deal that is written once: the note on a file, the line a program left behind, what
    somebody wrote in the history months ago. Without this, answering "where did I see that" means opening every tab
    of every project. The open project is searched as you type; the library only when asked, because that reads every
    .khm on the disk.
    """

    def __init__(self, win, project=None, folders=(), open_project=None, me=''):
        super().__init__(win, 'Find in projects', (900, 560))
        self.project, self.folders, self.open_project, self.me = project, list(folders), open_project, me
        here = self._name_of(project) if project is not None else ''
        self.note('Type a word or a number. Every word has to be there, in any order: "purity 254" finds a line that '
                  'has both.' + (f' The project last worked on, {here}, is searched as you type.' if here else
                                 ' No project has been opened yet, so this looks through the library.'))
        self.box = QtWidgets.QLineEdit(); self.box.setPlaceholderText('What to look for')
        self.box.textChanged.connect(self._later)
        self.everywhere = QtWidgets.QCheckBox('In every project in the library')
        self.everywhere.setToolTip('Reads every project file below the library folders, so it takes a moment')
        self.everywhere.stateChanged.connect(self.look)
        self.v.addWidget(_row(self.box, self.everywhere))
        self.t = _table(['Project', 'Where', 'What', 'Detail'])
        self.t.cellDoubleClicked.connect(self._open_row)
        self.v.addWidget(self.t, 1)
        self.say = self.note('')
        self.hits = []
        if project is None:                                  # otherwise the box would have nothing at all to look in
            self.everywhere.setChecked(True)
        self._timer = QtCore.QTimer(self); self._timer.setSingleShot(True); self._timer.timeout.connect(self.look)
        self.finish(('Open the project of the chosen line', self._open_chosen))
        self.box.setFocus()

    def _later(self):
        self._timer.start(250)                               # typing should not read the disk on every letter

    def _name_of(self, project):
        return (project.data.get('name') or os.path.basename(getattr(project, 'path', '') or '') or 'This project')

    def look(self):
        text = self.box.text().strip()
        self.hits = []
        if not text:
            _fill(self.t, []); self.say.setText(''); return
        if self.project is not None:
            here = self._name_of(self.project)
            self.hits += [(getattr(self.project, 'path', ''), here) + h for h in pj.find(self.project.data, text)]
        read = 0
        if self.everywhere.isChecked() and self.folders:
            QtWidgets.QApplication.setOverrideCursor(QtCore.Qt.CursorShape.WaitCursor)
            try:
                mine = os.path.normcase(os.path.abspath(getattr(self.project, 'path', '') or ''))
                for path in project_library.walk(self.folders):
                    if path is None:                         # walk() pauses between folders so a window can breathe
                        QtWidgets.QApplication.processEvents(); continue
                    if os.path.normcase(os.path.abspath(path)) == mine:
                        continue
                    read += 1
                    name, got = pj.find_in_file(path, text)
                    if got:
                        self.hits += [(path, name) + h for h in got]
            finally:
                QtWidgets.QApplication.restoreOverrideCursor()
        _fill(self.t, [[name, WHERE.get(field, field), what, detail]
                       for _path, name, field, what, detail in self.hits])
        if self.hits:
            self.say.setText(f'{len(self.hits)} in {len({h[0] for h in self.hits})} project(s)'
                             + (f', having read {read} more' if read else '')
                             + '. Double-click a line to open its project.')
        else:
            self.say.setText(f'Nothing matches "{text}"' + (f' in {read} other project(s) either' if read else '')
                             + '.')

    def _open_chosen(self):
        self._open_row(self.t.currentRow(), 0)

    def _open_row(self, row, _col=0):
        if not (0 <= row < len(self.hits)) or not self.open_project:
            return
        path = self.hits[row][0]
        if path and os.path.exists(path):
            self.accept(); self.open_project(path)


def last_project():
    """The project last opened in any of the programs, or None. They all remember it in the same place."""
    import project_dialog as pdlg

    last = str(pdlg.shared().value('last', '') or '')
    if last and os.path.exists(last):
        try:
            return pj.Project.load(last)
        except (OSError, ValueError):
            return None
    return None


def find_dialog(win, open_project=None, me=''):
    """File > Find in projects, the same in every program: the project last worked on, and the library when asked."""
    import library_dialog

    d = FindDialog(win, last_project(), library_dialog.folders(),
                   open_project or getattr(win, 'open_project', None), me)
    return d


# -------------------------------------------------------------------------------------------- 26. your own scripts
def scripts_menu(win, menu, program=''):
    """Fill a Scripts menu and keep it current: one entry per .py file in the program's scripts folder.

    The list is read again every time the menu is opened, so a script written while the program is running is there
    without starting it again.
    """
    def fill():
        import scripts
        menu.clear()
        got = scripts.found(program)
        for path, name in got:
            a = menu.addAction(name)
            a.setToolTip(path)
            a.triggered.connect(lambda _=False, p=path: run_script(win, p, program))
        if not got:
            a = menu.addAction('No scripts yet')
            a.setEnabled(False)
        menu.addSeparator()
        a = menu.addAction('Open the scripts folder…')
        a.triggered.connect(lambda: _open_folder(win, program))
        a = menu.addAction('What a script can do…')
        a.triggered.connect(lambda: _scripts_help(win, program))

    menu.setToolTipsVisible(True)
    menu.aboutToShow.connect(fill)
    fill()
    return menu


def _open_folder(win, program=''):
    import scripts
    d = scripts.make_folder(program)                         # made now, with one example in it the first time
    QtGui.QDesktopServices.openUrl(QtCore.QUrl.fromLocalFile(d))


def _scripts_help(win, program=''):
    import scripts
    QtWidgets.QMessageBox.information(
        win, 'Scripts',
        'A script is an ordinary Python file in\n\n    ' + scripts.folder(program) + '\n\n'
        'Its first line of docstring is the name you see in this menu. While it runs it is given:\n\n'
        '    win        this window, with everything on it\n'
        '    program    the name of this program\n'
        "    project    the project last opened, or None\n"
        "    say        say('...') shows a line\n"
        '    folder     the scripts folder itself\n\n'
        'Scripts run inside the program, so one can do anything the program can. They are yours: nothing is '
        'downloaded, and a project cannot carry one.')


def run_script(win, path, program=''):
    """Run one of your scripts and show whatever it says - or, if it goes wrong, where it went wrong."""
    import scripts

    said = []
    names = scripts.api(win, program, last_project(), said.append)
    QtWidgets.QApplication.setOverrideCursor(QtCore.Qt.CursorShape.WaitCursor)
    try:
        ok, why = scripts.run(path, names)
    finally:
        QtWidgets.QApplication.restoreOverrideCursor()
    name = os.path.basename(path)
    if not ok:
        import logging
        logging.getLogger(__name__).error('the script %s failed:\n%s', path, why)
        box = QtWidgets.QMessageBox(QtWidgets.QMessageBox.Icon.Warning, 'Scripts', f'{name} stopped part of the way.',
                                    QtWidgets.QMessageBox.StandardButton.Close, win)
        box.setDetailedText(why)
        box.exec()
    elif said:
        QtWidgets.QMessageBox.information(win, name, '\n'.join(str(s) for s in said))
    elif win is not None and hasattr(win, 'statusBar'):
        win.statusBar().showMessage(f'{name} finished.', 5000)
    return ok


# -------------------------------------------------------------------------------------------- 24. the paper's SI
class SiDialog(Base):
    def __init__(self, win, projects=(), folders=()):
        super().__init__(win, 'Supporting information for a whole paper', (960, 640))
        self.note('Choose the compounds, in the order of the paper. The file gets a title page, the contents, the general '
                  'methods (a draft, with the instruments left as [ ] for you to fill in), and then every compound, with the '
                  'figures and tables numbered S1, S2 … straight through.')
        self.folders = [f for f in folders if f] or [os.path.join(os.path.expanduser('~'), 'Desktop')]
        self.projects = list(projects)
        self.list = QtWidgets.QListWidget(); self.list.setSelectionMode(self.list.SelectionMode.ExtendedSelection)
        self.v.addWidget(_row(('Add the projects of a folder…', self.add_folder), ('Add a project…', self.add_one),
                              ('Up', lambda: self.move(-1)), ('Down', lambda: self.move(1)), ('Take it out', self.drop), None))
        self.v.addWidget(self.list, 2)
        form = QtWidgets.QFormLayout()
        self.title = QtWidgets.QLineEdit(); self.authors = QtWidgets.QLineEdit(); self.affil = QtWidgets.QLineEdit()
        self.journal = QtWidgets.QLineEdit()
        form.addRow('Title of the paper', self.title); form.addRow('Authors', self.authors)
        form.addRow('Where you work', self.affil); form.addRow('Sent to', self.journal)
        self.v.addLayout(form)
        self.methods = QtWidgets.QTabWidget(); self.boxes = {}
        for k, v in si_paper.METHODS.items():
            b = QtWidgets.QPlainTextEdit(v); self.boxes[k] = b; self.methods.addTab(b, k)
        self.v.addWidget(self.methods, 2)
        self.say = self.note('')
        self.finish(('Write the Word file…', self.save))
        self.draw()

    def draw(self):
        self.list.clear()
        for i, p in enumerate(self.projects, 1):
            self.list.addItem(f"{i}. {p.data.get('name') or os.path.basename(p.path)}")
        figs = sum(f for _n, _name, f in si_paper.contents(self.projects))
        self.say.setText(f'{len(self.projects)} compounds, about {figs} figures.' if self.projects else
                         'No compounds yet: add the projects of your paper.')

    def add_folder(self):
        d = QtWidgets.QFileDialog.getExistingDirectory(self, 'Folder of projects', self.folders[0])
        if not d:
            return
        self.folders = [d]
        self.projects += [r.p for r in smp.collect([d])]
        self.draw()

    def add_one(self):
        p, _ = QtWidgets.QFileDialog.getOpenFileName(self, 'A project', self.folders[0], f'Projects (*{pj.EXT})')
        if p:
            try:
                self.projects.append(pj.Project.load(p))
            except (OSError, ValueError) as e:
                self.say.setText(str(e)); return
            self.draw()

    def move(self, by):
        i = self.list.currentRow(); j = i + by
        if 0 <= i < len(self.projects) and 0 <= j < len(self.projects):
            self.projects[i], self.projects[j] = self.projects[j], self.projects[i]
            self.draw(); self.list.setCurrentRow(j)

    def drop(self):
        for i in sorted((x.row() for x in self.list.selectedIndexes()), reverse=True):
            if 0 <= i < len(self.projects):
                self.projects.pop(i)
        self.draw()

    def info(self):
        return si_paper.Info(title=self.title.text(), authors=self.authors.text(), affiliation=self.affil.text(),
                             journal=self.journal.text(),
                             methods={k: b.toPlainText() for k, b in self.boxes.items()})

    def save(self):
        if not self.projects:
            self.say.setText('Add at least one compound first.'); return
        p, _ = QtWidgets.QFileDialog.getSaveFileName(self, 'Write the supporting information',
                                                     'supporting information.docx', 'Word (*.docx)')
        if not p:
            return
        figures, tables, n = si_paper.write(p, self.projects, self.info())
        self.say.setText(f'{n} compounds, {figures} figures and {tables} tables written to {p}.')
