"""Counts the widgets Qt still knows about after each test, and any whose C++ side is already gone.

setStyleSheet on the application re-polishes every widget Qt has registered. If a window from an earlier test is
still in that list after its C++ object has been freed, that walk reads freed memory - which is what a crash
inside setStyleSheet would look like.
"""
import pytest

_log = open('/tmp/widgets.log', 'w', buffering=1)


@pytest.hookimpl(trylast=True)
def pytest_runtest_teardown(item):
    try:
        import sip
    except ImportError:
        try:
            from PyQt6 import sip
        except ImportError:
            sip = None
    from PyQt6 import QtWidgets
    app = QtWidgets.QApplication.instance()
    if app is None:
        return
    ws = QtWidgets.QApplication.allWidgets()
    dead = 0
    if sip is not None:
        for w in ws:
            try:
                if sip.isdeleted(w):
                    dead += 1
            except (RuntimeError, TypeError):
                dead += 1
    tops = len(QtWidgets.QApplication.topLevelWidgets())
    _log.write(f'{item.nodeid}\twidgets={len(ws)}\ttop={tops}\tdeleted_but_listed={dead}\n')
