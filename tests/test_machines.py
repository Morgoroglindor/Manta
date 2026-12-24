"""Jobs on other machines, each with a stand-in for ORCA. The "machine" is Git's bash (or this Linux) in a test folder: no real WSL, server
or queue is touched."""
import os
import shutil
import subprocess
import sys
import time

import pytest

from orcaapp import machines, protocols, remote, runner, structure
from orcaapp.machines import Machine

WIN = sys.platform == 'win32'
BASH = r'C:\Program Files\Git\bin\bash.exe' if WIN else shutil.which('bash')
bash = pytest.mark.skipif(not BASH or not os.path.exists(BASH), reason='needs bash')
FAKE = r'''#!/bin/bash
s=${1%.inp}; echo "input $1"; sleep ${SLOW:-0.1}
grep -q BREAK $1 && { echo "something went wrong"; exit 1; }
printf '1\n\nH 0 0 0\n' > $s.xyz; echo big > $s.gbw
echo "FINAL SINGLE POINT ENERGY      -1.500000"; echo "THE OPTIMIZATION HAS CONVERGED"; echo "****ORCA TERMINATED NORMALLY****"
'''


def wait(f, seconds=40):
    end = time.time() + seconds
    while time.time() < end:
        if f():
            return True
        time.sleep(0.3)
    return False


@pytest.fixture
def place(monkeypatch, tmp_path):
    """The test folder as bash writes it, with a stand-in ORCA and the programs Git's bash lacks."""
    there = tmp_path / 'there'
    for n in ('orca', 'my jobs', 'bin'):
        (there / n).mkdir(parents=True)
    (there / 'orca' / 'orca').write_text(FAKE, newline='\n')
    if WIN:
        (there / 'bin' / 'setsid').write_text('#!/bin/bash\nexec perl -MPOSIX -e "POSIX::setsid(); exec @ARGV" "$@"\n', newline='\n')
        (there / 'bin' / 'systemctl').write_text('#!/bin/bash\nexit 1\n', newline='\n')
    p = subprocess.run([BASH, '-c', 'cygpath -u "$1" 2>/dev/null || echo "$1"', 'x', str(there)], capture_output=True, text=True).stdout.strip()
    subprocess.run([BASH, '-c', 'chmod +x "$1"/bin/* "$1"/orca/orca', 'x', p])
    monkeypatch.setattr(remote, 'LOCK', p + '/queue.lock'); monkeypatch.setattr(machines, '_open', {})

    def run(self, script, data=b'', timeout=120):
        r = subprocess.run([BASH, '-s'], input=machines._wrap(f'export PATH="{p}/bin:$PATH"\n' + script) + data, capture_output=True, timeout=timeout)
        return r.returncode, r.stdout, machines._text(r.stderr)
    monkeypatch.setattr(machines.Wsl, 'run', run); monkeypatch.setattr(machines.Wsl, 'hold', lambda self, unit: None)
    yield p
    machines.close_all()


def machine(place, **k):
    return Machine(**{**dict(name='test', kind='wsl', distro='none', jobs_dir=place + '/my jobs', orca_dir=place + '/orca'), **k})


def job(tmp_path, m, name="It's a job", text='! B3LYP\n* xyzfile 0 1 start.xyz\n', names=('1_opt', '2_tddft')):
    s = structure.from_smiles('O', 'water')[0]; structure.build3d(s, n_confs=1); (tmp_path / 'here').mkdir(exist_ok=True)
    return runner.prepare(type('S', (), {'jobs_dir': str(tmp_path / 'here')})(), s, [protocols.Step(n, n, text, 'opt' in n) for n in names], name, machine=m)


def finished(d, m):
    return wait(lambda: remote.sync([d], m) is not None and runner.status(d)[0] in ('done', 'failed', 'stopped'))


