# **2.14 Implicit Solvation** 

ORCA offers four engines for implicit solvation: 

- The **native ORCA implementation** of the conductor-like polarizable continuum model (CPCM) [140, 141], the SMD model [142], and the DRACO radii [143]. They are described in Section _ORCA Native Solvation_ . 

- **openCOSMO-RS** [144, 145], an open-source implementation of COSMO-RS [146, 147]. Unlike the continuum models, COSMO-RS describes the liquid phase with statistical thermodynamics and gives the solvation free energy only: ORCA computes the solute and the solvent in a conductor with the native CPCM, and the openCOSMORS program, which is shipped with ORCA, computes the solvation free energy from their surface charges. It is described in Section _OpenCOSMO-RS_ . 

- The **xTB solvation models** ALPB [148], ddCOSMO [149] and CPCM-X [150], which are available with the xTB methods only. They are computed by the external xtb program; ALPB is also part of the native xTB implementation of ORCA. They are described in Section _Solvation in xTB_ . 

- **MOIST** , the Modular and Open-source Implicit Solvation Toolkit [151], new in ORCA 7.0. MOIST adds smooth, crevice-free and density-following cavities, eight polarizable continuum models from CPCM to ionscreened, nonlinear and nonlocal electrostatics, and pressure models. It is described in Section _MOIST Solvation_ , the pressure models in Chapter _Pressure Models_ . 

The native implementation is the default. MOIST is used only if a MOIST-only feature is requested, such as a MOIST cavity, a MOIST continuum model, a pressure model or a %moist block (see Section _Getting Started_ ). Without them, CPCM, CPCMC and SMD always run the native implementation. 

## **2.14.1 Overview** 

This section helps to choose a solvation model and a cavity, and summarizes all available continuum models, cavities and pressure models, where they can be found and used. It also lists the methods and derivatives available with each model, and the available solvents. 

### **Available Models** 

Table 2.87 lists all continuum models. 

Table 2.87: Implicit solvation models in ORCA. 

|Feature|Simple input|Section|Engine|
|---|---|---|---|
|CPCM|CPCM(solvent)|_The Conductor-like Polarizable_<br>_Continuum Model (C-PCM)_|ORCA|
|CPCM with the COSMO_ε_<br>function|CPCMC(solvent)|_The Conductor-like Screening_<br>_Solvation Model (COSMO)_||
|SMD|SMD(solvent)|_The SMD Solvation Model_||
|DRACO radii|DRACO|_Dynamic Radii Adjustment for_<br>_Continuum Solvation (DRACO)_||
|openCOSMO-RS|COSMORS(solvent)|_OpenCOSMO-RS_|openCOSMO-<br>RS|
|ALPB<sup>1</sup><br>ddCOSMO<br>CPCM-X|ALPB(solvent)<br>DDCOSMO(solvent)<br>CPCMX(solvent)|_Solvation in xTB_|xtb|
|IEF-PCM|IEFPCM(solvent)|_IEF-PCM and SS(V)PE_|MOIST|
|SS(V)PE|SSVPE(solvent)|||
|Linearized Poisson–Boltzmann<br>(LPB)|LPB(solvent)|_Linearized Poisson–Boltzmann_<br>_(LPB)_||
|Solvation-layer interface<br>condition (SLIC)|SLIC(solvent)|_Solvation-Layer Interface_<br>_Condition (SLIC)_||
|Nonlocal electrostatics (NLE)|NONLOCAL(solvent)|_Nonlocal Electrostatics (NLE)_||
|Dielectric PCM (DPCM)|DPCM(solvent)|_DPCM_||

MOIST also provides GSOLV to calculate the solvation free energy in one run (Section _Solvation Free Energies (GSOLV)_ ). 

The pressure models of Table 2.88 simulate a molecule under hydrostatic pressure, in the gas phase or together with a MOIST continuum model (Chapter _Pressure Models_ ). 

Table 2.88: Pressure models in ORCA. 

|Feature|Input|Section|Engine|
|---|---|---|---|
|Pressure–volume work (pV)|PV(p)|_Pressure–Volume Work (pV)_|MOIST|
|GOSTSHYP|GOSTSHYP(p)|_GOSTSHYP_||

### **Available Cavities** 

The cavity is the boundary between the solute and the solvent (Fig. 2.5a). Inside, the solute is in vacuum; outside, the solvent is a continuum. The size and shape of the cavity therefore directly determine the solvation energy and its properties. 

Most cavities are built from atom-centered spheres. The van der Waals (vdW) cavity is the union of these spheres (b), which is often scaled. Rolling a spherical solvent probe over the spheres gives two further surfaces: the solventaccessible surface (SAS) is traced by the center of the probe (c, often also called scaled vdW), and the solvent-excluded surface (SES) by its surface (d). The SES exhibits a smooth surface and does not contain sharp edges or crevices. 

<!-- Start of picture text -->
(c) Solvent-accessible surface<br>(b) van der Waals cavity: union (SAS, green): traced by the cen-<br>(a) Solute in the solvent (blue) of atomic spheres (gray) ter of the probe<br><!-- End of picture text -->

<!-- Start of picture text -->
(d) Solvent-excluded surface<br>(SES, red): traced by the<br>surface of the probe; fills the<br>crevices<br><!-- End of picture text -->

Fig. 2.5: Cavities of 3-hydroxypropanoic acid; the blue circle is the solvent probe. 

Not only the shape of a cavity matters, but also its properties. Where two spheres intersect, the surface has sharp edges: there, the surface normal is discontinuous, the curvature is undefined, and the surface charges can become artificially large. These issues and how smooth cavities avoid them are discussed in Section _MOIST Solvation_ (Fig. 2.6). 

Table 2.89 lists all available cavities, the models available on each of them, and their properties. The ORCA-native cavities are selected with surfacetype in the %cpcm block (Sections _Use of the Gaussian Charge Scheme_ and _Use of the Point Charge Scheme_ ), the MOIST cavities with a simple-input keyword, or via CAVITY in the %moist block (Section _Cavities_ ). 

> 1 ALPB is also part of the native xTB implementation of ORCA (Native-GFN2-xTB, …), see Section _Solvation in Native xTB_ . 

Analytic gradients and Hessians alone are not enough: a cavity must also give a **smooth potential energy surface (PES)** , on which the energy and its gradient change continuously with the geometry. Geometry optimizations, Hessian calculations and molecular dynamics all rely on this. If surface points appear or disappear as the atoms move, the energy and the gradient jump: optimizations oscillate or fail to converge, numerical Hessians become unreliable, and molecular dynamics does not conserve energy. 

Table 2.89: Implicit solvation cavities in ORCA. ✓ means that a feature is available, ✗that it is not (yet) available. 

|Cavity|Input|Section|Engine|Models|Smooth<br>PES|Crevice-<br>free|Analytical<br>gradients|Analytical<br>Hessians|
|---|---|---|---|---|---|---|---|---|
|iSwiG: scaled<br>vdW spheres,|%cpcm surfacetype<br>vdw_gaussian|_Use of the_<br>_Gaussian_|ORCA|CPCM,<br>SMD|✓|✗|✓|✓|
|Gaussian charges<br>(ORCA default)<sup>2</sup>||_Charge_<br>_Scheme_|||||||
|GEPOL SES,<br>Gaussian charges|%cpcm surfacetype<br>gepol_ses_gaussian|_Use of the_<br>_Gaussian_<br>_Charge_<br>_Scheme_|||✗|✓|✗|✗|
|GEPOL SES,<br>point charges|%cpcm surfacetype<br>gepol_ses|_Use of the_<br>_Point Charge_<br>_Scheme_|||✗|✓|✓|✓|
|GEPOL SAS,<br>point charges|%cpcm surfacetype<br>gepol_sas|_Use of the_<br>_Point Charge_<br>_Scheme_|||✗|✓|✓|✓|
|SvdW-DROP<br>(MOIST default)|!SVDW-DROP|_SvdW-DROP_<br>_(Default)_|MOIST|CPCM,<br>COSMO,|✓|✓|✓|✗|
|Isodensity-<br>DROP|!ISODENSITY|_Isodensity-_<br>_DROP_||IEF-PCM,<br>SS(V)PE,<br>LPB, SLIC,|✓|✓|✓|✗|
|CFC-DROP|!CFC-DROP|_CFC-DROP_||NLE,<br>DPCM, pV,<br>|✓|✓|✓|✗|
|||||GOSTSHYP|||||
|iSwiG: scaled<br>vdW spheres,<br>Gaussian<br>charges<sup>2</sup>|!ISWIG|_iSwiG_|||✓|✗|✓|✗|
|SvdW-MT,<br>CFC-MT|!SVDW-MT,!CFC-MT|_Marching_<br>_Tetrahedra_||CPCM,<br>COSMO,|✗|✓|✗|✗|
|(marching||_(SvdW-MT,_||pV,|||||
|tetrahedra,<br>reference<br>surfaces only)||_CFC-MT)_||GOSTSHYP|||||

### **Available Methods and Derivatives** 

Table 2.90 lists the available features and properties with each of the solvation engines. ✓ means that a calculation is available (with analytic derivatives), “N” that it uses numerical derivatives, and ✗that it is not (yet) available. The columns are the engines: ORCA stands for the native CPCM and SMD, xTB for ALPB, ddCOSMO and CPCM-X, and MOIST for all MOIST continuum and pressure models, since their capabilities are set by the MOIST interface, not by the model. openCOSMO-RS computes the solvation free energy ∆ _G_ S of a single point only. The marchingtetrahedra surfaces are not full cavities, but a reference discretization; with them, MOIST runs single points only (see Table 2.89). 

Table 2.90: Methods and derivatives available with the solvation engines of ORCA. 

2 surfacetype vdw_gaussian and ISWIG are the same cavity, the improved switching-Gaussian (iSwiG) cavity [152], computed by two different engines. 

|Calculation|ORCA|openCOSMO-RS|xTB|MOIST|
|---|---|---|---|---|
|Single point|✓|✓|✓|✓|
|Geometry optimization|✓|✗|✓|✓|
|Frequencies|✓|✗|N|N|
|TD-DFT, CIS|✓|✗|✗|✗|
|Electric response properties<sup>3</sup>|✓|✗|✗|N|
|NMR (GIAO)|✓|✗|✗|✗|
|Relaxed MP2|✓|✗|✗|✗|
|Coupled cluster<sup>4</sup>|✓|✗|✗|✓|
|CASSCF|✓|✗|✗|✗|
|QM/MM, point charges, embedding|✓|✗|✗|✗|
|Native xTB (Native-GFN2-xTB, …)|✓|✗|✗|✓|

### **Available Solvents** 

Table 2.91 lists the solvents that are available by name, e.g. CPCM(water). The dielectric constants of the native CPCM are those at 293.15 K [153], except for ammonia, which has a boiling point of 239.81 K. MOIST takes its solvent descriptors from the Minnesota Solvation Database [154]; for the other models, see the corresponding sources [142, 150]. ALPB is only available with xTB; the solvents of ddCOSMO and CPCM-X are listed in Table 3.28. 

Any other solvent can be defined using its descriptors: 

- **Native CPCM** : the dielectric constant epsilon and the refractive index refrac in the %cpcm block (Section _Complete Keyword List for the %cpcm Block_ ). 

- **SMD** : in addition the SMD descriptors, such as soln, sola, solb and solg, in the %cpcm block (Section _The SMD Solvation Model_ ). 

- **openCOSMO-RS** : a solvent file given with solventfilename in the %cosmors block (Section _OpenCOSMO-RS Keywords_ ). 

- **MOIST** : the %solvent subblock of %moist, with epsilon, refrac and further descriptors (Section _Solvents_ ). 

### **List of all solvents** 

Table 2.91: Solvents available for the native CPCM, SMD, openCOSMO-RS, ALPB and MOIST. 

|Solvent|CPCM|SMD|COSMO-RS|ALPB|MOIST|
|---|---|---|---|---|---|
|1,1,1-trichloroethane|✓|✓|||✓|
|1,1,2-trichloroethane|✓|✓|||✓|
|1,2,4-trimethylbenzene|✓|✓|||✓|
|1,2-dibromoethane|✓|✓|✓||✓|
|1,2-dichloroethane|✓|✓|✓||✓|
|1,2-ethanediol|✓|✓|||✓|
|1,4-dioxane / dioxane|✓|✓|✓|✓|✓|
|1-bromo-2-methylpropane|✓|✓|||✓|
|1-bromooctane / bromooctane|✓|✓|✓||✓|
|1-bromopentane|✓|✓|||✓|
|1-bromopropane|✓|✓|||✓|
|1-butanol / butanol|✓|✓|✓||✓|
|1-chlorohexane / chlorohexane|✓|✓|✓||✓|
|1-chloropentane|✓|✓|||✓|
|1-chloropropane|✓|✓|||✓|
|1-decanol / decanol|✓|✓|✓||✓|
|||||continues on|next page|

> 3 MOIST: semi-numerically, with the semiNumericalPolarizability compound script (see Section _Limitations and Workarounds_ ). 

> 4 MOIST: with the solvent reaction field of the SCF reference; the excited, ionized and attached states of EOM-CC see the reaction field of the ground state. 

Table 2.91 – continued from previous page 

|Solvent|CPCM|SMD|COSMO-RS|ALPB|MOIST|
|---|---|---|---|---|---|
|1-fluorooctane|✓|✓|✓||✓|
|1-heptanol / heptanol|✓|✓|✓||✓|
|1-hexanol / hexanol|✓|✓|✓||✓|
|1-hexene|✓|✓|||✓|
|1-hexyne<br>|✓<br>|✓<br>|||✓<br>|
|1-iodobutane<br>|✓<br>|✓<br>|||✓<br>|
|1-iodohexadecane / hexadecyliodide|✓|✓|✓||✓|
|1-iodopentane|✓|✓|||✓|
|1-iodopropane<br>|✓<br>|✓<br>|||✓<br>|
|1-nitropropane<br>|✓<br>|✓<br>|||✓<br>|
|1-nonanol / nonanol|✓|✓|✓||✓|
|1-octanol / octanol|✓|✓|✓|✓|✓|
|1-pentanol / pentanol<br>|✓<br>|✓<br>|✓||✓<br>|
|1-pentene|✓|✓|||✓|
|1-propanol / propanol<br>l|✓|✓|✓||✓|
|2,2,2-trifluoroethanol|✓|✓|||✓|
|2,2,4-trimethylpentane / isooctane|✓|✓|✓||✓|
|2,4-dimethylpentane|✓|✓|||✓|
|2,4-dimethylpyridine|✓|✓|||✓|
|2,6-dimethylpyridine|✓|✓|✓||✓|
|2-bromopropane|✓<br>|✓<br>|||✓<br>|
|2-butanol / secbutanol|✓|✓|✓||✓|
|2-chlorobutane|✓|✓|||✓|
|2-heptanone|✓|✓|||✓|
|2-hexanone|✓|✓|||✓|
|2-methoxyethanol / methoxyethanol|✓<br>|✓<br>|✓<br>||✓<br>|
|2-methyl-1-propanol / isobutanol|✓<br>|✓<br>|✓||✓<br>|
|2-methyl-2-propanol|✓|✓|||✓|
|2-methylpentane|✓|✓|||✓|
|2-methylpyridine / 2methylpyridine<br>|✓<br>|✓<br>|✓||✓<br>|
|2-nitropropane<br>|✓<br>|✓<br>|||✓<br>|
|2-octanone|✓|✓|||✓|
|2-pentanone|✓|✓|||✓|
|2-propanol / isopropanol|✓|✓|✓||✓|
|2-propen-1-ol<br>|✓<br>|✓<br>|||✓<br>|
|e-2-pentene|✓|✓|||✓|
|3-methylpyridine|✓|✓|||✓|
|3-pentanone|✓|✓|||✓|
|4-heptanone|✓<br>|✓<br>|||✓<br>|
|4-methyl-2-pentanone /|✓|✓|✓||✓|
|4methyl2pentanone||||||
|4-methylpyridine|✓|✓|||✓|
|5-nonanone|✓|✓|||✓|
|acetic acid / aceticacid|✓|✓|✓||✓|
|acetone|✓|✓|✓|✓|✓|
|acetonitrile / mecn / ch3cn|✓|✓|✓|✓|✓|
|acetophenone|✓|✓|✓||✓|
|ammonia|✓||✓|||
|aniline|✓|✓|✓|✓|✓|
|anisole|✓|✓|✓||✓|
|benzaldehyde|✓|✓|✓|✓|✓|
|benzene|✓|✓|✓|✓|✓|
|benzonitrile|✓|✓|✓||✓|
|benzyl alcohol / benzylalcohol<br>bromobenzene|✓<br>✓|✓<br>✓|✓<br>✓||✓<br>✓|

continues on next page 

Table 2.91 – continued from previous page 

|Solvent|CPCM|SMD|COSMO-RS|ALPB|MOIST|
|---|---|---|---|---|---|
|bromoethane|✓|✓|✓||✓|
|bromoform|✓|✓|✓||✓|
|butanal|✓|✓|||✓|
|butanoic acid|✓|✓|||✓|
|butanone<br>|✓<br>|✓<br>|✓||✓|
|butanonitrile|✓|✓||||
|butyl ethanoate / butyl acetate / butylacetate|✓|✓|✓||✓|
|butylamine<br>|✓<br>|✓<br>|||✓<br>|
|n-butylbenzene / butylbenzene<br>|✓<br>|✓<br>|✓<br>||✓<br>|
|sec-butylbenzene / secbutylbenzene|✓|✓|✓||✓|
|tert-butylbenzene / tbutylbenzene|✓|✓|✓||✓|
|carbon disulfide / carbondisulfide / cs2|✓|✓|✓|✓|✓|
|carbon tetrachloride / ccl4<br>|✓<br>|✓<br>|✓<br>||✓<br>|
|chlorobenzene|✓|✓|✓||✓|
|chloroform / chcl3|✓|✓|✓|✓|✓|
|a-chlorotoluene|✓|✓|||✓|
|o-chlorotoluene<br>|✓<br>|✓|||✓<br>|
|conductor|✓||||✓|
|m-cresol / mcresol|✓|✓|✓||✓|
|o-cresol|✓|✓|||✓|
|cyclohexane<br>|✓<br>|✓<br>|✓<br>||✓<br>|
|cyclohexanone<br>|✓<br>|✓<br>|✓||✓<br>|
|cyclopentane|✓|✓|||✓|
|cyclopentanol|✓|✓|||✓|
|cyclopentanone<br>|✓<br>|✓<br>|||✓<br>|
|decalin|✓<br>|✓<br>|✓||✓<br>|
|cis-decalin|✓|✓|||✓|
|n-decane / decane|✓|✓|✓||✓|
|dibromomethane|✓|✓|||✓|
|dibutylether<br>|✓<br>|✓<br>|✓<br>||✓<br>|
|o-dichlorobenzene / odichlorobenzene|✓|✓|✓||✓|
|e-1,2-dichloroethene|✓|✓|||✓|
|z-1,2-dichloroethene|✓|✓|||✓|
|dichloromethane / ch2cl2 / dcm<br>|✓<br>|✓<br>|✓<br>|✓<br>|✓<br>|
|diethyl ether / diethylether|✓|✓|✓|✓|✓|
|diethyl sulfide|✓|✓|||✓|
|diethylamine|✓|✓|||✓|
|diiodomethane<br>|✓<br>|✓<br>|||✓<br>|
|diisopropyl ether / diisopropylether|✓|✓|✓||✓|
|cis-1,2-dimethylcyclohexane|✓|✓|||✓|
|dimethyl disulfide|✓|✓|||✓|
|n,n-dimethylacetamide / dimethylac-|✓|✓|✓||✓|
|etamide||||||
|n,n-dimethylformamide / dimethylfor-|✓|✓|✓|✓|✓|
|mamide / dmf||||||
|dimethylsulfoxide / dmso|✓|✓|✓|✓|✓|
|diphenylether|✓|✓|✓||✓|
|dipropylamine|✓|✓|||✓|
|n-dodecane / dodecane|✓|✓|✓||✓|
|ethanethiol|✓|✓|||✓|
|ethanol|✓|✓|✓|✓|✓|
|ethyl acetate / ethylacetate / ethanoate|✓|✓|✓|✓|✓|
|ethyl methanoate|✓|✓|||✓|
|ethyl phenyl ether / ethoxybenzene|✓|✓|✓||✓|
|<br>ethylbenzene|✓|✓|✓||✓|

continues on next page 

Table 2.91 – continued from previous page 

|Solvent|CPCM|SMD|COSMO-RS|ALPB|MOIST|
|---|---|---|---|---|---|
|fluorobenzene|✓|✓|✓||✓|
|formamide|✓|✓|||✓|
|formic acid|✓|✓|||✓|
|furan / furane|||✓|✓|✓|
|n-heptane / heptane<br>|✓<br>|✓<br>|✓<br>||✓<br>|
|n-hexadecane / hexadecane<br>|✓<br>|✓<br>|✓<br>|✓<br>|✓<br>|
|n-hexane / hexane|✓|✓|✓|✓|✓|
|hexanoic acid|✓|✓|||✓|
|iodobenzene<br>|✓<br>|✓<br>|✓||✓<br>|
|iodoethane<br>|✓<br>|✓<br>|||✓<br>|
|iodomethane|✓|✓|||✓|
|isopropylbenzene|✓|✓|✓||✓|
|p-isopropyltoluene / isopropyltoluene<br>|✓<br>|✓<br>|||✓<br>|
|mesitylene<br>|✓<br>|✓<br>|✓<br>||✓<br>|
|methanol|✓|✓|✓|✓|✓|
|methyl benzoate|✓|✓|||✓|
|methyl butanoate<br>|✓<br>|✓<br>|||✓<br>|
|methyl ethanoate<br>|✓<br>|✓<br>|||✓<br>|
|methyl methanoate|✓|✓|||✓|
|methyl propanoate|✓|✓|||✓|
|n-methylaniline|✓|✓|||✓|
|methylcyclohexane<br>|✓<br>|✓<br>|||✓<br>|
|n-methylformamide / methylformamide|✓|✓|✓||✓|
|nitrobenzene / phno2|✓|✓|✓||✓|
|nitroethane|✓|✓|✓||✓|
|nitromethane / meno2<br>|✓<br>|✓<br>|✓|✓|✓<br>|
|o-nitrotoluene / onitrotoluene|✓|✓|||✓|
|n-nonane / nonane|✓|✓|✓||✓|
|n-octane / octane|✓|✓|✓||✓|
|n-pentadecane / pentadecane|✓|✓|✓||✓|
|octanol(wet) / wetoctanol / woctanol<br>||||✓|✓<br>|
|pentanal|✓|✓|||✓|
|n-pentane / pentane|✓|✓|✓||✓|
|pentanoic acid|✓|✓|||✓|
|pentyl ethanoate<br>|✓<br>|✓<br>|||✓<br>|
|pentylamine<br>ll|✓|✓|||✓|
|perfluorobenzene / hexafluorobenzene|✓|✓|✓||✓|
|phenol|✓||✓|✓|✓|
|propanal<br>|✓<br>|✓<br>|||✓<br>|
|propanoic acid|✓<br>|✓<br>|||✓|
|propanonitrile|✓|✓||||
|propyl ethanoate|✓|✓|||✓|
|propylamine|✓|✓|||✓|
|pyridine|✓|✓|✓||✓|
|tetrachloroethene / c2cl4|✓|✓|✓||✓|
|tetrahydrofuran / thf|✓|✓|✓|✓|✓|
|tetrahydrothiophene-s,s-dioxide / tetrahy-|✓|✓|||✓|
|drothiophenedioxide / sulfolane||||||
|tetralin|✓|✓|✓||✓|
|thiophene|✓|✓|||✓|
|thiophenol|✓|✓|||✓|
|toluene|✓|✓|✓|✓|✓|
|trans-decalin|✓|✓|||✓|
|tributylphosphate|✓|✓|✓||✓|
|trichloroethene|✓|✓|||✓|

