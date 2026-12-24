"""machines.py - the computers calculations run on: WSL, this Windows computer, or a Linux machine over SSH (a server or a cluster with
Slurm / PBS). A Machine is what is saved (~/.config/manta/machines.json: never a password); connect(machine) gives the object that runs bash
on it and moves files. No Qt here.

Passwords and key passphrases are asked for and kept in memory only. A server not seen before raises UnknownHost with its fingerprint: the
window shows it and trust() stores the key; a key that changed is refused."""
import base64
import hashlib
import json
import os
import posixpath
import re
import shlex
import shutil
import stat
import subprocess
import sys
import threading
from dataclasses import asdict, dataclass, field

from . import settings as settings_mod

CONFIG_DIR = os.path.expanduser('~/.config/manta')
CONFIG = os.path.join(CONFIG_DIR, 'machines.json')
KNOWN_HOSTS = os.path.join(CONFIG_DIR, 'known_hosts')
QUEUES = ('none', 'slurm', 'pbs')
NO_WINDOW = 0x08000000 if sys.platform == 'win32' else 0


class MachineError(Exception):
    """Something the user can read and act on."""


class NeedPassword(MachineError):
    pass


class UnknownHost(MachineError):
    def __init__(self, host, key):
        self.host, self.key = host, key
        self.fingerprint = 'SHA256:' + base64.b64encode(hashlib.sha256(key.asbytes()).digest()).decode().rstrip('=')
        super().__init__(f'{host} is not known yet. Its key is {key.get_name()} {self.fingerprint}')


@dataclass
class Machine:
    name: str = ''
    kind: str = 'ssh'                                       # wsl, windows or ssh
    host: str = ''
    port: int = 22
    user: str = ''
    key: str = ''                                           # private key file ('' = the SSH agent and ~/.ssh)
    distro: str = ''
    jobs_dir: str = '~/orca-jobs'
    orca_dir: str = ''
    mpi_dir: str = ''
    mpi_version: str = ''
    extra_libs: list = field(default_factory=list)
    nprocs: int = 1
    maxcore: int = 1000
    ram_mb: int = 0
    queue: str = 'none'
    partition: str = ''
    walltime: str = '24:00:00'
    setup: str = ''                                         # shell lines before ORCA (module load ...)

    @property
    def system(self):
        return 'Windows' if self.kind == 'windows' else 'Linux'

    def orca(self):
        return os.path.join(self.orca_dir, 'orca.exe') if self.kind == 'windows' else posixpath.join(self.orca_dir, 'orca')

    def where(self):
        return {'wsl': f'WSL, {self.distro}', 'windows': 'this computer (Windows)'}.get(self.kind) or \
            f'{self.user}@{self.host}' + (f':{self.port}' if self.port != 22 else '') + (f', {self.queue.capitalize()}' if self.queue != 'none' else '')

    def problems(self):
        out = []
        if self.kind == 'ssh' and not (self.host and self.user):
            out.append('Give the address and the user name.')
        if not self.orca_dir and not (self.kind == 'ssh' and self.setup):
            out.append(f'ORCA was not found on {self.name}: set its folder in Machines.')
        if self.nprocs > 1 and not self.mpi_dir and self.kind != 'windows' and not self.setup:
            out.append(f'More than one core needs OpenMPI, and mpirun was not found on {self.name}.')
        if self.ram_mb and self.queue == 'none' and self.nprocs * self.maxcore > settings_mod.RAM_SHARE * self.ram_mb:
            out.append(f'{self.nprocs} cores x {self.maxcore} MB is more than {settings_mod.RAM_SHARE:.0%} of the {self.ram_mb} MB of {self.name}.')
        if self.queue != 'none' and not re.fullmatch(r'(\d+-)?\d{1,3}(:\d\d){1,2}', self.walltime):
            out.append('Write the time limit as hours:minutes:seconds, e.g. 24:00:00.')
        return out


def load(path=None):
    try:
        with open(path or CONFIG, encoding='utf-8') as f:
            return [Machine(**{k: v for k, v in d.items() if k in Machine.__dataclass_fields__}) for d in json.load(f)]
    except (OSError, ValueError, TypeError):
        return []


def save(machines, path=None):
    path = path or CONFIG; os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path + '.tmp', 'w', encoding='utf-8') as f:
        json.dump([asdict(m) for m in machines], f, indent=2)
    os.replace(path + '.tmp', path)


