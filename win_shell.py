"""win_shell.py - the three things Windows expects a program to tell it: how far the work has got, which files were
opened, and that something has finished while the window was behind others.

Everything here does nothing at all on Linux and macOS, and nothing here ever raises: a program must not fall over
because a decoration could not be drawn. Nothing leaves the computer.

    win_shell.progress(window, done, total)     # fills the taskbar button as the work advances
    win_shell.progress(window, 0, 0)            # work finished or stopped: back to a plain button
    win_shell.remember(path)                    # the file joins Recent on the taskbar button's right-click menu
    win_shell.attention(window)                 # the button flashes until the person looks
"""
import os
import sys

NOPROGRESS, INDETERMINATE, NORMAL, ERROR, PAUSED = 0, 1, 2, 4, 8
_taskbar = ['unset']                                        # the Windows object, made once and kept


def _handle(window):
    try:
        return int(window.winId())
    except Exception:
        return 0


def _bar():
    """Windows' taskbar object, or None. Made on the first call and kept; never raises."""
    if _taskbar[0] != 'unset':
        return _taskbar[0]
    _taskbar[0] = None
    if sys.platform != 'win32':
        return None
    try:
        import ctypes
        from ctypes import wintypes

        class GUID(ctypes.Structure):
            _fields_ = [('a', ctypes.c_uint32), ('b', ctypes.c_uint16), ('c', ctypes.c_uint16),
                        ('d', ctypes.c_ubyte * 8)]

        def guid(a, b, c, *d):
            return GUID(a, b, c, (ctypes.c_ubyte * 8)(*d))

        # CLSID_TaskbarList and IID_ITaskbarList3, as Windows names them
        clsid = guid(0x56FDF344, 0xFD6D, 0x11D0, 0x95, 0x8A, 0x00, 0x60, 0x97, 0xC9, 0xA0, 0x90)
        iid = guid(0xEA1AFB91, 0x9E28, 0x4B86, 0x90, 0xE9, 0x9E, 0x9F, 0x8A, 0x5E, 0xEF, 0xAF)
        ole32 = ctypes.oledll.ole32
        ole32.CoInitializeEx(None, 2)                        # the thread may already be set up: that is not an error
        p = ctypes.c_void_p()
        ole32.CoCreateInstance(ctypes.byref(clsid), None, 1, ctypes.byref(iid), ctypes.byref(p))
        vtable = ctypes.cast(p, ctypes.POINTER(ctypes.POINTER(ctypes.c_void_p)))[0]

        def method(index, *types):
            return ctypes.WINFUNCTYPE(ctypes.c_long, ctypes.c_void_p, *types)(vtable[index])
        method(3)(p)                                         # HrInit: the taskbar is ready to be told things
        _taskbar[0] = dict(
            p=p,
            value=method(9, wintypes.HWND, ctypes.c_ulonglong, ctypes.c_ulonglong),      # SetProgressValue
            state=method(10, wintypes.HWND, ctypes.c_int))                               # SetProgressState
    except Exception:
        _taskbar[0] = None                                   # an older Windows, or no desktop at all
    return _taskbar[0]


def progress(window, done, total, state=None):
    """Fills the window's taskbar button. total of 0 (or none of it done) puts the button back as it was.

    A long piece of work showed a bar inside the window while the taskbar button stayed blank, so with the window
    minimised there was no way to see how far it had got without opening it again.
    """
    bar, hwnd = _bar(), _handle(window)
    if not bar or not hwnd:
        return False
    try:
        if state is None:
            state = NORMAL if total else NOPROGRESS
        bar['state'](bar['p'], hwnd, state)
        if total:
            bar['value'](bar['p'], hwnd, int(max(0, min(done, total))), int(total))
        return True
    except Exception:
        return False


def working(window):
    """Work whose length is not known yet: the button shows that something is going on."""
    return progress(window, 0, 0, INDETERMINATE)


def failed(window):
    """The work stopped on an error: the button turns red until something else is set."""
    return progress(window, 1, 1, ERROR)


def remember(path):
    """Puts a file in Recent, which is what the taskbar button's right-click menu shows.

    Windows keeps this list itself, for the file types the installer registered, so the files a person opens turn
    up under the program's own icon without the program keeping a list of its own.
    """
    if sys.platform != 'win32' or not path or os.environ.get('KHEMEIA_NO_SHELL', '').strip().lower() in ('1', 'on', 'yes', 'true'):
        return False                                         # the tests open hundreds of files of their own
    try:
        import ctypes
        ctypes.windll.shell32.SHAddToRecentDocs(0x00000003, ctypes.c_wchar_p(os.path.abspath(path)))
        return True                                          # 3 = SHARD_PATHW: a path, as text
    except Exception:
        return False


def attention(window):
    """Flashes the window's taskbar button until the person looks at it: long work has finished.

    Starting something long and going away meant coming back to look, because nothing said when it was done.
    """
    try:
        from PyQt6 import QtWidgets
        app = QtWidgets.QApplication.instance()
        if app is None or window is None or window.isActiveWindow():
            return False
        app.alert(window, 0)                                 # 0: until the window is looked at
        return True
    except Exception:
        return False
