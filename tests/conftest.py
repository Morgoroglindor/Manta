"""Keeps the tests off the real machine: their own settings file, their own list of recent projects, and no call to
GitHub to ask whether a newer Manta is out."""
import os
import tempfile

_dir = tempfile.mkdtemp(prefix='manta-test-')
os.environ['MANTA_SETTINGS_FILE'] = os.path.join(_dir, 'settings.ini')
os.environ.setdefault('KHEMEIA_SHARED', os.path.join(_dir, 'shared.json'))
with open(os.environ['MANTA_SETTINGS_FILE'], 'w', encoding='utf-8') as f:
    f.write('[General]\nupdate_auto=false\n')                # nothing in a test ever asks GitHub
