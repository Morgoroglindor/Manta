# **3.11 Restricted Open-Shell Perturbation Theory - CSF-ROPT2** 

In this section, we discuss the second order Restricted Open-Shell Perturbation Theory (CSF-ROPT2) and its implementation in the orca_mp2 module. 

## **3.11.1 Theory** 

The second order Restricted Open-Shell Perturbation Theory (ROPT2) method is a perturbation theory scheme that can be applied to arbitrary CSF wave functions obtained with the _CSF-ROHF method_ . It consists of a computationally cheap alternative to recover the dynamic correlation missing in the ROHF wave function. 

The method uses the Dyall Hamiltonian, which is divided into an active and an inactive part: 

<!-- Start of picture text -->
H ˆ Dyall = H ˆ inact  + H ˆ act (3.109)<br><!-- End of picture text -->

<!-- Start of picture text -->
DOMOs V MOs<br>H ˆ inact = � Fii CE ˆ i i + � Faa C E ˆ a a +  C (3.110)<br>i a<br>DOMOs DOMOs DOMOs<br>C = 2 � hii  + � [2( ii|jj )  − ( ij|ij )]  − 2 � Fii C (3.111)<br>i i,j i<br>SOMOs SOMOs<br>H ˆ act = � h eff tu E ˆ u t + 1 2 � ( tu|vw )(  E ˆ u t E ˆ w v − δvuE ˆ w t ) (3.112)<br>t,u t,u,v,w<br><!-- End of picture text -->

In the above, _hpq_ is the one-electron integral, ( _pq|rs_ ) are two-electron integrals, _δpq_ is a Kronecker delta and _E_<sup>ˆ</sup> _q_<sup>_p_is</sup> the singlet excitation operator. The _Fpq_<sup>_C_operator is given as:</sup> 

<!-- Start of picture text -->
DOMOs Nopen<br>Fpq C =  hpq + � i [2( pq|ii )  − ( pi|qi )] + � I � t∈I �( pq|tt )  − 1 2 ( pt|qt ) � (3.113)<br><!-- End of picture text -->

And _heff_ is defined as: 

<!-- Start of picture text -->
DOMOs<br>heff =  htu  + � [2( tu|ii )  − ( ti|ui )] (3.114)<br>i<br><!-- End of picture text -->

The zeroth-order Hamiltonian is then defined as a partition of the Dyall Hamiltonian: 

<!-- Start of picture text -->
H ˆ0 = P ˆ ROHF H ˆ Dyall  ˆ PROHF + P ˆ CAS− 1 H ˆ Dyall  ˆ PCAS− 1 + � P ˆ Sl ( k ) H ˆ Dyall  ˆ PSl ( k ) (3.115)<br>k,l<br><!-- End of picture text -->

where _P_<sup>ˆ</sup> _ROHF_ is the projector operator onto the CSF-ROHF space, _P_<sup>ˆ</sup> _CAS−_ 1 is the projector onto the complementary CAS space spanned by the SOMOs of the reference CSF-ROHF and _P_<sup>ˆ</sup> _Sl_ ( _k_ ) is the projector onto the perturber space _Sl_<sup>(</sup><sup>_k_)</sup> 

The first-order corrected wavefunction is expanded in terms of the perturber functions of the diferent _Sl_<sup>(</sup><sup>_k_)</sup> spaces. The second-order energy correction is given by: 

<!-- Start of picture text -->
µ Ψ ( µ k )<br>�Ψ (0) �� � H ˆ ��� Ψ( k )�� ��� H ˆ ��� Ψ(0)�<br>Eext (2) =  − � (3.116)<br>µ Eµ (0) − E (0)<br><!-- End of picture text -->

The perturber functions _µ_ for the different perturber spaces are obtained by the diagonalization of _H_<sup>ˆ</sup> 0 within a ���Ψ( _k_ )� given perturber space. The different spaces are defined in Table 3.44. 

Table 3.44: Definition of the perturber functions for each of the peturbation classes. 

