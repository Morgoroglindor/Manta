# **9.4 Property File** 

One of the files that ORCA produces, during a calculation, is the _property file_ . The name of the file is basename. property.txt, where basename is the basename of the input file. 

The property file has mainly two usages in ORCA. The first usage is to work as basis for the _Compound_ scripting language. _Compound_ reads all its information concerning properties through the property file and not through parsing of the ORCA output. The second usage of the property file is to make it easier for other programs, or potential GUIs, to create interfaces with ORCA. 

The advantage of the property file compared to the normal ORCA output is that it’s syntax is well defined and so it is easier to parse it. It can also be converted to JSON format as shown below. 

Writing to the property file is enabled by default for most calculations. It can be disabled via !NoPropFile or toggled on/off in the %output block: 

%output PropFile false # default: true end 

### � **Caution** 

Since the whole file is read and re-written multiple times for each single point calculation, optimizations of systems with a few thousand atoms can incur a few milliseconds of stacking I/O overhead, per optimization cycle (i.e., a few seconds per cycle after several hundred steps). Thus, it is recommended to disable the property file for such calculations and this is done by default for GOAT, MD-L-Opt, MM, or GFN-FF chosen in the simple input. 

## **9.4.1 TXT Format** 

After any ORCA calculation a property file is created with the extension .property.txt. The file is a text file and one can read it and edit it with any available text editor. Below we will analyze the syntax of the file. 

The file always starts with the following three lines: 

************************************************* ******************* ORCA 6.1.x ****************** ************************************************* 

where, obviously the version of ORCA changes (it is also stored in Calculation_Status -> version). 

Then, the file consists of a list of properties. Each property starts with the symbol $ followed by the name of the property and ends with the symbol $ followed by End. 

For example: 

$SCF_Nuc_Gradient &GeometryIndex 1 &NAtoms [&Type "Integer"] 2 &gradNorm [&Type "Double"] 7.6940943132805237e-02 &grad [&Type "ArrayOfDoubles", &Dim (6,1)] 0 0 6.7009699964043727e-10 1 -1.3755030800675890e-10 2 5.4405462640094826e-02 3 -6.7009699282161039e-10 4 1.3755031156980307e-10 5 -5.4405462640095381e-02 &Method [&Type "String"] "SCF" &Level [&Type "String"] "Relaxed density" &Mult [&Type "Integer"] 1 

&State [&Type "Integer"] 0 &Irrep [&Type "Integer"] 0 $End 

Each property consists of _components_ . Each component starts with the symbol & and has no ending symbol. 

For example: 

&gradNorm [&Type "Double"] 

7.6940943132805237e-02 

The first component in every property is GeometryIndex, which shows the geometry to which the current property belongs. For example: 

&GeometryIndex 1 

Note that geometry indices start from 1. 

The remaining components have the following syntax: 

- First the start of component symbol &. 

- Then follows the name of the component. 

- Then a bracket opens with various bracket information about the component. For details on the syntax of the bracket information please check _Bracket Information_ . 

After the bracket there are different options. 

If the type is String then a string is expected starting with quotation marks. For example: 

&Method [&Type "String"] "SCF" 

If the type is Double or Integer then a number of the appropriate type is expected. For example: 

&NAtoms [&Type "Integer"] 2 "Number of atoms" 

As in the example above, a component description or comment in quotation marks may be optionally present after the value in the same line as the component name. Note that for Array components, the comment actually comes _before_ the data. 

Finally, if the type is a kind of Array then, after the optional comment, an array is written starting from the next line. Arrays are written in blocks of up to 8 whitespace-sparated columns. Each block starts with a line with column indices (starting from 0). The second line in a block is reserved but currently ignored. The next lines start with the row index and continue with the data for the respective row/columns. For example: 

&dipoleTotal [&Type "ArrayOfDoubles", &Dim (3,1)] "Total" 0 0 -5.1716015643064861e-01 1 5.1774970936823518e-02 2 7.8324050140722279e-01 

Note that Complex scalars are printed as two consecutive values for the real and imaginary part (before the optional comment), whereas for ArrayOfComplex the real part of the whole array is printed first, followed by the imaginary part. 

### **Bracket Information** 

Bracket information is a list of entries separated with ‘,’. The first and most important bracket entry is the Type, which can be one of the following: 

- Double 

- Integer 

- Boolean 

- Complex 

- String 

- ArrayOfDoubles 

- ArrayOfIntegers 

- ArrayOfBooleans 

- ArrayOfComplex 

- Coordinates 

For example: 

&NAtoms [&Type "Integer"] 2 

Then, in case the Type is a kind of array, the bracket must contain the dimensions of the array, using the Dim entry. Note that all arrays are 2-dimensional! For example: 

&ATNO [&Type "ArrayOfIntegers", &Dim (2,1)] 

Optionally, Units may also be given, if the value is not in a.u. For example: 

&dipoleMagnitude [&Type "Double", &Units "Debye"] 9.4000050960598935e-01 

## **9.4.2 JSON Format** 

The property file can be also produced in a JSON format. Internally this happens through transformation of the txt format to JSON format. There are two ways to create a JSON property file. 

The first way is through the normal ORCA input using the JSONPropFile keyword. 

%Output JSONPropFile True End 

this will create a basename.property.txt and in addition a basename.property.json file. 

The second way is through the _orca_2json command_ . For this, one first has to run a normal ORCA input, that will create a basename.property.txt file, and then convert it to basename.property.json using the command: 

orca_2json basename -property 

The file is structured as follows: 

{ "<GlobalPropertyName>": { "<ComponentName>": <value>, <More components> }, <More global properties> "Geometries": [ { "Geometry": { "Coordinates": { "Cartesians": [ [ "<Symbol>", <X>, <Y>, <Z> 

(continued from previous page) ], <More atoms> ], "Type": "Cartesians", "Units": "a.u." }, "NAtoms": <value>, <More components> }, "<PropertyName>": { "<ComponentName>": <value>, <More components> }, <More properties for this geometry> }, <More geometries> ] } 

The “global”, i.e. geometry-independent properties are: Calculation_Status, Calculation_Info, and Calculation_Timings. 

Most component data types are directly converted to the corresponding JSON types. All Array components are stored as two-dimensional using nested lists (even if one dimension is of length 1). Complex and ArrayOfComplex values are stored as separate real and imaginary parts: 

"ComplexComponentName": { "re": <real part>, "im": <imaginary part> }, "ComplexArrayComponentName": { "re": [ [<r11>, <r12>, <...>], [<r21>, <r22>, <...>], <...> ], "im": [ [<i11>, <i12>, <...>], [<i21>, <i22>, <...>], <...> ] } 

## **9.4.3 List of Available Properties** 

Table 9.3: List of available properties 

|Property<sup>1</sup>|M<sup>2</sup><br>Component<br>T<sup>3</sup><br>O<sup>4</sup><br>L<sup>5</sup>|Descrip|tion<br>Units<br>continues on next page|
|---|---|---|---|

|Table 9.3 – continued frompreviou|spage|||
|---|---|---|---|
|AutoCI_Energies[Energy]<br>Y<br>numOfEl<br>numOfCorrEl|I<br>I|N<br>N|N<br>N|
|numOfAlphaCorrEl|I|Y|N|
|numOfBetaCorrEl|I|Y|N|
|refEnergy|AD|N|N<br>Reference energy for<br>each state|
|corrEnergy|AD|N|N<br>Total correlation energy|
||||<br>for each state|
|Method|S|N|N|
|totalEnergy<br>|AD<br>|N<br>|N<br>Total energy of each state<br><br>|
|Mult|AI|Y|N<br>Multiplicity of each state<br>|
|Irrep|AI|Y|N<br>Irreducible representa-<br>tion of each state|
|RelCorr|S|Y|<br>N<br>Relativistic correction|
||I|Y|(SOC and/or SSC)<br><br>b f lilii|
|NBlocks|||N<br>Numer o mutpcty<br>blocks|
|NRoots|AI|Y|N<br>Number of roots in each<br>|
|NTotalRoots|I|Y|block<br>N<br>Total number of roots|
|Block|AI|Y|N<br>Block index of each state|
|Root|AI|Y|N<br>Root index within the<br>block|
|FollowIRoot|I|Y|N<br>Index of the followed<br>|
|AvgMult|AD|Y|root<br>N<br>Average multiplicity of|
||||<br>each<br>SO-/SS-coupled<br>state|
|S2|AD|Y|N<br><S**2> expectation|
||||<br>value, ideal: (Mult-|
|<br>Y<br>|D|N|1)*(Mult+1)/4<br>N<br>|
|AutoCI_Dipole_Moment[Dipole_Moment]<br><br>dipoleMagnitude<br>dipoleElecContrib|AD|N|a.u.<br>N<br>Electronic contribution|
|dipoleNucContrib|AD|N|N<br>Nuclear contribution|
|dipoleTotal<br>doAtomicDipole|AD<br>B|N<br>N|N<br>Total<br>N|
|atomicDipole|AD|Y|N<br>Atomic dipoles (NAtoms|
||||<br>* X,Y,Z)|
|Method<br>Level<br>|S<br>S<br>|N<br>N<br>|N<br>N<br>|
|Mult<br>State|I<br>I|N<br>N|N<br>N|
||I|N|N|
|Irrep<br>EFG_Tensor<br>Y<br>numOfNucs|I|N|N<br>Number of active nuclei|
|Method<br>Level|S<br>S|N<br>N|N<br>N|
|Mult<br>State|I<br>I|N<br>N|N<br>N|
|Irrep|I|N|N|
|NUC|I|N|Y<br>Index of the nuclei|
|Elems|I|N|Y<br>Atomic number of the<br>nuclei|
|Isotope|D<br>|N<br>|Y<br>Atomic mass<br><br>|
|I|D|N|Y<br>Spin of the nuclei|
|QFAC|D|N|Y<br>Prefactor|
|V|AD<br>|N<br>|Y<br>Raw tensor<br><br>|
|VEigenvalues|AD|N|Y<br>Eigenvalues|
|orientation<br>VI|AD<br>D|N<br>N|Y<br>Eigenvectors<br>Y|
|so<br>AutoCI_Polarizability<br>Y<br>isotropicPolar|D|N|N|
|[Polarizability]<br>rawCartesian|AD|N|N<br>a.u|
|diagonalizedTensor<br>orientation|AD<br>AD|N<br>N|N<br>N|
|doAtomicPolar|B|N|N|
|atomicPolarIso|AD|Y|N<br>Atomic istotropic polar-|
||S|N|izabilities<br>N|
|Method<br>||||
|Level|S|N|N|
|Mult<br>|I<br>I|N<br>N|N<br>N|
|State<br>Irrep|I|N|N|

continues on next page 

Table 9.3 – continued from previous page 

|AutoCI_Quadrupole_Moment<br>|Y|isotropicQuadMoment<br>|D<br>|N<br>|N<br>a.u.<br><br>li ii|
|---|---|---|---|---|---|
|[Quadrupole_Moment]||quadElecContrib|AD|N|N<br>Eectronc contrbuton.<br>Order:<br>XX, YY, ZZ,<br>XY, XZ, YZ|
|||quadNucContrib|AD|N|N<br>Nuclear contribution.<br>|
||||||Order: XX, YY, ZZ,<br>XY, XZ, YZ|
|||quadTotal|AD|N|N<br>Total. Order: XX, YY,|
||||||ZZ, XY, XZ, YZ|
|||quadDiagonalized|AD<br>|N<br>|N<br>The diagonalized tensor<br>a.u.<br>|
|||doAtomicQuad|B|N|N|
|||atomicQuad|AD|Y|N<br>Atomic<br>quadrupoles<br>|
||||||(NAtoms * XX, YY, ZZ,<br>|
||||||XY, XZ, YZ)|
|||Method|S|N|N|
|||Level|S|N|N|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep|I|N|N|
|AutoCI_A_Tensor[A_Tensor]|Y|numOfNucs|I|N|N<br>Number of active nuclei|
|||Method|S|N|N|
|||Level|S<br>|N<br>|N<br>|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep|I|N|N|
|||NUC|I|N|Y<br>Index of the nuclei|
|||Elem|I|N|Y<br>Atomic number of the|
||||||nuclei|
|||Isotope|D|N|Y<br>Atomic mass|
|||I|D|N|Y<br>Spin of the nuclei|
|||PFAC|D|N|Y<br>Prefactor PFAC=alpha**2**|
||||||*** ge * gN * be * bN (in**<br>|
||||||**MHz.au**3)|
|||ARaw|AD|N|Y<br>Raw tensor|
|||AEigenvalues|AD|N|Y<br>Eigenvalues|
|||orientation|AD|N|Y<br>Eigenvectors|
|AUTOCI_Chemical_Shift|Y|AIso<br>numOfNucs|D<br>I|N<br>N|Y<br>N|
|[Chemical_Shift]||Method|S|N|N|
|||Level|S|N|N|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep|I<br>|N<br>|N<br><br>|
|||NUC|I|N|Y<br>Index of the nuclei|
|||Elems|I|N|Y<br>Atomic number of the<br>|
||||||nuclei|
|||SDSO|AD|N|Y<br>Diamagnetic contribu-<br>tion|
|||SPSO|AD|N|Y<br>Paramagnetic contribu-|
||||||tion<br><br>|
|||STot|AD|N|Y<br>Total tensor|
|||orientation|AD|N|Y<br>Eigenvectors|
|||sTotEigen|AD|N|Y<br>Eigenvalues|
|||siso|D|N|Y|
|||saniso|D|N|Y|
|AutoCI_D_Tensor[D_Tensor]|Y|d_raw|AD|N|N|
|||d_eigenvalues|AD|N|N|
|||d_eigenvectors|AD<br>|N<br>|N<br>|
|||D|D|N|N|
|||E|D<br>|N<br>|N<br>|
|||Method|S|N|N|
|||Level|S<br>|N<br>|N<br>|
|||Mult<br>|I<br>I|N<br>N|N<br>N|
|||State<br>Irrep|I|N|N|

continues on next page 

||Table 9|.3 – continued frompreviou|spage||||
|---|---|---|---|---|---|---|
|AutoCI_G_Tensor[G_Tensor]|Y|g_matrix|AD|N|N||
|||g_elec|D|N|N|The free electron g-value<br>contribution|
|||g_RMC|D|N|N|The reduced mass cor-<br>|
|||||||rection|
|||g_DSO|AD|N|N||
|||g_PSO|AD|N|N||
|||g_Tot|AD|N|N||
|||g_iso|D|N|N||
|||Delta_g|AD|N|N||
|||Delta_g_iso|D|N|N||
|||orientation|AD|N|N||
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult|I|N|N||
|||State|I|N|N||
|||Irrep|I|N|N||
|AutoCI_Spin_Spin_Coupling|Y|numOfNucPairs|I|N|N|Number of nuclei pairs to|
|[Spin_Spin_Coupling]||||||calculate|
|||numOfNucPairsDSO|I|N|N|number of nuclear pairs<br>to calculate DSO|
|||numOfNucPairsPSO|I|N|N|number of nuclear pairs<br>to calculate PSO|
|||numOfNucPairsFC|I|N|N|number of nuclear pairs<br>to calculate FC|
|||numOfNucPairsSD|I|N|N|number of nuclear pairs<br>to calculate SD|
|||numOfNucPairsSD_FC|I|N|N|number of nuclear pairs<br>to calculate SD/FC|
|||pairsInfo|AI|N|N|Pairs Info: Col1->Index|
|||||||of<br>A.<br>Col2->Atom.|
|||||||Num. of A. Col3->Index|
|||||||of<br>B.<br>Col4->Atom.|
|||||||Num. of B.|
|||pairsDistances|AD|N|N|The distances of each<br>pair|
|||pairsTotalSSCIso|AD|N|N|The Spin-Spin coupling<br>constant for each pair|
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult|I|N|N||
|||State|I|N|N||
|||Irrep|I|N|N||

continues on next page 

Table 9.3 – continued from previous page 

<!-- Start of picture text -->
AutoCI_Absorption_Spectrum Y Method I N N<br>[Absorption_Spectrum] RelCorrection I N N Type of relativistic<br>treatment in QDPT.<br>0->Unknow, 1->None,<br>2->SOC, 3->SSC,<br>4->SOC/SSC<br>DensType I N N Type of density<br>(electron/spin …).<br>0->Unknow, 1-<br>>Electronic, 2->Spin,<br>3->Trans/Electronic,<br>4->Tran/Spin<br>DeriType I N N Type of derivative<br>(w.r.t. to what pertur-<br>bation). 0->Unknown,<br>1->No Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad, 4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad<br>DensLevel I N N // Source of density:<br>relaxed, unrelaxed,<br>… 0->Unknown,<br>1->Linearized, 2-<br>>Unrelaxed, 3->Relaxed<br>Density_name S N N<br>Representation S N N Possible values: Un-<br>known, Length, Velocity<br>PointGroup S N N<br>DoHigherMoments B N N<br>NTrans I N N<br>ExcitationEnergies AD N N<br>States AI N N The initial and Final<br>states. Col1: Initial State<br>Col2: Initial Irrep Col3:<br>Final State Col4: Final<br>Irrep<br>Multiplicities AD N N Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state<br>Temperature D N N<br>continues on next page<br><!-- End of picture text -->

Table 9.3 – continued from previous page 

<!-- Start of picture text -->
AutoCI_ECD_Spectrum [ECD_Spectrum] Y Method I N N<br>RelCorrection I N N Type of relativistic<br>treatment in QDPT.<br>0->Unknow, 1->None,<br>2->SOC, 3->SSC,<br>4->SOC/SSC<br>DensType I N N Type of density<br>(electron/spin …).<br>0->Unknow, 1-<br>>Electronic, 2->Spin,<br>3->Trans/Electronic,<br>4->Tran/Spin<br>DeriType I N N Type of derivative<br>(w.r.t. to what pertur-<br>bation). 0->Unknown,<br>1->No Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad, 4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad<br>DensLevel I N N // Source of density:<br>relaxed, unrelaxed,<br>… 0->Unknown,<br>1->Linearized, 2-<br>>Unrelaxed, 3->Relaxed<br>Density_name S N N<br>Representation S N N Possible values: Un-<br>known, Length, Velocity<br>PointGroup S N N<br>DoHigherMoments B N N<br>NTrans I N N<br>ExcitationEnergies AD N N<br>States AI N N The initial and Final<br>states. Col1: Initial State<br>Col2: Initial Irrep Col3:<br>Final State Col4: Final<br>Irrep<br>Multiplicities AD N N Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state<br>Temperature D N N<br><!-- End of picture text -->

continues on next page 

Table 9.3 – continued from previous page 

|AutoCI_MRCI_Absorption_Spectrum|Y|Method|I|N|N|
|---|---|---|---|---|---|
|[Absorption_Spectrum]||RelCorrection|I<br>|N<br>|N<br>Type<br>of<br>relativistic<br>treatment<br>in<br>QDPT.<br>0->Unknow, 1->None,<br>2->SOC,<br>3->SSC,<br>4->SOC/SSC<br><br><br><br>|
|||DensType|I|N|N<br>Type<br>of<br>density<br>(electron/spin<br>…).<br>0->Unknow,<br>1-|
||||||>Electronic, 2->Spin,<br>3->Trans/Electronic,|
||||||4->Tran/Spin|
|||DeriType|I|N|N<br>Type<br>of<br>derivative<br>(w.r.t. to what pertur-|
||||||bation). 0->Unknown,|
||||||1->No<br>Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad,<br>4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad|
|||DensLevel|I|N|N<br>//<br>Source<br>of<br>density:|
||||||relaxed,<br>unrelaxed,<br>|
||||||…<br>0->Unknown,|
||||||1->Linearized,<br>2-|
||||||>Unrelaxed, 3->Relaxed|
|||Density_name|S|N|N|
|||Representation|S|N|N<br>Possible<br>values:<br>Un-<br>known, Length, Velocity|
|||PointGroup|S<br>|N<br>|N<br>|
|||DoHigherMoments|B<br>|N<br>|N<br>|
|||NTrans|I|N|N|
|||ExcitationEnergies|AD|N|N|
|||States|AI|N|N<br>The<br>initial<br>and<br>Final<br>states. Col1: Initial State|
||||||Col2: Initial Irrep Col3:|
||||||Final State Col4: Final|
||||||Irrep|
|||Multiplicities|AD|N|N<br>Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state|
|||Temperature|D|N|N|
||||||continues on next page|

Table 9.3 – continued from previous page 

|AutoCI_MRCI_ECD_Spectrum<br>[ECDSectrum]|Y|Method<br>RelCorrection|I<br>I|N<br>N|N<br>N|Te<br>of<br>relativistic|
|---|---|---|---|---|---|---|
|_p||||||yp<br><br><br>treatment<br>in<br>QDPT.<br>0->Unknow, 1->None,<br><br>|
|||||||2->SOC,<br>3->SSC,|
|||||||4->SOC/SSC|
|||DensType|I|N|N|Type<br>of<br>density<br>(electron/spin<br>…).|
|||||||0->Unknow,<br>1-<br>|
|||||||>Electronic, 2->Spin,|
|||||||3->Trans/Electronic,|
|||||||4->Tran/Spin|
|||DeriType|I|N|N|Type<br>of<br>derivative<br>(wrttowhatertur-|
|||||||...   p<br>bation). 0->Unknown,|
|||||||1->No<br>Derivative|
|||||||,<br>2->Electric/Dipole,<br>3->Electric/Quad,<br>4-<br>>Mti/Dil|
|||||||agnecpoe,<br>5->Magnetic/Quad|
|||DensLevel|I|N|N|//<br>Source<br>of<br>density:<br><br>|
|||||||relaxed,<br>unrelaxed,|
|||||||…<br>0->Unknown,|
|||||||1->Linearized,<br>2-|
|||||||>Unrelaxed, 3->Relaxed|
|||Density_name|S<br>|N<br>|N<br>||
|||Representation|S|N|N|Possible<br>values:<br>Un-|
|||||||known Length Velocity|
|||PointGroup|S|N|N|, ,|
|||DoHigherMoments<br>|B<br>I|N<br>N|N<br>N||
|||NTrans<br>ExcitationEnergies|AD|N|N||
|||States|AI|N|N|The<br>initial<br>and<br>Final<br>|
|||||||states. Col1: Initial State<br>Col2:InitialIrrepCol3:|
|||||||<br>Final State Col4: Final<br>Irrep|
|||Multiplicities|AD|N|N|Col1: Multiplicity of the|
|||||||initial state Col2: Multi-|
|||Temperature|D|N|N|plicity of the final state|
|CAS_DCD_Energies[Energy]|Y|finalEnergy<br>|D<br>|N<br>|N<br>|Final GS or SA energy|
|||numOfElectrons<br>numOfActiveEl|I<br>I|N<br>N|N<br>N|Number of active elec-<br>trons|
|||numOfActiveOrbs|I|N|N|Number of active orbitals|
|||numOfFCElectrons<br>|I<br>|N<br>|N<br>||
|||Method|S|N|N||
|||totalEnergy|AD|N|N|Total energy of each state|
|||Mult|AI|Y|N|<br>Multiplicity of each state|
|||Irrep|AI|Y|N|Irreducible representa-|
|||||||<br>tion of each state|
|||RelCorr|S|Y|N|<br>Relativistic correction<br>(SOC and/or SSC)|
|||NBlocks|I|Y|N|<br>Number of multiplicity<br>blocks|
|||NRoots|AI|Y|N|Number of roots in each<br>|
|||NTotalRoots|I|Y|N|block<br>Total number of roots|
|||Block|AI|Y|N|<br>Block index of each state|
|||Root|AI|Y|N|Root index within the|
|||||||blk|
|||FollowIRoot|I|Y|N|oc<br>Index of the followed<br>root|
|||AvgMult|AD|Y|N|Average multiplicity of|
|||||||each<br>SO-/SS-coupled<br>|
|||S2|AD|Y|N|state<br><S**2> expectation<br>lidlMl|
|||||||vaue, ea: (ut-<br>1)*(Mult+1)/4|

continues on next page 

Table 9.3 – continued from previous page 

|CAS_MSPT2_Energies[Energy]|Y|finalEnergy<br>numOfElectrons|D<br>I|N<br>N|N<br>N|Final GS or SA energy|
|---|---|---|---|---|---|---|
|||numOfActiveEl|I|N|N|Number of active elec-|
|||||||trons|
|||numOfActiveOrbs|I|N|N|Number of active orbitals|
|||numOfFCElectrons<br>|I<br>|N<br>|N<br>||
|||Method|S<br>|N<br>|N<br>||
|||totalEnergy|AD<br>|N<br>|N<br>|Total energy of each state<br>|
|||Mult|AI|Y|N|Multiplicity of each state|
|||Irrep|AI|Y|N|Irreducible representa-|
|||||||tion of each state|
|||RelCorr|S|Y|N|Relativistic correction|
|||||||(SOC and/or SSC)|
|||NBlocks|I|Y|N|Number of multiplicity|
|||||||blocks|
|||NRoots|AI|Y|N|Number of roots in each|
|||||||block|
|||NTotalRoots|I|Y|N|Total number of roots|
|||Block|AI|Y|N|Block index of each state|
|||Root|AI|Y|N|Root index within the<br>block|
|||FollowIRoot|I|Y|N|Index of the followed|
|||||||root|
|||AvgMult|AD|Y|N|Average multiplicity of<br><br>|
|||||||each<br>SO-/SS-coupled|
|||||||state|
|||S2|AD|Y|N|<S**2> expectation|
|||||||value, ideal: (Mult-|
|||||||1)*(Mult+1)/4|
|CAS_PT2_Energies[Energy]|Y|finalEnergy|D|N|N|Final GS or SA energy|
|||numOfElectrons|I|N|N||
|||numOfActiveEl|I|N|N|Number of active elec-|
|||||||trons|
|||numOfActiveOrbs|I|N|N|Number of active orbitals|
|||numOfFCElectrons|I|N|N||
|||Method|S|N|N||
|||totalEnergy|AD|N|N|Total energy of each state|
|||Mult|AI|Y|N|Multiplicity of each state|
|||Irrep|AI|Y|N|Irreducible representa-<br>tion of each state|
|||RelCorr|S|Y|N|Relativistic correction|
|||||||(SOC and/or SSC)|
|||NBlocks|I|Y|N|Number of multiplicity<br>|
|||||||blocks|
|||NRoots|AI|Y|N|Number of roots in each|
|||||||block|
|||NTotalRoots|I|Y|N|Total number of roots|
|||Block|AI|Y|N|Block index of each state|
|||Root|AI|Y|N|Root index within the|
|||||||block|
|||FollowIRoot|I|Y|N|Index of the followed|
|||||||root|
|||AvgMult|AD|Y|N|Average multiplicity of|
|||||||<br>each<br>SO-/SS-coupled<br>|
|||||||state|
|||S2|AD|Y|N|<S**2> expectation<br>|
|||||||value, ideal: (Mult-<br>1)*(Mult+1)/4|

continues on next page 

||Table 9.3 – continued frompreviou|spage|||
|---|---|---|---|---|
|CAS_SCF_Energies[Energy]|Y<br>finalEnergy<br>fl|D<br>I|N<br>N|N<br>Final GS or SA energy<br>N|
||numOEectrons<br>numOfActiveEl|I|N|N<br>Number of active elec-<br>trons|
||numOfActiveOrbs|I|N|N<br>Number of active orbitals|
||numOfFCElectrons<br>hd|I<br>S|N<br>N|N<br>N|
||Meto<br>totalEnergy|AD|N|N<br>Total energy of each state|
||Mult|AI<br>|Y<br>|N<br>Multiplicity of each state<br><br>|
||Irrep|AI|Y|N<br>Irreducible representa-|
|||||tion of each state|
||RelCorr|S|Y|N<br>Relativistic correction|
|||||(SOC and/or SSC)|
||NBlocks|I|Y|N<br>Number of multiplicity<br>|
|||||blocks|
||NRoots|AI|Y|N<br>Number of roots in each|
|||||block|
||NTotalRoots|I|Y|N<br>Total number of roots|
||Block|AI|Y|N<br>Block index of each state|
||Root|AI|Y|N<br>Root index within the<br>block|
||FollowIRoot|I|Y|N<br>Index of the followed<br>root|
||AvgMult|AD|Y|N<br>Average multiplicity of<br><br>|
|||||each<br>SO-/SS-coupled<br>state|
||S2|AD|Y|N<br><S**2> expectation|
|||||value, ideal: (Mult-<br>1)*(Mult+1)/4|
|CASSCF_Dipole_Moment[Dipole_M|oment]<br>Y<br>dipoleMagnitude<br>dioleElecContrib|D<br>AD|N<br>N|N<br>a.u.<br>N<br>Electronic contribution|
||p<br>dipoleNucContrib|AD|N|<br>N<br>Nuclear contribution|
||dipoleTotal<br>doAtomicDipole|AD<br>B|N<br>N|N<br>Total<br>N|
||atomicDipole|AD|Y|N<br>Atomic dipoles (NAtoms|
|||||* X,Y,Z)<br>|
||Method|S|N|N|
||Level<br>Mult|S<br>I|N<br>N|N<br>N|
||State|I|N|N|
||I|I|N|N|
|CASSCF_EFG_Tensor[EFG_Tensor]|rrep<br>Y<br>numOfNucs|I|N|N<br>Number of active nuclei|
||Method<br>|S<br>|N<br>|N<br>|
||Level<br>Mult|S<br>I|N<br>N|N<br>N|
||State|I|N|N|
||Irrep|I|N|N|
||NUC|I<br>|N<br>|Y<br>Index of the nuclei<br><br>|
||Elems|I|N|Y<br>Atomic number of the<br>nuclei|
||Isotope|D|N|Y<br>Atomic mass|
||I|D|N|Y<br>Spin of the nuclei|
||QFAC|D|N|Y<br>Prefactor|
||V|AD|N|Y<br>Raw tensor|
||VEigenvalues<br>|AD<br>|N<br>|Y<br>Eigenvalues<br><br>|
||orientation<br>VIso|AD<br>D|N<br>N|Y<br>Eigenvectors<br>Y|
|CASSCF_Polarizability<br>|Y<br>isotropicPolar|D<br>|N<br>|N<br>|
|[Polarizability]|rawCartesian<br>diagonalizedTensor|AD<br>AD|N<br>N|N<br>a.u<br>N|
||orientation|AD|N|N|
||doAtomicPolar|B|N|N|
||atomicPolarIso|AD|Y|N<br>Atomic istotropic polar-<br>|
|||||izabilities|
||Method<br>|S<br>|N<br>|N<br>|
||Level|S|N|N|
||Mult<br>|I<br>I|N<br>N|N<br>N|
||State<br>Irrep|I|N|N|