def deletable(path, home):
    """Whether a folder window may delete this: never the root, a top folder (/etc, /home, /mnt/c) or the home folder or one above it."""
    p, home = posixpath.normpath(path), posixpath.normpath(home)
    return p.startswith('/') and not p.startswith('//') and p.count('/') >= 3 and not (home + '/').startswith(p + '/') and '..' not in path.split('/')


def q(path):
    """A path for bash: quoted, with a leading ~ still meaning the home folder."""
    if path == '~':
        return '"$HOME"'
    return '"$HOME"/' + shlex.quote(path[2:]) if path.startswith('~/') else shlex.quote(path)


# ---------------------------------------------------------------------------------------------------------------- connections
class Wsl:
    """bash in a WSL distribution."""

    def __init__(self, m):
        self.m = m

    def run(self, script, data=b'', timeout=120):
        """bash runs the script; data is what it reads from its standard input. (exit code, output bytes, error text)"""
        try:
            r = subprocess.run(['wsl.exe', '-d', self.m.distro, '--exec', 'bash', '-s'], input=_wrap(script) + data, capture_output=True,
                               timeout=timeout, creationflags=NO_WINDOW)
        except FileNotFoundError:
            raise MachineError('WSL is not installed on this computer.')
        except subprocess.TimeoutExpired:
            raise MachineError(f'{self.m.name} did not answer in {timeout} s.')
        return r.returncode, r.stdout, _text(r.stderr)

    def shell(self):
        return ['wsl.exe', '-d', self.m.distro, '--cd', '~']

    def files(self):
        return WslFiles(self)

    def hold(self, unit):
        """WSL ends with its last window, and the job with it: a hidden process keeps it open while the job lives."""
        subprocess.Popen(['wsl.exe', '-d', self.m.distro, '--exec', 'bash', '-c', f'while systemctl --user is-active --quiet {unit}; do sleep 30; done'],
                         stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=NO_WINDOW)

    def close(self):
        pass


class Ssh:
    """bash and files over SSH (paramiko); one connection, opened when needed and again when it was lost."""

    def __init__(self, m):
        self.m, self.password, self._client, self._lock = m, None, None, threading.RLock()

    def client(self):
        import paramiko
        with self._lock:
            t = self._client.get_transport() if self._client else None
            if t is not None and t.is_active():
                return self._client
            c = paramiko.SSHClient()
            for p in (os.path.expanduser('~/.ssh/known_hosts'), KNOWN_HOSTS):
                if os.path.exists(p):
                    try:
                        c.load_host_keys(p) if p == KNOWN_HOSTS else c.load_system_host_keys(p)
                    except (OSError, paramiko.SSHException):
                        pass

            class Ask(paramiko.MissingHostKeyPolicy):
                def missing_host_key(self, client, hostname, key):
                    raise UnknownHost(hostname, key)
            c.set_missing_host_key_policy(Ask())
            try:
                c.connect(self.m.host, port=self.m.port, username=self.m.user, key_filename=self.m.key or None, password=self.password,
                          passphrase=self.password, timeout=15, banner_timeout=20, auth_timeout=30)
            except UnknownHost:
                c.close(); raise
            except paramiko.BadHostKeyException as e:
                c.close()
                raise MachineError(f'The key of {self.m.host} has CHANGED since the last time. Either the server was installed again or something '
                                   f'stands between you and it. Ask its administrator; the old key is in {KNOWN_HOSTS} or ~/.ssh/known_hosts.') from e
            except (paramiko.PasswordRequiredException, paramiko.AuthenticationException, paramiko.SSHException) as e:
                c.close()
                if isinstance(e, paramiko.AuthenticationException) or 'authentication' in str(e).lower() or 'passphrase' in str(e).lower():
                    again = self.password is not None; self.password = None
                    raise NeedPassword('The password was not accepted.' if again else f'{self.m.user}@{self.m.host} asks for a password.') from e
                raise MachineError(f'{self.m.host} did not answer as an SSH server: check the address and the port ({self.m.port}).'
                                   if 'banner' in str(e) or 'No existing session' in str(e) else f'{self.m.host}: {e}') from e
            except (OSError, EOFError) as e:
                c.close()
                raise MachineError(f'{self.m.host} could not be reached: {e}') from e
            c.get_transport().set_keepalive(30)
            self._client = c
            return c

    def trust(self, unknown):
        import paramiko
        os.makedirs(CONFIG_DIR, exist_ok=True); keys = paramiko.HostKeys()
        if os.path.exists(KNOWN_HOSTS):
            keys.load(KNOWN_HOSTS)
        keys.add(unknown.host, unknown.key.get_name(), unknown.key); keys.save(KNOWN_HOSTS)

    def run(self, script, data=b'', timeout=120):
        import socket
        ch = self.client().get_transport().open_session(timeout=20); ch.settimeout(timeout); err = bytearray()
        try:
            ch.exec_command('bash -s')

            def feed():
                try:
                    ch.sendall(_wrap(PROFILE + script) + data); ch.shutdown_write()
                except OSError:
                    pass

            def errors():
                try:
                    while (b := ch.recv_stderr(65536)):
                        err.extend(b)
                except OSError:
                    pass
            ts = [threading.Thread(target=f, daemon=True) for f in (feed, errors)]
            for t in ts:
                t.start()
            out = bytearray()
            while (b := ch.recv(65536)):
                out.extend(b)
            for t in ts:
                t.join(10)
            return ch.recv_exit_status(), bytes(out), _text(bytes(err))
        except (socket.timeout, TimeoutError):
            raise MachineError(f'{self.m.name} did not answer in {timeout} s.')
        finally:
            ch.close()

    def shell(self, cols=100, rows=30):
        ch = self.client().get_transport().open_session(timeout=20); ch.get_pty('xterm-256color', cols, rows); ch.invoke_shell()
        return ch

    def files(self):
        return SftpFiles(self)

    def close(self):
        with self._lock:
            if self._client:
                self._client.close(); self._client = None


