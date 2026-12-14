# **5.30 Magnetic Properties Through Quasi Degenerate Perturbation Theory** 

## **5.30.1 Quasi Degenerate Perturbation Theory (QDPT) in a nutshell** 

Quasi Degenerate Perturbation Theory offers a versatile and accurate approach to to a number of magnetic properties for basically every wavefunction-based excited state method. 

In a nutshell, at the non-relativistic limit for every excited state single- or multi-reference wavefunction-based method, bearing a CASSCF, MRCI, or a ROCIS type of zeroth order wavefunction, one can set up an excitation problem that is a combination of the zeroth order wavefunction and excited spin-adapted configuration state functions (CSFs) . ��Φ _SSµ_ � 

That takes the form: 

<!-- Start of picture text -->
��Ψ ISS � = � µ Cµl ��Φ SSµ � (5.201)<br><!-- End of picture text -->

Here, the upper indices _SS_ stand for a wavefunction of the spin quantum number _S_ and spin projection _MS_ = _S_ . Since the BO Hamiltonian does not contain any complex-valued operator, the solutions ��Ψ _ISS_ � may be chosen to be real-valued. Obtaining a solution to the above eigenvalue problem provides the coefficients with which the CSFs enter into the chosen wavefunction, as well as the eigenstates of the spin-free operator. These eigenstates may be used to expand towards the respective relativistic eigenstates by setting up the relevant quasi-degenerate eigenvalue problem. In fact, the spin-orbit coupling (SOC) and spin-spin coupling (SSC) effects along with the Zeeman interaction can be included by means of the quasi-degenerate perturbation theory (QDPT). In this approach, the SOC, SSC, and Zeeman operators are calculated in the basis of pre-selected solutions of the BO Hamiltonian �Ψ<sup>_SM_</sup> _I_ �. 

<!-- Start of picture text -->
Ψ SM I J =  δIJ δSS′ δMM ′ EI ( S ) + Ψ SM I J<br>� ��� H ˆBO + H ˆSOC + H ˆSSC + H ˆZ��� Ψ S′M ′ � � ��� H ˆSOC + H ˆSSC + H ˆZ��� Ψ S′M ′ �<br>(5.202)<br><!-- End of picture text -->

Diagonalization of this matrix yields the energy levels and eigenvectors of the coupled states. These eigenvectors in fact represent linear combinations of the solutions of _H_<sup>ˆ</sup> BO with complex coefficients. 

The effective one-electron SOC operator in second quantized form can be written as [801]: 

<!-- Start of picture text -->
H ˆSOMF = 1 2 � zpq − a ˆ ↑ p ˆ bq +  z pq + ˆ b↑ p a ˆ q +  z pq 0 � a ˆ ↑ p a ˆ q − ˆ b↑ p ˆ bq � (5.203)<br>pq<br><!-- End of picture text -->

Here, ˆ _a_<sup>_↑_</sup> _p_<sup>and ˆ</sup><sup>_b↑_</sup> _p_<sup>stand for creation of</sup><sup>_α_and</sup><sup>_β_electrons, respectively; ˆ</sup><sup>_ap_and ˆ</sup><sup>_bp_represent the corresponding annihi-</sup> lation operators. The matrix elements _zpq_<sup>_−_=</sup><sup>_z_</sup> _pq_<sup>_x−iz_</sup> _pq_<sup>_y_,</sup><sup>_z_</sup> _pq_<sup>+=</sup><sup>_z_</sup> _pq_<sup>_x_+</sup><sup>_iz_</sup> _pq_<sup>_y_, and</sup><sup>_z_</sup> _pq_<sup>0=</sup><sup>_z_</sup> _pq_<sup>_z_(upper</sup><sup>_x_,</sup><sup>_y_,</sup><sup>_z_indices</sup> denote the Cartesian components) are constructed from the matrix elements described in section _Zero-Field Splitting_ . 

In this concept, the SOC Hamiltonian reads: 

<!-- Start of picture text -->
S ′ 1 S<br>�Ψ SM I ��� H ˆSOC��� Ψ JS′M ′ � = m =0� ,± 1 ( − 1) � M ′ m ���� M � � �Ψ SS I ||H − SOC �� m || Ψ SS J � � (5.204)<br>YII SS′ ′ ( m )<br><!-- End of picture text -->