continues on next page 

Table 9.3 – continued from previous page 

|CASSCF_Quadrupole_Moment<br>|Y|isotropicQuadMoment<br>|D<br>A|N<br>|N<br>a.u.<br><br>li ibi|
|---|---|---|---|---|---|
|[Quadrupole_Moment]||quadElecContrib|D|N|N<br>Eectronc contruton.<br>Order:<br>XX, YY, ZZ,<br>XY, XZ, YZ|
|||quadNucContrib|AD|N|N<br>Nuclear contribution.<br>|
||||||Order: XX, YY, ZZ,<br>XY, XZ, YZ|
|||quadTotal|AD|N|N<br>Total. Order: XX, YY,<br>|
||||||ZZ, XY, XZ, YZ|
|||quadDiagonalized|AD<br>|N<br>|N<br>The diagonalized tensor<br>a.u.<br>|
|||doAtomicQuad|B|N|N|
|||atomicQuad|AD|Y|N<br>Atomic<br>quadrupoles<br>|
||||||(NAtoms * XX, YY, ZZ,<br>|
||||||XY, XZ, YZ)|
|||Method|S|N|N|
|||Level|S|N|N|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep|I|N|N|
|CASSCF_A_Tensor[A_Tensor]|Y|numOfNucs|I|N|N<br>Number of active nuclei|
|||Method|S|N|N|
|||Level|S|N|N|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep|I|N|N|
|||NUC|I|N|Y<br>Index of the nuclei|
|||Elem|I|N|Y<br>Atomic number of the|
||||||nuclei|
|||Isotope|D|N|Y<br>Atomic mass|
|||I|D|N|Y<br>Spin of the nuclei|
|||PFAC|D|N|Y<br>Prefactor PFAC=alpha**2**|
||||||*** ge * gN * be * bN (in**<br>|
||||||**MHz.au**3)|
|||ARaw|AD|N|Y<br>Raw tensor|
|||AEigenvalues|AD|N|Y<br>Eigenvalues|
|||orientation|AD|N|Y<br>Eigenvectors|
|CASSCF_Chemical_Shift|Y|AIso<br>numOfNucs|D<br>I|N<br>N|Y<br>N|
|[Chemical_Shift]||Method|S|N|N|
|||Level|S|N|N|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep|I<br>|N<br>|N<br><br>|
|||NUC|I|N|Y<br>Index of the nuclei|
|||Elems|I|N|Y<br>Atomic number of the<br>|
||||||nuclei|
|||SDSO|AD|N|Y<br>Diamagnetic contribu-<br>tion|
|||SPSO|AD|N|Y<br>Paramagnetic contribu-|
||||||tion<br><br>|
|||STot|AD|N|Y<br>Total tensor|
|||orientation|AD|N|Y<br>Eigenvectors|
|||sTotEigen|AD|N|Y<br>Eigenvalues|
|||siso|D|N|Y|
|||saniso|D|N|Y|
|CASSCF_D_Tensor[D_Tensor]|Y|d_raw|AD|N|N|
|||d_eigenvalues|AD|N|N|
|||d_eigenvectors|AD<br>|N<br>|N<br>|
|||D|D|N|N|
|||E|D<br>|N<br>|N<br>|
|||Method|S|N|N|
|||Level|S<br>|N<br>|N<br>|
|||Mult<br>|I<br>I|N<br>N|N<br>N|
|||State<br>Irrep|I|N|N|

continues on next page 

||Table 9|.3 – continued frompreviou|spage||||
|---|---|---|---|---|---|---|
|CASSCF_G_Tensor[G_Tensor]|Y|g_matrix|AD|N|N||
|||g_elec|D|N|N|The free electron g-value<br>contribution|
|||g_RMC|D|N|N|The reduced mass cor-|
|||||||rection|
|||g_DSO|AD|N|N||
|||g_PSO|AD|N|N||
|||g_Tot|AD|N|N||
|||g_iso|D|N|N||
|||Delta_g|AD|N|N||
|||Delta_g_iso|D|N|N||
|||orientation|AD|N|N||
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult<br>|I<br>|N<br>|N<br>||
|||State|I<br>|N<br>|N<br>||
|||Irrep|I|N|N||
|CASSCF_Spin_Spin_Coupling|Y|numOfNucPairs|I|N|N|Number of nuclei pairs to|
|[Spin_Spin_Coupling]||||||calculate|
|||numOfNucPairsDSO|I|N|N|number of nuclear pairs|
|||||||to calculate DSO|
|||numOfNucPairsPSO|I|N|N|number of nuclear pairs|
|||||||to calculate PSO|
|||numOfNucPairsFC|I|N|N|number of nuclear pairs|
|||||||to calculate FC|
|||numOfNucPairsSD|I|N|N|number of nuclear pairs|
|||||||to calculate SD|
|||numOfNucPairsSD_FC|I|N|N|number of nuclear pairs|
|||||||to calculate SD/FC|
|||pairsInfo|AI|N|N|Pairs Info: Col1->Index|
|||||||of<br>A.<br>Col2->Atom.|
|||||||Num. of A. Col3->Index<br><br><br>|
|||||||of<br>B.<br>Col4->Atom.<br>Num. of B.|
|||pairsDistances|AD|N|N|The distances of each|
|||||||pair|
|||pairsTotalSSCIso|AD|N|N|The Spin-Spin coupling|
|||||||constant for each pair|
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult|I|N|N||
|||State|I|N|N||
|||Irrep|I|N|N||
|D_Tensor_CASSCF_2ndOrder[D_Ten|sor]<br>Y|d_raw|AD|N|N||
|||deigenvalues|AD|N|N||
|||_<br>d_eigenvectors|AD|N|N||
|||D|D|N|N||
|||E|D|N|N||
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult|I|N|N||
|||State<br>|I<br>I|N<br>N|N<br>N||
|DTensorCASSCF2ndOrderES|Y|Irrep<br>draw|AD|N|N||
|____<br>[D_Tensor]||_<br>d_eigenvalues|AD|N|N||
|||deigenvectors|AD|N|N||
|||_<br>D|D|N|N||
|||E|D|N|N||
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult<br>S|I<br>I|N<br>N|N<br>N||
|||tate<br>Irrep|I|N|N||

continues on next page 

Table 9.3 – continued from previous page 

|D_Tensor_CASSCF_Heff[D_Tensor]|Y|d_raw<br>deienvales|AD<br>AD|N<br>N|N<br>N|
|---|---|---|---|---|---|
|||_gu<br>d_eigenvectors|AD|N|N|
|||D<br>|D<br>|N<br>|N<br>|
|||E<br>Method<br>|D<br>S<br>S|N<br>N<br>N|N<br>N<br>N|
|||Level||||
|||Mult|I|N|N|
|||State<br>Irrep|I<br>I|N<br>N|N<br>N|
|D_Tensor_CASSCF_Heff_ES[D_Tensor]|Y|d_raw<br>|AD<br>AD|N<br>N|N<br>N|
|||d_eigenvalues<br>d_eigenvectors|AD|N|N|
|||D|D<br>|N<br>|N<br>|
|||E|D|N|N|
|||Method<br>|S<br>|N<br>|N<br>|
|||Level|S|N|N|
|||Mult<br>|I<br>|N<br>|N<br>|
|||State<br>Irrep|I<br>I|N<br>N|N<br>N|
|DTensorNEVPT22ndOrder[DTensor]|Y|draw|AD|N|N|
|___ _||_<br>d_eigenvalues|AD|N|N|
|||deigenvectors|AD|N|N|
|||_<br>D|D|N|N|
|||E|D|N|N|
|||Method|S|N|N|
|||Level|S|N|N|
|||Mult|I<br>|N<br>|N<br>|
|||State|I|N|N|
|||Irrep|I|N|N|
|D_Tensor_NEVPT2_2ndOrder_ES|Y|d_raw|AD|N|N|
|[D_Tensor]||d_eigenvalues|AD|N|N|
|||dit|AD|N|N|
|||_egenvecors<br>D|D|N|N|
|||E|D|N|N|
|||Method|S|N|N|
|||Level|S|N|N|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep|I|N|N|
|D_Tensor_NEVPT2_Heff[D_Tensor]|Y|d_raw|AD|N|N|
|||d_eigenvalues<br>|AD<br>|N<br>|N<br>|
|||d_eigenvectors<br>D|AD<br>D|N<br>N|N<br>N|
|||E|D|N|N|
|||Method|S|N|N|
|||Level|S|N|N|
|||Mult|I|N|N|
|||State<br>|I<br>I|N<br>N|N<br>N|
|D_Tensor_NEVPT2_Heff_ES[D_Tensor]|Y|Irrep<br>d_raw|AD|N|N|
|||d_eigenvalues<br>|AD<br>|N<br>|N<br>|
|||d_eigenvectors|AD|N|N|
|||D<br>|D<br>|N<br>|N<br>|
|||E<br>Method|D<br>S|N<br>N|N<br>N|
|||Ll|S|N|N|
|||eve<br>Mult|I|N|N|
|||State<br>Irrep|I<br>I|N<br>N|N<br>N|
|DTensorCUSTOM2ndOrder[DTensor]|Y|draw|AD|N|N|
|___ _||_<br>|A|||
|||d_eigenvalues<br>d_eigenvectors|D<br>AD|N<br>N|N<br>N|
|||D|D|N|N|
|||E|D|N|N|
|||Method|S|N|N|
|||Level|S|N|N|
|||Mult<br>|I<br>I|N<br>N|N<br>N|
|||State<br>Irrep|I|N|N|

continues on next page 

|Table 9|.3 – continued fromprevi|ouspage||||
|---|---|---|---|---|---|
|DTensorCUSTOM2ndOrderES<br>Y|draw|AD|N|N||
|____<br>[D_Tensor]<br>|_<br>d_eigenvalues|AD|N|N||
||deigenvectors|AD|N|N||
||_<br>D|D|N|N||
||E|D<br>|N<br>|N<br>||
||Method|S|N|N||
||Level|S<br>|N<br>|N<br>||
||Mult|I|N|N||
||State|I<br>|N<br>|N<br>||
||Irrep|I|N|N||
|D_Tensor_CUSTOM_Heff[D_Tensor]<br>Y|d_raw|AD<br>|N<br>|N<br>||
||d_eigenvalues|AD|N|N||
||d_eigenvectors|AD|N|N||
||D|D|N|N||
||E|D|N|N||
||Method|S|N|N||
||Level|S|N|N||
||Mult|I|N|N||
||State|I|N|N||
||Irrep|I|N|N||
|D_Tensor_CUSTOM_Heff_ES[D_Tensor]<br>Y|d_raw|AD|N|N||
||d_eigenvalues|AD|N|N||
||d_eigenvectors|AD|N|N||
||D|D|N|N||
||E|D|N|N||
||Method|S|N|N||
||Level|S|N|N||
||Mult|I<br>|N<br>|N<br>||
||State|I|N|N||
|G_Tensor_CASSCF_2ndOrder[G_Tensor]<br>Y|Irrep<br>g_matrix|I<br>AD|N<br>N|N<br>N||
||gelec|D|N|N|The free electron g-value|
||_||||<br>contribution|
||g_RMC|D|N|N|The reduced mass cor-<br>|
||||||rection|
||g_DSO|AD|N|N||
||g_PSO|AD|N|N||
||g_Tot|AD|N|N||
||g_iso|D|N|N||
||Delta_g|AD|N|N||
||Delta_g_iso|D|N|N||
||orientation|AD|N|N||
||Method|S|N|N||
||Level|S|N|N||
||Mult|I|N|N||
||State|I|N|N||
||Irrep|I|N|N||
|G_Tensor_CASSCF_Heff[G_Tensor]<br>Y|g_matrix|AD|N|N||
||g_elec|D|N|N|The free electron g-value<br>contribution|
||g_RMC|D|N|N|The reduced mass cor-<br>|
||||||rection|
||gDSO|AD|N|N||
||_<br>g_PSO|AD|N|N||
||gTot|AD|N|N||
||_<br>g_iso|D|N|N||
||Deltag|AD|N|N||
||_<br>Delta_g_iso|D|N|N||
||orientation|AD|N|N||
||Method|S|N|N||
||Level|S<br>|N<br>|N<br>||
||Mult<br>State|I<br>I|N<br>N|N<br>N||
||Irrep|I|N|N||

continues on next page 

Table 9.3 – continued from previous page 

|G_Tensor_NEVPT2_2ndOrder[G_Tensor]|Y|g_matrix<br>l|AD<br>D|N<br>N|N<br>N|The free electron -ale|
|---|---|---|---|---|---|---|
|||g_eec||||gvu<br>contribution|
|||RMC|D|N|N|The reduced mass cor-|
|||g_||||<br>rection|
|||g_DSO|AD|N|N||
|||g_PSO|AD|N|N||
|||g_Tot<br>|AD<br>|N<br>|N<br>||
|||g_iso|D|N|N||
|||Delta_g|AD|N|N||
|||Delta_g_iso|D|N|N||
|||orientation|AD|N|N||
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult<br>State|I<br>I|N<br>N|N<br>N||
|||Irrep|I|N|N||
|G_Tensor_NEVPT2_Heff[G_Tensor]|Y|g_matrix|AD|N|N||
|||g_elec|D|N|N|The free electron g-value<br>contribution|
|||g_RMC|D|N|N|The reduced mass cor-<br>|
|||||||rection|
|||gDSO|AD|N|N||
|||_<br>g_PSO|AD|N|N||
|||g_Tot|AD|N|N||
|||g_iso|D|N|N||
|||Delta_g|AD|N|N||
|||Delta_g_iso|D|N|N||
|||orientation|AD|N|N||
|||Method|S<br>|N<br>|N<br>||
|||Level|S|N|N||
|||Mult|I<br>|N<br>|N<br>||
|||State|I|N|N||
|||Irrep<br>|I<br>|N<br>|N<br>||
|G_Tensor_CUSTOM_2ndOrder[G_Tensor]|Y|g_matrix<br>gelec|AD<br>D|N<br>N|N<br>N|The free electron g-value|
|||_||||<br>contribution|
|||g_RMC|D|N|N|The reduced mass cor-|
|||||||rection|
|||g_DSO|AD|N|N||
|||g_PSO<br>g_Tot|AD<br>AD|N<br>N|N<br>N||
|||giso|D|N|N||
|||_<br>Delta_g|AD|N|N||
|||Deltagiso|D|N|N||
|||__<br>orientation|AD|N|N||
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult|I|N|N||
|||State|I|N|N||
|||Irrep|I|N|N||
|G_Tensor_CUSTOM_Heff[G_Tensor]|Y|g_matrix|AD|N|N||
|||g_elec|D|N|N|The free electron g-value<br>contribution|
|||g_RMC|D|N|N|The reduced mass cor-|
|||||||rection|
|||g_DSO<br>PSO|AD<br>AD|N<br>N|N<br>N||
|||g_<br>g_Tot|AD|N|N||
|||giso|D|N|N||
|||_<br>Delta_g<br>Deltagiso|AD<br>D|N<br>N|N<br>N||
|||__<br>orientation|AD|N|N||
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult<br>|I<br>I|N<br>N|N<br>N||
|||State<br>Irrep|I|N|N||

continues on next page 

Table 9.3 – continued from previous page 

<!-- Start of picture text -->
CASSCF_Absorption_Spectrum Y Method I N N<br>[Absorption_Spectrum] RelCorrection I N N Type of relativistic<br>treatment in QDPT.<br>0->Unknow, 1->None,<br>2->SOC, 3->SSC,<br>4->SOC/SSC<br>DensType I N N Type of density<br>(electron/spin …).<br>0->Unknow, 1-<br>>Electronic, 2->Spin,<br>3->Trans/Electronic,<br>4->Tran/Spin<br>DeriType I N N Type of derivative<br>(w.r.t. to what pertur-<br>bation). 0->Unknown,<br>1->No Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad, 4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad<br>DensLevel I N N // Source of density:<br>relaxed, unrelaxed,<br>… 0->Unknown,<br>1->Linearized, 2-<br>>Unrelaxed, 3->Relaxed<br>Density_name S N N<br>Representation S N N Possible values: Un-<br>known, Length, Velocity<br>PointGroup S N N<br>DoHigherMoments B N N<br>NTrans I N N<br>ExcitationEnergies AD N N<br>States AI N N The initial and Final<br>states. Col1: Initial State<br>Col2: Initial Irrep Col3:<br>Final State Col4: Final<br>Irrep<br>Multiplicities AD N N Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state<br>Temperature D N N<br><!-- End of picture text -->

continues on next page 

Table 9.3 – continued from previous page 

<!-- Start of picture text -->
CASSCF_PT_Absorption_Spectrum Y Method I N N<br>[Absorption_Spectrum] RelCorrection I N N Type of relativistic<br>treatment in QDPT.<br>0->Unknow, 1->None,<br>2->SOC, 3->SSC,<br>4->SOC/SSC<br>DensType I N N Type of density<br>(electron/spin …).<br>0->Unknow, 1-<br>>Electronic, 2->Spin,<br>3->Trans/Electronic,<br>4->Tran/Spin<br>DeriType I N N Type of derivative<br>(w.r.t. to what pertur-<br>bation). 0->Unknown,<br>1->No Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad, 4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad<br>DensLevel I N N // Source of density:<br>relaxed, unrelaxed,<br>… 0->Unknown,<br>1->Linearized, 2-<br>>Unrelaxed, 3->Relaxed<br>Density_name S N N<br>Representation S N N Possible values: Un-<br>known, Length, Velocity<br>PointGroup S N N<br>DoHigherMoments B N N<br>NTrans I N N<br>ExcitationEnergies AD N N<br>States AI N N The initial and Final<br>states. Col1: Initial State<br>Col2: Initial Irrep Col3:<br>Final State Col4: Final<br>Irrep<br>Multiplicities AD N N Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state<br>Temperature D N N<br>continues on next page<br><!-- End of picture text -->

Table 9.3 – continued from previous page 

<!-- Start of picture text -->
CASSCF_QDPT_Absorption_Spectrum Y Method I N N<br>[Absorption_Spectrum] RelCorrection I N N Type of relativistic<br>treatment in QDPT.<br>0->Unknow, 1->None,<br>2->SOC, 3->SSC,<br>4->SOC/SSC<br>DensType I N N Type of density<br>(electron/spin …).<br>0->Unknow, 1-<br>>Electronic, 2->Spin,<br>3->Trans/Electronic,<br>4->Tran/Spin<br>DeriType I N N Type of derivative<br>(w.r.t. to what pertur-<br>bation). 0->Unknown,<br>1->No Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad, 4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad<br>DensLevel I N N // Source of density:<br>relaxed, unrelaxed,<br>… 0->Unknown,<br>1->Linearized, 2-<br>>Unrelaxed, 3->Relaxed<br>Density_name S N N<br>Representation S N N Possible values: Un-<br>known, Length, Velocity<br>PointGroup S N N<br>DoHigherMoments B N N<br>NTrans I N N<br>ExcitationEnergies AD N N<br>States AI N N The initial and Final<br>states. Col1: Initial State<br>Col2: Initial Irrep Col3:<br>Final State Col4: Final<br>Irrep<br>Multiplicities AD N N Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state<br>Temperature D N N<br><!-- End of picture text -->

continues on next page 

Table 9.3 – continued from previous page 

|CASSCF_DCD_Absorption_Spectrum|Y<br>Method|I|N|N|
|---|---|---|---|---|
|[Absorption_Spectrum]|RelCorrection|I<br>|N<br>|N<br>Type<br>of<br>relativistic<br>treatment<br>in<br>QDPT.<br>0->Unknow, 1->None,<br>2->SOC,<br>3->SSC,<br>4->SOC/SSC<br><br><br><br>|
||DensType|I|N|N<br>Type<br>of<br>density<br>(electron/spin<br>…).<br>0->Unknow,<br>1-|
|||||>Electronic, 2->Spin,<br>3->Trans/Electronic,|
|||||4->Tran/Spin|
||DeriType|I|N|N<br>Type<br>of<br>derivative<br>(w.r.t. to what pertur-|
|||||bation). 0->Unknown,|
|||||1->No<br>Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad,<br>4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad|
||DensLevel|I|N|N<br>//<br>Source<br>of<br>density:|
|||||relaxed,<br>unrelaxed,<br>|
|||||…<br>0->Unknown,|
|||||1->Linearized,<br>2-|
|||||>Unrelaxed, 3->Relaxed|
||Density_name|S|N|N|
||Representation|S|N|N<br>Possible<br>values:<br>Un-<br>known, Length, Velocity|
||PointGroup|S<br>|N<br>|N<br>|
||DoHigherMoments|B<br>|N<br>|N<br>|
||NTrans|I|N|N|
||ExcitationEnergies|AD|N|N|
||States|AI|N|N<br>The<br>initial<br>and<br>Final<br>states. Col1: Initial State|
|||||Col2: Initial Irrep Col3:|
|||||Final State Col4: Final|
|||||Irrep|
||Multiplicities|AD|N|N<br>Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state|
||Temperature|D|N|N|
|||||continues on next page|

Table 9.3 – continued from previous page 

<!-- Start of picture text -->
CASSCF_PT_Energies_Absorption_SpectrumY Method I N N<br>[Absorption_Spectrum] RelCorrection I N N Type of relativistic<br>treatment in QDPT.<br>0->Unknow, 1->None,<br>2->SOC, 3->SSC,<br>4->SOC/SSC<br>DensType I N N Type of density<br>(electron/spin …).<br>0->Unknow, 1-<br>>Electronic, 2->Spin,<br>3->Trans/Electronic,<br>4->Tran/Spin<br>DeriType I N N Type of derivative<br>(w.r.t. to what pertur-<br>bation). 0->Unknown,<br>1->No Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad, 4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad<br>DensLevel I N N // Source of density:<br>relaxed, unrelaxed,<br>… 0->Unknown,<br>1->Linearized, 2-<br>>Unrelaxed, 3->Relaxed<br>Density_name S N N<br>Representation S N N Possible values: Un-<br>known, Length, Velocity<br>PointGroup S N N<br>DoHigherMoments B N N<br>NTrans I N N<br>ExcitationEnergies AD N N<br>States AI N N The initial and Final<br>states. Col1: Initial State<br>Col2: Initial Irrep Col3:<br>Final State Col4: Final<br>Irrep<br>Multiplicities AD N N Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state<br>Temperature D N N<br><!-- End of picture text -->

continues on next page 

Table 9.3 – continued from previous page 

<!-- Start of picture text -->
CASSCF_Custom_Absorption_Spectrum Y Method I N N<br>[Absorption_Spectrum] RelCorrection I N N Type of relativistic<br>treatment in QDPT.<br>0->Unknow, 1->None,<br>2->SOC, 3->SSC,<br>4->SOC/SSC<br>DensType I N N Type of density<br>(electron/spin …).<br>0->Unknow, 1-<br>>Electronic, 2->Spin,<br>3->Trans/Electronic,<br>4->Tran/Spin<br>DeriType I N N Type of derivative<br>(w.r.t. to what pertur-<br>bation). 0->Unknown,<br>1->No Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad, 4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad<br>DensLevel I N N // Source of density:<br>relaxed, unrelaxed,<br>… 0->Unknown,<br>1->Linearized, 2-<br>>Unrelaxed, 3->Relaxed<br>Density_name S N N<br>Representation S N N Possible values: Un-<br>known, Length, Velocity<br>PointGroup S N N<br>DoHigherMoments B N N<br>NTrans I N N<br>ExcitationEnergies AD N N<br>States AI N N The initial and Final<br>states. Col1: Initial State<br>Col2: Initial Irrep Col3:<br>Final State Col4: Final<br>Irrep<br>Multiplicities AD N N Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state<br>Temperature D N N<br>continues on next page<br><!-- End of picture text -->

Table 9.3 – continued from previous page 

<!-- Start of picture text -->
CASSCF_ECD_Spectrum [ECD_Spectrum] Y Method I N N<br>RelCorrection I N N Type of relativistic<br>treatment in QDPT.<br>0->Unknow, 1->None,<br>2->SOC, 3->SSC,<br>4->SOC/SSC<br>DensType I N N Type of density<br>(electron/spin …).<br>0->Unknow, 1-<br>>Electronic, 2->Spin,<br>3->Trans/Electronic,<br>4->Tran/Spin<br>DeriType I N N Type of derivative<br>(w.r.t. to what pertur-<br>bation). 0->Unknown,<br>1->No Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad, 4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad<br>DensLevel I N N // Source of density:<br>relaxed, unrelaxed,<br>… 0->Unknown,<br>1->Linearized, 2-<br>>Unrelaxed, 3->Relaxed<br>Density_name S N N<br>Representation S N N Possible values: Un-<br>known, Length, Velocity<br>PointGroup S N N<br>DoHigherMoments B N N<br>NTrans I N N<br>ExcitationEnergies AD N N<br>States AI N N The initial and Final<br>states. Col1: Initial State<br>Col2: Initial Irrep Col3:<br>Final State Col4: Final<br>Irrep<br>Multiplicities AD N N Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state<br>Temperature D N N<br><!-- End of picture text -->

continues on next page 

Table 9.3 – continued from previous page 

<!-- Start of picture text -->
CASSCF_PT_ECD_Spectrum Y Method I N N<br>[ECD_Spectrum] RelCorrection I N N Type of relativistic<br>treatment in QDPT.<br>0->Unknow, 1->None,<br>2->SOC, 3->SSC,<br>4->SOC/SSC<br>DensType I N N Type of density<br>(electron/spin …).<br>0->Unknow, 1-<br>>Electronic, 2->Spin,<br>3->Trans/Electronic,<br>4->Tran/Spin<br>DeriType I N N Type of derivative<br>(w.r.t. to what pertur-<br>bation). 0->Unknown,<br>1->No Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad, 4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad<br>DensLevel I N N // Source of density:<br>relaxed, unrelaxed,<br>… 0->Unknown,<br>1->Linearized, 2-<br>>Unrelaxed, 3->Relaxed<br>Density_name S N N<br>Representation S N N Possible values: Un-<br>known, Length, Velocity<br>PointGroup S N N<br>DoHigherMoments B N N<br>NTrans I N N<br>ExcitationEnergies AD N N<br>States AI N N The initial and Final<br>states. Col1: Initial State<br>Col2: Initial Irrep Col3:<br>Final State Col4: Final<br>Irrep<br>Multiplicities AD N N Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state<br>Temperature D N N<br>continues on next page<br><!-- End of picture text -->

Table 9.3 – continued from previous page 

<!-- Start of picture text -->
CASSCF_QDPT_ECD_Spectrum Y Method I N N<br>[ECD_Spectrum] RelCorrection I N N Type of relativistic<br>treatment in QDPT.<br>0->Unknow, 1->None,<br>2->SOC, 3->SSC,<br>4->SOC/SSC<br>DensType I N N Type of density<br>(electron/spin …).<br>0->Unknow, 1-<br>>Electronic, 2->Spin,<br>3->Trans/Electronic,<br>4->Tran/Spin<br>DeriType I N N Type of derivative<br>(w.r.t. to what pertur-<br>bation). 0->Unknown,<br>1->No Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad, 4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad<br>DensLevel I N N // Source of density:<br>relaxed, unrelaxed,<br>… 0->Unknown,<br>1->Linearized, 2-<br>>Unrelaxed, 3->Relaxed<br>Density_name S N N<br>Representation S N N Possible values: Un-<br>known, Length, Velocity<br>PointGroup S N N<br>DoHigherMoments B N N<br>NTrans I N N<br>ExcitationEnergies AD N N<br>States AI N N The initial and Final<br>states. Col1: Initial State<br>Col2: Initial Irrep Col3:<br>Final State Col4: Final<br>Irrep<br>Multiplicities AD N N Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state<br>Temperature D N N<br><!-- End of picture text -->

continues on next page 

Table 9.3 – continued from previous page 

<!-- Start of picture text -->
CASSCF_DCD_ECD_Spectrum Y Method I N N<br>[ECD_Spectrum] RelCorrection I N N Type of relativistic<br>treatment in QDPT.<br>0->Unknow, 1->None,<br>2->SOC, 3->SSC,<br>4->SOC/SSC<br>DensType I N N Type of density<br>(electron/spin …).<br>0->Unknow, 1-<br>>Electronic, 2->Spin,<br>3->Trans/Electronic,<br>4->Tran/Spin<br>DeriType I N N Type of derivative<br>(w.r.t. to what pertur-<br>bation). 0->Unknown,<br>1->No Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad, 4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad<br>DensLevel I N N // Source of density:<br>relaxed, unrelaxed,<br>… 0->Unknown,<br>1->Linearized, 2-<br>>Unrelaxed, 3->Relaxed<br>Density_name S N N<br>Representation S N N Possible values: Un-<br>known, Length, Velocity<br>PointGroup S N N<br>DoHigherMoments B N N<br>NTrans I N N<br>ExcitationEnergies AD N N<br>States AI N N The initial and Final<br>states. Col1: Initial State<br>Col2: Initial Irrep Col3:<br>Final State Col4: Final<br>Irrep<br>Multiplicities AD N N Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state<br>Temperature D N N<br>continues on next page<br><!-- End of picture text -->

Table 9.3 – continued from previous page 

<!-- Start of picture text -->
CASSCF_PT_ECD_Spectrum Y Method I N N<br>[ECD_Spectrum] RelCorrection I N N Type of relativistic<br>treatment in QDPT.<br>0->Unknow, 1->None,<br>2->SOC, 3->SSC,<br>4->SOC/SSC<br>DensType I N N Type of density<br>(electron/spin …).<br>0->Unknow, 1-<br>>Electronic, 2->Spin,<br>3->Trans/Electronic,<br>4->Tran/Spin<br>DeriType I N N Type of derivative<br>(w.r.t. to what pertur-<br>bation). 0->Unknown,<br>1->No Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad, 4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad<br>DensLevel I N N // Source of density:<br>relaxed, unrelaxed,<br>… 0->Unknown,<br>1->Linearized, 2-<br>>Unrelaxed, 3->Relaxed<br>Density_name S N N<br>Representation S N N Possible values: Un-<br>known, Length, Velocity<br>PointGroup S N N<br>DoHigherMoments B N N<br>NTrans I N N<br>ExcitationEnergies AD N N<br>States AI N N The initial and Final<br>states. Col1: Initial State<br>Col2: Initial Irrep Col3:<br>Final State Col4: Final<br>Irrep<br>Multiplicities AD N N Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state<br>Temperature D N N<br><!-- End of picture text -->

