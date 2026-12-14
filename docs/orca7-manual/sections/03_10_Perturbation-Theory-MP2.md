# **3.10 Perturbation Theory - MP2** 

In this section, we discuss second-order Møller-Plesset perturbation theory (MP2) and its implementations in the orca_mp2 and orca_rijkmp2 modules. These are **mutually exclusive** implementations: each MP2 calculation is handled by one module, not both. When the RIJKMP2 implementation is selected, orca_rijkmp2 is invoked and orca_mp2 is not used for that calculation. Higher-order correlated methods, such as MP3 and MP4 theories, are available through computer-generated code in the _AUTOCI module_ . 

MP2 calculations can be combined with the conductor-like polarizable continuum model (CPCM) to describe solvent effects. CPCM is supported by both the conventional orca_mp2 implementation (including RI-MP2) and the dedicated orca_rijkmp2 implementation; the choice of MP2 module does not preclude using implicit solvation. 

## **3.10.1 Standard (non-RI) MP2** 

The standard (or full accuracy) MP2 module has two different branches. One branch is used for energy calculations, the other for gradient calculations. 

For standard MP2 energies, the program performs two half-transformations and the half-transformed integrals are stored on disk in compressed form. This appears to be the most efficient approach that can also be used for medium sized molecules.The module should parallelize acceptably well as long as I/O is not limiting. 

For standard MP2 gradients, the program performs four quarter transformations that are ordered by occupied orbitals. Here, the program massively benefits from large core memory (%maxcore) since this minimizes the number of batches that are to be done. I/O demands are minimal in this approach. 

In “memory mode” (Q1Opt>0) basically the program treats batches of occupied orbitals at the same time. Thus, there must be at least enough memory to treat a single occupied MO at each pass. Otherwise the MP2 module will fail. Thus, potentially, MP2 calculations on large molecules take significant memory and may be most efficiently done through the RI approximation. 

Alternatively, in the “disk based mode” (Q1Opt=-1) the program performs a half transformation of the exchange integrals and stores the transformed integrals on disk. A bin-sort then leads to the AO operator _K_<sup>_ij_</sup> ( _µ, ν_ ) = ( _iµ|jν_ ) in (11|22) integral notation. These integrals are then used to make the final K<sup>_ij_</sup> (a,b) (a,b=virtual MOs) and the EMP2 pair energy contributions. In many cases, and in particular for larger molecules, this algorithm is much more efficient than the memory based algorithm. It depends, however, much more heavily on the I/O system of the computer that you use. It is important, that the program uses the flags CFLOAT, UCFLOAT, CDOUBLE or UCDOUBLE in order to store the unsorted and sorted AO exchange integrals. Which flag is used will influence the performance of the program and to some extent the accuracy of the result (float based single precision results are usually very slightly less accurate; _µ_ Eh-range deviations from the double precision result<sup>1</sup> ). Finally, gradients are presently only available for the memory based algorithm since in this case a much larger set of integrals is required. 

The ! MP2 command does the following: (a) it changes the Method to HFGTO and (b) it sets the flag DoMP2 to true. The program will then first carry out a Hartree-Fock SCF calculation and then estimate the correlation energy by MP2 

> 1 However, sometimes, and in particular when transition metals and core orbitals are involved we have met unpleasantly large errors. So – be careful and double check when using floats! 

theory. RHF, UHF and high-spin ROHF reference wavefunctions are permissible and the type of MP2 calculation to be carried out is automatically chosen based on the value of HFTyp. Analytical gradients for high-spin ROHF are supported by the dedicated _RIJK-MP2_ module. If the SCF is carried out conventionally, the MP2 calculation will also be done in a conventional scheme unless the user forces the calculation to be direct. For SCFMode =Direct the MP2 energy evaluation will be fully in the integral direct mode. 

The following variables can be adjusted in the block for conventional MP2 calculations: 

%mp2 EMin -1.5 # orbital energy cutoff that defines the # frozen core in Eh EMax 1.0e3 # orbital energy cutoff that defines the # neglected virtual orbitals in Eh EWin EMin,EMax # the same, but accessed as array # (respects settings in %method block!) MaxCore 256 # maximum amount of memory (in MB) to be # used for integral buffering ForceDirect false # Force the calculation to be integral # direct RI false # use the RI approximation F12 false # apply F12 correction Q1Opt # For non-RI calculations a flag how to perform # the first quarter transformation # 1 - use double precision buffers # (default for gradient runs) # 2 - use single precision buffers. This reduces # the memory usage in the bottleneck step by # a factor of two. If several passes are re# quired, the number of passes is reduced by # a factor of two. # -1 - Use a disk based algorithm. This respects # the flags UCFLOAT,CFLOAT,UCDOUBLE and # CDOUBLE. (but BE CAREFUL with FLOAT) # (default for energy runs) PrintLevel 2 # How much output to produce. PrintLevel 3 produces # also pair correlation energies and other info. DoSCS false # use spin-component scaling Ps 1.2 # scaling factor for ab pairs Pt 0.333 # scaling factor for aa and bb pairs Density none # no density construction unrelaxed # only "unrelaxed densities" relaxed # full relaxed densities NatOrbs false # calculate natural orbitals # Generate guess natural orbitals for CASSCF: # "TNat" is an alias for natural orbitals with unrelaxed density # omitting amplitudes < TNat. (Default = no truncation). TNat 0.0 # good results are obtained with 1e-6 

### ℹ **Note** 

Throughout this section, indices _i, j, k, . . ._ refer to occupied orbitals in the reference determinant, _a, b, c, . . ._ to virtual orbitals and _p, q, r, . . ._ to general orbitals from either set while _µ, ν, κ, τ, . . ._ refer to basis functions. 

## **3.10.2 RI-MP2** 

The conventional RI-MP2 implementation in orca_mp2 is of a straightforward nature. The program first transforms the three-index integrals ( _ia|P_<sup>˜</sup> ), where “ _i_ ” is a occupied, “ _a_ ” is a virtual MO and “ _P_<sup>˜</sup> ” is an auxiliary basis function that is orthogonalized against the Coulomb metric. These integrals are stored on disk, which is not critical, even if the basis has several thousand functions. The integral transformation is parallelized and has no specifically large core memory requirements. 

In the next step, the integrals are read ordered with respect to the occupied labels and the exchange operators ˜ _K_<sup>_ij_</sup> ( _a, b_ ) = ( _ia|jb_ ) =<sup>�NAux</sup> _P_ ( _ia|P_<sup>˜</sup> )( _P_<sup>˜</sup> _|jb_ ) are formed in the rate limiting O(N<sup>5</sup> ) step. This step is done with high efficiency by a large matrix multiplication and parallelizes well. From the exchange operators, the MP2 amplitudes and the MP2 energy is formed. The program mildly benefits from large core memory (%maxcore) as this minimizes the number of batches and hence reads through the integral list. 

The RI-MP2 gradient is also available. Here, all necessary intermediates are made on the fly. 

In the RI approximation, one introduces an auxiliary fitting basis _ηP_ ( **r** ) and then approximates the two-electron integrals in the Coulomb metric as: 

<!-- Start of picture text -->
( pq|rs )  ≈ � ( pq|P )  VP Q − 1 ( Q|rs ) (3.46)<br>P Q<br><!-- End of picture text -->

where _VP Q_ = ( _P |Q_ ) is a two-index electron-electron repulsion integral. As first discussed by Weigend and Häser, the closed-shell case RI-MP2 gradient takes the form: 

<!-- Start of picture text -->
E RI-MP2 x = 2 � ( µν|P ) ( x ) � cµi Γ iν P + � VRS x � V − 1/2 γ V − 1/2� RS +  ⟨ DF x⟩ (3.47)<br>µνP i RS<br><!-- End of picture text -->

The **F** -matrix derivative terms are precisely handled as in the non-RI case and need not be discussed any further. Γ<sup>_P_</sup> _ia_ is a three-index two-particle “density”: 

<!-- Start of picture text -->
Γ P ia = � (1 +  δij )  t ˜ ij ab V P Q − 1/2 ( Q|jb ) (3.48)<br>jbQ<br><!-- End of picture text -->

Which is partially transformed to the AO basis by: 

<!-- Start of picture text -->
Γ P iν = � cνa Γ P ia (3.49)<br>a<br><!-- End of picture text -->

The two-index analogue is given by: 

<!-- Start of picture text -->
γP Q = � Γ Q ia ( ia|R )  V RP − 1/2 (3.50)<br>iaR<br><!-- End of picture text -->

The RI contribution to the Lagrangian is particularly convenient to calculate: 

<!-- Start of picture text -->
L RI ai = � cµa  � Γ P iν ( µν|Q )  V P Q − 1/2  (3.51)<br>µ 2 P Qν <br><!-- End of picture text -->

In a similar way, the remaining contributions to the energy weighted density matrix can be obtained efficiently. Note, however, that the response operator and solution of the CP-SCF equations still proceed via traditional four- index integrals since the SCF operator was built in this way. Thus, while the derivatives of the three-index integrals are readily and efficiently calculated, one still has the separable contribution to the gradient, which requires the derivatives of the four-index integrals. 

The conventional RI-MP2 energy and gradient calculations can be drastically accelerated by employing the RIJCOSX or RIJONX approximations. When the SCF reference uses RI-JK, the dedicated _RIJK-MP2 implementation_ is generally the more efficient choice for MP2 and double-hybrid DFT calculations. 

## **3.10.3 RIJK-MP2** 

The orca_rijkmp2 module provides an RI-MP2 implementation designed to work particularly efficiently with SCF reference wavefunctions using the _RI-JK approximation_ for both Coulomb and Hartree–Fock exchange. In addition to the conventional correlation-energy calculation, it supports spin-component scaling, analytical first derivatives, and orbital-optimized MP2. The implementation is available for RHF, UHF, and high-spin ROHF references and can be used with segmented and generally contracted basis sets. 

The main advantage of the dedicated module is that the SCF reference and the subsequent correlation calculation can use a consistent RI-based integral representation. In favorable cases, integral data and transformations can be reused, reducing redundant work. The module automatically checks whether the correlation fitting basis (AuxC) 

is identical to the Coulomb/exchange fitting basis (AuxJK). If AuxC = AuxJK, it exploits this equality to reuse the appropriate RI intermediates, providing further speedups particularly for **analytical gradient calculations and geometry optimizations** . No separate switch is needed to activate this optimization. 

For RIJK-MP2 gradient calculations and geometry optimizations, it is therefore recommended to use a suitable **/ JK auxiliary basis for both AuxJK and AuxC** , so that AuxC = AuxJK, whenever the basis is sufficiently accurate for correlation fitting as well. This is especially attractive for RIJK-OO-MP2 optimizations, where gradients are evaluated repeatedly. Separate /JK and /C auxiliary bases remain supported and may be preferable when required by the orbital basis or accuracy considerations; they simply do not benefit from the shared-basis optimization. 

For MP2 and double-hybrid DFT calculations based on an RI-JK reference, it is **usually beneficial to use the dedicated RIJKMP2 implementation** rather than the older RI-MP2 pathway. The actual gain depends on the system, basis set, hardware, and parallel execution settings. In particular, the use of RIJK in the SCF does not by itself establish which MP2 module was invoked; the selected correlation implementation should be checked in the output. 

The orca_mp2 and orca_rijkmp2 modules are **mutually exclusive** . Selecting RIJK-MP2, RIJKMP2, RIJK-SCS-MP2, or a RIJK-OO-MP2 variant dispatches the calculation to orca_rijkmp2; the conventional orca_mp2 module is not called in addition and is not an alternative backend within that job. By contrast, the ordinary MP2, RI-MP2, and OO-RI-MP2 keywords follow the conventional MP2 implementation. 

### **Basic Usage** 

The simple-input keywords RIJK-MP2 and RIJKMP2 invoke the dedicated orca_rijkmp2 module. They select RI for both the Coulomb and exchange contributions in the SCF, enable the RI treatment of the MP2 correlation energy, and disable COSX for this calculation. For example: 

! RIJK-MP2 def2-TZVP def2/JK def2-TZVP/C TightSCF * xyz 0 1 O 0.0000 0.0000 0.0000 H 0.0000 0.7570 0.5860 H 0.0000 -0.7570 0.5860 * 

The corresponding spin-component-scaled variant is selected with RIJK-SCS-MP2. It uses the usual same-spin and opposite-spin scaling parameters in the %mp2 block (see the _SCS-MP2 discussion_ ). 

! RIJK-SCS-MP2 def2-TZVP def2/JK def2-TZVP/C TightSCF 

* xyz 0 1 O 0.0000 0.0000 0.0000 H 0.0000 0.7570 0.5860 H 0.0000 -0.7570 0.5860 * 

The combination RIJK RI-MP2 is **not synonymous** with RIJK-MP2: the former specifies an RI-JK SCF reference for a calculation requested through the conventional RI-MP2 route (orca_mp2), whereas the latter explicitly selects orca_rijkmp2. The modules are not run together, and RIJKMP2 does not automatically fall back to orca_mp2. 

### **Energies, Gradients, and Reference Types** 

Both frozen-core and all-electron calculations are supported. The usual FrozenCore and NoFrozenCore options can be used, with the frozen-core approximation applied by default. Analytical gradients are available for RHF, UHF, and high-spin ROHF references, allowing geometry optimizations and numerical frequency calculations based on analytic gradients. This includes frozen-core and all-electron variants, as well as supported double-hybrid DFT calculations. 

For example, the following performs a high-spin ROHF RIJK-MP2 gradient calculation: 

! ROHF RIJK-MP2 def2-SVP def2/JK def2-SVP/C TightSCF EnGrad 

* xyz 0 2 O 0.0000 0.0000 0.0000 H 0.0000 0.0000 0.9700 * 

The dedicated module also provides relaxed-density construction for supported calculations. Higher-order response properties and analytical MP2 Hessians should not be inferred solely from the availability of analytical first derivatives; the corresponding property sections describe their supported implementations separately. 