@bash
def test_job_there_and_back(tmp_path, place):
    m = machine(place); d = job(tmp_path, m); assert remote.start(d, m) == 'setsid' or not WIN
    assert finished(d, m) and runner.status(d)[0] == 'done'; remote.sync([d], m)
    assert 'TERMINATED' in open(os.path.join(d, '2_tddft.out')).read() and not os.path.exists(os.path.join(d, '1_opt.gbw'))
    assert wait(lambda: remote.sync([d], m) == [], 10)                          # nothing new: nothing copied again
    remote.start(d, m); assert finished(d, m) and open(os.path.join(d, 'status.log')).read().count('SKIP') == 2      # finished steps are kept
    e = job(tmp_path, m, text='! BREAK\n'); remote.start(e, m); assert finished(e, m) and runner.status(e)[:2] == ('failed', '1_opt')
    assert remote.read(e)['dir'] != remote.read(d)['dir']                       # the same name twice: two folders
    other = tmp_path / 'other'; assert remote.fetch(str(other), m) == 2 and remote.fetch(str(other), m) == 0
    assert sorted(runner.status(x)[0] for x in runner.jobs(str(other))) == ['done', 'failed']


@bash
def test_cancel(tmp_path, place):
    m = machine(place, setup='export SLOW=60'); d = job(tmp_path, m); remote.start(d, m)
    assert wait(lambda: remote.sync([d], m) is not None and runner.status(d)[0] == 'running')
    remote.cancel(d, m); assert runner.status(d)[0] == 'failed' and wait(lambda: remote.sync([d], m) is not None and not remote.read(d)['live'], 10)


@bash
@pytest.mark.parametrize('queue', ['slurm', 'pbs'])
def test_cluster(tmp_path, place, queue):
    """Stand-ins for sbatch / squeue and qsub / qstat that run a copy of the script in the background, as the real ones do."""
    submit, ask = ('sbatch', 'squeue') if queue == 'slurm' else ('qsub', 'qstat'); folder = tmp_path / 'there' / 'bin'
    (folder / submit).write_text(f'#!/bin/bash\nexport {"SLURM_SUBMIT_DIR" if queue == "slurm" else "PBS_O_WORKDIR"}="$PWD"\ncp run.sh "{place}/spool.sh"\n'
                                 f'nohup bash "{place}/spool.sh" >/dev/null 2>&1 </dev/null &\necho $!\n', newline='\n')
    (folder / ask).write_text('#!/bin/bash\n' + ('[ -e /proc/$3 ] && echo RUNNING || { echo "slurm_load_jobs error: Invalid job id" >&2; exit 1; }\n' if queue == 'slurm' else
                                                 '[ -e /proc/$1 ] && echo "$1 job me 0 R batch" || { echo "qstat: Unknown Job Id" >&2; exit 1; }\n'), newline='\n')
    subprocess.run([BASH, '-c', 'chmod +x "$1"/*', 'x', place + '/bin'])
    m = machine(place, queue=queue, partition='short', nprocs=4, maxcore=2000); d = job(tmp_path, m); text = open(os.path.join(d, 'run.sh')).read()
    assert ('--mem=10256M' in text and '--partition=short' in text) if queue == 'slurm' else ('ppn=4' in text and '-q short' in text); assert 'flock' not in text
    assert remote.start(d, m) == queue and finished(d, m) and runner.status(d)[0] == 'done' and wait(lambda: remote.sync([d], m) is not None and not remote.read(d)['live'], 10)