1 _S_ where _m_ represents the standard vector operator components. is a Clebsch–Gordon coefficient that _M_<sup>_′_</sup> _m M_ � _S′_ ���� � has a single numerical value that is tabulated. It satisfies certain selection rules and contains all of the M-dependence of the SOC matrix elements. The quantity _YII_<sup>_SS′′_(</sup><sup>_m_) is a reduced matrix element.It only depends on the standard</sup> components of the two states involved. There are only three cases of non-zero _YII_<sup>_SS′′_(</sup><sup>_m_), which arise from state pairs</sup> that either have the same total spin or differ by one unit.[737] 

The SSC Hamiltonian reads: 

<!-- Start of picture text -->
H ˆSSC =  − 3 g e 2 8 α 2 � � ( −r 1 5 ) m [ r ij ×  r ij ] (2) −m [ S  ( i )  ×  S  ( j )] (2) (5.205)<br>i̸ = j m =0 ,± 1 ,± 2 ij m<br><!-- End of picture text -->

For matrix elements between states of the same multiplicity, it can be simplified to 

<!-- Start of picture text -->
aSM = √ ( S +1)(2 S +3)<br>� ��� H ˆSSC��� a′SM ′ � √ S (2 S− 1)<br>(5.206)<br>2 S<br>× � m ( − 1) m � MS′ ′ m ���� M �� pqrs D pqrs ( −m ) � aSS �� Q 0 pqrs �� a′SS �<br><!-- End of picture text -->

Here, 

<!-- Start of picture text -->
1<br>Q (0) pqrs = Epqδsr − Sps z S rq z + 1 � Spq z S rs z − EpqErs (5.207)<br>4 √ 6 � 2 � �<br><!-- End of picture text -->

represents the two-electron quintet density. The operators _Epq_ = _a_ ˆ<sup>_↑_</sup> _p_<sup>_a_ˆ</sup><sup>_q_+ ˆ</sup><sup>_b↑_</sup> _p_<sup>ˆ</sup><sup>_bq_and</sup><sup>_S_</sup> _pq_<sup>_z_=</sup><sup>_a_ˆ</sup><sup>_↑_</sup> _p_<sup>_a_ˆ</sup><sup>_q−_ˆ</sup><sup>_b↑_</sup> _p_<sup>ˆ</sup><sup>_bq_symbolize</sup> the one-electron density operator and the spin density operator, respectively. The spatial part 

<!-- Start of picture text -->
1<br>Dpqrs (0) = √ 6 �� φp  ( r 1)  φr  ( r 2) 3 r 1 zr 2 r z 12 5 − r 1 r 2 φq  ( r 1)  φs  ( r 2)  d r 1 d r 2 (5.208)<br><!-- End of picture text -->

denotes the two-electron field gradient integrals. These two-electron integrals can be evaluated using the RI approximation. 

Finally, the Zeeman Hamiltonian is included in the form of: 

<!-- Start of picture text -->
H ˆZ =  µB � ^L  +  ge ^S � B (5.209)<br><!-- End of picture text -->

with **L**<sup>**^**</sup> representing the total orbital momentum operator, and **S**<sup>**^**</sup> being the total spin operator. 

In this concept, the solution of a selected relativistic Hamiltonian provides access to numerous magnetic properties, namely EPR properties ( _EPRNMR - keywords for magnetic properties_ ) and magnetization and susceptibility properties ( _Magnetization and Magnetic Susceptibility_ ). Additionally, monitoring the impact of an external magnetic field to the relativistic eigenstates and eigenvectors ( _Addition of Magnetic Fields_ ) becomes straightforward. 

Collectively within the QDPT framework, the following magnetic properties become available: 

- Common QDPT magnetic properties 

- (1) g-Tensor/Matrix 

- (2) D-Tensor/Matrix (Zero Field Splitting, ZFS) 

- (3) A-Tensor/Matrix (Hyperfine, HFC) 

- (4) Electric Field Gradient 

- (5) Magnetization 

- (6) Susceptibility 

- (7) Inclusion of Magnetic Fields 

- Special treatments also include 

(8) g-Tensor/Matrix and A-Tensor/Matrix using the 2nd-order sum-over-states approximation 

(9) _Magnetic Relaxation_ functionality 

## **5.30.2 Magnetic Properties Through the Effective Hamiltonian** 

Since both the energies and the wavefunction of the low-lying spin-orbit states are available, the effective Hamiltonian theory can be used to extract EPR parameters such as the full g-, Zero Field Splitting (ZFS) and hyperfine A-tensors. 

Provided that the ground state is non-degenerate. By applying this Hamiltonian on the basis of the model space, i.e. the _|S, MS⟩_ components of the ground state, the interaction matrix is constructed. 

