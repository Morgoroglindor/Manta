# **6.5 Fast Multipole Method** 

The Fast Multipole Method (FMM) algorithm was proposed in the 1980s [204] to reduce the computation time for two-centre interactions in large systems by moving from a quadratic relationship, O( _N_<sup>2</sup> ), to a quasi-linear relationship, O( _N_ log( _N_ )), between computation time and the number _N_ of particles (atoms, point charges, etc.). This algorithm is particularly useful for long-range interactions that are difficult to ignore, such as the Coulomb interaction (1/ _r_ ), which is fundamental to any system but otherwise grows quadratically with the number of centers. 

The FMM is used in ORCA to accelerate QMMM calculations in the scope of electrostatic embedding: FMMQMMM (cf. _Embedding Types_ ). 

## **6.5.1 Octree Hierarchy** 

There exists a lot of detailed and pedagogical literature on the subject (we recommend, for instance, [893] and [894]). In the following, we will only describe the main parameters. 

The idea of the algorithm is to divide space to handle short- and long-range interactions differently. The latter will be approximated (cf. _Fast Multipole Method_ ). To do so, the whole system is placed in a cubic box which is iteratively divided into 8 child boxes (forming levels L = 0 _→_ L = Lmax), thereby forming a structure called an Octree (see Fig. Fig. 6.4). 

Fig. 6.4: Division of the system into boxes, schematic representation in 2D. 

At the deepest level, L = Lmax, for every box we can define a layer of nearest-neighbour boxes (NN), which will be responsible for the Near-Field (NF, _i.e._ short-range). The electrostatic potential due to the rest of the boxes is defined as the Far-Field (FF, _i.e._ long-range). 

<!-- Start of picture text -->
∀B , V B =  V NF B +  V B FF (6.1)<br><!-- End of picture text -->

As visible in Fig. Fig. 6.4, one can divide the FF area between a Local Far Field (LFF, green) area and a Remote Far Field area (RFF, grey), so that a recursive scheme between levels appears: 

<!-- Start of picture text -->
∀B V FF B =  V B LFF +  V RFF B<br>(6.2)<br>=  V LFF B +  W T Parent( B ) →B VFF Parent( B )<br><!-- End of picture text -->

The LFF boxes are the boxes in the NF of the parent but not in the NF of the children, which represents a maximum of 189 boxes. The RFF potential is due to boxes which actually represent the FF area of the parent box of _B_ . This means that one needs to calculate only the LFF term at every level; the rest of the potential will be inherited from the parent box. 

The number of levels, Lmax, can be set up directly in the input via FMMQMMM_Levels, or it will be deduced from the provided box dimension via FMMQMMM_BoxDimInp, which is the dimension of the box at Lmax. The second option (default) is recommended, with a box dimension around 9.0 Bohr (FMMQMMM_BoxDimInp 9.0). If FMMQMMM_DoBoxDimOpt is set to true (default), the box dimension will be reduced as much as possible while keeping the same value of Lmax, to ensure the algorithm works optimally with respect to both accuracy and efficiency. 

%method DoFMMQMMM true # turn on the use of the FMM FMMQMMM_BoxDimInp 9.0 # upper boundary to set up the dimension (in Bohr) FMMQMMM_DoBoxDimOpt true # optimize the box dimension end 

The higher Lmax, the larger the number of boxes: at L = 2 one has only 64 boxes, but for L = 6 the code generates more than 200,000 boxes (8<sup>6</sup> ). For Lmax _≥_ 7, more than 2 million boxes are generated. This can start leading to memory issues, so the user should ensure that enough memory is available (cf. _Memory Handling_ ). 

## **6.5.2 Approximation of the Far Field Interactions** 

In a space of origin O(0,0,0), let P ( **r** _P_ ) be the center of a charge distribution (e.g. a Gaussian overlap or a distribution of point charges). Let us consider a point A in the vicinity of P, such that A = (q _A_ ; **r** _A_ ), with q _A_ the charge of a point charge, or q _A_ = _−_ 1 if we consider a Gaussian overlap. In that case, the charge would indeed be that of the electron situated at a position **r** _AP_ = **r** _A −_ **r** _P_ from the center of the Gaussian overlap. Similarly, let Q ( **r** _Q_ ) be the center of a charge distribution and B a point in the vicinity of Q, such that B = (q _B_ ; **r** _B_ ). We note **r** _QP_ = **r** _Q −_ **r** _P_ . 

The Coulomb interaction between A and B can be expressed as: 

<!-- Start of picture text -->
1<br>UAB =  f (6.3)<br>� | r A − r B| �<br><!-- End of picture text -->

The name of the algorithm comes from the way the FF interactions are evaluated. It is done through a multipole expansion of the _|_ **r** _A−_ <u>1</u> **r** _B |_<sup>term, leading to the following expression:</sup> 

<!-- Start of picture text -->
∞ l ∞ j<br>1<br>� � � � ( − 1) j Rl,m ( r AP  ) Il + j,m + k ( r QP  ) Rj,k ( r BQ ) (6.4)<br>| r A − r B| = l =0 m = −l j =0 k = −j<br><!-- End of picture text -->

This series converges only for well-separated centers; that is why an NF layer is required. _Rl,m_ and _Il,m_ are regular and irregular solid scaled harmonics [895]: 

<!-- Start of picture text -->
1 4 π<br>Rl,m ( r ) = � ( l − m )!( l  +  m )! r l � 2 l  + 1 Yl,m ( r )<br>(6.5)<br>Il,m ( r ) = � ( l − m )!( l  +  m )! 1 4 π<br>r l +1 � 2 l  + 1 Yl,m ( r )<br><!-- End of picture text -->

_Yl,m_ are spherical harmonics of degree _l_ and order _m_ . For details on the derivation of this equation, see [893]. 

We can now introduce the multipole expansion, centered in P ( **r** _P_ ), of a charge distribution **Q** ( **r** _, P_ ) as: 

<!-- Start of picture text -->
l<br>Q ( r , P ) =  f � � ∞ � Rl,m ( r  − r P  )� (6.6)<br>l =0 m = −l<br><!-- End of picture text -->

In practice: 

<!-- Start of picture text -->
l<br>Q ( r , P )  ≈ f � MAM � � Rl,m ( r  − r P  )� (6.7)<br>l =0 m = −l<br><!-- End of picture text -->

**Q** is a vector, with elements _Ql,m_ defined by the pair of values ( _l_ , _m_ ). In the case of a point charge A (q _A_ , **r** ) we have: 

<!-- Start of picture text -->
Q A l,m ( r , P ) =  qA × Rl,m ( r  − r P ) (6.8)<br><!-- End of picture text -->

while for a Gaussian overlap distribution _⟨µ|ν⟩_ it becomes: 

<!-- Start of picture text -->
Q µν l,m ( r , P ) =  ⟨µ| Rl,m ( r  − r P  )  |ν⟩<br>(6.9)<br>=<br>µ ( r ′ ) Rl,m ( r  − r P  ) ν ( r ′ )  d r ′<br>�<br><!-- End of picture text -->

We can therefore approximate the electrostatic interaction between a Gaussian overlap _⟨µ|ν⟩_ with center in **r** _B_ and a point charge A (q _A_ , **r** _A_ ) in the FF through the following expansion: 

<!-- Start of picture text -->
� qA µ ( r ) ν ( r )  d r<br>≈ Q µν ( r B, P ′ )  I ( r P P ′ )  Q A ( r A, P ) (6.10)<br>| r A − r B|<br><!-- End of picture text -->

with _P_ and _P_<sup>_′_</sup> the respective centers of the multipole expansions, and **I** the interaction matrix. 

The truncation parameter of the expansion, MAM, is the maximum angular momentum of the underlying solid scaled harmonics. In our setup, it is the same value for the expansion of the point charges in the embedding and for the Gaussian overlaps in the QM part. It can be set through the keyword FMMQMMM_MAM. We recommend FMMQMMM_MAM = 20 to ensure good accuracy, on the order of 0.0001 Ha. With a lower value of MAM = 15, one can usually expect mHa precision (0.63 kcal mol<sup>_−_1</sup> ). However, it is system dependent, so we recommend starting with MAM = 20 and then checking how the results behave if it is decreased to 15. The available values for MAM are in the range 1-25. 

%method DoFMMQMMM true # turn on the use of the FMM FMMQMMM_MAM 20 # default maximum angular momentum end 

## **6.5.3 “Very” Fast Multipole Method (VFMM)** 

Due to the recursive scheme between levels, the FF felt at the center of a box is built by calculating interactions with the LFF boxes only at every level. The evaluation of _V_<sup>LFF</sup> becomes the bottleneck of the algorithm. To accelerate it, an option has been implemented in which different MAM truncation parameters are used for all boxes in the LFF area. This option, FMMQMMM_DoVFMM, is turned on by default, but should be switched off whenever MAM is smaller than 15, because that would impact accuracy too much without improving efficiency by much. 

%method DoFMMQMMM true # turn on the use of the FMM FMMQMMM_DoVFMM true # use the Very Fast Multipole Method end 

## **6.5.4 Recommended Input** 

Whenever there is an electrostatic embedding, for systems containing more than 10,000 point charges (ECM) or MM atoms (QMMM), it is recommended to turn on the FMM in order to accelerate the calculation of the electrostatic potential. However, when using heavy parallelization with more than 24 processors, the impact of enabling the Fast Multipole Method may be negligible for small embedding sizes. 

� **Caution** FMM-QMMM does not replace the QMMM keyword. 

The two main quantities one can adjust are the truncation parameter of the expansion, MAM, and the box dimension at the deepest level (Lmax). Recommended/default parameters can be called directly in the keyword line using FMM-QMMM, or by setting the parameters accordingly in the %method block: 

_# keyword line_ ! FMM-QMMM _# or through the %method block_ %method DoFMMQMMM true # turn on the use of the FMM UseFMMQMMM true # turn on the use of the FMM # parameters: FMMQMMM_DoVFMM true # use the Very Fast Multipole Method FMMQMMM_MAM 20 # maximum angular momentum FMMQMMM_Levels 0 # number of levels set to 0; will be set automatically # by box dimension FMMQMMM_BoxDimInp 9.0 # upper boundary to set up the dimension (in Bohr) FMMQMMM_DoBoxDimOpt true # optimize the box dimension end 

The parameters used by the algorithm are printed in the output by default. We recommend checking them in your first calculations: 

---------------------SHARK INTEGRAL PACKAGE ---------------------[...] 

Use FMM for one center integrals with PCs 

- - - - - - - FMM PARAMETERS- - - - - - - num PCs 75894 VFMM USED MAM 20 Input box dim 9.000 Refined box dim 5.197 Tree depth/levels 6 - - - - - - - - - - - - - - - - - - - - - 

This can be turned off by modifying the corresponding printing option. 

%method FMMQMMM_Printing 1 # remove FMM PARAMETERS printing; default value is 2 end 

## **6.5.5 Examples** 

Call the recommended FMM parameters through the keyword line: 

! QMMM wB97X-D3BJ RIJCOSX FMM-QMMM %qmmm ORCAFFFilename "file.prms" Embedding Electrostatic ChargeAlteration CS QMAtoms {2016:2026} end end 

*pdbfile 0 1 file.pdb 

Change MAM from 20 (the value used by the keyword line) to 15, and use 5 levels: 

! QMMM wB97X-D3BJ RIJCOSX 

%method DoFMMQMMM true # turn on the use of the FMM UseFMMQMMM true # turn on the use of the FMM # parameters: FMMQMMM_DoVFMM true # use the Very Fast Multipole Method FMMQMMM_MAM 15 # maximum angular momentum FMMQMMM_Levels 5 # number of levels end 

%qmmm ORCAFFFilename "file.prms" Embedding Electrostatic ChargeAlteration CS QMAtoms {2016:2026} end end 

*pdbfile 0 1 file.pdb 

Specify the box dimension without optimizing it: 

! QMMM wB97X-D3BJ RIJCOSX %method 

DoFMMQMMM true # turn on the use of the FMM UseFMMQMMM true # turn on the use of the FMM # parameters: FMMQMMM_DoVFMM true # use the Very Fast Multipole Method FMMQMMM_MAM 15 # maximum angular momentum FMMQMMM_Levels 0 # number of levels FMMQMMM_BoxDimInp 9.0 # upper boundary to set up the dimension (in Bohr) FMMQMMM_DoBoxDimOpt false # do not optimize the box dimension end %qmmm ORCAFFFilename "file.prms" Embedding Electrostatic ChargeAlteration CS QMAtoms {2016:2026} end end *pdbfile 0 1 file.pdb 

Specify the box dimension and ask to optimize it: 

! QMMM wB97X-D3BJ RIJCOSX %method DoFMMQMMM true # turn on the use of the FMM UseFMMQMMM true # turn on the use of the FMM # parameters: FMMQMMM_DoVFMM true # use the Very Fast Multipole Method FMMQMMM_MAM 15 # maximum angular momentum FMMQMMM_Levels 0 # number of levels FMMQMMM_BoxDimInp 9.0 # upper boundary to set up the dimension (in Bohr) FMMQMMM_DoBoxDimOpt true # optimize the box dimension end %qmmm ORCAFFFilename "file.prms" Embedding Electrostatic ChargeAlteration CS QMAtoms {2016:2026} end end *pdbfile 0 1 file.pdb 

## **6.5.6 Keywords** 

A collection of FMM-related simple input keywords is given in Table 6.13. The most important %method block options are summarized in Table 6.14. 

Table 6.13: Simple input keywords for the Fast Multipole Method. 

|Keyword|Description|
|---|---|
|FMM-QMMM|Activates the recommended FMM settings for electrostatic embedding calculations. This keyword does|
||not replaceQMMM.|

Table 6.14: %method block input keywords for the Fast Multipole Method. 

