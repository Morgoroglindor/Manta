"""manta_app.py - Manta for Windows: the loading window, then the program.   manta_app.py [structure file]"""
import os
import sys
import time
import traceback

if __name__ == '__main__':                                  # the loading window, before the slow imports
    import splash
    splash.start(sys.argv)

LOG = os.path.expanduser('~/.config/manta/manta.log')


def report(kind, value, tb):
    """An error nobody expected: written to the log and shown, and Manta goes on."""
    text = ''.join(traceback.format_exception(kind, value, tb))
    try:
        os.makedirs(os.path.dirname(LOG), exist_ok=True)
        with open(LOG, 'a', encoding='utf-8') as f:
            f.write(f'{time.strftime("%Y-%m-%d %H:%M:%S")}\n{text}\n')
    except OSError:
        pass
    from PyQt6 import QtWidgets
    if QtWidgets.QApplication.instance():
        QtWidgets.QMessageBox.warning(None, 'Manta', f'Something went wrong: {value}\n\nThe details are in {LOG}.')


if __name__ == '__main__':
    sys.excepthook = report
    from orcaapp.__main__ import main
    sys.exit(main(splash.show_window))
