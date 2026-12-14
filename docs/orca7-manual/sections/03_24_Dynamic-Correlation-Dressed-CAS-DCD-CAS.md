# **3.24 Dynamic Correlation Dressed CAS (DCD-CAS)** 

Non-degenerate multireference perturbation-theory (MRPT) methods, such as NEVPT2 or CASPT2, have the 0thorder part of the wavefunction fixed by a preceding CASSCF calculation. The latter can be a problem if the CASSCF states are biased towards a wrong state composition in terms of electron configurations. In these instances, a quasi-degenerate or multi-state formulation is necessary, for example the QD-NEVPT2 described in Section _QuasiDegenerate SC-NEVPT2_ . A drawback of these approaches is that the results depend on the number of included states. The 2nd-order Dynamic Correlation Dressed Complete Active Space method (DCD-CAS(2)) is a post-CASSCF MRPT method of the perturb-then-diagonalize kind, i.e. it can modify the CAS wavefunction compared to the previous CASSCF.[601] DCD-CAS(2) offers an alternative uncontracted approach, where a dressed CASCI matrix is constructed. Its diagonalization yields correlated energies and 0th-order states that are remixed in the CASCI space under the effect of dynamic correlation.[601] In cases where CASSCF already provides a good 0th-order wavefunction, DCD-CAS(2) energies are comparable to NEVPT2. 

## **3.24.1 Theory** 

The non-relativistic DCD-CAS(2) method is based on solving the eigenvalue problem of an effective Hamiltonian of the form 

<!-- Start of picture text -->
⟨ Φ SS I |H| ˜Φ SS K ⟩⟨ ˜Φ SS K |H| Φ SS J ⟩<br>HIJ DCD ,S =  ⟨ Φ SS I |H| Φ SS J ⟩− K � ∈ FOIS EK S − E 0 S (3.188)<br><!-- End of picture text -->

for each total spin _S_ separately. The 0th-order energies _EK_<sup>_S_of the perturbers</sup><sup>_|_˜Φ</sup><sup>_SS_</sup> _K_<sup>_⟩_are obtained by diagonalizing the</sup> Dyall Hamiltonian in the first-order interacting space (FOIS, the space consisting of all single and double excitations with respect to the CASCI space). The effective Hamiltonian has the form of a CASCI Hamiltonian that is dressed with the effect of dynamic correlation (dynamic correlation dressed, DCD), hence the name for the method. _E_ 0<sup>_S_is</sup> chosen to be the ground-state CASSCF energy for the respective total spin _S_ . Since this choice is worse for excited states than for the ground state, excitation energies suffer from a “ground-state bias”. 

For the contribution coming from perturbers in which electrons are excited from two inactive ( _ij_ ) to two virtual ( _ab_ ) orbitals, we use (when writing the DCD Hamiltonian in a basis of CASCI states) the alternative expression 

<!-- Start of picture text -->
⟨ Ψ SS I |H DCD( ij → ab ) | Ψ SS J ⟩ =  −δIJ E MP2 (3.189)<br><!-- End of picture text -->

<!-- Start of picture text -->
( ib|ja ) 2 − ( ib|ja )( ia|jb ) + ( ia|jb ) 2<br>E MP2 = � (3.190)<br>ϵa  +  ϵb − ϵi − ϵj<br>ijab<br><!-- End of picture text -->

Since in this version the _ij → ab_ perturber class does not contribute at all to excitation energies (like it is assumed in the difference-dedicated configuration-interaction method), we call this the difference-dedicated DCD-CAS(2) method. Since the _ij → ab_ class contributes the largest part of the dynamic-correlation energy, this also removes the largest part of the ground-state bias. This option is used as default in DCD-CAS(2) calculations. In order to also remove the ground-state bias from the other perturber classes, we furthermore apply a perturbative correction to the final energies. At first order (which is chosen as default), it takes the form 

