# **3.5 Semiempirical Methods** 

Semiempirical quantum mechanical methods (SQM) are very useful to deal with many very large systems. They use tailored approximations to reduce the computational cost drastically while keeping a reasonable level of accuracy for large parts of the chemical space. They are specifically useful to simulate reaction paths with _NEB-TS_ or to define a SQM region in _multi-scale approaches_ like ONIOM. 

## **3.5.1 Neglect of Differential Overlap: CNDO, INDO, NDDO** 

A number of methods based on the “neglect of differential overlap” [333, 334] are currently implemented for energies and analytic gradients including AM1 [335], PM3 [336], MNDO [337, 338, 339] and other variants of CNDO, INDO, and NDDO. The methods MNDO, AM1, and PM3 are available for main-group elements only and arise from the work of the Dewar group. They have been optimized to reproduce molecular structure and energetics. The older CNDO/1,2 and INDO/1,2 were developed by the Pople group [340, 341, 342, 343, 344, 345, 346, 347, 348] and were designed to roughly mimic minimal-basis _ab initio_ calculations. The methods of the Zerner group (ZINDO/1,2 and ZINDO/S) are closely related to the older methods but have been well parameterized for transition metals too [349, 350, 351, 352, 353, 354, 355, 356, 357, 358, 359]. 

ZINDO/1 (and less so ZINDO/2) are suitable for geometry optimization. ZINDO/S gives good results for electronically excited states at moderate configuration interaction levels and is also successful for the calculation of electron and spin distributions in large transition-metal complexes [354, 355, 356, 357, 358, 359]. The ZNDDO/1,2 methods have been implemented into ORCA as straightforward extensions of the corresponding INDO methods without changing any parameter. However, the methods benefit from the somewhat more accurate representation of the Coulomb interaction within the NDDO approximation [360, 361]. The preliminary experience with these methods is that they are better than the corresponding INDO methods for calculation of transition-metal complex structures but on the whole have also similar deficiencies. The analytic gradients are available for all of these methods and can be used to produce reasonable molecular structures at low computational cost or to get preliminary insight into the behavior of the system under investigation. However, do not try to use ZINDO/S (or CNDO/S) for structure optimizations - it does not make sense and will lead to disastrous results because there is no accurate representation of nuclear repulsion in these methods. 

### 💡 **Tip** 

Even though ORCA has no implementation of newer MNDO methods like PM6 or RM1, they can be used via ORCA’s _External Optimizer feature_ and MOPAC. This way, MOPAC can be interfaced to provide ORCA with energies and gradients via the respective wrapper script that can be downloaded from the ORCA external tools GitHub repository. 

### **Basic Usage** 

The NDDO-based MNDO, AM1, and PM3 methods can be invoked via the simple input keywords !MNDO, !AM1, and !PM3. 

!MNDO 

!AM1 !PM3 

These and other methods can be further defined via the %method block, e.g. INDO with the INDO/1 parameter set as: 

%method Method INDO Version INDO_1 end 

Or by directly invoking the respective parameterization as Method: 

%method Method INDO_1 end 

### ℹ **Note** 

If you want you can also combine semiempirical methods with MP2 (energies only). For example use Method AM1 and DoMP2 true. It is questionable if this makes the results of semiempirical calculations any better, but at least it is possible in ORCA. 

### **Custom Parameters** 

You can change the built-in semiempirical parameters in a straightforward fashion via the %ndoparas block. To do so, any element-specific parameters can be defined via an array P: 

%ndoparas P[<atomic number>,<parameter number>] <real> end 

For example, we can set the resonance integral parameter BS (s-shell beta) with the number 25 for Carbon (Z = 6) to 20 eV: 

%ndoparas P[6,25] 20 end 

A full list of parameters that can be modified can be found below. Most of them will only be interesting for expert users. The most commonly modified parameters are the Betas (number 25 through 28). Note that most programs require a negative number here. In ORCA the resonance integrals are defined in a way that makes the Betas positive. 

