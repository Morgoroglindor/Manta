"""python -m orcaapp (or ./manta): opens Manta; asks for the settings on the first run."""
import sys

from PyQt6 import QtWidgets

from . import settings as settings_mod, theme
from .gui import MainWindow, SettingsDialog


def main():
    app = QtWidgets.QApplication(sys.argv)
    app.setApplicationName(theme.APP_NAME)
    app.setDesktopFileName('manta')
    theme.apply(app)
    s = settings_mod.Settings.load()
    if s is None:                                           # first run: show what was found, let the user correct it
        d = SettingsDialog(settings_mod.detect())
        if not d.exec():
            return 0
        s = d.result_settings()
        s.save()
    w = MainWindow(s)
    w.show()
    return app.exec()


if __name__ == '__main__':
    sys.exit(main())
