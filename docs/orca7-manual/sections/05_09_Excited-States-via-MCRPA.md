# **5.9 Excited States via MCRPA** 

The MCRPA method is a synonym for _CASSCF_ linear response theory. Having converged _CASSCF_ calculations for the electronic ground state, you can employ ORCA’s MCRPA implementation to compute 

- excitation energies 

- oscillator strengths (intensities of the UV/Vis spectrum) 

- rotatory strengths (intensities of the ECD spectrum) 

- core excitation energies to simulate XAS spectra primarily for open-shell and strongly correlated systems. 

Before running these calculations make sure you are familiar with _CASSCF_ calculations in general. 

## **5.9.1 General Description** 

MCRPA excitation energies and transition moments are computed from the poles and residues of the linear response function of CASSCF a wave function.[672, 673, 674] Those are determined from the generalized eigenvalue equations 

<!-- Start of picture text -->
E (2) λ  =  S (2) λ  ω ,<br><!-- End of picture text -->

that involve the second-derivative matrices **E**<sup>(2)</sup> and **S**<sup>(2)</sup> . The eigenvalues _ω_ correspond to the electronic excitation energies. The second-derivative matrices **E**<sup>(2)</sup> and **S**<sup>(2)</sup> have a paired structure as both kind of operators that express electronic excitation and de-excitations are involved: 

<!-- Start of picture text -->
B Σ ∆<br>− ω =<br>B ∗ A ∗ − ∆ ∗ − Σ ∗ Y ∗ 0<br>�� A � � ��� X � � 0 �<br><!-- End of picture text -->

The eigenvalue equations above are valid for all variational wave functions methods, e.g. _DFT_ , _HF_ , _CASSCF_ etc. The only difference is the 

operator manifold and the time-independent Hamiltonian _H_<sup>ˆ</sup> that is used. For the CASSCF linear response and eigen 

value equations, the super matrices **A** , **B** , **Σ** , and **∆** have the following structure: 

<!-- Start of picture text -->
A  = ⟨ 0 |  [ qi,  [  H, q ˆ j † ]]  | 0 ⟩ ⟨ 0 |  [[ qi, H ˆ ] , Rj † ]  | 0 ⟩ Σ  = ⟨ 0 |  [ qi, qj † ]  | 0 ⟩ ⟨ 0 |  [ qi, Rj † ]  | 0 ⟩<br>� ⟨ 0 |  [ Ri,  [  H, q ˆ j † ]]  | 0 ⟩ ⟨ 0 |  [ Ri,  [  H, R ˆ j † ]]  | 0 ⟩ � � ⟨ 0 |  [ Ri, qj † ]  | 0 ⟩ ⟨ 0 |  [ Ri, Rj † ]  | 0 ⟩ �<br>⟨ 0 |  [[ qi, H ˆ ] , Rj ]  | 0 ⟩ ⟨ 0 |  [ qi, Rj ]  | 0 ⟩<br>B  = ∆ =<br>� ⟨⟨ 00 ||  [ [ Rqii,,  [ ˆ [  H, qH, q ˆ jj ]]]]  | | 00 ⟩⟩ ⟨ 0 |  [ Ri,  [  H, R ˆ j ]]  | 0 ⟩ � � ⟨⟨ 00 ||  [ [ Rqii, q, qjj ]]  | | 00 ⟩⟩ ⟨ 0 |  [ Ri, Rj ]  | 0 ⟩ �<br><!-- End of picture text -->

There are two types of operators for describing electronic excitations, i.e. orbital excitation _qi_<sup>_†_andde-excitation</sup> operators _qi_ , 

<!-- Start of picture text -->
qi † =  Epq =  a† pα aqα +  a† pβ aqβ , qi =  Eqp , with p > q<br><!-- End of picture text -->

as well as so called state-transfer operators 

<!-- Start of picture text -->
Ri † =  |i⟩⟨ 0 |  , Ri =  | 0 ⟩⟨i|  , with  i̸  = 0<br><!-- End of picture text -->

Intensities of the (UV/Vis) absorption and electronic circular dichroism (ECD) spectra are obtained from the transition moments. Transition moments are easily computed as dot product 

