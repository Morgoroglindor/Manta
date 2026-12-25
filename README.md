# Manta

*quantum chemistry with ORCA, from drawing to spectrum*

A desktop app (PyQt6) that takes a structure from a Kekulex drawing (`.sed`), a MOL/SDF, a SMILES or an `.xyz`, makes a 3D
geometry (RDKit ETKDG conformers, optional MMFF94/UFF minimisation), writes a chain of ORCA 7 inputs from a preset and
runs them in the background.

## Windows

`Manta_Setup.exe` installs it like any other program (`BUILD_INSTALLER.bat` makes that file; from the sources: `.venv\Scripts\python manta_app.py`).
The first time it looks for ORCA inside WSL and on the computer, and copies the jobs WSL already has into the job list.

- **Machines** (File > Machines, or beside *Run on*): where calculations run. *WSL*, *a server over SSH* or *ORCA for Windows*. "Check the
  connection" finds ORCA, OpenMPI, the memory and the queue system. A cluster that needs `module load orca` takes it in *Commands before ORCA*.
- **SSH**: your SSH agent, the keys in `.ssh`, a key file or a password. A password is asked for when it is needed, kept in memory until Manta
  closes and never saved. A new server's fingerprint is shown first; a server whose key changed is refused.
- **Jobs** go on without Manta; on a server also with this computer off. Manta copies the results back while it is open (files above 60 MB, such as
  orbitals, stay on the machine). With Slurm or PBS the job goes through `sbatch` or `qsub` with the cores, memory and time limit asked for.
  Jobs in WSL end when Windows shuts down: *Start / continue* goes on from the last finished step.
- **Get jobs from** copies the jobs a machine has and the list does not. Nothing is changed there.
- **Files**: this computer beside the machine. Drag, or use the arrows; F2 renames, Delete deletes (asks first; for good on the machine), a
  double-click edits a text file. The folder of a running job can be neither renamed nor deleted.
- **Terminal**: tabs with PowerShell, WSL or a server. Ctrl+C copies when something is selected, Ctrl+V pastes.

`orcaapp/machines.py` holds the connections, `remote.py` the jobs on them, `machines_gui.py`, `files_gui.py` and `terminal.py` the windows. The tests
use a stand-in for ORCA and an SSH server on 127.0.0.1; no real machine is reached.

## Start on Linux or inside WSL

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

5. **ORCA manual**: ORCA's manual as Markdown, searchable — but Manta does not come with it and the installer does
   not carry it. It is ORCA's own document, so it is not ours to hand on: download it with your copy of ORCA, keep it
   as Markdown sections, and say where it is (the button on the manual tab, or the *ORCA manual folder* setting).
   `Manuals\orca7-manual` beside the programs is looked in as well, so one copy serves every checkout;
   `orcaapp/manual.py` lists the places it looks in, best first, and `where_to_put_it()` is what a copy without one
   says. Without the manual the tab asks for it and keyword completion falls back to `orcaapp/data/keywords.json`. In any input editor, F1 or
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

## Audit trail and sign-off

Every line of a project's history says who was logged in when it was written. Sign off (in the project's history)
records who reviewed the project, in what role and why, and keeps a fingerprint of everything but the history, so a
later change shows as "changed since it was signed". It asks for no password and does not lock the project: it is the
laboratory record of a review, not the electronic signature 21 CFR Part 11 or Annex 11 ask for.

## Scripts of your own

The Scripts menu runs short Python files kept in `%APPDATA%\Manta\scripts` (Scripts > Open the scripts folder makes
it, with one example in it). The first line of a file's docstring is its name in the menu, and while it runs it is
given `win` (this window), `program`, `project` (the project last opened, or None), `say` and `folder`. A script that
goes wrong shows its traceback instead of taking the program down. Nothing is downloaded: the files are yours.

## Find in projects

File > Find in projects looks for a word anywhere in a project - its notes, its files, the results any of the five
programs left, what was done to it - in the one last opened, and in every project of the library when asked.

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

## Open stereochemistry

When a drawing or SMILES leaves a double bond or a stereocentre open, the 3D builder picks one. Manta says which one it
built, next to the Run button, because the wrong E/Z isomer of a dye changes its spectrum.

Open conjugated chains (cyanines, betalains, polyenes) are built flat and extended (s-trans). MMFF94 twists charged chains,
and from there the DFT optimisation of two betalains ended in the folded form. Use the conformer search, or your own .xyz,
when the folded form is the one you want.

After the optimisation Manta checks the geometry again and says so, next to the result and in the comparison table, when
a double bond turned to the other isomer, a conjugated chain ended up folded (s-cis) or an aromatic ring lies on another part of the π system. Both shift the
spectrum and can hide a method error.

## Memory (from the manual, section 2.5)

