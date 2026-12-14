# **5.23 Electron Paramagnetic Resonance (EPR) Parameters** 

Electron paramagnetic resonance probes the magnetic sublevels of the electronic ground state. In the %eprnmr input block, calculations of the parameters of a spin Hamiltonian of the form 

<!-- Start of picture text -->
HS =  βe BgS  + � SA N I N +  SDS (5.124)<br>N<br><!-- End of picture text -->

can be requested. The properties are evaluated _via_ analytical derivative/response theory methods. For the analytic response approach based on CC, please see _AUTOCI Response Properties via Analytic Derivatives_ . For evaluation of spin Hamiltonian parameters using quasi-degenerate perturbation theory, you may be interested in _Magnetic Properties Through Quasi Degenerate Perturbation Theory_ A complete list of possible keywords for the eprnmr module can be found in _EPRNMR - keywords for magnetic properties_ . The Cartesian index convention for EPR can be found in _Cartesian Index Conventions for EPR and NMR Tensors_ . 

## **5.23.1 The g-Tensor** 

The g-tensor determines the position of the signal in an EPR spectrum. It can be calculated as a second derivative of the energy and it is implemented as such in ORCA for the SCF methods (HF and DFT), CASSCF, as well as allelectron MP2 (or RI-MP2) and double-hybrid DFT, and AUTOCI coupled-cluster methods (CC2, CCSD, CCSD(T) and CC3). 

### **Theory** 

The g-tensor has four contributions which may be evaluated in ORCA, 

<!-- Start of picture text -->
g  =  ge 1  +  g RMC +  g DSO +  g PSO . (5.125)<br><!-- End of picture text -->

These contributions are: 

- The **spin Zeeman** contribution, which is isotropic and characterized by a simple constant, the free-electron g-value _ge_ = 2 _._ 002319 _. . ._ 

<!-- Start of picture text -->
gµν SZ =  δµνge (5.126)<br><!-- End of picture text -->

meaning that it doesn’t require any computation. The remaining terms contribute to the deviation from the free-electron value, which is sometimes called the g-shift. 

- The first-order **relativistic mass correction** , which is a usually rather small scalar-relativistic correction and can be evaluated as an expectation value over the spin density 

<!-- Start of picture text -->
g RMC =  − α 2 2 S ge � Pkl α−β � ϕk ��� T ˆ��� ϕl � . (5.127)<br>k,l<br><!-- End of picture text -->

- The **diamagnetic spin-orbit** (also called gauge correction) term, another first-order correction which is often small 

<!-- Start of picture text -->
gµν DSO = α 4 2 S ge � Pkl α−β ϕk � ξ  ( rA ) [ r A r O − r A,µ r O,ν ] . (5.128)<br>k,l � ����� A ����� ϕl �<br><!-- End of picture text -->

- The second-order **orbital Zeeman/SOC** contribution, usually the main source of deviation from the freeelectron g-value in a molecule, 

<!-- Start of picture text -->
∂Pkl α−β<br>gµν PSO =  − 2 g S e � ∂Bµ � ϕk �� hν SOC�� ϕl � . (5.129)<br>k,l<br><!-- End of picture text -->

Its calculation requires the solution of response equations to obtain the perturbed spin density, this is done for the magnetic field perturbation in ORCA. Precise details depend on the level of theory. At the SCF level, it is achieved by solving coupled-perturbed SCF equations (see _CP-SCF Options_ ). At the CASSCF level, the CP-CASSCF equations are solved ( _CASSCF Linear Response Properties_ ). 

At the coupled-cluster level, the perturbed densities are obtained from the corresponding CC response equations. Equation (5.129) describes the contraction with an effective one-electron SOC operator. The explicit two-electron SOC treatment additionally contracts two-electron SOC integrals with a two-particle density response; this contribution cannot be represented by the one-particle expression alone. 

In these equations, _S_ is the total spin, _α_ the fine structure constant, _P_<sup>_α−β_</sup> is the spin density matrix, _ϕ_ is the basis set, _T_<sup>ˆ</sup> is the kinetic energy operator, _ξ_ ( _rA_ ) an approximate radial operator, _h_<sup>SOC</sup> the spatial part of an effective one-electron spin-orbit operator and _Bµ_ is a component of the magnetic field. 

### **Basic usage** 

As an example, consider the following simple g-tensor job: 

! BP86 Def2-SVP TightSCF g-tensor SOMF(1X) * int 1 2 O 0 0 0 0 0 0 H 1 0 0 1.1056 0 0 H 1 2 0 1.1056 109.62 0 * 

The simplest way is to call the g-tensor property in the simple input line as shown above. It can also be specified in the %eprnmr block with gtensor true. The explicit SOMF(1X) keyword selects the one-center exchange approximation for the spin-orbit mean-field (SOMF) operator. It is retained here to specify the operator used for the example output; it is **not** necessary for an ordinary g-tensor calculation. 

When no SOC operator is specified, the SOMF integral approximation follows the one used in the SCF Fock matrix construction. Thus, RIJK, RIJCOSX, and RIJONX select RIJK-SOMF, RIJCOSX-SOMF, and RIJONX-SOMF, respectively. These approximations treat both the Coulomb-like and exchange-like SOMF terms, whereas SOMF(1X) restricts the exchange-like part to one-center integrals. The automatic choice can be overridden with an explicit SOC keyword or with SOCFlags in %rel; see _The Spin-Orbit Coupling Operator_ . 

The output looks like the following. It contains information on the contributions to the g-tensor (relativistic mass correction, diamagnetic spin-orbit term (= gauge-correction), paramagnetic spin-orbit term (= OZ/SOC)), the isotropic g-value and the orientation of the total tensor. 

------------------ELECTRONIC G-MATRIX ------------------The g-matrix: 2.0104321 -0.0031354 -0.0000000 -0.0031354 2.0081968 -0.0000000 -0.0000000 -0.0000000 2.0021275 Breakdown of the contributions gel 2.0023193 2.0023193 2.0023193 gRMC -0.0003174 -0.0003174 -0.0003174 gDSO(tot) 0.0000808 0.0001539 0.0001515 gPSO(tot) 0.0000449 0.0038301 0.0104898 ---------------------------g(tot) 2.0021275 2.0059858 2.0126431 iso= 2.0069188 

||||||(continued from previous page)|
|---|---|---|---|---|---|
|Delta-g<br>|-0.0001917|0.0036665|0.0103238 iso=|0.0045995||
|Orientation:||||||
|X|0.0000000|0.5762906|-0.8172448|||
|Y|0.0000000|0.8172448|0.5762906|||
|Z|1.0000000|-0.0000000|0.0000000|||

g-tensor calculations at the SCF level are not highly demanding in terms of basis set size. Basis sets that give reliable SCF results (at least valence double-zeta plus polarization) usually also give reliable g-tensor results. For many molecules the Hartree-Fock approximation will give reasonable predictions. In a number of cases, however, it breaks down completely. DFT is more robust and the number of molecules where it fails is much smaller. Among the density functionals, the hybrid functionals seem to be the most accurate. 

### ℹ **Note** 