<!-- Start of picture text -->
⟨ Ψ ˜ I |H| Φ ˜ K⟩⟨ Φ ˜ K|H| Ψ ˜ I ⟩<br>∆ EI =  − ∆ I � (3.191)<br>( EK − E 0) 2<br>K∈ FOIS<br><!-- End of picture text -->

<!-- Start of picture text -->
∆ I =  ⟨ Ψ ˜ I |H| Ψ ˜ I ⟩− E 0 (3.192)<br><!-- End of picture text -->

for the correction ∆ _EI_ to the total energy of the _I_ th DCD-CAS(2) root _|_ Ψ<sup>˜</sup> _I ⟩_ . 

### **Treatment of Spin-Dependent Effects** 

The theory so far is valid for a nonrelativistic or scalar-relativistic Hamiltonian _H_ . If we modify it to a Hamiltonian _H_ + _V_ , where _V_ contains effects that are possibly spin-dependent such as spin-orbit coupling (SOC) and spin-spin coupling (SSC), this leads us to a theory [493] which has a similar form as QDPT with all CAS roots included. The form of the spin-dependent DCD-CAS(2) effective Hamiltonian is 

<!-- Start of picture text -->
⟨ Φ I SM |H DCD | Φ S J ′M ′ ⟩ =  δSS′ δMM ′ HIJ DCD ,S, corr +  ⟨ Φ I SM |V | Φ S J ′M ′ ⟩ (3.193)<br><!-- End of picture text -->

<!-- Start of picture text -->
H DCD ,S, corr =  C DCD E ( C DCD ) T (3.194)<br><!-- End of picture text -->

In order to construct it, we first need to solve the scalar-relativistic DCD-CAS(2) problem to construct the matrix **H**<sup>DCD</sup><sup>_,S,_corr</sup> from the bias-corrected energies **E** and DCD-CAS(2) CI coefficients **C**<sup>DCD</sup> and then calculate the matrix elements of the operators contributing to _V_ in the basis of CSFs _|_ Φ<sup>_SM_</sup> _I ⟩_ . 

Zero-field-splitting _D_ tensors are extracted using the effective-Hamiltonian technique, i.e. fitting the model Hamiltonian to a des Cloizeaux effective Hamiltonian that is constructed from the relativistic states and energies by projection onto the nonrelativistic multiplet (see Section _Zero-Field Splitting_ and reference [602]). There are limitations to this approach if spin-orbit coupling becomes so strong that the relativistic states cannot uniquely be assigned to a single nonrelativistic spin multiplet. 

Hyperfine _A_ matrices and Zeeman _g_ matrices for individual Kramers doublets consisting of states _|_ Φ _⟩, |_ Φ<sup>¯</sup> _⟩_ are extracted by comparing the spin Hamiltonians 

<!-- Start of picture text -->
H Zeeman =  µB⃗B · g ·⃗S (3.195)<br><!-- End of picture text -->

<!-- Start of picture text -->
H HFC = � I A · A A ·⃗S (3.196)<br>A<br><!-- End of picture text -->

to the matrix representation of the many-electron Zeeman and HFC operators in the basis of the Kramers doublet. This yields [493] 

<!-- Start of picture text -->
gk 1 = 2 ℜ⟨ Φ ¯ |Lk  +  geSk| Φ ⟩<br>gk 2 = 2 ℑ⟨ Φ ¯ |Lk  +  geSk| Φ ⟩ (3.197)<br>gk 3 = 2 ⟨ Φ |Lk  +  geSk| Φ ⟩<br><!-- End of picture text -->

<!-- Start of picture text -->
Ak 1 =  − 2 γAℜ⟨ Φ ¯ |Bk HFC ( ⃗RA ) | Φ ⟩<br>Ak 2 =  − 2 γAℑ⟨ Φ ¯ |Bk HFC ( ⃗RA ) | Φ ⟩ (3.198)<br>Ak 3 =  − 2 γA⟨ Φ |Bk HFC ( ⃗RA ) | Φ ⟩<br><!-- End of picture text -->