|Subspaces|Perturber Operator|
|---|---|
|_S_<sup>(0)</sup><br>_ijab_<br>|ˆ_V_ <sup>(0)</sup><br>_ijab_ <sup>= ˆ</sup><sup>_Ei_</sup><br>_a_ <sup>ˆ</sup><sup>_Ej_</sup><br>_b_<br>|
|_S_<sup>(+1)</sup><br>_ija_<br>|ˆ_V_ <sup>(+1)</sup><br>_ija_<br>= <sup>ˆ</sup>_E_<sup>_i_</sup><br>_a_ <sup>ˆ</sup><sup>_Ej_</sup><br>_t_<br>|
|_S_<sup>(</sup><sup>_−_1)</sup><br>_iab_<br>_S_<sup>(+2)</sup><br>_ij_<br>|ˆ_V_ <sup>(</sup><sup>_−_1)</sup><br>_iab_<br>= <sup>ˆ</sup>_E_<sup>_i_</sup><br>_a_ <sup>ˆ</sup><sup>_Et_</sup><br>_b_<br>ˆ_V_ <sup>(+2)</sup><br>_ij_<br>= <sup>ˆ</sup>_E_<sup>_i_</sup><br>_t_ <sup>ˆ</sup><sup>_Ej_</sup><br>_u_<br>|
|_S_<sup>(</sup><sup>_−_2)</sup><br>_ab_<br>|ˆ_V_ <sup>(</sup><sup>_−_2)</sup><br>_ab_<br>= <sup>ˆ</sup>_E_<sup>_t_</sup><br>_a_ <sup>ˆ</sup><sup>_Eu_</sup><br>_b_<br><br>|
|_S_<sup>(0)</sup><br>_ia_<br>|ˆ_V_ <sup>(0)</sup><br>_ia_<br>= <sup>ˆ</sup>_E_<sup>_i_</sup><br>_a_ <sup>ˆ</sup><sup>_Eu_</sup><br>_v_ <sup>ˆ</sup><sup>_V_ (0)</sup><sup>_′_</sup><br>_ia_<br>= <sup>ˆ</sup>_E_<sup>_i_</sup><br>_t_ <sup>ˆ</sup><sup>_Eu_</sup><br>_a_<br><br><br>|
|_S_<sup>(+1)</sup><br>_i_<br>|ˆ_V_ <sup>(+1)</sup><br>_i_<br>= <sup>ˆ</sup>_E_<sup>_i_</sup><br>_t_ <sup>ˆ</sup><sup>_Eu_</sup><br>_v_<br>|
|_S_<sup>(</sup><sup>_−_1)</sup><br>_a_|ˆ_V_ <sup>(</sup><sup>_−_1)</sup><br>_a_<br>= <sup>ˆ</sup>_E_<sup>_t_</sup><br>_a_ <sup>ˆ</sup><sup>_Eu_</sup><br>_v_|

The energy correction from the CSFs pertaining to the complementary CAS space is obtained via a configuration interaction approach, where the CI matrix in the space of singly a doubly excited CSFs of the CAS space is diagonalized. The correction is then: 

<!-- Start of picture text -->
∆ ECISD =  ECISD − ECSF −ROHF (3.117)<br><!-- End of picture text -->

_ECISD_ is the energy of the eigenvector with the largest percentage of ��Ψ(0)� in its composition. The program has a default threshold of 90% composition for the selection of the eigenvector, this value can be changed via the CISDThresh keyword. 

The user can also request the use of the CISD density in the ROPT2 procedure. This is achieved by setting the CISDdens keyword to true. 

The final CSF-ROPT2 energy expressions are: 

<!-- Start of picture text -->
ECSF −ROP T  2 =  ECSF −ROHF + ∆ ECISD  +  Eext (2) [Γ CSF −ROHF ] (3.118)<br><!-- End of picture text -->

and, when requesting the use of the CISD density: 

<!-- Start of picture text -->
ECSF −ROP T  2[ CISD ] =  ECSF −ROHF + ∆ ECISD  +  Eext (2) [Γ CISD ] (3.119)<br><!-- End of picture text -->

## **3.11.2 Basic Usage** 

<!-- Start of picture text -->
Here we present an example calculation on the  S = 5 and  S = 0 states of the Fe dimer [Fe2S2(SCH3)4]2-, which<br>can be represented by the branching diagrams shown in Fig. 3.7.<br>a)<br>Ib) II Fe Fe I c) II Fe Fe<br>+1+1+1+1+1+1+1+1+1+1 +1+1+1+1+ 1 1 1 1 1 1<br>5 5<br>9/2 9/2<br>4 4<br>7/2 7/2<br>3 3<br>S 5/2 S 5/2<br>2 2<br>3/2 3/2<br>1 1<br>1/2 1/2<br>0 0<br>0 1 2 3 4 5 6 7 8 9 10 0 1 2 3 4 5 6 7 8 9 10<br>Number of unpaired electrons Number of unpaired electrons<br><!-- End of picture text -->

