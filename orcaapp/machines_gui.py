"""machines_gui.py - File > Machines: the computers jobs can run on."""
import dataclasses
import os
import sys

from PyQt6 import QtCore, QtWidgets

from . import machines, settings as settings_mod
from .background import background
from .machines import Machine

KINDS = {'wsl': 'WSL', 'ssh': 'SSH server', 'windows': 'ORCA for Windows'}


class MachinesDialog(QtWidgets.QDialog):
    def __init__(self, items, parent=None):
        super().__init__(parent)
        self.setWindowTitle('Machines'); self.resize(940, 700)
        self.items, self.row, self.renamed = [dataclasses.replace(m) for m in items], -1, {}
        self.was = [m.name for m in self.items]             # the names jobs know them by
        self.list = QtWidgets.QListWidget(); self.list.setMinimumWidth(230)
        add = QtWidgets.QPushButton('Add'); menu = QtWidgets.QMenu(add)
        menu.addAction('Server over SSH', lambda: self.add(Machine(name='New server', kind='ssh')))
        if sys.platform == 'win32':
            menu.addAction('WSL on this computer', self.add_wsl)
            menu.addAction('ORCA for Windows on this computer', lambda: self.add(Machine(name='This computer', kind='windows', jobs_dir='')))
        add.setMenu(menu); self.b_del = QtWidgets.QPushButton('Remove'); self.b_del.clicked.connect(self.remove)
        left = QtWidgets.QVBoxLayout(); left.addWidget(self.list, 1); row = QtWidgets.QHBoxLayout(); row.addWidget(add); row.addWidget(self.b_del); left.addLayout(row)
        E, S = QtWidgets.QLineEdit, QtWidgets.QSpinBox
        self.f = dict(name=E(), host=E(), port=S(), user=E(), key=E(), distro=QtWidgets.QComboBox(), orca_dir=E(), mpi_dir=E(), jobs_dir=E(),
                      nprocs=S(), maxcore=S(), queue=QtWidgets.QComboBox(), partition=E(), walltime=E(), setup=QtWidgets.QPlainTextEdit())
        f = self.f; f['port'].setRange(1, 65535); f['nprocs'].setRange(1, 1024); f['maxcore'].setRange(200, 256000); f['maxcore'].setSuffix(' MB per core')
        for text, value in (('None: jobs start at once, one after the other', 'none'), ('Slurm', 'slurm'), ('PBS / Torque', 'pbs')):
            f['queue'].addItem(text, value)
        f['host'].setPlaceholderText('server.university.edu'); f['key'].setPlaceholderText('empty: your SSH agent and the keys in .ssh, then the password')
        f['setup'].setPlaceholderText('module load orca/6.0'); f['setup'].setFixedHeight(76); f['partition'].setPlaceholderText('empty: the usual one')
        f['orca_dir'].setPlaceholderText('found by the check below'); f['walltime'].setPlaceholderText('24:00:00')
        browse = QtWidgets.QPushButton('…'); browse.setFixedWidth(36); browse.setObjectName('mini'); browse.clicked.connect(self.browse_key); key = QtWidgets.QWidget()
        kl = QtWidgets.QHBoxLayout(key); kl.setContentsMargins(0, 0, 0, 0); kl.addWidget(f['key']); kl.addWidget(browse); self.key_row = key
        self.form_w = QtWidgets.QWidget(); self.form_w.setObjectName('plain'); self.form = QtWidgets.QFormLayout(self.form_w); self.kind = QtWidgets.QLabel()
        for label, w in (('Name', f['name']), ('Kind', self.kind), ('Distribution', f['distro']), ('Address', f['host']), ('Port', f['port']), ('User', f['user']),
                         ('Key file', key), ('ORCA folder', f['orca_dir']), ('OpenMPI folder', f['mpi_dir']), ('Jobs folder', f['jobs_dir']),
                         ('Cores', f['nprocs']), ('Memory', f['maxcore']), ('Queue system', f['queue']), ('Partition or queue', f['partition']),
                         ('Time limit', f['walltime']), ('Commands before ORCA', f['setup'])):
            self.form.addRow(label, w)
        self.check_b = QtWidgets.QPushButton('Check the connection and find ORCA'); self.check_b.clicked.connect(self.check)
        self.note = QtWidgets.QLabel(); self.note.setWordWrap(True); self.note.setObjectName('note')
        self.note.setTextInteractionFlags(QtCore.Qt.TextInteractionFlag.TextSelectableByMouse)
        scroll = QtWidgets.QScrollArea(); scroll.setWidgetResizable(True); scroll.setFrameShape(QtWidgets.QFrame.Shape.NoFrame); scroll.setWidget(self.form_w)
        right = QtWidgets.QVBoxLayout(); right.addWidget(scroll, 1); right.addWidget(self.check_b); right.addWidget(self.note)
        B = QtWidgets.QDialogButtonBox.StandardButton; bb = QtWidgets.QDialogButtonBox(B.Save | B.Cancel); bb.accepted.connect(self.accept); bb.rejected.connect(self.reject)
        top = QtWidgets.QHBoxLayout(); top.addLayout(left, 1); top.addLayout(right, 3); lay = QtWidgets.QVBoxLayout(self); lay.addLayout(top, 1); lay.addWidget(bb)
        f['queue'].currentIndexChanged.connect(self.show_rows); self.list.currentRowChanged.connect(self.pick)
        for m in self.items:
            self.list.addItem(m.name)
        self.list.setCurrentRow(0 if self.items else -1); self.pick(self.list.currentRow())

    def browse_key(self):
        p, _ = QtWidgets.QFileDialog.getOpenFileName(self, 'Private key file', os.path.expanduser('~/.ssh'))
        if p:
            self.f['key'].setText(p)

    def add(self, m):
        names = {x.name for x in self.items}; base, k = m.name, 2
        while m.name in names:
            m.name = f'{base} {k}'; k += 1
        self.items.append(m); self.was.append(None); self.list.addItem(m.name); self.list.setCurrentRow(len(self.items) - 1); self.f['name'].setFocus(); self.f['name'].selectAll()

    def add_wsl(self):
        d = machines.distros()
        if d:
            self.add(Machine(name=f'WSL ({d[0]})', kind='wsl', distro=d[0]))
        else:
            self.note.setText('WSL has no Linux distribution on this computer. "wsl --install" in a terminal adds one.')

    def remove(self):
        i = self.list.currentRow(); B = QtWidgets.QMessageBox.StandardButton
        if i >= 0 and QtWidgets.QMessageBox.question(self, 'Remove', f'Remove {self.items[i].name} from the list? Nothing is deleted on it, and its jobs '
                                                     'stay in your job list.') == B.Yes:
            self.row = -1; self.list.blockSignals(True); del self.items[i], self.was[i]; self.list.takeItem(i); self.list.blockSignals(False); self.pick(self.list.currentRow())

    def store(self):
        """The form into its machine."""
        if 0 <= self.row < len(self.items):
            m, f = self.items[self.row], self.f
            for k in ('name', 'host', 'user', 'key', 'orca_dir', 'mpi_dir', 'jobs_dir', 'partition', 'walltime'):
                setattr(m, k, f[k].text().strip())
            m.port, m.nprocs, m.maxcore, m.queue, m.setup = f['port'].value(), f['nprocs'].value(), f['maxcore'].value(), f['queue'].currentData(), f['setup'].toPlainText().strip()
            m.distro = f['distro'].currentText() if m.kind == 'wsl' else ''; self.list.item(self.row).setText(m.name)

    def pick(self, i):
        self.store(); self.row = i; ok = i >= 0; self.form_w.setVisible(ok); self.check_b.setVisible(ok); self.b_del.setEnabled(ok); self.note.setText('' if ok else 'Add the machine your calculations run on.')
        if not ok:
            return
        m, f = self.items[i], self.f; self.kind.setText(KINDS[m.kind])
        for k in ('name', 'host', 'user', 'key', 'orca_dir', 'mpi_dir', 'jobs_dir', 'partition', 'walltime'):
            f[k].setText(getattr(m, k))
        f['port'].setValue(m.port); f['nprocs'].setValue(m.nprocs); f['maxcore'].setValue(m.maxcore); f['queue'].setCurrentIndex(f['queue'].findData(m.queue)); f['setup'].setPlainText(m.setup)
        if m.kind == 'wsl':
            f['distro'].clear(); f['distro'].addItems(list(dict.fromkeys([m.distro] + machines.distros()))); f['distro'].setCurrentText(m.distro)
        self.show_rows()

    def show_rows(self, *_):
        if self.row < 0:
            return
        kind, q = self.items[self.row].kind, self.f['queue'].currentData() != 'none'; ssh = kind == 'ssh'; f = self.f
        for w, on in ((f['distro'], kind == 'wsl'), (f['host'], ssh), (f['port'], ssh), (f['user'], ssh), (self.key_row, ssh), (f['mpi_dir'], kind != 'windows'),
                      (f['jobs_dir'], kind != 'windows'), (f['queue'], ssh), (f['partition'], ssh and q), (f['walltime'], ssh and q), (f['setup'], kind != 'windows')):
            self.form.setRowVisible(w, on)

    def check(self):
        self.store(); i = self.row; m = self.items[i]
        if m.kind == 'ssh' and not (m.host and m.user):
            self.note.setText('Give the address and the user name first.'); return
        work = dataclasses.replace(m); self.check_b.setEnabled(False); self.note.setText(f'Looking at {m.name}…')

        def done(parts):
            self.check_b.setEnabled(True)
            if i >= len(self.items) or self.items[i] is not m:      # removed meanwhile
                return
            work.name = m.name; self.items[i] = work
            if self.row == i:
                self.row = -1; self.pick(i)
            found = [f'ORCA {settings_mod.orca_version(work.orca_dir)} in {work.orca_dir}' if work.orca_dir else
                     'ORCA was not found: give its folder, or the commands that load it ("module load …").']
            if work.kind != 'windows':
                found.append(f'OpenMPI {work.mpi_version}' if work.mpi_dir else 'OpenMPI was not found, so only one core can be used unless the commands before ORCA load it')
            found.append(f'{work.ram_mb / 1024:.0f} GB of memory' + (' on the login computer' if work.queue != 'none' else ''))
            if work.queue != 'none':
                found.append(f'queue system {work.queue.capitalize()}' + (f', partitions {", ".join(parts)}' if parts else ''))
            self.note.setText('Connected.\n' + '\n'.join(found))

        def failed(text):
            self.check_b.setEnabled(True); self.note.setText(text or 'Not connected.')
        background(self, lambda: machines.probe(work), done, failed, conn=machines.connect(work) if work.kind != 'windows' else None)

    def accept(self):
        self.store(); names = [m.name for m in self.items]
        if '' in names or len(set(names)) < len(names):
            self.note.setText('Each machine needs a name of its own.'); return
        self.renamed = {a: m.name for a, m in zip(self.was, self.items) if a and a != m.name}; super().accept()