continues on next page 

Table 2.91 – continued from previous page 

|Solvent|CPCM|SMD|COSMO-RS|ALPB|MOIST|
|---|---|---|---|---|---|
|triethylamine|✓|✓|✓||✓|
|n-undecane / undecane|✓|✓|✓||✓|
|water / h2o|✓|✓|✓|✓|✓|
|xylene|✓|✓|||✓|
|m-xylene|✓|✓|||✓|
|o-xylene|✓|✓|||✓|
|p-xylene|✓|✓|||✓|

## **2.14.2 ORCA Native Solvation** 

C-PCM and SMD are natively implemented in ORCA. With these models, various types of calculations can be performed using a polarizable continuum with a realistic van der Waals cavity as summarized below: 

- Energies of molecules in solution with a finite dielectric constant _ε_ at the HF and DFT level, as well as for post-HF methods. 

- Optimization of molecular structures in solution using HF or any DFT method with analytic gradients. 

- Calculation of vibrational frequencies using the analytic Hessian for HF or any DFT method, provided that the same calculation is available in vacuum. 

- Calculation of solvent effects on response properties like polarizabilities through coupled-perturbed SCF theory. For magnetic response properties, such as the g-tensor, the C-PCM response vanishes. 

- Calculations of solvent shifts on transition energies using the time-dependent DFT or CIS method. The refractive index of the solvent needs to be provided in addition to the dielectric constant. 

- First order perturbation estimate of solvent effects on state and transition energies in multireference perturbation and configuration-interaction calculations. 

The native implementation and its usage are described in Sections _The Conductor-like Polarizable Continuum Model (C-PCM)_ , _The SMD Solvation Model_ , _Dynamic Radii Adjustment for Continuum Solvation (DRACO)_ , _OpenCOSMO-RS_ , and _Implicit Solvation in Coupled-Cluster Methods_ . The solvation models of xTB are described in Section _Extended Tight-Binding: GFN0-xTB, GFN1-xTB, GFN2-xTB_ , and the use of implicit solvation in multiscale calculations in Section _ONIOM Methods: General Overview_ . 

### **The Conductor-like Polarizable Continuum Model (C-PCM)** 

The conductor-like polarizable continuum model (C-PCM) is an implementation of the conductor-like apparent surface charge methods. In these models the solute is placed in a cavity of roughly molecular shape. The solvent reaction field is described by apparent polarization charges on the cavity surface, which are in turn determined by the solute. These charges can be treated as punctual (point charges) or be modelled as spherical Gaussians [155]. The cavity in ORCA is constructed differently depending on how the charges are treated. In the case of using point charges, the cavity is generated through the GEPOL[156, 157, 158] algorithm, either as solvent-excluding surface (SES), or solvent-accessible surface (SAS). When Gaussian charges are considered, the user can choose between a scaled vdW surface or the GEPOL SES, and the charge positions are determined following a Lebedev quadrature approach. This scheme is known as Gaussian Charge Scheme[141] and more details on how to use it are given in Section _Use of the Gaussian Charge Scheme_ . 

Within C-PCM the molecular Hamiltonian of the isolated system is perturbed by the solvent: 

<!-- Start of picture text -->
H ˆ = H ˆ 0 + V ˆ<br><!-- End of picture text -->

where _H_<sup>ˆ0</sup> is the Hamiltonian of the isolated molecule, whereas _V_<sup>ˆ</sup> describes the solute – solvent interactions. The SCF procedure leads to the variational minimization of the free energy of the solute, _G_ : 

<!-- Start of picture text -->
G  = �Ψ ��� H ˆ 0��� Ψ� + 1 2 �Ψ ��� V ˆ ��� Ψ�<br><!-- End of picture text -->

Using the conductor-like boundary condition the electrostatic potential can be determined by 

<!-- Start of picture text -->
Nq<br>V  ( ⃗r ) + � Vqi ( ⃗r ) = 0<br>i<br><!-- End of picture text -->

where _V_ and _Vqi_ are the electrostatic potential due to the solute and to the polarization charges, _⃗r_ is a point on the cavity surface, and _Nq_ is the total number of solvation charges. The vector of polarization charge can then be determined by 

<!-- Start of picture text -->
AQ  =  − V (2.75)<br><!-- End of picture text -->

where the vector **V** contains the electrostatic potential due to the solute at the position of the charges. The elements of the matrix **A** have a different functional form depending on how the charges are treated. If we use point charges: 

<!-- Start of picture text -->
4 π<br>Aii = 1 . 07<br>� Si<br>Aij = 1 (2.76)<br>rij<br><!-- End of picture text -->

in which _Si_ is the area of the surface element _i_ , and _rij_ = _|⃗ri −⃗rj|_ . When Gaussian charges are considered: 

<!-- Start of picture text -->
Aii = ζi � 2/ π<br>Fi<br>Aij = erf ( ζijrij )<br>rij<br><!-- End of picture text -->

Here, _ζi_ is the exponent of the Gaussian charge _i_ ( _i_ belongs to sphere _I_ ). This quantity is calculated as _ζi_ = _ζ_ /( _RI_<sup>_~~√~~_</sup> _<u>wi</u>_ <u>), where</u> _RI_ is the radius of sphere _I_ , _wi_ is the weight of the Lebedev point _i_ , and _ζ_ is a width parameter optimized for each particular Lebedev grid [155]. On the other hand, _ζij_ = _ζiζj_ / ~~�~~ _ζi_<sup>2+</sup><sup>_ζ_</sup> _j_<sup>2.Thefunction</sup> _Fi_ , known as switching function, measures the contribution of the Gaussian charge _i_ to the solvation energy. This function is calculated as 

<!-- Start of picture text -->
atoms<br>Fi = � g ( ⃗ri,⃗RJ )<br>J,i∈ / J<br><!-- End of picture text -->

where _g_ ( _⃗ri,⃗RJ_ ) is the elementary switching function. In ORCA we use the improved Switching/Gaussian (ISWIG) function for _g_ ( _⃗ri,⃗RJ_ ) proposed in ref. [152]: 

<!-- Start of picture text -->
g ( ⃗ri,⃗RJ ) = 1  − 1<br>2 { erf [ ζi  ( RJ − riJ )] + erf [ ζi  ( RJ +  riJ )] }<br><!-- End of picture text -->

If _g_ ( _⃗ri,⃗RJ_ ) _<_ 10<sup>_−_7</sup> the value of _g_ is set equal to 0. 

If we consider a solvent with a dielectric constant _ε_ , eq. (2.75) reads as 

<!-- Start of picture text -->
AQ  =  −f ( ε ) V (2.77)<br><!-- End of picture text -->

where _f_ ( _ε_ ) = ( _ε −_ 1)/( _ε_ + _x_ ) is a scaling function, and _x_ is in the range 0-2. In C-PCM _x_ is equal to 0. The C-PCM model can be used via 

! CPCM(solvent) 

where solvent is one of the available solvents in Table 2.91 

The parameters related to each implicit solvation method, as well as to the solvents can be more accurately defined using the %cpcm block input. A complete list of the available options are described in _Complete Keyword List for the %cpcm Block_ . 

The type of cavites surrounding the solute and how the solvation charges are treated in ORCA is explained in subsections _Use of the Gaussian Charge Scheme_ , and _Use of the Point Charge Scheme_ . ORCA supports two types of solvation 

charge schemes: (i) the point charge scheme, (ii) the Gaussian charge scheme. The default solvation scheme from ORCA 5.0 on is the Gaussian charge scheme with a vdW-type cavity (surfacetype vdw_gaussian). Older ORCA versions considered surfacetype gepol_ses and the point charge scheme as defaults. So, if one wants to reproduce the results obtained with ORCA versions older than ORCA 5.0, please use the tag surfacetype gepol_ses in the %cpcm block. Smooth molecular surfaces without crevices, such as the SvdW-DROP cavity, and cavities that follow the electron density are available through MOIST (Section _Cavities_ ). 

The different charge schemes are described in the subsections _Use of the Gaussian Charge Scheme_ , and _Use of the Point Charge Scheme_ . The availability of the analytical gradient and Hessian for the different combinations of charge scheme and surface is shown in Table Table 2.89. 

**Note 1:** If the user wants to turn off the C-PCM, one has to write the following tag in the simple input: 

! NOCPCM 

This is needed, for instance, in the context of concatenated calculations using the $new_job feature, where the previous calculation involved solvation, but one wants to turn it off for the next one. ! NOCPCM switches off only the native C-PCM: if an earlier job used MOIST, MOIST stays on, and ! NOMOIST is needed as well (see Section _MOIST in Multi-Step Jobs_ ). 

**Note 2:** As stated above, the default for C-PCM in ORCA is the Gaussian charge scheme with a vdW-type cavity. The implementation is done following ref. [141]. Hence, if C-PCM is used in ORCA calculations, one must cite this paper together with ref. [140]. Ref. [141] must also be cited if SMD, or openCOSMO-RS are requested, since these type of calculations rely on C-PCM. 

### **Use of the Gaussian Charge Scheme** 

The Gaussian charge scheme avoids the Coulomb singularity present in conventional point charge surface element models. This approach, when applied together with a switching function, results in a smooth solvation potential and, more importantly, on smooth derivatives of this quantity with respect to external perturbations. Then, it is highly recommended to adopt this approach within the C-PCM. The Gaussian charge scheme can be used with two types of solute cavity surfaces: (1) a scaled vdW surface, (2) a solvent-excluded surface (SES). To assign the radii for the different atoms we follow the scheme proposed in ref. [152]. That is, we use Bondi radii [159] for all elements, except for hydrogen where we adopt 1.1 Å. For 16 of the main-group elements in the periodic table, where Bondi’s radii are not defined, we adopt the radii proposed in ref. [160] by Mantina et al. This is the case for elements: Be, B, Al, Ca, Ge, Rb, Sr, Sb, Cs, Ba, Bi, Po, At, Rn, Fr, Ra. For the elements that are not covered neither by Bondi nor by Mantina, we consider a radius of 2 Å. 

### • **Scaled vdW cavity** 

The Gaussian charge scheme with a scaled vdW-type cavity is now the default in ORCA, so one just needs to add the C-PCM tag in the %cpcm block in the input file. That would correspond to (although the user does not need to write that, as it is internally processed by ORCA): 

%cpcm surfacetype vdw_gaussian end 

In this case, the radius _RI_ of atom _I_ for the scaled vdW cavity is calculated as 

<!-- Start of picture text -->
RI =  fscalRI vdW<br><!-- End of picture text -->

where _RI_<sup>vdW</sup> is the vdW radius of atom _I_ and _fscal_ is a scaling factor. This parameter is by default equal to 1.2, as suggested in ref. [152]. However, the user can modify its value through the scale_gauss tag in the %cpcm block in the input file. The number of C-PCM charges per atom is such that we have an approximate density of 5.0 charges/Å<sup>2</sup> on the surface of the cavity. This number corresponds approximately to 110 points on a hydrogen atom (110/(4 _π ×_ 1 _._ 32<sup>2</sup> ) _≈_ 5 _._ 0Å<sup>_−_2</sup> ). ORCA will choose then different levels of discretization (Lebedev grids) depending on the radii of the atoms. This scheme is called isodensity scheme. The threshold for the number of charges per unit of area on hydrogens and non-hydrogen atoms can be specified by the user via thresh_h and thresh_noth, respectively. Alternatively, the user can request a fixed number of Lebedev points per sphere in the cavity (independent of the radius of the sphere). This can be done via the num_leb tag. This parameter can adopt 

the following values: 50, 110, 194, 302, 434, 590, 770, 974, and 1202. ORCA versions older than ORCA 6.0 use this last scheme. 

The analytical gradient, as well as the analytical Hessian are available for this solvation method. 

- **Solvent-excluded surface** 

The GEPOL-generated SES can be used together with the Gaussian charge scheme. In this case, the Gaussian charges are not only placed on the surface of the atomic spheres but also on the surface of the new spheres generated through the GEPOL algorithm. To use this approach we should modify the ORCA input file as follows 

%cpcm surfacetype gepol_ses_gaussian end 

The SES is in general recommended when the solute is explicitly solvated by few solvation layers. In this case, the additional GEPOL spheres prevent the solvent to fill the space between explicit solvent molecules or between those molecules and the solute. The radius of the solvent sphere that rolls over the solute vdW-type surface to generate the SES is controlled by the keyword rsolv. This radius has a default value of 1.30 Å, but the user can change it by specifying another value for rsolv in the %cpcm block. The minimum radius for an added GEPOL sphere is controlled by rmin. 

Neither the analytical gradient nor the analytical Hessian are available for this strategy. They should be computed numerically. Due to the interdependency between GEPOL spheres and the atoms present in our system, the analytical gradient computed using the SES does not converge as smooth as compared to that using the vdW-type cavity (see ref. [141]) and can lead to wrong minima. The Hessian is affected in the same way. Then, ORCA 6.0 does not support anymore the analytical gradient/Hessian for such surface to prevent inaccurate results. 

### **Use of the Point Charge Scheme** 

Within this scheme, the solvation charges are treated as punctual and no switching function is used to accept/discard charges in the intersection between the spheres that form the solute cavity. These two facts lead to a discontinuous potential energy surface (numerical instabilities in the SCF energy and its derivatives). Then, the point charge scheme is not recommended within the C-PCM. If the user still wants to use this charge scheme it can be used together with two different type of surfaces for the solute cavity: (1) the SES, and (2) the SAS. 

### • **Solvent-excluded surface** 

In the same way as for the Gaussian charge scheme with the SES, this surface is generated for the point charge scheme through the GEPOL algorithm. However, while for the case of surfacetype gepol_ses_gaussian, the surface is discretized using Lebedev-type grids, in the point charge scheme, the surface is divided in spherical triangles called “tesserae”. The level of tesselation is controlled by the tag ndiv. The radii used for the solute atoms in order to construct the GEPOL cavity are those optimized for the COSMO-RS model[161] for H, C, N, O, F, S, Cl, Br, and I, while for the rest of elements scaled Bondi radii are used. 

In order to use the point charge scheme with the SES, we should add the following tag in the %cpcm block: 

%cpcm surfacetype gepol_ses end 

### • **Solvent-accessible surface** 

Here, the surface of the solute cavity is generated by following the center of a sphere with radius rsolv (representing the solvent molecule) rolling over the surface of the vdW surface of the solute. The discretization of the resulting surface is done via tesserae, as done for the SES. In order to use the point charge scheme together with the SAS, one should add the following tag in the %cpcm block: 

%cpcm surfacetype gepol_sas end 

- **How to circumvent the numerical instabilities in the point charge scheme** 

Numerical instabilities are implicit in the point charge scheme due to the “punctual” nature of the charges and to the fact that no switching function is considered in the intersection between the spheres that form the solute cavity. At the same time, there is no way to predict, in advance if there will be discontinuities in the SCF energy and/or in its derivatives. However, if the user still wants to use this charge scheme, no matter with which type of surface (SES or SAS), there are two things that one can try to minimize the aforementioned problems: 

- **Change ndiv** : The parameter ndiv controls the number of triangles per sphere in the solute cavity. By changing the number of triangles, it also changes the number of triangles in the intersection between spheres and, then, this can solve those situations where two point charges get too close making the elements _Aij_ in eq (2.76) to diverge (and the solvation charges to suddenly have very large values). However, this strategy can be a solution for a particular case, but will never ensure that for the same system with another geometry the discontinuities in the SCF energy do not show (as it does not prevent point charges to be too close from each other). 

- **Increase pmin** : This parameter removes those charges that are at a distance lower than pmin from each other. The default value for pmin is of 0.1 a.u. ( _≈_ 0 _._ 0529 Å). Then, by incrasing pmin one removes all pairs of charges that are too close from each other in the intersection between the spheres. **Note:** Be careful when increasing pmin. Although this prevents sudden jumps in the SCF energy, it can lead to “biasing” the solute-solvent interaction, as one is removing a significant number of charges that represent the effect of the solvent. 

### **Calculation of the free energy of solvation within the C-PCM** 

The solvation free energy, ∆ _Gsolv_ , is defined as the free energy of transfer of a solute from the gas phase to the condensed phase. This quantity can be written as (see eq 27 in ref. [141]) 

<!-- Start of picture text -->
∆ Gsolv =  Esolv ( ⃗Rl,⃗Rv ) + ∆ Gel  + ∆ Gcav  + ∆ Gdisp (2.78)<br><!-- End of picture text -->

The first term, _Esolv_ ( _⃗Rv,⃗Rl_ ), corresponds to the difference between the liquid-phase expectation value of the gasphase Hamiltonian, _E_ ( _⃗Rl_ ), and the gas-phase potential energy surface _E_ ( _⃗Rv_ ) 

<!-- Start of picture text -->
Esolv ( ⃗Rv,⃗Rl ) =  E ( ⃗Rl )  − E ( ⃗Rv )<br><!-- End of picture text -->

The second term in eq (2.78) accounts for the electronic-polarization contribution to ∆ _Gsolv_ and is calculated from the charges spread over the surface of the solute cavity (vdW-type or the SES). Finally, ∆ _Gcav_ is the cavitation energy, that is, the reversible work required to create a cavity inside the bulk of the solvent in order to accommodate the solute, while ∆ _Gdisp_ accounts for the changes in the dispersion energy occuring when solvating the solute. The sum of these last two terms correspond to the non-electrostatic contribution, ∆ _Gnel_ , to ∆ _Gsolv_ 

<!-- Start of picture text -->
∆ Gnel = ∆ Gcav  + ∆ Gdisp<br><!-- End of picture text -->

In ORCA, if a system is solvated within the C-PCM (defining !CPCM(solvent name) in the input file, within either the point charge scheme or the Gaussian charge scheme) there is no “non-electrostatic solvation contribution” neither to the SCF energy, nor to its derivatives. In order to have a rough idea of the value of ∆ _Gnel_ , one can estimate this quantity through empirical equations available in the literature obtained from experimental data. For instance, ∆ _Gnel_ can be estimated from the free energy of hydration for linear-chain alkanes[162] 

<!-- Start of picture text -->
∆ G nel = 1 . 321 + 0 . 0067639  ×  SASA (2.79)<br><!-- End of picture text -->

where SASA is the solvent-accessible surface area. However, although eq (2.79) may give a good estimation of ∆ _Gnel_ for organic molecules in water, it is a bad approximation for non-electrostatic solvation effects when considering solvents different than water (as well as for many solutes in water). There are two alternatives to this approximation that one can adopt in order to include non-electrostatic solvation effects in ORCA calculations: 

1. The use of the SMD model in combination with the C-PCM (see section _The SMD Solvation Model_ ). This is the most adopted strategy within the QM community. 

2. The use of Gaussian charges to compute the electrostatic contribution to ∆ _Gsolv_ together with an equation for ∆ _G_ nel calculated from the contribution of the solute atoms to the SASA.[141] 

Focusing on the second strategy, the cavitation energy, ∆ _Gcav_ is calculated through the equation proposed by Pierotti and Claverie.[163, 164] In this case, ∆ _Gcav_ is expanded in powers of the ratio **R** between the radius of the solute sphere _RI_ and that of the solvent spheres _RS_ . Then, the cavitation energy for the solute sphere centered at atom _I_ reads as, 

<!-- Start of picture text -->
3 y y yP 3<br>∆ Gcav,I =  − ln(1  − y ) + R  + R 2  + R<br>� 1  − 3 y y � � 1  − y + 2 9 � 1  − y �2 � ρSkBT<br><!-- End of picture text -->

with _y_ = 8 _πρSRS_<sup>3/6, being</sup><sup>_ρS_the density of the solvent,</sup> **R** = _RI_ / _RS_ , _T_ the temperature and _P_ the pressure. If we consider the solvent-accessible surface (SAS), then, the total ∆ _Gcav_ is the sum of the ∆ _Gcav,I_ weighted by a factor that depends on the exposed SASA _I_ of sphere _I_ 

<!-- Start of picture text -->
N sph Nel<br>SASA I SASA i<br>∆ Gcav = � i =1 4 πRI 2 ∆ Gcav,I = � i =1 4 πRI 2 ∆ Gcav,i (2.80)<br><!-- End of picture text -->

Here, the summation over the total number of spheres ( _N_ sph) that conform the SAS is replaced by a summation over the total number of surface elements ( _N_ el) in which the SAS is divided into. 

With respect to ∆ _Gdisp_ , this quantity is assumed to depend linearly on the contribution of each surface element to the SASA 

<!-- Start of picture text -->
N el<br>∆ Gdisp = � σI SASA i (2.81)<br>i =1<br><!-- End of picture text -->

Here, the factor _σI_ is the atomic surface tension of the sphere _I_ to which the surface element _i_ belongs to. 

This strategy, that considers eqs (2.80) and (2.81) to compute ∆ _Gnel_ assumes the use of Gaussian charges for the calculation of ∆ _Gel_ in eq (2.78). When a vdW-type cavity is used to account for electrostatic solvation effects, then the solvation approach is called GVDW_nel, while when a SES-type cavity is used we refer to the solvation approach as GSES_nel (“G” for Gaussian charges and “nel” because of the inclusion of non-electrostatic solvation effects). Details on the GVDW_nel and GSES_nel models can be found in ref. [141]. 

The GVDW_nel and GSES_nel models have been parametrized for solutes containing H, C, N and O atoms in the following solvents: benzene, chloroform, cyclohexane, octanol, toluene and water. The parameters for the _σI_ atomic surface tensions in eq (2.81) together with the radius of the solvent molecules _RS_ used to generate the SAS are provided in ref. [141]. The use of the GVDW_nel and GSES_nel is controlled by the string cds_cpcm to add in the %cpcm block. This flag should be equal to 2 within these two models (by default, when we use C-PCM together with the Gaussian Charge Scheme without non-electrostatic solvation effects, cds_cpcm is equal to 0). In order to calculate ∆ _Gsolv_ for the GVDW_nel scheme one has to do the following steps: 

