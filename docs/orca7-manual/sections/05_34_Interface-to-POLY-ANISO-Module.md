# **5.34 Interface to POLY_ANISO Module** 

## **5.34.1 General Description** 

The POLY_ANISO is a stand-alone utility allowing for a semi- _ab initio_ description of the (low-lying) electronic structure and magnetic properties of polynuclear compounds. The model behind it is based on the _localised_ nature of the magnetic orbitals (i.e. the _d_ and _f_ orbitals containing unpaired electrons). For many compounds of interest, the localised character of the magnetic orbitals leads to very weak character of the exchange interaction between magnetic centers. Due to this weakness of the inter-site interaction, the molecular orbitals and corresponding localised ground and excited states may be optimized in the absence of the magnetic interaction at all. For this purpose, various fragmentation models may be applied. The most commonly used fragmentation model is exemplified in Fig. 5.66: 

Fig. 5.66: Fragmentation model of a polynuclear compound. 

The upper scheme shows a schematic overview of a tri-nuclear compound and the resulting three mononuclear fragments obtained by _diamagnetic atom substitution method_ . By this scheme, the neighbouring magnetic centers, containing unpaired electrons are computationally replaced by their diamagnetic equivalents. As example, transition metal (TM) sites are best described by either a diamagnetic Zn(II) or Sc(III), in function of which one is the closest (in terms of charge and atomic radius). For lanthanides (LN), the same principle is applicable, La(III), Lu(III) or 

Y(III) are best suited to replace a given magnetic lanthanide. Individual mononuclear metal fragments are then investigated by the common CASSCF+SOC/NEVPT2+ SOC/SINGLE_ANISO computational method. A single datafile for each magnetic site, produced by the SINGLE_ANISO run, is needed by the POLY_ANISO code as input. 

Magnetic interaction between metal sites is very important for accurate description of low-lying states and their properties. While the full exchange interaction is quite complex (e.g. requiring a multipolar description employing a large set of parameters [841, 842]), in a simplified model it can be viewed as a sum of various interaction mechanisms: magnetic exchange, dipole-dipole interaction, antisymmetric exchange, etc. In the POLY_ANISO code we have implemented several mechanisms, which can be invoked simultaneously for each interacting pair. 

The description of the magnetic exchange interaction is done within the Lines model[843]. This model is exact in three cases: 

1. interaction between two isotropic spins (Heisenberg), 

2. interaction between one Ising spin (only S _Z_ component) and one isotropic (i.e. usual) spin, and 

3. interaction between two Ising spins. 

In all other cases when magnetic sites have intermediate anisotropy (i.e. when the spin-orbit coupling and crystal field effects are of comparable strengths), the Lines model represents an approximation. However, it was successfully applied for a wide variety of polynuclear compounds so far. 

In addition to the magnetic exchange, magnetic dipole-dipole interaction can be accounted exactly, by using the _ab initio_ computed magnetic moment for each metal site (as available inside the datafile). In the case of strongly anisotropic lanthanide compounds (like Ho<sup>3+</sup> or Dy<sup>3+</sup> ), the magnetic dipole-dipole interaction is usually the dominant one. For example, a system containing two magnetic dipoles _⃗µ_ 1 and _⃗µ_ 2, separated by distance _⃗ r_ have a total energy: 

<!-- Start of picture text -->
Edip = µ Bohr 2 [ ⃗µ 1  ·⃗µ 2  − 3( ⃗µ 1 ⃗n 1 , 2)  ·  ( ⃗µ 2 ⃗n 1 , 2)] ,<br>r 3<br><!-- End of picture text -->

where _⃗µ_ 1 _,_ 2 are the magnetic moments of sites 1 and 2, respectively; _r_ is the distance between the two magnetic dipoles, _⃗n_ 1 _,_ 2 is the directional vector connecting the two magnetic dipoles (of unit length). _µ_<sup>2</sup> _Bohr_<sup>is the square of</sup> the Bohr magneton; with an approximate value of 0.43297 in _cm_<sup>_−_1</sup> /T. As inferred from the above Equation, the dipolar magnetic interaction depends on the distance and on the angle between the magnetic moments on magnetic centers. Therefore, the Cartesian coordinates of all non-equivalent magnetic centers must be provided in the input. 

