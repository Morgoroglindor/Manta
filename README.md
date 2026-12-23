# Manta

*quantum chemistry with ORCA, from drawing to spectrum*

A desktop app (PyQt6) that takes a structure from a Kekulex drawing (`.sed`), a MOL/SDF, a SMILES or an `.xyz`, makes a 3D
geometry (RDKit ETKDG conformers, optional MMFF94/UFF minimisation), writes a chain of ORCA 7 inputs from a preset and
runs them in the background.

## Start

```bash
~/orca-app/manta
```

On the first run a Settings window shows what it found: the operating system, the ORCA folder, OpenMPI (`mpirun` and
its version), extra library folders (NVIDIA cuEST for the CUDA build), the Kekulex folder, cores and memory. Correct
anything and save; it is kept in `~/.config/manta/settings.json` (File > Settings to change it later).

## Use

1. **Structure**: open a file or paste a SMILES. A drawing with several molecules lists each one; pick one. Check the
   charge and multiplicity (read from the drawing), then **Build 3D structure** (tick *Minimise* for MMFF94). An
   `.xyz` is used as it is.
2. **Calculation**: choose a preset, adjust the steps, solvent, methods and resources. The ORCA inputs appear on the
   right and can be edited before running.
3. **Run**: the job folder goes in `~/orca-jobs/<name>/` and runs in the background (a systemd user unit, so it
   survives closing the app). Jobs wait for each other, so only one uses the cores at a time.
4. **Jobs and results**: state of every job, energies, imaginary modes, excited states, the broadened spectrum (and the
   ESD band), and the error against an experimental λmax you type in.

5. **ORCA manual**: the ORCA 7.0 manual as Markdown (`docs/orca7-manual`), searchable. In any input editor, F1 or
   right-click looks the word under the cursor up; Ctrl+Space completes keywords (simple keywords on a `!` line, block
   names after `%`, a block's own keywords inside it), from the manual's example inputs (`orcaapp/data/keywords.json`,
   rebuilt with `tools/build_keywords.py`).

File > *Add Manta to the start menu* puts it (with its icon) in the Windows Start menu through WSLg.

## Open and closed shell

The multiplicity comes from the structure: radical dots in a Kekulex drawing (or `[O]`-style radicals in SMILES and
MOL files) count as unpaired electrons, and an odd electron count needs at least a doublet. Under charge and
multiplicity Manta says which it is (*Closed shell: singlet ... (RKS)* or *Open shell: doublet, 1 unpaired electron
(UKS). Radical centre: O7.*); changing the charge keeps the multiplicity possible. Open-shell inputs get `UKS`, the
results show <S²> against S(S+1), and DLPNO-STEOM-CCSD is blocked for open shells (closed shell only in ORCA 7).

## Approximations

The Calculation panel's *Approximations* box sets, for every DFT step: the integral approximation (RIJCOSX, RIJCOSX +
COSX26, RI-JK, RIJONX, RI-J, NoRI or ORCA's default), the auxiliary basis (*auto* picks def2/J, or
def2/JK for RI-JK, plus the matching /C set for double hybrids), the grid (DefGrid1-3), SCF and optimisation convergence, the SCF solver (SmartSCF or the legacy
SlowConv presets) and the GPU (cuEST, RI-JK only). Warnings appear for combinations the manual or our tests advise
against (GPU with range-separated functionals, RI-JK with def2/J, loose SCF for frequencies, DefGrid1 for ESD, ...).
DLPNO-STEOM-CCSD always keeps TightSCF and RIJCOSX.

Combinations that ORCA rejects or that give wrong numbers turn the Run button off and are listed in red under the
options (`protocols.blockers`): RI-JK with def2/J, a /JK basis with RIJCOSX, integral, grid, convergence or dispersion
keywords typed again under *Extra keywords*, NoRI with DLPNO, the GPU with only range-separated functionals, more
than 80 % of the RAM (ORCA goes past `%maxcore`). Some are prevented when the inputs are written: functionals with their own dispersion
(wB97X-D3, B97-3c, wB97M-V...) never get a second one, double hybrids always get a /C basis, and the GPU is used only in
steps whose functional it handles correctly.

## Manual viewer

`orcaapp/mdview.py` renders the converted manual itself: headings, lists, tables, note and warning boxes, example
inputs rebuilt into code blocks with one block per line, and a placeholder for each equation (the PDF's mathematics
does not survive text conversion; the equation number points to the PDF).

## Look

Inter (bundled in `orcaapp/fonts`, SIL Open Font License) at 12 pt (View > Larger / Smaller text, Ctrl+= / Ctrl+-, Ctrl+0 resets; remembered), white panels on a light neutral ground, the Manta
navy as the only accent and red only for what stops a run. Spectra use a colour-blind-checked palette in a fixed order.
The app starts straight in the main window; on the first run it saves what it detected (File > Settings to change it,
problems show in the status bar). `./manta` runs under X11 (`QT_QPA_PLATFORM=xcb`) so WSLg shows the Manta icon on the
Windows taskbar instead of the Linux penguin.

## Memory (from the manual, section 2.5)

ORCA can use more than `%MaxCore`, so cores x maxcore is kept under 78 % of the RAM; the default maxcore is at most
4096 MB (ORCA's own default, enough for DFT). Coupled cluster wants at least 8000 MB per core: with less it batches or
stops, so use fewer cores. A 6 x 2000 MB DLPNO-STEOM-CCSD run here peaked at 14.6 GB and was killed.

## Presets

| Preset | Steps |
|---|---|
| UV-Vis, recommended | xTB → B3LYP-D3BJ/def2-TZVP opt (SMD) → B2PLYP/def2-TZVPD full TDDFT |
| UV-Vis, fast | same with CAM-B3LYP TDDFT |
| UV-Vis on the given geometry | TDDFT only |
| Geometry optimisation + frequencies | xTB → DFT Opt Freq |
| Single point energy | one DFT energy |
| Vibronic absorption band (ESD) | opt → freq → TDDFT → ORCA_ESD (VG); the shift to add to the TDDFT value |
| DLPNO-STEOM-CCSD excitations | opt → STEOM-DLPNO-CCSD |

## ORCA 7 details built in

- `TDA` goes in the `%tddft` block; ORCA 7 refuses it on the `!` line.
- Double hybrids get the /C set of their def2 basis (`AutoAux` only when there is none: with diffuse functions it can
  become linearly dependent and stop ORCA, as for pentacene); their TDDFT table is the (D)-corrected one (DSD-PBEP86 gets a warning: ORCA applies its
  (D) unscaled).
- ESD uses the LibXC form of B3LYP/PBE0 (the native one has no third derivative), gets a copy of the frequency Hessian
  (ESD renames the file it is given) and `HessFlag VG` (AHAS gave unphysical excited-state frequencies with SMD).
- A step that segfaults is retried; an optimisation restarts from its last geometry.
- ORCA ends normally when an optimisation runs out of cycles. The job then stops as failed ("2_opt not converged")
  instead of computing spectra on that geometry; only the xTB pre-optimisation may end unconverged.
- DLPNO-STEOM has no solvent response in the excited states: `DoSolv` is accepted but changes nothing (ORCA 7.0,
  formaldehyde in water), so Manta leaves it out and says so.
- On WSL: jobs stop when WSL shuts down, which happens when its last window closes. Keep one open, or set
  `vmIdleTimeout=-1` in `%UserProfile%\.wslconfig`.

## Develop

```bash
cd ~/orca-app && .venv/bin/python -m pytest -q tests
```
