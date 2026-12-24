"""remote.py - jobs that run on a machine (machines.py) while this computer keeps a copy of their folder, so the job list and the results read
files that are here. The job goes on without Manta, and for SSH without this computer; sync() brings back what changed. No Qt here.

Beside job.json the copy has remote.json: {machine, dir, live, id, files: {name: [size, time]}}."""
import io
import json
import os
import posixpath
import re
import shlex
import subprocess
import tarfile
import threading
import time
from collections import defaultdict

from . import machines, runner, safe
from .machines import MachineError, q

LOCK = '$HOME/.local/state/manta/queue.lock'                # the same file Manta on Linux uses: they wait for each other
MAX_FILE = 60 * 2**20                                       # bigger files (orbitals, densities) stay on the machine
BIG = 3 * 2**20                                            # of a running job, bigger files come every five minutes
SKIP = re.compile(r'\.tmp|_tmp|\.gbw$|\.densities|\.(cis|loc|unso|uco|bibtex)$|^job\.json$|^remote\.json$|^run\.pid$')

_locks = defaultdict(threading.RLock)                       # one thing at a time with each job: start, stop, bring back


def lock(d):
    return _locks[os.path.normcase(os.path.abspath(d))]


def read(d):
    try:
        return json.loads(safe.read_text(os.path.join(d, 'remote.json')))
    except (OSError, ValueError):
        return None


def write(d, r):
    p = os.path.join(d, 'remote.json')
    with open(p + '.tmp', 'w', encoding='utf-8') as f:
        json.dump(r, f, indent=1)
    safe.replace(p + '.tmp', p)


def script(m, steps):
    """run.sh for that machine: Manta's own, with the cluster's lines in front when it has a queue."""
    if m.queue == 'none':
        return runner.script(m, steps, lock=LOCK, setup=m.setup)
    mem = int(m.nprocs * m.maxcore / 0.78)                  # ORCA goes past %maxcore
    if m.queue == 'slurm':
        head = [f'#SBATCH --ntasks={m.nprocs}', '#SBATCH --nodes=1', f'#SBATCH --mem={mem}M', f'#SBATCH --time={m.walltime}',
                '#SBATCH --output=run.log'] + ([f'#SBATCH --partition={m.partition}'] if m.partition else [])
    else:
        head = [f'#PBS -l nodes=1:ppn={m.nprocs}', f'#PBS -l mem={mem}mb', f'#PBS -l walltime={m.walltime}', '#PBS -j oe', '#PBS -o run.log'] + \
            ([f'#PBS -q {m.partition}'] if m.partition else [])
    return runner.script(m, steps, lock='', setup=m.setup, head=head, folder='"${SLURM_SUBMIT_DIR:-$PBS_O_WORKDIR}"')


def _pack(d, names):
    b = io.BytesIO()
    with tarfile.open(fileobj=b, mode='w:gz') as t:
        for n in names:
            t.add(os.path.join(d, n), n)
    return b.getvalue()


def _values(out):
    return dict(l.split('=', 1) for l in out.decode('utf-8', 'replace').splitlines() if '=' in l)


def upload(d, m):
    """Makes the job's folder on the machine (a new name when there is one like it) and sends the inputs."""
    names = [n for n in os.listdir(d) if n.endswith(('.inp', '.xyz')) or n in ('run.sh', 'job.json')]
    name = runner.safe_name(os.path.basename(d))
    code, out, err = machines.connect(m).run(f'''
base={q(m.jobs_dir)}; mkdir -p "$base" || exit 1
base=$(cd "$base" && pwd); d="$base/{name}"; k=2
until mkdir "$d" 2>/dev/null; do [ -e "$d" ] || {{ echo "cannot write in $base" >&2; exit 1; }}; d="$base/{name}_$k"; k=$((k+1)); done
tar xzf - -C "$d" && chmod +x "$d/run.sh" && echo "dir=$d"''', _pack(d, names), timeout=300)
    got = _values(out)
    if code or 'dir' not in got:
        raise MachineError(f'The job could not be sent to {m.name}: {err or "no answer"}')
    write(d, dict(machine=m.name, dir=got['dir'], live=False, id='', files={}))
    return got['dir']