1. Optimize the geometry of the solute (anisole in this case) in vacuum. For a DFT calculation at the B3LYP/def2TZVP level of theory (with RIJCOSX), our input file would read like: 

   - ! B3LYP def2-TZVP D3BJ tightopt 

%maxcore 4000 * xyz 0 1 C 0.66588156410505 1.19833878437922 -0.02647672759883 C 1.95470174000504 0.69483871574862 -0.01927812843331 C 2.17893173780041 -0.68097630146538 0.00933914777704 C 1.09270919891774 -1.54252176637089 0.03141990372830 C -0.21073409652496 -1.05179390481975 0.02471602253843 C -0.42517201252444 0.32533458015547 -0.00499572635290 H 0.47565631823749 2.26336213776820 -0.05012843684387 H 2.79210971512409 1.38085300778245 -0.03749594945361 H 3.18771596563920 -1.07149825338966 0.01433233618265 H 1.25061585302875 -2.61357041387417 0.05495238973649 H -1.03877793934640 -1.74453554370491 0.04346162651229 O -1.65366310927299 0.90979347913477 -0.01693978807213 C -2.79791686738707 0.07370821312998 0.01117694976431 

H -2.83142307710305 -0.58944196707467 -0.85867919998175 H -3.65619850989594 0.74176224021803 -0.00958531946332 H -2.82883648080292 -0.53125300761732 0.92288089996024 * 

2. Use the resulting structure (anisole.xyz) as input structure for the subsequent geometry optimization in solution. In this case, we consider water as the solvent. The input file looks like: 

! B3LYP def2-TZVP D3BJ tightopt CPCM(Water) 

%cpcm cds_cpcm 2 end %maxcore 4000 * xyzfile 0 1 anisole.xyz 

3. Search for the FINAL SINGLE POINT ENERGY in the output file for the solvated system (we call it _Es_ ): 

-------------------------------------------FINAL SINGLE POINT ENERGY -346.723542928703 -------------------------------------------- 

4. Search for the FINAL SINGLE POINT ENERGY in the output file for the system in vacuum (we call it _E_ 0): 

-------------------------------------------FINAL SINGLE POINT ENERGY -346.719657761697 

5. Calculate ∆ _Gsolv_ = _Es − E_ 0 = _−_ 0 _._ 003885 a.u. If we convert it to kcal/mol and round it to two decimal digits, we have ∆ _Gsolv_ = _−_ 2 _._ 44 kcal/mol. This quantity is in very good agreement with its experimental counterpart (-2.45 kcal/mol[142]). 

6. In case the user is interested in the value of ∆ _Gnel_ , this quantity is printed in the CPCM Solvation Model Properties block: 

CPCM Solvation Model Properties: Surface-charge : -0.02580688416088 Corrected charge : 0.00000000000000 Outlying charge corr. : 0.00005046206545 Eh 0.00137 eV Free-energy (cav+disp) : 0.00272597402638 Eh 0.07418 eV 

Here, ∆ _Gnel_ corresponds to Free-energy (cav+disp) and is calculated through eqs (2.80) and (2.81). The term called Surface-charge corresponds to the solute net charge that lies outside the C-PCM cavity. It is basically the sum of the C-PCM charges (without the scaling by _f_ ( _ε_ )). The effect of this excess of charge on the energy and the C-PCM charges themselves can be corrected by the so-called outlying charge correction. In ORCA, this correction is calculated through a Lagrangian-based algorithm,[165] but only printed for information purposes. That is, the outlying charge effect is neither added to the SCF energy nor to its derivatives. In any case, the corrected total charge is printed in Corrected charge, while the correction term for the energy is printed in Outlying charge corr.. To further help the user, ORCA also prints a file with extension .cpcm_corr, where the corrected C-PCM charges are provided. 

If we want to use, instead, the GSES_nel model, one just needs to add surfacetype gepol_ses_gaussian in the %cpcm block. 

**Note:** The analytical Hessian is not available for the GVDW_nel and GSES_nel models as the second derivative of ∆ _Gnel_ with respect to nuclear displacements is not implemented. 

### **Options for Computing the CPCM terms** 

In CPCM calculations, there are three major steps. The first step is the calculation of the electrostatic potential created by the quantum object on the surface grid. This step is characterized by: 

<!-- Start of picture text -->
ZA<br>V ( r g ) = � � Pµν<br>A | R A − r g| − µν � µ| r (  − r ) ν r ( g r | ) d r<br>ZA<br>=<br>� � Pµν  ( µν|g )<br>A | R A − r g| − µν<br><!-- End of picture text -->

The first sum is over atomic nuclei, the second over basis functions. The second step in the calculation consists of converting the surface potential into surface screening charges **q** . We are not writing it out here, since this step is slightly different for each variant of CPCM. In a nutshell, it involves solving a linear equation system of the dimension of the number of surface segments which is usually done by Cholesky decomposition. 

The third, step is to sum the interaction of the surface charges with the quantum electrons into the Fock matrix. This step is given by: 

<!-- Start of picture text -->
Fµν ( CP CM ) =  − � qq<br>� µ| r ( r  − )  ν r g ( r | ) d r<br>g<br>=  − � qq  ( µν|g )<br>g<br><!-- End of picture text -->

Here the sum is over surface segments with surface screening charges _qg_ . 

The time consuming step in these calculations is the calculation of the three-center electrostatic integrals ( _µν|g_ ). By default, these integrals are calculated using efficient analytic integration provided by SHARK. However, there are the following alternatives available: 

- 1) The integrals can be evaluated by numeric integration 

- 2) The potential and Fock matrix contributions can be evaluated using the RI density and the RI approximation respectively 

- 3) The potential and Fock matrix elements can be evaluated using multipole approximations to the integrals. 

These options are triggered by: 

%cpcm UseAnalyticOnRebuild true # if true, full Fock matrix builds # are done with analytic integrals # (strongly recommended) Vopt v_analytic # = v_multipole # = v_RI # = v_numeric Fopt f_analytic # = f_multipole # = f_RI # = f_numeric 

### ℹ **Note** 

- Our experience indicates that analytic integration is still the safest and most accurate options. 

- Analytic integration will win out over numerical integration or multipole approximations 

- Some savings can be realized with the RI approximation, but it may also introduce non-negligible errors. 

### **The Conductor-like Screening Solvation Model (COSMO)** 

ℹ **Note** 

The COSMO solvation model has been removed from ORCA v4.0.0 !!! 

_Please use the C-PCM solvation model in combination with the COSMO epsilon function if required!_ As a short form to use the C-PCM model with the COSMO epsilon function, you can specify the solvent via !CPCMC(solvent). 

### **The SMD Solvation Model** 

The SMD solvation model has been proposed by the Cramer and Truhlar groups,[142] and is based on the quantum mechanical charge density of a solute molecule interacting with a continuum description of the solvent. In the model the full solute electron density is used without defining partial atomic charges and the solvent is not represented explicitly but rather as a dielectric medium with the surface tension at the solute–solvent boundary. SMD is a universal solvation model, in the sense that it is applicable to any charged or uncharged solute in any solvent or liquid medium for which a few key descriptors are known. In particular, these descriptors are the dielectric constant, refractive index, bulk surface tension, and acidity and basicity parameters. Neglecting the concentration contribution, the model separates the observable solvation free energy into two main components, 

<!-- Start of picture text -->
∆ G S = ∆ G ENP + ∆ G CDS . (2.82)<br><!-- End of picture text -->

In ORCA, the first component is the bulk electrostatic contribution arising from a self-consistent reaction field treatment that involves the electrostatic interaction using the Conductor-like Polarizable Continuum Model (C-PCM). However, the radii are set to “intrinsic atomic Coulomb radii”. The second component, called the cavity-dispersion solvent-structure (CDS) term, is the contribution resulting from short-range interactions between the solute and solvent molecules in the first solvation shell. This contribution is a sum of terms that are proportional (with geometrydependent proportionality constants called atomic surface tensions) to the solvent-accessible surface areas of the individual atoms of the solute. The CDS contribution to the free energy of solvation is given by 

<!-- Start of picture text -->
atoms atoms<br>∆ G CDS = � σkAk ( R , RZk +  rs ) +  σ [M] � Ak ( R , RZk +  rs ) ,<br>k k<br><!-- End of picture text -->

where _σk_ and _σ_<sup>[M]</sup> are the atomic surface tension of atom _k_ and the molecular surface tension, respectively, and _Ak_ is the solvent-accessible surface area (SASA). The SASA depends on the geometry **R** , the set _RZk_ of all atomic van der Waals radii, and the solvent radius _rs_ , which is added to each of the atomic van der Waals radii. In the program Bondi radii are used for CDS contribution. 

More details can be found in the original paper of Marenich et al. [142], which should be cited in publications using results of SMD calculations (together with ref. [141], describing the implementation of the C-PCM in ORCA, which is used by SMD). 

SMD can be employed in single point calculations and geometry optimizations, using single-determinant SCF (HF and DFT) and CASSCF methods. In post-SCF methods the result is corrected in the reference wave function. SMD is available in the native implementation only, not with MOIST. The SMD solvation model is invoked in the input file via 

! SMD(solvent) 

where solvent is one of the 179 solvents in the SMD library (see Table Table 2.91). Alternatively, one can request the SMD model via the %cpcm block by writing: 

%cpcm smd true # turn on SMD SMDsolvent "solvent" # specify the name of solvent from the list end 

Independently on the way the user invokes the SMD model, ORCA automatically sets a number of default SMD parameters for the chosen solvent. If required, the user can also manually specify the solvent descriptors used in an SMD calculation in the %cpcm block. 

%cpcm soln # index of refraction at optical frequencies at 293 K soln25 # index of refraction at optical frequencies at 298 K sola # Abraham's hydrogen bond acidity solb # Abraham's hydrogen bond basicity solg # relative macroscopic surface tension solc # aromaticity, fraction of non-hydrogenic solvent atoms # that are aromatic carbon atoms solh # electronegative halogenicity, fraction of non-hydrogenic # solvent atoms that are F, Cl, or Br end 

Let’s consider the following input for a water molecule solvated by water, 

! B3LYP def2-SVP tightscf SMD(water) 

* xyz 0 1 O -0.00000018976103 0.00606010894837 0.00000000004527 H 0.76098169249695 -0.58891312953082 -0.00000000000022 H -0.76098151333900 -0.58891299029372 -0.00000000000022 * 

Before the SCF part starts, the program prints the SMD information. This part reads as: 

-------------------CPCM SOLVATION MODEL -------------------CPCM parameters: Epsilon ... 78.3550 Refrac ... 1.3328 Rsolv ... 1.3000 Surface type ... GAUSSIAN VDW Discretization scheme ... Constant charge density Threshold for H atoms ... 5.0000 (charges/Ang^2) Threshold for non-H atoms ... 5.0000 (charges/Ang^2) Epsilon function type ... CPCM Solvent: ... WATER SMD-CDS solvent descriptors: Soln ... 1.3328 Soln25 ... 1.3323 Sola ... 0.0000 Solb ... 0.0000 Solg ... 0.0000 Solc ... 0.0000 Solh ... 0.0000 Radii: Scheme ... Element-dependent radii Radius for O used is 2.8724 Bohr (= 1.5200 Ang.) Radius for H used is 2.2677 Bohr (= 1.2000 Ang.) Calculating surface ... done! ( 0.0s) Cavity surface points ... 244 Cavity Volume ... 130.0616 Cavity Surface-area ... 129.3354 Calculating surface distance matrix ... done! ( 0.0s) Performing Cholesky decomposition & store ... done! ( 0.0s) Overall time for CPCM initialization ... 0.0s 

After the SCF is converged, the SMD contribution to the total energy is printed (this term is labelled as “SMD CDS” term). 

***************************************************** * SUCCESS * 

* SCF CONVERGED AFTER 10 CYCLES * ***************************************************** Recomputing exchange energy using gridx3 ... done ( 0.056 sec) Old exchange energy : -1.791736873 Eh New exchange energy : -1.791694663 Eh Exchange energy change after final integration : 0.000042211 Eh Total energy after final integration : -76.335230273 Eh SMD CDS free energy correction energy : 1.44927 Kcal/mol Total Energy after SMD CDS correction = -76.332920707 Eh **** ENERGY FILE WAS UPDATED (water.en.tmp) **** ---------------TOTAL SCF ENERGY ---------------Total Energy : -76.33292070695327 Eh -2077.12437 eV Components: Nuclear Repulsion : 9.11286213981824 Eh 247.97359 eV Electronic Energy : -85.43200537714571 Eh -2324.72305 eV One Electron Energy: -123.06209110061025 Eh -3348.68974 eV Two Electron Energy: 37.63008572346453 Eh 1023.96669 eV CPCM Dielectric : -0.01612924659271 Eh -0.43890 eV SMD CDS (Gcds) : 0.00230956608299 Eh 0.06285 eV 

In ORCA, the user can also request the SMD18 model,[166] which involves refined radii for Bromine and Iodine (the radii adopted for the construction of the cavity used in the C-PCM part). The SMD18 model is shown to accurately describe Halogen-bonding interactions in solution. It is requested via the SMD18 tag in the simple input: 

! SMD(solvent) SMD18 

or via the %cpcm block: 

%cpcm SMD18 true # default = false end 

### **Notes:** 

- If one is interested in the calculation of free energies of solvation using the SMD model, one just needs to compute ∆ _G_ S according to eq (2.82). However, here one should take into account that the SMD model considers the same concentration (1 mol/L) in both the gaseous and solution phases. Then, if a gas-phase standard state of 1 atm is considered, and we want to compare the calculated ∆ _G_ S with its experimental counterpart, a concentration term equal to 1.89 kcal/mol has to be added to the calculated ∆ _G_ S. 

### **Dynamic Radii Adjustment for Continuum Solvation (DRACO)** 

The DRACO scheme is an approach that improves the performance of implicit solvation models, in particular the accuracy of the calculated solvation free energies.[167] It is based on a dynamic scaling of the original static radii used to describe the atoms/spheres that define the cavity of the solute. 

In this approach, the original radii _ri_ of an atom _i_ is scaled according to 

<!-- Start of picture text -->
ri scale =  fi scale ri (2.83)<br><!-- End of picture text -->

with the scaling factor _fi_ scale determined from 

<!-- Start of picture text -->
fi scale = erf( aZ ( q eff ,i − bZ )) + 1 (2.84)<br><!-- End of picture text -->

Here, _q_ eff _,i_ corresponds to the effective partial charge and is defined as 

<!-- Start of picture text -->
q eff ,i =  qi  +  kZqi CN i (2.85)<br><!-- End of picture text -->

where _qi_ is the atomic partial charge. The parameters _aZ_ , _bZ_ and _kZ_ are element-specific parameters, and CN _i_ is the fractional coordination number. 

For oxygen atoms, the _fi_ scale is corrected via a term that depends on the Abraham’s hydrogen bond acidity ( _α_ ): 

<!-- Start of picture text -->
fi O scale =  fi scale +  c O(0 . 43  − α ) (2.86)<br><!-- End of picture text -->

with _c_ O a parameter that is different for pure C-PCM or SMD. The correction in eq (2.86) is only applied for solvents with _α <_ 0 _._ 43. 

DRACO is parametrized for C-PCM and SMD for the following solvents: acetonitrile, DMSO, methanol, and water. The element-specific parameters in eqs (2.84),(2.85), and (2.86) are available in https://github.com/grimme-lab/ DRACO. 

The use of DRACO with C-PCM or SMD is triggered via the following tags in the simple input: 

! CPCM(solvent) DRACO 

or 

! SMD(solvent) DRACO 

Alternatively, it can also be requested in the %cpcm block: 

%cpcm DRACO true end 

In ORCA, the default scheme to calculate the partial charges in eq (2.85) is the electronegativity-equilibration (EEQ) charge model (D4 case),[168]. However, one can also request the Charge Extended Hückel (CEH) model.[169] The charge scheme within DRACO is controlled by the following tag in the %cpcm block: 

%cpcm draco_charges ceh # default = eeq end 

If CEH charges are requested, ORCA needs to run an XTB calculation to generate them. Here, one should have at least the version 6.7.1 of XTB (older versions will not generate the CEH charges, see section _Program Components_ ). Regarding the fractional coordination number in eq (2.85), it is calculated as described in GFN2-XTB calculations.[170] 

DRACO can be used in single-point energy calculations (with both CEH and EEQ charges) and in geometry optimizations (with the EEQ charges)[143]. The DRACO contributions to the analytical Hessian are not yet implemented. In this case, the user should request numfreq. DRACO is available in the native implementation only, not with MOIST. 

Notice that calculations where DRACO is requested involve a discretization scheme of the surface of the cavity based on a constant number of charges per sphere. The default is 194 Lebedev points. This contrast with the scheme used for C-PCM/SMD calculations without DRACO, where the default is the isodensity scheme, as discussed in Section _Use of the Gaussian Charge Scheme_ . This choice is needed, specially for geometry optimizations. For DRACO, the radii of the spheres in the cavity changes in each optimization step. Then, if ORCA used by default the isodensity scheme for DRACO, the associated Lebedev grid per atom could change between two consecutive steps, leading to discontinuities in the total energy and its gradient. Nevertheless, the isodensity scheme can still be requested for calculations involving DRACO via the tag DRACOisodens in the %cpcm block: 

%cpcm dracoisodens true # default = false end 

### **OpenCOSMO-RS** 

ORCA is interfaced to openCOSMO-RS,[144, 145] an open source implementation of the COSMO-RS model.[146, 147] This model is widely used in both academia and industry to predict fluid phase thermodynamics. 

The main idea behind COSMO-RS is that the interaction between molecules in the liquid phase can de depicted as an ensemble of interacting surface segments. The properties on the surface segments are calculated via QM calculations of the solute and the solvent in a perfect conductor ( _ϵ_ = _∞_ ), and the interaction free energies between segments are functions of a set of descriptors. Among them, the most relevant one is the screening charge density ( _σ_ ). 

A complete description of the COSMO-RS model used in ORCA is provided in refs [144, 145], and the code is available in https://github.com/TUHH-TVT. In particular, the parametrization for ORCA 6.0 is called openCOSMORS 24a. The corresponding the executable is shipped together with the ORCA 6.0 binaries and called openCOSMORS. ORCA will then call internally this executable whenever it is needed. 

COSMO-RS calculations within ORCA are a special type of calculation. By requesting COSMO-RS, ORCA runs a set of single-point-energy calculations for both the solute and the solvent and then calls the openCOSMO-RS executable, which expects an input geometry for the solute and the solvent and calculates the free energy of solvation of the solute in the solvent. A workflow of a calculation requesting COSMO-RS in ORCA is the following: 

1. Single-point-energy calculation of the solute in the gas-phase 

2. Single-point-energy calculation of the solute in a conductor ( _ϵ_ = _∞_ ) 

3. Single-point-energy calculation of the solvent in a conductor ( _ϵ_ = _∞_ ) 

4. Do COSMO-RS via the openCOSMO-RS executable and compute solvation properties 

Points 1 to 3 correspond to DFT calculations at the BP86/def2-TZVPD level. This is the level of theory used to parametrize COSMO-RS for ORCA 6.0. As it is shown later, the user can change the functional and basis set, but this is not recommended! 

Regarding calculations 2 and 3, to produce smooth _σ_ profiles, ORCA discards the surface segments with an area < 0.01 Å<sup>2</sup> . For these two calculations, the radii of several elements used to construct the cavity of solute and solvent are different than the defaults employed within non-COSMO-RS calculations (using C-PCM). This is due to the fact that the provided openCOSMO-RS binaries involve a special parametrization of COSMO-RS for ORCA 6.0, and this does not only affect the COSMO-RS parameters, but also the radii of several elements used in the C-PCM part. 

After point 4 is done, the free energy of solvation (∆ _G_ S) of the solute in the solvent is printed in the ORCA output file. In ORCA 6.0 the use of openCOSMO-RS is restricted to the calculation of ∆ _G_ S. 

### **How to Run a ORCA/COSMO-RS Calculation** 

ORCA/COSMO-RS calculations are controlled through the %cosmors block. These type of calculations require two input structures, one for the solute and one for the solvent. The solute coordinates are provided in the input file as done for any other type of calculation. However, regarding the structure for the solvent, there are two options: 

1. Retrieve the structure of the solvent from a database 

2. Provide the structure in a separate file 

To use strategy 1, we need to request the solvent via: 

COSMORS(Solvent) 

in the simple input or using the %cosmors block: 

%cosmors solvent "Solvent" end 

The list of internal solvents available in ORCA are shown in Table 2.91. For instance, for a water molecule solvated by acetonitrile, the input file looks like: 

!COSMORS(Acetonitrile) * xyz 0 1 O 0.00000006589375 0.00157184228646 0.00000000004493 H 0.77316868532439 -0.58666889665624 -0.00000000000005 H -0.77316876182122 -0.58666895650640 -0.00000000000005 * 

If the user wants to provide a structure for the solvent (strategy 2), then a separate file with extension **.cosmorsxyz** should be available. The name of this file (without extension) is controlled by the tag solventfilename in the %cosmors block. For instance, if we want to calculate the free energy of solvation of acetone in water, the ORCA input file would look like this: 

|%cosmors|||
|---|---|---|
|solventfilename "water"|||
|end|||
|* xyz 0 1|||
|H<br>1.99757808828569|0.25022586507917|0.72957579847856|
|C<br>1.44666788654273|0.06088176074125|-0.18975506731892|
|H<br>1.67115809398389|0.82690156694531|-0.93346420198265|
|H<br>1.76410010378270|-0.89580894800398|-0.61702931492419|
|C<br>-0.03218812888253|-0.00668250402989|0.08117960952503|
|O<br>-0.47126229461002|-0.06383203315654|1.21590571064657|
|C<br>-0.93671505604705|-0.00759565576779|-1.12174123739234|
|H<br>-0.88761294036774|0.97611724740670|-1.59852429171257|
|H<br>-0.58940208311204|-0.73299176093053|-1.85998395179737|
|H<br>-1.96332366957567<br>*|-0.22151553828368|-0.83026305352213|

The structure of the solvent (water) is the one in the water.cosmorsxyz file: 

|3||||
|---|---|---|---|
|0|1|||
|O|0.00000006589375|0.00157184228646|0.00000000004493|
|H|0.77316868532439|-0.58666889665624|-0.00000000000005|
|H|-0.77316876182122|-0.58666895650640|-0.00000000000005|

