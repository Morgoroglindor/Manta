"""Finding a word inside a project: its notes, its files, the results, what was done to it."""
import os

import pytest
from PyQt6 import QtWidgets

import project as pj
import shared_tools


@pytest.fixture(scope='module')
def app():
    return QtWidgets.QApplication.instance() or QtWidgets.QApplication([])


def a_project(folder, name='Caffeine batch 3', path='caffeine.khm'):
    p = pj.Project(os.path.join(folder, path))
    p.data.update(name=name, notes='Dissolved in MeOH.\nSecond line about purity.',
                  structure={'smiles': 'CN1C=NC2=C1C(=O)N(C)C(=O)N2C', 'formula': 'C8H10N4O2'})
    p.data['files'] = [dict(path=os.path.join(folder, 'run1.lcd'), rel='run1.lcd', program='Diakris',
                            note='the good one')]
    p.data['results'] = [dict(program='Diakris', kind='Purity', source='run1.lcd', line='99.2 % at 254 nm',
                              detail='six runs', time='2026-01-01', png='')]
    p.data['history'] = [dict(when=1700000000.0, what='Blank subtracted', detail='', program='Xpectra',
                              snapshot=None)]
    p.save()
    return p


def where(hits):
    return [h[0] for h in hits]


def test_it_looks_in_every_part_of_a_project(tmp_path):
    d = a_project(str(tmp_path)).data
    assert where(pj.find(d, 'caffeine')) == ['name']
    assert where(pj.find(d, 'MeOH')) == ['notes']
    assert where(pj.find(d, 'C8H10N4O2')) == ['structure']
    assert where(pj.find(d, 'the good one')) == ['files']
    assert where(pj.find(d, '99.2')) == ['results']
    assert where(pj.find(d, 'blank')) == ['history']


def test_every_word_has_to_be_there_in_any_order(tmp_path):
    d = a_project(str(tmp_path)).data
    assert pj.find(d, 'purity 254'), 'two words from two places should still find the line that has both'
    assert where(pj.find(d, '254 purity')) == where(pj.find(d, 'purity 254')), 'the order should not matter'
    assert pj.find(d, 'purity Birmingham') == [], 'a word that is nowhere should rule the line out'


def test_it_does_not_care_about_capitals_and_does_not_mind_an_empty_search(tmp_path):
    d = a_project(str(tmp_path)).data
    assert pj.find(d, 'CAFFEINE') and pj.find(d, 'caffeine')
    assert pj.find(d, '') == [] and pj.find(d, '   ') == []


def test_a_hit_says_where_it_came_from(tmp_path):
    d = a_project(str(tmp_path)).data
    field, what, detail = pj.find(d, '99.2')[0]
    assert field == 'results' and what == '99.2 % at 254 nm'
    assert 'Diakris' in detail and 'Purity' in detail, 'a result should say which program and which kind it was'


def test_rubbish_in_a_project_is_skipped_rather_than_raising(tmp_path):
    d = a_project(str(tmp_path)).data
    d['files'] = [None, 'not a dict', dict(path='x/ok.lcd', note='findable')]
    d['results'] = ['nor this']
    d['history'] = [dict(when='not a time', what='written down', program='', detail='', snapshot=None)]
    assert where(pj.find(d, 'findable')) == ['files']
    assert pj.find(d, 'written down')[0][0] == 'history', 'a time that makes no sense should not lose the line'


def test_a_project_on_disk_comes_back_with_its_own_name(tmp_path):
    p = a_project(str(tmp_path), name='Theobromine', path='theo.khm')
    name, hits = pj.find_in_file(p.path, 'purity')
    assert name == 'Theobromine', 'the name inside the file reads better than the file name'
    assert hits


def test_something_that_is_not_a_project_is_not_an_error(tmp_path):
    bad = tmp_path / 'notes.khm'
    bad.write_text('this is not JSON at all', encoding='utf-8')
    assert pj.find_in_file(str(bad), 'anything') == ('', [])
    assert pj.find_in_file(str(tmp_path / 'missing.khm'), 'anything') == ('', [])


def test_the_window_searches_the_open_project_and_then_the_library(tmp_path, app):
    here = a_project(str(tmp_path))
    there = pj.Project(os.path.join(str(tmp_path), 'theo.khm'))
    there.data.update(name='Theobromine', notes='Also about purity, elsewhere.')
    there.save()

    opened = []
    d = shared_tools.FindDialog(None, here, folders=[str(tmp_path)], open_project=opened.append)
    d.box.setText('purity'); d.look()
    assert {h[1] for h in d.hits} == {'Caffeine batch 3'}, 'the library should not be read until it is asked for'

    d.everywhere.setChecked(True); d.look()
    assert {h[1] for h in d.hits} == {'Caffeine batch 3', 'Theobromine'}
    assert d.t.rowCount() == len(d.hits)

    d._open_row(len(d.hits) - 1)
    assert opened and opened[0].endswith('theo.khm'), 'double-clicking a line should open that project'
    d.deleteLater(); app.processEvents()


def test_the_window_says_so_when_nothing_matches(tmp_path, app):
    d = shared_tools.FindDialog(None, a_project(str(tmp_path)), folders=[str(tmp_path)])
    d.box.setText('nothing whatsoever'); d.look()
    assert d.hits == [] and d.t.rowCount() == 0
    assert 'nothing' in d.say.text().lower()
    d.deleteLater(); app.processEvents()


def test_the_open_project_is_not_searched_twice(tmp_path, app):
    here = a_project(str(tmp_path))
    d = shared_tools.FindDialog(None, here, folders=[str(tmp_path)])
    d.box.setText('purity'); d.everywhere.setChecked(True); d.look()
    assert len({(h[0], h[2], h[3]) for h in d.hits}) == len(d.hits), 'the same hit came back twice'
    d.deleteLater(); app.processEvents()