# what a login shell reads (clusters put sbatch and module there), without a word on the output the answers come back on
PROFILE = '''here=$PWD; for f in /etc/profile "$HOME/.bash_profile" "$HOME/.bash_login" "$HOME/.profile"; do
  [ -f "$f" ] && . "$f" </dev/null >/dev/null 2>&1 && [ "$f" != /etc/profile ] && break; done; cd "$here"
'''


def _wrap(script):
    """In braces bash reads the whole script before it runs it, so what follows on the standard input is left for the commands."""
    return ('{\n' + script.replace('\r\n', '\n').strip() + '\nexit\n}\n').encode()


def _text(raw):
    return raw.decode('utf-16-le' if b'\0' in raw[:40] else 'utf-8', 'replace').strip()


_open = {}


def connect(m):
    """The connection of a machine (one for each, shared by the jobs, the files and the terminals)."""
    key = (m.kind, m.host, m.port, m.user, m.key, m.distro)
    if key not in _open:
        _open[key] = Ssh(m) if m.kind == 'ssh' else Wsl(m) if m.kind == 'wsl' else None
    if _open[key] is not None:
        _open[key].m = m
    return _open[key]


def close_all():
    for c in _open.values():
        if c is not None:
            c.close()
    _open.clear()


# ---------------------------------------------------------------------------------------------------------------- files
@dataclass
class Entry:
    name: str
    folder: bool
    size: int
    mtime: float
    link: bool = False


class SftpFiles:
    """The files of an SSH machine. Paths are those of the machine (/home/me/...)."""

    def __init__(self, conn):
        self.conn, self._s = conn, None

    def s(self):
        c = self.conn.client()
        if self._s is None or self._s.get_channel().closed or self._s.get_channel().get_transport() is not c.get_transport():
            self._s = c.open_sftp()
        return self._s

    def home(self):
        return self.s().normalize('.')

    def list(self, path):
        out = []
        for a in self.s().listdir_attr(path):
            mode, link = a.st_mode or 0, stat.S_ISLNK(a.st_mode or 0)
            if link:
                try:
                    mode = self.s().stat(posixpath.join(path, a.filename)).st_mode
                except OSError:
                    pass
            out.append(Entry(a.filename, stat.S_ISDIR(mode), a.st_size or 0, a.st_mtime or 0, link))
        return out

    def exists(self, path):
        try:
            self.s().lstat(path); return True
        except FileNotFoundError:
            return False

    def read(self, path):
        with self.s().open(path, 'rb') as f:
            f.prefetch(); return f.read()

    def write(self, path, data):
        """Through a second file, so a lost connection never leaves half of it in its place; its rights are kept."""
        tmp = path + '.manta-tmp'
        with self.s().open(tmp, 'wb') as f:
            f.set_pipelined(True); f.write(data)
        try:
            self.s().chmod(tmp, stat.S_IMODE(self.s().stat(path).st_mode))
        except OSError:
            pass
        self.s().posix_rename(tmp, path)

    def get(self, path, local, progress=None):
        self.s().get(path, local, callback=progress)

    def put(self, local, path, progress=None):
        self.s().put(local, path, callback=progress)

    def replace(self, a, b):
        self.s().posix_rename(a, b)

    def drop(self, path):
        """One file Manta itself put there."""
        self.s().remove(path)

    def close(self):
        if self._s is not None:
            self._s.close(); self._s = None

    def mkdir(self, path):
        self.s().mkdir(path)

    def rename(self, a, b):
        if self.exists(b):
            raise MachineError(f'{posixpath.basename(b)} is there already.')
        self.s().rename(a, b)

    def remove(self, path):
        """A file, a link (not what it points to) or a folder with everything in it."""
        if not deletable(path, self.home()):
            raise MachineError('Manta does not delete this folder.')
        self._remove(path)

    def _remove(self, path):
        if not stat.S_ISDIR(self.s().lstat(path).st_mode):
            self.s().remove(path); return
        for e in self.list(path):
            p = posixpath.join(path, e.name)
            self._remove(p) if e.folder and not e.link else self.s().remove(p)
        self.s().rmdir(path)