where the first line corresponds to the number of atoms, and in the second line the charge and multiplicity are provided. 

The output for COSMO-RS is printed in the ORCA output file after the line that reads OPENCOSMO-RS CALCULATION. First of all, the information regarding the level of theory, the solute and the solvent is printed. For the example above (acetone in water), it reads as, 

|------------------------<br>------------------------<br>----------------------|---------------<br>OPENCOSMO-RS <br>---------------|---------------------------------------<br> CALCULATION<br>---------------------------------------|
|---|---|---|
|GENERAL INFORMATION<br>----------------------|||
|Calculation method||... DFT|
|Functional||... BP86|
|Basis set||... DEF2-TZVPD|
|----------------------<br>SOLUTE INFORMATION<br>----------------------|||
|Number of atoms||...<br>10|
|Total charge||...<br>0|
|Multiplicity||...<br>1|

|CARTESIAN COORDINATE|S (ANGSTROE|M)||
|---|---|---|---|
|H<br>1.997578|0.250226|0.729576||
|C<br>1.446668|0.060882|-0.189755||
|H<br>1.671158|0.826902|-0.933464||
|H<br>1.764100|-0.895809|-0.617029||
|C<br>-0.032188|-0.006683|0.081180||
|O<br>-0.471262|-0.063832|1.215906||
|C<br>-0.936715|-0.007596|-1.121741||
|H<br>-0.887613|0.976117|-1.598524||
|H<br>-0.589402|-0.732992|-1.859984||
|H<br>-1.963324|-0.221516|-0.830263||
|--------------------<br>SOLVENT INFORMATION<br>--------------------|--<br>--|||
|Solvent name|||... water|
|Number of atoms|||...<br>3|
|Total charge|||...<br>0|
|Multiplicity|||...<br>1|
|CARTESIAN COORDINATE|S (ANGSTROE|M)||
|O<br>0.000000|0.001572|0.000000||
|H<br>0.773169|-0.586669|-0.000000||
|H<br>-0.773169|-0.586669|-0.000000||

After these lines, ORCA prints the final single point energy for each of the QM calculations, together with the output file to which the ORCA output is redirected: 

---------------------------------------------Single Point Calculation (solute / gas-phase) ---------------------------------------------Output single point calculation redirected to >test.solute_vac.lastout FINAL SINGLE POINT ENERGY (Solute-gas-phase) -193.233975714789 ---------------------------------------------Single Point Calculation (solute / CPCM) ---------------------------------------------Output single point calculation redirected to >test.solute_cpcm.lastout FINAL SINGLE POINT ENERGY (Solute-CPCM) -193.243987123912 ---------------------------------------------Single Point Calculation (solvent / CPCM) ---------------------------------------------Output single point calculation redirected to >test.solvent_cpcm.lastout FINAL SINGLE POINT ENERGY (Solvent-CPCM) -76.479155022866 

Once this information is printed, ORCA calls the openCOSMO-RS executable and ∆ _G_ S is printed in the following block: 

---------------------SOLVATION DATA ---------------------Reference temperature : 298.15 K Free energy of solvation (dGsolv) : -0.006626234385 Eh -4.158026 kcal/mol Note: In order to calculate the free energy of the solvated solute (Gsolv), one should add the computed dGsolv to the "Final Gibbs free energy" (Gvac = H-T*S) of the solute in gas-phase. That is: Gsolv = Gvac + 

(continued from previous page) dGsolv. Here, the Gvac has been calculated previously after a frequency calculation of the solute at a certain level of theory and printed in the "THERMOCHEMISTRY" block. 

As pointed out in the last paragraph of the COSMO-RS output, to calculate the Gibbs free energy of the solute solvated by the given solvent, one should add the calculated ∆ _G_ S to the Final Gibbs free energy of the solute in the gas-phase. 

**Note:** The workflow explained above for ORCA/openCOSMO-RS calculations involves the same structure for the solute in the gas-phase and in solution. However, these structures may differ substantially depending on the type of solute and solvent. In ORCA, it is possible to optimize the structures for each of the three calculations needed in the ORCA/openCOSMO-RS workflow. That is, (1) the solute in gas-phase, (2) the solute in a conductor, and (3) the solvent in a conductor. To do that, one needs to add the level of optimization via the dftfunc tag, which is exclusive for the DFT functional, but as an exception, can be extended with the optimization tag: 

%cosmors dftfunc "BP86 tightopt" end 

### **Generation of sigma profiles** 

A relevant output that can be obtained from ORCA/openCOSMO-RS calculations are sigma profiles ( _σ_ -profiles). They are calculated as the histogram of the averaged screening charge values on the grid represented by the surface segments on the cavity of a molecule. The first step is to average the raw _σ_<sup>_∗_</sup> values. This is done via the following algorithm proposed by Klamt and coworkers[147]: 

<!-- Start of picture text -->
rj 2 r av 2 − d 2 ij<br>� j σ j ∗ rj 2+ r av 2 exp � rj 2+ r av 2 �<br>σi = r 2 d 2 (2.87)<br>j r av 2 − ij<br>� j rj 2+ r av 2 exp � rj 2+ r av 2 �<br><!-- End of picture text -->

where _i_ and _j_ are two surface segments, _rj_ is the radius of the surface segment (computed as _rj_<sup>2=area</sup><sup>_j_/</sup><sup>_π_),</sup><sup>_r_av</sup> is an average radius, and _dij_ is the distance between segments _i_ and _j_ . Once the _σ_ values are calculated, one can generate the corresponding histogram. Within the COSMO-RS community it is customary to print the _σ_ -profiles in a way that the printed quantity in the Y-axis corresponds to the surface area and the X-axis to the _σ_ values. To do that we use a first-order linear apportioning method. 

The generation of sigma profiles in ORCA is controlled by the flag sigmaprofile in the %cosmors block (by default is false), 

%cosmors sigmaprofile true end 

By default, the histogram is generated from -0.03 _e_ /A<sup>2</sup> to 0.03 _e_ /A<sup>2</sup> , and the bin size is equal to 0.001 _e_ /A<sup>2</sup> . The value of _r_ av used in equation (2.87) is 0.50 Å, and is controlled by the tag rav in the %cosmors block. For more information on how to change the _σ_ -profile related data check the subsection _OpenCOSMO-RS Keywords_ . The _σ_ -profiles are printed in the files with extension .sigmap. 

One relevant quantity that can be obtained from sigma profiles are the so-called sigma moments, _σ_ mom<sup>_l_,which are</sup> defined as: 

<!-- Start of picture text -->
N bin<br>σ mom l = � P ( σi ) σi l (2.88)<br>i<br><!-- End of picture text -->

where _P_ ( _σi_ ) is the value of the sigma profile in the Y-axis, as plotted in the corresponding file (in units of area). It is easy to see, for instance, that _σ_ mom<sup>0corresponds to the surface area.These moments are relevant in the calculation</sup> of properties like chemical potentials, among others. 

Another set of sigma moments that are very relevant in the context of ORCA/openCOSMO-RS calculations are hydrogen bond (HB) acceptor/donor sigma moments, _σ_ HB<sup>_l_</sup> _,_ acc<sup>, and</sup><sup>_σ_</sup> HB<sup>_l_</sup> _,_ don<sup>.They represent the amount of charge for</sup> 

acceptor/donor interactions in terms of polarity. They are calculated as: 

<!-- Start of picture text -->
N bin<br>σ l<br>HB , acc = � P ( σi )( σi − σ HB , thresh l ) (2.89)<br>i,σ>σ HB , thresh l<br><!-- End of picture text -->

<!-- Start of picture text -->
N bin<br>σ l<br>HB , don = � P ( σi )( −σi − σ HB , thresh l ) (2.90)<br>i,σ<−σ HB , thresh l<br><!-- End of picture text -->

where _σ_ HB _,_ thresh1 = 0 _._ 0085 ( _e_ /Å2), and _σ_ HB _,_ thresh _l_ = 0 _._ 006 + 0 _._ 002 _∗ l_ ( _e_ /Å2) for ( _l >_ 1). 

If sigma profiles are requested, the sigma moments, up to 6th order, together with the first 4 HB acceptor/donor moments are printed in the ORCA output file. The corresponding output block looks like: 

|----------------------<br>SIGMA PROFILE DATA<br>----------------------|||
|---|---|---|
|Bin size (e/Angstroem^2)|...|0.001000|
|Minimum value histogram<br>(e/Angstroem^2)|...|-0.030000|
|Maximum value histogram<br>(e/Angstroem^2)|...|0.030000|
|Threshold for HB moments (e/Angstroem^2)|...|0.008500|
|SIGMA MOMENTS<br>_�→_SOLVENT||SOLUTE<br>␣|
|0th order moment (Angstroems^2)|...|42.89774635287134<br>␣|
|_�→_89.54019530436487|||
|1st order moment (e)<br>_�→_0.00035225543460|...|0.00007908642716<br>-|
|2nd order moment (e^2/Angstroems^2)|...|0.00605983675702<br>␣|
|_�→_0.00449100452656|||
|3rd order moment (e^3/Angstroems^4)<br>_�→_0.00001761141693|...|0.00000388372397<br>␣|
|4th order moment (e^4/Angstroems^6)<br>_�→_0.00000082237932|...|0.00000120931937<br>␣|
|5th order moment (e^5/Angstroems^8)<br>_�→_0.00000000491858|...|0.00000000177598<br>␣|
|6th order moment (e^6/Angstroems^10)|...|0.00000000026904<br>␣|
|_�→_0.00000000018778|||
|SIGMA HB ACCEPTOR MOMENTS<br>_�→_SOLVENT||SOLUTE<br>␣|
|1st order moment (e)<br>_�→_0.06584895550735|...|0.07909715264534<br>␣|
|2nd order moment (e)<br>_�→_0.04836743588605|...|0.05764863320689<br>␣|
|3rd order moment (e)|...|0.03316106475459<br>␣|
|_�→_0.02872279477034|||
|4th order moment (e)|...|0.01377370094502<br>␣|
|_�→_0.01311359258203|||
|SIGMA HB DONOR MOMENTS||SOLUTE<br>␣|
|_�→_SOLVENT|||
|1st order moment (e)|...|0.07362137544484<br>␣|
|_�→_0.03331483253773|||
|2nd order moment (e)|...|0.05118730259971<br>␣|
|_�→_0.02308991433814|||
|3rd order moment (e)<br>_�→_0.01190556623103|...|0.02605644557919<br>␣|
|4th order moment (e)<br>_�→_0.00383290173174|...|0.00859401748806<br>␣|

### ℹ **Note** 

The openCOSMO-RS 24a parametrization used in ORCA was done with the native BP86 functional used in ORCA versions previous to v7.0.[145]. This involves the Perdew and Wang’s LDA reparameterization[171] PWLDA for the local part of the GGA correlation functional (LDAOpt C_PWLDA). To be consistent with openCOSMO-RS 24a, ORCA/openCOSMO-RS calculations still use this definition for the BP86 functional as default, which is not the case for the rest of ORCA modules from v7.0 on. 

### **OpenCOSMO-RS Keywords** 

The parameters that can be defined in the %cosmors block in the ORCA input file are the following: 

|%cosmors<br>|||
|---|---|---|
|aeff|5.925|# Effective contact area between surface segments (Å^2)|
|lnalpha|0.202|# Logarithm of the misfit prefactor|
|lnchb|0.166|# Hydrogen bond (HB) strength parameter|
|chbt|1.50<br>|# Parameter for the temperature dependence of the HB<br>|
|sigmahb|9.61e-3|# HB threshold parameter (e/Å^2)|
|rav|0.50|# Radius to average ideal screening charges in Å|
|fcorr|2.40|# Parameter adjusted from dielectric screening energies|
|ravcorr|1.00|# Additional radius to calculate the misfit energy in Å|
|astd|41.624|# Standard surface area (normalization factor) in Å^2|
|zcoord|10.0|# Coordination number|
|dgsolv_eta|-4.4480|# Offset for the solv. energy calculation|
|dgsolv_omegaring|0.2630|# Correction for solv. energy of molecules with rings|
|temp|298.15|# Reference temperature in Kelvin|
|dftfunc|"BP86"|# String for the DFT functional|
|dftbas|"def2-T|ZVPD"<br># String for the basis set|
|solvent|"THF"|# Solvent from the internal database|
|solventfilename|"water"|# Name of the .cosmorsxyz solvent file|
|orbs_vac|false|# Reuse the gas-phase orbitals for the calculation<br># involving the solute in a conductor|
|sigmaprofile|true|# Print the sigma profile|
|sigmapbin|0.001|# Bin size for the sigma profile in e/Å^2|
|sigmapmin|-0.03|# Minimum sigma for the sigma profile in e/Å^2|
|sigmapmax|0.03|# Maximum sigma for the sigma profile in e/Å^2|
|sigmahbthresh|0.0085|# Threshold for sigmaHB 1st moment in e/Å^2|
|maxnatomsring<br>end|24|# Maximum number of atoms per ring (default is 24)|

It is not recommended to change the defaults of the COSMO-RS parameters. 

### **Implicit Solvation in Coupled-Cluster Methods** 

The coupled-cluster Lagrangian, _L_ , for a system implicitly solvated reads as follows,[172, 173, 174] 

<!-- Start of picture text -->
L (Λ , T ) =  ⟨ψ 0 | (1 + Λ)e −T H 0e T |ψ 0 ⟩ + 1 Q (Λ , T )  · V (Λ , T ) (2.91)<br>2<br><!-- End of picture text -->

where _ψ_ 0 is the reference wave function, and _H_ 0 is the Hamiltonian for the isolated molecule. The operator _T_ for CCSD is defined in terms of single and double excitations ( _T_ = _T_ 1 + _T_ 2), and Λ is the de-excitation operator, defined in terms of the Lagrange multipliers: 

<!-- Start of picture text -->
T =  T 1 +  T 2 = � t i a a + a ai + � t ij ab a a + a + b ajai (2.92)<br>ia ijab<br><!-- End of picture text -->

<!-- Start of picture text -->
Λ = � λ a i a + i aa  + 1 2 � λ ab ij a i + aaa + j ab (2.93)<br>ia ijab<br><!-- End of picture text -->

Here, _t_<sup>_i_</sup> _a_<sup>and</sup><sup>_tij_</sup> _ab_<sup>are the singles and doubles wave function amplitudes and</sup><sup>_ai_and</sup><sup>_a_</sup> _a_<sup>+are standard fermion annihila-</sup> tion and creation operators, respectively. Canonical occupied orbitals are denoted by the symbols _i, j, k, . . ._ , virtual orbitals by the symbols _a, b, c, . . ._ , and we use the symbols _p, q, r . . ._ for general orbital indices. 

The quantities **Q** and **V** are the CC expectation values of the C-PCM operators **Q** and **V** , which are the solvation charges vector and solute potential vector defined at the position the charges, respectively. 

<!-- Start of picture text -->
Q (Λ , T ) =  ⟨ψ 0 | (1 + Λ)e −T Q e T |ψ 0 ⟩ (2.94)<br><!-- End of picture text -->

<!-- Start of picture text -->
V (Λ , T ) =  ⟨ψ 0 | (1 + Λ)e −T V e T |ψ 0 ⟩ (2.95)<br><!-- End of picture text -->

Equation (2.91) can be rewritten by introducing the normal product form of an operator: 

<!-- Start of picture text -->
XN =  X −⟨ψ 0 |X|ψ 0 ⟩ =  X − X 0 (2.96)<br><!-- End of picture text -->

If one uses this result in eq (2.91), together with the fact that **Q** and **V** are related through eq (2.77), then eq (2.91) reads as, 

<!-- Start of picture text -->
L (Λ , T ) = ⟨ψ 0 |H 0 |ψ 0 ⟩ +  ⟨ψ 0 | (1 + Λ)e −T H 0 N e T |ψ 0 ⟩ + 2 1 Q 0  ·  V 0 +  Q 0  · V N (Λ , T ) + 2 1 Q N (Λ , T )  · V N (Λ , T ) =<br>=  E 0 +  ⟨ψ 0 | (1 + Λ)e −T H 0 N e T |ψ 0 ⟩ +  Q 0  · V N (Λ , T ) + 1 Q N (Λ , T )  · V N (Λ , T )<br>2<br>(2.97)<br><!-- End of picture text -->

Here, **Q** 0 and **V** 0 are the **Q** and **V** vectors calculated with the _ψ_ 0 wave function, and _E_ 0 is the reference energy ( _E_ 0 = _⟨ψ_ 0 _|H_ 0 _|ψ_ 0 _⟩_ + <u>2</u><sup><u>1</u></sup><sup>**Q**0</sup><sup>_·_</sup><sup>**V**0).Differentapproximationscanbeadoptedineq(2.97)dependingonhowone</sup> calculates its last term<sup><u>1</u></sup> 2 **Q** _N_ (Λ _, T_ ) _·_ **V** _N_ (Λ _, T_ ). 

In ORCA there are three different CCSD/CPCM approaches: (i) the PTE scheme, (ii) the PTE(S) scheme, and the (iii) the PTES scheme, being the last one the default. Here, the acronym PTE stands for “perturbation theory and energy” and “S” for singles. The choice of any of these approaches is controlled via the tag CPCMccm. Information about which CCSD/C-PCM is used by ORCA in a calculation is printed in the ORCA-MATRIX DRIVEN CI block in the output file in the line starting by CPCM scheme: 

ORCA-MATRIX DRIVEN CI 

-------------------------------AUTOMATIC CHOICE OF INCORE LEVEL -------------------------------Memory available ... 2000.00 MB Memory needed for S+T ... 9.26 MB Memory needed for J+K ... 18.57 MB Memory needed for DIIS ... 129.61 MB Memory needed for 3-ext ... 72.69 MB Memory needed for 4-ext ... 486.14 MB Memory needed for triples ... 0.00 MB -> Final InCoreLevel ... 5 Wavefunction type ----------------Correlation treatment ... CCSD Single excitations ... ON Orbital optimization ... OFF Calculation of Lambda equations ... ON Calculation of Brueckner orbitals ... OFF Perturbative triple excitations ... OFF CPCM scheme ... PTE(S) Calculation of F12 correction ... OFF 

In the following subsections, we describe the different CCSD/C-PCM approaches available in ORCA and how to use them. 

### **PTE scheme** 

In the “perturbation theory energy” (PTE) scheme, the last term in eq (2.97) is equal to zero (this term does not depend on Λ and _T_ ), 

<!-- Start of picture text -->
L (Λ , T ) =  E 0 +  ⟨ψ 0 | (1 + Λ)e −T H 0 N e T |ψ 0 ⟩ +  Q 0  · V N (Λ , T ) (2.98)<br><!-- End of picture text -->

The potential **V** _N_ can be written as follows: 

<!-- Start of picture text -->
V N (Λ , T ) =  ⟨ψ 0 | (1 + Λ)e −T � v pq{p + q} e T |ψ 0 ⟩ = � v pq⟨ψ 0 | (1 + Λ)e −T {p + q} e T |ψ 0 ⟩ = � v pq Γ pq<br>pq pq pq<br>(2.99)<br><!-- End of picture text -->

where we have used that **V** _N_ =<sup>�</sup> _pq_<sup>**v**</sup><sup>_pq{p_+</sup><sup>_q}_(second-quantized form of a normal ordered operator), with</sup><sup>**v**</sup><sup>_pq_the</sup> components of the solute potential in the MO basis. The matrix Γ is the CCSD relaxed one-electron density matrix. Then, the contribution to the equations for the _T_ amplitudes comes from the derivative of **V** _N_ (Λ _, T_ ) with respect to the Λ amplitudes ( **Q** 0 does not depend on the Lagrange multipliers). In this context, the Hamiltonian _H_ 0 _N_ contains a term that depends on the elements of the Fock matrix (<sup>�</sup> _pq_<sup>_fpq{p_+</sup><sup>_q}_) and that has the same functional form as</sup> **V** _N_ . As the Fock matrix is updated in the reference calculation with a C-PCM term that reads as (in AO basis) _Fµν_<sup>CPCM</sup> = **Q** 0 _·_ **V** _µν_ , then the term **Q** 0 _·_ **V** _N_ (Λ _, T_ ) is added implicitly to eq (2.98). 

Once the _T_ amplitudes are obtained, the total energy, _E_ , is calculated as 

<!-- Start of picture text -->
E =  E 0 +  ⟨ψ 0 | e −T ( H 0 N +  Q 0  ·  V N )e T |ψ 0 ⟩ =  E 0 + � Fiat i a + 1 4 � ⟨ij||ab⟩ � t ij ab + 2 t a i tj b � (2.100)<br>ia ijab<br><!-- End of picture text -->

Then, the C-PCM contribution to the CC energy within the PTE scheme occurs through the term<sup><u>1</u></sup> 2<sup>**Q**0</sup><sup>_·_</sup><sup>**V**0in</sup><sup>_E_0</sup> and implicitly through the Fock matrix elements _Fia_ ( _Fia_ = _Fia_<sup>0+</sup><sup>**Q**0</sup><sup>_·_</sup><sup>**v**</sup><sup>_ia_).</sup> 

The PTE scheme corresponds to CPCMccm 0, and is implemented for canonical-CCSD (RHF and UHF) and DLPNO-CCSD (RHF and UHF). For instance, for a DLPNO-CCSD calculation (closed-shell reference) of a system solvated by water using the PTE scheme, the input file looks like: 

! DLPNO-CCSD cc-pVTZ cc-PVTZ/C TightSCF CPCM(Water) 

%cpcm CPCMccm 0 end 

* xyzfile 0 1 water.xyz 

### **PTE(S) scheme** 

In this scheme (where the “S” stands for singles), the last term in eq (2.97) depends on the _T_ amplitudes, but not on the Λ amplitudes, 

<!-- Start of picture text -->
L (Λ , T ) =  E 0 +  ⟨ψ 0 | (1 + Λ)e −T H 0 N e T |ψ 0 ⟩ +  Q 0  · V N (Λ , T ) + 1 Q N ( T )  · V N ( T ) (2.101)<br>2<br><!-- End of picture text -->

Again, in the same way as for the PTE scheme, the C-PCM contribution to the equations for the _T_ amplitudes comes from the term **Q** 0 _·_ **V** _N_ (Λ _, T_ ) in eq (2.101), which is implictly added to the Fock matrix elements in the MO basis. The last term in eq (2.101) does not depend on the Λ amplitudes and then does not contribute to the equations for the _T_ amplitudes. However, this term depends on the _T_ amplitudes through the elements _γai_ of the density matrix Γ, 

<!-- Start of picture text -->
γai =  t i a + � � t im ae − ti e tm a � λ e m − 1 2 � λ ef mn � t in ef t a m +  tmn af t e i � (2.102)<br>me mnef<br><!-- End of picture text -->

and then it contributes to the final energy _E_ in the following way: 