The construction of effective Hamiltonian relies on the information contained in both the energies and the wavefunctions of the low-lying spin-orbit states. Following des Cloizeaux formalism, the effective Hamiltonian reproduces the energy levels of the “exact” Hamiltonian _Ek_ and the wavefunctions of the low-lying states projected onto the model space Ψ<sup>˜</sup> : 

_H_ ˆeff _|_ ˜Ψ _k⟩_ = _Ek|_ ˜Ψ _k⟩_ 

These projected vectors are then symmetrically orthonormalized resulting in an Hermitian effective Hamiltonian, which can be written as: 

<!-- Start of picture text -->
H ˆeff | ˜Ψ ⟩ = � |S − 2 1 ˜Ψ k⟩Ek⟨S − 1 2 ˜Ψ k|<br>k<br><!-- End of picture text -->

The effective interaction matrix obtained by expanding this Hamiltonian into the basis of determinants belonging to the model space, is then compared to the matrix resulted from expanding the model Hamiltonian. Based on a singular value decomposition procedure, all 9 elements of the g-, A- and/or ZFS-tensors may be extracted. 

## **5.30.3 QDPT Keywords** 

Starting from ORCA 6.0, the calculation of the magnetic properties through the Quasi Degenerate Perturbation Theory (QDPT) in all available correlation-type modules is unified and simplified. Following the general architecture design of ORCA 6.0, the computation of all the involved magnetic properties are centrally performed by a driver data structure called the QDPT Driver. The Driver takes into account all of the specific variables that are populated by the involved module and proceeds accordingly to calculate and represent the requested property in a uniform fashion. This presently involves the casscf, mrci, rocis, and lft modules 

In this way, 

- 1) the analysis of results from the user’s perspective is simplified 

- 2) cross-module correlation and comparisons are easily accessible 

The general keywords that activate the generation of QDPT properties are: 

%METHOD (CASSCF, RASCI, MRCI, ROCIS, LFT, AUTOCI) REL # the name of the relativistic block DoSOC true # include the SOC contribution DoSSC true # include the SSC contribution END END 

Starting from ORCA 6.1, the relativistic bock has a common structure across the methods that are connected to the QDPT driver. Hence, rel is the default block name for all connected methods. In the case of the %mrci block, soc is an alternative name to maintain for this release consistency with the old input relativistic blocks. The soc block name will be deprecated in the next release, so one is recommended to use the rel block name for requesting QDPT properties. 

The QDPT keywords are: 

%METHOD (CASSCF, RASCI, MRCI, ROCIS, LFT, AUTOCI) REL #------------------------------------------------------# SOC/SSC #------------------------------------------------------DoSOC true DoSSC true 

PrintLevel 4 #======================================================= # MAGNETIC PROPERIES #======================================================= #------------------------------------------------------#Do Magnetization Magntization/Susceptibily Properties #------------------------------------------------------DoMagnetization true DoSusceptibility true #------------------------------------------------------LebedevPrec 5 # Precision of the grid for different field nPointsFStep 5 # number of steps for numerical differentiation MAGFieldStep 100.0 # Size of field step for numerical differentiation MAGTemperatureMIN 4.0 # minimum temperature (K) for magnetization MAGTemperatureMAX 4.0 # maximum temperature (K) for magnetization MAGTemperatureNPoints 1 # number of temperature points for magnetization MAGFieldMIN 0.0 # minimum field (Gauss) for magnetization MAGFieldMAX 70000.0 # maximum field (Gauss) for magnetization MAGNpoints 15 # number of field points for magnetization SUSTempMIN 1.0 # minimum temperature (K) for susceptibility SUSTempMAX 300.0 # maximum temperature (K) for susceptibility SUSNPoints 300 # number of temperature points for susceptibility SUSStatFieldMIN 0.0 # minimum static field (Gauss) for susceptibility SUSStatFieldMAX 0.0 # maximum static field (Gauss) for susceptibility SUSStatFieldNPoints 1 # number of static fields for susceptibility #------------------------------------------------------# Magnetic Field Magnetic Filed Perturbation (Zeeman Effect) #------------------------------------------------------DoMagneticField true Temperature 10, 50, 300 B 10000, 20000, 30000 #------------------------------------------------------# EPR g-Tensor/Matrix #------------------------------------------------------DoGTensor true NDoubGtensor 2 #------------------------------------------------------# EPR D-Tensor/Matrix (Zero Field Splitting, ZFS) #------------------------------------------------------DoDTensor true #------------------------------------------------------# EPR A-Tensor/Matrix (Hyperfine, HFC) # => Presently only in CASSCF and LFT #------------------------------------------------------DoAMatrix true AMatrixNuc 0,1 #------------------------------------------------------# 2nd-order SUM OVER STATES (g-, A-Tensors/Matrices) # => Presently only in CASSCF and MRCI #------------------------------------------------------DoSOS True #------------------------------------------------------# ZFS from an excited state multiplet 

