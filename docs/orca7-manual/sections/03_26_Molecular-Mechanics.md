# **3.26 Molecular Mechanics** 

Since version 4.2 ORCA features its own independent Molecular Mechanics (MM) implementation. 

The minimum input necessary for an MM treatment looks as follows. 

!MM %mm ORCAFFFilename "UBQ.ORCAFF.prms" end 

In this section we discuss usage of MM as well as basic keywords and options, i.e. 

- with which other features MM calculations can be combined 

- the basic structure of the ORCA Force Field File, 

- which force fields are supported, 

- how to generate the ORCA Force Field File, 

- how to manipulate the ORCA Force Field File, 

- how to speed up MM calculations, 

- further MM options and keywords. 

Further options important for QM/MM calculations will be discussed in section _Overview on ORCA’s Multiscale Implementation_ . 

## **3.26.1 Combining the MM module with other ORCA Features** 

Molecular mechanics was introduced as a prerequisite for multiscale simulations within ORCA. But MM calculations can also be used as a standalone, e.g. for cheap preoptomizations. 

Possible ORCA features are: 

- **Single Point Calculations** : Simple MM calculations as well as _QM/MM calculations_ 

- **Optimization** : Use all kinds of _geometry optimizations_ with all kinds of constraints, TS optimization, relaxed surface scans, and the ScanTS feature. Use the L-Opt and L-OptH features including the combination of all kinds of fragment optimizations (fix fragments, relax fragments, relax only specific elements in fragments, treat a fragment as a rigid body). 

- **Transition States and Minimum Energy Paths** : Bond breaking and bond forming are not possible using MM methods, but conformational changes or dispersion driven reactions can be studied on MM-level only. For such tasks ORCA _Nudged-Elastic Band method_ can be used. 

- **Conformational Searches** : Conformational Searches can be run with ORCA’s _GOAT_ module. 

- **Frequency Calculations** : Use regular _frequency calculations_ . If required, ORCA automatically switches on the _Partial Hessian Vibrational Analysis_ (PHVA) [603] calculation. (not tested for IONIC-CRYSTAL-QMMM) 

- **Molecular Dynamics** : Use the _Molecular Dynamics_ (MD) module for Born-Oppenheimer MD (BOMD) with MM. 

⚠ **Important** 

_Active regions_ can also be defined for MM calculations. They have to be _defined_ via the %qmmm block. 

## **3.26.2 Molecular Mechanics Force Field in ORCA** 

For the MM part of the QM/MM calculation force-field parameters are necessary. ORCA has its own parameter file format (ORCA force field file - ORCAFF.prms), which includes the atom specific parameters for nonbonded interactions: 

- partial charge 

- LJ coefficients 

and parameters for bonded interactions: 

- bonds 

- angles 

- Urey-Bradley terms 

- dihedrals 

- impropers 

- CMAP terms (cross-terms for backbone, currently not used) 

Individual parameters, like e.g. atomic charge, equilibrium bond length and force constant, …, can be conveniently modified directly within the ORCA Force Field File. 

### **Supported Force Field Types** 

For the MM part of the QM/MM calculation force field parameters are necessary. ORCA has its own force field file format (stored in files called basename.ORCAFF.prms), which is used internally. ORCA provides tools to convert other popular force fields into the ORCA force field file format. Currently, the following formats are supported to be converted to the ORCA force field file format: 

- **CHARMM psf files** : protein structure file from the CHARMM force field. The psf files can be easily prepared with the popular molecular visualizer VMD, together with its extensions (psfgen, QwikMD, fftk, which works together with ORCA ). The psf file contains information on the atom types and on the bonded interactions of all atoms. It does, however, not contain the parameters that belong to these interactions. These parameteres are stored in specific files, often ending with prm, but also par or str. The CHARMM parameter files come with VMD installation, can be directly downloaded. 

- **AMBER prmtop files** : topology files from the AMBER force field. Tutorials on how to generate AMBER prmtop files (for standard and non-standard molecules) can be found here. 

- **Open Force Field** : xml files from the openforcefield initiative. With the openff-toolkit xml topology files (compatible with the AMBER force field) can be easily generated for small and medium-sized non-standard molecules. For a tutorial see here. 

- **Simple force field** for small to medium-sized molecules: Alternatively, the orca_mm module can generate a simple approximate ORCAFF.prms file. For more options, see _Create simple force field: makeff_ . 

This concept has the following advantages: 

- Modification of force field parameters: Atom and bond specific parameters can be easily modified within the ORCA force field file, allowing the user maximum flexibility in modifying the force field, which might be particularly useful for chemical systems like transition metal complexes. 

