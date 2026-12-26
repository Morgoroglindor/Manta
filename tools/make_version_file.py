"""make_version_file.py - writes the details Windows shows in a file's Properties, for PyInstaller to put in the .exe.

    python tools/make_version_file.py "Diakris" "Chromatography and mass spectrometry"

Writes version_info.txt beside it, taking the version from version.py. BUILD_INSTALLER.bat passes it to PyInstaller
as --version-file, so right-clicking the program and asking for its properties names it and says which build it is.
Without this every one of the five programs showed a blank Details tab, and there was no way to tell from the file
alone which build a computer was running.
"""
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)

from version import __version__                                                 # noqa: E402

SUITE = 'Khemeia'                                                               # the name the five programs go under

TEMPLATE = '''# Written by tools/make_version_file.py - do not edit by hand.
VSVersionInfo(
  ffi=FixedFileInfo(filevers=%(numbers)s, prodvers=%(numbers)s, mask=0x3f, flags=0x0, OS=0x40004, fileType=0x1,
                    subtype=0x0, date=(0, 0)),
  kids=[
    StringFileInfo([StringTable('040904B0', [
        StringStruct('CompanyName', %(suite)r),
        StringStruct('FileDescription', %(description)r),
        StringStruct('FileVersion', %(version)r),
        StringStruct('InternalName', %(name)r),
        StringStruct('OriginalFilename', %(exe)r),
        StringStruct('ProductName', %(name)r),
        StringStruct('ProductVersion', %(version)r),
    ])]),
    VarFileInfo([VarStruct('Translation', [1033, 1200])]),
  ]
)
'''


def numbers(version):
    """'1.8.1' -> (1, 8, 1, 0): Windows wants exactly four of them."""
    parts = [int(x) for x in version.split('.') if x.isdigit()]
    return tuple((parts + [0, 0, 0, 0])[:4])


def write(name, description, out=None):
    out = out or os.path.join(HERE, 'version_info.txt')
    text = TEMPLATE % dict(numbers=numbers(__version__), suite=SUITE, description=description, version=__version__,
                           name=name, exe=name + '.exe')
    with open(out, 'w', encoding='utf-8') as f:
        f.write(text)
    return out


if __name__ == '__main__':
    if len(sys.argv) < 3:
        raise SystemExit('usage: make_version_file.py "<Name>" "<what it is>" [outfile]')
    print(write(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None))