continues on next page 

Table 9.3 – continued from previous page 

|CASSCF_Custom_ECD_Spectrum|Y|Method|I|N|N|
|---|---|---|---|---|---|
|[ECD_Spectrum]||RelCorrection|I|N|N<br>Type<br>of<br>relativistic|
||||||treatment<br>in<br>QDPT.<br>0->Unknow, 1->None,<br>2->SOC,<br>3->SSC,|
||||||4->SOC/SSC<br><br><br><br>|
|||DensType|I|N|N<br>Type<br>of<br>density<br>(electron/spin<br>…).<br><br>|
||||||0->Unknow,<br>1-|
||||||>Electronic, 2->Spin,|
||||||3->Trans/Electronic,|
||||||4->Tran/Spin|
|||DeriType|I|N|N<br>Type<br>of<br>derivative<br>|
||||||(w.r.t. to what pertur-|
||||||bation). 0->Unknown,|
||||||1->No<br>Derivative,<br>2->Electric/Dipole,|
||||||3->Electric/Quad,<br>4-<br>>Magnetic/Dipole,|
||||||5->Magnetic/Quad|
|||DensLevel|I|N|N<br>//<br>Source<br>of<br>density:|
||||||relaxed,<br>unrelaxed,<br>|
||||||…<br>0->Unknown,|
||||||1->Linearized,<br>2-|
||||||>Unrelaxed, 3->Relaxed|
|||Density_name|S|N|N|
|||Representation|S|N|N<br>Possible<br>values:<br>Un-|
||||||known, Length, Velocity|
|||PointGroup|S|N|N|
|||DoHigherMoments|B<br>|N<br>|N<br>|
|||NTrans|I|N|N|
|||ExcitationEnergies|AD|N|N|
|||States|AI|N|N<br>The<br>initial<br>and<br>Final|
||||||states. Col1: Initial State|
||||||Col2: Initial Irrep Col3:|
||||||Final State Col4: Final|
||||||Irrep|
|||Multiplicities|AD|N|N<br>Col1: Multiplicity of the|
||||||initial state Col2: Multi-|
||||||plicity of the final state|
|||Temperature|D|N|N|
|CIPSI_Energies|N|finalEnergy|D|N|N|
|||numOfRoots|I<br>|N<br>|N<br>|
|||multiplicity|I|N|N|
|||energies|AD|N|N|

continues on next page 

|Table 9.3 – continued fromprevio|uspage|||
|---|---|---|---|
|CISEnergies[Energy]<br>Y<br>e0|D|N|N<br>Ground state energy|
|_ <br>multP1|B|N|<br>N<br>Do the higher multiplic-<br>ity too?|
|mode|S|N|<br>N<br>CIS mode: CIS, RPA,<br>|
||||TDA, TD-DFT, sTDA,<br>sTD-DFT|
|dCorr|I|N|N<br>(D) Correction algorithm|
|Method|S|N|N|
|totalEnergy|AD<br>|N|N<br>Total energy of each state<br>|
|Mult|AI<br>|Y<br>|N<br>Multiplicity of each state<br><br>|
|Irrep|AI|Y|N<br>Irreducible representa-|
||||tion of each state|
|RelCorr|S|Y|N<br>Relativistic correction|
||||(SOC and/or SSC)|
|NBlocks|I|Y|N<br>Number of multiplicity<br>blocks|
|NRoots|AI|Y|N<br>Number of roots in each|
||||block|
|NTotalRoots|I|Y|N<br>Total number of roots|
|Block|AI|Y|N<br>Block index of each state|
|Root|AI|Y|N<br>Root index within the<br>block|
|FollowIRoot|I|Y|N<br>Index of the followed|
||||root|
|AvgMult|AD|Y|N<br>Average multiplicity of|
||||each<br>SO-/SS-coupled<br>state|
|S2|AD|Y|N<br><S**2> expectation|
||||value, ideal: (Mult-<br>1)*(Mult+1)/4|
|CIS_Nuc_Gradient[Nuclear_Gradient]<br>Y<br>NAtoms|I|N|N|
|gradNorm|D|N|N|
|grad|AD<br>|N|N|
|Method|S|N|N|
|Level|S<br>|N<br>|N<br>|
|Mult|I|N|N|
|State|I<br>|N<br>|N<br>|
|Irrep|I|N|N|
|CIS_Dipole_Moment[Dipole_Moment]<br>Y<br>dipoleMagnitude|D<br>|N<br>|N<br>a.u.<br><br>|
|dipoleElecContrib|AD|N|N<br>Electronic contribution|
|dipoleNucContrib|AD|N|N<br>Nuclear contribution|
|dipoleTotal|AD|N|N<br>Total|
|doAtomicDipole|B|N|N|
|atomicDipole|AD|Y|N<br>Atomic dipoles (NAtoms|
||||* X,Y,Z)|
|Method|S|N|<br>N|
|Level|S|N|N|
|Mult|I|N|N|
|State<br>I|I<br>I|N<br>N|N<br>N|
|rrep<br>CIS_EFG_Tensor[EFG_Tensor]<br>Y<br>numOfNucs|I|N|N<br>Number of active nuclei|
|Method<br>Level|S<br>S|N<br>N|N<br>N|
|Mult|I|N|N|
|State|I|N|N|
|Irrep<br>NUC|I<br>I|N<br>N|N<br>Y<br>Index of the nuclei|
|Elems|I|N|Y<br>Atomic number of the|
||||<br>nuclei|
|Isotope<br>|D<br>|N<br>|Y<br>Atomic mass<br><br>|
|I<br>QFAC|D<br>D|N<br>N|Y<br>Spin of the nuclei<br>Y<br>Prefactor|
|V|AD|N|Y<br>Raw tensor|
|VEigenvalues<br>|AD<br>|N<br>|Y<br>Eigenvalues<br><br>|
|orientation<br>VIso|AD<br>D|N<br>N|Y<br>Eigenvectors<br>Y|

continues on next page 

|Table|9.3 – continued frompreviou|spage|||
|---|---|---|---|---|
|CIS_Polarizability[Polarizability]<br>Y|isotropicPolar<br>|D<br>AD|N<br>N|N<br>N<br>|
||rawCartesian<br>diagonalizedTensor|AD|N|a.u<br>N|
||orientation|AD<br>|N<br>|N<br>|
||doAtomicPolar<br>|B<br>AD|N<br>Y|N<br>N<br>Ati itti l|
||atomicPolarIso|||omc soropc poar-<br>izabilities|
||Method|S|N|N|
||Level|S|N|N|
||Mult<br>|I<br>|N<br>|N<br>|
||State|I|N|N|
||Irrep|I|N|N|
|CIS_Quadrupole_Moment<br>Y|isotropicQuadMoment|D|N|N<br>a.u.|
|[Quadrupole_Moment]|quadElecContrib|AD|N|N<br>Electronic contribution.<br>Order:<br>XX, YY, ZZ,<br>XY, XZ, YZ|
||quadNucContrib|AD|N|N<br>Nuclear contribution.<br>|
|||||Order: XX, YY, ZZ,<br>XY, XZ, YZ|
||quadTotal|AD|N|<br>N<br>Total. Order: XX, YY,|
|||||ZZ, XY, XZ, YZ|
||quadDiagonalized|AD|N|N<br>The diagonalized tensor<br>a.u.|
||doAtomicQuad|B|N|N|
||atomicQuad|AD|Y|N<br>Atomic<br>quadrupoles<br>|
|||||(NAtoms * XX, YY, ZZ,<br>XY, XZ, YZ)|
||Method|S|N|N|
||Level|S|N|N|
||Mult|I|N|N|
||State<br>Irrep|I<br>I|N<br>N|N<br>N|
|CIS_A_Tensor[A_Tensor]<br>Y|numOfNucs<br>|I<br>|N<br>|N<br>Number of active nuclei<br>|
||Method|S|N|N|
||Level|S|N|N|
||Mult|I|N|N|
||State|I|N|N|
||Irrep|I<br>|N<br>|N<br><br>|
||NUC|I|N|Y<br>Index of the nuclei|
||Elem|I|N|Y<br>Atomic number of the<br>nuclei|
||Isotoe|D|N|Y<br>Atomic mass|
||p<br>I|D|N|<br>Y<br>Spin of the nuclei|
||PFAC|D|N|Y<br>PrefactorPFAC=alpha**2**|
|||||<br>*** ge * gN * be * bN (in**|
|||||**MHz.au**3)|
||ARaw|AD|N|Y<br>Raw tensor|
||AEigenvalues|AD|N|Y<br>Eigenvalues|
||orientation|AD|N|Y<br>Eigenvectors|
||AIso|D|N|Y|
|CIS_Chemical_Shift[Chemical_Shift]<br>Y|numOfNucs|I|N|N|
||Method|S|N|N|
||Level<br>Mult|S<br>I|N<br>N|N<br>N|
||State<br>|I<br>|N<br>|N<br>|
||Irrep|I|N|N|
||NUC|I|N|Y<br>Index of the nuclei|
||Elems|I|N|Y<br>Atomic number of the<br>nuclei|
|||AD|N|Y<br>Diti tib|
||SDSO|||amagnec conru-<br>|
||SPSO|AD|N|tion<br>Y<br>Paramagnetic contribu-<br>|
||STot|AD|N|tion<br>Y<br>Total tensor|
||orientation|AD|N|Y<br>Eigenvectors|
||sTotEigen<br>|AD<br>|N<br>|Y<br>Eigenvalues<br>|
||siso<br>saniso|D<br>D|N<br>N|Y<br>Y|

continues on next page 

||Table 9|.3 – continued frompreviou|spage||||
|---|---|---|---|---|---|---|
|CIS_D_Tensor[D_Tensor]|Y|d_raw|AD|N|N||
|||d_eigenvalues|AD|N|N||
|||d_eigenvectors|AD|N|N||
|||D|D|N|N||
|||E|D|N|N||
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult|I|N|N||
|||State|I<br>|N<br>|N<br>||
|||Irrep|I|N|N||
|CIS_G_Tensor[G_Tensor]|Y|g_matrix|AD|N|N||
|||g_elec|D|N|N|The free electron g-value<br>contribution|
|||g_RMC|D|N|N|The reduced mass cor-|
|||||||rection|
|||g_DSO|AD|N|N||
|||g_PSO|AD|N|N||
|||g_Tot|AD|N|N||
|||g_iso|D|N|N||
|||Delta_g|AD|N|N||
|||Delta_g_iso|D|N|N||
|||orientation|AD|N|N||
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult|I|N|N||
|||State|I|N|N||
|||Irrep|I|N|N||
|CIS_Spin_Spin_Coupling|Y|numOfNucPairs|I|N|N|Number of nuclei pairs to|
|[Spin_Spin_Coupling]||||||calculate|
|||numOfNucPairsDSO|I|N|N|number of nuclear pairs<br>to calculate DSO|
|||numOfNucPairsPSO|I|N|N|number of nuclear pairs|
|||||||to calculate PSO|
|||numOfNucPairsFC|I|N|N|number of nuclear pairs<br>to calculate FC|
|||numOfNucPairsSD|I|N|N|number of nuclear pairs|
|||||||to calculate SD|
|||numOfNucPairsSD_FC|I|N|N|number of nuclear pairs|
|||||||to calculate SD/FC|
|||pairsInfo|AI|N|N|Pairs Info: Col1->Index<br><br><br>|
|||||||of<br>A.<br>Col2->Atom.|
|||||||Num. of A. Col3->Index|
|||||||of<br>B.<br>Col4->Atom.|
|||||||Num. of B.|
|||pairsDistances|AD|N|N|The distances of each|
|||||||pair|
|||pairsTotalSSCIso|AD|N|N|The Spin-Spin coupling|
|||||||constant for each pair|
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult|I|N|N||
|||State|I|N|N||
|||Irrep|I|N|N||

continues on next page 

# Table 9.3 – continued from previous page 

<!-- Start of picture text -->
CIS_Absorption_Spectrum Y Method I N N<br>[Absorption_Spectrum] RelCorrection I N N Type of relativistic<br>treatment in QDPT.<br>0->Unknow, 1->None,<br>2->SOC, 3->SSC,<br>4->SOC/SSC<br>DensType I N N Type of density<br>(electron/spin …).<br>0->Unknow, 1-<br>>Electronic, 2->Spin,<br>3->Trans/Electronic,<br>4->Tran/Spin<br>DeriType I N N Type of derivative<br>(w.r.t. to what pertur-<br>bation). 0->Unknown,<br>1->No Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad, 4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad<br>DensLevel I N N // Source of density:<br>relaxed, unrelaxed,<br>… 0->Unknown,<br>1->Linearized, 2-<br>>Unrelaxed, 3->Relaxed<br>Density_name S N N<br>Representation S N N Possible values: Un-<br>known, Length, Velocity<br>PointGroup S N N<br>DoHigherMoments B N N<br>NTrans I N N<br>ExcitationEnergies AD N N<br>States AI N N The initial and Final<br>states. Col1: Initial State<br>Col2: Initial Irrep Col3:<br>Final State Col4: Final<br>Irrep<br>Multiplicities AD N N Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state<br>Temperature D N N<br>continues on next page<br><!-- End of picture text -->

Table 9.3 – continued from previous page 

|CIS_ECD_Spectrum[ECD_Spectrum]|Y|Method<br>li|I<br>I|N<br>N|N<br>N<br>T<br>f<br>ltiiti|
|---|---|---|---|---|---|
|||ReCorrecton|||ype<br>o<br>reavsc<br>treatment<br>in<br>QDPT.|
||||||0->Unknow, 1->None,<br><br>|
||||||2->SOC,<br>3->SSC,<br>4->SOC/SSC|
|||DensType|I|N|N<br>Type<br>of<br>density<br>(electron/spin<br>…).<br><br>|
||||||0->Unknow,<br>1-<br>>Electronic 2->Sin|
||||||, p,<br>3->Trans/Electronic,|
||||||4->Tran/Spin<br><br><br><br>|
|||DeriType|I|N|N<br>Type<br>of<br>derivative|
||||||(w.r.t. to what pertur-<br>bation). 0->Unknown,|
||||||1->No<br>Derivative,<br>|
||||||2->Electric/Dipole,<br>3->Electric/Quad<br>4-|
||||||,<br><br>>Magnetic/Dipole,|
||||||5->Magnetic/Quad|
|||DensLevel|I|N|N<br>//<br>Source<br>of<br>density:|
||||||relaxed,<br>unrelaxed,<br>…<br>0->Unknown,|
||||||1->Linearized,<br>2-|
|||Densityname|S|N|>Unrelaxed, 3->Relaxed<br>N|
|||_<br>Representation|S|N|N<br>Possible<br>values:<br>Un-|
||||||known, Length, Velocity|
|||PointGroup<br>DoHigherMoments|S<br>B|N<br>N|<br>N<br>N|
|||NTrans|I|N|N|
|||ExcitationEnergies<br>Stt|AD<br>AI|N<br>N|N<br>N<br>Th<br>iitil<br>d<br>Fil|
|||aes|||e<br>na<br>an<br>na<br>states. Col1: Initial State|
||||||Col2: Initial Irrep Col3:|
||||||Final State Col4: Final<br>Irr|
|||Multiplicities|AD|N|ep<br>N<br>Col1: Multiplicity of the|
||||||initial state Col2: Multi-<br>i|
||||||plicity of the final state|
|||Temperature|D<br>|N<br>|N<br>|
|COSMORS|N|DoOrbs|B|N|N|
|||aeff|D<br>|N<br>|N<br>|
|||lnalpha|D|N|N|
|||lnCHB|D|N|N|
|||chbt|D|N|N|
|||sigmaHB<br>rav|D<br>D|N<br>N|N<br>N|
|||fcorr|D<br>|N<br>|N<br>|
|||ravcorr|D|N|N|
|||astd|D<br>|N<br>|N<br>|
|||zcoord|D|N|N|
|||dgeta|D|N|N|
|||dgring|D|N|N|
|||temp|D|N|N|
|||Energy_vac|D|N|N|
|||EnergyCPCMsolute|D|N|N|
|||_<br>Energy_CPCMsolvent|D|N|N|
|||SigmaProfilePrinting|B|N|N|
|||__<br>sigmapbinsize|D|Y|N|
|||sigmaplim|D|Y|N|
|||sigmapmin|D|Y|N|
|||sigmapmax|D|Y|N|
|||HBthresh|D|Y|N|
|||Sigma_Profile_Solute<br>|AD<br>AD|Y<br>Y|N<br>N|
|DBOC_Energy|N|Sigma_Profile_Solvent<br>DBOC_Energy|D|N|N|

continues on next page 

||Table 9.3 – continued fromprevio|uspage|||
|---|---|---|---|---|
|DFTEnergy|N<br>nAlphaEl|I|N|N|
|_||I|||
||nBetaEl||N<br>|N<br>|
||nTotalEl<br>|I<br>D|N<br>N|N<br>N<br>N V d Wl|
||finalEn|||o an er aas cor-<br>rection|
||eExchange|D|N|N|
||eCorr|D|N|N|
||eXC<br>|D<br>|N<br>|N<br>|
||eCNL|D|N|N|
||eEmbed|D|Y|N|
|BROKEN_SYMMETRY|N<br>enHighSpin|D<br>|N<br>|N<br>The High Spin Energy<br><br>|
||enBrokenSym|D|N|N<br>The Broken Symmetry<br>Energy|
||SHighSpin|D|N|N<br>The High Spin Spin|
||S2HighSpin|D|N|<br>N<br>The Expectation value of<br>S**2 for the High Spin<br>case|
||S2BrokenSym|D|N|N<br>The Expectation value|
|||||of S**2 for the Broken<br>symmetry case|
|Dipole_Moment|Y<br>dipoleMagnitude<br>|D<br>|N<br>|<br>N<br>a.u.<br><br>|
||dipoleElecContrib|AD|N|N<br>Electronic contribution|
||dipoleNucContrib|AD|N|N<br>Nuclear contribution|
||dipoleTotal|AD<br>|N<br>|N<br>Total<br>|
||doAtomicDipole<br>atomicDiole|B<br>AD|N<br>Y|N<br>N<br>Atomic dioles (NAtoms|
||p|||p<br>* X,Y,Z)|
||Method|S|N|N|
||Level|S|N|N|
||Mult<br>|I<br>|N<br>|N<br>|
||State<br>Irrep|I<br>I|N<br>N|N<br>N|
|EFG_Tensor|Y<br>numOfNucs|I|N|N<br>Number of active nuclei|
||Method<br>Level|S<br>S|N<br>N|N<br>N|
||Mult|I|N|N|
||State|I<br>|N<br>|N<br>|
||Irrep|I|N|N|
||NUC|I|N|Y<br>Index of the nuclei|
||Elems|I|N|<br>Y<br>Atomic number of the|
|||||nuclei|
||Isotope|D|N|Y<br>Atomic mass|
||I<br>|D<br>|N<br>|Y<br>Spin of the nuclei<br><br>f|
||QFAC|D|N|Y<br>Preactor|
||V|AD|N|Y<br>Raw tensor|
||VEigenvalues|AD|N|Y<br>Eigenvalues|
||orientation|AD|N|Y<br>Eigenvectors|
||VIso<br>|D<br>|N<br>|Y<br>|
|Quadrupole_Moment|Y<br>isotropicQuadMoment|D|N|N<br>a.u.|
||quadElecContrib|AD|N|N<br>Electronic contribution.<br><br>|
|||||Order:<br>XX, YY, ZZ,|
|||||XY, XZ, YZ|
||quadNucContrib|AD|N|<br>N<br>Nuclear contribution.|
|||||Order: XX, YY, ZZ,<br>XY, XZ, YZ|
||quadTotal|AD|N|N<br>Total. Order: XX, YY,|
|||||ZZ XY XZ YZ|
||quadDiagonalized|AD|N|, , ,<br>N<br>The diagonalized tensor<br>a.u.|
||doAtomicQuad|B|N|N|
||atomicQuad|AD|Y|N<br>Atomic<br>quadrupoles|
|||||(NAtoms * XX, YY, ZZ,<br>XY, XZ, YZ)|
||Method|S|N|N|
||Level|S|N|N|
||Mult|I|N|N|
||State|I|N|N|
||Irrep|I|N|N|

continues on next page 

|Table 9|.3 – continued frompreviou|spage||||
|---|---|---|---|---|---|
|Polarizability<br>Y|isotropicPolar|D|N|N||
||rawCartesian|AD|N|N|a.u|
||diagonalizedTensor|AD|N|N||
||orientation|AD<br>|N<br>|N<br>||
||doAtomicPolar<br>|B<br>|N<br>|N<br>||
||atomicPolarIso|AD|Y|N|Atomic istotropic polar-|
||||||izabilities|
||Method|S<br>|N<br>|N<br>||
||Level|S<br>|N<br>|N<br>||
||Mult|I|N|N||
||State|I|N|N||
||Irrep|I|N|N||
|Hyperpolarizability<br>Y|rawCartesian|AD<br>|N<br>|N<br>|a.u|
||Method|S|N|N||
||Level|S|N|N||
||Mult|I|N|N||
||State|I|N|N||
||Irrep|I|N|N||
|Excited_States_Dynamics<br>N|fluorRateConstant|D|N|N||
|Energy_Extrapolation<br>N|doEp1|B|N|N|Extrapolation using only|
||||||one method|
||doEp2|B|N|N|Extrapolation using two|
||||||different methods (same|
||||||small basis Set)|
||doEp3|B|N|N|Extrapolation using two<br>f|
||||||different methods (use|
||||||three basis Sets for the<br>|
||||||cheap method)|
||doGradients|B|N|N|Extrapolate energy gra-|
||||||dients|
||scfEnergies|AD|N|N||
||scfCBS|D|N|N||
||scfGradients|AD|Y|N|The SCF Gradients|
||corrEnergies|AD|N|N||
||corrCBS|D|N|N||
||ccsdtEnergyX|D|Y|N||
||totalCBS|D|N|N||
||cardinalNumbers|AI|N|N||
||alphas|AD|N|N||
||betas|AD|N|N||
||numOfEnergies|I|N|N|How many energies we<br>|
||||||are going to use (e.g.|
||||||two-point scheme).|
||basisName|S|N|Y||
|gCP_Energy<br>N|gCP_Energy|D|N|N||
|Hessian<br>N|HESSIAN|AD|N|N|The Hessian|
||MODES|AD|N|N|The modes of vibrations|
|ICE_Dipole_Moment[Dipole_Moment]<br>Y|dipoleMagnitude|D|N|N|a.u.|
||dipoleElecContrib|AD|N|N|Electronic contribution|
||dipoleNucContrib|AD|N|N|Nuclear contribution|
||dipoleTotal|AD|N|N|Total|
||doAtomicDipole|B|N|N||
||atomicDipole|AD|Y|N|Atomic dipoles (NAtoms|
||||||* X,Y,Z)|
||Method|S|N|N||
||Level|S|N|N||
||Mult|I|N|N||
||State|I|N|N||
||Irrep|I|N|N||

continues on next page 

Table 9.3 – continued from previous page 

|ICE_EFG_Tensor[EFG_Tensor]|Y|numOfNucs<br>Method|I<br>S|N<br>N|N<br>Number of active nuclei<br>N|
|---|---|---|---|---|---|
|||Level|S|N|N|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep|I|N|N|
|||NUC|I<br>|N<br>|Y<br>Index of the nuclei<br><br>|
|||Elems|I|N|Y<br>Atomic number of the|
||||||nuclei|
|||Isotope|D|N|Y<br>Atomic mass|
|||I|D|N|Y<br>Spin of the nuclei|
|||QFAC|D|N|Y<br>Prefactor|
|||V|AD|N|Y<br>Raw tensor|
|||VEigenvalues|AD|N|Y<br>Eigenvalues|
|||orientation|AD|N|Y<br>Eigenvectors|
|||VIso|D|N|Y|
||Y||D|N|N|
|ICE_Polarizability[Polarizabi|ity]<br>|isotropicPolar||||
|||rawCartesian|AD|N|N<br>a.u|
|||diagonalizedTensor|AD|N|N|
|||orientation|AD|N|N|
|||doAtomicPolar|B|N|N|
|||atomicPolarIso|AD|Y|N<br>Atomic istotropic polar-<br>|
||||||izabilities|
|||Method|S|N|N|
|||Level|S|N|N|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep|I|N|N|
|ICE_Quadrupole_Moment|Y|isotropicQuadMoment|D|N|N<br>a.u.|
|[Quadrupole_Moment]||quadElecContrib|AD|N|N<br>Electronic contribution.<br>Order:<br>XX, YY, ZZ,|
||||||XY, XZ, YZ|
|||quadNucContrib|AD|N|N<br>Nuclear contribution.|
||||||Order: XX, YY, ZZ,|
||||||XY, XZ, YZ|
|||quadTotal|AD|N|N<br>Total. Order: XX, YY,|
||||||ZZ, XY, XZ, YZ|
|||quadDiagonalized|AD|N|N<br>The diagonalized tensor<br>a.u.|
|||doAtomicQuad|B|N|N|
|||atomicQuad|AD|Y|N<br>Atomic<br>quadrupoles|
||||||(NAtoms * XX, YY, ZZ,<br>|
||||S|N|XY, XZ, YZ)<br>N|
|||Method<br>Level|S|N|N|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep|I|N|N|
|ICE_A_Tensor[A_Tensor]|Y|numOfNucs|I|N|N<br>Number of active nuclei|
|||Method|S|N|N|
|||Level|S<br>|N<br>|N<br>|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep|I|N|N|
|||NUC|I|N|Y<br>Index of the nuclei|
|||Elem|I|N|Y<br>Atomic number of the|
||||||nuclei|
|||Isotope|D|N|Y<br>Atomic mass|
|||I|D|N|Y<br>Spin of the nuclei|
|||PFAC|D|N|Y<br>Prefactor PFAC=alpha**2**|
||||||*** ge * gN * be * bN (in**|
||||||**MHz.au**3)|
|||ARaw|AD|N|Y<br>Raw tensor|
|||AEigenvalues<br>|AD<br>|N<br>|Y<br>Eigenvalues<br><br>|
|||orientation<br>AIso|AD<br>D|N<br>N|Y<br>Eigenvectors<br>Y|

continues on next page 

Table 9.3 – continued from previous page 

|ICE_Chemical_Shift[Chemical_Sh|ift]<br>Y|numOfNucs<br>Method|I<br>S|N<br>N|N<br>N||
|---|---|---|---|---|---|---|
|||Level|S|N|N||
|||Mult<br>|I<br>|N<br>|N<br>||
|||State|I<br>|N<br>|N<br>||
|||Irrep<br>NUC|I<br>I|N<br>N|N<br>Y|Index of the nuclei|
|||Elems|I|N|Y|<br>Atomic number of the<br>nuclei|
|||SDSO|AD|N|Y|Diamagnetic contribu-<br>tion|
|||SPSO|AD|N|Y|Paramagnetic contribu-<br>|
|||STot|AD|N|Y|tion<br>Total tensor|
|||orientation|AD|N|Y|Eigenvectors|
|||sTotEigen<br>|AD<br>D|N<br>N|Y<br>Y|Eigenvalues|
|||siso<br>saniso|D|N|Y||
|ICE_D_Tensor[D_Tensor]|Y|d_raw|AD|N|N||
|||d_eigenvalues|AD|N|N||
|||d_eigenvectors|AD|N|N||
|||D<br>E|D<br>D|N<br>N|N<br>N||
|||Method<br>l|S<br>S|N<br>N|N<br>N||
|||Leve<br>Mult|I|N|N||
|||State|I|N|N||
|||Irrep|I|N|N||
|ICE_G_Tensor[G_Tensor]|Y|g_matrix|AD|N|N||
|||g_elec|D|N|N|The free electron g-value<br>contribution|
|||g_RMC|D|N|N|The reduced mass cor-<br>|
|||||||rection|
|||gDSO|AD|N|N||
|||_<br>g_PSO|AD|N|N||
|||g_Tot|AD|N|N||
|||g_iso|D<br>|N<br>|N<br>||
|||Delta_g|AD|N|N||
|||Deltagiso|D|N|N||
|||__<br>orientation|AD<br>|N|N||
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult|I|N|N||
|||State<br>Irrep|I<br>I|N<br>N|N<br>N||
|ICE_Spin_Spin_Coupling|Y|numOfNucPairs|I|N|N|Number of nuclei pairs to|
|[Spin_Spin_Coupling]||||||calculate<br>|
|||numOfNucPairsDSO|I|N|N|number of nuclear pairs|
|||||||to calculate DSO|
|||numOfNucPairsPSO|I|N|N|number of nuclear pairs<br>to calculate PSO|
|||numOfNucPairsFC|I|N|N|number of nuclear pairs<br>|
|||||||to calculate FC|
|||numOfNucPairsSD|I|N|N|number of nuclear pairs|
|||||||<br>t llt SD|
|||numOfNucPairsSD_FC|I|N|N|o cacuae<br>number of nuclear pairs<br>to calculate SD/FC|
|||pairsInfo|AI|N|N|<br>Pairs Info: Col1->Index|
|||||||of<br>A.<br>Col2->Atom.<br>Num. of A. Col3->Index|
|||||||of<br>B.<br>Col4->Atom.<br>Numof B|
|||pairsDistances|AD|N|N|. .<br>The distances of each|
||||AD|N|N|pair<br>Th SiSi li|
|||pairsTotalSSCIso||||e pn-pn coupng<br>|
|||Method|S<br>|N<br>|N<br>|constant for each pair|
|||Level|S|N|N||
|||Mult<br>|I<br>|N<br>|N<br>||
|||State<br>Irrep|I<br>I|N<br>N|N<br>N||

continues on next page 

Table 9.3 – continued from previous page 

<!-- Start of picture text -->
ICE_Absorption_Spectrum Y Method I N N<br>[Absorption_Spectrum] RelCorrection I N N Type of relativistic<br>treatment in QDPT.<br>0->Unknow, 1->None,<br>2->SOC, 3->SSC,<br>4->SOC/SSC<br>DensType I N N Type of density<br>(electron/spin …).<br>0->Unknow, 1-<br>>Electronic, 2->Spin,<br>3->Trans/Electronic,<br>4->Tran/Spin<br>DeriType I N N Type of derivative<br>(w.r.t. to what pertur-<br>bation). 0->Unknown,<br>1->No Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad, 4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad<br>DensLevel I N N // Source of density:<br>relaxed, unrelaxed,<br>… 0->Unknown,<br>1->Linearized, 2-<br>>Unrelaxed, 3->Relaxed<br>Density_name S N N<br>Representation S N N Possible values: Un-<br>known, Length, Velocity<br>PointGroup S N N<br>DoHigherMoments B N N<br>NTrans I N N<br>ExcitationEnergies AD N N<br>States AI N N The initial and Final<br>states. Col1: Initial State<br>Col2: Initial Irrep Col3:<br>Final State Col4: Final<br>Irrep<br>Multiplicities AD N N Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state<br>Temperature D N N<br>continues on next page<br><!-- End of picture text -->

