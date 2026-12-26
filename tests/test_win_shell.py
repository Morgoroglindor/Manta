"""What the programs tell Windows: how far the work has got, which files were opened, and when to ask for a look.

None of it may ever raise: a program must not fall over because a decoration could not be drawn. On Linux and macOS
every call simply says it did nothing.
"""
import os
import sys

import pytest
from PyQt6 import QtWidgets

import win_shell

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')


@pytest.fixture(scope='module')
def app():
    a = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
    yield a                                                 # kept for the whole file: a destroyed one takes its widgets


@pytest.fixture
def window(app):
    w = QtWidgets.QWidget()
    w.show()
    yield w
    w.close()


def test_the_taskbar_button_follows_the_work(window):
    done = [win_shell.progress(window, 0, 10), win_shell.progress(window, 7, 10),
            win_shell.working(window), win_shell.failed(window), win_shell.progress(window, 0, 0)]
    assert all(done) if sys.platform == 'win32' else not any(done)


def test_more_than_was_asked_for_is_not_passed_on(window):
    assert win_shell.progress(window, 99, 10) is (sys.platform == 'win32')      # clamped, not refused
    assert win_shell.progress(window, -5, 10) is (sys.platform == 'win32')


def test_a_window_that_is_gone_is_not_an_error():
    class Gone:
        def winId(self):
            raise RuntimeError('wrapped C/C++ object has been deleted')
    assert win_shell.progress(Gone(), 1, 2) is False
    assert win_shell.attention(Gone()) is False


def test_an_opened_file_joins_recent(tmp_path, monkeypatch):
    f = tmp_path / 'spectrum.dat'
    f.write_text('1 2\n', encoding='utf-8')
    assert win_shell.remember(str(f)) is False               # the tests' own switch: their files stay out of Recent
    monkeypatch.delenv('KHEMEIA_NO_SHELL', raising=False)
    assert win_shell.remember(str(f)) is (sys.platform == 'win32')
    assert win_shell.remember('') is False                   # nothing opened: nothing to remember


def test_asking_for_a_look(window, app):
    window.activateWindow()
    assert win_shell.attention(None) is False
    assert isinstance(win_shell.attention(window), bool)      # True unless the window is the one in front
