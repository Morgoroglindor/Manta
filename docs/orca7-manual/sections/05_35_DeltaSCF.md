# **5.35 DeltaSCF** 

DeltaSCF is a time-independent alternative to time-dependent DFT for the description of excited electronic states in a mean-field DFT framework and has been shown to yield better results than TDDFT in the common linearresponse adiabatic approximation for the topology of an avoided crossing and a conical intersection in the ethylene molecule paradigmatic for photochemistry [844], as well as for charge transfer excited states, where the absolute error in TDDFT increases rapidly with the charge transfer distance, while a balanced description is obtained with DeltaSCF [845]. 

Typically, the SCF proceedure is used to obtain the ground electronic state represented by a minimum on the energy surface with respect to the electronic orbital rotation degrees of freedom. The idea behind ∆SCF is to converge to a higher-energy solution on the electronic energy surface, often a saddle point instead, in order to find mean-field representations of excited electronic states. As it is usually not sufficient to form an initial guess close to such an excited state solution and use conventional SCF approaches, several strategies have been developed and implemented in ORCA to make the SCF converge to the target saddle point and prevent so-called variational collapse, convergence to undesired lower-energy solutions. 

One simple but often effective approach was introduced by the group of Peter Gill [846] as the Maximum Overlap Method (MOM). Additionally, ORCA offers an SOSCF optimization technique that leverages the limited-memory symmetric rank-1 quasi-Newton method as well as the generalized mode following approach both capable of converging to saddle point solutions systematically. The excited state initial guess can be refined by constrained optimization within the freeze-and-release SOSCF strategy. ∆SCF has also been referred to as “orbital optimized DFT for electronic excited states” [847] and “excited state mean-field theory” [848]. 

Figure Fig. 5.67 shows the schematic representation of a generic HOMO-LUMO excitation in ∆SCF. First, the ground state is obtained in a regular SCF calculation. Then, the occupation numbers are changed to a non-aufbau occupation reflecting the desired excitation. For a HOMO-LUMO excitation, the HOMO in one of the two spin channels is chosen to be unoccupied, while the LUMO is occupied. This non-aufbau occupation together with the ground state orbitals is used as the initial guess for a variational saddle point search yielding a ∆SCF excited state solution. 

Fig. 5.67: A simple scheme of a HOMO-LUMO excitation state using ∆SCF 

Using ORCA’s DeltaSCF, we can **choose** to converge the SCF to a HOMO/LUMO excited state. The excited state is obtained by fully relaxing the orbitals and can include any contributions such as the VV10 correlation or CPCM for solvation. Due to the variational optimization of the wave function, the Hellman-Feynman holds meaning that the gradient on the positions of the nuclei is available for geometry optimizations, molecular dynamics simulations, reaction path calculations, and all the other geometry search features ORCA has to offer. Additionally, all properties ORCA can calculate with a ground state SCF density can be computed with an excited state ∆SCF density as well. 

### ⚠ **Important** 

∆SCF states are represented by single-determinant wave functions within a DFT framework. As ground state DFT can struggle with multideterminantal cases, so can excited state DFT. Keep this in mind when tackling such cases! 

This description is, for instance, relatively reasonable when 

1. the excited state can be described by a particle-hole interaction. That is for example **NOT** the case for the HOMO-LUMO excitation of a benzene molecule or most _π_ - _π_<sup>_∗_</sup> excited states, 

2. the occupied and virtual orbitals are separated in space such that the relevant exchange integral is zero. Examples include some _n_ - _π_<sup>_∗_</sup> states, long-range charge transfer states etc., 

3. for closed-shell doubly excited states which can be represented by a single-determinant wavefunction. 

Furthermore, ∆SCF wave functions can break the symmetries of the Hamiltonian (this is true for ground and excited states). Open-shell singly excited states inherently break the spin symmetry and require spin purification [849]. 

## **5.35.1 Theory** 

In this section, the theory of behind the ∆SCF method is discussed. 

### **SOSCF L-SR1 method** 

In ∆SCF, one searches a stationary point on the energy surface with respect to the electronic orbital rotation degrees of freedom collected in the orbital rotation matrix 

<!-- Start of picture text -->
κ ov<br>κ  = � κ − oo κ = 0 + ov κ vv = 0� ,<br><!-- End of picture text -->

where oo, ov, and vv represent the blocks of **_κ_** containing pairwise orbital rotations that mix two occupied, an occupied and a virtual, and two virtual orbitals, respectively. A stationary point is found as 

<!-- Start of picture text -->
C stat =  C 0 e κ ,<br>with the energy gradient being<br>∂κ∂Eij = 2  − 2 δij ��01 dte t κ L e −t κ � ji = 2  − 2 δij � L  + 2! 1 [ κ ,  L ] + 3! 1 [ κ ,  [ κ ,  L ]] +  ... � ji ,<br><!-- End of picture text -->

with the energy gradient being 

where the right-hand side is a special case of the Baker-Campbell-Hausdorff formula and holds because the space of **_κ_** forms the Lie algebra corresponding to the Lie group of its exponential. Since the gradient is always zero for all elements of **_κ_** oo and **_κ_** vv, those blocks of **_κ_** are dropped as degrees of freedoms in the optimization. As _e_<sup>**_κ_**</sup> is required to be unitary, **_κ_** is required to be anti-Hermitian, dropping several orbital rotations as degrees of freedom in the optimization. 

