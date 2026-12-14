# **5.1 Population Analysis** 

Atomic population related quantities are not real molecular properties since they are not observables. They are nevertheless highly useful for interpreting experimental and computational findings. Various ways of analyzing a computed SCF wavefunction are available within ORCA. By default, ORCA provides very detailed information about calculated molecular orbitals and bonds through _Mulliken_ , _Löwdin_ , and _Mayer_ population analyses. 

� **See also** 

As these methods typically create a very large amount of specific output, we generally recommend to read the _Control of Output_ section. 

The !ReducedPOP keyword is of particular use as it reduces the printed information in the population analysis section, providing orbital population of each atom with percent contribution per basis function type. This is highly useful in figuring out the character of the MOs. 

## **5.1.1 Mulliken Population Analysis** 

The Mulliken population analysis [653] is, despite all its known considerable weaknesses, the standard in most quantum chemical programs. It partitions the total density using the assignment of basis functions to given atoms in the molecules and the basis function overlap. If the total charge density is written as _ρ_ ( _⃗r_ ) and the total number of electrons is _N_ we have: 

<!-- Start of picture text -->
ρ  ( ⃗r )  d⃗r =  N (5.1)<br>�<br><!-- End of picture text -->

and from the density matrix **P** and the basis functions _ϕ_ : 

<!-- Start of picture text -->
ρ  ( ⃗r ) = � Pµνϕµ  ( ⃗r )  ϕν  ( ⃗r ) (5.2)<br>µν<br><!-- End of picture text -->

therefore: 

<!-- Start of picture text -->
ρ  ( ⃗r )  d⃗r = � Pµν ϕµ  ( ⃗r )  ϕν  ( ⃗r )  d⃗r<br>� µν � � �� � (5.3)<br>Sµν<br><!-- End of picture text -->

<!-- Start of picture text -->
=<br>� PµνSµν (5.4)<br>µν<br><!-- End of picture text -->

After assigning each basis function to a given center this can be rewritten: 

<!-- Start of picture text -->
= � � � A � BP ABµν S µν AB (5.5)<br>A B µ ν<br><!-- End of picture text -->

<!-- Start of picture text -->
= � � A � AP AAµν S µν AA + 2 � � � A � BP ABµν S µν AB (5.6)<br>A µ ν A B<A µ ν<br><!-- End of picture text -->

Mulliken proposed to divide the second term equally between each pair of atoms involved and define the number of electrons on center _A_ , _NA_ , as: 

<!-- Start of picture text -->
NA = � A � AP AAµν S µν AA + � � A � BP ABµν S µν AB (5.7)<br>µ ν B̸ = A µ ν<br><!-- End of picture text -->

such that<sup>�</sup> _NA_ = _N_ . The charge of an atom in the molecule is then: _A_ 

<!-- Start of picture text -->
QA =  ZA − NA (5.8)<br><!-- End of picture text -->

where _ZA_ is the core charge of atom _A_ . The cross terms between pairs of basis functions centered on different atoms is the overlap charge and is used in ORCA to define the Mulliken bond order: 

<!-- Start of picture text -->
BAB = 2 � A � BP ABµν S µν AB (5.9)<br>µ ν<br><!-- End of picture text -->

### **Basic Usage** 

The Mulliken population analysis can be invoked by the !MULLIKEN input keyword: 

! MULLIKEN 

It can further be requested via the Print[ P_Mulliken ] 1 keyword in the %output block 

%output Print[ P_Mulliken ] 1 # default = on end 

A number of additional options can be specified in the %output block to control the details of the Mulliken population analysis. By default the Mulliken population analysis is turned on. 

%output Print[ P_AtCharges_M ] 1 # Print atomic charges Print[ P_OrbCharges_M ] 1 # Print orbital charges Print[ P_FragCharges_M] 1 # Print fragment charges Print[ P_BondOrder_M ] 1 # Print bond orders Print[ P_FragBondOrder_M ] 1 # Print fragment b.o. Print[ P_ReducedOrbPop_M ] 1 # Print reduced orb. Charges Print[ P_AtPopMO_M ] 1 # Print atomic charges in each MO Print[ P_OrbPopMO_M ] 1 # Print orbital populaiton for each MO Print[ P_ReducedOrbPopMO_M] 1 # Print reduced orbital pop for each MO Print[ P_FragPopMO_M ] 1 # Print the fragment population for for each MO end 

These options allow to get very detailed information about the computed wavefunctions and is much more convenient than to look at the MOs directly. A “reduced orbital population” is a population per angular momentum type. For example the sum of populations of each p _z_ orbital at a given atom is the reduced orbital population of the p _z_ function. 

Note that for _finite temperature HF or KS-DFT_ calculations (SmearTemp _>_ 0 K, fractional occupation numbers or _FOD analysis_ ), only the Mulliken reduced orbital charges based on _ρ_<sup>_F OD_</sup> will be printed. 

## **5.1.2 Löwdin Population Analysis** 

The Löwdin analysis [215] is somewhat more straightforward than the Mulliken analysis. In the Löwdin method one changes to a basis where all overlap integrals vanish. This is accomplished via Löwdins symmetric orthogonalization matrix **S**<sup>_−_1/2</sup> . Using this transformation matrix the new basis functions are multicentered but are in a least square sense as similar as possible to the original, strictly localized, atomic basis functions. The similarity of the transformed functions and original functions is explored in the population analysis. The density matrix transforms as: 