In brief, the POLY_ANISO is performing the following operations: 

1. read the input and information from the datafiles 

2. build the exchange coupled basis 

3. compute the magnetic exchange, magnetic dipole-dipole, and other magnetic Hamiltonians using the _ab initio_ - computed spin and orbital momenta of individual magnetic sites and the input parameters 

4. sum up all the magnetic interaction Hamiltonians and diagonalise the total interaction Hamiltonian 

5. rewrite the spin and magnetic moment in the exchange-coupled eigenstates basis 

6. use the obtained spin and magnetic momenta for the computation of the magnetic properties of entire polynuclear compound 

The actual values of the inter-site magnetic exchange could be derived from e.g. broken-symmetry DFT calculations. Alternatively, they could be regarded as fitting parameters, while their approximate values could be extracted by minimising the standard deviation between measured and calculated magnetic data. 

## **5.34.2 Files** 

POLY_ANISO is called independently of ORCA for now. In the future versions of ORCA we will aim for a deeper integration, for a better experience. 

bash:$ bash:$ $ORCA/x86_64/otool_poly_aniso < poly_aniso.input > poly_aniso.output bash:$ 

The actual names of the poly_aniso.input and poly_aniso.output are not hard coded, and can take any names. A bash script for a more convenient usage of POLY_ANISO can be provided upon request or made available on the Forum. 

### **Input Files** 

The program POLY_ANISO needs the following files: 

#### **aniso_i.input** 

This is an ASCII text file generated by the CASSCF/SOC/ SINGLE_ANISO run. It should be provided for POLY_ANISO as aniso_i.input (i=1,2,3, etc.): one file for each magnetic center. In cases when the entire polynuclear cluster or molecule has exact point group symmetry, only aniso_i.input files for crystallographically non-equivalent centers should be given. This saves computational time since equivalent metal sites do not need to be computed _ab initio_ . 

#### **poly_aniso.input** 

The standard input file defining the computed system and various input parameters. This file can take any name. 

### **Output Files** 

## **5.34.3 List of Keywords** 

This section describes the keywords used to control the POLY_ANISO input file. Only two keywords NNEQ, PAIR (and SYMM if the polynuclear cluster has symmetry) are mandatory for a minimal execution of the program, while the other keywords allow customisation of the execution of the POLY_ANISO. 

The format of the “poly_aniso.input” file resembles to a certain extent the input file for SINGLE_ANISO program. The input file must start with “&POLY_ANISO” text. 

### **Mandatory Keywords Defining the Calculation** 

_Keywords defining the polynuclear cluster:_ 

NNEQ This keyword defines several important parameters of the calculation. On the first line after the keyword the program reads 2 values: 1) the number of types of different magnetic centers (NON-EQ) of the cluster and 2) a letter T or F in the second position of the same line. The number of NON-EQ is the total number of magnetic centers of the cluster which cannot be related by point group symmetry. In the second position the answer to the question: “Have all NON-EQ centers been computed _ab initio_ ?” is given: T for True and F for False. On the following line the program will read NON-EQ values specifying the number of equivalent centers of each type. On the following line the program will read NON-EQ integer numbers specifying the number of low-lying spin-orbit functions from each center forming the local exchange basis. 

Some examples valid for situations where all sites have been computed _ab initio_ (case T, True): 

NNEQ 2 T 1 2 2 2 

There are two kinds of magnetic centers in the cluster; both have been computed _ab initio_ ; the cluster consists of 3 magnetic centers: one center of the first kind and two centers of the second kind. From each center we take into the exchange coupling only the ground doublet. As a result, the _Nexch_ = 2<sup>1</sup> _×_ 2<sup>2</sup> = 8, and the two datafiles aniso_1.input (for-type 1) and aniso_2.input (for-type 2) files must be present. 