Table 9.3 – continued from previous page 

<!-- Start of picture text -->
ICE_ECD_Spectrum [ECD_Spectrum] Y Method I N N<br>RelCorrection I N N Type of relativistic<br>treatment in QDPT.<br>0->Unknow, 1->None,<br>2->SOC, 3->SSC,<br>4->SOC/SSC<br>DensType I N N Type of density<br>(electron/spin …).<br>0->Unknow, 1-<br>>Electronic, 2->Spin,<br>3->Trans/Electronic,<br>4->Tran/Spin<br>DeriType I N N Type of derivative<br>(w.r.t. to what pertur-<br>bation). 0->Unknown,<br>1->No Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad, 4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad<br>DensLevel I N N // Source of density:<br>relaxed, unrelaxed,<br>… 0->Unknown,<br>1->Linearized, 2-<br>>Unrelaxed, 3->Relaxed<br>Density_name S N N<br>Representation S N N Possible values: Un-<br>known, Length, Velocity<br>PointGroup S N N<br>DoHigherMoments B N N<br>NTrans I N N<br>ExcitationEnergies AD N N<br>States AI N N The initial and Final<br>states. Col1: Initial State<br>Col2: Initial Irrep Col3:<br>Final State Col4: Final<br>Irrep<br>Multiplicities AD N N Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state<br>Temperature D N N<br>Calculation_Info N Mult I N N<br>Charge I N N<br>NumOfAtoms I N N<br>NumOfElectrons I N N<br>NumOfBasisFuncts I N N<br>NumOfAuxCBasisFuncts I N N<br>NumOfAuxJBasisFuncts I N N<br>NumOfAuxJKBasisFuncts I N N<br>NumOfCABSBasisFuncts I N N<br>Single_Point_Data N FinalEnergy D N N Final single point energy<br>Converged B N N<br><!-- End of picture text -->

continues on next page 

# Table 9.3 – continued from previous page 

<!-- Start of picture text -->
LFT_Absorption_Spectrum Y Method I N N<br>[Absorption_Spectrum] RelCorrection I N N Type of relativistic<br>treatment in QDPT.<br>0->Unknow, 1->None,<br>2->SOC, 3->SSC,<br>4->SOC/SSC<br>DensType I N N Type of density<br>(electron/spin …).<br>0->Unknow, 1-<br>>Electronic, 2->Spin,<br>3->Trans/Electronic,<br>4->Tran/Spin<br>DeriType I N N Type of derivative<br>(w.r.t. to what pertur-<br>bation). 0->Unknown,<br>1->No Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad, 4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad<br>DensLevel I N N // Source of density:<br>relaxed, unrelaxed,<br>… 0->Unknown,<br>1->Linearized, 2-<br>>Unrelaxed, 3->Relaxed<br>Density_name S N N<br>Representation S N N Possible values: Un-<br>known, Length, Velocity<br>PointGroup S N N<br>DoHigherMoments B N N<br>NTrans I N N<br>ExcitationEnergies AD N N<br>States AI N N The initial and Final<br>states. Col1: Initial State<br>Col2: Initial Irrep Col3:<br>Final State Col4: Final<br>Irrep<br>Multiplicities AD N N Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state<br>Temperature D N N<br>continues on next page<br><!-- End of picture text -->

Table 9.3 – continued from previous page 

<!-- Start of picture text -->
LFT_ECD_Spectrum [ECD_Spectrum] Y Method I N N<br>RelCorrection I N N Type of relativistic<br>treatment in QDPT.<br>0->Unknow, 1->None,<br>2->SOC, 3->SSC,<br>4->SOC/SSC<br>DensType I N N Type of density<br>(electron/spin …).<br>0->Unknow, 1-<br>>Electronic, 2->Spin,<br>3->Trans/Electronic,<br>4->Tran/Spin<br>DeriType I N N Type of derivative<br>(w.r.t. to what pertur-<br>bation). 0->Unknown,<br>1->No Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad, 4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad<br>DensLevel I N N // Source of density:<br>relaxed, unrelaxed,<br>… 0->Unknown,<br>1->Linearized, 2-<br>>Unrelaxed, 3->Relaxed<br>Density_name S N N<br>Representation S N N Possible values: Un-<br>known, Length, Velocity<br>PointGroup S N N<br>DoHigherMoments B N N<br>NTrans I N N<br>ExcitationEnergies AD N N<br>States AI N N The initial and Final<br>states. Col1: Initial State<br>Col2: Initial Irrep Col3:<br>Final State Col4: Final<br>Irrep<br>Multiplicities AD N N Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state<br>Temperature D N N<br>A_Tensor Y numOfNucs I N N Number of active nuclei<br>Method S N N<br>Level S N N<br>Mult I N N<br>State I N N<br>Irrep I N N<br>NUC I N Y Index of the nuclei<br>Elem I N Y Atomic number of the<br>nuclei<br>Isotope D N Y Atomic mass<br>I D N Y Spin of the nuclei<br>PFAC D N Y Prefactor PFAC=alpha 2<br>* ge * gN * be * bN (in<br>MHz.au 3)<br>ARaw AD N Y Raw tensor<br>AEigenvalues AD N Y Eigenvalues<br>orientation AD N Y Eigenvectors<br>AIso D N Y<br><!-- End of picture text -->

continues on next page 

Table 9.3 – continued from previous page 

|A_Tensor_Deri1<br>Y|NAtoms<br>numOfNucs|I<br>I|N<br>N|N<br>Number of atoms<br>N<br>Number of active nuclei|
|---|---|---|---|---|
||Method|S|N|<br>N|
||Level<br>|S<br>|N<br>|N<br>|
||Mult|I|N|N|
||State<br>|I<br>I|N<br>N|N<br>N|
||Irrep<br>NUC|I|N|Y<br>Index of the nuclei|
||Elem|I|N|Y<br>Atomic number of the<br>nuclei|
||Isotope<br>|D<br>|N<br>|Y<br>Atomic mass<br><br>|
||I|D|N|Y<br>Spin of the nuclei|
||PFAC|D|N|Y<br>Prefactor PFAC=alpha**2**|
|||||*** ge * gN * be * bN (in**<br>**MHz.au**3)|
||AisoDeri1Raw|AD|N|Y<br>Derivative of Aiso: d1x<br><br>MHz<br>|
|||||d1y d1z… d3Nx d3Ny<br>d3Nz<br>Bohr-<br>1|
||AdipDeri1Raw|AD|N|Y<br>Derivative<br>of<br>Adip:<br>MHz|
|||||rows: d1x d1y d1z…<br>Bohr-|
|||||d3Nx d3Ny d3Nz (ge-<br><br>1|
|||||ometric perturbation),|
|||||cols:<br>xx yy zz xy|
|||||,,,,<br>xz,<br>yz<br>(spin-dipolar<br>perturbation)|
|Chemical_Shift<br>Y|numOfNucs|I<br>|N<br>|N<br>|
||Method<br>Level|S<br>S|N<br>N|N<br>N|
||Mult|I|N|N|
||State<br>Irrep|I<br>I|N<br>N|N<br>N|
||NUC|I|N|Y<br>Index of the nuclei|
||Elems|I|N|Y<br>Atomic number of the<br>nuclei|
||SDSO|AD|N|Y<br>Diamagnetic contribu-|
|||||<br>tion|
||SPSO|AD|N|Y<br>Paramagnetic contribu-<br>i|
||STot|AD|N|ton<br>Y<br>Total tensor|
||orientation<br>|AD<br>|N<br>|Y<br>Eigenvectors<br><br>|
||sTotEigen<br>siso|AD<br>D|N<br>N|Y<br>Eigenvalues<br>Y|
||saniso|D|N|Y|
|D_Tensor<br>Y|d_raw|AD|N|N|
||d_eigenvalues|AD|N|N|
||d_eigenvectors|AD|N|N|
||D<br>E|D<br>D|N<br>N|N<br>N|
||Method|S|N|N|
||Level|S|N|N|
||Mult|I|N|N|
||State|I<br>|N<br>|N<br>|
||Irrep|I|N|N|
|G_Tensor<br>Y|g_matrix<br>|AD<br>|N<br>|N<br><br>|
||g_elec|D|N|N<br>The free electron g-value|
|||||contribution|
||g_RMC|D|N|N<br>The reduced mass cor-<br>|
|||||rection|
||g_DSO<br>|AD<br>|N<br>|N<br>|
||g_PSO<br>gTot|AD<br>AD|N<br>N|N<br>N|
||_<br>g_iso|D|N|N|
||Delta_g|AD|N|N|
||Delta_g_iso|D<br>|N<br>|N<br>|
||orientation|AD|N|N|
||Method|S|N|N|
||Level|S|N|N|
||Mult<br>|I<br>I|N<br>N|N<br>N|
||State<br>Irrep|I|N|N|

continues on next page 

|Table 9.3 – continued frompreviou|spage|||
|---|---|---|---|
|“<br>Y<br>mag_matrix<br>mag_DSO|AD<br>AD|N<br>N|N<br>N|
|mag_PSO|AD|N|N|
|mag_Tot|AD|N|N|
|mag_iso<br>|D<br>|N<br>|N<br>|
|orientation|AD<br>|N<br>|N<br>|
|Method|S<br>|N<br>|N<br>|
|Level|S|N|N|
|Mult<br>State|I<br>I|N<br>N|N<br>N|
|Irrep|I|N|N|
|Spin_Spin_Coupling<br>Y<br>numOfNucPairs|I|N|N<br>Number of nuclei pairs to<br>|
||||calculate|
|numOfNucPairsDSO|I|N|N<br>number of nuclear pairs|
||||to calculate DSO|
|numOfNucPairsPSO|I|N|N<br>number of nuclear pairs|
||||to calculate PSO|
|numOfNucPairsFC|I|N|N<br>number of nuclear pairs|
||||to calculate FC|
|numOfNucPairsSD|I|N|N<br>number of nuclear pairs|
||||to calculate SD|
|numOfNucPairsSD_FC|I|N|N<br>number of nuclear pairs|
||||to calculate SD/FC|
|pairsInfo|AI|N|N<br>Pairs Info: Col1->Index|
||||of<br>A.<br>Col2->Atom.<br>|
||||Num. of A. Col3->Index<br>of<br>B.<br>Col4->Atom.|
||||Num. of B.|
|pairsDistances|AD|N|N<br>The distances of each|
||||pair|
|pairsTotalSSCIso|AD|N|N<br>The Spin-Spin coupling|
||||constant for each pair|
|Method|S|N|N|
|Level|S|N|N|
|Mult|I|N|N|
|State|I|N|N|
|Irrep|I|N|N|
|MCRPA_Dipole_Moment[Dipole_Moment]<br>Y<br>dipoleMagnitude|D|N|N<br>a.u.|
|dipoleElecContrib|AD|N|N<br>Electronic contribution|
|dipoleNucContrib|AD|N|N<br>Nuclear contribution|
|dipoleTotal<br>doAtomicDipole|AD<br>B|N<br>N|N<br>Total<br>N|
|atomicDipole|AD|Y|N<br>Atomic dipoles (NAtoms|
||||<br>* X,Y,Z)|
|Method|S|N|N|
|Level|S|N|N|
|Mult<br>|I<br>|N<br>|N<br>|
|State|I|N|N|
|Irrep|I|N|N|
|MCRPA_EFG_Tensor[EFG_Tensor]<br>Y<br>numOfNucs|I<br>|N<br>|N<br>Number of active nuclei<br>|
|Method<br>Level|S<br>S|N<br>N|N<br>N|
|Mult|I|N|N|
|State|I|N|N|
|Irrep<br>NUC|I<br>I|N<br>N|N<br>Y<br>Index of the nuclei|
|Elems|I|N|Y<br>Atomic number of the|
||||nuclei|
|Isotope|D|N|Y<br>Atomic mass|
|I|D|N|Y<br>Spin of the nuclei|
|QFAC|D|N|Y<br>Prefactor|
|V|AD|N|Y<br>Raw tensor|
|VEigenvalues<br>|AD<br>|N<br>|Y<br>Eigenvalues<br><br>|
|orientation<br>VIso|AD<br>D|N<br>N|Y<br>Eigenvectors<br>Y|

continues on next page 

|MCRPAPolarizability|Table 9.3 – continued frompreviou<br>Y<br>isotropicPolar|spage<br>D|N|N|
|---|---|---|---|---|
|_<br>||A|||
|[Polarizability]|rawCartesian<br>diagonalizedTensor|D<br>AD|N<br>N|N<br>a.u<br>N|
||orientation|AD<br>|N<br>|N<br>|
||doAtomicPolar<br>|B<br>AD|N<br>Y|N<br>N<br>Ai ii l|
||atomicPolarIso|||tomc stotropc poar-<br>izabilities|
||Method|S|N|N|
||Level|S|N|N|
||Mult<br>|I<br>|N<br>|N<br>|
||State|I|N|N|
||Irrep|I|N|N|
|MCRPA_Quadrupole_Moment|Y<br>isotropicQuadMoment|D|N|N<br>a.u.|
|[Quadrupole_Moment]|quadElecContrib|AD|N|N<br>Electronic contribution.<br>Order:<br>XX, YY, ZZ,<br>XY, XZ, YZ|
||quadNucContrib|AD|N|N<br>Nuclear contribution.<br>|
|||||Order: XX, YY, ZZ,|
|||||XY, XZ, YZ|
||quadTotal|AD|N|<br>N<br>Total. Order: XX, YY,|
|||||ZZ, XY, XZ, YZ|
||quadDiagonalized|AD|N|N<br>The diagonalized tensor<br>a.u.|
||doAtomicQuad|B|N|N|
||atomicQuad|AD|Y|N<br>Atomic<br>quadrupoles<br>|
|||||(NAtoms * XX, YY, ZZ,<br>XY, XZ, YZ)|
||Method|S|N|N|
||Level|S|N|N|
||Mult|I|N|N|
||State<br>Irrep|I<br>I|N<br>N|N<br>N|
|MCRPA_A_Tensor[A_Tensor]|Y<br>numOfNucs|I|N|N<br>Number of active nuclei|
||Method|S|N|N|
||Level|S|N|N|
||Mult|I|N|N|
||State|I|N|N|
||Irrep|I<br>|N<br>|N<br><br>|
||NUC|I|N|Y<br>Index of the nuclei|
||Elem|I|N|Y<br>Atomic number of the<br>nuclei|
||Isotoe|D|N|Y<br>Atomic mass|
||p<br>I|D|N|<br>Y<br>Spin of the nuclei|
||PFAC|D|N|Y<br>PrefactorPFAC=alpha**2**|
|||||<br>*** ge * gN * be * bN (in**|
|||||**MHz.au**3)|
||ARaw|AD|N|Y<br>Raw tensor|
||AEigenvalues|AD|N|Y<br>Eigenvalues|
||orientation|AD|N|Y<br>Eigenvectors|
||AIso|D|N|Y|
|MCRPA_Chemical_Shift|Y<br>numOfNucs|I<br>|N|N|
|[Chemical_Shift]|Method|S|N|N|
||Level<br>Mult|S<br>I|N<br>N|N<br>N|
||State<br>|I<br>|N<br>|N<br>|
||Irrep|I|N|N|
||NUC|I|N|Y<br>Index of the nuclei|
||Elems|I|N|Y<br>Atomic number of the<br>nuclei|
|||AD|N|Y<br>Diti tib|
||SDSO|||amagnec conru-<br>|
||SPSO|AD|N|tion<br>Y<br>Paramagnetic contribu-<br>|
||STot|AD|N|tion<br>Y<br>Total tensor|
||orientation|AD|N|Y<br>Eigenvectors|
||sTotEigen<br>|AD<br>|N<br>|Y<br>Eigenvalues<br>|
||siso<br>saniso|D<br>D|N<br>N|Y<br>Y|

continues on next page 

||Table 9|.3 – continued frompreviou|spage||||
|---|---|---|---|---|---|---|
|MCRPA_D_Tensor[D_Tensor]|Y|d_raw|AD|N|N||
|||d_eigenvalues|AD|N|N||
|||d_eigenvectors|AD|N|N||
|||D|D|N|N||
|||E|D|N|N||
|||Method|S|N|N||
|||Level|S<br>|N<br>|N<br>||
|||Mult|I|N|N||
|||State|I<br>|N<br>|N<br>||
|||Irrep|I|N|N||
|MCRPA_G_Tensor[G_Tensor]|Y|g_matrix|AD|N|N||
|||g_elec|D|N|N|The free electron g-value<br>contribution|
|||g_RMC|D|N|N|The reduced mass cor-|
|||||||rection|
|||g_DSO|AD|N|N||
|||g_PSO|AD|N|N||
|||g_Tot|AD|N|N||
|||g_iso|D|N|N||
|||Delta_g|AD|N|N||
|||Delta_g_iso|D|N|N||
|||orientation|AD|N|N||
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult|I|N|N||
|||State|I|N|N||
|||Irrep|I|N|N||
|MCRPA_Spin_Spin_Coupling|Y|numOfNucPairs|I|N|N|Number of nuclei pairs to|
|[Spin_Spin_Coupling]||||||calculate|
|||numOfNucPairsDSO|I|N|N|number of nuclear pairs<br>to calculate DSO|
|||numOfNucPairsPSO|I|N|N|number of nuclear pairs|
|||||||to calculate PSO|
|||numOfNucPairsFC|I|N|N|number of nuclear pairs<br>to calculate FC|
|||numOfNucPairsSD|I|N|N|number of nuclear pairs|
|||||||to calculate SD|
|||numOfNucPairsSD_FC|I|N|N|number of nuclear pairs|
|||||||to calculate SD/FC|
|||pairsInfo|AI|N|N|Pairs Info: Col1->Index<br><br><br>|
|||||||of<br>A.<br>Col2->Atom.|
|||||||Num. of A. Col3->Index|
|||||||of<br>B.<br>Col4->Atom.|
|||||||Num. of B.|
|||pairsDistances|AD|N|N|The distances of each|
|||||||pair|
|||pairsTotalSSCIso|AD|N|N|The Spin-Spin coupling|
|||||||constant for each pair|
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult|I|N|N||
|||State|I|N|N||
|||Irrep|I|N|N||

continues on next page 

# Table 9.3 – continued from previous page 

<!-- Start of picture text -->
MCRPA_Absorption_Spectrum Y Method I N N<br>[Absorption_Spectrum] RelCorrection I N N Type of relativistic<br>treatment in QDPT.<br>0->Unknow, 1->None,<br>2->SOC, 3->SSC,<br>4->SOC/SSC<br>DensType I N N Type of density<br>(electron/spin …).<br>0->Unknow, 1-<br>>Electronic, 2->Spin,<br>3->Trans/Electronic,<br>4->Tran/Spin<br>DeriType I N N Type of derivative<br>(w.r.t. to what pertur-<br>bation). 0->Unknown,<br>1->No Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad, 4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad<br>DensLevel I N N // Source of density:<br>relaxed, unrelaxed,<br>… 0->Unknown,<br>1->Linearized, 2-<br>>Unrelaxed, 3->Relaxed<br>Density_name S N N<br>Representation S N N Possible values: Un-<br>known, Length, Velocity<br>PointGroup S N N<br>DoHigherMoments B N N<br>NTrans I N N<br>ExcitationEnergies AD N N<br>States AI N N The initial and Final<br>states. Col1: Initial State<br>Col2: Initial Irrep Col3:<br>Final State Col4: Final<br>Irrep<br>Multiplicities AD N N Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state<br>Temperature D N N<br>continues on next page<br><!-- End of picture text -->

<!-- Start of picture text -->
Table 9.3 – continued from previous page<br>MCRPA_ECD_Spectrum [ECD_Spectrum] Y Method I N N<br>RelCorrection I N N Type of relativistic<br>treatment in QDPT.<br>0->Unknow, 1->None,<br>2->SOC, 3->SSC,<br>4->SOC/SSC<br>DensType I N N Type of density<br>(electron/spin …).<br>0->Unknow, 1-<br>>Electronic, 2->Spin,<br>3->Trans/Electronic,<br>4->Tran/Spin<br>DeriType I N N Type of derivative<br>(w.r.t. to what pertur-<br>bation). 0->Unknown,<br>1->No Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad, 4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad<br>DensLevel I N N // Source of density:<br>relaxed, unrelaxed,<br>… 0->Unknown,<br>1->Linearized, 2-<br>>Unrelaxed, 3->Relaxed<br>Density_name S N N<br>Representation S N N Possible values: Un-<br>known, Length, Velocity<br>PointGroup S N N<br>DoHigherMoments B N N<br>NTrans I N N<br>ExcitationEnergies AD N N<br>States AI N N The initial and Final<br>states. Col1: Initial State<br>Col2: Initial Irrep Col3:<br>Final State Col4: Final<br>Irrep<br>Multiplicities AD N N Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state<br>Temperature D N N<br><!-- End of picture text -->

<!-- Start of picture text -->
continues on next page<br><!-- End of picture text -->

Table 9.3 – continued from previous page 

|MDCI_Energies[Energy]|Y|numOfEl<br>OfCEl|I<br>I|N<br>N|N<br>N|
|---|---|---|---|---|---|
|||numorr<br>numOfAlphaCorrEl|I|N|N|
|||numOfBetaCorrEl|I|N|N|
|||refEnergy|AD|N|N<br>Reference Energy|
|||corrEnergy|AD|N|N<br>Total Correlation Energy|
|||aaCorrEn|AD|N|<br>N<br>Alpha-Alpha Pairs Cor-<br>|
|||bbCorrEn|AD|N|relation Energy (No (T))<br>N<br>Beta-Beta Pairs Correla-|
||||||tion Energy (No (T))|
|||abCorrEn|AD|N|N<br>Alpha-Beta Pairs Corre-<br>|
||||||lation Energy (No (T))|
|||CorrDS|AD|Y|N<br>Singlet pairs energy of<br>|
||||||double amplitudes (No<br>(T))|
|||CorrDT|AD|Y|N<br>Triplet pairs energy of<br>double amplitudes (No|
||||||<br>(T))|
|||CorrSS|AD|Y|N<br>Singlet pairs energy of|
||||||quadratic single ampli-<br>tudes (No (T))|
|||CorrST|AD|Y|N<br>Triplet pairs energy of<br>|
||||||quadratic single ampli-<br>tudes (No (T))|
|||triplesEnergy|AD|N|<br>N<br>Triples Correction En-|
|||Method|S<br>|N<br>|ergy<br>N<br><br>|
|||totalEnergy|AD|N|N<br>Total energy of each state|
|||Mult|AI<br>|Y<br>|N<br>Multiplicity of each state<br><br>|
|||Irrep|AI|Y|N<br>Irreducible representa-|
||||||tion of each state|
|||RelCorr|S|Y|N<br>Relativistic correction|
||||||(SOC and/or SSC)|
|||NBlocks|I|Y|<br>N<br>Number of multiplicity|
||||||blocks|
|||NRoots|AI|Y|N<br>Number of roots in each<br>|
|||NTotalRoots|I|Y|block<br>N<br>Total number of roots|
|||Block|AI|Y|<br>N<br>Block index of each state|
|||Root|AI|Y|N<br>Root index within the<br>block|
|||FollowIRoot|I|Y|N<br>Index of the followed|
||||||root|
|||AvgMult|AD|Y|N<br>Average multiplicity of|
||||||each<br>SO-/SS-coupled<br>state|
|||S2|AD|Y|N<br><S**2> expectation|
||||||<br>value, ideal: (Mult-|
||||||1)*(Mult+1)/4|
|MDCI_Nuc_Gradient[Nuclear_Gradient]|Y|NAtoms|I|N|N|
|||gradNorm<br>d|D<br>AD|N<br>N|N<br>N|
|||gra<br>Method|S|N|N|
|||Level|S<br>|N<br>|N<br>|
|||Mult|I|N|N|
|||State<br>Irrep|I<br>I|N<br>N|N<br>N|
|MDCI_Dipole_Moment[Dipole_Moment]|Y|dipoleMagnitude<br>dilElCib|D<br>AD|N<br>N|N<br>a.u.<br>N<br>Elti tibti|
|||poeecontr<br>dipoleNucContrib|AD|N|ecronc conruon<br>N<br>Nuclear contribution|
|||dipoleTotal|AD<br>|N<br>|N<br>Total<br>|
|||doAtomicDipole|B|N|N|
|||atomicDiole|AD|Y|N<br>Atomic dioles (NAtoms|
|||p|||p<br>* X,Y,Z)|
|||Method|S|N|N|
|||Level|S|N|N|
|||Mult<br>|I<br>I|N<br>N|N<br>N|
|||State<br>Irrep|I|N|N|

continues on next page 

Table 9.3 – continued from previous page 

|MDCI_EFG_Tensor[EFG_Tensor]|Y|numOfNucs<br>Method|I<br>S|N<br>N|N<br>Number of active nuclei<br>N|
|---|---|---|---|---|---|
|||Level|S|N|N|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep|I|N|N|
|||NUC|I<br>|N<br>|Y<br>Index of the nuclei<br><br>|
|||Elems|I|N|Y<br>Atomic number of the|
||||||nuclei|
|||Isotope|D|N|Y<br>Atomic mass|
|||I|D|N|Y<br>Spin of the nuclei|
|||QFAC|D|N|Y<br>Prefactor|
|||V|AD|N|Y<br>Raw tensor|
|||VEigenvalues|AD|N|Y<br>Eigenvalues|
|||orientation|AD|N|Y<br>Eigenvectors|
|||VIso|D|N|Y|
||Y||D|N|N|
|MDCI_Polarizability[Polarizabi|lity]<br>|isotropicPolar||||
|||rawCartesian|AD|N|N<br>a.u|
|||diagonalizedTensor|AD|N|N|
|||orientation|AD|N|N|
|||doAtomicPolar|B|N|N|
|||atomicPolarIso|AD|Y|N<br>Atomic istotropic polar-<br>|
||||||izabilities|
|||Method|S|N|N|
|||Level|S|N|N|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep|I|N|N|
|MDCI_Quadrupole_Moment|Y|isotropicQuadMoment|D|N|N<br>a.u.|
|[Quadrupole_Moment]||quadElecContrib|AD|N|N<br>Electronic contribution.|
||||||Order:<br>XX, YY, ZZ,|
||||||XY, XZ, YZ|
|||quadNucContrib|AD|N|N<br>Nuclear contribution.|
||||||Order: XX, YY, ZZ,|
||||||XY, XZ, YZ|
|||quadTotal|AD|N|N<br>Total. Order: XX, YY,|
||||||ZZ, XY, XZ, YZ|
|||quadDiagonalized|AD|N|N<br>The diagonalized tensor<br>a.u.|
|||doAtomicQuad|B|N|N|
|||atomicQuad|AD|Y|N<br>Atomic<br>quadrupoles|
||||||(NAtoms * XX, YY, ZZ,<br>|
||||S|N|XY, XZ, YZ)<br>N|
|||Method<br>Level|S|N|N|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep|I|N|N|
|MDCI_A_Tensor[A_Tensor]|Y|numOfNucs|I|N|N<br>Number of active nuclei|
|||Method|S|N|N|
|||Level|S<br>|N<br>|N<br>|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep|I|N|N|
|||NUC|I|N|Y<br>Index of the nuclei|
|||Elem|I|N|Y<br>Atomic number of the|
||||||nuclei|
|||Isotope|D|N|Y<br>Atomic mass|
|||I|D|N|Y<br>Spin of the nuclei|
|||PFAC|D|N|Y<br>Prefactor PFAC=alpha**2**|
||||||*** ge * gN * be * bN (in**|
||||||**MHz.au**3)|
|||ARaw|AD|N|Y<br>Raw tensor|
|||AEigenvalues<br>|AD<br>|N<br>|Y<br>Eigenvalues<br><br>|
|||orientation<br>AIso|AD<br>D|N<br>N|Y<br>Eigenvectors<br>Y|

continues on next page 

Table 9.3 – continued from previous page 

|MDCI_Chemical_Shift[Chemical_S|hift]<br>Y|numOfNucs<br>Method|I<br>S|N<br>N|N<br>N||
|---|---|---|---|---|---|---|
|||Level|S|N|N||
|||Mult<br>|I<br>|N<br>|N<br>||
|||State|I<br>|N<br>|N<br>||
|||Irrep<br>NUC|I<br>I|N<br>N|N<br>Y|Index of the nuclei|
|||Elems|I|N|Y|<br>Atomic number of the<br>nuclei|
|||SDSO|AD|N|Y|Diamagnetic contribu-<br>tion|
|||SPSO|AD|N|Y|Paramagnetic contribu-<br>|
|||STot|AD|N|Y|tion<br>Total tensor|
|||orientation|AD|N|Y|Eigenvectors|
|||sTotEigen<br>i|AD<br>D|N<br>N|Y<br>Y|Eigenvalues|
|||sso<br>saniso|D|N|Y||
|MDCI_D_Tensor[D_Tensor]|Y|d_raw|AD|N|N||
|||d_eigenvalues|AD|N|N||
|||d_eigenvectors|AD|N|N||
|||D<br>E|D<br>D|N<br>N|N<br>N||
|||Method<br>l|S<br>S|N<br>N|N<br>N||
|||Leve<br>Mult|I|N|N||
|||State|I|N|N||
|||Irrep|I|N|N||
|MDCI_G_Tensor[G_Tensor]|Y|g_matrix|AD|N|N||
|||g_elec|D|N|N|The free electron g-value<br>contribution|
|||g_RMC|D|N|N|The reduced mass cor-<br>|
|||||||rection|
|||gDSO|AD|N|N||
|||_<br>g_PSO|AD|N|N||
|||g_Tot|AD|N|N||
|||g_iso|D<br>|N<br>|N<br>||
|||Delta_g|AD|N|N||
|||Delta_g_iso<br>|D<br>|N<br>|N<br>||
|||orientation|AD<br>|N|N||
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult|I|N|N||
|||State<br>Irrep|I<br>I|N<br>N|N<br>N||
|MDCI_Spin_Spin_Coupling|Y|numOfNucPairs|I|N|N|Number of nuclei pairs to|
|[Spin_Spin_Coupling]||||||calculate<br>|
|||numOfNucPairsDSO|I|N|N|number of nuclear pairs|
|||||||to calculate DSO|
|||numOfNucPairsPSO|I|N|N|number of nuclear pairs<br>to calculate PSO|
|||numOfNucPairsFC|I|N|N|number of nuclear pairs<br>|
|||||||to calculate FC|
|||numOfNucPairsSD|I|N|N|number of nuclear pairs|
|||||||<br>t llt SD|
|||numOfNucPairsSD_FC|I|N|N|o cacuae<br>number of nuclear pairs<br>to calculate SD/FC|
|||pairsInfo|AI|N|N|<br>Pairs Info: Col1->Index|
|||||||of<br>A.<br>Col2->Atom.<br>Num. of A. Col3->Index|
|||||||of<br>B.<br>Col4->Atom.<br>Numof B|
|||pairsDistances|AD|N|N|. .<br>The distances of each|
||||AD|N|N|pair<br>Th SiSi li|
|||pairsTotalSSCIso||||e pn-pn coupng<br>|
|||Method|S<br>|N<br>|N<br>|constant for each pair|
|||Level|S|N|N||
|||Mult<br>|I<br>|N<br>|N<br>||
|||State<br>Irrep|I<br>I|N<br>N|N<br>N||

