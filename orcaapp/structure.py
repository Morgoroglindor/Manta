"""structure.py - from a drawing or file to a 3D geometry for ORCA: reads Kekulex .sed, MOL/SDF, SMILES and XYZ, splits
a drawing into its molecules, works out charge and multiplicity, and builds 3D with RDKit (ETKDG conformers, optional
MMFF94/UFF minimisation, lowest conformer kept). No Qt here."""
import json
import os
import sys
from dataclasses import dataclass, field, replace

import numpy as np
from rdkit import Chem, RDLogger
from rdkit.Chem import AllChem, Descriptors, rdMolDescriptors, rdMolTransforms

RDLogger.DisableLog('rdApp.*')


ACIDS = (('sulfonic acid', '[OX2H]S(=O)=O'), ('carboxylic acid', '[OX2H]C=O'), ('phosphoric acid', '[OX2H]P=O'), ('ammonium or iminium', '[#7;+;!H0]'), ('thiol', '[SX2H]'),
         ('phenol', '[OX2H]c'), ('enol', '[OX2H]C=C'), ('imide or amide NH', '[#7;!H0]C=O'), ('aromatic NH', '[nH]'), ('alcohol', '[OX2H]'), ('amine', '[#7;!H0]'))


@dataclass
class Structure:
    name: str
    mol: object = None                                      # RDKit molecule (None for a plain .xyz)
    xyz: list = field(default_factory=list)                 # [(element, x, y, z)] once there is a geometry
    charge: int = 0
    mult: int = 1
    method: str = ''                                        # how the geometry was made
    notes: list = field(default_factory=list)
    drawn: object = None                                    # mol as drawn, before build3d gave it hydrogens and stereo
    guessed: str = ''                                       # stereochemistry the drawing left open, and what was built

    def formula(self):
        if self.mol is not None:
            return rdMolDescriptors.CalcMolFormula(self.mol)
        counts = {}
        for el, *_ in self.xyz:
            counts[el] = counts.get(el, 0) + 1
        keys = (['C', 'H'] if 'C' in counts else []) + sorted(k for k in counts if k not in ('C', 'H') or 'C' not in counts)
        return ''.join(k + (str(counts[k]) if counts[k] > 1 else '') for k in keys if k in counts)

    def smiles(self):
        """The SMILES of this structure, or '' when RDKit cannot make one.

        A geometry read from an .xyz has bonds worked out from the distances alone: every bond single and every atom
        uncharged. An ammonium nitrogen then has four bonds and no charge, which RDKit refuses to sanitise, so this
        used to raise in the middle of writing a job folder. It never raises now: when the molecule cannot be
        sanitised, there is no SMILES to give and the caller gets an empty one."""
        if self.mol is None:
            return ''
        try:
            return Chem.MolToSmiles(Chem.RemoveHs(self.mol))
        except Exception:                                    # AtomValenceException and the rest of RDKit's refusals
            return ''

    def best_smiles(self):
        """The SMILES to write down for this structure, with bond orders where they can be worked out.

        A geometry read from an .xyz carries connectivity only, so its SMILES shows single bonds and radicals
        ("[O][C]([O])..."), which is misleading as a label. Once the charge is known, RDKit can work out the bond
        orders from the geometry: that is tried here, and the connectivity SMILES is the fallback."""
        if self.mol is None:
            return ''
        if 'xyz' in (self.method or '') and self.mol.GetNumAtoms() <= 200:
            try:
                from rdkit.Chem import rdDetermineBonds
                m = Chem.Mol(self.mol)
                rdDetermineBonds.DetermineBonds(m, charge=int(self.charge))
                return Chem.MolToSmiles(Chem.RemoveHs(m))
            except Exception:
                pass                                         # no set of bond orders fits: the plain one will do
        return self.smiles()

    def xyz_text(self, comment=''):
        lines = [str(len(self.xyz)), comment or self.name]
        lines += [f'{el:2s} {x:14.8f} {y:14.8f} {z:14.8f}' for el, x, y, z in self.xyz]
        return '\n'.join(lines) + '\n'

    def electrons(self):
        z = sum(Chem.GetPeriodicTable().GetAtomicNumber(el) for el, *_ in self.xyz) if self.xyz else \
            sum(a.GetAtomicNum() for a in Chem.AddHs(self.mol).GetAtoms())
        return z - self.charge

    def homo(self):
        """The number of the highest filled (alpha) orbital, counted from 0; def2 core potentials take electrons out from Rb on."""
        core = sum(28 if 37 <= z <= 57 else 60 if 72 <= z <= 86 else 28 if 58 <= z <= 71 else 0
                   for z in (Chem.GetPeriodicTable().GetAtomicNumber(el) for el, *_ in self.xyz))
        return (self.electrons() - core + self.mult - 1) // 2 - 1

    def acid_hydrogens(self):
        """[(atom number of the H, what it sits on)], the most acidic kind first; needs the 3D geometry."""
        if self.mol is None or not self.xyz or self.mol.GetNumAtoms() != len(self.xyz):
            return []
        out, seen = [], set()
        for name, smarts in ACIDS:
            for m in self.mol.GetSubstructMatches(Chem.MolFromSmarts(smarts)):
                a = self.mol.GetAtomWithIdx(m[0]); hs = [n.GetIdx() for n in a.GetNeighbors() if n.GetAtomicNum() == 1]
                if hs and a.GetIdx() not in seen:
                    seen.add(a.GetIdx()); out.append((hs[0], f'{name} ({a.GetSymbol()}{a.GetIdx()})'))
        return out

    def without(self, i):
        """.xyz text of the molecule without atom i"""
        return replace(self, xyz=self.xyz[:i] + self.xyz[i + 1:]).xyz_text(f'{self.name} without H{i}')

    def radical_sites(self):
        if self.mol is None:
            return []
        return [f'{a.GetSymbol()}{a.GetIdx() + 1}' for a in self.mol.GetAtoms() if a.GetNumRadicalElectrons()]

    def is_open_shell(self):
        return self.mult > 1

    def shell(self):
        """A sentence saying whether the molecule is closed or open shell, as the calculation will treat it."""
        e = self.electrons()
        if self.check_spin():
            return ''
        sites = self.radical_sites()
        if self.mult == 1:
            if sites:
                return (f'Closed shell (singlet), but the drawing has radical centres on {", ".join(sites)}: an '
                        'open-shell singlet or diradical needs broken-symmetry DFT, which Manta does not set up.')
            return f'Closed shell: singlet, all {e} electrons paired (restricted, RKS).'
        names = {2: 'doublet', 3: 'triplet', 4: 'quartet', 5: 'quintet', 6: 'sextet'}
        n = self.mult - 1
        where = f' Radical centre{"s" if len(sites) > 1 else ""}: {", ".join(sites)}.' if sites else ''
        return (f'Open shell: {names.get(self.mult, f"multiplicity {self.mult}")}, {n} unpaired electron'
                f'{"s" if n > 1 else ""} (unrestricted, UKS).{where}')

    @staticmethod
    def lowest_mult(electrons):
        return 1 if electrons % 2 == 0 else 2

    def check_spin(self):
        """'' or a sentence when charge and multiplicity cannot go together."""
        if (self.electrons() + self.mult - 1) % 2:
            return (f'{self.electrons()} electrons cannot have multiplicity {self.mult}: '
                    'change the charge or the multiplicity.')
        return ''


