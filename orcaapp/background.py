"""background.py - work on another machine without holding the window up, and the two questions a connection can bring: is this server's key
right, and what is the password. A password is kept by the connection, in memory, until Manta closes."""
import threading

from PyQt6 import QtCore, QtWidgets, sip

from . import machines


class _Call(QtCore.QObject):
    over = QtCore.pyqtSignal(object, object)


_running = set()


def background(parent, fn, done=None, failed=None, conn=None, quiet=False):
    """fn() in a thread, then done(result) or failed(message) here. conn: the connection it uses; when that needs a password or does not know
    the server, the user is asked and fn runs again, unless quiet (then failed gets the exception itself)."""
    call = _Call(); _running.add(call)

    def work():
        try:
            r, e = fn(), None
        except Exception as x:
            r, e = None, x
        try:
            call.over.emit(r, e)
        except RuntimeError:                                # Manta closed meanwhile
            pass

    def over(r, e):
        _running.discard(call)
        if parent is not None and sip.isdeleted(parent):
            return
        if e is None:
            if done:
                done(r)
        elif quiet:
            if failed:
                failed(e)
        elif conn is not None and isinstance(e, (machines.UnknownHost, machines.NeedPassword)):
            waiting = conn.__dict__.setdefault('waiting', []); waiting.append((lambda: background(parent, fn, done, failed, conn), failed))
            if len(waiting) == 1:                           # one question, whoever else waits for the answer
                yes = ask(parent, conn, e); conn.waiting = []
                for again, no in waiting:
                    again() if yes else no and no('')
        elif failed:
            failed(message(e))
        else:
            QtWidgets.QMessageBox.warning(parent, 'Manta', message(e))
    call.over.connect(over)
    threading.Thread(target=work, daemon=True).start()


def message(e):
    if isinstance(e, PermissionError):
        return f'No permission: {e.filename or e}'
    return str(e) or type(e).__name__


def ask(parent, conn, e):
    """True when the user answered and it is worth trying again."""
    B = QtWidgets.QMessageBox.StandardButton
    if isinstance(e, machines.UnknownHost):
        box = QtWidgets.QMessageBox(QtWidgets.QMessageBox.Icon.Question, 'New server', f'Manta has not connected to {conn.m.host} before.',
                                    B.Yes | B.No, parent)
        box.setInformativeText(f'Its key ({e.key.get_name()}) is\n{e.fingerprint}\n\nCompare it with what the server\'s administrator gives. '
                               'Trust this server from now on?')
        box.setDefaultButton(B.No)
        if box.exec() != B.Yes:
            return False
        conn.trust(e); return True
    text, ok = QtWidgets.QInputDialog.getText(parent, f'Connect to {conn.m.name}', f'{e}\n\nPassword of {conn.m.user}@{conn.m.host}, or of the key '
                                              'file.\nIt is kept until Manta closes and never saved.', QtWidgets.QLineEdit.EchoMode.Password)
    if ok and text:
        conn.password = text
    return bool(ok and text)
