"""python -m orcaapp (or ./manta): opens Manta straight in its main window."""
import sys

from PyQt6 import QtWidgets

from . import settings as settings_mod, theme
from .gui import MainWindow


def main():
    app = QtWidgets.QApplication(sys.argv)
    app.setApplicationName(theme.APP_NAME)
    app.setDesktopFileName('manta')
    s = settings_mod.Settings.load()
    if s is None:                       # first run: keep what was detected; File > Settings changes it, problems show in
        s = settings_mod.detect()       # the window instead of a dialog in front of it
        s.save()
    theme.apply(app, s.font_size)
    w = MainWindow(s)
    w.show()
    return app.exec()


if __name__ == '__main__':
    sys.exit(main())