Table 3.25: List of parameters that can be set in the %ndoparas block. 

|Parameter|Number|Description|
|---|---|---|
|_Core Integrals (in eV):_|||
|US|0||
|UP|1||
|UD|2||
|UF<br>|3||
|_Basis Set Parameters (double-zeta):_|||
|NSH|4|Number of shells for the element|
|NZS|5|Number of Slater type orbitals for the s shell|
|ZS1|6|First exponent|
|ZS2|7|Second exponent|
|CS1|8|First contraction coefficient|
|CS2|9|Second contraction coefficient|
|NZP|10|Number of Slater type orbitals for the p shell|
|ZP1|11||
|ZP2|12||
|CP1|13||
|CP2|14||
|NZD|15|Number of Slater type orbitals for the d shell|
|ZD1<br>|16<br>||
|ZD2|17||
|CD1|18||
|CD2|19||
|NZF|20|Number of Slater type orbitals for the f shell|
|ZF1|21||
|ZF2|22||
|CF1|23||
|CF2|24||
|_Resonance Integral Parameters (in eV):_|||
|BS|25|s-shell beta|
|BP|26|p-shell beta|
|BD|27|<br>d-shell beta|
|BF|28|f-shell beta|
|_Number of Electrons in the Ground State:_|||
|NEL|29|Total number of electrons (integer)|
|NS|30|Fractional occupation number of the s shell|
|NP|31|Fractional occupation number of the p shell|
|ND|32|Fractional occupation number of the d shell|
|NF|33|Fractional occupation number of the f shell|
|_One-Center Repulsion (gamma) Integrals (_|_in eV):_||
|GSS|34||
|GSP|35||
|GSD|36||
|GSF|37||
|GPP|38||
|GPD|39||
|GPF|40||
|GDD|41||
|GDF|42||
|GFF|43||
|_Slater-Condon Parameters (in eV):_|||

continues on next page 

Table 3.25 – continued from previous page 

|Parameter|Number|Description|
|---|---|---|
|F2PP|44||
|F2PD|45||
|F2DD|46||
|F4DD|47||
|G1SP|48||
|G1PD|49||
|G2SD|50||
|G3PD|51||
|R1SPPD|52||
|R2SDPP|53||
|R2SDDD|54||
|_The Nuclear Repulsion Parameters for_|_Dewar-Type Models:_||
|NR1|55||
|NR2|56||
|NR3|57||
|NR4|58||
|NR5|59||
|NR6|60||
|NR7|61||
|NR8|62||
|NR9|63||
|NR10|64||
|NR11|65||
|NR12|66||
|NR13|67||
|_Nuclear Attraction/Repulsion Paramet_|_er for MNDO/d:_||
|RHO|68||
|_Spin-Orbit Coupling Parameters:_|||
|SOCP|69|SOC for the p shell|
|SOCD|70|SOC for the d shell|
|SOCF|71|SOC for the f shell|

The “molecular” parameters are also set in the %ndoparas block using IntFA (“interaction factors”): 

%ndoparas IntFA[PP_PI] 0.585 # The interaction factors exist for # SS_SIGMA # SP_SIGMA # SD_SIGMA # PP_SIGMA # PD_SIGMA # DD_SIGMA # PP_PI # PD_PI # DD_PI # DD_DELTA # the parameter entering the Coulomb integrals # in INDO/S FGamma 1.2 end 

### **Keywords** 

Table 3.26: Simple input keywords for the NDO-based methods. 

|Keyword|Description|
|---|---|
|AM1|Activates AM1|
|PM3|Activates PM3|
|MNDO|Activates MNDO|
|ZINDO/1|Activates ZINDO/1|
|ZINDO/2|Activates ZINDO/2|
|ZINDO/S|Activates ZINDO/S|
|ZNDDO/1|Activates ZNDDO/1|
|ZNDDO/2|Activates ZNDDO/2|

Table 3.27: %method block input keywords for the NDO-based methods. 

