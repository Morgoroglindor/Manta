"""runner.py - writes a job folder (start.xyz, the inputs, run.sh, job.json) and runs it in the background so it
survives the app closing: as a systemd user unit when there is one, else with setsid/nohup. Jobs wait for each other
on a lock file, so only one ORCA run uses the cores at a time. run.sh retries a step that segfaulted, restarting an
optimisation from its last geometry (ORCA 7's orca_guess_mpi crashes at random mid-optimisation), and stops the job
when the DFT optimisation runs out of cycles. No Qt here."""
import json
import os
import re
import shutil
import signal
import subprocess
import time

QUEUE_LOCK = os.path.expanduser('~/.local/state/manta/queue.lock')


def safe_name(name):
    return re.sub(r'[^A-Za-z0-9_.-]+', '_', name).strip('_') or 'job'


def unique_dir(jobs_dir, name):
    base = os.path.join(jobs_dir, safe_name(name))
    d, k = base, 2
    while os.path.exists(d):
        d, k = f'{base}_{k}', k + 1
    return d


def script(settings, steps):
    """run.sh for the steps (bash; works on Linux and macOS)."""
    orca = settings.orca()
    libs = [os.path.join(settings.orca_dir, 'lib')] + list(settings.extra_libs)
    if settings.mpi_dir:
        libs.append(os.path.join(os.path.dirname(settings.mpi_dir), 'lib'))
    libvar = 'DYLD_LIBRARY_PATH' if settings.system == 'macOS' else 'LD_LIBRARY_PATH'
    path = ':'.join(p for p in (settings.orca_dir, settings.mpi_dir) if p)
    lines = ['#!/bin/bash', '# Written by Manta. Runs every step in order; status.log tells the app how far it got.',
             'cd "$(dirname "$0")"',
             f'export PATH="{path}:$PATH"', f'export {libvar}="{":".join(libs)}:${libvar}"',
             f'ORCA="{orca}"', 'echo $$ > run.pid', 'log() { echo "$(date +%s) $*" >> status.log; }',
             'log QUEUED', f'mkdir -p "{os.path.dirname(QUEUE_LOCK)}"',
             f'if command -v flock >/dev/null; then exec 9>"{QUEUE_LOCK}"; flock 9; fi',
             'run_step() {', '  s=$1; opt=$2; must=$3', '  log START $s',
             '  for try in 1 2 3; do',
             '    "$ORCA" $s.inp > $s.out 2>&1',
             '    if grep -q "ORCA TERMINATED NORMALLY" $s.out; then',
             '      # ORCA also ends normally when it runs out of cycles: do not build on that geometry',
             '      if [ "$must" = 1 ] && ! grep -q "THE OPTIMIZATION HAS CONVERGED" $s.out; then',
             '        log FAILED $s not converged; return 1',
             '      fi',
             '      log OK $s; return 0', '    fi',
             '    if grep -qE "Segmentation fault|signal 11" $s.out; then',
             '      cp $s.out $s.out.crash$try',
             '      if [ "$opt" = 1 ] && [ -s $s.xyz ]; then',
             '        cp $s.xyz ${s}_restart.xyz',
             '        sed -i.bak -E "s#^(\\* *xyzfile +[-0-9]+ +[0-9]+ +).*#\\1${s}_restart.xyz#" $s.inp',
             '      fi',
             '      log RETRY $s; continue', '    fi', '    break', '  done',
             '  log FAILED $s; return 1', '}']
    for st in steps:
        lines += st.before
        lines.append(f'run_step {st.name} {1 if st.makes_geometry else 0} '
                     f'{1 if st.makes_geometry and not st.name.endswith("xtb_opt") else 0} || exit 1')
    lines.append('log DONE')
    return '\n'.join(lines) + '\n'


def prepare(settings, structure, steps, name, calc=None):
    """Writes the job folder; returns its path."""
    d = unique_dir(settings.jobs_dir, name)
    os.makedirs(d)
    with open(os.path.join(d, 'start.xyz'), 'w') as f:
        f.write(structure.xyz_text(f'{structure.name} charge {structure.charge} mult {structure.mult}'))
    for st in steps:
        with open(os.path.join(d, st.name + '.inp'), 'w') as f:
            f.write(st.text)
    with open(os.path.join(d, 'run.sh'), 'w') as f:
        f.write(script(settings, steps))
    os.chmod(os.path.join(d, 'run.sh'), 0o755)
    meta = {'name': os.path.basename(d), 'created': time.time(), 'molecule': structure.name,
            'formula': structure.formula(), 'smiles': structure.smiles(), 'charge': structure.charge,
            'mult': structure.mult, 'geometry': structure.method,
            'steps': [{'name': s.name, 'title': s.title} for s in steps],
            'calc': calc.__dict__ if calc is not None else {}, 'launcher': '', 'unit': ''}
    write_meta(d, meta)
    return d


def write_meta(d, meta):
    with open(os.path.join(d, 'job.json'), 'w') as f:
        json.dump(meta, f, indent=2)


def read_meta(d):
    try:
        with open(os.path.join(d, 'job.json')) as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def _systemd_user():
    if not shutil.which('systemd-run'):
        return False
    r = subprocess.run(['systemctl', '--user', 'is-system-running'], capture_output=True, text=True)
    return r.stdout.strip() in ('running', 'degraded', 'starting')


def start(d):
    """Starts run.sh in the background; returns how ('systemd' or 'setsid')."""
    meta = read_meta(d)
    if _systemd_user():
        unit = 'manta-' + safe_name(meta['name']) + '-' + str(int(time.time()))
        subprocess.run(['systemd-run', '--user', '--quiet', f'--unit={unit}', f'--working-directory={d}',
                        'bash', os.path.join(d, 'run.sh')], check=True, capture_output=True)
        meta['launcher'], meta['unit'] = 'systemd', unit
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


def alive(d, meta=None):
    meta = meta or read_meta(d) or {}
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
    """(state, current step, seconds running) with state one of: new, queued, running, done, failed, stopped."""
    meta = read_meta(d) or {}
    lines = [l.split() for l in open(os.path.join(d, 'status.log'))] if os.path.exists(
        os.path.join(d, 'status.log')) else []
    if not lines:
        return ('new' if not meta.get('launcher') else ('queued' if alive(d, meta) else 'stopped')), '', 0
    t0 = float(lines[0][0])
    last = lines[-1]
    word, step = last[1], (last[2] if len(last) > 2 else '')
    elapsed = (float(last[0]) if word in ('DONE', 'FAILED') else time.time()) - t0
    if word == 'DONE':
        return 'done', '', elapsed
    if word == 'FAILED':
        return 'failed', step, elapsed
    if not alive(d, meta):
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
    with open(os.path.join(d, 'status.log'), 'a') as f:
        f.write(f'{int(time.time())} FAILED cancelled\n')


def jobs(jobs_dir):
    """Job folders, newest first."""
    if not os.path.isdir(jobs_dir):
        return []
    out = [os.path.join(jobs_dir, n) for n in os.listdir(jobs_dir) if os.path.isfile(os.path.join(jobs_dir, n,
                                                                                                    'job.json'))]
    return sorted(out, key=lambda d: (read_meta(d) or {}).get('created', 0), reverse=True)