def charge_mult(mol):
    charge = Chem.GetFormalCharge(mol)
    radicals = sum(a.GetNumRadicalElectrons() for a in mol.GetAtoms())
    return charge, radicals + 1


def from_mol(mol, name):
    mol = Chem.Mol(mol)
    q, m = charge_mult(mol)
    return Structure(name=name, mol=mol, charge=q, mult=m)


def split(mol, name):
    """One Structure per disconnected molecule, largest first (a drawing often holds several)."""
    frags = Chem.GetMolFrags(mol, asMols=True, sanitizeFrags=True)
    frags = sorted(frags, key=lambda f: -f.GetNumHeavyAtoms())
    if len(frags) == 1:
        return [from_mol(frags[0], name)]
    return [from_mol(f, f'{name}_{k + 1}') for k, f in enumerate(frags)]


def read_kekulex(path, kekulex_dir):
    """A Kekulex .sed drawing to an RDKit molecule, using Kekulex's own model and chem modules (no Qt needed)."""
    if getattr(sys, 'frozen', False):                       # the installed program carries both modules
        kekulex_dir = sys._MEIPASS
    elif not kekulex_dir or not os.path.isfile(os.path.join(kekulex_dir, 'chem.py')):
        raise ValueError('Reading .sed drawings needs the Kekulex folder (set it in Settings).')
    if kekulex_dir not in sys.path:
        sys.path.insert(0, kekulex_dir)
    import chem as kchem                                    # Kekulex modules
    import model as kmodel
    with open(path, encoding='utf-8', errors='replace') as f:
        doc = kmodel.Doc.from_dict(json.load(f))
    ex = doc.expanded()
    ex = ex[0] if isinstance(ex, tuple) else ex
    mol, _, err = kchem.to_mol(ex)
    if mol is None:
        raise ValueError(err or 'The drawing holds no structure.')
    return mol


