# **10.3 Units and Conversion Factors** 

Internally the program uses atomic units. This means that the unit of energy is the Hartree (Eh) and the unit of length is the Bohr radius ( _a_ 0). The following conversion factors to other units are used: 

Table 10.2: Conversion factors used in ORCA. 

|1 Eh|=|27.2113834 eV||
|---|---|---|---|
|1 eV|=|8065.54477 cm<sup>_−_1</sup>|= 23.0605 <sup>kcal</sup><br>mol|
|1 cm<sup>_−_1</sup>|=|29979.2458 MHz||
|1_a_0|=|0.5291772083 A||
|1 a.t.u.|=|2.4188843 10<sup>_−_17 </sup>s||

**APPENDIX** 

**A** 

# **DETAILED CHANGE LOG** 

# **A.1 New Features** 

- **ADFT** 

   - Implementation of RI-RPA@ADFT for energies, relaxed densities and analytical gradient. 

- **AUTOCI** 

   - Renormalized Internally-Contracted Multireference Coupled Cluster Theory. 

   - Magnetic properties and quasi-degenerate perturbation theory using energies from all MR theories (gtensor, ZFS, …). 

   - NEVPTX: arbitrary-order NEVPT(SD) correction. 

   - RI for energy calculations with all of the methods: TrafoStep RITrafo, RIJK/RIJCOSX. 

   - Restricted virtual/occupied window. Allows “Frozen Natural Orbital” type calculation. 

   - Average natural orbitals for SORCI protocol (compound script). 

   - RHF/UHF-CC2 and CC3 analytic gradients. 

   - RHF/UHF-CC2 and CC3 2nd-order response (polarizabilities, NMR shielding, EPR g-tensor, orbital hyperfine …). 

   - CC EPR g-tensor based on CGO and unrelaxed densities. 

   - CC EPR g-tensor exact 2el contribution to PSO term (in addition to SOMF and Zeff). 

   - CC EPR A-tensor (HFCC) NucOrb contribution. 

   - CC EPR D-tensor (ZFS) spin-spin contribution. 

   - CCSD NMR J-Coupling (Fermi Contact). 

_Note: CC refers to CC2, CCSD, CCSD(T) and CC3. ZFS spin-spin coupling is also available with CCSD[T] and CCSDT. J-Coupling is available only with CCSD._ 

- EOM-CCSD: 

∗Implemented RHF and UHF AUTOCI-EOMCCSD energy and gradients. 

∗Absorption intensities through connection to OPS tool. 

∗Root tracking for excited state geometry optimization. 

- **Basis Sets** 

   - Property-energy consistent basis sets pecS-n (n = 1-2), aug-pecS-n (n = 1-2), and pecJ-n (n = 1-2). 

   - MP-SVP basis set. 

   - DH-SVPD basis set. 

   - (augmented-)SIGMA basis sets ((aug-)SIGMAXZ2, X = D, T, Q). 

   - Reduced (augmented-)SIGMA basis sets ((aug-)SIGMAXZ0, X = D, T, Q). 

   - STO-3G for Xe. 

   - Grimme’s minimal basis set qavg-vSZPs (non-adaptive variant) (!qavg-vSZPs). 

   - Weigend’s large-core lcecp-k-XVP (k = 1, 2, 3) basis sets for the lanthanides. 

   - Added cc-pVXZ (X = D, T, Q) for K (Z = 19). 

   - Extended cc-pVDZ-DK3 to cover Cs-Lu and Fr-Lr. 

   - Extended cc-pVXZ-DK3 (X = T, Q) to cover In-Xe, Cs-Lu, Tl-Rn, and Fr-Lr. 

   - Added cc-pVXZ-X2C (X = D, T, Q) for K, Ca, Rb, Sr, Cs, Ba, Fr, Ra, La-Lu, and Ac-Lr. 

   - Basis set families for four Hamiltonians (<ham> = NR, DKH, X2C, ZORA), with at least DZ, TZ and QZ: 

   - ∗ GARC-ANO(n)-<ham>: large ANO basis sets, n = 1-5. 

   - ∗ GARC-nz-<ham>: smaller def2-based ANOs (n = SZ, DZ, TZ, QZ). 

   - ∗ PARC-nZVP-<ham> (n = D, T, Q): ANO essential part with uncontracted, extended primitive polarization sets. 

   - ∗ adef2-<cp>nZVP<D>-<ham>: recontracted def2 bases with provision for diffuse and core polarization functions (n = D, T, Q). 

   - ∗ <c>ep-VnZ<D>-<ham>: extended polarization basis sets with adef2 core and PARC polarization (RECOMMENDED), n = D, T, Q. 

   - ccano-nZ: ANO basis sets based on cc primitives. 

   - acc-pVnZ: ANO essential basis sets with cc-pVnZ polarization functions. aug- and pw extensions also present. 

- **CASSCF** 

   - MRPT2 implementation: 

   - ∗Linearized Adiabatic Connection (AC0). 

   - ∗N-Electron Valence State Perturbation Theory within Singles (NEVPTS). 

   - Manual diagonal energies may now be input in Eh, eV, or cm^-1 for QDPT. 

   - Implemented AC0/NEVPTS: 

   - ∗Linearized adiabatic connection (AC0), both RI and NoRI version. 

   - ∗N-electron valence state perturbation theory within singles (NEVPTS), both RI and NoRI version. 

   - ∗Full-rank AC0 with ICE-SCF reference. 

   - ∗Full-rank NEVPTS with ICE-SCF reference. 

   - FCIDUMP export without solving the CI / SCF problem (dry run). 

   - Orbital entropy analysis. 

   - Mutual correlation analysis. 

   - Initial-final active orbital analysis. 

- **CIS** 

   - Implementation of the analytical excited state Hessian for the Tamm-Dancoff approximation for HF, DFT, CPCM. 

- **Compound** 

New AutoDeltaSCF class for automated calculations of DeltaSCF spectra: 

- ∗Spin-unrestricted DeltaSCF spectra with and without spin purification including singlet and triplet transitions. 

**Appendix A. Detailed Change Log** 

      - ∗Spin-restricted open-shell Hartree-Fock DeltaSCF spectra including singlet and triplet transitions. 

      - ∗Generalized Mulliken-Hush diabatic couplings can be evaluated with the DeltaSCF spectra. 

- **CrystalPrep** 

   - Completely rewrote the codebase, improving output quality, problem and procedure reports, and overall performance. 

   - Implemented a new analytical approach for charge neutralization. 

   - Redesigned the unit-cell and supercell generation algorithms. 

   - Corrected symmetry operations for several space groups. 

   - Updated the internal symmetry database. 

   - Fixed XYZ file format handling. 

   - Improved CIF parser robustness and fixed related issues. 

   - Reworked the layer-splitting scheme. 

   - Introduced new Auto QC and Auto ECP schemes that automatically assign regions based on unit-cell shape. 

   - Refactored DoMolecularFragments to prevent bond breaking across unit-cell boundaries. 

- **CSF-ROPT2** 

   - Implementation of the second order Restricted Open-Shell Perturbation Theory method that can be applied to arbitrary CSF wave functions. 

- **DeltaSCF** 

   - Transition density matrices of non-orthogonal DeltaSCF states. 

   - Transition dipole moments and corresponding oscillator strengths in dipole length representation. 

   - Generalized Mulliken-Hush diabatic couplings. 

   - Gradient expansion and Davidson update preconditioners. 

   - Option to set freeze-and-release constraints manually. 

   - Freeze-and-release method is now the default. 

- **DFT** 

   - Skala functional available in ORCA for the energy and its analytical gradient w.r.t. nuclear displacements. 

   - RIJK Hessians for range-separated functionals. 

   - LibXC: 

      - ∗Updated LibXC to version 7.1.2. 

      - ∗New simple input keywords for LibXC functionals, including COACH, LAK, SSB, CF22D, FX175WPBE, and many more. 

      - ∗Added simple input keywords !LibXC(B97-3c) and !LibXC(wB97X-2). 

- **DHS** 

   - Developed a new method to obtain first-order saddle point geometries based on Dewar-Healy-Stewart ideas. 

- **DLPNO-CCSD(T)** 

   - Included new keywords for higher accuracy: 

      - ∗ NormalPNO/2026 

∗ TightPNO/2026 

- **EDA-NOCV** 

**A.1. New Features** 

   - Added optional BSSE correction. 

   - EDA support for Atomic Decomposition of London Dispersion (EDA-ADLD): Added atom-wise decomposition of dispersion-energy changes between the adduct and its fragments, supporting D2, D3, D4, NL, and SCNL dispersion corrections. 

   - Improved orbital interaction energy integration: Added mid-point, Simpson’s and Boole’s rules approximation selection through the ORBITAL_APPROX keyword. Simpson’s rule is the default. 

   - Configurable NOCV output: Added the NOCVPrint keyword to control the number of NOCV pairs saved to the density file. 

- **Energy Decomposition** 

   - ADLD support extended to non-local functionals (ADLD(NL)). 

   - Implemented CovaLED for open-shell systems. 

- **ESD** 

   - Enabled the use of non-Hermitian orca_mdci methods in ESD under the right solution approximation. 

- **External Methods** 

   - Extended the ExtOpt interface to analytic Hessians. 

   - Enabled External/QM2 and External/MM gradients with electrostatic embedding. A .pcgrad file is also expected from the external program. 

- **Geometry** 

   - Added support for MOL/SDF file formats. 

   - Improved PDB file storage performance. 

   - **Breaking:** Moved the GhostFrags definition to the %frag block. 

- **Geometry Optimizations and Scans** 

   - Extended modify_internal to geometry optimizations. 

   - Extended redundant internal coordinates to Generalized Redundant Coordinates. 

   - Extended constrained optimizations and scans to Generalized Redundant Coordinates. 

   - Added the SCHLEGEL initial Hessian. 

- **IRC** 

   - Enabled mass-weighted coordinates. 

   - Added the LQA step and the Bulirsch-Stoer corrector step. 

   - Added multiple Hessian update methods: 

      - ∗Analytical recomputation. 

      - ∗Numerical recomputation. 

      - ∗Ruedenberg update. 

      - ∗Murtagh-Sargent (SR1) update. 

      - ∗Powell-Symmetric-Broyden (PSB) update. 

      - ∗Bofill update. 

   - Refactored the output. 

   - Added a gradient-step (gstep) convergence criterion. 

   - Added predefined convergence thresholds: LooseIRC, NormalIRC, TightIRC and VeryTightIRC. 

   - Added a ReportProfile output file. 

• **MD** 

**Appendix A. Detailed Change Log** 

   - Support for periodic boundary conditions in the MD module for orca_mm. 

- **MDCI** 

   - UHF IP-EOM-DLPNO. 

   - UHF IP-EOM: Dyson orbitals for DoAlpha/DoBeta. 

   - UHF IP-EOM-DLPNO: Dyson orbitals for DoAlpha/DoBeta. 

- **MM** 

   - Implemented Smooth particle mesh Ewald algorithm for periodic boundary conditions. 

- **MOIST** 

   - Added the Modular and Open-source Implicit Solvation Toolkit (MOIST), enabled with MOIST, FASTMOIST, VERYFASTMOIST, GSOLV, SOLVENT(name) or a %moist block. NOMOIST switches it off for later jobs. 

      - ∗Cavities: SVDW-DROP (default), ISODENSITY, ISWIG, CFC-DROP, SvdW-MT and CFC-MT. Surface grids MOISTGRID0 to MOISTGRID3 and MOISTGRIDREF. 

      - ∗Solvation models: IEFPCM, SSVPE, LPB, SLIC, NONLOCAL, DPCM and DPCM-ORIGINAL, all with analytic gradients. 

      - ∗Pressure models: pressure-volume work (PV(p)) and GOSTSHYP(p), both with analytic gradients. 

      - ∗Solvation free energies: new !GSOLV keyword computes Delta G_solv in a single input, split by MOIST component and solute polarization. 

- **MP2** 

   - RIJKMP2 efficient dedicated implementation (energies, gradients, orbital optimization, RHF, UHF and high spin ROHF). 

- **Properties** 

   - RIJK Hessian (RHF and UHF). 

   - Calculation of the polar surface area (PSA). 

   - Raman spectra: 

      - ∗XC grid point and grid weight derivatives for polarizability gradient (new default). 

      - ∗Improved printing: Provide polarizability derivatives w.r.t. normal modes in output. 

      - ∗Second-order algorithm for polarizability gradient (free of geometric response). 

      - ∗Option to provide .hess file on input. 

   - SCF Linear Response: SOC0 approach to the second-order A-tensor contribution (on by default, option to use conventional approach). 

   - CASSCF Linear Response: 

      - ∗Pople, DIIS, CG, and Davidson linear equation solvers (Davidson is default). 

      - ∗Additional support for CI solvers: CSF-ICE, ACCCI, and CFGCI. 

   - Implemented analytical gradient of Aiso and Adip hyperfine coupling for HF and DFT. 

   - QDPT and Magnetic Properties: 

      - ∗Unified QDPT magnetic properties driver for multireference electronic structure methods. 

      - ∗Extension of the QDPT driver to fully internally contracted multireference methods within the AUTOCI framework. 

      - ∗Support for FIC-NEVPT2, FIC-NEVPT3, FIC-NEVPT4(SD), FIC-MRCI and related multireference correlation methods. 

**A.1. New Features** 

∗Calculation of g-tensors, zero-field splitting, magnetization, magnetic susceptibility and magnetic circular dichroism (MCD) within the unified QDPT framework. 

   - Dynamic polarizabilities with dipole-quadrupole and quadrupole-quadrupole electric perturbations. 

   - Various norm options (Frobenius, Maximum, Manhattan) for checking convergence. 

   - Relativistic NTOs and NDOs: 

      - ∗Natural transition orbitals (NTOs) from complex spin-orbit-coupled transition densities. 

      - ∗Natural difference orbitals (NDOs) from relativistic state and difference densities. 

      - ∗Analytical phase optimization for real-component maximization of complex transition densities. 

      - ∗Real-projected singular value decomposition for relativistic NTOs. 

      - ∗Real-symmetric diagonalization of relativistic difference densities for NDOs. 

      - ∗Export of relativistic NTOs and NDOs to .gbw files for visualization and chemical interpretation. 

- **Property File** 

   - Stored _< S_<sup>2</sup> _>_ value in SCF_Energy. 

   - Stored number of SCF iterations in SCF_Timings. 

- **RI-RPA** 

   - Implementation of Resolution of the Identity-Random Phase Approximation Correlation: 

      - ∗RI-RPA with KS and HF reference orbitals: relaxed densities and analytical gradient. 

      - ∗RI-RPA with Goerling’s sigma-functionals: energies, relaxed densities, and analytical gradients. 

      - ∗RI-RPA with implicit solvent models (CPCM and SMD): energies, relaxed densities and analytical gradient. 

- **SCF** 

   - Included frozen core and anti-core orbitals for SCF optimization (TRAH). 

   - Implementation of the magnetizability at the SCF level including DFT, meta-GGA, CPCM, ECPs and point charges (RHF and UHF). 

   - Implementation of a family of SCF solvers: SmartSCF, SmartSCF(AH), SmartSCF(BFGS). 

   - Implementation of PModel+ guess. 

   - Implementation of PAtom2 guess for the entire periodic system (excluding f-elements). 

   - New RIJK machinery with improved performance for energies and gradients. 

   - Improved ECP integrals, Analytic ECP integrals for Hessian and CP-SCF geometric perturbations. 

   - New Obara-Saika integral engine with improved performance for GC and SEG basis sets, including additional kernels for GIAO, SOC, GAUGE and SS integrals and their first derivatives. 

   - New COSX26 implementation for energy, gradient, and SOMF. 

   - New COS-BUPO/J linearly scaling seminumerical chain-of-spheres method for the Coulomb interaction in Hartree-Fock and density functional theory by combination with hierarchical multipole approximation (BUPO) for the long-range interactions. 

   - Included connection to NVIDIA cuEST for RIJK. 

- **Solvation** 

   - Generation of Sigma profiles in ORCA/openCOSMO-RS calculations. 

   - Calculation of sigma moments (up to 6th order) and HB acceptor/donor moments (up to 4th order). 

   - Maximum number of atoms per ring increased from 12 to 24 for ORCA/openCOSMO-RS calculations. 

- **SURFF** 

**Appendix A. Detailed Change Log** 

   - Implementation of Simple, Universal and Robust Force Field. 

   - Fully integrated with GOAT, DOCKER, SOLVATOR, MD and QM/SURFF for energy and gradient calculations. 

- **Miscellaneous** 

   - RITrafo modes for CP-SCF, TD-DFT, GIAO RHS and other parts, speeding up calculations for medium size molecules. 

# **A.2 Improvements** 

- **AUTOCI** 

   - Reduced memory footprint. 

   - NEVPT4(SD): on-the-fly 4-RDM algorithm “D4Step Efficient”. 

   - Enabled implicit solvation (CPCM) for the CASSCF based methods. 

   - FIC-CEPA-0/ACPF unrelaxed 1-RDM. 

   - Improved performance of CC GIAO-NMR shielding. 

   - Better parallelization in (T) energy, gradient, properties. 

   - Improved solver convergence and added a new GMRES solver. 

- **AVAS** 

   - NEl and NOrb are now written to the GBW file, which improves restart capabilities of MR calculations. 

- **Basis Sets** 

   - Raised maximum angular momentum limit for AutoAux to 10. 

- **CASSCF** 

   - Improved performance of transition moment calculations, including those in the QDPT driver. 

   - Changed default CI guess: the previous CI vector is reused as guess for the next CI cycle when the solution is good enough (keyword: RIter/Restart_GTol). 

   - SA-CASSCF with NRoots = NCSF now runs through configuration-averaged Hartree-Fock (CAHF). 

   - RIJK CONV with two different auxiliary basis sets, e.g., !RIJK CONV def2-TZVP/C /JK. 

   - Extended orbital gradient printing for each state with %casscf printGState. 

   - Nel and Norb always overrule what has been provided in GBW file. 

   - If Nel and Norb were not specified, those parameters are read from GBW file. 

   - Added conventional-integral mode Conv for TRAH-CASSCF (integral transformation and Fock matrices). 

   - Removed storage bottlenecks in DLPNO-NEVPT2 for larger systems. 

- **DFT** 

   - For SCS DHDFs (e.g., SCS-wB2GP-PLYP, SOS-PBE-QIDH), the indirect SCS parameters for the CIS(D) correction are now also used for the ground state MP2 correction. 

   - Allowed overriding NLb/NLC for LibXC functionals via the input. 

- **EDA-NOCV** 

   - CPCM cavity handling: Improved consistency between CPCM solvation and BSSE settings. Ghost atoms contribute to the cavity construction with BSSE TRUE, while fragment-specific cavities are used with BSSE FALSE. 

**A.2. Improvements** 

   - Fragment basis and orbital correspondence: Improved handling of differences in basis-function ordering between fragments and the adduct, particularly for calculations with BSSE FALSE. 

   - Extended output and diagnostics: Added more detailed reporting of EDA-NOCV settings and additional consistency checks for energy decomposition, orbital contributions, dispersion, and fragment references. 

- **F12** 

   - Enabled maximum number of iterations in the F12 via %method F12CABSSingles_MaxIter. 

- **Fragmentator** 

   - FragProc Aminoacids now detects SEM. 

- **Geometry** 

   - Extended support for PDB file written in hybrid-36 and wrap-around formats. Multiscale calculations are able to write PDB in the same formats. 

- **Geometry Optimizations and Scans** 

   - Updated thresholds set from block input to mirror the simple keywords. 

   - ActiveAtoms are no longer limited to MM, QM/MM. 

- **Localization** 

   - Consistent sorting of intrinsic atomic orbitals (IAO). 

   - For IAOs switch automatically to ECP minimal basis if orbital basis has ECP. 

- **MD** 

   - Faster checking for overlapping atoms during MD, particularly in large systems, including periodicity. 

- **MDCI** 

   - UHF IP/EA EOM + DLPNO: improvement on Davidson solver in canonical and DLPNO. 

- **PAL** 

   - Generalized the PALn and PALn(kxj) keywords. 

- **Plot** 

   - Option to change box boundaries in interactive menu. 

- **Properties** 

   - g-ROHF improvements including excited states, response and gradients (including ROKS gradient). 

   - Improved numerical stability on SCF and CASSCF Linear Response Properties. 

   - CASSCF Linear Response Properties: 

      - ∗User choice to store property gradient and response solution vectors on disk or in memory (default is in memory). 

      - ∗Output response parameter and perturbation information. 

      - ∗General performance improvements. 

   - Added a check that the number of Kramers pairs makes sense for the requested property. 

   - Unified treatment of non-relativistic and relativistic transition and state densities across supported multireference methods. 

   - Improved analysis and visualization of spin-orbit-coupled electronic states. 

- **Property File** 

   - Improved performance of property file I/O. 

- **RI-RPA** 

   - Faster RI-RPA energy calculations. 

**Appendix A. Detailed Change Log** 

- **SCF** 

   - Updated the SCF thresholds set from block input to mirror the simple keywords. 

- **VPT2** 

   - Introduction of user-defined thresholds for de-perturbation of Fermi resonance denominators and minimum frequency cutoff. 

- **Wall Potentials** 

   - Reflective wall potentials. 

- **xTB** 

   - New !g-xTB simple input keyword to access the g-xTB method through the xtb interface. 

- **Miscellaneous** 

   - New default configuration-based CI solver for CASSCF, RASCI and ICE. 

# **A.3 Changes to Defaults** 

- **CASSCF** 

   - The previous CI vector is now reused as guess for the next CI cycle when the solution is good enough (keyword: RIter/Restart_GTol). 

- **DeltaSCF** 

   - Freeze-and-release method is now the default. 

- **IRC** 

   - Modified the default convergence thresholds. 

   - The initial step now defaults to the LENGTH option. 

- **Numerical Frequencies** 

   - NumHessTransInvar is now switched off for charged molecules (unless explicitly requested). 

- **Properties** 

   - g-tensor default changed to center of spin density. 

   - Raman spectra: XC grid point and grid weight derivatives are now used by default for the polarizability gradient. 

   - SCF Linear Response: SOC0 approach is now used by default for the second-order A-tensor contribution. 

   - CASSCF Linear Response: Davidson is now the default linear equation solver. 

- **SCF** 

   - Default SOMF changed to “same approximation as in SCF” (e.g., RIJK-SOMF, RIJCOSX-SOMF). 

- **Miscellaneous** 

   - Configuration-based CI solver is now the default for CASSCF, RASCI and ICE. 

# **A.4 Bug Fixes** 

- **ANISO** 

   - **Breaking:** Changed input keyword Plot to DoPlot in accord with other modules. 

- **AUTOCI** 

   - Fixed AUTOCI crash due to divide by zero occurrence during the batching. 

   - Fixed AUTOCI crashes due to buffer overflow for larger active spaces. 

**A.3. Changes to Defaults** 

   - Fixed renaming and JSON parsing of 2RDMs. 

- **AVAS** 

   - Fixed multi-system (multi-fragment) AVAS. 

- **CASSCF** 

   - Fixed 1e integrals print to follow the %output request. 

- **CIS** 

   - Fixed NRoots>NGuessMat case. 

   - Fixed swapped X and Y SOCME values at large print levels. 

- **D4 Correction** 

   - Fixed D4 with point charges. 

- **DeltaSCF** 

   - Fixed manually set target saddle point order for GMF. 

   - Fixed core-ionized states. 

   - Fixed evaluation of double excitations in an RHF/RKS framework. 

- **DFT** 

   - Fixed P86 correlation GGA functional to use the correct underlying LDA correlation functional (PZ81). 

   - Fixed crash of B97-3c GIAO calculations with error “Exchange functional cannot be used with XCFun”. 

   - Fixed error in multi-batch Hessian caused by special functionals like r2SCAN and large grids producing wrong frequencies. 

   - Fixed current density in GIAO response with meta-GGA functionals. 

   - Fixed RIJK gradients for range-separated functionals. 

- **DMRG** 

   - Fixed undefined pointer logic in BLOCK code that led to erratic crashes / run-time behavior. 

- **EDA-NOCV** 

   - Fixed reading of fragment MP2 density files for double hybrids in open-shell EDA calculations. 

- **ELPROP** 

   - Fixed a crash when BaseName was too long. 

   - Fixed crash for atomic electric properties with PGC. 

- **ESD** 

   - The calculation now aborts early if the B88 third functional derivative is requested without LIBXC. 

- **External Methods** 

   - Fixed .engrad file to be consistent with the final gradient printed in the output. 

- **Geometry Optimizations and Scans** 

   - Fixed restarts from .carthess files in !OPT and !COPT. 

   - Added validation of atom indices in %geom constraints. 

   - Fixed triplet-triplet CI optimization using TDDFT. 

- **LeanSCF** 

   - Fixed final COSX ROHF energy calculation with user-defined CSFs (ROHF_CASE User_CSF) and larger (final) grids. 

- **MD** 

**Appendix A. Detailed Change Log** 

   - Fixed a bug in well-tempered metadynamics which caused hill sizes to be tiny. 

- **MDCI** 

   - Fixed RHF STEOM (and DLPNO) singlet NTOs being overwritten by triplet NTOs (DoSTEOMNatTransOrb and DoTriplet are true). 

   - Fixed amplitude ordering in UHF CVS-IP + STEOM. 

   - Fixed crash for NTO in STEOM + DoSimpleDens. 

   - Fixed NTO in ADC(2) by removing forced symmetrization. 

- **MM** 

   - Fixed the analytical gradient of anglesUB. 

- **NEB** 

   - Fixed missing CI_converged and TS_converged files for QM/Active regions when using XYZ files. 

   - Fixed restarts from .gbw files. 

   - Fixed NEB_Restart_GBW when the .gbw files were not generated by a previous NEB run. 

   - Fixed quaternion rotation with S-IDPP initial path search. 

- **Numerical Frequencies** 

   - Fixed numerical frequencies for SC-NEVPT2. 

   - Fixed numerical frequencies for Reduced TGeneralCI objects. 

- **Parallelization** 

   - Fixed parallel FMM analytical gradient. 

   - Fixed random crashes in orca_eda caused by I/O race condition. 

   - Fixed crash in MDCI in case of unconverged iterations. 

- **PNMR** 

   - Fixed segfault if one of the input tensors is missing from the property file. 

- **Properties** 

   - Fixed printing of density container contents when Aorb is only done with relaxed CC/MP2 density. 

   - Fixed crash for QuadrupoleAtom and missing output for PolarAtom by activating the global electric property with the atomic one. 

   - Fixed CASSCF Linear Response A-tensor for case where nuclei were not chosen in order. 

   - Fixed calculations when QDPT + linear response to a real perturbation requested. 

- **Property File** 

   - Fixed storage of TD-DFT triplet states. 

   - Fixed IRREP stored in SCF_Energy. 

- **QM/MM** 

   - Fixed missing energies in QM/MM XYZ output files. 

   - Fixed segfault for PCDTrim in QM/MM calculations. 

   - Calculation now aborts if parsing of charges fails. 

- **Solvation** 

   - Fixed analytic ROHF CPCM gradients. 

- **VPT2** 

   - Fixed de-perturbation scheme in case of Fermi resonances. 

**A.4. Bug Fixes** 

- **Miscellaneous** 

   - Fixed erroneous partial matches of simple input keywords. 

   - Fixed crash in RI integral loops for l>7 in the aux basis. 

   - Fixed crash in COSX with cc-basis sets caused by error in memory estimation. 

   - Fixed crash in DLPNO_Openshell caused by missing StorageType Shared. 

**Appendix A. Detailed Change Log** 

**APPENDIX B** 

# **PUBLICATIONS RELATED TO ORCA** 

**The generic references for ORCA are:** 

- Neese, Frank. The ORCA program system. _Wiley Interdiscip. Rev. Comput. Mol. Sci._ , **2012** , 2 (1), 73–78. DOI: http://doi.wiley.com/10.1002/wcms.81. 

- Neese, Frank. Software update: the ORCA program system, version 4.0. _Wiley Interdiscip. Rev. Comput. Mol. Sci._ , **2018** , 8 (1), e1327. DOI: http://doi.wiley.com/10.1002/wcms.1327. 

- Neese, Frank. Software update: The ORCA program system—Version 5.0. _Wiley Interdiscip. Rev. Comput. Mol. Sci._ , **2022** , 12 (5), e1606. DOI: 10.1002/wcms.1606. 

- Neese, Frank. Software Update: The ORCA Program System—Version 6.0. _Wiley Interdiscip. Rev. Comput. Mol. Sci._ , **2025** , 15 (2), e70019. DOI: 10.1002/wcms.70019. 

- Neese, Frank; Wennmohs, Frank; Becker, Ute; Riplinger, Christoph. The ORCA quantum chemistry program package. _J. Chem. Phys._ , **2020** , 152 (22), 224108. DOI: 10.1063/5.0004608. 

Please do not only cite the above generic reference, but also cite in addition the original papers that report the development and implementation of the methods you have used in your studies! The following publications describe functionality implemented in ORCA. We would highly appreciate if you cite them when you use the program. 

# **B.1 Method development** 

## **B.1.1 2026** 

1. Wittmann, Lukas. MOIST: The Modular and Open-source Implicit Solvation Toolkit. Computer software, Zenodo, **2026** . DOI: 10.5281/zenodo.23473416. 

2. Wittmann, Lukas; Pausch, Amber. A Smooth and Fully Differentiable Molecular Cavity Based on Discretization via Reference-Onto-Surface Projection. ChemRxiv, **2026** . DOI: 10.26434/chemrxiv.15003893/v2. 

3. Wittmann, Lukas. From Density to Boundary and Back: A Fully Differentiable, Self-Consistent Isodensity Cavity. _J. Chem. Theory Comput._ , **2026** . DOI: 10.1021/acs.jctc.6c01905. 

4. Szenes, K.; Kayal, R.; Sivalingam, K.; Feldmann, R.; Neese, F.; Reiher, M. Efficient Implementation of the Spin-Free Renormalized Internally-Contracted Multireference Coupled Cluster Theory. _J. Phys. Chem. A_ , **2026** , 130 (6), 1417–1432. DOI: 10.1021/acs.jpca.5c07588. 

5. Sivalingam, Kantharuban; Neese, Frank. Arbitrary order N-electron valence state perturbation theory restricted to singles and doubles: NEVPTX(SD). **2026** . in preparation. 

6. Pikulová, Petra; Neese, Frank. Efficient Implementation of Analytical Raman Intensities. _J. Chem. Phys._ , **2026** , 164 (12), 124114. DOI: 10.1063/5.0314723. 

7. Colucci, Martina; Riplinger, Christoph; Altun, Ahmet; Neese, Frank; Bistoni, Giovanni. Local Energy Decomposition of Intramolecular Interactions: The CovaLED Approach and Its Application to Molecular Recognition in Biomolecular Assemblies. _ACS Cent. Sci._ , **2026** , 12 (6), 847–855. DOI: 10.1021/acscentsci.6c00336. 

8. Tetenberg, T.; Neugebauer, H.; Plett, C.; Santhosh, N.; Bursch, M.; Riplinger, C. ORCA Meets Python─The ORCA Python Interface OPI. _J. Chem. Theory Comput._ , **2026** , 22 (10), 4951–4967. DOI: 10.1021/acs.jctc.5c02141. 

## **B.1.2 2025** 

1. Wittmann, Lukas; Garcia-Ratés, Miquel; Riplinger, Christoph. Analytical First Derivatives of the SCF Energy for the Conductor-like Polarizable Continuum Model with Non-Static Radii. J. Comput. Chem., **2025** . DOI: 10.1002/jcc.70099. 

2. Müller, Simon; Nevolianis, Thomas; Garcia-Ratés, Miquel; Riplinger, Christoph; Leonhard, Kai; Smirnova, Irina. Predicting solvation free energies for neutral molecules in any solvent with openCOSMO-RS. _Fluid Phase Equilibria_ , **2025** , 589, 114250. DOI: 10.1016/j.fluid.2024.114250. 

3. Colinet, Pauline; Neese, Frank; Helmich-Paris, Benjamin. Improving the Efficiency of Electrostatic Embedding Using the Fast Multipole Method. _J. Comput. Chem._ , **2025** , 46 (1), e27532. DOI: 10.1002/jcc.27532. 

4. Neese, Frank; Colinet, Pauline; DeSouza, Bernardo; Helmich-Paris, Benjamin; Wennmohs, Frank; Becker, Ute. The “Bubblepole” (BUPO) Method for Linear-Scaling Coulomb Matrix Construction with or without Density Fitting. _J. Phys. Chem. A_ , **2025** , 129 (10), 2618–2637. DOI: 10.1021/acs.jpca.4c07415. 

5. Kempfer, Emily M.; Sivalingam, Kantharuban; Neese, Frank. Efficient Implementation of Approximate Fourth Order N-Electron Valence State Perturbation Theory. _J. Chem. Theory Comput._ , **2025** , 21 (8), 3953– 3967. DOI: 10.1021/acs.jctc.4c01735. 

6. Guo, Yang; Sivalingam, Kantharuban; Chilkuri, Vijay Gopal; Neese, Frank. Approximations of density matrices in N-electron valence state second-order perturbation theory (NEVPT2). III. Large active space calculations with selected configuration interaction reference. _J. Chem. Phys._ , **2025** , 162 (14), 144110. DOI: 10.1063/5.0262473. 

7. Helmich-Paris, Benjamin; Kjellgren, Erik Rosendahl; Jensen, Hans Jørgen Aa. Excited-state methods based on state-averaged long-range CASSCF short-range DFT. _Phys. Chem. Chem. Phys._ , **2025** , 27, 15331–15349. DOI: 10.1039/D5CP00881F. 

8. de Souza, Bernardo. GOAT: A Global Optimization Algorithm for Molecules and Atomic Clusters. _Angew. Chem. Int. Ed._ , **2025** , 64 (18), e202500393. DOI: 10.1002/anie.202500393. 

9. Leyser da Costa Gouveia, Tiago; Maganas, Dimitrios; Neese, Frank. General Spin-Restricted Open-Shell Configuration Interaction Approach: Application to Metal K-Edge X-ray Absorption Spectra of Ferro- and Antiferromagnetically Coupled Dimers. _The Journal of Physical Chemistry A_ , **2025** , 129 (1), 330–345. DOI: 10.1021/acs.jpca.4c05228. 

10. Casanova-Páez, M.; Neese, F. Core-Excited States for Open-Shell Systems in Similarity-Transformed Equation-of-Motion Theory. _J. Chem. Theory Comput._ , **2025** , 21 (3), 1306–1321. DOI: 10.1021/acs.jctc.4c01181. 

11. Regni, Gianluca; Baldinelli, Lorenzo; Bistoni, Giovanni. A Quantum Chemical Method for Dissecting London Dispersion Energy into Atomic Building Blocks. _ACS Cent. Sci._ , **2025** , 11 (6), 890–898. DOI: 10.1021/acscentsci.5c00356. 

12. Lang, Lucas; Chilkuri, Vijay Gopal; Neese, Frank. Treating Spin–Orbit Coupling and Spin–Spin Coupling in the Framework of the Iterative Configuration Expansion Selected CI method (In press). **2025** . DOI: 10.1021/acs.jctc.5c00463. 

## **B.1.3 2024** 

1. Leyser da Costa Gouveia, Tiago; Maganas, Dimitrios; Neese, Frank. Restricted Open-Shell Hartree–Fock Method for a General Configuration State Function Featuring Arbitrarily Complex Spin-Couplings. _J. Phys. Chem. A_ , **2024** , 128 (25), 5041–5053. PMID: 38886177. DOI: 10.1021/acs.jpca.4c00688. 

2. Lechner, M. H.; Papadopoulos, A.; Sivalingam, K.; Auer, A. A.; Koslowski, A.; Becker, U.; Wennmohs, F.; Neese, F. Code generation in ORCA: Progress, Efficiency and Tight integration. _Phys. Chem. Chem. Phys._ , **2024** , 26 (21), 15205–15220. 

3. Rao, Shashank V.; Maganas, Dimitrios; Sivalingam, Kantharuban; Atanasov, Mihail; Neese, Frank. Extended Active Space Ab Initio Ligand Field Theory: Applications to Transition-Metal Ions. _Inorg. Chem._ , **2024** , 63 (52), 24672–24684. Publisher: American Chemical Society. DOI: 10.1021/acs.inorgchem.4c03893. 

**Appendix B. Publications Related to ORCA** 

4. Casanova-Páez, M.; Neese, F. Assessment of the similarity-transformed equation of motion (STEOM) for open-shell organic and transition metal molecules. _J. Chem. Phys._ , **2024** , 161, 1444120–XXXX. DOI: 10.1063/5.0234225. 

5. Wittmann, Lukas; Gordiy, Igor; Friede, Marvin; Helmich-Paris, Benjamin; Grimme, Stefan; Hansen, Andreas; Bursch, Markus. Extension of the D3 and D4 London dispersion corrections to the full actinides series. _Phys. Chem. Chem. Phys._ , **2024** , 26, 21379–21394. DOI: 10.1039/D4CP01514B. 

## **B.1.4 2023** 

1. Guo, Yang; Pavošević, Fabijan; Sivalingam, Kantharuban; Becker, Ute; Valeev, Edward F.; Neese, Frank. SparseMaps—A systematic infrastructure for reduced-scaling electronic structure methods. VI. Linear-scaling explicitly correlated N-electron valence state perturbation theory with pair natural orbital. _J. Chem. Phys._ , **2023** , 158 (12), 124120. DOI: 10.1063/5.0144260. 

2. Foglia, Nicolás; De Souza, Bernardo; Maganas, Dimitrios; Neese, Frank. Including vibrational effects in magnetic circular dichroism spectrum calculations in the framework of excited state dynamics. _J. Chem. Phys._ , **2023** , 158 (15), 154108. DOI: 10.1063/5.0144845. 

3. Neese, Frank. The SHARK integral generation and digestion system. _J. Comp. Chem._ , **2023** , 44 (3), 381–396. DOI: 10.1002/jcc.26942. 

## **B.1.5 2022** 

1. Guo, Yang; Pavošević, Fabijan; Sivalingam, Kantharuban; Becker, Ute; Valeev, Edward F.; Neese, Frank. SparseMaps—A systematic infrastructure for reduced-scaling electronic structure methods. VI. Linear-scaling explicitly correlated N-electron valence state perturbation theory with pair natural orbital. _J. Chem. Phys._ , **2023** , 158 (12), 124120. DOI: 10.1063/5.0144260. 

2. Foglia, Nicolás O.; Maganas, Dimitrios; Neese, Frank. Going beyond the electric-dipole approximation in the calculation of absorption and (magnetic) circular dichroism spectra including scalar relativistic and spin–orbit coupling effects. _J. Chem. Phys._ , **2022** , 157 (8), 084120. DOI: 10.1063/5.0094709. 

3. Helmich-Paris, Benjamin. A trust-region augmented Hessian implementation for state-specific and stateaveraged CASSCF wave functions. _J. Chem. Phys._ , **2022** , 156 (20), 204104. Publisher: American Institute of Physics. DOI: 10.1063/5.0090447. 

## **B.1.6 2021** 

1. Helmich-Paris, Benjamin; de Souza, Bernardo; Neese, Frank; Izsák, Róbert. An improved chain of spheres for exchange algorithm. _J. Chem. Phys._ , **2021** , 155 (10), 104109. DOI: 10.1063/5.0058766. 

2. Garcia-Ratés, M.; Becker, U.; Neese, F. Implicit Solvation in Domain Based Pair Natural Orbital Coupled Cluster (DLPNO-CCSD) Theory. _J. Comput. Chem._ , **2021** , 42 (27), 1959–1973. DOI: 10.1002/jcc.26726. 

3. Stoychev, Georgi L.; Auer, Alexander A.; Gauss, Jürgen; Neese, Frank. DLPNO-MP2 Second Derivatives for the Computation of Polarizabilities and NMR Shieldings. _J. Chem. Phys._ , **2021** , 154 (16), 164110. DOI: 10.1063/5.0047125. 

4. Guo, Y.; Li, W.; Li, S. Improved Cluster-in-Molecule Local Correlation Approach for Electron Correlation Calculation of Large Systems. _J. Phys. Chem. A_ , **2014** , 118 (39), 8996–9004. DOI: 10.1021/jp501976x. 

5. Guo, Yang; Sivalingam, Kantharuban; Neese, Frank. Approximations of Density Matrices in N-Electron Valence State Second-Order Perturbation Theory (NEVPT2). I. Revisiting the NEVPT2 Construction. _J. Chem. Phys._ , **2021** , 154 (21), 214111. DOI: 10.1063/5.0051211. 

6. Guo, Yang; Sivalingam, Kantharuban; Kollmar, Christian; Neese, Frank. Approximations of Density Matrices in N-Electron Valence State Second-Order Perturbation Theory (NEVPT2). II. The Full Rank NEVPT2 (FRNEVPT2) Formulation. _J. Chem. Phys._ , **2021** , 154 (21), 214113. DOI: 10.1063/5.0051218. 

7. Kollmar, Christian; Sivalingam, Kantharuban; Guo, Yang; Neese, Frank. An efficient implementation of the NEVPT2 and CASPT2 methods avoiding higher-order density matrices. _J. Chem. Phys._ , **2021** , 155 (23), 234104. DOI: 10.1063/5.0072129. 

**B.1. Method development** 

8. Chilkuri, Vijay Gopal; Neese, Frank. Comparison of Many-Particle Representations for Selected-CI I: A Tree Based Approach. _J. Comput. Chem._ , **2021** , 42 (14), 982–1005. DOI: 10.1002/jcc.26518. 

9. Chilkuri, Vijay Gopal; Neese, Frank. Comparison of Many-Particle Representations for Selected Configuration Interaction: II. Numerical Benchmark Calculations. _J. Chem. Theory Comput._ , **2021** , 17 (5), 2868–2885. DOI: 10.1021/acs.jctc.1c00081. 

10. Helmich-Paris, Benjamin. Simulating X-ray absorption spectra with complete active space self-consistent field linear response methods. _Int. J. Quantum Chem._ , **2021** , 121 (3), e26559. DOI: 10.1002/qua.26559. 

11. Helmich-Paris, Benjamin. A Trust-Region Augmented Hessian Implementation for Restricted and Unrestricted Hartree–Fock and Kohn–Sham Methods. _J. Chem. Phys._ , **2021** , 154 (16), 164104. DOI: 10.1063/5.0040798. 

12. Ni, Z. G.; Guo, Y.; Neese, F.; Li, W.; Li, S. H. Cluster-in-Molecule Local Correlation Method with an Accurate Distant Pair Correction for Large Systems. _J. Chem. Theo. Comp._ , **2021** , 17, 756–766. 

## **B.1.7 2020** 

1. Rolfes, Julian D.; Neese, Frank; Pantazis, Dimitrios A. All-Electron Scalar Relativistic Basis Sets for the Elements Rb–Xe. _J. Comput. Chem._ , **2020** , 41, 1842–1849. DOI: 10.1002/jcc.26355. 

2. Garcia-Ratés, M.; Neese, F. Effect of the Solute Cavity on the Solvation Energy and its Derivatives within the Framework of the Gaussian Charge Scheme. _J. Comput. Chem._ , **2020** , 41 (9), 922–939. DOI: 10.1002/jcc.26139. 

3. Tran, Van Anh; Neese, Frank. Double-Hybrid Density Functional Theory for g-Tensor Calculations Using Gauge Including Atomic Orbitals. _J. Chem. Phys._ , **2020** , 153 (5), 054105. DOI: 10.1063/5.0013799. 

4. Lang, Lucas; Atanasov, Mihail; Neese, Frank. Improvement of Ab Initio Ligand Field Theory by Means of Multistate Perturbation Theory. _J. Phys. Chem. A_ , **2020** , 124 (5), 1025–1037. DOI: 10.1021/acs.jpca.9b11227. 

5. Lang, Lucas; Sivalingam, Kantharuban; Neese, Frank. The Combination of Multipartitioning of the Hamiltonian with Canonical Van Vleck Perturbation Theory Leads to a Hermitian Variant of Quasidegenerate N- Electron Valence Perturbation Theory. _J. Chem. Phys._ , **2020** , 152 (1), 014109. DOI: 10.1063/1.5133746. 

6. Kollmar, Christian; Sivalingam, Kantharuban; Neese, Frank. An Alternative Choice of the Zeroth-Order Hamiltonian in CASPT2 Theory. _J. Chem. Phys._ , **2020** , 152 (21), 214110. DOI: 10.1063/5.0010019. 

7. Lang, Lucas; Ravera, Enrico; Parigi, Giacomo; Luchinat, Claudio; Neese, Frank. Solution of a Puzzle: HighLevel Quantum-Chemical Treatment of Pseudocontact Chemical Shifts Confirms Classic Semiempirical Theory. _J. Phys. Chem. Lett._ , **2020** , 11 (20), 8735–8744. 

8. Altun, A.; Neese, F.; Bistoni, G. Extrapolation to the Limit of a Complete Pair Natural Orbital Space in Local Coupled-Cluster Calculations. _J. Chem. Theory Comput._ , **2020** , 16 (10), 6142–6149. DOI: 10.1021/acs.jctc.0c00344. 

9. Auer, A. A.; Tran, V. A.; Sharma, B.; Stoychev, G. L.; Marx, D.; Neese, F. A case study of density functional theory and domain-based local pair natural orbital coupled cluster for vibrational effects on EPR hyperfine coupling constants: vibrational perturbation theory versus ab initio molecular dynamics. _Mol. Phys._ , **2020** , 118 (19-20), e1797916. DOI: 10.1080/00268976.2020.1797916. 

10. Datta, Dipayan; Saitow, Masaaki; Sandhöfer, Barbara; Neese, Frank. 57Fe Mössbauer parameters from domain based local pair-natural orbital coupled-cluster theory. _J. Chem. Phys._ , **2020** , 153 (20), 204101. DOI: 10.1063/5.0022215. 

11. Dittmer, A.; Stoychev, G. L.; Maganas, D.; Auer, A. A.; Neese, F. Computation of NMR Shielding Constants for Solids Using an Embedded Cluster Approach with DFT, Double-Hybrid DFT, and MP2. _J. Chem. Theory Comput._ , **2020** , 16 (11), 6950–6967. DOI: 10.1021/acs.jctc.0c00067. 

12. Guo, Yang; Riplinger, Christoph; Liakos, Dimitrios G.; Becker, Ute; Saitow, Masaaki; Neese, Frank. Linear scaling perturbative triples correction approximations for open-shell domain-based local pair natural orbital coupled cluster singles and doubles theory [DLPNO-CCSD(T/T)]. _J. Chem. Phys._ , **2020** , 152 (2), 024116. DOI: 10.1063/1.5127550. 

**Appendix B. Publications Related to ORCA** 

13. Kumar, A.; Neese, F.; Valeev, E. F. Explicitly correlated coupled cluster method for accurate treatment of open-shell molecules with hundreds of atoms. _J. Chem. Phys._ , **2020** , 153 (9), 17. DOI: 10.1063/5.0012753. 

14. Liakos, D. G.; Guo, Y.; Neese, F. Comprehensive Benchmark Results for the Domain Based Local Pair Natural Orbital Coupled Cluster Method (DLPNO-CCSD(T)) for Closed- and Open-Shell Systems. _J. Phys. Chem. A_ , **2020** , 124 (1), 90–100. DOI: 10.1021/acs.jpca.9b05734. 

15. Neese, Frank; Wennmohs, Frank; Becker, Ute; Riplinger, Christoph. The ORCA quantum chemistry program package. _J. Chem. Phys._ , **2020** , 152 (22), 224108. DOI: 10.1063/5.0004608. 

## **B.1.8 2019** 

1. Pinski, Peter; Neese, Frank. Analytical Gradient for the Domain-Based Local Pair Natural Orbital Second Order Møller-Plesset Perturbation Theory Method (DLPNO-MP2). _J. Chem. Phys._ , **2019** , 150, 164102. 

2. Kollmar, Christian; Sivalingam, Kantharuban; Helmich-Paris, Benjamin; Angeli, Celestino; Neese, Frank. A perturbation-based super-CI approach for the orbital optimization of a CASSCF wave function. _J. Comput. Chem._ , **2019** , 40 (14), 1463–1470. DOI: 10.1002/jcc.25801. 

3. Lang, Lucas; Neese, Frank. Spin-Dependent Properties in the Framework of the Dynamic Correlation Dressed Complete Active Space Method. _J. Chem. Phys._ , **2019** , 150 (10), 104104. DOI: 10.1063/1.5085203. 

4. Maganas, Dimitrios; Kowalska, Joanna K.; Nooijen, Marcel; DeBeer, Serena; Neese, Frank. Comparison of Multireference Ab Initio Wavefunction Methodologies for X-Ray Absorption Edges: A Case Study on [Fe(II/III)Cl₄]²⁻/¹⁻ Molecules. _J. Chem. Phys._ , **2019** , 150 (10), 104106. DOI: 10.1063/1.5051613. 

5. Helmich-Paris, Benjamin. CASSCF Linear Response Calculations for Large Open-Shell Molecules. _J. Chem. Phys._ , **2019** , 150 (17), 174121. DOI: 10.1063/1.5092613. 

6. de Souza, Bernardo; Farias, Giliandro; Neese, Frank; Izsak, Robert. Efficient Simulation of Overtones and Combination Bands in Resonant Raman Spectra. _J. Chem. Phys._ , **2019** , 150 (21), 044105. DOI: 10.1063/1.5099247. 

7. Altun, Ahmet; Neese, Frank; Bistoni, Giovanni. HFLD: A Nonempirical London Dispersion-Corrected Hartree–Fock Method for the Quantification and Analysis of Noncovalent Interaction Energies of Large Molecular Systems. _J. Chem. Theory Comput._ , **2019** , 15 (11), 5894–5907. DOI: 10.1021/acs.jctc.9b00425. 

8. Altun, A.; Neese, F.; Bistoni, G. Open-Shell Variant of the London Dispersion-Corrected Hartree-Fock Method HFLD for the Quantification and Analysis of Noncovalent Interaction Energies. _J. Chem. Theory Comput._ , **2022** , 18 (4), 2292–2307. DOI: 10.1021/acs.jctc.1c01295. 

9. Dutta, Achintya Kumar; Saitow, Masaaki; Demoulin, Baptiste; Neese, Frank; Izsák, Róbert. A domain-based local pair natural orbital implementation of the equation of motion coupled cluster method for electron attached states. _J. Chem. Phys._ , **2019** , 150 (16), 164123. DOI: 10.1063/1.5089637. 

10. Garcia-Ratés, M.; Neese, F. Efficient implementation of the analytical second derivatives of hartree-fock and hybrid DFT energies within the framework of the conductor-like polarizable continuum model. _J. Comput. Chem._ , **2019** , 40 (20), 1816–1828. DOI: 10.1002/jcc.25833. 

11. Haldar, S.; Riplinger, C.; Demoulin, B.; Neese, F.; Izsak, R.; Dutta, A. K. Multilayer Approach to the IPEOM-DLPNO-CCSD Method: Theory, Implementation, and Application. _J. Chem. Theory Comput._ , **2019** , 15 (4), 2265–2277. DOI: 10.1021/acs.jctc.8b01263. 

12. Lang, J.; Brabec, J.; Saitow, M.; Pittner, J.; Neese, F.; Demel, O. Perturbative triples correction to domainbased local pair natural orbital variants of Mukherjee’s state specific coupled cluster method. _Phys. Chem. Chem. Phys._ , **2019** , 21 (9), 5022–5038. DOI: 10.1039/c8cp03577f. 

13. Saitow, M.; Dutta, A. K.; Neese, F. Accurate Ionization Potentials, Electron Affinities and Electronegativities of Single-Walled Carbon Nanotubes by State-of-the-Art Local Coupled-Cluster Theory. _Bull. Chem. Soc. Jpn._ , **2019** , 92 (1), 170–174. DOI: 10.1246/bcsj.20180254. 

**B.1. Method development** 

## **B.1.9 2018** 

1. Stoychev, Georgi L.; Auer, Alexander A.; Neese, Frank. Efficient and Accurate Prediction of Nuclear Magnetic Resonance Shielding Tensors with Double-Hybrid Density Functional Theory. _J. Chem. Theory Comput._ , **2018** , 14 (9), 4756–4771. DOI: 10.1021/acs.jctc.8b00624. 

2. Pinski, Peter; Neese, Frank. Communication: Exact Analytical Derivatives for the Domain-Based Local Pair Natural Orbital MP2 Method (DLPNO-MP2). _J. Chem. Phys._ , **2018** , 148, 031101. DOI: 10.1063/1.5011204. 

3. Guo, Yang; Becker, Ute; Neese, Frank. Comparison and Combination of “Direct” and Fragment Based Local Correlation Methods: Cluster in Molecules and Domain Based Local Pair Natural Orbital Perturbation and Coupled Cluster Theories. _J. Chem. Phys._ , **2018** , 148 (12), 124117. DOI: 10.1063/1.5021898. 

4. Guo, Yang; Riplinger, Christoph; Becker, Ute; Liakos, Dimitrios G.; Minenkov, Yury; Cavallo, Luigi; Neese, Frank. Communication: An Improved Linear Scaling Perturbative Triples Correction for the Domain Based Local Pair-Natural Orbital Based Singles and Doubles Coupled Cluster Method [DLPNO-CCSD(T)]. _J. Chem. Phys._ , **2018** , 148 (1), 011101. DOI: 10.1063/1.5011798. 

5. de Souza, Bernardo; Neese, Frank; Izsak, Robert. On the Theoretical Prediction of Fluorescence Rates from First Principles Using the Path Integral Approach. _J. Chem. Phys._ , **2018** , 148 (3), 034104. DOI: 10.1063/1.5010895. 

6. Maganas, D.; DeBeer, S.; Neese, F. Pair Natural Orbital Restricted Open-Shell Configuration Interaction (PNO-ROCIS) Approach for Calculating x-Ray Absorption Spectra of Large Chemical Systems. _J. Phys. Chem. A_ , **2018** , 122 (5), 1215–1227. DOI: 10.1021/acs.jpca.7b10880. 

7. Dutta, A. K.; Nooijen, M.; Neese, F.; Izsak, R. Exploring the Accuracy of a Low Scaling Similarity Transformed Equation of Motion Method for Vertical Excitation Energies. _J. Chem. Theory Comput._ , **2018** , 14 (1), 72–91. DOI: 10.1021/acs.jctc.7b00802. 

8. Stoychev, Georgi L; Auer, Alexander A; Izsák, Róbert; Neese, Frank. Self-Consistent Field Calculation of Nuclear Magnetic Resonance Chemical Shielding Constants Using Gauge-Including Atomic Orbitals and Approximate Two-Electron Integrals. _J. Chem. Theory Comput._ , **2018** , 14 (2), 619–637. DOI: 10.1021/acs.jctc.7b01006. 

9. Saitow, Masaaki; Neese, Frank. Accurate Spin-Densities Based on the Domain-Based Local Pair-Natural Orbital Coupled-Cluster Theory. _J. Chem. Phys._ , **2018** , 149, 034104. DOI: 10.1063/1.5027114. 

10. Bistoni, G.; Polyak, I.; Sparta, M.; Thiel, W.; Neese, F. Toward Accurate QM/MM Reaction Barriers with Large QM Regions Using Domain Based Pair Natural Orbital Coupled Cluster Theory. _J. Chem. Theory Comput._ , **2018** , 14 (7), 3524–3531. DOI: 10.1021/acs.jctc.8b00348. 

11. Brabec, J.; Lang, J.; Saitow, M.; Pittner, J.; Neese, F.; Demel, O. Domain-Based Local Pair Natural Orbital Version of Mukherjee’s State-Specific Coupled Cluster Method. _J. Chem. Theory Comput._ , **2018** , 14 (3), 1370–1382. DOI: 10.1021/acs.jctc.7b01184. 

12. Dutta, A. K.; Neese, F.; Izsak, R. Accelerating the Coupled-Cluster Singles and Doubles Method Using the Chain-of-Sphere Approximation. _Mol. Phys._ , **2018** , 116 (11), 1428–1434. DOI: 10.1080/00268976.2017.1416201. 

13. Dutta, A. K.; Saitow, M.; Riplinger, C.; Neese, F.; Izsak, R. A Nearlinear Scaling Equation of Motion Coupled Cluster Method for Ionized States. _J. Chem. Phys._ , **2018** , 148 (24), 13. DOI: 10.1063/1.5029470. 

14. Melo, M. C. R.; Bernardi, R. C.; Rudack, T.; Scheurer, M.; Riplinger, C.; Phillips, J. C.; Maia, J. D. C.; Rocha, G. B.; Ribeiro, J. V.; Stone, J. E.; Neese, F.; Schulten, K.; Luthey-Schulten, Z. NAMD Goes Quantum: An Integrative Suite for Hybrid Simulations. _Nat. Methods_ , **2018** , 15 (5), 351–354. DOI: 10.1038/nmeth.4638. 

15. Neese, Frank. Software update: the ORCA program system, version 4.0. _Wiley Interdiscip. Rev. Comput. Mol. Sci._ , **2018** , 8 (1), e1327. DOI: http://doi.wiley.com/10.1002/wcms.1327. 

16. Sen, Avijit; de Souza, Bernardo; Huntington, Lee M. J.; Krupička, Martin; Neese, Frank; Izsák, Róbert. An Efficient Pair Natural Orbital Based Configuration Interaction Scheme for the Calculation of Open-Shell Ionization Potentials. _J. Chem. Phys._ , **2018** , 149 (11), 114108. 

**Appendix B. Publications Related to ORCA** 

## **B.1.10 2017** 

1. Stoychev, Georgi L.; Auer, Alexander A.; Neese, Frank. Automatic Generation of Auxiliary Basis Sets. _J. Chem. Theory Comput._ , **2017** , 13 (2), 554. DOI: 10.1021/acs.jctc.6b01041. 

2. Sparta, Manuel; Retegan, Marius; Pinski, Peter; Riplinger, Christoph; Becker, Ute; Neese, Frank. Multilevel Approaches within the Local Pair Natural Orbital Framework. _J. Chem. Theory Comput._ , **2017** , 13 (7), 3198– 3207. DOI: 10.1021/acs.jctc.7b00260. 

3. Krupička, Martin; Sivalingam, Kantharuban; Huntington, Lee; Auer, Alexander A.; Neese, Frank. A toolchain for the automatic generation of computer codes for correlated wavefunction calculations. _J. Comput. Chem._ , **2017** , 38 (21), 1853–1868. DOI: 10.1002/jcc.24833. 

4. Saitow, M.; Becker, U.; Riplinger, C.; Valeev, E. F.; Neese, F. _J. Chem. Phys._ , **2017** , 146, 164105. 

5. Guo, Yang; Sivalingam, Kantharuban; Valeev, Edward F.; Neese, Frank. Explicitly Correlated N-Electron Valence State Perturbation Theory (NEVPT2-F12). _J. Chem. Phys._ , **2017** , 147 (6), 064110. DOI: 10.1063/1.4996560. 

6. Pathak, Shubhrodeep; Lang, Lucas; Neese, Frank. A Dynamic Correlation Dressed Complete Active Space Method: Theory, Implementation, and Preliminary Applications. _J. Chem. Phys._ , **2017** , 147, 234109. 

7. Huntington, L .M. J.; Krupička, M.; Neese, F.; Izsák, R. Similarity transformed equation of motion coupledcluster theory based on an unrestricted Hartree-Fock reference for applications to high-spin open-shell systems. _J. Chem. Phys._ , **2017** , 147, 174104. 

8. Dutta, Achintya Kumar; Nooijen, Marcel; Neese, Frank; Izsák, Róbert. Automatic active space selection for the similarity transformed equations of motion coupled cluster method. _J. Chem. Phys._ , **2017** , 146 (7), 074103. 

9. Dutta, Achintya Kumar; Neese, Frank; Izsák, Róbert. A simple scheme for calculating approximate transition moments within the equation of motion expectation value formalism. _J. Chem. Phys._ , **2017** , 146 (21), 214111. 

10. Grimme, Stefan; Bannwarth, Christoph; Dohm, Sebastian; Hansen, Andreas; Pisarek, Jana; Pracht, Philipp; Seibert, Jakob; Neese, Frank. Fully Automated Quantum-Chemistry-Based Computation of Spin–SpinCoupled Nuclear Magnetic Resonance Spectra. _Angew. Chem. Int. Ed._ , **2017** , 56 (46), 14763–14769. DOI: 10.1002/anie.201708266. 

11. Kalinowski, Jaroslaw; Wennmohs, Frank; Neese, Frank. Arbitrary angular momentum electron repulsion integrals with graphical processing units: Application to the resolution of identity hartree–fock method. _J. Chem. Theory Comput._ , **2017** , 13 (7), 3160–3170. 

12. Maganas, Dimitrios; DeBeer, Serena; Neese, Frank. A Restricted Open Configuration Interaction with Singles Method To Calculate Valence-to-Core Resonant X-ray Emission Spectra: A Case Study. _Inorg. Chem._ , **2017** , 56 (19), 11819–11836. DOI: 10.1021/acs.inorgchem.7b01810. 

13. Mai, Sebastian; Plasser, Felix; Pabst, Mathias; Neese, Frank; Köhn, Andreas; González, Leticia. Surface Hopping Dynamics Including Intersystem Crossing Using the Algebraic Diagrammatic Construction Method. _J. Chem. Phys._ , **2017** , 147 (18), 184109. DOI: 10.1063/1.4999687. 

14. Pavošević, Fabijan; Peng, Chong; Pinski, Peter; Riplinger, Christoph; Neese, Frank; Valeev, Edward F. SparseMaps—A systematic infrastructure for reduced scaling electronic structure methods. V. Linear scaling explicitly correlated coupled-cluster method with pair natural orbitals. _J. Chem. Phys._ , **2017** , 146 (17), 174108. 

15. Veis, Libor; Antalík, Andrej; Brabec, Jiri; Neese, Frank; Legeza, Ors; Pittner, Jiri. Coupled cluster method with single and double excitations tailored by matrix product state wave functions. _J. Phys. Chem. Lett._ , **2016** , 7 (20), 4072–4078. 

# **B.2 Relevant Applications, Benchmarks and Reviews** 

## **B.2.1 2025** 

1. Wittmann, Lukas; Selzer, Christian Erik; Grimme, Stefan. A diverse and chemically relevant solvation model benchmark set with flexible molecules and conformer ensembles. _Chem. Sci._ , **2025** , 16 (48), 22976–22995. 

**B.2. Relevant Applications, Benchmarks and Reviews** 

DOI: 10.1039/d5sc06406f. 

2. Kempfer, Emily M.; Sivalingam, Kantharuban; Neese, Frank. Evaluation of Approximate Fourth-Order N- Electron Valence Perturbation Theory (NEVPT4(SD)) for the Excited States of Organic Molecules. _Journal of Chemical Theory and Computation_ , **2025** . DOI: 10.1021/acs.jctc.5c01685. 

## **B.2.2 2024** 

1. Gray, Montgomery; Herbert, John M. Assessing the domain-based local pair natural orbital (DLPNO) approximation for non-covalent interactions in sizable supramolecular complexes. _J. Chem. Phys._ , **2024** , 161 (5), 054114. DOI: 10.1063/5.0206533. 

## **B.2.3 2023** 

1. Neugebauer, Hagen; Pinski, Peter; Grimme, Stefan; Neese, Frank; Bursch, Markus. Assessment of DLPNOMP2 Approximations in Double-Hybrid DFT. _J. Chem. Theory Comput._ , **2023** , 19 (21), 7695–7703. DOI: 10.1021/acs.jctc.3c00896. 

2. Wappett, Dominique A.; Goerigk, Lars. Exploring CPS-Extrapolated DLPNO–CCSD(T1) Reference Values for Benchmarking DFT Methods on Enzymatically Catalyzed Reactions. _J. Phys. Chem. A_ , **2024** , 128 (1), 62–72. DOI: 10.1021/acs.jpca.3c05086. 

3. Wang, Zikuan; Neese, Frank. Development of NOTCH, an all-electron, beyond-NDDO semiempirical method: Application to diatomic molecules. _J. Chem. Phys._ , **2023** , 158 (18), 184102. DOI: 10.1063/5.0141686. 

## **B.2.4 2022** 

1. Bursch, Markus; Mewes, Jan-Michael; Hansen, Andreas; Grimme, Stefan. Best-Practice DFT Protocols for Basic Molecular Computational Chemistry. _Angew. Chem. Int. Ed._ , **2022** , 61 (42), e202205735. DOI: 10.1002/anie.202205735. 

## **B.2.5 2021** 

1. Brémond, Éric; Sancho-García, Juan Carlos; Pérez-Jiménez, Ángel José; Adamo, Carlo. _J. Chem. Phys._ , **2014** , 141, 031101. 

2. Beck, M. E.; Riplinger, C.; Neese, F.; Bistoni, G. Unraveling Individual Host-Guest Interactions in Molecular Recognition from First Principles Quantum Mechanics: Insights into the Nature of Nicotinic Acetylcholine Receptor Agonist Binding. _J. Comput. Chem._ , **2021** , 42 (5), 293–302. DOI: 10.1002/jcc.26454. 

3. Berraud-Pache, R.; Santamaria-Aranda, E.; de Souza, B.; Bistoni, G.; Neese, F.; Sampedro, D.; Izsak, R. Redesigning Donor-Acceptor Stenhouse Adduct Photoswitches through a Joint Experimental and Computational Study. _Chem. Sci._ , **2021** , 12 (8), 2916–2924. DOI: 10.1039/d0sc06575g. 

4. Bursch, Markus; Hansen, Andreas; Pracht, Philipp; Kohn, Julia T.; Grimme, Stefan. Theoretical study on conformational energies of transition metal complexes. _Phys. Chem. Chem. Phys._ , **2021** , 23, 287–299. DOI: 10.1039/D0CP04696E. 

5. Daniel, C.; Gonzalez, L.; Neese, F. Quantum Theory: The Challenge of Transition Metal Complexes. _Phys. Chem. Chem. Phys._ , **2021** , 23 (4), 2533–2534. DOI: 10.1039/d0cp90278k. 

6. Maurer, Leonard R.; Bursch, Markus; Grimme, Stefan; Hansen, Andreas. Assessing Density Functional Theory for Chemically Relevant Open-Shell Transition Metal Reactions. _J. Chem. Theory Comput._ , **2021** , 17 (10), 6134–6151. DOI: 10.1021/acs.jctc.1c00659. 

7. Schulz, C. E.; van Gastel, M.; Pantazis, D. A.; Neese, F. Converged Structural and Spectroscopic Properties for Refined QM/MM Models of Azurin. _Inorg. Chem._ , **2021** , 60 (10), 7399–7412. DOI: 10.1021/acs.inorgchem.1c00640. 

8. Schulz, C. E.; Castillo, R. G.; Pantazis, D. A.; DeBeer, S.; Neese, F. Structure-Spectroscopy Correlations for Intermediate q of Soluble Methane Monooxygenase: Insights from QM/MM Calculations. _J. Am. Chem. Soc._ , **2021** , 143 (17), 6560–6577. DOI: 10.1021/jacs.1c01180. 

**Appendix B. Publications Related to ORCA** 

9. Sirohiwal, A.; Neese, F.; Pantazis, D. A. How Can We Predict Accurate Electrochromic Shifts for Biochromophores? A Case Study on the Photosynthetic Reaction Center. _J. Chem. Theory Comput._ , **2021** , 17 (3), 1858–1873. DOI: 10.1021/acs.jctc.0c01152. 

10. Sirohiwal, A.; Neese, F.; Pantazis, D. A. Chlorophyll excitation energies and structural stability of the CP47 antenna of photosystem II: a case study in the first-principles simulation of light-harvesting complexes. _Chem. Sci._ , **2021** , 12 (12), 4463–4476. DOI: 10.1039/d0sc06616h. 

11. Tarrago, M.; Romelt, C.; Nehrkorn, J.; Schnegg, A.; Neese, F.; Bill, E.; Ye, S. F. Experimental and Theoretical Evidence for an Unusual Almost Triply Degenerate Electronic Ground State of Ferrous Tetraphenylporphyrin. _Inorg. Chem._ , **2021** , 60 (7), 4966–4985. DOI: 10.1021/acs.inorgchem.1c00031. 

## **B.2.6 2020** 

1. Rolfes, Julian D.; Neese, Frank; Pantazis, Dimitrios A. All-Electron Scalar Relativistic Basis Sets for the Elements Rb–Xe. _J. Comput. Chem._ , **2020** , 41, 1842–1849. DOI: 10.1002/jcc.26355. 

2. Chilkuri, Vijay Gopal; DeBeer, Serena; Neese, Frank. Ligand Field Theory and Angular Overlap Model Based Analysis of the Electronic Structure of Homovalent Iron–Sulfur Dimers. _Inorg. Chem._ , **2020** , 59 (2), 984–995. DOI: 10.1021/acs.inorgchem.9b00974. 

3. Sirohiwal, Abhishek; Berraud-Pache, Romain; Neese, Frank; Izsák, Róbert; Pantazis, Dimitrios A. Accurate Computation of the Absorption Spectrum of Chlorophyll a with Pair Natural Orbital Coupled Cluster Methods. _J. Phys. Chem. B_ , **2020** , 124 (40), 8761–8771. DOI: 10.1021/acs.jpcb.0c05761. 

4. Chakarawet, K.; Atanasov, M.; Marbey, J.; Bunting, P. C.; Neese, F.; Hill, S.; Long, J. R. Strong Electronic and Magnetic Coupling in M-4 (m = Ni, Cu) Clusters via Direct Orbital Interactions between Low-Coordinate Metal Centers. _J. Am. Chem. Soc._ , **2020** , 142 (45), 19161–19169. DOI: 10.1021/jacs.0c08460. 

5. Dittmer, A.; Stoychev, G. L.; Maganas, D.; Auer, A. A.; Neese, F. Computation of NMR Shielding Constants for Solids Using an Embedded Cluster Approach with DFT, Double-Hybrid DFT, and MP2. _J. Chem. Theory Comput._ , **2020** , 16 (11), 6950–6967. DOI: 10.1021/acs.jctc.0c00067. 

6. Floser, B. M.; Guo, Y.; Riplinger, C.; Tuczek, F.; Neese, F. Detailed Pair Natural Orbital-Based Coupled Cluster Studies of Spin Crossover Energetics. _J. Chem. Theory Comput._ , **2020** , 16 (4), 2224–2235. DOI: 10.1021/acs.jctc.9b01109. 

7. Gottschalk, H. C.; Poblotzki, A.; Fatima, M.; Obenchain, D. A.; Perez, C.; Antony, J.; Auer, A. A.; Baptista, L.; Benoit, D. M.; Bistoni, G.; Bohle, F.; Dahmani, R.; Firaha, D.; Grimme, S.; Hansen, A.; Harding, M. E.; Hochlaf, M.; Holzer, C.; Jansen, G.; Klopper, W.; Kopp, W. A.; Kroger, L. C.; Leonhard, K.; Al-Mogren, M. M.; Mouhib, H.; Neese, F.; Pereira, X. N.; Prakash, M.; Ulusoy, I. S.; Mata, R. A.; Suhm, M. A.; Schnell, M. The First Microsolvation Step for Furans: New Experiments and Benchmarking Strategies. _J. Chem. Phys._ , **2020** , 152 (16), 17. DOI: 10.1063/5.0004465. 

8. Neugebauer, Hagen; Bohle, Fabian; Bursch, Markus; Hansen, Andreas; Grimme, Stefan. Benchmark Study of Electrochemical Redox Potentials Calculated with Semiempirical and DFT Methods. _J. Phys. Chem. A_ , **2020** , 124 (35), 7166–7176. DOI: 10.1021/acs.jpca.0c05052. 

9. Hillenbrand, J.; van Gastel, M.; Bill, E.; Neese, F.; Furstner, A. Isolation of a Homoleptic Non-Oxo Mo(V) Alkoxide Complex: Synthesis, Structure, and Electronic Properties of Penta-Tert-Butoxymolybdenum. _J. Am. Chem. Soc._ , **2020** , 142 (38), 16392–16402. DOI: 10.1021/jacs.0c07073. 

10. Jung, J.; Loffler, S. T.; Langmann, J.; Heinemann, F. W.; Bill, E.; Bistoni, G.; Scherer, W.; Atanasov, M.; Meyer, K.; Neese, F. Dispersion Forces Drive the Formation of Uranium-Alkane Adducts. _J. Am. Chem. Soc._ , **2020** , 142 (4), 1864–1870. DOI: 10.1021/jacs.9b10620. 

11. Maganas, D.; Kowalska, J. K.; Van Stappen, C.; DeBeer, S.; Neese, F. Mechanism of L-2,L-3-Edge x-Ray Magnetic Circular Dichroism Intensity from Quantum Chemical Calculations and Experiment-A Case Study on V-(IV)/V-(III) Complexes. _J. Chem. Phys._ , **2020** , 152 (11), 15. DOI: 10.1063/1.5129029. 

12. Meyer, F.; Neese, F. Impact of Modern Spectroscopy in Inorganic Chemistry. _Inorg. Chem._ , **2020** , 59 (19), 13805–13806. DOI: 10.1021/acs.inorgchem.0c02755. 

**B.2. Relevant Applications, Benchmarks and Reviews** 

13. Reza Ghafarian Shirazi, Dimitrios A. Pantazis; Neese, Frank. Performance of density functional theory and orbital-optimised second-order perturbation theory methods for geometries and singlet–triplet state splittings of aryl-carbenes. _Mol. Phys._ , **2020** , 118 (21-22), e1764644. DOI: 10.1080/00268976.2020.1764644. 

14. Sirohiwal, A.; Neese, F.; Pantazis, D. A. Protein Matrix Control of Reaction Center Excitation in Photosystem II. _J. Am. Chem. Soc._ , **2020** , 142 (42), 18174–18190. DOI: 10.1021/jacs.0c08526. 

15. Spiller, N.; Chilkuri, V. G.; DeBeer, S.; Neese, F. Sulfur vs. Selenium as Bridging Ligand in Di-Iron Complexes: A Theoretical Analysis. _Eur. J. Inorg. Chem._ , **2020** , 2020 (15-16), 1525–1538. DOI: 10.1002/ejic.202000033. 

16. Yepes, D.; Neese, F.; List, B.; Bistoni, G. Unveiling the Delicate Balance of Steric and Dispersion Interactions in Organocatalysis Using High-Level Computational Methods. _J. Am. Chem. Soc._ , **2020** , 142 (7), 3613–3625. DOI: 10.1021/jacs.9b13725. 

## **B.2.7 2019** 

1. Maganas, Dimitrios; Kowalska, Joanna K.; Nooijen, Marcel; DeBeer, Serena; Neese, Frank. Comparison of Multireference Ab Initio Wavefunction Methodologies for X-Ray Absorption Edges: A Case Study on [Fe(II/III)Cl₄]²⁻/¹⁻ Molecules. _J. Chem. Phys._ , **2019** , 150 (10), 104106. DOI: 10.1063/1.5051613. 

2. Helmich-Paris, Benjamin. Benchmarks for Electronically Excited States with CASSCF Methods. _J. Chem. Theory Comput._ , **2019** , 15 (7), 4170–4179. DOI: 10.1021/acs.jctc.9b00325. 

3. Dittmer, Anneke; Izsák, Róbert; Neese, Frank; Maganas, Dimitrios. Accurate Band Gap Predictions of Semiconductors in the Framework of the Similarity Transformed Equation of Motion Coupled Cluster Theory. _Inorg. Chem._ , **2019** , 58 (14), 9303–9315. DOI: 10.1021/acs.inorgchem.9b00994. 

4. Altun, Ahmet; Neese, Frank; Bistoni, Giovanni. Effect of Electron Correlation on Intermolecular Interactions: A Pair Natural Orbitals Coupled Cluster Based Local Energy Decomposition Study. _J. Chem. Theory Comput._ , **2019** , 15 (1), 215–228. DOI: 10.1021/acs.jctc.8b00915. 

5. Berraud-Pache, R.; Neese, F.; Bistoni, G.; Izsak, R. Computational Design of Near-Infrared Fluorescent Organic Dyes Using an Accurate New Wave Function Approach. _J. Phys. Chem. Lett._ , **2019** , 10 (17), 4822–4828. DOI: 10.1021/acs.jpclett.9b02240. 

6. Chang, H. C.; Lin, Y. H.; Werle, C.; Neese, F.; Lee, W. Z.; Bill, E.; Ye, S. F. Conversion of a Fleeting Open-Shell Iron Nitride into an Iron Nitrosyl. _Angew. Chem. Int. Ed._ , **2019** , 58 (49), 17589–17593. DOI: 10.1002/anie.201908689. 

7. Chang, H. C.; Mondal, B.; Fang, H. Y.; Neese, F.; Bill, E.; Ye, S. F. Electron Paramagnetic Resonance Signature of Tetragonal Low Spin Iron(V)-Nitrido and -Oxo Complexes Derived from the Electronic Structure Analysis of Heme and Non-Heme Archetypes. _J. Am. Chem. Soc._ , **2019** , 141 (6), 2421–2434. DOI: 10.1021/jacs.8b11429. 

8. Bursch, Markus; Caldeweyher, Eike; Hansen, Andreas; Neugebauer, Hagen; Ehlert, Sebastian; Grimme, Stefan. Understanding and Quantifying London Dispersion Effects in Organometallic Complexes. _Acc. Chem. Res._ , **2019** , 52 (1), 258–266. DOI: 10.1021/acs.accounts.8b00505. 

9. Keilwerth, M.; Hohenberger, J.; Heinemann, F. W.; Sutter, J.; Scheurer, A.; Fang, H. Y.; Bill, E.; Neese, F.; Ye, S. F.; Meyer, K. A Series of Iron Nitrosyl Complexes Fe-NO(6-9) and a Fleeting Fe-NO(10) Intermediate En Route to a Metalacyclic Iron Nitrosoalkane. _J. Am. Chem. Soc._ , **2019** , 141 (43), 17217–17235. DOI: 10.1021/jacs.9b08053. 

10. Krewald, Vera; Neese, Frank; Pantazis, Dimitrios A. Implications of structural heterogeneity for the electronic structure of the final oxygen-evolving intermediate in photosystem II. _J. Inorg. Biochem._ , **2019** , 199, 110797. DOI: 10.1016/j.jinorgbio.2019.110797. 

11. Lu, Q.; Neese, F.; Bistoni, G. London Dispersion Effects in the Coordination and Activation of Alkanes in Sigma-Complexes: A Local Energy Decomposition Study. _Phys. Chem. Chem. Phys._ , **2019** , 21 (22), 11569– 11577. DOI: 10.1039/c9cp01309a. 

12. Neese, F.; Atanasov, M.; Bistoni, G.; Maganas, D.; Ye, S. F. Chemistry and Quantum Mechanics in 2019: Give Us Insight and Numbers. _J. Am. Chem. Soc._ , **2019** , 141 (7), 2814–2824. DOI: 10.1021/jacs.8b13313. 

**Appendix B. Publications Related to ORCA** 

13. Saitow, M.; Dutta, A. K.; Neese, F. Accurate Ionization Potentials, Electron Affinities and Electronegativities of Single-Walled Carbon Nanotubes by State-of-the-Art Local Coupled-Cluster Theory. _Bull. Chem. Soc. Jpn._ , **2019** , 92 (1), 170–174. DOI: 10.1246/bcsj.20180254. 

14. Salla, Cristian A. M.; Teixeira dos Santos, Jéssica; Farias, Giliandro; Bortoluzi, Adailton J.; Curcio, Sergio F.; Cazati, Thiago; Izsák, Róbert; Neese, Frank; de Souza, Bernardo; Bechtold, Ivan H. New Boron(III) Blue Emitters for All-Solution Processed OLEDs: Molecular Design Assisted by Theoretical Modeling. _Eur. J. Inorg. Chem._ , **2019** , 2019 (17), 2247–2257. DOI: 10.1002/ejic.201900265. 

15. Shirazi, R. G.; Neese, F.; Pantazis, D. A.; Bistoni, G. Physical Nature of Differential Spin-State Stabilization of Carbenes by Hydrogen and Halogen Bonding: A Domain-Based Pair Natural Orbital Coupled Cluster Study. _J. Phys. Chem. A_ , **2019** , 123 (24), 5081–5090. DOI: 10.1021/acs.jpca.9b01051. 

16. Sirohiwal, A.; Neese, F.; Pantazis, D. A. Microsolvation of the Redox-Active Tyrosine-d in Photosystem II: Correlation of Energetics with EPR Spectroscopy and Oxidation-Induced Proton Transfer. _J. Am. Chem. Soc._ , **2019** , 141 (7), 3217–3231. DOI: 10.1021/jacs.8b13123. 

17. Stavretis, Shelby E.; Cheng, Yongqiang; Daemen, Luke L.; Brown, Craig M.; Moseley, Duncan H.; Bill, Eckhard; Atanasov, Mihail; Ramirez-Cuesta, Anibal J.; Neese, Frank; Xue, Zi-Ling. Probing Magnetic Excitations in CoII Single-Molecule Magnets by Inelastic Neutron Scattering. _Eur. J. Inorg. Chem._ , **2019** , 2019 (8), 1119–1127. DOI: 10.1002/ejic.201801088. 

18. Thomsen, M. K.; Nyvang, A.; Walsh, J. P. S.; Bunting, P. C.; Long, J. R.; Neese, F.; Atanasov, M.; Genoni, A.; Oyergaard, J. Insights into Single-Molecule-Magnet Behavior from the Experimental Electron Density of Linear Two-Coordinate Iron Complexes. _Inorg. Chem._ , **2019** , 58 (5), 3211–3218. DOI: 10.1021/acs.inorgchem.8b03301. 

## **B.2.8 2018** 

1. Altun, A.; Neese, F.; Bistoni, G. Local Energy Decomposition Analysis of Hydrogen-Bonded Dimers within a Domain-Based Pair Natural Orbital Coupled Cluster Study. _Beilstein J. Org. Chem._ , **2018** , 14, 919–929. DOI: 10.3762/bjoc.14.79. 

2. Bistoni, G.; Polyak, I.; Sparta, M.; Thiel, W.; Neese, F. Toward Accurate QM/MM Reaction Barriers with Large QM Regions Using Domain Based Pair Natural Orbital Coupled Cluster Theory. _J. Chem. Theory Comput._ , **2018** , 14 (7), 3524–3531. DOI: 10.1021/acs.jctc.8b00348. 

3. Bunting, P. C.; Atanasov, M.; Damgaard-Moller, E.; Perfetti, M.; Crassee, I.; Orlita, M.; Overgaard, J.; van Slageren, J.; Neese, F.; Long, J. R. A Linear Cobalt(II) Complex with Maximal Orbital Angular Momentum from a Non-Aufbau Ground State. _Science_ , **2018** , 362 (6421), A Linear Cobalt(II) Complex with Ma. DOI: 10.1126/science.aat7319. 

4. Chantzis, A.; Kowalska, J. K.; Maganas, D.; DeBeer, S.; Neese, F. Ab Initio Wave Function-Based Determination of Element Specific Shifts for the Efficient Calculation of x-Ray Absorption Spectra of Main Group Elements and First Row Transition Metals. _J. Chem. Theory Comput._ , **2018** , 14 (7), 3686–3702. DOI: 10.1021/acs.jctc.8b00249. 

5. Collins, L. R.; van Gastel, M.; Neese, F.; Furstner, A. Enhanced Electrophilicity of Heterobimetallic Bi-Rh Paddlewheel Carbene Complexes: A Combined Experimental, Spectroscopic, and Computational Study. _J. Am. Chem. Soc._ , **2018** , 140 (40), 13042–13055. DOI: 10.1021/jacs.8b08384. 

6. David, G.; Wennmohs, F.; Neese, F.; Ferre, N. Chemical Tuning of Magnetic Exchange Couplings Using Broken-Symmetry Density Functional Theory. _Inorg. Chem._ , **2018** , 57 (20), 12769–12776. DOI: 10.1021/acs.inorgchem.8b01970. 

7. Gatzenmeier, T.; Turberg, M.; Yepes, D.; Xie, Y. W.; Neese, F.; Bistoni, G.; List, B. Scalable and Highly Diastereo- and Enantioselective Catalytic Diels-Alder Reaction of Alpha,Beta-Unsaturated Methyl Esters. _J. Am. Chem. Soc._ , **2018** , 140 (40), 12671–12676. DOI: 10.1021/jacs.8b07092. 

8. Gottschalk, H. C.; Poblotzki, A.; Suhm, M. A.; Al-Mogren, M. M.; Antony, J.; Auer, A. A.; Baptista, L.; Benoit, D. M.; Bistoni, G.; Bohle, F.; Dahmani, R.; Firaha, D.; Grimme, S.; Hansen, A.; Harding, M. E.; Hochlaf, M.; Holzer, C.; Jansen, G.; Klopper, W.; Kopp, W. A.; Kroger, L. C.; Leonhard, K.; Mouhib, H.; Neese, F.; Pereira, M. N.; Ulusoy, I. S.; Wuttke, A.; Mata, R. A. The Furan Microsolvation Blind Challenge for Quantum Chemical Methods: First Steps. _J. Chem. Phys._ , **2018** , 148 (1), 13. DOI: 10.1063/1.5009011. 

**B.2. Relevant Applications, Benchmarks and Reviews** 

9. Kubas, Adam; Verkamp, Max; Vura-Weis, Josh; Neese, Frank; Maganas, Dimitrios. Restricted open-shell configuration interaction singles study on M- and L-edge x-ray absorption spectroscopy of solid chemical systems. _J. Chem. Theory Comput._ , **2018** , 14 (8), 4320–4334. DOI: 10.1021/acs.jctc.8b00302. 

10. Lu, Q.; Neese, F.; Bistoni, G. Formation of Agostic Structures Driven by London Dispersion. _Angew. Chem. Int. Ed._ , **2018** , 57 (17), 4760–4764. DOI: 10.1002/anie.201801531. 

11. Mondal, B.; Neese, F.; Bill, E.; Ye, S. F. Electronic Structure Contributions of Non-Herne Oxo-Iron(v) Complexes to the Reactivity. _J. Am. Chem. Soc._ , **2018** , 140 (30), 9531–9544. DOI: 10.1021/jacs.8b04275. 

12. Moseley, D. H.; Stavretis, S. E.; Thirunavukkuarasu, K.; Ozerov, M.; Cheng, Y. Q.; Daemen, L. L.; Ludwig, J.; Lu, Z. G.; Smirnov, D.; Brown, C. M.; Pandey, A.; Ramirez-Cuesta, A. J.; Lamb, A. C.; Atanasov, M.; Bill, E.; Neese, F.; Xue, Z. L. Spin-Phonon Couplings in Transition Metal Complexes with Slow Magnetic Relaxation. _Nature Comm._ , **2018** , 9, 11. DOI: 10.1038/s41467-018-04896-0. 

13. Romelt, C.; Ye, S. F.; Bill, E.; Weyhermuller, T.; van Gastel, M.; Neese, F. Electronic Structure and Spin Multiplicity of Iron Tetraphenylporphyrins in Their Reduced States as Determined by a Combination of Resonance Raman Spectroscopy and Quantum Chemistry. _Inorg. Chem._ , **2018** , 57 (4), 2141–2148. DOI: 10.1021/acs.inorgchem.7b03018. 

14. Scheibe, B.; Pietzonka, C.; Mustonen, O.; Karppinen, M.; Karttunen, A. J.; Atanasov, M.; Neese, F.; Conrad, M.; Kraus, F. The U2F12 (2-) Anion of Sr U2F12. _Angew. Chem. Int. Ed._ , **2018** , 57 (11), 2914–2918. DOI: 10.1002/anie.201800743. 

15. Shirazi, R. G.; Neese, F.; Pantazis, D. A. Accurate Spin-State Energetics for Aryl Carbenes. _J. Chem. Theory Comput._ , **2018** , 14 (9), 4733–4746. DOI: 10.1021/acs.jctc.8b00587. 

16. Singh, Saurabh Kumar; Atanasov, Mihail; Neese, Frank. Challenges in multireference perturbation theory for the calculations of the g-tensor of first-row transition-metal complexes. _J. Chem. Theory Comput._ , **2018** , 14 (9), 4662–4677. 

17. Van Stappen, C.; Maganas, D.; DeBeer, S.; Bill, E.; Neese, F. Investigations of the Magnetic and Spectroscopic Properties of V(III) and V(IV) Complexes. _Inorg. Chem._ , **2018** , 57 (11), 6421–6438. DOI: 10.1021/acs.inorgchem.8b00486. 

18. Yamamoto, K.; Li, J. K.; Garber, J. A. O.; Rolfes, J. D.; Boursalian, G. B.; Borghs, J. C.; Genicot, C.; Jacq, J.; van Gastel, M.; Neese, F.; Ritter, T. Palladium-Catalysed Electrophilic Aromatic C-H Fluorination. _Nature_ , **2018** , 554 (7693), 511–514. DOI: 10.1038/nature25749. 

## **B.2.9 2017** 

1. Jung, Julie; Atanasov, Mihail; Neese, Frank. Ab Initio Ligand-Field Theory Analysis and Covalency Trends in Actinide and Lanthanide Free Ions and Octahedral Complexes. _Inorg. Chem._ , **2017** , 56 (15), 8802–8816. DOI: 10.1021/acs.inorgchem.7b00642. 

2. Singh, Saurabh Kumar; Eng, Julien; Atanasov, Mihail; Neese, Frank. Covalency and Chemical Bonding in Transition Metal Complexes: An Ab Initio Based Ligand Field Perspective. _Coordin. Chem. Rev._ , **2017** , 344, 2–25. DOI: 10.1016/j.ccr.2017.03.018. 

3. Chakraborty, Uttam; Demeshko, Serhiy; Meyer, Franc; Rebreyend, Christophe; de Bruin, Bas; Atanasov, Mihail; Neese, Frank; Mühldorf, Bernd; Wolf, Robert. Electronic Structure and Magnetic Anisotropy of an Unsaturated Cyclopentadienyl Iron(I) Complex with 15 Valence Electrons. _Angew. Chem. Int. Ed._ , **2017** , 56 (27), 7995–7999. DOI: 10.1002/anie.201702454. 

4. Chilkuri, Vijay Gopal; DeBeer, Serena; Neese, Frank. Revisiting the Electronic Structure of FeS Monomers Using Ab Initio Ligand Field Theory and the Angular Overlap Model. _Inorg. Chem._ , **2017** , 56 (17), 10418– 10436. DOI: 10.1021/acs.inorgchem.7b01371. 

5. Bistoni, Giovanni; Auer, Alexander A.; Neese, Frank. Understanding the Role of Dispersion in Frustrated Lewis Pairs and Classical Lewis Adducts: A Domain-Based Local Pair Natural Orbital Coupled Cluster Study. _Chem. Eur. J._ , **2017** , 23 (4), 865–873. 

6. Bistoni, Giovanni; Riplinger, Christoph; Minenkov, Yury; Cavallo, Luigi; Auer, Alexander A.; Neese, Frank. Treating Subvalence Correlation Effects in Domain Based Pair Natural Orbital Coupled Cluster 

**Appendix B. Publications Related to ORCA** 

   - Calculations: An Out-of-the-Box Approach. _J. Chem. Theory Comput._ , **2017** , 13 (7), 3220–3227. DOI: 10.1021/acs.jctc.7b00352. 

7. Caldararu, Octav; Olsson, Martin A; Riplinger, Christoph; Neese, Frank; Ryde, Ulf. Binding free energies in the SAMPL5 octa-acid host–guest challenge calculated with DFT-D3 and CCSD (T). _J. Comput.-Aided Mol. Des._ , **2017** , 31 (1), 87–106. DOI: 10.1007/s10822-016-9957-5. 

8. Kubas, Adam; Noak, Johannes; Trunschke, Annette; Schlögl, Robert; Neese, Frank; Maganas, Dimitrios. A combined experimental and theoretical spectroscopic protocol for determination of the structure of heterogeneous catalysts: developing the information content of the resonance Raman spectra of M1 MoVOx. _Chem. Sci._ , **2017** , 8 (9), 6338–6353. DOI: 10.1039/C7SC01771E. 

9. Minenkov, Yury; Bistoni, Giovanni; Riplinger, Christoph; Auer, Alexander A; Neese, Frank; Cavallo, Luigi. Pair natural orbital and canonical coupled cluster reaction enthalpies involving light to heavy alkali and alkaline earth metals: the importance of sub-valence correlation. _Phys. Chem. Chem. Phys._ , **2017** , 19 (14), 9374–9391. 

10. Neese, Frank. High-Level Spectroscopy, Quantum Chemistry, and Catalysis: Not just a Passing Fad. _Angew. Chem. Int. Ed._ , **2017** , 56 (37), 11003–11010. 

11. Neese, Frank. _Quantum Chemistry and EPR Parameters_ , chapter, pages 1–22. John Wiley & Sons, Ltd, **2017** . DOI: 10.1002/9780470034590.emrstm1505. 

12. Pedersen, Kasper S; Woodruff, Daniel N; Singh, Saurabh Kumar; Tressaud, Alain; Durand, Etienne; Atanasov, Mihail; Perlepe, Panagiota; Ollefs, Katharina; Wilhelm, Fabrice; Mathonière, Corine; others. [OsF6] x-: Molecular Models for Spin-Orbit Entangled Phenomena. _Chem. Eur. J._ , **2017** , 23 (47), 11244–11248. 

13. Suturina, Elizaveta A; Nehrkorn, Joscha; Zadrozny, Joseph M; Liu, Junjie; Atanasov, Mihail; Weyhermüller, Thomas; Maganas, Dimitrios; Hill, Stephen; Schnegg, Alexander; Bill, Eckhard; others. Magneto-structural correlations in pseudotetrahedral forms of the [Co (SPh) 4] 2–complex probed by magnetometry, MCD spectroscopy, advanced EPR techniques, and ab initio electronic structure calculations. _Inorg. Chem._ , **2017** , 56 (5), 3102–3118. 

# **B.3 Classification by Topic** 

## **B.3.1** **_Ab initio_ Ligand Field Analyis** 

1. Atanasov, Mihail; Ganyushin, Dmitry; Sivalingam, Kantharuban; Neese, Frank. A Modern First-Principles View on Ligand Field Theory Through the Eyes of Correlated Multireference Wavefunctions. In Mingos, David Michael P.; Day, Peter; Dahl, Jens Peder, editors, _Molecular Electronic Structures of Transition Metal Complexes II_ , number 143 in Structure and Bonding, pages 149–220. Springer Berlin Heidelberg, **2011** . DOI: 10.1007/430_2011_57. 

2. Lang, Lucas; Atanasov, Mihail; Neese, Frank. Improvement of Ab Initio Ligand Field Theory by Means of Multistate Perturbation Theory. _J. Phys. Chem. A_ , **2020** , 124 (5), 1025–1037. DOI: 10.1021/acs.jpca.9b11227. 

3. Rao, Shashank V.; Maganas, Dimitrios; Sivalingam, Kantharuban; Atanasov, Mihail; Neese, Frank. Extended Active Space Ab Initio Ligand Field Theory: Applications to Transition-Metal Ions. _Inorg. Chem._ , **2024** , 63 (52), 24672–24684. Publisher: American Chemical Society. DOI: 10.1021/acs.inorgchem.4c03893. 

## **B.3.2 Absorption, Resonance Raman and Fluorescence Spectra** 

1. Sirohiwal, Abhishek; Berraud-Pache, Romain; Neese, Frank; Izsák, Róbert; Pantazis, Dimitrios A. Accurate Computation of the Absorption Spectrum of Chlorophyll a with Pair Natural Orbital Coupled Cluster Methods. _J. Phys. Chem. B_ , **2020** , 124 (40), 8761–8771. DOI: 10.1021/acs.jpcb.0c05761. 

2. Petrenko, Taras; Neese, Frank. Analysis and prediction of absorption band shapes, fluorescence band shapes, resonance Raman intensities, and excitation profiles using the time-dependent theory of electronic spectroscopy. _J. Chem. Phys._ , **2007** , 127 (16), 164319. DOI: 10.1063/1.2770706. 

3. Petrenko, T.; Neese, F. Efficient and automatic calculation of optical band shapes and resonance Raman spectra for larger molecules within the independent mode displaced harmonic oscillator model. _J. Chem. Phys._ , **2012** , 137, 234107. 

**B.3. Classification by Topic** 

4. Petrenko, T.; Krylova, O.; Neese, F.; Sokolowski, M. Optical Absorption and Emission Properties of Rubrene: Insight by a Combined Experimental and Theoretical Study. _New J. Phys._ , **2009** , 11, 015001. 

## **B.3.3 Analytic Hessian Implementation** 

1. Garcia-Ratés, M.; Neese, F. Efficient implementation of the analytical second derivatives of hartree-fock and hybrid DFT energies within the framework of the conductor-like polarizable continuum model. _J. Comput. Chem._ , **2019** , 40 (20), 1816–1828. DOI: 10.1002/jcc.25833. 

2. Bykov, D.; Petrenko, T.; Izsák, R.; Kossmann, S.; Becker, U.; Valeev, E.; Neese, F. Efficient implementation of the analytic second derivatives of Hartree-Fock and hybrid DFT energies: a detailed analysis of different approximations. _Mol. Phys._ , **2015** , 113, 1961. 

## **B.3.4 ANO basis sets** 

1. Neese, F.; Valeev, E. F. Revisiting the Atomic Natural Orbital Approach for Basis Sets: Robust Systematic Basis Sets for Explicitly Correlated and Conventional Correlated ab initio Methods. _J. Chem. Theory Comput._ , **2011** , 7, 33–43. 

## **B.3.5 Applications** 

1. Mondal, B.; Neese, F.; Ye, S. F. Toward Rational Design of 3d Transition Metal Catalysts for CO2 Hydrogenation Based on Insights into Hydricity-Controlled Rate-Determining Steps. _Inorg. Chem._ , **2016** , 55, 5438–5444. 

2. Mondal, B.; Neese, F.; Ye, S. F. Control in the Rate-Determining Step Provides a Promising Strategy To Develop New Catalysts for CO2 Hydrogenation: A Local Pair Natural Orbital Coupled Cluster Theory Study. _Inorg. Chem._ , **2015** , 54, 7192–7198. 

3. Krewald, V.; Retegan, M.; Cox, N.; Messinger, J.; Lubitz, W.; DeBeer, S.; Neese, F.; Pantazis, D. A. Metal oxidation states in biological water splitting. _Chem. Sci._ , **2015** , 6, 1676–1695. 

4. Kochem, A.; Weyhermuller, T.; Neese, F.; van Gastel, M. EPR and Quantum Chemical Investigation of a Bioinspired Hydrogenase Model with a Redox-Active Ligand in the First Coordination Sphere. _Organometallics_ , **2015** , 34, 995–1000. 

5. Kochem, A.; Bill, E.; Neese, F.; van Gastel, M. Mossbauer and computational investigation of a functional NiFe hydrogenase model complex. _Chem. Comm._ , **2015** , 51, 2099–2102. 

## **B.3.6 Approximate FCI** 

1. Chilkuri, V. G.; Neese, F. Comparison of many-particle representations for selected-CI I: A tree based approach. _J. Comput. Chem._ , **2021** , 42, 982–1005. 

2. Chilkuri, V. G.; Neese, F. Comparison of Many-Particle Representations for Selected Configuration Interaction: II. Numerical Benchmark Calculations. _J. Chem. Theory Comput._ , **2021** , 17, 2868–2885. 

3. Lang, Lucas; Chilkuri, Vijay Gopal; Neese, Frank. Treating Spin–Orbit Coupling and Spin–Spin Coupling in the Framework of the Iterative Configuration Expansion Selected CI method (In press). **2025** . DOI: 10.1021/acs.jctc.5c00463. 

## **B.3.7 CASSCF/NEVPT2/MRCI & Magnetism** 

1. Krupička, Martin; Sivalingam, Kantharuban; Huntington, Lee; Auer, Alexander A.; Neese, Frank. A toolchain for the automatic generation of computer codes for correlated wavefunction calculations. _J. Comput. Chem._ , **2017** , 38 (21), 1853–1868. DOI: 10.1002/jcc.24833. 

2. Lechner, M. H.; Papadopoulos, A.; Sivalingam, K.; Auer, A. A.; Koslowski, A.; Becker, U.; Wennmohs, F.; Neese, F. Code generation in ORCA: Progress, Efficiency and Tight integration. _Phys. Chem. Chem. Phys._ , **2024** , 26 (21), 15205–15220. 

**Appendix B. Publications Related to ORCA** 

3. Guo, Yang; Sivalingam, Kantharuban; Neese, Frank. Approximations of Density Matrices in N-Electron Valence State Second-Order Perturbation Theory (NEVPT2). I. Revisiting the NEVPT2 Construction. _J. Chem. Phys._ , **2021** , 154 (21), 214111. DOI: 10.1063/5.0051211. 

4. Guo, Yang; Sivalingam, Kantharuban; Kollmar, Christian; Neese, Frank. Approximations of Density Matrices in N-Electron Valence State Second-Order Perturbation Theory (NEVPT2). II. The Full Rank NEVPT2 (FRNEVPT2) Formulation. _J. Chem. Phys._ , **2021** , 154 (21), 214113. DOI: 10.1063/5.0051218. 

5. Kempfer, Emily M.; Sivalingam, Kantharuban; Neese, Frank. Efficient Implementation of Approximate Fourth Order N-Electron Valence State Perturbation Theory. _J. Chem. Theory Comput._ , **2025** , 21 (8), 3953– 3967. DOI: 10.1021/acs.jctc.4c01735. 

6. Kollmar, Christian; Sivalingam, Kantharuban; Guo, Yang; Neese, Frank. An efficient implementation of the NEVPT2 and CASPT2 methods avoiding higher-order density matrices. _J. Chem. Phys._ , **2021** , 155 (23), 234104. DOI: 10.1063/5.0072129. 

7. Sivalingam, Kantharuban; Neese, Frank. Arbitrary order N-electron valence state perturbation theory restricted to singles and doubles: NEVPTX(SD). **2026** . in preparation. 

8. Kollmar, Christian; Sivalingam, Kantharuban; Helmich-Paris, Benjamin; Angeli, Celestino; Neese, Frank. A perturbation-based super-CI approach for the orbital optimization of a CASSCF wave function. _J. Comput. Chem._ , **2019** , 40 (14), 1463–1470. DOI: 10.1002/jcc.25801. 

9. Guo, Yang; Sivalingam, Kantharuban; Chilkuri, Vijay Gopal; Neese, Frank. Approximations of density matrices in N-electron valence state second-order perturbation theory (NEVPT2). III. Large active space calculations with selected configuration interaction reference. _J. Chem. Phys._ , **2025** , 162 (14), 144110. DOI: 10.1063/5.0262473. 

10. Lang, Lucas; Sivalingam, Kantharuban; Neese, Frank. The Combination of Multipartitioning of the Hamiltonian with Canonical Van Vleck Perturbation Theory Leads to a Hermitian Variant of Quasidegenerate N- Electron Valence Perturbation Theory. _J. Chem. Phys._ , **2020** , 152 (1), 014109. DOI: 10.1063/1.5133746. 

11. Guo, Yang; Sivalingam, Kantharuban; Valeev, Edward F.; Neese, Frank. Explicitly Correlated N-Electron Valence State Perturbation Theory (NEVPT2-F12). _J. Chem. Phys._ , **2017** , 147 (6), 064110. DOI: 10.1063/1.4996560. 

12. Guo, Yang; Pavošević, Fabijan; Sivalingam, Kantharuban; Becker, Ute; Valeev, Edward F.; Neese, Frank. SparseMaps—A systematic infrastructure for reduced-scaling electronic structure methods. VI. Linear-scaling explicitly correlated N-electron valence state perturbation theory with pair natural orbital. _J. Chem. Phys._ , **2023** , 158 (12), 124120. DOI: 10.1063/5.0144260. 

13. Kollmar, Christian; Sivalingam, Kantharuban; Neese, Frank. An Alternative Choice of the Zeroth-Order Hamiltonian in CASPT2 Theory. _J. Chem. Phys._ , **2020** , 152 (21), 214110. DOI: 10.1063/5.0010019. 

14. Pathak, Shubhrodeep; Lang, Lucas; Neese, Frank. A Dynamic Correlation Dressed Complete Active Space Method: Theory, Implementation, and Preliminary Applications. _J. Chem. Phys._ , **2017** , 147, 234109. 

15. Chilkuri, V. G.; DeBeer, S.; Neese, F. Revisiting the Electronic Structure of FeS Monomers Using ab Initio Ligand Field Theory and the Angular Overlap Model. _Inorg. Chem._ , **2017** , 56, 10418. 

16. Singh, S. K.; Eng, J.; Atanasov, M.; Neese, F. Covalency and chemical bonding in transition metal complexes: An ab initio based ligand field perspective. _Coord. Chem. Rev._ , **2017** , 344, 225. 

17. Jung, J.; Atanasov, M.; Neese, F. Ab Initio Ligand-Field Theory Analysis and Covalency Trends in Actinide and Lanthanide Free Ions and Octahedral Complexes. _Inorg. Chem._ , **2017** , 56, 8802. 

18. Werncke, C. G.; Suturina, E.; Bunting, P. C.; Vendier, L.; Long, J. R.; Atanasov, M.; Neese, F.; Sabo-Etienne, S.; Bontemps, S. Homoleptic Two-Coordinate Silylamido Complexes of Chromium(I), Manganese(I), and Cobalt(I). _Chem. Eur. J._ , **2016** , 22, 1668–1674. 

19. Rechkemmer, Y.; Breitgoff, F. D.; van der Meer, M.; Atanasov, M.; Hakl, M.; Orlita, M.; Neugebauer, P.; Neese, F.; Sarkar, B.; van Slageren, J. A four-coordinate cobalt(II) single-ion magnet with coercivity and a very high energy barrier. _Nat. Commun._ , **2016** , 7, 10467. 

20. Aravena, D.; Atanasov, M.; Neese, F. Periodic Trends in Lanthanide Compounds through the Eyes of Multireference ab Initio Theory. _Inorg. Chem._ , **2016** , 55, 4457–4469. 

**B.3. Classification by Topic** 

21. Suturina, E. A.; Maganas, D.; Bill, E.; Atanasov, M.; Neese, F. Magneto-Structural Correlations in a Series of Pseudotetrahedral Co-II(XR)(4) (2-) Single Molecule Magnets: An ab Initio Ligand Field Study. _Inorg. Chem._ , **2015** , 54, 9948–9961. 

22. Schweinfurth, D.; Sommer, M. G.; Atanasov, M.; Demeshko, S.; Hohloch, S.; Meyer, F.; Neese, F.; Sarkar, B. The Ligand Field of the Azido Ligand: Insights into Bonding Parameters and Magnetic Anisotropy in a Co(II)-Azido Complex. _J. Am. Chem. Soc._ , **2015** , 137, 1993–2005. 

23. Kempfer, Emily M.; Sivalingam, Kantharuban; Neese, Frank. Evaluation of Approximate Fourth-Order N- Electron Valence Perturbation Theory (NEVPT4(SD)) for the Excited States of Organic Molecules. _Journal of Chemical Theory and Computation_ , **2025** . DOI: 10.1021/acs.jctc.5c01685. 

24. Lang, Lucas; Chilkuri, Vijay Gopal; Neese, Frank. Treating Spin–Orbit Coupling and Spin–Spin Coupling in the Framework of the Iterative Configuration Expansion Selected CI method (In press). **2025** . DOI: 10.1021/acs.jctc.5c00463. 

## **B.3.8 Corresponding Orbital Transformation** 

1. Neese, F. Definition of Corresponding Orbitals and the Diradical Character in Broken Symmetry DFT Calculations on Spin Coupled Systems. _J. Phys. Chem. Solids_ , **2004** , 65, 781–785. 

## **B.3.9 COSMO Implementation** 

1. Sinnecker, S.; Rajendran, A.; Klamt, A.; Diedenhofen, M.; Neese, F. Calculation of Solvent Shifts on Electronic G-Tensors with the Conductor-Like Screening Model (COSMO) and its Self-Consistent Generalization to Real Solvents (COSMO-RS). _J. Phys. Chem. A_ , **2006** , 110, 2235–2245. 

## **B.3.10 COSX** 

1. Dutta, A. K.; Neese, F.; Izsak, R. Speeding up equation of motion coupled cluster theory with the chain of spheres approximation. _J. Chem. Phys._ , **2016** , 144, 034102. 

2. Christian, G. J.; Neese, F.; Ye, S. F. Unravelling the Molecular Origin of the Regiospecificity in Extradiol Catechol Dioxygenases. _Inorg. Chem._ , **2016** , 55, 3853–3864. 

## **B.3.11 Coupled-Cluster and Coupled Pair Implementation (MDCI module)** 

1. Pavošević, F.; Neese, F.; Valeev, E. F. Geminal-spanning orbitals make explicitly correlated reduced-scaling coupled-cluster methods robust, yet simple. _J. Chem. Phys._ , **2014** , 141, 054106. 

2. Kollmar, C.; Neese, F. The coupled electron pair approximation: variational formulation and spin adaptation. _Mol. Phys._ , **2010** , 108, 2449–2458. 

3. Neese, F.; Wennmohs, F.; Hansen, A.; Grimme, S. Accurate Theoretical Chemistry with Coupled Electron Pair Models. _Acc. Chem. Res._ , **2009** , 42 (5), 641–648. 

4. Wennmohs, F.; Neese, F. A Comparative Study of Single Reference Correlation Methods of the Coupled-Pair Type. _Chem. Phys._ , **2008** , 343, 217–230. 

## **B.3.12 EPR/NMR** 

1. Tran, Van Anh; Neese, Frank. Double-Hybrid Density Functional Theory for g-Tensor Calculations Using Gauge Including Atomic Orbitals. _J. Chem. Phys._ , **2020** , 153 (5), 054105. DOI: 10.1063/5.0013799. 

2. Lang, Lucas; Ravera, Enrico; Parigi, Giacomo; Luchinat, Claudio; Neese, Frank. Solution of a Puzzle: HighLevel Quantum-Chemical Treatment of Pseudocontact Chemical Shifts Confirms Classic Semiempirical Theory. _J. Phys. Chem. Lett._ , **2020** , 11 (20), 8735–8744. 

3. Auer, A. A.; Tran, V. A.; Sharma, B.; Stoychev, G. L.; Marx, D.; Neese, F. A case study of density functional theory and domain-based local pair natural orbital coupled cluster for vibrational effects on EPR hyperfine coupling constants: vibrational perturbation theory versus ab initio molecular dynamics. _Mol. Phys._ , **2020** , 118 (19-20), e1797916. DOI: 10.1080/00268976.2020.1797916. 

**Appendix B. Publications Related to ORCA** 

4. Dittmer, A.; Stoychev, G. L.; Maganas, D.; Auer, A. A.; Neese, F. Computation of NMR Shielding Constants for Solids Using an Embedded Cluster Approach with DFT, Double-Hybrid DFT, and MP2. _J. Chem. Theory Comput._ , **2020** , 16 (11), 6950–6967. DOI: 10.1021/acs.jctc.0c00067. 

5. Schulz, C. E.; van Gastel, M.; Pantazis, D. A.; Neese, F. Converged Structural and Spectroscopic Properties for Refined QM/MM Models of Azurin. _Inorg. Chem._ , **2021** , 60 (10), 7399–7412. DOI: 10.1021/acs.inorgchem.1c00640. 

6. Sirohiwal, A.; Neese, F.; Pantazis, D. A. Microsolvation of the Redox-Active Tyrosine-d in Photosystem II: Correlation of Energetics with EPR Spectroscopy and Oxidation-Induced Proton Transfer. _J. Am. Chem. Soc._ , **2019** , 141 (7), 3217–3231. DOI: 10.1021/jacs.8b13123. 

7. Stoychev, G. L.; Auer, A. A.; Gauss, J.; Neese, F. DLPNO-MP2 second derivatives for the computation of polarizabilities and NMR shieldings. _J. Chem. Phys._ , **2021** , 154, 164110. 

## **B.3.13 ESD Module** 

### **Fluorescence** 

1. de Souza, Bernardo; Neese, Frank; Izsak, Robert. On the Theoretical Prediction of Fluorescence Rates from First Principles Using the Path Integral Approach. _J. Chem. Phys._ , **2018** , 148 (3), 034104. DOI: 10.1063/1.5010895. 

### **Phosphorescence** 

1. de Souza, Bernardo; Farias, Giliandro; Neese, Frank; Izsak, Robert. Predicting Phosphorescence Rates of Light Organic Molecules Using Time-Dependent Density Functional Theory and the Path Integral Approach to Dynamics. _J. Chem. Theory Comput._ , **2019** , 15 (3), 1896–1904. DOI: 10.1021/acs.jctc.8b00841. 

### **Resonance Raman** 

1. de Souza, Bernardo; Farias, Giliandro; Neese, Frank; Izsak, Robert. Efficient Simulation of Overtones and Combination Bands in Resonant Raman Spectra. _J. Chem. Phys._ , **2019** , 150 (21), 044105. DOI: 10.1063/1.5099247. 

## **B.3.14 DFT/Hartree–Fock Theory of EPR Parameters** 

1. Sandhoefer, B.; Neese, F. One-electron contributions to the g-tensor for second-order Douglas–Kroll–Hess theory. _J. Chem. Phys._ , **2012** , 137, 094102. 

2. Neese, F. Importance of Direct Spin-Spin Coupling and Spin-Flip Excitations for the Zero-Field Splittings of Transition Metal Complexes: A Case Study. _J. Am. Chem. Soc._ , **2006** , 128, 10213. 

3. Neese, F. _J. Chem. Phys._ , **2007** , 127, 164112. 

4. Sinnecker, S.; Neese, F. Spin-Spin Contributions to the Zero-Field Splitting Tensor in Organic Triplets, Carbenes and Biradicals – A Density Functional and \it ab initio Study. _J. Phys. Chem. A_ , **2006** , 110, 12267. 

5. Neese, F. Efficient and Accurate Approximations to the Molecular Spin-Orbit Coupling Operator and their use in Molecular g-Tensor Calculations. _J. Chem. Phys._ , **2005** , 122, 034107. 

6. Sinnecker, S.; Rajendran, A.; Klamt, A.; Diedenhofen, M.; Neese, F. Calculation of Solvent Shifts on Electronic G-Tensors with the Conductor-Like Screening Model (COSMO) and its Self-Consistent Generalization to Real Solvents (COSMO-RS). _J. Phys. Chem. A_ , **2006** , 110, 2235–2245. 

7. Ganyushin, D.; Gilka, N.; Taylor, P. R.; Marian, C. M.; Neese, F. The resolution of the identity approximation for calculations of spin-spin contribution to zero-field splitting parameters. _J. Chem. Phys._ , **2010** , 132, 144111. 

8. Duboc, C.; Ganyushin, D.; Sivalingam, K.; Collomb, M. N.; Neese, F. Systematic Theoretical Study of the Zero-Field Splitting in Coordination Complexes of Mn(III). Density Functional Theory versus Multireference Wave Function Approaches. _J. Phys. Chem. A_ , **2010** , 114, 10750–10758. 

9. Neese, F. First principles approach to Spin-Hamiltonian Parameters. In Misra, S. K., editor, _Multifrequency EPR: Theory and Applications_ , pages 297–326. Wiley-VCH, **2009** . 

**B.3. Classification by Topic** 

10. Pantazis, D. A.; Orio, M.; Petrenko, T.; Messinger, J.; Lubitz, W.; Neese, F. A new quantum chemical approach to the magnetic properties of oligonuclear transition metal clusters: Application to a model for the tetranuclear manganese cluster of Photosystem II. _Chem. Eur. J._ , **2009** , 15 (20), 5108–5123. 

11. Riplinger, C.; Kao, J. P. Y.; Rosen, G. M.; Kathirvelu, V.; Eaton, G. R.; Eaton, S. S.; Kutateladze, A.; Neese, F. Interaction of Radical Pairs Through-Bond and Through-Space: Scope and Limitations of the Point-Dipole Approximation in Electron Paramagnetic Resonance Spectroscopy. _J. Am. Chem. Soc._ , **2009** , 131, 10092– 10106. 

12. Cirera, J.; Ruiz, E.; Alvarez, S.; Neese, F.; Kortus, J. How to Build Molecules with Large Magnetic Anisotropy. _Chem. Eur. J._ , **2009** , 15 (16), 4078–4087. 

13. Neese, F. Spin Hamiltonian Parameters from First Principle Calculations: Theory and Application. In Hanson, G.; Berliner, L., editors, _Biological Magnetic Resonance_ , pages 175–232. **2008** . 

14. Kossmann, S.; Kirchner, B.; Neese, F. Performance of modern density functional theory for the prediction of hyperfine structure: meta-GGA and double hybrid functionals. _Molec. Phys._ , **2007** , 105, 2049–2071. 

15. Neese, F.; Wolf, A.; Reiher, M.; Fleig, T.; Hess, B. A. Higher Order Douglas-Kroll Calculation of Electric Field Gradients. _J. Chem. Phys._ , **2005** , 122, 204107. 

16. Ray, K.; Begum, A.; Weyhermüller, T.; Piligkos, S.; van Slageren, J.; Neese, F.; Wieghardt, K. The Electronic Structure of the Isoelectronic, Square Planar Complexes [Feᴵᴵ(L)₂]²⁻ and [Coᴵᴵᴵ(Lᴮᵘ)₂]⁻ (L²⁻ and (Lᴮᵘ)²⁻ = benzene-1,2-dithiolates): an Experimental and Density Functional Theoretical Study. _J. Am. Chem. Soc._ , **2005** , 127, 4403–4415. DOI: 10.1021/ja042803i. 

17. Neese, Frank. Metal and Ligand Hyperfine Couplings in Transition Metal Complexes: The Effect of Spin– Orbit Coupling as Studied by Coupled Perturbed Kohn–Sham Theory. _J. Chem. Phys._ , **2003** , 118 (9), 3939– 3948. DOI: 10.1063/1.1540619. 

18. Neese, F. Prediction of Electron Paramagnetic Resonance g-values by Coupled Perturbed Hartree-Fock and Kohn-Sham Theory. _J. Chem. Phys._ , **2001** , 115, 11080–11096. 

19. Neese, F. Theoretical Study of Ligand Superhyperfine Structure. Application to Cu(II) Complexes. _J. Phys. Chem. A_ , **2001** , 105, 4290–4299. 

## **B.3.15 Dispersion Corrections to DFT** 

1. Grimme, S.; Antony, J.; Ehrlich, S.; Krieg, H. _J. Chem. Phys._ , **2010** , 132, 154104. 

2. Grimme, S.; Ehrlich, S.; Goerigk, L. _J. Comput. Chem._ , **2011** , 32, 1456. 

3. Grimme, S. Accurate description of van der Waals complexes by density functional theory including empirical corrections. _J. Comput. Chem._ , **2004** , 25, 1463. DOI: 10.1002/jcc.20078. 

4. Wittmann, Lukas; Gordiy, Igor; Friede, Marvin; Helmich-Paris, Benjamin; Grimme, Stefan; Hansen, Andreas; Bursch, Markus. Extension of the D3 and D4 London dispersion corrections to the full actinides series. _Phys. Chem. Chem. Phys._ , **2024** , 26, 21379–21394. DOI: 10.1039/D4CP01514B. 

5. Grimme, S. Semiempirical GGA-Type Density Functional Constructed with a Long-Range Dispersion Correction. _J. Comput. Chem._ , **2006** , 27, 1787. DOI: 10.1002/jcc.20495. 

## **B.3.16 DLPNO** 

1. Pinski, P.; Riplinger, C.; Valeev, E. F.; Neese, Frank. _J. Chem. Phys._ , **2015** , 143, 034108. 

2. Pavošević, F.; Pinski, P.; Riplinger, C.; Neese, F.; Valeev, E.F. SparseMaps – A systematic infrastructure for reduced-scaling electronic structure methods. IV. Linear-scaling second-order explicitly correlated energy with pair natural orbitals. _J. Chem. Phys._ , **2016** , 144, 144109. 

3. Pinski, Peter; Neese, Frank. Communication: Exact Analytical Derivatives for the Domain-Based Local Pair Natural Orbital MP2 Method (DLPNO-MP2). _J. Chem. Phys._ , **2018** , 148, 031101. DOI: 10.1063/1.5011204. 

4. Pinski, Peter; Neese, Frank. Analytical Gradient for the Domain-Based Local Pair Natural Orbital Second Order Møller-Plesset Perturbation Theory Method (DLPNO-MP2). _J. Chem. Phys._ , **2019** , 150, 164102. 

**Appendix B. Publications Related to ORCA** 

5. Sparta, Manuel; Retegan, Marius; Pinski, Peter; Riplinger, Christoph; Becker, Ute; Neese, Frank. Multilevel Approaches within the Local Pair Natural Orbital Framework. _J. Chem. Theory Comput._ , **2017** , 13 (7), 3198– 3207. DOI: 10.1021/acs.jctc.7b00260. 

6. Riplinger, C.; Pinski, P.; Becker, U.; Valeev, E. F.; Neese, Frank. Sparse maps - A systematic infrastructure for reduced-scaling electronic structure methods. II. Linear scaling domain based pair natural orbital coupled cluster theory. _J. Chem. Phys._ , **2016** , 144, 024109. 

7. Datta, D.; Kossmann, S.; Neese, F. Analytic energy derivatives for the calculation of the first-order molecular properties using the domain-based local pair-natural orbital coupled-cluster theory. _J. Chem. Phys._ , **2016** , 175, 114101. DOI: 10.1063/1.4962369. 

8. Liakos, Dimitrios G.; Sparta, Manuel; Kesharwani, Manoj K.; Martin, Jan M. L.; Neese, Frank. Exploring the Accuracy Limits of Local Pair Natural Orbital Coupled-Cluster Theory. _J. Chem. Theory Comput._ , **2015** , 11 (4), 1525–1539. DOI: 10.1021/acs.jctc.5b00078. 

9. Guo, Yang; Sivalingam, Kantharuban; Valeev, Edward F.; Neese, Frank. SparseMaps—A Systematic Infrastructure for Reduced-Scaling Electronic Structure Methods. III. Linear-Scaling Multireference Domain-Based Pair Natural Orbital N-Electron Valence Perturbation Theory. _J. Chem. Phys._ , **2016** , 144 (9), 094111. DOI: 10.1063/1.4942769. 

10. Guo, Yang; Pavošević, Fabijan; Sivalingam, Kantharuban; Becker, Ute; Valeev, Edward F.; Neese, Frank. SparseMaps—A systematic infrastructure for reduced-scaling electronic structure methods. VI. Linear-scaling explicitly correlated N-electron valence state perturbation theory with pair natural orbital. _J. Chem. Phys._ , **2023** , 158 (12), 124120. DOI: 10.1063/5.0144260. 

11. Dutta, Achintya Kumar; Neese, Frank; Izsák, Róbert. Towards a Pair Natural Orbital Coupled Cluster Method for Excited States. _J. Chem. Phys._ , **2016** , 145 (3), 034102. 

12. Schneider, W.; Bistoni, G.; Sparta., M.; Riplinger, C.; Saitow, M.; Auer, A.; Neese, F. Decomposition of Intermolecular Interaction Energies within the Local Pair Natural Orbital Coupled Cluster Framework. _J. Chem. Theory Comput._ , **2016** , 12 (10), 4778–4792. DOI: 10.1021/acs.jctc.6b00523. 

13. Altun, A.; Neese, F.; Bistoni, G. Extrapolation to the Limit of a Complete Pair Natural Orbital Space in Local Coupled-Cluster Calculations. _J. Chem. Theory Comput._ , **2020** , 16 (10), 6142–6149. DOI: 10.1021/acs.jctc.0c00344. 

14. Guo, Yang; Riplinger, Christoph; Liakos, Dimitrios G.; Becker, Ute; Saitow, Masaaki; Neese, Frank. Linear scaling perturbative triples correction approximations for open-shell domain-based local pair natural orbital coupled cluster singles and doubles theory [DLPNO-CCSD(T/T)]. _J. Chem. Phys._ , **2020** , 152 (2), 024116. DOI: 10.1063/1.5127550. 

15. Liakos, D. G.; Guo, Y.; Neese, F. Comprehensive Benchmark Results for the Domain Based Local Pair Natural Orbital Coupled Cluster Method (DLPNO-CCSD(T)) for Closed- and Open-Shell Systems. _J. Phys. Chem. A_ , **2020** , 124 (1), 90–100. DOI: 10.1021/acs.jpca.9b05734. 

16. Pavošević, Fabijan; Peng, Chong; Pinski, Peter; Riplinger, Christoph; Neese, Frank; Valeev, Edward F. SparseMaps—A systematic infrastructure for reduced scaling electronic structure methods. V. Linear scaling explicitly correlated coupled-cluster method with pair natural orbitals. _J. Chem. Phys._ , **2017** , 146 (17), 174108. 

17. Mondal, B.; Neese, F.; Ye, S. F. Control in the Rate-Determining Step Provides a Promising Strategy To Develop New Catalysts for CO2 Hydrogenation: A Local Pair Natural Orbital Coupled Cluster Theory Study. _Inorg. Chem._ , **2015** , 54, 7192–7198. 

18. Stoychev, G. L.; Auer, A. A.; Gauss, J.; Neese, F. DLPNO-MP2 second derivatives for the computation of polarizabilities and NMR shieldings. _J. Chem. Phys._ , **2021** , 154, 164110. 

19. Kubas, A.; Berger, D.; Oberhofer, H.; Maganas, D.; Reuter, K.; Neese, F. Surface Adsorption Energetics Studied with “Gold Standard” Wave Function-Based Ab Initio Methods: Small-Molecule Binding to TiO2(110). _J. Phys. Chem. Lett._ , **2016** , 7, 4207–4212. 

20. Isegawa, M.; Neese, F.; Pantazis, D. A. Ionization Energies and Aqueous Redox Potentials of Organic Molecules: Comparison of DFT, Correlated ab Initio Theory and Pair Natural Orbital Approaches. _J. Chem. Theory Comput._ , **2016** , 12, 2272–2284. 

**B.3. Classification by Topic** 

21. Liakos, D. G.; Neese, F. Domain Based Pair Natural Orbital Coupled Cluster Studies on Linear and Folded Alkane Chains. _J. Chem. Theory Comput._ , **2015** , 11, 2137–2143. 

22. Liakos, D. G.; Neese, F. Is It Possible To Obtain Coupled Cluster Quality Energies at near Density Functional Theory Cost? Domain-Based Local Pair Natural Orbital Coupled Cluster vs Modern Density Functional Theory. _J. Chem. Theory Comput._ , **2015** , 11, 4054–4063. 

23. Demel, O.; Pittner, J.; Neese, F. A Local Pair Natural Orbital-Based Multireference Mukherjee’s Coupled Cluster Method. _J. Chem. Theory Comput._ , **2015** , 11, 3104–3114. 

24. Ni, Z. G.; Guo, Y.; Neese, F.; Li, W.; Li, S. H. Cluster-in-Molecule Local Correlation Method with an Accurate Distant Pair Correction for Large Systems. _J. Chem. Theo. Comp._ , **2021** , 17, 756–766. 

## **B.3.17 Density Functionals** 

1. Bursch, Markus; Neugebauer, Hagen; Ehlert, Sebastian; Grimme, Stefan. Dispersion corrected r²SCAN based global hybrid functionals: r²SCANh, r²SCAN0, and r²SCAN50. _J. Chem. Phys._ , **2022** , 156 (13), 134105. DOI: 10.1063/5.0086040. 

2. Wittmann, Lukas; Neugebauer, Hagen; Grimme, Stefan; Bursch, Markus. Dispersion-corrected r²SCAN based double-hybrid functionals. _J. Chem. Phys._ , **2023** , 159 (22), 224103. DOI: 10.1063/5.0174988. 

3. Neese, F.; Schwabe, T.; Grimme, S. _J. Chem. Phys._ , **2007** , 126, 124115. 

4. Ehlert, Sebastian; Huniar, Uwe; Ning, Jinliang; Furness, James W.; Sun, Jianwei; Kaplan, Aaron D.; Perdew, John P.; Brandenburg, Jan Gerit. r²SCAN-D4: Dispersion Corrected Meta-Generalized Gradient Approximation for General Chemical Applications. _J. Chem. Phys._ , **2021** , 154 (6), 061101. DOI: 10.1063/5.0041008. 

5. Grimme, S.; Neese, F. _J. Phys. Chem._ , **2007** , 127, 154116. 

6. Kossmann, S.; Kirchner, B.; Neese, F. Performance of modern density functional theory for the prediction of hyperfine structure: meta-GGA and double hybrid functionals. _Molec. Phys._ , **2007** , 105, 2049–2071. 

## **B.3.18 Composite Methods** 

1. Müller, Marcel; Hansen, Andreas; Grimme, Stefan. ωB97X-3c: A composite range-separated hybrid DFT method with a molecule-optimized polarized valence double-ζ basis set. _J. Chem. Phys._ , **2023** , 158 (1), 014103. DOI: 10.1063/5.0133026. 

2. Grimme, Stefan; Hansen, Andreas; Ehlert, Sebastian; Mewes, Jan-Michael. r2SCAN-3c: A “Swiss Army Knife” Composite Electronic-Structure Method. _J. Chem. Phys._ , **2021** , 154 (6), 064103. DOI: 10.1063/5.0040021. 

3. Grimme, S.; Brandenburg, J. G.; Bannwarth, C.; Hansen, A. Consistent structures and interactions by density functional theory with small atomic orbital basis sets. _J. Chem. Phys._ , **2015** , 143, 054107. DOI: 10.1063/1.4927476. 

4. Pracht, Philipp; Grant, David F.; Grimme, Stefan. Comprehensive Assessment of GFN Tight-Binding and Composite Density Functional Theory Methods for Calculating Gas-Phase Infrared Spectra. _J. Chem. Theory Comput._ , **2020** , 16 (11), 7044–7060. DOI: 10.1021/acs.jctc.0c00877. 

5. Sure, R.; Grimme, S. _J. Comput. Chem._ , **2013** , 34, 1672–1685. 

6. Brandenburg, J. G.; Bannwarth, C.; Hansen, A.; Grimme, S. B97-3c: A Revised Low-Cost Variant of the B97-D Density Functional Method. _J. Chem. Phys._ , **2018** , 148 (6), 064104. 

## **B.3.19 Extended Tight-Binding Methods** 

1. Ehlert, Sebastian; Stahn, Marcel; Spicher, Sebastian; Grimme, Stefan. Robust and Efficient Implicit Solvation Model for Fast Semiempirical Methods. _J. Chem. Theory Comput._ , **2021** , 17 (7), 4250–4261. DOI: 10.1021/acs.jctc.1c00471. 

2. Bannwarth, Christoph; Ehlert, Sebastian; Grimme, Stefan. GFN2-xTB—An Accurate and Broadly Parametrized Self-Consistent Tight-Binding Quantum Chemical Method with Multipole Electrostatics and 

**Appendix B. Publications Related to ORCA** 

   - Density-Dependent Dispersion Contributions. _J. Chem. Theory Comput._ , **2019** , 15 (3), 1652–1671. DOI: 10.1021/acs.jctc.8b01176. 

3. Grimme, Stefan; Bannwarth, Christoph; Shushkov, Philip. A Robust and Accurate Tight-Binding Quantum Chemical Method for Structures, Vibrational Frequencies, and Noncovalent Interactions of Large Molecular Systems Parametrized for All Spd-Block Elements (z = 1-86). _J. Chem. Theory Comput._ , **2017** , 13 (5), 1989– 2009. DOI: 10.1021/acs.jctc.7b00118. 

4. Pracht, Philipp; Caldeweyher, Eike; Ehlert, Sebastian; Grimme, Stefan. A Robust Non-Self-Consistent Tight-Binding Quantum Chemistry Method for Large Molecules. ChemRxiv, **2019** . DOI: 10.26434/chemrxiv.8326202.v1. 

5. Plett, Christoph; Katbashev, Abylay; Ehlert, Sebastian; Grimme, Stefan; Bursch, Markus. ONIOM meets xtb: efficient, accurate, and robust multi-layer simulations across the periodic table. _Phys. Chem. Chem. Phys._ , **2023** , 25, 17860–17868. DOI: 10.1039/D3CP02178E. 

6. Bursch, Markus; Hansen, Andreas; Grimme, Stefan. Fast and Reasonable Geometry Optimization of Lanthanoid Complexes with an Extended Tight Binding Quantum Chemical Method. _Inorg. Chem._ , **2017** , 56 (20), 12485–12491. DOI: 10.1021/acs.inorgchem.7b01950. 

7. Bursch, Markus; Neugebauer, Hagen; Grimme, Stefan. Structure Optimisation of Large Transition-Metal Complexes with Extended Tight-Binding Methods. _Angew. Chem. Int. Ed._ , **2019** , 58 (32), 11078–11087. DOI: 10.1002/anie.201904021. 

8. Neugebauer, Hagen; Bohle, Fabian; Bursch, Markus; Hansen, Andreas; Grimme, Stefan. Benchmark Study of Electrochemical Redox Potentials Calculated with Semiempirical and DFT Methods. _J. Phys. Chem. A_ , **2020** , 124 (35), 7166–7176. DOI: 10.1021/acs.jpca.0c05052. 

9. Bannwarth, Christoph; Caldeweyher, Eike; Ehlert, Sebastian; Hansen, Andreas; Pracht, Philipp; Seibert, Jakob; Spicher, Sebastian; Grimme, Stefan. Extended tight-binding quantum chemistry methods. _Wiley Interdiscip. Rev. Comput. Mol. Sci._ , **2021** , 11 (2), e1493. DOI: 10.1002/wcms.1493. 

## **B.3.20 Excited States Methods and Resonance Raman Spectra** 

1. Schapiro, Igor; Sivalingam, Kantharuban; Neese, Frank. Assessment of N-Electron Valence State Perturbation Theory for Vertical Excitation Energies. _J. Chem. Theory Comput._ , **2013** , 9 (8), 3567–3580. DOI: 10.1021/ct400136y. 

2. Roemelt, M.; Neese, F. Excited States of Large Open-Shell Molecules: An Efficient, General, and SpinAdapted Approach Based on a Restricted Open-Shell Ground State Wave function. _J. Phys. Chem. A_ , **2013** , 117, 3069–3082. DOI: 10.1021/jp3126126. 

3. Petrenko, T.; Kossmann, S.; Neese, F. _J. Chem. Phys._ , **2011** , 134, 054116. 

4. Grimme, S.; Neese, F. _J. Phys. Chem._ , **2007** , 127, 154116. 

5. Petrenko, T.; Ray, K.; Wieghardt, K.; Neese, F. Vibrational Markers for the Open-Shell Character of Metal bis-Dithiolenes: An Infrared, resonance Raman and Quantum Chemical Study. _J. Am. Chem. Soc._ , **2006** , 128, 4422–4436. 

6. Neese, F.; Olbrich, G. Efficient use of the Resolution of the Identity Approximation in Time-Dependent Density Functional Calculations with Hybrid Functionals. _Chem. Phys. Lett._ , **2002** , 362, 170–178. 

## **B.3.21 F12** 

1. Pavošević, F.; Pinski, P.; Riplinger, C.; Neese, F.; Valeev, E.F. SparseMaps – A systematic infrastructure for reduced-scaling electronic structure methods. IV. Linear-scaling second-order explicitly correlated energy with pair natural orbitals. _J. Chem. Phys._ , **2016** , 144, 144109. 

2. Liakos, Dimitrios G.; Izsák, Róbert; Valeev, Edward F.; Neese, Frank. What is the most efficient way to reach the canonical MP2 basis set limit? _Mol. Phys._ , **2013** , 111 (19-20), 2653–2662. DOI: 10.1080/00268976.2013.811812. 

**B.3. Classification by Topic** 

3. Guo, Yang; Sivalingam, Kantharuban; Valeev, Edward F.; Neese, Frank. Explicitly Correlated N-Electron Valence State Perturbation Theory (NEVPT2-F12). _J. Chem. Phys._ , **2017** , 147 (6), 064110. DOI: 10.1063/1.4996560. 

4. Guo, Yang; Pavošević, Fabijan; Sivalingam, Kantharuban; Becker, Ute; Valeev, Edward F.; Neese, Frank. SparseMaps—A systematic infrastructure for reduced-scaling electronic structure methods. VI. Linear-scaling explicitly correlated N-electron valence state perturbation theory with pair natural orbital. _J. Chem. Phys._ , **2023** , 158 (12), 124120. DOI: 10.1063/5.0144260. 

## **B.3.22 FOD analysis and FOD plots** 

1. Grimme, S.; Hansen, A. A Practicable Real-Space Measure and Visualization of Static Electron-Correlation Effects. _Angew. Chem. Int. Ed._ , **2015** , 54, 12308–12313. 

## **B.3.23 Gaussian Charge Scheme (C-PCM) Implementation** 

1. Garcia-Ratés, M.; Neese, F. Effect of the Solute Cavity on the Solvation Energy and its Derivatives within the Framework of the Gaussian Charge Scheme. _J. Comput. Chem._ , **2020** , 41 (9), 922–939. DOI: 10.1002/jcc.26139. 

## **B.3.24 gCP correction to HF and DFT** 

1. Kruse, Holger; Grimme, Stefan. A geometrical correction for the inter- and intra-molecular basis set superposition error in Hartree-Fock and density functional theory calculations for large systems. _J. Chem. Phys._ , **2012** , 136 (15), 154101. DOI: 10.1063/1.3700154. 

## **B.3.25 Internally Contracted Multireference CI** 

1. Sivalingam, K.; Krupicka, M.; Auer, A. A.; Neese, F. Comparison of fully internally and strongly contracted multireference configuration interaction procedures. _J. Chem. Phys._ , **2016** , 145, 054104. DOI: 10.1063/1.4950161. 

## **B.3.26 Magnetic Circular Dichroism Spectra** 

1. Ganyushin, D.; Neese, F. _J. Chem. Phys._ , **2008** , 128, 114117. 

2. Westphal, A.; Broda, H.; Kurz, P.; Neese, F.; Tuczek, F. Magnetic Circular Dichroism Spectrum of the Molybdenum(V) Complex (Mo(O)Cl₃dppe): C-Term Signs and Intensities for Multideterminant Excited Doublet States. _Inorg. Chem._ , **2012** , 51, 5748–5763. 

3. van Slageren, J.; Piligkos, S.; Neese, F. Magnetic circular dichroism spectroscopy on the Cr(8) antiferromagnetic ring. _Dalton Trans._ , **2010** , 39, 4999–5004. 

4. Sundararajan, M.; Ganyushin, D.; Ye, S.; Neese, F. Multireference \it ab initio studies of Zero-Field Splitting and Magnetic Circular Dichroism Spectra of Tetrahedral Co(II) Complexes. _Dalton Trans._ , **2009** , 30, 6021– 6036. 

5. Piligkos, S.; Slep, L.; Weyhermüller, T.; Chaudhuri, P.; Bill, E.; Neese, F. Magnetic Circular Dichroism Spectroscopy of weakly exchange coupled dimers. A model study. _Coord. Chem. Rev._ , **2009** , 253, 2352– 2362. 

6. Neese, F.; Solomon, E. I. MCD C-term Signs, Saturation Behavior and Determination of Band Polarizations in Randomly Oriented Systems with Spin S ⩾1/2. Applications to S=1/2 and S=5/2. _Inorg. Chem._ , **1999** , 38, 1847–1865. 

## **B.3.27 MCD** 

1. Ye, S. F.; Kupper, C.; Meyer, S.; Andris, E.; Navratil, R.; Krahe, O.; Mondal, B.; Atanasov, M.; Bill, E.; Roithova, J.; Meyer, F.; Neese, F. Magnetic Circular Dichroism Evidence for an Unusual Electronic Structure of a Tetracarbene-Oxoiron(IV) Complex. _J. Am. Chem. Soc._ , **2016** , 138, 14312–14325. 

**Appendix B. Publications Related to ORCA** 

2. Ye, S. F.; Xue, G. Q.; Krivokapic, I.; Petrenko, T.; Bill, E.; Que, L.; Neese, F. Magnetic circular dichroism and computational study of mononuclear and dinuclear iron(IV) complexes. _Chem. Sci._ , **2015** , 6, 2909–2921. 

## **B.3.28 MDCI** 

1. Dutta, Achintya Kumar; Neese, Frank; Izsák, Róbert. Speeding up Equation of Motion Coupled Cluster Theory with the Chain of Spheres Approximation. _J. Chem. Phys._ , **2016** , 144 (3), 034102. 

2. Veis, Libor; Antalík, Andrej; Brabec, Jiri; Neese, Frank; Legeza, Ors; Pittner, Jiri. Coupled cluster method with single and double excitations tailored by matrix product state wave functions. _J. Phys. Chem. Lett._ , **2016** , 7 (20), 4072–4078. 

## **B.3.29 Mössbauer Spectroscopy** 

1. Neese, F. _Inorg. Chim. Acta_ , **2002** , 337C, 181–192. 

2. Römelt, M.; Ye, S.; Neese, F. _Inorg. Chem._ , **2009** , 48, 784. 

3. Datta, D.; Saitow, M.; Sandhofer, B.; Neese, F. Fe-57 Mossbauer parameters from domain based local pairnatural orbital coupled-cluster theory. _J. Chem. Phys._ , **2020** , 153, 064104. 

4. Sinnecker, S.; Slep, L.; Bill, E.; Neese, F. Performance of Nonrelativistic and Quasirelativistic Hybrid DFT for the Prediction of Electric and Magnetic Hyperfine Parameters in ⁵⁷Fe Mössbauer Spectra. _Inorg. Chem._ , **2005** , 44, 2245–2254. 

## **B.3.30 Multireference CI Module and its application to EPR properties and optical spectra** 

1. Neese, F. Importance of Direct Spin-Spin Coupling and Spin-Flip Excitations for the Zero-Field Splittings of Transition Metal Complexes: A Case Study. _J. Am. Chem. Soc._ , **2006** , 128, 10213. 

2. Atanasov, Mihail; Ganyushin, Dmitry; Pantazis, Dimitrios A.; Sivalingam, Kantharuban; Neese, Frank. Detailed Ab Initio First-Principles Study of the Magnetic Anisotropy in a Family of Trigonal Pyramidal Iron(II) Pyrrolide Complexes. _Inorg. Chem._ , **2011** , 50 (16), 7460–7477. DOI: 10.1021/ic200196k. 

3. Neese, Frank; Petrenko, Taras; Ganyushin, Dmitry; Olbrich, Gottfried. Advanced Aspects of Ab Initio Theoretical Optical Spectroscopy of Transition Metal Complexes: Multiplets, Spin-Orbit Coupling and Resonance Raman Intensities. _Coordin. Chem. Rev._ , **2007** , 251 (3-4), 288–327. DOI: 10.1016/j.ccr.2006.05.019. 

4. Neese, F. _Chem. Phys. Lett._ , **2003** , 380, 721–728. 

5. Ganyushin, D.; Neese, F. _J. Chem. Phys._ , **2008** , 128, 114117. 

6. Nooijen, Marcel; Demel, Ondrej; Datta, Dipayan; Kong, Liguo; Shamasundar, K. R.; Lotrich, V.; Huntington, Lee M.; Neese, Frank. Communication: Multireference Equation of Motion Coupled Cluster: A Transform and Diagonalize Approach to Electronic Structure. _J. Chem. Phys._ , **2014** , 140 (8), 081102. 

7. Neese, F.; Solomon, E. I. _Inorg. Chem._ , **1998** , 37, 6568–6582. 

8. Petrenko, Taras; Neese, Frank. Analysis and prediction of absorption band shapes, fluorescence band shapes, resonance Raman intensities, and excitation profiles using the time-dependent theory of electronic spectroscopy. _J. Chem. Phys._ , **2007** , 127 (16), 164319. DOI: 10.1063/1.2770706. 

9. Ganyushin, D.; Neese, F. _J. Chem. Phys._ , **2013** , 138, 104113. 

10. Duboc, C.; Ganyushin, D.; Sivalingam, K.; Collomb, M. N.; Neese, F. Systematic Theoretical Study of the Zero-Field Splitting in Coordination Complexes of Mn(III). Density Functional Theory versus Multireference Wave Function Approaches. _J. Phys. Chem. A_ , **2010** , 114, 10750–10758. 

11. Demel, O.; Pittner, J.; Neese, F. A Local Pair Natural Orbital-Based Multireference Mukherjee’s Coupled Cluster Method. _J. Chem. Theory Comput._ , **2015** , 11, 3104–3114. 

12. Sundararajan, M.; Ganyushin, D.; Ye, S.; Neese, F. Multireference \it ab initio studies of Zero-Field Splitting and Magnetic Circular Dichroism Spectra of Tetrahedral Co(II) Complexes. _Dalton Trans._ , **2009** , 30, 6021– 6036. 

**B.3. Classification by Topic** 

13. Lang, L.; Sivalingam, K.; Neese, F. The combination of multipartitioning of the Hamiltonian with canonical Van Vleck perturbation theory leads to a Hermitian variant of quasidegenerate N-electron valence perturbation theory. _J. Chem. Phys._ , **2020** , 152, 034106. 

14. Atanasov, M.; Zadrozny, J. M.; Long, J. R.; Neese, F. A theoretical analysis of chemical bonding, vibronic coupling, and magnetic anisotropy in linear iron(II) complexes with single-molecule magnet behavior. _Chem. Sci._ , **2013** , 4, 139–156. 

15. Neese, F.; Pantazis, D. A. What is not required to make a single molecule magnet. _Faraday Discuss._ , **2011** , 148, 229–238. 

16. Neese, F. Analytic Derivative Calculation of Electronic g-Tensors based on Multireference Configuration Interaction Wavefunctions. _Mol. Phys._ , **2007** , 105, 2507–2514. 

17. Neese, Frank. Theoretical spectroscopy of model-nonheme [Fe(IV)OL5]2+ complexes in their lowest triplet and quintet states using multireference ab initio and density functional theory methods. _J. Inorg. Biochem._ , **2006** , 100 (4), 716–726. High-valent iron intermediates in biology. DOI: 10.1016/j.jinorgbio.2006.01.020. 

18. Ganyushin, D.; Neese, F. First Principle Calculation of Zero-Field Splittings. _J. Chem. Phys._ , **2006** , 125, 024103. 

19. Ray, K.; Weyhermüller, T.; Neese, F.; Wieghardt, K. Electronic Structure of Square-Planar Bis(benzene1,2-dithiolate)metal Complexes [M(L)₂]ᶻ(z=2-,1-,0; M = Ni, Pd, Pt, Cu, Au): An experimental, Density Functional and Correlated \it ab initio Study. _Inorg. Chem._ , **2005** , 44, 5345–5360. 

20. Schöneboom, J.; Neese, F.; Thiel, W. Towards Identification of the Compound I Reactive Intermediate in Cytochrome P450 Chemistry: A QM/MM Study of its EPR and Mössbauer Parameters. _J. Am. Chem. Soc._ , **2005** , 127, 5840–5853. 

21. Wanko, M.; Hoffmann, M.; Strodel, P.; Thiel, W.; Neese, F.; Frauenheim, T.; Elstner, M. Calculating Absorption Shifts for Retinal Proteins: Computational Challenges. _J. Phys. Chem. B_ , **2005** , 109, 3606–3615. 

22. Neese, F. Sum Over States Based Multireference \it ab initio Calculation of EPR Spin Hamiltonian Parameters for Transition Metal Complexes. A Case Study. _Mag. Res. Chem._ , **2004** , 42, S187–S198. 

23. Neese, F. A Spectroscopy Oriented Configuration Interaction Procedure. _J. Chem. Phys._ , **2003** , 119, 9428– 9443. 

24. Neese, F. Configuration Interaction Calculation of Electronic g-Tensors in Transition Metal Complexes. _Int. J. Quant. Chem._ , **2001** , 83, 104–114. 

25. Chalupský, J.; Neese, F.; Solomon, E. I.; Ryde, U.; Rulíšek, L. Identification of intermediates in the reaction cycle of multicopper oxidases by quantum chemical calculations of spectroscopic parameters. _Inorg. Chem._ , **2006** , 45, 11051–11059. 

## **B.3.31 NRVS** 

1. Ogata, H.; Kramer, T.; Wang, H. X.; Schilter, D.; Pelmenschikov, V.; van Gastel, M.; Neese, F.; Rauchfuss, T. B.; Gee, L. B.; Scott, A. D.; Yoda, Y.; Tanaka, Y.; Lubitz, W.; Cramer, S. P. Hydride bridge in NiFehydrogenase observed by nuclear resonance vibrational spectroscopy. _Nat. Commun._ , **2015** , 6, 7890. 

## **B.3.32 Nuclear Resonance Vibrational Spectra** 

1. Petrenko, Taras; DeBeer-George, Serena; Aliaga-Alcalde, Núria; Bill, Eckhard; Mienert, Bernd; Xiao, Yuming; Guo, YiSong; Sturhahn, Wolfgang; Cramer, Stephen P.; Wieghardt, Karl; Neese, Frank. Characterization of a Genuine Iron(V)-Nitrido Species by Nuclear Resonant Vibrational Spectroscopy Coupled to Density Functional Calculations. _J. Am. Chem. Soc._ , **2007** , 129, 11053–11060. 

2. Petrenko, T.; Sturhahn, W.; Neese, F. First principles calculation of Nuclear Resonance Vibrational Spectra. _Hyperfine Interact._ , **2008** , 175, 165–174. 

**Appendix B. Publications Related to ORCA** 

## **B.3.33 Orbital Optimized MP2** 

1. Neese, F.; Schwabe, T.; Kossmann, S.; Schirmer, B.; Grimme, S. _J. Chem. Theory Comput._ , **2009** , 5, 3060. 

2. Shirazi, R. G.; Pantazis, D. A.; Neese, F. Performance of density functional theory and orbital-optimised second-order perturbation theory methods for geometries and singlet-triplet state splittings of aryl-carbenes. _Mol. Phys._ , **2020** , 118, e1750456. 

3. Sandhoefer, B.; Kossmann, S.; Neese, F. Derivation and assessment of relativistic hyperfine-coupling tensors on the basis of orbital-optimized second-order Møller-Plesset perturbation theory and the second-order Douglas– Kroll–Hess transformation. _J. Chem. Phys._ , **2013** , 138, 104102. 

4. Kossmann, S.; Neese, F. Correlated ab Initio Spin Densities for Larger Molecules: Orbital-Optimized SpinComponent-Scaled MP2 Method. _J. Phys. Chem. A_ , **2010** , 114, 11768–11781. 

## **B.3.34 Pair Natural Orbital Local Correlation Methods** 

1. Kollmar, Christian; Neese, Frank. The relationship between double excitation amplitudes and Z vector components in some post-Hartree-Fock correlation methods. _J. Chem. Phys._ , **2011** , 135 (6), 064103. DOI: 10.1063/1.3618720. 

2. Kollmar, Christian; Neese, Frank. An orbital-invariant and strictly size extensive post-Hartree-Fock correlation functional. _J. Chem. Phys._ , **2011** , 135 (8), 084102. DOI: 10.1063/1.3624567. 

3. Huntington, Lee M. J.; Hansen, Andreas; Neese, Frank; Nooijen, Marcel. Accurate Thermochemistry from a Parameterized Coupled-Cluster Singles and Doubles Model and a Local Pair Natural Orbital Based Implementation for Applications to Larger Systems. _J. Chem. Phys._ , **2012** , 136, 064101. DOI: 10.1063/1.3682325. 

4. Neese, F.; Hansen, A.; Liakos, D. G. _J. Chem. Phys._ , **2009** , 131, 064103. 

5. Hansen, A.; Liakos, D. G.; Neese, F. _J. Chem. Phys._ , **2011** , 135, 214102. 

6. Liakos, D. G.; Neese, F. Improved correlation energy extrapolation schemes based on local pair natural orbital methods. _J. Phys. Chem. A_ , **2012** , 116 (19), 4801–4816. DOI: 10.1021/jp302096v. 

7. Riplinger, C.; Neese, F. _J. Chem. Phys._ , **2013** , 138, 034106. 

8. Neese, F.; Wennmohs, F.; Hansen, A. _J. Chem. Phys._ , **2009** , 130, 114108. 

9. Riplinger, C.; Sandhoefer, B.; Hansen, A.; Neese, F. _J. Chem. Phys._ , **2013** , 139, 134101. 

10. Izsák, R.; Hansen, A.; Neese, F. The resolution of identity and chain of spheres approximations for the LPNOCCSD singles Fock term. _Mol. Phys._ , **2012** , 110, 2413–2417. 

11. Liakos, D. G.; Hansen, A.; Neese, F. Weak Molecular Interactions Studied with Parallel Implementations of the Local Pair Natural Orbital Coupled Pair and Coupled Cluster Methods. _J. Chem. Theory Comput._ , **2011** , 7, 76–87. 

## **B.3.35 PBEh-3c method** 

1. Grimme, S.; Brandenburg, J. G.; Bannwarth, C.; Hansen, A. Consistent structures and interactions by density functional theory with small atomic orbital basis sets. _J. Chem. Phys._ , **2015** , 143, 054107. DOI: 10.1063/1.4927476. 

## **B.3.36 QM/MM** 

1. Rokhsana, D.; Large, T. A. G.; Dienst, M. C.; Retegan, M.; Neese, F. A realistic in silico model for structure/function studies of molybdenum-copper CO dehydrogenase. _Inorg. Chem._ , **2016** , 21, 491–499. 

2. Retegan, M.; Krewald, V.; Mamedov, F.; Neese, F.; Lubitz, W.; Cox, N.; Pantazis, D. A. A five-coordinate Mn(IV) intermediate in biological water oxidation: spectroscopic signature and a pivot mechanism for water binding. _Chem. Sci._ , **2016** , 7, 72–84. 

3. Sundararajan, M.; Neese, F. Distal Histidine Modulates the Unusual O-Binding of Nitrite to Myoglobin: Evidence from the Quantum Chemical Analysis of EPR Parameters. _Inorg. Chem._ , **2015** , 54, 7209–7217. 

**B.3. Classification by Topic** 

## **B.3.37 QM/MM calculations with ORCA** 

1. Schulz, C. E.; van Gastel, M.; Pantazis, D. A.; Neese, F. Converged Structural and Spectroscopic Properties for Refined QM/MM Models of Azurin. _Inorg. Chem._ , **2021** , 60 (10), 7399–7412. DOI: 10.1021/acs.inorgchem.1c00640. 

2. Schulz, C. E.; Castillo, R. G.; Pantazis, D. A.; DeBeer, S.; Neese, F. Structure-Spectroscopy Correlations for Intermediate q of Soluble Methane Monooxygenase: Insights from QM/MM Calculations. _J. Am. Chem. Soc._ , **2021** , 143 (17), 6560–6577. DOI: 10.1021/jacs.1c01180. 

3. Schöneboom, J.; Neese, F.; Thiel, W. Towards Identification of the Compound I Reactive Intermediate in Cytochrome P450 Chemistry: A QM/MM Study of its EPR and Mössbauer Parameters. _J. Am. Chem. Soc._ , **2005** , 127, 5840–5853. 

4. Wanko, M.; Hoffmann, M.; Strodel, P.; Thiel, W.; Neese, F.; Frauenheim, T.; Elstner, M. Calculating Absorption Shifts for Retinal Proteins: Computational Challenges. _J. Phys. Chem. B_ , **2005** , 109, 3606–3615. 

5. Sundararajan, M.; Neese, F. Detailed QM/MM study of the Electron Paramagnetic Resonance Parameters of Nitrosyl Myoglobin. _J. Chem. Theory Comput._ , **2012** , 8, 563–574. 

6. Radoul, M.; Sundararajan, M.; Potapov, A.; Riplinger, C.; Neese, F.; Goldfarb, D. Revisiting the nitrosyl complex of myoglobin by high-field pulse EPR spectroscopy and quantum mechanical calculations. _Phys. Chem. Chem. Phys._ , **2010** , 12, 7276–7289. 

7. Sundararajan, M.; Riplinger, C.; Orio, M.; Wennmohs, F.; Neese, F. Spectroscopic Properties of ProteinBound Cofactors: Calculation by Combined Quantum Mechanical/Molecular Mechanical (QM/MM) Approaches. In _Encyclopedia of Inorganic Chemistry_ . **2009** . 

8. Altun, A.; Kumar, D.; Neese, F.; Thiel, W. Multi-reference Ab Initio QM/MM Study on Intermediates in the Catalytic Cycle of Cytochrome P450cam. _J. Phys. Chem._ , **2008** , 112, 12904–12910. 

9. Sinnecker, S.; Neese, F. QM/MM Calculations with DFT for Taking into Account Protein Effects on the EPR and Optical Spectra of Metalloproteins. Plastocyanin as a Case Study. _J. Comp. Chem._ , **2006** , 27, 1463–1475. 

10. Riplinger, C.; Neese, F. The Reaction Mechanism of Cytochrome P450 NO Reductase: A Detailed Quantum Mechanics/Molecular Mechanics Study. _ChemPhysChem_ , **2011** , 12, 3192–3203. 

11. Chalupský, J.; Neese, F.; Solomon, E. I.; Ryde, U.; Rulíšek, L. Identification of intermediates in the reaction cycle of multicopper oxidases by quantum chemical calculations of spectroscopic parameters. _Inorg. Chem._ , **2006** , 45, 11051–11059. 

## **B.3.38 Relativity and SARC Basis Sets** 

1. Pantazis, D. A.; Chen, X.-Y.; Landis, C. R.; Neese, F. _J. Chem. Theory Comput._ , **2008** , 4, 908–919. 

2. Bühl, M.; Reimann, C.; Pantazis, D. A.; Bredow, T.; Neese, F. Geometries of Third-Row TransitionMetal Complexes from Density-Functional Theory. _J. Chem. Theory Comput._ , **2008** , 4, 1449–1459. DOI: 10.1021/ct800172j. 

3. Pantazis, D. A.; Neese, F. _J. Chem. Theory Comput._ , **2009** , 5, 2229–2238. 

4. Pantazis, D. A.; Neese, F. _J. Chem. Theory Comput._ , **2011** , 7, 677–684. 

5. Pantazis, D. A.; Neese, F. _Theor. Chem. Acc._ , **2012** , 131, 1292. 

6. Rolfes, Julian D.; Neese, Frank; Pantazis, Dimitrios A. All-Electron Scalar Relativistic Basis Sets for the Elements Rb–Xe. _J. Comput. Chem._ , **2020** , 41, 1842–1849. DOI: 10.1002/jcc.26355. 

7. Aravena, D.; Neese, F.; Pantazis, Dimitrios A. Improved Segmented All-Electron Relativistically Contracted Basis Sets for the Lanthanides. _J. Chem. Theory Comput._ , **2016** , 12, 1148–1156. DOI: 10.1021/acs.jctc.5b01048. 

**Appendix B. Publications Related to ORCA** 

## **B.3.39 Resonance Raman** 

1. de Souza, Bernardo; Farias, Giliandro; Neese, Frank; Izsak, Robert. Efficient Simulation of Overtones and Combination Bands in Resonant Raman Spectra. _J. Chem. Phys._ , **2019** , 150 (21), 044105. DOI: 10.1063/1.5099247. 

2. Maganas, D.; Trunschke, A.; Schlogl, R.; Neese, F. A unified view on heterogeneous and homogeneous catalysts through a combination of spectroscopy and quantum chemistry. _Faraday Discuss._ , **2016** , 188, 181–197. 

## **B.3.40 SOC on TD-DFT** 

1. de Souza, Bernardo; Farias, Giliandro; Neese, Frank; Izsak, Robert. Predicting Phosphorescence Rates of Light Organic Molecules Using Time-Dependent Density Functional Theory and the Path Integral Approach to Dynamics. _J. Chem. Theory Comput._ , **2019** , 15 (3), 1896–1904. DOI: 10.1021/acs.jctc.8b00841. 

## **B.3.41 SOSCF Method** 

1. Neese, F. Approximate Second Order Convergence for Spin Unrestricted Wavefunctions. _Chem. Phys. Lett._ , **2000** , 325, 93–98. 

## **B.3.42 The Split-J, Split-RI-J, RIJCOSX and RI-JK methods** 

1. Neese, F.; Wennmohs, F.; Hansen, A.; Becker, U. _Chem. Phys._ , **2009** , 356, 98–109. 

2. Kossmann, Simone; Neese, Frank. Comparison of two efficient approximate Hartee–Fock approaches. _Chem. Phys. Lett._ , **2009** , 481 (4-6), 240–243. DOI: 10.1016/j.cplett.2009.10.007. 

3. Izsák, Róbert; Neese, Frank. An Overlap Fitted Chain of Spheres Exchange Method. _J. Chem. Phys._ , **2011** , 135, 144105. DOI: 10.1063/1.3644029. 

4. Izsák, R.; Neese, F. Speeding up spin-component-scaled third-order pertubation theory with the chain of spheres approximation: the COSX-SCS-MP3 method. _Mol. Phys._ , **2013** , 111, 1190. 

5. Kossmann, S.; Neese, F. Efficient Structure Optimization with Second-Order Many-Body Perturbation Theory: The RIJCOSX-MP2 Method. _J. Chem. Theory Comput._ , **2010** , 6, 2325–2338. 

6. Neese, F. An Improvement of the Resolution of the Identity Approximation for the Calculation of the Coulomb Matrix. _J. Comp. Chem._ , **2003** , 24, 1740–1747. 

## **B.3.43 sTDA and sTD-DFT approaches for electronic spectra** 

1. Grimme, S. A simplified Tamm–Dancoff density functional approach for the electronic excitation spectra of very large molecules. _J. Chem. Phys._ , **2013** , 138, 244104. DOI: 10.1063/1.4811330. 

2. Bannwarth, C.; Grimme, S. A simplified time-dependent density functional theory approach for electronic ultraviolet and circular dichroism spectra of very large molecules. _Comp. Theor. Chem._ , **2014** , 1040 –1041, 45–53. DOI: 10.1016/j.comptc.2014.02.023. 

3. Risthaus, T.; Hansen, A.; Grimme, S. _Phys. Chem. Chem. Phys._ , **2014** , 16, 14408–14419. 

## **B.3.44 XAS/XES** 

1. Van Kuiken, B. E.; Hahn, A. W.; Maganas, D.; DeBeer, S. Measuring Spin-Allowed and Spin-Forbidden d-d Excitations in Vanadium Complexes with 2p3d Resonant Inelastic X-ray Scattering. _Inorg. Chem._ , **2016** , 55, 11497–11501. 

2. Rees, J. A.; Wandzilak, A.; Maganas, D.; Wurster, N. I. C.; Hugenbruch, S.; Kowalska, J. K.; Pollock, C. J.; Lima, F. A.; Finkelstein, K. D.; DeBeer, S. Experimental and theoretical correlations between vanadium K- edge X-ray absorption and K emission spectra. _J. Biol. Inorg. Chem._ , **2016** , 21, 793–805. 

3. Martin-Diaconescu, V.; Chacon, K. N.; Delgado-Jaime, M. U.; Sokaras, D.; Weng, T. C.; DeBeer, S.; Blackburn, N. J. K β Valence to Core X-ray Emission Studies of Cu(I) Binding Proteins with Mixed Methionine - Histidine Coordination. Relevance to the Reactivity of the M- and H-sites of Peptidylglycine Monooxygenase. _Inorg. Chem._ , **2016** , 55, 3431–3439. 

**B.3. Classification by Topic** 

4. Kowalska, J. K.; Hahn, A. W.; Albers, A.; Schiewer, C. E.; Bjornsson, R.; Lima, F. A.; Meyer, F.; DeBeer, S. X-ray Absorption and Emission Spectroscopic Studies of L2Fe2S2 (n) Model Complexes: Implications for the Experimental Evaluation of Redox States in Iron-Sulfur Clusters. _Inorg. Chem._ , **2016** , 55, 4485–4497. 

5. Rees, J. A.; Martin-Diaconescu, V.; Kovacs, J. A.; DeBeer, S. X-ray Absorption and Emission Study of Dioxygen Activation by a Small-Molecule Manganese Complex. _Inorg. Chem._ , **2015** , 54, 6410–6422. 

6. Rees, J. A.; Bjornsson, R.; Schlesier, J.; Sippel, D.; Einsle, O.; DeBeer, S. The Fe-V Cofactor of Vanadium Nitrogenase Contains an Interstitial Carbon Atom. _Angew. Chem. Int. Ed._ , **2015** , 54, 13249–13252. 

7. Maganas, D.; Trunschke, A.; Schlogl, R.; Neese, F. A unified view on heterogeneous and homogeneous catalysts through a combination of spectroscopy and quantum chemistry. _Faraday Discuss._ , **2016** , 188, 181–197. 

## **B.3.45 X-Ray Absorption and X-Ray Emission Spectra** 

1. Maganas, Dimitrios; Kowalska, Joanna K.; Nooijen, Marcel; DeBeer, Serena; Neese, Frank. Comparison of Multireference Ab Initio Wavefunction Methodologies for X-Ray Absorption Edges: A Case Study on [Fe(II/III)Cl₄]²⁻/¹⁻ Molecules. _J. Chem. Phys._ , **2019** , 150 (10), 104106. DOI: 10.1063/1.5051613. 

2. Roemelt, M.; Beckwith, M. A.; Duboc, C.; Collomb, M.-N.; Neese, F.; DeBeer, S. Manganese K-Edge X-Ray Absorption Spectroscopy as a Probe of the Metal-Ligand Interactions in Coordination Compounds. _Inorg. Chem._ , **2012** , 51, 680–687. 

3. Chandrasekaran, P.; Stieber, S. C. E.; Collins, T. J.; Que, L.; Neese, F.; DeBeer, S. Prediction of highvalent iron K-edge absorption spectra by time-dependent Density Functional Theory. _Dalton Trans._ , **2011** , 40, 11070–11079. 

4. Beckwith, M. A.; Roemelt, M.; Collomb, M. N.; Duboc, C.; Weng, T. C.; Bergmann, U.; Glatzel, P.; Neese, F.; DeBeer, S. Manganese K beta X-ray Emission Spectroscopy As a Probe of Metal-Ligand Interactions. _Inorg. Chem._ , **2011** , 50, 8397–8409. 

5. Lee, N.; Petrenko, T.; Bergmann, U.; Neese, F.; DeBeer, S. Probing Valence Orbital Composition with Iron K beta X-ray Emission Spectroscopy. _J. Am. Chem. Soc._ , **2010** , 132, 9715–9727. 

6. DeBeer-George, S.; Neese, F. Calibration of Scalar Relativistic Density Functional Theory for the Calculation of Sulfur K-Edge X-ray Absorption Spectra. _Inorg. Chem._ , **2010** , 49, 1849–1853. 

7. DeBeer-George, S.; Petrenko, T.; Neese, F. Prediction of Iron- K-edge Absorption Spectra using TimeDependent Density Functional Theory. _J. Phys. Chem. A_ , **2008** , 112, 12936–12943. 

8. DeBeer-George, S.; Petrenko, T.; Neese, F. Time-dependent density functional calculations of ligand K-edge X-ray absorption spectra. _Inorg. Chim. Acta_ , **2008** , 361, 965–972. 

# **B.4 Applications that make use of or include the following** 

1. Atanasov, Mihail; Ganyushin, Dmitry; Pantazis, Dimitrios A.; Sivalingam, Kantharuban; Neese, Frank. Detailed Ab Initio First-Principles Study of the Magnetic Anisotropy in a Family of Trigonal Pyramidal Iron(II) Pyrrolide Complexes. _Inorg. Chem._ , **2011** , 50 (16), 7460–7477. DOI: 10.1021/ic200196k. 

2. Maganas, Dimitrios; Sottini, Silvia; Kyritsis, Panayotis; Groenen, Edgar J. J.; Neese, Frank. Theoretical Analysis of the Spin Hamiltonian Parameters in Co(II)S₄ Complexes, Using Density Functional Theory and Correlated ab initio Methods. _Inorg. Chem._ , **2011** , 50 (18), 8741–8754. DOI: 10.1021/ic200299y. 

3. Petrenko, T.; Ray, K.; Wieghardt, K.; Neese, F. Vibrational Markers for the Open-Shell Character of Metal bis-Dithiolenes: An Infrared, resonance Raman and Quantum Chemical Study. _J. Am. Chem. Soc._ , **2006** , 128, 4422–4436. 

4. Neese, F.; Pantazis, D. A. What is not required to make a single molecule magnet. _Faraday Discuss._ , **2011** , 148, 229–238. 

5. Kruse, H.; Mladek, A.; Gkionis, K.; Hansen, A.; Grimme, S.; Sponer, J. Quantum Chemical Benchmark Study on 46 RNA Backbone Families Using a Dinucleotide Unit. _J. Chem. Theory Comput._ , **2015** , 11, 4972. 

6. Qu, Z.-W.; Hansen, A.; Grimme, S. Co-C Bond Dissociation Energies in Cobalamin Derivatives and Dispersion Effects: Anomaly or Just Challenging? _J. Chem. Theory Comput._ , **2015** , 11, 1037. 

**Appendix B. Publications Related to ORCA** 

7. Hansen, A.; Bannwarth, C.; Grimme, S.; Petrović, P.; Werlé, C.; Djukic, J.-P. The Thermochemistry of London Dispersion-Driven Transition Metal Reactions: Getting the ’Right Answer for the Right Reason’. _ChemistryOpen_ , **2014** , 3, 177. 

8. Krewald, V.; Neese, F.; Pantazis, D. A. On the magnetic and spectroscopic properties of high-valent Mn₃CaO₄ cubanes as structural units of natural and artificial water oxidizing catalysts. _J. Am. Chem. Soc._ , **2013** , 135, 5726–5739. 

9. Kampa, M.; Pandelia, M.-E.; Lubitz, W.; van Gastel, M.; Neese, F. A Metal-Metal Bond in the Light-Induced State of [NiFe] Hydrogenases with Relevance to Hydrogen Evolution. _J. Am. Chem. Soc._ , **2013** , 135, 3915– 3925. 

10. Pandelia, M.-E.; Bykov, D.; Izsák, R.; Infossi, P.; Giudici-Orticoni, M.-T.; Bill, E.; Neese, F.; Lubitz, W. Electronic structure of the unique [4Fe-3S] cluster in O₂-tolerant hydrogenases characterized by Fe-57 Mossbauer and EPR spectroscopy. _Proc. Natl. Acad. Sci. USA_ , **2013** , 110, 483–488. 

11. Atanasov, M.; Surawatanawong, P.; Wieghardt, K.; Neese, F. A theoretical study of zero-field splitting in Fe(IV)S₆ (S = 1) and Fe(III)S₆ (S = 1/2) core complexes, [Feᴵⱽ(Et₂dtc)₃₋ₙ(mnt)ₙ]⁽ⁿ⁻¹⁾⁻ and [Feᴵᴵᴵ(Et₂dtc)₃₋ₙ(mnt)ₙ]ⁿ⁻ (n=0, 1, 2, 3): The origin of the magnetic anisotropy. _Coord. Chem. Rev._ , **2013** , 257 (1), 27–41. 

12. Retegan, M.; Collomb, M.-N.; Neese, F.; Duboc, C. A combined high-field EPR and quantum chemical study on a weakly ferromagnetically coupled dinuclear Mn(III) complex. A complete analysis of the EPR spectrum beyond the strong coupling limit. _Phys. Chem. Chem. Phys._ , **2013** , 15, 223–234. 

13. Zadrozny, J. M.; Atanasov, M.; Bryan, A. M.; Lin, C. Y.; Rekken, B. D.; Power, P. P.; Neese, F.; Long, J. R. Slow magnetization dynamics in a series of two-coordinate iron(II) complexes. _Chem. Sci._ , **2013** , 4, 125–138. 

14. Weber, K.; Krämer, T.; Shafaat, H. S.; Weyhermüller, T.; Bill, E.; van Gastel, M.; Neese, F.; Lubitz, W. A Functional [NiFe]-Hydrogenase Model Compound That Undergoes Biologically Relevant Reversible Thiolate Protonation. _J. Am. Chem. Soc._ , **2012** , 134, 20745–20755. 

15. Kampa, M.; Lubitz, W.; van Gastel, M.; Neese, F. Computational study of the electronic structure and magnetic properties of the Ni-C state in [NiFe] hydrogenases including the second coordination sphere. _J. Biol. Inorg. Chem._ , **2012** , 17, 1269–1281. 

16. Atanasov, M.; Comba, P.; Helmle, S.; Müller, D.; Neese, F. Zero-Field Splitting in a Series of Structurally Related Mononuclear Niᴵᴵ-Bispidine Complexes. _Inorg. Chem._ , **2012** , 51, 12324–12335. 

17. Shafaat, H. S.; Weber, K.; Petrenko, T.; Neese, F.; Lubitz, W. Key Hydride Vibrational Modes in [NiFe] Hydrogenase Model Compounds Studied by Resonance Raman Spectroscopy and Density Functional Calculations. _Inorg. Chem._ , **2012** , 51, 11787–11797. 

18. Argirevic, T.; Riplinger, C.; Stubbe, J.; Neese, F.; Bennati, M. ENDOR Spectroscopy and DFT Calculations: Evidence for the Hydrogen-Bond Network Within α2 in the PCET of E. coli Ribonucleotide Reductase. _J. Am. Chem. Soc._ , **2012** , 134, 17661–17670. 

19. Albrecht, C.; Shi, L. L.; Perez, J. M.; van Gastel, M.; Schwieger, S.; Neese, F.; Streubel, R. Deoxygenation of Coordinated Oxaphosphiranes: A New Route to P=C Double-Bond Systems. _Chem. Eur. J._ , **2012** , 18, 9780–9783. 

20. Maganas, D.; Krzystek, J.; Ferentinos, E.; Whyte, A. M.; Robertson, N.; Psycharis, V.; Terzis, A.; Neese, F.; Kyritsis, P. Investigating Magnetostructural Correlations in the Pseudooctahedral trans-Niᴵᴵ(OPPh₂) (EPPh₂)N₂(sol)₂ Complexes (E = S, Se; sol = DMF, THF) by Magnetometry, HFEPR, and ab Initio Quantum Chemistry. _Inorg. Chem._ , **2012** , 51, 7218–7231. 

21. Ye, S. F.; Neese, F. How Do Heavier Halide Ligands Affect the Signs and Magnitudes of the Zero-Field Splittings in Halogenonickel(II) Scorpionate Complexes? A Theoretical Investigation Coupled to Ligand-Field Analysis. _J. Chem. Theory Comput._ , **2012** , 8, 2344–2351. 

22. Nesterov, V.; Ozbolat-Schon, A.; Schnakenburg, G.; Shi, L. L.; Cangonul, A.; van Gastel, M.; Neese, F.; Streubel, R. An Unusal Case of Facile Non-Degenerate P-C Bond Making and Breaking. _Chem. Asian J._ , **2012** , 7, 1708–1712. 

23. Bykov, D.; Neese, F. Reductive activation of the heme iron-nitrosyl intermediate in the reaction mechanism of cytochrome c nitrite reductase: a theoretical study. _J. Biol. Inorg. Chem._ , **2012** , 17, 741–760. 

**B.4. Applications that make use of or include the following** 

24. Lancaster, K. M.; Zaballa, M. E.; Sproules, S.; Sundararajan, M.; DeBeer, S.; Richards, J. H.; Vila, A. J.; Neese, F.; Gray, H. B. Outer-Sphere Contributions to the Electronic Structure of Type Zero Copper Proteins. _J. Am. Chem. Soc._ , **2012** , 134, 8241–8253. 

25. Benkhauser-Schunk, C.; Wezisla, B.; Urbahn, K.; Kiehne, U.; Daniels, J.; Schnakenburg, G.; Neese, F.; Lutzen, A. Synthesis, Chiral Resolution, and Absolute Configuration of Functionalized Troger’s Base Derivatives: Part II. _ChemPlusChem_ , **2012** , 77, 396–403. 

26. Ye, S. F.; Riplinger, C.; Hansen, A.; Krebs, C.; Bollinger, J. M.; Neese, F. Electronic Structure Analysis of the Oxygen-Activation Mechanism by Feᴵᴵ- and α-Ketoglutarate (αKG)-Dependent Dioxygenases. _Chem. Eur. J._ , **2012** , 18, 6555–6567. 

27. Desrochers, P. J.; Sutton, C. A.; Abrams, M. L.; Ye, S. F.; Neese, F.; Telser, J.; Ozarowski, A.; Krzystek, J. Electronic Structure of Nickel(II) and Zinc(II) Borohydrides from Spectroscopic Measurements and Computational Modeling. _Inorg. Chem._ , **2012** , 51, 2793–2805. 

28. Torres-Alacan, J.; Krahe, O.; Filippou, A. C.; Neese, F.; Schwarzer, D.; Vöhringer, P. The Photochemistry of [FeᴵᴵᴵN₃(cyclam-ac)]PF₆ at 266 nm. _Chem. Eur. J._ , **2012** , 18, 3043–3055. 

29. Maekawa, M.; Römelt, M.; Daniliuc, C. G.; Jones, P. G.; White, P. S.; Neese, F.; Walter, M. D. Reactivity studies on [Cp’MnX(thf)]₂: manganese amide and polyhydride synthesis. _Chem. Sci._ , **2012** , 3, 2972–2979. 

30. Pantazis, D. A.; Ames, W.; Cox, N.; Lubitz, W.; Neese, F. Two interconvertible structures that explain the spectroscopic properties of the oxygen-evolving complex of photosystem II in the S₂ state. _Angew. Chem. Int. Ed._ , **2012** , 51, 9935–9940. selected as cover article and VIP paper. 

31. Vennekate, H.; Schwarzer, D.; Torres-Alacan, J.; Krahe, O.; Filippou, A. C.; Neese, F.; Vöhringer, P. Ultrafast primary processes of an iron-(III) azido complex in solution induced with 266 nm light. _Phys. Chem. Chem. Phys._ , **2012** , 14, 6165–6172. 

32. Christian, G. J.; Ye, S.; Neese, F. Oxygen activation in extradiol catecholate dioxygenases – a density functional study. _Chem. Sci._ , **2012** , 3, 1600–1611. 

33. Cowley, Ryan E.; Christian, Gemma J.; Brennessel, William W.; Neese, Frank; Holland, Patrick L. A Reduced (β-Diketiminato)iron Complex with End-On and Side-On Nitriles: Strong Backbonding or Ligand Non-Innocence? _Eur. J. Inorg. Chem._ , **2012** , 2012 (3), 479–483. DOI: 10.1002/ejic.201100787. 

34. Thiessen, A.; Wettach, H.; Meerholz, K.; Neese, F.; Hoger, S.; Hertel, D. Control of electronic properties of triphenylene by substitution. _Organic Electronics_ , **2012** , 13, 71–83. 

35. Lancaster, K. M.; Roemelt, M.; Ettenhuber, P.; Hu, Y. L.; Ribbe, M. W.; Neese, F.; Bergmann, U.; DeBeer, S. X-ray Emission Spectroscopy Evidences a Central Carbon in the Nitrogenase Iron-Molybdenum Cofactor. _Science_ , **2011** , 334, 974–977. 

36. Ames, W.; Pantazis, D. A.; Krewald, V.; Cox, N.; Messinger, J.; Lubitz, W.; Neese, F. Theoretical Evaluation of Structural Models of the S₂ State in the Oxygen Evolving Complex of Photosystem II: Protonation States and Magnetic Interactions. _J. Am. Chem. Soc._ , **2011** , 133, 19743–19757. 

37. Antony, J.; Grimme, S.; Liakos, D. G.; Neese, F. Protein-Ligand Interaction Energies with Dispersion Corrected Density Functional Theory and High-Level Wave Function Based Methods. _J. Phys. Chem. A_ , **2011** , 115, 11210–11220. 

38. Radoul, M.; Bykov, D.; Rinaldo, S.; Cutruzzola, F.; Neese, F.; Goldfarb, D. Dynamic Hydrogen-Bonding Network in the Distal Pocket of the Nitrosyl Complex of Pseudomonas aeruginosa cd(1) Nitrite Reductase. _J. Am. Chem. Soc._ , **2011** , 133, 3043–3055. 

39. Liakos, D. G.; Neese, F. Interplay of Correlation and Relativistic Effects in Correlated Calculations on Transition-Metal Complexes: The Cu₂O₂²⁺ Core Revisited. _J. Chem. Theory Comput._ , **2011** , 7, 1511–1523. 

40. Riplinger, C.; Neese, F. The Reaction Mechanism of Cytochrome P450 NO Reductase: A Detailed Quantum Mechanics/Molecular Mechanics Study. _ChemPhysChem_ , **2011** , 12, 3192–3203. 

41. Surawatanawong, P.; Sproules, S.; Neese, F.; Wieghardt, K. Electronic Structures and Spectroscopy of the Electron Transfer Series Fe(NO)L₂ᶻ(z=1+, 0, 1-, 2-, 3-; L = Dithiolene). _Inorg. Chem._ , **2011** , 50, 12064– 12074. 

**Appendix B. Publications Related to ORCA** 

42. Cox, N.; Ames, W.; Epel, B.; Kulik, L. V.; Rapatskiy, L.; Neese, F.; Messinger, J.; Wieghardt, K.; Lubitz, W. Electronic Structure of a Weakly Antiferromagnetically Coupled Mn(II)Mn(III) Model Relevant to Manganese Proteins: A Combined EPR, ⁵⁵Mn-ENDOR, and DFT Study. _Inorg. Chem._ , **2011** , 50, 8238–8251. 

43. Rota, J. B.; Knecht, S.; Fleig, T.; Ganyushin, D.; Saue, T.; Neese, F.; Bolvin, H. Zero field splitting of the chalcogen diatomics using relativistic correlated wave-function methods. _J. Chem. Phys._ , **2011** , 135, 114106. 

44. Cox, N.; Rapatskiy, L.; Su, J. H.; Pantazis, D. A.; Sugiura, M.; Kulik, L.; Dorlet, P.; Rutherford, A. W.; Neese, F.; Boussac, A.; Lubitz, W.; Messinger, J. Effect of Ca²⁺/Sr²⁺ Substitution on the Electronic Structure of the Oxygen-Evolving Complex of Photosystem II: A Combined Multifrequency EPR, ⁵⁵Mn-ENDOR, and DFT Study of the S₂ State. _J. Am. Chem. Soc._ , **2011** , 133, 3635–3648. 

45. Maurice, R.; Sivalingam, K.; Ganyushin, D.; Guihery, N.; de Graaf, C.; Neese, F. Theoretical Determination of the Zero-Field Splitting in Copper Acetate Monohydrate. _Inorg. Chem._ , **2011** , 50, 6229–6236. 

46. Su, J. H.; Cox, N.; Ames, W.; Pantazis, D. A.; Rapatskiy, L.; Lohmiller, T.; Kulik, L. V.; Dorlet, P.; Rutherford, A. W.; Neese, F.; Boussac, A.; Lubitz, W.; Messinger, J. The electronic structures of the S₂ states of the oxygenevolving complexes of photosystem II in plants and cyanobacteria in the presence and absence of methanol. _Biochim. Biophys. Acta-Bioenergetics_ , **2011** , 1807, 829–840. 

47. Bykov, D.; Neese, F. Substrate binding and activation in the active site of cytochrome c nitrite reductase: a density functional study. _J. Biol. Inorg. Chem._ , **2011** , 16, 417–430. 

48. Gennari, M.; Orio, M.; Pecaut, J.; Bothe, E.; Neese, F.; Collomb, M. N.; Duboc, C. Influence of Mixed Thiolate/Thioether versus Dithiolate Coordination on the Accessibility of the Uncommon +I and +III Oxidation States for the Nickel Ion: An Experimental and Computational Study. _Inorg. Chem._ , **2011** , 50, 3707–3716. 

49. Ye, S. F.; Neese, F. Nonheme oxo-iron(IV) intermediates form an oxyl radical upon approaching the C-H bond activation transition state. _Proc. Natl. Acad. Sci. USA_ , **2011** , 108, 1228–1233. 

50. Gennari, M.; Pecaut, J.; DeBeer, S.; Neese, F.; Collomb, M. N.; Duboc, C. A Fully Delocalized MixedValence Bis-µ-(Thiolato) Dicopper Complex: A Structural and Functional Model of the Biological Cu(A) Center. _Angew. Chem., Int. Ed._ , **2011** , 50, 5661–5665. 

51. Gennari, M.; Retegan, M.; DeBeer, S.; Pecaut, J.; Neese, F.; Collomb, M. N.; Duboc, C. Experimental and Computational Investigation of Thiolate Alkylation in Ni(II) and Zn(II) Complexes: Role of the Metal on the Sulfur Nucleophilicity. _Inorg. Chem._ , **2011** , 50, 10047–10055. 

52. Atanasov, M.; Delley, B.; Neese, F.; Tregenna-Piggott, P. L.; Sigrist, M. Theoretical Insights into the Magnetostructural Correlations in Mn(3)-Based Single-Molecule Magnets. _Inorg. Chem._ , **2011** , 50, 2112–2124. 

53. Lassalle-Kaiser, B.; Hureau, C.; Pantazis, D. A.; Pushkar, Y.; Guillot, R.; Yachandra, V. K.; Yano, J.; Neese, F.; Anxolabéhère-Mallart, E. Activation of a water molecule using a mononuclear Mn complex: from Mn-aquo, to Mn-hydroxo, to Mn-oxyl via charge compensation. _Energy Environ. Sci._ , **2010** , 3, 924–938. 

54. Pantazis, D. A.; Krewald, V.; Orio, M.; Neese, F. Theoretical magnetochemistry of dinuclear manganese complexes: broken symmetry density functional theory investigation on the influence of bridging motifs on structure and magnetism. _Dalton Trans._ , **2010** , 39, 4959–4967. 

55. Woertink, J. S.; Tian, L.; Maiti, D.; Lucas, H. R.; Himes, R. A.; Karlin, K. D.; Neese, F.; Wurtele, C.; Holthausen, M. C.; Bill, E.; Sundermeyer, J.; Schindler, S.; Solomon, E. I. Spectroscopic and Computational Studies of an End-on Bound Superoxo-Cu(II) Complex: Geometric and Electronic Factors That Determine the Ground State. _Inorg. Chem._ , **2010** , 49, 9450–9459. 

56. McNaughton, R. L.; Roemelt, M.; Chin, J. M.; Schrock, R. R.; Neese, F.; Hoffman, B. M. Experimental and Theoretical EPR Study of Jahn–Teller-Active HIPTN(3)N MoL Complexes (L = N₂, CO, NH₃). _J. Am. Chem. Soc._ , **2010** , 132, 8645–8656. 

57. Geng, C. Y.; Ye, S. F.; Neese, F. Analysis of Reaction Channels for Alkane Hydroxylation by Nonheme Iron(IV)-Oxo Complexes. _Angew. Chem., Int. Ed._ , **2010** , 49, 5717–5720. 

58. Orio, M.; Jarjayes, O.; Kanso, H.; Philouze, C.; Neese, F.; Thomas, F. X-Ray Structures of Copper(II) and Nickel(II) Radical Salen Complexes: The Preference of Galactose Oxidase for Copper(II). _Angew. Chem., Int. Ed._ , **2010** , 49, 4989–4992. 

**B.4. Applications that make use of or include the following** 

59. Gennari, M.; Orio, M.; Pecaut, J.; Neese, F.; Collomb, M. N.; Duboc, C. Reversible Apical Coordination of Imidazole between the Ni(III) and Ni(II) Oxidation States of a Dithiolate Complex: A Process Related to the Ni Superoxide Dismutase. _Inorg. Chem._ , **2010** , 49, 6399–6401. 

60. Ye, S. F.; Price, J. C.; Barr, E. W.; Green, M. T.; Bollinger, J. M.; Krebs, C.; Neese, F. Cryoreduction of the NO-Adduct of Taurine:alpha-Ketoglutarate Dioxygenase (TauD) Yields an Elusive FeNO Species. _J. Am. Chem. Soc._ , **2010** , 132, 4739–4751. 

61. Maganas, D.; Grigoropoulos, A.; Staniland, S. S.; Chatziefthimiou, S. D.; Harrison, A.; Robertson, N.; Kyritsis, P.; Neese, F. Tetrahedral and Square Planar Ni(SPR₂)₂N₂ complexes, R = Ph & iPr Revisited: Experimental and Theoretical Analysis of Interconversion Pathways, Structural Preferences, and Spin Delocalization. _Inorg. Chem._ , **2010** , 49, 5079–5093. 

62. Anoop, A.; Thiel, W.; Neese, F. A Local Pair Natural Orbital Coupled Cluster Study of Rh Catalyzed Asymmetric Olefin Hydrogenation. _J. Chem. Theory Comput._ , **2010** , 6, 3137–3144. 

63. Duboc, C.; Collomb, M.-N.; Pecaut, J.; Deronzier, A.; Neese, F. Understanding the Zero-Field Splitting of Mononuclear Manganese(II) Complexes from Combined EPR Spectroscopy and Quantum Chemistry. _Appl. Magn. Res._ , **2010** , 37, 229–245. 

64. Ye, S. F.; Neese, F. The Unusual Electronic Structure of Dinitrosyl Iron Complexes. _J. Am. Chem. Soc._ , **2010** , 132, 3646–3647. 

65. Kochem, A.; Orio, M.; Jarjayes, O.; Neese, F.; Thomas, F. Unsymmetrical one-electron oxidized Ni(II)bis(salicylidene) complexes: a protonation-induced shift of the oxidation site. _Chem. Commun._ , **2010** , 46, 6765–6767. 

66. Ozbolat-Schon, A.; Bode, M.; Schnakenburg, G.; Anoop, A.; van Gastel, M.; Neese, F.; Streubel, R. Insights into the Chemistry of Transient P-Chlorophosphanyl Complexes. _Angew. Chem., Int. Ed._ , **2010** , 49, 6894– 6898. 

67. Vancoillie, S.; Chalupsky, J.; Ryde, U.; Solomon, E. I.; Pierloot, K.; Neese, F.; Rulisek, L. Multireference Ab Initio Calculations of g tensors for Trinuclear Copper Clusters in Multicopper Oxidases. _J. Phys. Chem. B_ , **2010** , 114, 7692–7702. 

68. Grote, D.; Finke, C.; Kossmann, S.; Neese, F.; Sander, W. 3,4,5,6-Tetrafluorophenylnitren-2-yl: A GroundState Quartet Triradical. _Chem. Eur. J._ , **2010** , 16, 4496–4506. 

69. Ye, S. F.; Neese, F.; Ozarowski, A.; Smirnov, D.; Krzystek, J.; Telser, J.; Liao, J. H.; Hung, C. H.; Chu, W. C.; Tsai, Y. F.; Wang, R. C.; Chen, K. Y.; Hsu, H. F. Family of V(III)-Tristhiolato Complexes Relevant to Functional Models of Vanadium Nitrogenase: Synthesis and Electronic Structure Investigations by Means of High-Frequency and -Field Electron Paramagnetic Resonance Coupled to Quantum Chemical Computations. _Inorg. Chem._ , **2010** , 49, 977–988. 

70. Hegele, P.; Santhamma, B.; Schnakenburg, G.; Frohlich, R.; Kataeva, O.; Nieger, M.; Kotsis, K.; Neese, F.; Dotz, K. H. Hydroquinoid Chromium Complexes Bearing an Acyclic Conjugated Bridge: ChromiumTemplated Synthesis, Molecular Structure, and Haptotropic Metal Migration. _Organometallics_ , **2010** , 29, 6172–6185. 

71. Ye, S. F.; Neese, F. Accurate Modeling of Spin-State Energetics in Spin-Crossover Systems with Modern Density Functional Theory. _Inorg. Chem._ , **2010** , 49, 772–774. 

72. Orio, M.; Philouze, C.; Jarjayes, O.; Neese, F.; Thomas, F. Spin Interaction in Octahedral Zinc Complexes of Mono- and Diradical Schiff and Mannich Bases. _Inorg. Chem._ , **2010** , 49, 646–658. 

73. Pantazis, D. A.; Orio, M.; Petrenko, T.; Zein, S.; Lubitz, W.; Messinger, J.; Neese, F. Structure of the OxygenEvolving Complex of Photosystem II: Information on the S₂ state through Quantum Chemical Calculation of its Magnetic Properties. _Phys. Chem. Chem. Phys._ , **2009** , 11, 6788–6798. 

74. Baffert, C.; Orio, M.; Pantazis, D. A.; Duboc, C.; Blackman, A. G.; Blondin, G.; Neese, F.; Deronzier, A.; Collomb, M.-N. A trinuclear terpyridine frustrated spin system with a Mnᴵⱽ₃O₄ core: synthesis, physical characterization and quantum chemical modeling of its magnetic properties. _Inorg. Chem._ , **2009** , 48, 10281–10288. 

75. Liakos, D.; Neese, F. A multiconfigurational ab initio study of the zero-field splitting in the di- and trivalent hexaquo-chromium complexes. _Inorg. Chem._ , **2009** , 48, 10572–10580. 

**Appendix B. Publications Related to ORCA** 

76. Astashkin, A. V.; Klein, E. C.; Ganyushin, D.; Johnson.Winters, K.; Neese, F.; Kappler, U.; Enemark, J. H. Exchangeable oxygens in the vicinity of the molybdenum center of the high-pH form of sulfite oxidase and sulfite dehydrogenase. _Phys. Chem. Chem. Phys._ , **2009** , 11, 6733–6742. 

77. Orio, M.; Pantazis, D. A.; Petrenko, T.; Neese, F. Magnetic and spectroscopic properties of mixed valence manganese(III,IV) dimers: a systematic study using broken symmetry density functional theory. _Inorg. Chem._ , **2009** , 48, 7251–7260. 

78. Klein, E. L.; Astashkin, A. V.; Ganyushin, D.; Johnson-Winters, K.; Wilson, H. L.; Rajagopalan, K. V.; Neese, F.; Enemark, J. H. Direct Detection and Characterization of Chloride in the Active Site of the Low-pH Form of Sulfite Oxidase Using ESEEM Spectroscopy, Isotopic Labeling, and DFT Calculations. _Inorg. Chem._ , **2009** , 48 (11), 4743–4752. 

79. Vancoillie, S.; Rulisek, L.; Neese, F.; Pierloot, K. Theoretical description of the structure and magnetic properties of nitroxide-Cu(II)-nitroxide spin triads. _J. Phys. Chem._ , **2009** , 113, 6149–6157. 

80. Cowley, R. E.; Bill, E.; Neese, F.; Brennessel, W. W.; Holland, P. L. Iron(II) Complexes With Redox-Active Tetrazene (RNNNNR) Ligands. _Inorg. Chem._ , **2009** , 48, 4828–4836. 

81. Gansäuer, A.; Fleckhaus, A.; Lafon, A.; Okkel, M.; Anakuthil, A.; Kotsis, K.; Neese, F. Catalysis via Homolytic Substitutions with C-O and Ti-O Bonds: Oxidative Additions and Reductive Eliminations in Single Electron Steps. _J. Am. Chem. Soc._ , **2009** , 131, 16989–16999. 

82. Ye, S.; Neese, F. Quantum Chemical Studies of C-H Activation Reactions by High-Valent Nonheme Iron Centers. _Curr. Op. Chem. Biol._ , **2009** , 13 (1), 89–98. 

83. Krahe, O.; Neese, F.; Streubel, R. The quest for ring-opening of oxaphosphirane complexes: a coupled cluster and density functional study of CH₃PO isomers and their Cr(CO)₅ complexes. _Chem. Eur. J._ , **2009** , 15, 2594–2601. 

84. Romain, S.; Duboc, C.; Neese, F.; Riviere, E.; Hanton, L. R.; Blackman, A. G.; Philouze, C.; Lepretre, J. C.; Deronzier, A.; Collomb, M. N. An Unusual Stable Mononuclear Mn(III) Bis-terpyridine Complex Exhibiting Jahn-Teller Compression: Electrochemical Synthesis, Physical Characterisation and Theoretical Study. _Chem. Eur. J._ , **2009** , 15, 980–988. 

85. Zein, S.; Neese, F. Ab initio and Coupled Perturbed DFT Calculation of Zero-Field Splittings in Mn(II) Transition Metal complexes. _J. Phys. Chem. A_ , **2008** , 112, 7976–7983. 

86. Ye, S.; Tuttle, T.; Bill, E.; Gross, Z.; Thiel, W.; Neese, F. The Noninnocence of Iron Corroles: A combined Experimental and Quantum Chemical Study. _Chem. Eur. J._ , **2008** , 34, 10839–10851. selected as very important paper. 

87. Duboc, C.; Collomb, M.-N.; Pecaut, J.; Deronzier, A.; Neese, F. Definition of Magneto-Structural Correlations for the Mn(II) Ion. _Chem. Eur. J._ , **2008** , 21, 6498–6509. 

88. Berry, J. F.; DeBeer-George, S.; Neese, F. Electronic Structure and Spectroscopy of ”Superoxidized” Iron Centers in Model Systems: Theoretical and Experimental Trends. _Phys. Chem. Chem. Phys._ , **2008** , 10, 4361–4374. 

89. Sander, W.; Grote, D.; Kossmann, S.; Neese, F. 2.3.5.6-Tetrafluorophenylnitren-4-yl: EPR Spectroscopic Characterization of a Quartet Ground State Nitreno Radical. _J. Am. Chem. Soc._ , **2008** , 130, 4396–4403. 

90. Scheifele, Q.; Riplinger, C.; Neese, F.; Weihe, H.; Barra, A. L.; Jurany, F.; Podlesnyak, A.; Tregenna-Piggot, P. W. L. Spectroscopic and Theoretical Study of a Mononuclear Mn(III) Bioinorganic Complex Exhibiting a Compressed Jahn-Teller Octahedron. _Inorg. Chem._ , **2008** , 47, 439–447. 

91. Zein, S.; Kulik, L. V.; Yano, J.; Kern, J.; Zouni, A.; Yachandra, V. K.; Lubitz, W.; Neese, F.; Messinger, J. Focussing the View on Nature’s Water Splitting Catalyst. _Phil. Trans. Roy. Soc. London B_ , **2008** , 363, 1167–1177. 

92. Zein, S.; Duboc, C.; Lubitz, W.; Neese, F. Theoretical Characterization of zero-Field Splittings in Mn(II) Complexes. _Inorg. Chem._ , **2008** , 47, 134–142. 

93. Parker, D. J.; Hammond, D.; Davies, E. S.; Garner, C. D.; Benisvy, L.; McMaster, J.; Wilson, C.; Neese, F.; Bothe, E.; Bittl, R.; Teutloff, C. A stable H-bonded ortho-Thioether Phenoxyl-Radical: A Chemical and Spectroscopic Analogue of •Tyr₂₇₂ in apo-Galactose Oxidase. _J. Biol. Inorg. Chem._ , **2007** , 101, 1859–1864. 

**B.4. Applications that make use of or include the following** 

94. Chlopek, K.; Muresan, N.; Neese, F.; Wieghardt, K. Electronic Structures of Five-Coordinate Complexes of Iron Containing Zero, One, or Two π Radical Ligands: A Broken Symmetry Density Functional Theoretical Study. _Chem. Eur. J._ , **2007** , 13, 8391–8403. 

95. Muresan, N.; Chlopek, K.; Weyhermüller, T.; Neese, F.; Wieghardt, K. Bis(α-diimine)nickel Complexes: Molecular and Electronic Structure of Three Members of the Electron-Transfer Series [Ni(L)₂]ᶻ(z = 0, 1+, 2+) (L = 2-Phenyl-1,4-bis(isopropyl)-1,4-diazabutadiene). A Combined Experimental and Theoretical Study. _Inorg. Chem._ , **2007** , 46, 4905–4916. 

96. Ray, K.; Petrenko, T.; Wieghardt, K.; Neese, F. Joint Spectroscopic and Theoretical Investigations of Transition Metal Complexes Involving Non-Innocent Ligands. _Dalton Trans._ , **2007** , 16, 1552–1566. DOI: 10.1039/B700096K. 

97. Sinnecker, S.; Svensen, N.; Barr, E. W.; Ye, S.; Bollinger, J. M.; Neese, F.; Krebs, C. Spectroscopic and Theoretical Evaluation of the Structure of the High-Spin Fe(IV)-Oxo Intermediates in Taurine:α-Ketoglutarate Dioxygenase from Escherichia coli and its His99Ala Ligand Variant. _J. Am. Chem. Soc._ , **2007** , 129, 6168– 6179. 

98. Duboc, C.; Phoeung, T.; Zein, S.; Pécaut, J.; Collomb, M.-N.; Neese, F. Origin of the zero field splitting in mononuclear dihalide Mn(II) complexes: an investigation by multifrequency high-field EPR and density functional theory (DFT). _Inorg. Chem._ , **2007** , 46, 4905–4916. 

99. DeBeer-George, S.; Petrenko, T.; Aliaga-Alcade, N.; Bill, E.; Mienert, B.; Sturhan, W.; Ming, Y.; Wieghardt, K.; Neese, F. Characterization of a Genuine Iron(V)Nitrido Species by Nuclear Resonant Vibrational Spectroscopy Coupled to Density Functional Calculations. _J. Am. Chem. Soc._ , **2007** , 129, 11053–11060. 

100. Lehnert, N. M.; Cornelissen, U.; Neese, F.; Ono, T.; Noguchi, Y.; Okamoto, K.-I.; Fujisawa, K. Synthesis and Spectroscopic Characterization of Cu(II)-Nitrite Complexes with Hydrotris(pyrazolyl)borate and Related Ligands. _Inorg. Chem._ , **2007** , 46, 3916–3933. 

101. Carmieli, R.; Larsen, T.; Reed, G. H.; Zein, S.; Neese, F.; Goldfarb, D. The Catalytic Mn²⁺ Sites in the EnolaseInhibitor Complex - Crystallography, Single Crystal EPR and DFT calculations. _J. Am. Chem. Soc._ , **2007** , 129, 4240–4252. 

102. Kokatam, S.; Ray, K.; Pap, J.; Bill, E.; Geiger, W. E.; LeSuer, R. J.; Rieger, P. H.; Weyhermüller, T.; Neese, F.; Wieghardt, K. Molecular and Electronic Structure of Square Planar Gold Complexes Containing Two 1,2-di(4-tert-butylphenyl)ethylene-1,2-dithiolato Ligands: [Au(L)₂]¹⁺/⁰/¹⁻/²⁻. A Combined Experimental and Computational Study. _Inorg. Chem._ , **2007** , 46, 1100–1111. 

103. Ray, K.; DeBeer-George, S.; Solomon, E. I.; Wieghardt, K.; Neese, F. Description of the Ground State Covalencies of the Bis(dithiolato)Transition Metal Complexes Using X-ray Absorption Spectral and TimeDependent-Density-Functional Studies. _Chem. Eur. Journal_ , **2007** , 13 (10), 2753. selected for cover picture. 

104. Chalupský, J.; Neese, F.; Solomon, E. I.; Ryde, U.; Rulíšek, L. Identification of intermediates in the reaction cycle of multicopper oxidases by quantum chemical calculations of spectroscopic parameters. _Inorg. Chem._ , **2006** , 45, 11051–11059. 

105. Bart, S. C.; Chłopek, K.; Bill, E.; Bouwkamp, B. W.; Lobkovsky, E.; Neese, F.; Wieghardt, K.; Chirik, P. J. Electronic Structure of Bis(imino)pyridine Iron Dichloride, Monochloride and Neutral Ligand Complexes: A Combined Structural, Spectroscopic and Computational Study. _J. Am. Chem. Soc._ , **2006** , 128, 13901–13912. 

106. Patra, A. K.; Bill, E.; Bothe, E.; Chlopek, K.; Neese, F.; Weyhermüller, T.; Stobie, K.; Ward, M. D.; McCleverty, J. A.; Wieghardt, K. The Electronic Structure of Mononuclear Bis(1,2-diaryl-1,2-ethylenedithiolate)iron Complexes Containing a Fifth Cyanide or Phosphite Ligand: A Combined Experimental and Computational Study. _Inorg. Chem._ , **2006** , 45, 7877–7890. 

107. Berry, J. F.; Bill, E.; Bothe, E.; DeBeer-George, S.; Mienert, B.; Neese, F.; Wieghardt, K. An Octahedral Coordination Complex of Iron(VI) – One Step Ahead of Nature? _Science_ , **2006** , 312, 1937–1941. 

108. Chłopek, K.; Bothe, E.; Neese, F.; Weyhermüller, T.; Wieghardt, K. The Molecular and Electronic Structures of Tetrahedral Complexes of Nickel and Cobalt Containing N,N’-Disubstituted, Bulky o- Diiminobenzosemiquinonate(1-) π-Radical Ligands. _Inorg. Chem._ , **2006** , 45, 6298–6307. 

109. Kababya, S.; Nelson, J.; Calle, C.; Neese, F.; Goldfarb, D. The electronic structure of bi-nuclear mixed valent copper azacryptates derived from integrated advanced EPR and DFT calculations. _J. Am. Chem. Soc._ , **2006** , 128, 2017–2029. 

**Appendix B. Publications Related to ORCA** 

110. Berry, J. F.; Bill, E.; Neese, F.; Garcia-Serres, R.; Weyhermüller, T.; Wieghardt, K. Effect of N-Methylation of Macrocyclic Amine Ligands on the Spin State of Fe(III): A Tale of Two Fluoro Complexes. _Inorg. Chem._ , **2006** , 45, 2027–2037. 

111. Kapre, R.; Ray, K.; Sylvestre, I.; Weyhermüller, T.; DeBeer-George, S.; Neese, F.; Wieghardt, K. The Molecular and Electronic Structure of Oxo-bis(benzene-1,2-dithiolato)chromate(V) Monoanions. A Combined Experimental and Density Functional Study. _Inorg. Chem._ , **2006** , 45, 3499–3509. 

112. Zhu, W.; Marr, A. C.; Wang, Q.; Neese, F.; Spencer, J. E.; Blake, A. J.; Cooke, P. A.; Wilson, C.; Schröder, M. Modulation of the Electronic Structure and the Ni-Fe Distance in Heterobimetallic Models for the Active Site in [NiFe]Hydrogenase: Is there a Ni-Fe Bond? _Proc. Natl. Acad. Sci. (USA)_ , **2005** , 102, 18280–18285. 

113. Astashkin, A. V.; Neese, F.; Raitsimaring, A. M.; Cooney, J. J. A.; Bultman, E.; Enemark, J. H. Pulsed EPR investigation of systems modelling molybdenum enzymes: hyperfine and quadrupole parameters of oxo-¹⁷O in [Mo¹⁷O(SPh)₄]⁻. _J. Am. Chem. Soc._ , **2005** , 127, 16713–16722. 

114. Benisvy, L.; Bittl, R.; Bothe, E.; Garner, C. D.; McMaster, J.; Ross, S.; Teutloff, C.; Neese, F. Phenoxyl Radicals Hydrogen-Bonded to Imidazolium – Analogues of Tyrosyl D• of Photosystem II: High-Field EPR and DFT Studies. _Angew. Chem. Int. Ed._ , **2005** , 44, 5314–5317. 

115. Praneeth, V. K. K.; Neese, F.; Lehnert, N. Spin Density Distribution in Five- and Six-Coordinate Iron(II)Porphyrin NO Complexes Evidenced by Magnetic Circular Dichroism Spectroscopy. _Inorg. Chem._ , **2005** , 44, 2570–2572. 

116. Sinnecker, S.; Neese, F.; Lubitz, W. Dimanganese Catalase – Spectroscopic Parameters from Broken Symmetry Density Functional Theory of the Superoxidized Mnᴵᴵᴵ/Mnᴵⱽstate. _J. Biol. Inorg. Chem._ , **2005** , 10, 231–238. 

117. Blanchard, S.; Neese, F.; Bothe, E.; Bill, E.; Weyhermüller, T.; Wieghardt, K. Square Planar vs. Tetrahedral Coordination in Diamagnetic Complexes of Nickel(II) Containing Two Bidentate π Radical Monoanions. _Inorg. Chem._ , **2005** , 44, 3636–3656. 

118. Mader-Cosper, M.; Neese, F.; Astashkin, A. V.; Carducci, M. A.; Raitsimring, A. M.; Enemark, J. H. Determination of the Magnitude and Orientation of the g-Tensors for cis,trans-(L-N₂S₂)MoⱽOX (X = Cl, SCH₂Ph) by Single Crystal EPR and Molecular Orbital Calculations. _Inorg. Chem._ , **2005** , 44, 1290–1301. 

119. Fouqueau, A.; Casida, M. E.; Lawson, L. M.; Hauser, A.; Neese, F. Comparison of Density Functionals for Energy and Structural Differences Between the High-⁵T2g: (t2g⁴)(eg²) and Low-¹A1g: (t2g⁶)(eg⁰) Spin States of Iron(II) Coordination Compounds: II. Comparison of Results for More than Ten Modern Functionals with Ligand Field Theory and Ab Initio Results for Hexaquoferrous Dication, [Fe(H₂O)₆]²⁺ and Hexaminoferrous Dication [Fe(NH₃)₆]²⁺. _J. Chem. Phys._ , **2005** , 122, 044110. 

120. Aliaga-Alcade, N.; DeBeer George, S.; Bill, E.; Wieghardt, K.; Neese, F. The Geometric and Electronic Structure of [(Cyclam-acetato)Fe(N)]⁺: a Genuine Iron(V) Species with Ground State Spin S = 1/2. _Angew. Chem. Int. Ed._ , **2005** , 44, 2908–2912. 

121. Bill, E.; Bothe, E.; Chaudhuri, P.; Chlopek, K.; Herebian, D.; Kokatam, S.; Ray, K.; Weyhermüller, T.; Neese, F.; Wieghardt, K. Molecular and Electronic Structure of Four- and Five-Coordinate Cobalt Complexes Containing Two o-Phenylendiamine- or Two o-Aminophenol-Type Ligands at Various Oxidation Levels: An Experimental, Density Functional and Correlated ab initio Study. _Chem. Eur. J._ , **2004** , 11, 204–224. 

122. Paine, T.; Bothe, W.; Bill, E.; Weyhermüller, T.; Slep, L.; Neese, F.; Chaudhuri, P. Nonoxo Vanadium(IV) and Vanadyl(V) Complexes with Mixed O,X,O-Donor Ligand (X = S, Se, P, PO). _Inorg. Chem._ , **2004** , 43, 7324–7338. 

123. Baute, D.; Arieli, D.; Zimmermann, H.; Neese, F.; Weckhuysen, B.; Goldfarb, D. The Structure of Copper Histidine Complexes in Solution and in Zeolite Y: A Combined X- and W-Band Pulsed EPR/ENDOR and DFT Study. _J. Am. Chem. Soc._ , **2004** , 126, 11733–11745. 

124. Garcia Serres, R.; Grapperhaus, C. A.; Bothe, E.; Bill, E.; Weyhermüller, T.; Neese, F.; Wieghardt, K. Structural, Spectroscopic and Computational Study of an Octahedral, Non-heme FeNO⁶ ⁷ ⁸ Series: [Fe(NO)(cyclam-ac)]²⁺/¹⁺/⁰. _J. Am. Chem. Soc._ , **2004** , 126, 5138–5153. 

125. Sinnecker, S.; Noodleman, L.; Neese, F.; Lubitz, W. Calculation of the EPR Parameters of a Mixed Valence Mn(III)/Mn(IV) Model Complex with Broken Symmetry Density Functional Theory. _J. Am. Chem. Soc._ , **2004** , 126, 2613–2622. 

**B.4. Applications that make use of or include the following** 

126. Sinnecker, S.; Neese, F.; Lubitz, W. Benzosemichinone Solvent Interactions. A Density Functional Study of Electric and Magnetic Properties for Probing Hydrogen Bond Strengths and Geometries. _J. Am. Chem. Soc._ , **2004** , 126, 3280–3290. 

127. van Gastel, M.; Fichtner, C.; Neese, F.; Lubitz, W. EPR Experiments to Elucidate the Structure of the Ready and Unready States of the [NiFe] Hydrogenase of Desulfovibrio vulgaris Miyazaki F. _Biochem. Soc. Trans._ , **2005** , 33, 7–11. 

128. van Gastel, M.; Lassman, G.; Lubitz, W.; Neese, F. The unusual EPR parameters of the cysteine radical: a DFT and correlated ab initio study. _J. Am. Chem. Soc._ , **2004** , 126, 2237–2246. 

129. Fouqueau, A.; Mer, S.; Casida, M. E.; Daku, L. M. L.; Hauser, A.; Mieva, T.; Neese, F. Comparison of Density Functionals for Energy and Structural Differences between the High-⁵T2g: t2g⁴eg² and Low-¹A1g: t2g⁶eg⁰ Spin States of the Hexaquo-Ferrous Ion, [Fe(H²O)⁶]²⁺. _J. Chem. Phys._ , **2004** , 120, 9473–9486. 

130. Slep, L. D.; Mijovilovich, A.; Meyer-Klaucke, W.; Weyhermüller, T.; Bill, E.; Bothe, E.; Neese, F.; Wieghardt, K. The Mixed-valent Feᴵⱽ(µ-O)(µ-carboxylato)₂Feᴵᴵᴵ³⁺ Core. _J. Am. Chem. Soc._ , **2003** , 125, 15554–15570. 

131. Herebian, D.; Wieghardt, K.; Neese, F. Analysis and Interpretation of Metal-Radical Coupling in a Series of Square Planar Nickel Complexes. Correlated Ab Initio and Density Functional Investigation of [Ni(L(ISQ))₂] (L(ISQ)=3,5-di-tert-butyl-odiiminobenzosemquinone). _J. Am. Chem. Soc._ , **2003** , 125, 10997–11005. 

132. Herebian, D.; Bothe, E.; Neese, F.; Weyhermüller, T.; Wieghardt, K. The Molecular and Electronic Structures of Bis(o-diiminobenzosemiquinonato)metal(II) Complexes (Ni, Pd, Pt), their Monocations and Anions, and their Dimeric Dications Containing Weak Metal-Metal Bonds. _J. Am. Chem. Soc._ , **2003** , 125, 9116–9128. 

133. Ghosh, P.; Bill, E.; Weyhermüller, T.; Neese, F.; Wieghardt, K. The non-Innocence of the Ligand Glyoxal-bis (2-mercaptoanil). The Electronic Structures of [Fe(gma)]₂, [Fe(gma)(py)]•py, [Fe(gma)(CN)]¹⁻/⁰, [Fe(gma)I], [Fe(gma)(PR₃)ₙ] (n=1,2). Experimental and Theoretical Evidence for ’Excited State’ Coordination. _J. Am. Chem. Soc._ , **2003** , 125, 1293–1308. 

134. Einsle, O.; Messerschmidt, A.; Huber, R.; Kroneck, P. M. H.; Neese, F. Mechanism of the Six Electron Reduction of Nitrite to Ammonia by Cytochrome c Nitrite Reductase (CCNIR). _J. Am. Chem. Soc._ , **2002** , 124, 11737–11745. 

135. Sun, X.; Chun, H.; Hildenbrand, K.; Bothe, E.; Weyhermüller, T.; Neese, F.; Wieghardt, K. o- Iminobenzosemiquinonato(1-) and o-Amidophenolato(2-) Complexes of Palladium(II) and Plantinum(II): A Combined Experimental and Density Functional Theoretical Study. _Inorg. Chem._ , **2002** , 41, 4295–4303. 

136. Li, M.; Bonnet, D.; Bill, E.; Neese, F.; Weyhermüller, T.; Blum, N.; Sellmann, D.; Wieghardt, K. Tuning the Electronic Structure of Octahedral Iron Complexes [FeL(X)] (L = 1-alkyl-4,7-bis(4-tert-butyl-2mercaptobenzyl)-1,4,7-triazacyclo-nonane, X = Cl, CH₃O, CN, CO). The S=1/2 to S=3/2 Spin-Equilibrium of [FeL(Pr)(NO)]. _Inorg. Chem._ , **2002** , 41, 3444–3456. 

137. Lehnert, N.; Neese, F.; Ho, R. Y. N.; Que Jr., L.; Solomon, E. I. Electronic Structure and Reactivity of LowSpin Fe(III)-Hydroperoxo Complexes: Comparison to Activated Bleomycin. _J. Am. Chem. Soc._ , **2002** , 124, 10810–10822. 

138. Grapperhaus, C. A.; Bill, E.; Weyhermüller, T.; Neese, F.; Wieghardt, K. Electronic and Geometric Structure and Spectroscopy of a High Valent Manganese(V) Nitrido Complex. An Experimental and DFT Study. _Inorg. Chem._ , **2001** , 41, 4191–4198. 

139. Neese, F.; Solomon, E. I. Detailed Spectroscopic and Theoretical Studies on [Fe(EDTA)(O₂)]³⁻: the Electronic Structure of the Side-On Ferric Peroxide Bond and its Relevance to Reactivity. _J. Am. Chem. Soc._ , **1998** , 120, 12829–12848. 

# **B.5 Reviews of interest** 

1. Atanasov, M.; Aravena, D.; Suturina, E.; Bill, E.; Maganas, D.; Neese, F. First principles approach to the electronic structure, magnetic anisotropy and spin relaxation in mononuclear 3d-transition metal single molecule magnets. _Coord. Chem. Rev._ , **2015** , 289, 177–214. 

**Appendix B. Publications Related to ORCA** 

2. Bursch, Markus; Mewes, Jan-Michael; Hansen, Andreas; Grimme, Stefan. Best-Practice DFT Protocols for Basic Molecular Computational Chemistry. _Angew. Chem. Int. Ed._ , **2022** , 61 (42), e202205735. DOI: 10.1002/anie.202205735. 

3. Bannwarth, Christoph; Caldeweyher, Eike; Ehlert, Sebastian; Hansen, Andreas; Pracht, Philipp; Seibert, Jakob; Spicher, Sebastian; Grimme, Stefan. Extended tight-binding quantum chemistry methods. _Wiley Interdiscip. Rev. Comput. Mol. Sci._ , **2021** , 11 (2), e1493. DOI: 10.1002/wcms.1493. 

4. Ray, K.; Petrenko, T.; Wieghardt, K.; Neese, F. Joint Spectroscopic and Theoretical Investigations of Transition Metal Complexes Involving Non-Innocent Ligands. _Dalton Trans._ , **2007** , 16, 1552–1566. DOI: 10.1039/B700096K. 

5. Neese, F.; Liakos, D. G.; Ye, S. F. Correlated Wavefunction Methods in Bioinorganic Chemistry. _J. Biol. Inorg. Chem._ , **2011** , 16, 821–829. 

6. Neese, F.; Ames, W.; Christian, G.; Kampa, M.; Liakos, D. G.; Pantazis, D. A.; Roemelt, M.; Surawatanawong, P.; Ye, S. F. Dealing with Complexity in Open-Shell Transition Metal Chemistry from a Theoretical Perspective: Reaction Pathways, Bonding, Spectroscopy, and Magnetic Properties. _Adv. Inorg. Chem._ , **2010** , 62, 301–349. 

7. Orio, M.; Pantazis, D. A.; Neese, F. Density Functional Theory. _Photosynth. Res._ , **2009** , 102, 443–453. 

8. Neese, F. Density Functional Theory and EPR Spectroscopy: a guided tour. _EPR Newsletter_ , **2009** , 18 (4), Pro & Contra section. Pro & Contra section. 

9. Neese, F. Prediction of Molecular Spectra and Molecular Properties with Density Functional Theory: from Fundamental Theory to Exchange Coupling. _Coord. Chem. Rev._ , **2009** , 253, 526–563. 

10. Neese, Frank. _Spin-Hamiltonian Parameters from First Principle Calculations: Theory and Application_ , pages 175–229. Springer New York, New York, NY, **2009** . DOI: 10.1007/978-0-387-84856-3_5. 

11. Kirchner, B.; Wennmohs, F.; Ye, S.; Neese, F. Theoretical Bioinorganic Chemistry: Electronic Structure Makes a Difference. _Curr. Op. Chem. Biol._ , **2007** , 11, 131–141. 

12. Neese, F.; Petrenko, T.; Ganyushin, D.; Olbrich, G. Advanced Aspects of ab initio Theoretical Spectroscopy of Open-Shell Transition Metal Ions. _Coord. Chem. Rev._ , **2007** , 205, 288–327. 

13. Ye, S.; Neese, F. Combined Quantum Chemical and Spectroscopic Studies on Transition Metal Complexes with Coordinating Radicals. _Chemtracts (Special Volume on Computational Inorganic Chemistry)_ , **2006** , 19, 77–86. 

14. Sinnecker, S.; Neese, F. Theoretical Bioinorganic Spectroscopy. In Reiher, M., editor, _Current Topics in Chemistry_ . Springer, Heidelberg, **2006** . 

15. Neese, F. Quantum Chemical Approaches to Spin-Hamiltonian Parameters. Specialist Periodical Reports on EPR Spectroscopy Vol. 20, (Ed. B. Gilbert) Royal Society Press, **2006** . 

16. Neese, F. A Critical Evaluation of DFT, including Time-Dependent DFT, Applied to Bioinorganic Chemistry. _J. Biol. Inorg. Chem._ , **2006** , 11, 702–711. commentary on invitation. 

17. Neese, F.; Munzarova, M. L. Historical Aspects of EPR Parameter Calculations. In Kaupp, M.; Bühl, M.; Malkin, V., editors, _Calculation of NMR and EPR Parameters. Theory and Applications_ , pages 21–32. WileyVCH, **2004** . 

18. Neese, F. Zero-Field Splitting. In Kaupp, M.; Bühl, M.; Malkin, V., editors, _Calculation of NMR and EPR Parameters. Theory and Applications_ , pages 541–564. Wiley-VCH, **2004** . 

19. Neese, F. Application of EPR Parameter Calculations in Bioinorganic Chemistry. In Kaupp, M.; Bühl, M.; Malkin, V., editors, _Calculation of NMR and EPR Parameters. Theory and Applications_ , pages 581–591. Wiley-VCH, **2004** . 

20. Neese, F. Quantum Chemical Calculations of Spectroscopic Properties of Metalloproteins and Model Compounds: EPR and Mössbauer Properties. _Curr. Op. Chem. Biol._ , **2003** , 7, 125–135. 

21. Neese, F.; Solomon, E. I. Calculation and Interpretation of Spin-Hamiltonian Parameters in Transition Metal Complexes. In Miller, J. S.; Drillon, M., editors, _Magnetoscience – From Molecules to Materials_ , volume IV, pages 345–466. Wiley, **2003** . 

**B.5. Reviews of interest** 

**Appendix B. Publications Related to ORCA** 

**APPENDIX C** 

# **GLOSSARY** 

**A ACCCI** Accelerated Configuration Interaction **ADEX** Atomic Decomposition of Exchange **ADFT** Analytic Density Functional Theory **ADLD** Atomic Decomposition of London Dispersion **ALPB** Analytical Linearized Poisson-Boltzmann **AO** Atomic Orbital **AS** Active Space **AVAS** Atomic Valence Active Space **B BB** Boys-Bernardi **BSSE** Basis Set Superposition Error **BUPO** Bubblepoles **C CAS-srDFT** Complete Active Space Short-Range Density Functional Theory **CASSCF** Complete Active Space Self-Consistent Field **CC** Coupled-Cluster **cc-pVXZ** Dunning’s Correlation Consistent Polarized Valence Basis Set Family of x-tuple Zeta Quality **CCSD** Coupled-Cluster with Singles and Doubles 

**CCSD(T)** Coupled-Cluster with Singles, Doubles and Perturbative Triples **CFC** COSMO Fine Cavity **CFGCI** Configuration-Based Configuration Interaction **CI** Configuration Interaction **CISD** Configuration Interaction with Singles and Doubles **CNDO** Complete Neglect of Differential Overlap **COSMO** Conductor-like Screening Model **COSX** Chain-of-Spheres for Exchange **CP-SCF** Coupled Perturbed Self Consistent Field **CPCM** Conductor-like Polarizable Continuum Model **CSF** Configuration State Function **CSF-ROHF** Restricted Open-Shell Hartree-Fock for Arbitrary CSFs **CSF-ROPT2** Restricted Open-Shell Second-Order Perturbation Theory on a CSF-ROHF Reference **CSFCI** Configuration State Function Configuration Interaction **D DFT** Density Functional Theory **DIIS** Direct Inversion in Iterative Subspace **DKH** Douglas Kroll Hess **DLPNO** Domain-Based Local Pair Natural Orbital **DMRG** Density Matrix Renormalization Group **DPCM** Dielectric Polarizable Continuum Model **DROP** Discretization via Reference-Onto-Surface Projection **E ECP** Effective Core Potential 

**Appendix C. Glossary** 

**EPR** Electron Paramagnetic Resonance **F FB** Foster Boys Orbital Localization **FCI** Full Configuration Interaction **FMM** Fast Multipole Method **G gCP** Geometrical Counterpoise **GGA** Generalized Gradient Approximation **GMRES** Generalized Minimal Residual Method **GOSTSHYP** Gaussians On Surface Tesserae Simulate Hydrostatic Pressure **GS-ROCIS** General-spin Restricted Open-Shell Configuration Interaction Singles **GVPT2** Generalized Vibrational Perturbation Theory of Second Order **H HF** Hartree-Fock **HOMO** Highest Occupied Molecular Orbital **I IAO** Intrinsic Atomic Orbitals **IBO** Intrinsic Bond Orbitals **ICE** Iterative Configuration Expansion **IEF-PCM** Integral Equation Formalism Polarizable Continuum Model **INDO** Intermediate Neglect of Differential Overlap **iSwiG** Improved Switching/Gaussian **K KDIIS** Kolmar’s DIIS **L LED** Local Energy Decomposition 

**LMO** Localized Molecular Orbital **LPB** Linearized Poisson–Boltzmann **LUMO** Lowest Unoccupied Molecular Orbital **M MCPDFT** Multi-Configurational Pair Density Functional Theory **MCRPA** Multi-Configurational Random Phase Approximation **MNDO** Modified Neglect of Diatomic Overlap **MO** Molecular Orbital **MOIST** Modular and Open-source Implicit Solvation Toolkit **MP2** Møller-Plesset Perturbation Theory of Second Order **MT** Marching Tetrahedra **N NBO** Natural Bond Orbitals **NCS** Natural Chemical Shielding Analysis **NDDO** Neglect of Diatomic Differential Overlap **NDO** Neglect of Differential Overlap **NLE** Nonlocal Electrostatics **NMR** Nuclear Magnetic Resonance **O OO** Orbital-optimized **OPI** ORCA Python Interface **P PBC** Periodic Boundary Conditions **PCM** Polarizable Continuum Model **PM** Pipek-Mezey Orbital Localization 

**Appendix C. Glossary** 

**PNO** Pair Natural Orbital **PP** Pseudopotential **pV** Pressure–Volume Work **Q QRO** Quasi-Restricted Orbitals **R RAS** Restricted Active Space **RHF** Restricted Hartree Fock **RI** Resolution of the Identity **RIXS** Resonant Inelastic X-ray Scattering **ROCIS** Restricted Open-Shell Configuration Interaction Singles **ROHF** Restricted Open-Shell Hartree Fock **RPA** Random Phase Approximation **S SAS** Solvent-Accessible Surface **SCF** Self-Consistent Field **SES** Solvent-Excluded Surface **SLIC** Solvation-Layer Interface Condition **SOC** Spin-Orbit Coupling **SS(V)PE** Surface and Simulation of Volume Polarization for Electrostatics **SSC** Spin-Spin Coupling **SvdW** Smooth van der Waals Surface **T TDA** Tamm-Dancoff Approximation **TRAH** Trust-Region Augmented Hessian 

**U UCO** Unrestricted Corresponding Orbital **UHF** Unrestricted Hartree-Fock **UKS** Unrestricted Kohn-Sham **UNO** Unrestricted Natural Orbital **V VCD** Vibrational Circular Dichroism **vdW** van der Waals **VPT2** Second-order Vibrational Perturbation Theory **W WBO** Wiberg Bond Order **WFT** Wave Function Theory **X X2C** Exact Two-Component **XAS** X-ray Absorption Spectroscopy **XES** X-ray Emission Spectroscopy **XMCD** X-ray Magnetic Circular Dichroism **XPS** X-ray Photoelectron Spectroscopy **Z ZORA** Zeroth-Order Regular Approximation **ZPE** Zero-Point Energy 

**Appendix C. Glossary** 

# **BIBLIOGRAPHY** 

- [1] Harding, D. J.; Gruene, P.; Haertelt, M.; Meijer, G.; Fielicke, A.; Hamilton, S. M.; Hopkins, W. S.; Mackenzie, S. R.; Neville, S. P.; Walsh, T. R. Probing the Structures of Gas-Phase Rhodium Cluster Cations by FarInfrared Spectroscopy. _J. Chem. Phys._ , **2010** , 133 (21), 214304. DOI: 10.1063/1.3509778. 

- [2] Assfeld, X.; Rivail, J.-L. Quantum Chemical Computations on Parts of Large Molecules: The Ab Initio Local Self Consistent Field Method. _Chem. Phys. Lett._ , **1996** , 263, 100–106. DOI: 10.1016/S0009-2614(96)011657. 

- [3] Pritchard, Benjamin P.; Altarawy, Doaa; Didier, Brett; Gibson, Tara D.; Windus, Theresa L. New Basis Set Exchange: An Open, Up-to-Date Resource for the Molecular Sciences Community. _J. Chem. Inf. Model._ , **2019** , 59 (11), 4814–4820. DOI: 10.1021/acs.jcim.9b00725. 

- [4] Zheng, Jingjing; Xu, Xuefei; Truhlar, Donald G. _Theor. Chem. Acc._ , **2010** , 128, 295–305. 

- [5] Rappoport, Dmitrij; Furche, Filipp. _J. Chem. Phys._ , **2010** , 133, 134105. 

- [6] Rappoport, Dmitrij. Property-optimized Gaussian basis sets for lanthanides. _J. Chem. Phys._ , **2021** , 155, 124102. DOI: 10.1063/5.0065611. 

- [7] Weigend, Florian; Baldes, Alexander. Segmented Contracted Basis Sets for One- and Two-Component Dirac– Fock Effective Core Potentials. _J. Chem. Phys._ , **2010** , 133 (17), 174102. DOI: 10.1063/1.3495681. 

- [8] Jensen, Frank. Polarization Consistent Basis Sets: Principles. _J. Chem. Phys._ , **2001** , 115 (20), 9113–9125. DOI: 10.1063/1.1413524. 

- [9] Jensen, Frank. Polarization Consistent Basis Sets. II. Estimating the Kohn–Sham Basis Set Limit. _J. Chem. Phys._ , **2002** , 116 (16), 7372–7379. DOI: 10.1063/1.1465405. 

- [10] Jensen, Frank; Helgaker, Trygve. Polarization Consistent Basis Sets. V. The Elements Si–Cl. _J. Chem. Phys._ , **2004** , 121 (8), 3463–3470. DOI: 10.1063/1.1756866. 

- [11] Jensen, Frank. Polarization Consistent Basis Sets. 4: The Elements He, Li, Be, B, Ne, Na, Mg, Al, and Ar. _J. Phys. Chem. A_ , **2007** , 111 (44), 11198–11204. DOI: 10.1021/jp068677h. 

- [12] Jensen, Frank. Polarization Consistent Basis Sets. VII. The Elements K, Ca, Ga, Ge, As, Se, Br, and Kr. _J. Chem. Phys._ , **2012** , 136 (11), 114107. DOI: 10.1063/1.3690460. 

- [13] Jensen, Frank. Unifying General and Segmented Contracted Basis Sets: Segmented Polarization Consistent Basis Sets. _J. Chem. Theory Comput._ , **2014** , 10 (3), 1074–1085. DOI: 10.1021/ct401026a. 

- [14] Jensen, Frank. Segmented Contracted Basis Sets Optimized for Nuclear Magnetic Shielding. _J. Chem. Theory Comput._ , **2015** , 11 (1), 132–138. DOI: 10.1021/ct5009526. 

- [15] Rusakov, Yuriy Yu.; Rusakova, Irina L. An unusual way of augmenting one-electron basis sets: New augpecS-n (n = 1, 2) basis sets for H, C, N, and O atoms for NMR shielding constant calculations that require extra diffuse functions. _J. Chem. Phys._ , **2025** , 162 (16), 164111. DOI: 10.1063/5.0265111. 

- [16] Rusakov, Yuriy Yu.; Rusakova, Irina L. An efficient method for generating property-energy consistent basis sets. New pecJ-n (n = 1, 2) basis sets for high-quality calculations of indirect nuclear spin–spin coupling constants involving 1H, 13C, 15N, and 19F nuclei. _Phys. Chem. Chem. Phys._ , **2021** , 23, 14925–14939. DOI: 10.1039/D1CP01984H. 

- [17] Rusakov, Yuriy Yu.; Rusakova, Irina L. New pecS-n (n = 1, 2) basis sets for quantum chemical calculations of the NMR chemical shifts of H, C, N, and O nuclei. _J. Chem. Phys._ , **2022** , 156 (24), 244112. DOI: 10.1063/5.0096907. 

- [18] Rusakov, Yuriy Yu.; Rusakova, Irina L. New efficient pecS-n (n = 1, 2) basis sets for quantum chemical calculations of 31P NMR chemical shifts. _Phys. Chem. Chem. Phys._ , **2023** , 25, 18728–18741. DOI: 10.1039/D3CP02664G. 

- [19] Rusakov, Yuriy Yu.; Rusakova, Irina L. New pecJ-n (n = 1, 2) Basis Sets for Selenium Atom Purposed for the Calculations of NMR Spin–Spin Coupling Constants Involving Selenium. _Int. J. Mol. Sci._ , **2023** , 24 (9), 7841. DOI: 10.3390/ijms24097841. 

- [20] Rusakov, Yuriy Yu.; Rusakova, Irina L. New pecJ-n (n = 1, 2) Basis Sets for High-Quality Calculations of Indirect Nuclear Spin–Spin Coupling Constants Involving 31P and 29Si: The Advanced PEC Method. _Molecules_ , **2022** , 27 (19), 6145. DOI: 10.3390/molecules27196145. 

- [21] Rusakov, Yuriy Yu.; Nikurashina, Yuliya A.; Rusakova, Irina L. Going beyond the routine consideration of solvent effects on 31P NMR shielding constants: a meticulous basis set study and new aug-pecS-n (n = 1 and 2) basis sets for phosphorus atoms. _Phys. Chem. Chem. Phys._ , **2025** , 27, 6730–6743. DOI: 10.1039/D5CP00313J. 

- [22] Lehtola, Susi. Polarized Gaussian Basis Sets from One-Electron Ions. _J. Chem. Phys._ , **2020** , 152 (13), 134108. DOI: 10.1063/1.5144964. 

- [23] Yamamoto, Hironori; Matsuoka, Osamu. Accurately Energy-Optimized Gaussian Basis Sets for Hydrogen 1s through 5g Orbitals. _Bulletin of the University of Electro-Communications_ , **1992** , 5, 23–34. In Japanese. Citation at https://ci.nii.ac.jp/naid/40004737908/en/. 

- [24] Noro, Takeshi; Sekiya, Masahiro; Koga, Toshikatsu. Correlating Basis Sets for the H Atom and the AlkaliMetal Atoms from Li to Rb. _Theor. Chem. Acc._ , **2003** , 109, 85–90. DOI: 10.1007/s00214-002-0425-z. 

- [25] Noro, Takeshi; Sekiya, Masahiro; Koga, Toshikatsu. Segmented Contracted Basis Sets for Atoms H through Xe: Sapporo-(DK)-nZP Sets (n = D, T, Q). _Theor. Chem. Acc._ , **2012** , 131, 1124. DOI: 10.1007/s00214-0121124-z. 

- [26] Partridge, Harry. Near Hartree–Fock Quality GTO Basis Sets for the Second‐Row Atoms. _J. Chem. Phys._ , **1987** , 87 (11), 6643–6647. DOI: 10.1063/1.453450. 

- [27] Partridge, Harry. Near Hartree–Fock Quality GTO Basis Sets for the First‐ and Third‐Row Atoms. _J. Chem. Phys._ , **1989** , 90 (2), 1043–1047. DOI: 10.1063/1.456157. 

- [28] Pacios, Luis Fernandez; Christiansen, Peter A. Ab initio relativistic effective potentials with spin-orbit operators. I. Li through Ar. _J. Chem. Phys._ , **1985** , 82 (6), 2664–2671. DOI: 10.1063/1.448263. 

- [29] Hurley, M. M.; Pacios, Luis Fernandez; Christiansen, P. A.; Ross, R. B.; Ermler, W. C. Ab initio relativistic effective potentials with spin-orbit operators. II. K through Kr. _J. Chem. Phys._ , **1986** , 84 (12), 6840–6853. DOI: 10.1063/1.450689. 

- [30] LaJohn, L. A.; Christiansen, P. A.; Ross, R. B.; Atashroo, T.; Ermler, W. C. Ab initio relativistic effective potentials with spin-orbit operators. III. Rb through Xe. _J. Chem. Phys._ , **1987** , 87 (5), 2812–2824. DOI: 10.1063/1.453069. 

- [31] Ross, R. B.; Powers, J. M.; Atashroo, T.; Ermler, W. C.; LaJohn, L. A.; Christiansen, P. A. Ab initio relativistic effective potentials with spin-orbit operators. IV. Cs through Rn. _J. Chem. Phys._ , **1990** , 93 (9), 6654–6670. DOI: 10.1063/1.458934. 

- [32] Ross, R. B.; Gayen, Sanjukta; Ermler, W. C. Ab initio relativistic effective potentials with spin-orbit operators. V. Ce through Lu. _J. Chem. Phys._ , **1994** , 100 (11), 8145–8155. DOI: 10.1063/1.466809. 

- [33] Ermler, W. C.; Ross, R. B.; Christiansen, P. A. Ab initio relativistic effective potentials with spin-orbit operators. VI. Fr through Pu. _Int. J. Quantum Chem._ , **1991** , 40 (6), 829–846. DOI: 10.1002/qua.560400611. 

- [34] Nash, Clinton S.; Bursten, Bruce E.; Ermler, Walter C. Ab initio relativistic effective potentials with spin-orbit operators. VII. Am through element 118. _J. Chem. Phys._ , **1997** , 106 (12), 5133–5142. DOI: 10.1063/1.473992. 

- [35] Hay, P. Jeffrey; Wadt, W. R. Ab initio effective core potentials for molecular calculations. Potentials for the transition metal atoms Sc to Hg. _J. Chem. Phys._ , **1985** , 82 (1), 270–283. DOI: 10.1063/1.448799. 

**Bibliography** 

- [36] Wadt, W. R.; Hay, P. Jeffrey. Ab initio effective core potentials for molecular calculations. Potentials for main group elements Na to Bi. _J. Chem. Phys._ , **1985** , 82 (1), 284–298. DOI: 10.1063/1.448800. 

- [37] Hay, P. Jeffrey; Wadt, W. R. Ab initio effective core potentials for molecular calculations. Potentials for K to Au including the outermost core orbitals. _J. Chem. Phys._ , **1985** , 82 (1), 299–310. DOI: 10.1063/1.448975. 

- [38] Ehlers, Andreas W.; Böhme, Mechthild; Dapprich, Stefan; Gobbi, Alberto; Höllwarth, Andreas; Jonas, Volker; Köhler, Karl Friedrich; Stegmann, Rainer; Veldkamp, Andre; Frenking, Gernot. A Set of f- Polarization Functions for Pseudo-Potential Basis Sets of the Transition Metals Sc–Cu, Y–Ag and La–Au. _Chem. Phys. Lett_ , **1993** , 208 (1-2), 111–114. DOI: 10.1016/0009-2614(93)80086-5. 

- [39] Check, Catherine E.; Faust, Timothy O.; Bailey, John M.; Wright, Brian J.; Gilbert, Thomas M.; Sunderlin, Lee S. Addition of Polarization and Diffuse Functions to the LANL2DZ Basis Set for P-Block Elements. _J. Phys. Chem. A_ , **2001** , 105 (34), 8111–8116. DOI: 10.1021/jp011945l. 

- [40] Roy, Lindsay E.; Hay, P. Jeffrey; Martin, Richard L. Revised Basis Sets for the LANL Effective Core Potentials. _J. Chem. Theory Comput._ , **2008** , 4 (7), 1029–1031. DOI: 10.1021/ct8000409. 

- [41] Papajak, Ewa; Truhlar, Donald G. Convergent Partially Augmented Basis Sets for Post-Hartree-Fock Calculations of Molecular Properties and Reaction Barrier Heights. _J. Chem. Theory Comput._ , **2011** , 7 (1), 10–18. DOI: 10.1021/ct1005533. 

- [42] Ema López, Ignacio; Ramírez Moreno, Guillermo; López Fernández, Rafael; García de la Vega, José Manuel. Serially improved GTOs for molecular applications (SIGMA): Basis sets from H to Ne. _J. Chem. Phys._ , **2023** , 158 (24), 244112. DOI: 10.1063/5.0150615. 

- [43] Ema López, Ignacio; Ram\’ırez Moreno, Guillermo; López Fernández, Rafael; Garc\’ıa de la Vega, José Manuel. Serially improved Gaussian-type orbitals for molecular calculations containing third-row atoms. _Phys. Rev. A_ , **2025** , 111, 022801. DOI: 10.1103/PhysRevA.111.022801. 

- [44] Ema, Ignacio; San-Fabián, Jesús; Ramírez, Guillermo; López, Rafael; García de la Vega, José Manuel. Reduced Serially Improved GTOs for Molecular Applications from H to Ar: Efficient Diffuse Functions in Augmented Basis Sets. _J. Phys. Chem. A_ , **2025** , 129 (48), 11232–11244. DOI: 10.1021/acs.jpca.5c05079. 

- [45] Neese, F.; Valeev, E. F. Revisiting the Atomic Natural Orbital Approach for Basis Sets: Robust Systematic Basis Sets for Explicitly Correlated and Conventional Correlated ab initio Methods. _J. Chem. Theory Comput._ , **2011** , 7, 33–43. 

- [46] Bädorf, Benedikt; Müller, Marcel; Froitzheim, Thomas; Grimme, Stefan. q-vSZPs: A polarized, adaptive minimal Gaussian basis set for the elements Z = 1–86 designed for efficient mean-field electronic structure calculations. _J. Chem. Phys._ , **2026** , 165 (5), 054109. DOI: 10.1063/5.0345149. 

- [47] Müller, Marcel; Hansen, Andreas; Grimme, Stefan. ωB97X-3c: A composite range-separated hybrid DFT method with a molecule-optimized polarized valence double-ζ basis set. _J. Chem. Phys._ , **2023** , 158 (1), 014103. DOI: 10.1063/5.0133026. 

- [48] Briccolani-Bandini, Lorenzo; Brémond, Eric; Pagliai, Marco; Sancho-García, Juan Carlos; Cardini, Gianni; Adamo, Carlo. Fast and Reliable Evaluation of Intermolecular Interactions with Second-Order Møller– Plesset Perturbation Theory and Small Basis Set. _J. Phys. Chem. A_ , **2025** , 129 (24), 5415–5425. DOI: 10.1021/acs.jpca.5c02388. 

- [49] Garcı́a, Juan Sanz; Brémond, Éric; Campetella, Marco; Ciofini, Ilaria; Adamo, Carlo. Small Basis Set Allowing the Recovery of Dispersion Interactions with Double-Hybrid Functionals. _J. Chem. Theory Comput._ , **2019** , 15 (5), 2944–2953. DOI: 10.1021/acs.jctc.8b01203. 

- [50] Lukanowski, Marcel; Weigend, Florian. Error-consistent basis sets for large-core ECPs for elements La–Lu. _Phys. Chem. Chem. Phys._ , **2026** , 28, 5131–5137. DOI: 10.1039/D5CP04944J. 

- [51] Pantazis, D. A.; Chen, X.-Y.; Landis, C. R.; Neese, F. _J. Chem. Theory Comput._ , **2008** , 4, 908–919. 

- [52] Bühl, M.; Reimann, C.; Pantazis, D. A.; Bredow, T.; Neese, F. Geometries of Third-Row TransitionMetal Complexes from Density-Functional Theory. _J. Chem. Theory Comput._ , **2008** , 4, 1449–1459. DOI: 10.1021/ct800172j. 

- [53] Pantazis, D. A.; Neese, F. _J. Chem. Theory Comput._ , **2009** , 5, 2229–2238. 

- [54] Pantazis, D. A.; Neese, F. _J. Chem. Theory Comput._ , **2011** , 7, 677–684. 

**Bibliography** 

- [55] Pantazis, D. A.; Neese, F. _Theor. Chem. Acc._ , **2012** , 131, 1292. 

- [56] Rolfes, Julian D.; Neese, Frank; Pantazis, Dimitrios A. All-Electron Scalar Relativistic Basis Sets for the Elements Rb–Xe. _J. Comput. Chem._ , **2020** , 41, 1842–1849. DOI: 10.1002/jcc.26355. 

- [57] Aravena, D.; Neese, F.; Pantazis, Dimitrios A. Improved Segmented All-Electron Relativistically Contracted Basis Sets for the Lanthanides. _J. Chem. Theory Comput._ , **2016** , 12, 1148–1156. DOI: 10.1021/acs.jctc.5b01048. 

- [58] Pollak, Patrik; Weigend, Florian. Segmented Contracted Error-Consistent Basis Sets of Double- and Triple-ζ Valence Quality for One- and Two-Component Relativistic All-Electron Calculations. _J. Chem. Theory Comput._ , **2017** , 13 (8), 3696–3705. DOI: 10.1021/acs.jctc.7b00593. 

- [59] Franzke, Yannick J.; Treß, Robert; Pazdera, Tobias M.; Weigend, Florian. Error-Consistent Segmented Contracted All-Electron Relativistic Basis Sets of Double- and Triple-Zeta Quality for NMR Shielding Constants. _Phys. Chem. Chem. Phys._ , **2019** , 21 (30), 16658–16664. DOI: 10.1039/C9CP02382H. 

- [60] Stoychev, Georgi L.; Auer, Alexander A.; Neese, Frank. Automatic Generation of Auxiliary Basis Sets. _J. Chem. Theory Comput._ , **2017** , 13 (2), 554. DOI: 10.1021/acs.jctc.6b01041. 

- [61] Fuentealba, P.; Preuss, H.; Stoll, H.; von Szentpaly, L. _Chem. Phys. Lett._ , **1982** , 89, 418–422. 

- [62] von Szentpaly, L.; Fuentealba, P.; Preuss, H.; Stoll, H. _Chem. Phys. Lett._ , **1982** , 93, 555–559. 

- [63] Fuentealba, P.; Stoll, H.; von Szentpaly, L.; Schwerdtfeger, P.; Preuss, H. _J. Phys. B: At. Mol. Opt. Phys._ , **1983** , 16, L323. 

- [64] Stoll, H.; P. Fuentealba, P. Schwerdtfeger; Flad, J.; von Szentpaly, L.; Preuss, H. _J. Chem. Phys._ , **1984** , 81, 2732–2736. 

- [65] Fuentealba, P.; von Szentpaly, L.; Preuss, H.; Stoll, H. _J. Phys. B: At. Mol. Opt. Phys._ , **1985** , 18, 1287. 

- [66] Dolg, M.; Wedig, U.; Stoll, H.; Preuss, H. _J. Chem. Phys._ , **1987** , 86, 866–872. 

- [67] Igel-Mann, G.; Stoll, H.; Preuss, H. Pseudopotentials for Main Group Elements (IIIA through VIIA). _Mol. Phys._ , **1988** , 65 (6), 1321–1328. DOI: 10.1080/00268978800101811. 

- [68] Dolg, M.; Stoll, H.; Preuss, H. _J. Chem. Phys._ , **1989** , 90, 1730–1734. 

- [69] Schwerdtfeger, P.; Dolg, M.; Schwarz, W. H. E.; Bowmaker, G. A.; Boyd, P. D. W. _J. Chem. Phys._ , **1989** , 91, 1762–1774. 

- [70] Dolg, M.; Stoll, H.; Savin, A.; Preuss, H. _Theor. Chim. Acta_ , **1989** , 75, 173–194. 

- [71] Andrae, D.; Häu\ssermann , U.; Dolg, M.; Stoll, H.; Preuss, H. Energy-Adjusted ab–initio Pseudopotentials for the Second and Third Row Transition Elements. _Theor. Chim. Acta_ , **1990** , 77, 123–141. DOI: 10.1007/BF01114537. 

- [72] Kaupp, Martin; Schleyer, Paul v. R.; Stoll, Hermann; Preuss, Horst. Pseudopotential Approaches to Ca, Sr, and Ba Hydrides. Why Are Some Alkaline-Earth MX₂ Compounds Bent? _J. Chem. Phys._ , **1991** , 94 (2), 1360–1366. DOI: 10.1063/1.459993. 

- [73] Küchle, W.; Dolg, M.; Stoll, H.; Preuss, H. Energy-adjusted ab initio pseudopotentials for the rare earth elements. _Mol. Phys._ , **1991** , 74 (6), 1245–1263. DOI: 10.1063/1.456066. 

- [74] Dolg, M.; Fulde, P.; Küchle, W.; Neumann, C.-S.; Stoll, H. _J. Chem. Phys._ , **1991** , 94, 3011–3017. 

- [75] Dolg, M.; Stoll, H.; Flad, H.-J.; Preuss, H. _J. Chem. Phys._ , **1992** , 97, 1162–1173. 

- [76] Bergner, A.; Dolg, M.; Küchle, W.; Stoll, H.; Preuss, H. Ab initio energy-adjusted pseudopotentials for elements of groups 13–17. _Mol. Phys._ , **1993** , 80, 1431–1441. DOI: 10.1080/00268979300103121. 

- [77] Dolg, M.; Stoll, H.; Preuss, H.; Pitzer, R. M. _J. Phys. Chem._ , **1993** , 97, 5852–5859. 

- [78] Dolg, M.; Stoll, H.; Preuss, H. _Theor. Chim. Acta_ , **1993** , 85, 441–450. 

- [79] Häuß ermann, U.; Dolg, M.; Stoll, H.; Preuss, H. _Mol. Phys._ , **1993** , 78, 1211–1224. 

- [80] Küchle, W.; Dolg, M.; Stoll, H.; Preuss, H. Energy-adjusted pseudopotentials for the actinides: Parameter sets and test calculations for thorium and thorium monoxide. _J. Chem. Phys._ , **1994** , 100 (10), 7535–7542. DOI: 10.1063/1.466847. 

**Bibliography** 

- [81] Nicklass, A.; Dolg, M.; Stoll, H.; Preuss, H. _J. Chem. Phys._ , **1995** , 102, 8942–8952. 

- [82] Leininger, T.; Nicklass, A.; Stoll, H.; Dolg, M.; Schwerdtfeger, P. The accuracy of the pseudopotential approximation. II. A comparison of various core sizes for indium pseudopotentials in calculations for spectroscopic constants of InH, InF, and InCl. _J. Chem. Phys._ , **1996** , 105 (3), 1052–1059. DOI: 10.1063/1.471950. 

- [83] Leininger, T.; Nicklass, A.; Küchle, W.; Stoll, H.; Dolg, M.; Bergner, A. The accuracy of the pseudopotential approximation: Non-frozen-core effects for spectroscopic constants of alkali fluorides XF (X=K, Rb, Ca). _Chem. Phys. Lett._ , **1996** , 255 (4-6), 274–280. DOI: 10.1016/0009-2614(96)00382-X. 

- [84] Leininger, T.; Berning, A.; Nicklass, A.; Stoll, H.; Werner, H.-J.; Flad, H.-J. Spin-orbit interaction in heavy group 13 atoms and TlAr. _Chem. Phys._ , **1997** , 217 (1), 19–34. DOI: 10.1016/S0301-0104(97)00043-8. 

- [85] Schautz, F.; Flad, H.-J.; Dolg, M. _Theor. Chem. Acc._ , **1998** , 99, 231. 

- [86] Wang, Y.; Dolg, M. _Theor. Chem. Acc._ , **1998** , 100, 124. 

- [87] Metz, Bernhard; Stoll, Hermann; Dolg, Michael. Small-Core Multiconfiguration-Dirac–Hartree–FockAdjusted Pseudopotentials for Post-d Main Group Elements: Application to PbH and PbO. _J. Chem. Phys._ , **2000** , 113, 2563–2569. DOI: 10.1063/1.1305880. 

- [88] Metz, Bernhard; Schweizer, Markus; Stoll, Hermann; Dolg, Michael; Liu, Wenjian. Relativistic EnergyConsistent Pseudopotentials: Adjustments to Multi-Configuration Dirac–Hartree–Fock Data. _Theor. Chem. Acc._ , **2000** , 104, 22–28. DOI: 10.1007/s002140000187. 

- [89] Martin, Jan M. L.; Sundermann, Andreas. Correlation Consistent Valence Basis Sets for Use with the Stuttgart– Dresden–Bonn Relativistic Effective Core Potentials: The Atoms Ga–Kr and In–Xe. _J. Chem. Phys._ , **2001** , 114 (8), 3408–3420. DOI: 10.1063/1.1337864. 

- [90] Cao, X.; Dolg, M. Valence basis sets for relativistic energy-consistent small-core lanthanide pseudopotentials. _J. Chem. Phys._ , **2001** , 115, 7348. DOI: 10.1063/1.1406535. 

- [91] Stoll, H.; Metz, B.; Dolg, M. _J. Comput. Chem._ , **2002** , 23, 767. 

- [92] Cao, X.; Dolg, M. Segmented contraction scheme for small-core lanthanide pseudopotential basis sets. _J. Mol. Struct.: THEOCHEM_ , **2002** , 581, 139. DOI: 10.1016/S0166-1280(01)00751-5. 

- [93] Peterson, K. A. _J. Chem. Phys._ , **2003** , 119, 11099. 

- [94] Peterson, K. A.; Figgen, D.; Goll, E.; Stoll, H.; Dolg, M. _J. Chem. Phys._ , **2003** , 119, 11113. 

- [95] Figgen, D.; Rauhut, G.; Dolg, M.; Stoll, H. _Chem. Phys._ , **2005** , 311, 227. 

- [96] Lim, I. S.; Schwerdtfeger, P.; Metz, B.; Stoll, H. All-electron and relativistic pseudopotential studies for the group 1 element polarizabilities from K to element 119. _J. Chem. Phys._ , **2005** , 122 (10), 104103. DOI: 10.1063/1.1856451. 

- [97] Peterson, K. A.; Puzzarini, C. _Theor. Chem. Acc._ , **2005** , 114, 283. 

- [98] Yang, J.; Dolg, M. _Theor. Chem. Acc._ , **2005** , 113, 212. 

- [99] Lim, I. S.; Stoll, H.; Schwerdtfeger, P. Relativistic small-core energy-consistent pseudopotentials for the alkaline-earth elements from Ca to Ra. _J. Chem. Phys._ , **2006** , 124 (3), 034107. DOI: 10.1063/1.2148945. 

- [100] Peterson, K. A.; Shepler, B. C.; Figgen, D.; Stoll, H. _J. Phys. Chem. A_ , **2006** , 110, 13877. 

- [101] Peterson, K. A.; Figgen, D.; Dolg, M.; Stoll, H. _J. Chem. Phys._ , **2007** , 126, 124101. 

- [102] Moritz, Anna; Cao, Xiaoyan; Dolg, Michael. Quasirelativistic Energy-Consistent 5f-in-Core Pseudopotentials for Trivalent Actinide Elements. _Theor. Chem. Acc._ , **2007** , 117, 473–481. DOI: 10.1007/s00214-006-0180-7. 

- [103] Moritz, Anna; Dolg, Michael. Quasirelativistic Energy-Consistent 4f-in-Core Pseudopotentials for Trivalent Lanthanide Elements. _Theor. Chem. Acc._ , **2008** , 121, 297–304. DOI: 10.1007/s00214-008-0439-2. 

- [104] Hülsen, M.; Weigand, A.; Dolg, M. _Theor. Chem. Acc._ , **2009** , 122, 23. 

- [105] Figgen, D.; Peterson, K. A.; Dolg, M.; Stoll, H. _J. Chem. Phys._ , **2009** , 130, 164108. 

- [106] Weigand, A.; Cao, X.; Yang, J.; Dolg, M. _Theor. Chem. Acc._ , **2010** , 126, 117–127. 

- [107] Flores-Moreno, R.; Alvares-Mendez, R. J.; Vela, A.; Köster, A. M. _J. Comput. Chem._ , **2006** , 27, 1009. 

**Bibliography** 

- [108] Giordano, L.; Pacchioni, G.; Bredow, T.; Sanz, J. F. _Surf. Sci._ , **2001** , 471, 21. 

- [109] Mitin, Alexander V.; Hirsch, Gernot; Buenker, Robert J. A Mean-Field Spin–Orbit Method Applicable to Correlated Wavefunctions. _Chem. Phys. Lett._ , **1996** , 259, 151–158. DOI: 10.1016/0009-2614(96)00119-4. 

- [110] Mitin, Alexander V.; Hirsch, Gernot; Buenker, Robert J. A Mean-Field Spin–Orbit Method Applicable to Correlated Wavefunctions. _J. Comput. Chem._ , **1997** , 18, 1200–1210. DOI: 10.1002/(SICI)1096987X(19970715)18:9<1200::AID-JCC8>3.0.CO;2-2. 

- [111] Whitten, J. L. _J. Chem. Phys._ , **1973** , 58, 4496. DOI: 10.1063/1.1679012. 

- [112] Baerends, E. J.; Ellis, D. E.; Ros, P. Self-consistent molecular Hartree—Fock—Slater calculations I. The computational procedure. _Chem. Phys._ , **1973** , 2, 41. DOI: 10.1016/0301-0104(73)80059-X. 

- [113] Dunlap, B. I.; Connolly, J. W. D.; Sabin, J. R. _J. Chem. Phys._ , **1979** , 71, 3396. 

- [114] Van Alsenoy, C. _J. Comput. Chem._ , **1988** , 9, 620. 

- [115] Kendall, Rick A.; Früchtl, Herbert A. The Impact of the Resolution of the Identity Approximate Integral Method on Modern Ab Initio Algorithm Development. _Theor. Chem. Acc._ , **1997** , 97, 158–163. DOI: 10.1007/s002140050249. 

- [116] Eichkorn, K.; Treutler, O.; Öhm, H.; Häser, M.; Ahlrichs, R. _Chem. Phys. Lett._ , **1995** , 240, 283. 

- [117] Eichkorn, K.; Weigend, F.; Treutler, O.; Ahlrichs, R. _Theor. Chem. Acc._ , **1997** , 97, 119. 

- [118] Vahtras, O.; Almlöf, J.; Feyereisen, M. W. _Chem. Phys. Lett._ , **1993** , 213, 514. 

- [119] Neese, F.; Wennmohs, F.; Hansen, A.; Becker, U. _Chem. Phys._ , **2009** , 356, 98–109. 

- [120] Helmich-Paris, Benjamin; de Souza, Bernardo; Neese, Frank; Izsák, Róbert. An improved chain of spheres for exchange algorithm. _J. Chem. Phys._ , **2021** , 155 (10), 104109. DOI: 10.1063/5.0058766. 

- [121] Helmich-Paris, Benjamin. A trust-region augmented Hessian implementation for state-specific and stateaveraged CASSCF wave functions. _J. Chem. Phys._ , **2022** , 156 (20), 204104. DOI: 10.1063/5.0090447. 

- [122] Kossmann, Simone; Neese, Frank. Comparison of two efficient approximate Hartee–Fock approaches. _Chem. Phys. Lett._ , **2009** , 481 (4-6), 240–243. DOI: 10.1016/j.cplett.2009.10.007. 

- [123] Lehtola, Susi; Marques, Miguel A. L. Many recent density functionals are numerically ill-behaved. _J. Chem. Phys._ , **2022** , 157 (17), 174114. DOI: 10.1063/5.0121187. 

- [124] Treutler, O.; Ahlrichs, R. J. _J. Chem. Phys._ , **1994** , 102, 346. 

- [125] Kruse, Holger; Grimme, Stefan. A geometrical correction for the inter- and intra-molecular basis set superposition error in Hartree-Fock and density functional theory calculations for large systems. _J. Chem. Phys._ , **2012** , 136 (15), 154101. DOI: 10.1063/1.3700154. 

- [126] Kruse, Holger; Goerigk, Lars; Grimme, Stefan. Why the Standard B3LYP/6-31G* Model Chemistry Should Not Be Used in DFT Calculations of Molecular Thermochemistry: Understanding and Correcting the Problem. _J. Org. Chem._ , **2012** , 77 (23), 10824–10834. DOI: 10.1021/jo301927e. 

- [127] van Lenthe, E.; Baerends, E. J.; Snijders, J. G. _J. Chem. Phys._ , **1994** , 101, 9783–9792. 

- [128] van Wüllen, C. _J. Chem. Phys._ , **1998** , 109, 392–399. 

- [129] Sandhoefer, B.; Neese, F. One-electron contributions to the g-tensor for second-order Douglas–Kroll–Hess theory. _J. Chem. Phys._ , **2012** , 137, 094102. 

- [130] Peng, Daoling; Middendorf, Nils; Weigend, Florian; Reiher, Markus. An efficient implementation of twocomponent relativistic exact-decoupling methods for large molecules. _J. Chem. Phys._ , **2013** , 138 (18), 184105. DOI: 10.1063/1.4803693. 

- [131] Franzke, Yannick J.; Middendorf, Nils; Weigend, Florian. Efficient implementation of one- and twocomponent analytical energy gradients in exact two-component theory. _J. Chem. Phys._ , **2018** , 148 (10), 104110. DOI: 10.1063/1.5022153. 

- [132] Franzke, Yannick J.; Yu, Jason M. Hyperfine Coupling Constants in Local Exact Two-Component Theory. _J. Chem. Theory Comput._ , **2022** , 18 (1), 323–343. DOI: 10.1021/acs.jctc.1c01027. 

**Bibliography** 

- [133] Franzke, Yannick J.; Mack, Fabian; Weigend, Florian. NMR Indirect Spin–Spin Coupling Constants in a Modern Quasi-Relativistic Density Functional Framework. _J. Chem. Theory Comput._ , **2021** , 17 (7), 3974– 3994. DOI: 10.1021/acs.jctc.1c00167. 

- [134] Franzke, Yannick J; Weigend, Florian. NMR Shielding Tensors and Chemical Shifts in Scalar-Relativistic Local Exact Two-Component Theory. _J. Chem. Theory Comput._ , **2019** , 15 (2), 1028–1043. DOI: 10.1021/acs.jctc.8b01084. 

- [135] Cheng, Lan; Gauss, Jürgen. Analytic energy gradients for the spin-free exact two-component theory using an exact block diagonalization for the one-electron Dirac Hamiltonian. _J. Chem. Phys._ , **2011** , 135 (8), 084114. DOI: 10.1063/1.3624397. 

- [136] Cheng, Lan; Gauss, Jürgen. Analytic second derivatives for the spin-free exact two-component theory. _J. Chem. Phys._ , **2011** , 135 (24), 244104. DOI: 10.1063/1.3667202. 

- [137] Cheng, Lan; Gauss, Jürgen; Stanton, John F. Treatment of scalar-relativistic effects on nuclear magnetic shieldings using a spin-free exact-two-component approach. _J. Chem. Phys._ , **2013** , 139 (5), 054105. DOI: 10.1063/1.4816130. 

- [138] Peng, Daoling; Reiher, Markus. Local relativistic exact decoupling. _J. Chem. Phys._ , **2012** , 136 (24), 244108. DOI: 10.1063/1.4729788. 

- [139] Visscher, L.; Dyall, K. G. _Atom. Data Nucl. Data Tabl._ , **1997** , 67, 207. 

- [140] Barone, V.; Cossi, M. Quantum Calculation of Molecular Energies and Energy Gradients in Solution by a Conductor Solvent Model. _J. Phys. Chem. A_ , **1998** , 102, 1995–2001. DOI: 10.1021/jp9716997. 

- [141] Garcia-Ratés, M.; Neese, F. Effect of the Solute Cavity on the Solvation Energy and its Derivatives within the Framework of the Gaussian Charge Scheme. _J. Comput. Chem._ , **2020** , 41 (9), 922–939. DOI: 10.1002/jcc.26139. 

- [142] Marenich, Aleksandr V.; Cramer, Christopher J.; Truhlar, Donald G. Universal Solvation Model Based on Solute Electron Density and on a Continuum Model of the Solvent Defined by the Bulk Dielectric Constant and Atomic Surface Tensions. _J. Phys. Chem. B_ , **2009** , 113 (18), 6378–6396. DOI: 10.1021/jp810292n. 

- [143] Wittmann, Lukas; Garcia-Ratés, Miquel; Riplinger, Christoph. Analytical First Derivatives of the SCF Energy for the Conductor-like Polarizable Continuum Model with Non-Static Radii. J. Comput. Chem., **2025** . DOI: 10.1002/jcc.70099. 

- [144] Gerlach, Thomas; Müller, Simon; González de Castilla, Andrés; Smirnova, Irina. An Open Source COSMORS Implementation and Parameterization Supporting the Efficient Implementation of Multiple Segment Descriptors. _Fluid Phase Equil._ , **2022** , 560, 113472. 

- [145] Müller, Simon; Nevolianis, Thomas; Garcia-Ratés, Miquel; Riplinger, Christoph; Leonhard, Kai; Smirnova, Irina. Predicting solvation free energies for neutral molecules in any solvent with openCOSMO-RS. _Fluid Phase Equilibria_ , **2025** , 589, 114250. DOI: 10.1016/j.fluid.2024.114250. 

- [146] Klamt, Andreas. Conductor-like Screening Model for Real Solvents: A New Approach to the Quantitative Calculation of Solvation Phenomena. _J. Phys. Chem._ , **1995** , 99, 2224–2235. 

- [147] Klamt, Andreas; Volker, Jonas; Bürger, Thorsten; Lohrenz, John C. W. Refinement and Parametrization of COSMO-RS. _J. Phys. Chem. A_ , **1998** , 102, 5074–5085. 

- [148] Ehlert, Sebastian; Stahn, Marcel; Spicher, Sebastian; Grimme, Stefan. Robust and Efficient Implicit Solvation Model for Fast Semiempirical Methods. _J. Chem. Theory Comput._ , **2021** , 17 (7), 4250–4261. DOI: 10.1021/acs.jctc.1c00471. 

- [149] Cancès, E.; Maday, Y.; Stamm, B. Domain decomposition for implicit solvation models. _J. Chem. Phys_ , **2013** , 139, 054111. DOI: 10.1063/1.4816767. 

- [150] Stahn, M.; Ehlert, S.; Grimme, S. Extended Conductor-like Polarizable Continuum Solvation Model (CPCMX) for Semiempirical Methods. _J. Phys. Chem. A_ , **2023** , 127, 7036–7043. DOI: 10.1021/acs.jpca.3c04382. 

- [151] Wittmann, Lukas. MOIST: The Modular and Open-source Implicit Solvation Toolkit. Computer software, Zenodo, **2026** . DOI: 10.5281/zenodo.23473416. 

**Bibliography** 

- [152] Lange, Adrian W.; Herbert, John M. A smooth, nonsingular, and faithful discretization scheme for polarizable continuum models: The switching/Gaussian approach. _J. Chem. Phys._ , **2010** , 133 (24), 244111. DOI: 10.1063/1.3511297. 

- [153] Haynes, W. M.; Lide, D. R.; Bruno, T. J. _Handbook of Chemistry and Physics_ . CRC Press, 95th edition, **2014** . ISBN 978-1-4822-0868-9. 

- [154] Marenich, A. V.; Kelly, C. P.; Thompson, J. D.; Hawkins, G. D.; Chambers, C. C.; Giesen, D. J.; Winget, P.; Cramer, C. J.; Truhlar, D. G. Minnesota Solvation Database – version 2012. University of Minnesota, Minneapolis, **2012** . 

- [155] York, D. M.; Karplus, M. _J. Phys. Chem. A_ , **1999** , 103, 11060–11079. 

- [156] Pascual-Ahuir, J. L.; Silla, E. _J. Comput. Chem._ , **1990** , 11, 1047–1060. 

- [157] Pascual-Ahuir, J. L.; Silla, E.; Tunon, I. _J. Comput. Chem._ , **1991** , 12, 1077–1088. 

- [158] Pascual-Ahuir, J. L.; Silla, E.; Tunon, I. _J. Comput. Chem._ , **1994** , 15, 1127–1138. 

- [159] Bondi, A. _J. Phys. Chem._ , **1964** , 68, 441–451. 

- [160] Mantina, M.; Chamberlin, A. C.; Valero, R.; Cramer, C. J.; Truhlar, D. G. _J. Phys. Chem. A_ , **2009** , 113, 5806–5812. 

- [161] Klamt, A.; Eckert, F. COSMO-RS: a novel and efficient method for the a priori prediction of thermophysical data of liquids. _Fluid Phase Equil._ , **2000** , 172, 43–72. DOI: 10.1016/S0378-3812(00)00357-5. 

- [162] Truong, T. N.; Stefanovich, E. V. _Chem. Phys. Lett._ , **1995** , 240, 253–260. 

- [163] Pierotti, R. A. _Chem. Rev._ , **1976** , 76, 717. 

- [164] Claverie, P.; Daudey, J. P.; Langlet, J.; Pullman, B.; Plazzola, D.; Huron, M. J. Studies of solvent effects. 1. Discrete, continuum, and discrete –continuum models and their comparison for some simple cases: ammonium(1+) ion, methanol, and substituted ammonium(1+) ion. _J. Phys. Chem._ , **1978** , 82, 405–418. DOI: 10.1021/j100493a008. 

- [165] Pye, C. C.; Ziegler, T. _Theor. Chem. Acc._ , **1999** , 101, 396. 

- [166] Engelage, Elric.; Schulz, Nils; Flemming, Heinen; Huber, Stefan M.; Truhlar, Donald G.; Cramer, Christopher J. Refined SMD Parameters for Bromine and Iodine Accurately Model Halogen-Bonding Interactions in Solution. _Chem. Eur. J._ , **2018** , 24, 15983. 

- [167] Plett, Christoph; Stahn, Marcel; Bursch, Markus; Mewes, Jan-Michael; Grimme, Stefan. Improving Quantum Chemical Solvation Models by Dynamic Radii Adjustment for Continuum Solvation Method (DRACO). _J. Phys. Chem. Lett._ , **2024** , 15, 2462. 

- [168] Caldeweyher, Eike; Ehlert, Sebastian; Hansen, Andreas; Neugebauer, Hagen; Spicher, Sebastian; Bannwarth, Christoph; Grimme, Stefan. A Generally Applicable Atomic-Charge Dependent London Dispersion Correction. _J. Chem. Phys._ , **2019** , 150 (15), 154122. DOI: 10.1063/1.5090222. 

- [169] Müller, Marcel; Hansen, Andreas; Grimme, Stefan. An atom-in-molecule adaptive polarized valence single-ζ atomic orbital basis for electronic structure calculations. _J. Chem. Phys._ , **2023** , 159, 164108. 

- [170] Bannwarth, Christoph; Ehlert, Sebastian; Grimme, Stefan. GFN2-xTB—An Accurate and Broadly Parametrized Self-Consistent Tight-Binding Quantum Chemical Method with Multipole Electrostatics and Density-Dependent Dispersion Contributions. _J. Chem. Theory Comput._ , **2019** , 15 (3), 1652–1671. DOI: 10.1021/acs.jctc.8b01176. 

- [171] Perdew, J. P.; Wang, Y. _Phys. Rev. B_ , **1992** , 45, 13244. 

- [172] Cammi, R. Quantum cluster theory for the polarizable continuum model. I. The CCSD level with analytical first and second derivatives. _J. Chem. Phys_ , **2009** , 131, 164104. DOI: 10.1063/1.3245400. 

- [173] Caricato, M. CCSD-PCM: Improving upon the reference reaction field approximation at no cost. _J. Chem. Phys_ , **2011** , 135, 074113. DOI: 10.1063/1.3624373. 

- [174] Garcia-Ratés, M.; Becker, U.; Neese, F. Implicit Solvation in Domain Based Pair Natural Orbital Coupled Cluster (DLPNO-CCSD) Theory. _J. Comput. Chem._ , **2021** , 42 (27), 1959–1973. DOI: 10.1002/jcc.26726. 

**Bibliography** 

- [175] Wittmann, Lukas; Pausch, Amber. A Smooth and Fully Differentiable Molecular Cavity Based on Discretization via Reference-Onto-Surface Projection. ChemRxiv, **2026** . DOI: 10.26434/chemrxiv.15003893/v2. 

- [176] Cossi, M.; Rega, N.; Scalmani, G.; Barone, V. Energies, structures, and electronic properties of molecules in solution with the C-PCM solvation model. _J. Comput. Chem._ , **2003** , 24, 669–681. DOI: 10.1002/jcc.10189. 

- [177] Wittmann, Lukas; Selzer, Christian Erik; Grimme, Stefan. A diverse and chemically relevant solvation model benchmark set with flexible molecules and conformer ensembles. _Chem. Sci._ , **2025** , 16 (48), 22976–22995. DOI: 10.1039/d5sc06406f. 

- [178] Wittmann, Lukas. From Density to Boundary and Back: A Fully Differentiable, Self-Consistent Isodensity Cavity. _J. Chem. Theory Comput._ , **2026** . DOI: 10.1021/acs.jctc.6c01905. 

- [179] Klamt, A.; Diedenhofen, M. A refined cavity construction algorithm for the conductor-like screening model. _J. Comput. Chem._ , **2018** , 39, 1648–1655. DOI: 10.1002/jcc.25342. 

- [180] Cancès, E.; Mennucci, B.; Tomasi, J. A new integral equation formalism for the polarizable continuum model: Theoretical background and applications to isotropic and anisotropic dielectrics. _J. Chem. Phys._ , **1997** , 107, 3032–3041. DOI: 10.1063/1.474659. 

- [181] Mennucci, B.; Cancès, E.; Tomasi, J. Evaluation of Solvent Effects in Isotropic and Anisotropic Dielectrics and in Ionic Solutions with a Unified Integral Equation Method: Theoretical Bases, Computational Implementation, and Numerical Applications. _J. Phys. Chem. B_ , **1997** , 101 (49), 10506–10517. DOI: 10.1021/jp971959k. 

- [182] Klamt, Andreas; Schüürmann, Godehard. COSMO: A New Approach to Dielectric Screening in Solvents with Explicit Expressions for the Screening Energy and Its Gradient. _J. Chem. Soc., Perkin Trans. 2_ , **1993** , 1993 (5), 799–805. DOI: 10.1039/P29930000799. 

- [183] Chipman, D. M. Reaction field treatment of charge penetration. _J. Chem. Phys._ , **2000** , 112, 5558–5565. DOI: 10.1063/1.481133. 

- [184] Lange, A. W.; Herbert, J. M. Symmetric versus asymmetric discretization of the integral equations in polarizable continuum solvation models. _Chem. Phys. Lett._ , **2011** , 509 (1–3), 77–87. DOI: 10.1016/j.cplett.2011.04.092. 

- [185] Juffer, A. H.; Botta, E. F. F.; van Keulen, B. A. M.; van der Ploeg, A.; Berendsen, H. J. C. The electric potential of a macromolecule in a solvent: A fundamental approach. _J. Comput. Phys._ , **1991** , 97, 144–171. DOI: 10.1016/0021-9991(91)90043-K. 

- [186] Cancès, E.; Mennucci, B. New applications of integral equations methods for solvation continuum models: ionic solutions and liquid crystals. _J. Math. Chem._ , **1998** , 23 (3–4), 309–326. DOI: 10.1023/A:1019133611148. 

- [187] Bardhan, J. P.; Knepley, M. G. Communication: Modeling charge-sign asymmetric solvation free energies with nonlinear boundary conditions. _J. Chem. Phys._ , **2014** , 141 (13), 131103. DOI: 10.1063/1.4897324. 

- [188] Molavi Tabrizi, A.; Goossens, S.; Mehdizadeh Rahimi, A.; Knepley, M.; Bardhan, J. P. Predicting solvation free energies and thermodynamics in polar solvents and mixtures using a solvation-layer interface condition. _J. Chem. Phys._ , **2017** , 146, 094103. DOI: 10.1063/1.4977037. 

- [189] Hildebrandt, A.; Blossey, R.; Rjasanow, S.; Kohlbacher, O.; Lenhof, H.-P. Novel Formulation of Nonlocal Electrostatics. _Phys. Rev. Lett._ , **2004** , 93, 108104. DOI: 10.1103/PhysRevLett.93.108104. 

- [190] Hildebrandt, A.; Blossey, R.; Rjasanow, S.; Kohlbacher, O.; Lenhof, H.-P. Electrostatic potentials of proteins in water: a structured continuum approach. _Bioinformatics_ , **2007** , 23 (2), e99–e103. DOI: 10.1093/bioinformatics/btl312. 

- [191] Kemmer, T.; Rjasanow, S.; Hildebrandt, A. NESSie.jl – Efficient and intuitive finite element and boundary element methods for nonlocal protein electrostatics in the Julia language. _J. Comput. Sci._ , **2018** , 28, 193–203. DOI: 10.1016/j.jocs.2018.08.008. 

- [192] Miertuš, S.; Scrocco, E.; Tomasi, J. Electrostatic interaction of a solute with a continuum. A direct utilization of ab initio molecular potentials for the prevision of solvent effects. _Chem. Phys._ , **1981** , 55, 117–129. DOI: 10.1016/0301-0104(81)85090-2. 

- [193] Spooner, J.; Yanciw, B.; Wiebe, B.; Weinberg, N. Reaction Profiles and Energy Surfaces of Compressed Species. _J. Phys. Chem. A_ , **2014** , 118 (4), 765–777. DOI: 10.1021/jp410496t. 

**Bibliography** 

- [194] Zeller, F.; Pracht, P.; Neudecker, T. Using Conformational Sampling to Model Spectral and Structural Changes of Molecules at Elevated Pressures. _J. Phys. Chem. A_ , **2025** , 129 (8), 2108–2116. DOI: 10.1021/acs.jpca.4c08065. 

- [195] Scheurer, M.; Dreuw, A.; Epifanovsky, E.; Head-Gordon, M.; Stauch, T. Modeling Molecules under Pressure with Gaussian Potentials. _J. Chem. Theory Comput._ , **2021** , 17 (1), 583–597. DOI: 10.1021/acs.jctc.0c01212. 

- [196] Pausch, Amber; Zeller, F.; Neudecker, T. An Integral-Direct GOSTSHYP Algorithm for the Computation of High Pressure Effects on Molecular and Electronic Structure. _J. Chem. Theory Comput._ , **2025** , 21 (2), 747–761. DOI: 10.1021/acs.jctc.4c01502. 

- [197] Gorecki, J.; Byers Brown, W. On the Ground State of the Hydrogen Molecule–Ion H₂⁺ Enclosed in Hard and Soft Spherical Boxes. _J. Chem. Phys._ , **1988** , 89 (4), 2138–2148. DOI: 10.1063/1.455058. 

- [198] Zeller, F.; Berquist, E.; Epifanovsky, E.; Neudecker, T. An Efficient Implementation of the GOSTSHYP Pressure Model by Applying Shell-Bounding Gaussian 1-Electron-3-Center Integral Screening. _J. Chem. Phys._ , **2022** , 157 (18), 184802. DOI: 10.1063/5.0124067. 

- [199] Stauch, T.; Chakraborty, R.; Head-Gordon, M. Quantum Chemical Modeling of Pressure-Induced Spin Crossover in Octahedral Metal-Ligand Complexes. _ChemPhysChem_ , **2019** , 20 (21), 2742–2747. DOI: 10.1002/cphc.201900853. 

- [200] Almlöf, J. Faegri, K.; Korsell, K. Principles for a direct SCF approach to LICAO-MO ab-initio calculations. _J. Comput. Chem._ , **1982** , 3, 385. DOI: 10.1002/jcc.540030314. 

- [201] Almlöf, J.; Taylor, P. R. Computational Aspects of Direct SCF and MCSCF Methods. In Dykstra, C. E., editor, _Advanced Theories and Computational Approaches to the Electronic Structure of Molecules_ , pages 107. Springer, **1984** . DOI: 10.1007/97S-94-009-6451-S. 

- [202] Almlöf, J. Direct Methods in Electronic Structure Theory. In Yarkony, D. R., editor, _Modern Electronic Structure Theory_ , pages 110. World Scientific, **1995** . DOI: 10.1142/1957. 

- [203] Häser, M.; Ahlrichs, R. _J. Comput. Chem._ , **1989** , 10, 104. 

- [204] Greengard, L; Rokhlin, V. A fast algorithm for particle simulations. _J. Comput. Phys._ , **1987** , 73 (2), 325–348. DOI: 10.1016/0021-9991(87)90140-9. 

- [205] Colinet, Pauline; Neese, Frank; Helmich-Paris, Benjamin. Improving the Efficiency of Electrostatic Embedding Using the Fast Multipole Method. _J. Comput. Chem._ , **2025** , 46 (1), e27532. DOI: 10.1002/jcc.27532. 

- [206] White, Christopher A.; Johnson, Benny G.; Gill, Peter M.W.; Head-Gordon, Martin. The continuous fast multipole method. _Chem. Phys. Lett._ , **1994** , 230 (1), 8–16. DOI: 10.1016/0009-2614(94)01128-1. 

- [207] Neese, Frank; Colinet, Pauline; DeSouza, Bernardo; Helmich-Paris, Benjamin; Wennmohs, Frank; Becker, Ute. The “Bubblepole” (BUPO) Method for Linear-Scaling Coulomb Matrix Construction with or without Density Fitting. _J. Phys. Chem. A_ , **2025** , 129 (10), 2618–2637. DOI: 10.1021/acs.jpca.4c07415. 

- [208] Seeger, R.; Pople, J. A. _J. Chem. Phys._ , **1977** , 66, 3045. 

- [209] Bauernschmitt, R.; Ahlrichs, R. Stability analysis for solutions of the closed shell Kohn–Sham equation. _J. Chem. Phys._ , **1996** , 104, 9047. DOI: 10.1063/1.471637. 

- [210] Shaik, Sason; Ramanan, Rajeev; Danovich, David; Mandal, Debasish. Structure and reactivity/selectivity control by oriented-external electric fields. _Chem. Soc. Rev._ , **2018** , 47, 5125–5145. DOI: 10.1039/C8CS00354H. 

- [211] Mulliken, R. S. Report on Notation for the Spectra of Polyatomic Molecules. _J. Chem. Phys._ , **1955** , 23 (11), 1997–2011. DOI: 10.1063/1.1740655. 

- [212] Schutte, C. J. H.; Bertie, J. E.; Bunker, P. R.; Hougen, J. T.; Mills, I. M.; Watson, J. K. G.; Winnewisser, B. P. Notations and conventions in molecular spectroscopy: Part 2. Symmetry notation (IUPAC Recommendations 1997). _Pure & Appl. Chem._ , **1997** , 69 (8), 1641–1649. DOI: 10.1351/pac199769081641. 

- [213] Amos, A. T.; Hall, G. G. Single determinant wave functions. _Proc. R. Soc. Ser. A._ , **1961** , 263, 483. DOI: 10.1098/rspa.1961.0175. 

- [214] King, Harry F.; Stanton, Richard E.; Kim, Hojing; Wyatt, Robert E.; Parr, Robert G. Corresponding Orbitals and the Nonorthogonality Problem in Molecular Quantum Mechanics. _J. Chem. Phys._ , **1967** , 47, 1936–1941. DOI: 10.1063/1.1712221. 

**Bibliography** 

- [215] Szabo, A.; Ostlund, N. S. _Modern Quantum Chemistry: Introduction to Advanced Electronic Structure Theory_ . Dover Publications, **1989** . ISBN 978-0-486-69186-2. 

- [216] Dewar, M. J. S.; Hashmall, J. A.; Venier, C. G. _J. Am. Chem. Soc._ , **1968** , 90, 1953. 

- [217] McWeeny, R. SCF Theory for Excited States. I. _Mol. Phys._ , **1974** , 28 (5), 1273–1282. DOI: 10.1080/00268977400102581. 

- [218] Brobowicz, F. W.; Goddard, W. A. In III, H. F. Schaefer, editor, _Methods of Electronic Structure Theory_ , pages 79. Plenum Press, **1977** . 

- [219] Carbo, R.; Riera, J. M. _A General SCF Theory. Lecture Notes in Chemistry_ . Springer Verlag, **1978** . 

- [220] Binkley, J. S.; Pople, J. A.; Dobosh, P. A. The calculation of spin-restricted single-determinant wavefunctions. _Mol. Phys._ , **1974** , 28, 1423. DOI: 10.1080/00268977400102701. 

- [221] Edwards, W. D.; Zerner, M. C. _Theor. Chim. Acta_ , **1987** , 72, 347. 

- [222] Muller, R. P.; Langlois, J. M.; Ringnalda, M. N.; Friesner, R. A.; Goddard, W. A. A Generalized Direct Inversion in the Iterative Subspace Approach for Generalized Valence Bond Wavefunctions. _J. Chem. Phys._ , **1994** , 100, 1226–1239. DOI: 10.1063/1.466639. 

- [223] Kollmar, Christian. The role of energy denominators in self‐consistent field (SCF) calculations for open shell systems. _J. Chem. Phys._ , **1996** , 105 (18), 8204–8212. DOI: 10.1063/1.472674. 

- [224] Kollmar, Christian. Convergence optimization of restricted open‐shell self‐consistent field calculations. _Int. J. Quant. Chem._ , **1997** , 62 (6), 617–637. DOI: 10.1002/(SICI)1097-461X(1997)62:6<617::AIDQUA2>3.0.CO;2-K. 

- [225] Bofill, J. M.; Bono, H.; Rubio, J. Analysis of the convergence of the general coupling operator method for one-configuration-type wave functions. _J. Comput. Chem._ , **1998** , 19, 368. DOI: 10.1002/(SICI)1096987X(199802)19:3<368::AID-JCC10>3.0.CO;2-E. 

- [226] Stavrev, K. K.; Zerner, M. C. Spin-averaged Hartree–Fock procedure for spectroscopic calculations: The absorption spectrum of Mn2+ in ZnS crystals. _Int. J. Quant. Chem._ , **1997** , 65 (5), 877–884. DOI: 10.1002/(SICI)1097-461X(1997)65:5<877::AID-QUA51>3.0.CO;2-T. 

- [227] Zerner, M. C. _Int. J. Quant. Chem._ , **1989** , 35, 567. 

- [228] Leyser da Costa Gouveia, Tiago; Maganas, Dimitrios; Neese, Frank. Restricted Open-Shell Hartree–Fock Method for a General Configuration State Function Featuring Arbitrarily Complex Spin-Couplings. _J. Phys. Chem. A_ , **2024** , 128 (25), 5041–5053. PMID: 38886177. DOI: 10.1021/acs.jpca.4c00688. 

- [229] Hartree, D. R. The Wave Mechanics of an Atom with a Non-Coulomb Central Field. Part I. Theory and Methods. _Proc. Cambridge Phil. Soc._ , **1928** , 24, 89–110. DOI: 10.1017/S0305004100011919. 

- [230] Slater, J. C. The Theory of Complex Spectra. _Phys. Rev._ , **1929** , 34, 1293–1322. DOI: 10.1103/PhysRev.34.1293. 

- [231] Fock, V. Näherungsmethode zur Lösung des quantenmechanischen Mehrkörperproblems. _Z. Phys._ , **1930** , 61, 126–148. DOI: 10.1007/BF01340294. 

- [232] Perdew, John P.; Schmidt, Karla. Jacob’s ladder of density functional approximations for the exchangecorrelation energy. _AIP Conf. Proc._ , **2001** , 577 (1), 1–20. DOI: 10.1063/1.1390175. 

- [233] Vosko, S. H.; Wilk, L.; Nusair, M. _Can. J. Phys._ , **1980** , 58, 1200. 

- [234] Becke, A. D. Density-functional exchange-energy approximation with correct asymptotic behavior. _Phys. Rev. A_ , **1988** , 38, 3098. DOI: 10.1103/PhysRevA.38.3098. 

- [235] Perdew, J. P. _Phys. Rev. B_ , **1986** , 33, 8822. 

- [236] Miehlich, Burkhard; Savin, Andreas; Stoll, Hermann; Preuss, Heinzwerner. Results obtained with the correlation energy density functionals of becke and Lee, Yang and Parr. _Chem. Phys. Lett_ , **1989** , 157 (3), 200–206. DOI: 10.1016/0009-2614(89)87234-3. 

- [237] Handy, Nicholas C.; Cohen, Aron J. Left-right correlation energy. _Mol. Phys._ , **2001** , 99 (5), 403–412. DOI: 10.1080/00268970010018431. 

- [238] Gill, P. M. W. _Mol. Phys._ , **1996** , 89, 433. DOI: 10.1080/002689796173813. 

**Bibliography** 

- [239] Xu, Xin; Goddard, III, William A. _Proc. Nat. Acad. Sci._ , **2004** , 101, 2673. 

- [240] Germany), W. E. Heraeus Seminar (75th 1991 Gaussig. _Electronic structure of solids ’91: proceedings of the 75. WE-Heraeus-Seminar and 21st Annual International Symposium on Electronic Structure of Solids held in Gaussig (Germany), March 11-15, 1991_ . Akademie Verlag, Berlin, 1st ed. edition, **1991** . ISBN 978-3-05501504-5. Open Library ID: OL1778449M. 

- [241] Adamo, C.; Barone, V. Exchange functionals with improved long-range behavior and adiabatic connection methods without adjustable parameters: The mPW and mPW1PW models. _J. Chem. Phys._ , **1998** , 108, 664. DOI: 10.1063/1.475428. 

- [242] Perdew, J. P.; Burke, K.; Ernzerhof, M. _Phys. Rev. Lett._ , **1996** , 77, 3865. 

- [243] Hammer, B.; Hansen, L. B.; Nørskov, J. K. _Phys. Rev. B_ , **1999** , 59, 7413. 

- [244] Zhang, Y.; Yang, W. _Phys. Rev. Lett._ , **1998** , 80, 890. 

- [245] Murray, Éamonn D.; Lee, Kyuho; Langreth, David C. Investigation of Exchange Energy Density Functional Accuracy for Interacting Molecules. _J. Chem. Theory Comput._ , **2009** , 5 (10), 2754–2762. DOI: 10.1021/ct900365q. 

- [246] Brandenburg, Jan Gerit; Bannwarth, Christoph; Hansen, Andreas; Grimme, Stefan. B97-3c: A Revised Low-Cost Variant of the B97-D Density Functional Method. _J. Chem. Phys._ , **2018** , 148 (6), 064104. DOI: 10.1063/1.5012601. 

- [247] Mardirossian, Narbe; Head-Gordon, Martin. Mapping the genome of meta-generalized gradient approximation density functionals: The search for B97M-V. _J. Chem. Phys._ , **2015** , 142, 074111. DOI: 10.1063/1.4907719. 

- [248] Najibi, A.; Goerigk, L. _J. Chem. Theory Comput._ , **2018** , 14, 5725. 

- [249] Najibi, A.; Goerigk, L. DFT-D4 Counterparts of Leading Meta-Generalized-Gradient Approximation and Hybrid Density Functionals for Energetics and Geometries. _J. Comput. Chem._ , **2020** , 41, 2562–2572. DOI: 10.1002/jcc.26411. 

- [250] Sun, Jianwei; Ruzsinszky, Adrienn; Perdew, John P. Strongly Constrained and Appropriately Normed Semilocal Density Functional. _Phys. Rev. Lett._ , **2015** , 115 (3), 036402. DOI: 10.1103/PhysRevLett.115.036402. 

- [251] Bartók, Albert P; Yates, Jonathan R. Regularized SCAN Functional. _J. Chem. Phys._ , **2019** , 150 (16), 161101. DOI: 10.1063/1.5094646. 

- [252] Furness, James W; Kaplan, Aaron D; Ning, Jinliang; Perdew, John P; Sun, Jianwei. Accurate and Numerically Efficient r²SCAN Meta-Generalized Gradient Approximation. _J. Phys. Chem. Lett._ , **2020** , 11 (19), 8208–8215. DOI: 10.1021/acs.jpclett.0c02405. 

- [253] Luise, Giulia; Huang, Chin-Wei; Vogels, Thijs; Kooi, Derk P.; Ehlert, Sebastian; Lanius, Stephanie; Giesbertz, Klaas J. H.; Karton, Amir; Gunceler, Deniz; Battaglia, Stefano; Simm, Gregor N. C.; Bernát Szabó, P.; Stanley, Megan; Bruinsma, Wessel P.; Huang, Lin; Wei, Xinran; Garrido Torres, José; Katbashev, Abylay; Chavez Zavaleta, Rodrigo; Máté, Bálint; Kaba, Sékou-Oumar; Sordillo, Roberto; Chen, Yingrong; WilliamsYoung, David B.; Bishop, Christopher M.; Hermann, Jan; van den Berg, Rianne; Gori-Giorgi, Paola. Accurate and Scalable Exchange-Correlation with Deep Learning. **2026** . URL: https://arxiv.org/abs/2506.14665, arXiv:2506.14665. 

- [254] Zhao, Yan; Truhlar, Donald G. A new local density functional for main-group thermochemistry, transition metal bonding, thermochemical kinetics, and noncovalent interactions. _J. Chem. Phys._ , **2006** , 125 (19), 194101. DOI: 10.1063/1.2370993. 

- [255] Staroverov, V. N.; Scuseria, G. E.; Tao, J.; Perdew, J. P. _J. Chem. Phys._ , **2003** , 119, 12129. 

- [256] Perdew, John P.; Ruzsinszky, Adrienn; Csonka, Gábor I.; Constantin, Lucian A.; Sun, Jianwei. Workhorse Semilocal Density Functional for Condensed Matter Physics and Quantum Chemistry. _Phys. Rev. Lett._ , **2009** , 103, 026403. DOI: 10.1103/PhysRevLett.103.026403. 

- [257] Perdew, John P.; Ruzsinszky, Adrienn; Csonka, Gábor I.; Constantin, Lucian A.; Sun, Jianwei. Erratum: Workhorse Semilocal Density Functional for Condensed Matter Physics and Quantum Chemistry [Phys. Rev. Lett. 103, 026403 (2009)]. _Phys. Rev. Lett._ , **2011** , 106, 179902. DOI: 10.1103/PhysRevLett.106.179902. 

**Bibliography** 

- [258] Grimme, Stefan; Hansen, Andreas; Ehlert, Sebastian; Mewes, Jan-Michael. r2SCAN-3c: A “Swiss Army Knife” Composite Electronic-Structure Method. _J. Chem. Phys._ , **2021** , 154 (6), 064103. DOI: 10.1063/5.0040021. 

- [259] Perdew, J. P.; Zunger, Alex. Self-interaction correction to density-functional approximations for many-electron systems. _Phys. Rev. B_ , **1981** , 23, 5048–5079. DOI: 10.1103/PhysRevB.23.5048. 

- [260] Ahlrichs, R.; Bär, M.; Baron, H. P.; Bauernschmitt, R.; Böcker, S.; Ehrig, M.; Eichkorn, K.; Elliott, S.; Furche, F.; Haase, F.; Häser, M.; Horn, H.; Huber, C.; Huniar, U.; Kattanek, M.; Kölmel, C.; Kollwitz, M.; May, K.; Ochsenfeld, C.; Öhm, H.; Schäfer, A.; Schneider, U.; Treutler, O.; von Arnim, M.; Weigend, F.; Weis, P.; Weiss, H. _TurboMole - Program System for Ab Initio Electronic Structure Calculations, Version 5.2._ Universität Karlsruhe, Karlsruhe, Germany, **2000** . 

- [261] Ahlrichs, R. In Schleyer, P. v. R., editor, _Encyclopedia of Computational Chemistry_ , pages 3123. John Wiley and Sons, **1998** . DOI: 10.1002/0470845015. 

- [262] Ahlrichs, R.; Bär, M.; Häser, M.; Horn, H.; Kölmel, C. Electronic structure calculations on workstation computers: The program system turbomole. _Chem. Phys. Lett._ , **1989** , 162, 165. DOI: 10.1016/00092614(89)85118-8. 

- [263] Frisch, M. J.; Trucks, G. W.; Schlegel, H. B.; Scuseria, G. E.; Robb, M. A.; Cheeseman, J. R.; Zakrzewski, V. G.; Montgomery, Jr., J. A.; Stratmann, R. E.; Burant, J. C.; Dapprich, S.; Millam, J. M.; Daniels, A. D.; Kudin, K. N.; Strain, M. C.; Farkas, O.; Tomasi, J.; Barone, V.; Cossi, M.; Cammi, R.; Mennucci, B.; Pomelli, C.; Adamo, C.; Clifford, S.; Ochterski, J.; Petersson, G. A.; Ayala, P. Y.; Cui, Q.; Morokuma, K.; Malick, D. K.; Rabuck, A. D.; Raghavachari, K.; Foresman, J. B.; Cioslowski, J.; Ortiz, J. V.; Baboul, A. G.; Stefanov, B. B.; Liu, G.; Liashenko, A.; Piskorz, P.; Komaromi, I.; Gomperts, R.; Martin, R. L.; Fox, D. J.; Keith, T.; Al-Laham, M. A.; Peng, C. Y.; Nanayakkara, A.; Challacombe, M.; Gill, P. M. W.; Johnson, B.; Chen, W.; Wong, M. W.; Andres, J. L.; Gonzalez, C.; Head-Gordon, M.; Replogle, E. S.; Pople, J. A. _Gaussian 98, Revision A.8_ . Gaussian, Inc., Pittsburgh PA, **1998** . 

- [264] Lee, C.; Yang, W.; Parr, R. G. Development of the Colle-Salvetti correlation-energy formula into a functional of the electron density. _Phys. Rev. B_ , **1988** , 37 (2), 785–789. DOI: 10.1103/PhysRevB.37.785. 

- [265] Becke, A. D. A new mixing of Hartree-Fock and local density-functional theories. _J. Chem. Phys._ , **1993** , 98, 1372. DOI: 10.1063/1.464304. 

- [266] Becke, A. D. Density-functional thermochemistry. III. The role of exact exchange. _J. Chem. Phys._ , **1993** , 98, 5648. DOI: 10.1063/1.464913. 

- [267] Adamo, C.; Barone, V. Toward Reliable Density Functional Methods without Adjustable Parameters: The PBE0 Model. _J. Chem. Phys._ , **1999** , 110, 6158. DOI: 10.1063/1.478522. 

- [268] Stephens, P. J.; Devlin, F. J.; Chabalowski, C. F.; Frisch, M. J. Ab Initio Calculation of Vibrational Absorption and Circular Dichroism Spectra Using Density Functional Force Fields. _J. Phys. Chem._ , **1994** , 98, 11623. DOI: 10.1021/j100096a001. 

- [269] Ernzerhof, M. In Joubert, D. P., editor, _Density Functionals: Theory and Applications_ . Springer Verlag, **1998** . 

- [270] Becke, A. D. Density-functional thermochemistry. V. Systematic optimization of exchange-correlation functionals. _J. Chem. Phys._ , **1997** , 107, 8554. DOI: 10.1063/1.475007. 

- [271] Adamo, C.; Barone, V. Toward reliable adiabatic connection models free from adjustable parameters. _Chem. Phys. Lett_ , **1997** , 274 (1), 242–250. DOI: 10.1016/S0009-2614(97)00651-9. 

- [272] aron J. Cohen; Handy, Nicholas C. Dynamic correlation. _Mol. Phys._ , **2001** , 99 (7), 607–615. DOI: 10.1080/00268970010023435. 

- [273] Goerigk, Lars; Grimme, Stefan. A thorough benchmark of density functional methods for general main group thermochemistry, kinetics, and noncovalent interactions. _Phys. Chem. Chem. Phys._ , **2011** , 13, 6670–6688. DOI: 10.1039/C0CP02984J. 

- [274] Zhao, Yan; Truhlar, Donald G. The M06 suite of density functionals for main group thermochemistry, thermochemical kinetics, noncovalent interactions, excited states, and transition elements: two new functionals and systematic testing of four M06-class functionals and 12 other functionals. _Theor. Chem. Acc._ , **2008** , 120 (1-3), 215–241. DOI: 10.1007/s00214-007-0310-x. 

- [275] Zhao, Y.; Truhlar, D. G. _J. Phys. Chem. A_ , **2005** , 109, 5656–5667. 

**Bibliography** 

- [276] Grimme, Stefan. Accurate Calculation of the Heats of Formation for Large Main Group Compounds with Spin-Component Scaled MP2 Methods. _J. Phys. Chem. A_ , **2005** , 109 (13), 3067–3077. DOI: 10.1021/jp050036j. 

- [277] Bursch, Markus; Neugebauer, Hagen; Ehlert, Sebastian; Grimme, Stefan. Dispersion corrected r²SCAN based global hybrid functionals: r²SCANh, r²SCAN0, and r²SCAN50. _J. Chem. Phys._ , **2022** , 156 (13), 134105. DOI: 10.1063/5.0086040. 

- [278] Grimme, S.; Brandenburg, J. G.; Bannwarth, C.; Hansen, A. Consistent structures and interactions by density functional theory with small atomic orbital basis sets. _J. Chem. Phys._ , **2015** , 143, 054107. DOI: 10.1063/1.4927476. 

- [279] Pracht, Philipp; Grant, David F.; Grimme, Stefan. Comprehensive Assessment of GFN Tight-Binding and Composite Density Functional Theory Methods for Calculating Gas-Phase Infrared Spectra. _J. Chem. Theory Comput._ , **2020** , 16 (11), 7044–7060. DOI: 10.1021/acs.jctc.0c00877. 

- [280] Iikura, H.; Tsuneda, T.; Yanai, T.; Hirao, K. A long-range correction scheme for generalized-gradientapproximation exchange functionals. _J. Chem. Phys._ , **2001** , 115, 3540–3544. DOI: 10.1063/1.1383587. 

- [281] Yanai, T.; Tew, D. P.; Handy, N. C. _Chem. Phys. Lett._ , **2004** , 393, 51–57. 

- [282] Chai, J.-D.; Head-Gordon, M. _J. Chem. Phys._ , **2008** , 128, 084106. 

- [283] Mardirossian, Narbe; Head-Gordon, Martin. ωB97X-V: A 10-parameter, range-separated hybrid, generalized gradient approximation density functional with nonlocal correlation, designed by a survival-of-the-fittest strategy. _Phys. Chem. Chem. Phys._ , **2014** , 16 (21), 9904–9924. DOI: 10.1039/C3CP54374A. 

- [284] Lin, Y.-S.; Li, G.-D.; Mao, S.-P.; Chai, J.-D. Long-Range Corrected Hybrid Density Functionals with Improved Dispersion Corrections. _J. Chem. Theory Comput._ , **2013** , 9, 263–272. DOI: 10.1021/ct300715s. 

- [285] Tawada, Y.; Tsuneda, T.; Yanagisawa, S.; Yanai, T.; Hirao, K. _J. Chem. Phys._ , **2004** , 120, 8425–8433. 

- [286] Liang, Jiashu; Head-Gordon, Martin. Reaching for the performance limit of hybrid density functional theory for molecular chemistry. **2026** . URL: https://arxiv.org/abs/2603.23466, arXiv:2603.23466. 

- [287] Mardirossian, Narbe; Head-Gordon, Martin. ωB97M-V: A combinatorially optimized, range-separated hybrid, meta-GGA density functional with VV10 nonlocal correlation. _J. Chem. Phys._ , **2016** , 144, 214110. DOI: 10.1063/1.4952647. 

- [288] Wittmann, Lukas; Neugebauer, Hagen; Grimme, Stefan; Bursch, Markus. Dispersion-corrected r²SCAN based double-hybrid functionals. _J. Chem. Phys._ , **2023** , 159 (22), 224103. DOI: 10.1063/5.0174988. 

- [289] Grimme, S. _J. Chem. Phys._ , **2006** , 124, 034108. 

- [290] Goerigk, L.; Grimme, S. _J. Chem. Theory Comput._ , **2011** , 7, 291–309. 

- [291] Kozuch, Sebastian; Gruzman, David; Martin, Jan M. L. DSD-BLYP: A General Purpose Double Hybrid Density Functional Including Spin Component Scaling and Dispersion Correction. _J. Phys. Chem. C_ , **2010** , 114 (48), 20801–20808. DOI: 10.1021/jp1070852. 

- [292] Kozuch, Sebastian; Martin, Jan M. L. DSD-PBEP86: In Search of the Best Double-Hybrid DFT with SpinComponent Scaled MP2 and Dispersion Corrections. _Phys. Chem. Chem. Phys._ , **2011** , 13 (45), 20104–20107. DOI: 10.1039/C1CP22592H. 

- [293] Kozuch, Sebastian; Martin, Jan M. L. Spin-component-scaled Double Hybrids: An Extensive Search for the Best Fifth-rung Functionals Blending DFT and Perturbation Theory. _J. Comput. Chem._ , **2013** , 34 (27), 2327– 2344. DOI: 10.1002/jcc.23391. 

- [294] Santra, Golokesh; Cho, Minsik; Martin, Jan M. L. Exploring Avenues beyond Revised DSD Functionals: I. Range Separation, with xDSD as a Special Case. _J. Phys. Chem. A_ , **2021** , 125 (21), 4614–4627. DOI: 10.1021/acs.jpca.1c01294. 

- [295] Zhang, Ying; Xu, Xin; Goddard, William A. Doubly hybrid density functional for accurate descriptions of nonbond interactions, thermochemistry, and thermochemical kinetics. _Proc. Natl. Acad. Sci. USA_ , **2009** , 106 (13), 4963–4968. DOI: 10.1073/pnas.0901093106. 

**Bibliography** 

- [296] Mardirossian, Narbe; Head-Gordon, Martin. Survival of the most transferable at the top of Jacob’s ladder: Defining and testing the ωB97M(2) double hybrid density functional. _J. Chem. Phys._ , **2018** , 148 (24), 241736. DOI: 10.1063/1.5025226. 

- [297] Neugebauer, Hagen; Pinski, Peter; Grimme, Stefan; Neese, Frank; Bursch, Markus. Assessment of DLPNOMP2 Approximations in Double-Hybrid DFT. _J. Chem. Theory Comput._ , **2023** , 19 (21), 7695–7703. DOI: 10.1021/acs.jctc.3c00896. 

- [298] Neese, F.; Schwabe, T.; Grimme, S. _J. Chem. Phys._ , **2007** , 126, 124115. 

- [299] Najibi, A.; Casanova-Páez, M.; Goerigk, L. Analysis of Recent BLYP- and PBE-Based Range-Separated Double-Hybrid Density Functional Approximations for Main-Group Thermochemistry, Kinetics, and Noncovalent Interactions. _J. Phys. Chem. A_ , **2021** , 125, 4026–4035. 

- [300] Schwabe, T.; Grimme, S. _Phys. Chem. Chem. Phys._ , **2006** , 8, 4398. 

- [301] Karton, A.; Tarnopolsky, A; Lamère, J.-F.; Schatz, G. C.; Martin, J. M. L. Highly Accurate First-Principles Benchmark Data Sets for the Parametrization and Validation of Density Functional and Other Approximate Methods. Derivation of a Robust, Generally Applicable, Double-Hybrid Functional for Thermochemistry and Thermochemical Kinetics. _J. Phys. Chem. A_ , **2008** , 112, 12868. DOI: 10.1021/jp801805p. 

- [302] Tarnopolsky, Alex; Karton, Amir; Sertchook, Rotem; Vuzman, Dana; Martin, Jan M L. Double-Hybrid Functionals for Thermochemical Kinetics. _J. Phys. Chem. A_ , **2008** , 112 (1), 3–8. DOI: 10.1021/jp710179r. 

- [303] Yu, Feng. Double-Hybrid Density Functionals Free of Dispersion and Counterpoise Corrections for NonCovalent Interactions. _J. Phys. Chem. A_ , **2014** , 118 (17), 3175–3182. DOI: 10.1021/jp5005506. 

- [304] Brémond, Éric; Sancho-García, Juan Carlos; Pérez-Jiménez, Ángel José; Adamo, Carlo. _J. Chem. Phys._ , **2014** , 141, 031101. 

- [305] Brémond, Éric; Adamo, Carlo. Seeking for Parameter-Free Double-Hybrid Functionals: The PBE0-DH Model. _J. Chem. Phys._ , **2011** , 135 (2), 024106. 

- [306] Casanova-Páez, Marcos; Goerigk, Lars. Time-Dependent Long-Range-Corrected Double-Hybrid Density Functionals with Spin-Component and Spin-Opposite Scaling: A Comprehensive Analysis of SingletSinglet and Singlet-Triplet Excitation Energies. _J. Chem. Theory Comput._ , **2021** , 17 (8), 5165–5186. DOI: 10.1021/acs.jctc.1c00535. 

- [307] Hancock, Amy C.; Giudici, Erica; Goerigk, Lars. How do spin-scaled double hybrids designed for excitation energies perform for noncovalent excited-state interactions? An investigation on aromatic excimer models. _J. Comput. Chem._ , **2024** , 45 (19), 1667–1681. DOI: https://doi.org/10.1002/jcc.27351. 

- [308] Chai, Jeng-Da; Head-Gordon, Martin. Long-Range Corrected Double-Hybrid Density Functionals. _J. Chem. Phys._ , **2009** , 131 (17), 174105. DOI: 10.1063/1.3244209. 

- [309] Brémond, Éric; Savarese, Marika; Pérez-Jiménez, Ángel José; Sancho-García, Juan Carlos; Adamo, Carlo. _J. Chem. Theory Comput._ , **2018** , 14, 4052–4062. 

- [310] Brémond, Éric; Pérez-Jiménez, Ángel José; Sancho-García, Juan Carlos; Adamo, Carlo. _J. Chem. Phys._ , **2019** , 150, 201102. 

- [311] Casanova-Páez, Marcos; Dardis, Michael B.; Goerigk, Lars. ωB2PLYP & ωB2GPPLYP: The First Two Double-Hybrid Density Functionals with Long-Range Correction Optimized for Excitation Energies. _J. Chem. Theory Comput._ , **2019** , 15, 4735. DOI: 10.1021/acs.jctc.9b00013. 

- [312] Lehtola, S.; Steigemann, C.; Oliveira, MJT; Marques, MAL. Recent Developments in Libxc – A Comprehensive Library of Functionals for Density Functional Theory. _SoftwareX_ , **2019** , 7, 1–5. DOI: 10.1016/j.softx.2017.11.002. 

- [313] Lebeda, Timo; Aschebrock, Thilo; Kümmel, Stephan. Balancing the Contributions to the Gradient Expansion: Accurate Binding and Band Gaps with a Nonempirical Meta-GGA. _Phys. Rev. Lett._ , **2024** , 133, 136402. DOI: 10.1103/PhysRevLett.133.136402. 

- [314] Grimme, S.; Antony, J.; Ehrlich, S.; Krieg, H. _J. Chem. Phys._ , **2010** , 132, 154104. 

- [315] Grimme, S.; Ehrlich, S.; Goerigk, L. _J. Comput. Chem._ , **2011** , 32, 1456. 

**Bibliography** 

- [316] Caldeweyher, Eike; Bannwarth, Christoph; Grimme, Stefan. Extension of the D3 Dispersion Coefficient Model. _J. Chem. Phys._ , **2017** , 147 (3), 034112. DOI: 10.1063/1.4993215. 

- [317] Vydrov, O. A.; Van Voorhis, T. _J. Chem. Phys._ , **2010** , 133, 244103. 

- [318] Hujo, Waldemar; Grimme, Stefan. Performance of Dispersion-Corrected Density Functional Theory for Thermochemistry and Noncovalent Interactions. _J. Chem. Theory Comput._ , **2011** , 7 (12), 3866–3871. DOI: 10.1021/ct200644w. 

- [319] Becke, A. D.; Johnson, E. R. A density-functional model of the dispersion interaction. _J. Chem. Phys._ , **2005** , 123, 154101. DOI: 10.1063/1.2065267. 

- [320] Johnson, Erin R.; Becke, Axel D. A Post-Hartree–Fock Model of Intermolecular Interactions. _J. Chem. Phys._ , **2005** , 123, 024101. DOI: 10.1063/1.1949201. 

- [321] Johnson, Erin R.; Becke, Axel D. A Post-Hartree–Fock Model of Intermolecular Interactions: Inclusion of Higher-Order Corrections. _J. Chem. Phys._ , **2006** , 124, 174104. DOI: 10.1063/1.2190220. 

- [322] Grimme, S. _Chem. Eur. J._ , **2012** , 18, 9955–9964. 

- [323] Grimme, S. Accurate description of van der Waals complexes by density functional theory including empirical corrections. _J. Comput. Chem._ , **2004** , 25, 1463. DOI: 10.1002/jcc.20078. 

- [324] Lee, K.; Murray, É. D.; Kong, L.; Lundqvist, B. I.; Langreth, D. C. Higher-accuracy van der Waals density functional. _Phys. Rev. B_ , **2010** , 82 (8), 081101. DOI: 10.1103/PhysRevB.82.081101. 

- [325] Goerigk, L.; Grimme, S. _J. Chem. Theory Comput._ , **2010** , 6, 107. 

- [326] Goerigk, L.; Grimme, S. _Phys. Chem. Chem. Phys._ , **2011** , 13, 6670. 

- [327] Řezáč, Jan; Riley, Kevin E.; Hobza, Pavel. S66: A Well-balanced Database of Benchmark Interaction Energies Relevant to Biomolecular Structures. _J. Chem. Theory Comput._ , **2011** , 7, 2427–2438. DOI: 10.1021/ct2002946. 

- [328] Hujo, W.; Grimme, S. _Phys. Chem. Chem. Phys._ , **2011** , 13, 13942. 

- [329] Iron, Mark A.; Janes, Trevor. Evaluating Transition Metal Barrier Heights with the Latest Density Functional Theory Exchange–Correlation Functionals: The MOBH35 Benchmark Database. _J. Phys. Chem. A_ , **2019** , 123 (17), 3761–3781. DOI: 10.1021/acs.jpca.9b01546. 

- [330] Jurečka, Petr; Šponer, Jiří; Černý, Jiří; Hobza, Pavel. Benchmark Database of Accurate (MP2 and CCSD(T) Complete Basis Set Limit) Interaction Energies of Small Model Complexes, DNA Base Pairs, and Amino Acid Pairs. _Phys. Chem. Chem. Phys._ , **2006** , 8, 1985–1993. DOI: 10.1039/B600027D. 

- [331] Arago, Juan; Orti, Enrique; Sancho-Garcia, Juan C. Nonlocal van Der Waals Approach Merged with DoubleHybrid Density Functionals: Toward the Accurate Treatment of Noncovalent Interactions. _J. Chem. Theory Comput._ , **2013** , 9 (8), 3437–3443. DOI: 10.1021/ct4003527. 

- [332] Yu, Feng. Spin-Component-Scaled Double-Hybrid Density Functionals with Nonlocal van Der Waals Correlations for Noncovalent Interactions. _J. Chem. Theory Comput._ , **2014** , 10 (10), 4400–4407. DOI: 10.1021/ct500642x. 

- [333] Pople, J. A.; Beveridge, D. L. _Approximate Molecular Orbital Theory_ . McGraw Hill Inc, **1970** . 

- [334] Sedlej, J.; Cooper, I. L. _Semi-Emipirical Methods of Quantum Chemistry_ . 1985, **John Wiley and Sons** . 

- [335] Dewar, M. J. S.; Zoebisch, E. G.; Healy, E. F.; Stewart, J. P. _J. Am. Chem. Soc._ , **1985** , 107, 3902. 

- [336] Stewart, J. P. _J. Comput. Chem._ , **1989** , 10, 209 & 221. 

- [337] Dewar, M. J. S.; Thiel, W. _Theor. Chim. Acta_ , **1977** , 46, 89. 

- [338] Thiel, W.; Voityuk, A. A. _Theor. Chim. Acta_ , **1992** , 81, 391. 

- [339] Dewar, M. J. S.; Thiel, W. _J. Am. Chem. Soc._ , **1977** , 99, 4899. 

- [340] Pople, J. A.; Segal, G. A. _J. Chem. Phys._ , **1965** , 43, 136. 

- [341] Pople, J. A.; Segal, G. A. _J. Chem. Phys._ , **1966** , 44, 3289. 

- [342] Santry, D. P. _J. Am. Chem. Soc._ , **1968** , 90, 3309. 

**Bibliography** 

- [343] Santry, D. P.; Segal, G. A. _J. Chem. Phys._ , **1967** , 47, 158. 

- [344] Pople, J. A.; Beveridge, D. L.; Dobosh, P. A. _J. Chem. Phys._ , **1967** , 47, 2026. 

- [345] Clack, D. W.; Hush, N. S.; Yandle, J. R. All–Valence Electron CNDO Calculations on Transition Metal Complexes. _J. Chem. Phys._ , **1972** , 57, 3503. DOI: 10.1063/1.1678785. 

- [346] Clack, D. W. INDO MO calculations for first row transition metal complexes. _Mol. Phys._ , **1974** , 27, 1513– 1519. DOI: 10.1080/00268977400101281. 

- [347] Clack, D. W.; Smith, W. Clack, D.W., Smith, W. Molecular orbital calculations on transition metal complexes. _Theor. Chim. Acta_ , **1974** , 36, 87–92. DOI: 10.1007/BF00554339. 

- [348] Böhm, M. C.; Gleiter, R. A CNDO/INDO molecular orbital formalism for the elements H to Br. theory. _Theor. Chim. Acta_ , **1981** , 59, 127 & 153. DOI: 10.1007/BF00552536. 

- [349] Ridley, J.; Zerner, M. C. _Theor. Chim. Acta_ , **1973** , 32, 111. 

- [350] Bacon, A. D.; Zerner, M. C. An intermediate neglect of differential overlap theory for transition metal complexes: Fe, Co and Cu chlorides. _Theor. Chim. Acta_ , **1979** , 53, 21. DOI: 10.1007/BF00547605. 

- [351] Zerner, M. C.; Loew, G. H.; Kirchner, R. F.; Mueller-Westerhoff, U. T. _J. Am. Chem. Soc._ , **1980** , 102, 589. 

- [352] Anderson, W. P.; Edwards, W. D.; Zerner, M. C. Calculated spectra of hydrated ions of the first transitionmetal series. _Inorg. Chem._ , **1986** , 25, 2728. DOI: 10.1021/ic00236a015. 

- [353] Anderson, W. P.; Cundari, T. R.; Drago, R. S.; Zerner, M. C. Utility of the semiempirical INDO/1 method for the calculation of the geometries of second-row transition-metal species. _Inorg. Chem._ , **1990** , 29, 3. DOI: 10.1021/ic00326a001. 

- [354] Anderson, W. P.; Cundari, T. R.; Zerner, M. C. An intermediate neglect of differential overlap model for second-row transition metal species. _Int. J. Quant. Chem._ , **1991** , 39, 31. DOI: 10.1002/qua.560390106. 

- [355] Zerner, M. C. In Lipkowitz, K. B.; Boyd, D. B., editors, _Reviews in Computational Chemistry_ , volume 2, pages 313. Wiley-VCH, **1990** . 

- [356] Zerner, M. C. In Salahub, D. R.; Russo, N., editors, _Metal-Ligand Interactions: From Atoms to Clusters to Surfaces_ , pages 101. Kluwer Academic Publishers, **1992** . 

- [357] Zerner, M. C. In Salahub, D. R.; Russo, N., editors, _Metal-Ligand Interactions: Structure and Reactivity_ , pages 493. Kluwer Academic Publishers, **1992** . 

- [358] Cory, M. G.; Zerner, M. C. Metal-ligand exchange coupling in transition-metal complexes. _Chem. Rev._ , **1991** , 91, 813. DOI: 10.1021/cr00005a009. 

- [359] Kotzian, M.; Rösch, N.; Zerner, M. C. Intermediate neglect of differential overlap spectroscopic studies on lanthanide complexes. I. Spectroscopic parametrization and application to diatomic lanthanide oxides LnO (Ln=La, Ce, Gd, and Lu). _Theor. Chim. Acta_ , **1992** , 81 (3-4), 201–222. DOI: 10.1007/BF01118562. 

- [360] Nieke, C.; Reinhold, J. _Theor. Chim. Acta_ , **1984** , 65, 99. 

- [361] Köhler, H. J.; Birnstock, F. Title not provided. _Z. Chem._ , **1972** , 12 (5), 196. 

- [362] Grimme, Stefan; Bannwarth, Christoph; Shushkov, Philip. A Robust and Accurate Tight-Binding Quantum Chemical Method for Structures, Vibrational Frequencies, and Noncovalent Interactions of Large Molecular Systems Parametrized for All Spd-Block Elements (z = 1-86). _J. Chem. Theory Comput._ , **2017** , 13 (5), 1989– 2009. DOI: 10.1021/acs.jctc.7b00118. 

- [363] Pracht, Philipp; Caldeweyher, Eike; Ehlert, Sebastian; Grimme, Stefan. A Robust Non-Self-Consistent Tight-Binding Quantum Chemistry Method for Large Molecules. ChemRxiv, **2019** . DOI: 10.26434/chemrxiv.8326202.v1. 

- [364] Neugebauer, Hagen; Bädorf, Benedikt; Ehlert, Sebastian; Hansen, Andreas; Grimme, Stefan. High-throughput screening of spin states for transition metal complexes with spin-polarized extended tight-binding methods. _J. Comput. Chem._ , **2023** , 44 (27), 2120–2129. DOI: 10.1002/jcc.27185. 

- [365] Sure, R.; Grimme, S. _J. Comput. Chem._ , **2013** , 34, 1672–1685. 

- [366] Brandenburg, J. G.; Bannwarth, C.; Hansen, A.; Grimme, S. B97-3c: A Revised Low-Cost Variant of the B97-D Density Functional Method. _J. Chem. Phys._ , **2018** , 148 (6), 064104. 

**Bibliography** 

- [367] Ehlert, Sebastian; Huniar, Uwe; Ning, Jinliang; Furness, James W.; Sun, Jianwei; Kaplan, Aaron D.; Perdew, John P.; Brandenburg, Jan Gerit. r²SCAN-D4: Dispersion Corrected Meta-Generalized Gradient Approximation for General Chemical Applications. _J. Chem. Phys._ , **2021** , 154 (6), 061101. DOI: 10.1063/5.0041008. 

- [368] Langreth, D.C.; Perdew, J.P. The exchange-correlation energy of a metallic surface. _Solid State Commun._ , **1975** , 17 (11), 1425–1429. DOI: 10.1016/0038-1098(75)90618-3. 

- [369] Gunnarsson, O.; Lundqvist, B. I. Exchange and correlation in atoms, molecules, and solids by the spin-densityfunctional formalism. _Phys. Rev. B_ , **1976** , 13 (10), 4274–4298. DOI: 10.1103/physrevb.13.4274. 

- [370] Langreth, David C.; Perdew, John P. Exchange-correlation energy of a metallic surface: Wave-vector analysis. _Phys. Rev. B_ , **1977** , 15 (6), 2884–2901. DOI: 10.1103/physrevb.15.2884. 

- [371] Furche, Filipp. Molecular tests of the random phase approximation to the exchange-correlation energy functional. _Phys. Rev. B_ , **2001** , 64, 195120. DOI: 10.1103/PhysRevB.64.195120. 

- [372] Furche, Filipp. Developing the random phase approximation into a practical post-Kohn–Sham correlation model. _J. Chem. Phys._ , **2008** , 129 (11), 114105. DOI: 10.1063/1.2977789. 

- [373] Trushin, Egor; Thierbach, Adrian; Görling, Andreas. Toward chemical accuracy at low computational cost: Density-functional theory with σ-functionals for the correlation energy. _J. Chem. Phys._ , **2021** , 154 (1), 014104. DOI: 10.1063/5.0026849. 

- [374] Burow, Asbjörn M; Bates, Jefferson E; Furche, Filipp; Eshuis, Henk. Analytical first-order molecular properties and forces within the adiabatic connection random phase approximation. _J. Chem. Theory Comput._ , **2014** , 10 (1), 180–194. DOI: 10.1021/ct4008553. 

- [375] Neiss, Christian; Fauser, Steffen; Görling, Andreas. Geometries and vibrational frequencies with Kohn– Sham methods using σ-functionals for the correlation energy. _J. Chem. Phys._ , **2023** , 158 (4), 044107. DOI: 10.1063/5.0129524. 

- [376] Fauser, Steffen; Trushin, Egor; Neiss, Christian; Görling, Andreas. Chemical accuracy with σ-functionals for the Kohn–Sham correlation energy optimized for different input orbitals and eigenvalues. _J. Chem. Phys._ , **2021** , 155 (13), 134111. DOI: 10.1063/5.0059641. 

- [377] Erhard, Jannis; Fauser, Steffen; Trushin, Egor; Görling, Andreas. Scaled σ-functionals for the Kohn–Sham correlation energy with scaling functions from the homogeneous electron gas. _J. Chem. Phys._ , **2022** , 157 (11), 114105. DOI: 10.1063/5.0101641. 

- [378] Kaltak, Merzuk; Klimes, Jiri; Kresse, Georg. Low scaling algorithms for the random phase approximation: Imaginary time and Laplace transformations. _J. Chem. Theory Comput._ , **2014** , 10 (6), 2498–2507. DOI: 10.1021/ct5001268. 

- [379] Azizi, Maryam; Wilhelm, Jan; Golze, Dorothea; Giantomassi, Matteo; Panadés-Barrueta, Ramón L.; Delesma, Francisco A.; Buccheri, Alexander; Gulans, Andris; Rinke, Patrick; Draxl, Claudia; Gonze, Xavier. Time-frequency component of the GreenX library: minimax grids for efficient RPA and GW calculations. _J. Open Source Softw._ , **2023** , 8 (90), 5570. DOI: 10.21105/JOSS.05570. 

- [380] Lochan, Rohini C.; Head-Gordon, Martin. Orbital-Optimized Opposite-Spin Scaled Second-Order Correlation: An Economical Method to Improve the Description of Open-Shell Molecules. _J. Chem. Phys._ , **2007** , 126 (16), 164101. DOI: 10.1063/1.2718952. 

- [381] McWeeny, R. _Methods of Molecular Quantum Mechanics. 2nd Edition_ . Academic Press, **1992** . 

- [382] Cremer, D. In Schleyer, P. v. R., editor, _Encyclopedia of Computational Chemistry_ , pages 1706. John Wiley and Sons, **1998** . 

- [383] Saebo, S.; Almlöf, J. _Chem. Phys. Lett._ , **1989** , 154, 83. 

- [384] Head-Gordon, M.; Pople, J. A. _Chem. Phys. Lett._ , **1988** , 153, 503. 

- [385] Lauderdale, W. J.; Stanton, J. F.; Gauss, J.; Watts, J. D.; Bartlett, R. J. Many-body perturbation theory with a restricted open-shell Hartree–Fock reference. _Chem. Phys. Lett._ , **1991** , 187 (1-2), 21–28. DOI: 10.1016/00092614(91)90478-R. 

- [386] Knowles, Peter J.; Andrews, James S.; Amos, Roger D.; Handy, Nicholas C.; Pople, John A. Restricted Møller– Plesset Theory for Open-Shell Molecules. _Chem. Phys. Lett._ , **1991** , 186 (2-3), 130–136. DOI: 10.1016/00092614(91)85118-G. 

**Bibliography** 

- [387] Pople, J. A.; Binkley, J. S.; Seeger, R. _Int. J. Quant. Chem. Symp._ , **1976** , 10, 1. 

- [388] Krishnan, R.; Frisch, M. J.; Pople, J. A. Contribution of triple substitutions to the electron correlation energy in fourth order perturbation theory. _J. Chem. Phys._ , **1980** , 72 (7), 4244–4245. DOI: 10.1063/1.439657. 

- [389] Handy, N. C.; Knowles, P. J.; Somasundram, K. _Theor. Chem. Acc._ , **1985** , 68, 87. 

- [390] Weigend, F.; Häser, M.; Patzelt, H.; Ahlrichs, R. _Chem. Phys. Lett._ , **1998** , 294, 143. 

- [391] Weigend, F.; Häser, M. _Theor. Chem. Acc._ , **1997** , 97, 331. 

- [392] Feyereisen, M.; Fitzerald, G.; Komornicki, A. _Chem. Phys. Lett._ , **1993** , 208, 359. 

- [393] Bernholdt, D. E.; Harrison, R. J. Large-scale correlated electronic structure calculations: the RI-MP2 method on parallel computers. _Chem. Phys. Lett._ , **1996** , 250, 477. DOI: 10.1016/0009-2614(96)00054-1. 

- [394] Grimme, S. _J. Chem. Phys._ , **2003** , 118, 9095–9102. 

- [395] Stoychev, Georgi L.; Auer, Alexander A.; Neese, Frank. Efficient and Accurate Prediction of Nuclear Magnetic Resonance Shielding Tensors with Double-Hybrid Density Functional Theory. _J. Chem. Theory Comput._ , **2018** , 14 (9), 4756–4771. DOI: 10.1021/acs.jctc.8b00624. 

- [396] Tran, Van Anh; Neese, Frank. Double-Hybrid Density Functional Theory for g-Tensor Calculations Using Gauge Including Atomic Orbitals. _J. Chem. Phys._ , **2020** , 153 (5), 054105. DOI: 10.1063/5.0013799. 

- [397] Pinski, P.; Riplinger, C.; Valeev, E. F.; Neese, Frank. _J. Chem. Phys._ , **2015** , 143, 034108. 

- [398] Pavošević, F.; Pinski, P.; Riplinger, C.; Neese, F.; Valeev, E.F. SparseMaps – A systematic infrastructure for reduced-scaling electronic structure methods. IV. Linear-scaling second-order explicitly correlated energy with pair natural orbitals. _J. Chem. Phys._ , **2016** , 144, 144109. 

- [399] Pinski, Peter; Neese, Frank. Communication: Exact Analytical Derivatives for the Domain-Based Local Pair Natural Orbital MP2 Method (DLPNO-MP2). _J. Chem. Phys._ , **2018** , 148, 031101. DOI: 10.1063/1.5011204. 

- [400] Pinski, Peter; Neese, Frank. Analytical Gradient for the Domain-Based Local Pair Natural Orbital Second Order Møller-Plesset Perturbation Theory Method (DLPNO-MP2). _J. Chem. Phys._ , **2019** , 150, 164102. 

- [401] Scheurer, P.; Schwarz, W. H. E. Continuous Degeneracy of Sets of Localized Orbitals. _Int. J. Quantum Chem._ , **2000** , 76, 428–433. 

- [402] Stoychev, Georgi L.; Auer, Alexander A.; Gauss, Jürgen; Neese, Frank. DLPNO-MP2 Second Derivatives for the Computation of Polarizabilities and NMR Shieldings. _J. Chem. Phys._ , **2021** , 154 (16), 164110. DOI: 10.1063/5.0047125. 

- [403] Sparta, Manuel; Retegan, Marius; Pinski, Peter; Riplinger, Christoph; Becker, Ute; Neese, Frank. Multilevel Approaches within the Local Pair Natural Orbital Framework. _J. Chem. Theory Comput._ , **2017** , 13 (7), 3198– 3207. DOI: 10.1021/acs.jctc.7b00260. 

- [404] Jensen, F. _Introduction to Computational Chemistry_ . Wiley, **1999** . 

- [405] Koch, W.; Holthausen, M. C. _A Chemist’s Guide to Density Functional Theory_ . Wiley-VCH, **2000** . 

- [406] Neese, F.; Schwabe, T.; Kossmann, S.; Schirmer, B.; Grimme, S. _J. Chem. Theory Comput._ , **2009** , 5, 3060. 

- [407] Shee, James; Loipersberger, Matthias; Rettig, Adam; Lee, Joonho; Head-Gordon, Martin. Regularized Second-Order Møller–Plesset Theory: A More Accurate Alternative to Conventional MP2 for Noncovalent Interactions and Transition Metal Thermochemistry for the Same Computational Cost. _J. Phys. Chem. Lett._ , **2021** , 12 (50), 12084–12097. DOI: 10.1021/acs.jpclett.1c03468. 

- [408] Neese, F. Importance of Direct Spin-Spin Coupling and Spin-Flip Excitations for the Zero-Field Splittings of Transition Metal Complexes: A Case Study. _J. Am. Chem. Soc._ , **2006** , 128, 10213. 

- [409] Krupička, Martin; Sivalingam, Kantharuban; Huntington, Lee; Auer, Alexander A.; Neese, Frank. A toolchain for the automatic generation of computer codes for correlated wavefunction calculations. _J. Comput. Chem._ , **2017** , 38 (21), 1853–1868. DOI: 10.1002/jcc.24833. 

- [410] Lechner, M. H.; Papadopoulos, A.; Sivalingam, K.; Auer, A. A.; Koslowski, A.; Becker, U.; Wennmohs, F.; Neese, F. Code generation in ORCA: Progress, Efficiency and Tight integration. _Phys. Chem. Chem. Phys._ , **2024** , 26 (21), 15205–15220. 

**Bibliography** 

- [411] Parr, R. G. _Density Functional Theory of Atoms and Molecules_ . International Series of Monographs on Chemistry. Oxford University Press, **1994** . ISBN 978-0-19-509276-9. 

- [412] Ahlrichs, R. Many body perturbation calculations and coupled electron pair models. _Comp. Phys. Comm._ , **1979** , 17, 31. DOI: 10.1016/0010-4655(79)90067-5. 

- [413] Gdanitz, R. J. _Int. J. Quant. Chem._ , **2001** , 85, 281. 

- [414] Gdanitz, R. J.; Ahlrichs, R. _Chem. Phys. Lett._ , **0143** , 1988, 413. 

- [415] Szalay, P. G.; Bartlett, R. J. _Chem. Phys. Lett._ , **1993** , 214, 481. 

- [416] Ahlrichs, R.; Scharf, P.; Ehrhardt, C. The coupled pair functional (CPF). A size consistent modification of the CI(SD) based on an energy functional. _J. Chem. Phys._ , **1985** , 82, 890. DOI: 10.1063/1.448517. 

- [417] Kollmar, Christian; Neese, Frank. The coupled electron pair approximation: Variational formulation and spin adaptation. _Mol. Phys._ , **2010** , 108 (19-20), 2449–2458. DOI: 10.1080/00268976.2010.496743. 

- [418] Kollmar, Christian; Neese, Frank. The relationship between double excitation amplitudes and Z vector components in some post-Hartree-Fock correlation methods. _J. Chem. Phys._ , **2011** , 135 (6), 064103. DOI: 10.1063/1.3618720. 

- [419] Chong, D. P.; Langhoff, S. R. A modified coupled pair functional approach. _J. Chem. Phys._ , **1986** , 84, 5606– 5610. DOI: 10.1063/1.449920. 

- [420] Scuseria, G. E.; III, H. F. Schaefer. _Chem. Phys. Lett._ , **1987** , 142, 354. 

- [421] Handy, N. C.; Pople, J. A.; Head-Gordon, M.; Raghavachari, K.; Trucks, G. W. _Chem. Phys. Lett._ , **1989** , 164, 185. 

- [422] Kollmar, Christian; Hesselmann, Andreas. The role of orbital transformations in coupled-pair functionals. _Theor. Chem. Acc._ , **2010** , 127 (5-6), 311–320. DOI: 10.1007/s00214-010-0846-z. 

- [423] Salter, E. A.; Trucks, G. W.; Bartlett, R. J. _J. Chem. Phys._ , **1989** , 90, 1752. 

- [424] Kollmar, Christian; Neese, Frank. An orbital-invariant and strictly size extensive post-Hartree-Fock correlation functional. _J. Chem. Phys._ , **2011** , 135 (8), 084102. DOI: 10.1063/1.3624567. 

- [425] Huntington, L. M. J.; Nooijen, M. _J. Chem. Phys._ , **2010** , 133, 184109. 

- [426] Huntington, Lee M. J.; Hansen, Andreas; Neese, Frank; Nooijen, Marcel. Accurate Thermochemistry from a Parameterized Coupled-Cluster Singles and Doubles Model and a Local Pair Natural Orbital Based Implementation for Applications to Larger Systems. _J. Chem. Phys._ , **2012** , 136, 064101. DOI: 10.1063/1.3682325. 

- [427] Pulay, P.; Saebo, S.; Meyer, W. _J. Chem. Phys._ , **1984** , 81, 1901. 

- [428] Hampel, C.; Peterson, K. A.; Werner, H. J. _Chem. Phys. Lett._ , **1992** , 190, 1. 

- [429] Scuseria, G. E.; Janssen, C. L.; III, H. F. Schaefer. _J. Chem. Phys._ , **1988** , 89, 7382. 

- [430] Heully, J. L.; Malrieu, J.-P. _J. Mol. Struct.: THEOCHEM_ , **2006** , 768, 53. 

- [431] Neese, F.; Hansen, A.; Liakos, D. G. _J. Chem. Phys._ , **2009** , 131, 064103. 

- [432] Hansen, A.; Liakos, D. G.; Neese, F. _J. Chem. Phys._ , **2011** , 135, 214102. 

- [433] Neese, F.; Hansen, A.; Wennmohs, F.; Grimme, S. _Acc. Chem. Res._ , **2009** , 42, 641. 

- [434] Neese, F.; Liakos, D. G.; Ye, S. F. _J. Biol. Inorg. Chem._ , **2011** , 16, 821. 

- [435] Semidalas, Emmanouil; Martin, Jan M. L. Automatic generation of complementary auxiliary basis sets for explicitly correlated methods. _J. Comput. Chem._ , **2022** , 43 (25), 1690–1700. DOI: 10.1002/jcc.26970. 

- [436] Liakos, Dimitrios G.; Izsák, Róbert; Valeev, Edward F.; Neese, Frank. What is the most efficient way to reach the canonical MP2 basis set limit? _Mol. Phys._ , **2013** , 111 (19-20), 2653–2662. DOI: 10.1080/00268976.2013.811812. 

- [437] Liakos, D. G.; Neese, F. Improved correlation energy extrapolation schemes based on local pair natural orbital methods. _J. Phys. Chem. A_ , **2012** , 116 (19), 4801–4816. DOI: 10.1021/jp302096v. 

- [438] Li, S.; Ma, J.; Jiang, Y. Linear Scaling Local Correlation Approach for Solving the Coupled Cluster Equations of Large Systems. _J. Comput. Chem._ , **2002** , 23, 237–244. DOI: 10.1002/jcc.10003. 

**Bibliography** 

- [439] Li, S.; Shen, J.; Li, W.; Jiang, Y. An Efficient Implementation of the “Cluster-in-Molecule” Approach for Local Electron Correlation Calculations. _J. Chem. Phys._ , **2006** , 125, 074109. DOI: 10.1063/1.2244566. 

- [440] Li, W.; Piecuch, P.; Gour, J.; Li, S. Local Correlation Calculations Using Standard and Renormalized CoupledCluster Approaches. _J. Chem. Phys._ , **2009** , 131, 114109. DOI: 10.1063/1.3218842. 

- [441] Rolik, Z.; Kallay, M. A General-Order Local Coupled-Cluster Method Based on the Cluster-in-Molecule Approach. _J. Chem. Phys._ , **2011** , 135, 104111. DOI: 10.1063/1.3632085. 

- [442] Guo, Y.; Li, W.; Li, S. Improved Cluster-in-Molecule Local Correlation Approach for Electron Correlation Calculation of Large Systems. _J. Phys. Chem. A_ , **2014** , 118 (39), 8996–9004. DOI: 10.1021/jp501976x. 

- [443] Guo, Yang; Becker, Ute; Neese, Frank. Comparison and Combination of “Direct” and Fragment Based Local Correlation Methods: Cluster in Molecules and Domain Based Local Pair Natural Orbital Perturbation and Coupled Cluster Theories. _J. Chem. Phys._ , **2018** , 148 (12), 124117. DOI: 10.1063/1.5021898. 

- [444] Förner, W.; Ladik, J.; Otto, P.; Čížek, J. Coupled-Cluster Studies. II. The Role of Localization in Correlation Calculations on Extended Systems. _Chem. Phys._ , **1985** , 97, 251–262. DOI: 10.1016/0301-0104(85)87035-X. 

- [445] Riplinger, C.; Neese, F. _J. Chem. Phys._ , **2013** , 138, 034106. 

- [446] Neese, F.; Wennmohs, F.; Hansen, A. _J. Chem. Phys._ , **2009** , 130, 114108. 

- [447] Liakos, Dimitrios G.; Hansen, Andreas; Neese, Frank. Weak molecular interactions studied with parallel implementations of the local pair natural orbital coupled pair and coupled cluster methods. _J. Chem. Theory Comput._ , **2011** , 7 (1), 76–87. DOI: 10.1021/ct100529u. 

- [448] Riplinger, C.; Sandhoefer, B.; Hansen, A.; Neese, F. _J. Chem. Phys._ , **2013** , 139, 134101. 

- [449] Riplinger, C.; Pinski, P.; Becker, U.; Valeev, E. F.; Neese, Frank. Sparse maps - A systematic infrastructure for reduced-scaling electronic structure methods. II. Linear scaling domain based pair natural orbital coupled cluster theory. _J. Chem. Phys._ , **2016** , 144, 024109. 

- [450] Datta, D.; Kossmann, S.; Neese, F. Analytic energy derivatives for the calculation of the first-order molecular properties using the domain-based local pair-natural orbital coupled-cluster theory. _J. Chem. Phys._ , **2016** , 175, 114101. DOI: 10.1063/1.4962369. 

- [451] Saitow, M.; Becker, U.; Riplinger, C.; Valeev, E. F.; Neese, F. _J. Chem. Phys._ , **2017** , 146, 164105. 

- [452] Guo, Yang; Riplinger, Christoph; Becker, Ute; Liakos, Dimitrios G.; Minenkov, Yury; Cavallo, Luigi; Neese, Frank. Communication: An Improved Linear Scaling Perturbative Triples Correction for the Domain Based Local Pair-Natural Orbital Based Singles and Doubles Coupled Cluster Method [DLPNO-CCSD(T)]. _J. Chem. Phys._ , **2018** , 148 (1), 011101. DOI: 10.1063/1.5011798. 

- [453] Schütz, M.; Werner, H. J. _Chem. Phys. Lett._ , **2000** , 318, 370. 

- [454] Schütz, M.; Werner, H. J. _J. Chem. Phys._ , **2001** , 114, 661. 

- [455] Schütz, Martin; Manby, Frederick R. Linear scaling local coupled cluster theory with density fitting. Part I: 4-external integrals. _Phys. Chem. Chem. Phys._ , **2003** , 5 (16), 3349–3358. 

- [456] Schütz, Martin. A new, fast, semi-direct implementation of linear scaling local coupled cluster theory. _Phys. Chem. Chem. Phys._ , **2002** , 4 (16), 3941–3947. 

- [457] Meyer, Wilfried. Ionization energies of water from PNO-CI calculations. _Int. J. Quantum Chem._ , **1971** , 5 (S5), 341–348. 

- [458] Ahlrichs, R; Lischka, H; Staemmler, V; Kutzelnigg, W. PNO–CI (pair natural orbital configuration interaction) and CEPA–PNO (coupled electron pair approximation with pair natural orbitals) calculations of molecular systems. I. Outline of the method for closed-shell states. _J. Chem. Phys._ , **1975** , 62 (4), 1225–1234. 

- [459] Meyer, Wilfried. PNO–CI Studies of electron correlation effects. I. Configuration expansion by means of nonorthogonal orbitals, and application to the ground state and ionized states of methane. _J. Chem. Phys._ , **1973** , 58 (3), 1017–1035. 

- [460] Werner, Hans-Joachim; Meyer, Wilfried. PNO-CI and PNO-CEPA studies of electron correlation effects: V. Static dipole polarizabilities of small molecules. _Mol. Phys._ , **1976** , 31 (3), 855–872. 

**Bibliography** 

- [461] Liakos, Dimitrios G.; Sparta, Manuel; Kesharwani, Manoj K.; Martin, Jan M. L.; Neese, Frank. Exploring the Accuracy Limits of Local Pair Natural Orbital Coupled-Cluster Theory. _J. Chem. Theory Comput._ , **2015** , 11 (4), 1525–1539. DOI: 10.1021/acs.jctc.5b00078. 

- [462] Sorathia, Kesha; Frantzov, Damyan; Tew, David P. Improved CPS and CBS Extrapolation of PNO-CCSD(T) Energies: The MOBH35 and ISOL24 Data Sets. _J. Chem. Theory Comput._ , **2024** , 20 (7), 2740–2750. DOI: 10.1021/acs.jctc.3c00974. 

- [463] Werner, Hans-Joachim; Hansen, Andreas. Accurate Calculation of Isomerization and Conformational Energies of Larger Molecules Using Explicitly Correlated Local Coupled Cluster Methods in Molpro and ORCA. _J. Chem. Theory Comput._ , **2023** , 19 (20), 7007–7030. DOI: 10.1021/acs.jctc.3c00270. 

- [464] Altun, Ahmet; Riplinger, Christoph; Neese, Frank; Bistoni, Giovanni. Exploring the Accuracy Limits of PNO-Based Local Coupled-Cluster Calculations for Transition-Metal Complexes. _J. Chem. Theory Comput._ , **2023** , 19 (7), 2039–2047. 

- [465] Lee, T. J.; Taylor, P. R. A diagnostic for determining the quality of single-reference electron correlation methods. _Int. J. Quant. Chem. Symp._ , **1989** , 23, 199–207. DOI: 10.1002/qua.560360824. 

- [466] Wennmohs, F.; Neese, F. _Chem. Phys._ , **2008** , 343, 217–230. DOI: . 

- [467] Ahlrichs, R.; Scharf, P. The Coupled Pair Approximation. In Lawley, K. P., editor, _Advances in Chemical Physics: Ab Initio Methods in Quantum Chemistry, Part I_ , Advances in Chemical Physics, pages 1–42. Wiley, **1987** . 

- [468] Stanton, John F.; Bartlett, Rodney J. The equation of motion coupled-cluster method. A systematic biorthogonal approach to molecular excitation energies, transition probabilities, and excited state properties. _J. Chem. Phys._ , **1993** , 98 (9), 7029–7039. DOI: 10.1063/1.464746. 

- [469] Stanton, John F. Many-body methods for excited state potential energy surfaces. I. General theory of energy gradients for the equation-of-motion coupled-cluster method. _J. Chem. Phys._ , **1993** , 99 (11), 8840–8847. DOI: 10.1063/1.465573. 

- [470] Kállay, Mihály; Gauss, Jürgen. Calculation of excited-state properties using general coupled-cluster and configuration-interaction models. _J. Chem. Phys._ , **2004** , 121 (19), 9257–9269. DOI: 10.1063/1.1805494. 

- [471] Siegbahn, Per E. M. Direct Configuration Interaction with a Reference State Composed of Many Reference Configurations. _Int. J. Quant. Chem._ , **1980** , 18 (5), 1229–1242. DOI: 10.1002/qua.560180510. 

- [472] Meyer, Wilfried. Configuration Expansion by Means of Pseudonatural Orbitals. In Schaefer III, Henry F., editor, _Methods of Electronic Structure Theory_ , pages 413–446. Springer US, **1977** . 

- [473] Sivalingam, K.; Krupicka, M.; Auer, A. A.; Neese, F. Comparison of fully internally and strongly contracted multireference configuration interaction procedures. _J. Chem. Phys._ , **2016** , 145, 054104. DOI: 10.1063/1.4950161. 

- [474] Saitow, Masaaki; Kurashige, Yuki; Yanai, Takeshi. Multireference Configuration Interaction Theory Using Cumulant Reconstruction with Internal Contraction of Density Matrix Renormalization Group Wave Function. _J. Chem. Phys._ , **2013** , 139, 044118. DOI: 10.1063/1.4816627. 

- [475] Guo, Yang; Sivalingam, Kantharuban; Neese, Frank. Approximations of Density Matrices in N-Electron Valence State Second-Order Perturbation Theory (NEVPT2). I. Revisiting the NEVPT2 Construction. _J. Chem. Phys._ , **2021** , 154 (21), 214111. DOI: 10.1063/5.0051211. 

- [476] Lyakh, Dmitry I.; Musiał, Monika; Lotrich, Victor F.; Bartlett, Rodney J. Multireference Nature of Chemistry: The Coupled-Cluster View. _Chem. Rev._ , **2012** , 112 (1), 182–243. DOI: 10.1021/cr2001417. 

- [477] Evangelista, Francesco A.; Gauss, Jürgen. An Orbital-Invariant Internally Contracted Multireference Coupled Cluster Approach. _J. Chem. Phys._ , **2011** , 134 (11), 114102. DOI: 10.1063/1.3559149. 

- [478] Hanauer, Matthias; Köhn, Andreas. Pilot Applications of Internally Contracted Multireference Coupled Cluster Theory, and How to Choose the Cluster Operator Properly. _J. Chem. Phys._ , **2011** , 134 (20), 204111. DOI: 10.1063/1.3592786. 

- [479] Jankowski, K.; Paldus, J. Applicability of Coupled-Pair Theories to Quasidegenerate Electronic States: A Model Study. _Int. J. Quantum Chem._ , **1980** , 18 (5), 1243–1269. DOI: 10.1002/qua.560180511. 

**Bibliography** 

- [480] Feldmann, Robin; Reiher, Markus. Renormalized Internally Contracted Multireference Coupled Cluster with Perturbative Triples. _J. Chem. Theory Comput._ , **2024** , 20 (16), 7126–7143. DOI: 10.1021/acs.jctc.4c00679. 

- [481] Szenes, K.; Kayal, R.; Sivalingam, K.; Feldmann, R.; Neese, F.; Reiher, M. Efficient Implementation of the Spin-Free Renormalized Internally-Contracted Multireference Coupled Cluster Theory. _J. Phys. Chem. A_ , **2026** , 130 (6), 1417–1432. DOI: 10.1021/acs.jpca.5c07588. 

- [482] Li, Chenyang; Evangelista, Francesco A. Multireference Theories of Electron Correlation Based on the Driven Similarity Renormalization Group. _Annu. Rev. Phys. Chem._ , **2019** , 70 (1), 245–273. DOI: 10.1146/annurevphyschem-042018-052416. 

- [483] Kutzelnigg, Werner; Mukherjee, Debashis. Normal Order and Extended Wick Theorem for a Multiconfiguration Reference Wave Function. _J. Chem. Phys._ , **1997** , 107 (2), 432–449. DOI: 10.1063/1.474405. 

- [484] Hanauer, Matthias; Köhn, Andreas. Pilot Applications of Internally Contracted Multireference Coupled Cluster Theory, and How to Choose the Cluster Operator Properly. _J. Chem. Phys._ , **2011** , 134 (20), 204111. DOI: 10.1063/1.3592786. 

- [485] Evangelista, Francesco A.; Gauss, Jürgen. An Orbital-Invariant Internally Contracted Multireference Coupled Cluster Approach. _J. Chem. Phys._ , **2011** , 134 (11), 114102. DOI: 10.1063/1.3559149. 

- [486] Guo, Yang; Sivalingam, Kantharuban; Kollmar, Christian; Neese, Frank. Approximations of Density Matrices in N-Electron Valence State Second-Order Perturbation Theory (NEVPT2). II. The Full Rank NEVPT2 (FRNEVPT2) Formulation. _J. Chem. Phys._ , **2021** , 154 (21), 214113. DOI: 10.1063/5.0051218. 

- [487] Angeli, Celestino; Bories, Benoît; Cavallini, Alex; Cimiraglia, Renzo. Third-order multireference perturbation theory: The n-electron valence state perturbation-theory approach. _J. Chem. Phys._ , **2006** , 124 (5), 054108. DOI: 10.1063/1.2148946. 

- [488] Kempfer, Emily M.; Sivalingam, Kantharuban; Neese, Frank. Efficient Implementation of Approximate Fourth Order N-Electron Valence State Perturbation Theory. _J. Chem. Theory Comput._ , **2025** , 21 (8), 3953– 3967. DOI: 10.1021/acs.jctc.4c01735. 

- [489] Kollmar, Christian; Sivalingam, Kantharuban; Guo, Yang; Neese, Frank. An efficient implementation of the NEVPT2 and CASPT2 methods avoiding higher-order density matrices. _J. Chem. Phys._ , **2021** , 155 (23), 234104. DOI: 10.1063/5.0072129. 

- [490] Sivalingam, Kantharuban; Neese, Frank. Arbitrary order N-electron valence state perturbation theory restricted to singles and doubles: NEVPTX(SD). **2026** . in preparation. 

- [491] Knowles, Peter J.; Handy, Nicholas C. A determinant based full configuration interaction program. _Comput. Phys. Commun._ , **1989** , 54 (1), 75–83. DOI: 10.1016/0010-4655(89)90033-7. 

- [492] Kollmar, Christian; Sivalingam, Kantharuban; Helmich-Paris, Benjamin; Angeli, Celestino; Neese, Frank. A perturbation-based super-CI approach for the orbital optimization of a CASSCF wave function. _J. Comput. Chem._ , **2019** , 40 (14), 1463–1470. DOI: 10.1002/jcc.25801. 

- [493] Lang, Lucas; Neese, Frank. Spin-Dependent Properties in the Framework of the Dynamic Correlation Dressed Complete Active Space Method. _J. Chem. Phys._ , **2019** , 150 (10), 104104. DOI: 10.1063/1.5085203. 

- [494] Atanasov, Mihail; Ganyushin, Dmitry; Sivalingam, Kantharuban; Neese, Frank. A Modern First-Principles View on Ligand Field Theory Through the Eyes of Correlated Multireference Wavefunctions. In Mingos, David Michael P.; Day, Peter; Dahl, Jens Peder, editors, _Molecular Electronic Structures of Transition Metal Complexes II_ , number 143 in Structure and Bonding, pages 149–220. Springer Berlin Heidelberg, **2011** . DOI: 10.1007/430_2011_57. 

- [495] Lang, Lucas; Atanasov, Mihail; Neese, Frank. Improvement of Ab Initio Ligand Field Theory by Means of Multistate Perturbation Theory. _J. Phys. Chem. A_ , **2020** , 124 (5), 1025–1037. DOI: 10.1021/acs.jpca.9b11227. 

- [496] Atanasov, Mihail; Ganyushin, Dmitry; Pantazis, Dimitrios A.; Sivalingam, Kantharuban; Neese, Frank. Detailed Ab Initio First-Principles Study of the Magnetic Anisotropy in a Family of Trigonal Pyramidal Iron(II) Pyrrolide Complexes. _Inorg. Chem._ , **2011** , 50 (16), 7460–7477. DOI: 10.1021/ic200196k. 

- [497] Suturina, Elizaveta A.; Maganas, Dimitrios; Bill, Eckhard; Atanasov, Mihail; Neese, Frank. MagnetoStructural Correlations in a Series of Pseudotetrahedral [CoII(XR)4]2– Single Molecule Magnets: An Ab Initio Ligand Field Study. _Inorg. Chem._ , **2015** , 54 (20), 9948–9961. DOI: 10.1021/acs.inorgchem.5b01706. 

**Bibliography** 

- [498] Aravena, Daniel; Atanasov, Mihail; Neese, Frank. Periodic Trends in Lanthanide Compounds through the Eyes of Multireference Ab Initio Theory. _Inorg. Chem._ , **2016** , 55 (9), 4457–4469. DOI: 10.1021/acs.inorgchem.6b00244. 

- [499] Jung, Julie; Atanasov, Mihail; Neese, Frank. Ab Initio Ligand-Field Theory Analysis and Covalency Trends in Actinide and Lanthanide Free Ions and Octahedral Complexes. _Inorg. Chem._ , **2017** , 56 (15), 8802–8816. DOI: 10.1021/acs.inorgchem.7b00642. 

- [500] Singh, Saurabh Kumar; Eng, Julien; Atanasov, Mihail; Neese, Frank. Covalency and Chemical Bonding in Transition Metal Complexes: An Ab Initio Based Ligand Field Perspective. _Coordin. Chem. Rev._ , **2017** , 344, 2–25. DOI: 10.1016/j.ccr.2017.03.018. 

- [501] Chakraborty, Uttam; Demeshko, Serhiy; Meyer, Franc; Rebreyend, Christophe; de Bruin, Bas; Atanasov, Mihail; Neese, Frank; Mühldorf, Bernd; Wolf, Robert. Electronic Structure and Magnetic Anisotropy of an Unsaturated Cyclopentadienyl Iron(I) Complex with 15 Valence Electrons. _Angew. Chem. Int. Ed._ , **2017** , 56 (27), 7995–7999. DOI: 10.1002/anie.201702454. 

- [502] Chilkuri, Vijay Gopal; DeBeer, Serena; Neese, Frank. Revisiting the Electronic Structure of FeS Monomers Using Ab Initio Ligand Field Theory and the Angular Overlap Model. _Inorg. Chem._ , **2017** , 56 (17), 10418– 10436. DOI: 10.1021/acs.inorgchem.7b01371. 

- [503] Chilkuri, Vijay Gopal; DeBeer, Serena; Neese, Frank. Ligand Field Theory and Angular Overlap Model Based Analysis of the Electronic Structure of Homovalent Iron–Sulfur Dimers. _Inorg. Chem._ , **2020** , 59 (2), 984–995. DOI: 10.1021/acs.inorgchem.9b00974. 

- [504] Chilkuri, Vijay Gopal; Neese, Frank. Comparison of Many-Particle Representations for Selected-CI I: A Tree Based Approach. _J. Comput. Chem._ , **2021** , 42 (14), 982–1005. DOI: 10.1002/jcc.26518. 

- [505] Chilkuri, Vijay Gopal; Neese, Frank. Comparison of Many-Particle Representations for Selected Configuration Interaction: II. Numerical Benchmark Calculations. _J. Chem. Theory Comput._ , **2021** , 17 (5), 2868–2885. DOI: 10.1021/acs.jctc.1c00081. 

- [506] Chan, G. K.-L.; Head-Gordon, M. Highly correlated calculations with a polynomial cost algorithm: A study of the density matrix renormalization group. _J. Chem. Phys._ , **2002** , 116, 4462–4476. DOI: 10.1063/1.1449459. 

- [507] Chan, G. K.-L. An algorithm for large scale density matrix renormalization group calculations. _J. Chem. Phys._ , **2004** , 120, 3172. DOI: 10.1063/1.1638734. 

- [508] Ghosh, D.; Hachmann, J.; Yanai, T.; Chan, G. K.-L. Orbital optimization in the density matrix renormalization group, with applications to polyenes and β-carotene. _J. Chem. Phys._ , **2008** , 128, 144117. DOI: 10.1063/1.2883976. 

- [509] Sharma, S.; Chan, G. K.-L. Spin-adapted density matrix renormalization group algorithms for quantum chemistry. _J. Chem. Phys._ , **2012** , 136, 124121. DOI: 10.1063/1.3695642. 

- [510] Sayfutyarova, Elvira R.; Sun, Qiming; Chan, Garnet Kin-Lic; Knizia, Gerald. Automated Construction of Molecular Active Spaces from Atomic Valence Orbitals. _J. Chem. Theory Comput._ , **2017** , 13 (9), 4063–4078. DOI: 10.1021/acs.jctc.7b00128. 

- [511] Sayfutyarova, Elvira R.; Hammes-Schiffer, Sharon. Constructing Molecular π-Orbital Active Spaces for Multireference Calculations of Conjugated Systems. _J. Chem. Theory Comput._ , **2019** , 15 (3), 1679–1689. DOI: 10.1021/acs.jctc.8b01196. 

- [512] Robin, Melvin B. _Higher Excited States of Polyatomic Molecules_ . Academic Press, **1974** . ISBN 978-0-12589901-7. 

- [513] Walzl, K. N.; Koerting, C. F.; Kuppermann, A. Electron-impact Spectroscopy of Acetaldehyde. _J. Chem. Phys._ , **1987** , 87, 3796–3803. DOI: 10.1063/1.452935. 

- [514] Müller, Thomas; Lischka, Hans. Simultaneous Calculation of Rydberg and Valence Excited States of Formaldehyde. _Theor. Chem. Acc._ , **2001** , 106, 369–378. DOI: 10.1007/s002140100264. 

- [515] Lewin, Mathieu. _J. Math. Chem._ , **2008** , 44, 967. 

- [516] Rissler, Jörg; Noack, Reinhard M.; White, Steven R. Measuring orbital interaction using quantum information theory. _Chem. Phys._ , **2006** , 323 (2), 519 – 531. DOI: 10.1016/j.chemphys.2005.10.018. 

**Bibliography** 

- [517] Evangelista, Francesco A. Mutual Correlation. _J. Chem. Theory Comput._ , **2025** , 21 (15), 7471–7484. DOI: 10.1021/acs.jctc.5c00766. 

- [518] Lang, Lucas. _Development of New Multistate Multireference Perturbation Theory Methods and Their Application_ . PhD thesis, Rheinische Friedrich-Wilhelms-Universität Bonn, **2020** . 

- [519] Rao, Shashank V.; Maganas, Dimitrios; Sivalingam, Kantharuban; Atanasov, Mihail; Neese, Frank. Extended Active Space Ab Initio Ligand Field Theory: Applications to Transition-Metal Ions. _Inorg. Chem._ , **2024** , 63 (52), 24672–24684. Publisher: American Chemical Society. DOI: 10.1021/acs.inorgchem.4c03893. 

- [520] Chatzis, A.; Kowalska, J. K.; Maganas, D.; DeBeer, S.; Neese, F. Ab Initio Wave Function-Based Determination of Element Specific Shifts for the Efficient Calculation of X-Ray Absorption Spectra of Main Group Elements and First Row Transition Metals. _J. Chem. Theory Comput._ , **2018** , 14 (7), 3686–3702. DOI: 10.1021/acs.jctc.8b00249. 

- [521] Mathe, Zachary; Maganas, Dimitrios; Neese, Frank; DeBeer, Serena. Coupling experiment and theory to push the state-of-the-art in x-ray spectroscopy. _Nat. Rev. Chem._ , **2025** , 2397–3358. DOI: 10.1038/s41570025-00718-2. 

- [522] Guo, Yang; Sivalingam, Kantharuban; Chilkuri, Vijay Gopal; Neese, Frank. Approximations of density matrices in N-electron valence state second-order perturbation theory (NEVPT2). III. Large active space calculations with selected configuration interaction reference. _J. Chem. Phys._ , **2025** , 162 (14), 144110. DOI: 10.1063/5.0262473. 

- [523] Chan, G. K.-L.; Sharma, S. The Density Matrix Renormalization Group in Quantum Chemistry. _Ann. Rev. Phys. Chem._ , **2011** , 62, 465. DOI: 10.1146/annurev-physchem-032210-103338. 

- [524] Chan, G. K.-L. DMRG Homepage. URL: https://www.chan-lab.caltech.edu/software. 

- [525] Fiedler, M. _Czech. Math. J._ , **1973** , 23, 298. 

- [526] Fiedler, M. _Czech. Math. J._ , **1975** , 25, 619. 

- [527] Atkins, J. E.; Boman, E. G.; Hendrickson, B. A Spectral Algorithm for Seriation and the Consecutive Ones Problem. _SIAM J. Computing._ , **1998** , 28 (1), 297–310. DOI: 10.1137/S0097539795285771. 

- [528] Barcza, G.; Legeza, Ö.; Marti, K. H.; Reiher, M. Quantum-information analysis of electronic states of different molecular structures. _Phys. Rev. A_ , **2011** , 83, 012508. DOI: 10.1103/PhysRevA.83.012508. 

- [529] Angeli, C.; Cimiraglia, R.; Evangelisti, S.; Leininger, T.; Malrieu, J.P. Introduction of n-electron valence states for multireference perturbation theory. _J. Chem. Phys._ , **2001** , 114, 10252–10264. DOI: 10.1063/1.1361246. 

- [530] Angeli, C.; Cimiraglia, R.; Malrieu, J.P. N-electron valence state perturbation theory: a fast implementation of the strongly contracted variant. _Chem. Phys. Lett._ , **2001** , 350, 297–305. DOI: 10.1016/S0009-2614(01)013033. 

- [531] Angeli, C.; Cimiraglia, R.; Malrieu, J.P. n-electron valence state perturbation theory: A spinless formulation and an efficient implementation of the strongly contracted and of the partially contracted variants. _J. Chem. Phys._ , **2002** , 117, 9138–9153. DOI: 10.1063/1.1515317. 

- [532] Dyall, K. G. _J. Chem. Phys._ , **1995** , 102, 4909–4918. 

- [533] Havenith, Remco W. A.; Taylor, Peter R.; Angeli, Celestino; Cimiraglia, Renzo; Ruud, Kenneth. Calibration of the N-Electron Valence State Perturbation Theory Approach. _J. Chem. Phys._ , **2004** , 120, 4619. DOI: 10.1063/1.1645243. 

- [534] Schapiro, Igor; Sivalingam, Kantharuban; Neese, Frank. Assessment of N-Electron Valence State Perturbation Theory for Vertical Excitation Energies. _J. Chem. Theory Comput._ , **2013** , 9 (8), 3567–3580. DOI: 10.1021/ct400136y. 

- [535] Angeli, Celestino; Borini, Stefano; Cestari, Mirko; Cimiraglia, Renzo. A Quasidegenerate Formulation of the Second Order N-Electron Valence State Perturbation Theory Approach. _J. Chem. Phys._ , **2004** , 121, 4043– 4049. DOI: 10.1063/1.1778711. 

- [536] Lang, Lucas; Sivalingam, Kantharuban; Neese, Frank. The Combination of Multipartitioning of the Hamiltonian with Canonical Van Vleck Perturbation Theory Leads to a Hermitian Variant of Quasidegenerate N- Electron Valence Perturbation Theory. _J. Chem. Phys._ , **2020** , 152 (1), 014109. DOI: 10.1063/1.5133746. 

**Bibliography** 

- [537] Guo, Yang; Sivalingam, Kantharuban; Valeev, Edward F.; Neese, Frank. SparseMaps—A Systematic Infrastructure for Reduced-Scaling Electronic Structure Methods. III. Linear-Scaling Multireference Domain-Based Pair Natural Orbital N-Electron Valence Perturbation Theory. _J. Chem. Phys._ , **2016** , 144 (9), 094111. DOI: 10.1063/1.4942769. 

- [538] Guo, Yang; Sivalingam, Kantharuban; Valeev, Edward F.; Neese, Frank. Explicitly Correlated N- Electron Valence State Perturbation Theory (NEVPT2-F12). _J. Chem. Phys._ , **2017** , 147 (6), 064110. DOI: 10.1063/1.4996560. 

- [539] Guo, Yang; Pavošević, Fabijan; Sivalingam, Kantharuban; Becker, Ute; Valeev, Edward F.; Neese, Frank. SparseMaps—A systematic infrastructure for reduced-scaling electronic structure methods. VI. Linear-scaling explicitly correlated N-electron valence state perturbation theory with pair natural orbital. _J. Chem. Phys._ , **2023** , 158 (12), 124120. DOI: 10.1063/5.0144260. 

- [540] Kong, Liguo; Valeev, Edward F. Perturbative correction for the basis set incompleteness error of completeactive-space self-consistent field. _J. Chem. Phys._ , **2010** , 133 (17), 174126. DOI: 10.1063/1.3499600. 

- [541] Dyall, Kenneth G. The choice of a zeroth‐order Hamiltonian for second‐order perturbation theory with a complete active space self‐consistent‐field reference function. _J. Chem. Phys._ , **1995** , 102 (12), 4909–4918. DOI: 10.1063/1.469539. 

- [542] Chatterjee, Koushik; Sokolov, Alexander Yu. Extended Second-Order Multireference Algebraic Diagrammatic Construction Theory for Charged Excitations. _J. Chem. Theory Comput._ , **2020** , 16 (10), 6343–6357. DOI: 10.1021/acs.jctc.0c00778. 

- [543] Zgid, Dominika; Ghosh, Debashree; Neuscamman, Eric; Chan, Garnet Kin-Lic. A Study of Cumulant Approximations to N-Electron Valence Multireference Perturbation Theory. _J. Chem. Phys._ , **2009** , 130, 194107. 

- [544] Forsberg, Niclas; Malmqvist, Per-Åke. Multiconfiguration perturbation theory with imaginary level shift. _Chem. Phys. Lett._ , **1997** , 274 (1–3), 196–204. DOI: 10.1016/S0009-2614(97)00669-6. 

- [545] Guo, Sheng; Watson, Mark A.; Hu, Weifeng; Sun, Qiming; Chan, Garnet Kin-Lic. N-Electron Valence State Perturbation Theory Based on a Density Matrix Renormalization Group Reference Function, with Applications to the Chromium Dimer and a Trimer Model of Poly(p-Phenylenevinylene). _J. Chem. Theory Comput._ , **2016** , 12 (4), 1583–1591. DOI: 10.1021/acs.jctc.5b01225. 

- [546] Khedkar, Abhishek; Roemelt, Michael. Active Space Selection Based on Natural Orbital Occupation Numbers from N-Electron Valence Perturbation Theory. _J. Chem. Theory Comput._ , **2019** , 15, 3522–3536. 

- [547] Domingo, A.; Carvajal, M.-A.; de Graaf, C.; Sivalingam, K.; Neese, F.; Angeli, C. _Theor. Chem. Acc._ , **2012** , 131 (9), 1264. 

- [548] Angeli, C.; Borini, S.; Cestari, M.; Cimigraglia, R. A quasidegenerate formulation of the second order n-electron valence state perturbation theory approach. _J. Chem. Phys._ , **2004** , 121, 4043. DOI: 10.1063/1.1778711. 

- [549] Shavir, I.; Redmon, L. T. _J. Chem. Phys._ , **1980** , 73, 5711. 

- [550] Brandow, B.H.”. _Effective Interactions and Operators in Nuclei_ . Volume 40. Springer, **1974** . 

- [551] Andersson, Kerstin.; Malmqvist, Per Aake.; Roos, Bjoern O.; Sadlej, Andrzej J.; Wolinski, Krzysztof. SecondOrder Perturbation Theory with a CASSCF Reference Function. _J. Phys. Chem._ , **1990** , 94, 5483–5488. DOI: 10.1021/j100377a012. 

- [552] Roos, Björn O.; Andersson, Kerstin. Multiconfigurational Perturbation Theory with Level Shift — the Cr2 Potential Revisited. _Chem. Phys. Lett._ , **1995** , 245, 215–223. DOI: 10.1016/0009-2614(95)01010-7. 

- [553] Forsberg, Niclas; Malmqvist, Per-Å ke. Multiconfiguration Perturbation Theory with Imaginary Level Shift. _Chem. Phys. Lett._ , **1997** , 274, 196–204. DOI: 10.1016/S0009-2614(97)00669-6. 

- [554] Fdez. Galván, Ignacio; Vacher, Morgane; Alavi, Ali; Angeli, Celestino; Aquilante, Francesco; Autschbach, Jochen; Bao, Jie J.; Bokarev, Sergey I.; Bogdanov, Nikolay A.; Carlson, Rebecca K.; Chibotaru, Liviu F.; Creutzberg, Joel; Dattani, Nike; Delcey, Mickaël G.; Dong, Sijia S.; Dreuw, Andreas; Freitag, Leon; Frutos, Luis Manuel; Gagliardi, Laura; Gendron, Frédéric; Giussani, Angelo; González, Leticia; Grell, Gilbert; Guo, Meiyuan; Hoyer, Chad E.; Johansson, Marcus; Keller, Sebastian; Knecht, Stefan; Kovačević, Goran; Källman, Erik; Manni, Giovanni Li; Lundberg, Marcus; Ma, Yingjin; Mai, Sebastian; Malhado, João Pedro; Malmqvist, Per Åke; Marquetand, Philipp; Mewes, Stefanie A.; Norell, Jesper; Olivucci, Massimo; Oppel, 

**Bibliography** 

Markus; Phung, Quan Manh; Pierloot, Kristine; Plasser, Felix; Reiher, Markus; Sand, Andrew M.; Schapiro, Igor; Sharma, Prachi; Stein, Christopher J.; Sørensen, Lasse Kragh; Truhlar, Donald G.; Ugandi, Mihkel; Ungur, Liviu; Valentini, Alessio; Vancoillie, Steven; Veryazov, Valera; Weser, Oskar; Wesołowski, Tomasz A.; Widmark, Per-Olof; Wouters, Sebastian; Zech, Alexander; Zobel, J. Patrick; Lindh, Roland. OpenMolcas: From Source Code to Insight. _J. Chem. Theory Comput._ , **2019** , 15 (11), 5925–5964. 

- [555] Kepenekian, Mikaël; Robert, Vincent; Le Guennic, Boris. What Zeroth-Order Hamiltonian for CASPT2 Adiabatic Energetics of Fe(II)N6 Architectures? _J. Chem. Phys._ , **2009** , 131, 114702. DOI: 10.1063/1.3211020. 

- [556] Zobel, J. Patrick; Nogueira, Juan J.; González, Leticia. The IPEA Dilemma in CASPT2. _Chem. Sci._ , **2017** , 8 (2), 1482–1499. DOI: 10.1039/C6SC03759C. 

- [557] Kollmar, Christian; Sivalingam, Kantharuban; Neese, Frank. An Alternative Choice of the Zeroth-Order Hamiltonian in CASPT2 Theory. _J. Chem. Phys._ , **2020** , 152 (21), 214110. DOI: 10.1063/5.0010019. 

- [558] Shiozaki, Toru; Győrffy, Werner; Celani, Paolo; Werner, Hans-Joachim. Communication: Extended MultiState Complete Active Space Second-Order Perturbation Theory: Energy and Nuclear Gradients. _J. Chem. Phys._ , **2011** , 135, 081106–081106–4. 

- [559] Pernal, Katarzyna. Electron correlation from the adiabatic connection for multireference wave functions. _Phys. Rev. Lett._ , **2018** , 120 (1), 013001. DOI: 10.1103/PhysRevLett.120.013001. 

- [560] Pastorczak, Ewa; Pernal, Katarzyna. Correlation energy from the adiabatic connection formalism for complete active space wave functions. _J. Chem. Theory Comput._ , **2018** , 14 (7), 3493–3503. DOI: 10.1021/acs.jctc.8b00213. 

- [561] Guo, Yang; Pernal, Katarzyna. Approximation to Second Order N-Electron Valence State Perturbation Theory: Limiting the Wave Function within Singles. _J. Chem. Theory Comput._ , **2025** , 21 (11), 5545–5558. DOI: 10.1021/acs.jctc.5c00582. 

- [562] Guo, Yang; Pernal, Katarzyna. Spinless formulation of linearized adiabatic connection approximation and its comparison with the second order N-electron valence state perturbation theory. _Faraday Discuss._ , **2024** , 254, 332–358. DOI: 10.1039/D4FD00054D. 

- [563] Li Manni, Giovanni; Carlson, Rebecca K.; Luo, Sijie; Ma, Dongxia; Olsen, Jeppe; Truhlar, Donald G.; Gagliardi, Laura. Multiconfiguration Pair-Density Functional Theory. _J. Chem. Theory Comput._ , **2014** , 10 (9), 3669–3680. PMID: 26588512. DOI: 10.1021/ct500483t. 

- [564] Becke, A. D.; Savin, A.; Stoll, H. Extension of the local-spin-density exchange-correlation approximation to multiplet states. _Theor. Chim. Acta_ , **1995** , 91 (3), 147–156. DOI: 10.1007/BF01114982. 

- [565] Rodrigues, Gabriel L. S.; Scott, Mikael; Delcey, Mickael G. Multiconfigurational Pair-Density Functional Theory Is More Complex than You May Think. _J. Phys. Chem. A_ , **2023** , 127 (44), 9381–9388. DOI: 10.1021/acs.jpca.3c05663. 

- [566] Scott, Mikael; Rodrigues, Gabriel L. S.; Li, Xin; Delcey, Mickael G. Variational Pair-Density Functional Theory: Dealing with Strong Correlation at the Protein Scale. _J. Chem. Theory Comput._ , **2024** , 20 (6), 2423– 2432. PMID: 38217859. DOI: 10.1021/acs.jctc.3c01240. 

- [567] Fromager, Emmanuel; Toulouse, Julien; Jensen, Hans Jørgen Aa. On the universality of the long-/short-range separation in multiconfigurational density-functional theory. _J. Chem. Phys._ , **2007** , 126 (7), 074111. DOI: 10.1063/1.2566459. 

- [568] Hedegård, Erik Donovan; Toulouse, Julien; Jensen, Hans Jørgen Aagaard. Multiconfigurational shortrange density-functional theory for open-shell systems. _J. Chem. Phys._ , **2018** , 148 (21), 214103. DOI: 10.1063/1.5013306. 

- [569] Paziani, Simone; Moroni, Saverio; Gori-Giorgi, Paola; Bachelet, Giovanni B. Local-spin-density functional for multideterminant density functional theory. _Phys. Rev. B_ , **2006** , 73, 155111. DOI: 10.1103/PhysRevB.73.155111. 

- [570] Goll, Erich; Werner, Hans-Joachim; Stoll, Hermann. A short-range gradient-corrected density functional in long-range coupled-cluster calculations for rare gas dimers. _Phys. Chem. Chem. Phys._ , **2005** , 7, 3917–3923. DOI: 10.1039/B509242F. 

**Bibliography** 

- [571] Goll, Erich; Werner, Hans-Joachim; Stoll, Hermann; Leininger, Thierry; Gori-Giorgi, Paola; Savin, Andreas. A short-range gradient-corrected spin density functional in combination with long-range coupledcluster methods: Application to alkali-metal rare-gas dimers. _Chem. Phys._ , **2006** , 329 (1), 276 – 282. DOI: 10.1016/j.chemphys.2006.05.020. 

- [572] Helmich-Paris, Benjamin; Kjellgren, Erik Rosendahl; Jensen, Hans Jørgen Aa. Excited-state methods based on state-averaged long-range CASSCF short-range DFT. _Phys. Chem. Chem. Phys._ , **2025** , 27, 15331–15349. DOI: 10.1039/D5CP00881F. 

- [573] Pedersen, Jesper Kielberg. _Description of correlation and relativistic effects in calculations of molecular properties_ . PhD thesis, University of Southern Denmark, **2004** . 

- [574] Hedegård, Erik Donovan; Knecht, Stefan; Kielberg, Jesper Skau; Jensen, Hans Jørgen Aagaard; Reiher, Markus. Density matrix renormalization group with efficient dynamical electron correlation through range separation. _J. Chem. Phys._ , **2015** , 142 (22), 224108. DOI: 10.1063/1.4922295. 

- [575] Neese, Frank; Petrenko, Taras; Ganyushin, Dmitry; Olbrich, Gottfried. Advanced Aspects of Ab Initio Theoretical Optical Spectroscopy of Transition Metal Complexes: Multiplets, Spin-Orbit Coupling and Resonance Raman Intensities. _Coordin. Chem. Rev._ , **2007** , 251 (3-4), 288–327. DOI: 10.1016/j.ccr.2006.05.019. 

- [576] Langhoff, S. R.; Davidson, E. R. Configuration Interaction Calculations on the Nitrogen Molecule. _Int. J. Quantum Cherm._ , **1974** , 8, 61. 

- [577] Davidson, E. R.; Silver, D. W. Size consistency in the dilute helium gas electronic structure. _Chem. Phys. Lett._ , **1977** , 52 (3), 403–406. 

- [578] Siegbahn, P. E. M. Multiple Substitution Effects in Configuration Interaction Calculations. _Chem. Phys. Lett._ , **1978** , 55 (2), 386–394. 

- [579] Pople, J. A.; Seeger, R.; Krishnan, R. Variational configuration interaction methods and comparison with perturbation theory. _Int. J. Quantum Chem._ , **1977** , 12 (S11), 149–163. DOI: 10.1002/qua.560120820. 

- [580] Duch, Wl/odzisl/aw; Diercksen, Geerd H. F. Size‐extensivity corrections in configuration interaction methods. _J. Chem. Phys._ , **1994** , 101 (4), 3018–3030. DOI: 10.1063/1.467615. 

- [581] Retegan, Marius; Cox, Nicholas; Pantazis, Dimitrios A.; Neese, Frank. A First-Principles Approach to the Calculation of the on-Site Zero-Field Splitting in Polynuclear Transition Metal Complexes. _Inorg. Chem._ , **2014** , 53 (21), 11785–11793. DOI: 10.1021/ic502081c. 

- [582] Neese, F. _Chem. Phys. Lett._ , **2003** , 380, 721–728. 

- [583] Maganas, Dimitrios; Sottini, Silvia; Kyritsis, Panayotis; Groenen, Edgar J. J.; Neese, Frank. Theoretical Analysis of the Spin Hamiltonian Parameters in Co(II)S₄ Complexes, Using Density Functional Theory and Correlated ab initio Methods. _Inorg. Chem._ , **2011** , 50 (18), 8741–8754. DOI: 10.1021/ic200299y. 

- [584] Jiang, Shang-Da; Maganas, Dimitrios; Levesanos, Nikolaos; Ferentinos, Eleftherios; Haas, Sabrina; Thirunavukkuarasu, Komalavalli; Krzystek, Jurek; Dressel, Martin; Bogani, Lapo; Neese, Frank; Kyritsis, Panayotis. Direct Observation of Very Large Zero-Field Splitting in a Tetrahedral Ni(II)Se₄ Coordination Complex. _J. Am. Chem. Soc._ , **2015** , 137 (40), 12923–12928. DOI: 10.1021/jacs.5b06716. 

- [585] Ganyushin, D.; Neese, F. _J. Chem. Phys._ , **2008** , 128, 114117. 

- [586] Maganas, Dimitrios; Kowalska, Joanna K.; Nooijen, Marcel; DeBeer, Serena; Neese, Frank. Comparison of Multireference Ab Initio Wavefunction Methodologies for X-Ray Absorption Edges: A Case Study on [Fe(II/III)Cl₄]²⁻/¹⁻ Molecules. _J. Chem. Phys._ , **2019** , 150 (10), 104106. DOI: 10.1063/1.5051613. 

- [587] Pollock, Christopher J.; Delgado-Jaime, Mario Ulises; Atanasov, Mihail; Neese, Frank; DeBeer, Serena. Kβ Mainline X-Ray Emission Spectroscopy as an Experimental Probe of Metal–Ligand Covalency. _J. Am. Chem. Soc._ , **2014** , 136 (26), 9453–9463. DOI: 10.1021/ja504182n. 

- [588] Datta, Dipayan; Kong, Liguo; Nooijen, Marcel. A State-Specific Partially Internally Contracted Multireference Coupled Cluster Approach. _J. Chem. Phys._ , **2011** , 134 (21), 214116. DOI: 10.1063/1.3592494. 

- [589] Datta, Dipayan; Nooijen, Marcel. Multireference Equation-of-Motion Coupled Cluster Theory. _J. Chem. Phys._ , **2012** , 137 (20), 204107. DOI: 10.1063/1.4766361. 

- [590] Demel, Ondrej; Datta, Dipayan; Nooijen, Marcel. Additional Global Internal Contraction in Variations of Multireference Equation of Motion Coupled Cluster Theory. _J. Chem. Phys._ , **2013** , 138 (13), 134108. 

**Bibliography** 

- [591] Nooijen, Marcel; Demel, Ondrej; Datta, Dipayan; Kong, Liguo; Shamasundar, K. R.; Lotrich, V.; Huntington, Lee M.; Neese, Frank. Communication: Multireference Equation of Motion Coupled Cluster: A Transform and Diagonalize Approach to Electronic Structure. _J. Chem. Phys._ , **2014** , 140 (8), 081102. 

- [592] Huntington, L. M. J.; Nooijen, M. _J. Chem. Phys._ , **2015** , 142, 194111. 

- [593] Huntington, L. M. J.; Nooijen, M. _J. Chem. Theory Comput._ , **2016** , 12, 114. 

- [594] Liu, Z.; Demel, O.; Nooijen, M. Multireference Equation of Motion Coupled Cluster Study of Atomic Excitation Spectra of First-Row Transition Metal Atoms Cr, Mn, Fe and Co. _J. Mol. Spectrosc._ , **2015** , 311, 54. 

- [595] Liu, Z.; Huntington, L. M. J.; Nooijen, M. Application of the multireference equation of motion coupled cluster method, including spin–orbit coupling, to the atomic spectra of Cr, Mn, Fe and Co. _Mol. Phys._ , **2015** , 113 (19-20), 2999–3013. DOI: 10.1080/00268976.2015.1063730. 

- [596] Lechner, Marvin H.; Izsák, Róbert; Nooijen, Marcel; Neese, Frank. A Perturbative Approach to Multireference Equation-of-Motion Coupled Cluster. _Mol. Phys._ , **2021** , 119 (17-18), e1939185. DOI: 10.1080/00268976.2021.1939185. 

- [597] Mukherjee, D. Normal Ordering and a Wick-like Reduction Theorem for Fermions with Respect to a Multi-Determinantal Reference State. _Chem. Phys. Lett._ , **1997** , 274, 561–568. DOI: 10.1016/S00092614(97)00714-8. 

- [598] Kutzelnigg, Werner; Mukherjee, Debashis. Normal order and extended Wick theorem for a multiconfiguration reference wave function. _J. Chem. Phys._ , **1997** , 107 (2), 432–449. DOI: 10.1063/1.474405. 

- [599] National Institute of Standards and Technology (NIST) Atomic Spectra Database. 

- [600] Nave, G.; Johansson, S.; Learner, R. C. M.; Thorne, A. P.; Brault, J. W. _Astrophys. J., Suppl. Ser._ , **1994** , 94, 221. 

- [601] Pathak, Shubhrodeep; Lang, Lucas; Neese, Frank. A Dynamic Correlation Dressed Complete Active Space Method: Theory, Implementation, and Preliminary Applications. _J. Chem. Phys._ , **2017** , 147, 234109. 

- [602] Maurice, Rémi; Bastardis, Roland; de Graaf, Coen; Suaud, Nicolas; Mallah, Talal; Guihéry, Nathalie. Universal Theoretical Approach to Extract Anisotropic Spin Hamiltonians. _J. Chem. Theory Comput._ , **2009** , 5 (11), 2977–2984. DOI: 10.1021/ct900365q. 

- [603] Li, H.; Jensen, J. H. Partial Hessian vibrational analysis: The localization of the molecular vibrational energy and entropy. _Theor. Chem. Acc._ , **2002** , 107 (4), 211–219. DOI: 10.1007/s00214-001-0317-7. 

- [604] Steinbach, Peter J.; Brooks, Bernard R. New Spherical-Cutoff Methods for Long-Range Forces in Macromolecular Simulation. _J. Comput. Chem._ , **1994** , 15 (7), 667–683. DOI: 10.1002/jcc.540150702. 

- [605] Essman, Ulrich; Pererea, Lalith; Berkowitz, Max L.; Darden, Tom; Lee, Hsing; Pedersen, Lee G. A smooth particle mesh Ewald method. _J. Chem. Phys._ , **1995** , 103 (19), 8577–8593. DOI: 10.1063/1.470117. 

- [606] Wennberg, Christian L.; Murtola, Teemu; Hess, Berk; Lindahl, Erik. Lennard-Jones Lattice Summation in Bilayer Simulations Has Critical Effects on Surface Tension and Lipid Properties. _J. Chem. Theory Comput._ , **2013** , 9 (8), 3527–3537. DOI: 10.1021/ct400140n. 

- [607] Wennberg, Christian L.; Murtola, Teemu; Páll, Szilárd; Abraham, Mark J.; Hess, Berk; Lindahl, Erik. DirectSpace Corrections Enable Fast and Accurate Lorentz-Berthelot Combination Rule Lennard-Jones Lattice Summation. _J. Chem. Theory Comput._ , **2015** , 11 (12), 5737–5746. DOI: 10.1021/acs.jctc.5b00726. 

- [608] Schlegel, H. B. In Lawley, K. P., editor, _Advances in Chemical Physics: Ab Initio Methods in Quantum Chemistry, Part I_ , volume 67, pages 249. John Wiley and Sons, **1987** . 

- [609] Schlegel, H. B. In Yarkony, D. R., editor, _Modern Electronic Structure Theory_ , pages 459. World Scientific, **1995** . 

- [610] Schlegel, H. B. In Schleyer, P. v. R., editor, _Encyclopedia of Computational Chemistry_ , pages 1136. John Wiley and Sons, **1998** . 

- [611] Eckert, F.; Pulay, P.; Werner, H. J. _J. Comput. Chem._ , **1997** , 12, 1473. 

- [612] Horn, H.; Wei, H.; Häser, M.; Ehrig, M.; Ahlrichs, R. _J. Comput. Chem._ , **1991** , 12, 1058. 

**Bibliography** 

- [613] Baker, J. An algorithm for the location of transition states. _J. Comput. Chem._ , **1986** , 7, 385. DOI: 10.1002/jcc.540070402. 

- [614] Ribas-Arino, Jordi; Marx, Dominik. Covalent Mechanochemistry: Theoretical Concepts and Computational Tools with Applications to Molecular Nanomechanics. _Chem. Rev._ , **2012** , 112 (10), 5412–5487. DOI: 10.1021/cr200399q. 

- [615] Hess, B.; Kutzner, C.; van der Spoel, D.; Lindahl, E. _J. Chem. Theory Comput._ , **2008** , 4, 435. 

- [616] Harvey, J. N.; Aschi, M.; Schwarz, H.; Koch, W. _Theor. Chem. Acc._ , **1998** , 99, 95. 

- [617] Mills, G.; Jónsson, H.; Schenter, G. K. Reversible Work Transition State Theory: Application to Dissociative Adsorption of Hydrogen. _Surf. Sci._ , **1995** , 324 (2-3), 305–337. DOI: 10.1016/0039-6028(94)00731-4. 

- [618] Jónsson, H.; Mills, G.; Jacobsen, K.W. _Classical and Quantum Dynamics in Condensed Phase Simulations_ . World Scientific Publishing Company, **1998** . 

- [619] Henkelman, G.; Jónsson, H. Improved Tangent Estimate in the Nudged Elastic Band Method for Finding Minimum Energy Paths and Saddle Points. _J. Chem. Phys._ , **2000** , 113 (22), 9978–9985. 

- [620] Ásgeirsson, V.; B.O., Birgirsson; Bjornsson, R.; Becker, U.; Riplinger, C.; Neese, F.; Jónssson, H. Nudged Elastic Band Method for Molecular Reactions Using Energy-Weighted Springs Combined with Eigenvector Following. _J. Chem. Theory Comput._ , **2021** , 17, 4929. DOI: 10.1021/acs.jctc.1c00462. 

- [621] Zhu, Ting; Li, Ju; Samanta, Amit; Kim, Hyoung Gyu; Suresh, Subra. Interfacial Plasticity Governs Strain Rate Sensitivity and Ductility in Nanostructured Metals. _Proc. Nat. Acad. Sci._ , **2007** , 104 (9), 3031–3036. DOI: 10.1073/pnas.0611097104. 

- [622] Ásgeirsson, Vilhjálmur; Arnaldsson, Andri; Jónsson, Hannes. Efficient Evaluation of Atom Tunneling Combined with Electronic Structure Calculations. _J. Chem. Phys._ , **2018** , 148 (10), 102334. DOI: 10.1063/1.5007180. 

- [623] Henkelman, G.; Uberuaga, B.P.; Jónsson, H. A Climbing Image Nudged Elastic Band Method for Finding Saddle Points and Minimum Energy Paths. _J. Chem. Phys._ , **2000** , 113 (22), 9901–9904. 

- [624] Maras, Emile; Trushin, Oleg; Stukowski, Alexander; Ala-Nissila, Tapio; Jónsson, Hannes. Global Transition Path Search for Dislocation Formation in Ge on Si (001). _Comput. Phys. Commun._ , **2016** , 205, 13–21. DOI: 10.1016/j.cpc.2016.04.001. 

- [625] Sheppard, D.; Terrell, R.; Henkelman, G. Optimization Methods for Finding Minimum Energy Paths. _J. Chem. Phys._ , **2008** , 128 (13), 134106. 

- [626] Trygubenko, S.A.; Wales, D.J. A Doubly Nudged Elastic Band Method for Finding Transition States. _J. Chem. Phys._ , **2004** , 120 (5), 2082–2094. 

- [627] Ásgeirsson, V. _Development and Evaluation of Computational Methods for Studies of Chemical Reactions_ . University of Iceland, **2021** . 

- [628] Bitzek, Erik; Koskinen, Pekka; Gähler, Franz; Moseler, Michael; Gumbsch, Peter. Structural Relaxation Made Simple. _Phys. Rev. Lett._ , **2006** , 97 (17), 170201. DOI: 10.1103/PhysRevLett.97.170201. 

- [629] Nocedal, J. Updating Quasi-Newton Matrices with Limited Storage. _Math. Comput._ , **1980** , 35 (151), 773–782. DOI: 10.1090/S0025-5718-1980-0572855-7. 

- [630] Müller, Klaus; Brown, Leo D. Location of Saddle Points and Minimum Energy Paths by a Constrained Simplex Optimization Procedure. _Theor. Chem. Acc._ , **1979** , 53 (1), 75–93. DOI: 10.1007/BF00547608. 

- [631] Smidstrup, Søren; Pedersen, Andreas; Stokbro, Kurt; Jónsson, Hannes. Improved Initial Guess for Minimum Energy Path Calculations. _J. Chem. Phys._ , **2014** , 140 (21), 214106. DOI: 10.1063/1.4878664. 

- [632] Schmerwitz, Yorick Leonard Adrian; Ásgeirsson, Vilhjálmur; Jónsson, Hannes. Improved Initialization of Optimal Path Calculations Using Sequential Traversal over the Image-Dependent Pair Potential Surface. _J. Chem. Theory Comput._ , **2024** , 20, 155–163. DOI: 10.1021/acs.jctc.3c01111. 

- [633] Melander, Marko; Laasonen, Kari; Jónsson, Hannes. Removing External Degrees of Freedom from Transition-State Search Methods Using Quaternions. _J. Chem. Theory Comput._ , **2015** , 11 (3), 1055–1062. DOI: 10.1021/ct501103z. 

**Bibliography** 

- [634] Kairys, V.; Head, J.D. Geometry Optimization of Charged Molecules in an External Electric Field Applied to F⁻⋅H₂O and I⁻⋅H₂O. _J. Phys. Chem. A_ , **1998** , 102 (8), 1365–1370. 

- [635] E, Weinan; Ren, Weiqing; Vanden-Eijnden, Eric. String Method for the Study of Rare Events. _Phys. Rev. B_ , **2002** , 66 (5), 052301. DOI: 10.1103/PhysRevB.66.052301. 

- [636] Fischer, T. H.; Almlöf, J. _J. Phys. Chem._ , **1992** , 96, 9768. 

- [637] Dewar, M.; Healy, E.; Stewart, J. Location of transition states in reaction mechanisms. _J. Chem. Soc._ , **1984** , 80 (3), 227–233. DOI: 10.1039/F29848000227. 

- [638] Page, Michael; Doubleday, Charles; McIver, James W., Jr. Following steepest descent reaction paths. The use of higher energy derivatives with ab initio electronic structure methods. _J. Chem. Phys._ , **1990** , 93 (8), 5634–5642. DOI: 10.1063/1.459634. 

- [639] Ishida, Kazuhiro; Morokuma, Keiji; Komornicki, Andrew. The Intrinsic Reaction Coordinate. An Ab Initio Calculation for HNC\textrightarrow HCN and H-+CH4\textrightarrow CH4+H-. _J. Chem. Phys._ , **1977** , 66 (5), 2153–2156. DOI: 10.1063/1.434152. 

- [640] Hratchian, H. P.; Schlegel, H. B. Using Hessian Updating To Increase the Efficiency of a Hessian Based Predictor-Corrector Reaction Path Following Method. _J. Chem. Theory Comput._ , **2005** , 1 (1), 61–69. DOI: 10.1021/ct0499783. 

- [641] Shang, Honghui; Yang, Jinlong. The Moving-Grid Effect in the Harmonic Vibrational Frequency Calculations with Numeric Atom-Centered Orbitals. _J. Phys. Chem. A_ , **2020** , 124 (14), 2897–2906. Publisher: American Chemical Society. DOI: 10.1021/acs.jpca.0c01453. 

- [642] Herzberg, G. _Infrared and Raman Spectra_ . Van Nostrand Reinhold, **1945** . 

- [643] Gilson, Michael K.; Irikura, Karl K. Symmetry Numbers for Rigid, Flexible, and Fluxional Molecules: Theory and Applications. _J. Phys. Chem. B_ , **2010** , 114 (50), 16304–16317. DOI: 10.1021/jp110434s. 

- [644] Maeda, Satoshi; Ohno, Koichi; Morokuma, Keiji. Updated Branching Plane for Finding Conical Intersections without Coupling Derivative Vectors. _J. Chem. Theory Comput._ , **2010** , 6 (5), 1538–1545. DOI: 10.1021/ct1000268. 

- [645] de Souza, Bernardo. GOAT: A Global Optimization Algorithm for Molecules and Atomic Clusters. _Angew. Chem. Int. Ed._ , **2025** , 64 (18), e202500393. DOI: 10.1002/anie.202500393. 

- [646] Wales, David J.; Doye, Jonathan P. K. Global Optimization by Basin-Hopping and the Lowest Energy Structures of Lennard-Jones Clusters Containing up to 110 Atoms. _J. Phys. Chem. A_ , **1997** , 101 (28), 5111–5116. Publisher: American Chemical Society. DOI: 10.1021/jp970984n. 

- [647] Goedecker, Stefan. Minima hopping: An efficient search method for the global minimum of the potential energy surface of complex molecular systems. _J. Chem. Phys._ , **2004** , 120 (21), 9911–9917. Publisher: American Institute of Physics. DOI: 10.1063/1.1724816. 

- [648] Pracht, Philipp; Bohle, Fabian; Grimme, Stefan. Automated exploration of the low-energy chemical space with fast quantum chemical methods. _Phys. Chem. Chem. Phys._ , **2020** , 22 (14), 7169–7192. Publisher: The Royal Society of Chemistry. DOI: 10.1039/C9CP06869D. 

- [649] Pracht, Philipp; Grimme, Stefan. Calculation of absolute molecular entropies and heat capacities made simple. _Chem. Sci._ , **2021** , 12 (19), 6551–6568. Publisher: The Royal Society of Chemistry. DOI: 10.1039/D1SC00621E. 

- [650] Assadollahzadeh, Behnam; Schwerdtfeger, Peter. A systematic search for minimum structures of small gold clusters Aun (n=2–20) and their electronic properties. _J. Chem. Phys._ , **2009** , 131 (6), 064306. Publisher: American Institute of Physics. DOI: 10.1063/1.3204488. 

- [651] Spicher, Sebastian; Plett, Christoph; Pracht, Philipp; Hansen, Andreas; Grimme, Stefan. Automated Molecular Cluster Growing for Explicit Solvation by Efficient Force Field and Tight Binding Methods. _J. Chem. Theory Comput._ , **2022** , 18 (5), 3174–3189. Publisher: American Chemical Society. DOI: 10.1021/acs.jctc.2c00239. 

- [652] Shami, Tareq M.; El-Saleh, Ayman A.; Alswaitti, Mohammed; Al-Tashi, Qasem; Summakieh, Mhd Amen; Mirjalili, Seyedali. Particle Swarm Optimization: A Comprehensive Survey. _IEEE Access_ , **2022** , 10, 10031– 10061. DOI: 10.1109/ACCESS.2022.3142859. 

**Bibliography** 

- [653] Mulliken, R. S. Electronic Population Analysis on LCAO–MO Molecular Wave Functions. I. _J. Chem. Phys._ , **1955** , 23 (10), 1833–1840. DOI: 10.1063/1.1740588. 

- [654] Wiberg, K. B. _Tetrahedron_ , **1968** , 24, 1083. DOI: . 

- [655] Mayer, István. Charge, Bond Order and Valence in the Ab Initio SCF Theory. _Chem. Phys. Lett._ , **1983** , 97 (3), 270–274. DOI: 10.1016/0009-2614(83)80005-0. 

- [656] Mayer, I. _Int. J. Quant. Chem._ , **1984** , 26, 151. 

- [657] Mayer, I. _Theor. Chim. Acta_ , **1985** , 67, 315. 

- [658] Mayer, I. In Maksić, Z. B., editor, _Modelling of Structure and Properties of Molecules_ . John Wiley and Sons, **1987** . 

- [659] Hirshfeld, F. L. Bonded-Atom Fragments for Describing Molecular Charge Densities. _Theor. Chim. Acta_ , **1977** , 44, 129–138. 

- [660] Verstraelen, Toon; Vandenbrande, Steven; Heidar-Zadeh, Farnaz; Vanduyfhuys, Louis; Van Speybroeck, Veronique; Waroquier, Michel; W. Ayers, Paul. Minimal Basis Iterative Stockholder: Atoms in Molecules for Force-Field Development. _J. Chem. Theory Comput._ , **2016** , 12, 3894–3912. DOI: 10.1021/acs.jctc.6b00456. 

- [661] Breneman, C. M.; Wiberg, K. B. Determining atom-centered monopoles from molecular electrostatic potentials. The need for high sampling density in formamide conformational analysis. _J. Comput. Chem._ , **1990** , 11, 361–373. DOI: 10.1002/jcc.540110311. 

- [662] Bayly, Christopher I.; Cieplak, Piotr; Cornell, Wendy; Kollman, Peter A. A well-behaved electrostatic potential based method using charge restraints for deriving atomic charges: the RESP model. _The Journal of Physical Chemistry_ , **1993** , 97 (40), 10269–10280. Publisher: American Chemical Society. DOI: 10.1021/j100142a004. 

- [663] Clark, Aurora E.; Davidson, Ernest R. Local Spin. _J. Chem. Phys._ , **2001** , 115 (16), 7382–7392. DOI: 10.1063/1.1407276. 

- [664] McWeeny, R.; Kutzelnigg, W. Comparison of different independent particle model approximations. _Int. J. Quantum Chem._ , **1968** , 2 (2), 187–203. DOI: 10.1002/qua.560020207. 

- [665] Herrmann, Carmen; Reiher, Markus; Hess, Bernd A. Comparative Analysis of Local Spin Definitions. _J. Chem. Phys._ , **2005** , 122 (3), 034102. DOI: 10.1063/1.1829050. 

- [666] Bohmann, Jonathan A.; Weinhold, Frank; Farrar, Thomas C. Natural Chemical Shielding Analysis of Nuclear Magnetic Resonance Shielding Tensors from Gauge-Including Atomic Orbital Calculations. _J. Chem. Phys._ , **1997** , 107 (4), 1173–1184. DOI: 10.1063/1.474464. 

- [667] Grimme, S.; Hansen, A. A Practicable Real-Space Measure and Visualization of Static Electron-Correlation Effects. _Angew. Chem. Int. Ed._ , **2015** , 54, 12308–12313. 

- [668] Clark, D. E. What Has Polar Surface Area Ever Done for Drug Discovery? _Future Med. Chem._ , **2011** , 3, 469–484. DOI: 10.4155/fmc.11.1. 

- [669] Roemelt, M.; Neese, F. Excited States of Large Open-Shell Molecules: An Efficient, General, and SpinAdapted Approach Based on a Restricted Open-Shell Ground State Wave function. _J. Phys. Chem. A_ , **2013** , 117, 3069–3082. DOI: 10.1021/jp3126126. 

- [670] Roemelt, Michael; Maganas, Dimitrios; DeBeer, Serena; Neese, Frank. Excited States of Large Open-Shell Molecules: An Efficient, General, and Spin-Adapted Approach Based on a Restricted Open-Shell Ground State Wave function. _J. Chem. Phys._ , **2013** , 138, 204101. DOI: 10.1063/1.4804607. 

- [671] Leyser da Costa Gouveia, Tiago; Maganas, Dimitrios; Neese, Frank. General Spin-Restricted Open-Shell Configuration Interaction Approach: Application to Metal K-Edge X-ray Absorption Spectra of Ferro- and Antiferromagnetically Coupled Dimers. _The Journal of Physical Chemistry A_ , **2025** , 129 (1), 330–345. DOI: 10.1021/acs.jpca.4c05228. 

- [672] Yeager, Danny L.; Jørgensen, Poul. A Multiconfigurational Time-Dependent Hartree–Fock Approach. _Chem. Phys. Lett._ , **1979** , 65, 77–80. 

- [673] Jørgensen, Poul; Jensen, Hans Jørgen Aagaard; Olsen, Jeppe. Linear Response Calculations for Large Scale Multiconfiguration Self-Consistent Field Wave Functions. _J. Chem. Phys._ , **1988** , 89 (6), 3654–3661. 

**Bibliography** 

- [674] Helmich-Paris, Benjamin. CASSCF Linear Response Calculations for Large Open-Shell Molecules. _J. Chem. Phys._ , **2019** , 150 (17), 174121. DOI: 10.1063/1.5092613. 

- [675] Martin, Richard L. Natural Transition Orbitals. _J. Chem. Phys._ , **2003** , 118 (11), 4775–4777. DOI: 10.1063/1.1558471. 

- [676] Helmich-Paris, Benjamin. Benchmarks for Electronically Excited States with CASSCF Methods. _J. Chem. Theory Comput._ , **2019** , 15 (7), 4170–4179. DOI: 10.1021/acs.jctc.9b00325. 

- [677] Berraud-Pache, Romain; Neese, Frank; Bistoni, Giovanni; Izsák, Róbert. Unveiling the Photophysical Properties of Boron-Dipyrromethene Dyes Using a New Accurate Excited State Coupled Cluster Method. _J. Chem. Theory Comput._ , **2020** , 16 (1), 564–575. DOI: 10.1021/acs.jctc.9b00559. 

- [678] Sirohiwal, Abhishek; Berraud-Pache, Romain; Neese, Frank; Izsák, Róbert; Pantazis, Dimitrios A. Accurate Computation of the Absorption Spectrum of Chlorophyll a with Pair Natural Orbital Coupled Cluster Methods. _J. Phys. Chem. B_ , **2020** , 124 (40), 8761–8771. DOI: 10.1021/acs.jpcb.0c05761. 

- [679] Dittmer, Anneke; Izsák, Róbert; Neese, Frank; Maganas, Dimitrios. Accurate Band Gap Predictions of Semiconductors in the Framework of the Similarity Transformed Equation of Motion Coupled Cluster Theory. _Inorg. Chem._ , **2019** , 58 (14), 9303–9315. DOI: 10.1021/acs.inorgchem.9b00994. 

- [680] de Souza, Bernardo; Neese, Frank; Izsak, Robert. On the Theoretical Prediction of Fluorescence Rates from First Principles Using the Path Integral Approach. _J. Chem. Phys._ , **2018** , 148 (3), 034104. DOI: 10.1063/1.5010895. 

- [681] de Souza, Bernardo; Farias, Giliandro; Neese, Frank; Izsak, Robert. Predicting Phosphorescence Rates of Light Organic Molecules Using Time-Dependent Density Functional Theory and the Path Integral Approach to Dynamics. _J. Chem. Theory Comput._ , **2019** , 15 (3), 1896–1904. DOI: 10.1021/acs.jctc.8b00841. 

- [682] Santoro, Fabrizio; Improta, Roberto; Lami, Alessandro; Bloino, Julien; Barone, Vincenzo. Effective method to compute Franck-Condon integrals for optical spectra of large molecules in solution. _J. Chem. Phys._ , **2007** , 126 (8), 084509. DOI: 10.1063/1.2437197. 

- [683] Duschisnky, F. _Acta Physicochim. URSS_ , **1937** , 7, 551. 

- [684] Strickler, S. J.; Berg, Robert A. Relationship between Absorption Intensity and Fluorescence Lifetime of Molecules. _J. Chem. Phys._ , **1962** , 37 (4), 814–822. DOI: 10.1063/1.1733166. 

- [685] Serpa, Carlos; Arnaut, Luis G.; Formosinho, Sebastião J.; Naqvi, K. Razi. Calculation of Triplet– Triplet Energy Transfer Rates from Emission and Absorption Spectra. The Quenching of Hemicarcerated Triplet Biacetyl by Aromatic Hydrocarbons. _Photochem. Photobiol. Sci._ , **2003** , 2 (5), 616–623. DOI: 10.1039/B300049D. 

- [686] Mori, K.; Goumans, T. P. M.; van Lenthe, E.; Wang, F. Predicting Phosphorescent Lifetimes and Zero-Field Splitting of Organometallic Complexes with Time-Dependent Density Functional Theory Including Spin– Orbit Coupling. _Phys. Chem. Chem. Phys._ , **2014** , 16 (28), 14523–14530. DOI: 10.1039/C3CP55438D. 

- [687] Montalti, Marco; Credi, Alberto; Prodi, Luca; Gandolfi, M. Teresa. _Handbook of Photochemistry, Third Edition_ . CRC Press, 3 edition edition, 02 **2006** . ISBN 978-0-8247-2377-4. 

- [688] Hunter, T. F.; Wyatt, R. F. Intersystem Crossing in Anthracene. _Chem. Phys. Lett._ , **1970** , 6 (3), 221–224. DOI: 10.1016/0009-2614(70)80224-X. 

- [689] de Souza, Bernardo; Farias, Giliandro; Neese, Frank; Izsak, Robert. Efficient Simulation of Overtones and Combination Bands in Resonant Raman Spectra. _J. Chem. Phys._ , **2019** , 150 (21), 044105. DOI: 10.1063/1.5099247. 

- [690] Long, Derek A. _The Raman Effect: A Unified Treatment of the Theory of Raman Scattering by Molecules_ . Wiley, 1 edition edition, 11 **2001** . ISBN 978-0-471-49028-9. 

- [691] Tripathi, G. N. R.; Schuler, Robert H. The Resonance Raman Spectrum of Phenoxyl Radical. _J. Chem. Phys._ , **1984** , 81 (1), 113–121. DOI: 10.1063/1.447373. 

- [692] Shafei, Rami; Hamano, Ai; Gourlaouen, Christophe; Maganas, Dimitrios; Takano, Keiko; Daniel, Chantal; Neese, Frank. Theoretical spectroscopy for unraveling the intensity mechanism of the optical and photoluminescent spectra of chiral Re(I) transition metal complexes. _J. Chem. Phys._ , **2023** , 159 (8), 084102. 

**Bibliography** 

- [693] Hodecker, Manuel; Biczysko, Malgorzata; Dreuw, Andreas; Barone, Vincenzo. Simulation of Vacuum UV Absorption and Electronic Circular Dichroism Spectra of Methyl Oxirane: The Role of Vibrational Effects. _J. Chem. Theory Comput._ , **2016** , 12 (6), 2820–2833. DOI: 10.1021/acs.jctc.6b00121. 

- [694] Crassous, Jeanne. _Circularly Polarized Luminescence in Helicene and Helicenoid Derivatives_ , pages 53–97. Springer Singapore, Singapore, **2020** . DOI: 10.1007/978-981-15-2309-0_4. 

- [695] Nishimura, Hidetaka; Tanaka, Kazuo; Morisaki, Yasuhiro; Chujo, Yoshiki; Wakamiya, Atsushi; Murata, Yasujiro. Oxygen-Bridged Diphenylnaphthylamine as a Scaffold for Full-Color Circularly Polarized Luminescent Materials. _J. Org. Chem._ , **2017** , 82 (10), 5242–5249. DOI: 10.1021/acs.joc.7b00511. 

- [696] Foglia, Nicolás; De Souza, Bernardo; Maganas, Dimitrios; Neese, Frank. Including vibrational effects in magnetic circular dichroism spectrum calculations in the framework of excited state dynamics. _J. Chem. Phys._ , **2023** , 158 (15), 154108. DOI: 10.1063/5.0144845. 

- [697] Cerezo, Javier; Zuniga, José; Requena, Alberto; Avila Ferrer, Francisco J.; Santoro, Fabrizio. Harmonic Models in Cartesian and Internal Coordinates to Simulate the Absorption Spectra of Carotenoids at Finite Temperatures. _J. Chem. Theory Comput._ , **2013** , 9 (11), 4947–4958. DOI: 10.1021/ct4005849. 

- [698] Jr, E. Bright Wilson; Decius, J. C.; Cross, Paul C. _Molecular Vibrations: The Theory of Infrared and Raman Vibrational Spectra_ . Dover Publications, revised ed. edition edition, 03 **1980** . ISBN 978-0-486-63941-3. 

- [699] Baker, Jon. Constrained Optimization in Delocalized Internal Coordinates. _J. Comput. Chem._ , **1997** , 18 (8), 1079–1095. DOI: 10.1002/(SICI)1096-987X(199706)18:8<1079::AID-JCC12>3.0.CO;2-8. 

- [700] Reimers, Jeffrey R. A Practical Method for the Use of Curvilinear Coordinates in Calculations of NormalMode-Projected Displacements and Duschinsky Rotation Matrices for Large Molecules. _J. Chem. Phys._ , **2001** , 115 (20), 9103–9109. DOI: 10.1063/1.1412875. 

- [701] Swart, Marcel; Matthias Bickelhaupt, F. Optimization of Strong and Weak Coordinates. _Int. J. Quantum Chem._ , **2006** , 106 (12), 2536–2544. DOI: 10.1002/qua.21049. 

- [702] Lindh, Roland; Bernhardsson, Anders; Schütz, Martin. Force-Constant Weighted Redundant Coordinates in Molecular Geometry Optimizations. _Chem. Phys. Lett._ , **1999** , 303 (5), 567–575. DOI: 10.1016/S00092614(99)00247-X. 

- [703] Sando, Gerald M.; Spears, Kenneth G. Ab Initio Computation of the Duschinsky Mixing of Vibrations and Nonlinear Effects. _J. Phys. Chem. A_ , **2001** , 105 (22), 5326–5333. DOI: 10.1021/jp004230b. 

- [704] Dymarsky, Anatoly Y.; Kudin, Konstantin N. Computation of the Pseudorotation Matrix to Satisfy the Eckart Axis Conditions. _J. Chem. Phys._ , **2005** , 122 (12), 124103. DOI: 10.1063/1.1864872. 

- [705] Petrenko, Taras; Kossmann, Simone; Neese, Frank. Efficient Time-Dependent Density Functional Theory Approximations for Hybrid Density Functionals: Analytical Gradients and Parallelization. _J. Chem. Phys._ , **2011** , 134 (5), 054116. DOI: 10.1063/1.3533441. 

- [706] Neese, F. _J. Biol. Inorg. Chem._ , **2006** , 11, 702. 

- [707] Neese, F. _Coord. Chem. Rev._ , **2009** , 253, 526. 

- [708] Izsák, Róbert; Neese, Frank. An Overlap Fitted Chain of Spheres Exchange Method. _J. Chem. Phys._ , **2011** , 135, 144105. DOI: 10.1063/1.3644029. 

- [709] Petrenko, T.; Kossmann, S.; Neese, F. _J. Chem. Phys._ , **2011** , 134, 054116. 

- [710] Casanova, David; Krylov, Anna I. Spin-Flip Methods in Quantum Chemistry. _Phys. Chem. Chem. Phys._ , **2020** , 22 (8), 4326–4342. DOI: 10.1039/C9CP06507E. 

- [711] Clark, Aurora E.; Davidson, Ernest R. P-Benzyne Derivatives That Have Exceptionally Small Singlet-Triplet Gaps and Even a Triplet Ground State. _J. Org. Chem._ , **2003** , 68 (9), 3387–3396. DOI: 10.1021/jo026824b. 

- [712] Cammi, Roberto; Mennucci, Benedetta; Tomasi, Jacopo. Fast Evaluation of Geometries and Properties of Excited Molecules in Solution: A Tamm-Dancoff Model with Application to 4-Dimethylaminobenzonitrile. _J. of Phys. Chem. A_ , **2000** , 104 (23), 5631–5637. DOI: 10.1021/jp000156l. 

- [713] Grimme, S. A simplified Tamm–Dancoff density functional approach for the electronic excitation spectra of very large molecules. _J. Chem. Phys._ , **2013** , 138, 244104. DOI: 10.1063/1.4811330. 

**Bibliography** 

- [714] Bannwarth, C.; Grimme, S. A simplified time-dependent density functional theory approach for electronic ultraviolet and circular dichroism spectra of very large molecules. _Comp. Theor. Chem._ , **2014** , 1040 –1041, 45–53. DOI: 10.1016/j.comptc.2014.02.023. 

- [715] Risthaus, T.; Hansen, A.; Grimme, S. _Phys. Chem. Chem. Phys._ , **2014** , 16, 14408–14419. 

- [716] Head-Gordon, M.; Rico, R. A.; Oumi, M.; Lee, T. J. _Chem. Phys. Lett._ , **1994** , 219, 21–29. 

- [717] Rhee, Young Min; Head-Gordon, Martin. _J. Phys. Chem. A_ , **2007** , 111, 5314–5326. 

- [718] Goerigk, Lars; Grimme, Stefan. _J. Chem. Phys._ , **2010** , 132, 184103. 

- [719] Casanova-Páez, M.; Goerigk, L. Assessing the Tamm–Dancoff approximation, singlet–singlet, and singlet– triplet excitations with the latest long-range corrected double-hybrid density functionals. _J. Chem. Phys._ , **2020** , 153, 064106. 

- [720] Schwabe, T.; Goerigk, L. _J. Chem. Theory Comput._ , **2017** , 13, 4307. 

- [721] Grimme, S.; Neese, F. _J. Phys. Chem._ , **2007** , 127, 154116. 

- [722] Goerigk, L. Moellmann; Grimme, S. _Phys. Chem. Chem. Phys._ , **2009** , 11, 4611. 

- [723] Di Meo, Florent; Trouillas, Pascal; Adamo, Carlo; Sancho-García, Juan C. Application of Recent DoubleHybrid Density Functionals to Low-Lying Singlet-Singlet Excitation Energies of Large Organic Compounds. _J. Chem. Phys._ , **2013** , 139, 164104. DOI: 10.1063/1.4825359. 

- [724] Hernández-Martínez, Laura; Brémond, Eric; Pérez-Jiménez, Angel J.; San-Fabián, Emilio; Adamo, Carlo; Sancho-García, Juan C. Nonempirical (double-hybrid) density functionals applied to atomic excitation energies: A systematic basis set investigation. _Int. J. Quantum Chem._ , **2020** , 120, e26193. DOI: 10.1002/qua.26193. 

- [725] DeBeer-George, S.; Petrenko, T.; Neese, F. _J. Phys. Chem. A_ , **2008** , 112, 12936. 

- [726] Sørensen, Lasse Kragh; Guo, Meiyuan; Lindh, Roland; Lundberg, Marcus. Applications to metal K preedges of transition metal dimers illustrate the approximate origin independence for the intensities in the length representation. _Mol. Phys._ , **2017** , 115 (1-2), 174–189. DOI: 10.1080/00268976.2016.1225993. 

- [727] Bernadotte, Stephan; Atkins, Andrew J.; Jacob, Christoph R. Origin-Independent Calculation of Quadrupole Intensities in X-ray Spectroscopy. _J. Chem. Phys._ , **2012** , 137, 204106. DOI: 10.1063/1.4766359. 

- [728] Holmgaard List, N. Saue, T.; Norman, P. Rotationally averaged linear absorption spectra beyond the electricdipole approximation. _Mol. Phys._ , **2017** , 115 (1-2), 63–74. DOI: 10.1080/00268976.2016.1187773. 

- [729] List, N. H.; Melin, T. R. L.; van Horn, M.; Saue, T. Beyond the electric-dipole approximation in simulations of x-ray absorption spectroscopy: Lessons from relativistic theory. _J. Chem. Phys._ , **2020** , 152 (18), 184110. DOI: 10.1063/5.0003103. 

- [730] Ray, K.; DeBeer-George, S.; Solomon, E. I.; Wieghardt, K.; Neese, F. _Chem. Eur. J._ , **2007** , 13, 2783. 

- [731] Steinmetzer, Johannes; Kupfer, Stephan; Gräfe, Stefanie. pysisyphus: Exploring potential energy surfaces in ground and excited states. _Int. J. Quantum Chem._ , **2021** , 121 (3), e26390. DOI: 10.1002/qua.26390. 

- [732] Campetella, Marco; Sanz García, Juan. Following the evolution of excited states along photochemical reaction pathways. _J. Comput. Chem._ , **2020** , 41 (12), 1156–1164. DOI: 10.1002/jcc.26162. 

- [733] Send, Robert; Furche, Filipp. First-Order Nonadiabatic Couplings from Time-Dependent Hybrid Density Functional Response Theory: Consistent Formalism, Implementation, and Performance. _J. Chem. Phys._ , **2010** , 132 (4), 044107. DOI: 10.1063/1.3292571. 

- [734] Fatehi, Shervin; Alguire, Ethan; Shao, Yihan; Subotnik, Joseph E. Analytic Derivative Couplings between Configuration-Interaction-Singles States with Built-in Electron-Translation Factors for Translational Invariance. _J. Chem. Phys._ , **2011** , 135 (23), 234105. DOI: 10.1063/1.3665031. 

- [735] Li, Zhendong; Liu, Wenjian. First-Order Nonadiabatic Coupling Matrix Elements between Excited States: A Lagrangian Formulation at the CIS, RPA, TD-HF, and TD-DFT Levels. _J. Chem. Phys._ , **2014** , 141 (1), 014110. DOI: 10.1063/1.4885817. 

**Bibliography** 

- [736] Leyser da Costa Gouveia, Tiago; Lang, Lucas; Maganas, Dimitrios; Neese, Frank. General Spin Restricted Open-Shell Configuration Interaction Singles (GS-ROCIS): Implementation of Spin–Orbit Coupling and Zeeman Operators for Calculation of Optical and X-ray Absorption and Magnetic Circular Dichroism Spectra of Magnetically Coupled Transition Metal Systems. _J. Phys. Chem. A_ , **2025** , 129 (40), 9486–9503. DOI: 10.1021/acs.jpca.5c05086. 

- [737] Neese, F.; Solomon, E. I. _Inorg. Chem._ , **1998** , 37, 6568–6582. 

- [738] Maganas, D.; DeBeer, S.; Neese, F. Pair Natural Orbital Restricted Open-Shell Configuration Interaction (PNO-ROCIS) Approach for Calculating x-Ray Absorption Spectra of Large Chemical Systems. _J. Phys. Chem. A_ , **2018** , 122 (5), 1215–1227. DOI: 10.1021/acs.jpca.7b10880. 

- [739] Plasser, F.; Wormit, M.; Dreuw, A. _J. Chem. Phys._ , **2014** , 141, 024106. 

- [740] Helmich-Paris, Benjamin. Simulating X-ray absorption spectra with complete active space self-consistent field linear response methods. _Int. J. Quantum Chem._ , **2021** , 121 (3), e26559. DOI: 10.1002/qua.26559. 

- [741] Olsen, Jeppe; Jensen, Hans Jørgen Aa.; Jørgensen, Poul. Solution of the large matrix equations which occur in response theory. _J. Comput. Phys._ , **1988** , 74 (2), 265 – 282. DOI: 10.1016/0021-9991(88)90081-2. 

- [742] Chaban, G.; Schmidt, M. W.; Gordon, M. S. Approximate second order method for orbital optimization of SCF and MCSCF wavefunctions. _Theor. Chem. Acc._ , **1997** , 97, 88–95. DOI: 10.1007/s002140050241. 

- [743] Dutta, Achintya Kumar; Neese, Frank; Izsák, Róbert. Speeding up Equation of Motion Coupled Cluster Theory with the Chain of Spheres Approximation. _J. Chem. Phys._ , **2016** , 144 (3), 034102. 

- [744] Nooijen, Marcel; Bartlett, Rodney J. A new method for excited states: Similarity transformed equation-ofmotion coupled-cluster theory. _J. Chem. Phys._ , **1997** , 106 (15), 6441–6448. DOI: 10.1063/1.474000. 

- [745] Huntington, L .M. J.; Krupička, M.; Neese, F.; Izsák, R. Similarity transformed equation of motion coupledcluster theory based on an unrestricted Hartree-Fock reference for applications to high-spin open-shell systems. _J. Chem. Phys._ , **2017** , 147, 174104. 

- [746] Casanova-Páez, M.; Neese, F. Assessment of the similarity-transformed equation of motion (STEOM) for open-shell organic and transition metal molecules. _J. Chem. Phys._ , **2024** , 161, 1444120–XXXX. DOI: 10.1063/5.0234225. 

- [747] Dutta, Achintya Kumar; Nooijen, Marcel; Neese, Frank; Izsák, Róbert. Towards a Pair Natural Orbital Coupled Cluster Method for Excited States. _J. Chem. Phys._ , **2017** , 146 (3), 034102. DOI: 10.1063/1.4974488. 

- [748] Dutta, A. K.; Nooijen, M.; Neese, F.; Izsak, R. Exploring the Accuracy of a Low Scaling Similarity Transformed Equation of Motion Method for Vertical Excitation Energies. _J. Chem. Theory Comput._ , **2018** , 14 (1), 72–91. DOI: 10.1021/acs.jctc.7b00802. 

- [749] Ghosh, Soumen; Dutta, Achintya Kumar; de Souza, Bernardo; Berraud-Pache, Romain; Izsák, Róbert. A New Density for Transition Properties within the Similarity Transformed Equation of Motion Approach. _Mol. Phys._ , **2020** , 118 (19-20), e1818858. DOI: 10.1080/00268976.2020.1818858. 

- [750] Dutta, Achintya Kumar; Neese, Frank; Izsák, Róbert. Towards a Pair Natural Orbital Coupled Cluster Method for Excited States. _J. Chem. Phys._ , **2016** , 145 (3), 034102. 

- [751] Ghosh, Soumen; Dutta, Achintya Kumar; de Souza, Bernardo; Berraud-Pache, Romain; Róbert Izsák. A New Density for Transition Properties within the Similarity Transformed Equation of Motion Approach. _Mol. Phys._ , **2020** , 0 (0), e1818858. DOI: 10.1080/00268976.2020.1818858. 

- [752] DeBeer-George, S.; Petrenko, T.; Neese, F. _Inorg. Chim. Acta_ , **2008** , 361, 965. 

- [753] Casanova-Páez, M.; Neese, F. Core-Excited States for Open-Shell Systems in SimilarityTransformed Equation-of-Motion Theory. _J. Chem. Theory Comput._ , **2025** , 21 (3), 1306–1321. DOI: 10.1021/acs.jctc.4c01181. 

- [754] Petrenko, Taras; Neese, Frank. Analysis and prediction of absorption band shapes, fluorescence band shapes, resonance Raman intensities, and excitation profiles using the time-dependent theory of electronic spectroscopy. _J. Chem. Phys._ , **2007** , 127 (16), 164319. DOI: 10.1063/1.2770706. 

- [755] Barone, Vincenzo; Biczysko, Malgorzata; Bloino, Julien. Fully Anharmonic IR and Raman Spectra of Medium-Size Molecular Systems: Accuracy and Interpretation. _Phys. Chem. Chem. Phys._ , **2014** , 16 (5), 1759– 1787. DOI: 10.1039/C3CP53413H. 

**Bibliography** 

- [756] Yagi, Kiyoshi; Hirao, Kimihiko; Taketsugu, Tetsuya; Schmidt, Michael W.; Gordon, Mark S. \emph Ab initio Vibrational State Calculations with a Quartic Force Field: Applications to H2CO, C2H4, CH3OH, CH3CCH, and C6H6. _J. Chem. Phys._ , **2004** , 121 (3), 1383–1389. DOI: 10.1063/1.1764501. 

- [757] Barnes, Loïc; Schindler, Baptiste; Compagnon, Isabelle; Allouche, Abdul-Rahman. Fast and Accurate Hybrid QM//MM Approach for Computing Anharmonic Corrections to Vibrational Frequencies. _J. Mol. Model._ , **2016** , 22 (11), 285. DOI: 10.1007/s00894-016-3135-5. 

- [758] Kesharwani, Manoj K.; Brauer, Brina; Martin, Jan M. L. Frequency and Zero-Point Vibrational Energy Scale Factors for Double-Hybrid Density Functionals (and Other Selected Methods): Can Anharmonic Force Fields Be Avoided? _J. Phys. Chem. A_ , **2015** , 119 (9), 1701–1714. DOI: 10.1021/jp508422u. 

- [759] Bec, Krzysztof B.; Huck, Christian W. Breakthrough Potential in Near-Infrared Spectroscopy: Spectra Simulation. A Review of Recent Developments. _Front. Chem._ , **2019** , 7, 48. DOI: 10.3389/fchem.2019.00048. 

- [760] Reiter, Kevin; Kühn, Michael; Weigend, Florian. Vibrational circular dichroism spectra for large molecules and molecules with heavy elements. _J. Chem. Phys._ , **2017** , 146 (5), 054102. DOI: 10.1063/1.4974897. 

- [761] Pikulová, Petra; Neese, Frank. Efficient Implementation of Analytical Raman Intensities. _J. Chem. Phys._ , **2026** , 164 (12), 124114. DOI: 10.1063/5.0314723. 

- [762] Neugebauer, J.; Reiher, M.; Kind, C.; Hess, B. A. _J. Comput. Chem._ , **2002** , 23, 895–910. 

- [763] Rappoport, Dmitrij; Furche, Filipp. Lagrangian Approach to Molecular Vibrational Raman Intensities Using Time-Dependent Hybrid Density Functional Theory. _J. Chem. Phys._ , **2007** , 126 (20), 201104. DOI: 10.1063/1.2744026. 

- [764] Cheeseman, James R.; Frisch, Michael J. Basis Set Dependence of Vibrational Raman and Raman Optical Activity Intensities. _J. Chem. Theory Comput._ , **2011** , 7 (10), 3323–3334. DOI: 10.1021/ct200507e. 

- [765] Petrenko, Taras; Sturhahn, Wolfgang; Neese, Frank. _Hyperfine Interact._ , **2007** , 175, 165. 

- [766] Petrenko, Taras; DeBeer-George, Serena; Aliaga-Alcalde, Núria; Bill, Eckhard; Mienert, Bernd; Xiao, Yuming; Guo, YiSong; Sturhahn, Wolfgang; Cramer, Stephen P.; Wieghardt, Karl; Neese, Frank. Characterization of a Genuine Iron(V)-Nitrido Species by Nuclear Resonant Vibrational Spectroscopy Coupled to Density Functional Calculations. _J. Am. Chem. Soc._ , **2007** , 129, 11053–11060. 

- [767] McLean, A. D.; Yoshimine, M. Theory of Molecular Polarizabilities. _J. Chem. Phys._ , **1967** , 47 (6), 1927– 1935. DOI: 10.1063/1.1712220. 

- [768] Elking, Dennis M.; Perera, Lalith; Duke, Robert; Darden, Thomas; Pedersen, Lee G. A finite field method for calculating molecular polarizability tensors for arbitrary multipole rank. _J. Comput. Chem._ , **2011** , 32 (15), 3283–3295. DOI: 10.1002/jcc.21914. 

- [769] Chen, Houxian; Liu, Menglin; Yan, Tianying. Molecular multipoles and (hyper)polarizabilities from the Buckingham expansion: revisited. _Commun. Theor. Phys._ , **2020** , 72 (7), 075503. DOI: 10.1088/1572-9494/ab8a0d. 

- [770] Goncharov, Vladimir A.; Varga, Kalman. Real-space, real-time calculation of dynamic hyperpolarizabilities. _J. Chem. Phys._ , **2012** , 137 (9), 094111. DOI: 10.1063/1.4749793. 

- [771] London, F. Théorie quantique des courants interatomiques dans les combinaisons aromatiques. _Phys. Radium_ , **1937** , 8 (10), 397–409. DOI: 10.1051/jphysrad:01937008010039700. 

- [772] Ditchfield, R. _J. Chem. Phys._ , **1972** , 56, 5688. 

- [773] Helgaker, T.; Jaszuński, M.; Ruud, K. _Chem. Rev._ , **1999** , 99, 293. 

- [774] Gauss, J. Molecular Properties. In Grotendorst, J., editor, _Modern Methods and Algorithms of Quantum Chemistry_ , volume 3, 541–592. John von Neumann Institute for Computing, NIC Series, **2000** . 

- [775] Mason, J. Convention for the Reporting of Nuclear Magnetic Shielding (or Shifts) Tensors Suggested by Participants in the NATO ARW on NMR Shielding Constants at the University of Maryland, College Park, July 1992. _Solid State Nucl. Magn. Res._ , **1993** , 2, 285–288. DOI: 10.1016/0926-2040(93)90046-3. 

- [776] Auer, A. A.; Gauss, J., Stanton J. F. Quantitative prediction of gas-phase ¹³C nuclear magnetic shielding constants. _J. Chem. Phys._ , **2003** , 118, 10407. DOI: 10.1063/1.1574314. 

- [777] Flaig, D.; Maurer, M.; Hanni, M.; Braunger, K.; Kick, L.; Thubauville, M.; Ochsenfeld, C. _J. Chem. Theory Comput._ , **2014** , 10, 572. 

**Bibliography** 

- [778] Stoychev, Georgi L; Auer, Alexander A; Izsák, Róbert; Neese, Frank. Self-Consistent Field Calculation of Nuclear Magnetic Resonance Chemical Shielding Constants Using Gauge-Including Atomic Orbitals and Approximate Two-Electron Integrals. _J. Chem. Theory Comput._ , **2018** , 14 (2), 619–637. DOI: 10.1021/acs.jctc.7b01006. 

- [779] Maximoff, Sergey N.; Scuseria, Gustavo E. Nuclear Magnetic Resonance Shielding Tensors Calculated with Kinetic Energy Density-Dependent Exchange-Correlation Functionals. _Chem. Phys. Lett._ , **2004** , 390 (4-6), 408–412. DOI: 10.1016/j.cplett.2004.04.049. 

- [780] Schattenberg, Caspar Jonas; Kaupp, Martin. Effect of the Current Dependence of Tau-Dependent ExchangeCorrelation Functionals on Nuclear Shielding Calculations. _J. Chem. Theory Comput._ , **2021** , 17 (3), 1469– 1479. DOI: 10.1021/acs.jctc.0c01223. 

- [781] Dobson, John F. Alternative Expressions for the Fermi Hole Curvature. _J. Chem. Phys._ , **1993** , 98 (11), 8870– 8872. DOI: 10.1063/1.464444. 

- [782] Bates, Jefferson E.; Furche, Filipp. Harnessing the Meta-Generalized Gradient Approximation for TimeDependent Density Functional Theory. _J. Chem. Phys._ , **2012** , 137 (16), 164105. DOI: 10.1063/1.4759080. 

- [783] Reimann, Sarah; Ekström, Ulf; Stopkowicz, Stella; Teale, Andrew M; Borgoo, Alex; Helgaker, Trygve. The Importance of Current Contributions to Shielding Constants in Density-Functional Theory. _Phys. Chem. Chem. Phys._ , **2015** , 17 (28), 18834–18842. DOI: 10.1039/C5CP02682B. 

- [784] Van den Heuvel, Willem; Soncini, Alessandro. NMR Chemical Shift as Analytical Derivative of the Helmholtz Free Energy. _J. Chem. Phys._ , **2013** , 138, 054113. DOI: doi:10.1063/1.4789398. 

- [785] Soncini, Alessandro; Van den Heuvel, Willem. Communication: Paramagnetic NMR Chemical Shift in a Spin State Subject to Zero-Field Splitting. _J. Chem. Phys._ , **2013** , 138, 021103. DOI: doi:10.1063/1.4775809. 

- [786] Pell, Andrew J.; Pintacuda, Guido; Grey, Clare P. Paramagnetic NMR in Solution and the Solid State. _Prog. Nucl. Magn. Reson. Spectrosc._ , **2019** , 111, 1–271. DOI: 10.1016/j.pnmrs.2018.05.001. 

- [787] Gauss, Jürgen; Ruud, Kenneth; Helgaker, Trygve. Perturbation‐dependent atomic orbitals for the calculation of spin‐rotation constants and rotational g tensors. _J. Chem. Phys._ , **1996** , 105 (7), 2804–2812. DOI: 10.1063/1.472143. 

- [788] Lang, Lucas; Ravera, Enrico; Parigi, Giacomo; Luchinat, Claudio; Neese, Frank. Solution of a Puzzle: HighLevel Quantum-Chemical Treatment of Pseudocontact Chemical Shifts Confirms Classic Semiempirical Theory. _J. Phys. Chem. Lett._ , **2020** , 11 (20), 8735–8744. 

- [789] Saitow, Masaaki; Neese, Frank. Accurate Spin-Densities Based on the Domain-Based Local Pair-Natural Orbital Coupled-Cluster Theory. _J. Chem. Phys._ , **2018** , 149, 034104. DOI: 10.1063/1.5027114. 

- [790] Pantazis, D. A.; Orio, M.; Petrenko, T.; Zein, S.; Bill, E.; Lubitz, W.; Messinger, J.; Neese, F. _Chem. Eur. J._ , **2009** , 15, 5108. 

- [791] Harriman, John E. _Theoretical Foundations of Electron Spin Resonance: Physical Chemistry: A Series of Monographs_ . Academic Press, **1978** . ISBN 978-1483175855. 

- [792] Pederson, M. R.; Khanna, S. N. _Phys. Rev. B_ , **1999** , 60, 9566. 

- [793] Neese, F. _J. Chem. Phys._ , **2007** , 127, 164112. 

- [794] Sinnecker, S.; Neese, F. Spin-Spin Contributions to the Zero-Field Splitting Tensor in Organic Triplets, Carbenes and Biradicals – A Density Functional and \it ab initio Study. _J. Phys. Chem. A_ , **2006** , 110, 12267. 

- [795] Riplinger, Christoph; Kao, Joseph P. Y.; Rosen, Gerald M.; Kathirvelu, Velavan; Eaton, Gareth R.; Eaton, Sandra S.; Kutateladze, Andrei; Neese, Frank. _J. Am. Chem. Soc._ , **2009** , 131, 10092. 

- [796] Perdew, J. P.; Chevary, J. A.; Vosko, S. H.; Jackson, K. A.; Pederson, M. R.; Singh, D. J.; Fiolhais, C. _Phys. Rev. A_ , **1992** , 46, 6671. 

- [797] Helgaker, Trygve U.; Almlöf, Jan; Jensen, Hans Jørgen Aa.; Jørgensen, Poul. Molecular Hessians for largescale MCSCF wave functions. _J. Chem. Phys._ , **1986** , 84 (11), 6266–6279. DOI: 10.1063/1.450771. 

- [798] Vahtras, O.; Minaev, B.; Ågren, H. Ab initio calculations of electronic g-factors by means of multiconfiguration response theory. _Chem. Phys. Lett._ , **1997** , 281 (1), 186–192. DOI: 10.1016/S0009-2614(97)01169-X. 

- [799] Neese, F. _Inorg. Chim. Acta_ , **2002** , 337C, 181–192. 

**Bibliography** 

- [800] Römelt, M.; Ye, S.; Neese, F. _Inorg. Chem._ , **2009** , 48, 784. 

- [801] Neese, F. Efficient and Accurate Approximations to the Molecular Spin-Orbit Coupling Operator and their use in Molecular g-Tensor Calculations. _J. Chem. Phys._ , **2005** , 122, 034107. 

- [802] Ganyushin, D.; Neese, F. _J. Chem. Phys._ , **2013** , 138, 104113. 

- [803] Hess, Bernd A.; Marian, Christel M.; Wahlgren, Ulf; Gropen, Odd. _Chem. Phys. Lett._ , **1996** , 251, 365–371. 

- [804] Schimmelpfennig, B. AMFI - an Atomic Mean-Field Spin-Orbit Integral Program. **1996** . 

- [805] Berning, A.; Schweizer, M.; Werner, H.J.; Knowles, P. J.; Palmieri, P. Spin-orbit matrix elements for internally contracted multireference configuration interaction wavefunctions. _Mol. Phys._ , **2000** , 98, 1823–1833. DOI: 10.1080/00268970009483386. 

- [806] Koseki, S.; Schmidt, M. W.; Gordon, M. S. _J. Phys. Chem._ , **1992** , 96, 10768–10772. 

- [807] Koseki, S.; Gordon, M. S.; Schmidt, M. W.; Matsunaga, N. Main-group effective nuclear charges for spin-orbit calculations. _J. Phys. Chem._ , **1995** , 99 (31), 12764–12772. DOI: 10.1021/j100034a013. 

- [808] Koseki, S.; Schmidt, M. W.; Gordon, M. S. Reappraisal of the spin-forbidden unimolecular decay of the methoxy radical. _J. Phys. Chem. A_ , **1998** , 102 (50), 10430–10435. DOI: 10.1021/jp982609q. 

- [809] Suturina, E. A.; Maganas, D.; Bill, E.; Atanasov, M.; Neese, F. _Inorg. Chem._ , **2015** , 54, 9948–9961. 

- [810] Ginsberg, A. P. _J. Am. Chem. Soc._ , **1980** , 102, 111. 

- [811] Noodleman, L. _J. Chem. Phys._ , **1981** , 74, 5737. 

- [812] Noodleman, L.; Davidson, E. R. _Chem. Phys._ , **1986** , 109, 131. 

- [813] Bencini, A.; Gatteschi, D. X.alpha.-SW calculations of the electronic structure and magnetic properties of weakly coupled transition-metal clusters. The [Cu2Cl6]2- dimers. _J. Am. Chem. Soc._ , **1980** , 108, 5763. DOI: 10.1021/ja00279a017. 

- [814] Yamaguchi, K.; Takahara, Y.; Fueno, T. In Smith, V. H., editor, _Applied Quantum Chemistry_ , pages 155. Wiley, **1986** . 

- [815] Soda, T.; Kitagawa, Y.; Onishi, T.; Takano, Y.; Shigeta, Y.; Nagao, H.; Yoshioka, Y.; Yamaguchi, K. _Chem. Phys. Lett._ , **2000** , 319, 223. 

- [816] Yamaguchi, K.; Jensen, F.; Dorigo, A.; Houk, K. N. _Chem. Phys. Lett._ , **1988** , 149, 537. 

- [817] Saito, T.; Nishihara, S.; Kataoka, Y.; Nakanishi, Y.; Kitagawa, Y.; Kawakami, T.; Yamanaka, S.; Okumura, M.; Yamaguchi, K. _J. Phys. Chem. A_ , **2010** , 114, 7967. 

- [818] Ruiz, E.; Cano, J.; Alvarez, S.; Alemany, P. _J. Comput. Chem._ , **1999** , 20, 1391. 

- [819] Saito, T.; Thiel, W. _J. Phys. Chem. A_ , **2012** , 116, 10864. 

- [820] Coulaud, E.; Malrieu, J.-P.; Guihéry, N.; Ferré, N. Additive Decomposition of the Physical Components of the Magnetic Coupling from Broken Symmetry Density Functional Theory Calculations. _J. Chem. Theory Comput._ , **2013** , 9 (8), 3429–3436. DOI: 10.1021/ct400305h. 

- [821] Ferre, N.; Guihery, N.; Malrieu, J.-P. Spin Decontamination of Broken-Symmetry Density Functional Theory Calculations: Deeper Insight and New Formulations. _Phys. Chem. Chem. Phys._ , **2015** , 17 (22), 14375–14382. DOI: 10.1039/C4CP05531D. 

- [822] David, Grégoire; Trinquier, Georges; Malrieu, Jean-Paul. Consistent spin decontamination of brokensymmetry calculations of diradicals. _J. Chem. Phys._ , **2020** , 153 (19), 194107. DOI: 10.1063/5.0029201. 

- [823] Duplaix-Rata, Gwenhaël; Le Guennic, Boris; David, Grégoire. Revisiting magnetic exchange couplings in heterodinuclear complexes through the decomposition method in KS-DFT. _Phys. Chem. Chem. Phys._ , **2023** , 25 (20), 14170–14178. DOI: 10.1039/d3cp00697b. 

- [824] David, Grégoire; Ferré, Nicolas; Le Guennic, Boris. Consistent Evaluation of Magnetic Exchange Couplings in Multicenter Compounds in KS-DFT: The Recomposition Method. _J. Chem. Theory Comput._ , **2022** , 19 (1), 157–173. DOI: 10.1021/acs.jctc.2c01022. 

**Bibliography** 

- [825] David, Grégoire; Duplaix-Rata, Gwenhaël; Le Guennic, Boris. What governs magnetic exchange couplings in radical-bridged dinuclear complexes? _Phys. Chem. Chem. Phys._ , **2024** , 26 (11), 8952–8964. DOI: 10.1039/d3cp06243k. 

- [826] Lunghi, Alessandro; Totti, Federico; Sanvito, Stefano; Sessoli, Roberta. Intra-molecular origin of the spinphonon coupling in slow-relaxing molecular magnets. _Chem. Sci._ , **2017** , 8 (9), 6051–6059. 

- [827] Atanasov, M.; Aravena, D.; Suturina, E.; Bill, E.; Maganas, D.; Neese, F. First principles approach to the electronic structure, magnetic anisotropy and spin relaxation in mononuclear 3d-transition metal single molecule magnets. _Coord. Chem. Rev._ , **2015** , 289, 177–214. 

- [828] Reta, Daniel; Kragskow, Jon GC; Chilton, Nicholas F. Ab initio prediction of high-temperature magnetic relaxation rates in single-molecule magnets. _Journal of the American Chemical Society_ , **2021** , 143 (15), 5943– 5950. 

- [829] Kragskow, Jon GC; Mattioni, Andrea; Staab, Jakob K; Reta, Daniel; Skelton, Jonathan M; Chilton, Nicholas F. Spin–phonon coupling and magnetic relaxation in single-molecule magnets. _Chemical Society Reviews_ , **2023** , 52 (14), 4567–4585. 

- [830] Mariano, Lorenzo A; Nguyen, Vu Ha Anh; Petersen, Jonatan B; Björnsson, Magnus; Bendix, Jesper; Eaton, Gareth R; Eaton, Sandra S; Lunghi, Alessandro. The role of electronic excited states in the spin-lattice relaxation of spin-1/2 molecules. _Science Advances_ , **2025** , 11 (7), eadr0168. 

- [831] Timm, Carsten. Time-convolutionless master equation for quantum dots: Perturbative expansion to arbitrary order. _Physical Review B—Condensed Matter and Materials Physics_ , **2011** , 83 (11), 115416. 

- [832] Lunghi, Alessandro; Sanvito, Stefano. The limit of spin lifetime in solid-state electronic spins. _The Journal of Physical Chemistry Letters_ , **2020** , 11 (15), 6273–6278. 

- [833] Lunghi, Alessandro; Sanvito, Stefano. How do phonons relax molecular spins? _Science advances_ , **2019** , 5 (9), eaax7163. 

- [834] Lunghi, Alessandro. Toward exact predictions of spin-phonon relaxation times: An ab initio implementation of open quantum systems theory. _Science Advances_ , **2022** , 8 (31), eabn7880. 

- [835] Foglia, Nicolás O.; Maganas, Dimitrios; Neese, Frank. Going beyond the electric-dipole approximation in the calculation of absorption and (magnetic) circular dichroism spectra including scalar relativistic and spin–orbit coupling effects. _J. Chem. Phys._ , **2022** , 157 (8), 084120. DOI: 10.1063/5.0094709. 

- [836] Chibotaru, L. F.; Ungur, L. Ab Initio Calculation of Anisotropic Magnetic Properties of Complexes. I. Unique Definition of Pseudospin Hamiltonians and Their Derivation. _J. Chem. Phys._ , **2012** , 137 (6), 064112. DOI: 10.1063/1.4739763. 

- [837] Ungur, Liviu; Chibotaru, Liviu F. Ab Initio Crystal Field for Lanthanides. _Chem. Eur. J._ , **2017** , 23 (15), 3708–3718. DOI: 10.1002/chem.201605102. 

- [838] Iwahara, Naoya; Ungur, Liviu; Chibotaru, Liviu F. J-Pseudospin States and the Crystal Field of Cubic Systems. _Phys. Rev. B_ , **2018** , 98 (5), 054436. DOI: 10.1103/PhysRevB.98.054436. 

- [839] Ungur, Liviu. _Ab Initio Methodology for the Investigation of Magnetism in Strongly Anisotropic Complexes_ . PhD thesis, KU Leuven, 10 **2010** . 

- [840] Ungur, Liviu. Introduction to the Electronic Structure, Luminescence, and Magnetism of Lanthanides. In Martín-Ramos, Pablo; Manuela Ramos Silva, editors, _Lanthanide-Based Multifunctional Materials_ , Advanced Nanomaterials, pages 1–58. Elsevier, **2018** . DOI: 10.1016/B978-0-12-813840-3.00001-6. 

- [841] Vieru, Veacheslav; Iwahara, Naoya; Ungur, Liviu; Chibotaru, Liviu F. Giant exchange interaction in mixed lanthanides. _Scientific reports_ , **2016** , 6, 24046. 

- [842] Iwahara, Naoya; Chibotaru, Liviu F. Exchange interaction between J multiplets. _Physical Review B_ , **2015** , 91, 174438. DOI: 10.1103/PhysRevB.91.174438. 

- [843] Lines, M. E. Orbital Angular Momentum in the Theory of Paramagnetic Clusters. _J. Chem. Phys._ , **1971** , 55 (6), 2977–2984. DOI: 10.1063/1.1676524. 

- [844] Schmerwitz, Yorick Leonard Adrian; Ivanov, Aleksei V.; Jónsson, Elvar Ö.; Jónsson, Hannes; Levi, Gianluca. Variational Density Functional Calculations of Excited States: Conical Intersection and Avoided Crossing in Ethylene Bond Twisting. _J. Phys. Chem. Lett._ , **2022** , 13, 3990–3999. DOI: 10.1021/acs.jpclett.2c00741. 

**Bibliography** 

- [845] Selenius, Elli; Sigurdarson, Alec Elías; Schmerwitz, Yorick Leonard Adrian; Levi, Gianluca. OrbitalOptimized Versus Time-Dependent Density Functional Calculations of Intramolecular Charge Transfer Excited States. _J. Chem. Theory Comput._ , **2024** , 20, 3809–3822. DOI: 10.1021/acs.jctc.3c01319. 

- [846] Gilbert, Andrew T. B.; Besley, Nicholas A.; Gill, Peter M. W. Self-Consistent Field Calculations of Excited States Using the Maximum Overlap Method (MOM). _J. Phys. Chem. A_ , **2008** , 112 (50), 13164–13171. Publisher: American Chemical Society. DOI: 10.1021/jp801738f. 

- [847] Hait, Diptarka; Head-Gordon, Martin. Orbital Optimized Density Functional Theory for Electronic Excited States. _J. Phys. Chem. Lett._ , **2021** , 12, 4517–4529. DOI: 10.1021/acs.jpclett.1c00744. 

- [848] Hardikar, Tarini S.; Neuscamman, Eric. A self-consistent field formulation of excited state mean field theory. _J. Chem. Phys._ , **2020** , 153, 164108. DOI: 10.1063/5.0019557. 

- [849] Ziegler, Tom; Rank, Arvi; Baerends, Evert J. On the Calculation of Multiplet Energies by the Hartree-FockSlater Method. _Theoret. Chim Acta (Berl.)_ , **1977** , 43, 261–271. DOI: 10.1007/BF00551551. 

- [850] Schmerwitz, Yorick Leonard Adrian; Levi, Gianluca; Jónsson, Hannes. Calculations of Excited Electronic States by Converging on Saddle Points Using Generalized Mode Following. _J. Chem. Theory Comput._ , **2023** , 19, 3634–3651. DOI: 10.1021/acs.jctc.3c00178. 

- [851] Schmerwitz, Yorick Leonard Adrian; Ollé, Núria Urgell; Levi, Gianluca; Jónsson, Hannes. Saddle Point Search Algorithms for Variational Density Functional Calculations of Excited Electronic States with SelfInteraction Correction. In _Proceedings of the Platform for Advanced Scientific Computing Conference_ , 1–11. Association for Computing Machinery, 6 **2024** . DOI: 10.1145/3659914.3659933. 

- [852] Schmerwitz, Yorick L.A.; Selenius, Elli; Levi, Gianluca. Freeze-and-Release Direct Optimization Method for Variational Calculations of Excited Electronic States. _J. Chem. Theory Comput._ , **2026** , 22, 3571–3584. DOI: 10.1021/acs.jctc.5c01974. 

- [853] Kubas, Adam; Hoffmann, Felix; Heck, Alexander; Oberhofer, Harald; Elstner, Marcus; Blumberger, Jochen. Electronic couplings for molecular charge transfer: Benchmarking CDFT, FODFT, and FODFTB against high-level ab initio calculations. _J. Chem. Phys._ , **2014** , 140 (10), 104105. DOI: 10.1063/1.4867077. 

- [854] Cave, Robert J; Newton, Marshall D. Generalization of the Mulliken-Hush treatment for the calculation of electron transfer matrix elements. _Chem. Phys. Lett._ , **1996** , 249, 15–19. 

- [855] Levi, Gianluca; Ivanov, Aleksei V; Jónsson, Hannes. Variational density functional calculations of excited states via direct optimization. _J. Chem. Theory Comput._ , **2020** , 16 (11), 6968–6982. DOI: 10.1021/acs.jctc.0c00597. 

- [856] Corzo, Hector H.; Abou Taka, Ali; Pribram-Jones, Aurora; Hratchian, Hrant P. Using projection operators with maximum overlap methods to simplify challenging self-consistent field optimization. _J. Comput. Chem._ , **2022** , 43 (6), 382–390. DOI: 10.1002/jcc.26797. 

- [857] Barca, Giuseppe M. J.; Gilbert, Andrew T. B.; Gill, Peter M. W. Simple Models for Difficult Electronic Excitations. _J. Chem. Theory Comput._ , **2018** , 14 (3), 1501–1509. Publisher: American Chemical Society. DOI: 10.1021/acs.jctc.7b00994. 

- [858] Carter-Fenk, Kevin; Herbert, John M. State-Targeted Energy Projection: A Simple and Robust Approach to Orbital Relaxation of Non-Aufbau Self-Consistent Field Solutions. _J. Chem. Theory Comput._ , **2020** , 16 (8), 5067–5082. Publisher: American Chemical Society. DOI: 10.1021/acs.jctc.0c00502. 

- [859] Grimme, Stefan; Waletzke, Mirko. A combination of Kohn-Sham density functional theory and multi-reference configuration interaction methods. _J. Chem. Phys._ , **1999** , 111 (13), 5645–5655. DOI: 10.1063/1.479866. 

- [860] Marian, Christel M.; Heil, Adrian; Kleinschmidt, Martin. The DFT/MRCI method. _Wiley Interdiscip. Rev. Comput. Mol. Sci._ , **2019** , 9 (2), e1394. DOI: https://doi.org/10.1002/wcms.1394. 

- [861] Marian, Christel. Combined density functional theory and multiconfiguration configuration interaction (DFT/MRCI). URL: https://www.theochem.hhu.de/forschung/dft/mrci. 

- [862] Cárdenas Sabando, Ronald; Riplinger, Christoph; Wennmohs, Frank; Neese, Frank; Bistoni, Giovanni. Broadening the Scope of the ETS-NOCV Scheme: A Versatile Implementation in ORCA. _J. Chem. Theory Comput._ , **2025** , 21, 7920–7934. DOI: 10.1021/acs.jctc.5c01003. 

**Bibliography** 

- [863] Mitoraj, Mariusz P.; Michalak, Artur; Ziegler, Tom. A Combined Charge and Energy Decomposition Scheme for Bond Analysis. _J. Chem. Theory Comput._ , **2009** , 5 (4), 962–975. 

- [864] Regni, Gianluca; Baldinelli, Lorenzo; Bistoni, Giovanni. A Quantum Chemical Method for Dissecting London Dispersion Energy into Atomic Building Blocks. _ACS Cent. Sci._ , **2025** , 11 (6), 890–898. DOI: 10.1021/acscentsci.5c00356. 

- [865] Schneider, W.; Bistoni, G.; Sparta., M.; Riplinger, C.; Saitow, M.; Auer, A.; Neese, F. Decomposition of Intermolecular Interaction Energies within the Local Pair Natural Orbital Coupled Cluster Framework. _J. Chem. Theory Comput._ , **2016** , 12 (10), 4778–4792. DOI: 10.1021/acs.jctc.6b00523. 

- [866] Altun, Ahmet; Saitow, Masaaki; Neese, Frank; Bistoni, Giovanni. Local Energy Decomposition of Open-Shell Molecular Systems in the Domain-Based Local Pair Natural Orbital Coupled Cluster Framework. _J. Chem. Theory Comput._ , **2019** , 15 (3), 1616–1632. DOI: 10.1021/acs.jctc.8b01145. 

- [867] Bistoni, Giovanni. Finding Chemical Concepts in the Hilbert Space: Coupled Cluster Analyses of Noncovalent Interactions. _Wiley Interdiscip. Rev. Comput. Mol. Sci._ , **2020** , 10 (3), e1442. DOI: 10.1002/wcms.1442. 

- [868] Bistoni, Giovanni; Auer, Alexander A.; Neese, Frank. Understanding the Role of Dispersion in Frustrated Lewis Pairs and Classical Lewis Adducts: A Domain-Based Local Pair Natural Orbital Coupled Cluster Study. _Chem. Eur. J._ , **2017** , 23 (4), 865–873. 

- [869] Lu, Qing; Neese, Frank; Bistoni, Giovanni. Formation of Agostic Structures Driven by London Dispersion. _Angew. Chem. Int. Ed._ , **2018** , 57 (17), 4760–4764. 

- [870] Lu, Qing; Neese, Frank; Bistoni, Giovanni. London Dispersion Effects in the Coordination and Activation of Alkanes in σ-Complexes: A Local Energy Decomposition Study. _Phys. Chem. Chem. Phys._ , **2019** , 21 (22), 11569–11577. DOI: 10.1039/C9CP01309A. 

- [871] Ghafarian Shirazi, Reza; Neese, Frank; Pantazis, Dimitrios A; Bistoni, Giovanni. Physical Nature of Differential Spin-State Stabilization of Carbenes by Hydrogen and Halogen Bonding: A Domain-Based Pair Natural Orbital Coupled Cluster Study. _J. Phys. Chem. A_ , **2019** , 123 (24), 5081–5090. 

- [872] Yepes, Diana; Neese, Frank; List, Benjamin; Bistoni, Giovanni. Unveiling the Delicate Balance of Steric and Dispersion Interactions in Organocatalysis Using High-Level Computational Methods. _J. Am. Chem. Soc._ , **2020** , 142 (7), 3613–3625. DOI: 10.1021/jacs.9b13725. 

- [873] Beck, M. E.; Riplinger, C.; Neese, F.; Bistoni, G. Unraveling Individual Host-Guest Interactions in Molecular Recognition from First Principles Quantum Mechanics: Insights into the Nature of Nicotinic Acetylcholine Receptor Agonist Binding. _J. Comput. Chem._ , **2021** , 42 (5), 293–302. DOI: 10.1002/jcc.26454. 

- [874] Altun, Ahmet; Izsák, Róbert; Bistoni, Giovanni. Local Energy Decomposition of Coupled-Cluster Interaction Energies: Interpretation, Benchmarks, and Comparison with Symmetry-Adapted Perturbation Theory. _Int. J. Quantum Chem._ , **2021** , 121 (3), e26339. DOI: 10.1002/qua.26339. 

- [875] Altun, A.; Neese, F.; Bistoni, G. Local Energy Decomposition Analysis of Hydrogen-Bonded Dimers within a Domain-Based Pair Natural Orbital Coupled Cluster Study. _Beilstein J. Org. Chem._ , **2018** , 14, 919–929. DOI: 10.3762/bjoc.14.79. 

- [876] Altun, Ahmet; Neese, Frank; Bistoni, Giovanni. Effect of Electron Correlation on Intermolecular Interactions: A Pair Natural Orbitals Coupled Cluster Based Local Energy Decomposition Study. _J. Chem. Theory Comput._ , **2019** , 15 (1), 215–228. DOI: 10.1021/acs.jctc.8b00915. 

- [877] Ghosh, Soumen; Neese, Frank; Izsák, Róbert; Bistoni, Giovanni. Fragment-Based Local Coupled Cluster Embedding Approach for the Quantification and Analysis of Noncovalent Interactions: Exploring the ManyBody Expansion of the Local Coupled Cluster Energy. _J. Chem. Theory Comput._ , **2021** , 17 (6), 3348–3359. DOI: 10.1021/acs.jctc.1c00005. 

- [878] Altun, Ahmet; Garcia-Ratés, Miquel; Neese, Frank; Bistoni, Giovanni. Unveiling the complex pattern of intermolecular interactions responsible for the stability of the DNA duplex. _Chem. Sci._ , **2021** , 12 (38), 12785– 12793. DOI: 10.1039/D1SC03868K. 

- [879] Schümann, Jan M.; Ochmann, Lukas; Becker, Jonathan; Altun, Ahmet; Harden, Ingolf; Bistoni, Giovanni; Schreiner, Peter R. Exploring the Limits of Intramolecular London Dispersion Stabilization with Bulky Dispersion Energy Donors in Alkane Solution. _J. Am. Chem. Soc._ , **2023** , 145 (4), 2093–2097. DOI: 10.1021/jacs.2c13301. 

**Bibliography** 

- [880] Altun, Ahmet; Schiavo, Eduardo; Mehring, Michael; Schulz, Stephan; Bistoni, Giovanni; Auer, Alexander A. Rationalizing polymorphism with local correlation-based methods: a case study of pnictogen molecular crystals. _Phys. Chem. Chem. Phys._ , **2024** , 26 (45), 28733–28745. DOI: 10.1039/D4CP03697B. 

- [881] Bistoni, Giovanni; Altun, Ahmet; Wang, Zikuan; Neese, Frank. Local Energy Decomposition Analysis of London Dispersion Effects: From Simple Model Dimers to Complex Biomolecular Assemblies. _Accounts Chem. Res._ , **2024** , 57 (9), 1411–1420. DOI: 10.1021/acs.accounts.4c00085. 

- [882] Altun, Ahmet; Leach, Isaac F.; Neese, Frank; Bistoni, Giovanni. A Generally Applicable Method for Disentangling the Effect of Individual Noncovalent Interactions on the Binding Energy. _Angew. Chem. Int. Ed._ , **2025** , 64 (12), e202421922. DOI: 10.1002/anie.202421922. 

- [883] Altun, Ahmet; Neese, Frank; Bistoni, Giovanni. LEDAW: An integrated Software Suite with GUI for Automating Local Energy Decomposition Analysis of Molecular Interactions. _J. Chem. Inf. Model._ , **2025** , 65 (17), 8917–8923. DOI: 10.1021/acs.jcim.5c01561. 

- [884] Colucci, Martina; Riplinger, Christoph; Altun, Ahmet; Neese, Frank; Bistoni, Giovanni. Local Energy Decomposition of Intramolecular Interactions: The CovaLED Approach and Its Application to Molecular Recognition in Biomolecular Assemblies. _ACS Cent. Sci._ , **2026** , 12 (6), 847–855. DOI: 10.1021/acscentsci.6c00336. 

- [885] Wuttke, Axel; Mata, Ricardo A. Visualizing Dispersion Interactions through the Use of Local Orbital Spaces. _J. Comput. Chem._ , **2017** , 38 (1), 15–23. 

- [886] Altun, Ahmet; Neese, Frank; Bistoni, Giovanni. HFLD: A Nonempirical London Dispersion-Corrected Hartree–Fock Method for the Quantification and Analysis of Noncovalent Interaction Energies of Large Molecular Systems. _J. Chem. Theory Comput._ , **2019** , 15 (11), 5894–5907. DOI: 10.1021/acs.jctc.9b00425. 

- [887] Baldinelli, Lorenzo; De Angelis, Filippo; Bistoni, Giovanni. Unraveling Atomic Contributions to the London Dispersion Energy: Insights into Molecular Recognition and Reactivity. _J. Chem. Theory Comput._ , **2024** , 20 (5), 1923–1931. DOI: 10.1021/acs.jctc.3c00977. 

- [888] Altun, Ahmet; Neese, Frank; Bistoni, Giovanni. HFLD: A Nonempirical London Dispersion-Corrected Hartree–Fock Method for the Quantification and Analysis of Noncovalent Interaction Energies of Large Molecular Systems. _J. Chem. Theory Comput._ , **2019** , 15 (11), 5894–5907. DOI: 10.1021/acs.jctc.9b00425. 

- [889] Altun, A.; Neese, F.; Bistoni, G. Open-Shell Variant of the London Dispersion-Corrected Hartree-Fock Method HFLD for the Quantification and Analysis of Noncovalent Interaction Energies. _J. Chem. Theory Comput._ , **2022** , 18 (4), 2292–2307. DOI: 10.1021/acs.jctc.1c01295. 

- [890] Mayhall, Nicholas J.; Raghavachari, Krishnan; Hratchian, Hrant P. ONIOM-Based QM:QM Electronic Embedding Method Using Löwdin Atomic Charges: Energies and Analytic Gradients. _J. Chem. Phys._ , **2010** , 132 (11), 114107. DOI: 10.1063/1.3315417. 

- [891] Vreven, T.; Mennucci, B.; da Silva, C. O.; Morokuma, K.; Tomasi, J. _J. Chem. Phys._ , **2001** , 115, 62. 

- [892] Bjornsson, Ragnar; Bühl, Michael. Modeling Molecular Crystals by QM/MM: Self-Consistent Electrostatic Embedding for Geometry Optimizations and Molecular Property Calculations in the Solid. _J. Chem. Theory Comput._ , **2012** , 8 (2), 498–508. DOI: 10.1021/ct200824r. 

- [893] Anisimov, Victor; Stewart, James JP. _Introduction to the Fast Multipole Method: Topics in Computational Biophysics, Theory, and Implementation_ . CRC Press, **2019** . 

- [894] Helgaker, Trygve; Jørgensen, Poul; Olsen, Jeppe. _Molecular electronic-structure theory_ , chapter 9. John Wiley & Sons, **2013** . 

- [895] Pérez-Jordá, José M; Yang, Weitao. A concise redefinition of the solid spherical harmonics and its use in fast multipole methods. _J. Chem. Phys._ , **1996** , 104 (20), 8003–8006. 

- [896] Laio, Alessandro; Parrinello, Michele. Escaping Free-Energy Minima. _Proc. Natl. Acad. Sci. U.S.A._ , **2002** , 99 (20), 12562–12566. DOI: 10.1073/pnas.202427399. 

- [897] Iannuzzi, Marcella; Laio, Alessandro; Parrinello, Michele. Efficient Exploration of Reactive Potential Energy Surfaces Using Car–Parrinello Molecular Dynamics. _Phys. Rev. Lett._ , **2003** , 90 (23), 238302. DOI: 10.1103/PhysRevLett.90.238302. 

**Bibliography** 

- [898] Tummanapelli, Anil Kumar; Vasudevan, Sukumaran. Dissociation Constants of Weak Acids from Ab Initio Molecular Dynamics Using Metadynamics: Influence of the Inductive Effect and Hydrogen Bonding on pKa Values. _J. Phys. Chem. B_ , **2014** , 118 (47), 13651–13657. DOI: 10.1021/jp5088898. 

- [899] Tummanapelli, Anil Kumar; Vasudevan, Sukumaran. Estimating Successive pKa Values of Polyprotic Acids from Ab Initio Molecular Dynamics Using Metadynamics: The Dissociation of Phthalic Acid and Its Isomers. _Phys. Chem. Chem. Phys._ , **2015** , 17 (9), 6383–6388. DOI: 10.1039/C4CP06000H. 

- [900] Barducci, Alessandro; Bussi, Giovanni; Parrinello, Michele. Well-Tempered Metadynamics: A Smoothly Converging and Tunable Free-Energy Method. _Phys. Rev. Lett._ , **2008** , 100 (2), 020603. DOI: 10.1103/PhysRevLett.100.020603. 

- [901] Martyna, Glenn J.; Klein, Michael L.; Tuckerman, Mark. Nosé–Hoover Chains: The Canonical Ensemble via Continuous Dynamics. _J. Chem. Phys._ , **1992** , 97 (4), 2635–2643. DOI: 10.1063/1.463940. 

- [902] Martyna, Glenn J.; Tuckerman, Mark E.; Tobias, Douglas J.; Klein, Michael L. Explicit Reversible Integrators for Extended Systems Dynamics. _Mol. Phys._ , **1996** , 87 (5), 1117–1157. DOI: 10.1080/00268979600100761. 

- [903] Bussi, Giovanni; Donadio, Davide; Parrinello, Michele. Canonical Sampling through Velocity Rescaling. _J. Chem. Phys._ , **2007** , 126 (1), 014101. DOI: 10.1063/1.2408420. 

- [904] Kumar, Shankar; Rosenberg, John M.; Bouzida, Djamal; Swendsen, Robert H.; Kollman, Peter A. THE Weighted Histogram Analysis Method for Free-Energy Calculations on Biomolecules. I. The Method. _J. Comput. Chem._ , **1992** , 13 (8), 1011–1021. DOI: 10.1002/jcc.540130812. 

- [905] Kästner, Johannes; Senn, Hans Martin; Thiel, Stephan; Otte, Nikolaj; Thiel, Walter. QM/MM Free-Energy Perturbation Compared to Thermodynamic Integration and Umbrella Sampling: Application to an Enzymatic Reaction. _J. Chem. Theory Comput._ , **2006** , 2 (2), 452–461. DOI: 10.1021/ct050252w. 

- [906] Grimme, Stefan. Exploration of Chemical Compound, Conformer, and Reaction Space with Meta-Dynamics Simulations Based on Tight-Binding Quantum Chemical Calculations. _J. Chem. Theory Comput._ , **2019** , 15 (5), 2847–2862. DOI: 10.1021/acs.jctc.9b00143. 

- [907] Berendsen, H. J. C.; Postma, J. P. M.; van Gunsteren, W. F.; DiNola, A.; Haak, J. R. Molecular Dynamics with Coupling to an External Bath. _J. Chem. Phys._ , **1984** , 81 (8), 3684–3690. DOI: 10.1063/1.448118. 

- [908] Box, G. E. P.; Muller, Mervin E. A Note on the Generation of Random Normal Deviates. _Ann. Math. Statist._ , **1958** , 29 (2), 610–611. DOI: 10.1214/aoms/1177706645. 

- [909] Andersen, Hans C. Rattle: A “Velocity” Version of the Shake Algorithm for Molecular Dynamics Calculations. _J. Comput. Phys._ , **1983** , 52 (1), 24–34. DOI: 10.1016/0021-9991(83)90014-1. 

- [910] Kutteh, Ramzi. RATTLE Recipe for General Holonomic Constraints: Angle and Torsion Constraints. _CCP5 Newsletter_ , **1998** , 46, 8–15. URL: https://www.ccp5.ac.uk/wp-content/uploads/2023/03/CCP5_Newsletter_ 1998_10_46.pdf. 

- [911] Wilson, E. B.; Decius, J. C.; Cross, P. C. _Molecular Vibrations – the Theory of Infrared and Raman Vibrational Spectra_ . Dover Publications, **1955** . 

- [912] Knizia, Gerald. Intrinsic Atomic Orbitals: An Unbiased Bridge between Quantum Theory and Chemical Concepts. _J. Chem. Theory Comput._ , **2013** , 9 (11), 4834–4843. DOI: 10.1021/ct400687b. 

- [913] Derricotte, Wallace D; Evangelista, Francesco A. Localized Intrinsic Valence Virtual Orbitals as a Tool for the Automatic Classification of Core Excited States. _J. Chem. Theory Comput._ , **2017** , 13 (12), 5984–5999. DOI: 10.1021/acs.jctc.7b00493. 

- [914] Zhang, Gui-Ling; Li, Yan-Tuan; Wu, Zhi-Yong; Song, Yu-Lan. Sodium perchlorate in the space group \it Pnma . _Acta Crystallographica Section E_ , **2006** , 62 (7), i150–i151. DOI: 10.1107/S1600536806022975. 

- [915] Katrusiak, Andrzej; Podsiadło, Marcin; Budzianowski, Armand. Association CH···π and No van der Waals Contacts at the Lowest Limits of Crystalline Benzene I and II Stability Regions. _Crystal Growth & Design_ , **2010** , 10 (8), 3461–3465. DOI: 10.1021/cg1002594. 

**Bibliography** 