# alive HOW ID: sets l to 1 when that run of the job in this folder lives, "unknown" when the queue gave no answer. seen: the run job.json tells of,
# which is another one when the job was started again by the Manta on that machine.
ALIVE = r'''
mine() { [ -n "$1" ] && tr '\0' ' ' < "/proc/$1/cmdline" 2>/dev/null | grep -q run.sh && [ "$(readlink "/proc/$1/cwd" 2>/dev/null)" = "$(pwd -P)" ]; }
alive() { l=0; [ -n "$2" ] || return
  case "$1" in
    systemd) case "$(systemctl --user is-active "$2" 2>/dev/null)" in active|activating|reloading) l=1;; esac;;
    setsid) mine "$2" && l=1;;
    slurm) if s=$(squeue -h -j "$2" -o %T 2>&1); then [ -n "$s" ] && l=1; else case "$s" in *nvalid*) ;; *) l=unknown;; esac; fi;;
    pbs) if s=$(qstat "$2" 2>&1); then echo "$s" | tail -1 | grep -qE " C +[^ ]+ *$" || l=1; else case "$s" in *nknown*|*finished*) ;; *) l=unknown;; esac; fi;;
  esac; }
look() { how=$1 id=$2; alive "$how" "$id"; [ "$l" = 0 ] || return
  h=$(sed -n 's/^ *"launcher": "\([a-z]*\)".*/\1/p' job.json 2>/dev/null); i=
  case "$h" in systemd) i=$(sed -n 's/^ *"unit": "\([^"]*\)".*/\1/p' job.json);; setsid) i=$(cat run.pid 2>/dev/null);; *) return;; esac
  alive "$h" "$i"; [ "$l" = 0 ] || { how=$h id=$i; }; }
'''


def _look(r):
    return f'look {shlex.quote(r.get("how") or "")} {shlex.quote(r.get("id") or "")}'


def sync(dirs, m):
    """Brings the changed files and the state of these jobs of one machine; returns the folders where something changed."""
    return _sync(dirs, m)


def _sync(dirs, m):
    todo = [(d, read(d)) for d in dirs]; todo = [(d, r) for d, r in todo if r]
    if not todo:
        return []
    parts = [f'''echo "@{k}"; if cd {shlex.quote(r["dir"])} 2>/dev/null; then {_look(r)}; echo "live=$l"; echo "how=$how"; echo "id=$id"; find . -maxdepth 1 -type f -size -{MAX_FILE // 1024}k -printf '%s\\t%T@\\t%f\\n'; else echo gone; fi'''
             for k, (d, r) in enumerate(todo)]
    c = machines.connect(m); code, out, err = c.run(ALIVE + '\n'.join(parts) + '\ntrue')
    if code:
        raise MachineError(err or f'{m.name} did not answer.')
    changed = []
    for block in re.split(r'^@', out.decode('utf-8', 'replace'), flags=re.M)[1:]:
        k, _, body = block.partition('\n'); d, r = todo[int(k)]
        with lock(d):
            if (read(d) or {}).get('id') != r.get('id'):    # started again since the question was sent
                continue
            if _bring(d, r, body.splitlines(), c):
                changed.append(d)
    return changed