<!-- Start of picture text -->
(continued from previous page)<br>#-------------------------------------------------------<br>IStates 4,5,6<br>#-------------------------------------------------------<br># Magnetic Relaxation<br># => Presently only in CASSCF and MRCI<br>#-------------------------------------------------------<br>DoMagrelax True<br>projectHSOC True # Project QDPT ground multiplet (always true)<br>projectedstates Number # Multiplicity of the ground multipler<br>#=======================================================<br># OPTICAL/X-RAY SPECTROSCOPIES<br>#=======================================================<br>#-------------------------------------------------------<br># (X)MCD (X-ray) Magnetic Circular Dichroism Spectroscopy<br>#-------------------------------------------------------<br>DoMCD True<br>#-------------------------------------------------------<br># XESSOC X-ray Emission Spectroscopy<br>#-------------------------------------------------------<br>DoXESSOC True<br>#-------------------------------------------------------<br># RIXSSOC X-ray Resonance Inelastic Scattering Spectroscopy<br>#-------------------------------------------------------<br>DoRIXSSOC True<br>DoElastic True<br>END<br>END<br><!-- End of picture text -->

## **5.30.4 Magnetic Properties with Fully Internally Contracted Multireference Methods (AUTOCI)** 

Starting from ORCA 7.0, the fully internally contracted (FIC) multireference correlation methods available within the AUTOCI framework are connected to the common QDPT driver. 

This extension enables the computation of relativistic electronic states and magnetic properties using higher-order treatments of dynamical electron correlation, including the following methods: 

- FIC-NEVPT2 

- FIC-NEVPT3 

- FIC-NEVPT4(SD) 

- FIC-MRCI 

Within this framework, the correlated spin-free electronic states provide the basis for the construction of the QDPT Hamiltonian, including spin-orbit coupling (SOC), spin-spin coupling (SSC), and the interaction with an external magnetic field (Zeeman interaction): 

<!-- Start of picture text -->
HIJ QDPT =  EI FIC δIJ +  ⟨ Ψ I |H ˆ SOC + H ˆ SSC + H ˆ Zeeman | Ψ J ⟩.<br><!-- End of picture text -->

Here, _EI_<sup>FIC</sup> denotes the energy of the corresponding spin-free state obtained with the selected AUTOCI correlation method. The relativistic interaction matrix elements are constructed using the electronic state and transition density information supplied to the QDPT driver. 

The diagonalization of the resulting QDPT Hamiltonian provides access to the relativistic eigenvalues and eigenvectors, from which the requested magnetic and spectroscopic properties are evaluated. 

Of particular interest is the possibility of investigating the effect of higher-order dynamical correlation on magnetic properties, such as: 

- Electronic g-tensors and g-matrices. 

- Zero-field splitting (ZFS) D-tensors. 

- Magnetization. 

- Magnetic susceptibility. 

- Zeeman splitting in external magnetic fields. 

- Magnetic circular dichroism (MCD). 

Higher-order dynamical correlation can substantially modify the relative energies of the electronic states involved in spin-orbit coupling. Consequently, methods such as FIC-NEVPT3 and FIC-NEVPT4(SD) can provide significant corrections to magnetic properties, even when the underlying CASSCF active space is already converged. 

The magnetic properties are requested through the rel block within the %autoci input block, following the same input conventions as the other electronic structure methods connected to the QDPT driver. 

### **Input Example: FIC-NEVPT4(SD) g-Tensor and Zero-Field Splitting** 

As a simple example, let us consider the oxygen molecule and compute its magnetic properties using a state-averaged CASSCF(8,6) reference followed by FIC-NEVPT4(SD). 

Ten triplet and ten singlet electronic states are included in the calculation. Both spin-orbit and spin-spin coupling contributions are requested, together with the electronic g-tensor and the zero-field splitting D-tensor. 

! X2C X2C-SVPall AutoAux TightSCF %pal nprocs 4 end %maxcore 4000 _# State-averaged CASSCF reference_ %casscf nel 8 norb 6 mult 3,1 nroots 10,10 end _# Fully internally contracted fourth-order NEVPT_ %autoci CIType FIC-NEVPT4(SD) # QDPT magnetic properties rel DoSOC true DoSSC true DoGTensor true DoDTensor true PrintLevel 4 end end *xyz 0 3 O 0.000000 0.000000 0.000000 O 0.000000 0.000000 1.210000 * 