### **CPCM Solvation** 

RIJK-MP2 calculations are compatible with CPCM, including the analytical first-derivative machinery used for geometry optimizations. This also applies to the conventional MP2 and RI-MP2 implementations in orca_mp2: CPCM is not restricted to one MP2 backend. The solvent model is requested in the same way as for other electronic-structure methods, without a separate RIJKMP2-specific switch. For example: 

! RIJK-MP2 def2-TZVP def2/JK def2-TZVP/C TightSCF CPCM(Water) Opt 

* xyz 0 1 O 0.0000 0.0000 0.0000 H 0.0000 0.7570 0.5860 H 0.0000 -0.7570 0.5860 * 

The corresponding MP2 or RI-MP2 keywords may also be combined with CPCM(Water) when using the conventional MP2 module. 

### **Orbital-Optimized RIJK-MP2** 

Orbital optimization is available in the dedicated RIJKMP2 implementation for RHF, UHF, and high-spin ROHF references. It optimizes the orbitals in the presence of the MP2 correlation contribution, rather than restricting them to the original SCF stationary point. The RIJK-OO-MP2 optimization uses a combination of first- and second-order orbital-optimization strategies. The following simple-input keywords select the available solver strategies: 

|Keyword|Orbital-optimization controls enabled|
|---|---|
|RIJK-OO-MP2,RIJK-OO-MP2(AUTO)|DIIS, BFGS, and BDIIS|
|RIJK-OO-MP2(DIIS)|DIIS only|
|RIJK-OO-MP2(BFGS)|DIIS, BFGS, and BDIIS|
|RIJK-OO-MP2(AH)|DIIS, BFGS, BDIIS, and augmented Hessian (AH)|

The unqualified keyword and (AUTO) configure the same strategies. The (BFGS) variant does **not** disable DIIS or BDIIS; similarly, (AH) enables the AH method _in addition_ to DIIS, BFGS, and BDIIS. These settings determine which orbital solvers are available to the optimization layer, not a requirement that every enabled solver be used on every iteration. 

For geometry optimizations with RIJK-OO-MP2, an SCF calculation is performed **only at the first geometry** to obtain the initial orbitals. At each subsequent geometry, the optimized orbitals from the preceding geometry are used to start the next orbital-optimized MP2 calculation directly. Thus, the geometry optimization does **not** repeat an independent SCF convergence at every step. This avoids unnecessary SCF iterations and maintains continuity of the orbital-optimized wavefunction along the optimization path. For the repeated gradient evaluations, choosing identical, suitably accurate /JK auxiliary bases for AuxJK and AuxC also enables the shared-basis RI optimization described above. 

! RIJK-OO-MP2 def2-TZVP def2/JK def2-TZVP/C TightSCF * xyz 0 1 O 0.0000 0.0000 0.0000 

H 0.0000 0.7570 0.5860 H 0.0000 -0.7570 0.5860 * 

### **Orbital-Optimization Controls in %mp2** 

The RIJKMP2 orbital optimizer can also be configured through the %mp2 block. **The following keywords are implemented only in orca_rijkmp2, not in the conventional orca_mp2 program.** Although the input is written in the %mp2 block, the settings are passed to orca_rijkmp2 and interpreted by its dedicated orbital-optimization machinery. They must therefore be used with a RIJK-OO-MP2 calculation; they do not extend the older OO-RI-MP2 optimizer in orca_mp2. 

The simple-input variants above establish useful combinations; the following keywords allow expert users to modify individual components or control the size and acceptance of orbital steps. 

|%mp2keyword|Description|
|---|---|
|OOUseDIIS|Enables the orbital DIIS optimizer.|
|OOUseBFGS|Enables the quasi-Newton BFGS stage.|
|OOUseBDIIS|Enables the BDIIS stage.|
|OOUseAH|Enables augmented-Hessian orbital steps.|
|OODIISMinHist|Minimum DIIS history length used for orbital extrapolation.|
|OODIISMaxHist|Maximum number of DIIS history vectors.|
|OOBFGSMaxHist|Maximum length of the BFGS history.|
|OOBDIISMaxHist|Maximum history length for BDIIS.|
|OOMaxStep|Maximum permitted orbital step.|
|OOMaxStepRMS|RMS limit applied to an orbital step.|
|OODIISMaxCoeff|Limit on the coefficients used in DIIS extrapolation.|
|OOMaxFirstOrderCoeff|Coefficient limit for a first-order orbital step.|
|OOBFGSStartGrad|Orbital-gradient criterion controlling entry into the BFGS stage.|
|OOBFGSCollectGrad|Orbital-gradient criterion controlling the collection of BFGS history information.|
|OOSemicanonicalStart|Selects semicanonical starting orbitals.|
|OONatOrbStart|Selects natural-orbital-based startingorbitals.|

All four OOUse... switches and the two starting-orbital switches are Boolean options; the history parameters are integers and the step and gradient criteria are real-valued parameters. Their numerical defaults are determined by the implementation and are not generally parameters that need adjustment for routine calculations. 

For example, the augmented-Hessian solver can be enabled in the ordinary RIJK-OO-MP2 calculation without switching to another simple-input variant: 

%mp2 OOUseDIIS true OOUseBFGS true OOUseBDIIS true OOUseAH true end 

Several alternative keyword spellings are accepted by the parser. They are **aliases of the same settings** , not additional independent optimization algorithms: 

|Preferred keyword|Accepted aliases|
|---|---|
|OOUseDIIS|OOUseMOMO,OOUseKDIIS,OOUseMODIIS|
|OODIISMaxHist|OODIISMaxEq|
|OOBDIISMaxHist|OOBDISMaxHist|
|OODIISMaxCoeff|OODIISMaxC|
|OOMaxFirstOrderCoeff|OOMax1stOrderCoeff|
|OOBFGSStartGrad|OOStartGrad|
|OOBFGSCollectGrad|OOCollectGrad|
|OOSemicanonicalStart|OOSemicanonStart|
|OONatOrbStart|OONatOrbsStart,OONaturalOrbStart,OONaturalOrbitalStart|

These controls belong **exclusively to the orbital optimizer in orca_rijkmp2** . They are not available in orca_mp2 and should not be confused with SCF DIIS/BFGS settings or the controls of the conventional OO-RI-MP2 optimizer. For ordinary applications, the simple-input presets are recommended; changes to the thresholds and history lengths are mainly useful in difficult convergence cases. 

The dedicated OO-MP2 variants are distinct from OO-RI-MP2, which invokes the conventional orbital-optimized RI-MP2 implementation described in _Orbital Optimized MP2 Methods_ . The modules are mutually exclusive, and the RIJKMP2-specific %mp2 controls described above cannot be used to configure orca_mp2. As for ordinary OO-MP2, orbital optimization is more expensive than a single MP2 energy calculation, but it can be advantageous when the SCF orbitals provide a poor starting point for perturbation theory. 

## **3.10.4 Calculating MP2 and RI-MP2 Energies** 

You can do conventional or integral direct MP2 calculations for RHF, UHF or high-spin ROHF reference wavefunctions. MP3 functionality is not implemented as part of the MP2 module, but can be accessed through the MDCI module. Analytic gradients are available for RHF and UHF in the conventional MP2 implementation; the dedicated _RIJKMP2 module_ additionally supports high-spin ROHF analytic gradients. Analytic MP2 Hessians are not available. The frozen core approximation is used by default. For RI-MP2 the _⟨S_<sup>ˆ2</sup> _⟩_ expectation value is computed in the unrestricted case according to [380]. An extensive coverage of MP2 exists in the literature.[215, 381, 382, 383, 384, 385, 386, 387, 388, 389, 390, 391, 392, 393] 

! MP2 def2-TZVP TightSCF %paras rCO = 1.20 ACOH = 120 rCH = 1.08 end * int 0 1 C 0 0 0 0.00 0.0 0.00 O 1 0 0 {rCO} 0.0 0.00 H 1 2 0 {rCH} {ACOH} 0.00 H 1 2 3 {rCH} {ACOH} 180.00 * 

### ℹ **Note** 

There are two algorithms for MP2 calculations without the RI approximation. The first one uses main memory as much as possible. The second one uses more disk space and is usually faster (in particular, if you run the calculations in single precision using ! FLOAT, UCFLOAT or CFLOAT). The memory algorithm is used by specifying Q1Opt >0 in the %mp2 block whereas the disk based algorithm is the default or specified by Q1Opt = -1. Gradients are presently only available for the memory based algorithm. 

The RI approximation to MP2[390, 391, 392, 393] is fairly easy to use, too. It results in a tremendous speedup of the calculation, while errors in energy differences are very small. For example, consider the same calculation as before: 

_# only the auxiliary basis set def2-TZVP/C is added to # the keyword line #_ ! RI-MP2 def2-TZVP def2-TZVP/C TightSCF %mp2 MaxCore 100 end %paras rCO = 1.20 ACOH = 120 rCH = 1.08 end * int 0 1 C 0 0 0 0.00 0.0 0.00 O 1 0 0 {rCO} 0.0 0.00 H 1 2 0 {rCH} {ACOH} 0.00 H 1 2 3 {rCH} {ACOH} 180.00 * 

Generally, the RI approximation can be switched on by setting RI true in the %mp2 block. Specification of an appropriate auxiliary basis set (“/C”) for correlated calculations is required. Note that if the RIJCOSX method (section _RIJCOSX_ ) or the RI-JK method (section _RI-JK_ ) is used to accelerate the SCF calculation, then two basis sets should be specified: firstly the appropriate Coulomb (“/J”) or exchange fitting set (“/JK”), and secondly the correlation fitting set (“/C”), as shown in the example below. 

_# Simple input line for RIJCOSX:_ ! RHF RI-MP2 RIJCOSX def2-TZVP def2/J def2-TZVP/C TightSCF _# Simple input line for RI-JK with the conventional RI-MP2 backend:_ ! RHF RI-MP2 RI-JK def2-TZVP def2/JK def2-TZVP/C TightSCF _# Explicitly select the dedicated RIJKMP2 backend instead:_ ! RHF RIJK-MP2 def2-TZVP def2/JK def2-TZVP/C TightSCF 

The MP2 module can also do Grimme’s spin-component scaled MP2 [394]. It is a semi-empirical modification of MP2 which applies different scaling factors to same-spin and opposite-spin components of the MP2 energy. Typically it gives fairly bit better results than MP2 itself. 

_# # Spin-component scaled MP2 example #_ ! SCS-MP2 def2-TZVPP TightSCF %paras rCO = 1.20 ACOH = 120 rCH = 1.08 end * int 0 1 C 0 0 0 0.00 0.0 0.00 O 1 0 0 {rCO} 0.0 0.00 H 1 2 0 {rCH} {ACOH} 0.00 H 1 2 3 {rCH} {ACOH} 180.00 * 

Energy differences with SCS-MP2 appear to be much better than with MP2 itself according to Grimme’s detailed evaluation study. For the sake of efficiency, it is beneficial to make use of the RI approximation using the RI-SCS-MP2 keyword. The opposite-spin and same-spin scaling factors can be modified using PS and PT in the %mp2 block, respectively. By default, PS = 6/5 and PT = 1/3. 

### ℹ **Note** 

In very large RI-MP2 runs you can cut down the amount of main memory used by a factor of two if you use the keyword ! FLOAT. This is more important in gradient runs than in single point runs. Deviations from double 

precision values for energies and gradients should be in the _µ_ Eh and sub- _µ_ Eh range. However, we have met cases where this option introduced a large and unacceptable error, in particular in transition metal calculations. You are therefore advised to be careful and check things out beforehand. 

A word of caution is due regarding MP2 calculations with a linearly dependent basis. This can happen, for example, with very diffuse basis sets (see _Linear Dependence_ for more information). If some vectors were removed from the basis in the SCF procedure, those redundant vectors are still present as “virtual” functions with a zero orbital energy in the MP2 calculation. When the number of redundant vectors is small, this is often not critical (and when their number is large, one should probably use a different basis). However, it is better to avoid linearly dependent basis sets in MP2 calculations whenever possible. Moreover, in such a situation the orbitals should not be read with the MORead and NoIter keywords, as that is going to produce wrong results! 

## **3.10.5 Frozen Core Options** 

In MP2 energy and gradient runs the Frozen Core (FC) approximation is applied by default. This implies that the core electrons are not included in the perturbation treatment, since the inclusion of dynamic correlation in the core electrons usually effects relative energies or geometry parameters insignificantly. 

The frozen core option can be switched on or off with FrozenCore or NoFrozenCore in the simple input line. Furthermore, frozen orbitals can be selected by means of an energy window: 

%method FrozenCore FC_EWIN end %mp2 ewin -1.5, 1.0e3 end 

More information and the different options can be found in section _Frozen Core Options_ 

## **3.10.6 MP2 and RI-MP2 Gradients** 

Geometry optimization with MP2, RI-MP2, SCS-MP2 and RI-SCS-MP2 proceeds just as with any SCF method. Analytical nuclear Hessians are not available for MP2 or RI-MP2; vibrational frequencies can instead be evaluated by numerical differentiation of analytical gradients. This limitation is distinct from the available electric- and magneticfield response properties described below. The RIJCOSX approximation (section _RIJCOSX_ ) is supported in RI-MP2 and hence also in double-hybrid DFT gradient runs (it is in fact the default for double-hybrid DFT since ORCA 5.0). This leads to large speedups in larger calculations, particularly if the basis sets are accurate. 

_# # MP2 optimization example #_ ! SCS-MP2 def2-TZVP OPT NoFrozenCore * int 0 1 C 0 0 0 0.00 0.0 0.00 O 1 0 0 1.20 0.0 0.00 H 1 2 0 1.09 120.0 0.00 H 1 2 3 1.09 120.0 180.00 * 

This job results in: 

