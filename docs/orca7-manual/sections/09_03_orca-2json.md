# **9.3 orca_2json** 

This utility program supports the exchange of external ORCA data like geometry, orbitals and basisets but also of internal ORCA data like 1-electron and 2-electron integals with other programs. 

## **9.3.1 Export ORCA data** 

The program reads information like geometries, basis sets, MOs etc. stored in the .gbw file or other equivalent ones as .uno, .mp2nat, .qro etc. and calculates integrals to export them in JSON standard output formats. For density information the .densities file must also be available. The program is called as a standalone via command line. 

### **Syntax:** 

orca_2json BaseName.gbw -options or orca_2json BaseName.mp2nat -options or orca_2json BaseName.uno -options 

The following ASCII and binary JSON-formats are available as command line options. It is possible to specify more than one format option. 

-json Write ASCII JSON file (default) -bson Write binary JSON file -ubjson Write universal binary JSON specification file -msgpack Write MessagePack file 

In addition two more options are availble. The first of them is used to translate a basename.property.txt file to a corresponding one in JSON format (see _Property File_ ). 

-property Translate a *.txt property file to a *.json one 

Finally, orca_2json has the ability to create a .gbw file from a json file. For this one needs to use the ‘-gbw’ option (see _Import JSON data into ORCA_ ). 

-gbw Create a GBW file from a json one 

### **Automatic export from ORCA job** 

It is also possible to run orca_2json on the GBW file automatically at the end of an ORCA job using the input: 

%output JSONGBWFile true end 

This will simply run orca_2json BaseName.gbw with no additional options, respecting any applicable configuration file, if present (see below). 

## **9.3.2 Configuration file** 

The data stored in the json file can be configured more individually. Some information like atom information, geometry and charge are always written in the outputfile (see _Basic Information_ ). Other data can be requested via keywords in a JSON-formatted configuration file that either exists for every ORCA output file or for all files in a directory. Without these configuration files **ALL** available data are stored except for the densities and the integrals. Because of the huge amount of data these are only available when explicitly requested in the configuration file. 

You can specify a basename-dependend configuration file 

BaseName.json.conf 

or a global file used for all requests in a directory. 

orca.json.conf 

Most keywords in the configuration file can be activated or deactivated with true or false but some keywords like densities or output formats have more options and require a list of values. If an option is not specifically selected it is omitted. 

**Structure of the configuration file** : 

{ "keyword": true/false, ... "keyword": true/false, "keyword": ["option",...."option"] ... } 

### **Example** 

{ **"MOCoefficients"** : **false** , **"BasisSet"** : **false** } 

Using the above configuration file in the working directory, _orca_2json_ will not export the molecular coefficients and the basis set information. 

### **Example** 

Here is an example configuration file with most available keywords where everything is disabled except for the basis set information and the specified Integrals, all densities stored in the density file are requested and the output format should be ascii json and binary json. Specific density files can be chosen, e.g., via "Densities": ["scfr"]. 

{ **"MOCoefficients"** : **false** , 

**"Basisset"** : **true** , **"1elPropertyIntegrals"** : ["dipole", "quadrupole", "velocity", "printLinMom", _�→_ "angular_momentum", "higherMoment", "soc"], **"1elPropertyRelIntegrals"** : ["dipole", "quadrupole", "angular_momentum", "soc"], **"1elIntegrals"** : ["H", "S", "T", "V", "HMO"], **"1elIntegralsRel"** : ["H", "S", "T", "V", "HMO"], **"FockMatrix"** : ["F", "J", "K", "VXC", "Vsol"], **"Vaux"** : **false** , **"AuxBasisType"** : "AuxC", **"FullTrafo"** : **false** , **"OrbWin"** : [0,0,0,0,0,0,0,0], **"2elIntegrals"** : [ "MO_IJKL", "RI_IAV", "RI_IJKL"], **"2elNonRedIntegrals"** : **false** , **"2elNonRedRIIntegrals"** : **false** , **"MullikenCharge"** : **false** , **"LoewdinCharge"** : **false** , **"Densities"** : ["all"], **"JSONFormats"** : ["json", "bson"] } 

## **9.3.3 Available information** 

### **Property File** 

Beside all information that we will see orca_2json can create, it can also translate the property file of ORCA (basename.property.txt) to a JSON file. This option gives access to all properties stored in the property file. (For more information on property file see _Property File_ ). 

The **syntax** is: 

orca_2json basename -property 

### _Where_ 

_basename_ is the name of the property file **without** the extension _property.txt_ . 

### **Example** 

If we use the following ORCA input (with the name test.inp): 

!HF *xyz 0 1 H 0.0 0.0 0.0 H 0.0 0.0 0.8 * 

ORCA will create and store on disk, a file named _“test.property.txt”_ . The start of the file will look like this: 

************************************************* ******************* ORCA 6.0.1 ****************** ************************************************* $Calculation_Status &GeometryIndex 1 &version [&Type "String"] "6.0.1" &progName [&Type "String"] "LeanSCF" &Status [&Type "String"] "NORMAL TERMINATION" $End $Geometry &GeometryIndex 1 &NAtoms [&Type "Integer"] 2 &NCorelessECP [&Type "Integer"] 0 &NGhostAtoms [&Type "Integer"] 0 

&CartesianCoordinates [&Type "Coordinates", &Dim(2,4), &Units "Bohr"] H 0.000000000000 0.000000000000 0.000000000000 H 0.000000000000 0.000000000000 1.511780907137 $End $SCF_Energy &GeometryIndex 1 &totalEnergy [&Type "Double"] -1.1271129220233282e+00 $End 

Then running _orca_2json_ in the following way: 

orca_2json test -property 

ORCA will create a new file on disk, named _“test.property.json”_ . The corresponding part of this file will look like this: 

{ **"Calculation_Status"** : { **"Status"** : "NORMAL TERMINATION", **"progName"** : "LeanSCF", **"version"** : "6.0.x" }, **"Geometries"** : [ { **"Geometry"** : { **"Coordinates"** : { **"Cartesians"** : [ [ "H", 0.0, 0.0, 0.0 ], [ "H", 0.0, 0.0, 1.511780907137 ] ], **"Type"** : "Cartesians", **"Units"** : "a.u." }, **"NAtoms"** : 2, **"NCorelessECP"** : 0, **"NGhostAtoms"** : 0 }, **"SCF_Energy"** : { **"totalEnergy"** : -1.1271129220233282 } } ] } 

### ℹ **Note** 

The property.json structure has changed somewhat since ORCA version 6.0 and so have some of the property components. Converting an version 6.0 property.txt file to the current JSON format is partially possible but some data may be lost (with a warning). 

### **Basic Information** 

Some basic information will always be written into the JSON-file as 

|per Atom|-|Coords|
|---|---|---|
||-|ElementLabel|
||-|ElementNumber|
||-|Idx|
||-|NuclearCharge|
|per molecule|-|BaseName|
||-|Charge|
||-|CoordinateUnits|
||-|HFTyp|
||-|Multiplicity|
||-|PointGroup|

For example using the following configuration file where we set everything to false: 

{ **"MOCoefficients"** : **false** , **"Basisset"** : **false** , **"MullikenCharge"** : **false** , **"LoewdinCharge"** : **false** , **"JSONFormats"** : ["json"] } 

will still produce a json file which for the case of a H2 molecule should look like: 

{ **"Molecule"** : { **"Atoms"** : [ { **"Coords"** : [ 0.0, 0.0, 0.0 ], **"ElementLabel"** : "H", **"ElementNumber"** : 1, **"Idx"** : 0, **"NuclearCharge"** : 1.0 }, { **"Coords"** : [ 0.0, 0.0, 0.8 ], **"ElementLabel"** : "H", **"ElementNumber"** : 1, **"Idx"** : 1, 

<!-- Start of picture text -->
(continued from previous page)<br>"NuclearCharge" : 1.0<br>}<br>],<br>"BaseName" : "test",<br>"Charge" : 0,<br>"CoordinateUnits" : "Angs",<br>"HFTyp" : "RHF",<br>"Multiplicity" : 1,<br>"PointGroup" : "C1"<br>},<br>"ORCA Header" : {<br>"Date" : "2024-06-03 00:06:37 +0200",<br>"Git" : "548015a5a0",<br>"Version" : " Program Version 6.0 - CURRENT -\n"<br>}<br>}<br><!-- End of picture text -->