The active-space definition, spin multiplicities and number of roots are inherited from the %casscf block unless explicitly specified within the %autoci block. 

Note that the magnetic properties are requested within the rel subblock of %autoci rather than %casscf, since the QDPT analysis is to be performed using the selected AUTOCI correlation treatment. 

In this example, the following calculations are performed: 

1. State-averaged CASSCF orbital optimization. 

2. FIC-NEVPT4(SD) correlation treatment of the selected electronic states. 

3. Construction and diagonalization of the SOC Hamiltonian. 

4. Evaluation of the SOC contributions to the magnetic properties. 

5. Inclusion of the spin-spin coupling contributions. 

6. Evaluation of the combined SOC and SSC magnetic properties. 

The same input can be used to investigate the dependence of the magnetic properties on the level of dynamical correlation by replacing 

CIType FIC-NEVPT4(SD) 

with, for example, 

CIType FIC-NEVPT2 

or 

CIType FIC-NEVPT3 

Alternatively, a fully internally contracted configuration interaction treatment can be requested using 

CIType FIC-MRCI 

This allows for a systematic investigation of the convergence of excitation energies and magnetic properties with respect to the active space and the level of dynamical electron correlation. 

### **Magnetization and Magnetic Susceptibility with AUTOCI** 

As in the other modules connected to the QDPT driver, magnetization and magnetic susceptibility can be requested by extending the rel block of the AUTOCI input as follows: 

%autoci CIType FIC-NEVPT4(SD) rel DoSOC true DoSSC true # EPR properties DoGTensor true DoDTensor true # Magnetization DoMagnetization true LebedevPrec 5 nPointsFStep 5 MAGFieldStep 100.0 MAGTemperatureMIN 4.0 MAGTemperatureMAX 4.0 MAGTemperatureNPoints 1 

MAGFieldMIN 0.0 MAGFieldMAX 70000.0 MAGNPoints 15 # Magnetic susceptibility DoSusceptibility true SUSTempMIN 1.0 SUSTempMAX 300.0 SUSNPoints 300 SUSStatFieldMIN 0.0 SUSStatFieldMAX 0.0 SUSStatFieldNPoints 1 PrintLevel 4 end end 

The organization of the magnetic properties calculation and the corresponding output follow the common QDPT conventions described in the following section. 

NOTE: As for all QDPT calculations, particular attention should be paid to the selection of the active space, the spin multiplicities and the number of electronic states included in the state-interaction procedure. Convergence of the spin-free electronic energies alone does not necessarily guarantee convergence of the magnetic properties. 

The AUTOCI interface to the QDPT driver is not restricted to complete active-space reference wave functions. RAS, ORMAS and individually selected reference configurations can also be employed, allowing the relativistic treatment of specifically selected electronic excitation manifolds. 

For further details on the definition of incomplete active spaces and their combination with optical and magnetic properties, we refer to _Incomplete Active Spaces and Spectroscopic Properties_ . 

## **5.30.5 Organization of QDPT Magnetic Properties Computation** 

The organization of the QDPT magnetic properties calculation is common to all electronic structure methods connected to the QDPT driver, including CASSCF, NEVPT2, RASCI, MRCI, ROCIS, LFT and the fully internally contracted multireference correlation methods available within AUTOCI. 

In a first step, the spin-orbit coupling contributions are evaluated and the QDPT Hamiltonian is constructed using the spin-free electronic energies and the corresponding relativistic interaction matrix elements provided by the selected electronic structure method. 

For the AUTOCI methods, the diagonal energies correspond to the selected fully internally contracted multireference correlation treatment, such as FIC-NEVPT2, FIC-NEVPT3, FIC-NEVPT4(SD) or FIC-MRCI. 

The subsequent diagonalization, analysis of relativistic eigenstates, and calculation of magnetic and spectroscopic properties follow the same general procedure across all connected methods. 

---------------------------------QDPT WITH CASSCF/NEVPT2/MRCI/LFT... DIAGONAL ENERGIES ---------------------------------- 

************************************* COMPUTING QDPT HAMILTONIAN ************************************* 

Initially, the SOC part to the splitting is calculated. Firstly, the diagonal (with respect to the spin) matrix element type of 

_⟨_ Ψ _I |_<sup>�</sup> **z**<sup>_x_</sup> _pq_<sup>_S_</sup> _pq_<sup>_z|_Ψ</sup><sup>_J⟩_,</sup><sup>_⟨_Ψ</sup><sup>_I|_�</sup> **z**<sup>_y_</sup> _pq_<sup>_S_</sup> _pq_<sup>_z|_Ψ</sup><sup>_J⟩_,</sup><sup>_⟨_Ψ</sup><sup>_I|_�</sup> **z**<sup>_z_</sup> _pq_<sup>_S_</sup> _pq_<sup>_z|_Ψ</sup><sup>_J⟩_</sup> _pq pq pq_ 