NNEQ 3 T 2 1 1 4 2 3 

There are three kinds of magnetic centers in the cluster; all three have been computed _ab initio_ ; the cluster consists of four magnetic centers: two centers of the first kind, one center of the second kind and one center of the third kind. From each of the centers of the first kind we take into exchange coupling four spin-orbit states, two states from 

the second kind and three states from the third center. As a result the _Nexch_ = 4<sup>2</sup> _×_ 2<sup>1</sup> _×_ 3<sup>1</sup> = 96. Three files aniso_i.input for each center ( _i_ = 1 _,_ 2 _,_ 3) must be present. 

NNEQ 6 T 1 1 1 1 1 1 2 4 3 5 2 2 

There are six kinds of magnetic centers in the cluster; all six have been computed _ab initio_ ; the cluster consists of 6 magnetic centers: one center of each kind. From the center of the first kind we take into exchange coupling two spin-orbit states, four states from the second center, three states from the third center, five states from the fourth center and two states from the fifth and sixth centers. As a result the _Nexch_ = 2<sup>1</sup> _×_ 4<sup>1</sup> _×_ 3<sup>1</sup> _×_ 5<sup>1</sup> _×_ 2<sup>1</sup> _×_ 2<sup>1</sup> = 480. Six files aniso_i.input for each center ( _i_ = 1 _,_ 2 _, ...,_ 6) must be present. 

Only in cases when some centers have NOT been computed _ab initio_ (i.e. for which no aniso_i.input file exists), the program will read an additional line consisting of NON-EQ letters ( _A_ or _B_ ) specifying the type of each of the NON-EQ centers: _A_ - the center is computed _ab initio_ and _B_ - the center is considered isotropic. On the following number-of-B-centers line(s) the isotropic _g_ factors of the center(s) defined as _B_ are read. The spin of the B center(s) is defined: _S_ = ( _N −_ 1)/2, where _N_ is the corresponding number of states to be taken into the exchange coupling for this particular center. Some examples valid for mixed situations: the system consists of centers computed _ab initio_ and isotropic centers (case _F_ , False): 

NNEQ 2 F 1 2 2 2 A B 2.3 2.3 2.3 

There are two kinds of magnetic centers in the cluster; the center of the first type has been computed _ab initio_ , while the centers of the second type are considered isotropic with _gX_ = _gY_ = _gZ_ =2.3; the cluster consists of three magnetic centers: one center of the first kind and two centers of the second kind. Only the ground doublet state from each center is considered for the exchange coupling. As a result the _Nexch_ = 2<sup>1</sup> _×_ 2<sup>2</sup> = 8. File aniso_i.input (for-type 1) must be present. 

NNEQ 

3 F 2 1 1 4 2 3 A B B 2.3 2.3 2.0 2.0 2.0 2.5 

There are three kinds of magnetic centers in the cluster; the first center type has been computed _ab initio_ , while the centers of the second and third types are considered empirically with _gX_ = _gY_ =2.3; _gZ_ =2.0 (second type) and _gX_ = _gY_ =2.0; _gZ_ =2.5 (third type); the cluster consists of four magnetic centers: two centers of the first kind, one center of the second kind and one center of the third kind. From each of the centers of the first kind, four spin-orbit states are considered for the exchange coupling, two states from the second kind and three states from the center of the third kind. As a result the _Nexch_ = 4<sup>2</sup> _×_ 2<sup>1</sup> _×_ 3<sup>1</sup> = 96. The file aniso_i.input must be present. 

NNEQ 

6 T 1 1 1 1 1 1 2 4 3 5 2 2 B B A A B A 2.12 2.12 2.12 2.43 2.43 2.43 2.00 2.00 2.00 

There are six kinds of magnetic centers in the cluster; only three centers have been computed _ab initio_ , while the other three centers are considered isotropic; the _g_ factors of the first center is 2.12 (S=1/2); of the second center 2.43 (S=3/2); of the fifth center 2.00 (S=1/2); the entire cluster consists of six magnetic centers: one center of each kind. 