def charge_the_obvious(mol):
    """Connectivity alone leaves every atom uncharged, which RDKit refuses for an ammonium or a borate.

    Where an atom has one bond too many for its element and the charge is not in doubt (N, O, S, P with one bond
    extra are positive; B with four is negative), the charge is written in, so the molecule sanitises and has a
    SMILES. Anything less obvious is left alone, and smiles() then returns ''."""
    if mol is None:
        return None
    try:
        Chem.SanitizeMol(mol)
        return mol
    except Exception:
        pass
    plus = {7: 3, 8: 2, 16: 2, 15: 3}                        # element -> how many bonds it has when uncharged
    for a in mol.GetAtoms():
        n = int(sum(b.GetBondTypeAsDouble() for b in a.GetBonds()))
        if a.GetAtomicNum() in plus and n == plus[a.GetAtomicNum()] + 1 and a.GetFormalCharge() == 0:
            a.SetFormalCharge(1); a.SetNumExplicitHs(0); a.SetNoImplicit(True)
        elif a.GetAtomicNum() == 5 and n == 4 and a.GetFormalCharge() == 0:
            a.SetFormalCharge(-1); a.SetNoImplicit(True)
    try:
        Chem.SanitizeMol(mol)
    except Exception:
        return mol                                           # still not a molecule RDKit will take: no SMILES, no crash
    return mol


def read_xyz(path):
    with open(path, encoding='utf-8', errors='replace') as f:
        lines = f.read().splitlines()
    n = int(lines[0].split()[0])
    atoms = []
    for line in lines[2:2 + n]:
        p = line.split()
        atoms.append((p[0].capitalize(), float(p[1]), float(p[2]), float(p[3])))
    return atoms


def load(path, kekulex_dir=''):
    """A list of Structures (one per molecule in the file)."""
    name = os.path.splitext(os.path.basename(path))[0]
    ext = os.path.splitext(path)[1].lower()
    if ext == '.xyz':
        s = Structure(name=name, xyz=read_xyz(path), method='read from .xyz')
        try:                                                # bonds from distances, for the charge guess and preview
            mol = Chem.MolFromXYZFile(path)
            from rdkit.Chem import rdDetermineBonds
            rdDetermineBonds.DetermineConnectivity(mol)
            s.mol = charge_the_obvious(mol)
        except Exception:
            s.mol = None
        return [s]
    if ext == '.sed':
        mol = read_kekulex(path, kekulex_dir)
    elif ext in ('.mol', '.sdf', '.sd'):
        mol = next((m for m in Chem.SDMolSupplier(path, removeHs=False) if m is not None), None)
        if mol is None:
            raise ValueError('The file holds no readable structure.')
    elif ext in ('.smi', '.smiles', '.txt'):
        with open(path, encoding='utf-8', errors='replace') as f:
            return from_smiles(f.read().split()[0], name)
    else:
        raise ValueError(f'Unknown file type {ext}.')
    out = split(mol, name)
    if ext in ('.mol', '.sdf', '.sd') and mol.GetNumConformers() and mol.GetConformer().Is3D() and len(out) == 1:
        out[0].xyz = coords(Chem.AddHs(mol, addCoords=True))
        out[0].method = 'read from file (3D)'
    return out


