# -*- mode: python ; coding: utf-8 -*-
# Linux build of Manta. Run on Linux from the project folder:
#     python -m PyInstaller --noconfirm --clean packaging/linux/Manta.spec
# .github/workflows/linux.yml does this on GitHub's Linux machines and packs the result into an AppImage
# and a .tar.gz. PyInstaller cannot cross-compile, so a Linux build has to happen on Linux.
import os

from PyInstaller.utils.hooks import collect_all, collect_submodules

ROOT = os.path.abspath(os.path.join(SPECPATH, '..', '..'))
exec(open(os.path.join(ROOT, 'version.py'), encoding='utf-8').read())          # __version__

# Every module of the program itself, read from the folder rather than listed by hand: the Windows and macOS
# builds each keep their own list and both have silently fallen behind a new module more than once, which only
# shows up as a window that will not open in the packaged program.
NOT_MODULES = {'conftest.py', 'setup.py', 'manta_app.py'}
hiddenimports = sorted(f[:-3] for f in os.listdir(ROOT)
                       if f.endswith('.py') and f not in NOT_MODULES and not f.startswith('test_'))
datas, binaries = [], []
for pkg in ['orcaapp']:
    hiddenimports += collect_submodules(pkg)
for pkg in ['rdkit']:
    d, b, h = collect_all(pkg)
    datas += d; binaries += b; hiddenimports += h
datas += [(os.path.join(ROOT, src), dst) for src, dst in [('manta.ico', '.'), ('orcaapp/assets', 'orcaapp/assets'), ('orcaapp/fonts', 'orcaapp/fonts'), ('orcaapp/data', 'orcaapp/data')]
          if os.path.exists(os.path.join(ROOT, src))]

a = Analysis(
    [os.path.join(ROOT, 'manta_app.py')],
    pathex=[ROOT],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    excludes=['winpty', 'pywinpty', 'pandas', 'scipy', 'tkinter', 'PyQt5', 'PySide2', 'PySide6', 'IPython', 'ipywidgets', 'notebook', 'pytest'],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, [], exclude_binaries=True, name='Manta', debug=False, strip=False, upx=False,
          console=False)
coll = COLLECT(exe, a.binaries, a.datas, strip=False, upx=False, name='Manta')