From the center of the first kind, two spin-orbit states are considered in the exchange coupling, four states from the second center, three states from the third center, five states from the fourth center and two states from the fifth and sixth centers. As a result the _Nexch_ = 2<sup>1</sup> _×_ 4<sup>1</sup> _×_ 3<sup>1</sup> _×_ 5<sup>1</sup> _×_ 2<sup>1</sup> _×_ 2<sup>1</sup> = 480. Three files aniso_3.input and aniso_4.input and aniso_6.input must be present. 

There is no maximal value for NNEQ, although the calculation becomes quite heavy in case the number of exchange functions is large. 

SYMM Specifies rotation matrices to symmetry equivalent sites. This keyword is mandatory in the case more centers of a given type are present in the calculation. This keyword is mandatory when the calculated polynuclear compound has exact crystallographic point group symmetry. In other words, when the number of equivalent centers of any kind _i_ is larger than 1, this keyword must be employed. Here the rotation matrices from the one center to all the other of the same type are declared. On the following line the program will read the number 1 followed on the next lines by as many 3 _×_ 3 rotation matrices as the total number of equivalent centers of type 1. Then the rotation matrices of centers of type 2, 3 and so on, follow in the same format. When the rotation matrices contain irrational numbers _~~<u>√</u>~~_ <u>3</u> _~~<u>√</u>~~_ <u>3</u> (e.g. sin<sup>_<u>π</u>_</sup> 6<sup>=</sup> 2<sup>), then more digits than presented in the examples below are advised to be given:</sup> 2<sup>= 0</sup><sup>_._8660254.</sup> Examples: 

NNEQ 

2 F 1 2 2 2 A B 2.3 2.3 2.3 SYMM 1 1.0 0.0 0.0 0.0 1.0 0.0 0.0 0.0 1.0 2 1.0 0.0 0.0 0.0 1.0 0.0 0.0 0.0 1.0 -1.0 0.0 0.0 0.0 -1.0 0.0 0.0 0.0 -1.0 

The cluster computed here is a tri-nuclear compound, with one center computed _ab initio_ , while the other two centers, related to each other by inversion, are considered isotropic with _gX_ = _gY_ = _gZ_ = 2 _._ 3. The rotation matrix for the first center is _I_ (identity, unity) since the center is unique. For the centers of type 2, there are two matrices 3 _×_ 3 since we have two centers in the cluster. The rotation matrix of the first center of type 2 is Identity while the rotation matrix for the equivalent center of type 2 is the inversion matrix. 

NNEQ 3 F 2 1 1 4 2 3 A B B 2.1 2.1 2.1 2.0 2.0 2.0 SYMM 1 1.0 0.0 0.0 0.0 1.0 0.0 0.0 0.0 1.0 0.0 -1.0 0.0 -1.0 0.0 0.0 0.0 0.0 1.0 2 1.0 0.0 0.0 0.0 1.0 0.0 0.0 0.0 1.0 

3 1.0 0.0 0.0 0.0 1.0 0.0 0.0 0.0 1.0 

In this input a tetranuclear compound is defined, all centers are computed _ab initio_ . There are two centers of type “1”, related one to each other by _C_ 2 symmetry around the Cartesian Z axis. Therefore the SYMM keyword is mandatory. There are two matrices for centers of type 1, and one matrix (identity) for the centers of type 2 and type 3. 

NNEQ 6 F 1 1 1 1 1 1 2 4 3 5 2 2 B B A A B A 2.12 2.12 2.12 2.43 2.43 2.43 2.00 2.00 2.00 

In this case the computed system has no symmetry. Therefore, the SYMM keyword is not required. End of Input Specifies the end of the input file. No keywords after this one will be processed. 

### **Keywords Defining the Magnetic Exchange Interactions** 

This section defines the keywords used to set up the interacting pairs of magnetic centers and the corresponding exchange interactions. 