- Standard and Non-Standard Ligands: Ligands can be easily and flexibly exchanged or added to the system, see _How to generate and manipulate the ORCA Force Field File_ . 

### **How to generate and manipulate the ORCA Force Field File** 

Once a ORCAFF.prms file is available, it can be manipulated, i.e. split up into several parts for individual molecules, new ORCAFF.prms files can be generated for non-standard molecules, and individual ORCAFF.prms files can be merged, as described in the following: 

### **Conversion from other formats to ORCAFF.prms: convff** 

The orca_mm module can convert psf and prm files (CHARMM), prmtop files (AMBER) or xml files (open force field from the openff toolkit, compatible to AMBER) to the ORCAFF file with the -convff flag. Input options are: 

orca_mm -convff <optional:-verbose> <FFInput> <PSFFILE> <PRMFILE(S)> 

Keywords: 

<FFInput> = -CHARMM <FFInput> = -AMBER <FFInput> = -OPENMM 

For CHARMM topologies, when a psf file is available for a system with standard residues, prepared by e.g. QwikMD, psfgen or other vmd tools, the conversion needs the psf plus the prm files as input: 

CHARMM example: orca_mm -convff -CHARMM 1C1E.psf par_all36_prot.prm toppar_water_ions_namd.str 

ORCA can also convert Amber topologies to the ORCAFF file. Here, only the prmtop file is required: 

AMBER example: orca_mm -convff -AMBER complex.prmtop 

ORCA can also convert xml files from the openff toolkit (AMBER compatible) to the ORCAFF file. Here, only the xml file is required: 

OPENFF example: orca_mm -convff -OPENMM complex.xml 

### **Divide a force field file: splitff** 

If a ORCAFF.prms file should be subdivided into several files, e.g. if the psf file stems from QWikMD with nonstandard molecules included, e.g. a ligand. In that case first the parameters of the ligand are split from the remaining system, next the ligand needs to be protonated, then a simple ORCAFF.prms file is generated via orca_mm’s makeff option, and finally the ligand’s new ORCAFF.prms file is added to the main systems file via the above described mergeff option. Note that the file can only be split into files for nonbonded fragments. 

Input options: 

orca_mm -splitff <optional:-verbose> <ORCAFFFILE> <A1> <optional:A2> ... Keywords: <ORCAFFFILE> = ORCA forcefield file. <A1> = Atom number of first atom of fragment that should belong to a new ORCA forcefield file <A2> = Atom number of first atom of fragment that should belong to a new ORCA forcefield file ... = More split atoms possible Note that atoms start counting at 1. Example: orca_mm -splitff 1C1E_substrate_noH.ORCAFF.prms 7208 

⚠ **Important** 

The atom indices passed to orca_mm will start from 1! 

### **Merge force field files: mergeff** 

If several ORCAFF.prms files are available and should be merged for an ORCA calculation, e.g. for a standard plus a non-standard molecule. 

Input options: 

orca_mm -mergeff <optional:-verbose> <ORCAFFFILE1> <ORCAFFFILE2> ... Keywords: <ORCAFFFILE1> = First ORCA forcefield file <ORCAFFFILE2> = Second ORCA forcefield file ... = More ORCA forcefield files possible Example: orca_mm -mergeff 1C1E.ORCAFF.prms substrate_withH.ORCAFF.prms 

### **Repeat force field files: repeatff** 

In case the same ORCAFF.prms file needs to be repeated multiple times, the repeatff functionality is available. 

Input options: 

orca_mm -repeatff <optional:-verbose> <ORCAFFFILE> <A> <ORCAFFFILE> = ORCA forcefield file. <A> = Factor (integer) defining how often this forcefield file␣ _�→_ should be repeated. Example: orca_mm -mergeff methanol.ORCAFF.prms 580 

This feature can be useful e.g. in the case of solvating a molecule, i.e. adding multiple copies of a solvent to a solute. First the solvent can be repeated N times, and subsequently the solute’s prms file can be merged together with the solvent prms file. 

### **Divide a PDB file: splitpdb** 

When splitting a ORCAFF.prms file, also splitting of the pdb file is required. The file can be split into an arbitrary number of individual files. 

This can be useful together with the splitff command. 

Input options: 

