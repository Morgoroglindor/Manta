"""
shared.py - the few things the five programs share between them: the projects you opened lately, the figure style, and
which version of each program last ran. One small JSON file, written whole, read by all of them. No Qt here.

    store()                 the file's contents as a dict
    put(key, value)         one value, written at once (another program may be writing: the file is replaced whole)
    remember_project(path)  this project goes to the top of the recent list
    recent_projects()       [dict(path, name, when)] newest first, the ones that still exist
    record_version(name, v) this program ran, in this version
    versions()              {program: version} as last seen

KHEMEIA_SHARED=path.json puts it somewhere else (the tests use that to stay off the real file). Each program has an
identical copy of this file, as of project.py.
"""
import json
import os
import time

NAME = 'shared.json'
MOST_RECENT = 20
PROGRAMS = ('Diakris', 'Xpectra', 'Kekulex', 'Spinora', 'Manta')


def path():
    """Where the shared file lives: beside the other settings of the user."""
    p = os.environ.get('KHEMEIA_SHARED')
    if p:
        return os.path.abspath(p)
    home = os.path.expanduser('~')
    base = os.environ.get('LOCALAPPDATA') or os.path.join(home, '.config')
    return os.path.join(base, 'Khemeia', NAME)


def store():
    try:
        with open(path(), encoding='utf-8') as fh:
            d = json.load(fh)
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def write(d):
    p = path()
    try:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        tmp = p + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as fh:
            json.dump(d, fh, ensure_ascii=False, indent=1)
        os.replace(tmp, p)
        return True
    except OSError:                                          # a read-only home never stops the program
        return False


def put(key, value):
    d = store(); d[key] = value; return write(d)


def get(key, default=None):
    v = store().get(key)
    return default if v is None else v


def remember_project(path_, name=''):
    """The project you just opened goes to the top of the list every program shows."""
    p = os.path.abspath(path_)
    rows = [r for r in get('recent', []) if isinstance(r, dict) and os.path.normcase(str(r.get('path', ''))) != os.path.normcase(p)]
    rows.insert(0, dict(path=p, name=name or os.path.splitext(os.path.basename(p))[0], when=time.time()))
    put('recent', rows[:MOST_RECENT])
    return rows[:MOST_RECENT]


def recent_projects(existing_only=True):
    rows = [r for r in get('recent', []) if isinstance(r, dict) and r.get('path')]
    if existing_only:
        rows = [r for r in rows if os.path.isfile(str(r['path']))]
    return rows


def forget_project(path_):
    p = os.path.normcase(os.path.abspath(path_))
    put('recent', [r for r in get('recent', []) if os.path.normcase(str(r.get('path', ''))) != p])


def record_version(program, version):
    v = dict(get('versions', {})); v[str(program)] = dict(version=str(version), when=time.time())
    put('versions', v)


def versions():
    out = {}
    for k, v in (get('versions', {}) or {}).items():
        out[k] = str(v.get('version', '')) if isinstance(v, dict) else str(v)
    return out
