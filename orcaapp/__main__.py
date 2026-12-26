"""python -m orcaapp [file] (or ./manta [file]): opens Manta straight in its main window, with the structure when a structure file is
given (Kekulex > Calculate in Manta does), or what is in it when an ORCA output is."""
import os
import sys

from PyQt6 import QtCore, QtWidgets

try:                                    # the pack's log file and crash handler; Manta still runs without it
    import applog
except ImportError:
    applog = None

from . import settings as settings_mod, structure, theme
from .gui import MainWindow


def open_given(w, s, path):
    """Opens what was named on the command line, or what a second copy handed over: by what kind of file it is."""
    import win_shell
    win_shell.remember(path)                                # Recent, on the taskbar button's right-click menu
    kind = os.path.splitext(path)[1].lower()
    if kind in ('.out', '.log'):                            # a calculation someone already ran
        w.show_output(path)
    elif kind == '.inp':                                    # an input file written elsewhere
        w.show_input(path)
    else:
        try:
            w.set_molecules(structure.load(path, s.kekulex_dir))
        except Exception as e:
            QtWidgets.QMessageBox.warning(w, 'Could not read the file', str(e))


def main(show=None):
    """show(window): how the window is shown, when a loading window is in front of it."""
    if applog is not None:
        applog.setup()
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication(sys.argv)
    app.setApplicationName(theme.APP_NAME)
    app.setDesktopFileName('manta')
    import one_copy                                      # a second file belongs in the window already open

    def opened_again(args):                                 # another copy was started: it handed its files over
        for a in args:
            if os.path.exists(a):
                open_given(w, s, a)
        one_copy.to_the_front(w)
    server = one_copy.start(theme.APP_NAME, opened_again)
    if server is None:
        try:
            import splash
            splash.close()
        except Exception:
            pass
        return 0
    app.one_copy_server = server                            # the channel closes with it
    s = settings_mod.Settings.load()
    if s is None:                       # first run: keep what was detected; File > Settings changes it, problems show in
        s = settings_mod.detect()       # the window instead of a dialog in front of it
        s.save()
    theme.apply(app, s.font_size, s.theme, s.accent)
    w = MainWindow(s)
    theme.follow_system(app, w.retheme)                     # Windows switched to dark: Manta too, if so chosen
    try:                                # the other programs' home window shows which version of Manta last ran
        import shared
        import version
        shared.record_version('Manta', version.__version__)
    except Exception:
        pass
    show(w) if show else w.show()
    one_copy.ready(server)                                  # files that arrived while it was being built, now
    if sys.platform == 'win32' and not w.machines:
        w.find_machines()
    if w.update_notice is not None:
        QtCore.QTimer.singleShot(4000, w.update_notice.check)    # once a day, quiet when offline

    def recover():                       # work a crashed Manta left: before anything is opened over it
        try:
            w.offer_recovery()
        except Exception:
            if applog is not None:
                applog.log.warning('recovery', exc_info=True)
    QtCore.QTimer.singleShot(0, recover)
    if len(sys.argv) > 1 and not sys.argv[1].startswith('-'):
        QtCore.QTimer.singleShot(0, lambda: open_given(w, s, sys.argv[1]))
    else:                               # nothing to open: the pack's start-here window, unless it was turned off
        try:
            import home_window
            if home_window.wanted():
                QtCore.QTimer.singleShot(0, w.open_home)
        except Exception:
            pass
    return app.exec()


if __name__ == '__main__':
    sys.exit(main())