def from_smiles(smiles, name='molecule'):
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        raise ValueError('That SMILES could not be read.')
    return split(mol, name)


def coords(mol, conf_id=-1):
    conf = mol.GetConformer(conf_id)
    return [(a.GetSymbol(), *conf.GetAtomPosition(a.GetIdx())) for a in mol.GetAtoms()]


def _separate_charges(mol):
    """True for a zwitterion: + and - on atoms that are not neighbours (a nitro group or an N-oxide does not count)."""
    own = [a for a in mol.GetAtoms() if a.GetFormalCharge()
           and not any(b.GetFormalCharge() * a.GetFormalCharge() < 0 for b in a.GetNeighbors())]
    return len({a.GetFormalCharge() > 0 for a in own}) == 2


def _mmff(mol):
    """MMFF94 parameters, or None. No electrostatics in a zwitterion: unscreened charges fold the molecule onto itself."""
    if not AllChem.MMFFHasAllMoleculeParams(mol):
        return None
    props = AllChem.MMFFGetMoleculeProperties(mol)
    if _separate_charges(mol):
        props.SetMMFFEleTerm(False)
    return props


# X=C-C=Y with an open-chain middle bond: a polymethine or polyene. Not amides, esters or biaryls.
CHAIN = Chem.MolFromSmarts('[#6,#7]=[#6;!R]-;!@[#6;!R]=[#6,#7]')


def extend_chains(mol, conf_id):
    """Sets open conjugated chains flat and extended (s-trans) and relaxes the rest around them. MMFF94 sees a charged
    chain N+=C-C=C as separate bonds and twists it, and the DFT optimisation can then fall into the folded (s-cis) form,
    which absorbs tens of nm further to the red. Returns how many bonds were set."""
    hits = {tuple(sorted(h[1:3])): h for h in mol.GetSubstructMatches(CHAIN)}
    conf = mol.GetConformer(conf_id)
    props = _mmff(mol)
    if not hits or props is None:
        return 0
    for h in hits.values():
        rdMolTransforms.SetDihedralDeg(conf, *h, 180.0)
    ff = AllChem.MMFFGetMoleculeForceField(mol, props, confId=conf_id)
    for h in hits.values():
        ff.MMFFAddTorsionConstraint(*h, False, 178.0, 182.0, 500.0)
    ff.Minimize(maxIts=5000)
    return len(hits)


def build3d(s, minimise=True, n_confs=20, seed=0xF00D):
    """Gives s a 3D geometry: ETKDG conformers, each minimised with MMFF94 (UFF when MMFF has no parameters) when asked,
    the lowest kept. Returns s."""
    if s.drawn is None:
        s.drawn = Chem.Mol(s.mol)
    mol = Chem.AddHs(Chem.Mol(s.drawn), addCoords=True)
    p = AllChem.ETKDGv3()
    p.randomSeed = seed
    ids = list(AllChem.EmbedMultipleConfs(mol, numConfs=n_confs, params=p))
    if not ids:
        p.useRandomCoords = True
        ids = list(AllChem.EmbedMultipleConfs(mol, numConfs=n_confs, params=p))
    if not ids:
        raise ValueError('RDKit could not make a 3D structure of this molecule.')
    best, how = ids[0], 'ETKDG (not minimised)'
    if minimise:
        drawn = {i: _isomer(mol, i) for i in ids}
        props = _mmff(mol)
        if props:
            how = 'ETKDG + MMFF94' + (' without electrostatics' if _separate_charges(mol) else '')
            res = []
            for i in ids:
                ff = AllChem.MMFFGetMoleculeForceField(mol, props, confId=i)
                res.append((ff.Minimize(maxIts=5000), ff.CalcEnergy()))
        else:
            res = AllChem.UFFOptimizeMoleculeConfs(mol, maxIters=5000)
            how = 'ETKDG + UFF'
            s.notes.append('MMFF94 has no parameters for this molecule; UFF was used.')
        energies = [(e if conv == 0 else e + 1e-3, cid) for (conv, e), cid in zip(res, ids)]
        # opposite charges can pull a molecule through a double bond in the gas-phase force field: such conformers are out
        chain = 0
        for _, best in sorted(energies):
            chain = extend_chains(mol, best)
            if _isomer(mol, best) == drawn[best]:
                break
        else:
            raise ValueError('The force field turned a double bond round in every conformer; build without minimising.')
        how += f', lowest of {len(ids)} conformers'
        if chain:
            how += '; conjugated chain set flat and extended (s-trans)'
    s.mol = mol
    s.xyz = coords(mol, best)
    s.method = how
    s.guessed = guessed_stereo(s.drawn, mol, best)
    return s


