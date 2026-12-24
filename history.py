"""
history.py - what was done to a project, and the way back. No Qt here.

    note(project, what, program='', detail='')  one line in the project's history
    entries(project)                            [dict(when, who, program, what, detail, snapshot)] newest first
    snapshot(project, what, program)            a line that also keeps the whole project as it is now
    restore(project, index)                     the project as it was at that line (the state now is kept first)
    text(project)                               the history as plain lines, for a report
    sign(project, role, why, program)           a sign-off: who signed, when, and the project as it stood
    state(project)                               'unsigned', 'signed' or 'changed since it was signed'

Every line says who made it: the account logged in on the machine that wrote it. A sign-off also keeps a digest of
everything in the project except the history, so a later change shows up as "changed since it was signed".

What this is not: the signature is a record, not proof. It says that someone working as that account pressed the
button on that machine at that time. It asks for no password, and anyone who can edit the .khm file can edit the
signature with it - the digest tells you the project changed afterwards, not who changed it. For a lab that has to
answer to 21 CFR Part 11 or Annex 11, this is the laboratory record of a review, not the electronic signature those
rules ask for.

A project (.khm) is one JSON file, so keeping a copy of it costs almost nothing: the snapshots live inside the file
under 'history'. Only the last SNAPSHOTS of them are kept, and the data of a snapshot never includes the history
itself, so the file cannot grow on itself.
"""
import copy
import datetime
import getpass
import hashlib
import json
import time

KEY = 'history'
SNAPSHOTS = 12                                              # the last ones that can be gone back to
LINES = 500                                                 # the lines kept, snapshot or not


def _data(project):
    return project.data if hasattr(project, 'data') else project


def entries(project, newest_first=True):
    rows = [r for r in _data(project).get(KEY, []) if isinstance(r, dict)]
    return list(reversed(rows)) if newest_first else rows


def whoami():
    """The account that is logged in, or '' when even that cannot be read."""
    try:
        return str(getpass.getuser())
    except Exception:                                        # no account to speak of (a service, a bare container)
        return ''


def digest(project):
    """A short fingerprint of everything in the project but its history.

    The history is left out because signing writes to it: a signature that covered the history could never hold.
    """
    d = _data(project)
    body = {k: v for k, v in d.items() if k != KEY}
    raw = json.dumps(body, sort_keys=True, ensure_ascii=False, default=str).encode('utf-8')
    return hashlib.sha256(raw).hexdigest()[:32]


def note(project, what, program='', detail='', data=None, kind='', extra=None):
    """One line. data: the whole project as it is now, when this line is a point to come back to."""
    row = dict(when=time.time(), who=whoami(), program=str(program), what=str(what), detail=str(detail),
               snapshot=copy.deepcopy(data) if data is not None else None)
    if kind:
        row['kind'] = str(kind)
    if extra:
        row.update(extra)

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


def sign(project, role='', why='', program=''):
    """A sign-off on the project as it stands: who, when, in what role, and why.

    The digest of the project is kept with it, so anything changed afterwards turns the state into "changed since it
    was signed". Signing does not lock the project: the programs go on working, and the trail says what happened.
    """
    return note(project, 'Signed off', program, detail=str(why), kind='signature',
                extra=dict(role=str(role), digest=digest(project)))


def signatures(project, newest_first=True):
    """Only the sign-off lines."""
    return [r for r in entries(project, newest_first) if r.get('kind') == 'signature']


def state(project):
    """('unsigned'|'signed'|'changed since it was signed', the last signature or None)."""
    got = signatures(project)
    if not got:
        return 'unsigned', None
    last = got[0]
    if last.get('digest') and last['digest'] != digest(project):
        return 'changed since it was signed', last
    return 'signed', last


def when(row):
    try:
        return datetime.datetime.fromtimestamp(float(row.get('when', 0))).strftime('%Y-%m-%d %H:%M')
    except (TypeError, ValueError, OSError):
        return ''


def text(project):
    out = []
    for r in entries(project):
        line = f"{when(r)}  {r.get('who', ''):<10} {r.get('program', ''):<9} {r.get('what', '')}"
        if r.get('role'):
            line += f" as {r['role']}"
        if r.get('detail'):
            line += f" — {r['detail']}"
        if r.get('snapshot') is not None:
            line += '  [can be gone back to]'
        out.append(line.rstrip())
    body = '\n'.join(out) or 'Nothing has been done to this project yet.'
    how, last = state(project)
    if last is not None:
        body += f"\n\nThis project is {how}: {last.get('who', '')}"
        body += f" as {last['role']}" if last.get('role') else ''
        body += f", {when(last)}."
    return body