orca_mm -splitpdb <optional:-verbose> <PDBFILE> <A1> <optional:A2> ... Keywords: <PDBFILE> = PDB file. <A1> = Atom number of first atom of fragment that should belong to a new ORCA forcefield file <A2> = Atom number of first atom of fragment that should belong to a new ORCA forcefield file ... = More split atoms possible Note that atoms start counting at 1. Example: orca_mm -splitpdb 1C1E_substrate_noH.pdb 7208 

### **Merge PDB files: mergepdb** 

If several PDB files are available and need to be merged for an ORCA calculation, e.g. a protein and a ligand or multiple ligands, or a ligand that was first removed from a complex, then modified, and finally should get back into the complex PDB file. 

This can be useful together with the mergeff command. 

Input options: 

orca_mm -mergepdb <optional:-verbose> <1PDBFILE> <2PDBFILE> ... Keywords: <1PDBFILE> = First PDB file <2PDBFILE> = Second PDB file ... = More PDB files possible Example: orca_mm -mergepdb 1C1E.pdb substrate_withH.pdb 

### **Create simple force field: makeff** 

The orca_mm tool can generate an approximate force field for a molecule, storing it in ORCAFF.prms format. Here, the LJ coefficients are based on UFF parameters and the partial charges are based on a simple PBE or XTB calculation. The resulting topology is certainly not as accurate as an original CHARMM topology, but can still be used for an approximate handling of the molecule. Herewith, the molecule can be part of the QM region (having at least the necessary LJ coefficients), or part of the MM region as a non-active spectator - being not too close to the region of interest. In the latter case it is important that the molecule is not active, since bonded parameters are not available. However, it can still be optimized as a rigid body, see sections _Geometry Optimizations using the L-BFGS Optimizer_ and the usage in QM/MM calculations in section _Optimization with the Cartesian L-BFGS Minimizer_ , on MM level, optimizing its position and orientation with respect to the specific environment. 

Input options: 

orca_mm -makeff <optional:-verbose> <XYZ/PDBFILE> <optional:-C CHARGE> <optional:-M MULT> <optional:-nproc N> <optional:-CHARGE_OPTIONS> 

Keywords: 

<CHARGE> = charge of system <MULT> = multiplicity of system <-nproc N> = number of processors (Default 1) <-CHARGE_OPTIONS> = Structure Charge calculation <-PBE> input PBE <-PBEOpt> PBE opt. PBE <-PBEOptH> PBE H-opt. PBE <-XTB> input XTB <-XTBOpt> XTB opt. XTB <-XTBOptH> XTB H-opt. XTB <-XTBOptPBE> XTB opt. PBE <-noChargeCalc> distribute net charge evenly 

PBE Opt and SP level: RI-PBE/def2-SVP CPCM(Water), CHELPG charges XTB Opt and SP level: GFN2-XTB GBSA(Water), Mulliken partial charges 

Example: orca_mm -makeff substrate_withH.xyz -M 2 -XTBOptPBE 

Note that ORCA generates bonds based on simple distance rules, which enables ORCA to detect where to add link atoms between QM and MM atoms, see also section _Boundary Region_ . But the user is advised to treat a molecule, for which the ORCAFF.prms file was generated with the makeff option, either fully in the QM, or fully in the MM region, unless the charge distribution has been properly taken care of (due to the need of integer charges in QM and MM system). 

### **Get standard hydrogen bond lengths: getHDist** 

For the definition of the link atoms standard bond lengths between C, N and O and hydrogen are directly set by ORCA but can be modified by the user, see section _Boundary Region_ . If other atom types are on the QM side of the QM-MM boundary, their distance to the link atom has to be defined. In this case a file can be provided to ORCA which defines the standard bond length to hydrogen for all possible atoms. Such a file can be generated via the following command: 

Input options: 

orca_mm -getHDist <optional:-verbose> <XYZ/PDBFILE> Example: orca_mm -getHDist 1C1E.xyz 

This file can then be modified, the required values can be added, and the resulting file can be defined as input for the QMMM calculation. 

### **Create ORCAFF.prms file for IONIC-CRYSTAL-QMMM** 

For IONIC-CRYSTAL-QMMM calculations, section _IONIC-CRYSTAL-QMMM_ , an ORCAFF.prms file with initial charges and connectivities is required. If you are not using the orca_crystalprep tool for setting up such calculations, see section _orca_crystalprep_ , you can directly prepare the ORCAFF.prms file with the command: 

orca_mm -makeff <XYZ/PDBFILE> -CEL <ELEMENT1> <OXIDATION_STATE1> -CEL <ELEMENT2> <OXIDATION_STATE2> Keywords: <ELEMENT1> = element name <OXIDATION_STATE1> = formal oxidation state of element 1 ... = More elements possible Example: orca_mm -makeff na4cl4.xyz -CEL Na 1.0 -CEL Cl -1.0 