The saddle point search is performed using the L-SR1 quasi-Newton optimizer, which is capable of forming an indefinite model Hessian, starting from an excited state initial guess. To increase the performance of the method and make it more robust, the following standard SOSCF preconditioner is used and allowed to become indefinite as well: 

<!-- Start of picture text -->
∂ 2 E<br>≈ 2 ( fj − fi ) ( ϵi − ϵj ) ,<br>∂κ 2<br>ij<br><!-- End of picture text -->

where _fi_ is the occupation number of orbital _i_ and _ϵi_ its energy. 

### **Generalized Mode Following** 

The generalized mode following (GMF) method [850, 851] is a more robust but also a bit more expensive saddle point search method that can be used to converge to ∆SCF excited state solutions. The method recasts the saddle point search as a minimization by modifying the gradient, such that it corresponds to a modified objective function that has a minimum where the energy function has the target saddle point. Now, a minimization can be performed to locate the target saddle point corresponding to the desired excited state, meaning the robust L-BFGS optimizer can be used instead of the L-SR1 optimizer, the preconditioner can be made positive-definite, and variational collapse to lower-energy solutions other than the targeted one becomes impossible by construction, making MOM unnecessary with GMF. For this to work, the saddle point order _n_ of the target solution needs to be estimated at the start of the calculation, and the lowest _n_ eigenpairs of the electronic Hessian need to be evaluated at every electronic optimization step with a finite difference Davidson method. 

Once the lowest _n_ eigenvectors _vi_ of electronic Hessian are evaluated at each optimization step, the modified gradient is calculated as 

<!-- Start of picture text -->
n<br>g mod =  g − 2 � vivi T g .<br>i =1<br><!-- End of picture text -->

### **Freeze-and-release strategy** 

In tricky cases, particularly those where the excitation leads to a large amount of charge transfer, it can be advantageous to shift to a freeze-and-release SOSCF strategy [852], which converges the DeltaSCF in two steps: 

1. A constrained optimization freezing all orbitals that are excited, i.e. those orbitals for which the occupation numbers differ from the aufbau occupation. This step reduces to a minimization for the unconstrained orbitals. 

2. An unconstrained optimization as usual. 

Step 1 accounts for the orbital relaxation effect due to the first-order change in the electron density after the excitation on the orbitals that are not involved in the excitation. It can be regarded as an elaborate way of generating a very good initial guess for the excited state saddle point search in step 2. 

### **Transition properties** 

Transition properties are calculated with the transition density matrix. In ∆SCF, the evaluation of the transition density matrix needs to consider the non-orthogonality between different states. This is done by using corresponding 

orbitals which diagonalize the overlap matrix between the states _i_ and _j_ 

<!-- Start of picture text -->
S ij =  C T i S AO C j .<br><!-- End of picture text -->

The corresponding orbitals **C**<sup>cor</sup> for states _i_ and _j_ are obtained after applying the singular value decomposition 

<!-- Start of picture text -->
Σ ij =  U T ij S ij V ij<br><!-- End of picture text -->

as 

<!-- Start of picture text -->
C cor i =  C i U ij<br><!-- End of picture text -->

and 

<!-- Start of picture text -->
C cor j =  C j V ij .<br><!-- End of picture text -->

The scalar state overlap is then given as 

<!-- Start of picture text -->
Nσ<br>Sij = � σn ij ,<br>n =1<br><!-- End of picture text -->

where _Nσ_ is the number of singular values _σn_<sup>_ij_.The diagonal cofactor matrix</sup><sup>**F**</sup><sup>_ij_of</sup><sup>**S**</sup><sup>_ij_with elements</sup> 

<!-- Start of picture text -->
F ij nn = Sij<br>σn ij<br><!-- End of picture text -->

is calculated and the transition density matrix evaluated as 

<!-- Start of picture text -->
T ij = ( C i cor) T F ij C cor j<br><!-- End of picture text -->

for a spin-restricted (RHF) formalism. For a spin-unrestricted formalism, the transition density matrix is calculated separately for the _α_ and _β_ spin channels and the total transition density matrix evaluated as 

<!-- Start of picture text -->
T ij =  Sij β T ij α +  S ij α T β ij .<br><!-- End of picture text -->

### **Diabatic couplings** 

Diabatization approaches such as the minimum splitting [853] and generalized Mulliken-Hush (GMH) [854] methods can be used to calculate diabatic couplings. For the minimum splitting method, the ∆SCF states are then approximated as quasi-adiabatic states of the same Hamiltonian and the diabatic coupling given as<sup><u>1</u></sup> 2<sup>of the transition energy.</sup> This approach requires the states before and after electron transfer to be related by a spatial symmetry operation. In the GMH treatment, the states are diabatized by zeroing the transition dipole moment yielding the diabatic couplings as 

<!-- Start of picture text -->
H GMH = µij ∆ Eij<br>ij � (∆ µij ) 2 + 4 ( µij ) 2 .<br><!-- End of picture text -->

Any of these diabatic coupling may then for instance be used in Marcus theory to evaluate transfer rates. As always, keep in mind though that contrary to Hartree–Fock, the Kohn–Sham wave function is a purely auxiliary quantity, so its diabatic couplings should be used with care. 

### **One-photon absorption spectra with the Auto** ∆ **SCF Compound module** 