<!-- Start of picture text -->
1<br>Q N ( T )  · V N ( T ) = 1 t i a q ai · t i a v ai (2.103)<br>2 2<br>�� ai � �� ai �<br><!-- End of picture text -->

That gives the final equation for the total energy of our system, 

<!-- Start of picture text -->
E =  E 0 +  ⟨ψ 0 | e −T ( H 0 N +  Q 0  ·  V N )e T |ψ 0 ⟩ + 1 t i a q ai · t i a v ai =<br>2<br>�� ai � �� ai �<br>(2.104)<br>=  E 0 + � Fiat i a + 1 4 � ⟨ij||ab⟩ � t ij ab + 2 t a i tj b � + 2 1 t i a q ai · t i a v ai<br>ia ijab �� ai � �� ai �<br><!-- End of picture text -->

Therefore, the CC energy for a solvated system within the PTE(S) scheme involves three C-PCM contributions: (1) the term<sup><u>1</u></sup> 2<sup>**Q**0</sup><sup>_·_</sup><sup>**V**0 included in</sup><sup>_E_0, (2) the term �</sup> _ia_<sup>**Q**0</sup><sup>_·_</sup><sup>**v**</sup><sup>_iat_</sup> _a_<sup>_i_that occurs implicitly through �</sup> _ia_<sup>_Fiat_</sup> _a_<sup>_i_and (3) the</sup> term<sup><u>1</u></sup> 2 �� _ai_<sup>_t_</sup> _a_<sup>_i_</sup><sup>**q**</sup><sup>_ai_</sup> � _·_ �� _ai_<sup>_t_</sup> _a_<sup>_i_</sup><sup>**v**</sup><sup>_ai_</sup> �. This scheme is available in ORCA for canonical-CCSD (RHF and UHF) and DLPNO-CCSD (RHF and UHF). In order to use it, the user needs to add the tag CPCMccm 1 in the %cpcm block. 

! DLPNO-CCSD cc-pVTZ cc-PVTZ/C TightSCF CPCM(Water) %cpcm CPCMccm 1 end 

* xyzfile 0 1 water.xyz 

### **PTES scheme** 

In this scheme, both **Q** _N_ and **V** _N_ in the last term in eq (2.97) depend on the _T_ amplitudes but just one of them depends on the Λ amplitudes, 

<!-- Start of picture text -->
L (Λ , T ) =  E 0 +  ⟨ψ 0 | (1 + Λ)e T H 0 N e T |ψ 0 ⟩ +  Q 0  · V N (Λ , T ) + 1 Q N ( T )  · V N (Λ , T ) (2.105)<br>2<br><!-- End of picture text -->

The C-PCM terms enter these equations on the one hand, implicitly, through the elements of the Fock matrix (like for the PTE and PTE(S) schemes), and on the other hand, explicitly through the derivatives of<sup><u>1</u></sup> 2 **Q** _N_ ( _T_ ) _·_ **V** _N_ (Λ _, T_ ) with respect to Λ. If we call _L_ CPCM the last C-PCM term in eq (2.105), then the contribution from this term to the _T_ amplitudes equations read as: 

<!-- Start of picture text -->
∂L∂λ CPCM a i = 1 2 �� ai t i a q ai � ·  − � j t j a v ji + � b t i b v ab +  v ia + � bj � t ji ba − t a j t b i � v bj  (2.106)<br>∂L∂λ CPCM ab = 1 2 t i a q ai · − 1 2 � t kj ab v ki  + 2 1 � t ij ac v bc − 1 2 � � t kj ab t c i +  tij cb t a k � v ck (2.107)<br>ij �� ai � � k c ck �<br><!-- End of picture text -->

The contribution to the energy is the same as that for the PTE(S) scheme, but with different values for the _T_ amplitudes (as the equations to calculate them differ slightly from those for the PTE(S) scheme). 

<!-- Start of picture text -->
E =  E 0 +  ⟨ψ 0 | e −T ( H 0 N +  Q 0  ·  V N )e T |ψ 0 ⟩ + 1 t i a q ai · t i a v ai =<br>2<br>�� ai � �� ai �<br>(2.108)<br>=  E 0 + � Fiat i a + 1 4 � ⟨ij||ab⟩ � t ij ab + 2 t a i tj b � + 2 1 t i a q ai · t i a v ai<br>ia ijab �� ai � �� ai �<br><!-- End of picture text -->

This scheme is the default CCSD/C-PCM approach in ORCA and is available in ORCA for canonical-CCSD (RHF and UHF) and DLPNO-CCSD (RHF and UHF). In this case, the tag CPCMccm in the %cpcm block is equal to 2. However, as the PTES scheme is the default in ORCA, the user just needs to add the information about the solvent in the input file, in order to use this approach. 

! DLPNO-CCSD cc-pVTZ cc-PVTZ/C TightSCF CPCM(Water) 

* xyz 0 1 

|O<br>-0.00000018976103|0.00606010894837|0.00000000004527|
|---|---|---|
|H<br>0.76098169249695|-0.58891312953082|-0.00000000000022|
|H<br>-0.76098151333900<br>*|-0.58891299029372|-0.00000000000022|

**Notes regarding the use of the CCSD/C-PCM schemes** : 

- For calculations within the PTE(S) and the PTES schemes, the explicit C-PCM contribution to the total energy (see eqs. (2.104) and (2.108)) is printed in the COUPLED CLUSTER ENERGY block after the equations for the “T” amplitudes converge. In this case, this energy is labelled as C-PCM corr. term and is already included in the correlation energy, E(CORR). For the input example from above, this information looks like: 

---------------------COUPLED CLUSTER ENERGY ---------------------E(0) ... -76.066903687 E(CORR)(strong-pairs) ... -0.267203798 E(CORR)(weak-pairs) ... -0.000106106 E(CORR)(corrected) ... -0.267309904 C-PCM corr. term (included in E(CORR)) ... -0.000003158 E(TOT) ... -76.334213591 Singles Norm <S|S>**1/2 ... 0.017784967 T1 diagnostic ... 0.006287935 

This contribution does not represent the whole C-PCM contribution to the correlation energy, as this one also occurs, implicitly, through the “T” amplitudes. 

- The C-PCM contribution to the Λ equations is implemented in ORCA for the PTE(S) and PTES schemes. Then, the user can request unrelaxed densities. 

### **Complete Keyword List for the %cpcm Block** 

The available parameters/options that the user can request via the %cpcm block are: 

|%cpcm|||
|---|---|---|
|epsilon|80.0|# Dielectric constant|
|refrac|1.0|# Refractive index|
|rsolv|1.3|# Solvent probe radius in Angstroem|
|||# (for SES-type cavities)|
|rmin|0.5|# Minimal GEPOL sphere radius in Angstroem|
|pmin|0.1|# Minimal distance between two surface points|
|||# in Angstroem|
|fepstype|cpcm|# Epsilon function type: cpcm, cosmo|
|xfeps|0.0|# X parameter for the feps scaling function|
|surfacetype vdw_ga|ussian|# Cavity surface: gepol_ses, gepol_sas|
|||vdw_gaussian, gepol_ses_gaussian|
|ndiv|5|# Maximum depth for recursive sphere generation|
|num_leb|302|# Lebedev points for the Gaussian charge scheme|
|radius[N]|1.3|# Atomic radius for atomic number N in Angstroem|
|AtomRadii(N,1.4)||# Atomic radius for the Nth atom in Angstroem|
|scale_gauss|1.2|# Scaling factor for the atomic radii in the<br>Gaussian charge scheme|
|cut_area|0.0|# Cutoff for the area of a surface segment in a.u.|
|||Only valid for the Gaussian charge scheme|
|cut_swf|1e-7|# Cutoff for the switching function<br>Only valid for the Gaussian charge scheme|
|thresh_h|5.0|# Threshold for the charge density on a hydrogen<br>atom in charges/Å^2 (isodensity scheme)|
|thresh_noth|5.0|# Threshold for the charge density on non-hydrogen<br>atoms in charges/Å^2 (isodensity scheme)|

|||(continued from previous page)|
|---|---|---|
|solvent|"water"|# Solvent name (for C-PCM)|
|smd|true|# Turn on SMD|
|smdsolvent|"ethanol"|# Solvent name for SMD|
|soln|1.3611|# Index of refraction at optical frequencies at 293 K|
|soln25|1.3593|# Index of refraction at optical frequencies at 298 K|
|sola|0.37|# Abraham's hydrogen bond acidity|
|solb|0.48|# Abraham's hydrogen bond basicity|
|solg|31.62|# Relative macroscopic surface tension|
|solc|0.00|# Aromaticity, fraction of non-hydrogenic solvent<br># atoms that are aromatic carbon atoms|
|solh|0.00|# Electronegative halogenicity, fraction of|
|||# non-hydrogenic solvent atoms that are F, Cl, or Br|
|SMD18|false|# Turn on SMD18|
|CPCMccm|0|# Coupled-cluster/C-PCM scheme (default = 2)|
|cds_cpcm|0|# Use of the GVDW_nel or GSES_nel scheme<br># (default = 0)|
|draco|true|# Turn on DRACO (default = false)|
|dracoisodens|false|# Use isodensity scheme for DRACO (default = false)|
|draco_charges|ceh|# Charges used within DRACO (default = eeq)|
|vopt|v_analytic|# Method to calculate the ESP at the position<br># of the charges:|
|||#<br>v_analytic (default): via analytic ESP integrals|
|||#<br>v_numeric: via numerical integration|
|||#<br>v_ri: via the RI-density|
|||#<br>v_multipole: via BUPO|
|fopt|f_analytic|# Method to calculate the C-PCM contribution to the|
|||# Fock or Kohn-Sham matrix:|
|||#<br>f_analytic (default): via the ESP integrals|
|||#<br>f_numeric: via numerical integration|
|||#<br>f_ri: via the RI-density|
|end||#<br>f_multipole: via BUPO|

## **2.14.3 MOIST Solvation** 

MOIST, the Modular and Open-source Implicit Solvation Toolkit [151], is an open-source library for implicit solvation that is new in ORCA 7.0. Its source code is available on GitHub: github.com/lukaswittmann/moist. A more detailed manual with the physics and derivations of all cavities and models is given in the MOIST documentation: moist.readthedocs.io. In MOIST, a continuum model can be built as desired: it requires **one cavity** Γ and a **list of model components** _k_ , each of which adds one energy term evaluated on that cavity, 

<!-- Start of picture text -->
E model = � E component ,k [Γ , ρ ] . (2.109)<br>k<br><!-- End of picture text -->

The components can be chosen to be polarizable continuum models (PCMs, Section _Continuum Models_ ) or pressure models (Chapter _Pressure Models_ ). Any components can be combined and they all share the same cavity; the same building blocks can thus be combined into various models, for example 

<!-- Start of picture text -->
Cavity<br>PV<br>Cavitation Dispersion<br>Entropy GOSTSHYP<br>CT<br><!-- End of picture text -->

- CPCM on the smooth SvdW-DROP cavity, the MOIST default: ! CPCM(water) SVDW-DROP, 

- IEF-PCM together with the pressure–volume work of an applied pressure: ! IEFPCM(water) PV(10GPa), 

- CPCM and GOSTSHYP on the Isodensity-DROP cavity, a fully variational, density-following cavity under hydrostatic pressure: ! CPCM(water) GOSTSHYP(50GPa) ISODENSITY. 

The cavities are a central feature that makes MOIST stand out (Section _Cavities_ ). A cavity is required in continuum models to separate the solute from the solvent (Fig. 2.6a). The state-of-the-art cavity, a van der Waals (vdW) cavity, is constructed from a union of atomic spheres (b). Where two spheres intersect, its surface has sharp edges and geometric singularities; at these points, the surface normal is discontinuous, the curvature is undefined, and due to field-enhancement, the surface charge can be artificially large (field enhancement at sharp conductor edges). Additionally, in these crevices, solvent molecules are too close to the solute, as a finite size solvent molecule cannot enter such narrow spaces. All of these issues can lead to poor results with implicit solvation models and can be avoided by using a smooth cavity (c), which has no cusps or crevices, and no points. 

Until recently, such smooth cavities, e.g. solvent-excluded-surface (SES) cavities, were not available with consistent analytical gradients and smooth potential energy surfaces (see Table 2.89). This is what the Discretization via Reference-Onto-surface Projection (DROP) cavities now enable. Combined with an analytical cavity-shape function (also called level set function), the DROP can discretize this function and make the cavity usable for QM computations while allowing for exactly these desirable properties. DROP cavities (e.g. SvdW- or Isodensity-DROP) afford a cavity surface with no cusps and no crevices, and its normals and curvatures are defined and smooth everywhere. Additionally, as the nuclei move or as the electron density changes during the SCF, the surface points move continuously, and no point suddenly appears or disappears. The energy and its analytic derivatives are therefore continuous, allowing for e.g. efficient geometry optimizations and stable molecular dynamics simulations. 

The Isodensity-DROP cavity is the first fully differentiable and smooth sharp isodensity cavity. This cavity follows the electron density of the solute self-consistently (Section _Applications_ ). 

All of MOIST’s continuum and pressure models work with the DROP cavities and with iSwiG. 

<!-- Start of picture text -->
(a) Solute in the solvent<br><!-- End of picture text -->

(b) van der Waals cavity: a union of atomic spheres, with cusps where the spheres intersect and crevices that the solvent cannot enter 

(c) Smooth cavity, e.g. SvdW-DROP: follows the molecular shape without cusps and crevices 

Fig. 2.6: A van der Waals cavity and a smooth cavity of the same solute. 

### � **Citing MOIST** 

If you use MOIST or it is useful for your work, please cite it [151]. This helps us a lot to keep developing it. Please also cite the papers of the cavities, algorithms, and the components you used, so that the authors get the credit they deserve, for example the DROP paper [175] for the SvdW-DROP cavity and the CPCM papers [140, 176] for CPCM. The relevant citations are given in the sections below, and ORCA prints the complete list for your calculation at the end of the output. 

### **Getting Started** 

### ⚠ **Important** 

MOIST is used only if a MOIST-only feature is requested, that is, if the simple input contains 

- a MOIST cavity (SVDW-DROP, ISODENSITY, CFC-DROP, ISWIG) or MT reference surface (SVDW-MT, CFC-MT), 

- a MOIST continuum model (IEFPCM, SSVPE, LPB, SLIC, NONLOCAL, DPCM, DPCM-ORIGINAL), 

- a pressure model (PV, GOSTSHYP), 

- MOIST, FASTMOIST, VERYFASTMOIST, GSOLV or SOLVENT(name), 

or if the input has a %moist block. Then MOIST also takes over the CPCM(solvent), CPCMC(solvent) and COSMO(solvent) keywords. 

The simplest MOIST calculation is CPCM on the default SvdW-DROP cavity: 

! wr2SCAN D4 def2-TZVP CPCM(water) SVDW-DROP Opt 

* xyzfile 0 1 molecule.xyz 

Any other MOIST continuum model can be selected by using its keyword; this uses the SvdW-DROP cavity per default: 

! wr2SCAN D4 def2-TZVP IEFPCM(water) 

The general recipe is to pick **one cavity** , **continuum models** and, if needed, **pressure models** : 

! wr2SCAN D4 def2-TZVP ISODENSITY IEFPCM(acetonitrile) GOSTSHYP(100GPa) 

The solvent can also be given on its own with SOLVENT(name), e.g. ! IEFPCM SOLVENT(acetonitrile). 

Every setting can also be set in the %moist block, which is described in detail in Section _Complete Keyword List for MOIST_ : 

%moist Cavity isodensity # svdw (default), isodensity, cfc, iswig, svdw_mt, cfc_mt PCMType iefpcm # the continuum model %solvent Name "acetonitrile" end end 

The native and the MOIST input paths are separate. ORCA will stop with an error if it is combined with SMD, DRACO or a %cpcm block; settings such as Epsilon, Num_Leb, RadiiSet, Radius[Z] or AtomRadii have to be given in the %moist block for MOIST models instead. 

### **Global Solvation Settings** 

The defaults of MOIST are chosen for accurate results on molecules of common size. For screening workflows and for very large systems, the following settings trade accuracy or computational cost for speed or memory. 

### **Reducing Cost (FASTMOIST, VERYFASTMOIST)** 

In screening workflows with efficient methods, such as the composite methods r²SCAN-3c or _ω_ B97X-3c, the solvation contribution should be as cheap as possible, and a lower accuracy is often acceptable. The FASTMOIST keyword sets MOIST up for this: 

   - a smaller surface grid, MOISTGRID0 with 86 points per atom (Section _Surface Grids_ ), 

   - pruning of surface points of small weight with WLeb_Prune 4 (Section _The DROP Construction_ ), 

   - the RI approximation for the electrostatic potential integrals (ESP ri), wherever it is available (Section _Limitations and Workarounds_ ). 

- ! r2SCAN-3c CPCM(water) FASTMOIST 

VERYFASTMOIST goes one step further, with 50 points per atom and WLeb_Prune 5. It offers even larger speedups at further reduced accuracy. 

! r2SCAN-3c CPCM(water) VERYFASTMOIST 

### ℹ **Note** 

The pruning of surface points (WLeb_Prune) works only with the DROP cavities (SvdW-DROP, IsodensityDROP and CFC-DROP). The speedups and deviations below therefore apply to them; with the other cavities, only the smaller grid and ESP ri take effect. 

Table 2.92: Deviations of ∆ _G_ solv from 110 points per atom without pruning for 17 molecules (4 neutral molecules, 7 anions, 6 cations), PBE/def2-SVP, TightSCF, CPCM(water), SvdW-DROP. The relative deviations are given in % of _|_ ∆ _G_ solv _|_ . 

|Setting|Surface|Mean abs. dev.|Max. dev.|Mean rel.|Max. rel.|
|---|---|---|---|---|---|
||points|(kcal/mol)|(kcal/mol)|dev.|dev.|
|FASTMOIST|72%|0.11|0.37|0.27%|1.75%|
|VERYFASTMOIST|41%|0.44|1.36|0.91%|4.63%|

The largest relative deviations occur where ∆ _G_ solv itself is small; for the ions, they stay below 0.3% with FASTMOIST and about 1% with VERYFASTMOIST. 

Fig. 2.7: Glucagon (29 residues, 471 atoms) in its SvdW-DROP cavity. The front of the cavity is cut away to show the peptide inside; every sphere on the surface is one surface point of the DROP discretization. 

For glucagon (Fig. 2.7, 29 residues, 471 atoms) on a single core, FASTMOIST halves the number of surface points of the default settings, which makes an SCF cycle nearly twice as fast and reduces the peak memory by 55%; VERYFASTMOIST gives even more speedup and 65% less memory: 

Table 2.93: Timings for glucagon (29 residues, 471 atoms) on a single core, PBE-D4/def2-SVP, CPCM(water), SvdW-DROP. Time per SCF cycle, total time spent in the continuum (PCM) terms, peak memory of the calculation, and the solvation free energy ∆ _G_ solv. 

|Setting|Surface|Wall time|Time per SCF|PCM|Peak memory|∆_G_solv|
|---|---|---|---|---|---|---|
||points|(min)|cycle(s)|terms(s)|(GB)|(kcal/mol)|
|Gas phase|–|–|388|–|3.8|–|
|Default|32,645|200|892|5,942|10.5|−565.7|
|FASTMOIST|16,065|114|454|433|4.7|−561.8|
|VERYFASTMOI|ST<br>8,777|110|437|238|3.7|−556.7|

With a small grid, most of the time is spent in the electrostatic potential integrals, so the choice of the continuum model hardly affects the cost. FASTMOIST/VERYFASTMOIST can therefore be combined with any continuum model, e.g. IEF-PCM instead of CPCM, without increasing the overall cost significantly. The solver of the continuum models requires no changes; the default iterative solver with dense storage (Solver iterative and Storage dense in the %pcm subblock), is already the fastest option. 

### **Very Large Systems** 

By default, the continuum models keep their operators as dense matrices of the size _N × N_ , where _N_ is the number of surface points. Their memory therefore grows quadratically with the size of the solute: one matrix of _N_ = 50 000 points takes 20 GB, and the layer models (IEF-PCM, SS(V)PE, …) require several of them. For _very_ large systems, the matrices can instead be recomputed in every iteration of the iterative solver: 

%moist %pcm Storage matrix_free end end 

This removes the quadratic memory, but at a higher computational cost, since the matrix elements are evaluated again in every iteration. Use it only if the dense matrices do not fit into memory; reducing the number of surface points with a smaller grid (Section _Surface Grids_ ) or with FASTMOIST/VERYFASTMOIST is cheaper. Storage matrix_free requires the iterative solver (Solver iterative, the default). 

Table 2.94 shows the SCF time and memory for peptides of increasing size. The matrix-free storage costs about twice the time of the dense storage, but its memory stays below 1 GB, whereas the dense storage grows quadratically with the number of surface points and needs about 7 GB for 29,000 points. Both solvers yield the same energy. 

Table 2.94: Computation time and memory usage (PBE-D4/def2-SVP) of peptides with 83 to 503 atoms on a single core, for the default dense storage (Storage dense) and for Storage matrix_free. 

|Atoms|Surface points|Dense<br>Time(min)|Memory (GB)|Matrix-free<br>Time(min)|Memory (GB)|
|---|---|---|---|---|---|
|83|4,877|0.7|0.3|1.3|0.2|
|123|7,175|1.5|0.5|2.8|0.2|
|163|9,473|2.6|0.9|4.9|0.2|
|203|11,771|4.1|1.3|7.7|0.2|
|303|17,516|9|2.7|18|0.3|
|403|23,261|16|4.6|33|0.5|
|503|29,006|29|7.1|57|0.7|

### **Surface Grids** 

The DROP and iSwiG cavities discretize every atomic sphere with a Lebedev grid. Its size follows the ORCA integration grid (DEFGRID _n_ ) of the calculation, and can be set separately with a MOISTGRID keyword or, with any supported Lebedev size, with Num_Leb in %moist. Num_Leb takes precedence over MOISTGRID, and MOISTGRID over the integration grid. The cost of the cavity construction grows linearly with the number of Lebedev points; 110 to 350 points per atom are common choices. 

Table 2.95: Lebedev grids of the DROP and iSwiG cavities. 

|Integrationgrid|Solvationgrid|Lebedevpointsper atom|
|---|---|---|
|–|MOISTGRID0|86|
|DefGrid1|MOISTGRID1|110|
|DefGrid2(default)|MOISTGRID2|170|
|DefGrid3|MOISTGRID3|302|
|REFGRID|MOISTGRIDREF|590|

The marching-tetrahedra discretization scheme does not use Lebedev grids; their grid spacing is set in the %mt subblock. 