continues on next page 

Table 9.3 – continued from previous page 

<!-- Start of picture text -->
MDCI_Absorption_Spectrum Y Method I N N<br>[Absorption_Spectrum] RelCorrection I N N Type of relativistic<br>treatment in QDPT.<br>0->Unknow, 1->None,<br>2->SOC, 3->SSC,<br>4->SOC/SSC<br>DensType I N N Type of density<br>(electron/spin …).<br>0->Unknow, 1-<br>>Electronic, 2->Spin,<br>3->Trans/Electronic,<br>4->Tran/Spin<br>DeriType I N N Type of derivative<br>(w.r.t. to what pertur-<br>bation). 0->Unknown,<br>1->No Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad, 4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad<br>DensLevel I N N // Source of density:<br>relaxed, unrelaxed,<br>… 0->Unknown,<br>1->Linearized, 2-<br>>Unrelaxed, 3->Relaxed<br>Density_name S N N<br>Representation S N N Possible values: Un-<br>known, Length, Velocity<br>PointGroup S N N<br>DoHigherMoments B N N<br>NTrans I N N<br>ExcitationEnergies AD N N<br>States AI N N The initial and Final<br>states. Col1: Initial State<br>Col2: Initial Irrep Col3:<br>Final State Col4: Final<br>Irrep<br>Multiplicities AD N N Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state<br>Temperature D N N<br><!-- End of picture text -->

continues on next page 

Table 9.3 – continued from previous page 

|MDCI_ECD_Spectrum[ECD_Spectrum]<br>Y|Method<br>RelCorrection|I<br>I|N<br>N|N<br>N|Te<br>of<br>relativistic|
|---|---|---|---|---|---|
||||||yp<br><br><br>treatment<br>in<br>QDPT.<br>0->Unknow, 1->None,<br>2->SOC,<br>3->SSC,<br>4->SOC/SSC|
||DensType|I|N|N|Type<br>of<br>density<br>(electron/spin<br>…).|
||||||0->Unknow,<br>1-|
||||||>Electronic, 2->Spin,|
||||||<br>3->Trans/Electronic,|
||||||4->Tran/Spin|
||DeriType|I|N|N|Type<br>of<br>derivative<br>|
||||||(w.r.t. to what pertur-<br>bation)0->Unknown|
||||||. ,<br>1->No<br>Derivative,|
||||||2->Electric/Dipole,<br>3->Electric/Quad,<br>4-<br>>Magnetic/Dipole|
||||||,<br>5->Magnetic/Quad|
||DensLevel|I|N|N|//<br>Source<br>of<br>density:|
||||||relaxed,<br>unrelaxed,<br>…<br>0->Unknown,|
||||||1->Linearized,<br>2-|
||||||>Unrelaxed, 3->Relaxed|
||Density_name|S|N|N||
||Representation|S|N|N|Possible<br>values:<br>Un-|
||||||known, Length, Velocity|
||PointGroup|S|N|N||
||DoHigherMoments<br>|B<br>|N<br>|N<br>||
||NTrans<br>ExcitationEnergies|I<br>AD|N<br>N|N<br>N||
||States|AI|N|N|The<br>initial<br>and<br>Final|
||||||states. Col1: Initial State|
||||||Col2: Initial Irrep Col3:|
||||||Final State Col4: Final<br>Irrep|
||Multiplicities|AD|N|N|Col1: Multiplicity of the<br>initial state Col2: Multi-<br>i|
||Tt|D|N|N|plicity of the final state|
|MP2_Energies[Energy]<br>Y|emperaure<br>refEnergy|AD|N|N|Reference energy for|
||||||each state|
||corrEnergy|AD|N|N|<br>MP2 correlation energy<br>for each state|
||Method|S|N|N||
||totalEnergy|AD|N|N|Total energy of each state|
||Mult|AI|Y|N|Multiplicity of each state|
||Irrep|AI|Y|N|Irreducible representa-<br>|
||RelCorr|S|Y|N|tion of each state<br>Relativistic correction|
||||||(SOC and/or SSC)|
||NBlocks|I|Y|N|Number of multiplicity|
||||||blocks|
||NRoots|AI|Y|N|Number of roots in each<br>block|
||NTotalRoots|I|Y|N|Total number of roots|
||Block|AI<br>|Y<br>|N<br>|Block index of each state<br>|
||Root|AI|Y|N|Root index within the<br>block|
||FollowIRoot|I|Y|N|Index of the followed<br>root|
||AvgMult|AD|Y|N|Average multiplicity of<br><br>|
||||||each<br>SO-/SS-coupled<br>tt|
||S2|AD|Y|N|sae<br><S**2> expectation<br>lidll|
||||||vaue, ea: (Mut-<br>1)*(Mult+1)/4|

continues on next page 

Table 9.3 – continued from previous page 

|MP2_Nuc_Gradient[Nuclear_Gradient]<br>Y|NAtoms<br>radNorm|I<br>D|N<br>N|N<br>N|
|---|---|---|---|---|
||g<br>grad|AD|N|N|
||Method|S<br>|N<br>|N<br>|
||Level<br>Mlt|S<br>I|N<br>N|N<br>N|
||u<br>State|I|N|N|
|<br>|Irrep|I<br>|N<br>|N<br>|
|MP2_Dipole_Moment[Dipole_Moment]<br>Y|dipoleMagnitude|D<br>|N|N<br>a.u.<br>|
||dipoleElecContrib<br>|AD<br>|N<br>|N<br>Electronic contribution<br><br>|
||dipoleNucContrib|AD|N|N<br>Nuclear contribution|
||dipoleTotal<br>|AD<br>|N<br>|N<br>Total<br>|
||doAtomicDipole|B|N|N|
||atomicDiole|AD|Y|N<br>Atomic dipoles (NAtoms|
||p|||<br>* X,Y,Z)|
||Method|S|N|N|
||Level|S|N|N|
||Mult|I|N|N|
||State|I|N|N|
||Irrep|I|N|N|
|MP2_EFG_Tensor[EFG_Tensor]<br>Y|numOfNucs|I|N|N<br>Number of active nuclei|
||Method<br>Level|S<br>S|N<br>N|N<br>N|
||Mult|I<br>|N<br>|N<br>|
||State|I|N|N|
||Irrep|I|N|N|
||NUC|I|N|Y<br>Index of the nuclei|
||Elems|I|N|Y<br>Atomic number of the|
|||||nuclei|
||Isotope|D|N|Y<br>Atomic mass|
||I|D|N|Y<br>Sin of the nuclei|
||QFAC|D|N|p<br>Y<br>Prefactor|
||V|AD|N|Y<br>Raw tensor|
||VEigenvalues|AD|N|Y<br>Eigenvalues|
||orientation|AD|N|Y<br>Eigenvectors|
||VIso|D|N|Y|
|MP2_Polarizability[Polarizability]<br>Y|isotropicPolar|D|N|N|
||rawCartesian|AD|N|N<br>a.u|
||diagonalizedTensor|AD|N|N|
||orientation|AD|N|N|
||doAtomicPolar|B<br>|N<br>|N<br><br>|
||atomicPolarIso|AD|Y|N<br>Atomic istotropic polar-|
|||||izabilities|
||Method|S|N|N|
||Level|S|N|N|
||Mult|I|N|N|
||State<br>|I<br>|N<br>|N<br>|
||Irrep|I|N|N|
|MP2QuadrupoleMoment<br>Y|isotropicQuadMoment|D|N|N<br>a.u.|
|__<br>[Quadrupole_Moment]<br>|quadElecContrib|AD|N|N<br>Electronic contribution.<br>Order:<br>XX, YY, ZZ,<br>XY, XZ, YZ|
||quadNucContrib|AD|N|N<br>Nuclear contribution.|
|||||<br>Order: XX, YY, ZZ,|
|||||XY, XZ, YZ|
||quadTotal|AD|N|<br>N<br>Total. Order: XX, YY,|
|||||ZZ, XY, XZ, YZ|
||quadDiagonalized|AD|N|<br>N<br>The diagonalized tensor<br>a.u.|
||doAtomicQuad|B|N|N|
||atomicQuad|AD|Y|N<br>Atomic<br>quadrupoles|
|||||(NAtoms * XX, YY, ZZ,<br>XY XZ YZ)|
||Method|S|N|, ,<br>N|
||Level|S|N|N|
||Mult<br>|I<br>|N<br>|N<br>|
||State<br>Irrep|I<br>I|N<br>N|N<br>N|

continues on next page 

Table 9.3 – continued from previous page 

|MP2_A_Tensor[A_Tensor]|Y|numOfNucs<br>|I<br>S|N<br>N|N<br>N|Number of active nuclei|
|---|---|---|---|---|---|---|
|||Method<br>Level|S|N|N||
|||Mult|I|N|N||
|||State|I<br>|N<br>|N<br>||
|||Irrep<br>NUC|I<br>I|N<br>N|N<br>Y|Index of the nuclei|
|||Elem|I|N|Y|Atomic number of the<br>|
|||||||nuclei|
|||Isotope|D<br>|N<br>|Y<br>|Atomic mass<br>|
|||I|D|N|Y|Spin of the nuclei|
|||PFAC|D|N|Y|Prefactor PFAC=alpha**2**<br>|
|||||||*** ge * gN * be * bN (in**<br>**MHz.au**3)|
|||ARaw|AD|N|Y|Raw tensor|
|||AEigenvalues|AD|N|Y|Eigenvalues|
|||orientation|AD|N|Y|Eigenvectors|
|||AIso|D|N|Y||
|MP2_Chemical_Shift[Chemical_Shift]|Y|numOfNucs|I|N|N||
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult|I|N|N||
|||State|I|N|N||
|||Irrep|I|N|N||
|||NUC|I|N|Y|Index of the nuclei|
|||Elems|I|N|Y|Atomic number of the|
|||||||nuclei|
|||SDSO|AD|N|Y|Diamagnetic contribu-|
|||||||tion|
|||SPSO|AD|N|Y|Paramagnetic contribu-<br>tion|
|||STot|AD|N|Y|Total tensor|
|||orientation|AD|N|Y|Eigenvectors|
|||sTotEigen|AD|N|Y|Eigenvalues|
|||siso|D|N|Y||
|||saniso|D<br>|N<br>|Y<br>||
|MP2_D_Tensor[D_Tensor]|Y|d_raw|AD|N|N||
|||d_eigenvalues|AD|N|N||
|||d_eigenvectors|AD|N|N||
|||D|D|N|N||
|||E|D|N|N||
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult|I|N|N||
|||State|I|N|N||
|||Irrep|I|N|N||
|MP2_G_Tensor[G_Tensor]|Y|g_matrix|AD|N|N||
|||elec|D|N|N|The free electron -value|
|||g_||||g<br>contribution|
|||g_RMC|D|N|N|The reduced mass cor-|
|||||||rection|
|||g_DSO|AD|N|N||
|||g_PSO|AD<br>|N<br>|N<br>||
|||g_Tot|AD|N|N||
|||giso|D|N|N||
|||_<br>Delta_g|AD|N|N||
|||Delta_g_iso|D|N|N||
|||orientation|AD|N|N||
|||Method|S|N|N||
|||Level|S<br>|N<br>|N<br>||
|||Mult<br>Stt|I<br>I|N<br>N|N<br>N||
|||ae<br>Irrep|I|N|N||

continues on next page 

Table 9.3 – continued from previous page 

|MP2_Spin_Spin_Coupling<br>[SpinSpinCoupling]|Y|numOfNucPairs|I|N|N<br>Number of nuclei pairs to<br>calculate|
|---|---|---|---|---|---|
|__||numOfNucPairsDSO|I|N|N<br>number of nuclear pairs|
||||||<br>to calculate DSO|
|||numOfNucPairsPSO|I|N|N<br>number of nuclear pairs|
||||||to calculate PSO|
|||numOfNucPairsFC|I|N|N<br>number of nuclear pairs|
||||||to calculate FC|
|||numOfNucPairsSD|I|N|N<br>number of nuclear pairs<br>|
||||||to calculate SD|
|||numOfNucPairsSD_FC|I|N|N<br>number of nuclear pairs|
||||||to calculate SD/FC|
|||pairsInfo|AI|N|N<br>Pairs Info: Col1->Index<br><br><br>|
||||||of<br>A.<br>Col2->Atom.<br>Num. of A. Col3->Index|
||||||of<br>B.<br>Col4->Atom.<br>Num. of B.|
|||pairsDistances|AD|N|N<br>The distances of each<br>pair|
|||pairsTotalSSCIso|AD|N|N<br>The Spin-Spin coupling<br>|
||||||constant for each pair|
|||Method|S|N|N|
|||Level|S|N|N|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep<br>|I<br>|N<br>|N<br>|
|MP2_Absorption_Spectrum|Y|Method|I|N|N|
|[Absorption_Spectrum]||RelCorrection|I|N|N<br>Type<br>of<br>relativistic<br><br>i<br>DPT|
||||||treatment<br>n<br>Q.<br>|
||||||0->Unknow, 1->None,<br>2SOC<br>3SSC|
||||||->,<br>->,<br>4->SOC/SSC|
|||DensType|I|N|N<br>Type<br>of<br>density<br><br>|
||||||(electron/spin<br>…).<br>0->Unknow,<br>1-|
||||||>Electronic, 2->Spin,|
||||||3->Trans/Electronic,<br>|
||||||4->Tran/Spin|
|||DeriType|I|N|N<br>Type<br>of<br>derivative<br>|
||||||(w.r.t. to what pertur-|
||||||bation). 0->Unknown,<br><br>|
||||||1->No<br>Derivative,|
||||||2->Electric/Dipole,<br><br>|
||||||3->Electric/Quad,<br>4-|
||||||>Magnetic/Dipole|
||||||,<br>5->Magnetic/Quad|
|||DensLevel|I|N|N<br>//<br>Source<br>of<br>density:<br><br>|
||||||relaxed,<br>unrelaxed,|
||||||…<br>0->Unknown,<br><br>|
||||||1->Linearized,<br>2-|
||||||>Unrelaxed 3->Relaxed|
|||Density_name|S|N|,<br>N|
|||Representation|S|N|N<br>Possible<br>values:<br>Un-|
||||||known, Length, Velocity|
|||PointGroup<br>DoHigherMoments|S<br>B|N<br>N|N<br>N|
|||NTrans|I|N|N|
|||ExcitationEnergies|AD|N|N|
|||States|AI|N|N<br>The<br>initial<br>and<br>Final|
||||||states. Col1: Initial State|
||||||Col2: Initial Irrep Col3:|
||||||Final State Col4: Final<br>Irrep|
|||Multiplicities|AD|N|N<br>Col1: Multiplicity of the<br>|
||||||initial state Col2: Multi-|
|||Temperature|D|N|plicity of the final state<br>N|

continues on next page 

Table 9.3 – continued from previous page 

|MP2_ECD_Spectrum[ECD_Spectrum]|Y|Method<br>RlCti|I<br>I|N<br>N|N<br>N<br>T<br>f<br>ltiiti|
|---|---|---|---|---|---|
|||eorrecon|||ype<br>o<br>reavsc<br>treatment<br>in<br>QDPT.<br>0->Unknow, 1->None,<br>2->SOC,<br>3->SSC,|
||||||4->SOC/SSC|
|||DensType|I|N|N<br>Type<br>of<br>density<br><br>|
||||||(electron/spin<br>…).<br>0->Unknow,<br>1-<br>|
||||||>Electronic, 2->Spin,<br>3->Trans/Electronic,<br>|
||||||4->Tran/Spin|
|||DeriType|I|N|N<br>Type<br>of<br>derivative<br>|
||||||(w.r.t. to what pertur-<br>bation). 0->Unknown,|
||||||1->No<br>Derivative,|
||||||2->Electric/Dipole,|
||||||3->Electric/Quad,<br>4-<br>|
||||||>Magnetic/Dipole,<br>5->Magnetic/Quad|
|||DensLevel|I|N|N<br>//<br>Source<br>of<br>density:<br><br>|
||||||relaxed,<br>unrelaxed,<br>…<br>0->Unknown,|
||||||1->Linearized,<br>2-|
||||||>Unrelaxed, 3->Relaxed|
|||Density_name|S|N|N|
|||Representation|S|N|N<br>Possible<br>values:<br>Un-<br>|
||||||known, Length, Velocity|
|||PointGroup<br>|S<br>|N<br>|N<br>|
|||DoHigherMoments|B|N|N|
|||NTrans<br>|I<br>|N<br>|N<br>|
|||ExcitationEnergies|AD|N|N|
|||States|AI|N|N<br>The<br>initial<br>and<br>Final|
||||||states. Col1: Initial State|
||||||Col2: Initial Irrep Col3:|
||||||Final State Col4: Final<br>Irrep|
|||Multiplicities|AD|N|N<br>Col1: Multiplicity of the<br>|
||||||initial state Col2: Multi-|
||||||plicity of the final state|
|||Temperature|D|N|i<br>N|
|MRCI_Dipole_Moment[Dipole_Moment]|Y|dipoleMagnitude<br>|D<br>|N<br>|N<br>a.u.<br><br>|
|||dipoleElecContrib|AD|N|N<br>Electronic contribution<br>|
|||dipoleNucContrib|AD|N|N<br>Nuclear contribution|
|||dipoleTotal<br>doAtomicDipole|AD<br>B|N<br>N|N<br>Total<br>N|
|||atomicDiole|AD|Y|N<br>Atomic dioles (NAtoms|
|||p|||p<br>* X,Y,Z)|
|||Method|S<br>|N<br>|N<br>|
|||Level|S|N|N|
|||Mult|I<br>|N<br>|N<br>|
|||State|I|N|N|
|||Irrep|I|N|N|
|MRCI_EFG_Tensor[EFG_Tensor]|Y|numOfNucs|I|N|N<br>Number of active nuclei|
|||Method<br>Level|S<br>S|N<br>N|N<br>N|
|||Mult|I|N|N|
|||State<br>Irrep|I<br>I|N<br>N|N<br>N|
|||NUC|I|N|Y<br>Index of the nuclei|
|||Elems|I|N|Y<br>Atomic number of the|
||||||nuclei|
|||Isotope<br>I|D<br>D|N<br>N|Y<br>Atomic mass<br>Y<br>Spin of the nuclei|
|||QFAC|D|N|<br>Y<br>Prefactor|
|||V|AD|N|Y<br>Raw tensor|
|||VEigenvalues<br>|AD<br>|N<br>|Y<br>Eigenvalues<br><br>|
|||orientation<br>VIso|AD<br>D|N<br>N|Y<br>Eigenvectors<br>Y|

continues on next page 

|Table|9.3 – continued frompreviou|spage|||
|---|---|---|---|---|
|MRCI_Polarizability[Polarizability]<br>Y|isotropicPolar<br>|D<br>AD|N<br>N|N<br>N<br>|
||rawCartesian<br>diagonalizedTensor|AD|N|a.u<br>N|
||orientation|AD<br>|N<br>|N<br>|
||doAtomicPolar<br>|B<br>AD|N<br>Y|N<br>N<br>Ati itti l|
||atomicPolarIso|||omc soropc poar-<br>izabilities|
||Method|S|N|N|
||Level|S|N|N|
||Mult<br>|I<br>|N<br>|N<br>|
||State|I|N|N|
||Irrep|I|N|N|
|MRCI_Quadrupole_Moment<br>Y|isotropicQuadMoment|D|N|N<br>a.u.|
|[Quadrupole_Moment]|quadElecContrib|AD|N|N<br>Electronic contribution.<br>Order:<br>XX, YY, ZZ,<br>XY, XZ, YZ|
||quadNucContrib|AD|N|N<br>Nuclear contribution.<br>|
|||||Order: XX, YY, ZZ,|
|||||XY, XZ, YZ|
||quadTotal|AD|N|<br>N<br>Total. Order: XX, YY,|
|||||ZZ, XY, XZ, YZ|
||quadDiagonalized|AD|N|N<br>The diagonalized tensor<br>a.u.|
||doAtomicQuad|B|N|N|
||atomicQuad|AD|Y|N<br>Atomic<br>quadrupoles<br>|
|||||(NAtoms * XX, YY, ZZ,<br>XY, XZ, YZ)|
||Method|S|N|N|
||Level|S|N|N|
||Mult|I|N|N|
||State<br>Irrep|I<br>I|N<br>N|N<br>N|
|MRCI_A_Tensor[A_Tensor]<br>Y|numOfNucs<br>|I<br>|N<br>|N<br>Number of active nuclei<br>|
||Method|S|N|N|
||Level|S|N|N|
||Mult|I|N|N|
||State|I|N|N|
||Irrep|I<br>|N<br>|N<br><br>|
||NUC|I|N|Y<br>Index of the nuclei|
||Elem|I|N|Y<br>Atomic number of the<br>nuclei|
||Isotoe|D|N|Y<br>Atomic mass|
||p<br>I|D|N|<br>Y<br>Spin of the nuclei|
||PFAC|D|N|Y<br>PrefactorPFAC=alpha**2**|
|||||<br>*** ge * gN * be * bN (in**|
|||||**MHz.au**3)|
||ARaw|AD|N|Y<br>Raw tensor|
||AEigenvalues|AD|N|Y<br>Eigenvalues|
||orientation|AD|N|Y<br>Eigenvectors|
||AIso|D|N|Y|
|MRCI_Chemical_Shift[Chemical_Shift]<br>Y|numOfNucs|I|N|N|
||Method|S|N|N|
||Level<br>Mult|S<br>I|N<br>N|N<br>N|
||State<br>|I<br>|N<br>|N<br>|
||Irrep|I|N|N|
||NUC|I|N|Y<br>Index of the nuclei|
||Elems|I|N|Y<br>Atomic number of the<br>nuclei|
|||AD|N|Y<br>Diti tib|
||SDSO|||amagnec conru-<br>|
||SPSO|AD|N|tion<br>Y<br>Paramagnetic contribu-<br>|
||STot|AD|N|tion<br>Y<br>Total tensor|
||orientation|AD|N|Y<br>Eigenvectors|
||sTotEigen<br>|AD<br>|N<br>|Y<br>Eigenvalues<br>|
||siso<br>saniso|D<br>D|N<br>N|Y<br>Y|

continues on next page 

||Table 9|.3 – continued frompreviou|spage||||
|---|---|---|---|---|---|---|
|MRCI_D_Tensor[D_Tensor]|Y|d_raw<br>|AD<br>|N<br>|N<br>||
|||d_eigenvalues|AD|N|N||
|||d_eigenvectors|AD|N|N||
|||D|D|N|N||
|||E|D|N|N||
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult<br>|I<br>|N<br>|N<br>||
|||State|I|N|N||
|||Irrep|I|N|N||
|MRCI_G_Tensor[G_Tensor]|Y|g_matrix|AD|N|N||
|||gelec|D|N|N|The free electron g-value|
|||_||||<br>contribution|
|||g_RMC|D|N|N|The reduced mass cor-<br>|
|||||||rection|
|||g_DSO|AD|N|N||
|||g_PSO|AD|N|N||
|||g_Tot|AD|N|N||
|||g_iso|D|N|N||
|||Delta_g|AD|N|N||
|||Delta_g_iso|D|N|N||
|||orientation|AD|N|N||
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult|I|N|N||
|||State|I|N|N||
|||Irrep|I|N|N||
|MRCI_Spin_Spin_Coupling|Y|numOfNucPairs|I|N|N|Number of nuclei pairs to|
|[Spin_Spin_Coupling]||||||calculate|
|||numOfNucPairsDSO|I|N|N|number of nuclear pairs|
|||||||<br>to calculate DSO|
|||numOfNucPairsPSO|I|N|N|number of nuclear pairs|
|||||||to calculate PSO|
|||numOfNucPairsFC|I|N|N|number of nuclear pairs|
|||||||to calculate FC|
|||numOfNucPairsSD|I|N|N|number of nuclear pairs|
|||||||<br>to calculate SD|
|||numOfNucPairsSD_FC|I|N|N|number of nuclear pairs<br>|
|||||||to calculate SD/FC|
|||pairsInfo|AI|N|N|Pairs Info: Col1->Index|
|||||||of<br>A.<br>Col2->Atom.|
|||||||Num. of A. Col3->Index|
|||||||of<br>B.<br>Col4->Atom.|
|||||||Num. of B.|
|||pairsDistances|AD|N|N|The distances of each|
|||||||pair|
|||pairsTotalSSCIso|AD|N|N|The Spin-Spin coupling<br>|
|||Method|S|N|N|constant for each pair|
|||Level|S|N|N||
|||Mult|I|N|N||
|||State|I|N|N||
|||Irrep|I|N|N||
|D_Tensor_MRCI_2ndOrder[D_Tens|or]<br>Y|d_raw|AD|N|N||
|||d_eigenvalues|AD|N|N||
|||d_eigenvectors<br>|AD<br>|N<br>|N<br>||
|||D|D|N|N||
|||E|D|N|N||
|||Method|S|N|N||
|||Level|S<br>|N<br>|N<br>||
|||Mult<br>Stt|I<br>I|N<br>N|N<br>N||
|||ae<br>Irrep|I|N|N||

continues on next page 

|Table  <br> <br>|9.3 – continued frompreviou|spage<br>||||
|---|---|---|---|---|---|
|D_Tensor_MRCI_2ndOrder_ES[D_Tensor]<br>Y|d_raw<br>deigenvalues|AD<br>AD|N<br>N|N<br>N||
||_<br>d_eigenvectors|AD<br>|N<br>|N<br>||
||D|D|N|N||
||E<br>|D<br>|N<br>|N<br>||
||Method|S<br>|N<br>|N<br>||
||Level<br>Mult|S<br>I|N<br>N|N<br>N||
||State|I|N|N||
||Irrep|I|N|N||
|D_Tensor_MRCI_Heff[D_Tensor]<br>Y|d_raw|AD<br>|N<br>|N<br>||
||d_eigenvalues|AD|N|N||
||d_eigenvectors<br>D|AD<br>D|N<br>N|N<br>N||
||E|D|N|N||
||Method<br>Level|S<br>S|N<br>N|N<br>N||
||Mult|I|N|N||
||State<br>Irre|I<br>I|N<br>N|N<br>N||
|D_Tensor_MRCI_Heff_ES[D_Tensor]<br>Y|p<br>d_raw|AD|N|N||
||d_eigenvalues<br>|AD<br>|N<br>|N<br>||
||d_eigenvectors|AD<br>|N<br>|N<br>||
||D|D|N|N||
||E|D|N|N||
||Method|S<br>|N<br>|N<br>||
||Level|S|N|N||
||Mult<br>State|I<br>I|N<br>N|N<br>N||
||Irrep|I|N|N||
|MRCIAbsorptionSpectrum<br>Y|Method|I|N|N||
|__<br>[Absorption_Spectrum]<br>|RelCorrection|I|N|N|Type<br>of<br>relativistic|
||||||treatment<br>in<br>QDPT.|
||||||0->Unknow, 1->None,<br><br>|
||||||2->SOC,<br>3->SSC,<br>4->SOC/SSC|
||DensType|I|N|N|Type<br>of<br>density<br><br>|
||||||(electron/spin<br>…).<br>0->Unknow,<br>1-|
||||||>Electronic 2->Sin|
||||||, p,<br>3->Trans/Electronic,<br>4->Tran/Spin|
||DeriType|I|N|N|Type<br>of<br>derivative<br>|
||||||(w.r.t. to what pertur-<br>bation). 0->Unknown,|
||||||1->No<br>Derivative,<br>|
||||||2->Electric/Dipole,|
||||||3->Electric/Quad,<br>4-<br>Mti/Dil|
||||||>agnecpoe,<br>5->Magnetic/Quad|
||DensLevel|I|N|N|//<br>Source<br>of<br>density:|
||||||relaxed,<br>unrelaxed,<br>…<br>0->Unknown,|
||||||1->Linearized<br>2-|
||Density_name|S|N|N|,<br>>Unrelaxed, 3->Relaxed|
||Representation|S|N|N|Possible<br>values:<br>Un-<br>|
||||||known, Length, Velocity|
||PointGroup|S|N|N||
||DoHigherMoments<br>|B<br>|N<br>|N<br>||
||NTrans<br>ExcitationEnergies<br>States|I<br>AD<br>AI|N<br>N<br>N|N<br>N<br>N|The<br>initial<br>and<br>Final|
||||||states. Col1: Initial State|
||||||Col2: Initial Irrep Col3:|
||||||Final State Col4: Final<br>|
||Multiplicities|AD|N|N|Irrep<br>Col1: Multiplicity of the|
||||||<br>initial state Col2: Multi-<br>i|
||Temperature|D|N|N|plicity of the final state|
||||||continues on next page|

# Table 9.3 – continued from previous page 

