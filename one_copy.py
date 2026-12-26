"""one_copy.py - one running copy per person: a second file opens in the window that is already there.

Double-clicking three files used to start three whole copies of the program, each loading Qt and its libraries
again, each with its own loading window and its own button on the taskbar. Every other program on Windows hands
the file to the copy that is already open, and this does the same: the first copy listens on a private channel,
and a later one passes its arguments over and stops before it builds anything.

    server = one_copy.start(APP_NAME, lambda args: open_them(args, window))     # None: another copy took the files
    if server is None:
        return 0

Nothing leaves the computer: the channel is a named pipe on Windows and a socket file elsewhere, one per person,
reachable only by them.
"""
import os
import sys

from PyQt6 import QtCore, QtNetwork

WAIT = 2000                                                 # ms; a pipe on the same computer answers at once


def channel(app_name):
    """The name of this person's channel. Two people on one computer keep their own windows."""
    who = os.environ.get('USERNAME') or os.environ.get('USER') or os.environ.get('LOGNAME') or 'anyone'
    return '{}-{}'.format(app_name, who)


def hand_over(app_name, args):
    """Gives the arguments to the copy that is already running; True when one took them."""
    s = QtNetwork.QLocalSocket()
    s.connectToServer(channel(app_name))
    if not s.waitForConnected(WAIT):
        return False
    if sys.platform == 'win32':
        try:                                                 # let the copy that stays come to the front: without this
            import ctypes                                    # Windows keeps its window behind the one asking
            ctypes.windll.user32.AllowSetForegroundWindow(-1)
        except Exception:
            pass
    s.write('\n'.join(args).encode('utf-8'))
    s.flush()
    s.waitForBytesWritten(WAIT)
    s.waitForDisconnected(WAIT)                              # the copy that stays closes it once it has read
    return True


def start(app_name, on_args, args=None):
    """Listens for later copies, or hands this copy's arguments over and gives None.

    on_args(list of arguments) runs in the copy that stays, whenever another one is started. Keep what this
    returns: the channel closes with it.
    """
    if os.environ.get('KHEMEIA_ONE_COPY', '').strip().lower() in ('0', 'off', 'no', 'false'):
        return QtCore.QObject()                              # the tests start the program again and again on purpose
    args = [a for a in (sys.argv[1:] if args is None else args) if not a.startswith('-')]
    if hand_over(app_name, args):
        return None
    name = channel(app_name)
    server = QtNetwork.QLocalServer()
    server.setSocketOptions(QtNetwork.QLocalServer.SocketOption.UserAccessOption)
    if not server.listen(name):
        QtNetwork.QLocalServer.removeServer(name)            # left behind by a copy that was killed
        if not server.listen(name):
            return server                                    # no channel: this copy simply works on its own

    waiting = []                                             # files that come in while the window is still being built
    state = {'ready': False}

    def deliver(got):
        if state['ready']:
            on_args(got)
        else:
            waiting.append(got)                              # the window does not exist yet: hold them

    def release():
        state['ready'] = True
        held, waiting[:] = list(waiting), []
        for got in held:
            on_args(got)

    server.khemeia_release = release

    def arrived():
        conn = server.nextPendingConnection()
        if conn is None:
            return
        data = QtCore.QByteArray()
        while conn.waitForReadyRead(WAIT if data.isEmpty() else 60):
            data.append(conn.readAll())
        data.append(conn.readAll())
        conn.disconnectFromServer()
        conn.deleteLater()
        got = [line for line in bytes(data).decode('utf-8', 'replace').split('\n') if line.strip()]
        deliver(got)
    server.newConnection.connect(arrived)
    return server


def ready(server):
    """Say the window exists: anything that arrived while it was being built is handed over now.

    Selecting three files in Explorer and pressing Enter starts three copies at once, and the first of them is still
    drawing its splash screen when the other two hand their files over. Before this, those files reached a window
    that did not exist yet.
    """
    try:
        server.khemeia_release()
    except Exception:                                        # no channel, or one the tests made: nothing was held
        pass


def to_the_front(window):
    """Brings a window the person cannot see to the front, as Windows expects of the copy that answers."""
    window.setWindowState((window.windowState() & ~QtCore.Qt.WindowState.WindowMinimized)
                          | QtCore.Qt.WindowState.WindowActive)
    window.show()
    window.raise_()
    window.activateWindow()