are evaluated between states of the same multiplicity and 

<!-- Start of picture text -->
⟨ Ψ I | � z x pq S pq + | Ψ J ⟩ ,  ⟨ Ψ I |  � z y pq S pq + | Ψ J ⟩ ,  ⟨ Ψ I |  � z z pq S pq + | Ψ J ⟩<br>pq pq pq<br><!-- End of picture text -->

between states of different multiplicities. 

Requesting PrintLevel > 3 prints this table: 

|---<br>---|-------<br>-------<br>|-----<br>-----<br>|-------<br>-------|------------<br>CALCULATED <br>------------|-----<br> REDU<br>-----|------------<br>CED SOC MATR<br>------------<br>|------------<br>IX ELEMENTS<br>------------<br>|-------------<br>-------------<br>|
|---|---|---|---|---|---|---|---|---|
||Bl|ock||Root||<I|Lx S |J|> <I|Ly S |J|> <I|Lz S |J>|
|I(<br>---|Mult)<br>-------|J(<br>-----|Mult)<br>-------|I<br>------------|J<br>-----|cm-1<br>------------|cm-1<br>------------|cm-1<br>-------------|
|0(|3)|0(|3)|0|0|0.00|-0.00|-0.00|
|0(|3)|0(|3)|1|0|-0.00|-0.00|0.00|
|0(|3)|0(|3)|1|1|0.00|-0.00|-0.00|
|0(|3)|0(|3)|2|0|0.00|-0.00|-0.00|
|0( <br>...|3)|0(|3)|2|1|-199.78|174.81|-142.34|
|0(|3)|1(|1)|0|1|-0.67|0.59|-0.48|
|0(|3)|1(|1)|0|2|-157.31|137.65|-112.09|
|0(|3)|1(|1)|0|3|-0.00|-0.00|-0.00|
|0(|3)|1(|1)|0|4|-79.51|-33.73|70.17|
|0( <br>...|3)|1(|1)|0|5|24.77|84.05|68.46|

************************************* Doing QDPT with ONLY SOC! ************************************* 

Next, the non-zero SOC Matrix Elements will be printed 

|-------<br>NONZERO<br>-------|---<br> SO<br>---|-----<br>C MAT<br>-----<br>Bra|-------------<br>RIX ELEMENTS <br>-------------|-------<br> (cm**-1<br>-------|-<br>)<br>-<br>K|et|||||
|---|---|---|---|---|---|---|---|---|---|---|
|<Block <br>-------|Roo<br>---|t S<br>-----|Ms<br>| HSOC |<br>-------------|Block <br>-------|Roo<br>---|t S<br>-----|Ms><br>------|=<br>---|Real-part<br>-------------|Imaginary part<br>-----------------|
|0|2|1.0|1.0|0|1|1.0|1.0||0.000|-71.172|
|0|3|1.0|1.0|0|2|1.0|1.0||0.000|1.542|
|0|4|1.0|1.0|0|0|1.0|1.0||0.000|50.048|
|0|5|1.0|1.0|0|0|1.0|1.0||0.000|-48.827|
|0|5|1.0|1.0|0|4|1.0|1.0||0.000|-40.119|
|0|6|1.0|1.0|0|1|1.0|1.0||0.000|-0.197|
|0|6|1.0|1.0|0|3|1.0|1.0||0.000|8.724|
|0|7|1.0|1.0|0|1|1.0|1.0||0.000|-2.695|
|...|||||||||||
|1|0|0.0|0.0|0|4|1.0|1.0||16.671|-39.318|
|1|0|0.0|0.0|0|5|1.0|1.0||-41.569|12.256|
|1|0|0.0|0.0|0|4|1.0|0.0||-0.000|-49.087|
|1|0|0.0|0.0|0|5|1.0|0.0||-0.000|-47.869|
|1|0|0.0|0.0|0|4|1.0|-1.0||16.671|39.318|
|1|0|0.0|0.0|0|5|1.0|-1.0||-41.569|-12.256|
|1|1|0.0|0.0|0|0|1.0|1.0||0.294|0.336<br>(continues on next page)|

|1<br>1<br>0.0<br>0.0<br>0<br>4<br>1.0<br>1.0<br>/<br>...|41.742|-12.307|
|---|---|---|

### followed by the printing of the SOC Hamiltonian 

