"""
scripts.py - the Scripts menu, shared by Diakris, Xpectra, Kekulex, Spinora and Manta.

Short Python files of your own, kept in a folder of yours and run inside the running program, with its window and its
open project in reach. It is for the jobs a program cannot be asked to have a button for: rename every file of a
project the way your group does, write out one number from forty runs, take a reading from each spectrum and put it
in a file the next program understands.

A script is an ordinary .py file. Its first line of docstring becomes the name in the menu, so

    \"\"\"Every peak of the open run, into peaks.csv\"\"\"
    import csv
    ...

appears as "Every peak of the open run, into peaks.csv". What a script is given:

    win       the program's main window, with everything on it
    program   the program's name, as a string
    project   the project last opened, or None (project.py's Project; save() writes it back)
    say       say('...') puts a line in front of the person running it
    folder    the scripts folder itself, for a script that keeps a file of its own beside it

Scripts are run with exec in the running program, so one can do whatever the program can. They come from a folder on
this machine that only its owner writes to, and they run when that person picks one from the menu - never on their
own, never from a project, and never from anything that arrives from outside. Nothing here downloads or fetches a
script, and a project cannot carry one.

An error in a script is caught and shown with its traceback: a script of one's own, half written, must not take the
program down with it.
"""
import os
import traceback

EXAMPLE = '''"""An example: what the program knows right now"""
# Every script is given: win, program, project, say, folder. Delete this file if you like - it is only an example.
lines = [f'This is {program}.']

if project is not None:
    lines.append(f"The project last opened is {project.data.get('name') or project.path}, "
                 f"with {len(project.data.get('files') or [])} file(s) and "
                 f"{len(project.data.get('results') or [])} result(s) in it.")
else:
    lines.append('No project has been opened yet.')

lines.append(f'Scripts of your own go in {folder}.')
say('\\n'.join(lines))
'''


def folder(program=''):
    """Where this program's scripts live: beside its log, or wherever it has been pointed instead.

    KHEMEIA_SCRIPTS_DIR=path puts them there, in any of the five - the tests use it, and so can anyone who keeps
    their scripts with the rest of their work. Manta has no settings of the kind the others share, so the variable is
    the only way to move its folder.
    """
    set_to = str(os.environ.get('KHEMEIA_SCRIPTS_DIR') or '')
    if not set_to:
        try:
            import theme
            set_to = str(theme.settings().value('scripts_dir', '') or '')
        except Exception:                                    # Manta's theme is a stub; a folder is not worth an error
            set_to = ''
    if set_to:
        return set_to
    try:
        import applog
        base = applog.LOG_DIR
    except Exception:
        base = os.path.join(os.environ.get('APPDATA') or os.path.expanduser('~/.config'), program or 'Khemeia')
    return os.path.join(base, 'scripts')


def make_folder(program='', example=True):
    """The folder, made if it is not there yet, with one example script inside it the first time."""
    d = folder(program)
    first = not os.path.isdir(d)
    os.makedirs(d, exist_ok=True)
    if first and example:
        try:
            with open(os.path.join(d, 'example.py'), 'w', encoding='utf-8') as fh:
                fh.write(EXAMPLE)
        except OSError:
            pass
    return d


def label_of(path):
    """A script's name for the menu: its first line of docstring, or else the file's own name."""
    try:
        with open(path, encoding='utf-8', errors='replace') as fh:
            head = fh.read(2000)
    except OSError:
        return os.path.splitext(os.path.basename(path))[0]
    for quote in ('"""', "'''"):
        i = head.find(quote)
        if i >= 0 and not head[:i].strip().startswith(('import', 'from', '#')):
            line = head[i + 3:].lstrip('\n').split('\n', 1)[0].replace(quote, '').strip()
            if line:
                return line
    return os.path.splitext(os.path.basename(path))[0]


def found(program=''):
    """The scripts there are: [(path, name), ...], by name. The folder is not made just to look in it."""
    d = folder(program)
    if not os.path.isdir(d):
        return []
    out = []
    for name in sorted(os.listdir(d)):
        path = os.path.join(d, name)
        if name.endswith('.py') and not name.startswith('_') and os.path.isfile(path):
            out.append((path, label_of(path)))
    return sorted(out, key=lambda x: x[1].lower())


def api(win, program='', project=None, say=None):
    """What a script is given. Kept small on purpose, and the same in every program."""
    return dict(win=win, program=program, project=project, folder=folder(program),
                say=say or (lambda text: None), __name__='__script__')


def run(path, names):
    """Run one script with those names in reach. (True, '') or (False, the traceback)."""
    try:
        with open(path, encoding='utf-8') as fh:
            source = fh.read()
        code = compile(source, path, 'exec')
    except (OSError, SyntaxError) as e:
        return False, f'{type(e).__name__}: {e}'
    try:
        exec(code, dict(names))                             # its own namespace: a script cannot alter the program's
    except Exception as e:
        tb = e.__traceback__.tb_next or e.__traceback__      # start at the script, not at the line that ran it
        return False, ''.join(traceback.format_exception(type(e), e, tb))
    return True, ''