@bash
def test_server_over_ssh(tmp_path, place, monkeypatch):
    import paramiko
    from sshserver import PASSWORD, serve
    monkeypatch.setattr(machines, 'KNOWN_HOSTS', str(tmp_path / 'known')); monkeypatch.setattr(machines, 'CONFIG_DIR', str(tmp_path)); (tmp_path / 'srv' / 'home' / 'tester').mkdir(parents=True)
    monkeypatch.setenv('PATH', str(tmp_path / 'there' / 'bin') + os.pathsep + os.environ['PATH'])
    port, stop = serve(BASH, str(tmp_path / 'srv'))
    try:
        m = machine(place, kind='ssh', host='127.0.0.1', port=port, user='tester', setup=f'export PATH="{place}/bin:$PATH"'); c = machines.connect(m)
        with pytest.raises(machines.UnknownHost) as e:
            c.run('true')
        assert e.value.fingerprint.startswith('SHA256:'); c.trust(e.value)
        with pytest.raises(machines.NeedPassword):
            c.run('true')
        c.password = 'wrong'
        with pytest.raises(machines.NeedPassword, match='not accepted'):
            c.run('true')
        c.password = PASSWORD; assert c.run('cat; echo no >&2; exit 3', b'x' * 300000) == (3, b'x' * 300000, 'no')
        assert PASSWORD not in repr(m) and not any(PASSWORD in f.read_text(errors='replace') for f in tmp_path.iterdir() if f.is_file())
        d = job(tmp_path, m); remote.start(d, m); assert finished(d, m) and runner.status(d)[0] == 'done'
        c._client.close(); assert c.run('echo back')[1] == b'back\n'                       # a lost connection opens again
        f = c.files(); h = f.home() + '/a'; f.mkdir(h); f.write(h + '/x.inp', b'! HF'); f.write(h + '/x.inp', b'! B3LYP'); assert f.read(h + '/x.inp') == b'! B3LYP'
        f.rename(h + '/x.inp', h + '/y.inp'); f.put(__file__, h + '/t.py'); f.get(h + '/t.py', str(tmp_path / 't.py')); assert (tmp_path / 't.py').read_bytes() == open(__file__, 'rb').read()
        assert sorted(x.name for x in f.list(h)) == ['t.py', 'y.inp'] and f.list(f.home())[0].folder
        with pytest.raises(machines.MachineError, match='already'):
            f.rename(h + '/y.inp', h + '/t.py')
        f.mkdir(h + '/b'); f.write(h + '/b/z', b'1'); f.remove(h); assert not f.exists(h) and f.exists(f.home())
        machines.close_all(); k = paramiko.HostKeys(); k.add(f'[127.0.0.1]:{port}', 'ssh-rsa', paramiko.RSAKey.generate(2048)); k.save(machines.KNOWN_HOSTS)
        with pytest.raises(machines.MachineError, match='CHANGED'):
            machines.connect(m).run('true')
    finally:
        stop()


@pytest.fixture
def systemd(tmp_path, place):
    """Stand-ins for systemd-run and systemctl: the way every job starts in a WSL with systemd."""
    b = tmp_path / 'there' / 'bin'; (tmp_path / 'there' / 'units').mkdir()
    (b / 'systemd-run').write_text(f"""#!/bin/bash
printf '%s\\n' "$@" > "{place}/args"
while [ $# -gt 0 ]; do case "$1" in --unit=*) u=${{1#*=}};; --working-directory=*) cd "${{1#*=}}";; -p) shift;; --*) ;; *) break;; esac; shift; done
setsid "$@" >/dev/null 2>&1 </dev/null & echo $! > "{place}/units/$u"
""", newline='\n')
    (b / 'systemctl').write_text(f"""#!/bin/bash
[ "$2" = is-system-running ] && {{ echo running; exit; }}
p=$(cat "{place}/units/$3" 2>/dev/null)
case "$2" in is-active) [ -n "$p" ] && [ -e /proc/$p ] && echo active || {{ echo inactive; exit 3; }};; stop) kill -TERM -- -$p;; esac
""", newline='\n')
    subprocess.run([BASH, '-c', 'chmod +x "$1"/bin/*', 'x', place])
    return tmp_path / 'there' / 'args'


@bash
def test_systemd(tmp_path, place, systemd):
    m = machine(place, ram_mb=10000); d = job(tmp_path, m, name="It's a \"new\" job"); assert remote.start(d, m) == 'systemd'
    args = systemd.read_text().splitlines(); assert 'MemoryMax=8500M' in args and 'OOMPolicy=continue' in args and args[-1].endswith('/run.sh')
    assert finished(d, m) and runner.status(d)[0] == 'done' and wait(lambda: remote.sync([d], m) is not None and not remote.read(d)['live'], 10)
    m = machine(place, setup='export SLOW=60'); e = job(tmp_path, m); assert remote.start(e, m) == 'systemd'
    assert wait(lambda: remote.sync([e], m) is not None and runner.status(e)[0] == 'running')
    remote.cancel(e, m); assert runner.status(e)[0] == 'failed' and wait(lambda: remote.sync([e], m) is not None and not remote.read(e)['live'], 10)