--------------------------------------------------------------------------Redundant Internal Coordinates --- Optimized Parameters --(Angstroem and degrees) Definition OldVal dE/dq Step FinalVal ---------------------------------------------------------------------------1. B(O 1,C 0) 1.2081 0.000488 -0.0003 1.2078 2. B(H 2,C 0) 1.1027 0.000009 -0.0000 1.1027 3. B(H 3,C 0) 1.1027 0.000009 -0.0000 1.1027 

||||||||||(continued from previous page)|
|---|---|---|---|---|---|---|---|---|---|
|4. A(O|1,C|0,H|3)||121.85|0.000026|-0.00|121.85||
|5. A(H|2,C|0,H|3)||116.29|-0.000053|0.01|116.30||
|6. A(O|1,C|0,H|2)||121.85|0.000026|-0.00|121.85||
|7. I(O|1,H|3,H|2,C|0)|-0.00|-0.000000|0.00|0.00||

Just to demonstrate the accuracy of RI-MP2, here is the result with RI-SCS-MP2 instead of SCS-MP2, with the addition of def2-TZVP/C: 

--------------------------------------------------------------------------Redundant Internal Coordinates --- Optimized Parameters --(Angstroem and degrees) Definition OldVal dE/dq Step FinalVal ---------------------------------------------------------------------------1. B(O 1,C 0) 1.2081 0.000487 -0.0003 1.2078 2. B(H 2,C 0) 1.1027 0.000009 -0.0000 1.1027 3. B(H 3,C 0) 1.1027 0.000009 -0.0000 1.1027 4. A(O 1,C 0,H 3) 121.85 0.000026 -0.00 121.85 5. A(H 2,C 0,H 3) 116.29 -0.000053 0.01 116.30 6. A(O 1,C 0,H 2) 121.85 0.000026 -0.00 121.85 7. I(O 1,H 3,H 2,C 0) -0.00 0.000000 -0.00 -0.00 

You see that _nothing_ is lost in the optimized geometry through the RI approximation thanks to the efficient and accurate RI-auxiliary basis sets of the Karlsruhe group (in general the deviations in the geometries between standard MP2 and RI-MP2 are very small). Thus, RI-MP2 really is a substantial improvement in efficiency over standard MP2. 

Geometric gradients can be calculated with RI-MP2 in conjunction with the RIJCOSX method. They are called the same way as with a conventional SCF wave function, for example to perform a geometry optimization with tight convergence parameters: For vibrational frequencies at the MP2 or RI-MP2 level, use NumFreq, since analytical nuclear Hessians are not available. 

! RI-MP2 def2-TZVPP def2/J def2-TZVPP/C TightSCF RIJCOSX ! TightOpt ... 

## **3.10.7 RIJCOSX-RI-MP2 Gradients** 

Additional grids are introduced for the RIJCOSX-MP2 gradient. They have sensible default settings and therefore do not usually require any intervention from the user. However, a number of expert options are available, as described below. 

The COSX terms in the Z-vector equations are calculated on a grid, controlled by the keywords Z_GridX and Z_IntAccX, as discussed in sections _Method Specific Grid Control_ and _CP-SCF Options_ . For example, the DefGrid3 CP-SCF COSX grid can be requested as: 

%method Z_GridX 2 # Lebedev 110-point grid Z_IntAccX 3.067 # radial integration accuracy end 

The grid used for evaluation of the response operator on the right-hand side of the Z-vector equations (see for example eqs (3.74) and (3.75)) can be independently selected using the keyword Z_GridX_RHS. Note that starting with ORCA 5, the usage is different to Z_GridX - the choice is between one of the three grids used during the RIJCOSX SCF procedure: a small grid for the initial iterations, a medium grid for the final iterations (default in ORCA 5), and a large grid to evaluate the energy more accurately after the iterations have converged. 

%method Z_GridX_RHS 1 # small SCF grid 2 # medium SCF grid (default) 3 # large SCF grid end 

Yet another grid is used to evaluate basis functions derivatives. Appropriate parameters are chosen through ! DefGridn (in addition to the three SCF grids), but one can override this by setting the angular (GridX) and radial (IntAccX) grids explicitly through: 

%mp2 GridX 4 # default 4: angular Lebedev grid 302 IntAccX 4.871 # radial grid end 

## **3.10.8 MP2 Properties, Densities and Natural Orbitals** 

The conventional MP2 and RI-MP2 implementations can be used to calculate electric and magnetic properties such as dipole moments, polarizabilities, hyperfine couplings, g-tensors or NMR chemical shielding tensors. For this purpose, the appropriate MP2 density needs to be requested - otherwise the properties are calculated using the SCF density! 

Two types of densities can be constructed - an “unrelaxed” density (which basically corresponds to the MP2 expectation value density) and a “relaxed” density which incorporates orbital relaxation. For both sets of densities a population analysis is printed if the SCF calculation also requested this population analysis. These two densities are stored as JobName.pmp2ur.tmp and JobName.pmp2re.tmp, respectively. For the open shell case case the corresponding spin densities are also constructed and stored as JobName.rmp2ur.tmp and JobName.rmp2re.tmp. 

In addition to the density options, the user has the ability to construct MP2 natural orbitals. If relaxed densities are available, the program uses the relaxed densities and otherwise the unrelaxed ones. The natural orbitals are stored as JobName.mp2nat which is a GBW type file that can be read as input for other jobs (for example, it is sensible to start CASSCF calculations from MP2 natural orbitals). The density construction can be controlled separately in the input file (even without running a gradient or optimization) by: 

_# # MP2 densities and natural orbitals #_ %mp2 Density none # no density unrelaxed # unrelaxed density relaxed # relaxed density NatOrbs true # Natural orbital construction on or off end 

Below is a calculation of the dipole and quadrupole moments of a water molecule: 

! RI-MP2 def2-SVP def2-SVP/C %mp2 density relaxed end %elprop dipole true quadrupole true end * int 0 1 O 0 0 0 0 0 0 H 1 0 0 0.9584 0 0 H 1 2 0 0.9584 104.45 0 * 

Another example is a simple g-tensor calculation with MP2: 

! RI-MP2 def2-SVP def2-SVP/C TightSCF SOMF(1X) NoFrozenCore %eprnmr gtensor 1 ori CenterOfElCharge end 

%mp2 density relaxed end * int 1 2 O 0 0 0 0 0 0 H 1 0 0 1.1056 0 0 H 1 2 0 1.1056 109.62 0 * 

NMR chemical shielding as well as g-tensor calculations with GIAOs are only available for RI-MP2. The input for NMR chemical shielding looks as follows: 

! RIJK RI-MP2 def2-SVP def2/JK def2-SVP/C TightSCF NMR NoFrozenCore %mp2 density relaxed # required end * int 0 1 O 0 0 0 0 0 0 H 1 0 0 1.1056 0 0 H 1 2 0 1.1056 109.62 0 * 

Note that by default core electrons are not correlated unless the NoFrozenCore keyword is present. 

For details, see sections _Perturbation Theory - MP2_ and _MP2 Level Magnetic Properties_ . 

## **3.10.9 RI-MP2 and Double-Hybrid DFT Response Properties** 

For RI-MP2 (and double-hybrid functionals), the electric-field response (for dipole polarizabilities), magnetic-field response (for NMR shieldings and EPR _g_ -tensors), and nucleus-orbit response (for the orbital hyperfine coupling contribution _A_ orb) are available through a dedicated response implementation. These electronic response properties should not be confused with analytical nuclear Hessians, which are not available for MP2 or RI-MP2. The response implementation uses the RI approximation throughout (including the four-external contribution) and supports frozen core orbitals. The implementation is described in detail in refs [395, 396]. Consider the following input for a GIAORI-MP2 NMR shielding calculation: 

! RIJK RI-MP2 def2-SVP def2/JK def2-SVP/C TightSCF NMR NoFrozenCore %mp2 Density relaxed # required UsePertCanOrbs true # Whether to use perturbed canonical orbitals for # the internal block of the perturbed Fock matrix PertCan_EThresh 1e-6 # Energy threshold for special treatment of # degenerate orbital pairs PertCan_UThresh 10 # Coefficient threshold for special treatment of # strongly interacting orbital pairs FCut 1e-5 # Threshold for internal perturbed Fock elements RespStoreT true # Whether to precalculate and store all necessary # unperturbed amplitudes on disk RespDijConv false # Whether to store intermediates required for the # internal block of the response density on disk end * int 0 1 O 0 0 0 0 0 0 H 1 0 0 1.1056 0 0 H 1 2 0 1.1056 109.62 0 * 

By default perturbed canonical orbitals are used for the occupied block, i.e., the internal orbital rotation coefficients are chosen as 

<!-- Start of picture text -->
F ( B ) − S ( B )<br>ij ij εj<br>U B<br>ij =<br>εj − εi<br><!-- End of picture text -->

which results in _Fij_<sup>**B**= 0, thereby eliminating its contribution to the perturbed amplitudes:</sup> 

<!-- Start of picture text -->
Tab ij, B ←− � � Tab ikF  B kj +  T kj ab F  B ki � (3.52)<br>k<br>If  |ϵj − ϵi| <  PertCan_EThresh or  |Uij B| >  PertCan_UThresh, then  U  B ij is chosen using the standard formula<br>U B<br>ij =  − 1 2 S ij ( B )<br><!-- End of picture text -->

And the relevant contributions to eq (3.52) are added, unless �� _F_ **B** _ij_ �� _<_ FCut. The required amplitudes **T** _ik_ and **T** _kj_ (all amplitudes, in case UsePertCanOrbs = false) are stored on disk if RespStoreT = true or recalculated as needed otherwise. The latter option is significantly slower and not recommended unless disk space is an issue. Similarly, in the case of insufficient RAM, the option RespDijConv = true tells ORCA to store all amplitudes in the batch (required to calculate _Dij_<sup>**B**)ondisk,ratherthankeeptheminmemory.The3-index2-particledensities,</sup> needed for the right-hand side of the Z-vector equations, are always stored on disk. 

Note also that in this implementation the RIJCOSX Fock-response terms are calculated with one of the SCF grids, chosen with Z_GridX_RHS (see section _CP-SCF Options_ ). 

## **3.10.10 Local MP2 calculations (DLPNO-MP2)** 

Purely domain-based local MP2 methodology dates back to Pulay and has been developed further by Werner, Schütz and co-workers. ORCA features a local MP2 method (DLPNO-MP2) that combines the ideas of domains and local pair natural orbitals, so that RI-MP2 energies are reproduced efficiently to within chemical accuracy. Its default thresholds are chosen to reproduce about 99.9% of the total RI-MP2 correlation energy, resulting in an accuracy of a fraction of 1 kcal/mol for energy differences. Due to the intricate connections with other DLPNO methods, reading of the section _Local correlation (DLPNO)_ is recommended. A full description of the method for RHF reference wave functions has been published.[397] 

The local MP2 method becomes truly beneficial for very large molecules and can be used to compute energies of systems containing several hundred atoms. Fig. 3.6 shows the scaling behavior for linear alkane chains. Note that this represents an idealized situation. For three-dimensional molecules the crossover with canonical RI-MP2 is going to occur at a later point. 

Fig. 3.6: Scaling of the DLPNO-MP2 method with default thresholds for linear alkane chains in def2-TZVP basis. Shown are also the times for the corresponding Hartree-Fock calculations with RIJCOSX and for RI-MP2. 

Since DLPNO-MP2 employs an auxiliary basis set to evaluate integrals, its energies converge systematically to RIMP2 as thresholds are tightened. The computational effort of DLPNO-MP2 with default settings is usually comparable with or less than that of a Hartree-Fock calculation. However, for small and medium-sized molecules, RI-MP2 is even faster than DLPNO-MP2. 

Calculations on open-shell systems are supported through a UHF treatment. While most approximations are consistent between the RHF and UHF versions, this is not true for the PNO spaces. **DLPNO-MP2 gives different energies for closed-shell molecules in the RHF and UHF formalisms. When calculating reaction energies or other energy differences involving open-shell species, energies of closed-shell species must also be calculated with UHF-DLPNO-MP2, and not with RHF-DLPNO-MP2.** As for canonical MP2, ROHF reference wave functions are subject to an ROMP2 treatment through the UHF machinery. It is not consistent with the RHF version of DLPNO-MP2, unlike in the case of RHF-/ROHF-DLPNO-CCSD. 

In the following, the most important design principles of the RHF-DLPNO-MP2 are pointed out: 

Both DLPNO-CCSD(T) and DLPNO-MP2 are linear-scaling methods (albeit the former has a larger prefactor). This means that if a DLPNO-MP2 calculation can be performed, DLPNO-CCSD(T) is often going to be within reach, too. However, CCSD(T) is generally much more accurate than MP2 and thus should be given preference. 

A correlation fitting set must be provided, as the method makes use of the RI approximation. 

Canonical RI-MP2 energy differences are typically reproduced to within a fraction of 1 kcal/mol. The default thresholds have been chosen so as to reproduce about 99 _._ 9 % of the total RI-MP2 correlation energy. 

The preferred way to control the accuracy of the method is by means of specifying “LoosePNO”, “NormalPNO” and “TightPNO” keywords. “NormalPNO” corresponds to default settings and does not need to be given explicitly. More details and an exhaustive list of input parameters are provided in section _Local MP2 calculations (DLPNO-MP2)_ . Note that the thresholds differ from DLPNO coupled cluster. 

Results obtained from RI-MP2 and DLPNO-MP2, or from DLPNO-MP2 with different accuracy settings, must never be mixed, such as when computing energy differences. In calculations involving open-shell species, even the closed-shell molecules need to be subject to a UHF treatment. 

Spin-component scaled DLPNO-MP2 calculations are invoked by using the ! DLPNO-SCS-MP2 keyword instead of ! DLPNO-MP2 in the simple input line. Weights for same-spin and opposite-spin contributions can be adjusted as described for the canonical SCS-MP2 method. Likewise, there is a DLPNO-SOS-MP2 keyword to set the parameters defined by the SOS-MP2 method (but there is no Laplace transformation involved). 

The frozen core approximation is used by default. If core orbitals are involved in the calculation, they are subject to the treatment described in section _Local MP2 calculations (DLPNO-MP2)_ . 

