"""runner.py - writes a job folder (start.xyz, the inputs, run.sh, job.json) and runs it in the background so it
survives the app closing: as a systemd user unit when there is one, else with setsid/nohup. Jobs wait for each other
on a lock file, so only one ORCA run uses the cores at a time. run.sh retries a step that segfaulted, restarting an
optimisation from its last geometry (ORCA 7's orca_guess_mpi crashes at random mid-optimisation), and stops the job
when the DFT optimisation runs out of cycles. No Qt here."""
import json
import os
import posixpath
import re
import secrets
import shutil
import signal
import subprocess
import sys
import time

from . import safe, parse
from . import settings as settings_mod
from . import structure as structure_mod

QUEUE_LOCK = os.path.expanduser('~/.local/state/manta/queue.lock')


# One step of run.sh. $1 step, $2 = 1 if it makes a geometry, $3 = 1 if that geometry has to be converged.
RUN_STEP = r'''
oom() { f=/sys/fs/cgroup$(cut -d: -f3- /proc/self/cgroup 2>/dev/null | tail -1)/memory.events
        [ -r "$f" ] && awk '$1=="oom_kill"{print $2}' "$f" || echo 0; }
converged() { grep -q "THE OPTIMIZATION HAS CONVERGED" $1.out; }
from_last_geometry() {     # restart an optimisation where it stopped
  [ -s $1.xyz ] || return 0
  cp $1.xyz ${1}_restart.xyz
  sed -i.bak -E "s#^(\* *xyzfile +[-0-9]+ +[0-9]+ +).*#\1${1}_restart.xyz#" $1.inp
}
rerun=0
run_step() {
  s=$1; opt=$2; must=$3
  if [ -s $s.out ]; then
    if [ $rerun = 0 ] && [ ! $s.inp -nt $s.out ] && grep -q "ORCA TERMINATED NORMALLY" $s.out \
       && { [ "$must" != 1 ] || converged $s; }; then log SKIP $s; return 0; fi      # done in an earlier run
    [ "$opt" = 1 ] && [ $rerun = 0 ] && from_last_geometry $s
  fi
  rerun=1
  log START $s
  for try in 1 2 3; do
    before=$(oom)
    "$ORCA" $s.inp > $s.out 2>&1
    if grep -q "ORCA TERMINATED NORMALLY" $s.out; then
      # ORCA also ends normally when it runs out of cycles: do not build on that geometry
      if [ "$must" = 1 ] && ! converged $s; then log FAILED $s not converged; return 1; fi
      log OK $s; return 0
    fi
    rm -f $s.*tmp* ${s}_*tmp*          # a killed ORCA leaves its scratch files, up to tens of GB
    cores=$(sed -nE 's/^%pal +nprocs +([0-9]+).*/\1/p' $s.inp)
    if [ "$(oom)" -gt "$before" ] && [ "${cores:-1}" -gt 1 ]; then      # over the memory cap: fewer processes
      cp $s.out $s.out.memory$try
      sed -i -E "s/^(%pal +nprocs +)[0-9]+/\1$((cores / 2))/" $s.inp
      [ "$opt" = 1 ] && from_last_geometry $s
      log RETRY $s out of memory, now $((cores / 2)) cores; continue
    fi
    if grep -qE "Segmentation fault|signal 11" $s.out; then
      cp $s.out $s.out.crash$try
      [ "$opt" = 1 ] && from_last_geometry $s
      log RETRY $s; continue
    fi
    break
  done
  log FAILED $s; return 1
}'''.strip().splitlines()


def safe_name(name):
    return re.sub(r'[^A-Za-z0-9_.-]+', '_', name).strip('_') or 'job'


def unique_dir(jobs_dir, name):
    base = os.path.join(jobs_dir, safe_name(name))
    d, k = base, 2
    while os.path.exists(d):
        d, k = f'{base}_{k}', k + 1
    return d


