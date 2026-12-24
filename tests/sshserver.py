"""An SSH server for the tests, on 127.0.0.1 only: commands run in the bash given, files are those of a test folder."""
import os
import socket
import subprocess
import threading

import paramiko

PASSWORD = 'for-the-tests'


class Server(paramiko.ServerInterface):
    def __init__(self, bash):
        self.bash = bash

    def check_auth_password(self, user, password):
        return paramiko.AUTH_SUCCESSFUL if (user, password) == ('tester', PASSWORD) else paramiko.AUTH_FAILED

    def get_allowed_auths(self, user):
        return 'password'

    def check_channel_request(self, kind, chanid):
        return paramiko.OPEN_SUCCEEDED

    def check_channel_pty_request(self, *a):
        return True

    def check_channel_window_change_request(self, *a):
        return True

    def check_channel_shell_request(self, ch):
        def go():
            ch.sendall(b'fake$ ')
            while (b := ch.recv(100)):
                ch.sendall(b.replace(b'\r', b'\r\nfake$ '))
        threading.Thread(target=go, daemon=True).start(); return True

    def check_channel_exec_request(self, ch, command):
        def go():
            p = subprocess.Popen([self.bash, '-c', command.decode()], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

            def feed():
                try:
                    while (b := ch.recv(65536)):
                        p.stdin.write(b); p.stdin.flush()
                    p.stdin.close()
                except OSError:
                    pass

            def errors():
                while (b := p.stderr.read1(65536)):
                    ch.sendall_stderr(b)
            ts = [threading.Thread(target=f, daemon=True) for f in (feed, errors)]
            for t in ts:
                t.start()
            while (b := p.stdout.read1(65536)):
                ch.sendall(b)
            ts[1].join(5); ch.send_exit_status(p.wait()); ch.close()
        threading.Thread(target=go, daemon=True).start(); return True


class Files(paramiko.SFTPServerInterface):
    root = ''

    def p(self, path):
        return os.path.join(self.root, *[x for x in path.split('/') if x and x != '..'])

    def _do(self, f, *a):
        try:
            f(*a); return paramiko.SFTP_OK
        except OSError as e:
            return paramiko.SFTPServer.convert_errno(e.errno)

    def canonicalize(self, path):
        return '/home/tester' if path == '.' else path

    def list_folder(self, path):
        try:
            return [paramiko.SFTPAttributes.from_stat(e.stat(), e.name) for e in os.scandir(self.p(path))]
        except OSError as e:
            return paramiko.SFTPServer.convert_errno(e.errno)

    def stat(self, path):
        try:
            return paramiko.SFTPAttributes.from_stat(os.stat(self.p(path)))
        except OSError as e:
            return paramiko.SFTPServer.convert_errno(e.errno)
    lstat = stat

    def open(self, path, flags, attr):
        h = paramiko.SFTPHandle(flags)
        try:
            f = open(self.p(path), 'wb' if flags & (os.O_WRONLY | os.O_RDWR) else 'rb')
        except OSError as e:
            return paramiko.SFTPServer.convert_errno(e.errno)
        h.readfile = h.writefile = f; h.stat = lambda: self.stat(path); return h

    def remove(self, path): return self._do(os.remove, self.p(path))
    def rename(self, a, b): return self._do(os.rename, self.p(a), self.p(b))
    def posix_rename(self, a, b): return self._do(os.replace, self.p(a), self.p(b))
    def mkdir(self, path, attr): return self._do(os.mkdir, self.p(path))
    def rmdir(self, path): return self._do(os.rmdir, self.p(path))
    def chattr(self, path, attr): return paramiko.SFTP_OK


def serve(bash, root):
    """(port, stop) of a server that takes connections until stop() is called."""
    key, sock, live = paramiko.RSAKey.generate(2048), socket.create_server(('127.0.0.1', 0)), []
    files = type('F', (Files,), {'root': root})

    def loop():
        while True:
            try:
                c, _a = sock.accept()
            except OSError:
                return
            t = paramiko.Transport(c); t.add_server_key(key); t.set_subsystem_handler('sftp', paramiko.SFTPServer, files); live.append(t)
            try:
                t.start_server(server=Server(bash))
            except (paramiko.SSHException, EOFError, OSError):
                pass
    threading.Thread(target=loop, daemon=True).start()
    return sock.getsockname()[1], lambda: (sock.close(), [t.close() for t in live])