Fig. 3.7: a) Molecular structure of the [Fe2S2(SCH3)4]2- dimer. b) Branching diagram representing the CSF of the S = 5 state of the dimer. c) Branching diagram representing the CSF of the S = 0 state of the dimer. 

The CSF-ROPT2 can be requested via the !CSF-ROPT2 simple imput keyword: 

! cc-pVTZ cc-pVTZ/C TightSCF CSF-ROPT2 _# The RI approximation is on by default, hence we need a /C auxiliary basis. # The ROHF set up is made in the SCF block._ %scf HFTyp ROHF ROHF_Case HighSpin ROHF_Nel[1] 10 end 

The final total CSF-ROPT2 energy as well as the contributions of each perturber subspace are giving in the output as: 

------------------------------------------------------SCF Energy: -5068.367276152941 Eh PT Class Vijab: dE = -1.967705451786 Eh PT Class Viab: dE = -0.353278397270 Eh PT Class Vab: dE = -0.114467966424 Eh PT Class Vija: dE = -0.157865250588 Eh 

PT Class Vij: dE = -0.035637104231 Eh PT Class Via: dE = -0.238473322705 Eh PT Class Va: dE = -0.000000048462 Eh PT Class Vi: dE = -0.000000000069 Eh Total PT Energy Correction: -2.867427541535 Eh ------------------------------------------------------Total CSF-ROPT2 time: 175.593384 sec Integral time: 160.375889 sec Densities time: 0.198052 sec -----------------------------------------------CSF-ROPT2 TOTAL ENERGY: -5071.234703694 Eh ------------------------------------------------ 

For the _S_ = 0 state: 

! cc-pVTZ cc-pVTZ/C TightSCF CSF-ROPT2 _# The RI approximation is on by default, hence we need a /C auxiliary basis. # The ROHF set up is made in the SCF block._ %scf HFTyp ROHF ROHF_Case AF_CSF ROHF_AFOrbs 5,5 end 

The output also prints the CISD correction: 

------------------------------------------------------SCF Energy: -5068.363560456137 Eh PT Class Vijab: dE = -1.969594440637 Eh PT Class Viab: dE = -0.350604926264 Eh PT Class Vab: dE = -0.114790648276 Eh PT Class Vija: dE = -0.154661902323 Eh PT Class Vij: dE = -0.035235153303 Eh PT Class Via: dE = -0.236783301591 Eh PT Class Va: dE = -0.000154464561 Eh PT Class Vi: dE = -0.000206941224 Eh CISD correction: -0.008897020928 Eh Total PT Energy Correction: -2.870928799108 Eh ------------------------------------------------------Total CSF-ROPT2 time: 162.242251 sec Integral time: 145.900692 sec Densities time: 0.212734 sec -----------------------------------------------CSF-ROPT2 TOTAL ENERGY: -5071.234489255 Eh ------------------------------------------------ 

## **3.11.3 Keywords** 

Table 3.45: Simple input keyword selecting the CSF-ROPT2. 

|Keyword|Description|
|---|---|
|CSF-ROPT2|Activates the CSF-ROPT2procedure. Bydefault the RI approximation is set totrue|

Table 3.46: %mp2 block input keywords that affect the CSF-ROPT2 method. 

|Key-|Op-|Description|
|---|---|---|
|word|tions||
|RI|true|Sets the resolution of the identity approximation_RI_ for the two-electron integrals transforma-<br>tion step. (default: true).|
|CISDdens|true|Sets the use of the CISD density for the perturbation theory procedure. Triggers the CSF-<br>ROPT2[CISD] method. (default:false).|
|CISDThre|sh<br>0.<br>95|Sets the treshold for the selection of the CISD vector used in the internal correlation step of<br>the CSF-ROPT2 procedure. (default:0.90).|
|DoCEPA|false|Triggers the use of CEPA(0) for the internal correlation step of the CSF-ROPT2 procedure.<br>Cannot be used together withCISDdens=true. (default: false).|