Calculations can be performed in parallel. 

It may be beneficial to accelerate the Hartree-Fock calculation by means of the RIJCOSX method (requiring specification of a second auxiliary set). 

Unlike in the 2013 version of the DLPNO methodology, domains are selected by means of the differential overlap ~~��~~ _i_<sup>2</sup> ( **r** )˜ _µ_<sup>_′_2</sup> ( **r** ) _d_ **r** between localized MOs _i_ and projected atomic orbitals (PAOs) _µ_ ˜<sup>_′_</sup> which are normalized to unity. 

The default value for the corresponding cutoff is _T_ CutDO = 10<sup>_−_2</sup> . 

MP2 amplitudes for each pair of localized orbitals _ij_ are expressed in a basis of pair natural orbitals (PNOs) _a_ ˜ _ij_ . PNOs are obtained from diagonalization of an approximate, “semicanonical” MP2 pair density **D**<sup>_ij_</sup> . Only PNOs with an occupation number _> T_ CutPNO are retained, with a default value of _T_ CutPNO = 10<sup>_−_8</sup> for DLPNO-MP2. The pair density is given by: 

<!-- Start of picture text -->
( iµ ˜ |jν ˜)<br>T ij<br>D ij =  T ij† T ˜ ij +  T ij  ˜ T ij† where µ ˜ ν ˜ =  − εµ ˜ +  εν ˜ − Fii − Fjj<br>T ˜ ij = (1 +  δij ) − 1 � 4 T ij − 2 T ij† �<br><!-- End of picture text -->

Since the occupied block of the Fock matrix is not diagonal in the basis of localized orbitals, the MP2 amplitudes **T**<sup>_ij_</sup> are obtained by solving the following set of residual equations iteratively (where subscripts of PNOs have been dropped): 

<!-- Start of picture text -->
Ra ij ˜ ˜ b = � ia ˜��� j ˜ b � + � εa ˜ +  ε ˜ b − Fii − Fjj � Ta ˜ ij ˜ b − � � FikSa ˜ ij,kj c ˜ Tc ˜ kj d ˜ S d kj,ij ˜˜ b − � � FkjSa ˜ ij,ik c ˜ Tc ˜ ik d ˜ S d ik,ij ˜˜ b = 0<br>k̸ = i c ˜ d ˜ k̸ = j c ˜ d ˜<br><!-- End of picture text -->

The largest part of the error relative to canonical RI-MP2 is controlled by the domain (TCutDO) and PNO (TCutPNO) thresholds, which should be adequate for most applications. If increased accuracy is needed (e.g. for studying weak interactions), tighter truncation criteria can be invoked by means of the ! TightPNO keyword. Conversely, a less accurate but faster calculation can be performed with the ! LoosePNO keyword. For more details refer to table Table 3.42. 

Fitting domains are determined by means of orbital Mulliken populations with a threshold _T_ CutMKN = 10<sup>_−_3</sup> . This threshold results in an error contribution that is typically about an order of magnitude smaller than the overall total energy deviation from RI-MP2. 

Prior to performing the local MP2 calculation, pairs of localized molecular orbitals _ij_ are prescreened using an MP2 energy estimate with a dipole approximation, and the differential overlap integral between orbitals _i_ and _j_ . This procedure has been chosen conservatively and leads to minimal errors. 

Residual evaluation can be accelerated significantly by neglecting terms with associated Fock matrix elements _Fik_ and _Fkj_ below _F_ Cut = 10<sup>_−_5</sup> . Errors resulting from this approximation are typically below 1 _µ_ Eh and thus negligible. 

Sparsity of the MO and PAO coefficient matrices in atomic orbital basis is exploited to accelerate integral transformations for large systems. Truncation of the coefficients is controlled by a parameter _T_ CutC. Neglect of these coefficients has to be performed very carefully in order to avoid uncontrollable errors. The threshold has been chosen so as to make the errors essentially vanish. 

By default, core orbitals are frozen in the MP2 module. However, if core orbitals are subject to an MP2 treatment, it is necessary to use a tighter PNO cutoff for pairs involving at least one core orbital. For this purpose core orbitals and valence orbitals are localized separately. The cutoff for pairs involving core orbitals is given by _T_ CutPNO _× T_ ScalePNO_Core, where _T_ ScalePNO_Core = 10<sup>_−_2</sup> by default. For more details refer to section _Including (semi)core orbitals in the correlation treatment_ . 

The UHF-DLPNO-MP2 implementation differs somewhat from the RHF case, particularly regarding construction of PNOs, as described below. 

A separate set of PAOs _µ_ ˜<sup>_′_</sup> _α_<sup>and</sup><sup>_µ_˜</sup><sup>_′_</sup> _β_<sup>is obtained for each spin case.</sup> 

For _αβ_ pairs, separate pair domains of PAOs need to be determined for each spin case. For example, the _α_ pair domain [ _iαjβ_ ] _α_ is the union of the domains [ _iα_ ] _α_ and [ _jβ_ ] _α_ . The latter domain [ _jβ_ ] _α_ is determined by evaluating the spatial differential overlap between _jβ_ and _α_ -spin PAOs _µ_ ˜ _α_<sup>_′_.</sup> 

One set of PNOs is needed for each same-spin pair. Opposite-spin pairs require a set of _α_ -PNOs and a set of _β_ -PNOs. In total this results in four types of PNO sets. 

Semicanonical amplitudes are obtained as follows, where _i, j_ are spin orbitals and _µ_ ˜ _ν_ ˜ are nonredundant spin PAOs. 

<!-- Start of picture text -->
⟨ij||µ ˜ ν ˜ ⟩<br>T ij<br>µ ˜ ν ˜ =  −<br>εµ ˜ +  εν ˜ − Fii − Fjj<br><!-- End of picture text -->

In the same-spin case _⟨iαjα||µ_ ˜ _αν_ ˜ _α⟩_ = _⟨ij|µ_ ˜ _ν_ ˜ _⟩−⟨ij|ν_ ˜ _µ_ ˜ _⟩_ , while in the opposite-spin case _⟨iαjβ||µ_ ˜ _αν_ ˜ _β⟩_ = _⟨ij|µ_ ˜ _ν_ ˜ _⟩_ . 

For opposite-spin pairs, _α_ -PNOs and _β_ -PNOs are obtained from diagonalisation of **T**<sup>_ij_</sup> **T**<sup>_ij†_</sup> and **T**<sup>_ij†_</sup> **T**<sup>_ij_</sup> , respectively. For same-spin pairs the pair density is symmetric and only one set of PNOs is needed. PNOs are discarded whenever the absolute value of their natural occupation number is below the threshold _T_ CutPNO. 

<!-- Start of picture text -->
The following residual equations need to be solved for the cases  Ra i ˜ α α j ˜ b α α ,  R a i ˜ β β j ˜ b β β and  R a i ˜ α α j ˜ b β β :<br>Ra i ˜ σ σ j ˜ b τ τ = � ij ������ a ˜˜ b � + � εa ˜ +  ε ˜ b − Fii − Fjj � Ta ˜ ij ˜ b<br>− � � FikSa ˜ ij,kj c ˜ Tc ˜ kj d ˜ S d kj,ij ˜˜ b − � � FkjSa ˜ ij,ik c ˜ Tc ˜ ik d ˜ S d ik,ij ˜˜ b = 0<br>kσ̸ = iσ c ˜ σd ˜ τ kτ̸  = jτ c ˜ σd ˜ τ<br><!-- End of picture text -->

Most approximations are consistent between the RHF and UHF schemes, with the exception of the PNO truncation. This means that results would match for closed-shell molecules with _T_ CutPNO = 0 (provided both Hartree-Fock solutions are identical), but this is not true whenever the PNO space is truncated. Therefore, UHF-DLPNO-MP2 energies should only be compared to other UHF-DLPNO-MP2 energies, even for closed-shell species. 

We found that it is necessary to use tighter PNO thresholds for UHF-DLPNO-MP2. With NormalPNO settings the default value is _T_ CutPNO = 10<sup>_−_9</sup> . For an overview of accuracy settings refer to table Table 3.42. As in the RHF implementation, the PNO cutoff for pairs involving core orbitals is scaled with _T_ ScalePNO_Core. 

Input for DLPNO-MP2 requires little specification from the user: 

_# DLPNO-MP2 calculation with standard settings # sufficient for most purposes_ ! def2-TZVP def2-TZVP/C DLPNO-MP2 TightSCF _# OR: DLPNO-MP2 with tighter thresholds # May be interesting for weak interactions, calculations with diffuse basis sets etc._ ! def2-TZVP def2-TZVP/C DLPNO-MP2 TightPNO TightSCF %maxcore 2000 *xyz 0 1 ... (coordinates) * 

Explicit correlation has been implemented in the DLPNO-MP2-F12 methodology for RHF reference wave functions.[398] The available approaches are C (keyword ! DLPNO-MP2-F12) and the somewhat more approximate D (keyword ! DLPNO-MP2-F12/D). Approach D is generally recommended as it results in a significant speedup while leading only to small errors relative to approach C. In addition to the MO and correlation fitting sets, a CABS basis set is also required for both F12 approaches as shown below. 

_# DLPNO-MP2-F12 calculation using approach C_ ! cc-pVDZ-F12 aug-cc-pVDZ/C cc-pVDZ-F12-CABS DLPNO-MP2-F12 TightSCF _# OR: DLPNO-MP2-F12 calculation using approach D (recommended)_ ! cc-pVDZ-F12 aug-cc-pVDZ/C cc-pVDZ-F12-CABS DLPNO-MP2-F12/D TightSCF 

Table 3.42: Accuracy settings for DLPNO-MP2. 

|Setting|_T_CutDO|_T_CutPNO (RHF)|_T_CutPNO (UHF)|Localization|
|---|---|---|---|---|
|LoosePNO|2_×_10<sup>_−_2</sup>|10<sup>_−_7</sup>|10<sup>_−_8</sup>|AHFB|
|NormalPNO|1_×_10<sup>_−_2</sup>|10<sup>_−_8</sup>|10<sup>_−_9</sup>|AHFB|
|TightPNO|5_×_10<sup>_−_3</sup>|10<sup>_−_9</sup>|10<sup>_−_10</sup>|AHFB|
|VeryTightPNO|2_._5_×_10<sup>_−_3</sup>|10<sup>_−_10</sup>|10<sup>_−_11</sup>|AHFB|

Options specific to DLPNO-MP2 are listed below. 

%mp2 DLPNO false # Do DLPNO-MP2 (also requires RI true) TolE 1e-6 # Energy convergence threshold. Default: TolE of SCF TolR 5e-6 # Residual convergence threshold. Default: 5 * TolE MaxPNOIter 100 # Maximum number of residual iterations MaxLocIter 128 # Maximum number of iterations for orbital # localization LocMet AHFB # Localization method # options: FB, PM, IAOIBO, IAOBOYS, NEWBOYS, AHFB LocTol 1e-6 # Localization convergence tolerance # Default: 0.1 * TolG from SCF DIISStart_PNO 0 # First iteration to invoke DIIS extrapolation MaxDIIS_PNO 7 # length of DIIS vector Damp1_PNO 0.5 # Damping before DIIS is started Damp2_PNO 0.0 # Damping with DIIS MP2Shift_PNO 0.2 # level shift in amplitude update (Eh) _# Truncation parameters:_ TCutPNO 1e-8 # PNO occupation number cutoff (RHF) 1e-9 # PNO occupation number cutoff (UHF) TScalePNO_Core 1e-2 # Core PNO scaling factor TCutDO 1e-2 # Differential overlap cutoff for domain selection TCutMKN 1e-3 # Mulliken population cutoff for fitting # domain selection 

FCut 1e-5 # Occupied Fock matrix element cutoff TCutPre 1e-6 # Energy threshold for dipole prescreening TCutDOij 1e-5 # Maximum differential overlap between screened MOs TCutDOPre 3e-2 # Cutoff to select PAOs for domains in prescreening TCutC 1e-3 # Cutoff for PAO coefficient truncation ScaleTCutC_MO 1.0 # Cutoff for MO truncation: TCutC * ScaleTCutC_MO PAOOverlapThresh 1e-8 # Threshold for constructing non-redundant PAOs end 

## **3.10.11 Local MP2 gradients** 

The analytical gradient has been implemented for the RHF variant of the DLPNO-MP2 method.[399, 400] It is a complete derivative of all components in the DLPNO-MP2 energy, and the results are therefore expected to coincide with numerical derivatives of DLPNO-MP2 (minus the noise). 

### General remarks: 

No gradient is presently implemented for the UHF-DLPNO-MP2 variant. 

Spin-component scaled MP2 is supported by the gradient. 

Double-hybrid density functionals are supported by the gradient. 

Only Foster-Boys localization is presently supported. The default converger is AHFB with a convergence tolerance that is automatically bound by a constant factor to the SCF orbital gradient tolerance. Using a different converger is possible, but discouraged, as the orbital localization needs to be sufficiently tightly converged. 

When calculating properties without the full nuclear gradient, the relaxed MP2 density should be requested. 

A number of points regarding geometry optimizations (not all of them specific to DLPNO-MP2) are worth keeping in mind: 

As of 2018, we expect that the DLPNO-MP2 gradient can most beneficially be used for geometry optimizations of systems containing around 70-150 atoms. It may be faster than RI-MP2 even for systems containing 50-60 atoms or less, but the timing difference is probably not going to be very large. Of course, structures containing 200 atoms and above can (and have been) optimized, but this may take long if many geometry steps are required. On the other hand, single point gradient or density calculations can be performed for systems containing many hundred atoms. 

DLPNO-MP2 is a substantially more expensive method for geometry optimizations than GGA or hybrid DFT functionals. Therefore, it is generally a good idea to start a geometry optimization with a structure that is already optimized at dispersion-corrected DFT level. 