As ∆SCF is a state-specific method, in principle, every spectral line of a one-photon absorption spectrum needs to be evaluated in an individually set up calculation providing an _AlphaConf_ occupation number string for the mixed-spin excitation and corresponding occupation number strings for the triplet calculation for spin purification. To combat this immense user effort, ORCA provides the Compound module *Auto∆SCF, together with Compound scripts that automize the calculation of ∆SCF one-photon absorption spectra and individual spectral lines as well as generalized Mulliken-Hush diabatic couplings. Individual spectral lines can be requested by the user by providing the usual _AlphaConf_ occupation number string for the spin-mixed excitation, from which the corresponding triplet excitation for spin purification is then determined automatically if spin purification is requested, while the occupation number strings for spectra are determined fully automatically from the ground state orbital energies, so that only the desired number of excitations or an orbital energy interval need to be provided by the user. More details on the *Auto∆SCF Compound module are found in _AutoDeltaSCF_ with example Compound scripts in _AutoDeltaSCF_ . 

## **5.35.2 Input and examples** 

In this section, some example calculations are presented together with the input. By default, ∆SCF uses the freezeand-release method without the maximum overlap method and turns off DIIS and TRAH, as these optimizers are not specifically tailored to saddle point optimization. 

### **First Example: HOMO-LUMO Excited State of Formaldehyde** 

Let’s begin by trying to converge to the first excited state of formaldehyde and optimize the geometry in that electronic state starting from the regular planar structure: 

!PBE def2-TZVP Opt Freq DeltaSCF UHF DIIS %scf AlphaConf 0,1 DoMOM true SOSCFConstraints false end * XYZ 0 1 C 0.000000 0.000000 -0.602985 O 0.000000 0.000000 0.605394 H 0.000000 0.934673 -1.182175 H 0.000000 -0.934673 -1.182175 * 

Besides the regular keywords such as method, basis set, Opt and Freq, one needs to specify DeltaSCF in the simple input and in this case UHF since the alpha and beta orbitals will be different due to the single excitation (for doubly-excited states RHF might be sufficient). 

It is also necessary to add the AlphaConf or BetaConf under the %scf block. That is a minimal representation of the configuration you want to converge to. In this case, 0,1 means a HOMO/LUMO transition, where the HOMO has occupation zero and LUMO occupation one. For a HOMO-1/LUMO transition, it would be AlphaConf 0, 1,1. For a HOMO/LUMO+1 it would be AlphaConf 0,0,1 and so on. Just picture what the frontier orbital occupation should look like. Any orbital below the first zero is assumed to be occupied and any orbital above the last occupied is assumed to be empty. By default, ∆SCF does not use the MOM and uses the freeze-and-release approach. For this simple example, we turn MOM on and the freeze-and-release method off using the DoMOM true and SOSCFConstraints false keywords and explicitely turn on DIIS with the DIIS simple input keyword since DIIS is otherwise not used by default since it is not a dedicated saddle point search method. 

After the regular startup, the ∆SCF-specific print shows: 

------------------------------DELTA-SCF INITIAL CONFIGURATION ------------------------------Alpha: 1.00 1.00 1.00 0.00 1.00 0.00 0.00 0.00 Beta : 1.00 1.00 1.00 1.00 0.00 0.00 0.00 0.00 Hessian update ... L-SR1 Aufbau metric ... MOM Keep initial reference ... true 

Here you can follow the initial configuration and some other important things: 

1. Hessian update refers to which method will be used for the SOSCF Hessian update. ORCA’s default is L-BFGS, which forces the electronic Hessian to be positive definite and will always push the system down to a minimum. As we want to go to a saddle point, the L-SR1 is set by default for DeltaSCF. More details on Hessian updates and their consequences at this reference from the group of Hannes Jónsson [855]. 

2. Aufbau metric is the way one measures the “overlap” between the actual and reference wave functions (more details in [856]). It is MOM by default, but can be also set to %SCF PMOM TRUE END to use PMOM. 

3. Keep initial reference TRUE means we will always try to keep the initial reference state defined after the guess phase. That is sometimes called IMOM in the literature [857]. If %SCF KEEPINITIALREF FALSE END is set, it is always the last SCF iteration that is taken as reference. 

### ⚠ **Important** 

Here we are using the orbitals of the PMODEL guess because it is trivial. In general, we recommend always starting the SCF by reading the orbitals of a previously converged ground state SCF! Please check _Restarting SCF Calculations_ for more info on that. 

This calculation trivially converges in 12 steps: 