def _bring(d, r, lines, c):
    """What the machine said of one job, into its copy here; True when something changed."""
    want, now = [], {}
    if lines[:1] == ['gone']:
        if r.get('live') or not r.get('gone'):
            r.update(live=False, gone=True); write(d, r); return True
        return False
    live, how, run = (l.split('=', 1)[1] for l in lines[:3]); moved = (how, run) != (r.get('how') or '', r.get('id') or '')
    r.update(how=how, id=run)
    for l in lines[3:]:
        size, t, name = l.split('\t', 2)
        if not SKIP.search(name) and '/' not in name and '\\' not in name:
            now[name] = [int(size), t]; had = r['files'].get(name) or [0, '', 0]
            if had[:2] != now[name] and not (live == '1' and int(size) > BIG and time.time() - had[2] < 300):
                want.append(name)
    if want:
        code, raw, err = c.run(f'cd {shlex.quote(r["dir"])} && tar czf - --null -T -', b'\0'.join(n.encode() for n in want) + b'\0', timeout=600)
        if code > 1 or not raw:                         # 1: a file grew while it was read
            raise MachineError(err or 'The results could not be copied.')
        with tarfile.open(fileobj=io.BytesIO(raw), mode='r:gz') as t:
            for x in t:
                if x.isfile() and x.name in want:       # only plain files of the names asked for
                    data = t.extractfile(x).read(); p = os.path.join(d, x.name)
                    with open(p + '.part', 'wb') as f:
                        f.write(data)
                    safe.replace(p + '.part', p); r['files'][x.name] = (now[x.name] if len(data) == now[x.name][0] else [-1, '']) + [time.time()]
    was = r.get('live'); r['live'] = was if live == 'unknown' else live == '1'; back = r.pop('gone', False)
    if want or back or moved or was != r['live']:
        write(d, r); return True
    return False


def fetch(jobs_dir, m):
    """Copies of the machine's jobs that are not here yet (started by Manta there); nothing on the machine is changed. Returns how many."""
    have = {(r['machine'], r['dir']) for r in (read(d) for d in runner.jobs(jobs_dir)) if r}
    code, out, err = machines.connect(m).run(f'cd {q(m.jobs_dir)} 2>/dev/null || exit 0\nfor f in */job.json; do [ -f "$f" ] && printf "%s\\0" "$PWD/$f" && cat "$f" && printf "\\0%s\\0" "$(cat "${{f%job.json}}run.pid" 2>/dev/null)"; done; true')
    if code:
        raise MachineError(err)
    parts, new = out.split(b'\0'), []
    for p, raw, pid in zip(parts[::3], parts[1::3], parts[2::3]):
        rdir = posixpath.dirname(p.decode()); meta = None
        try:
            meta = json.loads(raw)
        except ValueError:
            continue
        if (m.name, rdir) in have or 'steps' not in meta:
            continue
        d = runner.unique_dir(jobs_dir, posixpath.basename(rdir)); os.makedirs(d); runner.write_meta(d, meta)
        how = meta.get('launcher', '')
        write(d, dict(machine=m.name, dir=rdir, live=False, how=how, id=meta.get('unit', '') if how == 'systemd' else pid.decode().strip(), files={})); new.append(d)
    if new:
        sync(new, m)
    return len(new)


def start(d, m):
    """Starts (or goes on with) the job; returns how: systemd, setsid, slurm, pbs or windows."""
    with lock(d):
        return start_windows(d) if m.kind == 'windows' else _start(d, m)