|MRCI_ECD_Spectrum[ECD_Spectrum]|Y|Method<br>RlCrrtin|I<br>I|N<br>N|N<br>N<br>Te<br>of<br>relativistic|
|---|---|---|---|---|---|
|||eoeco|||yp<br><br><br>treatment<br>in<br>QDPT.<br>0->Unknow 1->None|
||||||, ,<br>2->SOC,<br>3->SSC,|
||||||4->SOC/SSC|
|||DensType|I|N|N<br>Type<br>of<br>density<br>(electron/spin<br>…).|
||||||0->Unknow,<br>1-<br>|
||||||>Electronic, 2->Spin,|
||||||3->Trans/Electronic,|
||||||4->Tran/Spin|
|||DeriType|I|N|N<br>Type<br>of<br>derivative|
||||||(w.r.t. to what pertur-<br>|
||||||bation). 0->Unknown,<br>1->No<br>Derivative|
||||||,<br>2->Electric/Dipole,|
||||||3->Electric/Quad,<br>4-|
||||||>Mnti/Dil|
||||||agecpoe,<br>5->Magnetic/Quad|
|||DensLevel|I|N|N<br>//<br>Source<br>of<br>density:<br><br>|
||||||relaxed,<br>unrelaxed,|
||||||…<br>0->Unknown,<br><br>|
|||Dit|S|N|1->Linearized,<br>2-<br>>Unrelaxed, 3->Relaxed<br>N|
|||ensy_name<br>Representation|S|N|N<br>Possible<br>values:<br>Un-|
||||||known, Length, Velocity<br>|
|||PointGroup|S|N|N|
|||DoHigherMoments<br>|B<br>|N<br>|N<br>|
|||NTrans|I|N|N|
|||ExcitationEnergies|AD|N|N|
|||States|AI|N|N<br>The<br>initial<br>and<br>Final<br>|
||||||states. Col1: Initial State|
||||||Col2:InitialIrrepCol3:|
||||||<br>Final State Col4: Final<br>Irrep|
|||Multiplicities|AD|N|N<br>Col1: Multiplicity of the|
||||||initial state Col2: Multi-|
||||||plicity of the final state|
|||Temperature|D|N|i<br>N|
|Nuclear_Gradient|Y|NAtoms<br>|I<br>|N<br>|N<br>|
|||gradNorm|D<br>|N<br>|N<br>|
|||grad<br>Method|AD<br>S|N<br>N|N<br>N|
|||Level|S|N|N|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep|I|N|N|
|CHELPG_Population_Analysis|Y|NAtoms|I|N|N|
|||ATNO|AI|N|N|
|||AtomicCharges|AD<br>|N<br>|N<br>|
|||Method|S|N|N|
|||Level<br>|S<br>|N<br>|N<br>|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep|I|N|N|
|Hirshfeld_Population_Analysis|Y|NAtoms|I|N|N|
|||ATNO|AI|N|N|
|||DENSA|D|N|N<br>Total integrated alpha<br>density|
||||D|N|N<br>Tl id b|
|||DENSB|||ota ntegrate eta<br>density|
|||AtomicCharges|AD<br>|N<br>|N<br>|
|||AtomicSpin|AD|N|N|
|||Method<br>|S<br>|N<br>|N<br>|
|||Level|S|N|N|
|||Mult<br>|I<br>I|N<br>N|N<br>N|
|||State<br>Irrep|I|N|N|

continues on next page 

||Table 9|.3 – continued fromprevio|uspage||||
|---|---|---|---|---|---|---|
|Loewdin_Population_Analysis|Y|NAtoms<br>|I<br>|N<br>|N<br>||
|||ATNO|AI|N|N||
|||AtomicCharges|AD|N|N||
|||AtomicSpin|AD|Y|N||
|||Method|S<br>|N<br>|N<br>||
|||Level|S|N|N||
|||Mult|I<br>|N<br>|N<br>||
|||State|I|N|N||
|||Irrep|I|N|N||
|Mayer_Population_Analysis|Y|NAtoms|I|N|N|Total number of atoms|
|||NBondOrdersPrint|I|N|N|The number of bond or-<br>|
|||||||ders larger than threshold|
|||bondThresh|D|N|N|The threshold for print-<br>ing|
|||components|AI|Y|N|The indices and atomic<br>|
|||||||numbers of the bonding|
|||||||atoms|
|||BondOrders|AD|Y|N|The bond orders|
|||ATNO|AI|N|N|Atomic number of the el-<br>ements|
|||NA|AD|N|N|Mulliken gross atomic|
|||||||population|
|||ZA|AD|N|N|Total nuclear charge|
|||QA|AD|N|N|Mulliken gross atomic|
|||||||<br>charge|
|||VA|AD|N|N|Mayer’s total valence|
|||BVA|AD|N|N|Mayer’s bonded valence|
|||FA<br>Method|AD<br>S|N<br>N|N<br>N|Mayer’s free valence|
|||Level|S|N|N||
|||Mult|I|N|N||
|||State<br>Irrep|I<br>I|N<br>N|N<br>N||
|MBISPoulationAnalsis|Y|NAtoms|I|N|N||
|_p_y||ATNO|AI|N|N||
|||Thresh|D|N|N||
|||Niter|I|N|N||
|||LargePrint|B|N|N||
|||DENSA|D|N|N|Total integrated alpha|
|||||||density|
|||DENSB|D|N|N|Total integrated beta<br>density|
|||AtomicCharges|AD|N|N||
|||AtomicSpin|AD|N|N||
|||NPOPVAL|AD|N|N||
|||SIGMAVAL|AD|N|N||
|||AtomicDipole|AD|Y|N||
|||AtomicQuadrupole|AD|Y|N||
|||AtomicOctupole|AD|Y|N||
|||ThirdRadialMoment|AD|Y|N||
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult|I|N|N||
|||State|I|N|N||
|||Irrep<br>|I<br>|N<br>|N<br>||
|Mulliken_Population_Analysis|Y|NAtoms|I|N|N||
|||ATNO<br>|AI<br>|N<br>|N<br>||
|||AtomicCharges<br>AtomicSpin|AD<br>AD|N<br>Y|N<br>N||
|||Method|S|N|N||
|||Level|S<br>|N<br>|N<br>||
|||Mult<br>State|I<br>I|N<br>N|N<br>N||
|||Irrep|I|N|N||

continues on next page 

Table 9.3 – continued from previous page 

|RASCI_Nuc_Gradient<br>[NlGdit]|Y|NAtoms<br>dN|I<br>D|N<br>N|N<br>N|
|---|---|---|---|---|---|
|ucear_raen||graorm<br>grad|AD|N|N|
|||Method|S<br>|N<br>|N<br>|
|||Level<br>Mlt|S<br>I|N<br>N|N<br>N|
|||u<br>State|I|N|N|
|||Irrep|I|N|N|
|RASCI_Dipole_Moment[Dipole_Moment]|Y|dipoleMagnitude|D|N|N<br>a.u.|
|||dipoleElecContrib<br>|AD<br>|N<br>|N<br>Electronic contribution<br><br>|
|||dipoleNucContrib|AD|N|N<br>Nuclear contribution|
|||dipoleTotal<br>|AD<br>|N<br>|N<br>Total<br>|
|||doAtomicDipole|B|N|N|
|||atomicDiole|AD|Y|N<br>Atomic dipoles (NAtoms|
|||p|||<br>* X,Y,Z)|
|||Method|S|N|N|
|||Level|S|N|N|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep|I|N|N|
|RASCI_EFG_Tensor[EFG_Tensor]|Y|numOfNucs|I|N|N<br>Number of active nuclei|
|||Method<br>Level|S<br>S|N<br>N|N<br>N|
|||Mult|I<br>|N<br>|N<br>|
|||State|I|N|N|
|||Irrep|I|N|N|
|||NUC|I|N|Y<br>Index of the nuclei|
|||Elems|I|N|Y<br>Atomic number of the|
||||||nuclei|
|||Isotope|D|N|Y<br>Atomic mass|
|||I|D|N|Y<br>Sin of the nuclei|
|||QFAC|D|N|p<br>Y<br>Prefactor|
|||V|AD|N|Y<br>Raw tensor|
|||VEigenvalues|AD|N|Y<br>Eigenvalues|
|||orientation|AD|N|Y<br>Eigenvectors|
|||VIso|D|N|Y|
|RASCI_Polarizability|Y|isotropicPolar|D|N|N|
|[Polarizability]||rawCartesian|AD|N|N<br>a.u|
|||diagonalizedTensor|AD|N|N|
|||orientation|AD|N|N|
|||doAtomicPolar|B<br>|N<br>|N<br><br>|
|||atomicPolarIso|AD|Y|N<br>Atomic istotropic polar-|
||||||izabilities|
|||Method|S|N|N|
|||Level|S|N|N|
|||Mult|I|N|N|
|||State<br>|I<br>|N<br>|N<br>|
|||Irrep|I|N|N|
|RASCIQuadrupoleMoment|Y|isotropicQuadMoment|D|N|N<br>a.u.|
|__<br>[Quadrupole_Moment]||quadElecContrib|AD|N|N<br>Electronic contribution.<br>Order:<br>XX, YY, ZZ,<br>XY, XZ, YZ|
|||quadNucContrib|AD|N|N<br>Nuclear contribution.|
||||||<br>Order: XX, YY, ZZ,|
||||||XY, XZ, YZ|
|||quadTotal|AD|N|<br>N<br>Total. Order: XX, YY,|
||||||ZZ, XY, XZ, YZ|
|||quadDiagonalized|AD|N|<br>N<br>The diagonalized tensor<br>a.u.|
|||doAtomicQuad|B|N|N|
|||atomicQuad|AD|Y|N<br>Atomic<br>quadrupoles|
||||||(NAtoms * XX, YY, ZZ,<br>XY XZ YZ)|
|||Method|S|N|, ,<br>N|
|||Level|S|N|N|
|||Mult<br>|I<br>|N<br>|N<br>|
|||State<br>Irrep|I<br>I|N<br>N|N<br>N|

continues on next page 

Table 9.3 – continued from previous page 

|RASCI_A_Tensor[A_Tensor]|Y|numOfNucs|I<br>|N<br>|N<br>|Number of active nuclei|
|---|---|---|---|---|---|---|
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult|I|N|N||
|||State|I<br>|N<br>|N<br>||
|||Irrep|I|N|N||
|||NUC|I|N|Y|Index of the nuclei|
|||Elem|I|N|Y|Atomic number of the<br>|
|||||||nuclei|
|||Isotope|D|N|Y|Atomic mass|
|||I|D|N|Y|Spin of the nuclei|
|||PFAC|D|N|Y|Prefactor PFAC=alpha**2**<br>|
|||||||*** ge * gN * be * bN (in**|
|||||||**MHz.au**3)|
|||ARaw|AD|N|Y|Raw tensor|
|||AEigenvalues|AD|N|Y|Eigenvalues|
|||orientation|AD|N|Y|Eigenvectors|
|||AIso|D|N|Y||
|RASCI_Chemical_Shift|Y|d_raw|AD|N|N||
|[Chemical_Shift]||d_eigenvalues|AD|N|N||
|||d_eigenvectors|AD|N|N||
|||D|D|N|N||
|||E|D|N|N||
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult|I|N|N||
|||State|I|N|N||
|||Irrep|I|N|N||
|RASCI_D_Tensor[D_Tensor]|Y|d_raw|AD|N|N||
|||d_eigenvalues|AD|N|N||
|||d_eigenvectors|AD|N|N||
|||D|D|N|N||
|||E|D|N|N||
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult|I|N|N||
|||State|I|N|N||
|||Irrep|I|N|N||
|RASCI_G_Tensor[G_Tensor]|Y|g_matrix|AD|N|N||
|||g_elec|D|N|N|The free electron g-value|
|||||||contribution|
|||g_RMC|D|N|N|The reduced mass cor-|
|||||||rection|
|||g_DSO|AD|N|N||
|||gPSO|AD|N|N||
|||_<br>g_Tot|AD|N|N||
|||g_iso|D|N|N||
|||Delta_g|AD|N|N||
|||Delta_g_iso|D|N|N||
|||orientation|AD|N|N||
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult|I|N|N||
|||State|I|N|N||
|||Irrep|I|N|N||

continues on next page 

#### Table 9.3 – continued from previous page 

|RASCI_Spin_Spin_Coupling<br>[SpinSpinCoupling]|Y|numOfNucPairs|I|N|N<br>Number of nuclei pairs to<br>calculate|
|---|---|---|---|---|---|
|__||numOfNucPairsDSO|I|N|N<br>number of nuclear pairs|
||||||<br>to calculate DSO|
|||numOfNucPairsPSO|I|N|N<br>number of nuclear pairs|
||||||to calculate PSO|
|||numOfNucPairsFC|I|N|N<br>number of nuclear pairs|
||||||to calculate FC|
|||numOfNucPairsSD|I|N|N<br>number of nuclear pairs<br>|
||||||to calculate SD|
|||numOfNucPairsSD_FC|I|N|N<br>number of nuclear pairs<br>|
||||||to calculate SD/FC|
|||pairsInfo|AI|N|N<br>Pairs Info: Col1->Index<br><br><br>|
||||||of<br>A.<br>Col2->Atom.<br>|
||||||Num. of A. Col3->Index<br>of<br>B<br>Col4->Atom|
||||||.<br>.<br>Num. of B.|
|||pairsDistances|AD|N|N<br>The distances of each<br>|
||||||pair|
|||pairsTotalSSCIso|AD|N|N<br>The Spin-Spin coupling<br>constant for each pair|
|||Method|S|N|N|
|||Level|S|N|N|
|||Mult|I<br>|N<br>|N<br>|
|||State|I<br>|N<br>|N<br>|
|RASCI_Absorption_Spectrum|Y|Irrep<br>Method|I<br>I|N<br>N|N<br>N|
|[Absorption_Spectrum]||RelCorrection|I|N|N<br>Type<br>of<br>relativistic<br><br>i<br>DPT|
||||||treatment<br>n<br>Q.<br>|
||||||0->Unknow, 1->None,<br>2SOC<br>3SSC|
||||||->,<br>->,<br>4->SOC/SSC|
|||DensType|I|N|N<br>Type<br>of<br>density<br><br>|
||||||(electron/spin<br>…).<br>0->Unknow,<br>1-|
||||||>Electronic, 2->Spin,|
||||||<br>3->Trans/Electronic,|
||||||4->Tran/Spin|
|||DeriType|I|N|N<br>Type<br>of<br>derivative<br>(w.r.t. to what pertur-|
||||||bation). 0->Unknown,<br><br>|
||||||1->No<br>Derivative,|
||||||2->Electric/Dipole,<br><br>|
||||||3->Electric/Quad,<br>4-|
||||||>Magnetic/Dipole,<br>|
||||||5->Magnetic/Quad|
|||DensLevel|I|N|N<br>//<br>Source<br>of<br>density:<br><br>|
||||||relaxed,<br>unrelaxed,<br>…<br>0->Unknown|
||||||,<br>1->Linearized,<br>2-|
||||||>Unrelaxed, 3->Relaxed<br>|
|||Density_name|S|N|N|
|||Representation|S|N|N<br>Possible<br>values:<br>Un-|
||||||known, Length, Velocity|
|||PointGroup|S|N|N|
|||DoHigherMoments<br>NTrans|B<br>I|N<br>N|N<br>N|
|||ExcitationEnergies|AD|N|N|
|||States|AI|N|N<br>The<br>initial<br>and<br>Final|
||||||states. Col1: Initial State|
||||||Col2: Initial Irrep Col3:|
||||||Final State Col4: Final<br>Irrep|
||||A||l1lilii f h|
|||Multiplicities|D|N|N<br>Co: Mutpcty o te<br>|
||||||initial state Col2: Multi-<br>i|
|||Temperature|D|N|plicity of the final state<br>N|

continues on next page 

Table 9.3 – continued from previous page 

|RASCI_ECD_Spectrum[ECD_Spectrum]|Y|Method<br>|I<br>|N<br>|N<br><br><br><br>|
|---|---|---|---|---|---|
|||RelCorrection|I|N|N<br>Type<br>of<br>relativistic<br>treatment<br>in<br>QDPT.<br>0->Unknow, 1->None,<br>2->SOC,<br>3->SSC,<br>4->SOC/SSC|
|||DensType|I|N|N<br>Type<br>of<br>density<br><br>|
||||||(electron/spin<br>…).|
||||||0->Unknow,<br>1-|
||||||>Electronic 2->Spin|
||||||, ,<br>3->Trans/Electronic,|
||||||4->Tran/Spin|
|||DeriType|I|N|N<br>Type<br>of<br>derivative<br>|
||||||(w.r.t. to what pertur-<br>bation). 0->Unknown,|
||||||1->No<br>Derivative,<br>|
||||||2->Electric/Dipole,|
||||||3->Electric/Quad,<br>4-|
||||||>Magnetic/Dipole,|
||||||5->Magnetic/Quad|
|||DensLevel|I|N|N<br>//<br>Source<br>of<br>density:|
||||||relaxed,<br>unrelaxed,<br>|
||||||…<br>0->Unknown,|
||||||1->Linearized,<br>2-|
||||||>Unrelaxed, 3->Relaxed|
|||Density_name|S|N|N|
|||Representation|S|N|N<br>Possible<br>values:<br>Un-|
||||||known, Length, Velocity|
|||PointGroup|S|N|N|
|||DoHigherMoments|B|N|N|
|||NTrans|I|N|N|
|||ExcitationEnergies|AD|N|N|
|||States|AI|N|N<br>The<br>initial<br>and<br>Final|
||||||states. Col1: Initial State|
||||||Col2: Initial Irrep Col3:<br>|
||||||Final State Col4: Final<br>|
||||||Irrep|
|||Multiplicities|AD|N|N<br>Col1: Multiplicity of the|
||||||initial state Col2: Multi-<br>i|
||||||plicity of the final state|
|||Temperature|D|N|N|
|ROCIS_Energies|N|refEnergy|D|N|N|
|||corrEnergy|D|N|N|
|||totalEnergy|D|N|N|
|||numOfRoots|I|N|N|
|||Energies|AD|N|N<br>State energies in Hartree|
|||Multiplicities|AI|N|N|
|ROCISDipoleMoment[DipoleMoment]|Y|dipoleMagnitude|D|N|N<br>a.u.|
|__ _||dipoleElecContrib|AD|N|N<br>Electronic contribution|
|||dipoleNucContrib|AD|N|N<br>Nuclear contribution|
|||dipoleTotal|AD|N|N<br>Total|
|||doAtomicDipole|B|N|N|
|||atomicDipole|AD|Y|N<br>Atomic dipoles (NAtoms|
||||||* X,Y,Z)|
|||Method|S|N|N|
|||Level|S|N|N|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep|I|N|N|

continues on next page 

Table 9.3 – continued from previous page 

|ROCIS_EFG_Tensor[EFG_Tensor]|Y|numOfNucs<br>Method|I<br>S|N<br>N|N<br>Number of active nuclei<br>N|
|---|---|---|---|---|---|
|||Level|S|N|N|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep|I|N|N|
|||NUC|I<br>|N<br>|Y<br>Index of the nuclei<br><br>|
|||Elems|I|N|Y<br>Atomic number of the|
||||||nuclei|
|||Isotope|D|N|Y<br>Atomic mass|
|||I|D|N|Y<br>Spin of the nuclei|
|||QFAC|D|N|Y<br>Prefactor|
|||V|AD|N|Y<br>Raw tensor|
|||VEigenvalues|AD|N|Y<br>Eigenvalues|
|||orientation|AD|N|Y<br>Eigenvectors|
|||VIso|D|N|Y|
|ROCIS_Polarizability|Y|isotropicPolar|D|N|N|
|[Polarizability]||rawCartesian|AD|N|N<br>a.u|
|||diagonalizedTensor|AD|N|N|
|||orientation|AD|N|N|
|||doAtomicPolar|B|N|N|
|||atomicPolarIso|AD|Y|N<br>Atomic istotropic polar-<br>|
||||||izabilities|
|||Method|S|N|N|
|||Level|S|N|N|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep|I|N|N|
|ROCIS_Quadrupole_Moment|Y|isotropicQuadMoment|D|N|N<br>a.u.|
|[Quadrupole_Moment]||quadElecContrib|AD|N|N<br>Electronic contribution.|
||||||Order:<br>XX, YY, ZZ,|
||||||XY, XZ, YZ|
|||quadNucContrib|AD|N|N<br>Nuclear contribution.|
||||||Order: XX, YY, ZZ,|
||||||XY, XZ, YZ|
|||quadTotal|AD|N|N<br>Total. Order: XX, YY,|
||||||ZZ, XY, XZ, YZ|
|||quadDiagonalized|AD|N|N<br>The diagonalized tensor<br>a.u.|
|||doAtomicQuad|B|N|N|
|||atomicQuad|AD|Y|N<br>Atomic<br>quadrupoles|
||||||(NAtoms * XX, YY, ZZ,<br>|
||||S|N|XY, XZ, YZ)<br>N|
|||Method<br>Level|S|N|N|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep|I|N|N|
|ROCIS_A_Tensor[A_Tensor]|Y|numOfNucs|I|N|N<br>Number of active nuclei|
|||Method|S|N|N|
|||Level|S<br>|N<br>|N<br>|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep|I|N|N|
|||NUC|I|N|Y<br>Index of the nuclei|
|||Elem|I|N|Y<br>Atomic number of the|
||||||nuclei|
|||Isotope|D|N|Y<br>Atomic mass|
|||I|D|N|Y<br>Spin of the nuclei|
|||PFAC|D|N|Y<br>Prefactor PFAC=alpha**2**|
||||||*** ge * gN * be * bN (in**|
||||||**MHz.au**3)|
|||ARaw|AD|N|Y<br>Raw tensor|
|||AEigenvalues<br>|AD<br>|N<br>|Y<br>Eigenvalues<br><br>|
|||orientation<br>AIso|AD<br>D|N<br>N|Y<br>Eigenvectors<br>Y|

continues on next page 

|Table 9<br><br>|.3 – continued frompreviou|spage<br>||||
|---|---|---|---|---|---|
|ROCIS_Chemical_Shift<br>[Chemical_Shift]<br>Y|numOfNucs<br>Method<br>|I<br>S<br>|N<br>N<br>|N<br>N<br>||
||Level<br>Mult|S<br>I|N<br>N|N<br>N||
||State<br>|I<br>|N<br>|N<br>||
||Irrep|I|N|N||
||NUC<br>|I<br>|N<br>|Y<br>|Index of the nuclei<br>|
||Elems|I|N|Y|Atomic number of the<br>nuclei|
||SDSO|AD|N|Y|Diamagnetic contribu-<br>ti|
||SPSO|AD|N|Y|on<br>Paramagnetic contribu-<br>i|
||STot|AD|N|Y|ton<br>Total tensor|
||orientation<br>|AD<br>|N<br>|Y<br>|Eigenvectors<br>il|
||sTotEigen|AD<br>|N<br>|Y<br>|Egenvaues|
||siso<br>saniso|D<br>D|N<br>N|Y<br>Y||
|ROCIS_D_Tensor[D_Tensor]<br>Y|d_raw|AD|N|N||
||d_eigenvalues|AD|N|N||
||d_eigenvectors|AD<br>|N<br>|N<br>||
||D|D|N|N||
||E|D|N|N||
||Method|S<br>|N<br>|N<br>||
||Level|S|N|N||
||Mult|I|N|N||
||State|I|N|N||
||Irrep|I|N|N||
|ROCIS_G_Tensor[G_Tensor]<br>Y|g_matrix|AD<br>|N<br>|N<br>||
||g_elec|D|N|N|The free electron g-value<br>contribution|
||g_RMC|D|N|N|The reduced mass cor-<br>|
||gDSO|AD|N|N|rection|
||_<br>g_PSO|AD|N|N||
||g_Tot|AD|N|N||
||giso|D|N|N||
||_<br>Delta_g|AD|N|N||
||Delta_g_iso|D|N|N||
||orientation|AD<br>|N<br>|N<br>||
||Method|S|N|N||
||Level|S|N|N||
||Mult|I<br>|N<br>|N<br>||
||State|I|N|N||
||Irrep|I|N|N||
|ROCIS_Spin_Spin_Coupling<br>Y|numOfNucPairs|I|N|N|Number of nuclei pairs to|
|[Spin_Spin_Coupling]|||||calculate|
||numOfNucPairsDSO|I|N|N|number of nuclear pairs<br>|
||||||to calculate DSO|
||numOfNucPairsPSO|I|N|N|number of nuclear pairs|
||||||<br>to calculate PSO|
||numOfNucPairsFC|I|N|N|<br>number of nuclear pairs|
||||||to calculate FC<br>|
||numOfNucPairsSD|I|N|N|number of nuclear pairs<br>to calculate SD|
||numOfNucPairsSDFC|I|N|N|number of nuclear airs|
||_||||p<br>to calculate SD/FC|
||pairsInfo|AI|N|N|Pairs Info: Col1->Index<br>f<br>A<br>Cl2A|
||||||o<br>.<br>o->tom.<br>Num. of A. Col3->Index|
||||||of<br>B.<br>Col4->Atom.<br>Nmf B|
||pairsDistances|AD|N|N|u. o .<br>The distances of each<br>air|
||pairsTotalSSCIso|AD|N|N|p<br>The Spin-Spin coupling<br>constant for each pair|
||Method|S<br>|N<br>|N<br>||
||Level|S|N|N||
||Mult<br>|I<br>I|N<br>|N<br>||
||State<br>Irrep|I|N<br>N|N<br>N||

continues on next page 

Table 9.3 – continued from previous page 

<!-- Start of picture text -->
ROCIS_Absorption_Spectrum Y Method I N N<br>[Absorption_Spectrum] RelCorrection I N N Type of relativistic<br>treatment in QDPT.<br>0->Unknow, 1->None,<br>2->SOC, 3->SSC,<br>4->SOC/SSC<br>DensType I N N Type of density<br>(electron/spin …).<br>0->Unknow, 1-<br>>Electronic, 2->Spin,<br>3->Trans/Electronic,<br>4->Tran/Spin<br>DeriType I N N Type of derivative<br>(w.r.t. to what pertur-<br>bation). 0->Unknown,<br>1->No Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad, 4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad<br>DensLevel I N N // Source of density:<br>relaxed, unrelaxed,<br>… 0->Unknown,<br>1->Linearized, 2-<br>>Unrelaxed, 3->Relaxed<br>Density_name S N N<br>Representation S N N Possible values: Un-<br>known, Length, Velocity<br>PointGroup S N N<br>DoHigherMoments B N N<br>NTrans I N N<br>ExcitationEnergies AD N N<br>States AI N N The initial and Final<br>states. Col1: Initial State<br>Col2: Initial Irrep Col3:<br>Final State Col4: Final<br>Irrep<br>Multiplicities AD N N Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state<br>Temperature D N N<br>continues on next page<br><!-- End of picture text -->

Table 9.3 – continued from previous page 

|ROCIS_ECD_Spectrum[ECD_Spectrum]|Y|Method<br>RelCorrection|I<br>I|N<br>N<br>N<br>N<br>Te<br>of<br>relativistic|
|---|---|---|---|---|
|||||yp<br><br><br>treatment<br>in<br>QDPT.<br>0->Unknow, 1->None,<br>2->SOC,<br>3->SSC,|
|||||4->SOC/SSC|
|||DensType|I|N<br>N<br>Type<br>of<br>density<br>(electron/spin<br>…).|
|||||0->Unknow,<br>1-<br>|
|||||>Electronic, 2->Spin,<br>3->Trans/Electronic|
|||||,<br>4->Tran/Spin|
|||DeriType|I|N<br>N<br>Type<br>of<br>derivative<br>|
|||||(w.r.t. to what pertur-<br>bation). 0->Unknown,|
|||||1->No<br>Derivative,|
|||||2->Electric/Dipole,|
|||||3->Electric/Quad,<br>4-<br>>Magnetic/Dipole,|
|||||5->Magnetic/Quad|
|||DensLevel|I|N<br>N<br>//<br>Source<br>of<br>density:|
|||||relaxed,<br>unrelaxed,<br>…<br>0->Unknown,|
|||||1->Linearized,<br>2-|
|||||>Unrelaxed, 3->Relaxed|
|||Densityname|S|N<br>N|
|||_<br>|S|N<br>N<br>Pibl<br>l<br>U|
|||Representation||osse<br>vaues:<br>n-<br>known, Length, Velocity|
|||PointGroup|S|<br>N<br>N|
|||DoHigherMoments|B|N<br>N|
|||NTrans<br>ExcitationEnergies|I<br>AD|N<br>N<br>N<br>N|
|||States|AI|N<br>N<br>The<br>initial<br>and<br>Final<br>|
|||||states. Col1: Initial State|
|||||Col2: Initial Irrep Col3:|
|||||FilSttCl4Fil|
|||||na ae o: na<br>Irrep|
|||Multilicities|AD|N<br>N<br>Col1:Multilicit of the|
|||p||py<br>initial state Col2: Multi-|
|||||plicity of the final state|
|||Temperature|D|i<br>N<br>N|
|RPA_Dipole_Moment[Dipole_Moment]|Y|dipoleMagnitude|D|N<br>N<br>a.u.|
|||dipoleElecContrib|AD|N<br>N<br>Electronic contribution|
|||dipoleNucContrib|AD|N<br>N<br>Nuclear contribution|
|||dipoleTotal|AD|N<br>N<br>Total|
|||doAtomicDipole|B|N<br>N|
|||atomicDipole|AD|Y<br>N<br>Atomic dipoles (NAtoms<br>|
|||Method|S|* X,Y,Z)<br>N<br>N|
|||Level|S|N<br>N|
|||Mult|I|N<br>N|
|||State|I|N<br>N|
|||Irrep|I|N<br>N|
|RPA_EFG_Tensor[EFG_Tensor]|Y|numOfNucs|I|N<br>N<br>Number of active nuclei|
|||Method|S|N<br>N|
|||Level|S<br>|N<br>N<br><br>|
|||Mult|I|N<br>N|
|||State|I|N<br>N|
|||Irrep|I|N<br>N|
|||NUC|I|N<br>Y<br>Index of the nuclei|
|||Elems|I|N<br>Y<br>Atomic number of the<br>nuclei|
|||Isotope|D|N<br>Y<br>Atomic mass|
|||I|D|N<br>Y<br>Spin of the nuclei|
|||QFAC|D<br>|N<br>Y<br>Prefactor<br><br><br>|
|||V|AD|N<br>Y<br>Raw tensor|
|||VEigenvalues<br>|AD<br>|N<br>Y<br>Eigenvalues<br><br><br>|
|||orientation<br>VIso|AD<br>D|N<br>Y<br>Eigenvectors<br>N<br>Y|

continues on next page 