A few words about the numbering of the magnetic centers of the cluster in the POLY_ANISO. First all equivalent centers of the type 1 are numbered, then all equivalent centers of the type 2, etc. These labels of the magnetic centers are used further for the declaration of the magnetic coupling. 

#### **PAIR or LIN1** 

This keyword defines the interacting pairs of magnetic centers and the corresponding exchange interaction. A few words about the numbering of the magnetic centers of the cluster in the POLY_ANISO. First all equivalent centers of the type 1 are numbered, then all equivalent centers of the type 2, etc. These labels of the magnetic centers are used now for the declaration of the magnetic coupling. Interaction Hamiltonian is: 

<!-- Start of picture text -->
Npairs<br>H ˆ Lines =  − � Jps ˆ is ˆ j,<br>p =1<br><!-- End of picture text -->

where _i_ an _j_ are the indices of the metal sites of the interacting pair _p_ ; _Jp_ is the user-defined magnetic exchange interaction between the corresponding metal sites; _s_ ˆ _i_ and _s_ ˆ _j_ are the ab initio spin operators for the lowlying exchange eigenstates. 

PAIR 3 1 2 -0.2 1 3 -0.2 2 3 0.4 

The input above is applicable for a tri-nuclear molecule. Two interactions are antiferromagnetic while ferromagnetic interaction is given for the last interacting pair. 

#### **LIN3** 

This keyword defines a more involved exchange interaction, where the user is allowed to define 3 parameters for each interacting pair. The interaction Hamiltonian is given by: 

<!-- Start of picture text -->
Npairs<br>H ˆ Lines =  − � � Jp,αs ˆ i,αs ˆ j,α,<br>p =1 α<br><!-- End of picture text -->

where the _α_ defines the Cartesian axis _x, y, z_ . 

LIN3 1 1 2 -0.2 -0.4 -0.6 # i, j, Jx, Jy, Jz 

The input above is applicable for a mononuclear molecule. 

#### **LIN9** 

This keyword defines a more involved exchange interaction, where the user is allowed to define 9 parameters for each interacting pair. The interaction Hamiltonian is given by: 

<!-- Start of picture text -->
Npairs<br>H ˆ Lines =  − � � Jp,α,βs ˆ i,αs ˆ j,β,<br>p =1 α,β<br><!-- End of picture text -->

where the _α_ and _β_ defines the Cartesian axis _x, y, z_ . 

LIN9 1 1 2 -0.1 -0.2 -0.3 -0.4 -0.5 -0.6 -0.7 -0.8 -0.9 _# i,j,Jxx,Jxy,Jxz,Jyx,Jyy,Jyz,Jzx,Jzy,Jzz_ 

The input above is applicable for a mononuclear molecule. 

#### **COOR** 

The COOR keyword turns ON the computation of the dipolar coupling for those interacting pairs which were declared under PAIR, LIN3 or LIN9 keywords. On the NON-EQ lines following the keyword the program will read the symmetrised Cartesian coordinates of NON-EQ magnetic centers: one set of symmetrised Cartesian coordinates for each type of magnetic centers of the system. The _symmetrized Cartesian coordinates_ are obtained by translating the original coordinates to the origin of Coordinate system, such that by applying the corresponding SYMM rotation matrix onto the input COOR data, the position of all other sites are generated. 

COOR 6.489149 3.745763 1.669546 5.372478 5.225861 0.505625 

The magnetic dipole-dipole Hamiltonian is computed as follows: 

<!-- Start of picture text -->
Npairs<br>µ ˆ iµ ˆ j − 3( µ ˆ i⃗ni,j )( µ ˆ j⃗ni,j )<br>H ˆ dip =  µBohr 2 � ⃗<br>r 3<br>p =1 i,j<br><!-- End of picture text -->

and is added to _H_<sup>ˆ</sup> _exch_ computed using other models. The _H_<sup>ˆ</sup> _dip_ is added for all magnetic pairs. 

### **Optional General Keywords to Control the Input** 