RIJCOSX can be used to accelerate exchange evaluation substantially. However, great care needs to be exercised with the grid settings. Insufficiently large grids may lead, for example, to non-planar distortions of planar molecules. The updated default grids in ORCA 5 (DefGrid2-3) should be sufficiently accurate to optimize neutral main group compounds. We therefore recommend these grids for general use with some careful checking in more complicated cases. Even with these grids, the calculation is a lot faster than “regular” Hartree-Fock with basis sets of triple zeta quality (or larger). 

Using RIJONX is also possible. 

Sufficiently large grids should be used for the exchange-correlation functional of double hybrids. The SCF calculation takes only a fraction of the time that is needed for DLPNO-MP2, and sacrificing quality because of an insufficiently accurate grid is a waste of computer time. 

Optimization of large structures is often a challenge for the geometry optimizer. It may help to change the trust radius settings, to modify the settings of the AddExtraBonds feature, or to change other settings of the geometry optimizer. Sometimes it may be beneficial to check the geometry optimizer settings with a less demanding electronic structure method. 

Finally, problems with a geometry optimization may in some cases indeed be caused by the DLPNO approximations. Using LoosePNO for accurate calculations is not recommended anyway, and difficulties with NormalPNO settings are possibly rectified by switching to TightPNO. 

During the development process, a number of difficulties were encountered related to the orbital localization Z-vector equations. Great care was taken to work around these problems and to make the procedures as robust as possible, but a number of settings can be changed. For more information on these aspects, we recommend consulting the full paper on the DLPNO-MP2 gradient [400]. 

Several different solvers are implemented for the orbital localization Z-vector equations. The default is an iterative conjugate gradient solver. As an alternative, the DIIS-accelerated Jacobi solver can be used, but it tends to be inferior to the conjugate gradient solver. Moreover, a direct solver is available as a fail-safe alternative for smaller systems. As the dimension of the linear equation system is _n_ ( _n −_ 1)/2 for _n_ occupied orbitals, the memory requirement and FLOP count increase as _O_ ( _n_<sup>4</sup> ) and _O_ ( _n_<sup>6</sup> ), respectively, and using the direct solver becomes unfeasible for large systems. 

Settings for the CPSCF solver are specified the same way as for canonical MP2. 

Under specific circumstances, the orbital Hessian of the orbital localization function may have zero or near-zero eigenvalues, which can lead to singular localization Z-vector equations. In particular, it is typically a consequence of continuously degenerate localized orbitals, which may (but do not need to) appear in some molecular symmetries.[401] A typical symptom are natural occupation number above 2 and below 0 for systems that would be expected to have MP2 density eigenvalues between 2 and 0 without the DLPNO approximations. 

In order to work around the aforementioned problem, a procedure has been implemented to eliminate singular or near-singular eigenvectors of the localization function orbital Hessian. Vectors with an eigenvalue smaller than ZLoc_EThresh (or ZLoc_EThresh_core for the core orbitals) are subject to the modified procedure. If the program eliminates any eigenvectors, it might sometimes be a good idea to check if calculated properties are reasonable (or at least to check the natural occupation numbers). Eigenvectors of the Hessian are calculated by Davidson diagonalization by default, but direct diagonalization can be chosen for smaller systems, instead. 

Diagonalization of the localization orbital Hessian can be switched off altogether by setting ZLoc_EThresh to 0. 

If the “Asymmetric localization equation residual norm” exceeds the localization Z-vector equation tolerance (ZLoc_Tol), there are typically two plausible reasons: (1) the localized orbitals are not sufficiently tightly converged (too large LocTol) or unconverged, or (2) the orbital localization Hessian has got small eigenvalues that were not eliminated. 

Usage is as simple as that of RI-MP2. For example, the following input calculates the gradient and the natural orbitals: 

! DLPNO-MP2 def2-SVP def2-SVP/C TightSCF EnGrad %MaxCore 512 _# With 'EnGrad', specifying 'density relaxed' is unnecessary. # However, it is needed when calculating properties without the gradient._ %MP2 Density Relaxed NatOrbs True End *xyz 0 1 C 0.000 0.000 0.000 O 0.000 0.000 1.162 O 0.000 0.000 -1.162 * 

The implementation supports spin-component scaling and can be used together with double-hybrid density functionals. The latter are invoked with the name of the functional preceded by “DLPNO-”. A simple geometry optimization with a double-hybrid density functional is illustrated in the example below: 

! DLPNO-B2PLYP D3 NormalPNO def2-TZVP def2-TZVP/C Opt %MaxCore 1000 *xyz 0 1 O 0.000 0.000 0.000 H 0.000 0.000 1.000 H 0.000 1.000 0.000 * 

For smaller systems, the performance difference between DLPNO-MP2 and RI-MP2 is not particularly large, but very substantial savings in computational time over RI-MP2 can be achieved for systems containing more than approximately 70-80 atoms. 

Since MP2 is an expensive method for geometry optimizations, it is generally a good idea to use well-optimized starting structures (calculated, for example, with a dispersion-corrected DFT functional). Moreover, it is highly advisable to employ accurate Grids for RIJCOSX or the exchange-correlation functional (if applicable), as the SCF iterations account only for a fraction of the overall computational cost. If calculating calculating properties without requesting the gradient, Density Relaxed needs to be specified in the %MP2-block. 

Only the Foster-Boys localization scheme is presently supported by the derivatives implementation. The default localizer in DLPNO-MP2 is AHFB, and changing this setting is strongly discouraged, since tightly converged localized orbitals are necessary to calculate the gradient. 

This is an overview over the options related to the gradient: 

_# Settings specific to the localization equation z-solver_ %mp2 ZLoc_Solver CG # Use conjugate gradient solver (default) DIR # Use direct solver JAC # Use DIIS-accelerated Jacobi solver ZLoc_Tol 1.0e-3 # Residual convergence tolerance for the # localization Z-solver # Default: same value as Z_Tol for CPSCF ZLoc_MaxIter 1024 # Maximum localization Z-solver iterations ZLoc_MaxDIIS 10 # Number of DIIS vectors for the Jacobi solver ZLoc_Shift 0.2 # Shift for the Jacobi solver _# Options for eliminating (near-)singular eigenvectors of the # orbital Hessian of the localization function._ ZLoc_EThresh 3.0e-4 # Eigenvectors with an eigenvalue below # this threshold are eliminated. ZLoc_EThresh_core 3.0e-4 # Same as ZLoc_EThresh, but for the core orbitals. # Default: identical value as ZLoc_EThresh. _# Options for determining eigenvectors of the localization orbital Hessian._ ZLoc_UseDavidson True # Use Davidson diagonalization. # If false, use direct diagonalization. ZLoc_DVDRoots 32 # Number of Davidson roots to be determined. ZLoc_DVDNIter 256 # Number of Davidson iterations. ZLoc_DVDTolE 3.0e-10 # Eigenvalue tolerance for the Davidson solver. # Default: 1e-6 * ZLoc_EThresh ZLoc_DVDTolR 1.0e-7 # Residual tolerance for the Davidson solver. # Default: 0.1 * (ZLoc_Tol)^2 ZLoc_DVDMaxDim 10 # During Davidson diagonalization, the space of # trial vectors is expanded up to # MaxDim * DVDRoots. _# Choice of the PNO processing algorithm._ DLPNOGrad_Opt AUTO # Chooses automatically between RAM and DISK # (default and recommended) RAM # Enforce memory-based one-pass algorithm DISK # Enforce disk-based two-pass algorithm BUFFERED # Buffered algorithm. Usage is discouraged. # Experimental, unpredictable I/O performance. end 

## **3.10.12 Local MP2 Second Derivatives and Response Properties** 

Analytical second derivatives with respect to electric and magnetic fields are implemented for closed-shell DLPNOMP2 (as well as double-hybrid DFT).[402] Thus, analytic dipole polarizability and NMR shielding tensors (with our without GIAOs) are available. The implementation supports spin-component scaling and double-hybrid functionals. Errors in the calculated properties are well below 0.5% when NormalPNO thresholds are used. Refer to section _Local MP2 Second Derivatives and Response Properties_ for more information about the DLPNO-MP2 second derivatives implementation, as well as to the sections on electric ( _Electrical Properties_ ) and magnetic ( _EPRNMR - keywords for magnetic properties_ ) properties and CP-SCF settings ( _CP-SCF Options_ ). All considerations and options discussed in sections _Local MP2 calculations (DLPNO-MP2)_ and _Local MP2 gradients_ apply here as well, while additional remarks specific to second derivatives are given below. 

DLPNO-MP2 response property calculations are expected to be faster than the RI-MP2 equivalents for systems larger 

than about 70 atoms or 300 correlated electrons. 

Using the NormalPNO default thresholds, relative errors in the calculated properties, due to the local approximations, are smaller than 0.5%, or 5–10 times smaller than the inherent inaccuracy of MP2 vs a more accurate method like CCSD(T). 

DLPNO-MP2 second derivatives are much more sensitive to near-linear dependencies and other numerical issues than the energy or first-order properties. We have made efforts to choose reasonable and robust defaults, however we encourage the user to be critical of the results and to proceed with caution, especially if diffuse basis sets or numerical integration (DFT, COSX) are used. In the latter case, DefGrid3 is recommended. 

In particular, the near-redundancy of PAO domains introduces numerical instabilities in the algorithm. Hence, these should be truncated at PAOOverlapThresh=1e-5, which is higher than the default for the energy and gradient. Therefore, the energy and gradient in jobs, which include response property calculations, may deviate from jobs, which do not. The difference is much smaller than the accuracy of the method (vs RI-MP2) but it is still advisable to use the same value of PAOOverlapThresh in all calculations, when calculating, e.g., relative energies. 

For the same reason, if diffuse basis sets are used, it is advised to set SThresh=1e-6 in the %scf block. 

Another instability arises due to small differences between the occupation number of kept and discarded PNOs and may result in very large errors. The smallest difference is printed during the DLPNO-MP2 relaxed density calculation: Smallest occupation number difference between PNOs and complementary PNOs. Absolute: 3.10e-10 Relative: 3.28e-02 

We found that a relative difference under 10<sup>_−_3</sup> , which is not uncommon, may be cause for concern. To regularize the unstable equations, a level shift is applied, which is equal to _T_ CutPNO multiplied by _T_ ScalePNO_LShift. A reasonable value of TScalePNO_LShift=0.1 is set by default for response property calculations but not for gradient (or energy) calculations, as these were not found to suffer from this issue, so the same considerations as above apply. 

The option DLPNOGrad_Opt=BUFFERED is not implemented for response properties. 

Below is an example for a simple DLPNO-MP2 NMR shielding calculation: 

! DLPNO-MP2 def2-TZVP def2-TZVP/C TightSCF NMR _# MP2 relaxed density is requested automatically_ *xyz 0 1 H 0 0 0 F 0 0 0.9 * 

A summary of the additional options used for DLPNO-MP2 response properties is given below: 

%mp2 PAOOverlapThresh 1e-5 # Threshold for constructing non-redundant PAOs # Default is 1e-8 for energy/gradient calculations! TScalePNO_LShift 0.1 # Level shift for PNO constraint equations: # TScalePNO_LShift * TCutPNO # Default is 0 for energy/gradient calculations! end 

An example input for a DSD-PBEP86 calculation of the NMR shielding and dipole polarizability tensors employing DLPNO-MP2 is given below. Note that the def2-TZVP basis set is not necessarily ideal for either shielding or polarizability. 

! DLPNO-DSD-PBEP86/2013 D3BJ def2-TZVP def2-TZVP/C TightSCF NoFrozenCore ! RIJCOSX def2/J DefGrid3 # Use RIJCOSX with tighter grid settings ! NMR # Request NMR shielding %elprop Polar 1 end # Request polarizability %mp2 # These settings are default for response properties Density Relaxed PAOOverlapThresh 1e-5 TScalePNO_LShift 0.1 end 

(continued from previous page) %eprnmr GIAO_2el GIAO_2el_RIJCOSX # Also use RIJCOSX for GIAO integrals end # (This is the default for !RIJCOSX) *xyzfile 0 1 geometry.xyz 

## **3.10.13 Numerical DLPNO-MP2 derivatives** 

The various truncations in local correlation methods introduce small discontinuities in the potential energy surface. For example, a small displacement may change the sizes of correlation domains, leading to a slightly larger or smaller error from the domain approximation. The default DLPNO-MP2 truncation thresholds are conservative enough, so that these discontinuities should not cause problems in geometry optimizations using analytic gradients.[400] However, if one wishes to calculate (semi-)numerical derivatives of the DLPNO-MP2 energy, gradient, or properties using finite differences, large errors can occur. Therefore, in these cases it is advisable to keep the pair lists and correlation domains fixed upon displacement. Currently, this can be achieved using the following procedure: first, the calculation at the reference geometry is carried out with the additional setting StoreDLPNOData=true: 

! DLPNO-MP2 def2-SVP def2-SVP/C VeryTightSCF %base "calc0" %mp2 StoreDLPNOData true end *xyzfile 0 1 geom0.xyz 

This will produce the additional files _calc0.MapDLPNO00.tmp_ , _calc0.MapDLPNOPre0.tmp_ , _calc0.IJLIST.0.tmp_ , _calc0.IJLISTSCR.0.tmp_ , and _calc0.IJNPNO.0.tmp_ , which are needed in the working directory for the next step together with the localized orbitals in _calc0.loc_ . The calculation at the displaced geometry is then requested as: 

! DLPNO-MP2 def2-SVP def2-SVP/C VeryTightSCF %mp2 RefBaseName "calc0" end *xyzfile 0 1 geom1.xyz 

The program will use the orbitals from _calc0.loc_ as a starting guess for the localization and map the reference orbitals to the new ones based on maximal overlap. The lists of correlated and screened out pairs are read from the files _calc0.IJLIST.0.tmp_ and _calc0.IJLISTSCR.0.tmp_ , while the domain information (MO-PAO, MO-Aux, etc.) is read from _calc0.MapDLPNO00.tmp_ and _calc0.MapDLPNOPre0.tmp_ . The number of PNOs for a each pair (stored in _calc0.IJNPNO.0.tmp_ ) is also kept consistent with the reference calculation: the ones with the higest occupation numbers are kept, disregarding _T_ CutPNO. 

