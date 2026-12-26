"""Keeps the tests off the real machine: their own settings file, their own list of recent projects, and no call to
GitHub to ask whether a newer Manta is out."""
import os
import tempfile

_dir = tempfile.mkdtemp(prefix='manta-test-')
os.environ['MANTA_SETTINGS_FILE'] = os.path.join(_dir, 'settings.ini')
os.environ['KHEMEIA_ONE_COPY'] = 'off'
os.environ['KHEMEIA_NO_SHELL'] = 'on'       # and nothing the tests open joins the person's own Recent list                   # the tests start the program over and over: each one keeps its own windows
os.environ.setdefault('KHEMEIA_SHARED', os.path.join(_dir, 'shared.json'))
with open(os.environ['MANTA_SETTINGS_FILE'], 'w', encoding='utf-8') as f:
    f.write('[General]\nupdate_auto=false\n')                # nothing in a test ever asks GitHub


import pytest


@pytest.fixture(autouse=True)
def _nothing_left_behind():
    """Really destroys the windows a test made, instead of leaving them for an event loop that never runs.

    deleteLater() only posts a DeferredDelete event, and a test has no event loop to deliver it, so every window
    every test built stayed alive and registered with Qt: 29 top-level windows after the first file, 468 by the
    last, and 10579 widgets. That is not only waste. theme.apply() runs for each new window and sets a stylesheet
    on the application, and Qt answers that by re-polishing every widget it knows about - so the walk grew with
    the leak, and on Linux the suite segfaulted inside setStyleSheet about one run in four, always once the list
    was thousands long. Whether a particular walk crosses a window that Python's garbage collector has just
    collected depends on when the collector happens to run, which is exactly why it came and went.

    This fixture lives in conftest, so it is set up before anything a test file provides and therefore torn down
    after it: by the time it runs, a fixture's own close() and deleteLater() have already happened.
    """
    yield
    from PyQt6 import QtCore, QtWidgets
    if QtWidgets.QApplication.instance() is None:
        return
    for w in QtWidgets.QApplication.topLevelWidgets():
        w.close()
        w.deleteLater()
    QtCore.QCoreApplication.sendPostedEvents(None, QtCore.QEvent.Type.DeferredDelete)