def script(settings, steps, lock=None, setup='', head=(), folder='"$(dirname "$0")"'):
    """run.sh for the steps (bash; works on Linux and macOS). settings: Settings, or the Machine it will run on (the paths are that
    computer's). lock: the file jobs wait on, '' for none; head: a cluster's lines, straight after the first; setup: lines before ORCA."""
    lock = QUEUE_LOCK if lock is None else lock
    orca = settings.orca()
    libs = [posixpath.join(settings.orca_dir, 'lib')] + list(settings.extra_libs)
    if settings.mpi_dir:
        libs.append(posixpath.join(posixpath.dirname(settings.mpi_dir), 'lib'))
    libvar = 'DYLD_LIBRARY_PATH' if settings.system == 'macOS' else 'LD_LIBRARY_PATH'
    path = ':'.join(p for p in (settings.orca_dir, settings.mpi_dir) if p)
    lines = ['#!/bin/bash', *head, '# Written by Manta. Runs every step in order; status.log tells the app how far it got.',
             f'cd {folder}',
             # a cluster defines "module" at login; its profile may change the folder
             *(['here=$PWD; [ -f /etc/profile ] && . /etc/profile >/dev/null 2>&1; cd "$here"', *setup.splitlines()] if setup else []),
             f'export PATH="{path}:$PATH"', f'export {libvar}="{":".join(libs)}:${libvar}"',
             f'ORCA="{orca}"' if settings.orca_dir else 'ORCA="$(command -v orca)"      # from the lines above', 'echo $$ > run.pid', 'log() { echo "$(date +%s) $*" >> status.log; }',
             'log QUEUED',
             *([f'mkdir -p "{posixpath.dirname(lock)}"', f'if command -v flock >/dev/null; then exec 9>"{lock}"; flock 9; fi'] if lock else []),
             *RUN_STEP]
    for st in steps:
        lines += st.before
        lines += [' || '.join(f'cp "{a}" "{to}" 2>/dev/null' for a in names) + f' || {{ log FAILED {st.name} no {to}; exit 1; }}' for names, to in st.copies]
        lines.append(f'run_step {st.name} {1 if st.makes_geometry else 0} '
                     f'{1 if st.makes_geometry and not st.name.endswith("xtb_opt") else 0} || exit 1')
    lines.append('log DONE')
    return '\n'.join(lines) + '\n'