class WslFiles:
    """The files of a WSL distribution, through the \\\\wsl.localhost share."""

    def __init__(self, conn):
        self.conn = conn

    def w(self, path):
        return rf'\\wsl.localhost\{self.conn.m.distro}' + path.replace('/', '\\')

    def home(self):
        return self.conn.run('printf %s "$HOME"')[1].decode()

    def list(self, path):
        out = []
        with os.scandir(self.w(path)) as it:
            for e in it:
                try:
                    st = e.stat(); out.append(Entry(e.name, e.is_dir(), st.st_size, st.st_mtime, e.is_symlink()))
                except OSError:
                    out.append(Entry(e.name, False, 0, 0, True))
        return out

    def exists(self, path):
        return os.path.lexists(self.w(path))

    def read(self, path):
        with open(self.w(path), 'rb') as f:
            return f.read()

    def write(self, path, data):
        with open(self.w(path), 'wb') as f:
            f.write(data)

    def _copy(self, a, b, progress):
        total, done = os.path.getsize(a), 0
        with open(a, 'rb') as f, open(b, 'wb') as g:
            while (x := f.read(1 << 20)):
                g.write(x); done += len(x)
                if progress:
                    progress(done, total)

    def get(self, path, local, progress=None):
        self._copy(self.w(path), local, progress)

    def put(self, local, path, progress=None):
        self._copy(local, self.w(path), progress)

    def replace(self, a, b):
        os.replace(self.w(a), self.w(b))

    def drop(self, path):
        os.remove(self.w(path))

    def close(self):
        pass

    def mkdir(self, path):
        os.mkdir(self.w(path))

    def rename(self, a, b):
        if self.exists(b):
            raise MachineError(f'{posixpath.basename(b)} is there already.')
        os.rename(self.w(a), self.w(b))

    def remove(self, path):
        if not deletable(path, self.home()):
            raise MachineError('Manta does not delete this folder.')
        code, _o, err = self.conn.run(f'rm -rf -- {shlex.quote(posixpath.normpath(path))}', timeout=600)      # Linux's own: it never follows a link
        if code:
            raise MachineError(err or 'It could not be deleted.')


# ---------------------------------------------------------------------------------------------------------------- what a machine has
PROBE = r'''
v() { printf '%s=%s\n' "$1" "$2"; }
v home "$HOME"; v ram "$(awk '/MemTotal/{print int($2/1024)}' /proc/meminfo 2>/dev/null)"
c=$(lscpu -p=CORE,SOCKET 2>/dev/null | grep -v '^#' | sort -u | wc -l); [ "${c:-0}" -gt 0 ] || c=$(nproc 2>/dev/null || echo 1); v cores "$c"
for d in $(ls -d "$HOME"/orca* "$HOME"/*/orca* /opt/orca* /opt/*/orca* /usr/local/orca* 2>/dev/null) "$(dirname "$(readlink -f "$(command -v orca 2>/dev/null)" 2>/dev/null)" 2>/dev/null)"; do
  [ -x "$d/orca" ] && ls "$d"/orca_scf* >/dev/null 2>&1 && v orca "$(readlink -f "$d")"
done
for d in "$(dirname "$(command -v mpirun 2>/dev/null)" 2>/dev/null)" "$HOME"/openmpi*/bin /opt/openmpi*/bin /usr/lib64/openmpi/bin; do
  [ -x "$d/mpirun" ] && { v mpi "$d"; v mpiversion "$("$d/mpirun" --version 2>/dev/null | grep -oE '[0-9]+\.[0-9]+\.[0-9]+' | head -1)"; break; }
done
for d in "$HOME"/libcuest*/lib /usr/local/cuda/lib64; do [ -d "$d" ] && v lib "$d"; done
command -v sbatch >/dev/null && v queue slurm || { command -v qsub >/dev/null && v queue pbs; }
command -v sinfo >/dev/null && v partitions "$(sinfo -h -o %R 2>/dev/null | sort -u | tr '\n' ' ')"
true
'''


