"""python -m orcaapp [structure file] (or ./manta [file]): opens Manta straight in its main window, with the structure when a file
is given (Kekulex > Calculate in Manta does)."""
import sys

from PyQt6 import QtCore, QtWidgets

try:                                    # the pack's log file and crash handler; Manta still runs without it
    import applog
except ImportError:
    applog = None

from . import settings as settings_mod, structure, theme
from .gui import MainWindow


def main(show=None):
    """show(window): how the window is shown, when a loading window is in front of it."""
    if applog is not None:
        applog.setup()
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication(sys.argv)
    app.setApplicationName(theme.APP_NAME)
    app.setDesktopFileName('manta')
    s = settings_mod.Settings.load()
    if s is None:                       # first run: keep what was detected; File > Settings changes it, problems show in
        s = settings_mod.detect()       # the window instead of a dialog in front of it
        s.save()
    theme.apply(app, s.font_size)
    w = MainWindow(s)
    try:                                # the other programs' home window shows which version of Manta last ran
        import shared
        import version
        shared.record_version('Manta', version.__version__)
    except Exception:
        pass
    show(w) if show else w.show()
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
        try:
            w.set_molecules(structure.load(sys.argv[1], s.kekulex_dir))
        except Exception as e:
            QtWidgets.QMessageBox.warning(w, 'Could not read the file', str(e))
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
