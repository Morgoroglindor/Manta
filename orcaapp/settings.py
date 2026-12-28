"""settings.py - where ORCA, MPI and the job folder are, how many cores and how much memory to use; detection of all of
it and the JSON file it is kept in (~/.config/orca-app/settings.json). No Qt here."""
import glob
import json
import os
import platform
import re
import shutil
import subprocess
from dataclasses import asdict, dataclass, field

from . import safe

CONFIG = os.path.expanduser('~/.config/manta/settings.json')
OLD_CONFIG = os.path.expanduser('~/.config/orca-app/settings.json')     # before the app was named Manta
RAM_SHARE = 0.8           # the manual: ORCA can use more than %MaxCore, so give it only 75-80 % of the physical memory
CC_MAXCORE = 8000         # the manual: coupled cluster wants at least 8000 MB per core
SYSTEMS = ('Linux', 'WSL', 'macOS', 'Windows')


@dataclass
class Settings:
    system: str = ''                                        # one of SYSTEMS
    orca_dir: str = ''                                      # folder holding the orca binary
    mpi_dir: str = ''                                       # folder holding mpirun ('' = not found / serial only)
    mpi_version: str = ''
    extra_libs: list = field(default_factory=list)          # extra LD_LIBRARY_PATH folders (e.g. NVIDIA cuEST)
    kekulex_dir: str = ''                                   # Kekulex source folder, to read .sed drawings
    manual_dir: str = ''                                    # where the ORCA manual was put ('' = look in the usual places)
    jobs_dir: str = os.path.normpath(os.path.expanduser('~/orca-jobs'))
    nprocs: int = 1
    maxcore: int = 1000                                     # MB per process
    ram_mb: int = 0
    font_size: int = 12                                     # interface text size (pt), View menu
    theme: str = 'system'                                   # 'light', 'dark' or 'system' (as Windows is), View menu
    accent: str = 'Navy'                                    # one of theme.ACCENTS, View menu
    terminal_colours: str = 'Navy'                          # one of terminal.SCHEMES, 'Match the window' or 'Your own colours'
    terminal_own: dict = field(default_factory=dict)        # back, fore, cursor of Your own colours

    def orca(self):
        return os.path.join(self.orca_dir, 'orca.exe' if self.system == 'Windows' else 'orca')

    def problems(self):
        """Things that stop a run, as readable sentences (empty when all is well)."""
        out = []
        if self.system == 'Windows':                        # there the machines say what they lack
            return out
        if not self.orca_dir or not os.path.isfile(self.orca()):
            out.append('ORCA was not found: set the folder that holds the orca program.')
        if self.nprocs > 1 and not self.mpi_dir and self.system != 'Windows':
            out.append('More than one core needs OpenMPI, and mpirun was not found.')
        if self.ram_mb and self.nprocs * self.maxcore > RAM_SHARE * self.ram_mb:
            out.append(f'{self.nprocs} cores x {self.maxcore} MB is more than {RAM_SHARE:.0%} of the {self.ram_mb} MB '
                       'of RAM; ORCA uses more than %maxcore, so jobs could be killed.')
        return out

    def warnings(self):
        out = []
        need = orca_mpi_version(self.orca_dir)
        if need and self.mpi_version and need.split('.')[0] != self.mpi_version.split('.')[0]:
            out.append(f'ORCA was built with OpenMPI {need} and the system has {self.mpi_version}; '
                       'a different major version may fail.')
        if self.system == 'WSL':
            out.append('WSL shuts down when its last window closes, and running jobs stop with it: keep a WSL '
                       'terminal open, or set vmIdleTimeout=-1 in %UserProfile%\\.wslconfig.')
        return out

    def save(self, path=CONFIG):
        """Written beside the old file and put in its place at the end: a write cut short leaves the old one whole."""
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path + '.tmp', 'w', encoding='utf-8') as f:
            json.dump(asdict(self), f, indent=2)
        safe.replace(path + '.tmp', path)

    @classmethod
    def load(cls, path=CONFIG):
        """The settings, or None when there are none to read - a file half written by a machine that went off counts
        as none, so Manta opens on what it detects instead of not opening at all."""
        if not os.path.exists(path) and path == CONFIG and os.path.exists(OLD_CONFIG):
            path = OLD_CONFIG
        if not os.path.exists(path):
            return None
        try:
            with open(path, encoding='utf-8') as f:
                d = json.load(f)
            if not isinstance(d, dict):
                return None
            return cls(**{k: v for k, v in d.items() if k in cls.__dataclass_fields__})
        except (OSError, ValueError, TypeError):
            return None


def detect_system():
    s = platform.system()
    if s == 'Darwin':
        return 'macOS'
    if s == 'Windows':
        return 'Windows'
    try:
        if 'microsoft' in open('/proc/version').read().lower():
            return 'WSL'
    except OSError:
        pass
    return 'Linux'


def ram_mb():
    try:
        for line in open('/proc/meminfo'):
            if line.startswith('MemTotal'):
                return int(line.split()[1]) // 1024
    except OSError:
        pass
    try:                                                    # macOS
        return int(subprocess.run(['sysctl', '-n', 'hw.memsize'], capture_output=True, text=True).stdout) // 2**20
    except (OSError, ValueError):
        return 0