|Keyword|Options|Description|
|---|---|---|
|Method|AM1|Activates AM1|
||PM3|Activates PM3|
||MNDO|Activates MNDO|
||CNDO_1|Activates CNDO/1|
||CNDO_2|Activates CNDO/2|
||CNDO_S|Activates CNDO/S|
||INDO_1|Activates INDO/1|
||INDO_2|Activates INDO/2|
||INDO_S|Activates INDO/S|
||ZINDO_1|Activates ZINDO/1|
||ZINDO_2|Activates ZINDO/2|
||ZINDO_S|Activates ZINDO/S|
||ZNDDO_1|Activates ZNDDO/1|
||ZNDDO_2|Activates ZNDDO/2|
||CNDO|Activates CNDO, requiresVersionto be set|
||INDO|Activates INDO, requiresVersionto be set|
||NDDO|Activates NDDO, requiresVersionto be set|
|Version|CNDO_1|Sets the parameter set for CNDO toCNDO_1|
||CNDO_2|Sets the parameter set for CNDO toCNDO_2|
||CNDO_S|Sets the parameter set for CNDO toCNDO_S|
||INDO_1|Sets the parameter set for INDO toINDO_1|
||INDO_2|Sets the parameter set for INDO toINDO_2|
||INDO_S|Sets the parameter set for INDO toINDO_S|
||ZINDO_1|Sets the parameter set for INDO toZINDO_1|
||ZINDO_2|Sets the parameter set for INDO toZINDO_2|
||ZINDO_S|Sets the parameter set for INDO toZINDO_S|
||ZNDDO_1|Sets the parameter set for NDDO toZNDDO_1|
||ZNDDO_2|Sets the parameter set for NDDO toZNDDO_2|
||MNDO|Sets the parameter set for NDDO toMNDO|
||AM1|Sets the parameter set for NDDO toAM1|
||PM3|Sets theparameter set for NDDO toPM3|

## **3.5.2 Extended Tight-Binding: GFN0-xTB, GFN1-xTB, GFN2-xTB** 

ORCA is interfaced to the xtb program by Grimme and coworkers, allowing the user to request all kinds of calculations using the popular GFN0-xTB, GFN1-xTB, and GFN2-xTB Hamiltonians. [170, 362, 363] From the technical side, the user has to provide the executable provided by the Grimme group. The xtb program package can be obtained free of charge from GitHub releases, and detailed information on the usage of the xtb standalone program and its utilities can be found in the xtb documentation. Only the file bin/xtb is used by ORCA. The user should copy this file into the directory where the other ORCA executables are located, and rename it as otool_xtb. 

### ⚠ **Warning** 

- Please use version 6.7.1 (or any later version) of xtb; older versions are not fully compatible with ORCA anymore or are missing features, for example it may not be possible to invoke the solvation model. Additionally, Windows users should copy libiomp5md.dll from the XTB directory to the ORCA directory. 

- On Linux, the xtb interface only works if the default shell, i.e. /bin/sh, is POSIX-compliant, for example bash or dash but not csh or tcsh. 

The xTB methods can be invoked via the GFN0-xTB, GFN-xTB, and GFN2-xTB keywords. The GFN-FF generic force-field can be invoked via GFN-FF: 

!GFN0-xTB # Synonym: XTB0 !GFN-xTB # Synonym: XTB1 !GFN2-xTB # Synonym: XTB2 

!GFN-FF # Synonym: XTBFF 

!g-xTB 

### ⚠ **Important** 

g-xTB is currently experimental and can only be run using its dedicated binary, which is available from the Grimme group’s GitHub repository. Thus, either otool_xtb must be replaced by the corresponding binary or the XTBEXE environment variable must be set accordingly. Note that this experimental version does not provide all features available for the other xTB methods, such as solvation. 

The following methods can be used in conjunction with xTB: 

- Single-point energy 

- Energy and gradient 

- Optimization, using all kinds of constraints, relaxed surface scans, etc. 