<!-- Start of picture text -->
P L =  S 1/2 PS 1/2 (5.10)<br><!-- End of picture text -->

Then the atomic populations are: 

<!-- Start of picture text -->
NA = � AP Lµµ (5.11)<br>µ<br><!-- End of picture text -->

The bond order is defined from the Wiberg index [654] that was first used in the context of semiempirical methods (that are formulated in the Löwdin basis right from the start): 

<!-- Start of picture text -->
BAB = � A � B � Pµν L �2 (5.12)<br>µ ν<br><!-- End of picture text -->

### **Basic Usage** 

The Löwdin population analysis can be invoked by the !LOEWDIN input keyword. By default the Löwdin population analysis is turned on and provides some more detail than the Mulliken analysis. 

! MULLIKEN 

It can further be requested via the Print[ P_Loewdin ] 1 keyword in the %output block: 

%output Print[ P_Loewdin ] 1 # default = on end 

The details of the Löwdin population analysis printout can be controlled via the %output block: 

%output Print[ P_AtCharges_L ] 1 # Print atomic charges Print[ P_OrbCharges_L ] 1 # Print orbital charges Print[ P_FragCharges_L] 1 # Print fragment charges Print[ P_BondOrder_L ] 1 # Print bond orders Print[ P_FragBondOrder_L ] 1 # Print fragment b.o. Print[ P_ReducedOrbPop_L ] 1 # Print reduced orb. Charges Print[ P_AtPopMO_L ] 1 # Print atomic charges in each MO Print[ P_OrbPopMO_L ] 1 # Print orbital population for each MO Print[ P_ReducedOrbPopMO_L] 1 # Print reduced orbital pop for each MO Print[ P_FragPopMO_L ] 1 # Print the fragment population for each MO end 

In addition one can set the threshold for the printing of the bond order in the %method block. 

%method LOEWDIN_BONDORDERTHRESH 0.05 end 

## **5.1.3 Frontier Molecular Orbital Populations** 

As the frontier orbitals are typically of specific interest, _Mulliken_ and _Löwdin_ populations of the HOMO and LUMO can be requested via the “FMOPop” keyword: 

! FMOPop 

The respective Mulliken and Loewdin population of the HOMO and LUMO frontier orbitals will be printed in the output: 

---------------------------------------------FRONTIER MOLECULAR ORBITAL POPULATION ANALYSIS ---------------------------------------------ANALYZING ORBITALS: HOMO= 6 LUMO= 7 

|||||(continued from previous page)|
|---|---|---|---|---|
|-----------|-----------------|----------------|---------------|--------------|
|Atom|Q(Mulliken)|Q(Loewdin)|Q(Mulliken)|Q(Loewdin)|
|-----------|<<<<<<<<<<<<HO<br>-----------------|MO>>>>>>>>>>>><br>----------------|<<<<<<<<<<<<LU<br>---------------|MO>>>>>>>>>>>><br>--------------|
|0-C|0.937186|0.906827|0.804044|0.755610|
|1-O|0.062814|0.093173|0.195956|0.244390|

## **5.1.4 Mayer Population Analysis** 

Mayers bonding analysis [655, 656, 657, 658] is another creative attempt to define chemically useful indices. The Mayer atomic charge is identical to the Mulliken charge. The Mayer bond order is defined as: 

<!-- Start of picture text -->
BAB = � A � B  ( PS ) µν  ( PS ) νµ  + ( RS ) µν  ( RS ) νµ (5.13)<br>µ ν<br><!-- End of picture text -->

Here **P** is the total electron density matrix and **R** is the spin-density matrix. These Mayer bond orders are very useful. Mayer’s total valence for atom _A_ is defined as: 

<!-- Start of picture text -->
VA = 2 NA − � A � A  ( PS ) µν  ( PS ) νµ (5.14)<br>µ ν<br><!-- End of picture text -->

In normal bonding situations and with normal basis sets _VA_ should be reasonably close to the valence of atom _A_ in a chemical sense (i.e. close to four for a carbon atom). The bonded valence is given by: 

<!-- Start of picture text -->
XA =  VA − � BAB (5.15)<br>B̸ = A<br><!-- End of picture text -->

and finally the free valence (a measure of the ability to form further bonds) is given by: 

<!-- Start of picture text -->
FA =  VA − XA (5.16)<br><!-- End of picture text -->

### **Basic Usage** 

The Mayer population analysis can be invoked via the !MAYER keyword: 

! MAYER 

It can further be requested via the Print[ P_Mayer ] 1 keyword in the %output block: 

%output Print[ P_Mayer ] 1 # default = on end 

The output is rather simple and short and can not be further controlled. By default the Mayer population analysis is turned on. In addition one can set the threshold for the printing of the bond order in the %method block. 

%method MAYER_BONDORDERTHRESH 0.1 end 

## **5.1.5 Natural Population Analysis** 

If you have access to a version of the gennbo program from Weinhold’s group<sup>1</sup> you can request the Natural Population analysis via the _NBO interface_ . 

> 1 Information about the NBO program can be found at http://nbo7.chem.wisc.edu 

⚠ **Important** 

The NPA is only performed if the NBO program is provided properly. If not, ORCA will skip the NPA analysis. 

### **Basic Usage** 

The Natural population analysis can be invoked via the !NPA keyword: 