### **Densities** 

_orca_2json_ can also export calculated densities in json format. 

<mark>Densities - densities as available in the .densities fle</mark> i 

### **2RDM** 

As of ORCA 6.1.0, it is possible to export 2RDM(s) in MO basis as calculated by the AutoCI module to JSON. See the _AutoCI keywords table_ for the available options. The 2RDMs are not stored inside the .densities file, but in their own .RDM2 files. These files are removed by default at the end of a calculation. In order to keep them, please set 

%autoci KeepDens2 true end 

The following 2RDMs are available 

- RDM2 (RHF, Γ<sup>_pr_</sup> _qs_<sup>)</sup> 

- RDM2_aa (UHF, Γ<sup>_p_</sup> _qα_<sup>_α_</sup> _s_<sup>_r_</sup> _α_<sup>_α_)</sup> 

- RDM2_ab (UHF, Γ<sup>_p_</sup> _qα_<sup>_α_</sup> _s_<sup>_r_</sup> _β_<sup>_β_)</sup> 

- RDM2_bb (UHF, Γ<sup>_p_</sup> _qβ_<sup>_β_</sup> _s_<sup>_r_</sup> _β_<sup>_β_)</sup> 

Consider the general CI 2RDM: 

Γ<sup>_pr_</sup> _qs_<sup>=</sup> 2<sup><u>1</u></sup><sup>_⟨_Ψ</sup><sup>_|epqrs|_Ψ</sup><sup>_⟩_=</sup><sup><u>1</u></sup> 2<sup>_⟨_Ψ</sup><sup>_|EpqErs −δrqEps|_Ψ</sup><sup>_⟩._</sup> 

For every available combination of p and q, there will be a matrix r x s in the JSON. The values of p,q,r,s range from 0 to the number of basis functions. For example, a fictional case in which there are only 2 basis functions and all elements of the 2RDM have been set to 0 will produce the following JSON. 

{ **"Densities"** : { **"RDM2"** : { **"0,0"** : [[0.0, 0.0], [0.0, 0.0]] _// p=0, q=0_ **"0,1"** : [[0.0, 0.0], [0.0, 0.0]] _// p=0, q=1_ **"1,0"** : [[0.0, 0.0], [0.0, 0.0]] _// p=1, q=0_ **"1,1"** : [[0.0, 0.0], [0.0, 0.0]] _// p=1, q=1_ 

} 

} 

} 

Please note that the relaxed 2RDMs have been symmetrised to posses the following permutational symmetry Γ<sup>_pr_</sup> _qs_<sup>= Γ</sup><sup>_qr_</sup> _ps_<sup>= Γ</sup><sup>_ps_</sup> _qr_<sup>= Γ</sup><sup>_qs_</sup> _pr_<sup>= Γ</sup><sup>_rp_</sup> _sq_<sup>= Γ</sup><sup>_sp_</sup> _rq_<sup>= Γ</sup><sup>_rq_</sup> _sp_<sup>= Γ</sup><sup>_sq_</sup> _rp_<sup>_._</sup> 

### **Syntax** 

### _“Densities” : [list of densities]_ 

Where _list of densities_ should be a list of strings with the expected densities. 

**NOTE** By default densities, due to their potential size, are not exported to a json file. 

**NOTE** An empty bracket syntax ( _“Densities” : []_ ) will cause the program to crash. 

**NOTE** There is the string “All” available where the program will export all available densities. 

### **Electron Integrals** 

The list of available electron integrals is shown in the next table. 

|1elIntegrals|-<br>1-electron integrals|
|---|---|
|1elPropertyIntegrals|-<br>1-electron property integrals|
|1elIntegralsRel|-<br>relativistic 1-electron integrals|
|1elPropertyRelIntegrals|-<br>relativistic 1-electron property integrals|
|2elIntegrals|-<br>two-electron integrals|
|2elNonRedIntegrals|-<br>non-redundant two-electron integrals|
|2elNonRedRIIntegrals|-<br>non-redundant two-electron RI integrals|
|FockMatrix|-<br>two-electron contributions to the Fock matrix|

### **1-electron integrals** 

For 1-electron integrals we use the following notation: 

|H|-|one electron matrix|
|---|---|---|
|HMO|-|one electron matrix in MO basis|
|S|-|overlap matrix|
|T|-|kinetic energy matrix|
|V|-|nuclear attraction matrix|

### **Example** 

{ } 

"1elIntegrals": ["H", "S"], 

"JSONFormats": ["json"] 

will produce a json file were only the H-Matrix and the Overlap matrix are printed (beside the basic information). Please note that for the one electron relativistic integrals there is a separate variable (see _1-electron relativistic integrals_ ) 

### **1-electron property integrals** 

Also available are 1-electron property integrals. 

<mark>1elPropertyIntegrals 1-electron property integrals</mark> 

Currently the following options are valid: 

|angular_momentum|-<br>Angular momentum integrals|
|---|---|
|dipole|-<br>Dipole moment integrals|
|higherMoment|-<br>Octupole moment integrals|
|quadrupole|-<br>Quadrupole moment integrals|
|velocity|-<br>Velocity integrals|
|soc|-<br>Spin-orbit couplingintegrals|

### **Example** 

{ **"1elPropertyIntegrals"** : ["dipole", "quadrupole"], **"JSONFormats"** : ["json"] } 

### ℹ **Note** 

SOC integrals are computed with the settings chosen in the GBW file, except for the relativistic Hamiltonian (see _1-electron relativistic property integrals_ for the relativistic version). In the case of SOMF, the SCF density from the density container is used. 

### **1-electron relativistic integrals** 

1-electron relativistic integrals follow the same notation as the corresponding non-relativistic ones (see _1-electron integrals_ ). 

### **Example** 

{ **"1elIntegralsRel"** :["H", "T", "V"], **"JSONFormats"** : ["json"] } 

This example will produce and store in the corresponding json file the X2C-transformed H-Matrix, as well as the separate potential and kinetic contributions. Note that while the “relativistic” overlap matrix is available for completeness, in X2C it is identical to the non-relativistic overlap by construction. 

### **1-electron relativistic property integrals** 

Also available are 1-electron relativistic (X2C) property integrals similar to the non-relativistic ones but with reduced options. 

|1elPropertyRelIntegrals<br>|-<br>relativistic|1-electronpropertyintegrals|
|---|---|---|

Currently the following options are valid: 

|angular_momentum|-<br>Angular momentum integrals|
|---|---|
|dipole|-<br>Dipole moment integrals|
|quadrupole|-<br>Quadrupole moment integrals|
|soc|-<br>Spin-orbit couplingintegrals|

### **Example** 

{ **"1elPropertyRelIntegrals"** : ["dipole","quadrupole","angular_momentum"] } 

### **Origin setting** 

The origin of the electric property is per default the Cartesian origin but also the center of mass and the center of nuclear charges can be selected. Additionally an arbitrary position can be given as x,y,z coordinates when ori_el = 3 is chosen. Currently the following options are valid: 

|ori_|el|-|0 - Cartesian origin|
|---|---|---|---|
|||-|1 - center of mass|
|||-|2 - center of nuclear charge|
|||-|3 - arbitrary position|
|ori_|el_xyz|-|position of the origin(x,y,z)|

### **Example** 

- { **"1elPropertyIntegrals"** : ["dipole","quadrupole"], **"ori_el"** : 3, **"ori_el_xyz"** : [0.0, 1.0, 1.0] 

- } 

### **Fock matrix contributions** 

The following two-electron contributions to the AO-basis Fock matrix can be exported: 

|J|-|Coulomb|
|---|---|---|
|K|-|Exchange|
|VXC|-|DFT XC potential|
|Vsol|-|Implicit solvent potential|
|F|-|Total Fock matrix|

### ℹ **Note** 

- All terms are computed using the SCF (spin-)density from the .densities file (named “scfp” and “scfr”). 

- The same settings and approximations (RI, COSX, grids) as in the original calculation are used. 

- All prefactors are already included, such that F = J + K + VXC + Vsol. 

- For consistency, the output dimensions are always _N_ spin-ops _× N_ AO _× N_ AO, even though all matrices are symmetric and some terms (J and Vsol) are equal for alpha/beta in the UHF case. 

