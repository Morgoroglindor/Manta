"""tour_steps.py - the guided tour of Manta (tour.py): azulene, from a drawn molecule to a finished calculation.

Nothing here runs ORCA. The example job folder is written by Manta's own job writer, and its output files are
written after the format of the ORCA manual and of ORCA 6/7 outputs, with numbers close to azulene's measured
bands (about 580 and 340 nm). They are there to show what Manta does with a result, never to be compared with a
real calculation.
"""
import json
import os

SMILES = 'c1ccc2cccc2cc1'                                    # azulene: five- and seven-membered rings, and blue
NAME = 'azulene'

OPT_OUT = '''
                                 *****************
                                 * O   R   C   A *
                                 *****************

                         Program Version 7.0.0 - RELEASE -

                         ***  example output, not a real run  ***

                   *** THE OPTIMIZATION HAS CONVERGED ***

---------------------------------
CARTESIAN COORDINATES (ANGSTROEM)
---------------------------------
{xyz}

FINAL SINGLE POINT ENERGY      -385.812345678901

Total enthalpy                    ...  -385.63520000 Eh
Final Gibbs free energy         ...  -385.67410000 Eh

****ORCA TERMINATED NORMALLY****
'''

TD_OUT = '''
                                 *****************
                                 * O   R   C   A *
                                 *****************

                         Program Version 7.0.0 - RELEASE -

                         ***  example output, not a real run  ***

FINAL SINGLE POINT ENERGY      -385.812345678901

-----------------------------------------------------------------------------
ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS
-----------------------------------------------------------------------------
State   Energy    Wavelength  fosc         T2        TX       TY       TZ
        (eV)        (cm-1)      (nm)     (au**2)    (au)     (au)     (au)
-----------------------------------------------------------------------------
  0-1A  ->  1-1A    2.138   17244.0    580.0   0.000900  0.011  0.000  0.000
  0-1A  ->  2-1A    3.646   29407.0    340.1   0.085000  0.410  0.000  0.000
  0-1A  ->  3-1A    4.510   36375.0    274.9   0.640000  2.930  0.000  0.000
  0-1A  ->  4-1A    5.902   47603.0    210.1   0.210000  0.740  0.000  0.000
  0-1A  ->  5-1A    6.311   50902.0    196.5   0.035000  0.120  0.000  0.000

****ORCA TERMINATED NORMALLY****
'''


def _xyz_block(s):
    return '\n'.join(f'  {el:<2s} {x:12.6f} {y:12.6f} {z:12.6f}' for el, x, y, z in s.xyz)