! NPA 

It can further be requested via the Print[ P_NPA ] 1 keyword in the %output block: 

%output Print[ P_NPA ] 1 # default = off end 

## **5.1.6 Hirshfeld Population Analysis** 

The partitioning method by Hirshfeld is one of the most used approaches in the so-called atoms in molecules (AIM) methods.[659] In this case, the AIM density of atom A, _ρA_ ( _⃗r_ ) is written as: 

<!-- Start of picture text -->
ρA ( ⃗r ) =  ρ ( ⃗r ) wA ( ⃗r ) (5.17)<br><!-- End of picture text -->

Here, _ρ_ ( _⃗r_ ) is the total charge density at position _⃗r_ , and _wA_ ( _⃗r_ ) a weighting function, that within the Hirshfeld method is equal to: 

<!-- Start of picture text -->
A ( ⃗r )<br>wA ( ⃗r ) = ρ 0 (5.18)<br>ρ 0 ( ⃗r )<br><!-- End of picture text -->

where _ρ_<sup>0</sup> _A_<sup>(</sup><sup>_⃗r_) is the pro-atomic density of atom</sup><sup>_A_and</sup><sup>_ρ_0(</sup><sup>_⃗r_)=�</sup> _A_<sup>_ρ_</sup> _A_<sup>0(</sup><sup>_⃗r_) the pro-molecular density.The ratio in</sup> eq. (5.17) is known as _stockholder_ . From eqs. (5.17) and (5.18) one can calculate the Hirshfeld charges as: 

<!-- Start of picture text -->
Q Hirsh A . =  ZA − ρA ( ⃗r ) d⃗r (5.19)<br>�<br><!-- End of picture text -->

In ORCA, the pro-atomic density within the Hirshfeld method is calculated via density fitting with a set of Gaussian s-functions per element. 

### **Basic Usage** 

The Hirshfeld population analysis can be invoked by the !HIRSHFELD input keyword. 

! HIRSHFELD 

It can further be requested via the Print[ P_Hirshfeld ] 1 keyword in the %output block: 

%output Print[ P_Hirshfeld ] 1 # default = off end 

### **Example** 

As an example we request the Hirshfeld charges for a water molecule: 

!HF cc-pVDZ TightSCF HIRSHFELD * xyz 0 1 O 0.00000006589375 0.00157184228646 0.00000000004493 H 0.77316868532439 -0.58666889665624 -0.00000000000005 H -0.77316876182122 -0.58666895650640 -0.00000000000005 * 

ORCA prints the following information in the output file: 

-----------------HIRSHFELD ANALYSIS -----------------Total integrated alpha density = 4.999998580 Total integrated beta density = 4.999998580 ATOM CHARGE SPIN 0 O -0.333756 0.000000 1 H 0.166879 0.000000 2 H 0.166879 0.000000 TOTAL 0.000003 0.000000 

## **5.1.7 MBIS Charges** 

The Minimal Basis Iterative Stockholder (MBIS) method is a variant of the Hirshfeld method.[660] The idea behind this approach is that the pro-atomic density _ρ_<sup>0</sup> _A_<sup>(</sup><sup>_⃗r_)isexpandedinaminimalsetofatom-centereds-typeSlater</sup> functions _ρ_<sup>0</sup> _Ai_<sup>(</sup><sup>_⃗r_):</sup> 

<!-- Start of picture text -->
mA<br>ρ 0 A ( ⃗r ) = � ρ 0 Ai ( ⃗r ) (5.20)<br>i =1<br><!-- End of picture text -->

with _ρ_<sup>0</sup> _Ai_<sup>(</sup><sup>_⃗r_) equal to:</sup> 

<!-- Start of picture text -->
NAi  ��� ⃗r −⃗RA ��� <br>ρ 0 Ai ( ⃗r ) = (5.21)<br>σAi 3 8 π exp  − σAi <br><!-- End of picture text -->

Here, _mA_ is the number of shells of atom _A_ . The populations _NAi_ , and the widths _σAi_ can be written as: 

<!-- Start of picture text -->
Ai ( ⃗r )<br>NAi = � ρ ( ⃗r ) ρ ρ 00 ( ⃗r ) d⃗r (5.22)<br>1 Ai ( ⃗r )<br>σAi = ρ ( ⃗r ) ρ 0 (5.23)<br>3 NAi � ρ 0 ( ⃗r ) ��� ⃗r −⃗RA ��� d⃗r<br><!-- End of picture text -->

In order to compute the AIM densities _ρA_ ( _⃗r_ ), the MBIS method uses an iterative algorithm where: (1) an initial guess is generated for the set of _NAi_ and _σAi_ and the pro-atomic densities are calculated through eqs. (5.20) and (5.21), (2) the new set of _NAi_ and _σAi_ are obtained via eqs. (5.22) and (5.23), (3) if convergence is reached for _ρA_ ( _⃗r_ ), the iterative process stops, otherwise we go back to (1) but now one uses the last estimates for _NAi_ and _σAi_ . 

Once, the MBIS iterative process stops, the MBIS charges are calculated as: 

<!-- Start of picture text -->
QA MBIS . =  ZA − ρA ( ⃗r ) d⃗r (5.24)<br>�<br><!-- End of picture text -->

### **Basic Usage** 

The MBIS population analysis can be invoked by the !MBIS input keyword. 

! MBIS 