|Keyword|Option|Description|
|---|---|---|
|DoFMMQMMM|true/false|Activates or deactivates the use of the FMM for electrostatic embed-<br>ding calculations|
|UseFMMQMMM|true/false|Alternate switch to activate or deactivate the use of the FMM for<br>electrostatic embedding calculations|
|FMMQMMM_DoVFMM|true/false|Activates the Very Fast Multipole Method (VFMM). Default istrue;<br>it should usually be turned off forMAM < 15|
|FMMQMMM_MAM|<int>|Maximum angular momentum used in the multipole expansion.<br>Available values are 1-25; the recommended/default value is20|
|FMMQMMM_Levels|<int>|Number of octree levels. A value of0means that the number of levels<br>will be determined automatically from the box dimension|
|FMMQMMM_BoxDimInp|<real>|Upper boundary used to determine the box dimension at the deepest<br>level, in Bohr. A value around9.0is recommended|
|FMMQMMM_DoBoxDimOpt|true/false|Optimizes the box dimension while keeping the same value of Lmax.<br>Default istrue|
|FMMQMMM_Printing|1|Removes theFMM PARAMETERSprinting from the output|
||2|Default printing level; prints theFMM PARAMETERSblock in the out-<br>put|

**CHAPTER SEVEN** 

# **MOLECULAR DYNAMICS** 

# **7.1** **_Ab initio_ Molecular Dynamics** 

A few years ago, we included an _ab initio_ molecular dynamics (AIMD) module into ORCA.<sup>1</sup> As a plethora of different electron structure methods with analytical gradients is already implemented, all these methods are now available also for MD simulations, offering a wide range of accuracy/performance trade-offs. 

Despite the relatively short history inside of the ORCA package, the MD module has grown considerably over the last years. A few features found in other MD codes are still missing. In future releases, many more new features and methods will (hopefully) be added to this part of the program. We will always do our best to keep a strict backward compatibility, such that the sample inputs from this section will remain valid in all future releases. 

For some more information as well as input examples for the ORCA MD module, please visit 

https://brehm-research.de/orcamd 

## **7.1.1 Changes in ORCA 5.0** 

- Added a _Metadynamics_ module with many features and options: 

   - Can perform one-dimensional and two-dimensional Metadynamics simulations [896] to explore free energy profiles along reaction coordinates, called collective variables (“Colvars”). 

   - _Colvars_ can be distances _(including projections onto vectors and into planes)_ , angles, dihedrals, and coordination numbers [897]. The latter allows, _e. g._ , to accurately compute p _K_ A values of weak acids [898, 899]. 

   - For all Colvars, groups of atoms _(e. g., centers of mass)_ can be used instead of single atoms. 

   - Metadynamics simulations can be easily restarted and split over multiple runs. 

   - Ability to run well-tempered Metadynamics [900] for a smoothly converging free energy profile. 

   - Ability to run extended Langrangian Metadynamics [897], where a virtual particle on the bias profile is coupled to the real system via a spring. The virtual particle can be thermostated. 

- Added two modern and powerful _thermostats (both available as global and massive)_ : 

   - The widely used Nosé–Hoover chain thermostat (NHC) with high-order Yoshida integrator [901, 902]; allows for a very accurate sampling of the canonical ensemble. 

   - The stochastical “Canonical Sampling through Velocity Rescaling” (CSVR) thermostat [903] which has become quite popular recently. 

- Can define harmonic and Gaussian _restraints_ for all Colvars _(distance, angle, dihedral, coordination number)_ . This allows for umbrella sampling [904, 905], among other methods. Can also define one-sided restraints which act as lower or upper wall. 

- Can now print the instantaneous and average force on _constraints_ and _restraints_ ; this allows for thermodynamic integration [905]. 

> 1 Strictly speaking, these simulations are Born–Oppenheimer molecular dynamics simulations (BOMD), because they approximately solve the time-independent Schrödinger equation to compute gradients and then move the atoms according to these gradients. 

- The target value for _constraints_ and _restraints_ can now be a ramp, so that it can linearly change during the simulation. 

- Can now keep the system’s center of mass fixed during MD runs. 

- Can now print population analyses, orbital energies, and .engrad files in every MD step if requested. 

## **7.1.2 Changes in ORCA 4.2 (Aug 2019)** 

- Added a Cartesian minimization command to the MD module, based on L-BFGS and simulated annealing. Works for large systems ( _>_ 10 000) atoms and also with constraints. Offers a flag to only optimize hydrogen atom positions _(for crystal structure refinement)_ . See _Minimize_ command. 

- The MD module can now write trajectories in DCD file format _(in addition to the already implemented XYZ and PDB formats)_ , see _Dump_ command. 

- The _thermostat_ is now able to apply temperature ramps during simulation runs. 

- Added more flexibility to region definition _(can now add/remove atoms to/from existing regions)_ . Renamed the Define_Region command to _Manage_Region_ . 

- Added two new constraint types which keeps centers of mass fixed or keep complete groups of atoms rigid, see _Constraint_ command. 

- Ability to store the GBW file every _n_ -th step during MD runs _(e.g. for plotting orbitals along the trajectory)_ , see _Dump_ command. 

- Can now set limit for maximum displacement of any atom in a MD step, which can stabilize dynamics with poor initial structures. Runs can be cleanly aborted by “touch EXIT”. See _Run_ command. 

- Better handling/reporting of non-converged SCF during MD runs. 

- Fixed an issue which slowed down molecular dynamics after many steps. 

- Stefan Grimme’s xTB method can now be used in the MD module, allowing fast simulations of large systems. 

## **7.1.3 Changes in ORCA 4.1 (Dec 2018)** 

- Molecular dynamics simulation can now use Cartesian, distance, angle, and dihedral angle constraints. These are managed with the _Constraint_ command. 

- The MD module now features cells of several geometries (cube, orthorhombic, parallelepiped, sphere, ellipsoid), which can help to keep the system inside of a well-defined volume. The cells have repulsive harmonic walls. 

- The cells can be defined as elastic, such that their size adapts to the system. This enables to run simulations under constant pressure. 

- Trajectories can now be written in XYZ and PDB file format. 

- A restart file is written in each simulation step. With this file, simulations can be restarted to seamlessly continue (useful for batch runs or if the job crashed). Restart is handled via the _Restart_ command; see below. 

- Introduced regions ( _i. e._ , subsets of atoms), which can be individually defined. Regions can be used to thermostat different parts of the system to different temperatures ( _e. g._ , cold solute in hot solvent), or to write subset trajectories of selected atoms. 

- The energy drift of the simulation is now displayed in every step (in units of Kelvin per atom). Large energy drift can be caused by poor SCF convergence, or by a time step length chosen too large. 

- Physical units in the MD input are now connected to their numeric values via underscore, such as 350_pm. A whitespace between value and unit is no longer acceptable. This slightly breaks backward compatibility – sorry. 

- Fixed a bug in the time integration of the equations of motion, which compromised energy conservation. 

- Fixed crashes for semiempirics and if ECPs were employed. You can now run MD simulations with methods such as PM3 and with ECPs. 

## **7.1.4 Input Format** 

The molecular dynamics module is activated by specifying “MD” in the simple input line. The actual MD input which describes the simulation follows in the “%md” section at some later position in the input file. The contents of this section will subsequently be referred to as “MD input”. 

! MD BLYP D3 def2-SVP %md Timestep 0.5_fs # This is a comment Initvel 350_K Thermostat NHC 350_K Timecon 10.0_fs Dump Position Stride 1 Filename "trajectory.xyz" Run 200 end * xyz 0 1 O -4.54021 0.78439 0.09307 H -3.64059 0.38224 -0.01432 H -4.63463 1.39665 -0.67880 * 

Please note that the MD input is not processed by ORCA’s main parser, but by a dedicated parser in the MD module. Therefore, the MD input is not required to obey the general ORCA syntax rules. The syntax will be described in the following. 

In contrast to general ORCA input, the MD input is not based on keywords, but on _commands_ , which are executed consecutively on a line-by-line basis starting at the top (like, _e. g._ , in a shell script). This means that identical commands with different arguments may be given, coming into effect when the interpreter reaches the corresponding line. This enables to perform multiple simulations ( _e. g._ , pre-equilibration and production run) within a single input file: 

%md Timestep 1.0_fs Run 200 Timestep 2.0_fs Run 500 end 

Work is already under way to add variable definitions, loops, and conditional branching to the MD input.<sup>2</sup> This will enable even larger flexibility ( _e. g._ , to run a simulation until a certain quantity has converged). The MD input is written in the SANscript language (“Scientific Algorithm Notation Script”), which is under development. A first glimpse can be found at 

https://brehm-research.de/sanscript 

As in standard ORCA input, **comments** in the MD input are initiated by a “#” sign and span to the end of the current line. Commands can be started both at the beginning of a line and after a command. The only place where a “#” is **not** treated as start of a comment is inside of a string literal ( _e. g._ , in file names). 

%md # Comment Timestep 0.5_fs # Comment Dump Position Filename "trajectory#1.xyz" end 

Some more MD input syntax rules: 

- The MD input is generally **not** case-sensitive. The only exception are file names on platforms with casesensitive file systems (such as GNU Linux). 

- Empty lines are allowed. 

> 2 Technically speaking, ORCA will then be a Turing-complete script interpreter, such that _any_ computational problem can be solved with ORCA :-) 

**7.1.** **_Ab initio_ Molecular Dynamics** 

- Commands and options are separated by space or tabulator characters. Any combination of these characters may be used as separator. 

- Both DOS and UNIX line break style is acceptable. 

### **Commands** 

