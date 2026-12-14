# **2.3 Basic Calculation Settings** 

## **2.3.1 Run Types** 

The type of calculation to be performed can be chosen via the simple input – for example, ! Opt – or via the RunTyp variable in %method: 

%method RunTyp Gradient # Single point energy and gradient end 

The full list of available run types is given in Section 2.3.3. Note that some run types are triggered automatically under certain conditions and cannot be requested explicitly via the RunTyp keyword. 

## **2.3.2 Method Classes** 

ORCA provides several classes of methods: Hartree–Fock (HF), Density functional theory (DFT), semi-empirical methods based on the NDDO approach, etc. This choice is controlled via the simple input, e.g. !HF, or via the method variable in the %method block: 

%method method DFT end 

The list of available methods is given in Section 2.3.3. 

## **2.3.3 Keywords** 

Table 2.4: Simple input keywords for basic calculation settings. 

|Keyword|Description|
|---|---|
|_Run Types_||
|Energy|Single point energy calculation (Default. Aliases: SinglePoint,SP)|
|EnGrad|Single point energy and gradient calculation (Alias: EnergyGrad)|
|Opt|_Geometry optimization_, see alsoTable 4.3|
|MD|_Molecular dynamics simulation_|
|CIM|_Cluster-in-molecules_calculation|
|PrintThermoChem|_Thermochemistry calculation_from previously calculated Hessian|
|PropertiesOnly|_Compute properties_from previously calculated densities|
|Docker|_Host-guest docking_|
|EDA|_Energy decomposition analysis_|
|NMScan|**Deprecated!** Normal mode scan (Alias: NormalModeScan)|
|NMGrad|**Deprecated!** Normal mode gradient (Alias: NMGradient)|
|MTR|**Deprecated!** Mode trajectory (Aliases: MT,ModeTrajectory)|
|_Methods_||
|HF|_Hartree–Fock_;RHF,UHF, andROHFalso set the_wavefunction type_|
|DFT|_Density functional theory_;RKS,UKS, andROKSalso set the_wavefunction type_|
|<NDO-Method>|_NDO_-based method keywords are given inTable 3.26|
|<XTB-Method>|_Native xTB_-based method keywords are given inTable 3.31|
|MM|_Molecular mechanics_|

Table 2.5: %method block input keywords for basic calculation settings. 

|Keyword|Options|Description|
|---|---|---|
|RunTyp|Energy|Single point energy calculation (Default. Aliases: SinglePoint,SP)|
||Gradient|Single point energy and gradient calculation|
||Opt|_Geometry optimization_(Aliases: Geom,Geometry,GeometryOpt)|
||Scan|_Unrelaxed geometry parameter scan_(Alias: Trajectory)|
||CIM|_Cluster-in-molecules_calculation|
||NMScan|**Deprecated!** Normal mode scan (Alias: NormalModeScan)|
||NMGrad|**Deprecated!** Normal mode gradient (Aliases: NMGradient,NormalModeGradient)|
||MTR|**Deprecated!** Mode trajectory (Aliases: MT,ModeTrajectory)|
|Method|HF|(Default)_Hartree–Fock_|
||DFT|_Density functional theory_|
||<NDO-Method>|_NDO_-based method options aregiven inTable 3.27|