The selection of the SOMF integral approximation follows the SCF integral approximation by default. In particular, RIJK-SOMF, RIJCOSX-SOMF, and RIJONX-SOMF are available, and the choice can be overridden explicitly. For the available SOMF operators and the corresponding auxiliary-basis requirements, see _The Spin-Orbit Coupling Operator_ . 

### **Gauge origin treatment** 

The exact g-tensor is independent of the magnetic gauge origin. In approximate common-gauge-origin calculations, the result can show an artificial dependence on its position, particularly with small orbital basis sets. Gauge-including atomic orbitals (GIAOs) remove this arbitrary origin dependence from the magnetic response. 

**The default gauge origin for g-tensor calculations is the center of spin density** (Ori CenterOfSpinDens). This common-origin choice is often sensible for localized spin density but is not strictly gauge independent. GIAOs can instead be selected explicitly with Ori GIAO. The default choice described here concerns the g-tensor, not NMR shieldings. 

GIAOs are available at the SCF and RI-MP2 levels, and for AUTOCI CC2, CCSD, CCSD(T), and CC3, subject to the SOC-operator restrictions discussed below. CASSCF linear response does not presently support GIAOs; it requires a common gauge origin. 

|Method for EPRg-Tensor|GIAO|CGO|
|---|---|---|
|_SCF_|✓|✓|
|_RI-MP2_|✓|✓|
|_CASSCF_||✓|
|_CC2, CCSD, CCSD(T), CC3_|✓|✓|

For AUTOCI, the GIAO entries refer to the effective one-electron SOC treatments. Explicit two-electron SOC (%autoci SOC2 true) supports only a common gauge origin. The recommended CC g-tensor protocol below also uses a common gauge origin, with SOMF. 

When the GIAO formulation is selected, the GIAO one-electron integrals are evaluated analytically by default, while the treatment of the two-electron GIAO integrals normally follows the SCF approximation. The available giao_1el and giao_2el options in %eprnmr are listed in _EPRNMR - keywords for magnetic properties_ . For SCF-level g- tensors, the CP-SCF response equations can also use RI-transformed MO integrals selected with RITrafo(CPSCF) or RI4IndexMO(CPSCF), as described in _RI-Transformed MO Integrals in CP-SCF_ . These switches control the response integral representation and are separate from the GIAO integral approximation. Concerning the computational time, for small systems, e.g. phenyl radical (41 electrons), the rijk-approximation is good to use for the SCF-procedures as well as the GIAO two-electron integrals. Going to larger systems, e.g. chlorophyll radical (473 electrons), the rijcosx-approximation reduces the computational time enormously. The standard grid settings (DefGrid2) are sufficient in many cases, but particularly demanding calculations may require DefGrid3. Note that for the current implementation of CC-NMR/EPR, both giao_1el and giao_2el need to be evaluated fully analytically, which is also the default when CC-NMR/EPR is requested. 

A common gauge origin often provides reasonable g-tensors when chosen in a physically appropriate region of the molecule. The center of spin density is the default choice, but other common origins can be requested with Ori in %eprnmr. For small g-shifts, on the order of a few hundred ppm, or when the spin density is spatially extended, it is advisable to check the dependence on the common origin or compare against a GIAO calculation. For example: 

! PBE0 def2-TZVP RIJK def2/JK TightSCF g-tensor %eprnmr Ori GIAO # Explicitly request a GIAO g-tensor end * xyzfile 0 2 radical.xyz 

In this example, the RIJK SCF approximation also selects RIJK-SOMF automatically, unless a different SOC operator is explicitly requested. 

### **Coupled-cluster g-tensors** 

The recommended protocol is orbital-unrelaxed CCSD with a UHF reference, a common gauge origin at the spindensity center, and the SOMF operator. The following input specifies these choices explicitly: 

! AUTOCI-CCSD UHF aug-cc-pVTZ TightSCF %autoci Density Unrelaxed end %rel SOCType 3 SOCFlags 1,4,4,0 end %eprnmr GTensor true Ori CenterOfSpinDens end * xyz 0 2 C 0.000000 0.000000 0.000000 N 0.000000 0.000000 1.170000 * 

Density Unrelaxed keeps the reference orbitals fixed in the correlated response calculation. The amplitude and multiplier response equations are still solved. Ori CenterOfSpinDens selects a common gauge origin; it does not invoke GIAOs. 

In addition to the effective nuclear-charge, SOMF(1X) and SOMF approximations, AUTOCI can evaluate the explicit one- and two-electron Breit–Pauli SOC contributions. The explicit two-electron treatment is requested with 

%autoci SOC2 true end 

This option requires a common gauge origin and is not available with Ori GIAO. It is distinct from %eprnmr do_giao_soc2el, which controls two-electron contributions to the GIAO terms for the SOMF operator. The recommended SOMF calculation above does not request SOC2 true. 

The g-tensor includes the relativistic mass correction, gauge correction and orbital-Zeeman/SOC response. For difficult UHF response calculations, RespSolver GMRES in %autoci provides an alternative to the default Pople solver. This setting controls the CC response equations, separately from the CPSCF solver selected in %eprnmr. 

### **Keywords** 

Table 5.22: %eprnmr block input keywords relevant for g-tensor calculations. For more GIAO-related options, see _EPRNMR - keywords for magnetic properties_ 

|Keyword|Options|Description|
|---|---|---|
|gtensor|true/false|Calculate the g-tensor|
|gtensor_1el2el|true/false|Print the 1- and 2-electron contributions to the g-tensor|
|ori|GIAO|Use the GIAO formalism (must be requested explicitly<br>for g-tensors)|
||CenterOfElCharge|Common gauge origin at center of electronic charge|
||CenterOfNucCharge|Common gauge origin at center of nuclear charge|
||CenterOfSpinDens|Common gauge origin at center of spin density<br>(**default for g-tensors**)|
||CenterOfMass|Common gauge origin at center of mass|
||N|Common gauge origin at atomN|
||x, y, z|Common gauge origin at positionx, y, z(in coor-<br>dinate input units, default Angstrom)|
|do_giao_soc2el|true/false|Whether to include the 2-electron contribution to the<br>GIAO term from the SOMF operator (usually small<br>but expensive, disabled bydefault)|

## **5.23.2 Hyperfine Coupling** 

Hyperfine couplings characterize the interaction between the electronic spin and the spin of a nucleus in the molecule. In typical EPR spectra, they lead to a splitting of the signal. 

### **Theory** 

The hyperfine coupling has four contributions which may be evaluated in ORCA, 

<!-- Start of picture text -->
A N =  aiso 1  +  A dip +  A orb +  A GC . (5.130)<br><!-- End of picture text -->

These contributions are: 

- The isotropic **Fermi contact** term that arises from finite spin density on the nucleus under investigation. It is calculated for nucleus _N_ from: 

<!-- Start of picture text -->
a iso ( N ) = gegN βeβN ρ RN (5.131)<br>� 34 π ⟨Sz⟩− 1 � � �<br><!-- End of picture text -->

