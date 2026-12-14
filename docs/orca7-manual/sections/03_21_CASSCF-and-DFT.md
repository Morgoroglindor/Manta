# **3.21 CASSCF and DFT** 

The Complete Active Space Self-Consistent Field ( _CASSCF_ ) method is effective at describing static correlation effects, which occur in cases such as open-shell molecules or the dissociation of covalent bonds. However, CASSCF is insufficient for describing dynamic correlation and is often too inaccurate for realistic predictions of energies and molecular properties. 

Hybrid approaches that combine CASSCF with Density Functional Theory ( _DFT_ ) have been developed as alternatives to traditional second-order perturbation theory methods like _NEVPT2_ and _CASPT2_ . 

Since ORCA 6.1, the following hybrid CASSCF-DFT methods are available: 

- Long-range CASSCF short-range DFT ( _srDFT_ ) 

- Multi-Configurational Pair Density Functional Theory ( _MCPDFT_ ) 

## **3.21.1 General Description** 

### **Multi-Configurational Pair Density Functional Theory** 

MCPDFT evaluates the Kohn-Sham DFT energy 

<!-- Start of picture text -->
E =  E 1 +  E H +  E xc [ ρ,  Π]<br>=<br>� hpqDpq  + 1 2 � DpqDrsgpqrs  +  E xc [ ρ,  Π]<br>pq pqrs<br><!-- End of picture text -->

using the one-body density matrix ( _Dpq_ ) and the two-body density matrix ( _dpqrs_ ), both obtained from a preceding CASSCF calculation. 

To account for spin polarization in open-shell systems and to improve the accuracy in general, the exchangecorrelation (xc) energy employs the on-top pair density Π( **_r_** ) 

<!-- Start of picture text -->
Π = � dpqrs ϕp ( r )  ϕq ( r )  ϕr ( r )  ϕs ( r )<br>pqrs<br><!-- End of picture text -->

This enables the computation of alpha and beta electron densities: 

<!-- Start of picture text -->
ρα / β = 1 2 � ρ ± � ρ 2 − 2Π� (3.171)<br><!-- End of picture text -->

For spatial points **_r_** where dynamic correlation is suppressed ( _ρ_<sup>2</sup> _≥_ 2Π), well-established exchange-correlation functionals from single-reference DFT can be applied directly using Eq. (3.171). This technique is known as _functional translation_ .[563] 

In the original MCPDFT method,[563] regions where _ρ_<sup>2</sup> _<_ 2Π were approximated by setting _ρα_ / _β_ = 2<sup><u>1</u></sup><sup>_ρ_.MCPDFT</sup> functionals based on this approach are prefixed with t, e.g., tLDA for translated LDA. 

However, in many systems, regions with _ρ_<sup>2</sup> _<_ 2Π contain important information and should not be neglected or approximated. Since _ρα_ / _β_ becomes complex in these regions, dedicated exchange-correlation functionals and their functional derivatives are required.[564, 565] Using Eq. (3.171) without approximation is called _complex functional translation_ .[565] These functionals are prefixed with ct, e.g., ctLDA. 

In ORCA 6.1 the following MCPDFT functionals are available: 

Table 3.65: List of available MCPDFT functionals. 

|MCPDFT Functional|Description|
|---|---|
|tLDA|translated local density approximation (defaults to VWN5)|
|tPBE|translated Perdew, Becke, Ernzerhofer (PBE)|
|tPBE0|translated PBE0, 75 % PBE exchange, 25 % exact HF exchange|
|ctLDA|complex translated local density approximation (defaults to VWN5)|
|ctPBE|complex translated Perdew, Becke, Ernzerhofer (PBE)|
|ctPBE0|complex translated PBE0, 75 % PBE exchange, 25 % exact HF exchange|

ℹ **Note** 

The original MCPDFT is not variational. A variational form that minimizes the MCPDFT energy[566] is not yet available in ORCA. 

For excited-state MCPDFT methods, see Sec. _Excited States_ . 

### **Long-Range CASSCF Short-Range DFT** 

Dynamic electron correlation is most significant when electrons are close together, making it a short-range phenomenon. The srDFT method[567] addresses this by applying DFT to the short-range part of the interaction and CASSCF to the long-range (static correlation) component. 

The srDFT energy expression is: 

<!-- Start of picture text -->
E =  ⟨ 0 | H ˆ lr | 0 ⟩ +  E sr-H +  E sr-xc<br><!-- End of picture text -->

where _H_<sup>ˆlr</sup> is the long-range Hamiltonian evaluated with the CASSCF wavefunction _|_ 0 _⟩_ , and _E_<sup>sr-H</sup> and _E_<sup>sr-xc</sup> are the short-range Hartree and exchange-correlation energies. 

Range separation of explicit two-electron interactions for CASSCF and DFT affects two quantities: 

- the **Coulomb operator** that is now split into a lr and sr part 

<!-- Start of picture text -->
1<br>= g ˆ lr + ˆ g sr<br>r 12<br>= erf( µr 12) + erfc( µr 12)<br>r 12 r 12<br><!-- End of picture text -->

leading to range-separated two-electron integrals 

<!-- Start of picture text -->
gpqrs lr = ϕp ( r 1) ϕq ( r 1) ˆ g lr ϕr ( r 2) ϕs ( r 2)  d r 1  d r 2<br>��<br><!-- End of picture text -->

and _gpqrs_<sup>sr.</sup> 

