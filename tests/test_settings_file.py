"""The settings file: written whole or not at all, and read even when the last write was cut short.

Manta writes settings.json on every change of theme, accent, terminal colours and text size, and when it closes.
It was written straight over the old one, and read with no guard: a write cut short by the machine going off left a
half file, and the next start raised JSONDecodeError before the window existed - Manta would not open at all.
"""
import json
import os

from orcaapp import machines
from orcaapp.settings import Settings


def test_a_half_written_file_does_not_stop_manta(tmp_path):
    p = str(tmp_path / 'settings.json')
    for broken in ('', '{', '{"theme": "dark", "accent":', '[]', 'null', '{"nprocs": "many"'):
        open(p, 'w').write(broken)
        assert Settings.load(p) is None, broken                # nothing usable: what is detected is used instead


def test_what_was_saved_comes_back(tmp_path):
    p = str(tmp_path / 'settings.json')
    s = Settings(system='Linux', theme='dark', accent='Teal', nprocs=8, terminal_colours='Paper')
    s.save(p)
    back = Settings.load(p)
    assert (back.theme, back.accent, back.nprocs, back.terminal_colours) == ('dark', 'Teal', 8, 'Paper')
    assert not [n for n in os.listdir(tmp_path) if n.endswith('.tmp')]      # nothing left lying about


def test_the_file_is_never_half_written(tmp_path, monkeypatch):
    """The old settings stay readable even when the write fails in the middle."""
    p = str(tmp_path / 'settings.json')
    Settings(system='Linux', theme='dark', accent='Teal').save(p)
    def boom(*a, **k):
        raise OSError('the disk is full')
    monkeypatch.setattr(json, 'dump', boom)
    try:
        Settings(system='Linux', theme='light', accent='Rust').save(p)
    except OSError:
        pass
    assert Settings.load(p).accent == 'Teal'                   # what was there before, not a broken file


def test_machines_survive_the_same(tmp_path):
    p = str(tmp_path / 'machines.json')
    open(p, 'w').write('[{"name": "half')
    assert machines.load(p) == []
    machines.save([machines.Machine(name='box', kind='ssh', host='h')], p)
    assert [m.name for m in machines.load(p)] == ['box']