Here, _⟨Sz⟩_ is the expectation value of the z-component of the total spin, _ge_ and _gN_ are the electron and nuclear g-factors and _βe_ and _βN_ are the electron and nuclear magnetons respectively. _ρ RN_ is the spin density at � � the nucleus. The proportionality factor _PN_ = _α_<sup>2</sup> _gegN βeβN_ is commonly used and has the dimensions MHz bohr<sup>3</sup> in ORCA. 

- The **spin dipole** term that arises from the through-space dipole-dipole interaction of the magnetic nucleus with the magnetic moment of the electron. It is also calculated as an expectation value over the spin density as: 

<!-- Start of picture text -->
A dip µν ( N ) =  PN � ρkl � ϕk �� rN− 5 �3 ⃗rNµ⃗rNν − δµνrN 2 ��� ϕl � (5.132)<br>kl<br><!-- End of picture text -->

where _ρ_ is the spin-density matrix and _⃗rN_ is a vector of magnitude _rN_ that points from the nucleus in question to the electron ( _{ϕ}_ is the set of basis functions). 

- The second-order **spin-orbit** contribution, which arises as a cross-term between the spin-orbit and nucleusorbit coupling operators. It requires the solution of coupled-perturbed equations and is consequently more computationally demanding. This is done using SCF, CASSCF, MP2, or CC response methods. For an effective one-electron SOC operator, the contribution can be written as: 

<!-- Start of picture text -->
∂ρkl<br>A orb µν ( N ) =  − 2 1 S PN � ∂Iν � ϕk �� h SOC µ �� ϕl � (5.133)<br>kl<br><!-- End of picture text -->

At the (CAS)SCF level, the derivative of the spin density is computed by solving the coupled-perturbed SCF equations with respect to the nucleus-orbit coupling (NOC) perturbation, which is represented by the operator 

<!-- Start of picture text -->
h NOC ν ( N ) = � riA − 3 l i,ν ( N ) (5.134)<br>i<br><!-- End of picture text -->

where the sum is over electrons and _N_ is the nucleus in question. 

Starting in ORCA 7, this term is also available (for SCF methods) using the so-called “ _S_<sup>(0)</sup> ” perturbation (written in the output as SOC0). This efficiently computes the spin-orbit contribution for all requested nuclei using the wavefunction response to only three global perturbations (compared to 3 _N_ perturbations with the conventional NucOrb treatment above). This is formulated as the response to the triplet SOC operator, whose _ml_ = 0 component contracts with the NOC operator: 

<!-- Start of picture text -->
∂ρkl<br>A orb µν ( N ) =  − 2 1 S PN � kl ∂Sν (0) � ϕk �� h NOC µ �� ϕl � (5.135)<br><!-- End of picture text -->

This is on by default for SCF, though the conventional approach can be requested. 

- The **gauge-correction** contribution (sometimes also called diamagnetic). This term is often small. However, it is needed in order to get exactly gauge-invariant results. We recently showed that the gauge correction can become crucial in the long-distance limit between the nuclear spin and the electron spin. This is relevant for pseudocontact NMR chemical shifts (PCS).[788] 

### ℹ **Note** 

Second-order HFCs can be quite significant for heavier nuclei and are certainly good to include for transition metal complexes. Available treatments of the spin-orbit coupling operator are described under _The Spin-Orbit Coupling Operator_ . 

### **Coupled-cluster hyperfine couplings** 

For UHF-based CC2, CCSD, CCSD(T), CC3 and CCSDT, AUTOCI provides the Fermi-contact and spin-dipolar contributions from the spin density. The spin-orbit contribution is available at CC2, CCSD, CCSD(T) and CC3. These contributions are selected by aiso, adip and aorb, respectively. The first two are first-order properties, whereas aorb requires a response calculation. 

The following example requests these three contributions with an orbital-relaxed CCSD treatment: 

! AUTOCI-CCSD UHF aug-cc-pVTZ TightSCF 

%autoci Density Relaxed end %rel SOCType 3 SOCFlags 1,4,4,0 end %eprnmr Nuclei = all C { aiso, adip, aorb } Nuclei = all N { aiso, adip, aorb } end * xyz 0 2 C 0.000000 0.000000 0.000000 N 0.000000 0.000000 1.170000 * 

### **Basic usage** 

Hyperfine and quadrupole couplings can be requested in the %eprnmr input block. Since there may be several nuclei that you are interested in, the input is relatively sophisticated. 

An example how to calculate the hyperfine and field gradient tensors for the CN radical is given below: 

! PBE0 def2-MSVP TightSCF * int 0 2 C 0 0 0 0 0 0 N 1 0 0 1.170 0 0 * %eprnmr Nuclei = all C { aiso, adip } Nuclei = 2 { aiso, adip, fgrad } end 

In this example, the hyperfine tensor is calculated for all carbon atoms and atom 2, which is nitrogen in this case. (Additionally, the electric field gradient is calculated for nitrogen.) 

### ℹ **Note** 

- Counting of atom numbers starts from 1. 

- Beware - all nuclei mentioned in one line will be assigned the same isotopic mass! If several different nuclei are desired (such as C and H), there has to be a new line for each of them. 

- You have to specify the Nuclei statement _after_ the definition of the atomic coordinates or the program will not figure out what is meant by “all”. 

The output looks like the following. It contains detailed information about the individual contributions to the hyperfine couplings, its orientation, its eigenvalues, the isotropic part and (if requested) also the quadrupole coupling tensor. 

----------------------------------------ELECTRIC AND MAGNETIC HYPERFINE STRUCTURE ----------------------------------------- 

----------------------------------------------------------Nucleus 0C : A:ISTP= 13 I= 0.5 P=134.1903 MHz.au**3 Q:ISTP= 13 I= 0.5 Q= 0.0000 barn ----------------------------------------------------------Raw HFC matrix (all values in MHz): ----------------------------------695.8952 0.0000 -0.0000 0.0000 543.0617 -0.0000 -0.0000 -0.0000 543.0617 A(FC) 594.0062 594.0062 594.0062 A(SD) -50.9445 -50.9445 101.8890 ---------------------------A(Tot) 543.0617 543.0617 695.8952 A(iso)=594.0062 Orientation: X 0.0000000 0.0000000 -1.0000000 Y -0.8111216 -0.5848776 -0.0000000 Z -0.5848776 0.8111216 0.0000000 Notes: (1) The A matrix conforms to the "SAI" spin Hamiltonian convention. (2) Tensor is right-handed. 

----------------------------------------------------------Nucleus 1N : A:ISTP= 14 I= 1.0 P= 38.5677 MHz.au**3 Q:ISTP= 14 I= 1.0 Q= 0.0204 barn ----------------------------------------------------------- 

Raw HFC matrix (all values in MHz): 

----------------------------------13.2095 -0.0000 0.0000 -0.0000 -45.6036 -0.0000 0.0000 -0.0000 -45.6036 A(FC) -25.9993 -25.9993 -25.9993 A(SD) 39.2088 -19.6044 -19.6044 ---------------------------A(Tot) 13.2095 -45.6036 -45.6036 A(iso)=-25.9993 Orientation: X 1.0000000 0.0000000 -0.0000000 Y -0.0000000 0.9996462 0.0265986 Z 0.0000000 -0.0265986 0.9996462 

