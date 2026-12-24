"""
history.py - what was done to a project, and the way back. No Qt here.

    note(project, what, program='', detail='')  one line in the project's history
    entries(project)                            [dict(when, program, what, detail, snapshot)] newest first
    snapshot(project, what, program)            a line that also keeps the whole project as it is now
    restore(project, index)                     the project as it was at that line (the state now is kept first)
    text(project)                               the history as plain lines, for a report

A project (.khm) is one JSON file, so keeping a copy of it costs almost nothing: the snapshots live inside the file
under 'history'. Only the last SNAPSHOTS of them are kept, and the data of a snapshot never includes the history
itself, so the file cannot grow on itself.
"""
import copy
import datetime
import time

KEY = 'history'
SNAPSHOTS = 12                                              # the last ones that can be gone back to
LINES = 500                                                 # the lines kept, snapshot or not


def _data(project):
    return project.data if hasattr(project, 'data') else project


def entries(project, newest_first=True):
    rows = [r for r in _data(project).get(KEY, []) if isinstance(r, dict)]
    return list(reversed(rows)) if newest_first else rows


def note(project, what, program='', detail='', data=None):
    """One line. data: the whole project as it is now, when this line is a point to come back to."""
    row = dict(when=time.time(), program=str(program), what=str(what), detail=str(detail),
               snapshot=copy.deepcopy(data) if data is not None else None)

    def change(d):
        rows = [r for r in d.get(KEY, []) if isinstance(r, dict)]
        rows.append(row)
        kept, left = [], SNAPSHOTS
        for r in reversed(rows):                             # the oldest snapshots are dropped first, the lines stay
            if r.get('snapshot') is not None:
                if left:
                    left -= 1
                else:
                    r = dict(r, snapshot=None)
            kept.append(r)
        d[KEY] = list(reversed(kept))[-LINES:]
        return d[KEY][-1]

    # through project.update: it reads the file again first, so a line written by another program is not lost
    if hasattr(project, 'update') and getattr(project, 'path', ''):
        return project.update(change)
    return change(_data(project))


def snapshot(project, what, program='', detail=''):
    """A line you can come back to: the project as it is now is kept with it."""
    d = _data(project)
    keep = {k: copy.deepcopy(v) for k, v in d.items() if k != KEY}
    return note(project, what, program, detail, data=keep)


def points(project):
    """Only the lines that can be gone back to, newest first, as (index in the file, entry)."""
    rows = [r for r in _data(project).get(KEY, []) if isinstance(r, dict)]
    return [(i, r) for i, r in reversed(list(enumerate(rows))) if r.get('snapshot') is not None]


def restore(project, index, program=''):
    """The project goes back to the snapshot of that line. The state now is kept first, so this can be undone too."""
    d = _data(project)
    rows = [r for r in d.get(KEY, []) if isinstance(r, dict)]
    if not (0 <= index < len(rows)) or rows[index].get('snapshot') is None:
        raise ValueError('That point of the history cannot be gone back to.')
    want = copy.deepcopy(rows[index]['snapshot'])
    what = rows[index].get('what', '')
    snapshot(project, 'Before going back', program, detail=what)
    d = _data(project)                                       # the file may have been read again meanwhile
    hist = d.get(KEY, [])
    for k in [k for k in list(d) if k != KEY]:
        d.pop(k)
    d.update(want); d[KEY] = hist
    note(project, 'Went back to an earlier point', program, detail=what)
    return _data(project)


def when(row):
    try:
        return datetime.datetime.fromtimestamp(float(row.get('when', 0))).strftime('%Y-%m-%d %H:%M')
    except (TypeError, ValueError, OSError):
        return ''


def text(project):
    out = []
    for r in entries(project):
        line = f"{when(r)}  {r.get('program', ''):<9} {r.get('what', '')}"
        if r.get('detail'):
            line += f" — {r['detail']}"
        if r.get('snapshot') is not None:
            line += '  [can be gone back to]'
        out.append(line.rstrip())
    return '\n'.join(out) or 'Nothing has been done to this project yet.'