It can further be requested via the Print[ P_MBIS ] 1 keyword in the %output block: 

%output Print[ P_MBIS ] 1 # default = off end 

The convergence threshold for the MBIS charges is set to 10<sup>_−_6</sup> . However, it can be changed via the tag MBIS_CHARGETHRESH in the %method block: 

%method MBIS_CHARGETHRESH 0.0001 end 

### **MBIS Quantities** 

ORCA can also print the following MBIS-related quantities: 

1. atomic dipole moments, 

2. atomic quadrupole moments, 

3. atomic octupole moments, and 

<!-- Start of picture text -->
3<br>4. third radial moment of the MBIS density ⟨r 3 ⟩A = ρA ( ⃗r ) d⃗r .<br>� � � �� ⃗r −⃗RA ��� �<br><!-- End of picture text -->

The printing of these properties is controlled by the MBIS_LARGEPRINT in the %method block: 

%method MBIS_LARGEPRINT true # default = false end 

If this option is activated, an extra iteration is performed after reaching the convergence threshold for the charges. 

The origin for the calculation of the atomic dipole, quadrupole and octupole moments is the center of each atom (default). The user can also define a global origin (independent of the atom) through the MBIS_ORIGIN_MULT keyword in the %method block: 

%method MBIS_ORIGIN_MULT CenterOfCoords # origin of coordinate system (0,0,0) CenterOfMass # center of mass CenterOfNucCharge # center of nuclear charge CenterXYZ # arbitrary position, set coordinates # with MBIS_ORIMULT_XYZ MBIS_ORIMULT_XYZ x,y,z # set the coordinates, otherwise 0,0,0 (unit: Angstrom) end 

### **Example** 

If we request the MBIS charges for a HF calculation at the cc-pVDZ level of a chloroform molecule: 

!HF cc-pVDZ TightSCF MBIS * xyz 0 1 C -0.00000997794639 -0.00091664148112 0.45499807439812 H 0.00000069467312 0.00031189002174 1.53703126401237 Cl 0.00003188789531 1.69433732001280 -0.08420513240263 Cl 1.46635420502892 -0.84684178730039 -0.08421103795485 Cl -1.46637680965097 -0.84689178125304 -0.08420916805301 * 

ORCA prints the following information at the end of the output file: 

MBIS ANALYSIS -----------------Convergence threshold (charges) ... 1.000e-06 Number of iterations ... 46 Total integrated alpha density ... 29.000001385 Total integrated beta density ... 29.000001385 

|ATO|M|CHARGE|POPULATION|SPIN|
|---|---|---|---|---|
|0|C|0.208633|5.791367|0.000000|
|1|H|0.169417|0.830583|0.000000|
|2|Cl|-0.126877|17.126877|0.000000|
|3|Cl|-0.125586|17.125586|0.000000|
|4|Cl|-0.125590|17.125590|0.000000|
|TOT|AL|-0.000003|58.000003|0.000000|
|MBIS|VA|LENCE-SHELL|DATA:||
|ATO|M|POPULATION|WIDTH(A.U.)||
|0|C|4.122213|0.508675||
|1|H|0.830583|0.358785||
|2|Cl|8.532439|0.524031||
|3|Cl|8.531380|0.523959||
|4|Cl|8.531381|0.523959||

The second block corresponds to the valence Slater function, which is caracterized by its population _NA,v_ and width _σA,v_ . 

## **5.1.8 CHELPG Charges** 

Atomic charges can also be calculated using the CHarges from ELectrostatic Potentials using a Grid-based (CHELPG) method according to Breneman and Wiberg.[661] In this approach, the atomic charges are fitted to reproduce the electrostatic potential on a regular grid around the molecule, while constraining the sum of all atomic charges to the molecule’s total charge. An additional constraint can be added, so the CHELPG charges also reproduce the total dipole moment of the molecule. 

### **Basic Usage** 

In ORCA the CHELPG charges can be (i) requested within a calculation, or (ii) calculated via the standalone _orca_chelpg_ utility. To follow path (i) one has to add the !CHELPG simple input keyword to the input file. 

! CHELPG 

Further settings can be controlled via the %chelpg block. 

%chelpg GRID 0.3 # Spacing of the regular grid in Angstroems RMAX 2.8 # Maximum distance of all atoms to any gridpoint in Angstroems VDWRADII COSMO # VDW Radii of Atoms, COSMO default BW # Breneman, Wiberg radii DIPOLE FALSE # If true, then the charges also reproduce the total dipole moment end 

By default the program uses the COSMO VDW radii for the exclusion of gridpoints near the nuclei, as these are defined for all atoms. The BW radii are similar, but only defined for very few atom types. 

The charges may exhibit some dependence on the molecule’s orientation in space, or some artificial variations in symmetric molecules. These effects can be minimized by increasing the CHELPG grid size, either by setting the GRID parameter in the %chelpg block, or by using the !CHELPG(LARGE) simple input keyword. 

! CHELPG(LARGE) 

If one wants that the calculated CHELPG charges reproduce the total dipole moment of the molecule, as well as the electrostatic potential, then the following tag has to be added to the %chelpg block: 

%chelpg DIPOLE TRUE # The default is set to FALSE end 

In particular, the constraint affects the _x_ , _y_ , _z_ components of the total dipole moment, so they reproduce the exact three components of the total dipole moment calculated via one-electron integrals. 