|Table|9.3 – continued frompreviou|spage|||
|---|---|---|---|---|
|RPA_Polarizability[Polarizability]<br>Y|isotropicPolar|D|N|N|
||rawCartesian|AD<br>|N|N<br>a.u|
||diagonalizedTensor|AD|N|N|
||orientation|AD|N|N|
||doAtomicPolar|B|N|N|
||atomicPolarIso|AD|Y|N<br>Atomic istotropic polar-<br>|
|||||izabilities|
||Method<br>Level|S<br>S|N<br>N|N<br>N|
||Mult|I|N|N|
||State|I|N|N|
||Irrep|I|N|N|
|RPA_Quadrupole_Moment<br>Y|isotropicQuadMoment|D|N|N<br>a.u.|
|[Quadrupole_Moment]|quadElecContrib|AD|N|N<br>Electronic contribution.<br>Order:<br>XX, YY, ZZ,<br>XY, XZ, YZ|
||quadNucContrib|AD|N|N<br>Nuclear contribution.<br>|
|||||Order: XX, YY, ZZ,|
|||||XY, XZ, YZ|
||quadTotal|AD|N|<br>N<br>Total. Order: XX, YY,|
|||||ZZ, XY, XZ, YZ|
||quadDiagonalized|AD|N|N<br>The diagonalized tensor<br>a.u.|
||doAtomicQuad|B|N|N|
||atomicQuad|AD|Y|N<br>Atomic<br>quadrupoles<br>|
|||||(NAtoms * XX, YY, ZZ,<br>XY, XZ, YZ)|
||Method<br>Level|S<br>S|N<br>N|N<br>N|
||Mult|I|N|N|
||State<br>Irrep|I<br>I|N<br>N|N<br>N|
|RPA_A_Tensor[A_Tensor]<br>Y|numOfNucs|I|N|N<br>Number of active nuclei|
||Method|S|N|N|
||Level|S|N|N|
||Mult|I|N|N|
||State|I|N|N|
||Irrep|I|N|N|
||NUC|I|N|Y<br>Index of the nuclei|
||Elem|I|N|Y<br>Atomic number of the<br>nuclei|
||Isotope|D|N|Y<br>Atomic mass|
||I|D|N|Y<br>Spin of the nuclei|
||PFAC|D|N|Y<br>Prefactor PFAC=alpha**2**|
|||||*** ge * gN * be * bN (in**|
|||||**MHz.au**3)|
||ARaw|AD|N|Y<br>Raw tensor|
||AEigenvalues|AD|N|Y<br>Eigenvalues|
||orientation|AD<br>|N<br>|Y<br>Eigenvectors<br>|
||AIso|D|N|Y|
|RPAChemicalShift[ChemicalShift]<br>Y|numOfNucs|I|N|N|
|__ _<br>|Method|S|N|N|
||Level|S|N|N|
||Mult|I|N|N|
||State<br>|I<br>|N<br>|N<br>|
||Irrep<br>NUC|I<br>I|N<br>N|N<br>Y<br>Index of the nuclei|
||Elems|I|N|Y<br>Atomic number of the<br>nuclei|
||SDSO|AD|N|Y<br>Diamagnetic contribu-<br>|
||SPSO|AD|N|tion<br>Y<br>Paramagnetic contribu-<br>|
||STot|AD|N|tion<br>Y<br>Total tensor|
||orientation|AD|N|<br>Y<br>Eigenvectors|
||sTotEigen<br>|AD<br>|N<br>|Y<br>Eigenvalues<br>|
||siso<br>saniso|D<br>D|N<br>N|Y<br>Y|

continues on next page 

||Table 9|.3 – continued frompreviou|spage||||
|---|---|---|---|---|---|---|
|RPA_D_Tensor[D_Tensor]|Y|d_raw|AD|N|N||
|||d_eigenvalues|AD|N|N||
|||d_eigenvectors|AD|N|N||
|||D|D|N|N||
|||E|D|N|N||
|||Method|S|N|N||
|||Level|S<br>|N<br>|N<br>||
|||Mult|I<br>|N<br>|N<br>||
|||State|I|N|N||
|||Irrep|I|N|N||
|RPA_G_Tensor[G_Tensor]|Y|g_matrix|AD|N|N||
|||g_elec|D|N|N|The free electron g-value<br>contribution|
|||g_RMC|D|N|N|The reduced mass cor-|
|||||||rection|
|||g_DSO|AD|N|N||
|||g_PSO|AD|N|N||
|||g_Tot|AD|N|N||
|||g_iso|D|N|N||
|||Delta_g|AD|N|N||
|||Delta_g_iso|D|N|N||
|||orientation|AD|N|N||
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult|I|N|N||
|||State|I|N|N||
|||Irrep|I|N|N||
|RPA_Spin_Spin_Coupling|Y|numOfNucPairs|I|N|N|Number of nuclei pairs to|
|[Spin_Spin_Coupling]||||||calculate|
|||numOfNucPairsDSO|I|N|N|number of nuclear pairs<br>to calculate DSO|
|||numOfNucPairsPSO|I|N|N|number of nuclear pairs|
|||||||to calculate PSO|
|||numOfNucPairsFC|I|N|N|number of nuclear pairs<br>to calculate FC|
|||numOfNucPairsSD|I|N|N|number of nuclear pairs|
|||||||to calculate SD|
|||numOfNucPairsSD_FC|I|N|N|number of nuclear pairs<br>to calculate SD/FC|
|||pairsInfo|AI|N|N|Pairs Info: Col1->Index|
|||||||of<br>A.<br>Col2->Atom.|
|||||||Num. of A. Col3->Index|
|||||||of<br>B.<br>Col4->Atom.|
|||||||Num. of B.|
|||pairsDistances|AD|N|N|The distances of each|
|||||||pair|
|||pairsTotalSSCIso|AD|N|N|The Spin-Spin coupling|
|||||||constant for each pair|
|||Method|S|N|N||
|||Level|S|N|N||
|||Mult|I|N|N||
|||State|I|N|N||
|||Irrep|I|N|N||

continues on next page 

Table 9.3 – continued from previous page 

<!-- Start of picture text -->
RPA_Absorption_Spectrum Y Method I N N<br>[Absorption_Spectrum] RelCorrection I N N Type of relativistic<br>treatment in QDPT.<br>0->Unknow, 1->None,<br>2->SOC, 3->SSC,<br>4->SOC/SSC<br>DensType I N N Type of density<br>(electron/spin …).<br>0->Unknow, 1-<br>>Electronic, 2->Spin,<br>3->Trans/Electronic,<br>4->Tran/Spin<br>DeriType I N N Type of derivative<br>(w.r.t. to what pertur-<br>bation). 0->Unknown,<br>1->No Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad, 4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad<br>DensLevel I N N // Source of density:<br>relaxed, unrelaxed,<br>… 0->Unknown,<br>1->Linearized, 2-<br>>Unrelaxed, 3->Relaxed<br>Density_name S N N<br>Representation S N N Possible values: Un-<br>known, Length, Velocity<br>PointGroup S N N<br>DoHigherMoments B N N<br>NTrans I N N<br>ExcitationEnergies AD N N<br>States AI N N The initial and Final<br>states. Col1: Initial State<br>Col2: Initial Irrep Col3:<br>Final State Col4: Final<br>Irrep<br>Multiplicities AD N N Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state<br>Temperature D N N<br>continues on next page<br><!-- End of picture text -->

Table 9.3 – continued from previous page 

|RPA_ECD_Spectrum[ECD_Spectrum]|Y|Method<br>|I<br>I|N<br>N|N<br>N|T<br>f<br>liii|
|---|---|---|---|---|---|---|
|||RelCorrection||||ype<br>o<br>reatvstc<br>treatment<br>in<br>QDPT.<br>0->Unknow, 1->None,<br>2->SOC,<br>3->SSC,<br>4->SOC/SSC|
|||DensType|I|N|N|Type<br>of<br>density<br>(electron/spin<br>…).|
|||||||0->Unknow,<br>1-<br>|
|||||||>Electronic, 2->Spin,<br>3T/Elti|
|||||||->ransecronc,<br>4->Tran/Spin|
|||DeriType|I|N|N|Type<br>of<br>derivative<br>(w.r.t. to what pertur-|
|||||||bation). 0->Unknown,|
|||||||1->No<br>Derivative,<br>2->Electric/Dipole,|
|||||||3->Electric/Quad,<br>4-<br>|
|||||||>Magnetic/Dipole,|
|||||||5->Magnetic/Quad|
|||DensLevel|I|N|N|//<br>Source<br>of<br>density:<br><br>|
|||||||relaxed,<br>unrelaxed,<br>…<br>0->Unknown|
|||||||,<br>1->Linearized,<br>2-|
|||||||>Unrelaxed, 3->Relaxed|
|||Density_name|S|N|N||
|||Representation|S|N|N|Possible<br>values:<br>Un-|
|||||||known, Length, Velocity|
|||PointGroup|S|N|N||
|||DoHigherMoments|B|N|N||
|||NTrans|I|N|N||
|||ExcitationEnergies|AD|N|N||
|||States|AI|N|N|The<br>initial<br>and<br>Final|
|||||||states. Col1: Initial State<br>|
|||||||Col2: Initial Irrep Col3:|
|||||||Final State Col4: Final<br>|
|||||||Irrep|
|||Multiplicities|AD|N|N|Col1: Multiplicity of the|
|||||||initial state Col2: Multi-|
|||||||plicity of the final state|
|||Temperature|D|N|N||
|Energy|Y|Method|S|N|N||
|||totalEnergy|AD|N|N|Total energy of each state|
|||Mult|AI<br>|Y|N|Multiplicity of each state<br>|
|||Irrep|AI|Y|N|Irreducible representa-<br>|
|||||||tion of each state|
|||RelCorr|S|Y|N|Relativistic correction|
|||||||(SOC and/or SSC)|
|||NBlocks|I|Y|N|Number of multiplicity|
|||||||blocks|
|||NRoots|AI|Y|N|Number of roots in each|
|||||||block|
|||NTotalRoots|I|Y|N|Total number of roots|
|||Block|AI|Y|N|Block index of each state|
|||Root|AI|Y|N|Root index within the|
|||||||block|
|||FollowIRoot|I|Y|N|Index of the followed|
|||||||root|
|||AvgMult|AD|Y|N|Average multiplicity of<br>each<br>SO-/SS-coupled<br>state|
|||S2|AD|Y|N|<S**2> expectation<br>lidl(Mlt|
|||||||vaue, ea: u-<br>1)*(Mult+1)/4|

continues on next page 

|Table 9.3 – continued frompreviou<br> <br>|spage<br>|||
|---|---|---|---|
|SCF_Energy[Energy]<br>Y<br>Method<br>totalEner|S<br>AD|N<br>N|N<br>N<br>Total ener of each state|
|gy<br>Mult|AI|Y|gy<br>N<br>Multiplicity of each state|
|Irrep|AI|Y|N<br>Irreducible representa-<br>tion of each state|
|RelCorr|S|Y|<br>N<br>Relativistic correction|
||||(SOC and/or SSC)<br><br>|
|NBlocks|I|Y|N<br>Number of multiplicity<br>blocks|
|NRoots|AI|Y|N<br>Number of roots in each<br>|
||||block|
|NTotalRoots|I|Y|N<br>Total number of roots|
|Block|AI<br>|Y<br>|N<br>Block index of each state<br><br>|
|Root|AI|Y|N<br>Root index within the<br>block|
|FollowIRoot|I|Y|N<br>Index of the followed<br>|
|AvMult|AD|Y|root<br>N<br>Average multiplicity of|
|g|||<br>each<br>SO-/SS-coupled<br>|
|S2|AD|Y|state<br>N<br><S**2> expectation<br>|
||||value, ideal: (Mult-|
||||1)*(Mult+1)/4|
|SCF_Nuc_Gradient[Nuclear_Gradient]<br>Y<br>NAtoms|I|N|N|
|gradNorm<br>grad|D<br>AD|N<br>N|N<br>N|
|Method|S|N|N|
|Level|S|N|N|
|Mult|I<br>|N<br>|N<br>|
|State<br>Irrep|I<br>I|N<br>N|N<br>N|
|SCFDilMt[DilMt]<br>Y<br>dilMitd|D|N|N<br>au|
|_poe_omen poe_omen<br><br>poeagnue<br>dipoleElecContrib|AD|N|..<br>N<br>Electronic contribution|
|dipoleNucContrib|AD|N|N<br>Nuclear contribution|
|dipoleTotal<br>doAtomicDipole|AD<br>B|N<br>N|N<br>Total<br>N|
|atomicDipole|AD|Y|N<br>Atomic dipoles (NAtoms|
||||<br>* X,Y,Z)|
|Method|S|N|N|
|Level<br>|S<br>|N<br>|N<br>|
|Mult<br>State|I<br>I|N<br>N|N<br>N|
||I|N|N|
|Irrep<br>SCF_EFG_Tensor[EFG_Tensor]<br>Y<br>numOfNucs|I|N|N<br>Number of active nuclei|
|Method<br>Level|S<br>S|N<br>N|N<br>N|
|Mult|I|N|N|
|State|I|N|N|
|Irrep|I|N|N|
|NUC|I|N|Y<br>Index of the nuclei|
|Elems|I|N|Y<br>Atomic number of the<br>nuclei|
|Isotope|D<br>|N<br>|Y<br>Atomic mass<br><br>|
|I|D|N|Y<br>Spin of the nuclei|
|QFAC|D|N|Y<br>Prefactor|
|V|AD|N|Y<br>Raw tensor|
|VEigenvalues|AD|N|<br>Y<br>Eigenvalues|
|orientation<br>|AD<br>D|N<br>N|Y<br>Eigenvectors<br>Y|
|VIso<br>SCF_Polarizability[Polarizability]<br>Y<br>isotropicPolar<br>rawCartesian|D<br>AD|N<br>N|N<br>N<br>au|
|diagonalizedTensor<br>orientation|AD<br>AD|N<br>N|.<br>N<br>N|
|doAtomicPolar|B|N|N|
|atomicPolarIso|AD|Y|N<br>Atomic istotropic polar-|
||S|N|izabilities<br>N|
|Method<br>Level|S|N|N|
|Mult<br>|I<br>I|N<br>N|N<br>N|
|State<br>Irrep|I|N|N|

continues on next page 

|Table 9|.3 – continued frompreviou|spage||||
|---|---|---|---|---|---|
|SCF_Quadrupole_Moment<br>Y|isotropicQuadMoment|D|N|N|a.u.|
|[Quadrupole_Moment]|quadElecContrib|AD|N|N<br>Electronic contribution.<br>Order:<br>XX, YY, ZZ,<br>||
|||||XY, XZ, YZ||
||quadNucContrib|AD|N|N<br>Nuclear contribution.<br>||
|||||Order: XX, YY, ZZ,<br>||
|||||XY, XZ, YZ||
||quadTotal|AD|N|N<br>Total. Order: XX, YY,<br>||
|||||ZZ, XY, XZ, YZ||
||quadDiagonalized|AD|N|N<br>The diagonalized tensor|a.u.|
||doAtomicQuad|B|N|N||
||atomicQuad|AD|Y|N<br>Atomic<br>quadrupoles<br>||
|||||(NAtoms * XX, YY, ZZ,<br>XY, XZ, YZ)||
||Method<br>Level|S<br>S|N<br>N|N<br>N||
||Mult|I|N|N||
||State|I|N|N||
||Irrep|I|N|N||
|SCF_A_Tensor[A_Tensor]<br>Y|numOfNucs|I|N|N<br>Number of active nuclei||
||Method|S|N|N||
||Level|S|N|N||
||Mult|I|N|N||
||State|I|N|N||
||Irrep|I|N|N||
||NUC|I|N|Y<br>Index of the nuclei||
||Elem|I|N|Y<br>Atomic number of the||
|||||nuclei||
||Isotope|D|N|Y<br>Atomic mass||
||I|D|N|Y<br>Spin of the nuclei||
||PFAC|D|N|Y<br>PrefactorPFAC=alpha**2**||
|||||<br>*** ge * gN * be * bN (in**<br>**MHz.au**3)||
||ARaw|AD|N|Y<br>Raw tensor||
||AEigenvalues|AD|N|Y<br>Eigenvalues||
||orientation|AD|N|Y<br>Eigenvectors||
||AIso|D|N|Y||
|SCFATensorDeri1[ATensorDeri1]<br>Y|NAtoms|I|N|N<br>Number of atoms||
|___ __|numOfNucs|I|N|<br>N<br>Number of active nuclei||
||Method|S|N|N||
||Level|S|N|N||
||Mult|I|N|N||
||State|I<br>|N<br>|N<br>||
||Irrep|I|N|N||
||NUC|I|N|Y<br>Index of the nuclei||
||Elem|I|N|Y<br>Atomic number of the||
|||||nuclei||
||Isotope|D|N|Y<br>Atomic mass||
||I|D|N|Y<br>Spin of the nuclei||
||PFAC|D|N|Y<br>Prefactor PFAC=alpha**2**||
|||||*** ge * gN * be * bN (in**||
|||||**MHz.au**3)||
||AisoDeri1Raw|AD|N|Y<br>Derivative of Aiso: d1x|MHz|
|||||d1y d1z… d3Nx d3Ny<br>d3Nz|Bohr-<br>1|
||AdipDeri1Raw|AD|N|Y<br>Derivative<br>of<br>Adip:|MHz|
|||||rows: d1x d1y d1z…|Bohr-|
|||||d3Nx d3Ny d3Nz (ge-|1|
|||||ometric perturbation),<br>||
|||||cols:<br>xx, yy, zz, xy,<br>xz<br>z<br>(sin-diolar||
|||||,<br>y<br>pp<br>perturbation)||

continues on next page 

Table 9.3 – continued from previous page 

|SCF_Chemical_Shift[Chemical_Sh|ift]<br>Y|numOfNucs<br>Mthd|I<br>S|N<br>N|N<br>N|
|---|---|---|---|---|---|
|||eo<br>Level|S|N|N|
|||Mult|I|N|N|
|||State<br>Irre|I<br>I|N<br>N|N<br>N|
|||p<br>NUC|I|N|Y<br>Index of the nuclei|
|||Elems|I|N|Y<br>Atomic number of the<br>|
||||||nuclei|
|||SDSO|AD|N|Y<br>Diamagnetic contribu-<br>tion|
|||SPSO|AD|N|Y<br>Paramagnetic contribu-<br>|
|||STot<br>|AD<br>|N<br>|tion<br>Y<br>Total tensor<br><br>|
|||orientation|AD|N|Y<br>Eigenvectors|
|||sTotEigen<br>siso|AD<br>D|N<br>N|Y<br>Eigenvalues<br>Y|
|||saniso|D|N|Y|
|SCF_D_Tensor[D_Tensor]|Y|d_raw|AD|N|N|
|||d_eigenvalues|AD|N|N|
|||d_eigenvectors|AD|N|N|
|||D|D|N|N|
|||E|D|N|N|
|||Method|S|N|N|
|||Level|S|N|N|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep|I|N|N|
|SCF_G_Tensor[G_Tensor]|Y|g_matrix|AD|N|N|
|||g_elec|D|N|N<br>The free electron g-value<br>contribution|
|||g_RMC|D<br>|N|N<br>The reduced mass cor-<br>rection|
|||g_DSO|AD|N|N|
|||PSO|AD|N|N|
|||g_<br>g_Tot|AD|N|N|
|||g_iso|D|N|N|
|||Delta_g|AD|N|N|
|||Delta_g_iso|D|N|N|
|||orientation|AD|N|N|
|||Method|S<br>|N|N|
|||Level|S|N|N|
|||Mult|I<br>|N<br>|N<br>|
|||State<br>Irre|I<br>I|N<br>N|N<br>N|
|SCF_Magnetizability[“]|Y|p<br>mag_matrix<br>magDSO|AD<br>AD|N<br>N|N<br>N|
|||_<br>mag_PSO|AD|N|N|
|||mag_Tot|AD<br>|N<br>|N<br>|
|||mag_iso|D|N|N|
|||orientation|AD|N|N|
|||Method|S|N|N|
|||Level<br>|S<br>|N<br>|N<br>|
|||Mult<br>State|I<br>I|N<br>N|N<br>N|
|||Irrep|I|N|N|
|AutoCI_Magnetizability[“]|Y|mag_matrix|AD|N|N|
|||mag_DSO|AD|N|N|
|||mag_PSO<br>|AD<br>|N<br>|N<br>|
|||mag_Tot<br>magiso|AD<br>D|N<br>N|N<br>N|
|||_<br>orientation|AD|N|N|
|||Method|S|N|N|
|||Level|S|N|N|
|||Mult<br>|I<br>I|N<br>N|N<br>N|
|||State<br>Irrep|I|N|N|

continues on next page 

||Table 9|.3 – continued frompre|viouspage|||
|---|---|---|---|---|---|
|CASSCFMagnetizability[“]|Y|magmatrix|AD|N|N|
|_||_<br>mag_DSO<br>mag_PSO|AD<br>AD|N<br>N|N<br>N|
|||mag_Tot|AD|N|N|
|||mag_iso|D|N|N|
|||orientation|AD|N|N|
|||Method|S|N|N|
|||Level|S<br>|N<br>|N<br>|
|||Mult<br>State|I<br>I|N<br>N|N<br>N|
|||Irrep|I|N|N|
|CIS_Magnetizability[“]|Y|mag_matrix|AD|N|N|
|||mag_DSO|AD<br>|N|N|
|||mag_PSO|AD<br>|N<br>|N<br>|
|||mag_Tot|AD|N|N|
|||mag_iso|D|N|N|
|||orientation|AD|N|N|
|||Method|S|N|N|
|||Level|S|N|N|
|||Mult|I<br>|N<br>|N<br>|
|||State|I|N|N|
|||Irrep|I|N|N|
|ICE_Magnetizability[“]|Y|mag_matrix|AD|N|N|
|||mag_DSO|AD|N|N|
|||mPSO|AD|N|N|
|||ag_<br>mag_Tot|AD|N|N|
|||mag_iso|D|N|N|
|||orientation|AD|N|N|
|||Method|S|N|N|
|||Level|S|N|N|
|||Mult<br>State|I<br>I|N<br>N|N<br>N|
|||Irrep|I|N|N|
|MCRPA_Magnetizability[“]|Y|mag_matrix|AD|N|N|
|||mag_DSO|AD<br>|N<br>|N<br>|
|||mag_PSO|AD|N|N|
|||mag_Tot<br>mag_iso|AD<br>D|N<br>N|N<br>N|
|||orientation|AD|N|N|
|||Method|S|N|N|
|||Level|S|N|N|
|||Mult|I|N|N|
|||State|I|N|N|
|||Irrep|I|N|N|
|MDCI_Magnetizability[“]|Y|mag_matrix|AD|N|N|
|||mag_DSO|AD<br>|N<br>|N<br>|
|||mag_PSO|AD|N|N|
|||mag_Tot|AD|N|N|
|||mag_iso|D|N|N|
|||orientation|AD|N|N|
|||Method|S|N|N|
|||Level|S<br>|N<br>|N<br>|
|||Mult<br>State|I<br>I|N<br>N|N<br>N|
|||Irrep|I|N|N|
|MP2_Magnetizability[“]|Y|mag_matrix|AD|N|N|
|||mag_DSO|AD|N|N|
|||mag_PSO<br>|AD<br>|N<br>|N<br>|
|||mag_Tot<br>magiso|AD<br>D|N<br>N|N<br>N|
|||_<br>ii|AD|N|N|
|||orentaton<br>Method|S|N|N|
|||Level|S|N|N|
|||Mult<br>|I<br>I|N<br>N|N<br>N|
|||State<br>Irrep|I|N|N|

continues on next page 

||Table 9|.3 – continued frompreviou|spage|||
|---|---|---|---|---|---|
|MRCI_Magnetizability[“]|Y|mag_matrix<br>|AD<br>AD|N<br>N|N<br>N|
|||mag_DSO<br>mag_PSO|AD|N|N|
|||magTot|AD|N|N|
|||_<br>mag_iso|D|N|N|
|||orientation|AD|N|N|
|||Method<br>|S<br>|N<br>|N<br>|
|||Level|S|N|N|
|||Mult<br>S|I<br>I|N<br>N|N<br>N|
|||tate<br>Irrep|I|N|N|
|RASCI_Magnetizability[“]|Y|mag_matrix|AD<br>|N<br>|N<br>|
|||mag_DSO|AD|N|N|
|||mag_PSO|AD|N|N|
|||mag_Tot<br>mag_iso|AD<br>D|N<br>N|N<br>N|
|||orientation|AD|N|N|
|||Method|S|N|N|
|||Level|S|N|N|
|||Mult|I<br>|N<br>|N<br>|
|||State<br>Irrep|I<br>I|N<br>N|N<br>N|
|ROCIS_Magnetizability[“]|Y|mag_matrix|AD|N|N|
|||mag_DSO<br>maPSO|AD<br>AD|N<br>N|N<br>N|
|||g_<br>mag_Tot|AD|N|N|
|||magiso|D|N|N|
|||_<br>orientation|AD|N|N|
|||Method|S|N|N|
|||Level<br>|S<br>|N<br>|N<br>|
|||Mult|I|N|N|
|||State<br>Irre|I<br>I|N<br>N|N<br>N|
|RPA_Magnetizability[“]|Y|p<br>mag_matrix|AD|N|N|
|||magDSO|AD|N|N|
|||_<br>mag_PSO|AD|N|N|
|||mag_Tot|AD|N|N|
|||mag_iso|D<br>|N<br>|N<br>|
|||orientation|AD|N|N|
|||Method|S|N|N|
|||Level|S|N|N|
|||Mult|I|N|N|
|||State<br>Irrep|I<br>I|N<br>N|N<br>N|
|SCF_Spin_Spin_Coupling|Y|numOfNucPairs|I|N|N<br>Number of nuclei pairs to|
|[Spin_Spin_Coupling]|||||<br>calculate|
|||numOfNucPairsDSO|I|N|N<br>number of nuclear pairs|
||||||to calculate DSO<br><br>|
|||numOfNucPairsPSO|I|N|N<br>number of nuclear pairs|
||||||to calculate PSO|
|||numOfNucPairsFC|I|N|N<br>number of nuclear pairs|
||||||to calculate FC|
|||numOfNucPairsSD|I|N|N<br>number of nuclear pairs|
||||||<br>to calculate SD|
|||numOfNucPairsSD_FC|I|N|N<br>number of nuclear pairs<br>to calculate SD/FC|
|||pairsInfo|AI|N|<br>N<br>Pairs Info: Col1->Index|
||||||of<br>A.<br>Col2->Atom.<br>Num. of A. Col3->Index|
||||||of<br>B.<br>Col4->Atom.|
||||||Numof B|
|||pairsDistances|AD|N|. .<br>N<br>The distances of each|
|||pairsTotalSSCIso|AD|N|pair<br>N<br>The Spin-Spin coupling<br>|
|||Method<br>|S<br>|N<br>|constant for each pair<br>N<br>|
|||Level|S|N|N|
|||Mult<br>|I<br>I|N<br>N|N<br>N|
|||State<br>Irrep|I|N|N|

continues on next page 

Table 9.3 – continued from previous page 

<!-- Start of picture text -->
SCF_Absorption_Spectrum Y Method I N N<br>[Absorption_Spectrum] RelCorrection I N N Type of relativistic<br>treatment in QDPT.<br>0->Unknow, 1->None,<br>2->SOC, 3->SSC,<br>4->SOC/SSC<br>DensType I N N Type of density<br>(electron/spin …).<br>0->Unknow, 1-<br>>Electronic, 2->Spin,<br>3->Trans/Electronic,<br>4->Tran/Spin<br>DeriType I N N Type of derivative<br>(w.r.t. to what pertur-<br>bation). 0->Unknown,<br>1->No Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad, 4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad<br>DensLevel I N N // Source of density:<br>relaxed, unrelaxed,<br>… 0->Unknown,<br>1->Linearized, 2-<br>>Unrelaxed, 3->Relaxed<br>Density_name S N N<br>Representation S N N Possible values: Un-<br>known, Length, Velocity<br>PointGroup S N N<br>DoHigherMoments B N N<br>NTrans I N N<br>ExcitationEnergies AD N N<br>States AI N N The initial and Final<br>states. Col1: Initial State<br>Col2: Initial Irrep Col3:<br>Final State Col4: Final<br>Irrep<br>Multiplicities AD N N Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state<br>Temperature D N N<br><!-- End of picture text -->

continues on next page 

#### Table 9.3 – continued from previous page 

|SCF_ECD_Spectrum[ECD_Spectrum]|Y<br>Method|I|N|N|
|---|---|---|---|---|
||RelCorrection|I<br>|N<br>|N<br>Type<br>of<br>relativistic<br>treatment<br>in<br>QDPT.<br>0->Unknow, 1->None,<br>2->SOC,<br>3->SSC,<br>4->SOC/SSC<br><br><br><br>|
||DensType|I|N|N<br>Type<br>of<br>density<br>(electron/spin<br>…).<br>0->Unknow,<br>1-|
|||||>Electronic, 2->Spin,<br>3->Trans/Electronic,|
|||||4->Tran/Spin|
||DeriType|I|N|N<br>Type<br>of<br>derivative<br>|
|||||(w.r.t. to what pertur-|
|||||bation). 0->Unknown,|
|||||1->No<br>Derivative,<br>2->Electric/Dipole,|
|||||3->Electric/Quad,<br>4-|
|||||>Magnetic/Dipole,<br>5->Magnetic/Quad|
||DensLevel|I|N|N<br>//<br>Source<br>of<br>density:|
|||||relaxed,<br>unrelaxed,<br>|
|||||…<br>0->Unknown,|
|||||1->Linearized,<br>2-|
|||||>Unrelaxed, 3->Relaxed|
||Density_name|S|N|N|
||Representation|S|N|N<br>Possible<br>values:<br>Un-|
|||||known, Length, Velocity|
||PointGroup|S<br>|N<br>|N<br>|
||DoHigherMoments|B<br>|N<br>|N<br>|
||NTrans|I|N|N|
||ExcitationEnergies|AD|N|N|
||States|AI|N|N<br>The<br>initial<br>and<br>Final|
|||||states. Col1: Initial State|
|||||Col2: Initial Irrep Col3:|
|||||Final State Col4: Final|
|||||Irrep|
||Multiplicities|AD|N|N<br>Col1: Multiplicity of the<br>initial state Col2: Multi-|
|||||plicity of the final state|
||Temperature|D|N|N|
|||||continues on next page|

Table 9.3 – continued from previous page 