def guessed_stereo(drawn, mol, conf_id):
    """A sentence on the double bonds and stereocentres the drawing leaves open, with what this 3D geometry has, or ''."""
    d = Chem.Mol(drawn)
    todo = [x for x in Chem.FindPotentialStereo(d) if x.specified != Chem.StereoSpecified.Specified]
    if not todo:
        return ''
    m = Chem.Mol(mol, confId=conf_id)
    Chem.AssignStereochemistryFrom3D(m)
    from rdkit.Chem import rdCIPLabeler
    rdCIPLabeler.AssignCIPLabels(m)
    out = []
    for x in todo:
        if x.type == Chem.StereoType.Bond_Double:
            i, j = d.GetBondWithIdx(x.centeredOn).GetBeginAtomIdx(), d.GetBondWithIdx(x.centeredOn).GetEndAtomIdx()
            it, label = m.GetBondBetweenAtoms(i, j), f'{d.GetAtomWithIdx(i).GetSymbol()}{i + 1}={d.GetAtomWithIdx(j).GetSymbol()}{j + 1}'
        elif x.type == Chem.StereoType.Atom_Tetrahedral:
            it, label = m.GetAtomWithIdx(x.centeredOn), f'{d.GetAtomWithIdx(x.centeredOn).GetSymbol()}{x.centeredOn + 1}'
        else:
            continue
        got = it.GetProp('_CIPCode') if it.HasProp('_CIPCode') else '?'
        if got == '?' and x.type == Chem.StereoType.Bond_Double:
            got = {'STEREOE': 'E', 'STEREOZ': 'Z', 'STEREOTRANS': 'E', 'STEREOCIS': 'Z'}.get(str(it.GetStereo()), '?')
        out.append(f'{label} built as {got}')
    if not out:
        return ''
    return ('The drawing leaves stereochemistry open: ' + ', '.join(out) + '. The wrong E/Z isomer changes the spectrum: '
            'draw the one you mean (in SMILES with / and \\, or @).')


def _isomer(mol, conf_id):
    """0 or 180 for each double bond of double_bonds(), in one conformer."""
    return [t[4] for t in double_bonds(Structure(name='', mol=mol, xyz=coords(mol, conf_id)))]


def double_bonds(s):
    """[(i, j, k, l, 0 or 180)]: the torsion over each double bond outside rings that has an E and a Z form, as built."""
    if s.mol is None or not s.xyz or s.mol.GetNumAtoms() != len(s.xyz):
        return []
    out = []
    for b in s.mol.GetBonds():
        if b.GetBondType() != Chem.BondType.DOUBLE or b.IsInRing():
            continue
        j, k = b.GetBeginAtomIdx(), b.GetEndAtomIdx()
        ends = [sorted((a.GetIdx() for a in s.mol.GetAtomWithIdx(x).GetNeighbors() if a.GetIdx() != y),
                       key=lambda i: (s.mol.GetAtomWithIdx(i).GetAtomicNum() == 1, i)) for x, y in ((j, k), (k, j))]
        if all(ends):
            q = ends[0][0], j, k, ends[1][0]
            out.append((*q, 0 if _torsion(*(np.array(s.xyz[i][1:]) for i in q)) < 90 else 180))
    return out


def _torsion(a, b, c, d):
    """0 to 180 degrees."""
    n1, n2 = np.cross(b - a, c - b), np.cross(c - b, d - c)
    return float(np.degrees(np.arccos(np.clip(n1 @ n2 / np.linalg.norm(n1) / np.linalg.norm(n2), -1, 1))))