where _Bk_<sup>HFC</sup> ( _⃗RA_ ) is the _k_ th component of the magnetic hyperfine-field vector at the position of nucleus _A_ and _γA_ is the gyromagnetic ratio. 

## **3.24.2 Basic Usage** 

The basic usage is very simple: one just needs a %casscf block and the simple input keyword ! DCD-CAS(2). The following example is a calculation on the LiF molecule. It possesses two singlet states that can be qualitatively described as ionic (Li<sup>+</sup> and F<sup>_−_</sup> ) and covalent (neutral Li with electron in 2s orbital and neutral F with hole in 2 _pz_ orbital). At distances close to the equilibrium geometry, the ground state is ionic, while in the dissociation limit the ground state is neutral. Somewhere in between, there is an avoided crossing of the adiabatic potential-energy curves where the character of the two states quickly changes (see Figure Fig. 3.49 for potential-energy curves for this system at the (QD)NEVPT2 level). At the CASSCF level, the neutral state is described better than the ionic state, with the result that the latter is too high in energy and the avoided crossing occurs at a too small interatomic distance. In the region where the avoided crossing actually takes place, the CASSCF states are then purely neutral or purely ionic. DCD-CAS(2) allows for a remixing of the states in the CASCI space under the effect of dynamic correlation, which will lower the ionic state more in energy than the neutral one. The input file is as follows: 

! def2-TZVP DCD-CAS(2) ! MORead %moinp "casorbs.gbw" # guess with active orbitals in place %casscf NEl 2 NOrb 2 Mult 1 NRoots 2 ActOrbs LocOrbs end *XYZ 0 1 Li 0.0 0.0 0.0 F 0.0 0.0 5.5 * 

Since none of the standard guesses (! PAtom, ! PModel, etc.) produces the correct active orbitals (Li 2s and F 2 _pz_ ), we read them from the file casorbs.gbw. We also use the ActOrbs LocOrbs option to preserve the atomic character of the active orbitals and interpret the states in terms of neutral and ionic components more easily. The following is the state composition of LiF at an interatomic distance of 5.5 angstrom at the CASSCF and DCD-CAS(2) levels. 

--------------------------------------------CAS-SCF STATES FOR BLOCK 1 MULT= 1 NROOTS= 2 --------------------------------------------ROOT 0: E= -106.8043590118 Eh 

(continued from previous page) 0.99395 [ 1]: 11 0.00604 [ 2]: 02 ROOT 1: E= -106.7485794535 Eh 1.518 eV 12242.2 cm**-1 0.99396 [ 2]: 02 0.00604 [ 1]: 11 --------------------------------------DCD-CAS(2) STATES --------------------------------------ROOT 0: E= -107.0917611937 Eh 0.60590 [ 2]: 02 0.39410 [ 1]: 11 ROOT 1: E= -107.0837717163 Eh 0.217 eV 1753.5 cm**-1 0.60590 [ 1]: 11 0.39410 [ 2]: 02 

One can clearly see that while the CASSCF states are purely neutral (dominated by CFG 11) or purely ionic (dominated by CFG 02), the DCD-CAS(2) states are mixtures of neutral and ionic contributions. The calculation indicates that the interatomic distance of 5.5 is in the avoided-crossing region. Note that the energies that are printed together with the DCD-CAS(2) state composition are the ones that are obtained from diagonalization of the DCD-CAS(2) dressed Hamiltonian. For excited states, these energies suffer from what we call _ground-state bias_ (see the original paper for a discussion [601]). A perturbative correction has been devised to overcome this problem. Our standard choice is first-order bias correction. The corrected energies are also printed in the output file, and those energies should be used in production use of the DCD-CAS(2) method: 