As already noted above, the central item of the MD input is a command. Each input line contains (at most) one command, and these commands are executed in the given order. A command typically takes one or more arguments, which are given behind the command name, separated by whitespaces, tabulator characters, or commas (optional). The order of the arguments for a command is fixed (see command list in section _Command List_ . Commands may have optional arguments, which are always specified at the end of the argument list, after the last non-optional argument. If there exist multiple optional arguments for a command, not all of them need to be specified; however, they need to be specified in the correct order and without gaps: 

%md Command Arg1 Arg2 Arg3 # fine Command Arg1, Arg2, Arg3 # fine Command Arg1 Arg2 Arg3 Optarg1 # fine Command Arg1 Arg2 Arg3 Optarg1 Optarg2 # fine Command Arg1 Arg2 Arg3 Optarg2 # will not work end 

Apart from arguments and optional arguments, commands can also have _modifiers_ . These can be considered as “sub-commands”, which modify a given command, and may possess their own argument lists. Modifiers generally follow after all non-optional and optional arguments, and they may **not** possess optional arguments on their own. If a command has multiple modifiers, the order in which they are given is not important. 

In the following input example, “Mod1” and “Mod2” are modifiers of “Command”. “Mod1” takes one argument, “Mod2” does not take arguments: 

%md Command Arg1 # fine Command Arg1 Optarg1 # fine Command Arg1 Mod1 Modarg1 Mod2 # fine Command Arg1 Mod2 # fine Command Arg1 Mod2 Mod1 Modarg1 # fine Command Arg1 Optarg1 Mod1 Modarg1 Mod2 # fine end 

To make this abstract definition a little more illustrative, please consider again one line from the input sample at the beginning of this section: 

%md Dump Position Stride 1 Filename "trajectory.xyz" end 

Here, “Dump” is the command, which takes one non-optional argument to specify which quantity shall be dumped – in this case, “Position”. The “Dump” command has two modifiers, namely “Stride” and “Filename”. The former takes one integer argument, the latter a string argument. Swapping the two modifiers (together with their respective arguments, of course) would not change the behavior. 

### **Separating Arguments** 

As shown above, the arguments which are passed to a command do not need to be separated by commas. However, it is allowed (and recommended) to still use commas. First, it can increase the readability of the input file. Secondly, there exist a few ambiguous cases in which commas (or parentheses) should be used to clarify the intended meaning. One of these cases is the arithmetic minus operator. It can either be used as binary operator (subtracting one number from another), or as unary operator (returning the negative of a number). By default, the minus operator will be considered as binary operator (if possible). 

Consider the case in which you want to pass two integer arguments “10” and “-10” to a command. Without commas (or parentheses), the minus is mistreated as binary operator, and only one argument will be passed to the command: 

Command 10 -10 # Pitfall: treated as "Command (10 - 10)", i.e., "Command 0" Command 10, -10 # Two arguments, as intended Command 10 (-10) # Also works 

### **Physical Units** 

In many cases, it is required to specify quantities which bear a physical unit in an input file ( _e. g._ , temperature, time step lengths, …). For many quantities, there are different units in widespread use, which always leads to some confusion (just consider the “kcal vs kJ” case). ORCA handles this problem by defining default units for each quantity and requiring that all quantities are given in their default unit. ORCA’s default units are the atomic units, which are heavily used in the quantum chemistry community, but not so much in the molecular dynamics community. As an _ab initio_ molecular dynamics module exists in the small overlap region of both communities, some “unit conflicts” might arise. To prevent those from the beginning, it is allowed to specify units of personal choice within ORCA’s MD input. 

Luckily, this is as simple and convenient as it sounds. The parser of the MD module checks if a unit is given after a numeric constant, and automatically converts the constant to the internal default unit. If no explicit unit is given, the default unit is assumed. Please note that the default units within the MD module are not necessarily atomic units (see table below). Units are connected to the preceding numerical value by an underscore: 

%md Timestep 1.0_fs Timestep 41.3_au # identical Timestep 1.0 # identical, as default time unit in MD module is fs end 

In the following, all units which are currently known to the MD module’s parser are listed, sorted by physical quantities. The default unit for each quantity is printed in **bold letters** . Additive constant and factor are applied to convert a unit into the default unit. The additive constant is applied before the factor. A “ _−_ ” means that the constant/factor is not applied. More units will be probably added in the future. 

|**Unit Symbol**|**Additive Constant**|**Factor**|
|---|---|---|
|— Length Units —|||
|**Angstrom**|_−_|_−_|
|A|_−_|_−_|
|Bohr|_−_|0.5291|
|pm|_−_|0.01|
|nm|_−_|10.0|
|— Time Units —|||
|**fs**|_−_|_−_|
|ps|_−_|1000|
|au|_−_|0.02419|
|— Temperature Units —|||
|**Kelvin**|_−_|_−_|
|K|_−_|_−_|
|Celsius|273.15|_−_|
|C|273.15|_−_|
|— Angle Units —|||
|**Deg**|_−_|_−_|
|Rad|_−_|180/_π_|

**7.1.** **_Ab initio_ Molecular Dynamics** 

## **7.1.5 Discussion of Features** 

### **Restarting Simulations** 

_Ab initio_ molecular dynamics simulation are computationally expensive, and will typically run for a long time even in the case of medium-sized systems. Often, it is desirable to perform such a simulation as a combination of multiple short runs ( _e. g._ , if the queuing system of the cluster imposes a maximum job time). The ORCA MD module writes a restart file in each simulation step, which allows for the seamless continuation of simulations. This restart file has the name “basename.mdrestart”, where basename is the project’s base name. To load an existing restart file, use the _Restart_ command _(see command list below)_ . 

In the first run of a planned sequence of runs, no restart file exists yet. for this case, the _Restart_ command offers the IfExists modifier. The restart file is only loaded if it exists. If not, the restart is simply skipped, and no error is thrown. By using this modifier, you can have the _Restart_ command already in place in the first run of a sequence (where no restart file exists in the beginning), and do not need to modify the input after the first run has finished. 

Concerning the _Dump_ command, it is good to know that trajectory files are appended ( _not_ overwritten) by default. If you ever want to overwrite an existing trajectory file by a _Dump_ command, use the Replace modifier. 

Please note that **only** the positions, velocities, thermostat internal state _(only for NHC)_ , Metadynamics hills, and time step counters are restarted when executing a _Restart_ command. All other properties (thermostats, regions, trajectory dumps, constraints, cells, etc.) are **not** restarted. They should all remain in the input file, as executed in the first run of a sequence. Just add the _Restart_ command after all other relevant commands have been executed, directly before the _Run_ command. 

To conclude this discussion, a short example is given. If the MD input file 

%md Timestep 0.5_fs Initvel 300_K Thermostat NHC 300_K Timecon 10.0_fs Dump Position Stride 1 Filename "trajectory.xyz" Restart IfExists Run 100 end 

is subsequently executed ten times (without any modification), the resulting trajectory file will be identical _(apart from numerical noise)_ to that obtained if the following input is executed once: 

%md Timestep 0.5_fs Initvel 300_K Thermostat NHC 300_K Timecon 10.0_fs Dump Position Stride 1 Filename "trajectory.xyz" Run 1000 end 

### **Regions** 

In the ORCA MD module, **regions** can be defined. This concept does _not_ refer to regions in space, but rather to subsets of atoms in the system. A region is nothing more than a list of atoms. Regions may overlap, _i. e._ , atoms can be part of more than one region at a time. The atoms which are part of a certain region remain the same until the region is manually re-defined, _i. e._ , regions are fixed and do not adapt to any changes in the system. There exist a few pre-defined regions which have a name. User-defined regions, in contrast, only carry an integer identifier. The following regions are pre-defined in any case: 

- all: Contains all atoms of the system. This is the default if no region is specified in some commands, so by default, these commands will always act on the whole system. 

- active: This region contains all movable (“non-frozen”) atoms. By default, it is identical to the all region. Atoms inside of this region are updated by the time integration in a molecular dynamics run, displaced in a minimization, and are considered for computing the kinetic energy. 

- inactive: This region contains all atoms which are _not_ part of the active region. These atoms are “frozen”; they are ignored by the time integration / minimization, and also not considered for the computation of the kinetic energy. They simply remain on their initial positions. This is in principle identical to applying Cartesian constraints to the atoms; however, it is much faster. As constraints have to be solved iteratively _(see below)_ , Cartesian constraints become quite computationally demanding if applied to thousands of atoms. 

From these three pre-defined regions, only the active region can be manually modified. Changes in the composition of the active region automatically modify the inactive region. The all region obviously cannot be changed. 

In case of a QM/MM simulation, the following four additional regions can be used: 

- qm: This is the “quantum mechanics” region – it contains all atoms which are treated by the electron structure method. 

- mm: This is the “molecular mechanics” region – it contains all atoms which are treated by a force-field approach. It exactly contains those atoms which are not part of the qm region. 

- active_qm: Contains exactly those atoms which are part of both the qm and the active regions. 

- active_mm: Contains exactly those atoms which are part of both the mm and the active regions. 

These regions can **not** be modified in the MD input. The MD module just reads the region definitions from the QM/MM module, but is not able to make any changes here. 

Regions can be useful for many purposes. For example, a “realistic” wall of atoms can be built around the system by defining the active region such that it only contains the non-wall atoms. The wall atoms will then be frozen. Apart from that, trajectories of regions can be written to disk, only containing the “interesting” part of a simulation. Furthermore, velocity initialization can be applied to regions, enabling to start a simulation in which different sets of atoms possess different initial temperatures. Thermostats can be attached to regions to keep different sets of atoms at different temperatures during the whole simulation. This allows for sophisticated simulation setups (cold solute in hot solvent, temperature gradient through the system, etc). 

Regions are defined or modified by the _Manage_Region_ command. Many other commands take regions as optional arguments. Please see the command list below. 

### **Metadynamics** 

Metadynamics is a powerful tool to analyze free energy profiles of reactions and other processes _(solvation, aggregation, conformer change, dissociation)_ based on molecular dynamics simulations. It has been developed by Laio and Parrinello in 2002 [896]. In principle, the frequency of observing a certain process in MD simulations is directly related to the free energy barrier of the process. However, many interesting processes _(such as chemical reactions)_ possess such a high free energy barrier that they will never occur on the time scales typical for AIMD simulations (100 ps). To increase the frequency at which such processes happen, so-called rare event sampling methods can be employed. Metadynamics is one among those. It works by building up a bias potential as a sum of Gaussian hills, so that free energy minima are slowly filled up and the system is gradually pushed away from its resting points. 

Please note that there is also a method with the same name for exploring conformation space that has been published by Grimme in 2019 [906]. It is in principle based on the original “Parrinello” Metadynamics, but with several modifications and extensions. The ORCA MD module contains the original Parrinello variant of Metadynamics [896], together with several extensions such as well-tempered Metadynamics [900] and extended Lagrangian Metadynamics [897]. The Grimme method for conformer search will probably be implemented in the future. 

In Metadynamics, one has to define one or more “collective variables” (Colvars) along which the free energy profile of the system will be sampled. A Colvar is in principle nothing more than a continuous function of all atom positions which returns a real number. A simple example of a Colvar is the distance between two atoms, which could be used to explore the free energy profile of a bond formation or cleavage. In the ORCA MD module, Colvars can be defined via the _Manage_Colvar_ command. Available Colvar types are distances _(including projections onto lines or into planes)_ , angles, dihedral angles, and coordination numbers [897]. The latter allows, _e. g._ , to accurately compute p _K_ A values of weak acids in solvent [898, 899]. For the distances, angles, and dihedral angles, atom groups instead of single atoms can be specified, so that, _e. g._ , the distance between the centers of mass of two molecules can be defined as a Colvar. 

Based on one or two Colvars (ORCA supports one-dimensional and two-dimensional Metadynamics), a Metadynamics simulation can be set up. There are many parameters to choose, which are described in the section of the 

**7.1.** **_Ab initio_ Molecular Dynamics** 

_Metadynamics_ command. After all parameters have been set, the actual simulation is simply started via the _Run_ command. It is also possible to restart Metadynamics simulations so that they can be split into multiple successive runs; see the _Restart_ command. A full example for a two-dimensional well-tempered extended Lagrangian Metadynamics simulation can be found on _below_ . 

Note that Metadynamics simulations typically require very much computational time _(at least several 10 000 MD steps for a roughly converged result, depending on the Colvar choice)_ . So this is by no means a method to “shortly try out”. However, there are no cheaper methods for predicting free energy profiles _(apart from very simple approximations such as the harmonic oscillator)_ , and the predictive power of computing free energy profiles comes at a price. 

## **7.1.6 Command List** 

In Table 7.1, an alphabetical list of all commands currently known to the MD module is given. The description of each command starts with a small box which contains the command’s name and a table of arguments and modifiers. The last-but-one column in the table specifies the type of each argument. Possible types are “Integer”, “Real”, “String”, and “Keyword”. In the latter case, the last column contains a list of allowed keyword values in { braces }. If the type is “Real” and is a physical quantity with unit, the quantity is given in the last column in [square brackets]. Each such box is followed by a textual description of the corresponding command. 

Table 7.1: Overview of commands in the %md block 

|Command|Description|
|---|---|
|_Walls_|Defines and modifies repulsive walls|
|_Constraint_|Manages constraints|
|_Dump_|Controls trajectory output|
|_Initvel_|Randomly initializes atom velocities|
|_Manage_Colvar_|Manages collective variables (“Colvars”)|
|_Manage_Region_|Manages regions|
|_Metadynamics_|Sets parameters for Metadynamics runs|
|_Minimize_|Performs a Cartesian energy minimization|
|_PrintLevel_|Controls the output verbosity|
|_Randomize_|Sets the random seed|
|_Restart_|Restarts a simulation to seamlessly continue|
|_Restraint_|Manages restraints on Colvars|
|_Run_|Performs a molecular dynamics run<br>i|
|_SCFLog_|Controls the ORCA log file output|
|_Screendump_|Prints current MD state to screen|
|_Thermostat_|Manages thermostats|
|_Timestep_|Sets the integrator time step∆_t_|

#### **Walls** 

|Manadory A|rguments:|-|||
|---|---|---|---|---|
|Optional Ar<br>i|guments:|-|||
|Modifiers:|Cube|…|…|_see text_|
||Rect|…|…|_see text_|
||Rhomb|…|…|_see text_|
||Sphere|…|…|_see text_|
||Ellipsoid|…|…|_see text_|
||None|—|—|—|
||Spring|_k_|Real|_see text_|
||Elastic|_t_avg|Real|[time]|
|||_c_response|Real|_see text_|
||Anisotropic|—|—|—|
||Pressure|…|…|_see text_|
||Fixed|—|—|—|

Defines a harmonic repulsive wall around the system _(the wall is “soft” with a spring constant and atoms can slightly penetrate; “hard” repulsive walls are not supported)_ . This helps to keep the molecules inside of a well-defined volume, or to keep a constant pressure in the system. In the latter case, the cell can be defined as elastic, such that it exerts a well-defined pressure _(see below)_ . Please note that most parts of ORCA do not feature periodic boundary conditions, and therefore, these cells are non-periodic (just repulsive walls). There are several cell geometries available _(only one type of cell can be active at a time)_ : 

- **Cube** : Defines a cubic cell. If two real values _p_ 1 and _p_ 2 are specified as coordinates, the cell ranges from � _p_ 1 _, p_ 1 _, p_ 1� to � _p_ 2 _, p_ 2 _, p_ 2�. If only one real value _p_ is supplied, the cell ranges from � _−_<sup>_<u>p</u>_</sup> 2<sup>_, −_</sup><sup>_<u>p</u>_</sup> 2<sup>_, −_</sup><sup>_<u>p</u>_</sup> 2 � to � _<u>p</u>_ 2<sup>_,_</sup><sup>_<u>p</u>_</sup> 2<sup>_,_</sup><sup>_<u>p</u>_</sup> 2 �, _i. e._ it is centered at the origin with edge length _p_ . 

- **Rect** : Defines an orthorhombic cell. Six real values _x_ 1, _y_ 1, _z_ 1, _x_ 2, _y_ 2, and _z_ 2 have to be specified as coordinates _(in this order)_ . The cell will range from � _x_ 1 _, y_ 1 _, z_ 1� to � _x_ 2 _, y_ 2 _, z_ 2�. 

- **Rhomb** : Defines a parallelepiped-shaped cell (also termed as rhomboid sometimes). You have to specify twelve real values in total. The first three define one corner point _p_ of the cell, and the remaining nine define three cell vectors _v_ 1, _v_ 2, and _v_ 3, each given as Cartesian vector components. The cell is then defined as the set of points � _p_ + _c_ 1 _v_ 1 + _c_ 2 _v_ 2 + _c_ 3 _v_ 3 _|_ 0 _≤ c_ 1 _, c_ 2 _, c_ 3 _≤_ 1� The vectors _v_ 1, _v_ 2, and _v_ 3 do not need to be orthogonal to each other, but they may not all lie within one plane (cell volume would be zero). 

- **Sphere** : Defines a spherical cell. You need to specify four real values _cx_ , _cy_ , _cz_ , and _r_ . The cell will then be defined as a sphere around the central point � _cx, cy, cz_ � with radius _r_ . 

- **Ellipsoid** : Defines an ellipsoid-shaped cell. As first three arguments, you have to specify three real values _cx_ , _cy_ , _cz_ , which define the center of the ellipsoid to be � _cx, cy, cz_ �. As fourth argument, a keyword has to follow, which may either be “XYZ” or “Vectors”. In the “XYZ” case, three more real values _rx_ , _ry_ , and _rz_ have to be specified, which define the partial radii of the ellipsoid along the X, Y, and Z coordinate axes. If instead “Vectors” was given, nine more real values _vx_<sup>1,</sup><sup>_v_</sup> _y_<sup>1,</sup><sup>_v_</sup> _z_<sup>1,</sup><sup>_v_</sup> _x_<sup>2,</sup><sup>_v_</sup> _y_<sup>2,</sup><sup>_v_</sup> _z_<sup>2,</sup><sup>_v_</sup> _x_<sup>3,</sup><sup>_v_</sup> _y_<sup>3,</sup><sup>_v_</sup> _z_<sup>3have to follow after the</sup> keyword. These values define three vectors _v_<sup>1</sup> := � _vx_<sup>1</sup><sup>_, v_</sup> _y_<sup>1</sup><sup>_, v_</sup> _z_<sup>1</sup> �, _v_<sup>2</sup> := � _vx_<sup>2</sup><sup>_, v_</sup> _y_<sup>2</sup><sup>_, v_</sup> _z_<sup>2</sup> �, and _v_<sup>3</sup> := � _vx_<sup>3</sup><sup>_, v_</sup> _y_<sup>3</sup><sup>_, v_</sup> _z_<sup>3</sup> �, which are the principal axes of the ellipsoid. These vectors have to be strictly orthogonal to each other. The length of each vector defines the partial radius of the ellipsoid along the corresponding principal axis. 

All cell types define a harmonic potential _E_ cell ( _r_ ) := _k · r_<sup>2</sup> which acts on all atoms in the system **outside of the cell** , where _r_ is the closest distance from the atom’s center to the defined cell surface. Atoms whose center is inside of the cell or directly on the cell surface do not experience any repulsive force. Following from the definition, the force which acts on an atom outside of the cell is always parallel to the normal vector of the cell surface at the point which is closest to the atom center. This is trivial in case of cubic, rectangular, rhombic, and spherical cells, but not so trivial for ellipsoid-shaped cells. 

The spring constant _k_ in the above equation ( _i. e._ , the “steepness” of the wall) can be specified by the “Spring” modifier, which expects one real value as argument. The spring constant has to be specified in the unit kJ mol<sup>_−_1</sup> Å<sup>_−_2</sup> , other units cannot be specified here. The default value is 10 kJ mol<sup>_−_1</sup> Å<sup>_−_2</sup> . Larger spring constants reduce the penetration depth of atoms into the wall, but may require shorter integration time steps to ensure energy conservation. If jumps in the total energy occur, try to use a smaller spring constant ( _e. g._ , the default value). 

The command “Walls None” disables any previously defined walls. 

If you want to perform simulations under constant pressure, you can define an elastic cell. Then, ORCA accumulates the force which the walls exert on the atoms in each time step, and divides this total force by the wall surface area to obtain a pressure. As this momentarily pressure heavily fluctuated, a running average is used to smooth this quantity. If the averaged pressure is larger than the external pressure which was specified, the cell will slightly grow; if it was smaller, the cell will slightly shrink. In the beginning of a simulation, the cell size will not vary until at least the running average history depth of steps have been performed. 

An elastic cell is enabled by using the “Elastic” modifier after the cell geometry definition. Subsequently, two real values _t_ avg and _c_ response are required. While _t_ avg defines the length of the running average to smooth the pressure _(in units of physical time,_ **_not_** _time steps)_ , the _c_ response constant controls how fast the cell size will change at most. More specific, _c_ response is the fraction of the cell volume growth per time step if the ratio of averaged and external pressure would be infinite, and at the same time the fraction of the cell volume reduction per step if the aforementioned ratio 

**7.1.** **_Ab initio_ Molecular Dynamics** 

is zero. Put into mathematical form, the cell volume change per time step is 

<!-- Start of picture text -->
 V old  · c response c response · p ⟨p ext+1 ⟩ +1 if ⟨ p p ext ⟩ ≤ 1 ,<br>V new :=  V old  · ( c response ⟨p⟩ +1) · p ⟨p ext ⟩ if ⟨ p p ext ⟩ >  1 , (7.1)<br> p ext + c response<br><!-- End of picture text -->

where _⟨p⟩_ represents the averaged pressure the system exerts on the walls, and _p_ ext is the specified external pressure. Good starting points are _t_ avg = 100 fs and _c_ response = 0 _._ 001. Please note that larger values of _c_ response or smaller values of _t_ avg may lead to uncontrolled fluctuations of the cell size. An already defined fixed cell can be switched to elastic by the command “Walls Elastic ...” (the dots represent the two real arguments). 

By default, the size change of an elastic cell due to pressure is performed _isotropically_ , _i. e._ , the cell is scaled as a whole, and exactly retains its aspect ratio. By specifying the “Anisotropic” modifier after switching on an elastic cell, the cell pressure is broken down into individual components, and the size of the cell is allowed to change independently in the individual directions. This, of course, only makes sense for the cell geometries Rect, Rhomb, and Ellipsoid. An already defined isotropic cell can be switched to anisotropic by simply executing “Walls Anisotropic”. 

In case of an elastic cell, the external pressure is defined by the modifier “Pressure”, which expects either one or three real values as arguments. If one argument is given, this is the isotropic external pressure. If three arguments are supplied, these are the components of the pressure in X, Y, and Z direction _(in case of orthorhombic cells)_ or along the direction of the three specified vectors _(in case of parallelepiped-shaped and ellipsoid-shaped cells)_ . This allows for anisotropic external pressure (probably only useful for solid state computations). Both the pressure and the pressure components have to specified in units of bar (= 10<sup>5</sup> N m<sup>_−_2</sup> ), other units cannot be used. If this modifier is not used, the default pressure will be set to 1.0 bar (isotropic) if an elastic cell is used. The external pressure of an already defined cell can be changed by the command “Walls Pressure ...” (the dots represent the real argument(s)). 

As all cells are non-elastic by default, there is no keyword to explicitly request this at the time of cell definition. However, possible applications might require to use an elastic cell during equilibration period, and then “freeze” this cell at the final geometry for the production run. This can be achieved by using the “Cell Fixed” command (without any additional arguments). 

If the cell is elastic, there is a volume work term which contributes to the total energy of the system. ORCA computes this term in every step and adds it to the potential energy. Without this contribution, the conserved quantity would drift excessively in elastic cell runs. 

To completely switch off a previously defined cell, simply use “Walls None”. 

Please note that cells are **not** automatically restarted by using the _Restart_ command. 

### **Examples:** 

Cubic cell with edge length 10 Å centered around origin: 

Walls Cube 10 

Spherical cell with radius 5 Å centered around origin and 20 kJ mol<sup>_−_1</sup> Å<sup>_−_2</sup> wall steepness: 

Walls Sphere 0, 0, 0, 5 Spring 20 

<!-- Start of picture text -->
Elastic orthorhombic cell from � − 2 , − 2 ,  0� to �12 ,  12 ,  10�,  t avg = 100 fs,  c response = 0 . 001:<br><!-- End of picture text -->

Walls Rect -2, -2, 0, 12, 12, 10 Elastic 100, 0.001 

Ellipsoid-shaped cell centered on origin with partial radii 5, 10, 15 Å along the X, Y, Z axes: 

Walls Ellipsoid 0, 0, 0 XYZ 5, 10, 15 

The commas are optional, but make sure to use them with negative numbers. By default, the minus operator will act as binary operator if possible _(see_ **discussion above** _)_ . 

#### **Constraint** 

|Mandatory|Arguments:|_opera-_<br>_tion_|Key-<br>word|{Add,Remove,List}|
|---|---|---|---|---|
|||_type_|Key-<br>word|{Cartesian,Distance,Angle,Dihedral,Center,<br>Rigid}|
|||_atom(s)_|Integer|—|
|Optional Ar<br>i|guments:|—|||
|Modifiers:|Target|_value(s)_|Real|—|
||Ramp|_value(s)_|Real|—|
||Weights|…|…|_see text_|
||All|—|||
||Noprint|—|||

Manages constraints in the molecular dynamics simulation. Unlike _Restraints_ , constraints are geometric relations which are strictly enforced at every time ( _i. e._ , they do not fluctuate around their target value). All atoms involved in constraints have to be included in the active region. In principle, constraints also work in Cartesian geometry optimizations with the _Minimize_ command, but the performance together with L-BFGS may be poor (except for Cartesian constraints, which work flawlessly in L-BFGS). In these cases, try to use the simulated annealing method instead. 

The simplest possibility is to constrain the Cartesian position of an atom to some value. A zero-based atom index is required. The command Constraint Add Cartesian 3 would fix the fourth atom in the simulation at its current position in space. If the desired position shall be explicitly given, it can be specified via the Target modifier, _e. g._ , Constraint Add Cartesian 3 Target 5.0 1.0 1.0. To determine which dimensions to fix, one of the XYZ, XY, XZ, YZ, X, Y, or Z modifiers can be added. For example, Constraint Add Cartesian 3 X Target 1.0 would constrain the X coordinate of atom 3 to the absolute value 1.0, but would not influence movement along the Y and Z coordinate at all. 

By using the Distance keyword, distances between atoms can be fixed. The command Constraint Add Distance 3 5 would fix the distance between atom 3 and 5 to its current value. You need to specify exactly two atom indices; multiple distance constraints are entered via multiple Constraint commands. Also here, a desired distance value can be given via the Target modifier, such as Constraint Add Distance 3 5 Target 350_pm. 

Similarly, angles and dihedral angles between atoms can be fixed with the Angle and Dihedral keywords. Angles are defined by three atom indices, and dihedral angles by four atom indices. Also here, target values may be specified. Any combination of Cartesian, distance, angle, and dihedral constraints may be used simultaneously, and may even be applied to the same group of atoms. A molecule can be made completely rigid by constraining all its bonds, angles, and torsions. Please make sure that your constraints are not over-determined, and do not contradict each other. Otherwise, they can’t be enforced and the simulation will print warnings or crash. 

A different and powerful class of constraints can be defined with the Center argument. Directly after the keyword, a list of integer atom numbers is expected. This list can be a combination of numbers and ranges, _e. g._ , “1, 3, 5. .11, 14”. The weighted average position of this subset of atoms is then constrained to a fixed position in Cartesian space. By default, the weights are taken as the atom masses, such that the center of mass of the selected atoms is kept fixed. This allows, _e. g._ , to run a MD simulation of two molecules with fixed center of mass, such that their center of mass distance remains constant. Custom weights for the definition of the center can be entered by using the Weights modifier after the atom list. It expects exactly the same number of real arguments as the length of the specified atom list. The geometric center of a group of atoms can be held fixed by setting all weights to 1 _._ 0, for example “Constraint Add Center 2, 5..7 Weights 1.0 1.0 1.0 1.0”. If desired, a Target for the center position can be given, which expects three real numbers for the X, Y, and Z coordinate after the keyword. If no target is specified, the current center position is held fixed. 

With the Rigid type of constraints, complete groups of atoms can be kept rigid, _i. e._ , keep all their distances and angles relative to each other, but move as a whole. After the Rigid keyword, a list of atom numbers is expected. More than one group of atoms can be kept rigid at the same time – just call the Constraint Add Rigid command multiple times with different atom lists. Internally, the rigid constraint is realized by defining the correct number of distance constraints. Such a large number of distance constraints is hard to converge; therefore, warning messages that RATTLE did not converge will **not** be shown if a rigid constraint is active. Almost planar (or even linear) groups 

**7.1.** **_Ab initio_ Molecular Dynamics** 

of atoms are hard to keep rigid by using only distance constraints. It might help do add a dummy atom outside of the plane and include this into the constraint. 

ORCA supports constraints with linearly changing target value during the simulation. To define such a constraint, write “Ramp” directly after the “Target” modifier. After “Ramp”, twice the number of real numbers that would have been required for “Target” follows (two instead of one for distances, angles, and dihedrals; six instead of three for “Cartesian XYZ”, and so on). The first half of these arguments are the starting values, the second half are the final target values. For example, “Constraint Add Distance 3 5 Target Ramp 300_pm 400_pm” will define a distance constraint with a target value rising from 300 pm to 400 pm. The ramp will be performed once during the _Run_ command which follows next after the constraint definition. Therefore, the number of steps specified in this _Run_ command also specifies the rate at which the constraint target is modified. After the ramp has been completed once, the final (constant) target value(s) will be used for all subsequent _Run_ commands. 

If an already defined constraint is defined again, it is overwritten, _i. e._ , the old version of the constraint is automatically deleted first. 

Constraints are removed with the Remove keyword. You can either remove single constraints, _e. g._ , Constraint Remove Distance 3 5, or groups of similar constraints. To remove all angle constraints, use Constraint Remove Angle All. To remove all restraints, enter Constraint Remove All. 

The List argument prints all currently active constraints to the screen and log file. No additional arguments can be specified. 

By default, the external force acting on each constraint is computed in every MD step and written to a file named “basename-constraints.csv” _(one column per constraint)_ . This can be useful – the average force acting on a constraint can be, _e. g._ , used for thermodynamic integration [905]. If a large number of constraints is defined, this might waste computer time if it is not required. In these cases, the constraints can be defined with the Noprint modifier. For such constraints, the acting forces are not computed and not written to the file. Note that constraints which have been pre-defined _(e. g., by the force field for rigid molecules such as TIP3P water)_ automatically have this modifier. 

Please note that each constraint decreases the number of the system’s degrees of freedom (DoF) by one. This effect is included, _e. g._ , in the temperature computation, where the DoF count enters. From this consideration, it can also be understood that a constraint behaves significantly different from a restraint with very large spring constant: In the former case, the DoF is removed from the system; in the latter case, the DoF is still there, but can only move in a tiny interval. 

It is computationally inefficient to define a large number of Cartesian constraints if a subset of atoms simply shall be fixed. A more efficient approach is to define an active region which only contains the atoms which shall be movable (see _Manage_Region_ command). All atoms outside of the active region will not be subject to time integration and therefore keep their positions. However, please note that these atoms may not be involved in any other (distance, angle, dihedral) constraint. 

#### **Dump** 

|Mandatory|Arguments:||_quantity_|Keyword|{Position,Velocity,Force,GBW,EnGrad}|
|---|---|---|---|---|---|
|Optional A|rguments:|—||||
|Modifiers:|Format|_fmt_|Keyword|{XYZ,PDB,|DCD}|
||Stride|_n_|Integer|—||
||Filename|_fname_|String|—||
||Region|_region_|…|…||
||Replace|—||||
||None|—||||

Specifies how to write the output trajectory of the simulation. The _quantity_ argument can be one of the keywords Position, Velocity, Force, GBW, and EnGrad. While the velocities are written in Angstrom/fs, the unit of the forces is Hartree/Angstrom. The following paragraphs only apply to the first three quantities. Dumping GBW and EnGrad files works differently, and is described at the very end of this section. 

The Stride modifier specifies to write only every _n_ -th time step to the output file (default is _n_ = 1, _i. e._ , every step). A stride value of zero only writes one frame to the trajectory at the time when the Dump command is called – 

no further frames will be written during the run. This can be helpful, _e. g._ , to write an initial PDB snapshot for DCD trajectories, or to keep a single GBW file at some point. 

The Format modifier sets the format of the output file. Currently, only the XYZ, PDB, and DCD formats are implemented. Please note that the DCD format is not well-defined, and different programs use different formats with this extension. Furthermore, DCD files do not store atom type information and are only valid together with a PDB snapshot of the system (a single PDB snapshot can be written via “Dump Position Format PDB Stride 0”). If not specified, ORCA tries to deduce the format from the file extension of the specified file name. If also no file name is given, trajectories will be written in XYZ format by default. 

The Filename modifier sets the output file name. If not specified, the default file name will have the form “proj-qty-rgn.ext”, where proj is the base name of the ORCA project, qty is one of postrj, veltrj, or frctrj, rgn specifies the name or number of the region for which the dump is active, and ext is the file extension selected by the Format modifier. 

If the trajectory file already exists at the beginning of a _Run_ command, new frames will be appended to its end by default. If you want to overwrite the existing file instead, use the Replace modifier. The old existing file is erased only once after a dump with this modifier has been specified. If multiple _Run_ commands follow after the dump definition, the trajectory will **not** be replaced before each of these runs, only before the first one among them. To overwrite the file another time, simply re-define the dump with the Replace modifier. If the file does not yet exist at the beginning of a run, this modifier has no effect. Appending frames to DCD trajectories is not possible _(because they store the total frame count in the header)_ . Therefore, Replace is automatically switched on if the format is DCD. 

With the Region modifier, the trajectory output can be restricted to a specific region ( _i. e._ , subset of atoms). This modifier expects one argument, which is either the name of a pre-defined region or the number of a user-defined region _(see above)_ . If not specified, the trajectory of the whole system will be written. Multiple dump commands for multiple regions can be active at the same time, but each pair of region and quantity _(position/velocity/force)_ can have only one attached dump command at a time (re-defining will overwrite the dump settings). 

Use the None modifier to disable writing this quantity to an output file. The command “Dump Position None” will disable writing of all position trajectories for all regions. To disable only the dump for a specific region, use “Dump Position Region r None”, where r is the name or number of the region. 

The default is to write a position trajectory with Stride 1 and Format XYZ to a file named “proj-postrj-all. xyz”, where “proj” is the base name of the ORCA project. If you want to create no output trajectory at all, use “Dump Position None” as described above. 

The Dump GBW command keeps a copy of the GBW file every _n_ steps, which can be used for computing properties along the MD trajectory, _e. g._ , plotting orbitals. This does not yield a trajectory, as all the GBW files are stored individually. The value of _n_ is controlled by the Stride modifier. The file names are formed by appending the step number _(six digits with leading zeros)_ followed by “.gbw” to the Filename argument. Therefore, this argument should not contain the “.gbw” extension by itself. If the Filename modifier is not specified, the default will be “proj-step”, where “proj” is the base name of the ORCA project. This will lead to files such as “proj-step000001.gbw”, etc. The Format and Region modifiers can not be used for Dump GBW. 

In a very similar way, Dump EnGrad stores an ORCA .engrad file _(energy and gradient)_ every _n_ steps. All the .engrad files are stored individually _(not as a continuous trajectory)_ . The value of _n_ is controlled by the Stride modifier. By default file names such as “proj-step000001.engrad” will be used. 

#### **Initvel** 

|Mandatory Arguments:|_temp_|Real|[temperature]|
|---|---|---|---|
|Optional Arguments:|—|||
|Modifiers:<br>Region|_region_|…|…|
|No_Overwrite|—|||

Initializes the velocities of the atoms by random numbers based on a Maxwell–Boltzmann distribution, such that the initial temperature matches _temp_ (see also section _1.5.2_ ). Please note that this overwrites all velocities, so do not call this command when your system is already equilibrated ( _e. g._ , to change temperature – use a thermostat instead). 

**7.1.** **_Ab initio_ Molecular Dynamics** 

The total linear momentum of the initial configuration is automatically removed, such that the system will not start to drift away when the simulation begins. This only concerns the initial configuration. Total linear momentum might build up during the simulation due to numeric effects. 

With the Region modifier, the initialization of velocities can be performed for a specific region ( _i. e._ , subset of atoms). This modifier expects one argument, which is either the name of a pre-defined region or the number of a user-defined region _(see above)_ . If not specified, the command acts on the whole system. 

The No_Overwrite modifier only initializes the velocities if no atom velocities have been defined/read before. This is useful in combination with the Restart command: After reading an existing restart file, the velocities are already known, and the initialization will be skipped if this modifier is used. The following combination of commands in a MD input would initialize the velocities only upon first execution, and restart the positions and velocities on all following executions of the same input: 

Restart IfExists Initvel 350_K No_Overwrite 

If neither the Initvel command nor a _Restart_ command is not invoked before a _Run_ call, the atom velocities will be initialized to zero before starting the run. 

#### **Manage_Colvar** 

|Mandatory|Arguments:|_operation_<br>_id_|Keyword<br>Integer|{Define}<br>—|
|---|---|---|---|---|
|||_type_|Keyword|{Distance,Angle,Dihedral,CoordNumber}|
|Optional Ar|guments:|—|||
|Modifiers:|Atom|_atom_|Integer|—|
||Group|_atomlist_|Integers|—|
||Weights|_weights_|Reals|—|
||Cutoff|_cutof_|Real|[length]|
||Noprint|—|||

Defines collective variables (“Colvars”) which are used for _Metadynamics_ or to impose _Restraints_ on the system. In a general sense, a Colvar is simply a continuous function of all the atom positions which returns a real number. As Colvars don’t have any effect on the simulation by themselves, they can currently only be defined or re-defined; there is no requirement for deleting them. The second argument of the Manage_Colvar command is the number of the Colvar. This number is used to address the Colvar later. Allowed numbers are within the range of 1 _. . ._ 10000. If a Colvar number which had previously been defined is defined again, it is simply overwritten _(and all restraints based on the old Colvar are deleted!)_ . The third mandatory argument is the type of the Colvar, which can be Distance, Angle, Dihedral, and CoordNumber. More Colvar types will probably be added in the future _(feel free to make suggestions in the forum!)_ . 

Distance Colvars are defined between two points in space. Each point can either be a single atom (expressed by “Atom”) or the weighted average (center) of the positions of a group of atoms (expressed by “Group”). For example, the command “Manage_Colvar Define 1 Distance Atom 0 Atom 7” defines Colvar 1 to be the distance between atoms 0 and atom 7 _(as always, the atom count starts at zero)_ . On the other hand, the command “Manage_Colvar Define 2 Distance Group 0 1 2 Group 3 4 5” sets Colvar 2 to be the distance between the centers of atoms 0, 1, 2 and atoms 3, 4, 5. If many atoms shall be selected, the range syntax “Group 0..2” can be used, including multiple such ranges if required, such as in “Group 0..2, 5, 7..11” _(see also discussion of the_ Manage_Region _command)_ . By default, the center of mass is used for groups. However, weights can be manually specified if required by using the “Weights” modifier directly after the atom list for the center is finished. “Weights” expects as many real numbers as the group possesses atoms, for example “Manage_Colvar Define 2 Distance Atom 0 Group 1 2 3 Weights 1.0 1.0 1.0”. The “Atom” and “Group” syntax can be mixed, _e. g._ , to define the distance between a single atom and a center of mass. When defining distance Colvars, one of the modifiers X, Y, Z, XY, XZ, YZ, and XYZ may be specified directly after “Distance”. The first three among them denote that the positions shall be projected onto the corresponding Cartesian vector before computing the distance. The following three modifiers require that the two positions are projected into the corresponding Cartesian plane prior to computing the distance. The last one is the default _(just measure the standard distance in 3D space)_ and does not need to be specified explicitly. 

In a very similar manner, angle Colvars can be defined. Instead of two points in space, an angle Colvar is defined via three points in space, each of which can either be an “Atom” or a “Group” _(see above)_ . For example, the command “Manage_Colvar Define 3 Angle Group 0 1 2 Atom 3 Atom 4” defines Colvar 3 to be the angle spanned by the mass center of atoms 0, 1, 2, atom 3, and atom 4, respectively. 

Dihedral Colvars are defined through four points in space, each of which can either be an “Atom” or a “Group” _(see above)_ . For example, the command “Manage_Colvar Define 4 Dihedral Atom 0 Group 1..5 Atom 6 Atom 7” defines Colvar 4 to be the dihedral angle spanned by atom 0, the mass center of atoms 1, 2, 3, 4, 5, atom 6, and atom 7, respectively. 

The Colvar type “CoordNumber” has been suggested in literature [897] to measure the coordination number of some atom species around some other atom. An example where this type of Colvar has been successfully applied is the calculation of p _K_ A values of weak acids in solvent via Metadynamics [898, 899]. The Colvar is defined by the following equation 

<!-- Start of picture text -->
NA NB 1  − rij<br>1 � r cut �6<br>C := � �<br>NA i j 1  − rij<br>� r cut � 12 ,<br><!-- End of picture text -->

where _NA_ is the set of atoms which is coordinated _(typically only one atom)_ , _NB_ is the set of coordinating atoms, _rij_ is the distance between atoms _i_ and _j_ , and _r_ cut is a constant cutoff distance which specifies a threshold for coordination. After “CoordNumber”, two atoms or groups of atoms must follow, which correspond to _NA_ and _NB_ , respectively. The distance cutoff is specified after the “Cutoff” modifier which should follow the two group definitions. For example, the command “Manage_Colvar Define 5 CoordNumber Atom 0 Group 1..10 Cutoff 200_pm” defines Colvar 5 as the coordination number of the group of atoms 1 to 10 around atom 0 with a distance cutoff of _r_ cut = 200 pm. 

For every defined Colvar, the temporal development of the position and the external force acting on the Colvar is written to a text file named “basename-colvars.csv” in every MD step by default. If a large number of Colvars are defined, this might be a waste of time and disk space. In these cases, the “Noprint” modifier can be specified when defining the Colvar. Colvars defined with this modifier will not appear in the text file, and the force acting on the Colvar will not be computed _(if not required otherwise, e. g., for restraints)_ . 

#### **Manage_Region** 

|Mandatory Arguments:|_identifier_|Keyword/Integer|…|
|---|---|---|---|
||_operation_|Keyword|{Define,AddAtoms,RemoveAtoms}|
||_atomlist_|Integer(s)|—|
|Optional Arguments:<br>i|—|||
|Modifiers:<br>Element|_elem_|String|—|

Defines or modifies regions. Regions are just subsets of atoms from the system – see [ **Section** **_1.3_** ](#moldyn:sec_regions) above. 

As described above, there exist several pre-defined regions which are identified by names. The only such pre-defined region which can be re-defined by the user is the active region. All atoms in this region are subject to time integration in molecular dynamics and displacement in minimization runs. All other atoms are simply ignored and remain on their initial positions. Please note that the active region may never be empty. 

To re-define the active region, use the command “Manage_Region active Define 1 5 7 ...”. The integer arguments after active are the numbers of the atoms to be contained in the region, in the order given in the ORCA input file. Atom numbers are generally zero-based in ORCA, _i. e._ , counting starts with 0. 

Apart from that, user-defined regions are supported. These are identified with an integer number instead of a name. The integer numbers do not need to be sequential, _i. e._ , it is fine to define region 2 without defining region 1. To give an example, the command “Manage_Region 1 Define 17 18 19” defines region 1, and adds atoms 17, 18, and 19 to this newly defined region. Using Define without an atom list, such as in “Manage_Region 1 Define”, deletes the user-defined region, as it will be empty then. Atoms can be added to or removed from previously defined regions (including the active region) with the AddAtoms and RemoveAtoms operations. The atom numbers specified after the operation name are added to or removed from the region. For example, “Manage_Region active 

**7.1.** **_Ab initio_ Molecular Dynamics** 

RemoveAtoms 15 16 17” will remove atoms 15 to 17 from the active region (and add them to the inactive region instead). 

If you want to specify a range of atoms, you can use the syntax “a..b” to include all atom numbers from a to b. If you want only, _e. g._ , every third atom in a range, you can use “a..b..i” to add the range from a to b with increment i. As an example, “2..10..3” will expand to the list 2, 5, 8. You can mix atom numbers and ranges, as shown in the following two examples _(as always, the commas are optional)_ : 

Manage_Region active Define 1, 4, 5..11, 14, 17..30..2 Manage_Region active RemoveAtoms 4, 15..17 

Instead of an atom list, the Element modifier can be used, followed by a string which represents an element label. This will have the same effect as specifying an atom list with all atoms of this element type instead. Don’t forget the double quotes around the element label string. For example, Manage_Region active RemoveAtoms Element "H" removes all hydrogen atoms from the active region. 

#### **Metadynamics** 

|Mandatory A|rguments:|—|||
|---|---|---|---|---|
|Optional Ar<br>i|guments:|—|||
|Modifiers:|Off|—|||
||Reset|—|||
||Colvar|_colvar_|Integer|—|
||Scale|_scale_|Real|…|
||Wall|_side_|Keyword|{Lower,Upper}|
|||_target_|Real|phys. unit<br>|
|||_k_|Real|kJ mol<sup>_−_1 </sup>phys. unit<sup>_−_2</sup>|
||HillSpawn|_frequency_|Integer|—<br>|
|||_height_|Real|kJ mol<sup>_−_1</sup>|
|||_sigma_|Real|phys. unit|
||Range|_from_|Real|phys. unit|
|||_to_|Real|phys. unit|
|||_resolution_|Integer|—|
||Store|_store_|Integer|—|
||Temperature|_temp_|Real|[temperature]|
||WellTempered|_biastemp_|Real|[temperature]|
||Lagrange|_mass_|Real|a.m.u.|
|||_k_|Real|kJ mol<sup>_−_1 </sup>scaleunit<sup>_−_2</sup>|
|||_target_temp_|Real|[temperature]|
|||_tau_|Real|[time]|

Sets the parameters for a _Metadynamics_ simulation [896]. After all parameters have been set, the actual simulation can be started by a _Run_ command. The parameters can either all be set in a single call to the Metadynamics command, or distributed over multiple such calls to avoid very long lines. In both cases, there are some rules for the order of parameter settings. All Colvars for the Metadynamics need to be specified before setting any other parameters. Modifiers which are related to Colvars (such as Scale, Wall, or Range) only apply to the Colvar that was specified last before them in the Metadynamics command. 

The Colvar modifier specifies a Colvar to be used in the Metadynamics simulation. It expects one integer argument, which is the number of the Colvar, as defined before via the _Manage_Colvar_ command. The ORCA MD module supports one- and two-dimensional Metadynamics, so either one or two Colvar modifiers can be given. The number of Colvar modifiers specified defines the dimensionality of the Metadynamics simulation. Please note that modifiers which are related to Colvars (such as Scale, Wall, or Range) only apply to the Colvar that was specified last before them, so after specifying the first Colvar, these should be set before specifying the second Colvar. 

Colvars can have different physical units, such as Angstrom for distances and degree for angles. In a multi-dimensional Metadynamics run, the different numerical magnitude of the corresponding numbers can be an issue: Angles span over a range of 180 degree, while distances will often be within an interval of only 10 Angstrom. To bring all Colvars to a similar scale, the Metadynamics module internally divides every Colvar by a user-supplied constant. These 

internal values are dimensionless, they will be referred to as “scale units”. For a previously specified Colvar, the scale constant can be set via the Scale modifier. It expects one real argument which has to be specified in physical units of the Colvar (length units for distance Colvars, angle units for angle and dihedral Colvars). Coordination number Colvars are dimensionless anyway. If not specified, reasonable default values for the scale are used, which are 1.0 Angstrom for distance Colvars, 20.0 degree for angle and dihedral Colvars, and 0.2 for coordination number Colvars. Note that the Scale modifier only applies to the Colvar given last before it in the Metadynamics command. 

As an example, consider the following commands to set up a two-dimensional Metadynamics simulation: 

Manage_Colvar Define 1 Distance Atom 0 Atom 1 Manage_Colvar Define 2 Angle Atom 0 Atom 1 Atom 2 Metadynamics Colvar 1 Scale 1.0_A Colvar 2 Scale 10.0_Deg 

To keep Colvars within the region of interest during Metadynamics simulations, harmonic walls can be imposed on Colvars. This is achieved via the Wall modifier. As a first argument, it expects the direction of the wall, which can be Lower or Upper. The second argument is the position of this wall – given in physical units of the Colvar ( _e. g._ , Angstrom for distance Colvars), **not** in scale units. As an optional third real argument, the spring constant of the harmonic wall can be specified in kJ mol<sup>_−_1</sup> unit<sup>_−_2</sup> , where unit is the default physical unit of the Colvar (Angstrom for distances, degree for angles). If omitted, a spring constant of 50 kJ mol<sup>_−_1</sup> Angstrom<sup>_−_2</sup> for distances, 0.5 kJ mol<sup>_−_1</sup> degree<sup>_−_2</sup> for angles, and 250.0 kJ mol<sup>_−_1</sup> for coordination numbers is used _(a reasonable choice)_ . Both lower and upper wall can be defined after one Wall modifier, such as in “Metadynamics Colvar 1 Wall Lower 3.0_A 50.0 Upper 10.0_A 50.0”. Note that one-sided harmonic walls can also be imposed on Colvars via the _Restraint_ command. For standard Metadynamics, this is redundant. However, for extended Lagrangian Metadynamics _(see below)_ , it makes a difference: Restraints act on the Colvar and therefore on the real atomistic system, whereas the walls defined in the Metadynamics command act directly on the virtual particle. Again, note that the Wall modifier only applies to the Colvar given last before it in the Metadynamics command. 

The last modifier which applies to Colvars is the Range modifier. It has no influence on the Metadynamics run itself, and only controls the output of the free energy profiles. The Range modifier expects three arguments. The first two have to be real numbers and define the lower and upper interval borders for which the free energy profile with respect to this Colvar shall be output. The third argument is of integer type and controls the number of grid points to produce for this interval. In two-dimensional Metadynamics, both Colvars can have associated Range modifiers, which then control the interval and resolution of the 2D grid for the free energy profile. In this case, the grid should not be much finer than 100 _×_ 100; otherwise, the evaluation of the grid points will become quite slow. If no Range modifier is given, default values are used (range of 0 _. . ._ 20 Angstrom for distance Colvars, 0 _. . ._ 180 degree for angle Colvars, _−_ 180 _. . ._ 180 degree for dihedral Colvars, and 0 _. . ._ 3 for coordination number Colvars). As above, note that the Range modifier only applies to the Colvar given last before it in the Metadynamics command. 

Addition of new Gaussian hills to the bias potential is controlled via the HillSpawn modifier. It expects three arguments. The first argument has to be of integer type and defines the hill spawning frequency, _i. e._ , every how many MD steps a new hill is added _(typically every 10 – 50 fs)_ . The second argument is a real number and specifies the height of each new hill in units of kJ mol<sup>_−_1</sup> _(typically 0.1 – 1.0 kJ mol_<sup>_−_1</sup> _)_ . The third argument sets the width of the Gaussian hills _σ_ (which is the standard deviation, **not** the variance _σ_<sup>2</sup> ) in “scale units” – see the Scale modifier above. In two-dimensional Metadynamics simulations, the width applies for both dimensions at the same time, and the scales of the two Colvars need to be adjusted to obtain the correct “aspect ratio” of the hill width. Standard choices for _σ_ are 0.1 – 1.0 scale units. The hill spawning parameters can be changed at any point during a Metadynamics simulations, not modifying the hills which are already present. If spawning of new hills shall be temporarily suspended during a Metadynamics simulations, “Metadynamics HillSpawn Off” can be specified. If you want do delete all hills, consider the Reset modifier described below. 

The Store modifier controls how often the current intermediate free energy profile is saved to disk. It expects one integer argument which specifies the number of MD simulation time steps between two such stores. In case of one-dimensional Metadynamics, these free energy profiles have the file names “basename-metadynamics_profile_###.csv”, where “###” indicates the step number after which the profile was written. In addition to that, a file “basename-metadynamics_profile_history.csv” is written, which contains all the previously computed free energy profiles as columns, so that they can easily be printed in one single plot. For two-dimensional Metadynamics, Gnuplot source files with file names “basename-metadynamics_2d_profile_###.gp” are written, which can be converted into contour plots with the freeware tool Gnuplot _(runs both on Windows and GNU Linux)_ . The raw data for these contour plots can be found in corresponding files named “basename-metadynamics_2d_profile_###.gp.csv”. Note that in both 

**7.1.** **_Ab initio_ Molecular Dynamics** 

cases, the free energy scale origin is set to the deepest free energy well, so that all numbers are positive. If the Store modifier is not specified, the free energy profiles are stored every 1000 MD steps per default. 

The WellTempered modifier switches on well-tempered Metadynamics [900]. In contrast to standard Metadynamics, the free energy profile converges towards a limit for long runs with this approach. In short terms, this approach scales down the hill size at positions where already many hills have been spawned before, so that the changes in the bias potential become smaller over time _(convergence)_ . The WellTempered modifier expects one real argument, which is the so-called bias temperature, specified in temperature units. The bias temperature should be chosen in a way so that<sup><u>1</u></sup> 2<sup>_· k_B</sup><sup>_· T_Biasis around the same size as the largest barrier which the simulation shall overcome.For</sup> example, a bias temperature of 12 000 K is well-suited to overcome barriers of around 100 kJ mol<sup>_−_1</sup> . Note that the Metadynamics module needs to know the simulation temperature in order to reconstruct the free energy profile in a well-tempered Metadynamics run. Typically, a thermostat should be active during a Metadynamics run, keeping the simulation temperature constant. In this case, the temperature is simply obtained from the thermostat. However, if no thermostat for the region all is specified, the simulation temperature has to be specified manually for welltempered Metadynamics. This can be achieved by the temperature modifier, which expects one real argument – the simulation temperature in temperature units. 

The Lagrange modifier switches on extended Lagrangian Metadynamics [897]. In this variant, a virtual particle _(with mass and velocity)_ moves in the space spanned by the Colvars, and the only connection between this particle and the real atomistic system is a harmonic spring. The bias potential _(the Gaussian hills)_ only acts on the virtual particle. The first argument is the mass of the virtual particle in a.m.u. The second argument is the harmonic spring constant in units of kJ mol<sup>_−_1</sup> , which is evaluated in scale units – see the Scale modifier above. Typical values depend on the system and Colvars, but might be 100 a.m.u. and 10 kJ mol<sup>_−_1</sup> . Optionally, a third and fourth parameter can be given to switch on thermostating of the virtual particle. A simple Berendsen thermostat is applied here. The third argument is the target temperature of the virtual particle, and the fourth argument is the thermostat time constant _τ_ . A good choice would be a target temperature of 100 K and _τ_ = 10 fs. Note that in contrast to the normal Berendsen thermostat, the virtual particle is only cooled, but never heated. In other words, the thermostat only becomes active if the instantaneous temperature of the virtual particle becomes larger than the target temperature. This is to ensure that the virtual particle can change its direction – otherwise, it might happen that it is driven in the same direction for very long time intervals. 

The Reset modifier resets the bias profile, _i. e._ , it deletes all hills which had been spawned, so that the bias profile becomes flat again. All other parameters of the Metadynamics simulation are not modified. If, for example, hill spawning is still on, then new hills will be spawned in the next simulation run. 

The Off modifier completely switches off Metadynamics. It deletes all hills and turns off the Metadynamics module. It also resets the choice of Colvars for Metadynamics, so you will need to use this first if you want to set up a second different Metadynamics run within the same input script. This modifier can only be given as first argument to the Metadynamics command, and no further arguments can follow. 

A restart file for the Metadynamics module (file name “basename.metarestart”) is written each time a new hill has been spawned. The _Restart_ command detects this file and automatically restarts the Metadynamics run _(i. e., loads all hills and the positions and velocities of the extended Lagrangian virtual particle if active)_ . However, this only happens when Metadynamics is active and set up at the time when the _Restart_ command is invoked. The parameters for the Metadynamics simulation are **not** restarted. Therefore, leave all parameter settings via calls to the Metadynamics command in place in your input file, and simply call the _Restart_ command after all those, directly before the _Run_ command. 

Please see also the discussion on Metadynamics in [ **Section** **_1.3_** ](#moldyn:sec_metadynamics). 

This section is concluded with a full example for a two-dimensional well-tempered extended Lagrangian Metadynamics run with restart ability _(just run the same input again to continue the simulation where it ended last)_ . The two Colvars are defined as distances between atoms. You need to adapt all parameters in blue to your question and system: 

Timestep 0.5_fs Initvel 350_K Thermostat NHC 350_K Timecon 100.0_fs Dump Position Stride 1 Filename "trajectory.xyz" Manage_Colvar Define 1 Distance Atom 0 Atom 1 Manage_Colvar Define 2 Distance Atom 2 Atom 3 Metadynamics Colvar 1 Scale 1.0_A Wall Lower 3.0 50.0 Upper 10.0 50.0 Range 0.0 15.0 100 

Metadynamics Colvar 2 Scale 1.0_A Wall Lower 1.0 50.0 Upper 8.0 50.0 Range 0.0 13.0 100 Metadynamics HillSpawn 40 0.5 0.5 Store 2000 Metadynamics WellTempered 6000_K Metadynamics Lagrange 100.0 10.0 200.0_K 10.0_fs Restart IfExists Run 100000 

#### **Minimize** 

|Mandatory A|rguments:|—|||
|---|---|---|---|---|
|Optional Ar<br>i|guments:|_method_|Keyword|{Combined,LBFGS,Anneal}|
|Modifiers:|Steps|_n_|Integer|—|
||MaxGrad|_thres_|Real|[kJ mol<sup>_−_1 </sup>Å<sup>_−_1</sup>]|
||RMSGrad|_thres_|Real|[kJ mol<sup>_−_1 </sup>Å<sup>_−_1</sup>]|
||TempConv|_thres_|Real|[temperature]|
||Accel|_value_|Real|—|
||Damp|_value_|Real|—|
||StepLimit|_value_|Real|[length]|
||History|_n_|Integer|—|
||Noise|_value_|Real|[length]|
||OnlyH|—|||

Performs a Cartesian energy minimization of the system. For molecules, this is less efficient than ORCA’s builtin geometry optimization in internal coordinates _(i. e., requires more steps to converge)_ . However, the algorithms employed here also work with large atom counts _(e. g., 50 000)_ as sometimes encountered in QM/MM simulations, which is absolutely out of scope of ORCA’s primary optimization module. Furthermore, the minimization also works under all types of constraints (which some limitations in the case of L-BFGS) that have been set with the _Constraint_ command, and also includes the effect of the repulsive simulation cell if activated. Only atoms contained in the active region are displaced, while all other atoms are kept at their positions. 

The simplest way of performing a minimization is simply calling the Minimize command without arguments. This defaults to the L-BFGS method, which is fairly robust and efficient. If the minimization seems unstable, try to reduce the History or StepLimit parameters. L-BFGS may sometimes show poor performance with constraints other than Cartesian type. Apart from that, there is also a simulated annealing method implemented, which can be selected by specifying Anneal as the first argument. In contrast to L-BFGS, the simulated annealing method works equally well with all types of constraints. There is also a Combined method, which is a combination of some L-BFGS steps in the beginning, followed by a simulated annealing run until the temperature falls below a threshold, and another final L-BFGS run until the convergence criteria are reached. 

With the Steps modifier, the maximum number of minimization steps can be specified. If this number of steps has been performed, the minimization finishes, no matter if the convergence criteria are fulfilled or not. The default value is 500. 

The MaxGrad and RMSGrad modifiers control the convergence thresholds for the largest gradient on some atom and the root mean square average of the gradients. The default values are currently set to 5.0 and 1.0 kJ mol<sup>_−_1</sup> Å<sup>_−_1</sup> , respectively, which is about the same criterion as the default setting in the primary ORCA geometry optimization. 

If the TempConv modifier is given, a simulated annealing run finished after the temperature was monotonously decreasing within 5 successive steps, and dropped below the specified value. Note that the simulated annealing run will finish if either this condition is reached, or the gradient thresholds are observed. It is not required to fulfill both criteria. 

The Accel modifier specifies the acceleration factor for simulated annealing runs _(has no effect on L-BFGS)_ . As long as the angle between velocity vector and gradient vector of some atom is below 90 degrees, the gradient is multiplied by this factor and the velocity is multiplied by a fraction of this factor. This helps to enforce a faster movement in gradient direction. The default value is 4.0. If this feature is not desired, use Accel 1.0 to switch it off (1.0 means “no artificial acceleration”). 

**7.1.** **_Ab initio_ Molecular Dynamics** 

The Damp modifier is the damping factor for simulated annealing runs _(has no effect on L-BFGS)_ . Atom velocities are multiplied by this factor in every integration step. The default value is 0.98. Smaller values will make the algorithm more stable and less prone to oscillations and overshoots, but will also require significantly more steps to converge. Don’t use values _≥_ 1, as then it won’t be an “annealing” anymore :-) 

The StepLimit modifier specifies the maximum displacement of any atom _(in length units)_ that can happen in one step of a minimization run. This can help to avoid large, unreliable steps which could lead to abrupt jumps in geometry and very high potential energies. This modifier concerns both L-BFGS and simulated annealing runs. Negative values disable the step limit. The step limit is disabled by default. If you need to switch it on, try something in the order of 0.1 Å. 

The History modifier controls the depth of gradient and position vector history that is used in the L-BFGS method to approximate the inverse Hessian. The default value is 20. Smaller values can help to stabilize the algorithm. 

With the Noise modifier, small random numbers can be added to the atom positions before the minimization starts. This can help to escape local maxima and saddle points in the minimization. For example, a minimization of an initially linear water molecule would not be able to leave this maximum – but with some random “noise”, it will be possible. The modifier expects one real argument which specifies the maximum atom displacement in length units (something like 0.01 Å will be reasonable). This feature is switched off by default. 

If the OnlyH modifier is given, all non-hydrogen atoms are removed from the active region before the minimization starts. After the minimization has finished, the original active region is restored. This is helpful if only hydrogen positions shall be optimized, _e. g._ , to refine experimental crystal structures. 

#### **PrintLevel** 

|Mandatory Arguments:|_value_|Keyword|{Low,Medium,High,Debug}|
|---|---|---|---|
|Optional Arguments:|—|||
|Modifiers:<br>—||||

Controls the amount of information which is printed to the screen during the simulation. Debug should be used only in rare cases, because it might slow the simulation down heavily. 

The default value is Medium. 

#### **Randomize** 

|Mandatory Arguments:|—||
|---|---|---|
|Optional Arguments:<br>i|_seed_|Integer<br>—|
|Modifiers:<br>—|||

There are a few algorithms in the ORCA MD module which rely on random numbers, _e. g._ , the initialization of atom velocities with the _Initvel_ command. These random numbers are so-called “pseudo-random numbers”, produced by a deterministic generator. This generator has a _state_ , which is simply an integer number. If initialized to the same state, the generator will always create the same sequence of “random” numbers. This sounds like a deficiency at first thought, but is a very important feature for scientific reproducibility and for debugging purposes. If you start the same MD input file with “random” velocity initialization a couple of times, the trajectory will be exactly identical in all runs. 

However, there are cases in which this behavior is not desired, _e. g._ , if you want to average a property over multiple trajectories of the same system. In these cases, call the Randomize command in the beginning of the input. If no argument is given, the random number generator is initialized with the current system time as a seed. MD runs started at different times will have different random velocities in the beginning. If you want more control over this process, you can also specify a positive integer number as argument, which is used as initial random seed. Simulations started with the same seed argument will have identical initial random velocities (if all other system parameters such as atom count, atom types, … remain identical). 

Without a call to Randomize, a seed of 1 is always used. 

#### **Restart** 

|Mandatory Arguments:<br>|—<br>||
|---|---|---|
|Optional Arguments:<br>i|_fname_|String<br>—|
|Modifiers:<br>IfExists|—||

Reads a restart file to continue a previous molecular dynamics run. Such a restart file is written after every simulation step, such that a crashed simulation may easily be recovered. The file name of the restart file may be given via _fname_ ; otherwise, it is deduced from the project’s base name as <basename>.mdrestart. 

If the IfExists modifier is specified, a restart is only performed if the restart file exists. The error and abort that would normally occur in case of a non-existent restart file are suppressed by this flag. This is useful in the first of a series of batch runs, where the restart file does not yet exist in the beginning. 

Please note that the following quantities are stored to/loaded from restart files: 

- Atom Positions 

- Atom Velocities 

- Thermostat internal state _(only for NHC)_ 

- Metadynamics hills and extended Lagrangian internal state 

- Simulation step number and elapsed physical time 

All other quantities (timestep, regions, thermostat, constraints, cells, etc.) are **not** restarted and need to be set in the input file, typically **before** the Restart command. It is safe to just call the Restart command immediately before the _Run_ command. 

Please see also the discussion on restarting simulations in [ **Section** **_1.3_** ](#moldyn:sec_restart). 

#### **Restraint** 

|Mandatory A|rguments:|_operation_|Keyword|{Add,Reset}|
|---|---|---|---|---|
||||Keyword|Colvar|
|||_colvar_|Integer|—|
|Optional Ar<br>i|guments:|—|||
|Modifiers:|Harmonic|—|||
||Gaussian|—|||
||Spring|—|||
||Sigma|_Gaussian Sigma_|Real|…<br>|
||Height|_Gaussian Height_|Real|kJ mol<sup>_−_1</sup>|
||Target|_target_|Real|…|
||Lower|_lower wall_|Real|…|
||Upper|_upper wall_|Real|…|
||Ramp|_initial target_|Real|…|
|||_final target_|Real|…|
||Noprint|—|||

This command imposes restraints on collective variables (“Colvars”) defined before via the _Manage_Colvars_ command. As a first argument, it expects the kind of operation to perform, which can be Add and Reset. The second argument needs to be the keyword “Colvar”, and the third argument is an integer number specifying the Colvar on which the operation shall be performed. 

If the first argument is “Add”, a new restraint is added to the specified Colvar. Note that an arbitrary number of restraints of different types can be active on a Colvar at the same time. The next argument after the Colvar number needs to be the type of the restraint. Currently, Harmonic and Gaussian are allowed. When adding harmonic restraints, the Spring modifier can be given, specifying the harmonic spring constant of the restraint in kJ mol<sup>_−_1</sup> unit<sup>_−_2</sup> , where unit is the default physical unit of the Colvar (Angstrom for distances, degree for angles). If not specified, a value of 50 kJ mol<sup>_−_1</sup> unit<sup>_−_1</sup> is used. When adding Gaussian restraints, the Height and Sigma modifiers 

**7.1.** **_Ab initio_ Molecular Dynamics** 

are allowed. The former sets the height of the Gaussian hill in kJ mol<sup>_−_1</sup> , while the latter sets the width of the Gaussian function in physical Colvar units _(σ is the standard deviation,_ **_not_** _the variance σ_<sup>2</sup> _)_ . The height can be either positive or negative, allowing for both Gaussian hills and Gaussian wells. If not specified, the default values of _−_ 10 kJ mol<sup>_−_1</sup> for the height _(i. e., Gaussian well)_ and 10 Colvar units _(e. g., Angstrom or degree)_ for sigma are used. 

The position of the new restraint is controlled via the Target modifier, which expects one real argument in Colvar units. If the restraint shall be an one-sided wall, the modifiers Lower and Upper can be used instead of Target. It is also possible to specify both Lower and Upper in order to define a lower and an upper wall at different positions in one command. If Ramp is given directly after Target, Lower, or Upper, a restraint with linearly moving target position over time is defined. Ramp expects two arguments, which are the initial restraint position, and the final restraint position after the next subsequent _Run_ command. 

The following example shows how to assign a harmonic two-sided restraint with different lower and upper wall parameters to a distance Colvar with number 7 that has been previously defined via the _Manage_Colvars_ command: 

Restraint Add Colvar 7 Harmonic Lower 400_pm Spring 50.0 Restraint Add Colvar 7 Harmonic Upper 800_pm Spring 80.0 

By default, some additional data _(current position, potential energy, external force, internal force)_ for each restraint is printed to a file with the name “basename-restraints.csv” in every MD step. This data can be used, _e. g._ , for thermodynamic integration. If a large number of restraints is defined, this can waste time and disk space. To switch this off for a restraint, specify the Noprint modifier when defining it. 

If the first argument was “Reset”, all restraints imposed on the specified Colvar are deleted. No further arguments or modifiers _(apart from the three mandatory arguments described above)_ can be given. 

#### **Run** 

|Mandatory Arguments:|_n_|Integer|—|
|---|---|---|---|
|Optional Arguments:|—|||
|Modifiers:<br>StepLimit|_value_|Real|[length]|
|CenterCOM|—|||

Performs a molecular dynamics run over _n_ time steps with the current settings, applying the velocity Verlet algorithm to solve the equations of motion (see section _1.5.1_ ). You might want to call commands like _Timestep_ , _Initvel_ , _Thermostat_ , and _Dump_ before. Please note that only atoms within the active region will be subject to time integration. All other atoms will be skipped, and will therefore retain their initial positions. 

The StepLimit modifier can be used to limit the maximum displacement of any atom in a MD time integration step. In addition to the displacement, also the velocities will be limited to a maximum of _value·_ ∆ _t_ . This can help to stabilize the dynamics if the initial geometry is poor and large forces are acting (close atoms, etc.). The keyword expects one real argument in distance units. A reasonable choice would be 0.1 Å. 

If the CenterCOM modifier is given, the center of mass (CoM) of the total system is kept fixed. Normally, the CoM should not drift anyway, because the velocity initialization is performed in a way which gives the CoM a zero initial velocity, and the conservation of momentum should keep it like that. However, numerical errors and massive _Thermostats (among other factors)_ can break this momentum conservation, leading to a drift of the CoM over time. If this shall be avoided, specify this modifier. 

If no call to _Initvel_ occurred before this command, the atom velocities are initialized to zero. If no call to _Timestep_ occurred before this command, a default time step of 0 _._ 5 fs is set. 

You can cleanly end a MD run by creating an empty file with the name “EXIT” _(note the all-uppercase letters on casesensitive file systems)_ . On Unix operating systems such as GNU Linux, this can easily be achieved by the command “touch EXIT”. will detect the file, abort the MD run, and delete the file. You will still get the remaining output _(such as the timing statistics)_ , and you don’t have to delete all the remaining “.tmp” files, which both would not be the case if you would have killed the process instead. 

#### **SCFLog** 

|Mandatory Arguments:|_value_|Keyword|{Discard,Last,Append,Each}|
|---|---|---|---|
|Optional Arguments:|—|||
|Modifiers:<br>—||||

Controls how/if the detailed output from the electron structure calculation ( _i. e._ , integrals, scf, gradient, …) will be written to log files. Discard completely discards the output. Last only keeps the last output for each program call (useful to read error message if simulation aborts). Append redirects all the output into one single log file (“basename.scf.log”, “basename.int.log”, “basename.grad.log”, …), appending each step at the end of the file. Each writes the output for each step and each program to different log files, which have the step number in their file names. 

The amount of information which is printed to the SCF log file can be controlled by the standard ORCA print flags, such as “%output PrintLevel Maxi end”. Note that by default, ORCA reduces the print level after the first SCF. Due to this, properties such as orbital energies and population analyses will only be printed once by default. If you want to keep the print level constant for subsequent SCF runs, disable this feature via “%method ReducePrint false end” in the ORCA input. 

The default value is Append. Note that this can lead to large log files in long runs. 

#### **Screendump** 

|Mandatory Arguments:<br>—<br>|
|---|
|Optional Arguments:<br>—<br>i|
|Modifiers:<br>—|

Prints the current state of the MD module (atom positions, velocities, potential and kinetic energy, cell properties, etc.) to the screen and log file in a well-defined and “grepable” format. This is mostly useful for unit testing, _e. g._ , to verify if the system state after a MD run equals the state obtained from some other ORCA binary distribution. 

#### **Thermostat** 

|Mandatory||Arguments:|_type_|Keyword|{Berendsen,CSVR,NHC,None}|
|---|---|---|---|---|---|
|Optional A|r|guments:|_temperature_|Real|[temperature]|
|Modifiers:||Timecon|_tau_|Real|[time]|
|||Ramp|_target_temp_|Real|[temperature]|
|||Chain|_chain_length_|Integer|—|
|||MTS|_mts_|Integer|—|
|||Yoshida|_yoshida_|Integer|—|
|||Region|_region_|…|…|
|||Massive|—|||

Changes the atom thermostat settings for subsequent simulation runs. “ _Type_ ” sets the thermostat type. Currently, three thermostat types are implemented: Berendsen [907], Nosé–Hoover chains (NHC) [901, 902], and “Canonical Sampling through Velocity Rescaling” (CSVR) [903]. The very basic and robust Berendsen thermostat should only be used for early pre-equilibration runs, as it does **not** sample the canonical ensemble and leads to problems such as the flying ice cube effect. Both the NHC and the CSVR thermostats are very sophisticated, and correctly sample the canonical ensemble. One of these two should be used in all standard NVT simulations. Use None as type to disable the thermostat. 

The optional _temperature_ argument sets the target temperature to which the system is thermostated. If this argument is omitted, the temperature from the last call to the _Initvel_ command is used (if no such call was invoked before, the simulation is aborted). 

The Timecon modifier sets the coupling strength of the thermostat (large time constants correspond to weak coupling). The default value is 10 fs, which is a relatively strong coupling. For a production run, 100 fs would be appropriate. Values in the range of 10 _. . ._ 100 fs are reasonable (see also section _1.5.3_ ). 

**7.1.** **_Ab initio_ Molecular Dynamics** 

If the Ramp modifier is used, a temperature ramp can be applied during a MD run. The final temperature at the end of the ramp has to be specified directly after the modifier. The initial temperature at the beginning of the ramp is taken from the _temperature_ argument _(or from the last_ Initvel _command if this argument is missing)_ . The temperature ramp is applied only to the _Run_ command which first follows the ramp definition. The slope of the ramp is chosen such that the final temperature is reached at the end of the run. Any subsequent _Run_ command will simply use the final temperature for thermostating. To apply another temperature ramp, you need to explicitly define it again. 

The Chain, MTS, and Yoshida modifiers only apply to NHC thermostats. They specify the chain length of the Nosé–Hoover chain (default: 3), the number of multiple time steps in which the thermostat integration is performed (default: 2), and the order of the Yoshida integrator used (default: 3, allowed: 1, 3, 5, 7), respectively. Normally, there is little need to modify one of these parameters. For more information, refer to the original publications [901, 902]. 

The Massive modifier activates _massive thermostating_ , which means that each degree of freedom is assigned to an independent thermostat. This is useful for pre-equilibration runs (helps to reach energy equipartition) and should not be used during production runs, as it might heavily distort the dynamics. Note that massive thermostats also break the conservation of momentum (both linear and angular), so better specify the CenterCOM modifier for the _run_ command if this is an issue. Please also note that massive NHC thermostats of large systems can be quite slow, because each NHC thermostat is a dynamical system on its own which needs to be time integrated. 

With the Region modifier, the thermostat can be attached to a specific region ( _i. e._ , subset of atoms). This modifier expects one argument, which is either the name of a pre-defined region or the number of a user-defined region _(see above)_ . If not specified, the thermostat acts on the whole system. Multiple thermostats for multiple regions can be active at the same time, but each region can have only one attached thermostat at a time (re-defining will overwrite the thermostat settings). 

The command “Thermostat None” will remove all thermostats from all regions. If you want to disable a thermostat for a specific region only, use “Thermostat None Region r”, where r is the name or number of the region. 

Please note that all three implemented thermostat types will show no effect (or unexpected effects) if the system’s temperature is close to 0 K, as they all work by multiplying the velocities with a _(more or less complicated)_ factor. 

#### **Timestep** 

|Mandatory Arguments:|_dt_|Real|[time]|
|---|---|---|---|
|Optional Arguments:|—|||
|Modifiers:<br>—||||

Sets the simulation time step ∆ _t_ used to integrate the equations of motion for all following runs to _dt_ . If your system contains hydrogen atoms, a time step not above 0 _._ 5 fs is recommended. If only heavier atoms are present, a larger time step may be chosen. A good estimate for a time step that still allows for an accurate simulation is ∆ _t_ =<sup>_~~√~~_</sup> _<u>m</u> ·_ 0 _._ 5fs, where _m_ is the mass of the lightest atom in the system (in a.m.u.). This is one reason why some scientists perform simulations with fully deuterated compounds: It allows to increase the time step by a factor of _≈_ 1.4 :-) 

If this command is not invoked before a _Run_ call, a default time step of 0 _._ 5 fs will be set before starting the run. 

## **7.1.7 Scientific Background** 

In this section, some of the methods and algorithms used within ORCA’s MD module are described in some more depth, with a focus on the scientific background. 

### **Time Integration and Equations of Motion** 

The central concept of molecular dynamics simulations is to solve Newton’s equations of motion (at least as long as the atom cores are treated classically). These read 

<!-- Start of picture text -->
Fi x  ( t )<br>� �<br>x ¨ i  ( t ) = , i  = 1  . . . N,<br>mi<br><!-- End of picture text -->

where _xi_ ( _t_ ) denotes the position of the _i_ -th degree of freedom at time _t_ , _m_ the corresponding mass, and _Fi_ the force acting upon this degree of freedom. As the force may depend on all positions, this is a coupled system of _N_ ordinary 

differential equations (ODEs). In the general case, it is not possible to obtain an analytical solution of this system, and therefore numerical solution methods are applied. These are almost always based on discretizing the time variable and approximately solving the system by taking finite time steps. 

Of all different methods to numerically solve coupled systems of ODEs, the _symplectic integration schemes_ for Hamiltonian systems attained special attention in the field of molecular dynamics. They possess a very good conservation of energy. In contrast to many other methods, they show a reasonable behavior when investigating the long-term evolution of chaotic Hamiltonian systems (like, _e. g._ , MD simulations). Three popular such symplectic integration schemes are the _Leapfrog_ algorithm, the _Verlet_ method, and the _Velocity Verlet_ integrator. Despite their different names, they are very similar. It can be easily seen that the Verlet and Velocity Verlet methods are algebraically equivalent (by eliminating the velocities from the Velocity Verlet algorithm), and it can be shown that, eventually, all three methods are identical.<sup>3</sup> All three methods are explicit integration methods with a global error of order 2, and therefore one order better than the semi-implicit Euler method, which is also a symplectic integration scheme. As the Velocity Verlet algorithm is the only of these three methods which yields velocities and positions at the same point in time, many popular molecular dynamics packages (CP2k, CPMD, LAMMPS) use this scheme. For the same reasons, the ORCA MD module uses the Velocity Verlet algorithm as time integration method. 

The general equations of the Velocity Verlet scheme read 

<!-- Start of picture text -->
x  ( t  + ∆ t ) = ⃗x  ( t ) + ⃗v  ( t ) ∆ t  + 1<br>2 ⃗ a  ( t ) ∆ t 2 ,⃗<br>v  ( t  + ∆ t ) = ⃗v  ( r ) + ⃗ a ( t ) + ⃗a ( t  + ∆ t ) ∆ t.<br>2<br><!-- End of picture text -->

By inserting 

<!-- Start of picture text -->
ai  ( t ) = ⃗ Fi ( t ) , i  = 1  . . . N,<br>mi<br><!-- End of picture text -->

one arrives at the two-step method 

<!-- Start of picture text -->
xi  ( t  + ∆ t ) = ⃗xi  ( t ) + ⃗vi  ( t ) ∆ t  + ⃗ Fi ( t ) ∆ t 2 , i  = 1  . . . N,⃗<br>2 mi<br>vi  ( t  + ∆ t ) = ⃗vi  ( r ) + ⃗ Fi ( t ) + ⃗Fi ( t  + ∆ t ) ∆ t, i  = 1  . . . N,<br>2 mi<br><!-- End of picture text -->

which is implemented in ORCA’s MD module. 

### **Velocity Initialization** 

In the beginning of a MD simulation, it is often the case that only the initial positions of the atoms are known, but not the velocities. As MD simulations are performed at some finite temperature, it is a good idea to initialize the velocities in a way such that the desired simulation temperature is already present in the beginning. In statistical mechanics, it is often assumed that the velocity distribution of atoms is given by a Maxwell–Boltzmann distribution (which is strictly only the case in idealized gases). Therefore, it is a reasonable choice to initialize the atom’s velocities according to the Maxwell–Boltzmann equation in the beginning of a MD simulation. The goal is to find an initial velocity distribution in which each degree of freedom possesses a similar amount of energy, such that the equipartition theorem is approximately fulfilled. 

The scalar Maxwell–Boltzmann velocity distribution (leaving out the normalization factor) at temperature _T_ is given by 

<!-- Start of picture text -->
f  ( v ) =  v 2 exp� − 2 mv kB 2 T � .<br><!-- End of picture text -->

To initialize the particle’s velocities such that this distribution function is fulfilled, one starts with a series of normaldistributed random numbers with mean 0 and variance 1, denoted by _N_ (0 _,_ 1). The Cartesian velocity components for each atom are then computed by 

<!-- Start of picture text -->
kBT<br>vi,α := N (0 ,  1)  , α ∈{x, y, z}, i  = 1  . . . N.<br>� mi<br><!-- End of picture text -->

> 3 Hairer, Lubich, Wanner, “Geometric Numerical Integration”, Springer 2006. 

**7.1.** **_Ab initio_ Molecular Dynamics** 

As the C++98 standard does not offer a platform-independent way of obtaining normal-distributed random numbers, these are internally computed from uniformly distributed random numbers by applying the _Box–Muller transform_ [908]: Assuming that _u_ 1 and _u_ 2 are two uniformly distributed random numbers from the interval [0 _,_ 1], the equations 

<!-- Start of picture text -->
z 1 := � − 2 log ( u 1) cos (2 πu 2)  ,<br>z 2 := � − 2 log ( u 1) sin (2 πu 2)<br><!-- End of picture text -->

yield two new random numbers _z_ 1 and _z_ 2 which obey a normal distribution with mean 0 and variance 1. 

After the velocities have been initialized, the total linear momentum of the system will probably have some finite value other than zero. As the linear momentum is (approximately) conserved within a molecular dynamics simulation, this would result in the system drifting away into one direction during the course of the simulation, which is probably not desired. Therefore, the total momentum is explicitly set to zero after the Maxwell–Boltzmann initialization: 

<!-- Start of picture text -->
N<br>P tot := � mi⃗vi, old ,⃗<br>i =1<br>vi, new := ⃗vi, old  −⃗ P tot i  = 1  . . . N.<br>miN ,<br><!-- End of picture text -->

This, of course, might change the initial temperature. Therefore, a final step is performed, in which all velocity vectors are multiplied with a factor that is determined such that the initial temperature exactly matches the target value. 

### **Thermostats** 

After the initial velocities have been initialized to some finite temperature, it might be assumed that one can simply start the time integration of the dynamical system (equivalent to the _NVE ensemble_ ), and the starting temperature would be approximately preserved. In a real system, however, there are (at least) two reasons why the temperature will strongly deviate from the initial value already after a few steps. First, the initial velocity distribution only considers the kinetic energy of the particles, but some amount of energy will be exchanged with the potential energy contribution ( _e. g._ , bond stretching) immediately, altering the temperature. Secondly, the numerical errors introduced due to the finite time step (and in case of _ab initio_ MD, also due to the approximate forces) will lead to a drift in energy and therefore in temperature. To counter these effects, it is often desirable to have a temperature control during the course of the simulation (which then runs in the _NVT ensemble_ ), which is called a thermostat. 

There exist many different kinds of thermostats, ranging from simple expressions up to highly complex dynamical systems on their own. But all of them share a common issue: If the thermostat is coupled only weakly to the system, the temperature will change anyway. However, if the thermostat is coupled more strongly to the system ( _i. e._ , intervenes stronger), then the dynamics of the simulation will change, no longer resembling the undisturbed original dynamics which one wants to investigate. Therefore, it is always a tradeoff between temperature stability and disturbed dynamics to decide how strong a thermostat should be coupled to the system. 

In ORCA, currently three thermostats are implemented: The Berendsen thermostat [907], the Nosé–Hoover chain thermostat (NHC) [901, 902], and the “Canonical Sampling through Velocity Rescaling” thermostat (CSVR) [903]. 

### **Berendsen Thermostat** 

The Berendsen thermostat [907] is similar to the simple velocity rescaling scheme, but enhanced by a time constant _τ_ to control the coupling strength. Let _T_ 0 be the desired target temperature and _T_ the current temperature of the system. Then the temperature gradient caused by the thermostat can be expressed as 

<!-- Start of picture text -->
dT<br>.<br>dt = T 0  − τ T<br><!-- End of picture text -->

Considering the fact that discrete time steps ∆ _t_ are used, the correction factor for the velocities in each time step is determined by 

<!-- Start of picture text -->
f := 1 + ∆ t ( T 0  − T )<br>� Tτ<br><!-- End of picture text -->

The new velocities are then easily obtained as 

<!-- Start of picture text -->
vi, new :=  f ·⃗vi, old , i  = 1  . . . N.<br><!-- End of picture text -->

Let’s consider some special cases. If _τ_ = ∆ _t_ , the whole temperature deviation from _T_ 0 is corrected immediately, such that the temperature is always exactly kept at the target value. This is identical to simple velocity rescaling (without any time constant), which is known to work poorly for most systems (a single harmonic oscillator would, _e. g._ , simply explode). With a larger time constant _τ >_ ∆ _T_ , the coupling strength is reduced, leading to reasonable results. Typically, a value of _τ_ in the range of 20 _. . ._ 200 _·_ ∆ _T_ will be applied. For _τ →∞_ , the coupling strength goes to zero, such that the thermostat is no longer active. Values of _τ <_ ∆ _T_ are not allowed. 

From the formula, it becomes clear that a Berendsen thermostat will have no effect if the system has a temperature of 0 K (or in the “massive” case: if the considered degree of freedom has 0 K), because it is based on multiplying the velocities by a factor to modify the temperature. Therefore, this type of thermostat can’t be used to heat a system up starting from 0 K. 

### **Constraints** 

Unlike restraints, constraints are geometric relations which are strictly enforced at every time ( _i. e._ , they do not fluctuate around their target value). Many molecular dynamics techniques make use of geometric constraints ( _e. g._ , to keep water molecules rigid, or to fix some reaction coordinate). Standard BOMD describes the nuclei as point charges in space, such that the motion of the atoms is governed by the laws of classical mechanics. Systems in classical mechanics can be described by the Lagrange formalism, which contains a well established sub-formalism for holonomic constraints, namely the method of Lagrange multipliers. 

However, molecular dynamics discretizes time to solve the equations of motions with finite time steps, often using a Verlet integrator. With discretized time, it is slightly more involved to enforce and keep exact constraints. Within the last decades, algorithms have been developed to do so. One famous among them is the SHAKE algorithm. However, it comes with the disadvantage of only enforcing the constraints in the positions, not in the velocities. This may lead to problems such as artificially high temperature values due to “hidden” velocities along the constrained directions. An extension of SHAKE which also enforces the constraints for the velocities is the RATTLE algorithm, which is implemented in the AIMD module of ORCA. 

The RATTLE scheme is a generalization of the Velocity Verlet integrator to allow for constraints. This means that RATTLE is not applied in addition to the Velocity Verlet integrator, but replaces it. In case of no active constraints, both methods are identical. A system of coupled constraints cannot be solved exactly in one step, and RATTLE uses an iterative approach to enforce all constraints simultaneously. This is often a matter of concern with respect to performance. However, in AIMD, the energy and gradient calculations typically take seconds or even minutes per step, such that the additional computation time for iteratively solving the constraints can be totally neglected. 

As an iterative procedure, RATTLE is not able to give exact solutions, but only converged up to a given tolerance. In the ORCA MD module, the tolerance is currently set to 10<sup>_−_2</sup> pm for distances, and 10<sup>_−_4</sup> degree for angles and dihedral angles. This tolerance is typically reached within a few dozen iterations. In some cases, it might happen that the RATTLE iterations do not converge to the required tolerance. This is typically the case if the set of constraints is over-determined or contradictory. 

The mathematical and technical details of RATTLE are not described here, they can be found in the literature. The general concept of RATTLE was suggested by Andersen [909]. The original article only covered distance constraints. A follow-up work describes how to handle any holonomic constraints, in particular how to constrain angles and dihedral angles [910]. The Wilson vectors ( _i. e._ , derivatives of angles and dihedral angles with respect to Cartesian atom positions) are taken from Wilson’s original work [911]. 

**7.1.** **_Ab initio_ Molecular Dynamics** 

**CHAPTER EIGHT** 

# **WORKFLOWS AND AUTOMATION** 