Normally POLY_ANISO runs without specifying any of the following keywords. However, some properties are only computed if it is requested by the respective keyword. Argument(s) to the keyword are always supplied on the next line of the input file. 

#### **MLTP** 

The number of molecular multiplets (i.e. groups of spin-orbital eigenstates) for which _g_ , _D_ and higher magnetic tensors will be calculated (default MLTP=1). The program reads two lines: the first is the number of multiplets ( _NMULT_ ) and the second the array of _NMULT_ numbers specifying the dimension (multiplicity) of each multiplet. Example: 

MLTP 10 2 4 4 2 2 2 2 2 2 2 

POLY_ANISO will compute the EPR _g_ and _D_ - tensors for 10 groups of states. The groups 1 and 4-10 are doublets ( _S_<sup>˜</sup> = _|_ 1/2 _⟩_ ), while the groups 2 and 3 are quadruplets, having the effective spin _S_<sup>˜</sup> = _|_ 3/2 _⟩_ . For the latter cases, the ZFS (D-) tensors will be computed. We note here that large degeneracies are quite common 

for exchange coupled systems, and the data for this keyword can only be rendered after the inspection of the exchange spectra. 

#### **TINT** 

Specifies the temperature points for the evaluation of the magnetic susceptibility. The program will read three numbers: _Tmin_ , _Tmax_ , and _nT_ . 

- _Tmin_ - the minimal temperature (Default 0.0 K) 

- _Tmax_ - the maximal temperature (Default 300.0 K) 

- _nT_ - number of temperature points (Default 301) 

Example: 

TINT 0.0 300.0 331 

POLY_ANISO will compute temperature dependence of the magnetic susceptibility in 331 points evenly distributed in temperature interval: 0.0 K - 330.0 K. 

#### **HINT** 

Specifies the field points for the evaluation of the molar magnetisation. The program will read three numbers: _Hmin_ , _Hmax_ , _nH_ . 

- _Hmin_ - the minimal field (Default 0.0 T) 

- _Hmax_ - the maximal filed (Default 10.0 T) 

- _nH_ - number of field points (Default 101) 

Example: 

HINT 0.0 20.0 201 

POLY_ANISO will compute the molar magnetisation in 201 points evenly distributed in field interval: 0.0 T - 20.0 T. 

#### **TMAG** 

Specifies the temperature(s) at which the field-dependent magnetisation is calculated. Default is one temperature point, T = 2.0 K. 

Example: 

TMAG 6 1.8 2.0 2.4 2.8 3.2 4.5 

#### **ENCU** 

The keyword expects to read two integer numbers. The two parameters (NK and MG) are used to define the cutoff energy for the lowest states for which Zeeman interaction is taken into account exactly. The contribution to the magnetisation coming from states that are higher in energy than _E_ (see below) is done by second order perturbation theory. The program will read two integer numbers: _NK_ and _MG_ . Default values are: _NK_ = 100 _, MG_ = 100. 

_E_ = _NK · kBoltz ·_ TMAG _max_ + _MG · µBohr · Hmax_ 

The field-dependent magnetisation is calculated at the maximal temperature value given by TMAG keyword. Example: 

ENCU 250 150 

If _Hmax_ = 10 T and TMAG = 1.8 K, then the cut-off energy is: 

_E_ = 250 _· kBoltz ·_ 1 _._ 8 + 150 _· µBohr ·_ 10 = 1013 _._ 06258( _cm_<sup>_−_1</sup> ) 

= This means that the magnetisation arising from all exchange states with energy lower than _E_ 1013 _._ 06258( _cm_<sup>_−_1</sup> ) will be computed exactly (i.e. are included in the exact Zeeman diagonalisation) The keywords NCUT, ERAT and ENCU have similar purpose. If two of them are used at the same time, the following priority is defined: NCUT > ENCU > ERAT. 

#### **UBAR** 

With UBAR set to “true”, the blocking barrier of a single-molecule magnet is estimated. The default is not to compute it. The method prints transition matrix elements of the magnetic moment according to the Figure below: 