def physical_cores():
    """Physical cores (hyper-threads do not help ORCA); falls back to the logical count."""
    try:
        pairs = set()
        core = phys = None
        for line in open('/proc/cpuinfo'):
            if line.startswith('physical id'):
                phys = line.split(':')[1].strip()
            elif line.startswith('core id'):
                core = line.split(':')[1].strip()
                pairs.add((phys, core))
        if pairs:
            return len(pairs)
    except OSError:
        pass
    return os.cpu_count() or 1


def find_orca():
    """Folders that hold an ORCA install, newest version first."""
    hits = []
    w = shutil.which('orca')
    if w and not w.startswith('/usr/bin'):                  # /usr/bin/orca is the GNOME screen reader
        hits.append(os.path.dirname(os.path.realpath(w)))
    roots = [os.path.expanduser('~'), '/opt', '/usr/local', '/Applications', os.path.expanduser('~/Applications')]
    for r in roots:
        for d in glob.glob(os.path.join(r, 'orca*')) + glob.glob(os.path.join(r, '*', 'orca*')):
            if os.path.isdir(d) and os.path.isfile(os.path.join(d, 'orca')) and \
                    glob.glob(os.path.join(d, 'orca_scf*')):       # ORCA 7 has orca_scfgrad, no orca_scf
                hits.append(os.path.realpath(d))
    seen = []
    for h in hits:
        if h not in seen:
            seen.append(h)
    return sorted(seen, key=lambda d: [int(x) for x in re.findall(r'\d+', os.path.basename(d))[:3]] or [0],
                  reverse=True)


def orca_mpi_version(orca_dir):
    """The OpenMPI version the ORCA build names (…_openmpi418_… -> '4.1.8')."""
    m = re.search(r'openmpi(\d)(\d)(\d+)', os.path.basename(orca_dir or ''))
    return '.'.join(m.groups()) if m else ''


def find_mpi():
    """(folder holding mpirun, version) or ('', '')."""
    cands = []
    w = shutil.which('mpirun')
    if w:
        cands.append(os.path.dirname(os.path.realpath(w)))
    cands += glob.glob(os.path.expanduser('~/openmpi*/bin')) + glob.glob('/opt/openmpi*/bin') + \
        glob.glob('/usr/lib64/openmpi*/bin') + ['/opt/homebrew/bin', '/usr/local/bin', '/usr/lib64/openmpi/bin']
    for d in cands:
        exe = os.path.join(d, 'mpirun')
        if os.path.isfile(exe):
            try:
                out = subprocess.run([exe, '--version'], capture_output=True, text=True, timeout=20).stdout
            except (OSError, subprocess.TimeoutExpired):
                continue
            m = re.search(r'Open MPI\)?\s*v?(\d+\.\d+\.\d+)', out) or re.search(r'(\d+\.\d+\.\d+)', out)
            if 'open' in out.lower():
                return d, m.group(1) if m else ''
    return '', ''


def find_extra_libs():
    """Library folders ORCA builds may need beside their own lib/ (NVIDIA cuEST for the CUDA builds, CUDA itself)."""
    out = [d for d in glob.glob(os.path.expanduser('~/libcuest*/lib')) if os.path.isdir(d)]
    if os.path.isdir('/usr/local/cuda/lib64'):
        out.append('/usr/local/cuda/lib64')
    return out


def find_kekulex():
    for d in (glob.glob('/mnt/c/Users/*/Desktop/Programs/Kekulex') + glob.glob(os.path.expanduser('~/Desktop/Programs/Kekulex')) + glob.glob('/mnt/c/Users/*/Desktop/Kekulex_project')
              + glob.glob(os.path.expanduser('~/Kekulex*'))):
        if os.path.isfile(os.path.join(d, 'chem.py')) and os.path.isfile(os.path.join(d, 'model.py')):
            return d
    return ''


def detect():
    """Best guess at every setting, for the first-run dialog."""
    s = Settings(system=detect_system(), ram_mb=ram_mb())
    orcas = find_orca()
    s.orca_dir = orcas[0] if orcas else ''
    s.mpi_dir, s.mpi_version = find_mpi()
    s.extra_libs = find_extra_libs()
    s.kekulex_dir = find_kekulex()
    s.nprocs = max(1, min(physical_cores(), 12))
    s.maxcore = default_maxcore(s.ram_mb, s.nprocs)
    return s


def default_maxcore(ram, nprocs):
    """MB per process: the manual's 75-80 % of the RAM shared out, rounded down to 100 MB, between 500 and 4096
    (ORCA's own default, enough for most DFT)."""
    if not ram:
        return 1000
    return int(max(500, min(4096, 0.75 * ram / max(1, nprocs))) // 100 * 100)


def orca_version(orca_dir):
    """'7.0.0' from the install folder name (orca_7_0_0_...), or ''."""
    import re as _re
    m = _re.search(r'orca[_-]?(\d+)[_.](\d+)[_.](\d+)', os.path.basename(orca_dir or ''))
    return '.'.join(m.groups()) if m else ''


def install_desktop_entry():
    """A start-menu entry for Manta (on WSL, WSLg puts it in the Windows Start menu)."""
    from . import theme
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    icon = os.path.expanduser('~/.local/share/icons/manta.png')
    os.makedirs(os.path.dirname(icon), exist_ok=True)
    theme.png(icon, 256)
    path = os.path.expanduser('~/.local/share/applications/manta.desktop')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        f.write('[Desktop Entry]\nType=Application\nName=Manta\nComment=ORCA calculations from a drawing to a spectrum\n'
                f'Exec={os.path.join(here, "manta")}\nIcon={icon}\nTerminal=false\nStartupWMClass=Manta\nCategories=Science;Chemistry;\n')
    return path