The accuracy of ∆ _G_ solv improves steadily with the grid size (Table 2.96). With the default of 170 points per atom, ∆ _G_ solv deviates on average by 0.2 kcal/mol from the converged value (at most about 0.6 kcal/mol, or 2% of ∆ _G_ solv). For accurate solvation energies, MOISTGRID3 (302 points per atom) halves the deviations. Sizes without a MOISTGRID keyword are set with Num_Leb. 

Table 2.96: Deviations of ∆ _G_ solv from the converged value (1202 points per atom) for 17 molecules (4 neutral molecules, 7 anions, 6 cations), PBE/def2-SVP, TightSCF, CPCM(water), SvdW-DROP, no pruning. The number of surface points is given relative to the default grid (170 points per atom); the relative deviations are given in % of _|_ ∆ _G_ solv _|_ . 

|Lebedev<br>points|Keyword|Surface<br>points|Mean abs. dev.<br>(kcal/mol)|Max. dev.<br>(kcal/mol)|Mean rel.<br>dev.|Max. rel.<br>dev.|
|---|---|---|---|---|---|---|
|50|–|0.36|0.80|2.34|1.53%|6.86%|
|86|MOISTGRID0|0.56|0.47|1.37|0.91%|4.08%|
|110|MOISTGRID1|0.69|0.36|1.04|0.64%|2.36%|
|146|–|0.88|0.24|0.71|0.51%|2.64%|
|170|MOISTGRID2<br>(default)|1.00|0.19|0.58|0.40%|1.92%|
|194|–|1.12|0.17|0.51|0.37%|1.93%|
|302|MOISTGRID3|1.63|0.10|0.29|0.19%|0.91%|
|350|–|1.85|0.08|0.27|0.16%|0.82%|
|434|–|2.21|0.06|0.17|0.12%|0.54%|
|590|MOISTGRIDREF|2.88|0.04|0.11|0.07%|0.30%|

### **MOIST in Multi-Step Jobs** 

### ⚠ **Warning** 

In calculations with $new_job, a job inherits all MOIST settings of the jobs before it, and ! NoCPCM does **not** switch MOIST off. To run a later job without MOIST, use ! NOMOIST; if an earlier job also used the native CPCM, use both: 

! wr2SCAN def2-TZVP IEFPCM(water) * xyzfile 0 1 molecule.xyz $new_job ! wr2SCAN def2-TZVP NOMOIST NoCPCM * xyzfile 0 1 molecule.xyz 

### **MOIST in Compound Jobs** 

### ⚠ **Warning** 

Every step of a %compound script (Section _Compound_ ) is a job of its own and is read only from its own input between New_Step and Step_End. MOIST keywords and a %moist block in the main input therefore do _not_ reach the steps – as for the native CPCM. Give the MOIST keywords and, if needed, the %moist block in every step that should use MOIST: 

%compound New_Step ! wr2SCAN def2-TZVP IEFPCM(water) ISODENSITY Opt %moist %drop Proj_Level 9 end end Step_End end * xyzfile 0 1 molecule.xyz 

In predefined compound scripts that take the keywords of their steps as a variable, such as restOfInput of semiNumericalPolarizability, the MOIST keywords are given in this variable, e.g. "MOIST CPCM(water)". The predefined ! Compound[DFT-SOLVATION-ENERGY] always uses the native CPCM; for ∆ _G_ solv with MOIST, use GSOLV (Section _Solvation Free Energies (GSOLV)_ ), which is not available within compound steps. 

### **Differences to the Native CPCM** 

CPCM is the same model in both backends; what changes by default is the cavity: the native CPCM uses the iSwiG cavity, MOIST the SvdW-DROP cavity. The SvdW-DROP paper [175] compares the cavities on a set of 90 neutral, zwitterionic, charged and artificial structures (Table 2.97). The solvation energies are very similar: SvdW-DROP lies within 1 kcal/mol of the SES-type cavities, and iSwiG is about 1 kcal/mol more negative on average, because its crevices bring the dielectric closer to the solute which results in a stronger continuum response. Optimized geometries are very similar, with a mean RMSD of 0.05 Å between the SvdW-DROP and the iSwiG geometries, and both cavities converge every optimization; however, SvdW-DROP requires fewer steps until convergence. The cavities with a discontinuous potential energy surface (GePol-SES, marching tetrahedra) generally require many more steps and often fail to converge. 

Table 2.97: CPCM(water) with different cavities [175]. Mean polarization energy _E_<sup>¯</sup> pol of 79 neutral and singly charged structures (PBE0/def2-SVP). Geometry optimizations of 90 structures from HF-3c gas-phase geometries (PBE-D4/def2-SVP): mean and maximum number of steps and number of failed optimizations (not converged after 250 steps). All cavities use the original COSMO radii. 

|Cavity|¯_E_pol (kcal/mol)|Steps(mean)|Steps(max.)|Failed|
|---|---|---|---|---|
|SvdW-DROP (MOIST default)|−26.5|26.1|82|0|
|iSwiG (native default)|−27.7|27.4|99|0|
|GePol-SES|−27.2|41.6|234|8|
|CFC, marchingtetrahedra|−26.6|55.3|222|33|

What the advantages of a smooth cavity are is shown in the following sections: a better cavity geometry with no crevices and kinks, a homogeneous surface charge (Fig. 2.6), significantly less outlying charge, a smooth potential energy surface with consistent gradients, far fewer negative GOSTSHYP amplitudes (Section _Choice of Cavity for Pressure Models_ ), and a cavity construction that costs only slightly more than iSwiG and scales nearly linearly with the number of atoms. 

### **Output and Files** 

At the start of the calculation, MOIST prints its setup: the cavity and its parameters, every component with its settings, and the atomic radii. Defaults that MOIST adapts to the ORCA input, such as the solver tolerance to the SCF convergence, are listed under “Defaults adapted to the ORCA input”. 

### **Example: Isodensity-DROP cavity with IEF-PCM and GOSTSHYP** 

-----------------------------------------------------------------------------_ _ _ _ __ ___ / \ (_)___| |_ Modular and Open-source | '_ ` _ \ / \| / __| __| Implicit Solvation Toolkit | | | | | | | \__ \ |_ |_| |_| |_|\___/|_|___/\__| v1.2.1-alpha (b6ac112) ORCA integration -------------------------------------------------------------------------------------------------MOIST SOLVATION MODEL --------------------Threads (rank 0) ... 1 ESP integrals ... point Isodensity backend ... moist Defaults adapted to the ORCA input: SOLVER_TOL (PCM) ... 5.0e-10 SCF TolE 1.0e-06 (moist default: 1.0e-08) Cavity (Isodensity-DROP): Level set ... Isodensity (internal) 

Implicit surface (isodensity): Isovalue (rho_iso) ... 1.00E-03 Scale ... 1000.000000 AO basis ... spherical ECP core fill ... T DROP Parameters: Discretization: Number of Leb. points ... 170 Tolerance: Main tolerance ... 1.00E-10 Projection settings: Projection level ... 3 Conditional multi-tangent Component 1 (IEF-PCM): Integral-equation formulation of the polarizable continuum model Epsilon ... 78.355000 Solver ... 2 Iterative (GMRES) Storage ... 1 Dense Component 2 (GOSTSHYP): Gaussians On Surface Tesserae To Simulate HYdrostatic Pressure Pressure ... 3.40E-04 Eh/bohr^3 10.000000 GPa Radii: Scheme ... Element-dependent radii Type ... GAUSS Num Sym R (A) R (bohr) ------ ------ ---------- ---------1 H 1.3200 2.4944 6 C 2.0400 3.8550 7 N 1.8600 3.5149 8 O 1.8240 3.4469 MOIST setup ... done in 0.0s 

At the end of the SCF, the TOTAL SCF ENERGY block lists the MOIST energy and its split into the components: 

TOTAL SCF ENERGY ---------------Total Energy : -20.93169962473820 Eh -569.58050 eV Components: Nuclear Repulsion : 0.18247508083714 Eh 4.96540 eV Electronic Energy : -21.13161972965833 Eh -575.02061 eV One Electron Energy: -21.13161972965833 Eh -575.02061 eV Two Electron Energy: 0.00000000000000 Eh 0.00000 eV MOIST Solvation : 0.01744502408299 Eh 0.47470 eV IEF-PCM : -0.11621514314901 Eh -3.16237 eV GOSTSHYP : 0.13366016723200 Eh 3.63708 eV 

### ⚠ **Warning** 

MOIST Solvation is not the final solvation energy. It is the energy of the MOIST components for the converged density of the molecule. The environment also influences this density, and the energy that this relaxation costs the molecule is contained in the electronic energy. The solvation energy is the difference of the total en- 

ergies in solution and in the gas phase, ∆ _G_ solv = _E_ (solution) _− E_ (gas), which GSOLV computes in one run (Section _Solvation Free Energies (GSOLV)_ ). The contributions to the solvation energy, including the relaxation of the geometry, are discussed in detail in Ref. [177]. 

For the example above, the MOIST energy is 10.9 kcal/mol, whereas ∆ _G_ solv is 20.5 kcal/mol, since the density change of the solute adds 9.6 kcal/mol. 

Every component writes its own file basename.model, named after the model, e.g. basename.iefpcm for IEFPCM or basename.gostshyp for GOSTSHYP. It starts with a header, which gives the number of atoms and surface points, the cavity, the model settings, the volume and area of the cavity, and the energies: the total MOIST energy, the energy of this component, and the energy of the one-electron operator. Then follow the coordinates, radii and atomic numbers of the atoms, and one line per surface point with its position, area and the quantities of the model, such as the potential and the apparent surface charge of a continuum model, or the pressure amplitude of GOSTSHYP. The file can be used to visualize the cavity and the surface charges, or to analyze the solvation energy point by point. 

**Example: basename.iefpcm of IEF-PCM on the Isodensity-DROP cavity** ; the file is shortened to the first surface point. 

13 # Number of atoms 1223 # Number of surface points 13 # MOIST cavity (Isodensity-DROP) 26 # MOIST radii (GAUSS) 3 # Print level 42 # PCM type (IEF-PCM) 78.355000000 # Epsilon 0.000000000 # FEps X parameter (CPCM/COSMO) 641.291607848 # Volume 413.634525477 # Area -0.062138257 # MOIST energy -0.115668193 # IEF-PCM energy -0.249832296 # One-electron operator energy _#-----------------------------------------------------------# CARTESIAN COORDINATES (A.U.) + RADII (A.U.) + ATOMIC NUMBER #------------------------------------------------------------_ -3.484787272 3.888546158 0.305001798 3.855041294 6 -0.914514065 2.709810584 -0.338884588 3.855041294 6 -3.745437197 3.994503102 2.386270573 2.494438484 1 -5.033871373 2.731296770 -0.511265406 2.494438484 1 -3.625496280 5.824476095 -0.495127144 2.494438484 1 1.202432739 4.323428833 0.708250458 3.855041294 6 1.420790594 6.516493806 0.025870351 3.446860451 8 2.876654505 3.367643149 2.373628305 3.446860451 8 -0.781704113 0.115141013 0.637631392 3.514890592 7 -1.005069742 0.093446957 2.602644215 2.494438484 1 0.959168294 -0.695173553 0.166900612 2.494438484 1 -0.713636177 2.649414937 -2.432039740 2.494438484 1 -2.206746590 -0.981750521 -0.183379024 2.494438484 1 

_#-----------------------------------------------------------# SURFACE POINTS (A.U.) (Hint - charge scaled by FEps) # charge = dE/dphi, surface_charge = apparent surface charge q #------------------------------------------------------------_ X Y Z area potential ␣ _�→_ charge Switch_F xi atom surface_charge -7.240898409 3.854924240 0.281592760 0.835924530 0.041882381 ␣ _�→_ -0.000337394 0.92554006995938 5.163180623 0 -0.000337753 

### **Cavities** 

The cavity defines where the solute ends and the solvent begins, and it is the place where all components are evaluated. MOIST offers two families of cavities: 

- **DROP cavities** [175] (SvdW-DROP, Isodensity-DROP, CFC-DROP) project a Lebedev reference grid onto a smooth implicit surface. They are crevice-free, smooth and fully differentiable. 

- **iSwiG** [152, 155] is the switching-Gaussian van der Waals cavity of atomic spheres, the classical choice of Gaussian-charge PCMs. 

In addition, the **marching-tetrahedra (MT)** surfaces (SvdW-MT, CFC-MT) triangulate the same implicit surfaces as DROP. They are not full cavities, but a reference to check the DROP surfaces in single points (Section _Marching Tetrahedra (SvdW-MT, CFC-MT)_ ). 

### 💡 **Tip** 

For most applications, use **SvdW-DROP** (the default) or **Isodensity-DROP** . SvdW-DROP is a smooth molecular surface without crevices that needs nothing but atomic radii; Isodensity-DROP follows the electron density of the solute. Both give a smooth potential energy surface with analytic gradients, and both work with every continuum model and pressure model. 

### **The DROP Construction** 

The Discretization via Reference-Onto-Surface Projection (DROP) [175] is a general scheme to discretize an implicit surface, the zero level set of a level set function (LSF) _S_ ( **r** ). The DROP scheme starts from a van der Waals reference cavity, whose atomic spheres are discretized with Lebedev quadrature grids (Fig. 2.8a). Every reference grid point is subsequently projected onto the surface _S_ = 0 (b), and its quadrature weight is mapped with the surface Jacobian to the surface integration weight (c). This yields smooth, differentiable, and accurate surface quadrature for arbitrary surfaces [175] with computational cost comparable to conventional vdW-type cavities. Fig. 2.9 shows the construction for the SvdW-DROP cavity of 15-crown-5. 

<!-- Start of picture text -->
Cavity level set<br>Reference system<br><!-- End of picture text -->

(a) Reference cavity: the isodensity surface (blue) and the hard-sphere van der Waals reference cavity (gray, dashed), discretized with Lebedev grids 

(b) Projection: every reference quadrature point is projected (c) Weight mapping: the quadrature weights are mapped from onto the closest point of the surface S = 0 the reference cavity, dA°, to the surface, dA* 

Fig. 2.8: The DROP construction. 

Unlike a union of atomic spheres (vdW cavity), a DROP surface has no crevices or cusps where two spheres meet, no surface points suddenly appear or disappear as the geometry changes, and the energy and its analytic gradient are continuous. This makes DROP cavities well suited for energies, geometry optimizations and molecular dynamics in solution. It is especially advantageous for models that require continuous surface normals and curvatures, such as _IEF-PCM_ , _SLIC_ or the _nonlocal model_ . 

Fig. 2.9: Animated construction of the SvdW-DROP cavity of 15-crown-5. Every surface point starts at its Lebedev point on the van der Waals reference cavity (blue) and is projected onto the SvdW surface (red), the final cavity. 

Only the LSF differs between the DROP cavities: _SvdW-DROP_ and _Isodensity-DROP_ use different underlying cavity surfaces that are discretized using DROP. The settings of the construction itself are given in the %drop subblock of %moist and apply to all of them (Section _Complete Keyword List for MOIST_ ). The defaults are recommended; the most important settings are described in the following. 

**Projection.** Proj_Level selects how the reference points are projected onto the surface: 

- 3 (default) projects every point with a local search and refines points whose projection could be ambiguous, e.g. in concave regions, with several tangent directions. It is recommended for all common cases. 

- 9 covers the surface with an octree search before the local refinement. It is more expensive and meant for difficult cases, in which a reference point has several almost equally close points on the surface and a local search can miss the closest one: deep concave regions such as pockets, narrow necks between fragments, e.g. in dissociations, and highly symmetric structures. If a geometry optimization does not converge, or the SCF with Isodensity-DROP has convergence problems, setting Proj_Level 9 can help in some cases. 

**Tolerance.** Tolerance is the main tolerance of the construction, from which the projection and the screening thresholds of DROP are derived. It follows the SCF energy tolerance automatically (e.g. TightSCF or VeryTightSCF) and thus does not need to be set explicitly. If it is set explicitly, 10<sup>_−_10</sup> is generally recommended and 10<sup>_−_12</sup> with very tight SCF or optimization settings; values of about 10<sup>_−_14</sup> and below can make the projection fail to converge due to the finite precision of floating-point arithmetic. 

**Pruning of surface points.** DROP keeps every projected reference point, including the many points that end up with a small weight, e.g. in concave regions or between atoms. These points contribute little to the total surface integrals, but they cost as much as all other points. These are generally needed for very accurate surface quadrature, however, neglecting them often only introduces a negligible error, see Table 2.98. This setting can help for very large systems to remove grid points and speed up computations. WLeb_Prune removes them smoothly: within a switching window, the Lebedev weights are switched off continuously, and points below the window are removed. Because the weights are switched smoothly, the PES stays smooth and the gradients stay consistent. Pruning is available only for the DROP cavities. A higher level moves the window to larger weights and removes more points. The default, level 2, removes a few percent of the points without a measurable effect on the results; WLeb_Prune 0 switches pruning off: 

Table 2.98: Switching windows of the Lebedev weights for WLeb_Prune in %drop, the share of removed surface points and the deviations of ∆ _G_ solv from no pruning (17 molecules: 4 neutral molecules, 7 anions, 6 cations; 110 points per atom, PBE/def2-SVP, TightSCF, CPCM(water), SvdW-DROP). The relative deviations are given in % of _|_ ∆ _G_ solv _|_ . 

|WLeb_Pru|ne<br>Switching<br>window(_a_<sup>2</sup><br>0<sup>)</sup>|Points removed,<br>mean(range)|Mean abs. dev.<br>(kcal/mol)|Max. dev.<br>(kcal/mol)|Mean<br>rel. dev.|Max.<br>rel. dev.|
|---|---|---|---|---|---|---|
|0|of|0%|0|0|0%|0%|
|1|10<sup>_−_12 </sup>to<br>10<sup>_−_10</sup>|0%|0.0000|0.0000|0.00%|0.000%|
|2 (de-<br>fault)|10<sup>_−_10 </sup>to10<sup>_−_8</sup>|2.2% (0 to 3.5%)|0.0000|0.0000|0.00%|0.000%|
|3|10<sup>_−_8 </sup>to10<sup>_−_6</sup><br>|6.5% (3.1 to 9.7%)|0.0000|0.0000|0.00%|0.000%|
|4|10<sup>_−_6 </sup>to10<sup>_−_4</sup>|12.6% (10.3 to<br>15.0%)|0.0001|0.0006|0.00%|0.009%|
|5|10<sup>_−_4 </sup>to10<sup>_−_2</sup>|20.0% (11.0 to<br>25.2%)|0.0014|0.022|0.01%|0.084%|

Up to level 4, the results are practically unchanged. Level 5 removes points of non-negligible weight and should be used with care, e.g. after checking the effect on a representative system. 

%moist %drop Proj_Level 9 # more robust projection for difficult surfaces Tolerance 1e-12 # tighter construction for tight SCF/optimizations WLeb_Prune 0 # no pruning of surface points (default: 2) end end 

### **SvdW-DROP (Default)** 

The smooth van der Waals surface (SvdW) [175] is the default cavity of MOIST. It starts from the same atomic spheres as a van der Waals cavity, but instead of their sharp union, it blends the spheres smoothly into one surface. Where two or three spheres meet, the blend adds volume and fills the crevices, as the probe sphere of a solvent-excluded surface (SES) does. How strongly the spheres are blended is set by the **smoothing parameter** _k_ (Fig. 2.10): a large _k_ approaches the van der Waals surface, a smaller _k_ gives a smoother cavity. With the default, _k_ = 5 _._ 5, the cavity corresponds to an SES with a solvent probe radius of about 1.4 Å. Like the van der Waals cavity, SvdW-DROP needs nothing but atomic radii (Section _Atomic Radii_ ). 

(a) SvdW cavities (black) of the atomic spheres (dashed) for increasing k from top left to bottom right; a smaller k fills the crevices like the larger probe of an SES (b) k from 8 to 2 (slider at the bottom): at large k, the cavity follows the union of the (blue) spheres (gray) closely; as k decreases, the crevices fill and the cavity swells 

Fig. 2.10: SvdW cavities of the same atomic spheres for different smoothing parameters _k_ . 

Within a molecule, SvdW-DROP thus behaves like an SES and has no crevices or sharp edges (Fig. 2.11). When a molecule dissociates, it smoothly turns into the van der Waals surfaces of the fragments, whereas an SES forms singular tips in the narrowing gap between them; the energy and its gradient stay continuous through the separation. Because it fills the crevices, SvdW-DROP encloses a larger volume than a van der Waals cavity of the same radii, such as iSwiG. The polarization energies are therefore slightly less negative, and results on the two cavities should not be mixed, e.g. in reaction energies. 

Compared with van der Waals cavities (iSwiG) and with established SES cavities (GEPOL-SES, CFC), SvdW-DROP offers various advantages [175]: 

- **Smooth surface charges** : no charge enhancement at sharp edges, and more than 10% less outlying charge than on the van der Waals cavity. 

- **A smooth PES** : energies and gradients are continuous in dissociation and torsion scans, where GEPOL-SES and CFC show jumps. 

- **Robust geometry optimizations** : all 90 optimizations of a diverse test set converged, while 8.9% failed with GEPOL-SES and 36.7% with CFC. 

- **Robust pressure calculations** : all 528 GOSTSHYP calculations of the S66x8 set converged, while 34.8% of the SCFs failed on the van der Waals cavity. 

- **Low cost** : the construction scales linearly with system size, and its cost is negligible compared with the continuum model. 

! CPCM(water) SVDW-DROP # also: SVDW, DROP 

The smoothing is set with SvdW_Blend_K in the %drop subblock. A smoother cavity (smaller value) reduces the outlying charge further, by about a quarter at SvdW_Blend_K 4.0 [175], which helps e.g. for anions or diffuse densities. A larger value approaches the van der Waals surface, e.g. to compare with results on a van der Waals cavity. The settings of the DROP construction itself need no changes for SvdW-DROP. 

%moist %drop SvdW_Blend_K 4.5 # smoother cavity than the default 5.5 end end 

<!-- Start of picture text -->
15-crown-5<br>Nitrobenzene Triethylamine<br><!-- End of picture text -->

Fig. 2.11: Surface grids of the van der Waals cavity (iSwiG, left, blue) and of SvdW-DROP (right, red) for 15-crown5, nitrobenzene and triethylamine. SvdW-DROP removes the crevices and sharp edges where the atomic spheres of the van der Waals cavity intersect, and in 15-crown-5 also the deep crevice inside the ring. 

### **Isodensity-DROP** 

The Isodensity-DROP cavity [178] (also called _ρ_ -DROP) is the first fully differentiable and smooth electron isodensity cavity. It uses the electron density of the solute and uses the zero level set of 

<!-- Start of picture text -->
S ( r ) =  α  [ ρ iso  − ρ ( r )] , (2.110)<br><!-- End of picture text -->