## **5.1.9 RESP Charges** 

ORCA also features the possibility of calculating the so-called RESP charges [662], which are essentially CHELPG charges with some restraint to avoid over fitting. These can be invoked with the defaults by simply using !RESP on the main input. 

These RESP charges can have two types of penalty function: quadratic or hyperbolic (default), as described on the original paper. These require up to two penalty values, which are by default given by _a_ = 0 _._ 0005 and _b_ = 0 _._ 1. 

These values can be changed inside the %CHELPG block by using: 

%chelpg RESPWA 0.01 # for the a value RESPWB 0.002 # for the b value end 

and the penalty function can be chosen with: 

%chelpg RESPPENALTY QUADRATIC # default is HYPREBOLIC end 

Also, if needed, the individual values for the _a_ parameters and reference charges _q_ 0 can be given via a special file with: 

%chelpg RESPWFILE "wfilename" # these will define the weights (or a parameters) # for each atom RESPQREFFILE "qfilename" # these might define reference charges different # from zero end 

The format for both these files is similar to a .xyz file, where the first line has the number of atoms, the second line is just a comment, and every subsequent line contains a single number which is either the weights or the reference charges per atom. They can not be given on a single file, there must be two different ones. 

### ℹ **Note** 

The results from the RESP files obtained here are **not** necessarily the same one would get from other software. Two main reasons are: the grids are not the same and some other software use a multilevel approach, first starting with a certain value for the weights and then switching to a different value, which is not the case here. 

## **5.1.10 Local Spin Analysis** 

It is common practice in chemistry to think about the interaction of open-shell systems in terms of local spin states. For example, in dimeric or oligomeric transition metal clusters, the ‘exchange coupling’ between open shell ions that exist locally in high-spin states is extensively studied. Diradicals would be typical systems in organic chemistry that show this phenomenon. In quantum mechanics, however, the total spin is not a local property, but instead a property of the system as a whole. The total spin squared, _S_<sup>2</sup> , and its projection onto the z-axis, _Sz_ , commute with the nonrelativistic Hamiltonian and hence, the eigenfunctions of the non-relativistic Hamiltonian can be classified according to good quantum numbers _S_ and _M_ according to: 

<!-- Start of picture text -->
S 2 �� Ψ SM � =  S ( S  + 1) ��Ψ SM �<br>Sz ��Ψ SM � =  M ��Ψ SM �<br><!-- End of picture text -->

where ��Ψ _SM_ � is an exact eigenfunction of the non-relativistic Hamiltonian or an approximation to it that conserves the total spin as a good quantum number. The total spin itself is given by the sum over the individual electron spins as: 

<!-- Start of picture text -->
S  = � s ( i )<br>i<br><!-- End of picture text -->

And hence, 

<!-- Start of picture text -->
S 2 = � i,j s ( i ) s ( j )<br><!-- End of picture text -->

is a two-electron property of the system. It is obviously not trivial to relate the chemically very meaningful concept of local spin to a rigorous quantum mechanical treatment. While there are various proposals of how to deal with this problem, we follow here a proposal of Clark and Davidson[663]. The following equations are implemented in the SCF and CASSCF modules of Orca. 

Clark and Davidson define fragment projection operators with the property: 

<!-- Start of picture text -->
PAPB =  δABPA<br><!-- End of picture text -->

and: 

<!-- Start of picture text -->
� PA = 1<br>A<br><!-- End of picture text -->

Then using this identity: 

<!-- Start of picture text -->
S  = � � s ( i ) PA ( i )<br>i A<br>S  = � � s ( i ) PA ( i )<br>A i<br>=<br>� S A ( i )<br>A<br><!-- End of picture text -->

they show that the local spin operators obey the standard relations for spin operators: 

<!-- Start of picture text -->
S A =  S † A<br><!-- End of picture text -->

<!-- Start of picture text -->
S A ×  S A =  ih ¯ S A<br><!-- End of picture text -->

Hence 

<!-- Start of picture text -->
S 2 = � � S A S B<br>A B<br><!-- End of picture text -->

But then importantly: 

<!-- Start of picture text -->
S A S B = � � s ( i ) s ( j ) PA ( i ) PB ( j )<br>i j<br>= 3 4 δAB � PA ( i ) + � � s ( i ) s ( j ) {PA ( i ) PB ( j ) +  PA ( j ) PB ( i ) }<br>A i j>i<br>With the first- and second-order density matrix:<br>γ ( x ,  x ′ ) =  N Ψ( x ,  x 2 , ...,  x N )Ψ ∗ ( x ′ ,  x 2 , ...,  x N ) d x 2 ...d x N<br>�<br>Γ( x 1 ,  x ′ 1 ;  x 2 ,  x ′ 2 ) = Ψ( x 1 ,  x 2 , ...,  x N )Ψ ∗ ( x ′ 1 ,  x ′ 2 , ...,  x N ) d x 3 ...d x N<br>2<br>� N ��<br><!-- End of picture text -->

With the first- and second-order density matrix: 

<!-- Start of picture text -->
(with � N 2 � = 1 2 N ( N − 1)). Then:<br>⟨ S A S B⟩ = 3 4 δABtr ( γPA ) + 2 tr ( PA (1) PB (2) s (1) s (2)Γ(1 ,  1; 2 ,  2))<br><!-- End of picture text -->