Notes: (1) The A matrix conforms to the "SAI" spin Hamiltonian convention. (2) Tensor is right-handed. 

Raw EFG matrix (all values in a.u.**-3): 

-----------------------------------0.1832 -0.0000 0.0000 -0.0000 0.0916 0.0000 0.0000 0.0000 0.0916 V(El) 0.6468 0.6468 -1.2935 V(Nuc) -0.5551 -0.5551 1.1103 ---------------------------V(Tot) 0.0916 0.0916 -0.1832 Orientation: X -0.0000003 0.0000002 1.0000000 Y 0.9878165 0.1556229 0.0000003 Z -0.1556229 0.9878165 -0.0000002 

Note: Tensor is right-handed 

Quadrupole tensor eigenvalues (in MHz;Q= 0.0204 I= 1.0) e**2qQ = -0.880 MHz e**2qQ/(4I*(2I-1))= -0.220 MHz eta = 0.000 NOTE: the diagonal representation of the SH term I*Q*I = e**2qQ/(4I(2I-1))*[-(1-eta),-(1+eta),2] 

If also EPR g-tensor or D-tensor calculations (see next section) are carried out in the same job, ORCA automatically prints the orientation between the hyperfine/quadrupole couplings and the molecular g- or D-tensor. For more information on this see section _orca_euler_ . 

### ℹ **Note** 

For heavy nuclei you may want to consider the possibility of relativistic effects. Scalar relativistic effects can be handled with several quasi-relativistic Hamiltonians in ORCA. An overview of the possibilities and some recommendations can be found in _Relativistic Calculations_ . Note that relativistic calculations may have special requirements on basis sets. In relativistic property calculations, you should be aware of the importance of picture change corrections (see _Picture-Change Effects_ ). In quasi-relativistic calculations with DFT, one should also be very cautious about accuracy of the numerical integration, especially for heavier (transition metal) nuclei. 

### ℹ **Note** 

For the calculation of HFCCs using DLPNO-CCSD, it is recommended to use the tailored truncation settings !DLPNO-HFC1 or !DLPNO-HFC2 in the simple keyword line which correspond to the “Default1” and “Default2” setting in Ref. [789]. 

If you wish to extract the _A_ tensor for an oligonuclear transition metal complex, the A(iso) value in the output can be processed according to the method described in ref. [790]. 

### **A note on basis sets** 

For hyperfine (and quadrupole) couplings, standard basis sets designed for energies and geometry optimizations and are often not satisfactory (especially for atoms heavier than Ne). You should look into a basis set capable of describing the electronic structure near the nucleus. One option is to use a basis set tailored towards “core-property” calculations. The following are good options: 

- EPR-II basis of Barone and co-workers: It is only available for a few light atoms (H, B, C, N, O, F) and is essentially of double-zeta plus polarization quality with added flexibility in the core region, which should give reasonable results. 

- IGLO-II and IGLO-III bases of Kutzelnigg and co-workers: They are fairly accurate but also only available for some first and second row elements. 

- CP basis: They are accurate for first row transition metals as well. 

- uncontracted Partridge basis: They are general purpose HF-limit basis sets and will probably be too expensive for routine use, but are very useful for calibration purposes. 

- the pcH basis sets by Jensen tailored towards hyperfine coupling calculations, also with limited availability (see _Jensen Basis Sets_ ). 

If ORCA does not yet have a dedicated basis set for your element, you will likely have to tailor the basis set to your needs. You can do this by manually adding s-type primitives with large exponents, or by decontracting core parts of the basis set (see _Basis Sets_ for description of the decontraction feature). You can start by examining the basis set you already have - if you add the statement Print[p_basis] 2 in the %output block (or PrintBasis in the simple input line) the program will print the basis set in input format (for the basis block). You can then add or remove primitives, uncontract core functions, etc. For example, here is a printout of the carbon basis DZP in input format: 

|_# Basis set for element :_|_C_|
|---|---|
|NewGTO 6||
|s 5||
|1<br>3623.8613000000|0.0022633312|
|2<br>544.0462100000|0.0173452633|
|3<br>123.7433800000|0.0860412011|
|4<br>34.7632090000|0.3022227208|
|5<br>10.9333330000|0.6898436475|
|s 1||
|1<br>3.5744765000|1.0000000000|
|s 1||
|1<br>0.5748324500|1.0000000000|
|s 1||
|1<br>0.1730364000|1.0000000000|
|p 3||
|1<br>9.4432819000|0.0570590790|
|2<br>2.0017986000|0.3134587330|
|3<br>0.5462971800|0.7599881644|
|p 1||
|1<br>0.1520268400|1.0000000000|
|d 1||
|1<br>0.8000000000|1.0000000000|
|end;||

Reading this information is relatively straightforward. For example: the “s 5” stands for the angular momentum and the number of primitives in the first basis function. The following five lines then contain the number of the primitive, the exponent and the contraction coefficient (unnormalized) for each primitive in the function. 

**Remember that if you add very steep functions, you** **_must_ increase the size of the integration grid if your calculation uses DFT! Otherwise, your results will be inaccurate.** To some extent, the program now automatically adapts the grids when it detects steep functions. If you further need to increase integration accuracy, you could globally increase the radial grid size by increasing IntAcc in the Method block, or increase integration accuracy for individual atoms only, with the latter option being less expensive. More detail can be found in section _Numerical Integration Grids_ . In the present example the changes caused by larger basis sets in the core region and more accurate integration are relatively modest – on the order of 3%. This is, however, still significant if you are a little puristic. 

### **Hyperfine Coupling Keywords** 

⚠ **Warning** All nuclei specified on one line will be assigned with the same isotopic mass (and other parameters)! 

Table 5.23: %eprnmr block input keywords relevant for HFC calculations 

|Keyword|Selection|What to do|Description|
|---|---|---|---|
|nuclei|all||Selects all nuclei of element<type>|
||<type>|||
||i1,i2,<br>i3...||Selects atomsi1,i2,i3… (starts at 1!)|
|||{ aiso }|Calculates the isotropic Fermi-contact contribution|
|||{ adip }|Calculates the spin-dipole contribution|
|||{ aorb }|Calculates the spin-orbit contribution|
|||{ ist=<N> }|Selects isotope<N>for selection<br>|
|||{ PPP=<N> }|Sets HFC proportionality factor_α_<sup>2</sup>_gegNβEβN_ to<N>for selection|
|||{ III=<N> }|Sets nuclear spin to<N>for selection|
|||{ aiso, adip,<br>aorb }|example requesting multiple actions for selection<br>|
|AvoidS0Respor<br>AvoidSOC0Resp|false||Avoids_S_<sup>(0) </sup>response for spin-orbit (Aorb) contribution and uses<br>conventional approach|

Table 5.24: %eprnmr block: possible tweaks for the diamagnetic gauge correction. Unless you have a special reason, it is unlikely that you need to use these settings. 