----------------------------------D-I-I-S-------------------------------------------Iteration Energy (Eh) Delta-E RMSDP MaxDP DIISErr Damp Time(sec) ------------------------------------------------------------------------------------*** Starting incremental Fock matrix formation *** MOM changed the orbital occupation numbers 1 -114.2533654537761123 0.00e+00 2.06e-03 6.64e-02 7.14e-02 0.700 0.1 MOM changed the orbital occupation numbers 2 -114.2675698961360382 -1.42e-02 4.71e-04 1.46e-02 3.08e-02 0.700 0.1 ***Turning on AO-DIIS*** MOM changed the orbital occupation numbers 3 -114.2754325617175226 -7.86e-03 1.98e-04 3.98e-03 2.21e-02 0.700 0.1 MOM changed the orbital occupation numbers 4 -114.2806616906060100 -5.23e-03 4.98e-04 6.40e-03 1.60e-02 0.000 0.1 MOM changed the orbital occupation numbers *** Initializing SOSCF *** ---------------------------------------S-O-S-C-F----------------------------------Iteration Energy (Eh) Delta-E RMSDP MaxDP MaxGrad Time(sec) ----------------------------------------------------------------------------------5 -114.2932665018211225 -1.26e-02 7.19e-05 1.55e-03 2.33e-03 0.1 *** Restarting incremental Fock matrix formation *** *** Restarting Hessian update *** 6 -114.2932913947584979 -2.49e-05 5.82e-05 1.33e-03 1.11e-03 0.1 7 -114.2932671856877818 2.42e-05 2.54e-05 5.00e-04 2.58e-03 0.1 8 -114.2932914986330530 -2.43e-05 1.76e-05 3.20e-04 1.02e-03 0.1 9 -114.2932961472105404 -4.65e-06 2.13e-06 6.94e-05 6.42e-05 0.1 10 -114.2932961779292640 -3.07e-08 2.99e-05 1.10e-03 8.27e-06 0.1 11 -114.2932921911087050 3.99e-06 3.05e-05 1.12e-03 5.44e-04 0.1 12 -114.2932961794015654 -3.99e-06 2.45e-08 5.31e-07 2.39e-07 0.1 *** Gradient check signals convergence *** 

### ℹ **Note** 

The statement MOM changed the orbital occupation numbers is normal, it is just printing what it is doing. Nothing to worry about. 

and one can see from the spin contamination, that this is indeed an open-shell singlet: 

---------------------UHF SPIN CONTAMINATION ---------------------Warning: in a DFT calculation there is little theoretical justification to calculate <S**2> as in Hartree-Fock theory. We will do it anyways but you should keep in mind that the values have only limited relevance Expectation value of <S**2> : 1.006910 Ideal value S*(S+1) for S=0.0 : 0.000000 Deviation : 1.006910 

The gradient is then computed, and the geometry is optimized until convergence. Finally the frequencies show this is actually not a minimum, but a saddle point on the geometry space! 

----------------------VIBRATIONAL FREQUENCIES ----------------------Scaling factor for frequencies = 1.000000000 (already applied!) 0: 0.00 cm**-1 1: 0.00 cm**-1 2: 0.00 cm**-1 3: 0.00 cm**-1 4: 0.00 cm**-1 5: 0.00 cm**-1 6: -591.31 cm**-1 ***imaginary mode*** 7: 799.56 cm**-1 8: 1228.37 cm**-1 9: 1271.29 cm**-1 10: 2971.77 cm**-1 11: 3067.96 cm**-1 

The reason is: the HOMO/LUMO transition on formaldehyde populates the _π_<sup>_∗_</sup> LUMO, thus breaking the double bond and making the carbon atom pyramidal. If one starts from a slightly distorted structure, it then converges to the actual geometry minimum. Starting from a pyramidal structure: 

!wB97M-D4 def2-TZVP DeltaSCF UHF Opt Freq DIIS %scf AlphaConf 0,1 DoMOM true SOSCFConstraints false end * XYZ 0 1 C 0.00000 0.00000 -0.60298 O -0.74131 -0.10909 0.45746 H 0.00000 0.93467 -1.18217 H 0.00000 -0.93467 -1.18217 * 

now converges to a minimum, as shown by the absence of negative frequencies: 

----------------------VIBRATIONAL FREQUENCIES ----------------------Scaling factor for frequencies = 1.000000000 (already applied!) 0: 0.00 cm**-1 1: 0.00 cm**-1 2: 0.00 cm**-1 3: 0.00 cm**-1 4: 0.00 cm**-1 5: 0.00 cm**-1 6: 713.25 cm**-1 7: 826.75 cm**-1 8: 1206.57 cm**-1 9: 1292.70 cm**-1 10: 2826.06 cm**-1 11: 2893.16 cm**-1 

The final geometry is surprisingly accurate for the gas phase formaldehyde, too! We will also show the results here using the range-corrected, meta-GGA hybrid wB97M-D4 and the double-hybrid DFT !B2PLYP DEF2-QZVPP AUTOAUX, just to show that MP2 also works. 

Table 5.34: Geometry of gas phase formaldehyde versus the DeltaSCF results, in Angstroem and degrees. 

|parameter|exp.|PBE|wB97M-D4|B2PLYP|
|---|---|---|---|---|
|r(C-O)|1.323|1.300|1.310|1.311|
|r(C-H)|1.098|1.113|1.093|1.090|
|∠HCH|118.8|115.0|117.0|116.8|
|∠OOP|34.0|41.1|36.5|37.0|

• exp. taken from [846]. 

### ⚠ **Important** 

We are using the default ground state SCF algorithm here, AO-DIIS + SOSCF because this is relatively simple. In general and for more complicated cases, we suggest using the approximate second-order method, to avoid escaping back to the ground state with !NODIIS NOTRAH, which is the default for ∆SCF. 

### ⚠ **Important** 

Do **NOT** combine ∆SCF wavefunctions with CCSD, or any such method with single excitations. It requires a specialized version of CC which we don’t have yet. 

### ⚠ **Important** 

When running the same calculation above with wB97M-D4, there will **not** be a virtual orbital between the alpha HOMO-1 and the HOMO (so no negative HOMO-LUMO gap). There is nothing wrong here, it just optimized the orbitals to the excited state such that the occupation numbers correspond to an aufbau occupation. Hybrid functionals tend to lower the energy of the occupied orbitals with respect to the virtual orbitals. 