- Nudged-elastic band calculations 

- Numerical frequency calculations 

- Intrinsic reaction coordinate 

- Molecular dynamics calculations 

- QM/MM calculations 

### ℹ **Note** 

- GFN0-xTB is a non-self-consistent tight-binding method, and as such, its accuracy is generally inferior to GFN1-xTB and GFN2-xTB (and sometimes even GFN-FF), despite that it is a few times faster than GFN1-xTB and GFN2-xTB. From our experience, we only recommend GFN0-xTB when both GFN1-xTB and GFN2-xTB exhibit qualitative failures for the system of interest. 

- Please note that GFN0-xTB, GFN1-xTB, and GFN2-xTB can also be used for the initial path generation or for the calculation of an initial TS structure on the xTB level, both as input for the subsequent NEB calculation on a higher level of theory. For more details, please consult section _Nudged Elastic Band Method_ . 

### **Solvation in xTB** 

Three implicit solvation models can be requested in xTB calculations: 

1. the analytical linearized Poisson-Boltzmann (ALPB) [148] solvation model 

2. the domain decomposition COSMO (ddCOSMO) [149] 

3. the extended conductor-like polarizable continuum model (CPCM-X) [150] 

These models can be requested via the simple keyword input: 

!ALPB(solvent) # use ALPB !DDCOSMO(solvent) # use ddCOSMO !CPCMX(solvent) # use CPCMX 

where solvent is any of the solvents in Table 3.28. 

They can further be invoked via the %xtb block, here exemplarily shown for ALPB: 

%xtb DoALPB true ALPBSolvent "water" end 

Table 3.28: List of available solvents for the different implicit solvation methods that can be used with xtb. 

|Solvent|ALPB|ddCOSMO|CPCM-X|
|---|---|---|---|
|1,2,4-trimethylbenzene|||X|
|1,2-dichloroethane|||X|
|1,4-dioxane,dioxane|X|X||
|1-butanol,butanol|||X|
|1-chlorohexane,chlorohexane|||X<br>|
|1-decanol,decanol|||X|
|1-fluorooctane|||X|
|1-heptanol,heptanol|||X<br>|
|1-hexanol,hexanol|||X|
|1-iodohexadecane,hexadecyliodide|||X|
|1-nonanol,nonanol|||X|
|1-octanol,octanol|X|X|X<br>|
|1-pentanol,pentanol|||X|
|1-propanol,propanol|||X<br>|
|2,2,4-trimethylpentane,isooctane|||X|
|2,6-dimethylpyridine|||X|
|2-butanol,secbutanol|||X<br>|
|2-methoxyethanol,methoxyethanol|||X|
|2-methyl-1-propanol,isobutanol|||X|
|2-methylpyridine,2methylpyridine|||X|
|2-propanol,isopropanol|||X|
|4-methyl-2-pentanone,4methyl2pentanone|||X|
|acetic acid,aceticacid<br>|||X|
|acetone|X|X||
|acetonitrile,mecn,ch3cn<br>|X|X|X<br>|
|acetophenone|||X|
|aniline|X|X|X<br>|
|anisole<br>bldhd|X|X|X|
|enzaeye<br>benzene|X|X|X|
|benzonitrile|||X|
|benzyl alcohol,benzylalcohol|||X|
|bromobenzene|||X|
|bromoethane|||X|
|bromoform|||X|
|butanone|||X<br>|
|butyl ethanoate,butyl acetate,butylacetate|||X|
|<br>n-butylbenzene,butylbenzene|||X|
|sec-butylbenzene,secbutylbenzene|||X|
|tert-butylbenzene,tbutylbenzene|||X|
|carbon disulfide,carbondisulfide,cs2|X|X|X|
|carbon tetrachloride,ccl4|||X|
|chlorobenzene|||X|
|chloroform,chcl3|X|X|X|
|conductor||X||
|m-cresol,mcresol|||X|
|cyclohexane|||X|
|cyclohexanone|||X|
|decalin|||X|
|n-decane,decane|||X|
|dibromomethane|||X|
|dibutylether|||X|
|o-dichlorobenzene,odichlorobenzene|||X|
|dichloromethane,ch2cl2,dcm|X|X|X|
|diethyl ether,diethylether|X|X|X|
|diisopropyl ether,diisopropylether|||X|
|<br>n,n-dimethylacetamide,dimethylacetamide|||X|
|n,n-dimethylformamide,dimethylformamide,dmf|X|X|X|
|dimethylsulfoxide,dmso|X|X|X|
|diphenylether<br>|||X<br>|
|n-dodecane,dodecane<br>ethanol|X|X|X<br>X|