|DeltaSCF_Absorption_Spectrum<br>[Absorption_Spectrum]|Y|Method<br>RelCorrection|I<br>I|N<br>N<br>N<br>N<br>Type<br>of<br>relativistic<br>treatment<br>in<br>QDPT.<br>0->Unknow, 1->None,<br>2->SOC,<br>3->SSC,<br>|
|---|---|---|---|---|
|||||4->SOC/SSC|
|||DensType|I|N<br>N<br>Type<br>of<br>density<br>(electron/spin<br>…).|
|||||0->Unknow,<br>1-<br>>Eltrni 2>Sin|
|||||ecoc, -p,<br>3->Trans/Electronic,|
|||||4->Tran/Spin|
|||DeriType|I|N<br>N<br>Type<br>of<br>derivative<br>(w.r.t. to what pertur-|
|||||bation). 0->Unknown,<br>1->No<br>Derivative,|
|||||2->Electric/Dipole,<br>3->Electric/Quad,<br>4-|
|||||>Magnetic/Dipole,|
|||||5->Magnetic/Quad|
|||DensLevel|I|N<br>N<br>//<br>Source<br>of<br>density:|
|||||relaxed,<br>unrelaxed,<br>…<br>0->Unknown,|
|||||1->Linearized,<br>2-|
|||||>Unrelaxed 3->Relaxed|
|||Density_name|S|,<br>N<br>N|
|||Representation|S|N<br>N<br>Possible<br>values:<br>Un-|
|||PointGroup|S|known, Length, Velocity<br>N<br>N|
|||DoHigherMoments<br>|B<br>|N<br>N<br><br>|
|||NTrans<br>ExcitationEnergies|I<br>AD|N<br>N<br>N<br>N|
|||States|AI|N<br>N<br>The<br>initial<br>and<br>Final<br>|
|||||states. Col1: Initial State<br>Col2:InitialIrrepCol3:|
|||||<br>Final State Col4: Final<br>Irrep|
||||AD|N<br>N<br>Cl1Mlilii f h|
|||Multiplicities||o: utpcty o te<br>|
|||||initial state Col2: Multi-<br>plicity of the final state<br><br>|
|||Temperature|D|N<br>N|
|SOC_Energy_Correction|N|total_SOC_energy|D|N<br>N|
|||total_non_SOC_energy|D<br>|N<br>N<br><br>|
|||nuclear_energy<br>SOC_correction<br>|D<br>D<br>|N<br>N<br>N<br>N<br><br><br>**|
|STEOM|N|S2|AD|N<br>N<br><S2>|
|||PercentageActiveCharac<br>Method|ter<br>AD<br>S|N<br>N<br>N<br>N|
|||excitationEnergies|AD|N<br>N<br>Total energy of each state|
|||Mult<br>|AI<br>|Y<br>N<br>Multiplicity of each state<br><br><br>|
|||Irrep|AI|Y<br>N<br>Irreducible representa-<br>tion of each state|
|||RelCorr|S|Y<br>N<br>Relativistic correction<br>(SOC and/or SSC)|
|||NBlocks|I|Y<br>N<br>Number of multiplicity<br>|
|||NRoots|AI|blocks<br>Y<br>N<br>Number of roots in each|
|||||block|
|||NTotalRoots|I|Y<br>N<br>Total number of roots|
|||Block|AI|Y<br>N<br>Block index of each state|
|||Root|AI|<br>Y<br>N<br>Root index within the<br>block|
|||FollowIRoot|I|Y<br>N<br>Index of the followed<br>|
|||AvgMult|AD|root<br>Y<br>N<br>Average multiplicity of|
|||||<br>each<br>SO-/SS-coupled<br>state|
|||S2|AD|Y<br>N<br><S**2> expectation<br>|
|||||value, ideal: (Mult-<br>1)*(Mult+1)/4|
|||||continues on next page|

#### Table 9.3 – continued from previous page 

<!-- Start of picture text -->
Absorption_Spectrum Y Method I N N<br>RelCorrection I N N Type of relativistic<br>treatment in QDPT.<br>0->Unknow, 1->None,<br>2->SOC, 3->SSC,<br>4->SOC/SSC<br>DensType I N N Type of density<br>(electron/spin …).<br>0->Unknow, 1-<br>>Electronic, 2->Spin,<br>3->Trans/Electronic,<br>4->Tran/Spin<br>DeriType I N N Type of derivative<br>(w.r.t. to what pertur-<br>bation). 0->Unknown,<br>1->No Derivative,<br>2->Electric/Dipole,<br>3->Electric/Quad, 4-<br>>Magnetic/Dipole,<br>5->Magnetic/Quad<br>DensLevel I N N // Source of density:<br>relaxed, unrelaxed,<br>… 0->Unknown,<br>1->Linearized, 2-<br>>Unrelaxed, 3->Relaxed<br>Density_name S N N<br>Representation S N N Possible values: Un-<br>known, Length, Velocity<br>PointGroup S N N<br>DoHigherMoments B N N<br>NTrans I N N<br>ExcitationEnergies AD N N<br>States AI N N The initial and Final<br>states. Col1: Initial State<br>Col2: Initial Irrep Col3:<br>Final State Col4: Final<br>Irrep<br>Multiplicities AD N N Col1: Multiplicity of the<br>initial state Col2: Multi-<br>plicity of the final state<br>Temperature D N N<br>continues on next page<br><!-- End of picture text -->

|Table 9|.3 – continued frompreviouspage|||
|---|---|---|---|
|ECD_Spectrum<br>Y|Method<br>I<br><br>|N<br>|N<br><br><br><br>|
||RelCorrection<br>I|N|N<br>Type<br>of<br>relativistic<br>treatment<br>in<br>QDPT.|
||||0->Unknow 1->None|
||||, ,<br>2->SOC,<br>3->SSC,|
||||4->SOC/SSC<br><br><br><br>|
||DensType<br>I|N|N<br>Type<br>of<br>density<br>(electron/spin<br>…).|
||||0->Unknow,<br>1-<br>|
||||>Electronic, 2->Spin,|
||||<br>3->Trans/Electronic|
||||,<br>4->Tran/Spin|
||DeriType<br>I|N|N<br>Type<br>of<br>derivative<br>(w.r.t. to what pertur-|
||||bation). 0->Unknown,<br>1N<br>Diti|
||||->o<br>ervave,<br>2->Electric/Dipole,|
||||3->Electric/Quad,<br>4-<br>|
||||>Magnetic/Dipole,|
||||5->Magnetic/Quad|
||DensLevel<br>I|N|N<br>//<br>Source<br>of<br>density:|
||||relaxed,<br>unrelaxed,<br>…<br>0->Unknown,|
||||1->Linearized,<br>2-|
||Density_name<br>S|N|>Unrelaxed, 3->Relaxed<br>N|
||Representation<br>S|N|N<br>Possible<br>values:<br>Un-|
||||known, Length, Velocity|
||PointGroup<br>S<br><br>|N<br>|N<br>|
||DoHigherMoments<br>B|N|N|
||NTrans<br>I<br>ExcitationEnergies<br>AD<br>|N<br>N|N<br>N<br><br><br><br>|
||States<br>AI|N|N<br>The<br>initial<br>and<br>Final|
||||states. Col1: Initial State<br>|
||||Col2: Initial Irrep Col3:|
||||Final State Col4: Final<br>|
||Multiplicities<br>AD|N|Irrep<br>N<br>Col1: Multiplicity of the|
||||initial state Col2: Multi-<br>i|
||Temerature<br>D|N|plicity of the final state<br>N|
|THERMOCHEMISTRY_Energies<br>Y|p<br><br>temperature<br>D|N|N|
||pressure<br>D<br>totalMass<br>D|N<br>N|N<br>N|
||spinDegeneracy<br>I|N|N|
||elEnergy<br>D|N|N|
||transEnergy<br>D|N|N|
||rotEnergy<br>D<br>|N<br>|N<br>|
||vibEnergy<br>D|N|N|
||numOfFreqs<br>I|N|N|
||freqScalingFactor<br>D|N|N|
||FREQ<br>AD|N|N<br>cm^-|
||||1|
||zpe<br>D<br>innerEnerU<br>D|N<br>N|N<br>N|
||gy<br><br>enthalpyH<br>D|N|N|
||qEl<br>D<br><br>|N<br>|N<br>|
||qRot<br>D<br>qVib<br>D|N<br>N|N<br>N|
||D|N|N|
||qTrans<br><br>entropyS<br>D|N|N|
||freeEnergyG<br>D<br>isLinear<br>B|N<br>N|N<br>N|
|VdWCorrection<br>N|vdW<br>D|N|N|
|_<br>|vdW_atomic<br>AD|Y|N|
|Calculation_Status<br>N|version<br>S<br><br>|N<br>|N<br>|
||progName<br>S<br>Status<br>S|N<br>N|N<br>N|

continues on next page 

||Table 9.3 – continued fromprevio|uspage||||
|---|---|---|---|---|---|
|MDCI_EOM_Energies|Y<br>groundRefEnergy|D|N|N|Ground State Reference|
||||||Energy|
||groundCorrEnergy|D|N|N|Ground State Correlation<br>|
||||||Energy|
||groundTotalEnergy|D|N|N|Ground State Total<br>MDCI Energy|
|CASPT2_Dipole_Moment[Dipole_Mo|ment]<br>Y<br>dipoleMagnitude|D|N|N|a.u.|
||dipoleElecContrib|AD|N|N|Electronic contribution|
||dipoleNucContrib|AD|N|N|Nuclear contribution|
||dipoleTotal|AD|N|N|Total|
||doAtomicDipole|B|N|N||
||atomicDipole|AD|Y|N|Atomic dipoles (NAtoms<br>* X,Y,Z)|
||Method|S|N|N||
||Level|S|N|N||
||Mult|I|N|N||
||State|I|N|N||
||Irrep|I|N|N||
|CAS_CUSTOM_Dipole_Moment|Y<br>dipoleMagnitude|D|N|N|a.u.|
|[Dipole_Moment]|dipoleElecContrib|AD|N|N|Electronic contribution|
||dipoleNucContrib|AD|N|N|Nuclear contribution|
||dipoleTotal|AD|N|N|Total|
||doAtomicDipole|B|N|N||
||atomicDipole|AD|Y|N|Atomic dipoles (NAtoms|
||||||* X,Y,Z)|
||Method|S|N|N||
||Level|S|N|N||
||Mult|I|N|N||
||State|I|N|N||
||Irrep|I|N|N||
|CASPT2_G_Tensor[G_Tensor]|Y<br>g_matrix|AD|N|N||
||g_elec|D|N|N|The free electron g-value<br>contribution|
||g_RMC|D|N|N|The reduced mass cor-<br>rection|
||g_DSO|AD|N|N||
||g_PSO|AD|N|N||
||g_Tot|AD|N|N||
||g_iso|D|N|N||
||Delta_g|AD|N|N||
||Delta_g_iso|D|N|N||
||orientation|AD|N|N||
||Method|S|N|N||
||Level|S|N|N||
||Mult|I|N|N||
||State|I|N|N||
||Irrep|I|N|N||

continues on next page 

Table 9.3 – continued from previous page 

|MDCI_ADLD|N<br>numOfFragments<br>ADLDcorrAtomicMullike|I<br>n<br>AD|N<br>N<br>Y<br>N|The number of fragments<br>Atomic<br>correlation|
|---|---|---|---|---|
||_|||contributions - Mulliken<br>h|
||ADLDcorrFrag_Mulliken|AD|Y<br>N|sceme<br>Fragment<br>correlation<br>contributions - Mulliken<br>scheme|
||ADLDdispAtomic_Mullike|n<br>AD|Y<br>N|Atomic dispersion con-<br>|
|||||tributions - Mulliken<br>scheme|
||ADLDdispFrag_Mulliken|AD|Y<br>N|Fragment<br>dispersion<br>ibi  Mllik|
|||||contrutons - uen<br>scheme|
||ADLDcorrAtomic_Loewdin|AD|Y<br>N|Atomic<br>correlation|
|||||contributions - Loewdin|
|||||<br>scheme|
||ADLDcorrFrag_Loewdin|AD|Y<br>N|Fragment<br>correlation<br>contributions - Loewdin|
|||||scheme|
||ADLDdispAtomic_Loewdin|AD|Y<br>N|Atomic dispersion con-<br><br>|
|||||tributions<br>-<br>Loewdin<br>scheme|
||ADLDdispFragLoewdin|AD|Y<br>N|Fragment<br>dispersion|
||_|||contributions - Loewdin<br>scheme|
||ADLDcorrAtomic_Hirshfe|ld<br>AD|Y<br>N|Atomic<br>correlation|
|||||contributions - Hirshfeld<br>h|
||ADLDcorrFrag_Hirshfeld|AD|Y<br>N|sceme<br>Fragment<br>correlation<br>|
|||||contributions - Hirshfeld<br>scheme|
||ADLDdispAtomic_Hirshfe|ld<br>AD|Y<br>N|Atomic dispersion con-<br>tributions - Hirshfeld<br>scheme|
||ADLDdispFrag_Hirshfeld|AD|Y<br>N|Fragment<br>dispersion<br>contributions - Hirshfeld|
|||||<br>h|
||ADLDcorrAtomic_Mullike|n_aa<br>AD|Y<br>N|sceme<br>Alpha-alpha Atomic cor-<br>relation contributions -|
|||||Mulliken scheme|
||ADLDcorrFrag_Mulliken_|aa<br>AD|Y<br>N|<br>Alpha-alpha<br>Fragment<br>|
|||||correlation contributions<br>- Mulliken scheme|
||ADLDdispAtomicMullik|naa<br>AD|Y<br>N|Alpha-alpha Atomic dis-|
||_|_||<br>persion contributions -<br>Mulliken scheme|
||ADLDdispFrag_Mulliken_|aa<br>AD|Y<br>N|Alpha-alpha Fragment|
|||||dispersion contributions<br>- Mulliken scheme|
||ADLDcorrAtomic_Loewdin|_aa<br>AD|Y<br>N|<br>Alpha-alpha Atomic cor-<br>|
|||||relation contributions -<br>Loewdin scheme|
||ADLDcorrFrag_Loewdin_a|a<br>AD|Y<br>N|Alpha-alpha<br>Fragment<br>correlation contributions<br>- Loewdin scheme|
||ADLDdispAtomicLoewdin|aa<br>AD|Y<br>N|Alpha-alpha Atomic dis-|
||_|_||<br>persion contributions -<br>Loewdin scheme|
||ADLDdispFrag_Loewdin_a|a<br>AD|Y<br>N|<br>Alpha-alpha Fragment|
|||||dispersion contributions<br>- Loewdin scheme|
||ADLDcorrAtomic_Hirshfe|ld_aa<br>AD|Y<br>N|<br>Alpha-alpha Atomic cor-<br>|
|||||relation contributions -<br>Hirshfeld scheme|
||ADLDcorrFraHirshfel|aa<br>AD|Y<br>N|Alha-alha<br>Frament|
||g_|_<br>||pp<br>g<br>correlation contributions<br>- Hirshfeld scheme|
||ADLDdispAtomic_Hirshfe|ld_aa<br>AD|Y<br>N|Alpha-alpha Atomic dis-|
|||||<br>persion contributions -<br>Hirshfeld scheme|
||ADLDdispFrag_Hirshfeld|_aa<br>AD|Y<br>N|<br>Alpha-alpha Fragment<br>|
|||||dispersion contributions<br>- Hirshfeld scheme|
||ADLDcorrAtomicMllik|nbb<br>AD|Y<br>N|<br>Beta-betaAtomiccor-|
|**1704**|_u<br>|_<br><br>**Chap**|**ter 9. **|<br>relation contributions -<br>Mulliken scheme<br> **Utilities and Visualization**|
||ADLDcorrFrag_Mulliken_|bb<br>AD|Y<br>N|Beta-beta Fragment cor-<br>relation contributions -<br>|
||ADLDdispAtomic_Mullike|n_bb<br>AD|Y<br>N|Mulliken scheme<br>Beta-beta Atomic disper-|

<!-- Start of picture text -->
sion contributions - Mul-<br>liken scheme<br>ADLDdispFrag_Mulliken_bbAD Y N Beta-beta Fragment dis-<br>persion contributions -<br>Mulliken scheme<br>ADLDcorrAtomic_Loewdin_bbAD Y N Beta-beta Atomic cor-<br>relation contributions -<br>Loewdin scheme<br>ADLDcorrFrag_Loewdin_bbAD Y N Beta-beta Fragment cor-<br>relation contributions -<br>Loewdin scheme<br>ADLDdispAtomic_Loewdin_bbAD Y N Beta-beta Atomic dis-<br>persion contributions -<br>Loewdin scheme<br>ADLDdispFrag_Loewdin_bbAD Y N Beta-beta Fragment dis-<br>persion contributions -<br>Loewdin scheme<br>ADLDcorrAtomic_Hirshfeld_bbAD Y N Beta-beta Atomic cor-<br>relation contributions -<br>Hirshfeld scheme<br>ADLDcorrFrag_Hirshfeld_bbAD Y N Beta-beta Fragment cor-<br>relation contributions -<br>Hirshfeld scheme<br>ADLDdispAtomic_Hirshfeld_bbAD Y N Beta-beta Atomic disper-<br>sion contributions - Hir-<br>shfeld scheme<br>ADLDdispFrag_Hirshfeld_bbAD Y N Beta-beta Fragment dis-<br>persion contributions -<br>Hirshfeld scheme<br>ADLDcorrAtomic_Mulliken_abAD Y N Alpha-beta Atomic cor-<br>relation contributions -<br>Mulliken scheme<br>ADLDcorrFrag_Mulliken_abAD Y N Alpha-beta Fragment<br>correlation contributions<br>- Mulliken scheme<br>ADLDdispAtomic_Mulliken_abAD Y N Alpha-beta Atomic dis-<br>persion contributions -<br>Mulliken scheme<br>ADLDdispFrag_Mulliken_abAD Y N Alpha-beta Fragment<br>dispersion contributions<br>- Mulliken scheme<br>ADLDcorrAtomic_Loewdin_abAD Y N Alpha-beta Atomic cor-<br>relation contributions -<br>Loewdin scheme<br>ADLDcorrFrag_Loewdin_abAD Y N Alpha-beta Fragment<br>correlation contributions<br>- Loewdin scheme<br>ADLDdispAtomic_Loewdin_abAD Y N Alpha-beta Atomic dis-<br>persion contributions -<br>Loewdin scheme<br>ADLDdispFrag_Loewdin_abAD Y N Alpha-beta Fragment<br>dispersion contributions<br>- Loewdin scheme<br>ADLDcorrAtomic_Hirshfeld_abAD Y N Alpha-beta Atomic cor-<br>relation contributions -<br>Hirshfeld scheme<br>ADLDcorrFrag_Hirshfeld_abAD Y N Alpha-beta Fragment<br>correlation contributions<br>- Hirshfeld scheme<br>ADLDdispAtomic_Hirshfeld_abAD Y N Alpha-beta Atomic dis-<br>persion contributions -<br>Hirshfeld scheme<br><!-- End of picture text -->

Table 9.3 – continued from previous page 

|MDCI_ADEX|N|numOfFragments<br>|I<br>|N<br>|N<br>|The number o<br>|f fragments<br>|
|---|---|---|---|---|---|---|---|
|||ADEXAtomic_Mulliken|AD|Y|N|Atomic contr<br>Mulliken sch|ibutions -<br>eme|
|||ADEXFrag_Mulliken|AD|Y|N|Fragment con<br>|tributions -<br>|
|||||||Mulliken sch|eme|
|||ADEXAtomic_Loewdin|AD|Y|N|Atomic contr|ibutions -|
|||||||Loewdin sch|eme|
|||ADEXFrag_Loewdin|AD|Y|N|Fragment con<br>|tributions -<br>|
|||||||Loewdin sch|eme|
|||ADEXAtomic_Hirshfeld|AD|Y|N|Atomic contr<br>|ibutions -<br>|
|||||||Hirshfeld sch|eme|
|||ADEXFrag_Hirshfeld|AD|Y|N|Fragment con|tributions -|
|||||||Hirshfeld sch|eme|
|||ADEXAtomic_Mulliken_aa|AD|Y|N|Alpha-alpha<br>|Atomic<br>|
|||||||contributions<br>scheme|- Mulliken|
|||ADEXFrag_Mulliken_aa|AD|Y|N|Alpha-alpha<br>|Fragment<br>|
|||||||contributions|- Mulliken|
|||||||scheme||
|||ADEXAtomic_Loewdin_aa|AD|Y|N|Alpha-alpha<br>contributions|Atomic<br>- Loewdin|
|||||||scheme||
|||ADEXFrag_Loewdin_aa|AD|Y|N|Alpha-alpha|Fragment|
|||||||contributions|- Loewdin|
|||||||scheme||
|||ADEXAtomic_Hirshfeld_a|a<br>AD|Y|N|Alpha-alpha<br>contributions|Atomic<br>- Hirshfeld|
|||||||<br>scheme||
|||ADEXFrag_Hirshfeld_aa|AD|Y|N|Alpha-alpha<br>|Fragment<br>|
|||||||contributions|- Hirshfeld|
|||||||scheme||
|||ADEXAtomic_Mulliken_bb|AD|Y|N|Beta-beta At|omic con-|
|||||||tributions -|Mulliken|
|||||||scheme||
|||ADEXFrag_Mulliken_bb|AD|Y|N|Beta-beta|Fragment|
|||||||contributions<br>|- Mulliken|
|||||||scheme||
|||ADEXAtomic_Loewdin_bb|AD|Y|N|Beta-beta At|omic con-|
|||||||tributions - <br>scheme|Loewdin|
|||ADEXFrag_Loewdin_bb|AD|Y|N|Beta-beta|Fragment|
|||||||contributions|- Loewdin|
|||||||scheme||
|||ADEXAtomic_Hirshfeld_b|b<br>AD|Y|N|Beta-beta At|omic con-|
|||||||tributions -|Hirshfeld|
|||||||scheme||
|||ADEXFrag_Hirshfeld_bb|AD|Y|N|Beta-beta|Fragment|
|||||||contributions|- Hirshfeld|
|||||||scheme||
|MDCI_LED|N|numOfFragments|I|N|N|The number o|f fragments|
|||sumNonDisStrong|D|N|N|Sumofnon|dispersive|
|||||||<br>correlation st|rong pairs|
|||sumNonDisWeak|D|N|N|<br>Sum of non d|<br>ispersive|
|||||||<br>correlation w|<br>eak pairs|
|||electrostRef|AD|N|N|Electrostatics|reference|
|||exchangeRef<br>|AD<br>|N<br>|N<br>|Exchange ref<br>|erence<br>|
|||dispContr|AD|N|N|Strong pair d|ispersion|
|||||||contribution||
|||dispWeak|AD|N|N|Weak pair di|spersion|
|||||||contribution||
|||refInt<br>|AD<br>|N<br>|N<br>|Interaction re<br>|ference<br>|
|||corrInt<br>totInt|AD<br>AD|N<br>N|N<br>N|Interaction co<br>Interaction to|rrelation<br>tal|

continues on next page 

||Table 9.3 – continued fromp|reviouspage||||
|---|---|---|---|---|---|
|NaturalOrbitals|N<br>NEL|I|N|N||
|_|NSOMO|I|N|N||
||NDOMO|I<br>|N<br>|N<br>||
||NVMO|I|N|N||
||NNatoOrbs<br>OccUno|I<br>AD|N<br>N|N<br>N|Occupation of natural or-|
||||||<br>bitals|
||OccUnso|AD|N|N|Occupation of spin natu-|
||||||ral orbitals|
|Calculation_Timings|N<br>GTOINT|D|Y|N||
||STOINT|D|Y|N||
||SCF|D|Y|N||
||SCFGRAD|D|Y|N||
||GSTEP|D|Y|N||
||PLOT|D|Y|N||
||MOM|D|Y|N||
||MP2|D|Y|N||
||CPSCF|D|Y|N||
||LOC|D|Y|N||
||CIS|D|Y|N||
||MRCI|D|Y|N||
||REL|D|Y|N||
||SOC|D|Y|N||
||EPRNMR|D|Y|N||
||CASSCF|D|Y|N||
||MDCI|D<br>|Y<br>|N<br>||
||CHELPG|D|Y|N||
||ROCIS|D<br>|Y<br>|N<br>||
||MRCC|D|Y|N||
||FCI|D<br>|Y<br>|N<br>||
||MD|D|Y|N||
||FREQ|D|Y|N||
||FREQ_NUM|D|Y|N||
||COMPOUND|D|Y|N||
||CIPSI|D|Y|N||
||AUTOCI|D|Y|N||
||ESD|D|Y|N||
||DLPNOCC|D|Y|N||
||MCRPA|D|Y|N||
||NEB|D|Y|N||
||CONFSC|D|Y|N||
||ANMR|D|Y|N||
||MM|D|Y|N||
||MMGRAD|D|Y|N||
||XTB|D|Y|N||
||XTBGRAD|D|Y|N||
||LFT|D|Y|N||
||EXT|D|Y|N||
||EXT_HESS|D|Y|N||
||ONIOM_S|D|Y|N||
||ONIOM_M|D<br>|Y<br>|N<br>||
||ONIOM_L|D|Y|N||
||PROPINT|D|Y|N||
||RESPONSE|D|Y|N||
||PROP|D|Y|N||
||CASRESP|D|Y|N||
||MP2RESP|D|Y|N||
||COSMORS|D|Y|N||
||AUTOCIRESP|D|Y|N||
||GOAT|D|Y|N||
||CISRESP|D|Y|N||
||EDA<br>|D<br>D|Y<br>Y|N<br>N||
||AUTOAS<br>SUM|D|Y|N||

continues on next page 

Table 9.3 – continued from previous page 

|SCF_Timings<br>N<br>NSCFIterations|I|N<br>N<br>Number of SCF itera-<br>tions|
|---|---|---|
|TOTAL|D|Y<br>N|
|PREP<br>|D<br>|Y<br>N<br><br>|
|GUESS|D|Y<br>N|
|FOCK<br>|D<br>D|Y<br>N<br>Y<br>N|
|DENS|||
|DIAG|D|Y<br>N|
|ETOT<br>POP|D<br>D|Y<br>N<br>Y<br>N|
|TRAFO|D|Y<br>N|
|ORTHO|D|Y<br>N|
|DIIS|D|Y<br>N|
|SOSCF|D|Y<br>N|
|NR|D|Y<br>N|
|SMARTSCF_DIIS|D<br>|Y<br>N<br><br>|
|SMARTSCF_BFGS|D|Y<br>N|
|SMARTSCF_ORBUP|D|Y<br>N|
|SMARTSCF_SO_GUESS<br>SMARTSCF_AH|D<br>D|Y<br>N<br>Y<br>N|
|SMARTSCFNR|D|Y<br>N|
|_<br>SMARTSCF_INFRASTRUC|TURE<br>D|Y<br>N|
|J|D|Y<br>N|
|X|D|Y<br>N|
|XC|D|Y<br>N|
|GRID|D|Y<br>N|
|FSYMMETR|D|Y<br>N|
|PSYMMETR<br>|D<br>|Y<br>N<br><br>|
|FOCKSTART|D|Y<br>N|
|SOLV|D|Y<br>N|
||D|Y<br>|
|SOLV_INIT<br>SOLV_FINAL|D|N<br>Y<br>N|
|INTPREP|D|Y<br>N|
|_<br>INT_PRESCREEN|D|Y<br>N|
|INTBF|D|Y<br>N|
|_<br>INT_DENS|D|Y<br>N|
|INT_DENSIO|D|Y<br>N|
|INT_FUNC|D|Y<br>N|
|INT_POT|D|Y<br>N|
|INT_POTIO|D<br>|Y<br>N<br><br>|
|INT_SKALA|D|Y<br>N|
|INT_SUM<br>|D<br>|Y<br>N<br><br>|
|SPLITRIJ<br>COSX|D<br>D|Y<br>N<br>Y<br>N|
|COSX1C|D<br>|Y<br>N<br><br>|
|RIJK|D|Y<br>N|
|STABANA|D|Y<br>N|
|DFET|D|Y<br>N|
|NONLOC_DFT|D|Y<br>N|
|ADFT_GUESS|D|Y<br>N|
|ADFT_JDENS|D|Y<br>N|
|ADFT_JMAT|D<br>|Y<br>N<br><br>|
|ADFT_XDENS|D|Y<br>N|
|ADFT_XMAT<br>|D<br>|Y<br>N<br><br>|
|ADFT_TMAT<br>ADFTEQNSOLV|D<br>D|Y<br>N<br>Y<br>N|
|_<br>ECRISM|D|Y<br>N|
|ECRISM_QESP|D|Y<br>N|
|ECRISM_TOOL<br>|D<br>|Y<br>N<br><br>|
|ECRISM_FOCK<br>FROZCORE|D<br>D|Y<br>N<br>Y<br>N|
|Solvation_Details<br>N<br>Solvent|S|N<br>N|
|Epsilon|D|N<br>N|
|Refrac|D<br>|N<br>N<br><br>|
|RSolv|D|N<br>N|
|SurfaceType<br>|S<br>|N<br>N<br><br>|
|CPCMDielEnergy|D|N<br>N|
|NPoints<br>|I<br>D|N<br>N<br>N<br>N|
|SurfaceArea<br>VPT2<br>Y<br>zpeAnharmonicCorr|D|N<br>N|

continues on next page 

Table 9.3 – continued from previous page 

|Geometry|N|NAtoms|I|N|N||
|---|---|---|---|---|---|---|
|||NCorelessECP|I|N|N||
|||NGhostAtoms|I|N|N||
|||Coordinates|CC|N|N|Bohr|
|||ATNO|AI|N|N||
|||coreless_ECP|AI|Y|N|Non-zero for cECPs|
|||ghostAtoms|AI|Y|N|Non-zero for ghost atoms|
|||fragments|AI|Y|N|Fragment ID|

> 1 The name in brackets (if given) is the base property name, which is used for JSON export. 

> 2 Are multiple properties with the same base property name allowed. If so, the JSON value is a list of properties. 

> 3 Type, abbreviated as follows: D: Double, C: Complex, I: Integer, B: Boolean, S: String, AD: ArrayOfDoubles, AC: 

> ArrayOfComplex, AI: ArrayOfIntegers, AB: ArrayOfBooleans, CC: Coordinates, 

> 4 Whether the component is optional (only stored if applicable). 

> 5 Whether there are multiple entries of the component. In JSON, these will be stored as a list. 

**CHAPTER TEN** 

# **ARCHITECTURE OF ORCA** 

