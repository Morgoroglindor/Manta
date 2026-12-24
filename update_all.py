"""
update_all.py - one place that says which of the five programs has a newer version out, and takes you to it.

    look(programs=None, fetch=None)     [dict(program, installed, latest, url, state, says)] - one line per program
    REPOS                               where each program is published

Each program asks GitHub only for its own latest release, nothing else is sent. The version you have is the one that
program last recorded when it ran (shared.py): a program that has never run on this computer says so instead of
guessing. Nothing is downloaded or installed here - the page is opened and the installer stays your decision.
"""
import json
import urllib.request

import shared

OWNER = 'Morgoroglindor'
REPOS = {p: f'{OWNER}/{p}' for p in shared.PROGRAMS}
TIMEOUT = 6


def latest(program, timeout=TIMEOUT):
    """dict(version, url) of the newest published release; raises when it cannot be read."""
    repo = REPOS[program]
    req = urllib.request.Request(f'https://api.github.com/repos/{repo}/releases/latest',
                                 headers={'User-Agent': program, 'Accept': 'application/vnd.github+json'})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        d = json.load(r)
    url = str(d.get('html_url') or '')
    if not url.startswith(f'https://github.com/{repo}/'):    # only ever that program's own page is opened
        url = f'https://github.com/{repo}/releases'
    return dict(version=str(d.get('tag_name') or ''), url=url)


def parse(v):
    import re
    m = re.search(r'\d+(?:\.\d+)*', str(v or ''))
    return tuple(int(x) for x in m.group(0).split('.')) if m else ()


def newer(a, b):
    a, b = parse(a), parse(b); n = max(len(a), len(b))
    return bool(a) and a + (0,) * (n - len(a)) > b + (0,) * (n - len(b))


def look(programs=None, fetch=None, here=None):
    """One line per program. fetch(program) stands in for GitHub in the tests.
    here: (name, version) of the program asking, which knows its own version for certain."""
    get = fetch or latest
    have = shared.versions()
    if here:
        have[here[0]] = here[1]
    out = []
    for p in (programs or shared.PROGRAMS):
        installed = have.get(p, '')
        row = dict(program=p, installed=installed, latest='', url=f'https://github.com/{REPOS[p]}/releases', state='', says='')
        try:
            info = get(p)
            row['latest'] = info.get('version', ''); row['url'] = info.get('url') or row['url']
        except Exception as e:
            row['state'] = 'unknown'
            row['says'] = f'The list of versions could not be read ({type(e).__name__}).'
            out.append(row); continue
        if not installed:
            row['state'] = 'not seen'
            row['says'] = f"{row['latest'].lstrip('vV') or 'A version'} is published. This program has not run on this computer yet."
        elif newer(row['latest'], installed):
            row['state'] = 'newer'
            row['says'] = f"{row['latest'].lstrip('vV')} is out; you have {installed}."
        else:
            row['state'] = 'current'
            row['says'] = f'{installed} is the newest version.'
        out.append(row)
    return out


def summary(rows):
    n = sum(1 for r in rows if r['state'] == 'newer')
    unknown = sum(1 for r in rows if r['state'] == 'unknown')
    if n:
        return f"{n} of the programs {'has' if n == 1 else 'have'} a newer version: " + \
            ', '.join(r['program'] for r in rows if r['state'] == 'newer') + '.'
    if unknown == len(rows):
        return 'No version could be read: there may be no connection.'
    return 'Every program on this computer is up to date.'