|Keyword|Options|Description|
|---|---|---|
|hfcgaugecorrection_zeff|true/false|Use effective nuclear charges for the gauge correction|
|hfcgaugecorrection_numeric|true/false|Calculate DSO integrals numerically (faster)|
|hfcgaugecorrection_angulargrid|-1|< 0 means to use the DFT grid setting|
|hfcgaugecorrection_intacc|-1|< 0 means to use the DFT grid setting|
|hfcgaugecorrection_prunegrid|-1|< 0 means to use the DFT grid setting|
|hfcgaugecorrection_bfcutoff|-1|< 0 means to use the DFT grid setting|
|hfcgaugecorrection_wcutoff|-1|< 0 means to use the DFTgrid setting|

## **5.23.3 Zero-Field Splitting** 

The zero-field splitting (ZFS) is typically the leading term in the Spin-Hamiltonian (SH) for transition metal complexes with a total ground state spin _S_ >1/2 (for reviews and references see chapter _Publications Related to ORCA_ ). Its effect is to introduce a splitting of the 2 _S_ + 1 _MS_ sublevels, which are exactly degenerate at the level of the Born-Oppenheimer Hamiltonian, even in the absence of an external magnetic field. 

### **Theory** 

There are two important contributions to zero-field splitting [791]: 

- A first order term arising from the direct **spin-spin** interaction 

<!-- Start of picture text -->
α 2 ri 2 j δKL − 3 ( r ij ) K ( r ij ) L<br>DKL SS = 1 2 S  (2 S − 1) �0 SS ������� i � j̸ = i rij 5 { 2ˆ szis ˆ zj − s ˆ xis ˆ xj − s ˆ yis ˆ yj} ������ 0 SS �<br>(5.136)<br><!-- End of picture text -->

where _K_ , _L_ =x,y,z, _α_ is the fine structure constant ( _≈_ 1/137 in atomic units), **r** _ij_ is the electronic distance vector with magnitude _rij_ and _s_ ˆ _i_ is the spin-vector operator for the _i_ ’th electron. _|_ 0 _SS⟩_ is the exact ground state eigenfunction of the Born-Oppenheimer Hamiltonian with total spin _S_ and projection quantum number _MS_ = _S_ . Since the spin-spin interaction is of first order, its evaluation presents no particular difficulties. 

- A second-order **spin-orbit** contribution, which is substantially more complicated. Under the assumption that the spin-orbit coupling (SOC) operator can to a good approximation be represented by an effective one-electron operator ( _H_<sup>ˆ</sup> SOC =<sup>�</sup> _i_<sup>**^h**</sup> _i_<sup>SOC</sup> **^s** _i_ ), ref [737] has derived the following sum-over-states (SOS) equations for the SOC contribution to the ZFS tensor: 

<!-- Start of picture text -->
DKL SOC − (0) =  − S 12 � ∆ − b 1 0 SS � h ˆ K i ;SOC s ˆ i, 0 b SS � h ˆ L i ;SOC s ˆ i, 0 (5.137)<br>b ( Sb = S ) � ����� i ����� bSS �� ����� i ����� 0 SS �<br>DKL SOC − ( − 1) =  − 1 � ∆ − b 1 0 SS � h ˆ K i ;SOC s ˆ i, +1 b S− 1 S− 1 � h ˆ L i ;SOC s ˆ i,− 1<br>S  (2 S − 1) b ( Sb = S− 1) � ����� i ����� bS− 1 S− 1�� ����� i ����� 0 SS �<br>(5.138)<br>DKL SOC − (+1) =  − ( S +1)(21 S +1) ·<br>� ∆ − b 1 0 SS � h ˆ K i ;SOC s ˆ i,− 1 b S +1 S +1 � h ˆ L i ;SOC s ˆ i, +1<br>b ( Sb = S +1) � ���� i ���� bS +1 S +1�� ���� i ���� 0 SS �<br>(5.139)<br><!-- End of picture text -->

Here the one-electron spin-operator for electron _i_ has been written in terms of spherical vector operator components _si,m_ with _m_ = 0 _, ±_ 1 and ∆ _b_ = _Eb − E_ 0 is the excitation energy to the excited state multiplet �� _bSS_ � (all _MS_ components are degenerate at the level of the BO Hamiltonian). 

### ℹ **Note** 

The second-order spin-orbit term may be evaluated using the above sum-over-states formulation in the context of wavefunction theory methods. The following section focuses on a formulation based on SCF analytical derivative/response theory. You may also be interested in QDPT, which is more reliable particularly in systems where zero-field splitting is large. 

### ℹ **Note** 

Available treatments of the spin-orbit coupling operator are described under _The Spin-Orbit Coupling Operator_ . 

### **Basic usage** 

For example, consider the following job on a hypothetical Mn(III)-complex. 

- ! BP86 def2-SVP SOMF(1X) 

%eprnmr DTensor ssandso DSOC cp # qro, pk, cvw DSS uno # direct end * int 1 5 

Mn 0 0 0 0 0 0 O 1 0 0 2.05 0 0 O 1 2 0 2.05 90 0 O 1 2 3 2.05 90 180 O 1 2 3 2.05 180 0 F 1 2 3 1.90 90 90 F 1 2 3 1.90 90 270 H 2 1 6 1.00 127 0 H 2 1 6 1.00 127 180 H 3 1 6 1.00 127 0 H 3 1 6 1.00 127 180 H 4 1 6 1.00 127 0 H 4 1 6 1.00 127 180 H 5 1 6 1.00 127 0 H 5 1 6 1.00 127 180 * 

The output documents the individual contributions to the D-tensor, which also contains (unlike the g-tensor) contributions from spin-flip terms. 

### ℹ **Note** 

There are four different variants of the SOC-contribution, which alone should demonstrate that this is a difficult property. The options are: 

- The QRO method is fully documented[408] and is based on a theory developed earlier.[737] The QRO method is reasonable but somewhat simplistic and is superseded by the CP method described below. 

- The Pederson-Khanna model was brought forward in 1999 from qualitative reasoning.[792] It also contains incorrect prefactors for the spin-flip terms. We have nevertheless implemented the method for comparison. In the original form it is only valid for local functionals. In ORCA it is extended to hybrid functionals and HF. 

- The default coupled-perturbed method is a generalization of the DFT method for ZFSs; it uses revised prefactors for the spin-flip terms and solves a set of coupled-perturbed equations for the SOC perturbation. Therefore it is valid for hybrid functionals. It has been described in detail.[793] 

The SOC approaches discussed above apply to HF, DFT and hybrid DFT. The AUTOCI spin-spin contribution is described below. 

At the SCF level, the DSS part is an expectation value that involves the spin density of the system. In detailed calibration work[794] it was found that the spin-unrestricted DFT methods behave somewhat erratically and that much more accurate values were obtained from open-shell spin-restricted DFT. Therefore the “UNO” option allows the calculation of the SS term with a restricted spin density obtained from the singly occupied unrestricted natural orbitals. 

The DSS part contains an erratic self-interaction term for UKS/UHF wavefunction and canonical orbitals. Thus, UNO is recommended for these types of calculations.[795] If the option DIRECT is used nevertheless, ORCA will print a warning in the respective part of the output. 

ℹ **Note** 