Note: In the following the full <I|HBO+SOC|J> are printed in the CI Basis. I,J are compound indices for |Block/Mult, Ms, Root>, where the states are ordered first by MultBlock, then Ms and finally Root. ----------------SOC MATRIX (A.U.) 

Finally, the relativistically corrected eigenvalues and eigenvectors are printed 

|Lowest|eigen|value of the|SOC matrix:|-149.86223277 Eh|
|---|---|---|---|---|
|Energy|stabi|lization:|-2.54512 cm-1||
|Eigenv|alues:|cm-1|eV|Boltzmann populations at T =<br>300.000 K|
|0:||0.00|0.0000|3.36e-01|
|1:||2.37|0.0003|3.32e-01|
|2:||2.37|0.0003|3.32e-01|
|3:||7757.65|0.9618|2.33e-17|
|4:||7757.66|0.9618|2.33e-17|
|5:||11913.81|1.4771|5.15e-26|

The threshold for printing is 0.0100 Eigenvectors: 

|||Weight|Real|Image|: Block|Root|Spin|Ms|
|---|---|---|---|---|---|---|---|---|
|STATE|0:|0.0000|||||||
|||0.388265|0.410320|-0.468937|:<br>0|0|1|1|
|||0.223270|-0.000000|0.472514|:<br>0|0|1|0|
|||0.388265|0.410320|0.468937|:<br>0|0|1|-1|
|STATE|1:|2.3703|||||||
|||0.310686|0.534586|0.157809|:<br>0|0|1|1|
|||0.378606|0.000017|-0.615309|:<br>0|0|1|0|
|||0.310706|0.534623|-0.157747|:<br>0|0|1|-1|
|STATE|2:|2.3703|||||||
|||0.300970|-0.214003|-0.505146|:<br>0|0|1|1|
|||0.398078|-0.000007|-0.630934|:<br>0|0|1|0|
|||0.300949|-0.214019|0.505119|:<br>0|0|1|-1|

Now, all relevant QDPT properties are calculated and printed: 

************************************* COMPUTING QDPT PROPERTIES ************************************* 

### (1) For g-Tensor/Matrix 

---------------------------------------------ELECTRONIC G-MATRIX FROM EFFECTIVE HAMILTONIAN 

(2) For ZFS (D-Tensor/Matrix) on the basis of the 2nd-order and Effective Hamiltonian approximations 

-------------------------------------------ZERO-FIELD SPLITTING 

2ND ORDER SOC CONTRIBUTION --------------------------------------------------------------------------------------------------ZERO-FIELD SPLITTING EFFECTIVE HAMILTONIAN SOC CONTRIBUTION -------------------------------------------------------- 

### (3) For HFC (A-Tensor/Matrix) 

------------------------QDPT HFC A-MATRICES ------------------------- 

In the CASSCF and LFT modules, one may request the A-Matrix using, for example: 

AMatrix true AMatrixNuc 0, 2 

If requested, one can specify isotopes for the calculations 

AMatrix true AMatrixNuc 0, 2, 3 _# e.g. for Nuclei 0, this requires partially or fully populating the # following quantities:_ AMATRIXP[0]=125.6 #the P-value for the hyperfine ge*gN*beta*betaN AMATRIXQ[0]=3.87 #the quadrupole value (in barn) AMATRIXIP[0]=2.5 #spin of the isotope for the A-tensor AMATRIXIQ[0]=0.0 #spin of the isotope of the Q-tensor AMATRIXTP[0]=237 #AMatrixISTPP[0] AMATRIXTQ[0]=0 #AMatrixISTPQ[0] _# It follows that for Nuclei 2, one does_ AMATRIXTP[1]=36 ... _# and so on._ 

### (4) For Electric Field Gradient Tensor 

--------------------------------------EFG TENSOR 

### (5) & (6) For Magnetization/Susceptibility 

SOC CORRECTED MAGNETIZATION AND/OR SUSCEPTIBILITY ------------------------------------------------- 

### (7) For External Magnetic Fields Contributions 

_�→_ ------------SOC TRANSITION MAGNETIC DIPOLE CONTRIBUTIONS IN EXTERNAL MAGNETIC FIELD Magnetic field Bx = 1.00 Gauss By = 0.00 Gauss Bz = 0.00 Gauss --------------------------------------------------------------------------------------------- _�→_ ------------States Energy Energy Osh.Str M2 MX MY ␣ _�→_ MZ (cm-1) (eV) (au) (au**2) (au) (au) ␣ (continues on next page) 