|------<br>BIAS-<br>======|-----------------<br>CORRECTED (ORDER <br>=================|-------------<br> 1) STATE AND <br>=============|---------------------<br> TRANSITION ENERGIES<br>=====================|
|---|---|---|---|
|ROOT<br>======|Energy/a.u.<br>=================|DE/a.u.<br>=============|DE/eV<br>DE/cm**-1<br>=====================|
|0:|-107.093214435|0.000000|0.000<br>0.0|
|1:|-107.084988306|0.008226|0.224<br>1805.4|

### ⚠ **Warning** 

Note that the computational cost of a DCD-CAS(2) calculation scales as roughly the 3rd power of the size of the CASCI space. This makes calculations with active spaces containing more than a few hundred CSFs very expensive! 

## **3.24.3 Keywords** 

The following keywords can be used in conjunction with the DCD-CAS(2) method: 

Table 3.74: Simple input keywords relevant to DCD-CAS(2) calculations. 

|Keyword|Description|
|---|---|
|DCD-CAS(2)|Enable the DCD-CAS(2) method<br>i|
|MORead|Read orbitals from aprevious GBW file|

Table 3.75: %casscf block keywords relevant to DCD-CAS(2) calculations. 

|Keyword|Option|Suboption|Description|
|---|---|---|---|
|DCDCAS|true||Do a DCD-CAS(2) calculation|
|DiffDed|true||Use difference-dedicated DCD-CAS(2) for the ij_→_ab<br>class|
|CorrOrder|1||Maximum order for the perturbative bias correction<br>(lower orders come for free)|
|DCD_RITrafo|false||Use RI approximation for electron-repulsion integrals|
|DCD_SOC|false||Relativistic DCD-CAS(2) with spin-orbit coupling|
|DCD_SSC|false||Relativistic DCD-CAS(2) with direct electronic spin-spin<br>coupling. Note that the calculation of SSC requires the<br>definition of an auxiliary basis set, since it is only imple-<br>mented in conjunction with RI integrals.|
|DCD_DoMagField|0||Number of user-specified finite magnetic fields<br>f|
|DCD_MagneticFields[0]|10000, 0, 0||IfDCD_DoMagFieldis set to a number different<br>than 0, add magnetic fields as a matrix of xyz<br>coordinates (in Gauss). More can be added as<br>DCD_MagneticFields[1]etc.|
|DCD_DTensor|false||Calculate an effective-Hamiltonian D-tensor|
|DCD_NMultD|1||Number of nonrelativistic multiplets for which the D-<br>tensor is calculated|
|DCD_GMatrix|false||Calculate an effective Kramers-pair Zeeman g-matrix|
|DCD_AMatrix|false||Calculate an effective Kramers-pair hyperfine A-matrix|
|DCD_KramersPairs|1||Number of Kramers pairs for which g and/or A is calcu-<br>lated|
|DCD_Magnetization|false||Calculate the magnetization of the molecule in<br>an external magnetic field.<br>Values for magnetic<br>flux density and temperature to be used can be<br>specified via the keywords MAGTemperatureMIN,<br>MAGTemperatureMAX,MAGTemperatureNPoints,<br>MAGFieldMIN, MAGFieldMAX, MAGNPoints of the<br>rel sub-block of the %casscf block (see Section<br>_Magnetization and Magnetic Susceptibility_).|
|DCD_CASCIMode|false||Run the relativistic calculation in CASCI mode, i.e. with-<br>out the dynamic-correlation dressing|
|DCD_NatOrbs|false||Calculate natural orbitals for each state and write them to<br>disk|
|DCD_Populations|false||Perform population analysis on the DCD-CAS(2) states|
|DCD_EDIAG[0]|-2220.920028||Works analogously to the keyword EDiag in the soc<br>sub-block of the %mrci block (see Section _Zero-Field_<br>_Splitting_) when running the DCD-CAS(2) code in CASCI<br>mode. Energies should be entered in atomic units. More<br>can be added byDCD_EDIAG[1]etc.|