Here, na4cl4.xyz is the supercell structure file (it can contain tens of thousands of atoms). 

### ℹ **Note** 

For supercells with more complex oxidation states’, e.g. Co3O4, the ORCAFF.prms file can be generated conveniently via the _orca_crystalprep_ tool. 

## **3.26.3 Nonbonded Interaction Calculation** 

### **Finite Systems** 

For MM calculations of very large systems with hundreds of thousands of atoms, and for QMMM calculations with fast QM methods (e.g. XTB, AM1) and / or very small QM systems, the computation of the nonbonded interactions can become a bottleneck. Different schemes for speeding up the calculation of nonbonded interactions are available within the ORCA MM implementation. Two schemes truncate long-range interaction, another scheme can be used for calculations with active regions, i.e. calculations where only a part of the system is active or optimized. For more information on active regions see section _Active Atoms in Combination with Optimization, Frequency Calculation, MD_ . 

### **Force Switching for LJ Interaction** 

With force switching for the LJ interaction (described in reference [604]) a smooth switching function is used to truncate the LJ potential energy smoothly at the outer cutoff distance LJCutOffOuter. If switching is set to false, the LJ interaction is not truncated at LJCutOffOuter. The parameter LJCutOffInner specifies the distance at which the switching function starts taking an effect to bring the van der Waals potential to 0 smoothly at the LJCutOffOuter distance, ensuring that the force goes down to zero at LJCutOffOuter, without introducing discontinuities. Note that LJCutOffInner must always be smaller than LJCutOffOuter. 

%mm SwitchForceLJ true # Use the switch force scheme for the LJ interaction. # Default: true. LJCutOffInner 10. # Distance (in Ang). Default: 10 Ang. LJCutOffOuter 12. # Distance (in Ang). Default: 12 Ang. end 

### **Force Shifting for Electrostatic Interaction** 

With force shifting for the electrostatic interaction (described in reference [604]) the electrostatic potential is shifted to zero at the cutoff distance CoulombCutOff. If shifting is set to false, the electrostatic interaction is not truncated at CoulombCutOff. 

%mm ShiftForceCoulomb true # Use the shift force scheme for the Coulomb interaction. # Default: true. CoulombCutOff 12. # Distance (in Ang). Default: 12 Ang. end 

### **Neglecting Nonbonded Interactions Within Non-Active Region** 

When using active regions (see section _Active Atoms in Combination with Optimization, Frequency Calculation, MD_ ) for optimizations and MD runs, the nonbonded interactions at the MM level can be neglected for those atom pairs, which are both non-active, without loss of accuracy for the results. Even relative energies between two structures are correct, if the atom positions of the non-active atoms are identical. For all other cases, i.e. if the positions of atoms in the non-active region differ, the full nonbonded interaction should be computed in the final single-point energy calculation. By default this option is switched off. 

%mm Do_NB_For_Fixed_Fixed true # Compute MM-MM nonbonded interaction also for # non-active atom pairs. Default true. end 

### **Periodic Boundary Conditions** 

Starting with version 7.0, ORCA features periodic boundary conditions (PBC) in combination with the minimum image convention, which means that for short-range non-bonded terms, the distance between atoms _i_ and _j_ is evaluated with the image of _j_ closest to _i_ : 

<!-- Start of picture text -->
Cell<br>Periodic cells<br>Cutoff sphere<br>Atom i<br>Minimum image<br>Atoms not considered<br>Rc<br>j j’<br>i<br><!-- End of picture text -->

Fig. 3.58: Minimum image convention in periodic system. 

### **Defining the Box** 

ORCA supports triclinic boxes. The simulation box is defined by the lengths _a_ , _b_ , _c_ of the box vectors and by the angles _α_ (between **b** and **c** ), _β_ (between **a** and **c** ) and _γ_ (between **a** and **b** ). From these values ORCA builds the box placing vector **a** along the _x_ axis and vector **b** in the _xy_ plane: 

<!-- Start of picture text -->
a  = ( a,  0 ,  0) , b  = ( b  cos  γ, b  sin  γ, 0) , c  = ( cx, cy, cz ) , (3.199)<br><!-- End of picture text -->

with 

<!-- Start of picture text -->
cx =  c  cos  β,<br>cy =  c  (cos  α − cos  β  cos  γ )/ sin  γ (3.200)<br>cz = � c 2 − c 2 x − c 2 y.<br><!-- End of picture text -->