with the isodensity value _ρ_ iso = 10<sup>_−_3</sup> a.u. by default (Isodensity_Rho in %drop). Values from 4 _×_ 10<sup>_−_4</sup> to 5 _×_ 10<sup>_−_3</sup> a.u. are common in the literature; ORCA warns outside this range. The scale _α_ = 1/ _ρ_ iso should not be changed. 

The cavity is rebuilt with the electron density in every SCF iteration. Its shape is therefore not defined by any radii, but adapts to the electron distribution of the solute, and it responds to the solvent and to pressure (Fig. 2.12). The energy is fully variational: every continuum model and pressure model contributes the response of the cavity to the density to the Fock matrix. 

(a) CPCM solvation: when the solvent polarization is switched on, one atom gains and one loses electron density (yellow); the cavity follows the density, and the surface points turn blue (negative) or red (positive) with the induced surface charge 

(b) GOSTSHYP pressure: the pressure acts along the inward normal of every surface point (arrows); the density is compressed by atom-specific amounts, the cavity follows it, and the surface points turn from white to red with increasing local pressure 

Fig. 2.12: The Isodensity-DROP cavity follows the electron density (schematic). 

Fig. 2.13 shows this for nitrobenzoic acid: the cavity changes with the density in every SCF iteration until both are converged. 

(a) CPCM: surface points colored by the induced surface charge density, blue for negative and red for positive charges 

(b) GOSTSHYP at 100 GPa: surface points colored by their contribution to the GOSTSHYP energy 

Fig. 2.13: Isodensity-DROP cavity of nitrobenzoic acid during the SCF. 

Isodensity cavities are physically appealing, but until now they lacked a smooth and differentiable construction. Isodensity-DROP is the first self-consistent isodensity cavity that is fully differentiable [178]: 

- **Smooth and robust.** The energy, the cavity properties and their gradients vary smoothly with the geometry; SCF and geometry optimizations converge like with SvdW-DROP. 

- **One physical parameter.** The only parameter of the cavity is _ρ_ iso. 

- **Less outlying charge.** The cavity encloses diffuse densities systematically: on a set of 21 anions, the mean and maximum outlying charge are 38% and 33% lower than with the van der Waals cavity, and for the diffuse 1B1 excited state of water, the outlying charge is about halved. 

- **Stable pressure calculations.** With GOSTSHYP, negative amplitudes cannot occur (by definition), and the SCF converges faster (on the S66x8 set, 11 median SCF cycles, compared with 18 on the van der Waals and 

15 on the SvdW-DROP cavity). 

- **Moderate cost.** With screening, the construction also scales nearly linearly. However, the cavity has to be rebuilt every SCF iteration and the model’s cavity response has to be computed to obtain the Fock matrix contribution. This means, the final cost of an isodensity cavity is mainly determined by the cost of the model and its cavity surface derivative. 

The convergence can be problematic only for very diffuse densities, e.g. highly charged anions, and for stretched complexes under pressure, where the density, the cavity and the model potential are strongly coupled. 

! CPCM(water) ISODENSITY # also: ISODENSITY-CAVITY, ISODENSITY-DROP, RHO-DROP 

### 💡 **Tip** 

**If the SCF oscillates or does not converge with the Isodensity-DROP cavity** , the following SCF settings help a lot: SlowConv or VerySlowConv for stronger damping (Section _Table of Convergence Tolerances_ ), and a lower DirectResetFreq, which performs a full Fock matrix build every _n_ iterations instead of incremental updates, with 1 in every iteration (Section _Integral Handling_ ). Switching off SOSCF with NoSOSCF (Section _SOSCF_ ) can also help in many cases. With these settings, the SCF can take more iterations, so the maximum number of SCF cycles may be raised as well: 

! CPCM(water) GOSTSHYP(50GPa) ISODENSITY VerySlowConv NoSOSCF 

%scf DirectResetFreq 1 MaxIter 250 end 

With effective core potentials, the pseudo-density can fall below _ρ_ iso near a nucleus. MOIST adds a short-ranged density at these nuclei so that no inner cavity forms, leaving the outer surface unchanged. 

### **Applications** 

A cavity built from fixed atomic radii has the same shape independent of the electron density. The Isodensity-DROP cavity instead follows the density, which can help in the following cases. 

**Response to the solvent.** The solvent polarizes the solute, and with the density, the cavity changes (Fig. 2.12 and Fig. 2.13). The cavity, the density and the reaction field are converged together in the SCF. 

**Diffuse electronic states.** Excited states and anions can have a more diffuse density than the ground state of a neutral molecule. The Isodensity-DROP cavity adapts to the density (Fig. 2.14a), so that all electronic states are enclosed in the same consistent way. This can lead to qualitatively different results, see [178]. 

**Pressure simulations with GOSTSHYP.** Two properties make Isodensity-DROP the natural cavity for GOSTSHYP (Section _Choice of Cavity for Pressure Models_ ): 

- **No negative amplitudes.** On an isodensity surface, the density decreases along the outward normal at every surface point. The normal-gradient traces _fi_ of GOSTSHYP are therefore positive, and every Gaussian pushes the density inward. 

- **Pressure-dependent molecular volumes.** As GOSTSHYP compresses the density, the cavity shrinks with it (Fig. 2.14b), so that the molecular volume depends on the pressure even at a fixed geometry. Together with pV, the volume work then acts on the electrons as well. On a cavity from atomic radii, the volume changes with the geometry only. 

<!-- Start of picture text -->
S1 ( 1 B1)<br>1 GPa<br>10 GPa<br>50 GPa<br>100 GPa<br>S0<br><!-- End of picture text -->

(a) Diffuse excited states: cavity (blue) of water in the ground state S₀ and in the first excited state S₁ (¹B₁, MOM-ΔSCF), whose more diffuse density gives a larger cavity 

(b) Pressure: cavity of alanine under GOSTSHYP pressures from 1 to 100 GPa; the pressure compresses the electron density, and the cavity and the molecular volume shrink 

Fig. 2.14: Isodensity-DROP cavities that follow the electron density. 

Cite the DROP paper [175] and the Isodensity-DROP paper [178] for Isodensity-DROP. 

### ℹ **Note** 

The Isodensity-DROP cavity is not related to the “isodensity scheme” of the native CPCM (Section _Use of the Gaussian Charge Scheme_ ), which chooses the number of Lebedev points per atomic sphere from a target density of surface charges. 

### **CFC-DROP** 

The COSMO fine cavity (CFC) [179] is a radii-based pseudo-density surface: a pseudo-density assembled from atomic and pairwise terms defines the level set _−_ ln PD( **r** ). It was originally discretized with a marching-tetrahedra algorithm; CFC-DROP discretizes it with DROP and thus makes it differentiable [175]. 

! CPCM(water) CFC-DROP 

# also: CFC, CFCDROP 

### **iSwiG** 

The improved switching-Gaussian (iSwiG) cavity [152] generalizes the Gaussian surface of York and Karplus [155]. Every atomic sphere is discretized with a Lebedev grid, and every grid point gets a smooth weight from error-function switches of the neighboring spheres, so that buried points fade out continuously. It is the van der Waals cavity of the Gaussian charge scheme, which is also the default of the native CPCM (surfacetype vdw_gaussian). 

! CPCM(water) ISWIG 

# also: ISWIG-CAVITY, ISWIG-VDW 

Points whose switching value falls below a cutoff are removed (Cut_A, Cut_F in the %iswig subblock). These are expert settings: raising them makes the PES discontinuous. It is generally recommended to use the smooth SvdW-DROP instead. 

### **Marching Tetrahedra (SvdW-MT, CFC-MT)** 

The marching-tetrahedra (MT) surfaces are not full cavities. They triangulate the SvdW or CFC level set and group the mesh into connected patches of nearly equal area, with one surface point per patch. They are only a reference to double-check the DROP surfaces of the same level set in single points, and they are not meant for production calculations: 

- They are **much slower** than the DROP cavities. 

- They are **not differentiable** : there are no analytic gradients. 

- Their **PES is not smooth** : as the atoms move, the triangulation changes discontinuously, so the energy is noisy. Numerical gradients (NumGrad) are therefore unreliable as well and should not be used for geometry optimizations. 

In addition, they work with CPCM, COSMO and the pressure models only, since the other continuum models need surface curvatures. Their settings are given in the %mt subblock. For all other purposes, use a DROP cavity; ORCA warns accordingly. 

! CPCM(water) SVDW-MT # also: MT, SVDWMT; CFC-MT, CFCMT 

### **Atomic Radii** 

All cavities except Isodensity-DROP are built from atomic radii, and Isodensity-DROP uses them for its reference cavity. The radii belong to the cavity, so all components see the same. The radii set is chosen with RadiiSet in %moist: 

Table 2.99: Radii sets of MOIST (RadiiSet). 

|RadiiSet|Radii|
|---|---|
|gauss|1.2 × Bondi radii (H 1.32, C 2.04, N 1.86, O 1.824 Å), as the default of the native CPCM in<br>ORCA (default)|
|orca_radii|the radii of the native CPCM, scaled byScale_Gauss|
|cpcm_radii|MOIST’s CPCM set (H 1.30, C 2.00, N 1.83, O 1.72 Å)|
|cosmo_radii|MOIST’s COSMO set|
|smd|the SMD radii|
|bondi|Bondi radii|

Single elements and single atoms are changed as in the native CPCM, with Radius[Z] and AtomRadii (in Å): 

%moist RadiiSet gauss Radius[8] 1.9 # all oxygen atoms AtomRadii(0,2.1) # atom 0 only end 

The setup in the output lists the radius of each element (Section _Output and Files_ ): 

|Radii:<br>Scheme|||... Elemen|t-dependent radii|
|---|---|---|---|---|
|Type|||...|GAUSS|
|Num|Sym|R (A)|R (bohr)||
|------ -|----- -|---------|----------||
|1|H|1.3200|2.4944||
|6|C|2.0400|3.8550||
|7|N|1.8600|3.5149||
|8|O|1.8240|3.4469||

### **Continuum Models** 

MOIST provides eight polarizable continuum models that share the cavity framework, subject to the geometry requirements below. Each of them represents the polarized solvent by apparent surface charges **q** on the cavity and determines these charges from the electrostatic potential **v** of the solute at the surface points; SLIC, the nonlocal model and DPCM also need its outward normal derivative **v** _n_ = **n** _· ∇ϕ_ . MOIST evaluates the polarization energy as _E_ pol = 2<sup><u>1</u></sup><sup>**v**T</sup><sup>**q**;SLIC can also add a static-potential term.The Fock-matrix contribution is the derivative of this</sup> energy with respect to the electron density, including the response of the surface charges and, for Isodensity-DROP, the cavity. The **conductor models** CPCM and COSMO solve the electrostatics of a perfect conductor and scale the result by a factor _f_ ( _ε_ ). The **layer models** IEF-PCM, SS(V)PE, LPB, SLIC, the nonlocal model and DPCM solve dielectric boundary problems with the single-layer operator **S** (the potential of a surface charge layer) and the doublelayer operator **D** (the potential of a surface dipole layer) [180, 181]. The diagonal of **D** depends on the curvature of the cavity, so these models need the surface normals and curvatures, which all DROP cavities and iSwiG provide. Table 2.100 helps to choose a model. The physics and the derivations are given in the MOIST documentation. 

Table 2.100: Choosing a MOIST continuum model. 

|Application|Model|Physical<br>input|
|---|---|---|
|Routine solvation; the default choice|CPCM, COSMO|_ε_|
|Nonpolar and weakly polar solvents, where the conductor scaling is least<br>accurate|IEF-PCM,<br>SS(V)PE|_ε_|
|Electrolyte solutions with ionic screening|LPB|_ε_, ionic<br>strength|
|Ions, where the different solvation of anions and cations matters|SLIC|_ε_,_α_,_β_,_γ_|
|Structured solvents such as water, where the first shell does not respond like<br>the bulk|Nonlocal (NLE)|_ε_,_ε∞_,_λ_|
|Reproducingresults of the original dielectric PCM|DPCM|_ε_|

Each model takes the dielectric constant of the solvent (Section _Solvents_ ); model-specific parameters are given in a subblock of %moist that is named after the model (%lpb, %slic, %nonlocal, …), see Section _Complete Keyword List for MOIST_ . 

|�**Warning**|
|---|

It is recommended to only one continuum model per calculation. MOIST accepts several continuum models at the same time and adds their energies like those of all components, but each model adds its own electrostatic response of the solvent, so the solvent electrostatics are counted more than once. 

Combining one continuum model with pressure models, in contrast, is the intended use (Chapter _Pressure Models_ ). 

### **CPCM and COSMO** 

Fig. 2.15: CPCM and COSMO in the conductor limit: the field lines of the solute end on the surface charges (blue negative, red positive), and no field remains in the solvent. For finite _ε_ , the charges are scaled. 

The conductor-like models solve for the surface charges of a perfect conductor, which cancel the potential of the solute on the surface, and scale them by _f_ ( _ε_ ), 

<!-- Start of picture text -->
Sq  =  −f ( ε )  v , (2.111)<br><!-- End of picture text -->

with 

<!-- Start of picture text -->
f ( ε ) = ε − 1 (CPCM) or f ( ε ) = ε − 1 (COSMO) . (2.112)<br>ε ε  + 1 2<br><!-- End of picture text -->

The factors are those of CPCM [140, 176] and COSMO [182]. The scaling is exact for _ε →∞_ and least accurate for low dielectric constants. Without a solvent, CPCM gives the conductor limit _f_ = 1. 

! CPCM(water) SVDW-DROP ! COSMO(water) SVDW-DROP # also: CPCMC 

MOIST’s CPCM is the same electrostatic model as the native CPCM, but the results differ because the default cavity (SvdW-DROP instead of scaled vdW spheres) and the surface grid are different. 

### **IEF-PCM and SS(V)PE** 

<!-- Start of picture text -->
(a) IEF-PCM (b) SS(V)PE<br><!-- End of picture text -->

Fig. 2.16: IEF-PCM and SS(V)PE treat the solvent as a dielectric and both include the volume polarization through the surface charges; they differ only in the discretization of the same integral equation. 

The integral equation formalism PCM (IEF-PCM) [180, 181] solves the dielectric boundary problem, a solute of permittivity 1 in a solvent of permittivity _ε_ , from the surface potential of the solute alone, 

<!-- Start of picture text -->
S  − f q  =  −f I  − 1 v , (2.113)<br>� 2 π DAS � � 2 π DA �<br><!-- End of picture text -->

with 

<!-- Start of picture text -->
f = ε − 1 (2.114)<br>ε  + 1 ,<br><!-- End of picture text -->

where **A** is the diagonal matrix of surface areas. 

For a solute charge distribution entirely inside the cavity, the underlying integral equation solves the dielectric problem exactly; the matrix equation above introduces a surface-discretization error. The conductor scaling of CPCM and COSMO approximates this response for large _ε_ . The part of the electron density that reaches outside the cavity polarizes the solvent volume. IEF-PCM does not neglect this volume polarization but includes most of it in the surface charges [183], because the surface potential of the outlying charge enters the right-hand side. SS(V)PE [183] is the same integral equation in a different discretization: its matrix is the symmetrized IEF-PCM matrix, **S** _−_ 4 _<u>fπ</u>_ � **DAS** + ( **DAS** )<sup>T�</sup> , with the same right-hand side [184]. In the limit of a fine surface grid both models give the same result. Both are more accurate than the conductor scaling for low- _ε_ solvents and can be used as follows. 

! IEFPCM(toluene) # also: IEF-PCM ! SSVPE(toluene) # also: SS(V)PE 

### **Linearized Poisson–Boltzmann (LPB)** 

Fig. 2.17: LPB: the dissolved ions (dots) of the electrolyte gather as counterions at the oppositely charged parts of the surface and screen the solute beyond the dielectric response of the solvent. 

The linearized Poisson–Boltzmann model [185] describes an electrolyte solution. Inside the cavity the potential obeys the Poisson equation; outside, the solvent is a dielectric with mobile ions, whose Boltzmann distribution is linearized, so that the potential obeys the Debye–Hückel equation _∇_<sup>2</sup> _ϕ_ = _κ_<sup>2</sup> _ϕ_ and decays over the Debye length 1/ _κ_ . MOIST solves this problem in the integral-equation form for ionic solutions [181, 186], in which the operators of the solvent side are built from the screened Coulomb kernel e<sup>_−κr_</sup> / _r_ instead of 1/ _r_ . For _κ_ = 0 the model reduces to IEF-PCM. The cavity surface is also the boundary of the ion-accessible region; there is no separate ion-exclusion layer. As in all linearized Poisson–Boltzmann models, the linearization holds for dilute electrolytes and surface potentials small compared with _k_ B _T_ / _e_ ; the model does not describe ion pairing, finite ion sizes or saturation of the counterion layer. 

The screening is set by the inverse Debye length _κ_ , 

<!-- Start of picture text -->
κ 2 = 2 N A e 2  I I = 1 2 � cizi 2 , (2.115)<br>ε ε 0  k B T ,<br>i<br><!-- End of picture text -->

Here _ci_ is the molar concentration of ionic species _i_ and _zi_ its charge number. In SI units, this equation uses _I_ in mol/m<sup>3</sup> and gives _κ_ in m<sup>_−_1</sup> ; ORCA converts the input Ionic_Strength from mol/L by multiplying it by 10<sup>3</sup> . ORCA computes _κ_ from _I_ and the solvent temperature _T_ (default 298.15 K), or accepts it directly in Å<sup>_−_1</sup> . For water at 298.15 K, an ionic strength of 0.15 mol/L (a physiological salt concentration) gives _κ_ = 0 _._ 127 Å<sup>_−_1</sup> , a Debye length of 7.8 Å; 1 mol/L gives 3.0 Å. 

! LPB(water) %moist %lpb Ionic_Strength 0.15 # mol/L Temperature 298.15 # K # Kappa 0.127 # 1/Angstrom, instead of the ionic strength end end 

### **Solvation-Layer Interface Condition (SLIC)** 

Fig. 2.18: SLIC: the first solvation layer (shaded) responds differently to positive and negative solute charges. 

A linear dielectric gives the same polarization energy when all solute charges are reversed at fixed cavity geometry. Water instead favors anions over equally sized cations: its hydrogens can approach negative charges more closely than its oxygen can approach positive ones. The solvation-layer interface condition (SLIC) model [187, 188] captures this asymmetry by replacing the standard dielectric boundary condition with 

<!-- Start of picture text -->
�1  − ( ε − 1)  h ( En )� ∂nϕ in = � ε − ( ε − 1)  h ( En )� ∂nϕ out , (2.116)<br><!-- End of picture text -->

with 

<!-- Start of picture text -->
h ( En ) =  α  tanh( βEn − γ ) +  µ, (2.117)<br><!-- End of picture text -->

where _En_ = _−∂nϕ_ in is the total outward normal field of the solute and surface charges just inside the cavity, in atomic units. The parameters control the amplitude ( _α_ ), steepness ( _β_ , in inverse field units), argument shift ( _γ_ ) and offset ( _µ_ ). For nonzero _β_ , the transition is centered at _En_ = _γ_ / _β_ , and _h_ ranges between _µ −|α|_ and _µ_ + _|α|_ . The default _µ_ = _α_ tanh _γ_ ensures _h_ (0) = 0; setting _h_ = 0 everywhere recovers DPCM. 

For a central charge in a sphere, SLIC multiplies the dielectric screening charge by 1/[1 _−_ (1 _−_ 1/ _ε_ ) _h_ ( _En_ )]: negative _h_ weakens solvation, positive _h_ increases it. Phi_Static adds _ϕ_ static _Q_ , the static cavity potential times the net solute charge [188]. It is given in _E_ h/ _e_ and shifts cation and anion energies in opposite directions. MOIST solves the nonlinear equations with Newton’s method and requires 2 _f_ ( _µ_ + _|α|_ ) _<_ 1, where _f_ = ( _ε −_ 1)/( _ε_ + 1). The polarization-energy expression above assumes an approximately piecewise-linear charging response for SLIC, as in the original model [187]. The nonlinear surface equations must still be solved self-consistently at each SCF step. 

Alpha, Beta and Gamma are required in %slic; Mu and Phi_Static are optional. Table 2.101 gives the original water parameters, fitted to explicit-solvent free energies using classical point charges, _ε_ = 80 and solvent-excluded cavities with Lennard-Jones radii scaled by 0.92. Parameters including a static potential for nine solvents are available in the supplementary material of Molavi Tabrizi et al. [188]; their field units and sign convention require conversion before use in MOIST. Those parameters were fitted to experimental ion solvation energies using Born spheres with Shannon–Prewitt crystal radii, rather than the solvent-excluded cavities of the original fit. 

### ℹ **Note** 

Published SLIC parameters were fitted with classical charges and different cavity definitions. Their accuracy with a quantum-mechanical density and a DROP cavity must be validated; quantitative predictions may require reparameterization. 

Table 2.101: SLIC parameters for water from Bardhan and Knepley [187]. The original paper gives _β_ = _−_ 60 with the normal field in units of _e_ /(4 _π_ Å2); in atomic units of the field this is _−_ 60/(4 _πa_ 20<sup>) =</sup><sup>_−_17</sup><sup>_._1 with</sup><sup>_a_0= 0</sup><sup>_._529 Å.</sup> No static potential was used. 

<!-- Start of picture text -->
Parameter Value Keyword<br>α 0.5 Alpha<br>β − 17 . 1 a.u. − 1 Beta<br>γ − 0 . 5 Gamma<br>µ  =  α  tanh  γ − 0 . 231 (default) Mu<br>ϕ static 0 Phi_Static<br><!-- End of picture text -->

<!-- Start of picture text -->
! SLIC(water) ISODENSITY<br>%moist<br>%slic<br>Alpha 0.5 # the parameters of Bardhan and Knepley for water,<br>Beta -17.1 # beta converted to inverse atomic units of the field<br>Gamma -0.5<br>end<br>end<br><!-- End of picture text -->

With these parameters, the cations in Table 2.102 have outward fields and negative _h_ , reducing the magnitude of their solvation energies to 60–70 % of CPCM. The anions have inward fields and positive _h_ , increasing the magnitude by 20–30 %. 

Table 2.102: Charge asymmetry of SLIC: solvation free energies in water (kcal/mol) with CPCM and with SLIC and the parameters of Table 2.101; PBE/def2-SVP, TightSCF, Isodensity-DROP. 

|Ion|CPCM|SLIC|SLIC/CPCM|
|---|---|---|---|
|Na<sup>+</sup>|_−_124_._9|_−_74_._3|0.60|
|NH<sup>+</sup><br>4|_−_85_._4|_−_57_._8|0.68|
|F<sup>_−_</sup>|_−_99_._0|_−_128_._3|1.30|
|Cl<sup>_−_</sup>|_−_77_._6|_−_92_._7|1.20|

