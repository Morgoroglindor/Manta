"""Scripts of your own, run inside the program."""
import os

import pytest
from PyQt6 import QtWidgets

import scripts
import shared_tools


@pytest.fixture(scope='module')
def app():
    return QtWidgets.QApplication.instance() or QtWidgets.QApplication([])


@pytest.fixture
def folder(tmp_path, monkeypatch, app):
    """A scripts folder of this test's own, never the real one. The variable works in all five programs."""
    monkeypatch.setenv('KHEMEIA_SCRIPTS_DIR', str(tmp_path / 'scripts'))
    return scripts.make_folder('Test')


def write(folder, name, text):
    path = os.path.join(folder, name)
    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(text)
    return path


def test_a_new_folder_comes_with_one_example_that_runs(folder):
    example = os.path.join(folder, 'example.py')
    assert os.path.exists(example), 'an empty folder teaches nobody the shape of a script'
    said = []
    ok, why = scripts.run(example, scripts.api(None, 'Test', None, said.append))
    assert ok, why
    assert said and 'Test' in said[0]


def test_the_first_line_of_docstring_is_the_name_in_the_menu(folder):
    write(folder, 'a.py', '"""Every peak into peaks.csv"""\n')
    write(folder, 'b.py', '# no docstring at all\nx = 1\n')
    names = dict((os.path.basename(p), n) for p, n in scripts.found('Test'))
    assert names['a.py'] == 'Every peak into peaks.csv'
    assert names['b.py'] == 'b', 'with no docstring the file name has to do'


def test_a_script_is_given_the_window_the_program_and_a_way_to_speak(folder):
    path = write(folder, 'c.py', '"""What it was given"""\nsay(f"{program}|{win}|{folder}")\n')
    said = []
    ok, why = scripts.run(path, scripts.api('a window', 'Test', None, said.append))
    assert ok, why
    assert said[0].startswith('Test|a window|')


def test_a_script_that_goes_wrong_says_where_without_taking_the_program_down(folder):
    path = write(folder, 'bad.py', '"""One that goes wrong"""\nraise ValueError("half written")\n')
    ok, why = scripts.run(path, scripts.api(None, 'Test'))
    assert ok is False
    assert 'half written' in why and 'ValueError' in why
    assert 'bad.py' in why, 'the traceback should name the file'
    assert 'scripts.py' not in why, 'the traceback should start at the script, not at the line that ran it'


def test_a_script_that_will_not_even_parse_is_reported_the_same_way(folder):
    path = write(folder, 'syntax.py', '"""Not Python"""\nfor x in (\n')
    ok, why = scripts.run(path, scripts.api(None, 'Test'))
    assert ok is False and 'SyntaxError' in why


def test_a_script_cannot_alter_the_program_s_own_names(folder):
    path = write(folder, 'greedy.py', '"""Tries to change things"""\nscripts = None\nprogram = "something else"\n')
    ok, why = scripts.run(path, scripts.api(None, 'Test'))
    assert ok, why
    assert scripts.found is not None, 'the module itself was altered'


def test_files_that_are_not_scripts_are_left_out(folder):
    write(folder, '_helper.py', '# shared by my scripts, not one itself\n')
    write(folder, 'notes.txt', 'nothing to run here')
    names = [os.path.basename(p) for p, _n in scripts.found('Test')]
    assert '_helper.py' not in names and 'notes.txt' not in names


def test_looking_does_not_make_the_folder(tmp_path, monkeypatch, app):
    d = str(tmp_path / 'not_yet')
    monkeypatch.setenv('KHEMEIA_SCRIPTS_DIR', d)
    assert scripts.found('Test') == []
    assert not os.path.exists(d), 'merely opening the menu should not write to the disk'


def test_the_menu_lists_the_scripts_and_is_read_again_each_time(folder, app):
    menu = QtWidgets.QMenu()
    shared_tools.scripts_menu(None, menu, 'Test')
    write(folder, 'later.py', '"""Written while the program was running"""\n')
    menu.aboutToShow.emit()
    assert 'Written while the program was running' in [a.text() for a in menu.actions()]


def test_the_menu_says_so_when_there_are_no_scripts(tmp_path, monkeypatch, app):
    monkeypatch.setenv('KHEMEIA_SCRIPTS_DIR', str(tmp_path / 'empty'))
    menu = QtWidgets.QMenu()
    shared_tools.scripts_menu(None, menu, 'Test')
    texts = [a.text() for a in menu.actions()]
    assert 'No scripts yet' in texts and 'Open the scripts folder…' in texts


def test_running_one_from_the_menu_shows_what_it_said(folder, app, monkeypatch):
    shown = []
    monkeypatch.setattr(QtWidgets.QMessageBox, 'information', lambda *a, **k: shown.append(a[2]))
    path = write(folder, 'speak.py', '"""Says a line"""\nsay("forty runs, one number")\n')
    assert shared_tools.run_script(None, path, 'Test')
    assert shown == ['forty runs, one number']


def test_running_a_broken_one_from_the_menu_shows_the_traceback(folder, app, monkeypatch):
    seen = {}
    monkeypatch.setattr(QtWidgets.QMessageBox, 'exec', lambda self: seen.update(text=self.text(),
                                                                               detail=self.detailedText()))
    path = write(folder, 'bad2.py', '"""Goes wrong"""\nraise KeyError("nope")\n')
    assert shared_tools.run_script(None, path, 'Test') is False
    assert 'bad2.py' in seen.get('text', '') and 'KeyError' in seen.get('detail', '')