def probe(m):
    """Fills in what the machine has (ORCA, OpenMPI, cores, memory, queue); returns the list of partitions."""
    if m.kind == 'windows':
        m.orca_dir = m.orca_dir or find_windows_orca(); m.ram_mb = windows_ram()
        m.nprocs = max(1, min((os.cpu_count() or 2) // 2, 12)); m.maxcore = settings_mod.default_maxcore(m.ram_mb, m.nprocs); return []
    code, out, err = connect(m).run(PROBE, timeout=60); got = {}
    if code:
        raise MachineError(err or f'{m.name} could not be checked.')
    for line in out.decode('utf-8', 'replace').splitlines():
        k, _, v = line.partition('=')
        if v.strip():
            got.setdefault(k, []).append(v.strip())
    version = lambda d: [int(x) for x in re.findall(r'\d+', posixpath.basename(d))[:3]] or [0]
    orcas = sorted(dict.fromkeys(got.get('orca', [])), key=version, reverse=True)
    m.orca_dir = orcas[0] if orcas else m.orca_dir
    m.mpi_dir, m.mpi_version = got.get('mpi', [m.mpi_dir])[0], got.get('mpiversion', [m.mpi_version])[0]
    m.extra_libs = got.get('lib', m.extra_libs); m.ram_mb = int(got.get('ram', [0])[0]); m.queue = got.get('queue', ['none'])[0]
    m.nprocs = max(1, min(int(got.get('cores', [1])[0]), 12)); m.maxcore = settings_mod.default_maxcore(m.ram_mb, m.nprocs)
    return got.get('partitions', [''])[0].split()


def distros():
    if sys.platform != 'win32' or not shutil.which('wsl.exe'):
        return []
    try:
        r = subprocess.run(['wsl.exe', '-l', '-q'], capture_output=True, timeout=30, creationflags=NO_WINDOW)
    except (OSError, subprocess.TimeoutExpired):
        return []
    return [d.strip() for d in _text(r.stdout).splitlines() if d.strip() and not d.startswith('docker-')] if r.returncode == 0 else []


def find_windows_orca():
    import glob
    w = shutil.which('orca.exe'); cands = [os.path.dirname(w)] if w else []
    for root in ('C:\\', os.environ.get('ProgramFiles', ''), os.path.expanduser('~'), os.environ.get('LOCALAPPDATA', '')):
        cands += glob.glob(os.path.join(root, 'orca*')) if root else []
    return next((d for d in cands if os.path.isfile(os.path.join(d, 'orca.exe')) and glob.glob(os.path.join(d, 'orca_scf*'))), '')


def windows_ram():
    if sys.platform != 'win32':
        return 0
    import ctypes

    class S(ctypes.Structure):
        _fields_ = [('len', ctypes.c_ulong), ('load', ctypes.c_ulong)] + [(n, ctypes.c_ulonglong) for n in 'total avail a b c d e'.split()]
    s = S(); s.len = ctypes.sizeof(S); ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(s))
    return s.total // 2**20


def first_machines():
    """What this Windows computer offers by itself: each WSL distribution with ORCA in it, and an ORCA for Windows."""
    out = []
    for d in distros():
        m = Machine(name=f'WSL ({d})', kind='wsl', distro=d)
        try:
            probe(m); m.queue = 'none'
        except MachineError:
            continue
        if m.orca_dir:
            out.append(m)
    if sys.platform == 'win32' and find_windows_orca():
        m = Machine(name='This computer', kind='windows', jobs_dir=''); probe(m); out.append(m)
    return out