In addition, the box must not be excessively skewed: 

<!-- Start of picture text -->
|b  cos  γ| ≤ a |c  cos  β| ≤ a |cy| ≤ b  sin γ . (3.201)<br>2 , 2 , 2<br><!-- End of picture text -->

### **Choosing the Cutoff** 

The minimum image convention implies that the cutoff radius _Rc_ used to truncate non-bonded interactions may not exceed half the shortest box vector, because otherwise more than one image would be seen: 

<!-- Start of picture text -->
Rc < 1 (3.202)<br>2 min( |a|, |b|, |c| )<br><!-- End of picture text -->

An additional restriction ensures that only the 26 boxes surrounding the central one need to be considered: 

<!-- Start of picture text -->
Rc < 1 (3.203)<br>2 min( ax, by, cz )<br><!-- End of picture text -->

and when the grid-based pair search is used, an additional restriction applies: 

<!-- Start of picture text -->
Rc < dα (3.204)<br>2 . 5<br><!-- End of picture text -->

where _dα_ is the distance between opposite faces of the cell. The grid search divides the simulation box into subcells of width at least _Rc_ /2: 

<!-- Start of picture text -->
dα<br>nα =  ⌊ ⌋ (3.205)<br>( Rc /2) ⌋ =  ⌊ 2 R d c α<br><!-- End of picture text -->

and each atom is compared only with atoms in the neighbouring subcells, up to two subcells away. This requires at least five subcells along each direction, which is guaranteed by Eq. (3.204). In this way, atoms that are far beyond the cutoff distance are never considered and the cost of building the pair list scales as _O_ ( _N_ ), rather than _O_ ( _N_<sup>2</sup> ) when a simple pair search is performed. For this reason grid pair search is set by default. 

<!-- Start of picture text -->
Cell<br>Subcell of atomi<br>Searched subcells<br>Cutoff sphere<br>Atom i<br>Atoms examined<br>Atoms not examined<br>Rc<br>Cell<br><!-- End of picture text -->

Fig. 3.59: Grid-based pair search. 

### 💡 **Tip** 

If the same cutoff is used for the Coulomb and the Lennard-Jones interactions (PBCCutoffCoul = PBCCutoffLJ), the pair list is built once and used for both; with different cutoffs, a separate list is built for each interaction, which increases the computational cost. 

### **Long-range Interactions: Smooth Particle Mesh Ewald** 

Smooth Particle Mesh Ewald (SPME) [605] is used to treat long-range interactions, such as electrostatics and dispersion, in the periodic system. The main idea behind the method is to convert a slowly and conditionally convergent sum into two rapidly and absolutely convergent series, a direct sum in real space and a reciprocal sum in Fourier space, plus a correction term. The sum is defined only for a cell with zero total charge, so the system must be neutral. For the electrostatic interactions the total energy is _E_ Coul = _E_ Coul,dir + _E_ Coul,rec + _E_ Coul,corr, with: 

<!-- Start of picture text -->
∗ N<br>qiqj  erfc( β| r j − r i  +  n | )<br>E Coul,dir = 1 2 � n i,j �=1 | r j − r i  +  n | , (3.206)<br><!-- End of picture text -->

<!-- Start of picture text -->
1 exp( −π 2 m 2 / β 2 )<br>E Coul,rec = 2 πV � m 2 Sq ( m ) Sq ( − m ) , (3.207)<br>m =0 ̸<br><!-- End of picture text -->

<!-- Start of picture text -->
N<br>qiqj  erf( β| r i − r j| ) − β<br>E Coul,corr =  − 1 2 ( i,j �) ∈M | r i − r j| √ π � i =1 qi 2 (3.208)<br><!-- End of picture text -->