In case that D-tensor is calculated using the correlated wave function methods such as (DLPNO-/LPNO-)CCSD, one should not use DSS=UNO option. 

### **Coupled-cluster spin-spin zero-field splitting** 

ORCA 7 provides the electron spin-spin contribution _D_<sup>SS</sup> for UHF-based CC2, CCSD, CCSD(T), CC3 and CCSDT. This is a first-order property obtained from a two-particle density. The spin-orbit contribution _D_<sup>SOC</sup> is not provided by this AUTOCI implementation. 

For a reference with _MS_ = _S_ and _S ≥_ 1, the tensor is evaluated by contracting spin-dipolar integrals with the AO quintet density: 

<!-- Start of picture text -->
ge 2 α 2<br>DKL SS = � d SS µνκλ ,KLq νλ µκ. (5.140)<br>8 S (2 S − 1)<br>µνκλ<br><!-- End of picture text -->

Here _K, L_ = _x, y, z_ , _ge_ is the free-electron g-value and _α_ is the fine-structure constant. The spatial integral _d_<sup>SS</sup> _µνκλ_<sup>_,KL_</sup> uses chemists’ (11 _|_ 22) index order and the kernel ( _r_ 12<sup>2</sup><sup>_δKL−_3</sup><sup>_r_12</sup><sup>_,Kr_12</sup><sup>_,L_)/</sup><sup>_r_</sup> 12<sup>5.The quintet density</sup><sup>_q_is the rank-two</sup> spin contraction 2 _s_ 1 _zs_ 2 _z − s_ 1 _xs_ 2 _x − s_ 1 _ys_ 2 _y_ of the two-particle density, transformed to the AO basis. The prefactor above uses the normalization of the bare four-operator matrix element _⟨a_<sup>_†_</sup> _a_<sup>_†_</sup> _aa⟩_ , without a factor of 1/2. The name refers to the five components of a rank-two spin tensor; it does not require a quintet electronic state. 

An orbital-relaxed CCSD example for triplet O2 is: 

! AUTOCI-CCSD UHF cc-pVDZ TightSCF %autoci Density Relaxed QuintetDensity Relaxed end %eprnmr DTensor ss DSS quintet end * xyz 0 3 O 0.000000 0.000000 0.000000 O 0.000000 0.000000 1.210000 * 

QuintetDensity Relaxed requests the orbital-relaxed quintet density, and DSS quintet selects its contraction with the spin-spin integrals. The SCF DSS direct and DSS uno options do not evaluate this correlated two-particle density. 

### **Detailed theory of the coupled-perturbed formulation** 

In 2007, we have developed a procedure that makes the ZFS calculation compatible with the language of analytic derivatives.[793] Perhaps the most transparent route is to start from the exact solutions of the Born-Oppenheimer Hamiltonian. To this end, we look at the second derivative of the ground state energy ( _E_ = ) with �0<sup>_SS_��</sup> � _H_<sup>ˆ</sup> ��� 0 _SS_ � respect to a spin-dependent one-electron operator of the general form: 

<!-- Start of picture text -->
h ˆ K ;( m ) =  x ( K m ) � h K pq S ˆ pq ( m ) (5.141)<br>pq<br><!-- End of picture text -->

Where _h_<sup>_K_</sup> _pq_<sup>is the matrix of the</sup><sup>_K_’th component of the spatial part of the operator (assumed to be imaginary Hermitian</sup> as is the case for the spatial components of the SOC operator) and _S_<sup>ˆ</sup> _pq_<sup>(</sup><sup>_m_)</sup> is the second quantized form of the spin vector operator ( _m_ = 0 _, ±_ 1). The quantity _x_<sup>(</sup> _K_<sup>_m_)</sup> is a formal perturbation parameter. Using the exact eigenfunctions 

of the BO operator, the first derivative is: 

<!-- Start of picture text -->
∂E<br>= h K<br>� pq P  ( pq m ) (5.142)<br>∂x ( K m ) ����� x ( K m ) =0 pq<br><!-- End of picture text -->

With the components of the spin density: 

<!-- Start of picture text -->
Ppq ( m ) = �0 SS |S ˆ pq ( m ) | 0 SS � (5.143)<br><!-- End of picture text -->

The second derivative with respect to a second component for _m_<sup>_′_</sup> = _−m_ is: 

<!-- Start of picture text -->
∂ 2 E = h K ∂Ppq ( m )<br>� pq (5.144)<br>∂x ( K m ) ∂x ( L −m ) ����� x ( K m ) = x ( L −m ) =0 pq x ( L −m )<br><!-- End of picture text -->

The derivative of the spin density may be written as: 

<!-- Start of picture text -->
∂PxL ( − pq ( mm )) = �0 SS L ( −m ) |S ˆ pq ( m ) | 0 SS � + �0 SS |S ˆ pq ( m ) | 0 L SS ( −m ) � (5.145)<br><!-- End of picture text -->

Expanding the perturbed wavefunction in terms of the unperturbed states gives to first order: 

<!-- Start of picture text -->
���0 SSL ( −m )� =  − � n̸  = 0∆ − n 1 |n⟩ � n ��� h ˆ L ;( −m )��� 0 SS � (5.146)<br><!-- End of picture text -->

Where _|n⟩_ is any of the . Thus, one gets: ��� _bS′M ′_ � 

<!-- Start of picture text -->
∂ 2 E = � h K pq ∂Ppq ( m ) (5.147)<br>∂x ( K m ) ∂x ( L −m ) pq x ( L −m )<br>=  − � ∆ − n 1 ��0 SS |h ˆ L ;( −m ) |n �� n|h ˆ K ;( m ) | 0 SS � + �0 SS |h ˆ K ;( m ) |n �� n|h ˆ L ;( −m ) | 0 SS ��<br>n̸ =0<br>(5.148)<br><!-- End of picture text -->

The equality holds for exact states. For approximate electronic structure treatments, the analytic derivative approach is more attractive since an infinite sum over states can never be performed in practice and the calculation of analytic derivative is computationally less demanding than the calculation of excited many electron states. 

Using eq. (5.147), the components of the SOC-contribution to the **D** -tensor are reformulated as 

<!-- Start of picture text -->
DKL SOC − (0) = 2 S 1 2 � pq h K pq ;SOC ∂P∂xpq (0) L (0) (5.149)<br><!-- End of picture text -->

<!-- Start of picture text -->
DKL SOC − ( − 1) = 1 � h K pq ;SOC ∂Ppq (+1) (5.150)<br>S  (2 S − 1) pq ∂x ( L − 1)<br>DKL SOC − (+1) = 1 � h K pq ;SOC ∂Ppq ( − 1) (5.151)<br>( S  + 1) (2 S  + 1) pq ∂x (+1) L<br><!-- End of picture text -->

These are general equations that can be applied together with any non-relativistic or scalar relativistic electronic structure method that can be cast in second quantized form. Below, the formalism is applied to the case of a selfconsistent field (HF, DFT) reference state. 

For DFT or HF ground states, the equations are further developed as follows: 

The SCF energy is: 