continues on next page 

Table 3.28 – continued from previous page 

|Solvent|ALPB|ddCOSMO|CPCM-X|
|---|---|---|---|
|ethyl acetate,ethylacetate,ethanoate|X|X|X|
|ethyl phenyl ether,ethoxybenzene|||X<br>|
|ethylbenzene|||X|
|fluorobenzene|||X|
|furan,furane|X|X||
|n-heptane,heptane|||X|
|n-hexadecane,hexadecane|X|X|X|
|n-hexane,hexane|X|X|X|
|iodobenzene|||X|
|isopropylbenzene|||X|
|p-isopropyltoluene,isopropyltoluene|||X<br>|
|mesitylene|||X|
|methanol|X|X|X|
|n-methylformamide,methylformamide|||X|
|nitrobenzene,phno2|||X|
|nitroethane|||X|
|nitromethane,meno2|X|X|X|
|o-nitrotoluene,onitrotoluene|||X|
|n-nonane,nonane|||X|
|n-octane,octane|||X|
|n-pentadecane,pentadecane|||X|
|octanol(wet),wetoctanol,woctanol|X|X||
|n-pentane,pentane|||X|
|perfluorobenzene,hexafluorobenzene|||X|
|phenol|X|X||
|pyridine|||X|
|tetrachloroethene,c2cl4|||X|
|tetrahydrofuran,thf|X|X|X|
|tetrahydrothiophene-s,s-dioxide,tetrahydrothiophenedioxide,<br>sulfolane|||X|
|tetralin|||X|
|toluene|X|X|X|
|tributylphosphate|||X|
|triethylamine|||X|
|n-undecane,undecane|||X|
|water,h2o|X|X|X|
|xylene|||X|

### ℹ **Note** 

- If jobs are run over several nodes, the number of cores used by the XTB tool might be lower than requested via the PAL keyword. 

### **Keywords** 

Table 3.29: Simple input keywords for the extended tight-binding methods. 

|Keyword|Description|
|---|---|
|XTB|Activates GFN2-xTB|
|XTB0|Activates GFN0-xTB|
|GFN0-XTB|Activates GFN0-xTB|
|XTB1|Activates GFN1-xTB|
|GFN-XTB|Activates GFN1-xTB|
|XTB2|Activates GFN2-xTB|
|GFN2-XTB|Activates GFN2-xTB|
|XTBFF|Activates GFN-FF|
|GFN-FF|Activates GFN-FF|
|g-xTB|Activates g-xTB. Experimental feature, requires explicit g-xTB binary.|
|ALPB(<solvent>)|Activates ALPB solvation for a<solvent>, e.g. ALPB(Water)|
|DDCOSMO(<solvent>)|Activates DDCOSMO solvation for a<solvent>, e.g. DDCOSMO(Water)|
|CPCMX(<solvent>)|Activates CPCMX solvation for a<solvent>, e.g. CPCMX(Water)|

Table 3.30: %xtb block input keywords for the extended tight-binding methods. 