This procedure should improve the accuracy and numerical stability for manually calculated geometric derivatives of various DLPNO-MP2 properties (including those that require analytic first or second derivatives at the displaced geometries). For semi-numerical Hessian calculations (NumFreq), it is sufficient to add StoreDLPNOData=true as shown below and ORCA will handle the rest. For the sake of numerical stability, it is also recommended to increase PAOOverlapThresh and add a PNO level shift for the reasons described in section _Local MP2 Second Derivatives and Response Properties_ . 

! DLPNO-MP2 def2-SVP def2-SVP/C VeryTightSCF NumFreq %mp2 StoreDLPNOData true PAOOverlapThresh 1e-5 TScalePNO_LShift 0.1 end _# geometry definition_ 

Note that in case the orbital localization Hessian is (near-)singular, the mapping of orbitals from reference to displaced geometries will likely fail. No solution is presently implemented for this problem. 

## **3.10.14 Multi-Level DLPNO-MP2 calculations** 

With the DLPNO-MP2 method it is possible to treat the interactions among different fragments of a system with varying accuracy, or exclude some interactions from the electron correlation treatment entirely. A more detailed discussion in the DLPNO-CCSD(T) context is given in section _Multi-Level Calculations_ and in ref. [403]. Here we just present the technical capabilities of the MP2 module and the required input. Currently, multilayer calculations are only available for closed-shell DLPNO-MP2. Multilayer gradients and response properties are also possible. Fragments must be defined – see _Fragment Specification_ . 

! DLPNO-MP2 NoFrozenCore TightPNO %mp2 LoosePNOFragInter {1 *} # * can be used as a wildcard for either or both indices NormalPNOFragInter {1 1} {1 2} # multiple fragment pairs can be listed like this TightPNOFragInter {2 3} HFFragInter {3 1} {4 2} CustomFragInter FragPairs {4 4} {3 4} # pair definition is required HFOnly false # flag to skip MP2 for these pairs - same as HFFragInter FrozenCore false # flag to skip core correlation - requires !NoFrozenCore TCutPNO 1e-8 # custom value for these pairs TCutDO 1e-2 # custom value for these pairs TCutDOij 1e-5 # custom value for these pairs TCutPre 1e-6 # custom value for these pairs end end 

_# geometry and fragment definition_ 

Note that a given pair or fragments can only belong to a single layer and definitions later in the input overwrite previous ones. This means that if the above input is used in a 4-fragment calculation, the 1-4 interfragment interactions will be treated with LoosePNO thresholds, the interactions within fragment 1 and with fragment 2 – with NormalPNO thresholds, 2-3 pairs – with TightPNO, 1-3 and 2-4 pairs will be left at the HF level, 3-4 and 4-4 pairs will be treated with _T_ CutPNO = 10<sup>_−_8</sup> and _T_ CutDO = 10<sup>_−_2</sup> (i.e. the NormalPNO defaults), and 2-2 and 3-3 pairs will be left at the global (TightPNO) settings. 

## **3.10.15 Explicitly correlated MP2 calculations** 

ORCA features an efficient explicit correlation module that is available for MP2 and coupled-cluster calculations (section _Explicitly Correlated Methods: F12-MP2 and F12-CCSD(T)_ ). It is described below in the context of coupledcluster calculations. 

## **3.10.16 MP2 in “Double-Hybrid” Density Functional Theory** 

A slightly more general form is met in the double-hybrid DFT gradient. The theory is briefly described below. 

The energy expression for perturbatively and gradient corrected hybrid functionals as proposed by Grimme is: 

<!-- Start of picture text -->
E =  VNN + � Ph +� + 1 2 �� ρ | ( rr 11  − ) ρ r (2 r | 2) d r 1 d r 2  − 2 1 ax � Pµκ σ P ντ  σ ( µν|κτ ) +  c DF E XC [ ρα, ρβ ] +  c PT E PT<br>µνκτσ<br>E =  E SCF +  c PT E PT (3.53)<br><!-- End of picture text -->

Here _VNN_ is the nuclear repulsion energy and _hµν_ is a matrix element of the usual one-electron operator which contains the kinetic energy and electron-nuclear attraction terms ( _⟨_ **ab** _⟩_ denotes the trace of the matrix product **ab** ). As usual, the molecular spin-orbitals are expanded in atom centered basis functions ( _σ_ = _α, β_ ): 

<!-- Start of picture text -->
ψp σ ( r ) = � c σ µp φµ ( r ) (3.54)<br>µ<br><!-- End of picture text -->

with MO coefficients _c_<sup>_σ_</sup> _µp_<sup>.The total density is given by (real orbitals are assumed throughout):</sup> 

<!-- Start of picture text -->
ρ  ( r ) = � |ψi σ ( r ) | 2 = � Pµν σ φµ ( r )  φν ( r ) =  ρα  ( r ) +  ρβ  ( r ) (3.55)<br>iσ µνσ<br><!-- End of picture text -->

Where **P** = **P**<sup>_α_</sup> + **P**<sup>_β_</sup> and _Pµν_<sup>_σ_= �</sup> _iσ_<sup>_cσ_</sup> _µi_<sup>_c_</sup> _νi_<sup>_σ_.</sup> 

The second term of (3.53) represents the Coulombic self-repulsion. The third term represents the contribution of the Hartree-Fock exchange with the two-electron integrals being defined as: 

<!-- Start of picture text -->
( µν|κτ ) = ϕµ  ( r 1)  ϕν  ( r 1)  r 12 − 1 ϕκ  ( r 2)  ϕτ  ( r 2)  d r 1 d r 2 (3.56)<br>��<br><!-- End of picture text -->

The mixing parameter _ax_ controls the fraction of Hartree-Fock exchange and is of a semi-empirical nature. The exchange correlation contribution may be written as: 

<!-- Start of picture text -->
E XC [ ρα, ρβ ] = (1  − ax )  E X GGA [ ρα, ρβ ] +  bE C GGA [ ρα, ρβ ] (3.57)<br><!-- End of picture text -->

Here, _E_ X<sup>GGA</sup> [ _ρα, ρβ_ ] is the exchange part of the XC- functional in question and _E_ C<sup>GGA</sup> [ _ρα, ρβ_ ] is the correlation part. The parameter _b_ controls the mixing of DFT correlation into the total energy and the parameter _c_ DF is a global scaling factor that allows one to proceed from Hartree-Fock theory ( _a_ X = 1, _c_ DF = 0, _c_ PT = 0) to MP2 theory ( _a_ X = 1, _c_ DF = 0, _c_ PT = 1) to pure DFT ( _a_ X = 1, _c_ DF = 0, _c_ PT = 1) to hybrid DFT (0 _< a_ X _<_ 1, _c_ DF = 1, _c_ PT = 0) and finally to the general perturbatively corrected methods discussed in this work (0 _< a_ X _<_ 1, _c_ DF = 1, 0 _< c_ PT _<_ 1). As discussed in detail by Grimme, the B2- PLYP functional uses the Lee-Yang-Parr (LYP) functional as correlation part, the Becke 1988 (B88) functional as GGA exchange part and the optimum choice of the semiempirical parameters was determined to be _a_ X = 0 _._ 53, _c_ PT = 0 _._ 27, _c_ DF = 1, _b_ = 1 _− c_ PT. For convenience, we will suppress the explicit reference to the parameters _a_ X and _b_ in the XC part and rewrite the gradient corrected XC energy as: 

<!-- Start of picture text -->
E XC � ρ α , ρ β � = f � ρ α , ρ β , γ αα , γ ββ , γ αβ � d r (3.58)<br>�<br><!-- End of picture text -->

with the gradient invariants _γ_<sup>_σσ′_</sup> = _⃗ ∇ρ_<sup>_σ⃗_</sup> _∇ρ_<sup>_σ′_</sup> . The final term in eq (48) represents the scaled second order perturbation energy: 

<!-- Start of picture text -->
E PT2 = 1 t iαjα K + 1 t iβ jβ K + t iαjβ K<br>2 � � i αjα + � 2 � � i β jβ + � � � i αjβ + � (3.59)<br>iα<jα iβ <jβ iα,jβ<br><!-- End of picture text -->

The PT2 amplitudes have been collected in matrices **t**<sup>_iσjσ′_</sup> with elements: 

<!-- Start of picture text -->
t i a σ σ j b σ σ ′ ′ = K ¯ a iσ σ j b σ σ ′ ′ � ε σ i +  εσ j ′ − ε a σ − εσ b ′ � − 1 (3.60)<br><!-- End of picture text -->

Where the orbitals were assumed to be canonical with orbital energies _ε_<sup>_σ_</sup> _p_<sup>.Theexchangeoperatormatricesare</sup> _Ka_<sup>_iσ_</sup> _σ_<sup>_j_</sup> _b_<sup>_σ_</sup> _σ_<sup>_′_</sup> _′_<sup>=(</sup><sup>_iσaσ|jσ′bσ′_)andtheanti-symmetrizedexchangeintegralsaredefinedas</sup><sup>_K_¯</sup> _a_<sup>_iσ_</sup> _σ_<sup>_j_</sup> _b_<sup>_σ_</sup> _σ_<sup>_′_</sup> _′_<sup>=(</sup><sup>_iσaσ|jσ′bσ′_)</sup><sup>_−_</sup> _δσσ′_ ( _iσbσ|σaσ_ ). 

The orbitals satisfy the SCF equations with the matrix element of the SCF operator given by: 

<!-- Start of picture text -->
Fµν σ =  hµν + � Pκτ  ( µν|κτ )  − a X Pκτ σ ( µκ|ντ ) +  c DF ( µ|V XC σ |ν ) (3.61)<br>κτ<br><!-- End of picture text -->

The matrix elements of the XC–potential for a gradient corrected functional are: [215] 

<!-- Start of picture text -->
δf δf<br>( µ|V XC α |ν ) = ∇ρα⃗∇ ( φµφν ) + ∇ρβ⃗∇ ( φµφν ) d r (3.62)<br>�� δρα  ( r ) ( φµφν ) + 2 δγ δf αα δγαβ �<br><!-- End of picture text -->

The energy in equation (3.53) depends on the MO-coefficients, the PT2-amplitudes and through _VNN_ , _VeN_ (in _h_ ) and the basis functions also explicitly on the molecular geometry. Unfortunately, the energy is only stationary with respect to the PT2 amplitudes since they can be considered as having been optimized through the minimization of the Hylleraas functional: 

<!-- Start of picture text -->
 <br>1<br>E PT2 = min t  2 � � t iαjα K i αjα + � + 1 2 � � t iβ jβ K i β jβ + � + � � t iαjβ K i αjβ + � + � D ′α F α +� + � D ′β F β +� <br> iα<jα iβ <jβ iαjβ <br>(3.63)<br><!-- End of picture text -->

The unrelaxed PT2 difference density is defined as: 

<!-- Start of picture text -->
Dij′α =  − 2 1 � � t iαkα t kαjα � − � � t iαkβ t kβ jα � (3.64)<br>kα kβ<br>′α<br>Dab = � t iαjα t iαjα + + � t iβ jα + t iβ jα (3.65)<br>iα<jα iβ jα<br><!-- End of picture text -->

With analogous expressions for the spin-down unrelaxed difference densities. Minimization of this functional with respect to the amplitudes yields the second order perturbation energy. The derivative of the SCF part of equation (3.53) with respect to a parameter “ _x_ ” is straightforward and well known. It yields: 

<!-- Start of picture text -->
E SCF x =  V NN x +  ⟨ Ph x⟩ + � W SCF S ( x )� + � µνκτ Γ µνκτ ( µν|κτ )( x )<br>+ δf σ + 2 δf σ + δf σ d r<br>� � � δρσ ( r ) ρ ( x ) δγσσ⃗ ∇ρσ⃗∇ρ ( x ) δγσσ′⃗ ∇ρσ′⃗ ∇ρ ( x ) � (3.66)<br>σ<br>����<br>( σ ′̸ = σ )<br><!-- End of picture text -->

Superscript “ _x_ ” refers to the derivative with respect to some perturbation “ _x_ ” while a superscript in parentheses indicates that only the derivative of the basis functions with respect to “ _x_ ” is to be taken. For example: 

<!-- Start of picture text -->
∂φµ ∂φν<br>ρ ( σ x ) = � µν P µν  σ � ∂x φν +  φµ ∂x �<br>(3.67)<br>∂φµ<br>h x µν = � ∂x |h ˆ |φν � + � φµ|h ˆ | ∂ ∂x φν � + � φµ| ∂ ∂x h ˆ |φν �<br><!-- End of picture text -->

In equation (3.66), **S** is the overlap matrix and **W**<sup>SCF</sup> the energy weighted density: 

<!-- Start of picture text -->
Wµν SCF =  Wµν α ;SCF +  Wµν β ;SCF =  − � c σ µi c νi σ ε i σ (3.68)<br>iσ<br><!-- End of picture text -->

At this point, the effective two-particle density matrix is fully separable and reads: 

<!-- Start of picture text -->
Γ µνκτ = 1 2 PµνPκτ − 1 2 axP µκ  α P ντ  α − 2 1 axP µκ  β P ντ  β (3.69)<br><!-- End of picture text -->

The derivative of the PT2 part is considerably more complex, since _E_ PT2 is not stationary with respect to changes in the molecular orbitals. This necessitates the solution of the coupled-perturbed SCF (CP-SCF) equations. We follow the standard practice and expand the perturbed orbitals in terms of the unperturbed ones as: 

<!-- Start of picture text -->
ψp σ ; x ( r ) = � Uqp σ ; xψ q σ ( r ) (3.70)<br>q<br><!-- End of picture text -->

The occupied-occupied and virtual-virtual blocks of **U** are fixed, as usual, through the derivative of the orthonormality constraints: 