<!-- Start of picture text -->
E SCF =  V NN + � Ph +� + 1 2 �� ρ | ( rr 11  − ) ρ r (2 r | 2) d r 1 d r 2  − 1 2 a X � Pµκ σ P ντ  σ ( µν|κτ ) +  c DF E XC [ ρα, ρβ ]<br>µνκτσ<br>(5.152)<br><!-- End of picture text -->

Here _V_ NN is the nuclear repulsion energy and _hµν_ is a matrix element of the one-electron operator which contains the kinetic energy and electron-nuclear attraction terms ( _⟨_ **ab** _⟩_ denotes the trace of the matrix product **ab** ). As usual, the molecular spin-orbitals _ψp_<sup>_σ_are expanded in atom centered basis functions (</sup><sup>_σ_=</sup><sup>_α, β_):</sup> 

<!-- Start of picture text -->
ψp σ ( r ) = � c σ µp ϕµ ( r ) (5.153)<br>µ<br><!-- End of picture text -->

with MO coefficients _c_<sup>_σ_</sup> _µp_<sup>.The two-electron integrals are defined as:</sup> 

<!-- Start of picture text -->
( µν|κτ ) = ϕµ  ( r 1)  ϕν  ( r 1)  r 12 − 1 ϕκ  ( r 2)  ϕτ  ( r 2)  d r 1 d r 2 (5.154)<br>��<br><!-- End of picture text -->

The mixing parameter _a_ X controls the fraction of Hartree-Fock exchange and is of a semi-empirical nature. _E_ XC [ _ρα, ρβ_ ] represent the exchange-correlation energy. The parameter _c_ DF is an overall scaling factor that allows one to proceed from Hartree-Fock theory ( _a_ X = 1 _, c_ DF = 0) to pure DFT ( _a_ X = 0 _, c_ DF = 1) to hybrid DFT (0 _< a_ X _<_ 1 _, c_ DF = 1). The orbitals satisfy the spin-unrestricted SCF equations: 

<!-- Start of picture text -->
Fµν σ =  hµν + � Pκτ  ( µν|κτ )  − a X Pκτ σ ( µκ|ντ ) +  c DF ( µ|V XC α |ν ) (5.155)<br>κτ<br><!-- End of picture text -->

With _VXC_<sup>_σ_=</sup> _δρ_<sup>_<u>δE</u>_</sup> _σ_<sup>_<u>XC</u>_</sup> ( **r** )<sup>and</sup><sup>_Pµν_=</sup><sup>_P α_</sup> _µν_<sup>+</sup><sup>_P β_</sup> _µν_<sup>being the total electron density.For the SOC perturbation it is customary</sup> to regard the basis set as perturbation independent. In a spin-unrestricted treatment, the first derivative is: 

<!-- Start of picture text -->
∂E SCF<br>∂x ( K m ) = � iα � iα|h K sm|iα � + � iβ � iβ|h K sm|iβ � = 0 (5.156)<br><!-- End of picture text -->

For the second derivative, the perturbed orbitals are required. However, in the presence of a spin-dependent perturbation they can no longer be taken as pure spin-up or spin-down orbitals. With respect to the _L_ ’th component of the perturbation for spin-component _m_ , the orbitals are expanded as: 

<!-- Start of picture text -->
ψi α ;( m ) L ( r ) = � Ua ( m αi ); α Lψ a α ( r ) + � Ua ( m β i ); α Lψ a β ( r ) (5.157)<br>aα aβ<br>ψi β ;( m ) L ( r ) = � Ua ( m αi ); β Lψ a α ( r ) + � Ua ( m β i ); β Lψ a β ( r ) (5.158)<br>aα aβ<br><!-- End of picture text -->

Since the matrix elements of the spin-vector operator components are purely real and the spatial part of the SOC operator has purely imaginary matrix elements, it follows that the first order coefficients are purely imaginary. The second derivative of the total SCF energy becomes: 

<!-- Start of picture text -->
∂ 2 E SCF<br>= � � Ua ( − αi m α ); L∗ � aα|h K sm|iα � +  Ua ( − αi m α ); L � iα|h K sm|aα � �<br>∂x ( K m ) ∂x ( L −m ) iαaα<br>+ � � Ua ( − β i m α ); L∗ � aβ|h K sm|iα � +  Ua ( − β i m α ); L � iα|h K sm|aβ � �<br>iαaβ<br>(5.159)<br>+ � � Ua ( − αi m β ); L∗ � aα|h K sm|iβ � +  Ua ( − αi m β ); L � iβ|h K sm|aα � �<br>iβ aα<br>+ � � Ua ( − β i m β ); L∗ � aβ|h K sm|iβ � +  Ua ( − β i m β ); L � iβ|h K sm|aβ � �<br>iβ aβ<br><!-- End of picture text -->

Examination of the three cases _m_ = 0 _, ±_ 1 leads to the following equations for the **D** -tensor components: 

<!-- Start of picture text -->
DKL (0) =  − 4 S 1 2 � µν ∂P∂xµ (0) L (0) ν � µ|h K ;SOC |ν � (5.160)<br>DKL (+1) = 1 � � µ|h K ;SOC |ν � ∂Pµ ( − ν 1) (5.161)<br>2 ( S  + 1) (2 S  + 1) µν ∂x (+1) L<br>DKL ( − 1) = 1 � � µ|h K ;SOC |ν � ∂Pµ (+1) ν (5.162)<br>2 S  (2 S − 1) µν ∂x ( L − 1)<br><!-- End of picture text -->

Where a special form of the perturbed densities has been chosen. They are given in the atomic orbital basis as: 

<!-- Start of picture text -->
∂Pµ (0) ν = � Ua (0); αiα Lcα µi c νa α + � Ua (0); β iβ Lc µi β c νa β (5.163)<br>∂x (0) L iαaα iβ aβ<br>∂P∂xµ ( L (+1) − ν 1) = i � αaβ Ua ( − β i 1); α L c α µi cβ νa − i � β aα Ua ( − αi 1); β L c α µa c νi β (5.164)<br>∂Pµ ( − ν 1)<br>∂x (+1) L =  − i � αaβ Ua (+1); β iα L c β µa c νi α + i � β aα Ua (+1); αiβ L c β µi c νa α (5.165)<br><!-- End of picture text -->

The special form of the coupled perturbed equations are implemented in ORCArun as follows: The perturbation is of the general form _h_<sup>_K_</sup> _s_ ˆ _m_ . The equations (5.160)-(5.165) and (5.166)-(5.171) below have been written in such a way that the spin integration has been performed but that the spin-dependent factors have been dropped from the right-hand sides and included in the prefactors of eqs. (5.160)-(5.162). The explicit forms of the linear equations to be solved are: 

_m_ = 0: 

<!-- Start of picture text -->
� ε (0) aα − ε (0) iα � Ua K α (0) iα +  a X � Ub K α ( j m α ) { ( bαiα|aαjα )  − ( jαiα|aαbα ) }  =  − � aα|h K |iα � (5.166)<br>jαbα<br>� ε (0) aβ − ε (0) iβ � Ua K β (0) iβ +  a X � Ub K β j ( m β ) { ( bβiβ|aβjβ )  − ( jβiβ|aβbβ ) }  =  − � aβ|h K |iβ � (5.167)<br>jβ bβ<br><!-- End of picture text -->