In terms of the number of electrons on site ‘A’and the expectation value of _Sz_<sup>_A_</sup> 

_z_ 

<!-- Start of picture text -->
� Sz A � = 1 2 tr ( γα−βPA )<br>� N A � =  tr ( γ α + β PA )<br><!-- End of picture text -->

in terms of molecular orbitals: 

<!-- Start of picture text -->
� Sz A � = 1 2 � γpq α−β ⟨p|PA|q⟩<br>p,q<br>=<br>� N A � � γpq α + β ⟨p|PA|q⟩<br>p,q<br><!-- End of picture text -->

McWeeny and Kutzelnigg[664] show that for the expectation value of s(1)s(2), the relevant irreducible part of the two-body density can be expressed in terms of the spinless density matrix of second order: 

<!-- Start of picture text -->
R 0 (0)(1 ,  1 ′ ; 2 ,  2 ′ ) =  − 1 3 Γ(1 ,  1 ′ ; 2 ,  2 ′ )  − 2 3 Γ(2 ,  1 ′ ; 1 ,  2 ′ )<br>=  − 1 3 � Γ pq rs p (1) q (1 ′ ) r (2) s (2 ′ ) + 2Γ pq rs p (2) q (1 ′ ) r (1) s (2 ′ )<br>pqrs<br>=  − 3 1 � (Γ pq rs + 2Γ rq ps ) p (1) q (1 ′ ) r (2) s (2 ′ )<br>pqrs<br><!-- End of picture text -->

with a normalization factor of<sup><u>3</u></sup> 4<sup>after spin integration.Hence using this:</sup> 

_⟨_ **S** _A_ **S** _B⟩_ =<sup><u>3</u></sup> 4<sup>_δABtr_(</sup><sup>_γPA_) +</sup><sup><u>6</u></sup> 4<sup>_tr_(</sup><sup>_PA_(1)</sup><sup>_PB_(2)</sup><sup>_R_</sup> 0<sup>(0)(1</sup><sup>_,_1; 2</sup><sup>_,_2))</sup> 

And then performing the integral: 

<!-- Start of picture text -->
⟨ S A S B⟩ = 4 3 δABtr ( γPA )  − 64 13 � (Γ pq rs + 2Γ rq ps ) P pq  A P rs  B<br>����<br>pqrs<br>1<br>2<br><!-- End of picture text -->

This is the final and perhaps most compact equation. The projection operator can be defined in very many different ways. The easiest is to Löwdin orthogonalize the basis set: 

<!-- Start of picture text -->
�� µLA � = � �� νA � Sµν − 1/2<br>ν A<br><!-- End of picture text -->

where _L_ denotes the Löwdin basis. This means that molecular orbitals are expressed in the orthogonal basis as: 

<!-- Start of picture text -->
c L =  S +1/2 c<br><!-- End of picture text -->

and the density as: 

<!-- Start of picture text -->
P L =  S +1/2 PS +1/2<br><!-- End of picture text -->

The fragment projector is defined as: 

<!-- Start of picture text -->
PA = � |µL⟩⟨µL|<br>µL∈A<br><!-- End of picture text -->

Clark and Davidson suggest a slightly more elaborate projector in which first, the intra-fragment overlap is eliminated. This happens with a matrix U that for two fragments takes form: 

<!-- Start of picture text -->
U  = S − A 1/2 0<br>� 0 S − B 1/2 �<br><!-- End of picture text -->

where is the block of basis functions belonging to fragment A. Likewise: 

<!-- Start of picture text -->
S +1/2 A 0<br> <br>U − 1 =  0 S +1/2 B <br><!-- End of picture text -->

Then the ‘pre-overlap’is: 

### **S** = **U**<sup>_†_</sup> **SU** 

This contains the unit matrix in the intra-fragment blocks and non-zero elements elsewhere. This overlap matrix is the finally orthogonalized to obtain the globally orthogonal Löwdin basis. We finally transform the MO coefficients by the following transformation: 

<!-- Start of picture text -->
c L =  S +1/2 U − 1 c<br><!-- End of picture text -->

For the projectors, operating with the two MOs i and j gives: 

<!-- Start of picture text -->
⟨i|PA|j⟩ = � � � κ B L |µ L A �� µ A L |τ C L � c L κi cL τj<br>µL∈A κ B L τ C L<br>=<br>� � δABδACδκµδτµcκi L cL τj<br>µL∈A κ B L τ C L<br>= � c L µi cL µj<br>µL∈A<br><!-- End of picture text -->

Herrmann et al.[665] give the correct expression of the expectation values for a single spin-unrestricted determinant 

<!-- Start of picture text -->
⟨ S A S B⟩ = 3 4 δAB Pii A + � P ¯ i A ¯ i<br>�� i ¯ i �<br> <br>+ 1 4 � Pii AP B jj + � P ¯ i A ¯ i P ¯  B j ¯ j − � Pij AP ij  B − � P ¯ i A ¯ j P ¯  B i ¯ j − � P ¯ i A ¯ i P B jj − � Pii AP ¯  B j ¯ j <br> ij ¯ i ¯ j ij ¯ i ¯ j ¯ ij i ¯ j <br>− � Pi A ¯ j P B i ¯ j<br>i ¯ j<br><!-- End of picture text -->

Which is used in the Orca implementation. 