where _N_ is the number of atoms, _V_ the volume of the box, **n** is the lattice vector, _qi_ the atomic charge, **r** _i_ the position of atom _i_ , **m** the reciprocal lattice vector, _Sq_ ( **m** ) =<sup>�</sup> _j_<sup>_qj e_2</sup><sup>_πi_</sup><sup>**m**</sup><sup>_·_</sup><sup>**r**</sup><sup>_j_the structure factor.The asterisk in Eq.(3.206)</sup> denotes that terms with **n** = 0 and _i_ = _j_ or ( _i, j_ ) _∈ M_ are omitted, where _M_ is the so-called _masked pair list_ , which contains the atom pairs that do not interact through non-bonded terms. Specifically, atoms separated by one or two covalent bonds (1-2 and 1-3 pairs, respectively) belong to _M_ , whereas atoms separated by three covalent bonds (1-4 pairs) interact with scaled or specifically assigned parameters. In cases where two atoms are connected by multiple paths of different lengths, as occurs in small rings, the shortest path determines the pair classification. Since the reciprocal sum includes all pairs, the first term of _E_ Coul,corr removes the reciprocal-space contribution of the masked pairs, while the second term, usually referred to as the _self energy_ , removes the interaction of each charge with itself. The 1-4 pairs are included in the direct sum with their interaction scaled by the factor _s_ 14; since the reciprocal sum contains their full interaction, the excess fraction 1 _− s_ 14 of their reciprocal contribution is also removed in the correction term. The parameter _β_ controls how the computational work is divided between the direct and the reciprocal sum (without changing the total energy). It is determined from the cutoff _Rc_ and the tolerance _ε_ C (PBCEpsilonCoul): 

<!-- Start of picture text -->
erfc( βRc ) =  ε C . (3.209)<br><!-- End of picture text -->

A smaller tolerance (larger _β_ ) gives a more accurate direct sum, but requires a finer grid for the reciprocal sum. 

The reciprocal sum is computed on a grid, where the atomic charges are distributed using B-spline interpolation and the sum is evaluated with a three-dimensional fast Fourier transform (FFT), with a cost of _O_ ( _N_ log _N_ ). The accuracy of the reciprocal sum is controlled by the grid spacing and by the order of the B-splines. The FFT implemented in ORCA requires the number of grid points along each direction to be a power of 2. This means that ORCA uses the smallest power of 2 for which the grid spacing does not exceed the value requested with MaxSpacingFFT. The actual spacing, printed in the output, can therefore be smaller than requested. Because of the interpolation on the grid, the SPME forces in reciprocal-space do not sum exactly to zero over all atoms, which would cause a slow Brownian motion of the center of mass. For this reason, as suggested in [605], the average net force is subtracted from each atom. 

### Analogous equations can be derived for dispersion. 

The Lennard-Jones (LJ) interaction between atoms _i_ and _j_ is _C_ 12 _,ij_ / _r_<sup>12</sup> _− C_ 6 _,ij_ / _r_<sup>6</sup> . Only the dispersion term is treated with SPME, while the repulsion decays fast enough to be computed entirely within the cutoff. 

As for the electrostatics, where the interaction of each pair is the product of two atomic charges, _qiqj_ , the SPME formulation of the dispersion requires the coefficient of each pair to be the product of two atomic quantities: 

<!-- Start of picture text -->
C 6 ,ij =  λiλj, λi =  C 6 1/2 ,ii , (3.210)<br><!-- End of picture text -->

where _λi_ plays the role of the charge of atom _i_ . This condition is exactly satisfied by the geometric combination rule. In this case the dispersion energy is split, as for the electrostatics, into three contributions: 

<!-- Start of picture text -->
∗ N<br>g 6( βr )<br>E LJ,dir = 2 1 � � [ C r 1212 ,ij − C 6 ,ij r 6 ] , r =  | r j − r i  +  n |, (3.211)<br>n i,j =1<br><!-- End of picture text -->

<!-- Start of picture text -->
E LJ,rec =  − π 3 3/2 V � m Sλ ( m ) Sλ ( − m )[( β 2 3 − βπ 2 m 2) exp( −π 2 m 2/ β 2) +  π 7/2 | m | 3 erfc( π| β m | )] , (3.212)<br>N<br>1  − g 6( βrij )<br>E LJ,corr = 2 1 � λiλj r 6 + β 12 6 � λ 2 i , (3.213)<br>( i,j ) ∈M ij i =1<br><!-- End of picture text -->

where 

<!-- Start of picture text -->
g 6( x ) =  e −x 2 � 1 +  x 2 + x 2 4 � , (3.214)<br><!-- End of picture text -->

_Sλ_ ( **m** ) =<sup>�</sup> _j_<sup>_λj e_2</sup><sup>_πi_</sup><sup>**m**</sup><sup>_·_</sup><sup>**r**</sup><sup>_j_, the reciprocal sum includes</sup><sup>**m**=0, and</sup><sup>_M_contains the masked pairs.The asterisk in</sup> Eq. (3.211) denotes that the terms with **n** = 0 and _i_ = _j_ or ( _i, j_ ) _∈ M_ are omitted. As for the Coulomb interaction, the direct sum contains the fraction _g_ 6 of each interaction and the reciprocal sum the remaining fraction 1 _− g_ 6, while the correction term removes the reciprocal contribution of the masked pairs and the self-interaction. The splitting parameter of the dispersion is determined in the same way as for the electrostatics, from the cutoff and the tolerance _ε_ LJ (PBCEpsilonLJ): _g_ 6( _βRc_ ) = _ε_ LJ. 