@bash
@pytest.mark.parametrize('how', ['systemd', 'setsid'])
def test_started_again_by_the_manta_there(tmp_path, place, how, request):
    """Two Mantas know one job. The run the other one started is seen, not started twice, and can be stopped; a value typed in there stays."""
    if how == 'systemd':
        request.getfixturevalue('systemd')
    m = machine(place, setup='[ -e ../slow ] && export SLOW=60 || true'); d = job(tmp_path, m); remote.start(d, m); assert finished(d, m)
    there = tmp_path / 'there' / 'my jobs'; f = next(there.glob('*/job.json')); f.write_text(f.read_text().replace('{', '{\n  "experimental": 536,', 1), newline='\n')
    other = tmp_path / 'other'; assert remote.fetch(str(other), m) == 1; o = runner.jobs(str(other))[0]; before = remote.read(o)['id']
    (there / 'slow').write_text(''); (f.parent / '2_tddft.out').unlink(); remote.start(d, m); assert '"experimental": 536' in f.read_text()
    assert remote.sync([o], m) == [o] and remote.read(o)['live'] and remote.read(o)['id'] == remote.read(d)['id'] != before
    assert wait(lambda: remote.sync([o], m) is not None and runner.status(o)[0] == 'running')
    logs = len(list(f.parent.glob('status*.log')))
    with pytest.raises(machines.MachineError, match='still running'):
        remote.start(o, m)
    assert len(list(f.parent.glob('status*.log'))) == logs and remote.read(o)['live']
    remote.cancel(o, m); assert wait(lambda: remote.sync([d], m) is not None and not remote.read(d)['live'], 10) and runner.status(d)[0] == 'failed'


@bash
def test_queue_without_an_answer(tmp_path, place):
    b = tmp_path / 'there' / 'bin'; (b / 'sbatch').write_text('#!/bin/bash\necho 77\n', newline='\n'); (b / 'squeue').write_text('#!/bin/bash\necho "Unable to contact controller" >&2; exit 1\n', newline='\n')
    subprocess.run([BASH, '-c', 'chmod +x "$1"/bin/*', 'x', place]); m = machine(place, queue='slurm'); d = job(tmp_path, m); remote.start(d, m)
    remote.sync([d], m); assert remote.read(d)['live']                          # no answer is not "it ended"
    with pytest.raises(machines.MachineError, match='second time'):
        remote.start(d, m)


@bash
def test_a_file_somebody_is_reading(tmp_path, place):
    """The window reads the files every few seconds while they are replaced: Windows refuses that for a moment."""
    import threading
    m = machine(place); d = job(tmp_path, m); names = [os.path.join(d, n) for n in ('job.json', 'remote.json', 'status.log', '1_opt.out')]; stop = threading.Event()

    def read():
        while not stop.is_set():
            for n in names:
                try:
                    with open(n):
                        time.sleep(0.05)
                except OSError:
                    pass
    t = [threading.Thread(target=read) for _ in range(2)]; [x.start() for x in t]
    try:
        remote.start(d, m); assert remote.read(d)['id'] and finished(d, m) and runner.status(d)[0] == 'done'
    finally:
        stop.set(); [x.join() for x in t]


@bash
def test_delete_in_wsl_never_follows_a_link(tmp_path, place, monkeypatch):
    home = tmp_path / 'there' / 'home'; (home / "it's old" / 'sub').mkdir(parents=True); (home / 'keep').mkdir(); (home / 'keep' / 'x').write_text('1')
    f = machines.connect(machine(place)).files(); monkeypatch.setattr(f, 'home', lambda: place + '/home')
    subprocess.run([BASH, '-c', 'cd "$1/home"; MSYS=winsymlinks:lnk ln -s "$1/home/keep" "it\'s old/link"', 'x', place], check=True)
    f.remove(place + "/home/it's old"); assert not (home / "it's old").exists() and (home / 'keep' / 'x').exists()
    with pytest.raises(machines.MachineError):
        f.remove(place + '/home')