The use of the Local spin-implementation is very easy. All that is required is to divide the molecule into _fragments_ . The rest happens automatically. For example, let us consider two nitrogen atoms at the dissociation limit. While the total spin state is S=0, the two nitrogen atoms local exist in high-spin states (S=3/2). Consider the following test job: 

! HF def2-SVP UHF TightSCF PModel %scf brokensym 3,3 end * xyz 0 1 N(1) 0 0 0 N(2) 0 0 1094 * 

and the output: 

------------------LOCAL SPIN ANALYSIS (Loewdin* projector) ------------------(1) A.E. Clark; E.R. Davison J. Chem. Phys. (2001), 115(16), pp 7382-7392 (2) C. Herrmann, M. Reiher, B.A. Hess J. Chem. Phys. (2005) 122, art 034102-1 Number of fragments = 2 Number of basis functions = 28 Number of atoms = 2 

... Fragment AO indices were mapped ... intra-fragment orthogonalization completed ... Global Loewdin orthogonalizer constructed ... Loewdin orthogonalized occupied orbitals constructed <SA*SB> 1 2 ---------------------------------1 : 3.7568 2 : -2.2500 3.7568 <SzA> Seff(A) -------------------------1 : 1.5000 1.5017 2 : -1.5000 1.5017 

thus perfectly corresponding to the expectations. The same can be done at the CASSCF level: 

! HF def2-SVP UHF TightSCF PModel %casscf nel 6 norb 6 nroots 1 end * xyz 0 1 N(1) 0 0 0 N(2) 0 0 1094 * 

With the result: 

<SA*SB> 1 2 ---------------------------------1 : 3.7500 2 : -3.7500 3.7500 <SzA>* Seff(A) -------------------------1 : n.a. 1.5000 2 : n.a. 1.5000 

* = for a singlet state all <SzA> values are zero by definition 

Thus, cleanly confirming the expectations. In addition, if nroots > 1, the printing will contain the state-specific analysis of all roots. 

As a less trivial example, consider a typical Fe(III) antiferromatically coupled transition metal dimer. An appropriate input may be: 

! PBE def2-SV(P) TightSCF KDIIS SOSCF PModel %scf brokensym 5,5 end * xyz -2 1 Fe(1) -1.93818 0.53739 -0.00010 Fe(2) 1.06735 0.47031 0.00029 S(3) -0.38935 2.59862 -0.00983 S(3) -0.48170 -1.59050 0.01091 

|S(1)|2.68798|0.43924|1.99710|
|---|---|---|---|
|S(1)|2.68692|0.42704|-1.99712|
|S(2)|-3.55594|0.56407|-1.99889|
|S(2)|-3.55850|0.58107|1.99646|
|H(1)|3.91984|0.39462|1.47608|
|H(1)|3.91940|0.39536|-1.47662|
|H(2)|-4.78410|0.69179|-1.48280|
|H(2)<br>*|-4.78991|0.49249|1.47983|

Where one of the bridging sulfurs was assigned to each site respectively. 

|<SA*S<br>------|B><br>-----|1<br>------------|2<br>--------------|3<br>----------|
|---|---|---|---|---|
|1|:|7.3346|||
|2|:|-4.5300|7.3349||
|3|:|-0.7229|-0.7230|1.9403|
|1|---<br>:|<SzA><br>------------<br>1.7561|Seff(A)<br>-----------<br>2.2540||
|2|:|-1.7562|2.2541||
|3|:|0.0001|0.9800||

The output from this calculation shows the expected results, with the local site spins being close to their ideal value 2.5 which would hold for a high-spin Fe(III) ion. 

## **5.1.11 Population Analysis of UNOs** 

Population analyses for _UHF natural Orbitals_ can be requested via the respective print options in the %output block: 

%output 

Print[ P_UNO_OccNum ] = 1; # Occupation numbers Print[ P_UNO_AtPopMO_M ] = 0; # Mulliken atom pop. per UNO Print[ P_UNO_OrbPopMO_M] = 0; # Mulliken orbital pop. per UNO Print[ P_UNO_ReducedOrbPopMO_M] = 0; # Mulliken reduced orbital pop. per UNO Print[ P_UNO_AtPopMO_L ] = 0; # Loewdin atom pop. per UNO Print[ P_UNO_OrbPopMO_L] = 0; # Loewdin orbital pop. per UNO Print[ P_UNO_ReducedOrbPopMO_L] = 0; # Loewdin reduced orbital pop. per UNO end 

## **5.1.12 Keywords** 

A collection of useful keywords in the context of population analyses is given in Table 5.1, Table 5.2, Table 5.3, and Table 5.4. 

Table 5.1: Simple input keywords for population analyses. 

|Keyword|Description|
|---|---|
|AllPop|Activates all population analyses|
|NoPop|Deactivates all population analyses|
|ReducedPop|Prints reduced orbital populations per MO|
|NoReducedPop|Deactivates printing of reduced orbital populations|
|Mulliken|Activates_Mulliken_population analysis|
|NoMulliken|Deactivates Mulliken population analysis|
|Loewdin|Activates_Löwdin_population analysis|
|NoLoewdin|Deactivates Löwdin population analysis|
|Mayer|Activates_Mayer_population analysis|
|NoMayer|Deactivates Mayer population analysis|
|NPA|Activates_NPA_. NBO program required|
|NBO|Activates_NPA_and_NBO_analyses. NBO program required|
|NoNBO|Deactivates NBO|
|NoNPA|Deactivates NPA and NBO|
|MBIS|Activates_MBIS_population analysis|
|CHELPG|Requests calculation of_CHELPG_charges|
|CHELPG(LARGE)|Requests calculation of_CHELPG_charges with largegrid|