The energy is still higher than the non-∆SCF solution and if you plot the orbitals you will see that the alpha HOMO is now a _π_ orbital instead of an _n_ . The eigenvalues of the electronic Hessian indicate that this solution is a first-order saddle point. 

### **Core-ionized States** 

Another big advantage of the ∆SCF is the possibility to converge to core-excited and/or core-ionized states. We have a simple keyword to remove electrons from any orbital, even the deep core ones: 

%SCF IonizeAlpha 2 END 

and the electron from orbital number two will be removed. IonizeBeta works for beta orbitals. One can start from an anion UHF electronic structure obtained by adding one extra electron and remove a core electron like this to obtain core-excited states too. Geometry optimization, EPR, and even TDDFT calculations are all valid for these states. 

As an example, the input below will ionize the 1s electron from a water molecule, which corresponds to MO 0 here: 

!PBE0 def2-TZVP DeltaSCF UHF %scf IonizeAlpha 0 end * xyz 0 1 O 2.127880 -0.361920 0.104770 H 3.117210 -0.387460 0.070360 H 1.838520 -0.926280 -0.655730 * 

### ℹ **Note** 

If the orbital is not localized over a single atom, one might need to localized them first! 

and one can see from the results that is exactly what it converges to. 

---------------ORBITAL ENERGIES ---------------SPIN UP ORBITALS NO OCC E(Eh) E(eV) 0 0.0000 -20.108086 -547.1688 1 1.0000 -1.567415 -42.6515 2 1.0000 -1.057257 -28.7694 3 1.0000 -0.939315 -25.5601 4 1.0000 -0.882871 -24.0241 5 0.0000 -0.304254 -8.2792 6 0.0000 -0.239285 -6.5113 7 0.0000 0.044344 1.2066 (...) 

ℹ **Note** ORCA automatically adjusts charge and multiplicity here. **The input should contain those from the reference system!** 

Here are some examples of binding energies for 1s electrons. The atom from where it was removed is highlighted in bold: 

Table 5.35: Binding energies from 1s electrons found by DeltaSCF using wB97M-V/def2-TZVPP, in eV. 

|1s ionization|exp.|wB97M-V|
|---|---|---|
|H2**O**|539.82|541.17|
|**C**O2|297.69|299.10|
|**N**H3|405.56|406.82|
|CH3C**N**|405.64|406.92|

• exp. taken from [858] 

### **Diabatic Couplings** 

∆SCF is also a quite accurate method to obtained diabatic couplings, which can later be used in Marcus theory to compute electron transfer rates. These can be computed by calculating the energy difference between electron transfer states or by using the generalized Mulliken-Hush approach (GMH). For more details please check for example this paper from the group of Blumberger [853]. 

For symmetric systems, this is trivial using the minimum splitting method: 

<!-- Start of picture text -->
2 |Hab|  = ∆ E 12<br><!-- End of picture text -->

where states _a_ and _b_ are diabatic states, and ∆ _E_ 12 is the energy difference between adiabatic states 1 and 2 (which are approximated by SCF/∆SCF solutions). Here is an example of the diabatic couplings obtained for a benzene dimer, obtained by starting from the ground state cation and exciting the beta electron with 

%scf BetaConf 0,1 end 

Table 5.36: Diabatic couplings found by ∆SCF using wB97M-V/def2-TZVPP, in meV. 

|Distance in Ang|MRCI+Q|wB97M-V|TDDFT|
|---|---|---|---|
|3.5|435.2|473.1|593|
|4.0|214.3|236.7|374|
|4.5|104.0|115.9|267.5|
|5.0|51.70|56.7|218.5|

### • MRCI+Q taken from [853] 

GMH diabatic couplings can be calculated as part of a one-photon absorption spectrum with the _AutoDeltaSCF_ Compound module. More details on that are available in _AutoDeltaSCF.PrintSpectrum_ and _AutoDeltaSCF.PrintSpectralLine_ with example Compound scripts in _AutoDeltaSCF_ . 

### **Generalized Mode Following** 

For an example GMF calculation, we return to the formaldehyde molecule, this time targeting a HOMO-LUMO+1 excitation to keep it interesting and add the simple input keyword GMF: 

!WB97X-D4 def2-SVP UKS DeltaSCF GMF %scf AlphaConf 0,0,1 SOSCFConstraints false end * XYZ 0 1 O -3.54418 1.61112 0.04891 C -4.12047 0.61074 -0.35955 H -3.36418 -0.41948 -0.79627 H -4.84699 0.73407 -1.42962 * 

If not provided in the input, the target saddle point order is estimated either by using the orbital energies or by evaluating the number of negative eigenvalues of the electronic Hessian. In the former case, the target saddle point order is approximated as the number of pairs of an occupied and a virtual orbital where the occupied orbital has a larger energy than the virtual orbital at the excited state initial guess after the excitation has been performed. In our example, this yields a saddle point order of 2, as is estimated by default and printed together with some other default input parameters in the DeltaSCF block: 