@bash
def test_commands_that_exist_only_after_login(tmp_path, place, monkeypatch):
    """On clusters sbatch and module come from the login profile, which may also print a greeting."""
    from sshserver import PASSWORD, serve
    home = tmp_path / 'login'; (home / 'only').mkdir(parents=True); (tmp_path / 'srv').mkdir(); (home / 'only' / 'sbatch').write_text('#!/bin/bash\necho 5\n', newline='\n')
    (home / '.bash_profile').write_text('echo WELCOME\ncat\nexport PATH="$HOME/only:$PATH"\nmodule() { echo "module $*"; }\ncd /\n', newline='\n')
    subprocess.run([BASH, '-c', 'chmod +x only/*'], cwd=home); monkeypatch.setenv('HOME', str(home)); monkeypatch.setattr(machines, 'KNOWN_HOSTS', str(tmp_path / 'known')); monkeypatch.setattr(machines, 'CONFIG_DIR', str(tmp_path))
    port, stop = serve(BASH, str(tmp_path / 'srv'))
    try:
        c = machines.connect(machine(place, kind='ssh', host='127.0.0.1', port=port, user='tester')); c.password = PASSWORD
        try:
            c.run('true')
        except machines.UnknownHost as e:
            c.trust(e)
        assert c.run('sbatch; module load orca; cat', b'data\0x') == (0, b'5\nmodule load orca\ndata\0x', '')
    finally:
        machines.close_all(); stop()


@bash
def test_finds_orca(tmp_path, place, monkeypatch):
    home = tmp_path / 'home'; probe = machines.PROBE
    for n, f in (('orca_6_1_0', 'orca_scf'), ('orca_7_0_0_linux', 'orca_scfgrad_mpi'), ('orca-reader', 'x')):
        (home / n).mkdir(parents=True); (home / n / 'orca').write_text('#!/bin/bash\n'); (home / n / f).write_text('')
    subprocess.run([BASH, '-c', 'chmod +x */orca'], cwd=home); m = machine(place, orca_dir='')
    monkeypatch.setattr(machines, 'PROBE', f'export HOME="{place}/../home"\n' + probe); machines.probe(m); assert m.orca_dir.endswith('/orca_7_0_0_linux') and m.nprocs >= 1


def test_what_may_be_deleted():
    """Only the rule: nothing is deleted here."""
    for p in ('/', '', '/home', '/home/me', '/home/me/', '/home/me/.', '/home/me/a/..', '/etc/x', '//home/me/a', 'a/b/c'):
        assert not machines.deletable(p, '/home/me'), p
    assert machines.deletable('/home/me/orca-jobs', '/home/me') and machines.deletable('/data/project/run 1', '/home/me')


@pytest.mark.skipif(not WIN, reason='Windows only')
def test_orca_for_windows(tmp_path, monkeypatch):
    fake = tmp_path / 'orca.cmd'; fake.write_text('@echo off\r\necho x>%~n1.xyz\r\nfindstr BREAK %1 >nul && exit /b 1\r\necho THE OPTIMIZATION HAS CONVERGED\r\necho ORCA TERMINATED NORMALLY\r\nping -n %SLOW% 127.0.0.1 >nul\r\n')
    monkeypatch.setattr(Machine, 'orca', lambda self: str(fake)); monkeypatch.setenv('SLOW', '1'); m = Machine(name='pc', kind='windows')
    d = job(tmp_path, m); remote.start(d, m); assert wait(lambda: runner.status(d)[0] == 'done'), open(os.path.join(d, 'status.log')).read()
    remote.start(d, m); assert wait(lambda: runner.status(d)[0] == 'done') and open(os.path.join(d, 'status.log')).read().count('SKIP') == 2
    e = job(tmp_path, m, text='! BREAK\n'); remote.start(e, m); assert wait(lambda: runner.status(e)[0] == 'failed')
    monkeypatch.setenv('SLOW', '60'); g = job(tmp_path, m); remote.start(g, m); assert wait(lambda: runner.status(g)[0] == 'running')
    remote.cancel(g, m); assert runner.status(g)[0] == 'failed' and wait(lambda: not runner.alive(g), 5)


def test_saved_without_a_password(tmp_path):
    p = str(tmp_path / 'm.json'); m = Machine(name='a', host='h', user='u', orca_dir='/o'); machines.save([m], p); assert machines.load(p) == [m] and 'password' not in open(p).read()
    assert machines.q("~/a b") == '"$HOME"/\'a b\'' and Machine(name='x').problems() and not m.problems()
