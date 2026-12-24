"""project_host.py - what Manta gives the project window (project_dialog.py) and the library window: the structure in
front, the job folders it has open, and one result line per finished calculation, with the UV-Vis spectrum drawn from
the excited states."""


class Host:
    name = 'Manta'

    def __init__(self, win):
        self.win = win

    # ------------------------------------------------------------------ what Manta is looking at
    def structure(self):
        """The molecule in front, as the project keeps a structure: formula, SMILES and a picture."""
        import io

        import project as pj
        m = getattr(self.win, 'mol', None)
        if m is None:
            return None
        png = ''
        if m.mol is not None:
            try:                                             # a drawing only when RDKit could read the molecule
                png = pj.png_text(_png_bytes(m.mol))
            except Exception:
                png = ''
        try:
            smiles = m.best_smiles()
        except Exception:
            smiles = ''
        return dict(formula=m.formula(), smiles=smiles, png=png)

    def current_paths(self):
        """The job folder selected in Jobs and results: that is Manta's own 'open file'."""
        d = self.win.selected_job()
        return [d] if d else []

    def open_path(self, path):
        """A job folder of a project, opened in the jobs list."""
        import os
        if os.path.isdir(path) and os.path.isfile(os.path.join(path, 'job.json')):
            parent = os.path.dirname(os.path.normpath(path))
            if parent and parent != self.win.s.jobs_dir:
                self.win.s.jobs_dir = parent                 # this window only: the setting itself is not changed
            self.win.refresh_jobs()
            self.win.select_job(os.path.normpath(path))
            self.win.tabs.setCurrentIndex(1)
        elif os.path.isfile(path):
            from orcaapp import structure
            self.win.set_molecules(structure.load(path, self.win.s.kekulex_dir))
            self.win.tabs.setCurrentIndex(0)

    # ------------------------------------------------------------------ what Manta adds to a project
    def queries(self):
        """What to look for in the library: the formula of the molecule in front."""
        m = getattr(self.win, 'mol', None)
        return [(m.name or 'molecule', 'formula', m.formula())] if m is not None else []

    def collect(self, _project):
        """One row per finished job: the method, the energies, and the calculated bands with their picture."""
        import os

        from orcaapp import parse, results, runner
        out = []
        for d in runner.jobs(self.win.s.jobs_dir):
            meta = runner.read_meta(d)
            if not meta:
                continue
            text = ''.join(parse.read(os.path.join(d, st['name'] + '.out')) for st in meta.get('steps', []))
            if not parse.terminated(text):
                continue                                     # nothing finished here yet
            bits = []
            th = results.job_thermo(d, meta)
            if th.get('E') is not None:
                bits.append(f"E {th['E']:.6f} Eh ({th.get('method', '')})".replace(' ()', ''))
            if th.get('G') is not None:
                bits.append(f"G {th['G']:.6f} Eh")
            states = parse.excitations(text)
            strong = [s for s in states if s[3] >= 0.01]
            if strong:
                first = min(strong, key=lambda s: -s[2])
                bits.append(f"λmax {first[2]:.0f} nm (f {first[3]:.3f}), {len(states)} states")
            if not bits:
                continue
            out.append(dict(kind='Calculation', source=meta.get('name') or os.path.basename(d),
                            line='; '.join([f"{meta.get('molecule', '')} {meta.get('formula', '')}".strip()] + bits),
                            png=self._spectrum_png(states), source_path=d))
        return out

    @staticmethod
    def _spectrum_png(states):
        """The calculated UV-Vis band shape, as the project's picture (empty when there is nothing to draw)."""
        if not states:
            return ''
        try:
            import io

            from matplotlib.figure import Figure

            import project as pj
            from orcaapp import parse
            pts = parse.epsilon(states)                  # [(nm, molar absorptivity)]
            nm = [p[0] for p in pts]
            eps = [p[1] for p in pts]
            f = Figure(figsize=(6.0, 3.2))
            ax = f.add_subplot(111)
            ax.plot(nm, eps, color='#1f4e79')
            top = max(eps) or 1.0
            strongest = max(s[3] for s in states) or 1.0
            for _, _, w, osc in states:
                if osc >= 0.01:                             # the states themselves, as sticks under the band shape
                    ax.vlines(w, 0, osc * top / strongest, color='#999', linewidth=0.8)
            ax.set_xlabel('nm')
            ax.set_ylabel('ε (L mol⁻¹ cm⁻¹)')
            ax.set_title('calculated, not measured', fontsize=9)
            f.tight_layout()
            buf = io.BytesIO()
            f.savefig(buf, format='png', dpi=160, facecolor='white')
            return pj.png_text(buf.getvalue())
        except Exception:
            return ''


def _png_bytes(mol):
    """The molecule as a PNG, through RDKit's own drawer (no file is written)."""
    from rdkit.Chem.Draw import rdMolDraw2D
    d = rdMolDraw2D.MolDraw2DCairo(420, 280)
    rdMolDraw2D.PrepareAndDrawMolecule(d, mol)
    d.FinishDrawing()
    return d.GetDrawingText()