For other combination rules, such as Lorentz-Berthelot, the coefficients do not factorize and the Lorentz-Berthelot coefficients must be expanded into a sum of seven factorizable terms, each of which requires its own structure factor and its own reciprocal sum, i.e., seven FFT calculations [605]. ORCA instead evaluates a single reciprocal sum (Eq. (3.212)) with the geometric coefficients _λiλj_ and corrects the difference 

<!-- Start of picture text -->
∆ C 6 ,ij =  C 6 ,ij − λiλj (3.215)<br><!-- End of picture text -->

in the direct sum, as described by Wennberg et al. [606][607], which becomes 

<!-- Start of picture text -->
∗ N<br>g 6( βr ) 1  − g 6( βr )<br>E LJ,dir = 1 2 � n i,j �=1 � Cr 12 12 ,ij − C 6 ,ij r 6 − ∆ C 6 ,ij r 6 � . (3.216)<br><!-- End of picture text -->

The last term removes the reciprocal contribution computed with _λiλj_ and replaces it with the one computed with the actual coefficient _C_ 6 _,ij_ , so that direct and reciprocal sum together give exactly _−C_ 6 _,ij_ / _r_<sup>6</sup> for every pair within the cutoff. Beyond the cutoff, the dispersion is described with the geometric coefficients, which is an approximation, but since the interaction is located in the long-range part the error is small compared to the total energy while the performance improves significantly. With the geometric rule, ∆ _C_ 6 _,ij_ = 0 and Eq. (3.216) reduces to Eq. (3.211). 

The 1-4 pairs are treated differently in the Coulomb and Lennard-Jones implementation in terms of where their reciprocal-space contributions are corrected. In both cases, the reciprocal-space sum initially includes their unscaled contributions. However, for the Coulomb interaction, the excess reciprocal-space contribution is removed through the correction term in Eq. (3.208), whereas for the Lennard-Jones interaction, the corresponding correction is applied directly in the direct-space sum through the ∆ _C_ 6 term. Consequently, Eq. (3.213) corrects only the contributions from 1-2 and 1-3 pairs. 

At higher print levels, ORCA also prints the stress tensor _V_ **Π** of the non-bonded interactions for flexible molecules (atomic virial) [605]. It is currently provided for diagnostic purposes only and is not yet used in any calculation. 

### **Basic Usage** 

! MM %mm ORCAFFFilename "system.ORCAFF.prms" DoPBC true CellLengthA 20.0 CellLengthB 20.0 CellLengthC 20.0 CellAngleAlpha 90.0 CellAngleBeta 90.0 CellAngleGamma 90.0 end *xyzfile 0 1 system.xyz 

The PBC module can be used for geometry optimizations and simple molecular dynamics simulations (e.g., NPT ensemble is not yet supported for periodic systems). QM/MM calculations are not yet supported. With the keyword ! ENGRAD, gradients are also computed (use a PrintLevel greater than 2 to have them printed in the output file). 

## **3.26.4 Rigid Waters** 

As TIP3P water might have to be treated as rigid bodies due to its parametrization - please check out the specifics of the applied force field parametrization - we offer a keyword for the automated rigid treatment of all active MM waters. The following keyword applies bond and angle constraints to active MM waters in optimization as well as MD runs: 

%mm Rigid_MM_Water false # Default: false. end 

## **3.26.5 Available Keywords for the MM Module** 

Here we list all keywords that are accessible from within the mm block and that are relevant to MM calculations. 

Table 3.78: %mm block input keywords 

|Keyword|Options|Description|
|---|---|---|
|ShiftForceCoulomb|true/false|Long range electrostatics: Use the Shift Force scheme.<br>Default true. The Shift Force scheme for the Coulomb<br>interaction shifts the Coulomb potential such that it be-<br>comes zero at the cutoff distance.|
|CoulombCutOff|<real>|Distance (in Ang). Default: 12 Ang.|
|SwitchForceLJ|true/false|Use the Switch Force scheme. Default true. With<br>the Switch Force scheme for the LJ interaction<br>is unchanged up to LJCutOffInner.<br>Between<br>LJCutOffInner and LJCutOffOuter a smooth<br>switching function is applied onto the LJ potential so<br>that the force goes down to zero atLJCutOffOuter,<br>without introducing discontinuities.|
|LJCutOffInner|<real>|Distance (in Ang). Default: 10 Ang.|
|LJCutOffOuter|<real>|Distance (in Ang). Default: 12 Ang.|
|DielecConst|<real>|Dielectric constant used in calc. of electrostatic inter-<br>action. Default: 1.|
|Coulomb14Scaling|<real>|Scaling factor for electrostatic interaction between 1,4-<br>bonded atoms. Default: 1.|
|PrintLevel|<int>|Printing options: can be 0 to 4, 0=nothing, 1=normal,<br>…|