|Keyword|Options|Description|
|---|---|---|
|XTBInputString|"<string>"|Parse a string to theotool_xtbcall|
|XTBInputString2|"<string>"|Parse a second string to theotool_xtbcall|
|NProcs|<integer>|Control the number of processors for theotool_xtbrun; default is<br>ORCA’sPALsetting|
|MaxCore|<integer>|Memory in MB reserved for thextbrun; default is ORCA’smaxcoreset-<br>ting|
|Accuracy|<real>|Accuracy setting for--accinotool_xtb; default is ORCA’s accuracy ×<br>1.e6|
|DoALPB|true/false|Activate ALPB solvation in thextbrun|
|ALPBSolvent|"<solvent>"|Control the<solvent>used for ALPB|
|DoDDCOSMO|true/false|Activate DDCOSMO solvation in thextbrun|
|DDCOSMOSolvent|"<solvent>"|Control the<solvent>used for DDCOSMO|
|Epsilon|<real>|Control the dielectric constant, only for ddCOSMO|
|DoCPCMX|true/false|Activate CPCMX solvation in thextbrun|
|CPCMXSolvent|"<solvent>"|Control the<solvent>used in CPCMX|
|ETemp|<real>|Control the electronic temperature--etempinotool_xtb|

## **3.5.3 Native GFN-xTB and GFN2-xTB** 

Added in version 6.1.0: Native implementation of GFN1-xTB and GFN2-xTB 

ORCA features its own native implementation of GFN-xTB and GFN2-xTB. Unlike the interface to the xtb program, the native xTB implementation can use the _SCF_ and _plotting_ infrastructure. 

The native xTB methods can be invoked via the !Native-GFN-xTB, !Native-GFN2-xTB simple keywords: 

!Native-GFN-xTB # Synonym: Native-GFN1-xTB, Native-XTB1 

!Native-GFN2-xTB # Synonym: Native-XTB2 

⚠ **Warning** 

For a faster SCF restart based on atomic charges and multipole moments, the native xTB methods write a basename.xtbw file. If such an .xtbw file is present, it will be used for the restart instead of the .gbw file. 

### **Custom Parameterization** 

The native implementations feature the use of custom semiempirical parameters by reading a JSON parameter file with the name basename.xtb.json. This file has the same format as the JSON file in the dxtb program (dxtb documentation), and can be generated by writing the internal parameters. Reading and writing of semiempirical parameters can be turned on and off via the %method block: 

%method XTBParamFile "orca.xtb.json" # set parameter filename to orca.xtb.json WriteXTBParam true # if true: write parameters to orca.xtb.json file WriteXTBParamDry false # if true: write parameters to orca.xtb.json file # and exit ReadXTBParam false # if true: read parameters from orca.xtb.json file end 

By default the parameter file will be named according to the basename of your calculation (basename.xtb.json), but other names can be chosen with the XTBParamFile option in the %method block. For a dry run that just generates the parameter file from default parameters set WriteXTBParamDry true. 

⚠ **Warning** 

Please note that the native xTB implementation does not allow changes in the basis. 

### **Spin-Polarized Native xTB** 

The energy expressions of the original GFNn-xTB methods are spin-independent. Therefore, calculations are typically performed using RHF/RKS-type wavefunctions, even for open-shell systems. Since spin does not enter the energy expression, electronic states with higher spin multiplicity will always be higher in energy compared to the respective low-spin states. This shortcoming is addressed by the spin-polarized xTB methods. The spin-polarized variants [364], termed spGFN1-xTB and spGFN2-xTB, employ a simple on-site spin-dependent term, which can stabilize high-spin states and allows for screening of potential high-spin configurations using xTB methods. 

The native spin-polarized xTB methods can be invoked via the !Native-spGFN1-xTB, !Native-spGFN2-xTB simple keywords: 

!Native-spGFN1-xTB # Synonym: Native-spGFN-xTB, Native-spXTB1 

!Native-spGFN2-xTB # Synonym: Native-spXTB2 

Note that the spin-polarization term will only affect high-spin states. The computational cost increases compared to RHF/RKS-type calculations, as the underlying UHF/UKS-type wavefunctions require two Fock matrix diagonalizations instead of one - approximately doubling the cost. 

### **SCF with Native xTB** 

