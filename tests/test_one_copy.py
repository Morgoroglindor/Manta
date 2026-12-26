"""One running copy per person: a second file goes to the window that is already open, not to a new program.

The two copies are separate programs in real life, so the one handing its files over is run here in a thread of its
own: on the one thread, the copy that waits would never get round to answering itself.
"""
import os
import threading
import time

import pytest
from PyQt6 import QtWidgets

import one_copy

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')


@pytest.fixture(scope='module')
def app():
    a = QtWidgets.QApplication.instance() or QtWidgets.QApplication([])
    yield a                                                 # kept for the whole file: a destroyed one takes its widgets


@pytest.fixture
def channel(monkeypatch):
    """A name of its own, so a test never speaks to a copy the person is really running."""
    monkeypatch.delenv('KHEMEIA_ONE_COPY', raising=False)
    return 'test-one-copy-%d' % os.getpid()


def elsewhere(fn):
    """Runs fn in a thread, as the other copy of the program; gives back a one-item list for its answer."""
    out = []
    t = threading.Thread(target=lambda: out.append(fn()), daemon=True)
    t.start()
    return out, t


def pump(app, until, seconds=8):
    end = time.time() + seconds
    while time.time() < end and not until():
        app.processEvents()
        time.sleep(0.01)
    return until()


def test_the_second_copy_hands_its_files_over(app, channel):
    got = []
    server = one_copy.start(channel, got.append, args=[])
    assert server is not None                               # the first copy keeps going and listens
    one_copy.ready(server)                                  # its window is up: files go straight through
    try:
        sent, t = elsewhere(lambda: one_copy.hand_over(channel, ['one.dat', 'two.dat']))
        assert pump(app, lambda: got), 'the files never arrived'
        assert got[0] == ['one.dat', 'two.dat']
        t.join(5); assert sent == [True]

        # a copy started while the first one is listening stops instead of building a second window
        answer, t = elsewhere(lambda: one_copy.start(channel, got.append, args=['three.dat']))
        assert pump(app, lambda: len(got) > 1) and got[1] == ['three.dat']
        t.join(5); assert answer == [None]                  # None: that copy builds nothing and stops
    finally:
        server.close()


def test_without_a_copy_running_there_is_nobody_to_hand_them_to(channel):
    assert not one_copy.hand_over(channel + '-nobody', ['a.dat'])


def test_a_channel_left_behind_by_a_crash_is_taken_over(app, channel):
    """A copy that was killed leaves its name behind; the next one must still be able to listen."""
    first = one_copy.start(channel, lambda args: None, args=[])
    assert first is not None
    first.close()                                           # as a killed copy does: nobody answers on that name
    got = []
    second = one_copy.start(channel, got.append, args=[])
    one_copy.ready(second)
    try:
        assert second is not None
        sent, t = elsewhere(lambda: one_copy.hand_over(channel, ['after.dat']))
        assert pump(app, lambda: got) and got[0] == ['after.dat']
        t.join(5); assert sent == [True]
    finally:
        second.close()


def test_the_tests_own_switch_keeps_the_channel_shut(monkeypatch):
    monkeypatch.setenv('KHEMEIA_ONE_COPY', 'off')
    assert one_copy.start('whatever-name', lambda args: None, args=['x']) is not None


def test_each_person_has_a_channel_of_their_own(monkeypatch):
    monkeypatch.setenv('USERNAME', 'ada')
    mine = one_copy.channel('Spectra')
    monkeypatch.setenv('USERNAME', 'grace')
    assert one_copy.channel('Spectra') != mine and 'Spectra' in mine and 'ada' in mine


def test_files_that_come_in_before_the_window_exists_are_held(app, channel):
    """Three files picked in Explorer start three copies at once: the first is still drawing its splash screen."""
    got = []
    server = one_copy.start(channel, got.append, args=[])
    try:
        sent, t = elsewhere(lambda: one_copy.hand_over(channel, ['early.dat']))
        for _ in range(80):                                  # the channel takes them in; the window is not built yet
            app.processEvents(); time.sleep(0.01)
        t.join(5); assert sent == [True]
        assert got == [], 'they reached a window that does not exist yet'

        one_copy.ready(server)                               # the window exists now
        assert got == [['early.dat']]

        sent, t = elsewhere(lambda: one_copy.hand_over(channel, ['later.dat']))
        assert pump(app, lambda: len(got) > 1) and got[1] == ['later.dat']    # from here on, straight through
        t.join(5)
    finally:
        server.close()


def test_saying_ready_twice_or_without_a_channel_is_harmless(app, channel):
    server = one_copy.start(channel, lambda args: None, args=[])
    try:
        one_copy.ready(server); one_copy.ready(server)
    finally:
        server.close()
    one_copy.ready(None)
    one_copy.ready(QtWidgets.QApplication.instance())         # not a channel at all