def _start(d, m):
    r = read(d)
    if r is None:
        upload(d, m); r = read(d)
    meta, c = runner.read_meta(d), machines.connect(m)
    unit = f"manta-{runner.safe_name(meta['name'])}-{int(time.time())}"
    cap = ' '.join(shlex.quote(x) for x in runner.memory_cap(m.ram_mb))
    head = ALIVE + f'cd {shlex.quote(r["dir"])} || exit 1\n{_look(r)}\n[ "$l" = 0 ] && mine "$(cat run.pid 2>/dev/null)" && l=1\n[ "$l" = 0 ] || exit 9\n[ -e status.log ] && mv status.log status.$(date +%s).log\n'
    if m.queue == 'slurm':
        code, out, err = c.run(head + f'id=$(sbatch --parsable --job-name={shlex.quote(unit[:60])} run.sh) && echo "id=${{id%%;*}}" && echo how=slurm')
    elif m.queue == 'pbs':
        code, out, err = c.run(head + f'id=$(qsub -N {shlex.quote(unit[:15])} run.sh) && echo "id=$id" && echo how=pbs')
    else:
        linger = 'true' if m.kind == 'wsl' else '[ "$(loginctl show-user "$USER" -p Linger --value 2>/dev/null)" = yes ]'
        code, out, err = c.run(head + f'''
case "$(systemctl --user is-system-running 2>/dev/null)" in running|degraded|starting) ok=1;; *) ok=;; esac
if [ -n "$ok" ] && {linger} && systemd-run --user --quiet --unit={unit} --working-directory="$PWD" {cap} bash "$PWD/run.sh" </dev/null; then echo how=systemd; echo id={unit}
else rm -f run.pid; setsid nohup bash run.sh >run.log 2>&1 </dev/null & 
  for i in 1 2 3 4 5 6 7 8 9 10; do [ -s run.pid ] && break; sleep 0.3; done; [ -s run.pid ] || exit 1; echo how=setsid; echo "id=$(cat run.pid)"; fi''')
    if code == 9:                                           # started by somebody else, or the queue does not say
        _sync([d], m)
        raise MachineError(f'This job is still running on {m.name}, or its queue does not answer. It was not started a second time.')
    got = _values(out)
    if code or not got.get('id'):
        raise MachineError(f'{m.name} did not start the job: {err or "no answer"}')
    meta.update(launcher=got['how'], unit=got['id'] if got['how'] == 'systemd' else '', started=time.time())
    r.update(live=True, id=got['id'], how=got['how']); write(d, r); runner.write_meta(d, meta)      # which run it is first: it must not get lost
    safe.remove(os.path.join(d, 'status.log'))              # the machine keeps the old one under another name
    r['files'].pop('status.log', None); write(d, r)
    try:                                                    # so that Manta on that machine lists it too
        there = shlex.quote(r['dir'] + '/job.json')         # only what this start changed: a measured value typed in there stays
        old = json.loads(c.run(f'cat {there}')[1] or b'{}') or meta
        old.update({k: meta[k] for k in ('launcher', 'unit', 'started')})
        c.run(f'cat > {there}.tmp && mv {there}.tmp {there}', json.dumps(old, indent=2).encode())
    except (MachineError, ValueError):
        pass
    if got['how'] == 'systemd' and m.kind == 'wsl':
        c.hold(got['id'])
    return got['how']


def rename_machine(jobs_dir, names):
    for d in runner.jobs(jobs_dir):
        r = read(d)
        if r and r['machine'] in names:
            r['machine'] = names[r['machine']]; write(d, r)
        meta = runner.read_meta(d) or {}
        if meta.get('machine') in names:
            meta['machine'] = names[meta['machine']]; runner.write_meta(d, meta)


def cancel(d, m):
    with lock(d):
        return cancel_windows(d) if m.kind == 'windows' else _cancel(d, m)


def _cancel(d, m):
    _sync([d], m)                                           # it may have been started again there: stop the run that lives
    r = read(d); i = shlex.quote(r.get('id') or ''); how = r.get('how')
    stop = {'systemd': f'systemctl --user stop {i}', 'slurm': f'scancel {i}', 'pbs': f'qdel {i}',
            'setsid': f'tr "\\0" " " < /proc/{i}/cmdline 2>/dev/null | grep -q run.sh && kill -TERM -- -{i}'}.get(how)
    if not stop or not r.get('id'):
        raise MachineError('Manta does not know how this job was started, so it cannot stop it.')
    code, _o, err = machines.connect(m).run(f'cd {shlex.quote(r["dir"])} || exit 1\n{stop}; c=$?; sleep 1\n[ $c = 0 ] || exit $c\n'
                                            'rm -f -- *.tmp *.tmp.*\necho "$(date +%s) FAILED cancelled" >> status.log')
    if code:
        raise MachineError(err or f'{m.name} did not stop the job.')
    sync([d], m)