def _mapped(smiles, path):
    """(drawing without H, its atom numbers in the XYZ, coordinates), matched by connectivity alone, or None."""
    from rdkit.Chem import rdDetermineBonds
    drawn, geo = Chem.MolFromSmiles(smiles or ''), Chem.MolFromXYZFile(path)
    if drawn is None or geo is None:
        return None
    rdDetermineBonds.DetermineConnectivity(geo)
    q = Chem.RWMol()
    for a in drawn.GetAtoms():
        q.AddAtom(Chem.AtomFromSmarts(f'[#{a.GetAtomicNum()}]'))
    for b in drawn.GetBonds():
        q.AddBond(b.GetBeginAtomIdx(), b.GetEndAtomIdx(), Chem.BondType.SINGLE)
        q.ReplaceBond(q.GetNumBonds() - 1, Chem.BondFromSmarts('~'))
    hit = geo.GetSubstructMatch(q)
    return (drawn, hit, geo.GetConformer().GetPositions()) if hit else None


def shape_notes(smiles, path):
    """What in an optimised geometry can shift the spectrum without anyone noticing: a double bond turned to the other
    isomer, a conjugated chain folded to s-cis, or a ring lying on another part of the pi system. A list of sentences."""
    found = _mapped(smiles, path)
    if not found:
        return []
    mol, at, xyz = found
    out, seen = [], set()
    for h in mol.GetSubstructMatches(CHAIN):
        if (mid := frozenset(h[1:3])) in seen:
            continue
        seen.add(mid)
        t = _torsion(*(xyz[at[i]] for i in h))
        if t < 90:
            out.append(f'The conjugated chain is folded (s-cis, torsion {t:.0f}°). The folded form usually absorbs further '
                       'to the red than the extended one (180°): check that it is the one you mean.')
        elif t < 150:
            out.append(f'The conjugated chain is twisted (torsion {t:.0f}°, flat is 180°).')
    for b in mol.GetBonds():
        want = {Chem.BondStereo.STEREOE: 'E', Chem.BondStereo.STEREOZ: 'Z'}.get(b.GetStereo())
        if want:
            i, l = b.GetStereoAtoms()
            j, k = b.GetBeginAtomIdx(), b.GetEndAtomIdx()
            if mol.GetBondBetweenAtoms(i, j) is None:
                j, k = k, j
            if (_torsion(*(xyz[at[x]] for x in (i, j, k, l))) > 90) != (want == 'E'):
                a, c = mol.GetAtomWithIdx(j).GetSymbol(), mol.GetAtomWithIdx(k).GetSymbol()
                out.append(f'This is another isomer than the one drawn: a {a}={c} bond drawn {want} is now '
                           f'{"Z" if want == "E" else "E"}. The result belongs to that isomer.')
    # pi units: atoms joined by conjugated bonds; a ring stacked on another unit has most of its atoms close to it
    unit = list(range(mol.GetNumAtoms()))
    for b in mol.GetBonds():
        if b.GetIsConjugated():
            i, j = unit[b.GetBeginAtomIdx()], unit[b.GetEndAtomIdx()]
            unit = [i if u == j else u for u in unit]
    for ring in mol.GetRingInfo().AtomRings():
        if not all(mol.GetAtomWithIdx(i).GetIsAromatic() for i in ring):
            continue
        for u in {x for x in unit if unit.count(x) >= 4} - {unit[ring[0]]}:
            other = xyz[[at[i] for i in range(len(unit)) if unit[i] == u]]
            near = [np.linalg.norm(other - xyz[at[i]], axis=1).min() for i in ring]
            if sum(x < 3.8 for x in near) >= 4:
                out.append(f'An aromatic ring lies on another part of the π system (closest contact {min(near):.1f} Å). '
                           'Stacking shifts and weakens bands, and conformer searches with an implicit solvent favour it: '
                           'compare with a stretched-out conformer.')
                break
    return out


def heavy_atoms(s):
    return s.mol.GetNumHeavyAtoms() if s.mol is not None else sum(1 for el, *_ in s.xyz if el != 'H')


def mass(s):
    return Descriptors.MolWt(s.mol) if s.mol is not None else 0.0
