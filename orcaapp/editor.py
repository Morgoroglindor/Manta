"""editor.py - the ORCA input editor: colours for ! lines, %blocks, end, comments and coordinates; keyword completion
from the manual (simple keywords on a ! line, block names after %, the block's own keywords inside a block); F1 or the
right-click menu looks the word under the cursor up in the manual."""
import re

from PyQt6 import QtCore, QtGui, QtWidgets

from . import theme


def _fmt(colour, bold=False, italic=False):
    f = QtGui.QTextCharFormat()
    f.setForeground(QtGui.QColor(colour))
    if bold:
        f.setFontWeight(QtGui.QFont.Weight.Bold)
    f.setFontItalic(italic)
    return f


#: block names and end, true/false, quoted text, the coordinates line: (on light, on dark)
INPUT_COLOURS = {'block': ('#1F6F5C', '#6FCFB6'), 'switch': ('#6B3FA0', '#C7AAF2'), 'quoted': ('#8A5A00', '#E8B866'),
                 'geometry': ('#7A2E1A', '#F2A68C')}


def rules():
    """The patterns and their look, in the colours of the theme in use (built again after a switch)."""
    c = {k: v[1] if theme.DARK else v[0] for k, v in INPUT_COLOURS.items()}
    return [
        (re.compile(r'^\s*!.*'), _fmt(theme.NAVY_TEXT, bold=True)),
        (re.compile(r'%\w+', re.I), _fmt(c['block'], bold=True)),
        (re.compile(r'^\s*end\b', re.I), _fmt(c['block'], bold=True)),
        (re.compile(r'\b(true|false)\b', re.I), _fmt(c['switch'])),
        (re.compile(r'"[^"]*"'), _fmt(c['quoted'])),
        (re.compile(r'^\s*\*.*'), _fmt(c['geometry'], bold=True)),
        (re.compile(r'#.*'), _fmt(theme.MUTED, italic=True)),
    ]


class Highlighter(QtGui.QSyntaxHighlighter):
    def rehighlight(self):
        self._rules = rules()
        super().rehighlight()

    def highlightBlock(self, text):
        if getattr(self, '_rules', None) is None or getattr(self, '_mode', None) != (theme.MODE, theme.ACCENT):
            self._rules, self._mode = rules(), (theme.MODE, theme.ACCENT)
        for pat, fmt in self._rules:
            for m in pat.finditer(text):
                self.setFormat(m.start(), m.end() - m.start(), fmt)


class InputEditor(QtWidgets.QPlainTextEdit):
    lookup = QtCore.pyqtSignal(str)                         # a word to look up in the manual

    def __init__(self, text='', manual=None):
        super().__init__(text)
        self.manual = manual
        self.setFont(theme.mono_font())
        self.setTabStopDistance(4 * self.fontMetrics().horizontalAdvance(' '))
        self.hl = Highlighter(self.document())
        self.model = QtCore.QStringListModel()
        self.completer = QtWidgets.QCompleter(self.model, self)
        self.completer.setWidget(self)
        self.completer.setCaseSensitivity(QtCore.Qt.CaseSensitivity.CaseInsensitive)
        self.completer.setCompletionMode(QtWidgets.QCompleter.CompletionMode.PopupCompletion)
        self.completer.setMaxVisibleItems(12)
        self.completer.activated.connect(self.insert_completion)
        self.setToolTip('Ctrl+Space: complete a keyword · F1: look the word up in the ORCA manual')

    # -- what can go here ------------------------------------------------------------------------------------------
    def _context(self):
        """('simple' | 'blockname' | 'block:<name>' | '', the word being typed, its start position)."""
        cur = self.textCursor()
        line = cur.block().text()[:cur.positionInBlock()]
        m = re.search(r'([%!]?[\w()/+*\-.,]*)$', line)
        word = m.group(1)
        start = cur.position() - len(word)
        if word.startswith('%'):
            return 'blockname', word[1:], start + 1
        if word.startswith('!'):
            word, start = word[1:], start + 1
        if line.lstrip().startswith('!'):
            return 'simple', word, start
        block = None                                        # the innermost open %block above the cursor
        b = cur.block()
        while b.isValid():
            t = b.text()
            if b == cur.block():
                t = line
            for tok in re.findall(r'%(\w+)|\b(end)\b', t, re.I):
                if tok[0] and block is None and tok[0].lower() != 'maxcore':
                    block = tok[0]
                    break
                if tok[1] and b != cur.block():
                    return '', word, start
            if block:
                return 'block:' + block, word, start
            b = b.previous()
        return '', word, start

    def _choices(self, ctx):
        if not self.manual:
            return []
        if ctx == 'simple':
            return self.manual.simple_keywords()
        if ctx == 'blockname':
            return self.manual.block_names()
        if ctx.startswith('block:'):
            return self.manual.block_keywords(ctx[6:]) + ['end']
        return []

    def show_completions(self, force=False):
        ctx, word, _ = self._context()
        choices = self._choices(ctx)
        if not choices or (not force and len(word) < 2):
            self.completer.popup().hide()
            return
        self.model.setStringList(choices)
        self.completer.setCompletionPrefix(word)
        if self.completer.completionCount() == 0 or (self.completer.completionCount() == 1 and
                                                     self.completer.currentCompletion().lower() == word.lower()):
            self.completer.popup().hide()
            return
        rect = self.cursorRect()
        rect.setWidth(self.completer.popup().sizeHintForColumn(0) +
                      self.completer.popup().verticalScrollBar().sizeHint().width() + 20)
        self.completer.complete(rect)

    def insert_completion(self, text):
        ctx, word, start = self._context()
        cur = self.textCursor()
        cur.setPosition(start)
        cur.setPosition(start + len(word), QtGui.QTextCursor.MoveMode.KeepAnchor)
        cur.insertText(text)
        self.setTextCursor(cur)

    def keyPressEvent(self, e):
        popup = self.completer.popup()
        if popup.isVisible() and e.key() in (QtCore.Qt.Key.Key_Return, QtCore.Qt.Key.Key_Enter, QtCore.Qt.Key.Key_Tab,
                                             QtCore.Qt.Key.Key_Escape):
            e.ignore()                                      # the popup takes these
            return
        if e.key() == QtCore.Qt.Key.Key_Space and e.modifiers() & QtCore.Qt.KeyboardModifier.ControlModifier:
            self.show_completions(force=True)
            return
        if e.key() == QtCore.Qt.Key.Key_F1:
            self.lookup.emit(self.word_here())
            return
        super().keyPressEvent(e)
        if e.text() and (e.text().isalnum() or e.text() in '%-()/'):
            self.show_completions()
        elif popup.isVisible():
            popup.hide()

    def word_here(self):
        cur = self.textCursor()
        if cur.hasSelection():
            return cur.selectedText().strip()
        line, pos = cur.block().text(), cur.positionInBlock()
        for m in re.finditer(r'%?[\w()/+*\-.,]+', line):
            if m.start() <= pos <= m.end():
                return m.group(0).rstrip(',.')
        return ''

    def contextMenuEvent(self, e):
        menu = self.createStandardContextMenu()
        self.setTextCursor(self.cursorForPosition(e.pos())) if not self.textCursor().hasSelection() else None
        w = self.word_here()
        if w:
            menu.insertSeparator(menu.actions()[0])
            act = QtGui.QAction(f'Look up "{w}" in the ORCA manual  (F1)', menu)
            act.triggered.connect(lambda: self.lookup.emit(w))
            menu.insertAction(menu.actions()[0], act)
        menu.exec(e.globalPos())