def make(folder):
    """Writes the example files and returns them: {'xyz': path, 'job': path of the finished example job folder}."""
    from orcaapp import protocols, runner, structure
    from orcaapp.settings import Settings
    os.makedirs(folder, exist_ok=True)
    s = structure.from_smiles(SMILES, NAME)[0]
    s.charge, s.mult = 0, 1
    if not s.xyz:
        structure.build3d(s, n_confs=1)
    s.method = 'built from the drawing, for the tour'
    xyz_path = os.path.join(folder, f'{NAME}.xyz')
    with open(xyz_path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(s.xyz_text(f'{NAME} charge 0 mult 1 (example)'))

    jobs_dir = os.path.join(folder, 'jobs')
    os.makedirs(jobs_dir, exist_ok=True)
    job = os.path.join(jobs_dir, f'{NAME}-example')
    if not os.path.isfile(os.path.join(job, 'job.json')):
        calc = protocols.Calc(optimise=True, tddft=True, nroots=5, solvent='')
        steps = protocols.steps(calc)
        made = runner.prepare(Settings(jobs_dir=jobs_dir, system='Linux'), s, steps, f'{NAME}-example', calc=calc)
        if made != job:                                      # unique_dir added a number: keep the name we promised
            os.rename(made, job)
            meta = runner.read_meta(job) or {}
            meta['name'] = os.path.basename(job)
            runner.write_meta(job, meta)
        meta = runner.read_meta(job) or {}
        for st in meta.get('steps', []):                     # an output for every step the job has
            text = TD_OUT if 'td' in st['name'].lower() or 'exc' in st['name'].lower() else \
                OPT_OUT.format(xyz=_xyz_block(s))
            with open(os.path.join(job, st['name'] + '.out'), 'w', encoding='utf-8', newline='\n') as f:
                f.write(text)
        with open(os.path.join(job, 'README.txt'), 'w', encoding='utf-8') as f:
            f.write('Example job of the guided tour. The .out files were written by Manta to show what it reads from '
                    'a result; no ORCA run produced them. Delete this folder whenever you like.\n')
    return {'xyz': xyz_path, 'job': job, 'jobs_dir': jobs_dir}


def steps(win, files):
    """[(title, text, button or '', function or None)]"""
    from orcaapp import structure
    keep = {}

    def open_example():
        mols = structure.load(files['xyz'])
        win.set_molecules(mols)
        win.tabs.setCurrentIndex(0)

    def show_inputs():
        win.make_preview(keep_edits=False)
        if win.input_tabs.count():
            win.input_tabs.setCurrentIndex(0)

    def edit_by_hand():
        if not win.editors:
            show_inputs()
        e = win.editors[0]
        if '# my own line' not in e.toPlainText():
            e.setPlainText(e.toPlainText().rstrip() + '\n# my own line: Manta keeps what you type here\n')

    def show_example_result():
        keep.setdefault('jobs_dir', win.s.jobs_dir)
        win.s.jobs_dir = files['jobs_dir']                    # only in this window: nothing is saved to settings
        win.refresh_jobs()
        win.tabs.setCurrentIndex(1)

    def back_to_my_jobs():
        if 'jobs_dir' in keep:
            win.s.jobs_dir = keep.pop('jobs_dir')
        win.refresh_jobs()

    def search_manual():
        win.tabs.setCurrentWidget(win.manual_page)
        win.man_query.setText('TDDFT')
        win.search_manual('TDDFT')

    return [
        ('A molecule to start from',
         f'The tour wrote {NAME}.xyz, the molecule whose colour is the textbook example of a '
         'calculation worth doing. Open it and Manta shows the geometry and the charge and spin it will use.',
         'Open the example molecule', open_example),
        ('The inputs Manta writes',
         'Manta turns the steps you tick into ORCA input files, one per step, and shows them before anything runs. '
         'Everything on the left — functional, basis set, solvent, cores — is written into these files.',
         'Show the inputs', show_inputs),
        ('Your own hand on the input',
         'Anything ORCA understands can be typed straight into the input. Manta keeps what you typed, warns you when '
         'a change of options would overwrite it, and holds a recovery copy, so hand edits are not lost in a crash.',
         'Add a line by hand', edit_by_hand),
        ('A finished calculation',
         'The tour also wrote a finished example job. Manta reads the energy, the optimised geometry and the '
         'excited states out of the ORCA output. For the tour this window looks at the example jobs folder; the '
         'last step puts your own back.',
         'Show the example result', show_example_result),
        ('The spectrum, and the other programs',
         'From the excited states Manta draws the UV-Vis spectrum, and the pack takes it further: Xpectra opens the '
         'same output as a spectrum to compare with a measurement, Kekulex opens the optimised geometry, and a '
         'project (File > Start here) keeps the calculation beside the measured data of the same sample.',
         '', None),
        ('Where the work runs',
         'Jobs run on this computer, in WSL, or on a server over SSH — Machines holds the sign-in, the Files tab '
         'copies in both directions, and the Terminal tab is a real shell on that machine. Manta writes the queue '
         'script (Slurm included) and watches the job while it runs.',
         '', None),
        ('The manual is in here',
         "ORCA's manual is searchable inside Manta, and F1 on any keyword in an input opens what it means. Press the "
         'button to see what it says about TDDFT.',
         'Search the manual', search_manual),
        ('That is the tour',
         'The example files stay in the folder named below; delete them whenever you like. This step puts your own '
         'jobs folder back in front.',
         'Back to my jobs', back_to_my_jobs),
    ]


PT = {}                                                      # Manta has no Portuguese interface yet
