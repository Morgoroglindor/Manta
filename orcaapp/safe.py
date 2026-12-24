"""safe.py - files that one thread replaces while another reads them: Windows refuses either for a moment, so both try again."""
import os
import time


def _again(f):
    for k in range(60):
        try:
            return f()
        except PermissionError:
            if os.name != 'nt' or k == 59:
                raise
            time.sleep(0.05)


def replace(a, b):
    _again(lambda: os.replace(a, b))


def remove(p):
    _again(lambda: os.remove(p) if os.path.exists(p) else None)


def read_text(p, errors='replace'):
    def f():
        with open(p, encoding='utf-8', errors=errors) as fh:
            return fh.read()
    return _again(f)