- The 1-electron contributions (“H”) are not included and must be requested separately (see _1-electron integrals_ , as well as _1-electron relativistic integrals_ for the relativistic case). 

### **Example** 

{ **"1elIntegrals"** : ["H"], **"FockMatrix"** : ["F","F",, "J", **"JSONFormats"** : ["json""json"] } 

**"FockMatrix"** : ["F","F",, "J", "K", "VXC", "Vsol"], 

**"JSONFormats"** : ["json""json"] 

### **2-electron integrals** 

ORCA_2json can produce and write on disk three main categories of 2-electron integrals. 

1. Two-electron integrals in atomic basis ( _2-electron integrals in AO basis_ ) 

2. Two-electron integrals in molecular basis ( _2-electron integrals in MO basis_ ) 

3. Two-electron integrals using the resolution of identity approximation (RI). ( _RI 2-electron integrals_ ) 

### **2-electron integrals in AO basis** 

In atomic basis the two-electron integrals can be saved in Coulomb order or in Exchange order. The keywords for the two options are shown in the next table. 

|AO_PQRS|-<br>AO basis|integrals in Coulomb order|
|---|---|---|
|AO_PRQS|-<br>AO basis|integrals in Exchange order|

### **2-electron integrals in MO basis** 

In molecular basis, ORCA follows the accepted notation where by I,J,K and L we specify “internal” orbitals, meaning occupied in the reference wavefunction while by A,B,C and D we specify “external” orbitals, meaning orbitals that are empty in the reference wavefunction. With P,Q,R and S we specify all possible orbitals, meaning both “internal” and “external”. The available keywords in _“orca_2json”_ for the two-electron integrals in the molecular basis are the ones shown in the table below: 

|MO_IJKL|-|Coulomb 0-external|
|---|---|---|
|MO_IJKA|-|Coulomb 1-external|
|MO_IJAB|-|Coulomb 2-external|
|MO_IABC|-|Coulomb 3-external|
|MO_ABCD|-|Coulomb 4-external|
|MO_PQRS|-|Coulomb ALL integrals|
|MO_IKJL|-|Exchange 0-external|
|MO_IKJA|-|Exchange 1-external|
|MO_IAJB|-|Exchange 2-external|
|MO_IBAC|-|Exchange 3-external|
|MO_ACBD|-|Exchange 4-external|
|MO_PRQS|-|Exchange ALL integrals|

**Example** 

{ **"2elIntegrals"** :["MO_IJKL", "MO_ABCD"], **"Thresh"** : 1e-8 } 

### **RI 2-electron integrals** 

Using the Resolution of Identity (RI) one can create the integrals in a more efficient way. There are two main categories of RI integrals: the 3-index integrals, where only only half of the transformation has taken place, and the 4-index integrlas where the integrals are totally transformed in the molecular basis. The notation of the integrals follows the one we just described for the two-electron integrals in the molecular basis. 

|RI_IJV|-|RI 3-index 0-external|
|---|---|---|
|RI_IAV|-|RI 3-index 1-external|
|RI_ABV|-|RI 3-index 2-external|
|RI_IJKL|-|RI 4-index Coulomb 0-external|
|RI_IJKA|-|RI 4-index Coulomb 1-external|
|RI_IJAB|-|RI 4-index Coulomb 2-external|
|RI_IABC|-|RI 4-index Coulomb 3-external|
|RI_ABCD|-|RI 4-index Coulomb 4-external|
|RI_IKJL|-|RI 4-index Exchange 0-external|
|RI_IKJA|-|RI 4-index Exchange 1-external|
|RI_IAJB|-|RI 4-index Exchange 2-external|
|RI_IBAC|-|RI 4-index Exchange 3-external|
|RI_ACBD|-|RI 4-index Exchange 4-external|

In addition to the integrals in case of RI integrals also the used RI Metric is available through the option Vaux: 

|Vaux<br>-<br>true/false|
|---|

### **Example** 

{ **"2elIntegrals"** :["RI_IJKL", "RI_IJV"], **"Vaux"** : **true** } 

### **Full Integral Transformation** 

The full transformation integrals can be selected via the FullTrafo keyword. 

|FullTrafo<br>-<br>true/false|
|---|

### **More 2-electron integrals** 

Also the non-redundant 2-electron integrals are available for the RI and the nonRI case. Therefore the options 2elNonRedIntegrals or 2elNonRedRIIntegrals must be specified. 

|2elNonRedIntegrals|-<br>true/false|
|---|---|
|2elNonRedRIIntegrals|-<br>true/false|

### **Orbital Windows, AuxBasisType and Threshold** 

The orbital window can either be selected automatically by the transformation routine or given by the user via the OrbWin keyword. The internal and external space (i0,i1,a0,a1) is defined via an integer list. 

for example: 

|OrbWin|-|[0,8,9,|15]|
|---|---|---|---|
||-|[0,12,1|3,30,0,12,13,30]|

The default AUX basis type is AuxC but can be changed with the keyword AuxBasisType. Please keep in mind that only those basis types used during the ORCA run can be selected. 

|AuxBasisType|-<br>-|AuxJ<br>AuxJK|
|---|---|---|
||-|AuxC|

To reduce the number of the integrals the keyword Thresh can be used to decrease the selected integrals to save disk space. This effects ONLY the printing and not the accuracy of the generated integrals. The default print threshold is 1.e-15. 

|Thresh<br>-<br>printout threshold (default 1.e-15)|
|---|

### **Example** 

{ **"OrbWin"** : [0,7,8,85,0,0,0,0], **"Thresh"** : 1e-8, **"AuxBasisType"** : "AuxC", **"Vaux"** : **true** , **"2elIntegrals"** : ["RI_IJKL"] } 

### **TDDFT amplitude data (CIS/RPA)** 

The TDDFT amplitudes and root informations can be requested. The available options are: 

|CIS|-<br>TDDFT amplitudes|
|---|---|
|CISNRoots|-<br>informations of all roots|
|CISROOT|-<br>List of roots|

**Example** Print Selected roots. Root number corresponds to STATE number from ORCA output file. 

{ **"CIS"** : **true** , **"CISNRoots"** : **false** , **"CISRoot"** : [1,4,7,12] } 

**Example** Print all roots. 

{ **"CIS"** : **true** , **"CISNRoots"** : **true** } 

### **STEOM amplitude data** 

The STEOM singles amplitudes and root informations can be requested. The available options are: 

|STEOM|-<br>STEOM singles amplitudes|
|---|---|
|STEOMRootsSinglet|-<br>List of singlet roots|
|STEOMRootsTriplet|-<br>List of triplet roots|

**Example** Print all roots. 

{ **"STEOM"** : **true** , } 

**Example** Print selected roots. Root number corresponds to IROOT number from ORCA output file. 

{ **"STEOM"** : **true** , **"STEOMRootsSinglet"** : [1, 4, 7, 12], **"STEOMRootsTriplet"** : [2, 3, 6, 13] } 

### **JSON Format** 

The JSON Format that is created can also be defined in the configuration file through the _JSONFormats_ variable. 

<mark>JSONFormats - JSON output format</mark> 

The available JSON formats are: 

|json|-|ASCII JSON format|
|---|---|---|
|bson|-|binary JSON format|
|ubjson|-|universal binary json format|
|msgpck|-|MessagePack format|

### **Example** 

<!-- Start of picture text -->
{<br>"JSONFormats" :["json","bson","ubjson","msgpck"]<br>}<br><!-- End of picture text -->

### **MO Coefficients** 

<!-- Start of picture text -->
-<br>MOCoefcients fi molecule orbital information (true\false)<br><!-- End of picture text -->

### **Example** 

<!-- Start of picture text -->
{<br>"MOCoefficients" : true<br>}<br><!-- End of picture text -->

## **9.3.4 Import JSON data into ORCA** 

Some information like geometry, basis set and Molecular orbitals stored in the json format written by orca_2json can be used to create a new gbw-file to be specified as an orbital file in the orca input. The program is called as a standalone via command line. 

orca_2json BaseName.json -gbw 

### **Basic Information** 

In order to create a functional gbw-file the following information must be provided: 

<!-- Start of picture text -->
per Atom - Basis<br>- Coords<br>- ElementNumber<br>-<br>NuclearCharge<br>-<br>per molecule Charge<br>- CoordinateUnits<br>-<br>HFTyp<br>-<br>Multiplicity<br>- MolecularOrbitals<br><!-- End of picture text -->

### **NOTE** 

Please keep in mind that _MolecularOrbitals_ is a composite of 2 different components, namely _“EnergyUnit”_ and _“MOs”_ . Then _“MOs”_ contains _“MOCoefficients”_ , _“Occupancy”_ , _“OrbitalEnergy”_ , “OrbitalSymLabel”* and “OrbitalSymmetry”*. 

### **Example** 

The following file (let’s call it _filename.json_ ) is a json file for H_2 molecule with STO-3G basis set. 

<!-- Start of picture text -->
{<br>"Molecule" : {<br>"Atoms" : [<br>{ "Basis" : [<br>{ "Coefficients" : [ 0.1543289707029839,<br>0.5353281424384732,0.44463454202535485],<br>"Exponents" : [3.42525091,0.62391373,0.1688554],<br>"Shell" : "s"}],<br>"Coords" : [0.0,0.0,0.0],<br><!-- End of picture text -->

<!-- Start of picture text -->
(continues on next page)<br><!-- End of picture text -->

**"ElementNumber"** : 1, **"NuclearCharge"** : 1.0}, { **"Basis"** : [ { **"Coefficients"** : [0.1543289707029839, 0.5353281424384732,0.44463454202535485], **"Exponents"** : [3.42525091,0.62391373,0.1688554], **"Shell"** : "s"}], **"Coords"** : [0.0,0.0,0.8], **"ElementNumber"** : 1, **"NuclearCharge"** : 1.0}], **"Charge"** : 0, **"CoordinateUnits"** : "Angs", **"HFTyp"** : "RHF", **"MolecularOrbitals"** : { **"EnergyUnit"** : "Eh", **"MOs"** : [{ **"MOCoefficients"** : [ -0.5554171364661243,-0.5554171364661241], **"Occupancy"** : 2.0, **"OrbitalEnergy"** : -0.5544958795933514, **"OrbitalSymLabel"** : "A", **"OrbitalSymmetry"** : 0}, { **"MOCoefficients"** : [ -1.1482994800696493,1.1482994800696493], **"Occupancy"** : 0.0, **"OrbitalEnergy"** : 0.6126180830925017, **"OrbitalSymLabel"** : "A", **"OrbitalSymmetry"** : 0}]}, **"Multiplicity"** : 1} } 

running then the command 

orca_2json filename.json -gbw 

should create a gbw file that ORCA can read. 

### **Definition of the real solid harmonic Gaussian orbitals** 

When integrals over real solid harmonic Gaussian orbitals are issued into a JSON file, the precise definition of these orbitals becomes important. ORCA uses its own peculiar conventions for the arrangement and the phases of the individual components of the orbital shells. 

The definitions of the angular parts of all shell components up to angular momentum _n_ ( _ℓ_ = 10) are documented below. These correspond to the real solid harmonics _Sℓ,m_ ( _x, y, z_ ) that are normalized the following way: 

<!-- Start of picture text -->
sin  ϑ dϑ dφ r − 2 ℓ Sℓ,m 2 ( x, y, z ) = 1<br>�0 π � −ππ<br><!-- End of picture text -->

_Rℓ_ ( _r_ ) is the common radial part of a shell with angular momentum _ℓ_ that consists of a specific basis set dependent linear combination of Gaussian primitives. It is normalized independently: 

<!-- Start of picture text -->
r 2 ℓ +2 Rℓ 2( r )  dr = 1<br>�0 ∞<br><!-- End of picture text -->

The factors _r_<sup>2</sup> and sin _ϑ_ in these integrals arise from the volume element in spherical polar coordinates: 

<!-- Start of picture text -->
x  =  r  sin  ϑ  cos  φ<br>y =  r  sin  ϑ  sin  φ<br>z =  r  cos  ϑ<br><!-- End of picture text -->

<!-- Start of picture text -->
dx dy dz =  r 2 sin  ϑ dr dϑ dφ<br><!-- End of picture text -->

Please note that the symmetry module is currently still restricted to a maximum angular momentum quantum number of 8. 

**Angular momentum** _s_ **(** _l_ = 0 **)** 

<!-- Start of picture text -->
1<br>s  =<br>2 √ π Rs ( r )<br><!-- End of picture text -->

**Angular momentum** _p_ **(** _l_ = 1 **)** 

<!-- Start of picture text -->
Np = 1 3<br>2 � π<br>p (0) =  p 0 =  Np z Rp ( r )<br>p (1) =  p +1 =  Np x Rp ( r )<br>p (2) =  p− 1 =  Np y Rp ( r )<br><!-- End of picture text -->

**Angular momentum** _d_ **(** _l_ = 2 **)** 

<!-- Start of picture text -->
Nd = 1 15<br>2 � π<br>√ 3<br>d (0) =  d 0 = 6 Nd �3 z 2 − r 2� Rd ( r )<br>d (1) =  d +1 =  Nd xz Rd ( r )<br>d (2) =  d− 1 =  Nd yz Rd ( r )<br>x 2 − y 2<br>d (3) =  d +2 =  Nd Rd ( r )<br>2<br>d (4) =  d− 2 =  Nd xy Rd ( r )<br><!-- End of picture text -->

**Angular momentum** _f_ **(** _l_ = 3 **)** 

<!-- Start of picture text -->
Nf = 1 105<br>2 � π<br>√ 15<br>=<br>f (0) =  f 0 30 Nf z �5 z 2 − 3 r 2� Rf ( r )<br>√ 10<br>f (1) =  f +1 = 20 Nf x �5 z 2 − r 2� Rf ( r )<br>√ 10<br>f (2) =  f− 1 = 20 Nf y �5 z 2 − r 2� Rf ( r )<br>f (3) =  f +2 = 2 1 Nf � x 2 − y 2� z Rf ( r )<br>f (4) =  f− 2 =  Nf xyz Rf ( r )<br>√ 6<br>f (5) =  f +3 =  − 12 Nf x � x 2 − 3 y 2� Rf ( r )<br>√ 6<br>f (6) =  f− 3 =  − 12 Nf y �3 x 2 − y 2� Rf ( r )<br><!-- End of picture text -->

**Angular momentum** _g_ **(** _l_ = 4 **)** 

<!-- Start of picture text -->
Ng = 3 35<br>2 � π<br>√ 35<br>=<br>g (0) =  g 0 280 Ng �35 z 4 − 30 z 2 r 2 + 3 r 4� Rg ( r )<br>√ 14<br>g (1) =  g +1 = 28 Ng xz �7 z 2 − 3 r 2� Rg ( r )<br>√ 14<br>g (2) =  g− 1 = 28 Ng yz �7 z 2 − 3 r 2� Rg ( r )<br>√ 7<br>g (3) =  g +2 = 28 Ng � x 2 − y 2�� 7 z 2 − r 2� Rg ( r )<br>√ 7<br>g (4) =  g− 2 = 14 Ng xy �7 z 2 − r 2� Rg ( r )<br>√ 2<br>g (5) =  g +3 =  − 4 Ng x � x 2 − 3 y 2� z Rg ( r )<br>√ 2<br>g (6) =  g− 3 =  − 4 Ng y �3 x 2 − y 2� z Rg ( r )<br>g (7) =  g +4 =  − 8 1 Ng � x 4 − 6 x 2 y 2 +  y 4� Rg ( r )<br>g (8) =  g− 4 =  − 2 1 Ng xy � x 2 − y 2� Rg ( r )<br><!-- End of picture text -->

**Angular momentum** _h_ **(** _l_ = 5 **)** 

<!-- Start of picture text -->
Nh = 1 11<br>2 � π<br>h (0) =  h 0 = 8 1 Nh z �63 z 4 − 70 z 2 r 2 + 15 r 4� Rh ( r )<br>√ 15<br>h (1) =  h +1 = Nh x �21 z 4 − 14 z 2 r 2 +  r 4� Rh ( r )<br>8<br>√ 15<br>h (2) =  h− 1 = Nh y �21 z 4 − 14 z 2 r 2 +  r 4� Rh ( r )<br>8<br>√ 105<br>h (3) =  h +2 = Nh � x 2 − y 2� z �3 z 2 − r 2� Rh ( r )<br>4<br>√ 105<br>h (4) =  h− 2 = Nh xyz �3 z 2 − r 2� Rh ( r )<br>2<br>√ 70<br>h (5) =  h +3 =  − 16 Nh x � x 2 − 3 y 2�� 9 z 2 − r 2� Rh ( r )<br>√ 70<br>h (6) =  h− 3 =  − 16 Nh y �3 x 2 − y 2�� 9 z 2 − r 2� Rh ( r )<br>√ 35<br>h (7) =  h +4 =  − 3 Nh � x 4 − 6 x 2 y 2 +  y 4� z Rh ( r )<br>8<br>h (8) =  h− 4 =  − 3 √ 35 Nh xy � x 2 − y 2� z Rh ( r )<br>2<br>√ 14<br>h (9) =  h +5 = 3 Nh x � x 4 − 10 x 2 y 2 + 5 y 4� Rh ( r )<br>16<br>h (10) =  h− 5 = 3 √ 14 Nh y �5 x 4 − 10 x 2 y 2 +  y 4� Rh ( r )<br>16<br><!-- End of picture text -->

**Angular momentum** _i_ **(** _l_ = 6 **)** 

<!-- Start of picture text -->
Ni = 1 13<br>2 � π<br>i (0) =  i 0 = 16 1 Ni �231 z 6 − 315 z 4 r 2 + 105 z 2 r 4 − 5 r 6� Ri ( r )<br>√ 21<br>i (1) =  i +1 = Ni xz �33 z 4 − 30 z 2 r 2 + 5 r 4� Ri ( r )<br>8<br>√ 21<br>i (2) =  i− 1 = Ni yz �33 z 4 − 30 z 2 r 2 + 5 r 4� Ri ( r )<br>8<br>√ 210<br>i (3) =  i +2 = Ni � x 2 − y 2�� 33 z 4 − 18 z 2 r 2 +  r 4� Ri ( r )<br>32<br>√ 210<br>i (4) =  i− 2 = Ni xy �33 z 4 − 18 z 2 r 2 +  r 4� Ri ( r )<br>16<br>√ 210<br>i (5) =  i +3 =  − Ni x � x 2 − 3 y 2� z �11 z 2 − 3 r 2� Ri ( r )<br>16<br>√ 210<br>i (6) =  i− 3 =  − Ni y �3 x 2 − y 2� z �11 z 2 − 3 r 2� Ri ( r )<br>16<br>i (7) =  i +4 =  − 3 16 √ 7 Ni � x 4 − 6 x 2 y 2 +  y 4�� 11 z 2 − r 2� Ri ( r )<br>i (8) =  i− 4 =  − 3 √ 7 Ni xy � x 2 − y 2�� 11 z 2 − r 2� Ri ( r )<br>4<br>√ 154<br>i (9) =  i +5 = 3 Ni x � x 4 − 10 x 2 y 2 + 5 y 4� z Ri ( r )<br>16<br>i (10) =  i− 5 = 3 √ 154 Ni y �5 x 4 − 10 x 2 y 2 +  y 4� z Ri ( r )<br>16<br>√ 462<br>i (11) =  i +6 = Ni � x 2 − y 2�� x 4 − 14 x 2 y 2 +  y 4� Ri ( r )<br>32<br>√ 462<br>i (12) =  i− 6 = Ni xy � x 2 − 3 y 2�� 3 x 2 − y 2� Ri ( r )<br>16<br><!-- End of picture text -->

**Angular momentum** _k_ **(** _l_ = 7 **)** 

Note that in ORCA 6.0 and earlier, basis functions of angular momentum quantum number 7 had the label _j_ , in contrast to the usual convention in spectroscopy where the letter _j_ is skipped. This inconsistency has been corrected 

in the ORCA 6.1 release. 

<!-- Start of picture text -->
Nk = 1 15<br>2 � π<br>k (0) =  k 0 = 16 1 Nk z �429 z 6 − 693 z 4 r 2 + 315 z 2 r 4 − 35 r 6� Rk ( r )<br>√ 7<br>k (1) =  k +1 = 32 Nk x �429 z 6 − 495 z 4 r 2 + 135 z 2 r 4 − 5 r 6� Rk ( r )<br>√ 7<br>k (2) =  k− 1 = 32 Nk y �429 z 6 − 495 z 4 r 2 + 135 z 2 r 4 − 5 r 6� Rk ( r )<br>√ 42<br>k (3) =  k +2 = 32 Nk � x 2 − y 2� z �143 z 4 − 110 z 2 r 2 + 15 r 4� Rk ( r )<br>√ 42<br>k (4) =  k− 2 = 16 Nk xyz �143 z 4 − 110 z 2 r 2 + 15 r 4� Rk ( r )<br>√ 21<br>k (5) =  k +3 =  − 32 Nk x � x 2 − 3 y 2�� 143 z 4 − 66 z 2 r 2 + 3 r 4� Rk ( r )<br>√ 21<br>k (6) =  k− 3 =  − 32 Nk y �3 x 2 − y 2�� 143 z 4 − 66 z 2 r 2 + 3 r 4� Rk ( r )<br>√ 231<br>k (7) =  k +4 =  − Nk � x 4 − 6 x 2 y 2 +  y 4� z �13 z 2 − 3 r 2� Rk ( r )<br>16<br>√ 231<br>k (8) =  k− 4 =  − Nk xy � x 2 − y 2� z �13 z 2 − 3 r 2� Rk ( r )<br>4<br>√ 231<br>k (9) =  k +5 = Nk x � x 4 − 10 x 2 y 2 + 5 y 4�� 13 z 2 − r 2� Rk ( r )<br>32<br>√ 231<br>k (10) =  k− 5 = Nk y �5 x 4 − 10 x 2 y 2 +  y 4�� 13 z 2 − r 2� Rk ( r )<br>32<br>√ 6006<br>k (11) =  k +6 = Nk � x 2 − y 2�� x 4 − 14 x 2 y 2 +  y 4� z Rk ( r )<br>32<br>√ 6006<br>k (12) =  k− 6 = Nk xy � x 2 − 3 y 2�� 3 x 2 − y 2� z Rk ( r )<br>16<br>√ 429<br>k (13) =  k +7 =  − Nk x � x 6 − 21 x 4 y 2 + 35 x 2 y 4 − 7 y 6� Rk ( r )<br>32<br>√ 429<br>k (14) =  k− 7 =  − Nk y �7 x 6 − 35 x 4 y 2 + 21 x 2 y 4 − y 6� Rk ( r )<br>32<br><!-- End of picture text -->

**Angular momentum** _l_ **(** _l_ = 8 **)** 

Note that in ORCA 6.0 and earlier, basis functions of angular momentum quantum number 8 were never actually supported. The likely result when attempting to use them was a crash. 

Also note that the symbol _l_ is reserved in basis set files for _sp_ shells that have a common set of Gaussian exponents. 

Thus for angular momentum 8 and higher, the numerical value needs to be used instead of the letter. 

_Nl_ =<sup>1</sup> 17 2 ~~<u>�</u>~~ _π_ 1 _l_<sup>(0)</sup> = _l_ 0 = 128<sup>_Nl_</sup> �6435 _z_<sup>8</sup> _−_ 12012 _z_<sup>6</sup> _r_<sup>2</sup> + 6930 _z_<sup>4</sup> _r_<sup>4</sup> _−_ 1260 _z_<sup>2</sup> _r_<sup>6</sup> + 35 _r_<sup>8�</sup> _Rl_ ( _r_ ) _l_<sup>(1)</sup> = _l_ +1 = 32<sup>3</sup><sup>_Nl xz_</sup> �715 _z_<sup>6</sup> _−_ 1001 _z_<sup>4</sup> _r_<sup>2</sup> + 385 _z_<sup>2</sup> _r_<sup>4</sup> _−_ 35 _r_<sup>6�</sup> _Rl_ ( _r_ ) _l_<sup>(2)</sup> = _l−_ 1 = 32<sup>3</sup><sup>_Nl yz_</sup> �715 _z_<sup>6</sup> _−_ 1001 _z_<sup>4</sup> _r_<sup>2</sup> + 385 _z_<sup>2</sup> _r_<sup>4</sup> _−_ 35 _r_<sup>6�</sup> _Rl_ ( _r_ ) _~~<u>√</u>~~_ 70 _l_<sup>(3)</sup> = _l_ +2 =<sup>3</sup> _Nl_ � _x_<sup>2</sup> _− y_<sup>2��</sup> 143 _z_<sup>6</sup> _−_ 143 _z_<sup>4</sup> _r_<sup>2</sup> + 33 _z_<sup>2</sup> _r_<sup>4</sup> _− r_<sup>6�</sup> _Rl_ ( _r_ ) 64 _l_<sup>(4)</sup> = _l−_ 2 =<sup>3</sup> _~~<u>√</u>~~_ 70 _Nl xy_ �143 _z_<sup>6</sup> _−_ 143 _z_<sup>4</sup> _r_<sup>2</sup> + 33 _z_<sup>2</sup> _r_<sup>4</sup> _− r_<sup>6�</sup> _Rl_ ( _r_ ) 32 _~~<u>√</u>~~_ 1155 _l_<sup>(5)</sup> = _l_ +3 = _− Nl x_ � _x_<sup>2</sup> _−_ 3 _y_<sup>2�</sup> _z_ �39 _z_<sup>4</sup> _−_ 26 _z_<sup>2</sup> _r_<sup>2</sup> + 3 _r_<sup>4�</sup> _Rl_ ( _r_ ) 32 _~~<u>√</u>~~_ 1155 _l_<sup>(6)</sup> = _l−_ 3 = _− Nl y_ �3 _x_<sup>2</sup> _− y_<sup>2�</sup> _z_ �39 _z_<sup>4</sup> _−_ 26 _z_<sup>2</sup> _r_<sup>2</sup> + 3 _r_<sup>4�</sup> _Rl_ ( _r_ ) 32 _~~<u>√</u>~~_ 77 _l_<sup>(7)</sup> = _l_ +4 = _−_<sup>3</sup> _Nl_ � _x_<sup>4</sup> _−_ 6 _x_<sup>2</sup> _y_<sup>2</sup> + _y_<sup>4��</sup> 65 _z_<sup>4</sup> _−_ 26 _z_<sup>2</sup> _r_<sup>2</sup> + _r_<sup>4�</sup> _Rl_ ( _r_ ) 64 _l_<sup>(8)</sup> = _l−_ 4 = _−_<sup>3</sup> _~~<u>√</u>~~_ 77 _Nl xy_ � _x_<sup>2</sup> _− y_<sup>2��</sup> 65 _z_<sup>4</sup> _−_ 26 _z_<sup>2</sup> _r_<sup>2</sup> + _r_<sup>4�</sup> _Rl_ ( _r_ ) 16 _~~<u>√</u>~~_ 1001 _l_<sup>(9)</sup> = _l_ +5 =<sup>3</sup> _Nl x_ � _x_<sup>4</sup> _−_ 10 _x_<sup>2</sup> _y_<sup>2</sup> + 5 _y_<sup>4�</sup> _z_ �5 _z_<sup>2</sup> _− r_<sup>2�</sup> _Rl_ ( _r_ ) 32 _~~<u>√</u>~~_ 1001 _l_<sup>(10)</sup> = _l−_ 5 =<sup>3</sup> _Nl y_ �5 _x_<sup>4</sup> _−_ 10 _x_<sup>2</sup> _y_<sup>2</sup> + _y_<sup>4�</sup> _z_ �5 _z_<sup>2</sup> _− r_<sup>2�</sup> _Rl_ ( _r_ ) 32 _~~<u>√</u>~~_ 858 _l_<sup>(11)</sup> = _l_ +6 = _Nl_ � _x_<sup>2</sup> _− y_<sup>2��</sup> _x_<sup>4</sup> _−_ 14 _x_<sup>2</sup> _y_<sup>2</sup> + _y_<sup>4��</sup> 15 _z_<sup>2</sup> _− r_<sup>2�</sup> _Rl_ ( _r_ ) 64 _~~<u>√</u>~~_ 858 _l_<sup>(12)</sup> = _l−_ 6 = _Nl xy_ � _x_<sup>2</sup> _−_ 3 _y_<sup>2��</sup> 3 _x_<sup>2</sup> _− y_<sup>2��</sup> 15 _z_<sup>2</sup> _− r_<sup>2�</sup> _Rl_ ( _r_ ) 32 _~~<u>√</u>~~_ 715 _l_<sup>(13)</sup> = _l_ +7 = _−_<sup>3</sup> _Nl x_ � _x_<sup>6</sup> _−_ 21 _x_<sup>4</sup> _y_<sup>2</sup> + 35 _x_<sup>2</sup> _y_<sup>4</sup> _−_ 7 _y_<sup>6�</sup> _z Rl_ ( _r_ ) 32 _l_<sup>(14)</sup> = _l−_ 7 = _−_<sup>3</sup> _~~<u>√</u>~~_ 715 _Nl y_ �7 _x_<sup>6</sup> _−_ 35 _x_<sup>4</sup> _y_<sup>2</sup> + 21 _x_<sup>2</sup> _y_<sup>4</sup> _− y_<sup>6�</sup> _z Rl_ ( _r_ ) 32 _~~<u>√</u>~~_ 715 _l_<sup>(15)</sup> = _l_ +8 = _−_<sup>3</sup> _Nl_ � _x_<sup>8</sup> _−_ 28 _x_<sup>6</sup> _y_<sup>2</sup> + 70 _x_<sup>4</sup> _y_<sup>4</sup> _−_ 28 _x_<sup>2</sup> _y_<sup>6</sup> + _y_<sup>8�</sup> _Rl_ ( _r_ ) 128 _l_<sup>(16)</sup> = _l−_ 8 = _−_<sup>3</sup> _~~<u>√</u>~~_ 715 _Nl xy_ � _x_<sup>2</sup> _− y_<sup>2��</sup> _x_<sup>4</sup> _−_ 6 _x_<sup>2</sup> _y_<sup>2</sup> + _y_<sup>4�</sup> _Rl_ ( _r_ ) 16 

**Angular momentum** _m_ **(** _l_ = 9 **)** 

Please note that the symmetry module is currently still restricted to a maximum angular momentum quantum number of 8. 

_Nm_ =<sup>1</sup> 19 2 ~~<u>�</u>~~ _π_ 1 _m_<sup>(0)</sup> = _m_ 0 = 128<sup>_Nm z_</sup> �12155 _z_<sup>8</sup> _−_ 25740 _z_<sup>6</sup> _r_<sup>2</sup> + 18018 _z_<sup>4</sup> _r_<sup>4</sup> _−_ 4620 _z_<sup>2</sup> _r_<sup>6</sup> + 315 _r_<sup>8�</sup> _Rm_ _~~<u>√</u>~~_ 5 _m_<sup>(1)</sup> = _m_ +1 =<sup>3</sup> 128<sup>_Nm x_</sup> �2431 _z_<sup>8</sup> _−_ 4004 _z_<sup>6</sup> _r_<sup>2</sup> + 2002 _z_<sup>4</sup> _r_<sup>4</sup> _−_ 308 _z_<sup>2</sup> _r_<sup>6</sup> + 7 _r_<sup>8�</sup> _Rm m_<sup>(2)</sup> = _m−_ 1 =<sup>3</sup> 128 _~~<u>√</u>~~_ 5<sup>_Nm y_</sup> �2431 _z_<sup>8</sup> _−_ 4004 _z_<sup>6</sup> _r_<sup>2</sup> + 2002 _z_<sup>4</sup> _r_<sup>4</sup> _−_ 308 _z_<sup>2</sup> _r_<sup>6</sup> + 7 _r_<sup>8�</sup> _Rm_ _~~<u>√</u>~~_ 110 _m_<sup>(3)</sup> = _m_ +2 =<sup>3</sup> _Nm_ � _x_<sup>2</sup> _− y_<sup>2�</sup> _z_ �221 _z_<sup>6</sup> _−_ 273 _z_<sup>4</sup> _r_<sup>2</sup> + 91 _z_<sup>2</sup> _r_<sup>4</sup> _−_ 7 _r_<sup>6�</sup> _Rm_ 64 _m_<sup>(4)</sup> = _m−_ 2 =<sup>3</sup> _~~<u>√</u>~~_ 110 _Nm xyz_ �221 _z_<sup>6</sup> _−_ 273 _z_<sup>4</sup> _r_<sup>2</sup> + 91 _z_<sup>2</sup> _r_<sup>4</sup> _−_ 7 _r_<sup>6�</sup> _Rm_ 32 _~~<u>√</u>~~_ 2310 _m_<sup>(5)</sup> = _m_ +3 = _Nm x_ � _x_<sup>2</sup> _−_ 3 _y_<sup>2��</sup> 221 _z_<sup>6</sup> _−_ 195 _z_<sup>4</sup> _r_<sup>2</sup> + 39 _z_<sup>2</sup> _r_<sup>4</sup> _− r_<sup>6�</sup> _Rm_ 128 _~~<u>√</u>~~_ 2310 _m_<sup>(6)</sup> = _m−_ 3 = _Nm y_ �3 _x_<sup>2</sup> _− y_<sup>2��</sup> 221 _z_<sup>6</sup> _−_ 195 _z_<sup>4</sup> _r_<sup>2</sup> + 39 _z_<sup>2</sup> _r_<sup>4</sup> _− r_<sup>6�</sup> _Rm_ 128 _~~<u>√</u>~~_ 5005 _m_<sup>(7)</sup> = _m_ +4 =<sup>3</sup> _Nm_ � _x_<sup>4</sup> _−_ 6 _x_<sup>2</sup> _y_<sup>2</sup> + _y_<sup>4�</sup> _z_ �17 _z_<sup>4</sup> _−_ 10 _z_<sup>2</sup> _r_<sup>2</sup> + _r_<sup>4�</sup> _Rm_ 64 _~~<u>√</u>~~_ 5005 _m_<sup>(8)</sup> = _m−_ 4 =<sup>3</sup> _Nm xy_ � _x_<sup>2</sup> _− y_<sup>2�</sup> _z_ �17 _z_<sup>4</sup> _−_ 10 _z_<sup>2</sup> _r_<sup>2</sup> + _r_<sup>4�</sup> _Rm_ 16 _~~<u>√</u>~~_ 286 _m_<sup>(9)</sup> = _m_ +5 =<sup>3</sup> _Nm x_ � _x_<sup>4</sup> _−_ 10 _x_<sup>2</sup> _y_<sup>2</sup> + 5 _y_<sup>4��</sup> 85 _z_<sup>4</sup> _−_ 30 _z_<sup>2</sup> _r_<sup>2</sup> + _r_<sup>4�</sup> _Rm_ 128 _~~<u>√</u>~~_ 286 _m_<sup>(10)</sup> = _m−_ 5 =<sup>3</sup> _Nm y_ �5 _x_<sup>4</sup> _−_ 10 _x_<sup>2</sup> _y_<sup>2</sup> + _y_<sup>4��</sup> 85 _z_<sup>4</sup> _−_ 30 _z_<sup>2</sup> _r_<sup>2</sup> + _r_<sup>4�</sup> _Rm_ 128 _~~<u>√</u>~~_ 4290 _m_<sup>(11)</sup> = _m_ +6 = _Nm_ � _x_<sup>2</sup> _− y_<sup>2��</sup> _x_<sup>4</sup> _−_ 14 _x_<sup>2</sup> _y_<sup>2</sup> + _y_<sup>4�</sup> _z_ �17 _z_<sup>2</sup> _−_ 3 _r_<sup>2�</sup> _Rm_ 64 _~~<u>√</u>~~_ 4290 _m_<sup>(12)</sup> = _m−_ 6 = _Nm xy_ � _x_<sup>2</sup> _−_ 3 _y_<sup>2��</sup> 3 _x_<sup>2</sup> _− y_<sup>2�</sup> _z_ �17 _z_<sup>2</sup> _−_ 3 _r_<sup>2�</sup> _Rm_ 32 _~~<u>√</u>~~_ 1430 _m_<sup>(13)</sup> = _m_ +7 =<sup>3</sup> _Nm x_ � _x_<sup>6</sup> _−_ 21 _x_<sup>4</sup> _y_<sup>2</sup> + 35 _x_<sup>2</sup> _y_<sup>4</sup> _−_ 7 _y_<sup>6��</sup> 17 _z_<sup>2</sup> _− r_<sup>2�</sup> _Rm_ 256 _~~<u>√</u>~~_ 1430 _m_<sup>(14)</sup> = _m−_ 7 =<sup>3</sup> _Nm y_ �7 _x_<sup>6</sup> _−_ 35 _x_<sup>4</sup> _y_<sup>2</sup> + 21 _x_<sup>2</sup> _y_<sup>4</sup> _− y_<sup>6��</sup> 17 _z_<sup>2</sup> _− r_<sup>2�</sup> _Rm_ 256 _~~<u>√</u>~~_ 12155 _m_<sup>(15)</sup> = _m_ +8 =<sup>3</sup> _Nm_ � _x_<sup>8</sup> _−_ 28 _x_<sup>6</sup> _y_<sup>2</sup> + 70 _x_<sup>4</sup> _y_<sup>4</sup> _−_ 28 _x_<sup>2</sup> _y_<sup>6</sup> + _y_<sup>8�</sup> _zRm_ 128 _~~<u>√</u>~~_ 12155 _m_<sup>(16)</sup> = _m−_ 8 =<sup>3</sup> _Nm xy_ � _x_<sup>2</sup> _− y_<sup>2��</sup> _x_<sup>4</sup> _−_ 6 _x_<sup>2</sup> _y_<sup>2</sup> + _y_<sup>4�</sup> _zRm_ 16 _~~<u>√</u>~~_ 24310 _m_<sup>(17)</sup> = _m_ +9 = _Nm x_ � _x_<sup>2</sup> _−_ 3 _y_<sup>2��</sup> _x_<sup>6</sup> _−_ 33 _x_<sup>4</sup> _y_<sup>2</sup> + 27 _x_<sup>2</sup> _y_<sup>4</sup> _−_ 3 _y_<sup>6�</sup> _Rm_ 256 _~~<u>√</u>~~_ 24310 _m_<sup>(18)</sup> = _m−_ 9 = _Nm y_ �3 _x_<sup>2</sup> _− y_<sup>2��</sup> 3 _x_<sup>6</sup> _−_ 27 _x_<sup>4</sup> _y_<sup>2</sup> + 33 _x_<sup>2</sup> _y_<sup>4</sup> _− y_<sup>6�</sup> _Rm_ 256 

### **Angular momentum** _n_ **(** _l_ = 10 **)** 

Please note that the symmetry module is currently still restricted to a maximum angular momentum quantum number of 8. 

_Nn_ =<sup>1</sup> 21 2 ~~<u>�</u>~~ _π_ 1 _n_<sup>(0)</sup> = _n_ 0 = 256<sup>_Nn_</sup> �46189 _z_<sup>10</sup> _−_ 109395 _z_<sup>8</sup> _r_<sup>2</sup> + 90090 _z_<sup>6</sup> _r_<sup>4</sup> _−_ 30030 _z_<sup>4</sup> _r_<sup>6</sup> + 3465 _z_<sup>2</sup> _r_<sup>8</sup> _−_ 63 _r_<sup>10�</sup> _Rn_ _~~<u>√</u>~~_ 55 _n_<sup>(1)</sup> = _n_ +1 = 128<sup>_Nn xz_</sup> �4199 _z_<sup>8</sup> _−_ 7956 _z_<sup>6</sup> _r_<sup>2</sup> + 4914 _r_<sup>4</sup> _z_<sup>4</sup> _−_ 1092 _z_<sup>2</sup> _r_<sup>6</sup> + 63 _r_<sup>8�</sup> _Rn_ _~~<u>√</u>~~_ 55 _n_<sup>(2)</sup> = _n−_ 1 = 128<sup>_Nn yz_</sup> �4199 _z_<sup>8</sup> _−_ 7956 _z_<sup>6</sup> _r_<sup>2</sup> + 4914 _r_<sup>4</sup> _z_<sup>4</sup> _−_ 1092 _z_<sup>2</sup> _r_<sup>6</sup> + 63 _r_<sup>8�</sup> _Rn_ _~~<u>√</u>~~_ 165 _n_<sup>(3)</sup> = _n_ +2 = 256<sup>_Nn_</sup> � _x_<sup>2</sup> _− y_<sup>2��</sup> 4199 _z_<sup>8</sup> _−_ 6188 _z_<sup>6</sup> _r_<sup>2</sup> + 2730 _z_<sup>4</sup> _r_<sup>4</sup> _−_ 364 _z_<sup>2</sup> _r_<sup>6</sup> + 7 _r_<sup>8�</sup> _Rn_ _~~<u>√</u>~~_ 165 _n_<sup>(4)</sup> = _n−_ 2 = 128<sup>_Nn xy_</sup> �4199 _z_<sup>8</sup> _−_ 6188 _z_<sup>6</sup> _r_<sup>2</sup> + 2730 _z_<sup>4</sup> _r_<sup>4</sup> _−_ 364 _z_<sup>2</sup> _r_<sup>6</sup> + 7 _r_<sup>8�</sup> _Rn_ _~~<u>√</u>~~_ 4290 _n_<sup>(5)</sup> = _n_ +3 = _Nn x_ � _x_<sup>2</sup> _−_ 3 _y_<sup>2�</sup> _z_ �323 _z_<sup>6</sup> _−_ 357 _z_<sup>4</sup> _r_<sup>2</sup> + 105 _z_<sup>2</sup> _r_<sup>4</sup> _−_ 7 _r_<sup>6�</sup> _Rn_ 128 _~~<u>√</u>~~_ 4290 _n_<sup>(6)</sup> = _n−_ 3 = _Nn y_ �3 _x_<sup>2</sup> _− y_<sup>2�</sup> _z_ �323 _z_<sup>6</sup> _−_ 357 _z_<sup>4</sup> _r_<sup>2</sup> + 105 _z_<sup>2</sup> _r_<sup>4</sup> _−_ 7 _r_<sup>6�</sup> _Rn_ 128 _~~<u>√</u>~~_ 2145 _n_<sup>(7)</sup> = _n_ +4 = _Nn_ � _x_<sup>4</sup> _−_ 6 _x_<sup>2</sup> _y_<sup>2</sup> + _y_<sup>4��</sup> 323 _z_<sup>6</sup> _−_ 255 _z_<sup>4</sup> _r_<sup>2</sup> + 45 _z_<sup>2</sup> _r_<sup>4</sup> _− r_<sup>6�</sup> _Rn_ 128 _~~<u>√</u>~~_ 2145 _n_<sup>(8)</sup> = _n−_ 4 = _Nn xy_ � _x_<sup>2</sup> _− y_<sup>2��</sup> 323 _z_<sup>6</sup> _−_ 255 _z_<sup>4</sup> _r_<sup>2</sup> + 45 _z_<sup>2</sup> _r_<sup>4</sup> _− r_<sup>6�</sup> _Rn_ 32 _~~<u>√</u>~~_ 858 _n_<sup>(9)</sup> = _n_ +5 = 128<sup>_Nn x_</sup> � _x_<sup>4</sup> _−_ 10 _x_<sup>2</sup> _y_<sup>2</sup> + 5 _y_<sup>4�</sup> _z_ �323 _z_<sup>4</sup> _−_ 170 _z_<sup>2</sup> _r_<sup>2</sup> + 15 _r_<sup>4�</sup> _Rn_ _~~<u>√</u>~~_ 858 _n_<sup>(10)</sup> = _n−_ 5 = 128<sup>_Nn y_</sup> �5 _x_<sup>4</sup> _−_ 10 _x_<sup>2</sup> _y_<sup>2</sup> + _y_<sup>4�</sup> _z_ �323 _z_<sup>4</sup> _−_ 170 _z_<sup>2</sup> _r_<sup>2</sup> + 15 _r_<sup>4�</sup> _Rn_ _~~<u>√</u>~~_ 4290 _n_<sup>(11)</sup> = _n_ +6 = _Nn_ � _x_<sup>2</sup> _− y_<sup>2��</sup> _x_<sup>4</sup> _−_ 14 _x_<sup>2</sup> _y_<sup>2</sup> + _y_<sup>4��</sup> 323 _z_<sup>4</sup> _−_ 102 _z_<sup>2</sup> _r_<sup>2</sup> + 3 _r_<sup>4�</sup> _Rn_ 512 _~~<u>√</u>~~_ 4290 _n_<sup>(12)</sup> = _n−_ 6 = _Nn xy_ � _x_<sup>2</sup> _−_ 3 _y_<sup>2��</sup> 3 _x_<sup>2</sup> _− y_<sup>2��</sup> 323 _z_<sup>4</sup> _−_ 102 _z_<sup>2</sup> _r_<sup>2</sup> + 3 _r_<sup>4�</sup> _Rn_ 256 _~~<u>√</u>~~_ 72930 _n_<sup>(13)</sup> = _n_ +7 = _Nn x_ � _x_<sup>6</sup> _−_ 21 _x_<sup>4</sup> _y_<sup>2</sup> + 35 _x_<sup>2</sup> _y_<sup>4</sup> _−_ 7 _y_<sup>6�</sup> _z_ �19 _z_<sup>2</sup> _−_ 3 _r_<sup>2�</sup> _Rn_ 256 _~~<u>√</u>~~_ 72930 _n_<sup>(14)</sup> = _n−_ 7 = _Nn y_ �7 _x_<sup>6</sup> _−_ 35 _x_<sup>4</sup> _y_<sup>2</sup> + 21 _x_<sup>2</sup> _y_<sup>4</sup> _− y_<sup>6�</sup> _z_ �19 _z_<sup>2</sup> _−_ 3 _r_<sup>2�</sup> _Rn_ 256 _~~<u>√</u>~~_ 12155 _n_<sup>(15)</sup> = _n_ +8 = _Nn_ � _x_<sup>8</sup> _−_ 28 _x_<sup>6</sup> _y_<sup>2</sup> + 70 _x_<sup>4</sup> _y_<sup>4</sup> _−_ 28 _x_<sup>2</sup> _y_<sup>6</sup> + _y_<sup>8��</sup> 19 _z_<sup>2</sup> _− r_<sup>2�</sup> _Rn_ 256 _~~<u>√</u>~~_ 12155 _n_<sup>(16)</sup> = _n−_ 8 = _Nn xy_ � _x_<sup>2</sup> _− y_<sup>2��</sup> _x_<sup>4</sup> _−_ 6 _x_<sup>2</sup> _y_<sup>2</sup> + _y_<sup>4��</sup> 19 _z_<sup>2</sup> _− r_<sup>2�</sup> _Rn_ 32 _~~<u>√</u>~~_ 461890 _n_<sup>(17)</sup> = _n_ +9 = _Nn x_ � _x_<sup>2</sup> _−_ 3 _y_<sup>2��</sup> _x_<sup>6</sup> _−_ 33 _x_<sup>4</sup> _y_<sup>2</sup> + 27 _x_<sup>2</sup> _y_<sup>4</sup> _−_ 3 _y_<sup>6�</sup> _zRn_ 256 _~~<u>√</u>~~_ 461890 _n_<sup>(18)</sup> = _n−_ 9 = _Nn y_ �3 _x_<sup>2</sup> _− y_<sup>2��</sup> 3 _x_<sup>6</sup> _−_ 27 _x_<sup>4</sup> _y_<sup>2</sup> + 33 _x_<sup>2</sup> _y_<sup>4</sup> _− y_<sup>6�</sup> _zRn_ 256 _~~<u>√</u>~~_ 92378 _n_<sup>(19)</sup> = _n_ +10 = _Nn_ � _x_<sup>2</sup> _− y_<sup>2��</sup> _x_<sup>8</sup> _−_ 44 _x_<sup>6</sup> _y_<sup>2</sup> + 166 _x_<sup>4</sup> _y_<sup>4</sup> _−_ 44 _x_<sup>2</sup> _y_<sup>6</sup> + _y_<sup>8�</sup> _Rn_ 512 _~~<u>√</u>~~_ 92378 _n_<sup>(20)</sup> = _n−_ 10 = _Nn xy_ � _x_<sup>4</sup> _−_ 10 _x_<sup>2</sup> _y_<sup>2</sup> + 5 _y_<sup>4��</sup> 5 _x_<sup>4</sup> _−_ 10 _x_<sup>2</sup> _y_<sup>2</sup> + _y_<sup>4�</sup> _Rn_ 256 