------------------------------DELTA-SCF INITIAL CONFIGURATION ------------------------------Alpha: 1.00 1.00 1.00 0.00 0.00 1.00 0.00 0.00 0.00 Beta : 1.00 1.00 1.00 1.00 0.00 0.00 0.00 0.00 0.00 Hessian update ... L-BFGS/GMF Generalized mode following: Target saddle point order ... 2 Finite difference generalized Davidson method: Finite difference mode ... Forward Finite difference step size ... 1.000e-03 Max. size of Krylov subspace ... 20 Convergence tolerance ... 1.000e-02 Max. number of iterations ... 100 Aufbau metric ... Fixed occupations 

Before every optimization step, the lowest 2 (same as target saddle point order) eigenpairs of the electronic Hessian are evaluated, and once converged below the tolerance, the eigenvalues are printed, e.g. for the first optimization step: 

Solving for 2 Hessian eigenvectors It. Root MAX Err.: 1 2 

1 6.520e-02 6.276e-02 2 3.193e-02 2.817e-02 3 1.511e-02 9.423e-03 4 3.889e-03 9.417e-03 Eigenvalues: -3.316e-01 -2.404e-01 

After a few optimization steps, the evaluation of the Hessian eigenpairs requires no further adjustments, so that the Davidson runs converge immediately: 

Solving for 2 Hessian eigenvectors It. Root MAX Err.: 1 2 1 5.165e-03 8.433e-03 Eigenvalues: -2.574e-01 -1.792e-01 11 -114.1023998750192305 -1.06e-05 1.06e-03 1.96e-02 5.46e-04 1.3 Solving for 2 Hessian eigenvectors It. Root MAX Err.: 1 2 1 5.755e-03 8.231e-03 Eigenvalues: -2.575e-01 -1.791e-01 12 -114.1024101850037624 -1.03e-05 6.43e-04 1.25e-02 3.11e-04 1.3 Solving for 2 Hessian eigenvectors It. Root MAX Err.: 1 2 1 6.190e-03 8.354e-03 Eigenvalues: -2.575e-01 -1.790e-01 13 -114.1024129524389963 -2.77e-06 3.67e-04 7.30e-03 2.00e-04 1.3 Solving for 2 Hessian eigenvectors It. Root MAX Err.: 1 2 1 6.264e-03 8.286e-03 Eigenvalues: -2.574e-01 -1.790e-01 14 -114.1024142211099530 -1.27e-06 8.68e-05 1.34e-03 1.46e-04 1.3 Solving for 2 Hessian eigenvectors It. Root MAX Err.: 1 2 1 6.396e-03 8.439e-03 Eigenvalues: -2.574e-01 -1.790e-01 15 -114.1024145538739987 -3.33e-07 4.56e-05 7.31e-04 9.17e-05 1.3 **** Energy Check signals convergence **** 

In this simple example, one would expect the configuration to be conserved during the optimization. This is not the case here, again, because a hybrid functional is used. The occupied orbitals are stabilized with respect to the virtual ones leading to this configuration: 

ORBITAL ENERGIES 

|-----|----------|-<br>SPIN UP ORBITALS|
|---|---|---|
|NO|OCC|E(Eh)<br>E(eV)|
|0|1.0000|-19.374322<br>-527.2021|
|1|1.0000|-10.431285<br>-283.8497|
|2|1.0000|-1.258409<br>-34.2430|
|3|1.0000|-0.755807<br>-20.5666|
|4|1.0000|-0.635639<br>-17.2966|
|5|1.0000|-0.591213<br>-16.0877|
|6|1.0000|-0.584445<br>-15.9036|
|7|0.0000|-0.143277<br>-3.8988|
|8|1.0000|-0.113247<br>-3.0816|
|9|0.0000|-0.061224<br>-1.6660|
|10|0.0000|0.146574<br>3.9885|
|11|0.0000|0.251438<br>6.8420|
|12|0.0000|0.490702<br>13.3527|
|13|0.0000|0.537161<br>14.6169|
|14|0.0000|0.565655<br>15.3923|
|15|0.0000|0.624632<br>16.9971|

|16|0.0000|0.649717|17.6797|
|---|---|---|---|
|17|0.0000|0.710983|19.3468|
|18|0.0000|0.928559|25.2674|

The two lowest eigenvalues of the Hessian at the last optimization step are clearly negative, so this solution is a secondorder saddle point, as expected and targeted in the optimization. Do not rely on the configuration to determine the saddle point order if you use hybrid functionals! 

### **Freeze-and-release strategy** 

Let’s take a look at a tricky excited state of the 90-degrees-twisted N-phenylpyrrole molecule. We first perform a ground state SCF calculation without DeltaSCF using this input: 

!UKS aug-cc-pVDZ PBE *xyz 0 1 C 10.13954933 10.09711395 12.38421108 C 11.34646202 10.09711395 13.07460199 C 8.93263664 10.09711395 13.07460199 C 10.13954933 10.09711395 15.16101197 C 11.34465495 10.09711395 14.46510328 C 8.93444370 10.09711395 14.46510328 C 10.13954933 11.21630306 10.16939448 C 10.13954933 8.97792484 10.16939448 C 10.13954933 10.80761594 8.85675649 C 10.13954933 9.38661196 8.85675649 N 10.13954933 10.09711395 10.96513494 H 12.26979504 10.09711395 12.51888639 H 8.00930362 10.09711395 12.51888639 H 12.27909865 10.09711395 15.00190089 H 8.00000000 10.09711395 15.00190089 H 10.13954933 10.09711395 16.23847837 H 10.13954933 12.19422790 10.60962753 H 10.13954933 8.00000000 10.60962753 H 10.13954933 11.45309491 8.00000000 H 10.13954933 8.74113299 8.00000000 * 