- dedicated **short-range xc functionals** in _E_<sup>sr-xc</sup> that are damped for an increasing fraction of CASSCF 

An empirical **short-range damping parameter** _µ_ controls the balance between the short-range and long-range mixing. Setting _µ_ to 0 (zero) restores the single-reference Kohn-Sham DFT energy, as appropriate for a state-specific ground-state calculation. In contrast, increasing _µ_ to very large values ( _µ >_ 100) effectively recovers the CASSCF solution. 

Unlike _MCPDFT_ , srDFT is variationally minimized with respect to orbital and CI coefficients. Currently, this is only implemented for exchange-correlation functionals dependent on one-electron densities. For singlets, only total electron density _ρ_ is used; for other spin multiplicities, both _ρ_ , spin-density _m_ , and their derivatives are considered.[568] 

After convergence, the final srDFT energies can be re-evaluated using the on-top pair density as in _MCPDFT_ 

The following srDFT functionals are available in ORCA 6.1: 

Table 3.66: List of available srDFT functionals. 

|MCPDFT Functional|Description|
|---|---|
|srLDA|short-range LDA (defaults to VWN5)[280,569]|
|srPBE|short-range PBE, also known as Goll, Werner, Stoll (GWS) [570,571]|
|srPBE0|short-range PBE0, 75 % srPBE exchange, 25 % exact sr HF exchange|
|sr-ctLDA|complex translated srLDA|
|sr-ctPBE|complex translated srPBE|
|sr-ctPBE0|complex translated srPBE0|

## **3.21.2 Computational Aspects** 

In ORCA 6.1 the CASDFT methods _MCPDFT_ and _srDFT_ are implemented in the _TRAH-CASSCF_ module. They can be invoked by adding the desired functional to the standard _CASSCF_ input. 

For example, a state-averaged CASDFT calculation on ethylene with _π_ and _π_<sup>_∗_</sup> orbitals in the active space: 

! TRAH ! ctPBE %casscf nel 2 norb 2 mult 1 nroots 3 end 

! TRAH ! sr-ctPBE %method RangeSepMu 0.40 # Default value end %casscf nel 2 norb 2 mult 1 nroots 3 end 

Note that the _RIJK_ approximation is not yet available for CASDFT. 

Note that translated sr functionals are also available. In that case, complex translation has to be switched off in the %method block 

! TRAH ! sr-ctLDA %method CASDFT ComplexTranslation false end end 

In contrast to single-reference _DFT_ , the _RIJ_ and _RIJCOSX_ approximations are **not activated by default** . If desired, they must be explicitly given in the ORCA input file: 

! TRAH ! ctPBE0 ! RIJCOSX def2-TZVP/C DefGrid3 

%casscf nel 2 norb 2 mult 3 nroots 1 end 

## **3.21.3 Excited States** 

Excited states can be calculated using state-averaged (SA) methods as in standard _CASSCF_ calculations. 

For MCPDFT, energies are evaluated from state-specific one- and two-body densities of a converged SA-CASSCF calculation.[563] 

For srDFT, an approximate energy is first minimized using the averaged densities. Final srDFT energies are then evaluated from state-specific (SS) densities.[572] 

<!-- Start of picture text -->
(a) (b)<br><!-- End of picture text -->

Fig. 3.51: Three lowest potential energy curves of ethylene twist calculated with various srLDA methods. 

As shown in Fig. 3.51, srDFT with SS densities may produce false minima for twisted ethylene. MCPDFT suffers from similar issues. 

To mitigate this, one can diagonalize a linearized CI-DFT Hamiltonian that accounts for deviations from averaged densities:[572, 573, 574] 

<!-- Start of picture text -->
E CI-DFT ≈⟨ 0 | h ˆ  | 0 ⟩ +  δ 1 srDFT ⟨ 0 |  ˆ g lr | 0 ⟩<br>+  E (sr)H [ ρ SA ] +  E (sr)xc [ ρ SA ,  Π SA ]<br>+ ∆ ρ d r  + ∆Π  d r<br>�� ∂E Hxc ∂ρ [ ρ,  Π] ����� ∗ �� ∂E xc ∂ [Π ρ,  Π] ����� ∗<br><!-- End of picture text -->

As shown in Fig. 3.51, the CI-DFT variant (e.g., sr-ctLDA) resolves the false-minimum problem and yields the best agreement with the highly correlated _MRCI+Q_ method. 

The CI-DFT approach can be specified via the simple keyword input 

<!-- Start of picture text -->
! TRAH<br>! CI-sr-ctPBE<br>%casscf<br>nel 2<br><!-- End of picture text -->

<!-- Start of picture text -->
norb 2<br>mult 1<br>nroots 3<br>end<br><!-- End of picture text -->

or via the method block 

<!-- Start of picture text -->
! TRAH<br>! sr-ctPBE<br>%method<br>CASDFT<br>OrthogonalCI true<br>end<br>end<br>%casscf<br>nel 2<br>norb 2<br>mult 1<br>nroots 3<br>end<br><!-- End of picture text -->

In ORCA 6.1 the following CI-DFT keywords are available: 

Table 3.67: List of available CI-DFT keywords. 

<!-- Start of picture text -->
CI-DFT Keyword<br>CI-ctLDA<br>CI-ctPBE<br>CI-ctPBE0<br>CI-srLDA<br>CI-srPBE<br>CI-srPBE0<br>CI-sr-ctLDA<br>CI-sr-ctPBE<br>CI-sr-ctPBE0<br><!-- End of picture text -->