Use a smooth cavity such as SvdW-DROP or Isodensity-DROP. The SLIC boundary condition is a function of the normal field at the surface. At inward pointing seams of a vdW cavity, where two spheres intersect, the boundary is close to the molecule and the surface normal flips instantaneously. There, the field-dependent boundary condition has no physical solution; this is most pronounced for anions, whose inward fields already place _h_ near its upper bound _µ_ + _|α|_ . In these cases, the Newton iterations then fail to converge or converge to spurious solutions. 

### **Nonlocal Electrostatics (NLE)** 

Fig. 2.19: NLE: the polarization of the solvent is correlated over the length _λ_ (dashed circles) and fades from the surface into the bulk (bands). 

In a local dielectric, the polarization at a point depends on the field at that point only. In a hydrogen-bonded liquid such as water, neighboring molecular orientations are correlated, so the polarization also depends on the surrounding field. The nonlocal model [189, 190] describes this with a dielectric response kernel _ε_ ( **r** _−_ **r**<sup>_′_</sup> ) and a correlationlength parameter _λ_ . Its response approaches the high-frequency permittivity _ε∞_ for rapidly varying fields and the 

static permittivity _ε_ for slowly varying fields; it therefore screens short-range fields less strongly than a local dielectric with permittivity _ε_ . MOIST solves the three-field boundary system as in NESSie [191]. For a charge _Q_ at the center of a spherical cavity of radius _R_ and solute permittivity 1, the solvation energy is 

<!-- Start of picture text -->
E = 2 Q R 2 � 1 ε − 1 + � ε 1 ∞ − 1 ε � 1 +1  ν � , (2.118)<br><!-- End of picture text -->

with 

<!-- Start of picture text -->
R<br>ν = � ε / ε∞ (2.119)<br>λ .<br><!-- End of picture text -->

The limits _ν ≪_ 1 and _ν ≫_ 1 give the Born energies with _ε∞_ and _ε_ , respectively. The crossover length is therefore _λ_ ~~�~~ _ε∞_ / _ε_ , about 3 Å for water with _λ_ = 20 Å. Ions are thus solvated less strongly than in a local dielectric, and the effect fades with the radius of the ion. Neutral solutes can show a larger relative reduction because their dipolar and higher-multipole fields decay faster than an ion’s monopole field; the magnitude depends on the charge distribution and cavity. Besides _ε_ , the model needs _ε∞_ (Eps_Inf, defaulting to the squared solvent refractive index, 1.78 for water) and _λ_ (Lambda in Å, required), both in %nonlocal. Eps_Solute is the permittivity inside the cavity and should remain at its default of 1 for quantum-mechanical densities. In the local limit _ε∞_ = _ε_ with Eps_Solute 1, the model reduces to IEF-PCM up to differences in surface discretization, and the energy does not depend on _λ_ . 

For water, Hildebrandt et al. [189] fitted _λ_ = 24 _._ 13 Å to the solvation energies of monatomic ions, and NESSie [191] uses _λ_ = 20 Å with _ε∞_ = 1 _._ 8 and _ε_ = 78 as its default for water. These parameter choices are not a general calibration for neutral molecules; for the two neutral examples below, they substantially reduce the polar solvation energy. For other solvents, we are not aware of fitted correlation lengths; _λ_ is then a free parameter of the model. 

! NONLOCAL(water) # also: NONLOCAL-PCM %moist %nonlocal Lambda 20.0 # correlation length in Angstrom (water: 20-24) end end 

Table 2.103 shows the effect of _λ_ = 20 Å on the SvdW-DROP cavity. The ions keep 65–71 % of their IEF-PCM solvation energy, the two neutral molecules only 36–37 %. For comparison, IEF-PCM with _ε_ = _ε∞_ gives 44 % for the ions and 29–31 % for the neutral molecules, so the neutral molecules are close to that limit, whereas the ions are halfway between the two. For the monatomic ions, the sphere formula above with the SvdW radius (Na<sup>+</sup> 2.72, F<sup>_−_</sup> 1.76, Cl<sup>_−_</sup> 2.10 Å) reproduces the computed ratios within a few percent. 

Table 2.103: Nonlocal screening: solvation free energies in water (kcal/mol) with IEF-PCM and with the nonlocal model, _λ_ = 20 Å and _ε∞_ = 1 _._ 78; PBE/def2-SVP, TightSCF, SvdW-DROP. 

|Solute|IEF-PCM|NLE|NLE/IEF-PCM|
|---|---|---|---|
|Na<sup>+</sup><br>|_−_60_._2|_−_42_._6|0.71|
|NH<sup>+</sup><br>4|_−_79_._6|_−_54_._0|0.68|
|F<sup>_−_</sup>|_−_92_._7|_−_59_._8|0.65|
|Cl<sup>_−_</sup>|_−_77_._2|_−_50_._5|0.65|
|Acetamide|_−_9_._8|_−_3_._5|0.36|
|Nitrobenzoic acid|_−_9_._6|_−_3_._6|0.37|

### **DPCM** 

The dielectric PCM (DPCM) [192] is the original PCM. It determines the surface charges from the jump of the normal electric field at the dielectric boundary, i.e., from the normal derivative **v** _n_ of the solute potential, 

<!-- Start of picture text -->
�2 π I  − f AD T� q  =  f A v n, f = ε − 1 (2.120)<br>ε  + 1 .<br><!-- End of picture text -->

DPCM solves this area-scaled form of the equations, DPCM-ORIGINAL the original form as published that is given by 

<!-- Start of picture text -->
� 2 fπ A − 1  − D T� q  =  v n. (2.121)<br><!-- End of picture text -->

Both give the same charges up to the convergence of the solver. DPCM uses the local normal field on the surface, but does not include the volume polarization due to electron density outside the cavity that IEF-PCM and SS(V)PE approximately recover. It is meant for comparisons with the original PCM rather than for production. 

- ! DPCM(water) 

! DPCM-ORIGINAL(water) # also: DPCMORIGINAL 

### **Solver and Integral Settings** 

The continuum models share three technical settings. The defaults are the best choice in almost all cases. 

- **Solver** (Solver in the %pcm subblock) solves the linear equations of the continuum model for the surface charges. iterative (default) uses restarted GMRES with a block-Jacobi preconditioner and needs only matrix–vector products. dense factorizes the matrix once with LAPACK; its cost grows with the cube of the number of surface points. The convergence threshold Solver_Tol follows the SCF energy tolerance (Section _The %moist Block_ ). 

- **Storage** (Storage in the %pcm subblock) decides whether the matrices of the iterative solver are kept in memory. dense (default) stores them, matrix_free recomputes their elements in every iteration: this saves memory for very large systems at a much higher computational cost (Section _Very Large Systems_ ). 

- **ESP integrals** (ESP in %moist) select how the electrostatic potential of the solute at the surface points, and the corresponding contribution of the surface charges to the Fock matrix, are computed. This is usually the most expensive step of a solvation calculation. 

   - exact (default) evaluates the potential exactly at every surface point, i.e., with point-charge integrals. The surface charges themselves remain Gaussian in the equations of the continuum model. 

   - ri approximates the electron density with the auxiliary basis of RI-J and evaluates the potential from it, together with the Coulomb matrix (Split-RI-J). It is faster, and like RI-J, it introduces a small densityfitting error. It needs RI-J (without RIJK, RI-BUPO or COSJ), a direct SCF and an RHF or UHF wave function, and it is not available with the Isodensity-DROP cavity, GOSTSHYP, SLIC, the nonlocal model, DPCM and DPCM-ORIGINAL, which need more than the potential. FASTMOIST switches it on wherever it is available. 

   - gaussian evaluates the interaction of the solute with the Gaussian-smeared surface charges, i.e., with integrals over the Gaussians. These integrals are more expensive than the point-charge integrals of exact; the energy difference depends on the cavity and grid, so gaussian is mainly useful for checking the point-potential approximation. 

%moist ESP ri # exact (default), ri, gaussian %pcm Solver iterative # iterative (default), dense Storage dense # dense (default), matrix_free end end 

### **Solvents** 

MOIST takes the descriptors of the solvents, the dielectric constant, the refractive index and further properties, from its own solvent table, which follows the Minnesota Solvation Database [154]. The available solvents are marked in the MOIST column of Table 2.91; they can also be given by their common aliases. MOIST knows butanonitrile and propanonitrile under the names butyronitrile and propionitrile; ammonia is not available, but can be defined in the %solvent subblock. The solvent is given with the continuum model, ! IEFPCM(water), or for all components at once with ! SOLVENT(water). The %solvent subblock of %moist selects a solvent and changes single descriptors: 

%moist %solvent Name "water" 

Epsilon 78.36 # static dielectric constant Refrac 1.333 # refractive index Temperature 298.15 # K Ionic_Strength 0.0 # mol/L (LPB) end end 

A solvent that is not in the table is defined by its descriptors alone. A bare ! CPCM without a solvent, as in the native CPCM, describes a conductor ( _ε_ = _∞_ ). 

### **Solvation Free Energies (GSOLV)** 

The GSOLV keyword computes the solvation free energy in a single run. ORCA runs the input twice: first in the gas phase without MOIST (as basename_gas), then in solution, starting from the gas-phase orbitals. At the end, it prints the solvation free energy ∆ _G_ solv = _E_ (solution) _− E_ (gas) and splits it into the MOIST energy of each component and the polarization (and, with Opt, the relaxation) of the solute. 

! wr2SCAN D4 def2-TZVP CPCM(water) SVDW-DROP GSOLV 

GSOLV works with single points, with Opt, in which case the geometry is optimized in both phases, and with Opt Freq. With frequencies, ORCA also prints the free energy difference ∆ _G_ solv( _T_ ) with its electronic and thermal parts, in the Ben-Naim convention (the same ideal-gas standard state in both phases, no 1 atm →1 M correction). The frequencies in solution are computed numerically. GSOLV is not available in compound scripts, and with frequencies it requires Opt. 

At the end of the output, the SOLVATION FREE ENERGY (GSOLV) block summarizes both jobs and the decomposition: 

------------------------------------------------------------------------------SOLVATION FREE ENERGY (GSOLV) ------------------------------------------------------------------------------Solvation : IEF-PCM + GOSTSHYP, Isodensity-DROP cavity Solvent : WATER Jobs : orca_gas (gas phase), orca (solution) Geometry : input geometry in both phases Eh kcal/mol E(gas) -20.964420690 E(solution) -20.931699626 moist energy 0.017445165 10.947 IEF-PCM -0.116215073 -72.926 GOSTSHYP 0.133660238 83.873 solute polarization 0.015275899 9.586 dGsolv = E(solution) - E(gas) 0.032721064 20.533 ------------------------------------------------------------------------------- 

### **Limitations and Workarounds** 

The following methods are not yet available with MOIST. ORCA stops with an error that explains the alternative. 

- **Analytic Hessians** : use NumFreq (with GSOLV, ORCA switches automatically). 

- **Analytic gradients of MP2, CI and coupled cluster** (also of double hybrids): use NumGrad. 

- **Relaxed MP2 densities** , orbital-optimized MP2, and orbital-optimized and Brueckner coupled cluster. 

- **CIS, TD-DFT and ROCIS** : there is no linear-response solvation yet. 

- **Analytic electric response properties** (polarizabilities, hyperpolarizabilities): for SCF methods, use the semiNumericalPolarizability compound script with the MOIST keywords in restOfInput, e.g. "MOIST CPCM(water)". The %moist block does not reach its steps (Section _MOIST in Compound Jobs_ ). 

- **NMR shieldings and other magnetic properties with GIAOs** , and the Fermi-contact and spin-dipole spin– spin couplings of an open-shell reference. 

- **CASSCF** and the methods built on it (NEVPT2, …), AUTOCI, MRCI, CIPSI and multireference DLPNO coupled cluster. 

- **QM/MM** , MM, external point charges (%pointcharges), ghost atoms, dummy atoms and embedding atoms, and external methods (ExtOpt): use the native CPCM. 

- **ADFT** , openCOSMO-RS, the external xtb program and xTB’s own ALPB solvation. The native xTB methods (Native-GFN2-xTB, Native-GFN1-xTB) work with MOIST. 

In addition, the TRAH SCF solver is switched off with MOIST. With EOM-CC, the excited, ionized and attached states see the reaction field of the ground state. The faster ESP ri evaluation of the solute potential has its own requirements (Section _Solver and Integral Settings_ ). 

### **Complete Keyword List for MOIST** 

### **Simple Input Keywords** 

Table 2.104: Simple input keywords of MOIST. Which of them switch MOIST on is listed in Section _Getting Started_ ; CPCM, COSMO and the MOISTGRID keywords act only if MOIST is already on. 

|Keyword(aliases)|Description|
|---|---|
|_Cavities_(one per job)||
|SVDW-DROP(SVDW,DROP,SVDWDROP)<br>|SvdW-DROP cavity (default)<br>|
|ISODENSITY(ISODENSITY-CAVITY,|Isodensity-DROP cavity|
|ISODENSITY-DROP,RHO-DROP,||
|RHODROP,ISODENSITYDROP)||
|CFC-DROP(CFC,CFCDROP)|CFC-DROP cavity|
|ISWIG(ISWIG-CAVITY,ISWIG-VDW,<br>ISWIGVDW)|iSwiG cavity|
|SVDW-MT(MT,SVDWMT),CFC-MT|Marching-tetrahedra reference surfaces (single points only, not for|
|(CFCMT)|production)|
|_Continuum models_(each with an optional sol|vent,MODEL(solvent))|
|CPCM,COSMO(CPCMC)|CPCM and COSMO; taken over from the native CPCM when<br>MOIST is on|
|IEFPCM(IEF-PCM),SSVPE(SS(V)PE)|IEF-PCM, SS(V)PE|
|LPB|Linearized Poisson–Boltzmann|
|SLIC|Solvation-layer interface condition|
|NONLOCAL(NONLOCAL-PCM)|Nonlocal electrostatics|
|DPCM,DPCM-ORIGINAL|DPCM in the area-scaled and the original form|
|(DPCMORIGINAL)||
|SOLVENT(name)|The solvent of all components|
|_Pressure models_(Chapter_Pressure Models_)||
|PV(p)|Pressure–volume work at the pressurep(inGPaorbar, e.g.<br>PV(1GPa))|
|GOSTSHYP(p)|GOSTSHYP at thepressurep(inGPaorbar)|
|_Other_||
|MOISTGRID0,MOISTGRID1,|Lebedev grid of the DROP and iSwiG cavities: 86, 110, 170, 302|
|MOISTGRID2,MOISTGRID3,|and 590 points per atom|
|MOISTGRIDREF||
|FASTMOIST|Fast solvation for screening: MOISTGRID0,WLeb_Prune 4and<br>ESP riwhere available (Section_Reducing Cost (FASTMOIST,_<br>_VERYFASTMOIST)_)|
|VERYFASTMOIST|Very fast solvation for large screenings: 50 points per atom,<br>WLeb_Prune 5andESP riwhere available (Section_Reducing_<br>_Cost (FASTMOIST, VERYFASTMOIST)_)|
|GSOLV|Solvation free energy from a gas-phase and a solution job (Section<br>_Solvation Free Energies (GSOLV)_)|
|MOIST|Switch MOIST on without any other MOIST keyword|
|NOMOIST|Switch MOIST offfrom thisjob on ($new_job)|

Without MOISTGRID keywords and without Num_Leb in %moist, the Lebedev grid follows the integration grid: 110, 170, 302 and 590 points per atom with DefGrid1, DefGrid2 (the default), DefGrid3 and REFGRID. 

### **The %moist Block** 

All settings below are optional, except for the parameters marked as required for a model that is used. Values that are not given take the MOIST defaults listed here. The convergence thresholds of the cavity and of the PCM solvers follow the SCF energy tolerance: for each of them, ORCA takes the MOIST default or max(10<sup>_−_13</sup> _,_ min(5 _×_ 10<sup>_−_10</sup> _,_ 10<sup>_−_2</sup> TolE)), whichever is tighter. The switches (Do_<model>, Do_PV, Do_GOSTSHYP, Debug, Print_Timing) take true or false only. Every subblock starts with %name and ends with its own end. 

The block is shown in four parts below; all keywords and subblocks belong to the same %moist block and can be mixed freely. 

### **General Settings** 

The cavity type, the continuum models, the solvent and the parallelization. 

|%moist<br># --- cavity <br>|------------<br>|---------------------------------------------------------<br>|
|---|---|---|
|Cavity<br>Num_Leb<br>RadiiSet|svdw<br>194<br>gauss|# svdw (default), isodensity, cfc, iswig, svdw_mt, cfc_mt<br># Lebedev points per atom; default from the grid<br># gauss (default), orca_radii, cpcm_radii, cosmo_radii,<br># smd, bondi, d3|
|Scale_Gauss<br>Radius[8]|1.2<br>1.9|# scaling of the radii, with RadiiSet orca_radii only<br># radius of element Z in Angstrom|
|AtomRadii(0,|2.1)|# radius of atom i (counting from 0) in Angstrom|
|# --- compon|ents --------|---------------------------------------------------------|
|PCMType|iefpcm|# cpcm, cosmo, iefpcm, ssvpe, lpb, slic, nonlocal,<br># dpcm, dpcm_original|
|Do_CPCM<br>Do_COSMO|false<br>false|# or switch the models on (true) or off (false)|
|Do_IEFPCM<br>Do_SSVPE<br>Do_LPB|true<br>false<br>false||
|Do_SLIC|false||
|Do_NONLOCAL<br>Do_DPCM|false<br>false||
|Epsilon|78.36|# dielectric constant, default from the solvent|
|# --- parall|elization ---|---------------------------------------------------------|
|NThreads|4|# threads of MOIST; default: the cores of the ORCA ranks<br># set to 1 to disable parallelization|
|%solvent||# the solvent|
|Name<br>Epsilon|"water"<br>78.36|# any name or alias of the solvent table, or "conductor"<br># static dielectric constant|
|Refrac|1.333|# refractive index|
|Temperatur|e<br>298.15|# K (LPB)|
|Ionic_Stre<br>end<br>end|ngth 0.0|# mol/L, 1:1 electrolyte (LPB)|

### **Cavity Settings** 

One subblock per cavity construction; each applies only to its own cavities. 

|%moist|||
|---|---|---|
|%drop||# the DROP cavities (svdw, cfc, isodensity)|
|Tolerance|1e-10|# tolerance of the construction|
|Proj_Level|3|# projection: 3 (default) or 9 (difficult cases)|
|Proj_MaxIter|150|# iterations of the projection|
|WLeb_Prune|2|# 0 (off) to 5: smoothly remove points of small weight|
|All_Properties|false|# compute all optional surface properties|
|||# will only be printed with higher print level|
|SvdW_Blend_K|5.5|# SvdW: sharpness of the blend (larger: sharper features)|
|SvdW_Blend_1b|1.0|# SvdW: one-body weight|
|SvdW_Blend_2b|0.0|# SvdW: two-body weight|
|SvdW_Blend_3b|3.0|# SvdW: three-body weight|
|CFC_A1|-15.0|# CFC: atomic-term exponent|
|CFC_A2|-9.0|# CFC: pair-term exponent|

CFC_C 5.0 # CFC: pair-term coupling Isodensity_Rho 1e-3 # Isodensity: isovalue in a.u. Isodensity_Backend moist # Isodensity: density from MOIST (default) or ORCA end %mt # the marching-tetrahedra cavities (svdw_mt, cfc_mt) Spacing 0.2 # bohr, cell size of the mesh Target_Area 0.35 # bohr^2, area per surface point Area_Tolerance 0.1 # relative tolerance of the patch areas Gaussian_Scale 4.9 # initial Gaussian width scale Weight_Cutoff 1e-12 # smallest kept switch value # and the SvdW_* and CFC_* settings of %drop end %iswig # the iSwiG cavity Cut_F 1e-10 # smallest kept switching value Cut_A 0.0 # bohr^2, smallest kept area; replaces Cut_F if > 0 end end 

### **Continuum-Model Settings** 

The solute potential, the solvers and one subblock per model. 

|%moist<br>ESP<br>exa|ct|# solute potential: exact (default), gaussian, ri|
|---|---|---|
|%pcm||# the solvers of the continuum models|
|Storage|dense|# dense (default) or matrix_free|
|Solver|iterative|# iterative (GMRES, default) or dense|
|Solver_MaxIter|1000||
|Solver_Restart|100|# Krylov dimension before a restart|
|Solver_Tol|5e-10|# relative residual|
|Newton_Tol|1e-10|# SLIC only: nonlinear residual|
|Newton_MaxIter|50|# SLIC only: Newton iterations|
|end|||
|%iefpcm||# one subblock per model: %cpcm, %cosmo, %iefpcm, %ssvpe,|
|Epsilon|78.36|# %lpb, %slic, %nonlocal, %dpcm, %dpcm_original;|
|end||# Epsilon for this model only|
|%lpb|||
|Ionic_Strength|0.15|# mol/L; required unless Kappa is given|
|Temperature|298.15|# K|
|Kappa|0.127|# 1/Angstrom, inverse Debye length; replaces Ionic_Strength|
|end|||
|%slic||# h(E_n) = alpha tanh(beta E_n - gamma) + mu|
|Alpha|0.5|# required; the values are those of Bardhan and|
|Beta<br>-|17.1|#<br>Knepley for water, Beta in inverse atomic|
|Gamma<br>|-0.5|#<br>units of the field|
|Mu|...|# default alpha tanh(gamma)|
|Phi_Static|0.0|# Eh/e, adds Phi_Static times the solute charge|
|end|||
|%nonlocal|||
|Lambda|20.0|# Angstrom, correlation length; required (water: 20-24)|
|Eps_Inf|1.78|# high-frequency permittivity, default Refrac^2|

(continued from previous page) Eps_Solute 1.0 # permittivity inside the cavity end end 

### **Pressure-Model Settings** 

The pressure models of Chapter _Pressure Models_ . 

%moist Do_PV false # pressure-volume work Do_GOSTSHYP false # GOSTSHYP Pressure 1.0 # GPa, for pV and GOSTSHYP PV_Pressure 1.0 # GPa, for pV only GOSTSHYP_Pressure 1.0 # GPa, for GOSTSHYP only end 

A %cpcm subblock inside %moist belongs to MOIST’s CPCM model and takes Epsilon only; a %cpcm block outside %moist is the native one and cannot be combined with MOIST. A subblock applies only to its cavity or model: %drop only to the DROP cavities, %mt only to the marching-tetrahedra cavities, %iswig only to iSwiG, %pcm only if a continuum model is used, and a model’s subblock only if that model is used. Solvent is not a keyword of %moist itself; the solvent is given in the %solvent subblock or with ! SOLVENT(name). 