<!-- Start of picture text -->
U σ ; x =  − 1 (3.71)<br>ij 2 S ij σ ( x )<br>Uab σ ; x =  − 1 ab (3.72)<br>2 Sσ ( x )<br><!-- End of picture text -->

<!-- Start of picture text -->
Uia σ ; x =  −Sia σ ( x ) − Uai σ ; x (3.73)<br><!-- End of picture text -->

Where _Spq_<sup>_σ_(</sup><sup>_x_)</sup> =<sup>�</sup> _µν_<sup>_c_</sup> _µp_<sup>_σc_</sup> _νq_<sup>_σS_</sup> _µν_<sup>(</sup><sup>_x_).Theremaining virtual-occupied block of</sup><sup>**U**</sup><sup>_x_mustbedetermined through the</sup> solution of the CP-SCF equations. However, as shown by Handy and Schaefer, this step is unnecessary and only a single set of CP-SCF equations (Z-vector equations) needs to be solved. To this end, one defines the Lagrangian: 

<!-- Start of picture text -->
L α ai =  Rσ  ( D ′ ) ai + 2 � jαbαcα ( aαcα|jαbα )  t c iα α j b α α − 2 � jαkαbα ( kαiα|jαbα )  t a kα α j b α α<br>(3.74)<br>+2 � jβ bβ cα ( aαcα|jβbβ )  tj b β β i c α α − 2 � jβ kαbβ ( kαiα|jβbβ )  t b jβ β k a α α<br><!-- End of picture text -->

An analogous equation holds for _L_<sup>_β_</sup> _ai_<sup>.The matrix elements of the response operator</sup><sup>_Rα_(</sup><sup>**D**</sup><sup>_′_) are best evaluated in</sup> the AO basis and then transformed into the MO basis. The AO basis matrix elements are given by: 

<!-- Start of picture text -->
R α ( D ′ ) µν = � 2 Dκτ ′ ( µν|κτ )  − D κτ′α [( µκ|ντ ) + ( νk|µτ )]<br>κτ<br>δ 2 f δ 2 f<br>+ � 2 P + P ζ  ( D ′ ) ⃗ ∇ ( ϕµϕν ) (3.75)<br>�� δρδα 2 fδζ ζ  ( D ′ ) ( ϕµϕν ) + � δγααδζ⃗ ∇ρα δγαβδζ⃗ ∇ρβ �<br>ζ<br>+ 2 δf ∇ρ α D ′ + δf ∇ρ β D ′ ∇ ( ϕµϕν ) d r<br>� δγαα δγαβ � �<br><!-- End of picture text -->

### where 

<!-- Start of picture text -->
ζ  ( D ′ ) =  ρ D α′ , ρβ D ′ , γαα  ( D ′ )  , γββ  ( D ′ )  , γαβ  ( D ′ ) (3.76)<br><!-- End of picture text -->

The _ζ_ -gradient-parameters are evaluated as a mixture of PT2 difference densities and SCF densities. For example: 

<!-- Start of picture text -->
γαα (D ′ ) = 2 ⃗∇ρ α D ′⃗ ∇ρ α P ′ (3.77)<br><!-- End of picture text -->

With 

<!-- Start of picture text -->
′α<br>ρ α D ′  ( r ) = � Dµν ϕµ ( r )  ϕν ( r ) (3.78)<br>µν<br><!-- End of picture text -->

<!-- Start of picture text -->
ρ α P ( r ) = � Pµν α ϕµ ( r )  ϕν ( r ) (3.79)<br>µν<br><!-- End of picture text -->

Having defined the Lagrangian, the following CP-SCF equations need to be solved for the elements of the “Z- vector”: 

<!-- Start of picture text -->
( ε σ a − εσ i )  Z ai σ +  Rσ  ( Z ) ai =  −L ai σ (3.80)<br><!-- End of picture text -->

The solution defines the occupied-virtual block of the relaxed difference density, which is given by: 

<!-- Start of picture text -->
D σ =  D ′σ +  Z σ (3.81)<br><!-- End of picture text -->

For convenience, **D**<sup>_σ_</sup> is symmetrized since it will only be contracted with symmetric matrices afterwards. After having solved the Z-vector equations, all parts of the energy weighted difference density matrix can be readily calculated: 

<!-- Start of picture text -->
Wij α ;PT2 =  − 1 2 D ij α � ε α i +  εα j � − 2 1 R  ( D ) ij − � ( iαaα|kαbα )  ta jα α k b α α − � ( iαaα|kβbβ )  tb k β β a jα α (3.82)<br>kαaαbα kβ aαbβ<br>Wab α ;PT2 =  − 1 2 D ab α ( ε a α +  ε b α )  − � ( iαaα|jαcα )  t i b α α j c α α − � ( iαaα|jβcβ )  tc jβ β i b α α (3.83)<br>iαjαcα iαjβ cβ<br>Wai α ;PT2 =  − 2 � ( kαiα|jαbα )  ta kα α j b α α − 2 � ( kαiα|jβbβ )  tb jβ β k a α α (3.84)<br>jαkαbα jβ kαbβ<br><!-- End of picture text -->

<!-- Start of picture text -->
Wia α ;PT2 =  −ε α i Z ai α (3.85)<br><!-- End of picture text -->

Once more, analogous equations hold for the spin-down case. With the relaxed difference density and energy weighted density matrices in hand, one can finally proceed to evaluate the gradient of the PT2 part as ( **W**<sup>PT2</sup> = **W**<sup>_α_;PT2</sup> + **W**<sup>_β_;PT2</sup> ): 

<!-- Start of picture text -->
E PT2 x =  ⟨ Dh x⟩ + � W PT2 S ( x )� + � µνκτ Γ µνκτ PT2 ( µν|κτ )( x )<br>+ � σ δρδσf ( r ) ρ σ ( x ) + 2 δγ δ σσ f ∇r ρσ∇r ρσ ( x ) + δγδσσf ∇r ρσ′ ∇r ρσ ( x ) d r (3.86)<br>( σ̸ = σ ′ ) �� �<br><!-- End of picture text -->

The final derivative of eq. (3.53) is of course the sum _ESCF_<sup>_x_+</sup><sup>_cP T E_</sup> PT2<sup>_x_.Bothderivativesshouldbeevaluated</sup> simultaneously in the interest of computational efficiency. 

Note that the exchange-correlation contributions to the gradient take a somewhat more involved form than might have been anticipated. In fact, from looking at the SCF XC-gradient (eq. (3.66)) it could have been speculated that the PT2 part of the gradient is of the same form but with _ρ_<sup>_σ_</sup> **P**<sup>(</sup><sup>_x_)</sup> being replaced by _H_<sup>ˆ</sup> , the relaxed PT2 difference density. This is, however, not the case. The underlying reason for the added complexity apparent in equation (3.86) is that the XC contributions to the PT2 gradient arise from the contraction of the relaxed PT2 difference density with the derivative of the SCF operator. Since the SCF operator already contains the first derivative of the XC potential and the PT2 energy is not stationary with respect to changes in the SCF density, a response type term arises which requires the evaluation of the second functional derivative of the XC-functional. Finally, as is well known from MP2 gradient theory, the effective two- particle density matrix contains a separable and a non-separable part: 

<!-- Start of picture text -->
Γ PT2 µνκτ =  DµνPκτ − D µκ α P ντ  α − D µκ β P ντ  β + ΓNS µνκτ (3.87)<br>Γ NS µνκτ = � c α µi c νa α cα κj c τb α ti a α α j b α α + � c β µi c νa β cβ κj c τb β t a iβ β j b β β + 2 � c α µi c νa α cβ κj c τb β ti a α α j b β β (3.88)<br>iαjαaαbα iβ jβ aβ bβ iαjβ aαbβ<br><!-- End of picture text -->

Thus, the non-separable part is merely the back-transformation of the amplitudes from the MO to the AO basis. It is, however, important to symmetrize the two-particle density matrix in order to be able to exploit the full permutational symmetry of the AO derivative integrals. 

## **3.10.17 Orbital Optimized MP2 Methods** 

### **OO-MP2 Theory** 

The MP2 energy can be regarded as being stationary with respect to the MP2 amplitudes, since they can be considered as having been optimized through the minimization of the Hylleraas functional: 

<!-- Start of picture text -->
E MP2 = min 2 Ψ1 |H ˆ | Ψ0 + Ψ1 |H ˆ 0  − E 0 | Ψ1 (3.89)<br>t � � � � ��<br><!-- End of picture text -->

_H_ ˆ is the 0<sup>_th_</sup> order Hamiltonian as proposed by Møller and Plesset, Ψ0 is the reference determinant, Ψ1 is the firstorder wave function and _E_ 0 = _E_ HF = _⟨_ ΨHF _| H_<sup>ˆ</sup> _|_ ΨHF _⟩_ is the reference energy. The quantities **t** collectively denote the MP2 amplitudes. 

The fundamental idea of the OO-MP2 method is to not only minimize the MP2 energy with respect to the MP2 amplitudes, but to minimize the total energy additionally with respect to changes in the orbitals. Since the MP2 energy is not variational with respect to the MO coefficients, no orbital relaxation due to the correlation field is taken into account. If the reference determinant is poor, the low-order perturbative correction then becomes unreliable. This may be alleviated to a large extent by choosing better orbitals in the reference determinant. Numerical evidence for the correctness of this assumption will be presented below. 

In order to allow for orbital relaxation, the Hylleraas functional can be regarded as a functional of the wavefunction amplitudes **t** and the orbital rotation parameters **R** that will be defined below. Through a suitable parameterization it becomes unnecessary to ensure orbital orthonormality through Lagrange multipliers. The functional that we minimize reads: 

<!-- Start of picture text -->
L { t , R }  =  E 0 [ R ] + 2  ⟨ Ψ1 | H ˆ  | Ψ0 ⟩ +  ⟨ Ψ1 | H ˆ 0  − E 0  | Ψ1 ⟩ (3.90)<br><!-- End of picture text -->

Ψ0 is the reference determinant. However, it does no longer correspond to the Hartree-Fock (HF) determinant. Hence, the reference energy _E_ 0 [ **R** ] = _⟨_ Ψ0 [ **R** ] _| H_<sup>ˆ</sup> _|_ Ψ0 [ **R** ] _⟩_ also changes during the variational process and is no longer stationary with respect to the HF MO coefficients. Obviously, _E_ 0 [ **R** ] ⩾ _E_ HF since the HF determinant is, by construction, the single determinant with the lowest expectation value of the full Hamiltonian. 

The reference energy is given as: 

<!-- Start of picture text -->
E 0 [ R ] = � ⟨i| h |i⟩ + 1 2 � ⟨ij||ij⟩ (3.91)<br>i ij<br><!-- End of picture text -->

The first-order wave function excluding single excitations is: 

<!-- Start of picture text -->
| Ψ1 ⟩ = 1 4 � t ij ab |  Ψ ab ij � (3.92)<br>ijab<br><!-- End of picture text -->

A conceptually important point is that Brillouin’s theorem [404] is no longer obeyed since the Fock matrix will contain off-diagonal blocks. Under these circumstances the first-order wavefunction would contain contributions from single excitations. Since the orbital optimization brings in all important effects of the singles we prefer to leave them out of the treatment. Any attempt to the contrary will destroy the convergence properties. We have nevertheless contemplated to include the single excitations perturbatively: 

<!-- Start of picture text -->
|Fia| 2<br>E Singles (2) =  − � (3.93)<br>εa − εi<br>ia<br><!-- End of picture text -->

The perturbative nature of this correction would destroy the stationary nature of the total energy and is hence not desirable. Furthermore, results with inclusion of single excitation contributions represent no improvement to the results reported below. They will therefore not be documented below and henceforth be omitted from the OO-MP2 method by default. 

The explicit form of the orbital-optimized MP2 Hylleraas functional employing the RI approximation (OO-RI-MP2) becomes: 

<!-- Start of picture text -->
′P<br>L∞ [ t , R ] = � ⟨i|h ˆ  |i⟩ + 2 1 � ⟨ij||ij⟩ + � ( ia|P )Γ ia + � DijFij + � DabFab (3.94)<br>i ij iaP ij ab<br><!-- End of picture text -->

with: 

<!-- Start of picture text -->
′P<br>Γ ia = � VP Q − 1 � ( Q|jb ) t ij ab (3.95)<br>Q jb<br><!-- End of picture text -->

<!-- Start of picture text -->
1<br>( ia|P ) = ψi ( r 1) ψa ( r 1) (3.96)<br>�� | r 1 − r 2 | ηP  ( r 2) d r 1 d r 2<br>1<br>( P |Q ) = ηp ( r 1) (3.97)<br>�� | r 1 − r 2 | ηQ ( r 2) d r 1 d r 2<br><!-- End of picture text -->

Here, _{ψ}_ is the set of orthonormal molecular orbitals and _{η}_ denotes the auxiliary basis set. _Fpq_ denotes a Fock matrix element: 

<!-- Start of picture text -->
Fpq =  ⟨p| h ˆ  |q⟩ + � ⟨pk||qk⟩ (3.98)<br>k<br><!-- End of picture text -->

and it is insisted that the orbitals diagonalize the occupied and virtual subspaces, respectively: 

<!-- Start of picture text -->
Fij =  δijFii =  δijεi<br>(3.99)<br>Fab =  δabFaa =  δabεa<br><!-- End of picture text -->

The MP2 like density blocks are, 

<!-- Start of picture text -->
Dij =  − 1 2 � kab t ab ik tjk ab (3.100)<br>Dab = 1 2 � ijc t ac ij tij bc<br><!-- End of picture text -->

where the MP2 amplitudes in the case of a block diagonal Fock matrix are obtained through the condition<sup>_<u>∂L</u>_</sup> _∂t_<sup>_ij_</sup> _ab_<sup>_<u>∞</u>_</sup> 

<!-- Start of picture text -->
∂L ∂t ij ab ∞ = 0:<br>⟨ij||ab⟩<br>t ij ab =  − (3.101)<br>εa  +  εb − εi − εj<br><!-- End of picture text -->