<!-- Start of picture text -->
X f<br>⟨ 0 | V ˆ |f ⟩ =<br>� ( Y f ) ∗ � †  � DC ∗ �<br> of root  f and the electronic gradients  C  and  D<br>i , V ˆ ]  | 0 ⟩<br>C  = D  =<br>� ⟨⟨ 00 ||  [ [ Rqii,,V ˆ V ˆ  ] ]  | | 00 ⟩⟩ � � ⟨⟨ 00 ||  [ [ Rq†i †, V ˆ ]  | 0 ⟩ �<br><!-- End of picture text -->

from the eigenvectors **X** and **Y** of root _f_ and the electronic gradients **C** and **D** of the dipole operators _V_<sup>ˆ</sup> . 

The eigenvalue equations are solved iteratively by a customized version of the Davidson algorithm that simultaneously determines the N lowest lying roots. The most time of the calculation is spent on the transformation of trial vectors that contain an orbital and CI coefficient part with the electronic Hessian matrix **E**<sup>(2)</sup> . The working equations are very similar to those of the CASSCF electronic gradient that is computed when minimizing the CASSCF ground state energy. Further technical aspects are described in subsection _Computational Aspects_ . 

Fig. 5.26: Structure and frontier orbitals of Ni(II) hexaquo complex. 

As a show case example, the lowest valence excitation energies of the octahedrally coordinated Ni(II) hexaquo complex are computed with MCRPA (for structure and frontier orbitals see Fig. Fig. 5.26). We include the 3d and 4d Ni orbitals in the active space and converge the CASSCF triplet ground state, first. Then, the MCRPA calculation is launched. It is only necessary to specify the number of desired roots NRoots. 

%casscf nel 10 # number of active electrons norb 10 # number of active orbitals 

nroots 1 # only the ground state mult 3 # triplet multiplicity end %mcrpa NRoots 15 # number of roots / excited states end 

Note that in contrast to state-averaged CASSCF, the MCRPA excitation energies do not dependent on NRoots as for _TDDFT_ or _EOM-CC_ calculations. 

It is also possible to omit the orbital part of MCTDA or MCRPA calculations by toggling the DoOrbResp false flag. For such calculation, the _CASCI_ excitation energies are obtained. Note that for such MCRPA calculations the orbitals were optimized for the CASSCF ground state. 

## **5.9.2 Analyzing Transitions** 

After convergence, the most significant contributions of the excitation / eigen vector is given for each state. When comparing with the ground state CI coefficients 

--------------------------------------------CAS-SCF STATES FOR BLOCK 0 MULT= 3 NROOTS= 1 --------------------------------------------ROOT 0: E= -1962.8698444660 Eh 0.98088 [ 0]: 2221100000 

we see that the lowest excited state is dominated by a transition from active orbital 3 (dyz) to active orbitals 4 and 5 (mixture of dz2 and dx2-y2). 

|STATE|1 3A|:|E=|0.033027 au|0.899 eV<br>7248.5|cm**-1|
|---|---|---|---|---|---|---|
|(+)|CI||||0.72808 [<br>21]|: 2212100000|
|(+)|CI||||0.25245 [<br>27]|: 2211200000|

The (+) denotes the upper component of the eigenvectors. 

By default the largest elements of the CI eigenvector are printed in the configuration basis. By changing PrintWF to DET or CSF you can also print that in the determinant or configuration state function (CSF) basis, respectively. 

Note that the analysis of CI coefficient depends also on the choice of active orbitals which are chosen to be natural orbitals (default option). 

There are also transitions dominated by single-electron excitations represented by the orbital part of the eigenvector. In case of the Ni(II) hexaquo complex those are primarily Rydberg states. Below find the most significant orbital pairs (upper (+) and lower (-) component) for the 24th excited state. 

|STATE|24 3A|:<br>E|=|0.469596|au|12.778 eV|103064.3 cm**-1|
|---|---|---|---|---|---|---|---|
|(+)|I<br>24|(<br>35)|->|V<br>0 (|49)|:<br>0.01744|(c=<br>0.13206324)|
|(+)|I<br>26|(<br>37)|->|V<br>2 (|51)|:<br>0.02398|(c= -0.15485895)|
|(+)|I<br>24|(<br>35)|->|V<br>4 (|53)|:<br>0.02513|(c=<br>0.15853501)|
|(+)|A<br>0|(<br>39)|->|V<br>0 (|49)|:<br>0.26647|(c= -0.51620412)|
|(+)|A<br>7|(<br>46)|->|V<br>0 (|49)|:<br>1.55291|(c=<br>1.24615978)|
|(+)|A<br>0|(<br>39)|->|V<br>16 (|65)|:<br>0.11782|(c= -0.34324922)|
|(+)|A<br>7|(<br>46)|->|V<br>16 (|65)|:<br>0.73241|(c=<br>0.85580859)|
|(-)|I<br>0|(<br>11)|->|A<br>0 (|39)|:<br>0.05738|(c=<br>0.23954155)|

## **5.9.3 Natural Transition Orbitals** 

Rather than analyzing the sections of the excitation vectors directly, visualizing natural transition orbitals[674, 675] (NTO) can be very insightful. Since NTOs are obtained from a singular value decomposition of the MCRPA groundto-excited state (f) transition density matrices _ρpq_<sup>0</sup><sup>_→f_</sup> , they are independent of any unitary transformation of the molecular orbital (inactive, active, and virtual) sections and, thus, independent of type of orbitals (canonical, localized, natural, etc.). 

As for _TDDFT_ and _ROCIS_ one obtains two sets of orbitals for each state that describe the donation (occupied and active) and acceptance (active and virtual) of an electron in the electronic transition. The orbital structure of _ρ_<sup>0</sup> _pq_<sup>_→f_</sup> for CASSCF wave functions is illustrated in Fig. 5.27. 

Fig. 5.27: Structure of MCRPA transition density matrix _ρ_<sup>0</sup> _pq_<sup>_→f_</sup> 

Note that the configuration part of the excitation vector contributes to the active-active block of _ρ_<sup>0</sup> _pq_<sup>_→f_</sup> and is thus respected. 

To compute NTOs, only the DoNTO flag in the input has to switched on (DoNTO true): 

%mcrpa nroots 20 # number of roots DoNTO true # generate NTOs for converged roots NTOThresh 5e-5 # NTO selection threshold end 

This will compute all NTOs with a singular value larger then the NTOThresh threshold for ALL roots. 

-----------------------------------------------NATURAL TRANSITION ORBITALS FOR STATE 1 3A -----------------------------------------------STATE 1 3A : E= 0.033027 au 0.899 eV 7248.5 cm**-1 Threshold for printing occupation numbers 1.0000e-03 0 : n= 0.99567919 1 : n= 0.02731085 2 : n= 0.02231787 ... => Natural Transition Orbitals (donor ) were saved in␣ _�→_ ni-II-h2o-6-cas-8-10-mcrpa.mcrpa.1-3A_nto-donor.gbw => Natural Transition Orbitals (acceptor) were saved in␣ _�→_ ni-II-h2o-6-cas-8-10-mcrpa.mcrpa.1-3A_nto-acceptor.gbw 

For the above example, the most important (controlled by NTOThresh) donating and accepting NTOs of state 1 are written to the gbw-type files. The NTOs can be visualized with the orca_plot program (see Sec. _orca_plot_ ), for the donating NTOs 

orca_plot ni-II-h2o-6-cas-8-10-mcrpa.mcrpa.1-3A_nto-donor.gbw -i 

and for the accepting NTOs 

orca_plot ni-II-h2o-6-cas-8-10-mcrpa.mcrpa.1-3A_nto-acceptor.gbw -i 

The NTOs are ordered according to their singular value in descending order as given in the output, starting with index 0 for the most significant NTO pair. 

The most dominant NTO pairs (index 0) for the three lowest valence 3Tg transitions of Ni(H2O)62+ are given in Fig. Fig. 5.28. 

Fig. 5.28: Lowest transitions in Ni(H2O)62+. 

## **5.9.4 X-Ray Absorption Spectroscopy** 

It is also possible to compute X-ray absorption spectra (XAS) with the MCRPA module by making use of the core-valence separation (CVS) approximation.[740] For such calculations, the same active space as for ground state CASSCF or valence excitation energy MCRPA calculations should be chosen. To access MCRPA core excitations, two restrictions are introduced by the CVS approximation: 

- The configuration part of the eigenvectors is omitted as it is responsible for valence excitations within the valence active orbitals. 

- The orbital part of the eigenvectors is restricted to core-active and core-virtual pairs with a user given list of core orbitals 

For computing the lowest MCRPA oxygen K-edge transitions of ozone, one can employ the following input for an CVS-MCRPA calculation: 

%casscf nel 12 # number of active electrons norb 9 # number of active orbitals nroots 1 # only the ground state mult 1 # singlet multiplicity end %mcrpa NRoots 15 # number of roots / excited states DoCVS true # turn on core valence separation 

(continued from previous page) OrbWin 0, 2, -1, -1 # select on the lowest 3 core orbitals DoNTO true # generate NTOs for converged roots end 

Here the first 3 inactive MOs are selected by OrbWin that are primarily expanded in the 3 1s atomic orbitals of the three O atoms. There is no restriction on the virtual orbitals ( -1 is chosen for first and last virtual MO index). 

Note that in contrast to other _multi-reference protocols_ , the core orbitals must not get added to the active space for CVS-MCRPA calculations. 

The most dominant NTO pairs for the four lowest core excitations are given below: 

Fig. 5.29: Lowest CVS-MCRPA oxygen K-edge transitions in ozone. 

## **5.9.5 Computational Aspects** 

### **Large Molecules** 

The code is intended to be used for medium-sized and larger open-shell molecules. It has the same scaling as ORCA’s first-order CASSCF energy implementation though a larger pre-factor as the computational cost grow “in principle” linearly with the number of roots. 

The implementation is AO-driven meaning that the computational bottleneck is the Fock matrix construction for the several state-specific pseudo AO densities. Note that there are up to 6 pseudo AO densities for each state. The computational costs can be reduced significantly if the _RIJCOSX_ approximation is employed, which is highly recommended. 

The second most expensive part of the MCRPA computation are the two-electron integrals with 3 active indices _gptuv_ . As we aim for running calculations on larger systems, there is only an implementation of the integral transformation that uses the resolution-of-the-identity (RI) approximation. 

The restrictions on the auxiliary basis sets are the same as for the CASSCF code (Sec. _CASSCF Linear Response Properties_ ). That is 

- If the Fock matrices are constructed in Direct or Conventional mode, the /C bases are used for the RI approximation of the _gptuv_ integrals. 

- If the _RIJCOSX_ approximation for the Fock matrices is employed, the /JK bases are used for both the Fock matrices and the _gptuv_ integrals. 

Note that the _RIJK_ approximation is not yet available. 

### **Convergence** 

Before starting running MCRPA, it is recommended to converge the state-specific CASSCF energy calculation very tightly. The _TRAH-CASSCF_ is ideally suited for that purpose. Note that property calculations in general assume vanishing electronic gradients otherwise numerical issues in the eigenvalue / response equations may occur. 

Eigenvalues and eigenvectors are determined by a dedicated variant of the Davidson algorithm for solving large-scale TDA or RPA eigenvalue equations.[674, 741] The accuracy of the eigenvalues and eigenvectors is solely determined by TolR (default 1.e-5) that is compared to the Euclidean norm of the residual vector for each root. 

Similar to converging CASSCF equations, the MCTDA and MCRPA convergence rates are also affected by the choice of molecules orbitals. This has to be setup in the %casscf input block. The MCRPA program will not change the converged orbitals and CI coefficients. For most calculations, the default settings are most appropriate which are _canonical orbitals_ for inactive and virtual orbitals and _natural orbitals_ for active orbitals. as explained in subsection _Final Orbitals: Canonicalization Choices_ . For multi-center systems as bimetallic transition metal complexes, _localized orbitals_ are a better choice. Purified d or f orbitals (ActOrbs dorbs or ddorbs and forbs) for single-metal complexes are often helpful for analyzing excitations, though, their choice usually result in slower convergence of the eigenvalue equations. 

To facilitate quick convergence of the eigenvalue equations, we start the iterations from eigenvectors that were obtained from direct diagonalization of full Hessian and metric matrices that were compute for a subset of elements. This is referred to as P-space or full method which is the default for obtaining initial eigenvectors but also the preconditioner of the TDA/RPA Davidson algorithm (PreCond full). The P-space method contains the orbitalorbital and configuration-configuration blocks that are diagonalized individually. Orbital-configuration coupling is omitted here. The size of the P space is controlled by the keyword PreConMaxRed which is set to 400 by default. Faster convergence can be expected with larger P-space dimensions, though the cost of the full diagonalization increase cubically. Alternatively, the approximate diagonal Hessian[742] and metric can be used for preconditioning (PreCond diag), but not for the initial eigenvectors. It is recommended to employ Precond full. 

## **5.9.6 Keyword List** 

|%mcrpa|||
|---|---|---|
|NRoots|0|# The number of desired roots|
|TolR|1e-5|# Convergence threshold for residual norm|
|PrintWF|CFG|# print CI part in (CFG (default), CSF, or DET basis)|
|TolPrint|1e-2|# Threshold for printing elements of excitation vector|
|MaxRed|200|# maximum size of reduces space for ALL VECTORS IN TOTAL|
|MaxIter|100|# maximum number of (Davidson) iterations|
|TDA|false|# Switch off full TD-CASSCF (Tamm-Dancoff approximation)|
|DoNTO|false|# Generate Natural Transition Orbitals|
|NTOThresh|1e-3|# Threshold for printing occupation numbers|

<!-- Start of picture text -->
(continued from previous page)<br>DoCVS false # toggle core valence separation (CVS) for XAS<br>OrbWin i0, i1, a0, a1 # first and last inactive and virtual MO, respectively<br>PreCond full # (default) P-space preconditioner uses parts of exact<br># Hessian matrix<br>diag # diagonal preconditioner approximate diagonal<br># Hessian elements<br>PreConMaxRed 400 # dimension of exact Hessian for preconditioning<br>DoOrbResp true # turn orbital response off -> CAS-CI method<br>DoCD true # circular dichroism calculation<br>DoDipoleLength true # electric moments in a length formulation<br>DoDipoleVelocity true # electric moments in a velocity formulation<br>DoFullSemiclassical false # request the calculation of complete semiclassical multipolar␣<br>�→ moments<br>DecomposeFosc false # request the decomposition of the oscillator strengths in a␣<br>�→ multipolar expansion.<br><!-- End of picture text -->