This calculation yields an energy of -440.702 Eh and a dipole moment of 2.181 D. Now we perform an excited state calculation with DeltaSCF starting from this converged ground state solution and exciting an electron from the HOMO to the LUMO in the alpha spin channel with this input: 

!UKS aug-cc-pVDZ PBE DeltaSCF !MORead !SCFCheckGrad %moinp "gs.gbw" %scf AlphaConf 0,1 DoMOM false SOSCFConstraints false end *xyz 0 1 C 10.13954933 10.09711395 12.38421108 C 11.34646202 10.09711395 13.07460199 C 8.93263664 10.09711395 13.07460199 C 10.13954933 10.09711395 15.16101197 C 11.34465495 10.09711395 14.46510328 C 8.93444370 10.09711395 14.46510328 

|||||(continued from previous page)|
|---|---|---|---|---|
|C|10.13954933|11.21630306|10.16939448||
|C|10.13954933|8.97792484|10.16939448||
|C|10.13954933|10.80761594|8.85675649||
|C|10.13954933|9.38661196|8.85675649||
|N|10.13954933|10.09711395|10.96513494||
|H|12.26979504|10.09711395|12.51888639||
|H|8.00930362|10.09711395|12.51888639||
|H|12.27909865|10.09711395|15.00190089||
|H|8.00000000|10.09711395|15.00190089||
|H|10.13954933|10.09711395|16.23847837||
|H|10.13954933|12.19422790|10.60962753||
|H|10.13954933|8.00000000|10.60962753||
|H|10.13954933|11.45309491|8.00000000||
|H<br>*|10.13954933|8.74113299|8.00000000||

This simple-seeming excitation leads to a large charge transfer from the phenyl group to the pyrrole group which makes this excited state tricky to converge. To this end, we force a convergence check for the SOSCF gradient with !SCFCheckGrad, but this amounts to personal preference. 

This calculation converges to a solution with an excitation energy of 168 mEh and a dipole moment of 3.604 D, which are both smaller than expected for this heavy charge transfer state. This is known as a variational collapse, i.e. the calculation converged to a lower-energy solution than desired. 

To counteract this variational collapse, we use the freeze-and-release SOSCF approach by removing SOSCFConstraints false from the %scf block since the freeze-and-release method is used by default with !DeltaSCF: 

!UKS aug-cc-pVDZ PBE DeltaSCF !MORead !SCFCheckGrad %moinp "gs.gbw" %scf AlphaConf 0,1 SOSCFConvFactor 500 end *xyz 0 1 C 10.13954933 10.09711395 12.38421108 C 11.34646202 10.09711395 13.07460199 C 8.93263664 10.09711395 13.07460199 C 10.13954933 10.09711395 15.16101197 C 11.34465495 10.09711395 14.46510328 C 8.93444370 10.09711395 14.46510328 C 10.13954933 11.21630306 10.16939448 C 10.13954933 8.97792484 10.16939448 C 10.13954933 10.80761594 8.85675649 C 10.13954933 9.38661196 8.85675649 N 10.13954933 10.09711395 10.96513494 H 12.26979504 10.09711395 12.51888639 H 8.00930362 10.09711395 12.51888639 H 12.27909865 10.09711395 15.00190089 H 8.00000000 10.09711395 15.00190089 H 10.13954933 10.09711395 16.23847837 H 10.13954933 12.19422790 10.60962753 H 10.13954933 8.00000000 10.60962753 H 10.13954933 11.45309491 8.00000000 H 10.13954933 8.74113299 8.00000000 * 

We also apply a factor of 500 that the convergence criteria of the constrained minimization are multiplied by since the constrained minimization does not need to be converged as tightly as the subsequent unconstrained optimization. This strategy saves some iterations in the constrained part of the calculation without compromising the final result. 

This strategy yields an excitation energy of 194 mEh, a bit higher than the previous one, and a dipole moment of 9.676 D. This is the desired result. 

Typically, the freeze-and-release approach takes a few more iterations than the regular SOSCF, but it avoids variational collapse much more reliably. In the presented case, the regular SOSCF converges in a total of 17 energy/gradient evaluations, while the freeze-and-release strategy takes 19 energy/gradient evaluations. 

### ℹ **Note** 

The statement Scaled step length from x to 0.200000 is indicating that a relatively large step was about to be taken. Scaling it down typically results in more robust but less efficient convergence. It can be adjusted to the challenges of the system under investigation. 

The freeze-and-release strategy can be combine with GMF yielding an even more robust strategy. In this case, the target saddle point order is estimated at the solution of the constrained minimization step since the quality of the estimate increases then. For hybrid functionals, the default estimate is obtained in the first Davidson run. Otherwise, the orbital energies are used. 

## **5.35.3 Full keyword list** 

The simple input keywords related to ∆SCF are collected in tab. Table 5.37. 

Table 5.37: Simple input keywords for ∆SCF. 

|Keyword|Description|
|---|---|
|DeltaSCF|Activates∆SCF|
|FreezeAndReleaseorFRSOSCF|Activates freeze-and-release strategy|
|GMF|Activates generalized mode following|
|SCFLBFGS|Sets SOSCF quasi-Newton method to L-BFGS|
|SCFLSR1|Sets SOSCFquasi-Newton method to L-SR1|