def prepare(settings, structure, steps, name, calc=None, machine=None, files=None, group=''):
    """Writes the job folder; returns its path. machine: where it will run, when that is not this computer's own bash.
    files: {name: text} the inputs read besides start.xyz; group: jobs made together have the same."""
    # everything that can fail is worked out before the folder exists, so a failure leaves no half-written job behind
    start_xyz = structure.xyz_text(f'{structure.name} charge {structure.charge} mult {structure.mult}')
    about = {'molecule': structure.name, 'formula': structure.formula(), 'smiles': structure.best_smiles(),
             'charge': structure.charge, 'mult': structure.mult, 'geometry': structure.method}
    d = unique_dir(settings.jobs_dir, name)
    os.makedirs(d)
    with open(os.path.join(d, 'start.xyz'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(start_xyz)
    for st in steps:
        with open(os.path.join(d, st.name + '.inp'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(st.text)
    for n, text in (files or {}).items():
        with open(os.path.join(d, n), 'w', encoding='utf-8', newline='\n') as f:
            f.write(text)
    if machine is not None:
        from . import remote
        win = machine.kind == 'windows'
        with open(os.path.join(d, 'run.ps1' if win else 'run.sh'), 'w', encoding='utf-8-sig' if win else 'utf-8', newline='\n') as f:
            f.write(remote.script_windows(machine, steps) if win else remote.script(machine, steps))
    else:
        with open(os.path.join(d, 'run.sh'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(script(settings, steps))
        os.chmod(os.path.join(d, 'run.sh'), 0o755)
    meta = {'name': os.path.basename(d), 'created': time.time(), **about,
            'steps': [{'name': s.name, 'title': s.title} for s in steps],
            'calc': calc.__dict__ if calc is not None else {}, 'launcher': '', 'unit': '',
            'machine': machine.name if machine is not None else ''}
    if group:
        meta['group'] = group
    write_meta(d, meta)
    return d


def write_meta(d, meta):
    p = os.path.join(d, 'job.json')
    with open(p + '.tmp', 'w', encoding='utf-8') as f:
        json.dump(meta, f, indent=2)
    safe.replace(p + '.tmp', p)


def read_meta(d):
    try:
        with open(os.path.join(d, 'job.json'), encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def set_experiment(d, nm):
    """Remembers the measured band maximum of a job (None forgets it)."""
    meta = read_meta(d)
    if meta is not None and meta.get('exp_nm') != nm:
        meta['exp_nm'] = nm
        write_meta(d, meta)


def comparison(jobs_dir):
    """[(job, calculated nm, experimental nm, f, step title)] of every job with a measured value and a spectrum."""
    out = []
    for d in jobs(jobs_dir):
        meta = read_meta(d) or {}
        if not meta.get('exp_nm'):
            continue
        for st in reversed(meta.get('steps', [])):
            r = parse.step_result(d, st['name'])
            if r['ok'] and r['states'] and 'esd' not in st['name']:
                s = parse.match_state(r['states'], meta['exp_nm'])
                out.append((meta['name'], s[2], meta['exp_nm'], s[3], st['title']))
                break
    return out


def job_shape(d):
    """structure.shape_notes of a job's last DFT-optimised geometry; [] when it has none."""
    meta = read_meta(d) or {}
    for st in reversed(meta.get('steps', [])):
        geo = os.path.join(d, st['name'] + '.xyz')
        if re.fullmatch(r'\d+_opt', st['name']) and os.path.exists(geo):
            return structure_mod.shape_notes(meta.get('smiles'), geo)
    return []


def _systemd_user():
    if not shutil.which('systemd-run'):
        return False
    r = subprocess.run(['systemctl', '--user', 'is-system-running'], capture_output=True, text=True)
    return r.stdout.strip() in ('running', 'degraded', 'starting')


def memory_cap(ram_mb):
    """systemd limits for a job: without them an ORCA step that needs more than the RAM can freeze the whole machine.
    Only the ORCA process is killed, so run.sh lives on and tries again with fewer cores."""
    if not ram_mb:
        return []
    return ['-p', f'MemoryMax={int(0.85 * ram_mb)}M', '-p', 'MemorySwapMax=1G', '-p', 'OOMPolicy=continue']


def keep_wsl_awake():
    """WSL ends the user session (and the jobs in it) with its last window. A hidden Windows process holds one open until
    no Manta job is left. Returns whether it was started."""
    ps = '/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe'
    distro = os.environ.get('WSL_DISTRO_NAME', '')
    if settings_mod.detect_system() != 'WSL' or not re.fullmatch(r'[\w.-]+', distro) or not os.path.exists(ps):
        return False
    path = os.path.join(os.path.dirname(QUEUE_LOCK), 'keep-awake.sh')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        f.write('#!/bin/bash\n# Written by Manta: holds a WSL session open while a job is queued or running.\n'
                f'exec 8>"{path}.lock"; flock -n 8 || exit 0\n'
                'busy() { systemctl --user list-units "manta-*" --state=active,activating --no-legend | grep -q .; }\n'
                'sleep 20\nwhile busy || { sleep 60; busy; }; do sleep 60; done\n')
    try:
        subprocess.run([ps, '-NoProfile', '-Command', 'Start-Process wsl.exe -WindowStyle Hidden -ArgumentList '
                        f"'-d','{distro}','-e','bash','{path}'"], timeout=30, capture_output=True, cwd='/mnt/c')
        return True
    except (OSError, subprocess.SubprocessError):
        return False


def clean_scratch(d):
    """Deletes ORCA's temporary files of a job that is not running; returns the bytes freed."""
    freed = 0
    for n in os.listdir(d):
        if re.search(r'\.tmp(\.|$)', n) and os.path.isfile(os.path.join(d, n)):
            freed += os.path.getsize(os.path.join(d, n))
            os.remove(os.path.join(d, n))
    return freed


def new_unit(name):
    """A systemd unit name for a run of this job, different for every run.

    Whole seconds are not enough. Restarting a job takes well under a second, so a second start in the same
    second produced the same name as the one before it: systemd would be asked for a unit that already exists,
    and nothing could tell the new run from the old one - the program read the finished run's state and called
    the new run dead.

    Milliseconds alone would do for a person restarting a job, but two Mantas can start one within the same
    millisecond, so there is a random tail as well. It is six bytes rather than the two tried first: with two the
    test that draws two hundred names in a tight loop found a collision about one run in three, which is what the
    birthday bound says for 65536 values and is far too little margin for a name a run is identified by.
    """
    return f'manta-{safe_name(name)}-{int(time.time() * 1000)}{secrets.token_hex(6)}'


def start(d):
    """Starts run.sh in the background; returns how ('systemd' or 'setsid')."""
    meta = read_meta(d)
    if _systemd_user():
        unit = new_unit(meta['name'])
        subprocess.run(['systemd-run', '--user', '--quiet', f'--unit={unit}', f'--working-directory={d}',
                        *memory_cap(settings_mod.ram_mb()),
                        'bash', os.path.join(d, 'run.sh')], check=True, capture_output=True)
        meta['launcher'], meta['unit'] = 'systemd', unit
        keep_wsl_awake()
    else:
        subprocess.Popen(['bash', os.path.join(d, 'run.sh')], cwd=d, stdin=subprocess.DEVNULL,
                         stdout=open(os.path.join(d, 'run.log'), 'w'), stderr=subprocess.STDOUT,
                         start_new_session=True)
        meta['launcher'] = 'setsid'
    meta['started'] = time.time()
    write_meta(d, meta)
    return meta['launcher']


def _pid(d):
    try:
        return int(open(os.path.join(d, 'run.pid')).read().strip())
    except (OSError, ValueError):
        return None


def windows_alive(pid):
    """Whether that process is a PowerShell still running (os.kill would end it on Windows)."""
    import ctypes
    k = ctypes.windll.kernel32; k.OpenProcess.restype = ctypes.c_void_p; h = k.OpenProcess(0x1000, False, pid)
    if not h:
        return False
    try:
        code, name, n = ctypes.c_ulong(), ctypes.create_unicode_buffer(1024), ctypes.c_ulong(1024); h = ctypes.c_void_p(h)
        k.GetExitCodeProcess(h, ctypes.byref(code)); k.QueryFullProcessImageNameW(h, 0, name, ctypes.byref(n))
        return code.value == 259 and name.value.lower().endswith('powershell.exe')
    finally:
        k.CloseHandle(h)


def alive(d, meta=None):
    meta = meta or read_meta(d) or {}
    try:                                                    # a job on another machine: as the last look at it found it
        with open(os.path.join(d, 'remote.json'), encoding='utf-8') as f:
            return bool(json.load(f).get('live'))
    except (OSError, ValueError):
        pass
    if sys.platform == 'win32':
        pid = _pid(d) if meta.get('launcher') == 'windows' else None
        return bool(pid) and windows_alive(pid)
    if meta.get('launcher') == 'systemd' and meta.get('unit'):
        r = subprocess.run(['systemctl', '--user', 'is-active', meta['unit']], capture_output=True, text=True)
        return r.stdout.strip() in ('active', 'activating')
    pid = _pid(d)
    if not pid:
        return False
    try:
        os.kill(pid, 0)
        return True
    except OSError:
        return False


def status(d):
    """(state, current step, seconds of work, or of waiting while queued) with state one of: new, queued, running, done, failed, stopped."""
    meta = read_meta(d) or {}
    try:
        lines = [l.split() for l in safe.read_text(os.path.join(d, 'status.log')).splitlines()]
    except FileNotFoundError:
        lines = []
    lines = [l for l in lines if len(l) > 1]
    if not lines:
        return ('new' if not meta.get('launcher') else ('queued' if alive(d, meta) else 'stopped')), '', 0
    last = lines[-1]
    word, step = last[1], (last[2] if len(last) > 2 else '')
    # a log that ends in DONE or FAILED is a job that stopped: asking the system whether it still runs costs a
    # systemctl process (about 10 ms on a busy machine) and the answer cannot change what is reported below
    live = False if word in ('DONE', 'FAILED') else alive(d, meta)
    elapsed, t0 = 0, None                                   # every run from its first step to its end, without the queue
    for i, l in enumerate(lines):
        if l[1] == 'START' and t0 is None:
            t0 = float(l[0])
        if t0 is not None and (l is last or lines[i + 1][1] == 'QUEUED'):
            now = l is last and live and word not in ('DONE', 'FAILED')
            elapsed += (time.time() if now else float(l[0])) - t0
            t0 = None
    if word == 'QUEUED' and live:
        elapsed = time.time() - float(last[0])
    if word == 'DONE':
        return 'done', '', elapsed
    if word == 'FAILED':
        return 'failed', step, elapsed
    if not live:
        return 'stopped', step, elapsed
    return ('queued' if word == 'QUEUED' else 'running'), step, elapsed


def cancel(d):
    meta = read_meta(d) or {}
    if meta.get('launcher') == 'systemd' and meta.get('unit'):
        subprocess.run(['systemctl', '--user', 'stop', meta['unit']], capture_output=True)
    else:
        pid = _pid(d)
        if pid:
            try:
                os.killpg(pid, signal.SIGTERM)
            except OSError:
                pass
    clean_scratch(d)
    with open(os.path.join(d, 'status.log'), 'a') as f:
        f.write(f'{int(time.time())} FAILED cancelled\n')


def jobs(jobs_dir):
    """Job folders, newest first."""
    if not os.path.isdir(jobs_dir):
        return []
    out = [os.path.join(jobs_dir, n) for n in os.listdir(jobs_dir) if os.path.isfile(os.path.join(jobs_dir, n,
                                                                                                    'job.json'))]
    return sorted(out, key=lambda d: (read_meta(d) or {}).get('created', 0), reverse=True)