<!-- Start of picture text -->
m  = +1:<br>� ε (0) aα − ε (0) iβ � Ua K α (+1) iβ +  a X � Ub K β j (+1) α ( bβiβ|aαjα )  − a X � Ub K β j (+1) α ( jβiβ|aαbα ) =  − � aα|h K |iβ � (5.168)<br>jαbα bαjβ<br>� ε (0) aβ − ε i (0) α � Ua K β (+1) iα +  a X � Ub K α (+1) jβ ( bαiα|abjβ )  − a X � Ub K β j (+1) α ( jαiα|aβbβ ) = 0 (5.169)<br>jβ bα bβ jα<br>m  =  − 1:<br>� ε (0) aβ − ε i (0) α � Ua K β ( i − α 1) +  a X � Ub K α ( j − β 1) ( bαiα|abjβ )  − a X � Ub K β j ( − α 1) ( jαiα|aβbβ ) =  − � aβ|h K |iα � (5.170)<br>jβ bα bβ jα<br>� ε (0) aα − ε (0) iβ � Ua K α ( i − β 1) +  a X � Ub K β j ( − α 1) ( bβiβ|aαjα )  − a X � Ub K β j ( − α 1) ( jβiβ|aαbα ) = 0 (5.171)<br>jαbα bαjβ<br><!-- End of picture text -->

Note that these coupled-perturbed (CP) equations contain no contribution from the Coulomb potential or any other local potential such as the exchange-correlation potential in DFT. Hence, in the absence of HF exchange, the equations are trivially solved: 

<!-- Start of picture text -->
� aα|h K |iα �<br>Ua K α (0) iα =  − ε (0) aα − ε (0) iα (5.172)<br><!-- End of picture text -->

<!-- Start of picture text -->
� aβ|h K |iβ �<br>U K (0)<br>aβ iβ =  − ε (0) aβ − ε (0) iβ (5.173)<br>� aα|h K |iβ �<br>U K (+1) =  −<br>aαiβ ε (0) aα − ε (0) iβ (5.174)<br><!-- End of picture text -->

<!-- Start of picture text -->
U K (+1) = 0 (5.175)<br>aβ iα<br>� aβ|h K |iα �<br>Ua K β ( i − α 1) =  − ε (0) aβ − ε (0) iα (5.176)<br>U K ( − 1) = 0 (5.177)<br>aαiβ<br><!-- End of picture text -->

<!-- Start of picture text -->
1169<br><!-- End of picture text -->

It is interesting that the “reverse spin flip coefficients” _Ua_<sup>_K_</sup> _β_<sup>(+1)</sup> _iα_ and _Ua_<sup>_K_</sup> _α_<sup>(</sup> _i_<sup>_−_</sup> _β_<sup>1)</sup> are only nonzero in the presence of HF exchange. In a perturbation expansion of the CP equations they arise at second order (V<sup>2</sup> /∆ _ε_<sup>2</sup> ) while the other coefficients are of first order (V/∆ _ε_ ; V represents the matrix elements of the perturbation). Hence, these contributions are of the order of _α_<sup>4</sup> and one could conceive dropping them from the treatment in order to stay consistently at the level of _α_<sup>2</sup> . These terms were nevertheless kept in the present treatment. 

Equations (5.166)-(5.171) are referred to as CP-SOC (coupled-perturbed spin-orbit coupling) equations. They can be solved by standard techniques and represent the desired analogue of the CP-SCF magnetic response equations solved for the determination of the g-tensor and discussed in detail earlier [796]. It is readily confirmed that in the absence of HF exchange, eqs. (5.172)-(5.177) inserted into eqs. (5.160)-(5.165) lead back to a modified PedersonKhanna type treatment of the SOC contributions to the **D** -tensor [242]. In the framework of the formalism developed above, the Pederson-Khanna formula can be re-written in the form: 

<!-- Start of picture text -->
1 1<br>DKL (SOC;PK) = 4 S 2 � � ψi β �� hK ;SOC�� ψaβ � Ua L β ;(0) iβ + 4 S 2 � � ψi α �� hK ;SOC�� ψaα � Ua L α ;(0) iα<br>iβ ,aβ iα,aα<br>(5.178)<br>− 4 S 1 2 � � ψi α �� hK ;SOC�� ψaβ � Ua L β ;( iα − 1) − 4 S 1 2 � � ψi α �� hK ;SOC�� ψaα � Ua L α ;(+1) iβ<br>iα,aβ iβ ,aα<br><!-- End of picture text -->

This equation was derived from second-order non-self-consistent perturbation theory without recourse to spincoupling. For the special case of no Hartree-Fock exchange, the main difference to the treatment presented here is that the correct prefactors from eqs. (5.149)-(5.151) occur in front of the spin-flip contributions rather than _±_ 1/(4 _S_<sup>2</sup> ) in eq. (5.178). In the presence of HF exchange it is suggested that the consistent generalization of the PK method are eqs. (5.160)-(5.162) with the _±_ 1/(4 _S_<sup>2</sup> ) prefactors and this way the method has been implemented as an option into the ORCA program. 

For completeness, the evaluation of the spin-spin term in the SCF case proceeds conveniently through: 

<!-- Start of picture text -->
DKL (SS) = g 4 e 2 S  (2 αS − 2 1) � µν � κτ � Pµν α−β Pκτ α−β − Pµκ α−β Pντ α−β �� µν �� r 12 − 5 �3 r 12 ,Kr 12 ,L − δKLr 12 2 ��� κτ �<br>(5.179)<br><!-- End of picture text -->

as derived by McWeeny and Mizuno and discussed in some detail by Sinnecker and Neese.[794] In this reference it was found that DFT methods tend to overestimate the spin-spin contribution if the calculations are based on a spin-unrestricted SCF treatment. A much better correlation with experiment was found for open-shell spin restricted calculations. The origin of this effect proved to be difficult to understand but it was shown in ref [243] that in the case of small spin-contamination, the results of ROKS calculations and of those that are obtained on the basis of the spin-unrestricted natural orbital (UNO) determinant are virtually indistinguishable. It is therefore optionally possible in the ORCA program to calculate the spin-spin term on the basis of the UNO determinant. 

### **ZFS Keywords** 

Table 5.25: %eprnmr block input keywords relevant for ZFS calculations 

|Keyword|Options|Description|
|---|---|---|
|dtensor|ss|Calculate spin-spin part|
||so|Calculate spin-orbit part|
||ssandso|Calculate both parts|
|DSOC|qro|quasi-restricted method for SOC, must be combined with!UNO|
||pk|Pederson-Khanna method for SOC|
||cp|coupled-perturbed method for SOC (default)|
||cvw|van Wüllen method for SOC|
|DSS|direct|directly use the canonical orbitals for the spin density|
||uno|use spin density from UNOs|
||quintet|use the AUTOCI quintet density; see_Coupled-cluster spin-spin zero-field splitting_|
|printEuler|true/<br>false|Whether to calculate Euler angles viaorca_euler|