ORCA can use more than `%MaxCore`, so cores x maxcore is kept under 78 % of the RAM; the default maxcore is at most
4096 MB (ORCA's own default, enough for DFT). Coupled cluster wants at least 8000 MB per core: with less it batches or
stops, so use fewer cores. A 6 x 2000 MB DLPNO-STEOM-CCSD run here peaked at 14.6 GB and was killed.

A job may use at most 85 % of the RAM plus 1 GB of swap (systemd limit). A step that goes over it is killed on its own,
without freezing the machine, and is tried again with half the processes. Double-hybrid TDDFT needs more memory per
process than the optimisation before it, so on small machines that step gets fewer cores with 1500 MB each. Scratch files
of failed and cancelled steps (tens of GB for STEOM) are deleted.

## Results

The spectrum is a molar absorptivity (area of each band = its oscillator strength); a nearly forbidden band also gets a
magnified curve. The measured λmax is saved with the job and compared with the strongest state within 0.8 eV of it.
**Compare with experiment** lists every job that has one, with the mean errors, and saves them as CSV.

**Conformer search (GOAT)** is a step for flexible molecules: ORCA searches the conformers with xTB (bonds kept, and every
drawn double bond held E or Z by a constraint) and the lowest one goes to the DFT optimisation instead of the MMFF one.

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

## More than spectra

- **While a job runs**: the *Progress* tab shows the energy and the largest gradient of every optimisation step. A notification says when a job ends or fails.
- **IR and Raman** (preset): the spectrum, and every vibration moving in 3D. Negative numbers are imaginary modes.
- **Orbitals and electron density** (preset): HOMO-1 to LUMO+1, density and spin density in 3D. *Size of the lobes* sets how much of the orbital is inside.
- **NMR shifts** (preset): *Compare in Spinora* opens the shieldings beside the measured spectrum.
- **Transition states** (presets): scan a distance, angle or dihedral with xTB and press *Use this geometry* at the highest point; or go from one structure to the product with
  NEB-TS. DFT then optimises the transition state, checks that it has exactly one imaginary mode and follows it down both sides (IRC). The product needs the same atoms in the same order.
- **Redox potential and pKa** (presets, and Tools > *Redox potentials and pKa*): against SHE, SCE, Ag/AgCl or ferrocene; a pKa is much better with a similar acid of known pKa as reference.
- **Tools > Many calculations**: one calculation for many molecules, several methods, or all conformers of a GOAT search.
- **Tools > Reaction energy**: ΔE, ΔH, ΔG and K from finished jobs; it says when the reaction is not balanced or the methods differ.
- **Tools > Average over conformers**: UV-Vis and ECD weighted by Boltzmann.

## ORCA 7 details built in

- `TDA` goes in the `%tddft` block; ORCA 7 refuses it on the `!` line.
- Double hybrids get the /C set of their def2 basis (`AutoAux` only when there is none: with diffuse functions it can
  become linearly dependent and stop ORCA, as for pentacene); their TDDFT table is the (D)-corrected one (DSD-PBEP86 gets a warning: ORCA applies its
  (D) unscaled).
- ESD uses the LibXC form of B3LYP/PBE0 (the native one has no third derivative), gets a copy of the frequency Hessian
  (ESD renames the file it is given) and `HessFlag VG` (AHAS gave unphysical excited-state frequencies with SMD).
- A step that segfaults is retried; an optimisation restarts from its last geometry.
- Start / continue on a stopped or failed job keeps the finished steps and resumes an optimisation from its last geometry.
  A step whose .inp is newer than its .out (edited by hand) runs again, and so does everything after it.
- ORCA ends normally when an optimisation runs out of cycles. The job then stops as failed ("2_opt not converged")
  instead of computing spectra on that geometry; only the xTB pre-optimisation may end unconverged.
- DLPNO-STEOM has no solvent response in the excited states: `DoSolv` is accepted but changes nothing (ORCA 7.0,
  formaldehyde in water), so Manta leaves it out and says so.
- On WSL: jobs stop when WSL shuts down, which happens when its last window closes. Manta therefore holds a hidden
  session open while a job is queued or running (`~/.local/state/manta/keep-awake.sh`).

## Develop

```bash
cd ~/orca-app && .venv/bin/python -m pytest -q tests
```

## Linux

There is a Linux build of Manta, made on GitHub's Linux machines rather than locally: PyInstaller cannot
cross-compile, so a Linux program has to be built on Linux. **Actions > "Linux build" > Run workflow** produces
two things, both under the run's Artifacts (and attached to the release when the run came from a version tag):

| File | What it is |
|---|---|
| `Manta_<version>_Linux_x86_64.AppImage` | One file. `chmod +x` it and run it; nothing is installed. |
| `Manta_<version>_Linux_x86_64.tar.gz` | Unpack and run `./INSTALL.sh` for a menu entry and an icon. Everything goes under `~/.local`, so no administrator rights; `./INSTALL.sh --remove` takes it out again. |

It is built inside a Debian 12 container deliberately: a program built against an older glibc runs on newer
distributions but not the other way round, so building against glibc 2.36 is what makes the file work on more than
the machine that built it (Ubuntu 22.04 and later, Debian 12 and later, Fedora 37 and later). An AppImage needs
FUSE on the computer that runs it; where that is missing, `--appimage-extract-and-run` works without it.

The terminal and the SSH side already work on Linux without `pywinpty`, which is a Windows-only requirement:
`orcaapp/terminal.py` opens a POSIX pty instead, and `alive()` asks systemd rather than the Windows process API.

Which modules go into the build is read from the project folder (`packaging/linux/Manta.spec`), not kept as a
list by hand.