The native xTB methods, by default, employ special SCF settings that mimic the SCF procedure of the xtb program and override all other ORCA SCF settings. These special settings take advantage of xTB-specific features, most notably that the Fock matrix can be constructed from atomic charges and multipole moments alone. Due to these shortcuts, the special SCF settings are typically faster for xTB methods than the default ORCA SCF. However, the default SCF is more robust and may succeed in converging problematic cases where the xtb SCF fails. 

To use the standard ORCA SCF infrastructure instead, set UseXTBMixer to false in the %scf block: 

%scf UseXTBMixer false # if true (default): special xTB SCF is used end 

With the ORCA default SCF infrastructure, challenging electronic structures can often be converged, but the results should be used with caution. In cases where SCF convergence has to be forced, the GFNn-xTB Hamiltonians are often not adequate to describe the system at hand. In such cases, Mulliken charges should be checked for sanity, and it might be helpful to slightly adjust the element-wise pair parameters via the parameter file described above. 

⚠ **Warning** 

Note that all SCF iterations are direct with xTB methods. 

### **FOD with Native xTB** 

To better account for static correlation, the xTB methods use _finite temperature SCF_ by default, with an electronic temperature of 300 K. The corresponding _fractional occupation number weighted density (FOD)_ is not printed by default, since 300 K is too low a temperature to use it as a diagnostic tool. The FOD printout can be enabled by setting XTBFOD to true in the %scf input block. The electronic temperature can be controlled - just as for other methods - via the SmearTemp keyword: 

%scf XTBFOD true # if true: enable FOD printout and add FOD to density container SmearTemp 5000 # 5000 K is typically used for FOD plots with xTB methods end 

### **Solvation in Native xTB** 

The native implementation of xTB includes the ALPB solvation model with the same solvents available as in the xtb program ( _see above_ ). It is controlled with the same keywords as the external ALPB via the simple keyword input: 

!ALPB(solvent) # use ALPB 

In addition, the native implementations can be used with other _solvation models_ available in ORCA, but one should consider that the CPCM and SMD models are quite expensive compared to an xTB calculation, and therefore the faster ALPB solvation model is recommended. 

### **Keywords** 

Table 3.31: Simple input keywords for the native extended tight-binding methods. 

|Keyword|Description|
|---|---|
|Native-xTB|Activates native GFN2-xTB|
|Native-spxTB|Activates native spGFN2-xTB|
|Native-xTB1|Activates native GFN1-xTB|
|Native-spxTB1|Activates native spGFN1-xTB|
|Native-GFN-xTB|Activates native GFN1-xTB|
|Native-spGFN-xTB|Activates native spGFN1-xTB|
|Native-GFN1-xTB|Activates native GFN1-xTB|
|Native-spGFN1-xTB|Activates native spGFN1-xTB|
|Native-xTB2|Activates native GFN2-xTB|
|Native-spxTB2|Activates native spGFN2-xTB|
|Native-GFN2-XTB|Activates native GFN2-xTB|
|Native-spGFN2-XTB|Activates native spGFN2-xTB|
|ALPB(<solvent>)|Activates ALPB solvation for a<solvent>, e.g. ALPB(Water)|

Table 3.32: %method block input keywords for the native extended tight-binding methods. 

|Keyword|Options|Description|
|---|---|---|
|WriteXTBParam|true/false|Write semiempirical parameters to an xtb.json file<br>i|
|WriteXTBParamDry|true/false|Write semiempirical parameters to an xtb.json file and abort|
|ReadXTBParam|true/false|Read semiempirical parameters from an xtb.json file<br>i|
|XTBParamFile|"filename.xtb.json"|Specifythe xtb.json filename as"filename.xtb.json"|

Table 3.33: %scf block input keywords for the native extended tight-binding methods. 

|Keyword|Options|Description|
|---|---|---|
|XTBFOD|true/false|Enable FOD printout|
|UseXTBMixer|true/false|Use special SCF settings similar to those inxtb|