<!-- Start of picture text -->
�→ (au)<br>---------------------------------------------------------------------------------------------<br>�→ -------------<br>0 0 0.00 0.0000 0.00000000 0.00000145 0.00090159 0.00061858 ␣<br>�→ 0.00050413<br>0 1 20.20 0.0025 0.00000000 0.00000126 0.00042808 0.00067630 ␣<br>�→ 0.00078545<br>1 1 0.00 0.0000 0.00000000 0.00000000 0.00003430 0.00002347 ␣<br>�→ 0.00001909<br>---------------------------------------------------------------------------------------------<br>�→ -------------<br><!-- End of picture text -->

Following this, all relativistically corrected optical spectra are printed under the same correction scheme (as Discussed in _One Photon Spectroscopy_ ). 

<!-- Start of picture text -->
---------------------------------------------------------------------------------------------<br>�→ -----------<br>SOC CORRECTED ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS<br>---------------------------------------------------------------------------------------------<br>�→ -----------<br>Transition Energy Energy Wavelength fosc(D2) D2 |DX| |DY|␣<br>�→ |DZ|<br>(eV) (cm-1) (nm) (*population) (au**2) (au) (au)␣<br>�→ (au)<br>---------------------------------------------------------------------------------------------<br>�→ -----------<br>...<br><!-- End of picture text -->

(8) Sum-over-states g- and A-tensors/matrices (for now, available only in CASSCF and MRCI) get printed in much the same way as those of the Effective Hamiltonian. The main difference here is the designator: 

--------------------------------------------------------------------------SUM OVER STATES CALCULATION OF THE SPIN HAMILTONIAN (for g and HFC tensors) 

The matrix elements that are used in the summation are printed after 

----------------------MATRIX ELEMENT PRINTING ----------------------- 

The g-tensor additionally prints out the contribution of each state to the g(OZ/SOC) term. 

------------------------------BREAKDOWN OF g(OZ/SOC) BY STATE ------------------------------STATE g1 g2 g3 -------------------------------------------------------------------- 

Note that for CASSCF, _CASSCF Linear Response Properties_ without the orbital response is equivalent to the sumover-states when including all states. As such, the main draw of the sum-over-states is this state-by-state breakdown. 

If the SSC is requested, Spin-Spin Coupling contributions will be generated in a second step and will be added to the SOC Hamiltonian to generate SOC+SSC contributions 

------------------------------------------Calculating Spin-Spin Coupling Integrals ------------------------------------------- 

The program will then undergo the exact same analysis as above, printing the SOC+SSC analysis. 

*********************************************************** * DOING EVERYTHING A SECOND TIME: THIS TIME INCLUDING SSC * *********************************************************** ************************************* COMPUTING QDPT HAMILTONIAN ************************************* ************************************* Doing QDPT with SOC AND SSC! ************************************* -----------------------------------NONZERO SOC and SSC MATRIX ELEMENTS (cm**-1) 

|<Block <br>------|Ro<br>---|Bra<br>ot S<br>-----|Ms<br>------|| HSOC + HSSC <br>--------------|Ket<br>|<br>Blo<br>------|ck <br>---|Root<br>-----|S<br>-----|Ms> <br>----|=<br>Real-part<br>--------------|Imaginary part<br>---------------|
|---|---|---|---|---|---|---|---|---|---|---|---|
|0|2|1.0|1.0||0|1|1.0|1.0||-0.000|-71.172|
|0|3|1.0|1.0||0|1|1.0|1.0||-0.001|0.000|
|0|3|1.0|1.0||0|2|1.0|1.0||0.020|1.542|
|0|4|1.0|1.0||0|0|1.0|1.0||-0.222|50.048|
|0|5|1.0|1.0||0|0|1.0|1.0||-0.228|-48.827|
|0|5|1.0|1.0||0|4|1.0|1.0||0.332|-40.119|
|0|6|1.0|1.0||0|1|1.0|1.0||-0.030|-0.197|

This is done for both the magnetic properties, e.g. the ZFS, 

-------------------------------------------------------ZERO-FIELD SPLITTING EFFECTIVE HAMILTONIAN SOC and SSC CONTRIBUTION 

as well as the optical properties 

<!-- Start of picture text -->
---------------------------------------------------------------------------------------------<br>�→ -----------<br>SOC+SSC CORRECTED ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS<br>---------------------------------------------------------------------------------------------<br>�→ -----------<br>Transition Energy Energy Wavelength fosc(D2) D2 |DX| |DY|␣<br>�→ |DZ|<br>(eV) (cm-1) (nm) (*population) (au**2) (au) (au)␣<br>�→ (au)<br>---------------------------------------------------------------------------------------------<br>�→ -----------<br><!-- End of picture text -->