# ---------------------------------------------------------------------------------------------------------------- ORCA for Windows
RUN_PS1 = r'''# Written by Manta. Runs every step in order; status.log tells the app how far it got.
Set-Location -LiteralPath $PSScriptRoot
$orca = '@ORCA@'
$env:PATH = "$(Split-Path $orca);$env:PATH"
[IO.File]::WriteAllText("$PSScriptRoot\run.pid", "$PID")
function Log($t) { [IO.File]::AppendAllText("$PSScriptRoot\status.log", "$([DateTimeOffset]::UtcNow.ToUnixTimeSeconds()) $t`n") }
Log 'QUEUED'
$lock = New-Object Threading.Mutex($false, 'Local\MantaQueue')
try { [void]$lock.WaitOne() } catch [Threading.AbandonedMutexException] { }
$script:rerun = $false
function Has($f, $t) { (Test-Path $f) -and [bool](Select-String -LiteralPath $f -SimpleMatch $t -Quiet) }
function FromLast($s) {
  if ((Test-Path "$s.xyz") -and (Get-Item "$s.xyz").Length) {
    Copy-Item "$s.xyz" "${s}_restart.xyz" -Force
    $t = [IO.File]::ReadAllText("$PSScriptRoot\$s.inp") -replace '(?m)^(\* *xyzfile +[-0-9]+ +[0-9]+ +)\S+', ('${1}' + $s + '_restart.xyz')
    [IO.File]::WriteAllText("$PSScriptRoot\$s.inp", $t)
  }
}
function Step($s, $opt, $must) {
  $ok = 'ORCA TERMINATED NORMALLY'; $conv = 'THE OPTIMIZATION HAS CONVERGED'
  if (Test-Path "$s.out") {
    if (-not $script:rerun -and (Get-Item "$s.inp").LastWriteTime -le (Get-Item "$s.out").LastWriteTime -and (Has "$s.out" $ok) -and (-not $must -or (Has "$s.out" $conv))) { Log "SKIP $s"; return }
    if ($opt -and -not $script:rerun) { FromLast $s }
  }
  $script:rerun = $true; Log "START $s"
  foreach ($try in 1..3) {
    $p = Start-Process -FilePath $orca -ArgumentList "$s.inp" -RedirectStandardOutput "$s.out" -RedirectStandardError "$s.err" -NoNewWindow -Wait -PassThru
    if (Has "$s.out" $ok) {
      if ($must -and -not (Has "$s.out" $conv)) { Log "FAILED $s not converged"; exit 1 }
      Log "OK $s"; return
    }
    Get-ChildItem -File | Where-Object { $_.Name -like "$s*" -and $_.Name -match '\.tmp' } | Remove-Item -Force
    if ($p.ExitCode -eq -1073741819) { Copy-Item "$s.out" "$s.out.crash$try"; if ($opt) { FromLast $s }; Log "RETRY $s"; continue }
    break
  }
  Log "FAILED $s"; exit 1
}
@STEPS@
Log 'DONE'
'''


def script_windows(m, steps):
    lines = []
    for st in steps:
        lines += st.before                                  # only 'cp a b', which PowerShell knows too
        lines += [' else'.join(f"if (Test-Path '{a}') {{ Copy-Item '{a}' '{to}' -Force }}" for a in names) + f" else {{ Log 'FAILED {st.name} no {to}'; exit 1 }}" for names, to in st.copies]
        lines.append(f"Step '{st.name}' ${str(bool(st.makes_geometry)).lower()} ${str(bool(st.makes_geometry and not st.name.endswith('xtb_opt'))).lower()}")
    return RUN_PS1.replace('@ORCA@', m.orca().replace("'", "''")).replace('@STEPS@', '\n'.join(lines))


def start_windows(d):
    log = os.path.join(d, 'status.log')
    if os.path.exists(log):
        safe.replace(log, os.path.join(d, f'status.{int(time.time())}.log'))
    p = subprocess.Popen(['powershell.exe', '-NoProfile', '-NonInteractive', '-ExecutionPolicy', 'Bypass', '-File', os.path.join(d, 'run.ps1')], cwd=d,
                         stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=machines.NO_WINDOW | 0x200)
    with open(os.path.join(d, 'run.pid'), 'w') as f:
        f.write(str(p.pid))
    meta = runner.read_meta(d); meta.update(launcher='windows', started=time.time()); runner.write_meta(d, meta)
    return 'windows'


def cancel_windows(d):
    pid = runner._pid(d)
    if pid and runner.windows_alive(pid):
        subprocess.run(['taskkill', '/T', '/F', '/PID', str(pid)], capture_output=True, creationflags=machines.NO_WINDOW)
    runner.clean_scratch(d)
    with open(os.path.join(d, 'status.log'), 'a', newline='\n') as f:
        f.write(f'{int(time.time())} FAILED cancelled\n')