The orbital changes are parameterized by an anti-Hermitian matrix **R** and an exponential Ansatz, 

<!-- Start of picture text -->
c new =  c old exp( R )<br>0 R ia (3.102)<br>R  =<br>� − R ia 0 �<br><!-- End of picture text -->

The orbitals changes to second order are, 

<!-- Start of picture text -->
exp( R )  |i⟩ =  |i⟩ + � a R ai |a⟩− 2 1 � jb R bi R bj |j⟩ +  . . .<br>(3.103)<br>exp( R )  |a⟩ =  |a⟩− � i R ai |i⟩− 2 1 � jb R aj R bj |b⟩ +  . . .<br><!-- End of picture text -->

Through this Ansatz it is ensured that the orbitals remain orthonormal and no Lagrangian multipliers need to be introduced. The first-order expansion of the Fock operator due to the orbital rotations are: 

<!-- Start of picture text -->
Fpq  [ R ] =  Fpq  [0] +  Rpq (1) + � RrpFrq  [0] +  RrqFpr  [0] (3.104)<br>r<br><!-- End of picture text -->

<!-- Start of picture text -->
Rpq (1) = � Rck {⟨pc||qk⟩ +  ⟨pk||qc⟩} (3.105)<br>kc<br><!-- End of picture text -->

<!-- Start of picture text -->
The first-order energy change becomes � hpq ≡⟨p| h ˆ  |q⟩ , gpqrs ≡⟨pq||rs⟩ �:<br>L∞ [ t ,  R ] = � ic Rci  ( hci  +  hic ) + 1 2 � ijc Rci  ( gcjij +  gijcj ) +  Rcj  ( gicij +  gijic )<br>+2 � iacP Rci ( ac|P )Γ ′iaP − 2 � ikaP Rak ( ik|P )Γ ′iaP<br>− � ij Dij � Rij (1) + � c ( RciFcj +  RcjFic ) � (3.106)<br>+ � ab Dab Rab (1) − � k ( RakFkb  +  RbkFak )<br>� �<br><!-- End of picture text -->

The first-order energy change becomes 

_∂L∞_ <u>[</u> **t** _<u>,</u>_ **R** <u>]</u> The condition for the energy functional to be stationary with respect to the orbital rotations � _∂Rai_ = 0�, yields the expression for the orbital gradient and hence the expression for the OO-RI-MP2 Lagrangian. 

<!-- Start of picture text -->
∂L∞ [ t ,  R ]<br>≡ gai = 2 Fai  + 2 � DijFaj − 2 � DabFib  +  R (1) ( D ) ai (3.107)<br>∂Rai<br>j b<br><!-- End of picture text -->

<!-- Start of picture text -->
+2 � ( ac|P )Γ ′ ia P − 2 � ( ik|P )Γ ′ ia P<br>cP kP<br><!-- End of picture text -->

The goal of the orbital optimization process is to bring this gradient to zero. There are obviously many ways to achieve this. In our experience, the following simple procedure is essentially satisfactory. We first build a matrix **B** in the current MO basis with the following structure: 

<!-- Start of picture text -->
B ij =  δij F ii<br>B ab =  δab ( F aa  +  ∆ ) (3.108)<br>B ai =  B ia =  g ai<br><!-- End of picture text -->

where ∆ is a level shift parameter. The occupied/occupied and virtual/virtual blocks of this matrix are arbitrary but their definition has a bearing on the convergence properties of the method. The orbital energies of the block diagonalized Fock matrix appear to be a logical choice. If the gradient is zero, the **B** -matrix is diagonal. Hence one obtains an improved set of orbitals by diagonalizing **B** . 

In order to accelerate convergence a standard DIIS scheme is used. [381, 405] However, in order to carry out the DIIS extrapolation of the **B** -matrix it is essential that a common basis is used that does not change from iteration to iteration. Since the **B** -matrix itself is defined in the molecular orbitals of the current iteration we choose as a common set of orthonormal orbitals the MOs of the HF calculation. The extrapolation is carried out in this basis and the extrapolated **B** -matrix is transformed back to the current set of MOs prior to diagonalization. Obviously, the same strategy can be used for orbital optimization in any method for which an orbital gradient is available. 

For well behaved cases this simple scheme converges in 5-10 iterations. Transition metals and more complicated molecules may require up to 20 iterations and level shifting in order to achieve convergence. 

Upon convergence the sum of the matrix **D** and the density of the reference determinant _Pµν_ =<sup>�</sup> _i_<sup>_cµicνi_form the</sup> true one-particle density matrix of the OO-MP2 approach that can be used for property or gradient calculations. 

### **OO-MP2 - Tips, Usage and Examples** 

By making the Hylleraas functional stationary with respect to the orbital rotations one obtains the orbital-optimized MP2 method that is implemented in ORCA in combination with the RI approximation (OO-RI-MP2). One obtains from these calculations orbitals that are adjusted to the dynamic correlation field at the level of second order manybody perturbation theory. Also, the total energy of the OO-RI-MP2 method is lower than that of the RI-MP2 method itself. One might think of this method as a special form of multiconfigurational SCF theory except for the fact that the Hamiltonian is divided into a 0<sup>th</sup> order term and a perturbation. 

The main benefit of the OO-RI-MP2 method is that it “repairs” the poor Hartree–Fock orbitals to some extent which should be particularly beneficial for systems which suffer from the imbalance in the Hartree-Fock treatment of the Coulomb and the Exchange hole. Based on the experience gained so far, the OO-RI-MP2 method is no better than RI-MP2 itself for the thermochemistry of organic molecules. However, for reactions barriers and radicals the benefits of OO-MP2 over MP2 are substantial. This is particularly true with respect to the spin-component scaled variant of OO-RI-MP2 that is OO-RI-SCS-MP2. Furthermore, the OO-RI-MP2 method substantially reduces the spin contamination in UHF calculations on radicals. 

Since every iteration of the OO-MP2 method is as expensive as a RI-MP2 relaxed density calculation, the computational cost is much higher than for RI-MP2 itself. One should estimate about a factor of 10 increase in computational time with respect to the RI-MP2 time of a normal calculation. This may still be feasible for calculations in the range of 1000–2000 basis functions (the upper limit, however, implies very significant computational costs). A full assessment of the orbital optimized MP2 method has been published.[406] 

OO-RI-MP2 is triggered either with ! OO-RI-MP2 or ! OO-RI-SCS-MP2 (with spin component scaling) in the simple input line or by OrbOpt true in the %mp2 block. The method comes with the following new variables: 

%mp2 OrbOpt true # turns on the orbital optimization CalcS2 false # calculate the S**2 expectation value # in spin-unrestricted calculations MaxOrbIter 64 # Max. number of iterations MP2Shift 0.1 # Level shift for the procedure end 

The solver is a simple DIIS type scheme with additional level shifting. We have found that it is not really beneficial to first converge the Hartree-Fock equations. Thus it is sensible to additionally use the keyword ! noiter in order to turn off the standard Hartree-Fock SCF process before entering the orbital optimizations. 

The conventional OO-RI-MP2 method is implemented for RHF and UHF reference wavefunctions. Analytic gradients are available. The separate _RIJK-OO-MP2 implementation_ also supports high-spin ROHF and provides DIIS, BFGS/BDIIS, and AH solver options. Its additional OOUse... and OO... orbital-optimization controls in %mp2 are specific to orca_rijkmp2 and are **not implemented in orca_mp2** . In RIJK-OO-MP2 geometry optimizations, SCF is carried out only at the initial geometry; the optimized orbitals are reused to initialize each subsequent geometry step. 

The density does not need to be requested separately in OO-RI-MP2 calculations because it is automatically calculated. Also, there is no distinction between relaxed and unrelaxed densities because the OO-RI-MP2 energy is fully stationary with respect to all wavefunction parameters and hence the unrelaxed and relaxed densities coincide. 

## **3.10.18 Regularized MP2 and RI-MP2** 

Regularized MP2 is a variant of second-order Moller-Plesset theory (MP2) introduced by J. Shee, M. Loipersberger, A. Rettig, J. Lee, and M. Head-Gordon [407] that aims to improve its accuracy for systems with _π_ -driven dispersion interactions and dative bonds in transition metal complexes. The approach achieves this by introducing a singleparameter, energy-gap dependent regularization that dampens overestimated pairwise additive contributions, thus renormalizing first-order amplitudes to empirically mimic higher-order correlations. 

For this, the standard MP2 energy and thus the standard algorithms are modified. For the _σ_ ( _p_ = 1) and _σ_<sup>2</sup> ( _p_ = 2) regularization, the energy is modified according to 

<!-- Start of picture text -->
Eσ p -MP2 =  − 1 4 � | ⟨ij ∆ ||ab ab ⟩| 2 (1  − e −σ (∆ ij ab ) p )<br>ijab ij<br><!-- End of picture text -->

which corresponds to regularizing the first-order amplitudes. For the _κ_ regularization, the MP2 energy is modified according to 

<!-- Start of picture text -->
| ⟨ij||ab⟩| 2<br>Eκ -MP2 =  − 4 1 � ∆ ab �1  − e −κ (∆ ab ij )�2<br>ijab ij<br><!-- End of picture text -->

which corresponds to regularizing the first-order amplitudes and the exchange integrals. 

Regularized MP2 is available for standard MP2 in “memory mode” (Q1Opt _>_ 0) and RI-MP2 (RIJDX, RIJCOSX, RIJK). 

The usage of regularized MP2 is controlled by the DoRegMP2 keyword, the type of regularization can be specified by setting the RegMP2Type parameter to 0 for _κ_ , 1 for _σ_ , or 2 for _σ_<sup>2</sup> . The value of the regularizers can be specified by RegMP2Kappa and RegMP2Sigma respectively. 

%mp2 DoRegMP2 true # required RegMP2Type 0 # kappa regularizer 1 # sigma regularizer 2 # sigma-squared regularizer RegMP2Kappa 1.1 # kappa value RegMP2Sigma 0.5 # sigma value end 

It is important to note that only single point energies are available and tested for regularized MP2. Density, Gradient, and Hessian calculations are not yet supported. 

## **3.10.19 Keywords** 

The simple-input keywords below select either the conventional orca_mp2 module or the dedicated orca_rijkmp2 module. **The two modules are mutually exclusive for a given MP2 calculation.** RIJK-MP2, RIJK-SCS-MP2, and the RIJK-OO-MP2 variants select orca_rijkmp2; the RIJKMP2-specific orbital optimization controls in %mp2 are not available in orca_mp2. 

Table 3.43: Simple input keywords selecting MP2 variants. 

|Keyword|Description|
|---|---|
|MP2|Canonical MP2|
|RI-MP2|RI-MP2 (Aliases: RIMP2,MP2RI)|
|RIJK-MP2,RIJKMP2|Dedicated_RIJKMP2 implementation_for RI-JK-based MP2|
|RIJK-SCS-MP2|Spin-component-scaled MP2 using the dedicated RIJKMP2 module|
|DLPNO-MP2|DLPNO-MP2|
|SCS-MP2|Spin-component-scaled canonical MP2|
|SOS-MP2|Spin-opposite-scaled canonical MP2|
|RI-SCS-MP2|Spin-component-scaled RI-MP2 (Aliases: SCS-RI-MP2,SCS-RIMP2)|
|RI-SOS-MP2|Spin-opposite-scaled RI-MP2 (Aliases: SOS-RI-MP2,SOS-RIMP2)|
|DLPNO-SCS-MP2|Spin-component-scaled DLPNO-MP2 (Alias: SCS-DLPNO-MP2)|
|DLPNO-SOS-MP2|Spin-opposite-scaled DLPNO-MP2 (Alias: SOS-DLPNO-MP2)|
|RI-SOS-MP2|Spin-opposite-scaled RI-MP2 (Aliases: SOS-RI-MP2,SOS-RIMP2)|
|OO-RI-MP2|Orbital-optimized RI-MP2 (Aliases: OO-RIMP2,OO-MP2RI)|
|OO-RI-SCS-MP2|Orbital-optimized spin-component-scaled RI-MP2 (Aliases: OO-SCS-RI-MP2,OO-SCS-RIMP2)|
|OO-RI-SOS-MP2|Orbital-optimized spin-opposite-scaled RI-MP2 (Aliases: OO-SOS-RI-MP2,OO-SOS-RIMP2)|
|RIJK-OO-MP2,|Orbital-optimized RIJKMP2 with automatic DIIS/BFGS/BDIIS strategies|
|RIJK-OO-MP2(AUTO)||
|RIJK-OO-MP2(DIIS)|Orbital-optimized RIJKMP2 using DIIS only|
|RIJK-OO-MP2(BFGS)|Orbital-optimized RIJKMP2 enabling DIIS, BFGS, and BDIIS|
|RIJK-OO-MP2(AH)|Orbital-optimized RIJKMP2 additionally enabling augmented-Hessian optimization|
|F12-MP2|MP2 with F12 correction (Alias: MP2-F12)|
|F12-RI-MP2|RI-MP2 with F12 correction (Aliases: MP2-F12-RI,RI-MP2-F12)|
|F12/D-RI-MP2|RI-MP2 with F12 correction employing the lower-cost D approximation (Aliases: MP2-F12/D-RI,<br>RI-MP2-F12/D,F12D-RI-MP2,MP2-F12D-RI,RI-MP2-F12D)|
|F12-DLPNO-MP2|DLPNO-MP2 with F12 correction (Alias: DLPNO-MP2-F12)|
|F12/D-DLPNO-MP2|DLPNO-MP2 with F12 correction employing the lower-cost D approximation (Aliases: DLPNO-MP2-F12/D,<br>F12D-DLPNO-MP2,DLPNO-MP2-F12D)|
|LoosePNO|Selects loose thresholds for DLPNO-MP2|
|NormalPNO|(Default) Selects default thresholds for DLPNO-MP2|
|TightPNO|Selects tight thresholds for DLPNO-MP2|