In this figure, a qualitative performance picture of the investigated single-molecular magnet is estimated by the strengths of the transition matrix elements of the magnetic moment connecting states with opposite magnetisations ( _n_ + _→ n−_ ). The height of the barrier is qualitatively estimated by the energy at which the matrix element ( _n_ + _→ n−_ ) is large enough to induce significant tunnelling splitting at usual magnetic fields (internal) present in the magnetic crystals (0.01-0.1 Tesla). For the above example, the blocking barrier closes at the state (8+ _→_ 8 _−_ ). All transition matrix elements of the magnetic moment are given as (( _|µX |_ + _|µY |_ + _|µZ|_ )/3). The data is given in Bohr magnetons ( _µBohr_ ). Example: 

UBAR 

#### **ERAT** 

This flag is used to define the cut-off energy for the low-lying exchange-coupled states for which Zeeman interaction is taken into account exactly. The program will read one single real number specifying the ratio of the energy states which are included in the exact Zeeman Hamiltonian. As example, a value of 0.5 means that the lowest half of the energy states included in the spin-orbit calculation are used for exact Zeeman diagonalisation. Example: 

ERAT 0.333 

The keywords NCUT, ERAT and ENCU have similar purpose. If two of them are used at the same time, the following priority is defined: NCUT > ENCU > ERAT. 

#### **NCUT** 

This flag is used to define the cut-off energy for the low-lying exchange states for which Zeeman interaction is taken into account exactly. The contribution to the magnetisation arising from states that are higher in energy than lowest _NCUT_ states, is done by second-order perturbation theory. The program will read one integer number. In case the number is larger than the total number of exchange states( _Nexch_ , then the _NCUT_ is set to _NSS_ (which means that the molar magnetisation will be computed exactly, using full Zeeman diagonalisation for all field points). The field-dependent magnetisation is calculated at the temperature value(s) defined by TMAG. Example: 

NCUT 32 

The keywords NCUT, ERAT and ENCU have similar purpose. If two of them are used at the same time, the following priority is defined: NCUT > ENCU > ERAT. 

#### **MVEC** 

MVEC, define a number of directions for which the magnetisation vector will be computed. The directions are given as vectors specifying the direction _i_ of the applied magnetic field). 

Example: 

MVEC 4 # number of directions 1.0 0.0 0.0 # px, py, pz of each direction 0.0 1.0 0.0 0.0 0.0 1.0 1.0 1.0 1.0 

#### **ZEEM** 

This keyword allows to compute Zeeman splitting spectra along certain directions of applied field. Directions of applied field are given as three real number for each direction, specifying the projections along each direction: Example: 

ZEEM 6 1.0 0.0 0.0 0.0 1.0 0.0 0.0 0.0 1.0 0.0 1.0 1.0 1.0 0.0 1.0 1.0 1.0 0.0 

The above input will request computation of the Zeeman spectra along six directions: Cartesian axes X, Y, Z (directions 1,2 and 3), and between any two Cartesian axes: YZ, XZ and XY, respectively. The program will renormalise the input vectors according to unity length. In combination with PLOT keyword, the corresponding zeeman_energy_xxx.png images will be produced. 

#### **MAVE** 

The keyword requires two integer numbers, denoted MAVE_nsym and MAVE_ngrid. The parameters MAVE_nsym and MAVE_ngrid specify the grid density in the computation of powder molar magnetisation. The program uses Lebedev-Laikov distribution of points on the unit sphere. The parameters are integer numbers: _nsym_ and _ngrid_ . The _nsym_ defines which part of the sphere is used for averaging. It takes one of the three values: 1 (half-sphere), 2 (a quarter of a sphere) or 3 (an octant of the sphere). _ngrid_ takes values from 1 (the smallest grid) till 32 (the largest grid, i.e. the densest). The default is to consider integration over a half-sphere (since _M_ ( _H_ ) = _−M_ ( _−H_ )): _nsym_ = 1 and _nsym_ = 15 (i.e 185 points distributed over half-sphere). In case of symmetric compounds, powder magnetisation may be averaged over a smaller part of the sphere, reducing thus the number of points for the integration. The user is responsible to choose the appropriate integration scheme. Note that the program’s default is rather conservative. 

