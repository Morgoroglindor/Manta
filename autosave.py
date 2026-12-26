"""autosave.py - the recovery copy of unsaved work. Each running Manta keeps one file of its own (a normal session)
with a lock beside it; a file whose lock belongs to a program no longer running is work left by a crash or a power cut,
offered at the next start. Sending the job or closing on purpose removes it.

What is worth recovering in Manta is what was not written to a job folder yet: the molecules as they stand, the
calculation as it was set up, and above all the inputs edited by hand, which exist nowhere else until the job is sent.

    Slot().write(save)      save(path) writes the session
    orphans()               [(path, lock)] left by programs no longer running, newest first
    snapshot(win) / restore(win, data)   what Manta keeps and how it comes back
"""
import glob
import json
import os
import time

from PyQt6 import QtCore

import applog


def folder():
    ini = os.environ.get('MANTA_SETTINGS_FILE')              # tests: beside their settings, never the user's folder
    return os.path.join(os.path.dirname(os.path.abspath(ini)) if ini else applog.LOG_DIR, 'recovery')


def _lock(path):
    k = QtCore.QLockFile(path + '.lock')
    k.setStaleLockTime(0)                                   # stale only when its program is gone, never by age
    return k


def remove(path):
    for p in (path, path + '.tmp'):
        try:
            os.remove(p)
        except FileNotFoundError:
            pass
        except OSError as e:
            applog.log.warning('recovery file %s: %s', p, e)


class Slot:
    """This program's own recovery file."""

    def __init__(self):
        self.path = None
        self._held = None

    def write(self, save):
        """save(path) writes the session."""
        if self.path is None:
            os.makedirs(folder(), exist_ok=True)
            path = os.path.join(folder(), f'recovery-{int(time.time() * 1000)}-{os.getpid()}.mta')
            k = _lock(path)
            if not k.tryLock(0):
                raise OSError(f'could not lock {path}')
            self.path, self._held = path, k
        save(self.path)

    def clear(self):
        """Nothing left to recover (sent, or closed on purpose)."""
        if self.path is not None:
            remove(self.path)
            self._held.unlock()
            self.path = self._held = None


def orphans():
    """[(path, lock held)] of the files left by programs no longer running, newest first."""
    out = []
    for path in glob.glob(os.path.join(glob.escape(folder()), 'recovery-*.mta')):
        k = _lock(path)
        if k.tryLock(0):
            out.append((path, k))
    return sorted(out, key=lambda q: -os.path.getmtime(q[0]))


def snapshot(win):
    """What Manta would lose if it stopped now, as plain data."""
    from dataclasses import asdict
    mols = []
    for m in getattr(win, 'mols', []):
        mols.append(dict(name=m.name, xyz=[list(a) for a in m.xyz], charge=int(m.charge), mult=int(m.mult),
                         method=m.method, notes=list(m.notes)))
    return dict(kind='manta-recovery', version=1, when=time.time(), preset=win.preset.currentText(),
                calc=asdict(win.ticked() if hasattr(win, 'ticked') else win.calc()), mols=mols, edits={k: v[1] for k, v in win.edited().items()})


def write_session(path, data):
    """The snapshot to disk, through a temporary file so a half-written one never replaces a good one."""
    tmp = path + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    os.replace(tmp, path)


def read_session(path):
    with open(path, encoding='utf-8') as f:
        d = json.load(f)
    if not isinstance(d, dict) or d.get('kind') != 'manta-recovery':
        raise ValueError('not a Manta recovery file')
    return d


def describe(data):
    """One line about what is in a recovery file, for the question at start-up."""
    names = ', '.join(m['name'] for m in data.get('mols', []) if m.get('name')) or 'no molecule'
    edits = len(data.get('edits') or {})
    return f'{names}; {data.get("preset", "")}' + (f'; {edits} input(s) edited by hand' if edits else '')


def restore(win, data):
    """Put a snapshot back into the window: the molecules, the calculation, then the edits over the fresh inputs."""
    from orcaapp import structure
    mols = []
    for m in data.get('mols', []):
        mols.append(structure.Structure(name=m.get('name', ''), xyz=[tuple(a) for a in m.get('xyz', [])],
                                        charge=int(m.get('charge', 0)), mult=int(m.get('mult', 1)),
                                        method=m.get('method', ''), notes=list(m.get('notes', []))))
    if mols:
        win.set_molecules(mols)
    preset = data.get('preset')
    if preset and win.preset.findText(preset) >= 0:
        win.preset.setCurrentText(preset)                    # applies it, which rewrites the inputs
    win.set_calc(data.get('calc') or {})
    win.apply_edits(data.get('edits') or {})
    return True