Some of the MM keywords can also be accessed via the qmmm block, see section _Additional Keywords_ . 

Table 3.79: %mm block input keywords which can also be accessed from the %qmmm block. 

|Keyword|Options|Description|
|---|---|---|
|ORCAFFFilename|"<filename>"|Filename of the ORCA Force Field prms file.|
|Do_NB_For_Fixed_Fixed|true/false|Compute MM-MM nonbonded interaction also within<br>non-active region, i.e. for non-active atom pairs. De-<br>fault true. For GOAT and Crystal-QMMM default is<br>false.|
|RIGID_MM_WATER|true/false|Optimization and MD of active MM waters. Default<br>false.|

continues on next page 

Table 3.79 – continued from previous page 

|Keyword|Options|Description|
|---|---|---|
|ExtendActiveRegion|distance|Scheme to extend the active region to activeRegionExt.<br>See also _here_.<br>distance: Use a distance criterion<br>(VDW distance plusDist_AtomsAroundOpt).|
||cov_bonds<br>no|Add only atoms bonded covalently to active atoms.<br>Do not add any atoms to activeRegionExt.|
|Dist_AtomsAroundOpt|<real>|Distance to be added to VDW distance for<br>ExtendActiveRegion. In Angstrom. Default<br>0.|
|OptRegion_FixedAtoms|{ints}|List of atoms to define the extended active region. De-<br>fault: empty list.|
|PrintOptRegion|true/false|Additionally print xyz and trj for opt region. Default<br>true.|
|PrintOptRegionExt|true/false|Additionally print xyz and trj for extended opt region.<br>Defaultfalse.|
|PrintPDB|true/false|Additionally print pdb file for entire system, is updated<br>everyiteration for optimization. Defaultfalse.|

Table 3.80: %mm block input keywords relative to periodic boundary conditions. 

|Keyword|Options|Description|
|---|---|---|
|DoPBC|true/false|Treat the system as periodic (default: false).|
|CellLengthA|<real>|Length of cell vector**a**(in angstroem).|
|CellLengthB|<real>|Length of cell vector**b**(in angstroem).|
|CellLengthC|<real>|Length of cell vector**c**(in angtsroem).|
|CellAngleAlpha|<real>|Angle_α_between cell vectors**b**and**c**(in degrees).|
|CellAngleBeta|<real>|Angle_β_ between cell vectors**a**and**c**(in degrees).|
|CellAngleGamma|<real>|Angle_γ_ between cell vectors**a**and**b**(in degrees).<br>f|
|PBCCutoffCoul|<real>|Real-space cutoff for Coulomb (in angstroem; default:<br>9.0).<br>f|
|PBCCutoffLJ|<real>|Real-space cutoff for Lennard-Jones (in angstroem; de-<br>fault: 9.0).|
|PBCEpsilonCoul|<real>|Relative tolerance of the Coulomb direct sum at the cut-<br>off. It determines the Ewald splitting parameter _β_ for<br>Coulomb terms (default: 1e-5).<br>f|
|PBCEpsilonLJ|<real>|Relative tolerance of the LJ direct sum at the cutoff. It<br>determines the Ewald splitting parameter_β_for LJ terms<br>(default: 1e-5).|
|MaxSpacingFFT|<real>|Maximum grid spacing, i.e. the minimum number of<br>grid points (in angstroem; default: 1.2). Same grid is<br>used for LJ and Coulomb.|
|BsOrder|<int>|B-spline order (default: 4).|
|PotShift|true/false|Shift the potential so that the energy is zero at the cutoff<br>(default: false).|
|PBCPairSearch|0/1|Algorithm used to build the pair list; 0=simple search,<br>1=grid search (default: 1).|
|PrintLevel|<int>|Printing options: Can be 0 to 4, 0=nothing, 1=minimal,<br>2=normal, 3=verbose, 4=debug.|

**CHAPTER FOUR** 

# **STRUCTURE AND REACTIVITY** 