Example: 

MAVE 1 8 

#### **TEXP** 

This keyword allows computation of the magnetic susceptibility _χT_ ( _T_ ) at experimental points. On the line below the keyword, the number of experimental points _NT_ is defined, and on the next _NT_ lines the program reads the experimental temperature (in K) and the experimental magnetic susceptibility (in _cm_<sup>3</sup> _Kmol_<sup>_−_1</sup> ). The magnetic susceptibility routine will also print the standard deviation from the experiment. 

TEXP 54 299.9901 55.27433 290.4001 55.45209 279.7746 55.43682 269.6922 55.41198 259.7195 55.39274 249.7031 55.34379 239.735 55.29292 229.7646 55.23266 219.7354 55.15352 209.7544 55.06556 ... 

#### **HEXP** 

This keyword allows computation of the molar magnetisation _Mmol_ ( _H_ ) at experimental points. On the line below the keyword, the number of experimental points _NH_ is defined, and on the next _NH_ lines the program reads the experimental field intensity (in Tesla) and the experimental magnetisation (in _µBohr_ ). The magnetisation routine will print the standard deviation from the experiment. 

HEXP 3 1.0 5.3 2.4 # temperature values 10 # numer of field points 0.30 4.17 1.26 2.51 # H(T) and M for each temperature 1.00 5.47 3.57 4.82 1.88 5.79 4.54 5.30 2.67 5.92 4.96 5.54 3.46 5.97 5.20 5.70 4.24 6.00 5.36 5.81 5.03 6.01 5.48 5.88 5.82 6.02 5.57 5.93 6.61 6.02 5.65 5.97 7.40 6.03 5.72 5.99 

#### **ZJPR** 

This keyword specifies the value (in _cm_<sup>_−_1</sup> ) of a phenomenological parameter of a mean molecular field acting on the spin of the complex (the average intermolecular exchange constant). It is used in the calculation of all magnetic properties (not for spin Hamiltonians) (Default is 0.0). 

ZJPR -0.02 

#### **XFIE** 

This keyword specifies the value (in T) of applied magnetic field for the computation of magnetic susceptibility by _dM_ / _dH_ and _M_ / _H_ formulas. A comparison with the usual formula (in the limit of zero applied field) is provided. (Default is 0.0). Example: 

XFIE 0.35 

This keyword together with the keyword PLOT will enable the generation of two additional plots: XT_with_field_dM_over_dH.png and XT_with_field_M_over_H.png, one for each of the two above 

formula used, alongside with respective gnuplot scripts and gnuplot datafiles. 

#### **TORQ** 

This keyword specifies the number of angular points for the computation of the magnetisation torque function, _τα_ as function of the temperature, field strength and field orientation. 

TORQ 55 

The torque is computed at all temperature given by TMAG or HEXP_temp inputs. Three rotations around Cartesian axes X, Y and Z are performed. 

#### **PRLV** 

This keyword controls the print level. 

- 2 - normal. (Default) 

- 3 or larger (debug) 

#### **PLOT** 

Set to “true”, the program generates a few plots (png or eps format) via an interface to the linux program _gnuplot_ . The interface generates a datafile, a _gnuplot_ script and attempts execution of the script for generation of the image. The plots are generated only if the respective function is invoked. The magnetic susceptibility, molar magnetisation and blocking barrier (UBAR) plots are generated. The files are named: XT_no_field.dat, XT_no_field.plt, XT_no_field.png, MH.dat, MH.plt, MH.png, BARRIER_TME.dat, BARRIER_ENE.dat, BARRIER.plt and BARRIER.png, zeeman_energy_xxx.png etc. All files produced by SINGLE_ANISO are referenced in the corresponding output section. Example: 

PLOT 