The input keywords of the %SCF block related to ∆SCF are collected in tab. Table 5.38. 

Table 5.38: %scf block input keywords for ∆SCF with defaults in parentheses 

|Keyword|Options|Description|
|---|---|---|
|SOSCFMaxStep(0.2)|<real>|Maximum step size|
|DeltaSCFFromGS(true)|true/false|Start DeltaSCF from an input converged ground state solution or as-<br>sume it is an excited state solution?|
|SOSCFBlockDiag(false)|true/false|Perform a diagonalization of the occupied and virtual orbital blocks<br>of the Fock matrix at the start?|
|DoMOM(true)|true/false|Use the maximum overlap method?|
|KeepInitialRef(true)|true/false|Always keep initial reference: IMOM?|
|PMOM(false)|true/false|Use the PMOM metric instead of the regular MOM?<br>i|
|AlphaConfandBetaConf||Define the occupation of the frontier orbitals in alpha and beta spin<br>channels|
||0,1|HOMO→LUMO excitation|
||0,0,1|HOMO→LUMO+1 excitation|
||0,1,1|HOMO-1→LUMO excitation|
||0,2|Double HOMO→LUMO excitation (only valid forRHFand<br>AlphaConf!)|
|IonizeAlphaandIonizeBeta|<int>|Remove electron from specified MOs in alpha and beta spin channel|
|SOSCFHessUp(LSR1)||SOSCF quasi-Newton method for Hessian update|
||LSR1|Limited-memory symmetric rank-1 update|
||LBFGS|Limited-memory Broyden-Fletcher-Goldfarb-Shanno update|
||LPOWELL|Limited-memory Powell update|
||LBOFILL|Limited-memory Bofill update (combines L-SR1 and L-Powell)|
|SOSCFConstraints(false)|true/false|Activate freeze-and-release SOSCF?|

continues on next page 

Table 5.38 – continued from previous page 

|Keyword|Options|Description|
|---|---|---|
|AlphaConstrandBetaConstr||Manually set constrained orbitals for freeze-and-release SOSCF in<br>alpha and beta spin channels. This overrides the automatic constraint<br>detection algorithm based on the excitation.|
||0,1|Constrain HOMO (0) and LUMO (1)|
||-i,j|Constrain HOMO-i (-i) and LUMO+j-1 (j)|
|SOSCFConstrainedMaxStep(0.2)|<real>|Maximum step size for the constrained minimization|
|SOSCFConvFactor(1)|<real>|Factor to multiply convergence criteria (e.g., 100 loosens by 2 orders<br>of magnitude)|
|SOSCFConstrainedHessUp||Hessian update for constrained minimization|
|(LBFGS)|||
||LSR1|Limited-memory symmetric rank-1 update|
||LBFGS|Limited-memory Broyden-Fletcher-Goldfarb-Shanno update|
||LPOWELL|Limited-memory Powell update<br>i|
||LBOFILL|Limited-memory Bofill update (combines L-SR1 and L-Powell)<br> i|
|SOSCFWriteConstrainedGBW(true)|true/false|Write a GBW file for the constrained solution|
|SOSCFGMF(false)|true/false|Use generalized mode following?|
|SOSCFDavidsonMaxIt(100)|<int>|Maximum number of Davidson iterations|
|SOSCFDavidsonTolR(0.01)|<real>|Davidson convergence tolerance for max component of each residual<br>vector|
|SOSCFDavidsonMaxRed(20)|<int>|Davidson max size of Krylov subspace per target eigenvector<br>if|
|SOSCFDavidsonFDMode(Forward)||Davidson finite difference stencil to use|
||Forward|One displaced gradient evaluation (linear accuracy)|
||Central|Two displaced gradient evaluations (quadratic accuracy)<br>if|
|SOSCFDavidsonFDStep(0.001)|<real>|Davidson finite difference step size<br>i|
|SOSCFSPO<br>|<int>|GMF optional user-defined target saddle point order<br>|
|SOSCFSPOEst(Auto)||GMF target saddle point order estimate|
||Auto|Let the algorithm decide|
||Excitation|Use the excitation configuration|
||HDiag|Use diagonal Hessian approximation (only different from<br>Excitationif freeze-and-release is used)<br>i|
||Davidson|Use number of negative eigenvalues in first Davidson run|
|SOSCFUpdateSPOEst(true)|true/false|GMF only: Update the SPO with the number of negative eigenvalues<br>of the first Davidson|
|SOSCFSPOEstNTrial(3)|<int>|How many eigenvectors of the Hessian to target more for the SPO|
|SOSCFUpdateSPOThresh(-1 eV)|<real>|Only eigenvalues below this threshold are considered negative enough<br>for the SPO|
|SOSCFPrecondType(OrbitalEnergy-<br>f||SOSCF preconditioner to use|
|Diff)|||
||OrbitalEnergyDiff|Regular preconditioner based on the orbital energy|
||DavidsonUpdate|OrbitalEnergyDiffpreconditioner, but the smallest elements<br>(number given by SOSCFSPOEstNTrial) are updated with the<br>eigenvalues of one finite difference Davidson run at the start|
||GradientExpansion|GMF only: Mixes preconditioner with a gradient expansion (ration<br>given bySOSCFPrecondGamma). This tends to force the precondi-<br>tioner to be positive-definite|
|SOSCFPrecondGamma(0.25)|<real>|Mixingfactor forGradientExpansion|