Table 5.2: %output block input keywords and options for population analyses. 

|Keyword|Option|Description|
|---|---|---|
|Print[ <option> ]|P_Mayer|Print Mayer population analysis (Default = on)|
||P_NatPop|Print Natural population analysis (Default = off)|
||P_NPA|Print Natural population analysis (Default = off)|
||P_Hirshfeld|Print Hirshfeld population analysis (Default = off)|
||P_MBIS|Print MBIS population analysis (Default = off)|
||P_Mulliken|Print Mulliken population analysis (Default = on)|
||P_AtCharges_M|Print Mulliken atomic charges|
||P_OrbCharges_M|Print Mulliken orbital charges|
||P_FragCharges_M|Print Mulliken fragment charges|
||P_FragBondOrder_M|Print Mulliken fragment bond orders|
||P_BondOrder_M|Print Mulliken bond orders|
||P_ReducedOrbPop_M|Print Mulliken reduced orbital charges|
||P_FragPopMO_M|Print Mulliken fragment population for each MO|
||P_FragOvlMO_M|Print Mulliken overlap populations per fragment pair|
||P_AtPopMO_M|Print Mulliken atomic charges in each MO|
||P_OrbPopMO_M|Print Mulliken orbital population for each MO|
||P_ReducedOrbPopMO_M|Print Mulliken reduced orbital population for each MO|
||P_Loewdin|Print Loewdin population analysis (Default = on)|
||P_AtCharges_L|Print Loewdin atomic charges|
||P_OrbCharges_L|Print Loewdin orbital charges|
||P_FragCharges_L|Print Loewdin fragment charges|
||P_FragBondOrder_L|Print Loewdin fragment bond orders|
||P_BondOrder_L|Print Loewdin bond orders|
||P_ReducedOrbPop_L|Print Loewdin reduced orbital charges|
||P_FragPopMO_L|Print Loewdin fragment population for each MO|
||P_FragOvlMO_L|Print Loewdin overlap populations per fragment pair|
||P_AtPopMO_L|Print Loewdin atomic charges in each MO|
||P_OrbPopMO_L|Print Loewdin orbital population for each MO|
||P_ReducedOrbPopMO_L|<br>Print Loewdin reduced orbital population for each MO|
||P_Fragments|<br>Print fragment information|
||P_GUESSPOP|Print initial guess populations|
||P_UNO_FragPopMO_M|Print Mulliken fragment population per UNO|
||P_UNO_OrbPopMO_M|Print Mulliken orbitalpop. per UNO|

continues on next page 

Table 5.2 – continued from previous page 

|Keyword|Option|Description|
|---|---|---|
||P_UNO_AtPopMO_M|Print Mulliken atomic charges per UNO|
||P_UNO_ReducedOrbPopM|O_M<br>Print Mulliken reduced orbital pop. per UNO|
||P_UNO_FragPopMO_L|Print Loewdin fragment population per UNO|
||P_UNO_OrbPopMO_L|Print Loewdin orbital pop. per UNO|
||P_UNO_AtPopMO_L|Print Loewdin atomic charges per UNO|
||P_UNO_ReducedOrbPopM|O_L<br>Print Loewdin reduced orbital pop. per UNO|
||P_UNO_OccNum|Print occupation numbersper UNO|

Table 5.3: %method block input keywords and options for population analyses. 

|Keyword|Option|Description|
|---|---|---|
|LOEWDIN_BONDORDERTHRESH|<real>|Sets printing threshold for Löwdin bond orders (default = 0.05)|
|MAYER_BONDORDERTHRESH|<real>|Sets printing threshold for Mayer bond orders (default = 0.1)<br>|
|MBIS_CHARGETHRESH|<real>|Sets convergence threshold for MBIS charges (default =10<sup>_−_6</sup>)|
|MBIS_LARGEPRINT|true/false|Activate printing of_MBIS Quantities_(default = false)|
|MBIS_ORIGIN_MULT|CenterOfCoords|Sets origin for MBIS properties to center of coordinate system (0,0,0)|
||CenterOfMass|Sets origin for MBIS properties to center of mass|
||CenterOfNucCharge|Sets origin for MBIS properties to center of nuclear charge|
||CenterXYZ|Sets origin for MBIS properties to arbitrary position, set coordinates with<br>MBIS_ORIMULT_XYZ|
||CenterOfEachAtom|Sets origin for MBIS properties to center of each atom (default)|
|MBIS_ORIMULT_XYZ|<x,y,z>|Set the coordinates, otherwise 0,0,0 (unit: Angstrom)|

Table 5.4: %chelpg block input keywords and options for CHELPG charges. 

|Keyword|Option|Description|
|---|---|---|
|GRID|<real>|Spacing of the regular grid in Å(default = 0.3)<br>|
|RMAX|<real>|Maximum distance of all atoms to any gridpoint in Å(default = 2.8)|
|VDWRADII|COSMO|Activates usage of COSMO VdW radii of Atoms (default)|
||BW|Activates usage of Breneman, Wiberg radii|
|DIPOLE|false/true|If true, the charges also reproduce the total dipole moment (default =false)|


