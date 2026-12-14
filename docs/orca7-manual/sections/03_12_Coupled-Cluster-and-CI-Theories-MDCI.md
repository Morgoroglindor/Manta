# **3.12 Coupled Cluster and CI Theories (MDCI)** 

Aside from the _second-order Møller-Plesset theory (MP2)_ , ORCA features a variety of single-reference correlation methods for single point energies (restricted to a RHF or RKS determinant in the closed-shell case and a UHF or UKS determinant in the open-shell case; quasi-restricted orbitals (QROs)[408] are also supported in the open-shell case). These methods are all fairly expensive but maybe be used in order to obtain accurate results in the case that the reference determinant is a good starting point for the expansion of the many-body wavefunction. The methods are implemented in the orca_mdci module, which is the main subject of this section. ‘MDCI’ is an abbreviations for “matrix driven configuration interaction”. The term is rather technical to emphasize that if one wants to implement these methods (CCSD, QCISD etc.) efficiently, one needs to write them in terms of matrix operations, which pretty much every computer can drive at peak performance. 

It should be noted that in recent years, a number of highly correlated single reference methods and their properties were added to ORCA using _automatic code generation and reside in the orca_autoci module_ , which follows similar design principles.[409, 410] Let us first briefly describe the theoretical background of the methods, that we have implemented in ORCA. 

## **3.12.1 Theory** 

We start from the full CI hierarchy in which the wavefunction is expanded as: 

<!-- Start of picture text -->
| Ψ ⟩ =  | 0 ⟩ +  |S⟩ +  |D⟩ +  |T ⟩ +  |Q⟩ +  ... (3.120)<br><!-- End of picture text -->

where _|_ 0 _⟩_ is a single-determinant reference and S, D, T, Q, …denote the single, double, triple quadruple and higher excitations relative to this determinant at the spin-orbital level. As usual, labels _i, j, k, l_ refer to occupied orbitals in _|_ 0 _⟩_ , _a, b, c, d_ to unoccupied MOs and _p, q, r, s_ to general MOs. The action of the second quantized excitation operators _a_<sup>_a_</sup> _i_<sup>=</sup><sup>_a_</sup> _a_<sup>_†ai_on</sup><sup>_|_0</sup><sup>_⟩_lead to excited determinants</sup><sup>_|_Φ</sup><sup>_a_</sup> _i_<sup>_⟩_that enter</sup><sup>_|_Ψ</sup><sup>_⟩_with coefficients</sup><sup>_C_</sup> _a_<sup>_i_.The variational</sup> equations are: 

<!-- Start of picture text -->
⟨ Φ a i |H − E 0 |  0 +  S  +  D⟩ =  E C C a i −⟨ Φ a i |H − E 0 | T ⟩ (3.121)<br><!-- End of picture text -->

<!-- Start of picture text -->
�Φ ab ij |H − E 0 |  0 +  S  +  D � =  E C Cab ij − �Φ ab ij |H − E 0 | T +  Q � (3.122)<br><!-- End of picture text -->

_Further equations coupling triples with singles through pentuples etc._ 

The total energy is the sum of the reference energy _E_ 0 = _⟨_ 0 _|H|_ 0 _⟩_ and the correlation energy 

<!-- Start of picture text -->
E C =  ⟨ 0  |H| S  +  D⟩ (3.123)<br><!-- End of picture text -->

which requires the exact singles- and doubles amplitudes to be known. In order to truncate the series to singles- and doubles one may either neglect the terms containing the higher excitations on the right hand side (leading to CISD) or approximate their effect thereby losing the variational character of the CI method (CCSD, QCISD and CEPA methods). Defining the one- and two-body excitation operators as _C_<sup>ˆ</sup> 1 =<sup>�</sup> _ia_<sup>_C_</sup> _a_<sup>_iaa_</sup> _i_<sup>,</sup><sup>_C_ˆ2=</sup><sup><u>1</u></sup> 4 � _ijab_<sup>_C_</sup> _ab_<sup>_ijaab_</sup> _ij_<sup>one can</sup> proceed to approximate the triples and quadruples by the disconnected terms: 

<!-- Start of picture text -->
|T ⟩ = C ˆ 1 C ˆ 2  | 0 ⟩ (3.124)<br><!-- End of picture text -->

<!-- Start of picture text -->
|Q⟩ = 1 C ˆ2 2 | 0 ⟩ (3.125)<br>2<br><!-- End of picture text -->

As is well known, the CCSD equations contain many more disconnected contributions arising from the various powers of the _C_<sup>ˆ</sup> 1 operator (if one would stick to CC logics one would usually label the cluster amplitudes with _t_<sup>_i_</sup> _a_<sup>_, tij_</sup> _ab_<sup>,…and</sup> the _n_ -body cluster operators with _T_<sup>ˆ</sup> _n_ ; we take a CI point of view here). In order to obtain the CEPA type equations from ((3.121)-(3.125)), it is most transparent to relabel the singles and doubles excitations with a compound label _P_ for the internal indices ( _i_ ) or ( _ij_ ) and _x_ for ( _a_ ) or ( _ab_ ). Then, the approximations are as follows: 

<!-- Start of picture text -->
1<br>2 �Φ x P ���( H − E 0) C ˆ22��� 0� = 1 2 � Cy QC z R �Φ x P |H − E 0 |  Φ yz QR � (3.126)<br>QRyz<br>≈ Cx P � Cy Q �Φ x P |H|  Φ xy P Q � (3.127)<br>Qy<br>=  Cx P � Cy Q �0  |H|  Φ y Q � − Cx P � Cy Q �0  |H|  Φ y Q � (3.128)<br>Qy Qy∪P x<br>≈ Cx P  � εQ  (3.129)<br> E C  − Q∪P <br><!-- End of picture text -->

Here the second line contains the approximation that only the terms in which either _Qy_ or _Rz_ are equal to _Px_ are kept (this destroys the unitary invariance) and the fourth line contains the approximation that only “exclusion principle violating” (EPV) terms of internal labels are considered. The notation _Qy ∪Px_ means “ _Qy_ joint with _Px_ ” (containing common orbital indices) and _εQ_ is the pair correlation energy. The EPV terms must be subtracted from the correlation energy since they arise from double excitations that are impossible due to the fact that an excitation out of an occupied or into an empty orbital of the reference determinant has already been performed. Inserting eq. (3.129) into eq. (3.122) _Cx_<sup>_PEC_cancels and effectively is replaced by the “partial correlation energy” �</sup> _Q∪P_<sup>_εQ_.</sup> 

The resulting equations thus have the appearance of a diagonally shifted (“dressed”) CISD equation _⟨_ Φ<sup>_x_</sup> _P_<sup>_|H−E_0 + ∆</sup><sup>_|_0 +</sup><sup>_S_+</sup><sup>_D⟩_=0.IfthesecondapproximationmentionedaboveisavoidedMalrieu’s(SC)</sup> 2-CISD arises. [349, 350, 351, 352, 411] Otherwise, one obtains CEPA/3 with the shift: 

<!-- Start of picture text -->
− ∆ ij ab = � ( εik  +  εjk )  − εij (3.130)<br>k<br><!-- End of picture text -->

CEPA/2 is obtained by _−_ ∆<sup>_ij_</sup> _ab_<sup>=</sup><sup>_εij_andCEPA/1istheaverageoftheCEPA/2andCEPA/3.Asmentionedby</sup> Ahlrichs, [412] no consensus appears to exist in the literature for the appropriate shift on the single excitations. If one proceeds straightforwardly in the same way as above, one obtains: 

<!-- Start of picture text -->
�Φ a i ���( H − E 0) C ˆ1 ˆ C 2��� 0� ≈ Ca i E C  − 2 � εik (3.131)<br>� k �<br><!-- End of picture text -->

as the appropriate effect of the disconnected triples on the singles. It has been assumed here that only the singles _|_ Φ<sup>_a_</sup> _i_<sup>_⟩_in</sup><sup>_C_ˆ1contribute to the shift.If</sup><sup>_|_0</sup><sup>_⟩_is a HF determinant,the effect of the disconnected triples in the doubles</sup> projection vanishes under the same CEPA approximations owing to Brillouin’s theorem. Averaged CEPA models are derived by assuming that all pair correlation energies are equal (except _εii_ = 0). As previously discussed by Gdanitz [413], the averaging of CEPA/1 yields _n_<sup><u>2</u></sup><sup>_E_C and CEPA/3</sup><sup>_E_C</sup> _n_<sup><u>4</u></sup> (<sup>_<u>n</u>_</sup> _n_<sup>_−_</sup> _−_<sup><u>6</u></sup> 1)<sup>where</sup><sup>_n_is the number of correlated electrons.</sup> These happen to be the shifts used for the averaged coupled-pair functional (ACPF [414]) and averaged quadratic coupled-cluster (AQCC [415]) methods respectively. However, averaging the singles shift of eq. (3.131) gives _n_<sup><u>4</u></sup><sup>_E_C.</sup> The latter is also the leading term in the expansion of the AQCC shift for large _n_ . In view of the instability of ACPF in certain situations, Gdanitz has proposed to use the AQCC shift for the singles and the original ACPF shift for the doubles and called his new method ACPF/2 [414]. Based on what has been argued above, we feel that it would be most consistent with the ACPF approach to simply use _n_<sup><u>4</u></sup><sup>_E_Cas the appropriate singles shift.We refer to this as</sup> NACPF. 

It is readily demonstrated that the averaged models may be obtained by a variation of the modified correlation energy functional: 

<!-- Start of picture text -->
E C = ⟨ 0 +  S  +  D |H − E 0 |  0 +  S  +  D⟩ (3.132)<br>1 +  gs ⟨S|S⟩ +  gD ⟨D|D⟩<br><!-- End of picture text -->

with g _S_ and g _D_ being the statistical factors _n_<sup><u>4</u>,</sup> _n_<sup><u>2</u>,</sup> _n_ <u>4(</u> _<u>nn−−</u>_ <u>61)</u><sup>, as appropriate for the given method.Thus, unlike the CEPA</sup> models, the averaged models fulfill a stationary principle and are unitarily invariant. However, if one thinks about localized internal MOs, it appears evident that the approximation of equal pair energies must be one of rather limited validity and that a more detailed treatment of the electron pairs is warranted. Maintaining a stationary principle while providing a treatment of the pairs that closely resembles that of the CEPA methods was achieved by Ahlrichs and co-workers in an ingenious way with the development of the CPF method [416]. In this method, the correlation energy functional is written as: 

<!-- Start of picture text -->
�Φ x p |H|  0 � �Φ x p |H − E 0 |  Φ y Q �<br>E C = 2 � + � (3.133)<br>P x NP P Qxy � NP NQ<br><!-- End of picture text -->

with 

<!-- Start of picture text -->
NP = 1 + � TP Q � ( Cy Q )2 (3.134)<br>Q y<br><!-- End of picture text -->

The topological matrix for pairs _P_ =( _ij_ ) and _Q_ = ( _kl_ ) is chosen as: [115] 

<!-- Start of picture text -->
TP Q = δik  +  δil + δjk  +  δjl (3.135)<br>2 ni 2 nj<br><!-- End of picture text -->

with _ni_ being the number of electrons in orbital _i_ in the reference determinant. The singles out of orbital _i_ are formally equated with _P_ = ( _ii_ ). At the spin-orbital level, _ni_ = 1, for closed shells _ni_ = 2. Using the same topological matrix in ∆ _P_ =<sup>�</sup> _Q_<sup>_TP QεQ_one recovers the CEPA/1 shifts for the doubles in eq.(3.131).It is straightforward to obtain</sup> the CPF equivalents of the other CEPA models by adjusting the _TP Q_ matrix appropriately. In our program, we have done so and we refer below to these methods as CPF/1, CPF/2 and CPF/3 in analogy to the CEPA models (CPF/1 _≡_ CPF). In fact, as discussed by Ahlrichs and co-workers, variation of the CPF-functional leads to equations that very closely resemble the CEPA equation and can be readily implemented along the same lines as a simple modification of a CISD program. Ahlrichs _et al._ argued that the energies of CEPA/1 and CPF/1 should be very close. We have independently confirmed that in the majority of cases, the total energies predicted by the two methods differ by less than 0.1 mEh. 

An alternative to the CPF approach which is also based on variational optimization of an energy functional is the VCEPA method [417]. The equations resulting from application of the variational principle to the VCEPA functional are even closer to the CEPA equations than for CPF so that the resulting energies are practically indistinguishable from the corresponding CEPA values. The VCEPA variants are referred to as VCEPA/1, VCEPA/2, and VCEPA/3 in analogy to CEPA and CPF. A strictly size extensive energy functional (SEOI) which is invariant with respect to unitary transformations within the occupied and virtual orbital subspaces is also available [418] (an open-shell version is not implemented yet). 

Again, a somewhat critical point concerns the single excitations. They do not account for a large fraction of the correlation energy. However, large coefficients of the single excitations lead to instability and deterioration of the results. Secondly, linear response properties are highly dependent on the effective energies of the singles and their balanced treatment is therefore important. Since the CEPA and CPF methods amount to shifting down the diagonal energies of the singles and doubles, instabilities are expected if the effective energy of an excitation approaches the reference energy of even falls below it. In the CPF method this would show up as denominators _NP_ that are too small. The argument that the CPF denominators are too small has led Chong and Langhoff to the proposal of the MCPF method which uses a slightly more elaborate averaging than ( _NP NQ_ )<sup>1/2</sup> [419].<sup>1</sup> However, their modification was solely based on numerical arguments rather than physical or mathematical reasoning. In the light of Eq. (3.131) and the performance of the NACPF, it appears to us that for the singles one should use twice the _TP Q_ proposed by Ahlrichs and co-workers. The topological matrix _TP Q_ is modified in the following way for the (very slightly) modified method to which we refer to as NCPF/1: 

<!-- Start of picture text -->
Tij,kl = δik  +  δil + δjk  +  δjl (3.136)<br>2 ni 2 nj<br><!-- End of picture text -->

<!-- Start of picture text -->
Tij,k = 0 (3.137)<br><!-- End of picture text -->

> 1 This method – although it has been rather extensively used in the past – is not implemented in ORCA. We recommend to use our NCPF/1 instead. 

<!-- Start of picture text -->
Ti,kl = 2 δik  +  δil (3.138)<br>ni<br>Ti,k = 0 (3.139)<br><!-- End of picture text -->

(note that _TP Q̸_ = _TQP_ for this choice). Thus, the effect of the singles on the doubles is set to zero based on the analysis of the CEPA approximations and the effect of the singles on the singles is also set to zero. This is a sensible choice since the product of two single excitations is a double excitation which is already included in the SD space and thus none of them can belong to the outer space. It is straightforward to adapt this reasoning about the single excitations to the CEPA versions as well as to NCPF/2 and NCPF/3. 

The aforementioned ambiguities arising from the use of single excitations in coupled-pair methods can be avoided by using correlation-adapted orbitals instead of Hartree-Fock orbitals thus eliminating the single excitations. There are two alternatives: (a) Brueckner orbitals and (b) optimized orbitals obtained from the variational optimization of the electronic energy with respect to the orbitals. Both approaches have already been used for the coupled-cluster doubles (CCD) method [420, 421] and later been extended to coupled-pair methods [422]. In the case of CCD, orbital optimization requires the solution of so-called Λ (or Z vector) equations [423]. There is, however, a cheaper alternative approximating the Z vector by a simple analytical formula [424]. 

Furthermore, the parametrized coupled-cluster (pCCSD) method of Huntington and Nooijen [425], which combines the accuracy of coupled-pair type methods for (usually superior to CCSD, at least for energies and energy differences) with the higher stability of the coupled-cluster methods, is an attractive alternative. Comprehensive numerical tests [426] indicate that particularly pCCSD(-1,1,1) (or pCCSD/1a) and pCCSD (-1.5,1,1) (or pCCSD/2a) have great potential for accurate computational thermochemistry. These methods can be employed by adding the “simple” keywords pCCSD/1a or pCCSD/2a to the first line of input. As mentioned in section _Local correlation (DLPNO)_ , the DLPNO variants of the pCCSD/1a method is also available for RHF and UHF references via the simple keyword DLPNO-pCCSD/1a. 

### **Closed-Shell Equations** 

Proceeding from spin-orbitals to the spatial orbitals of a closed-shell determinant leads to the actual working equations of this work. Saebo, Meyer and Pulay have exploited the generator state formalism to arrive at a set of highly efficient equations for the CISD problem [427]. A similar set of matrix formulated equations for the CCSD and QCISD cases has been discussed by Werner and co-workers [428] and the MOLPRO implementation is widely recognized to be particularly efficient. Equivalent explicit equations for the CISD and CCSD methods were published by Scuseria _et al_ . [429]<sup>2</sup> The doubles equations for the residual “vector” _σ_ are ( _i_ ⩽ _j_ , all _a, b_ ): 

<!-- Start of picture text -->
σab ij =  K ab ij +  K � C ij � ab + � F V C ij +  C ij F V  � ab − � k � FjkCab ik +  FikC ab kj � + � kl Kkl ijC ab kl<br>+ � ��2 C ik − C ik +�� K kj − 1 2 J kj � + � K ik − 1 2 J ik �� 2 C kj − C kj +�� ab<br>k<br>− � � 21 C ik + J jk + + 1 2 J ik C kj + +  J jk C ik  +  C kj J ik +� ab (3.140)<br>k<br>+ Ca i F j b +  C b jF i a − � k � Kka ji C b k +  K kb ij C a k � + � K ia C j +  K ja C i � b<br>− ∆ ij Cab ij<br><!-- End of picture text -->

The singles equations are: 

<!-- Start of picture text -->
σa i =  F i a + � F V C i � a − � FijCa j − � �2 Kjb ik − J jb ik � Cba kj<br>j jkb<br>+ � ��2 K ij − J ij � C j +  F j  � 2 C ij + − C ij � + ��2 K ia − K ia +� C ij +�� a (3.141)<br>j<br>− ∆ i Ca i<br><!-- End of picture text -->

The following definitions apply: 

<!-- Start of picture text -->
K � C ij � ab = � ( ac|bd )  Ccd ij (3.142)<br>cd<br><!-- End of picture text -->

<!-- Start of picture text -->
Krs pq = ( pr|qs ) (3.143)<br><!-- End of picture text -->

<!-- Start of picture text -->
Jrs pq = ( pq|rs ) (3.144)<br><!-- End of picture text -->

> 2 Our coupled-cluster implementation is largely based on this nice paper. The equations there have been extensively verified to be correct. 

<!-- Start of picture text -->
⟨ AB ⟩ = � ApqBqp (3.145)<br>pq<br><!-- End of picture text -->

The two-electron integrals are written in (11|12) notation and **F** is the closed-shell Fock operator with **F**<sup>_V_</sup> being its virtual sub-block. We do not assume the validity of Brillouin’s theorem. The amplitudes _Ca_<sup>_i,C_</sup> _ab_<sup>_ij_have been collected</sup> in vectors **C**<sup>_i_</sup> and matrices **C**<sup>_ij_</sup> wherever appropriate. The shifts ∆<sup>_i_</sup> and ∆<sup>_ij_</sup> are dependent on the method used and are defined in Table Table 3.47 for each method implemented in ORCA. 

Table 3.47: Summary of the diagonal shifts used in various singles- and doubles methods discussed in this chapter. The quantities _εi_ and _εij_ are the correlation energy increments brought about by the single- and the double excitations respectively. The partial denominators for the CPF type methods _Ni_ and _Nij_ are specified in eq. (3.134). 

|Method|Doubles Shift|Singles Shift|
|---|---|---|
|CISD|_E_C|_E_**C**|
|CEPA/0|0<br><br>|0<br><br>|
|CEPA/1|1<br>2<sup>(</sup><sup>_εi_ +</sup><sup>_εj_) +</sup> <sup>1</sup><br>4<br>�<br>_k_<br>(_εik_+_εjk_)|1<br>2<sup>_εii_ +</sup> <sup>1</sup><br>2<br>�<br>_k_<br>_εik_|
|CEPA/2|_δijεi_+_εij_<br>|_εi_+_εii_|
|CEPA/3|(_εi_+_εj_)_−δijεi −εij_ + <sup>1</sup><br>2<br>�<br>_k_<br>(_εik_+_εjk_)|_εi_+ <sup>�</sup><br>_k_<br>_εik_|
|NCEPA/1|1<br>4<br>�<br>_k_<br>(_εik_+_εjk_)|_εii_+ <sup>�</sup><br>_k_<br>_εik_|
|NCEPA/2|_εij_<br>|2_εii_|
|NCEPA/3|_−εij_ + <sup>1</sup><br>2<br>�<br>_k_<br>(_εik_+_εjk_)|2 <sup>�</sup><br>_k_<br>_εik_|
|CPF/1|_Nij_<br>�<br>1<br>2<sup>(</sup> <sup>_εi_</sup><br>_Ni_ <sup>+</sup> <sup>_εj_</sup><br>_Nj_ <sup>) +</sup> <sup>1</sup><br>4<br>�<br>_k_<br>( <sup>_εik_</sup><br>_Nik_ <sup>+</sup> <sup>_εjk_</sup><br>_Njk_ <sup>)</sup><br>�|_Ni_<br>�<br>1<br>2<br>_εii_<br>_Nii_ <sup>+</sup> <sup>1</sup><br>2<br>�<br>_k_<br>_εik_<br>_Nik_<br>�|
|CPF/2|_Nij_<br>�<br>_δij _<sup>_εi_</sup><br>_Ni_ <sup>+</sup> <sup>_εij_</sup><br>_Nij_<br>�<br><br>|_Ni_<br>�<br>_εi_<br>_Ni_ <sup>+</sup> <sup>_εii_</sup><br>_Nii_<br>�<br><br>|
|CPF/3|_Nij_<br>�<br>_εi_<br>_Ni_ <sup>(1</sup><sup>_−δij_) +</sup> <sup>_εj_</sup><br>_Nj _<sup>_−εij_</sup><br>_Nij_ <sup>+</sup> <sup>1</sup><br>2<br>�<br>_k_<br>( <sup>_εik_</sup><br>_Nik_ <sup>+</sup> <sup>_εjk_</sup><br>_Njk_ <sup>)</sup><br>�|_Ni_<br>�<br>_εi_<br>_Ni_ <sup>+ �</sup><br>_k_<br>_εik_<br>_Nik_<br>�<br><br>|
|NCPF/1|1<br>4<sup>_Nij_</sup><br>�<br>_k_<br>( <sup>_εik_</sup><br>_Nik_ <sup>+</sup> <sup>_εjk_</sup><br>_Njk_ <sup>)</sup>|_Ni_<br>�<br>_εii_<br>_Nii_ <sup>+ �</sup><br>_k_<br>_εik_<br>_Nik_<br>�|
|NCPF/2|_Nij_<br>_εij_<br>_Nij_<br><br>|2_Ni _<sup>_εii_</sup><br>_Nii_|
|NCPF/3|_Nij_<br>�<br>_−_<sup>_εij_</sup><br>_Nij_ <sup>+</sup> <sup>1</sup><br>2<br>�<br>_k_<br>( <sup>_εik_</sup><br>_Nik_ <sup>+</sup> <sup>_εjk_</sup><br>_Njk_ <sup>)</sup><br>�|2_Ni_<br>�<br>_k_<br>_εik_<br>_Nik_|
|ACPF|2<br>_n_<sup>_E_C</sup>|2<br>_n_<sup>_E_C</sup><br><br>|
|ACPF/2|2<br>_n_<sup>_E_C</sup>|�<br>1_−_<sup>(</sup><sup>_n−_3)(</sup><sup>_n−_2)</sup><br>_n_(_n−_1)<br>�<br>_E_C|
|NACPF|2<br>_n_<sup>_E_C</sup><br><br>|4<br>_n_<sup>_E_C</sup><br><br>|
|AQCC|�<br>1_−_<sup>(</sup><sup>_n−_3)(</sup><sup>_n−_2)</sup><br>_n_(_n−_1)<br>�<br>_E_C|�<br>1_−_<sup>(</sup><sup>_n−_3)(</sup><sup>_n−_2)</sup><br>_n_(_n−_1)<br>�<br>_E_C|

The QCISD method requires some slight modifications. We found it most convenient to think about the effect of the nonlinear terms as a “dressing” of the integrals occurring in equations (3.140) and (3.141). This attitude is close to the recent arguments of Heully and Malrieu and may even open interesting new routes towards the calculation of excited states and the incorporation of connected triple excitations.[430] The dressed integrals are given by: 

<!-- Start of picture text -->
F ¯ ik =  Fik  + � � C il  � 2 K kl − K kl +�� (3.146)<br>l<br><!-- End of picture text -->

<!-- Start of picture text -->
F ¯ ab =  Fab − � � C kl  � 2 K kl − K kl +�� ab (3.147)<br>kl<br><!-- End of picture text -->

<!-- Start of picture text -->
F ¯ kc =  Fkc  + � �2 K kl − K kl +� C l (3.148)<br>l<br><!-- End of picture text -->

<!-- Start of picture text -->
K ¯ kl ij =  K kl ij + � K kl T kl +� (3.149)<br>K ¯ ab ij =  K ab ij + � k � C ik � K kj − 1 2 K jk � +  C ki K kj � ab (3.150)<br><!-- End of picture text -->

<!-- Start of picture text -->
J ¯ ab ij =  J ab ij + � � C ki K jk � ab (3.151)<br>k<br><!-- End of picture text -->

The CCSD method can be written in a similar way but requires 15 additional terms that we do not document here. They may be taken conveniently from our paper about the LPNO-CCSD method [431]. 

A somewhat subtle point concerns the definition of the shifts in making the transition from spin-orbitals to spatial orbitals. For example, the CEPA/2 shift becomes in the generator state formalism: 

<!-- Start of picture text -->
− �˜Φ ab ij | ∆ ij| Ψ � =  Cab ij � 31 ε ij αα + 2 3 ε ij αβ � +  Cba ij � − 1 3 ε ij αα + 1 3 ε ij αβ � (3.152)<br><!-- End of picture text -->

(Φ<sup>˜</sup><sup>_ab_</sup> _ij_<sup>isacontravariantconfigurationstatefunction,seePulay</sup><sup>_etal_.[423].Theparallelandantiparallelspinpair</sup> energies are given by: 

<!-- Start of picture text -->
ε αα ij = 1 2 � � Kab ij − K ba ij �� Cab ij − C ba ij � (3.153)<br>ab<br><!-- End of picture text -->

<!-- Start of picture text -->
ε αβ ij = 1 2 � Kab ij C ab ij (3.154)<br>ab<br><!-- End of picture text -->

This formulation would maintain the exact equivalence of an orbital and a spin-orbital based code. Only in the (unrealistic) case that the parallel and antiparallel pair correlation energies are equal the CEPA/2 shift of Table 3.47 arise. However, we have not found it possible to maintain the same equivalence for the CPF method since the electron pairs defined by the generator state formalism are a combination of parallel and antiparallel spin pairs. In order to maintain the maximum degree of internal consistency we have therefore decided to follow the proposal of Ahlrichs and co-workers and use the topological matrix _TP Q_ in equation (3.135) and the equivalents thereof in the CEPA and CPF methods that we have programmed. 

### **Open-Shell Equations** 

We have used a non-redundant set of three spin cases ( _αα_ , _ββ_ , _αβ_ ) for which the doubles amplitudes are optimized separately. The equations in the spin-unrestricted formalism are straightforwardly obtained from the corresponding spin orbital equations by integrating out the spin. For implementing the unrestricted QCISD and CCSD method, we applied the same strategy (dressed integrals) as in the spin-restricted case. The resulting equations are quite cumbersome and will not be shown here explicitly [432]. 

Note that the definitions of the spin-unrestricted CEPA shifts differ from those of the spin-restricted formalism described above (see Kollmar et al. [432]). Therefore, except for CEPA/1 and VCEPA/1 (and of course CEPA/0), for which the spin-adaptation of the shift can be done in a consistent way, CEPA calculations of closed-shell molecules yield slightly different energies for the spin-restricted and spin-unrestricted versions. Since variant 1 is also the most accurate among the various CEPA variants [433], we recommend to use variant 1 for coupled-pair type calculations. For the variants 2 and 3, reaction energies of reactions involving closed-shell and open-shell molecules simultaneously should be calculated using the spin-unrestricted versions only. 

A subtle point for open-shell correlation methods is the choice of the reference determinant [434]. Single reference correlation methods only yield reliable results if the reference determinant already provides a good description of the systems electronic structure. However, an UHF reference wavefunction suffers from spin-contamination which can spoil the results and lead to convergence problems. This can be avoided if quasi-restricted orbitals (QROs) are used [408, 430] since the corresponding zeroth-order wavefunction is an eigenfunction of the _S_<sup>ˆ2</sup> operator and thus, no severe spin-contamination will appear. The coupled-pair and coupled-cluster equations will be still solved in a spinunrestricted formalism but the energy will be slightly higher compared to the results obtained with a spin-polarized UHF reference determinant. Furthermore, especially for more difficult systems like e.g. transition metal complexes, it is often advantageous to use Kohn-Sham (KS) orbitals instead of HF orbitals. 

## **3.12.2 Basic Usage** 

The coupled-cluster and CI methods in orca_mdci are available for RHF and UHF references. The implementation is fairly efficient and suitable for large-scale calculations. The most elementary use of this module is fairly simple. 

! METHOD _# where METHOD is: # CCSD CCSD(T) QCISD QCISD(T) CPF/n NCPF/n CEPA/n NCEPA/n # (n=1,2,3 for all variants) ACPF NACPF AQCC CISD_ ! AOX-METHOD _# computes contributions from integrals with 3- and 4-external # labels directly from AO integrals that are pre-stored in a # packed format suitable for efficient processing_ ! AO-METHOD _# computes contributions from integrals with 3- and 4-external # labels directly from AO integrals. Can be done for integral # direct and conventional runs. In particular, the conventional # calculations can be very efficient_ ! MO-METHOD (this is the default) _# performs a full four index integral transformation. This is # also often a good choice_ ! RI-METHOD _# selects the RI approximation for all integrals. Rarely advisable_ ! RI34-METHOD _# selects the RI approximation for the integrals with 3- and 4- # external labels # # The module has many additional options that are documented # later in the manual._ ! RCSinglesFock ! RIJKSinglesFock ! NoRCSinglesFock ! NoRIJKSinglesFock _# Keywords to select the way the so-called singles Fock calculation # is evaluated. The first two keywords turn on, the second two turn off # RIJCOSX or RIJK, respectively._ 

### ℹ **Note** 

- The same FrozenCore options as for MP2 are applied in the MDCI module. 

- Since ORCA 4.2, an additional term, called “4th-order doubles-triples correction” is considered in openshell CCSD(T). To reproduce previous results, one should use a keyword, %mdci Include_4thOrder_DT_in_Triples false 

- end 

- • The MDCI module cannot deal with systems without alpha virtual orbitals, even if there are beta virtual orbitals. Normally this only happens when the user uses minimal basis sets. 

The computational effort for these methods is high — O(N<sup>6</sup> ) for all methods and O(N<sup>7</sup> ) if the triples correction is to be computed (calculations based on an unrestricted determinant are roughly 3 times more expensive than closed-shell calculations and approximately six times more expensive if triple excitations are to be calculated). This restricts the calculations somewhat: on presently available PCs 300–400 basis functions are feasible and if you are patient and stretch it to the limit it may be possible to go up to 500–600; if not too many electrons are correlated maybe even up to 800–900 basis functions (when using AO-direct methods). 

### 💡 **Tip** 

- For calculations on small molecules and large basis sets the MO-METHOD option is usually the most efficient; say perhaps up to about 300 basis functions. For integral conventional runs, the AO-METHOD may even more efficient. 

- For large calculations (>300 basis functions) the AO-METHOD option is a good choice. If, however, you use very deeply contracted basis sets such as ANOs these calculations should be run in the integral conventional mode. 

- AOX-METHOD is usually slightly less efficient than MO-METHOD or AO-METHOD. 

- RI-METHOD is seldom the most efficient choice. If the integral transformation time is an issue than you can select %mdci trafotype trafo_ri or choose RI-METHOD and then %mdci kcopt kc_ao. 

- Regarding the singles Fock keywords (RCSinglesFock, etc.), the program usually decides which method to use to evaluate the singles Fock term. For more details on the nature of this term, and options related to its evaluation, see _The singles Fock term_ . 

To put this into perspective, consider a calculation on serine with the cc-pVDZ basis set — a basis on the lower end of what is suitable for a highly correlated calculation. The time required to solve the equations is listed in Table 3.48. We can draw the following conclusions: 

- As long as one can store the integrals and the I/O system of the computer is not the bottleneck, the most efficient way to do coupled-cluster type calculations is usually to go via the full transformation (it scales as O(N<sup>5</sup> ) whereas the later steps scale as O(N<sup>6</sup> ) and O(N<sup>7</sup> ) respectively). 

- AO-based coupled-cluster calculations are not much inferior. For larger basis sets (i.e. when the ratio of virtual to occupied orbitals is larger), the computation times will be even more favorable for the AO based implementation. The AO direct method uses much less disk space. However, when you use a very expensive basis set the overhead will be larger than what is observed in this example. Hence, conventionally stored integrals — if affordable — are a good choice. 

- AOX-based calculations run at essentially the same speed as AO-based calculations. Since AOX-based calculations take four times as much disk space, they are pretty much outdated and the AOX implementation is only kept for historical reasons. 

- RI-based coupled-cluster methods are significantly slower. There are some disk space savings, but the computationally dominant steps are executed less efficiently. 

- CCSD is at most 10% more expensive than QCISD. With the latest AO implementation the awkward coupledcluster terms are handled efficiently. 

- CEPA is not much more than 20% faster than CCSD. In many cases CEPA results will be better than CCSD and then it is a real saving compared to CCSD(T), which is the most rigorous. 

- If triples are included practically the same comments apply for MO versus AO based implementations as in the case of CCSD. 

ORCA is quite efficient in this type of calculation, but it is also clear that the range of application of these rigorous methods is limited as long as one uses canonical MOs. ORCA implements novel variants of the so-called local coupled-cluster method which can calculate large, real-life molecules in a linear scaling time. This will be addressed in Sec. _Local correlation (DLPNO)_ . 

Table 3.48: Computer times (minutes) for solving the coupled-cluster/coupled-pair equations for Serine (cc-pVDZ basis set) 

|Method|SCFMode|Time(min)|
|---|---|---|
|**MO-CCSD**|Conv|38.2|
|**AO-CCSD**|Conv|47.5|
|**AO-CCSD**|Direct|50.8|
|**AOX-CCSD**|Conv|48.7|
|**RI-CCSD**|Conv|64.3|
|**AO-QCISD**|Conv|44.8|
|**AO-CEPA/1**|Conv|40.5|
|**MO-CCSD(T)**|Conv|147.0|
|**AO-CCSD(T)**|Conv|156.7|

All of these methods are designed to cover dynamic correlation in systems where the Hartree-Fock determinant dominates the wavefunctions. The least attractive of these methods is CISD which is not size-consistent and therefore practically useless. The most rigorous are CCSD(T) and QCISD(T). The former is perhaps to be preferred, since it is more stable in difficult situations.<sup>3</sup> One can get highly accurate results from such calculations. However, one only gets this accuracy in conjunction with large basis sets. It is perhaps not very meaningful to perform a CCSD(T) calculation with a double-zeta basis set (see Table 3.49). The very least basis set quality required for meaningful results would perhaps be something like def2-TZVP(-f) or preferably def2-TZVPP (cc-pVTZ, ano-pVTZ). For accurate results quadruple-zeta and even larger basis sets are required and at this stage the method is restricted to rather small systems. 

Let us look at the case of the potential energy surface of the N2 molecule. We study it with three different basis sets: TZVP, TZVPP and QZVP. The input is the following: 

! TZVPP CCSD(T) %paras R= 1.05,1.13,8 end * xyz 0 1 N 0 0 0 N 0 0 {R} * 

For even higher accuracy we would need to introduce relativistic effects and - in particular - turn the core correlation on.<sup>4</sup> 

Table 3.49: Computed spectroscopic constants of N2 with coupled-cluster methods. 

|Method|Basis set|R**e** (pm)|_ω_**e** (cm<sup>_−_</sup><sup>**1**</sup>)|_ω_**e**x**e** (cm<sup>_−_</sup><sup>**1**</sup>)|
|---|---|---|---|---|
|CCSD(T)|SVP|111.2|2397|14.4|
||TZVP|110.5|2354|14.9|
||TZVPP|110.2|2349|14.1|
||QZVP|110.0|2357|14.3|
||ano-pVDZ|111.3|2320|14.9|
||ano-pVTZ|110.5|2337|14.4|
||ano-pVQZ|110.1|2351|14.5|
|**CCSD**|QZVP|109.3|2437|13.5|
|**Exp**||**109.7**|**2358.57**|**14.32**|

One can see from Table 3.49 that for high accuracy - in particular for the vibrational frequency - one needs both - the connected triple-excitations and large basis sets (the TZVP result is fortuitously good). While this is an isolated example, the conclusion holds more generally. If one pushes it, CCSD(T) has an accuracy (for reasonably wellbehaved systems) of approximately 0.2 pm in distances, <10 cm<sup>_−_1</sup> for harmonic frequencies and a few kcal/mol for 

> 3 The exponential of the T1 operator serves to essentially fully relax the orbitals of the reference wavefunction. This is not included in the QCISD model that only features at most a linear T1T2 term in the singles residuum. Hence, if the Hartree-Fock wavefunction is a poor starting point but static correlation is not the main problem, CCSD is much preferred over QCISD. This is not uncommon in transition metal complexes. 

> 4 Note that core correlation is not simply introduced by including the core orbitals in the correlation problem. In addition, special correlation core-polarization functions are needed. They have been standardized for a few elements in the cc-pCVxZ (X=D,T,Q,5,6) basis sets. 

atomization energies.<sup>5</sup> It is also astonishing how well the Ahlrichs basis sets do in these calculations — even slightly better than the much more elaborate ANO bases. 

### ℹ **Note** 

The quality of a given calculation is not always high because it carries the label “coupled-cluster”. Accurate results are only obtained in conjunction with large basis sets and for systems where the HF approximation is a good 0<sup>_th_</sup> order starting point. 

### **Frozen Core Options** 

In coupled-cluster calculations the Frozen Core (FC) approximation is applied by default. This implies that the core electrons are not included in the correlation treatment, since the inclusion of dynamic correlation in the core electrons usually affects relative energies insignificantly. 

The frozen core option can be switched on or off with ! FrozenCore or ! NoFrozenCore in the simple input. More information and further options are given in section _Frozen Core Options_ and in section _Including (semi)core orbitals in the correlation treatment_ . 

### **The singles Fock term** 

In most MDCI calculations, there is an intermediate, which resembles closely to the SCF Fock matrix, and similar methods are available to efficiently calculate it. In the followings, a short discussion will be given of the so-called singles Fock term, which in the closed shell case has the form 

<!-- Start of picture text -->
G ( t 1) pq = � t j b (2( pq|jb )  − ( pj|qb )) = � c p µ c ν q G ( t 1) µν,<br>jb µν<br><!-- End of picture text -->

The singles Fock matrix can be obtained via transformation from its counterpart ( _G_ ( **t** 1) _µν_ ) in the atomic orbital (AO) basis 

<!-- Start of picture text -->
G ( t 1) µν = � t j b (2( µν|jb )  − ( µj|νb )) = � P ( t 1) κτ (2( µν|κτ )  − ( µκ|ντ )) , (3.155)<br>jb κτ<br><!-- End of picture text -->

where 

<!-- Start of picture text -->
P ( t 1) κτ = � t j b c κ j cb τ<br>jb<br><!-- End of picture text -->

is the analogue of the SCF density matrix for the singles Fock case. For the singles Coulomb ( _J_ ( **t** 1) _µν_ ) case, the density may be symmetrized ( _P_<sup>˜</sup> ( **t** 1) _κτ_ = _P_ ( **t** 1) _κτ_ + _P_ ( **t** 1) _τκ_ ), and one may use the resolution of identity approximation 

<!-- Start of picture text -->
J ( t 1) µν = � P ˜( t 1) κτ ( µν|κτ )  ≈ � � P ˜( t 1) κτ ( µν|r 12 − 1 |A ) V AB − 1( B|r 12 − 1 |κτ ) ,<br>κτ AB κτ<br><!-- End of picture text -->

where _A, B_ are elements of the RI/DF auxiliary fitting basis. Note that the factor of 2 in ((3.155)) is taken care of by symmetrization. Since we are using a symmetric density, we may use the same efficient routine to evaluate the singles Coulomb term as in the SCF case, see _RI-J_ and _Split-RI-J_ . 

For the exchange case ( _K_ ( **t** 1) _µν_ ), one possibility is to use the COSX approximation (see _RIJCOSX_ ) 

<!-- Start of picture text -->
K ( t 1) µν = � P ( t 1) κτ ( µκ|ντ )  ≈ � Qµg � Aντ ( r g ) � P ( t 1) κτ Xκg,<br>κτ g τ κ<br><!-- End of picture text -->

The COSX routine is able to deal with asymmetric densities as well, and thus, it can be used here similar to the SCF case. 

> 5 However, in recent years it became more evident that even CCSD(T) achieves its high apparent accuracy through error cancellations. The full CCSDT method (triples fully included) usually performs worse than CCSD(T). The reason is that the (T) correction undershoots the effects of the triples to some extent and thereby compensates for the neglect of connected quadruple excitations. For very high accuracy quantum chemistry, even these must be considered. The prospects for treating chemically more relevant molecules with such methods is not particularly bright for the foreseeable future… 

The other possibility is to use RI for exchange (RIK), 

<!-- Start of picture text -->
K ( t 1) µν = � c j κ C ( t 1) j τ ( µκ|ντ )  ≈ �( µj|r 12 − 1 |A ) V AB − 1( B|r 12 − 1 |ν ˜ j ) ,<br>jκτ jAB<br><!-- End of picture text -->

where 

<!-- Start of picture text -->
C ( t 1) j τ = � t j b c τ b ,<br>b<br><!-- End of picture text -->

and the<sup>˜</sup> _j_ is an “orbital” transformed using _C_ ( **t** 1). 

Using these approximations, there are two approximations for the total singles Fock term, RIJCOSX called by the simple keyword RCSinglesFock and RIJK called by RIJKSinglesFock, see _Basic Usage_ . For canonical and LPNO methods, by default the program chooses the same approximation used in the SCF calculation. DLPNO2013 uses RIJCOSX by default, while in DLPNO, the singles Fock term is also evaluated using PNOs via SinglesFockUsePNOs, see _Local correlation (DLPNO)_ . This behavior can also be changed by keywords in the method block. 

%method RIJKSinglesFock 1 # 0 false, 1 true RCSinglesFock 0 # 0 false, 1 true end 

## **3.12.3 Coupled-Cluster Densities** 

If one is mainly accustomed to Hartree-Fock or DFT calculations, the calculation of the density matrix is more or less a triviality and is automatically done together with the solution of the self-consistent field equations. Unfortunately, this is not the case in coupled-cluster theory (and also not in MP2 theory). The underlying reason is that in coupledcluster theory, the expansion of the exponential _e_<sup>_T_ˆ</sup> in the expectation value 

<!-- Start of picture text -->
Dpq = ⟨ Ψ |E p q| Ψ ⟩ = ⟨e  ˆ T  Ψ0 |E p q|e  ˆ T  Ψ0 ⟩<br>⟨ Ψ | Ψ ⟩ ⟨e T ˆ Ψ0 |e T ˆ Ψ0 ⟩<br><!-- End of picture text -->

only terminates if all possible excitation levels are exhausted, i.e., if all electrons in the reference determinant Ψ0 (typically the HF determinant) are excited from the space of occupied to the space of virtual orbitals (here _Dpq_ denotes the first order density matrix, _Ep_<sup>_q_arethespintracedsecondquantizedorbitalreplacementoperators,and</sup> _T_ ˆ is the cluster operator). Hence, the straightforward application of these equations is far too expensive. It is, however, possible to expand the exponential and only keep the linear term. This then defines a linearized density which coincides with the density that one would calculate from linearized coupled-cluster theory (CEPA/0). The difference to the CEPA/0 density is that converged coupled-cluster amplitudes are used for its evaluation. This density is straightforward to compute and the computational effort for the evaluation is very low. Hence, this is a density that can be easily produced in a coupled-cluster run. It is not, however, what coupled-cluster aficionados would accept as a density. 

The subject of a density in coupled-cluster theory is approached from the viewpoint of response theory. Imagine one adds a perturbation of the form 

<!-- Start of picture text -->
H ( λ ) =  λ � pq h pq λ E p q<br><!-- End of picture text -->

to the Hamiltonian. Then it is always possible to cast the first derivative of the total energy in the form: 

<!-- Start of picture text -->
dE<br>D (response) h λ<br>dλ = � pq pq<br>pq<br><!-- End of picture text -->

This is a nice result. The quantity _Dpq_<sup>(response)</sup> is the so-called response density. In the case of CC theory where the energy is not obtained by variational optimization of an energy functional, the energy has to be replaced by a Lagrangian reading as follows: 

<!-- Start of picture text -->
LCC =  ⟨ Φ0 |H ¯ | Φ0 ⟩ + � λη⟨ Φ η|H ¯ | Φ0 ⟩ + � faizai<br>η ai<br><!-- End of picture text -->

Here _⟨_ Φ _η|_ denotes any excited determinant (singly, doubly, triply, ….). There are two sets of Lagrange multipliers: the quantities _zai_ that guarantee that the perturbed wavefunction fulfills the Hartree-Fock conditions by making 

the off-diagonal Fock matrix blocks zero and the quantities _λη_ that guarantee that the coupled-cluster projection equations for the amplitudes are fulfilled. If both sets of conditions are fulfilled then the coupled-cluster Lagrangian simply evaluates to the coupled-cluster energy. The coupled-cluster Lagrangian can be made stationary with respect to the Lagrangian multipliers _zai_ and _λη_ . The response density is then defined through: 

<!-- Start of picture text -->
dLCC<br>= D (response) h λ<br>dλ � pq pq<br>pq<br><!-- End of picture text -->

The density _Dpq_ appearing in this equation does not have the same properties as the density that would arise from an expectation value. For example, the response density can have eigenvalues lower than 0 or larger than 2. In practice, the response density is, however, the best “density” there is for coupled-cluster theory. 

Unfortunately, the calculation of the coupled-cluster response density is quite involved because additional sets of equations need to be solved in order to determine the _zai_ and _λη_ . If only the equations for _λη_ are solved one speaks of an “unrelaxed” coupled-cluster density. If both sets of equations are solved, one speaks of a “relaxed” coupledcluster density. For most intents and purposes, the orbital relaxation effects incorporated into the relaxed density are small for a coupled-cluster density. This is so, because the coupled-cluster equations contain the exponential of the single excitation operator _e_<sup>_T_ˆ1</sup> = exp(<sup>�</sup> _ai_<sup>_t_</sup> _a_<sup>_iE_</sup> _i_<sup>_a_).Thisbringsinmostoftheeffectsoforbitalrelaxation.Infact,</sup> replacing the _T_<sup>ˆ</sup> 1 operator by the operator _κ_ ˆ =<sup>�</sup> _ai_<sup>_κ_</sup> _a_<sup>_i_(</sup><sup>_E_</sup> _i_<sup>_a−E_</sup> _a_<sup>_i_) would provide all of the orbital relaxation thus</sup> leading to “orbital optimized coupled-cluster theory” (OOCC). 

Not surprisingly, the equations that determine the coefficients _λη_ (the Lambda equations) are as complicated as the coupled-cluster amplitude equations themselves. Hence, the calculation of the unrelaxed coupled-cluster density matrix is about twice as expensive as the calculation of the coupled-cluster energy (but not quite as with proper program organization terms can be reused and the Lambda equations are linear equations that converge somewhat better than the non-linear amplitude equations). 

ORCA features the calculation of the unrelaxed coupled-cluster density on the basis of the Lambda equations for closed- and open-shell systems. If a fully relaxed coupled-cluster density is desired then ORCA still features the orbital-optimized coupled-cluster doubles method (OOCCD). This is not exactly equivalent to the fully relaxed CCSD density matrix because of the operator ˆ _κ_ instead of _T_<sup>ˆ</sup> 1. However, results are very close and orbital optimized coupledcluster doubles is the method of choice if orbital relaxation effects are presumed to be large. 

In terms of ORCA keywords, the coupled-cluster density is obtained through the following keywords: 

_# # coupled-cluster density #_ %mdci density none linearized unrelaxed orbopt end 

which will work together with CCSD or QCISD (QCISD and CCSD are identical in the case of OOCCD because of the absence of single excitations). Note, that an unrelaxed density for CCSD(T) is NOT available. 

Instead of using the density option “orbopt” in the mdci-block, OOCCD can also be invoked by using the keyword: 

! OOCCD 

A perturbative triples correction to the OOCCD energy can be requested by the !OOCCD(T) simple keyword. Note that this is currently limited to the RHF case. 

! OOCCD(T) 

## **3.12.4 Static versus Dynamic Correlation** 

Let us look at an “abuse” of the single reference correlation methods by studying (very superficially) a system which is not well described by a single HF determinant. This already occurs for the twisting of the double bond of C2H4. At a 90<sup>_◦_</sup> twist angle the system behaves like a diradical and should be described by a multireference method (see section _Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS/ORMAS)_ ) 

Fig. 3.8: A rigid scan along the twisting coordinate of C2H4. The inset shows the T1 diagnostic for the CCSD calculation. 

As can be seen in Fig. 3.8, there is a steep rise in energy as one approaches a 90<sup>_◦_</sup> twist angle. The HF curve is actually discontinuous and has a cusp at 90<sup>_◦_</sup> . This is immediately fixed by a simple CASSCF(2,2) calculation which gives a smooth potential energy surface. Dynamic correlation is treated on top of the CASSCF(2,2) method with the MRACPF approach as follows: 

_# # twisting the double bond of C2H4 #_ ! SV(P) def2-TZVP/C SmallPrint NoPop MRACPF %casscf nel 2 norb 2 mult 1 nroots 1 TrafoStep RI end %mrci tsel 1e-10 tpre 1e-10 end %method scanguess pmodel end %paras R= 1.3385 Alpha=0,180,18 end * int 0 1 C 0 0 0 0 0 0 C 1 0 0 {R} 0 0 H 1 2 0 1.07 120 0 H 1 2 3 1.07 120 180 H 2 1 3 1.07 120 {Alpha} H 2 1 3 1.07 120 {Alpha+180} * 

This is the reference calculation for this problem. One can see that the RHF curve is far from the MRACPF reference but the CASSCF calculation is very close. Thus, dynamic correlation is not important for this problem! It only appears to be important since the RHF determinant is such a poor choice. The MP2 correlation energy is insufficient in order to repair the RHF result. The CCSD method is better but still falls short of quantitative accuracy. Finally, the CCSD(T) curve is very close the MRACPF. This even holds for the total energy (inset of Fig. 3.9) which does not deviate by more than 2–3 mEh from each other. Thus, in this case one uses the powerful CCSD(T) method in an inappropriate way in order to describe a system that has multireference character. Nevertheless, the success of CCSD(T) shows how stable this method is even in tricky situations. The “alarm” bell for CCSD and CCSD(T) is the so-called “T1-diagnostic”<sup>6</sup> that is also shown in Fig. 3.9. A rule of thumb says, that for a value of the diagnostic of larger than 0.02 the results are not to be trusted. In this calculation we have not quite reached this critical point although the T1 diagnostic blows up around the 90<sup>_◦_</sup> twist. 

Fig. 3.9: Comparison of the CCSD(T) and MRACPF total energies of the C2H4 along the twisting coordinate. The inset shows the difference E(MRACPF)-E(CCSD(T)). 

The computational cost (disregarding the triples) is such that the CCSD method is the most expensive followed by QCISD ( _∼_ 10% cheaper) and all other methods (about 50% to a factor of two cheaper than CCSD). The most accurate method is generally CCSD(T). However, this is not so clear if the triples are omitted and in this regime the coupled pair methods (in particular CPF/1 and NCPF/1<sup>7</sup> ) can compete with CCSD. 

Let us look at the same type of situation from a slightly different perspective and dissociate the single bond of F2. As is well known, the RHF approximation fails completely for this molecule and predicts it to be unbound. Again we use a much too small basis set for quantitative results but it is enough to illustrate the principle. 

We first generate a “reference” PES with the MRACPF method: 

! def2-SV def2-SVP/C MRACPF %casscf nel 2 norb 2 (continues on next page) 

> 6 It is defined as _∥T_ 1 _∥_ / _N_ 1/2 where T1 are the singles amplitudes and N the number of correlated electrons. The original reference is [465] 

> 7 The “N” methods have been suggested by [466] and are exclusive to ORCA. Please note that our NCPF/1 is different from the MCPF method in the literature [419]. The original CPF method — which we prefer — is from [416]; see also [467] for a nice review about the coupled pair approaches and the underlying philosophy. 

<!-- Start of picture text -->
(continued from previous page)<br>nroots 1<br>mult 1<br>end<br>%mrci tsel 1e-10<br>tpre 1e-10<br>end<br>%paras R= 3.0,1.3,35<br>end<br>* xyz 0 1<br>F 0 0 0<br>F 0 0 {R}<br>*<br><!-- End of picture text -->

Note that we scan from outward to inward. This helps the program to find the correct potential energy surface since at large distances the _σ_ and _σ_<sup>_∗_</sup> orbitals are close in energy and fall within the desired 2 _×_ 2 window for the CASSCF calculation (see section _Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS/ORMAS)_ ). Comparing the MRACPF and CASSCF curves it becomes evident that the dynamic correlation brought in by the MRACPF procedure is very important and changes the asymptote (loosely speaking the binding energy) by almost a factor of two (see Fig. 3.10). Around the minimum (roughly up to 2.0 Å) the CCSD(T) and MRACPF curves agree beautifully and are almost indistinguishable. Beyond this distance the CCSD(T) calculation begins to diverge and shows an unphysical behavior while the multireference method is able to describe the entire PES up to the dissociation limit. The CCSD curve is qualitatively OK but has pronounced quantitative shortcomings: it predicts a minimum that is much too short and a dissociation energy that is much too high. Thus, already for this rather “simple” molecule, the effect of the connected triple excitations is very important. Given this (rather unpleasant) situation, the behavior of the much simpler CEPA method is rather satisfying since it predicts a minimum and dissociation energy that is much closer to the reference MRACPF result than CCSD or CASSCF. It appears that in this particular case CEPA/1 and CEPA/2 predict the correct result. 

Fig. 3.10: Potential energy surface of the F2 molecule calculated with some single-reference methods and compared to the MRACPF reference. 

## **3.12.5 Basis Sets for Correlated Calculations. The case of ANOs.** 

In HF and DFT calculations the generation and digestion of the two-electron repulsion integrals is usually the most expensive step of the entire calculation. Therefore, the most efficient approach is to use loosely contracted basis sets with as few primitives as possible — the Ahlrichs basis sets (SVP, TZVP, TZVPP, QZVP, def2-TZVPP, def2QZVPP) are probably the best in this respect. Alternatively, the polarization-consistent basis sets pc-1 through pc-4 could be used, but they are only available for H-Ar. For large molecules such basis sets also lead to efficient prescreening and consequently efficient calculations. 

This situation is different in highly correlated calculations such as CCSD and CCSD(T) where the effort scales steeply with the number of basis functions. In addition, the calculations are usually only feasible for a limited number of basis functions and are often run in the integral conventional mode, since high angular momentum basis functions are present and these are expensive to recompute all the time. Hence, a different strategy concerning the basis set design seems logical. It would be good to use as few basis functions as possible but make them as accurate as possible. This is compatible with the philosophy of atomic natural orbital (ANO) basis sets. Such basis sets are generated from correlated atomic calculations and replicate the primitives of a given angular momentum for each basis function. Therefore, these basis sets are deeply contracted and expensive but the natural atomic orbitals form a beautiful basis for molecular calculations. In ORCA an accurate and systematic set of ANOs (ano-pV _n_ Z, _n_ = D, T, Q, 5 is incorporated). A related strategy underlies the design of the correlation-consistent basis sets (cc-pV _n_ Z, _n_ = D, T, Q, 5, 6,…) that are also generally contracted except for the outermost primitives of the “principal” orbitals and the polarization functions that are left uncontracted. 

Let us study this subject in some detail using the H2CO molecule at a standard geometry and compute the SCF and correlation energies with various basis sets. In judging the results one should view the total energy in conjunction with the number of basis functions and the total time elapsed. Looking at the data in the Table below, it is obvious that the by far lowest SCF energies for a given cardinal number (2 for double-zeta, 3 for triple zeta and 4 for quadruple-zeta) are provided by the ANO basis sets. Using specially optimized ANO integrals that are available since ORCA 2.7.0, 

the calculations are not even much more expensive than those with standard basis sets. Obviously, the correlation energies delivered by the ANO bases are also the best of all 12 basis sets tested. Hence, ANO basis sets are a very good choice for highly correlated calculations. The advantages are particularly large for the early members (DZ/TZ). 

Table 3.50: Comparison of various basis sets for highly correlated calculations 

|Basis set|No. Basis Fcns|E(SCF)|E**C**(CCSD(T))|E**tot**(CCSD(T))|Total Time|
|---|---|---|---|---|---|
|cc-pVDZ|38|-113.876184|-0.34117952|-114.217364|2|
|cc-pVTZ|88|-113.911871|-0.42135475|-114.333226|40|
|cc-pVQZ|170|-113.920926|-0.44760332|-114.368529|695|
|def2-SVP|38|-113.778427|-0.34056109|-114.118988|2|
|def2-TZVPP|90|-113.917271|-0.41990287|-114.337174|46|
|def2-QZVPP|174|-113.922738|-0.44643753|-114.369175|730|
|pc-1|38|-113.840092|-0.33918253|-114.179274|2|
|pc-2|88|-113.914256|-0.41321906|-114.327475|43|
|pc-3|196|-113.922543|-0.44911659|-114.371660|1176|
|ano-pVDZ|38|-113.910571|-0.35822337|-114.268795|12|
|ano-pVTZ|88|-113.920389|-0.42772994|-114.348119|113|
|ano-pVQZ|170|-113.922788|-0.44995355|-114.372742|960|

Fig. 3.11: Error in Eh for various basis sets for highly correlated calculations relative to the ano-pVQZ basis set. 

Let us look at one more example in Table 3.51: the optimized structure of the N2 molecule as a function of basis set using the MP2 method _(these calculations are a bit older from the time when the ano-pVnZ basis sets did not yet exist. Today, the ano-pVnZ would be preferred)_ . 

The highest quality basis set here is QZVP and it also gives the lowest total energy. However, this basis set contains up to g-functions and is very expensive. Not using g-functions and a set of f-functions (as in TZVPP) has a noticeable effect on the outcome of the calculations and leads to an overestimation of the bond distance of 0.2 pm — a small change but for benchmark calculations of this kind still significant. The error made by the TZVP basis set that lacks the second set of d-functions on the bond distance, binding energy and ionization potential is surprisingly small even though the deletion of the second d-set “costs” more than 20 mEh in the total energy as compared to TZV(2d,2p), and even more compared to the larger TZVPP. 

A significant error on the order of 1 – 2 pm in the calculated distances is produced by smaller DZP type basis sets, which underlines once more that such basis sets are really too small for correlated molecular calculations — the ANO-DZP basis sets are too strongly biased towards the atom, while the “usual” molecule targeted DZP basis sets like SVP have the d-set designed to cover polarization but not correlation (the correlating d-functions are steeper than 

the polarizing ones). The performance of the very economical SVP basis set should be considered as very good, and (a bit surprisingly) slightly better than cc-pVDZ despite that it gives a higher absolute energy. 

Essentially the same picture is obtained by looking at the (uncorrected for ZPE) binding energy calculated at the MP2 level – the largest basis set, QZVP, gives the largest binding energy while the smaller basis sets underestimate it. The error of the DZP type basis sets is fairly large ( _≈_ 2 eV) and therefore caution is advisable when using such bases. 

Table 3.51: Comparison of various basis sets for correlated calculations. 

|Basis set|R**eq** (pm)|E(2N-N**2**) (eV)|IP(N/N<sup>+</sup>) (eV)|E(MP2) (Eh)|
|---|---|---|---|---|
|SVP|112.2|9.67|14.45|**-109.1677**|
|cc-pVDZ|112.9|9.35|14.35|**-109.2672**|
|TZVP|111.5|10.41|14.37|**-109.3423**|
|TZV(2d,2p)|111.4|10.61|14.49|**-109.3683**|
|TZVPP|111.1|10.94|14.56|**-109.3973**|
|QZVP|110.9|11.52|14.60|**-109.4389**|

## **3.12.6 The Coupled Cluster S-Diagnostic** 

There have been a number of diagnostic proposed for coupled cluster calculations that are designed to indicate “multireference” character. Unfortunately, the most widely used of them is the “T1-diagnostic”. We have argued for a long time, that the T1-diagnostic has nothing to do with multi-reference character. Rather, it measures the extent of orbital relaxation in the dynamic correlation field. While this is a measure of how good or bad the Hartree-Fock approximation works for the given system, it is expressis verbis NOT related to the multi-configuration character that the CC wavefunction may or may not want to emulate. For a discussion of what we consider as multi-reference versus single-reference character, please consult the paper by Izsak et al. 

ORCA has an alternative coupled cluster diagnostic, known as the “S-diagnostic” that was introduced by Perdersen et al. This diagnostic does indeed measure multi-reference character. It is available for canonical RHF and UHF CCSD and is invoked by 

%mdci DoSDiagnostic true end 

### **Relevant Papers:** 

1. Liakos, D. G.; Neese, F. Interplay of Correlation and Relativistic Effects in Correlated Calculations on Transition-Metal Complexes: The Cu₂O₂²⁺ Core Revisited. _J. Chem. Theory Comput._ , **2011** , 7, 1511–1523. 

2. Izsák, Róbert; Ivanov, Aleksei V.; Blunt, Nick S.; Holzmann, Nicole; Neese, Frank. Measuring Electron Correlation: The Impact of Symmetry and Orbital Transformations. _J. Chem. Theory Comput._ , **2023** , 19 (10), 2703–2720. PMID: 37022051. DOI: 10.1021/acs.jctc.3c00122. 

3. Faulstich, Fabian M.; Kristiansen, Håkon E.; Csirik, Mihaly A.; Kvaal, Simen; Pedersen, Thomas Bondo; Laestadius, Andre. S-Diagnostic─An a Posteriori Error Assessment for Single-Reference Coupled-Cluster Methods. _The Journal of Physical Chemistry A_ , **2023** , 127 (43), 9106–9120. PMID: 37874274. DOI: 10.1021/acs.jpca.3c01575. 

## **3.12.7 Explicitly Correlated Methods: F12-MP2 and F12-CCSD(T)** 

A physically perhaps somewhat more satisfying alternative to basis set extrapolation is the theory of explicit correlation. In this method terms are added to the wavefunction Ansatz that contain the interelectronic coordinates explicitly (hence the name “explicit correlation”). Initially these terms were linear in the interelectronic distances (“R12-methods”). However, it has later been found that better results can be obtained by using other functions, such as an exponential, of the interelectronic distance (“F12-methods”). These methods are known to yield near basis set limit results for correlation energies in conjunction with much smaller orbital basis sets. 

In applying these methods several points are important: 

- Special orbital basis sets are at least advantageous. The development of such basis sets is still in its infancy. For a restricted range of elements the basis sets cc-pV _n_ Z-F12 are available (where _n_ = D, T, Q) and are 

recommended. Note, that other than their names suggest, these are a fair bit larger than regular double, triple or quadruple-zeta basis sets 

- In addition to an orbital basis set, a near-complete auxiliary basis set must be specified. This is the so-called “CABS” basis. For the three basis sets mentioned above these are called cc-pV _n_ Z-F12-CABS. If you have elements that are not covered you are on your own to supply a CABS basis set. CABS basis sets can be read into ORCA in a way analogous to RI auxiliary basis sets (replace “AUX” by “CABS” in the input). There are automatic tools for building a CABS basis from an arbitrary orbital basis, e.g. AutoCABS[435] 

- if the RI approximation is used in conjunction with F12, a third basis set is required - this can be the regular auxiliary “/C” basis, but we recommend to step one level up in the auxiliary basis set (e.g. use a cc-pVTZ/C fitting basis in conjunction with cc-pVDZ-F12) 

- It is perfectly feasible to use RIJCOSX or RI-JK at the same time. In this case, you should provide a fourth basis set for the Coulomb fitting 

- RHF and UHF are available, ROHF not. (Although, one can do a ROHF like calculation by using QROs) 

- Gradients are not available 

Doing explicitly correlated MP2 calculations is straightforward. For example look at the following calculation on the water molecule at a given geometry: 

_#_ ! F12-MP2 cc-pVDZ-F12 cc-pVDZ-F12-CABS VeryTightSCF PModel * xyz 0 1 O 0.000000000000 0.000000000000 0.369372944000 H 0.783975899000 0.000000000000 -0.184686472000 H -0.783975899000 0.000000000000 -0.184686472000 * 

and similarly in conjunction with the RI approximation: 

_#_ ! F12-RI-MP2 cc-pVDZ-F12 cc-pVDZ-F12-CABS cc-pVTZ/C VeryTightSCF PModel * xyz 0 1 O 0.000000000000 0.000000000000 0.369372944000 H 0.783975899000 0.000000000000 -0.184686472000 H -0.783975899000 0.000000000000 -0.184686472000 * 

The output is relatively easy to interpret: 

----------------RI-MP2-F12 ENERGY ----------------EMP2 correlation Energy : -0.241038994909 F12 correction : -0.054735459470 ----------------MP2 basis set limit estimate : -0.295774454379 Hartree-Fock energy : -76.057963800414 (2)_S CABS correction to EHF : -0.003475342535 ----------------HF basis set limit estimate : -76.061439142949 MP2 total energy before F12 : -76.299002795323 Total F12 correction : -0.058210802005 ----------------Final basis set limit MP2 estimate : -76.357213597328 

It consists of several parts. The first is the regular (RI-)MP2 correlation energy in the orbitals basis followed by the additive MP2 correction which are combined to provide an MP2 correlation energy basis set limit estimate. The second part consists of an estimate in the error in the underlying SCF energy. This is the “(2)_S CABS” correction. The combination of the SCF energy with this correction yields an estimate of the SCF basis set limit. The correction will typically undershoot somewhat, but the error is very smooth. Finally, the corrected correlation energy and the corrected SCF energy are added to yield the F12 total energy estimate at the basis set limit. 

Let’s look at some results and compare to extrapolation: 

_# # Correlation energies of the water molecule: extrapolation versus F12 # # cc-pVDZ MP2: -0.201380894 # T : -0.261263141 # Q : -0.282661311 # T/Q : -0.298276192 # Q/5 : -0.300598282 # F12-DZ : -0.295775804 # RI-F12-DZ : -0.295933560 (cc-pVDZ/C) # -0.295774489 (cc-pVTZ/C) # F12-TZ : -0.299164006 # RI-F12-TZ : -0.299163478 (cc-pVQZ/C) # F12-QZ : -0.300130086_ 

It is obvious that extrapolated and F12 correlation energies converge to the same number (in this case around 300 mEh). The best extrapolated result is still below the F12 result (this would primarily be meaningful in a variational calculation). However, first of all this was an expensive extrapolation and second, the small residual F12 error is very smooth and cancels in energy differences. In any case, already the F12-double-zeta (where “double zeta” is to be interpreted rather loosely) brings one into within 5 mEh of the basis set limit correlation energy and the F12-triplezeta calculation to within 1 mEh, which is impressive. 

The additional effort for the F12 calculation is rather high, since five types of additional two-electron integrals need to be calculated. Both integrals in CABS space and in the original orbital (OBS) space must be calculated and mixed Fock matrices are also required. Hence, one may wonder, whether a double-zeta F12 calculation actually saves any time over, say, a quadruple-zeta regular calculation. The actual answer to this question is: “NO”. Given all possibilities of obtained approximate MP2 and SCF energies, we have investigated the question of how to obtain MP2 basis set limit energies most efficiently in some detail. The results show that in terms of timings, basis set extrapolation in combination with RI-JK is the method of choice for MP2.[436] However, energy differences are more reliable with F12-MP2. In combination with RI-JK or RIJCOSX F12-MP2 becomes also competitive in terms of computational efficiency. 

This situation is different in the case of coupled-cluster methods, where F12 methods outperform extrapolation and are the method of choice. 

For coupled-cluster theory, everything works in a very similar fashion: 

_# the keywords_ ! F12-CCSD(T) # or "!CCSD(T)-F12" _# optional parameter for the max. number of # iterations in the CABS Singles iterations_ %method F12CABSSingles_MaxIter 100 # default end 

A special feature of ORCA that can save large amounts of time, is to use the RI approximation only for the F12-part. The keyword here is: 

! F12/RI-CCSD(T) # or "!CCSD(T)-F12/RI" 

Everything else works as described for F12-MP2. 

## **3.12.8 Automatic extrapolation to the basis set limit** 

ℹ **Note** 

- This functionality is deprecated - it may still be usable but we will not actively maintain this part of code anymore. For basis set extrapolation please use the respective compound scripts. 

As eluded to in the previous section, one of the biggest problems with correlation calculations is the slow convergence to the basis set limit. One possibility to overcome this problem is the use of explicitly correlated methods. The other possibility is to use basis set extrapolation techniques. Since this involves some fairly repetitive work, some procedures were hardwired into the ORCA program. So far, only energies are supported. For extrapolation, a systematic series of basis sets is required. This is, for example, provided by the cc-pV _n_ Z, aug-cc-pV _n_ Z or the corresponding ANO basis sets. Here _n_ is the “cardinal number” that is 2 for the double-zeta basis sets, 3 for triplezeta, etc. 

The convergence of the HF energy to the basis set limit is assumed to be given by: 

<!-- Start of picture text -->
E SCF ( X ) =  E SCF ( ∞ ) +  A  exp � −α √ X � (3.156)<br><!-- End of picture text -->

Here, _E_ SCF<sup>(</sup><sup>_X_)is the SCF energy calculated with the basis set with cardinal number</sup><sup>_X_,</sup><sup>_E_</sup> SCF<sup>(</sup><sup>_∞_)is the basis set limit SCF</sup> energy and _A_ and _α_ are constants. The approach taken in ORCA is to do a two-point extrapolation. This means that either _A_ or _α_ have to be known. Here, we take _A_ as to be determined and _α_ as a basis set specific constant. 

The correlation energy is supposed to converge as: 

<!-- Start of picture text -->
E corr ( ∞ ) = X βE corr ( X ) − Y βE corr ( Y  ) (3.157)<br>X β − Y β<br><!-- End of picture text -->

The theoretical value for _β_ is 3.0. However, it was found by Truhlar and confirmed by us, that for 2/3 extrapolations _β_ = 2 _._ 4 performs considerably better. 

For a number of basis sets, we have determined the optimum values for _α_ and _β_ [45]: 

||_α_**23**|_β_**23**|_α_**34**|_β_**34**|
|---|---|---|---|---|
|**cc-pV****_n_Z**|4.42|2.46|5.46|3.05|
|**pc-****_n_**|7.02|2.01|9.78|4.09|
|**def2**|10.39|2.40|7.88|2.97|
|**ano-pV****_n_Z**|5.41|2.43|4.48|2.97|
|**saug-ano-pV****_n_Z**|5.48|2.21|4.18|2.83|
|**aug-ano-pV****_n_Z**|5.12|2.41|||

Since the _β_ values for 2/3 are close to 2.4, we always take this value. Likewise, all 3/4 and higher extrapolations are done with _β_ = 3. However, the optimized values for _α_ are taken throughout. 

Using the keyword ! Extrapolate(X/Y,basis), where X and Y are the corresponding successive cardinal numbers and basis is the type of basis set requested (= cc, aug-cc, cc-core, ano, saug-ano, aug-ano, def2) ORCA will calculate the SCF and optionally the MP2 or MDCI energies with two basis sets and separately extrapolate. 

The keyword works also in the following way: ! Extrapolate(n,basis) where n is the is the number of energies to be used. In this way the program will start from a double-zeta basis and perform calculations with n cardinal numbers and then extrapolate the different pairs of basis sets. Thus for example the keyword ! Extrapolate(3, CC) will perform calculations with cc-pVDZ, cc-pVTZ and cc-pVQZ basis sets and then estimate the extrapolation results of both cc-pVDZ/cc-pVTZ and cc-pVTZ/cc-pVQZ combinations. 

Let us take the example of the H2O molecule at the B3LYP/TZVP optimized geometry. The reference values have been determined from a HF calculation with the decontracted aug-cc-pV6Z basis set and the correlation energy was obtained from the cc-pV5Z/cc-pV6Z extrapolation. This gives: 

E(SCF,CBS) = -76.066958 Eh EC(CCSD(T),CBS) = -0.30866 Eh Etot(CCSD(T),CBS) = -76.37561 Eh 

Now we can see what extrapolation can bring in: 

!CCSD(T) Extrapolate(2/3) TightSCF Conv Bohrs * int 0 1 O 0 0 0 0 0 0 H 1 0 0 1.81975 0 0 H 1 2 0 1.81975 105.237 0 * 

NOTE: 

- The RI-JK and RIJCOSX approximations work well together with this option and RI-MP2 is also possible. Auxiliary basis sets are automatically chosen and can not be changed. 

- All other basis set choices, externally defined bases etc. will be ignored — the automatic procedure only works with the default basis sets! 

- The basis sets with the “core” postfix contain core correlation functions. By default it is assumed that this means that the core electrons are also to be correlated and the frozen core approximation is turned off. However, this can be overridden in the method block by choosing, e.g. %method frozencore fc_electrons end! 

- So far, the extrapolation is only implemented for single points and not for gradients. Hence, geometry optimizations cannot be done in this way. 

- The extrapolation method should only be used with very tight SCF convergence criteria. For open shell methods, additional caution is advised. 

This gives: 

Alpha(2/3) : 4.420 (SCF Extrapolation) Beta(2/3) : 2.460 (correlation extrapolation) SCF energy with basis cc-pVDZ: -76.026430944 SCF energy with basis cc-pVTZ: -76.056728252 Extrapolated CBS SCF energy (2/3) : -76.066581429 (-0.009853177) MDCI energy with basis cc-pVDZ: -0.214591061 MDCI energy with basis cc-pVTZ: -0.275383015 Extrapolated CBS correlation energy (2/3) : -0.310905962 (-0.035522947) Estimated CBS total energy (2/3) : -76.377487391 

Thus, the error in the total energy is indeed strongly reduced. Let us look at the more rigorous 3/4 extrapolation: 

Alpha(3/4) : 5.460 (SCF Extrapolation) Beta(3/4) : 3.050 (correlation extrapolation) SCF energy with basis cc-pVTZ: -76.056728252 SCF energy with basis cc-pVQZ: -76.064381269 Extrapolated CBS SCF energy (3/4) : -76.066687152 (-0.002305884) MDCI energy with basis cc-pVTZ: -0.275383016 MDCI energy with basis cc-pVQZ: -0.295324345 Extrapolated CBS correlation energy (3/4) : -0.309520368 (-0.014196023) Estimated CBS total energy (3/4) : -76.376207520 

In our experience, the ANO basis sets extrapolate similarly to the cc-basis sets. Hence, repeating the entire calculation with Extrapolate(3,ANO) gives: 

Estimated CBS total energy (2/3) : -76.377652792 Estimated CBS total energy (3/4) : -76.376983433 

Which is within 1 mEh of the estimated CCSD(T) basis set limit energy in the case of the 3/4 extrapolation and within 2 mEh for the 2/3 extrapolation. 

For larger molecules, the bottleneck of the calculation will be the CCSD(T) calculation with the larger basis set. In order to avoid this expensive (or prohibitive) calculation, it is possible to estimate the CCSD(T) energy at the basis set limit as: 

<!-- Start of picture text -->
E corr (CCSD(T); Y  ) ≈ E corr (CCSD(T); X ) +  E corr (MP2; ∞ ) − E corr (MP2; X ) (3.158)<br><!-- End of picture text -->

This assumes that the basis set dependence of MP2 and CCSD(T) is similar. One can then extrapolate as before. Alternatively, the standard way — as extensively exercised by Hobza and co-workers — is to simply use: 

<!-- Start of picture text -->
E total (CCSD(T);CBS) ≈ E SCF ( Y  ) +  E corr (CCSD(T); X ) +  E corr (MP2; ∞ ) − E corr (MP2; X ) (3.159)<br><!-- End of picture text -->

The appropriate keyword is: 

! ExtrapolateEP2(2/3,ANO,MP2) TightSCF Conv Bohrs * int 0 1 O 0 0 0 0 0 0 H 1 0 0 1.81975 0 0 H 1 2 0 1.81975 105.237 0 * 

This creates the following output: 

Alpha : 5.410 (SCF Extrapolation) Beta : 2.430 (correlation extrapolation) SCF energy with basis ano-pVDZ: -76.059178452 SCF energy with basis ano-pVTZ: -76.064774379 Extrapolated CBS SCF energy : -76.065995735 (-0.001221356) MP2 energy with basis ano-pVDZ: -0.219202871 MP2 energy with basis ano-pVTZ: -0.267058634 Extrapolated CBS correlation energy : -0.295568604 (-0.028509970) CCSD(T) correlation energy with basis ano-pVDZ: -0.229478341 CCSD(T) - MP2 energy with basis ano-pVDZ: -0.010275470 Estimated CBS total energy : -76.371839809 

The estimated correlation energy is not really bad — within 3 mEh from the basis set limit. 

Using the ExtrapolateEP2(n/m,bas,[method, method-details]) keyword one can use a generalization of the above method where instead of MP2 any available correlation method can be used as described in Ref. [437]. method is optional and can be either MP2 or DLPNO-CCSD(T), the latter being the default. In case the method is DLPNO-CCSD(T) in the method-details option one can ask for LoosePNO, NormalPNO or TightPNO. 

<!-- Start of picture text -->
E corr (CCSD(T); CBS ) ≈ E corr (CCSD(T); X ) +  E corr (M; CBS ) ( X, X + 1)  − E corr (M; X ) (3.160)<br><!-- End of picture text -->

Here M represents any correlation method one would like to use. For the previous water molecule the input of a calculation that uses DLPNO-CCSD(T) (which is the default now) instead of MP2 would look like: 

! ExtrapolateEP2(2/3,cc,DLPNO-CCSD(T)) TightSCF Conv Bohrs * int 0 1 O 0 0 0 0 0 0 H 1 0 0 1.81975 0 0 H 1 2 0 1.81975 105.237 0 * 

and it would produce the following output: 

Alpha : 4.420 (SCF Extrapolation) Beta : 2.460 (correlation extrapolation) SCF energy with basis cc-pVDZ: -76.026430944 SCF energy with basis cc-pVTZ: -76.056728252 Extrapolated CBS SCF energy : -76.066581429 (-0.009853177) MDCI energy with basis cc-pVDZ: -0.214429497 MDCI energy with basis cc-pVTZ: -0.275299699 Extrapolated CBS correlation energy : -0.310868368 (-0.035568670) CCSD(T) correlation energy with basis cc-pVDZ: -0.214548320 CCSD(T) - MDCI energy with basis cc-pVDZ: -0.000118824 Estimated CBS total energy : -76.377568621 

which is less than 2 mEh from the basis set limit. Finally it was shown [437] that instead of extrapolating the cheap method, M, using cardinal numbers _X_ and _X_ + 1 it is better to use cardinal numbers _X_ + 1 and _X_ + 2. 

<!-- Start of picture text -->
E corr (CCSD(T); CBS ) ≈ E corr (CCSD(T); X ) +  E corr (M; CBS ) ( X + 1 , X + 2)  − E corr (M; X ) (3.161)<br><!-- End of picture text -->

This can be done using the ExtrapolateEP3(bas,[method,method-details]) keyword: 

! ExtrapolateEP3(CC) TightSCF Conv Bohrs 

and the corresponding output would be: 

Alpha : 5.460 (SCF Extrapolation) Beta : 3.050 (correlation extrapolation) SCF energy with basis cc-pVDZ: -76.026430944 SCF energy with basis cc-pVTZ: -76.056728252 SCF energy with basis cc-pVQZ: -76.064381269 Extrapolated CBS SCF energy : -76.066687152 (-0.002305884) MDCI energy with basis cc-pVDZ: -0.214429497 MDCI energy with basis cc-pVTZ: -0.275299699 MDCI energy with basis cc-pVQZ: -0.295229871 Extrapolated CBS correlation energy : -0.309417951 (-0.014188080) CCSD(T) correlation energy with basis cc-pVDZ: -0.214548319 CCSD(T) - MDCI energy with basis cc-pVDZ: -0.000118822 Estimated CBS total energy : -76.376223926 

For the ExtrapolateEP2, and ExtrapolateEP3 keywords the default cheap method is the DLPNO-CCSD(T) with the NormalPNO thresholds. There also available options with MP2, and DLPNO-CCSD(T) with LoosePNO and TightPNO settings. 

## **3.12.9 Cluster in molecules (CIM)** 

Cluster in molecules (CIM) approach is a linear scaling local correlation method developed by Li and the coworkers in 2002.[438] It was further improved by Li, Piecuch, Kállay and other groups recently.[439, 440, 441, 442, 443] The CIM is inspired by the early local correlation method developed by Förner and coworkers.[444] The total correlation energy of a closed-shell molecule can be considered as a summation of correlation energies of each occupied LMOs. 

<!-- Start of picture text -->
occ occ 1<br>E corr = � Ei = � 4 � ⟨ij||ab⟩Tab ij (3.162)<br>i i j,ab<br><!-- End of picture text -->

For each occupied LMO, it only correlates with its nearby occupied LMOs and virtual MOs. To reproduce the correlation energy of each occupied LMO, only a subset of occupied and virtual LMOs are needed in the correlation 

calculation. Instead of doing the correlation calculation of the whole molecule, the correlation energies of all LMOs can be obtained within various subsystems. 

The CIM approach implemented in ORCA is following an algorithm proposed by Guo and coworkers with a few improvements.[442, 443] 

1. To avoid the real space cutoff, the differential overlap integral (DOI) is used instead of distance threshold. There is only one parameter ‘CIMTHRESH’ in CIM approach, controlling the construction of CIM subsystems. If the DOI between LMO _i_ and LMO _j_ is larger than CIMTHRESH, LMO _j_ will be included into the MO domain of _i_ . By including all nearby LMO of _i_ , one can construct a subsystem for MO _i_ . The default value of CIMTHRESH is 0.001. If accurate results are needed, a tighter CIMTHRESH must be used. 

2. Since ORCA 4.1, the neglected correlations between LMO _i_ and LMOs outside the MO domain of _i_ are considered as well. These weak correlations are approximately evaluated by dipole moment integrals. With this correction, the CIM results of 3 dimensional proteins are significantly improved. About 99.8% of the correlation energies are recovered. 

The CIM can invoke different single reference correlation methods for the subsystem calculations. In ORCA the CIMRI-MP2, CIM-CCSD(T), CIM-DLPNO-MP2 and CIM-DLPNO-CCSD(T) methods are available. The CIM-RIMP2 and CIM-DLPNO-CCSD(T) have been proved to be very efficient and accurate methods to compute correlation energies of very big molecules, containing a few thousand atoms.[443] The usage of CIM in ORCA is simple. For CIM-RI-MP2, 

_# # CIM-RI-MP2 calculation #_ ! RI-MP2 cc-pVDZ cc-pVDZ/C CIM %CIM CIMTHRESH 0.0005 # Default value is 0.001 end * xyzfile 0 1 CIM.xyz For CIM-DLPNO-CCSD(T), _# # CIM-DLPNO-CCSD calculation #_ ! DLPNO-CCSD(T) cc-pVDZ cc-pVDZ/C CIM * xyzfile 0 1 CIM.xyz 

The parallel efficiency of CIM has been significantly improved.[443] Except for a few domain construction substeps, the CIM algorithm can achieve very high parallel efficiency. Since ORCA 4.1, the parallel version does not support Windows platform anymore due to the parallelization strategy. The generalization of CIM from closed-shell to open-shell (multi-reference) will also be implemented in the near future. 

## **3.12.10 Local correlation (DLPNO)** 

ORCA features the extremely powerful “domain-based local pair natural orbital” approximation (DLPNO),[445] which is an extension of the “local pair natural orbital” ansatz (LPNO).[431, 432, 433, 446] These methods are designed to provide results as close as possible to the canonical coupled-cluster results while gaining orders of magnitude of efficiency through a series of well-controlled approximations. In fact, typically about 99.8% to 99.9% of the canonical correlation energy is recovered in such calculations. Even higher accuracy is achievable but will ultimately come at much higher computational cost. The default cut-offs are set such that the vast majority of chemically meaningful energy differences are reproduced to better than 1 kcal/mol relative to the canonical results with the same basis set. 

With ORCA 6.0, the LPNO variants are no longer supported, as they involve some higher order scaling steps (up to _N_<sup>5</sup> ) while DLPNO is linear scaling and of similar accuracy. The comparison between LPNO-CCSD and DLPNOCCSD is shown in Fig. 3.12. It is obvious that DLPNO-CCSD is (almost) never slower than LPNO-CCSD. However, its true advantages do become most apparent for molecules with more than approximately 60 atoms. The triples correction, that was added with our second paper from 2013, shows a perfect linear scaling, as is shown in part (a) of 

Fig. 3.12. For large systems it adds about 10%–20% to the DLPNO-CCSD computation time, hence its addition is possible for all systems for which the latter can still be obtained. Since 2016, the entire DLPNO-CCSD(T) algorithm is linear scaling. The improvements of the linear-scaling algorithm, compared to DLPNO2013-CCSD(T), start to become significant at system sizes of about 300 atoms, as becomes evident in part (b) of Fig. 3.12. 

<!-- Start of picture text -->
(a) DLPNO2013 Scaling (b) DLPNO Scaling<br><!-- End of picture text -->

Fig. 3.12: a) Scaling behavior of the canonical CCSD, LPNO-CCSD and DLPNO2013-CCSD(T) methods. It is obvious that only DLPNO2013-CCSD and DLPNO2013-CCSD(T) can be applied to large molecules. The advantages of DLPNO2013-CCSD over LPNO-CCSD do not show before the system has reached a size of about 60 atoms. b) Scaling behavior of DLPNO2013-CCSD(T), DLPNO-CCSD(T) and RHF using RIJCOSX. It is obvious that only DLPNO-CCSD(T) can be applied to truly large molecules, is faster than the DLPNO2013 version, and even has a crossover with RHF at about 400 atoms. 

Using the DLPNO-CCSD(T) approach it was possible for the first time (in 2013) to perform a CCSD(T) level calculation on an entire protein (Crambin with more than 650 atoms, Fig. 3.13). While the calculation using a doublezeta basis took about 4 weeks on one CPU with DLPNO2013-CCSD(T), it takes only about 4 days to complete with DLPNO-CCSD(T). With DLPNO-CCSD(T) even the triple-zeta basis calculation can be completed within reasonable time, taking 2 weeks on 4 CPUs. 

Fig. 3.13: Structure of the Crambin protein - the first protein to be treated with a CCSD(T) level ab initio method 

It is important to understand that the LPNO and DLPNO implementations are intimately tied to the RI approximation. Hence, in these calculations one _must_ specify a fitting basis set. The same rules as for RI-MP2 apply: the auxiliary basis sets optimized for MP2 are just fine for PNO calculations. You can specify several aux bases for the same job and the program will sort it out correctly. 

The theory of the LPNO and DLPNO methods has been thoroughly described in the literature in a number of original research papers: 

- F. Neese, A. Hansen, D. G. Liakos: Efficient and accurate local approximations to the coupled-cluster singles and doubles method using a truncated pair natural orbital basis.[431] 

- F. Neese, A. Hansen, F. Wennmohs, S. Grimme: Accurate Theoretical Chemistry with Coupled Electron Pair Models.[433] 

- F. Neese, F. Wennmohs, A. Hansen: Efficient and accurate local approximations to coupled electron pair approaches. An attempt to revive the pair-natural orbital method.[446] 

- D. G. Liakos, A. Hansen, F. Neese: Weak molecular interactions studied with parallel implementations of the local pair natural orbital coupled pair and coupled-cluster methods.[447] 

- A. Hansen, D. G. Liakos, F. Neese: Efficient and accurate local single reference correlation methods for highspin open-shell molecules using pair natural orbitals.[432] 

- C. Riplinger, F. Neese: An efficient and near linear scaling pair natural orbital based local coupled-cluster method.[445] 

- C. Riplinger, B. Sandhoefer, A. Hansen, F. Neese: Natural triple excitations in local coupled-cluster calculations with pair natural orbitals.[448] 

- C. Riplinger, P. Pinski, U. Becker, E. F. Valeev, F. Neese: Sparse maps - A systematic infrastructure for reduced-scaling electronic structure methods. II. Linear scaling domain based pair natural orbital coupled cluster theory.[449] 

- D. Datta, S. Kossmann, F. Neese: Analytic energy derivatives for the calculation of the first-order molecular properties using the domain-based local pair-natural orbital coupled-cluster theory[450] 

- M. Saitow, U. Becker, C. Riplinger, E. F. Valeev, F. Neese: A new linear scaling, efficient and accurate, open-shell domain based pair natural orbital coupled cluster singles and doubles theory.[451] 

- Y. Guo, C. Riplinger, U. Becker, D.G. Liakos, Y. Minenkov, L. Cavallo, and F. Neese: An improved linear scaling perturbative triples correction for the domain based local pair-natural orbital based singles and doubles coupled cluster method (DLPNO-CCSD(T)).[452] 

Hence, it is sufficient to only point to a few significant design principles and features of these methods: 

1. The correlation energy of any molecule can be written as a sum over the correlation energies of pairs of electrons, labelled by the internal indices ( _ij_ ) of pairs of orbitals that are occupied in the reference determinant. If the orbitals ( _i_ ) and ( _j_ ) are localized, the pair correlation energy _ϵij_ falls off very quickly with distance, quite typically by about an order of magnitude per chemical bond that is separating orbitals ( _i_ ) and ( _j_ ). Hence, by using a suitable cut-off for a reasonable pair correlation energy estimate many electron pairs can be removed from the high-level treatment and only a linear scaling number of electron pairs will make a significant contribution to the correlation energy. 

2. The natural estimate for the pair correlation energy comes from second order many body perturbation theory (MP2). However, canonical MP2 is scaling with the fifth power of the molecular size and hence, is not really attractive from a theoretical nor computational point of view. Owing to the small pre-factor RI-MP2 goes a long way to provide reasonably cheap estimates for pair correlation energies. However, if one uses localized internal orbitals, then the MP2 energy expression must be cast in form of linear equations. On the other hand, if one uses canonical virtual orbitals together with localized internal orbitals and neglects the coupling terms coming from purely internal Fock matrix elements F( _i_ , _k_ ) and F( _k_ , _j_ ) then one ends up with a fair approximation that is termed “semi-canonical MP2” in ORCA. It serves as a guess in the older LPNO method. For DLPNO this method is also not attractive. 

3. In DLPNO, the guess is more sophisticated. Here the virtual space is spanned by projected atomic orbitals (PAOs) that are assigned to domains of atoms that are associated with each local internal orbital ( _i_ ) and with the union of two such domains ( _i_ ) and ( _j_ ) for the electron pair ( _ij_ ). If one applies the semi-local approximation, one obtains an excellent approximation to the semi-canonical MP2 energy. This is called the “semi-local” approximation and it scales linearly with respect to computational effort. If one iterates these equations to self-consistency to eliminate the coupling terms F( _i_ , _k_ ) and F( _k_ , _j_ ) then one obtains the full local MP2 method (LMP2 or L-MP2). By making the domains large enough the results approach the canonical MP2 energy to arbitrary accuracy while still being linear scaling with respect to computational resources. This method is the default for the DLPNO method. 

4. Basically, the high-spin open-shell version of the DLPNO uses the same strategy as the closed-shell variant to efficiently generate the open-shell PNOs in a consistent manner to the closed-shell formalism. Through the development of the UHF-LPNO-CCSD method, we have realized that use of the unrestricted MP2 (UMP2) approach to define the open-shell PNOs introduces a few complexities; (1) the PNOs for _β_ spin orbitals cannot be defined for _α_ - _α_ electron pairs and vice versa, (2) the diagonal PNOs for singly occupied orbitals cannot be properly defined, and (3) the PNO space does not become identical to that in the closed-shell LPNO framework in the closed-shell limit. However, to program all the unrestricted CCSD terms in the LPNO basis, those PNOs are certainly necessary. Therefore, in the UHF-LPNO-CCSD implementation, several terms, which, in many cases, give rather minor contributions in the correlation energy are omitted. Due to these facts, the UHF-LPNO-CCSD does not give identical results to that of RHF-LPNO-CCSD in the closed-shell limit. In addition, screening of the weak pairs on the basis of the semi-canonical UMP2 pair-energy results in somewhat unbalanced treatment of the closed- and open-shell states in some cases, leading to rather larger errors in the reaction energies. To overcome those issues, in the high-spin open-shell DLPNO-CCSD method, the PNOs are generated in the framework of semi-canonical NEVPT2 which smoothly converges to the RHFMP2 counterpart in the closed-shell limit. The open-shell DLPNO-CCSD, which is made available from ORCA 4.0, includes a full set of the open-shell CCSD equations and is designed as a natural extension to the RHF-DLPNO-CCSD. 

5. Screening of the electron pairs according to a truncation parameter (in ORCA it is called _T_ CutPairs) is not sufficient to obtain a highly performing local electronic structure method. The original work of Pulay suggested to limit excitations out of the internal orbitals ( _i_ ) and ( _j_ ) to the domain associated with the pair ( _ij_ ). While this works well and has been implemented to perfection by Werner, Schütz and co-workers over the years,[453, 

454, 455, 456] the pre-factor of such calculations is high, since the domains have to be chosen large in order to recover 99.9% or more of the canonical correlation energy. 

6. The ORCA developers have therefore turned to an approach that has been used with a high degree of success in the early 1970s by Meyer, Kutzelnigg, Staemmler and their co-workers, namely the method of “pair natural orbitals” (PNOs).[457, 458, 459, 460] 

   - As shown by Loewdin in his seminal paper from 1955, natural orbitals (the eigenfunctions of the one-particle density matrix) provide the fastest possible convergence of the correlated wavefunction with respect to the number of one-particle functions included in the virtual space. It has been amply established that approximate natural orbitals are almost as successful as the true natural orbitals (which would require the knowledge of the exact wavefunction) in this respect. While the success of approximate correlation treatments of many particle systems that use approximate natural orbitals of the whole systems are somewhat limited, this is not the case for pair natural orbitals. The latter have first been suggested as a basis for correlation calculations by England and co-workers and, at the time, were given the name “pseudonatural orbitals”, a term that was used by Meyer throughout his pioneering work. 

7. The PNOs are approximate natural orbitals of a given electron pair. In order to generate them one requires a one particle pair density matrix _Dij_ the eigenfunctions of which are the PNOs themselves while the corresponding eigenvalues are the PNO occupation numbers. While there are many creative possibilities that can lead to slightly different PNO sets, a quite useful and natural approximation is to generate such a density from the MP2 amplitudes as an expectation value (the “unrelaxed” MP2 density. One then uses a second threshold (in ORCA _T_ CutPNO) that controls the PNOs to be included in the calculation. PNOs with an occupation number _< T_ CutPNO are neglected. 

8. PNOs of a given electron pair form an orthonormal set. However, PNOs belonging to different electron pairs are not orthonormal and hence they overlap. This non-orthogonality leads to surprisingly few complications because the PNOs stay orthogonal to all occupied orbitals. In practice, the equations for PNO-based correlation calculations are hardly more complex than the canonical equations. 

9. The nice feature of these pair densities is that they become small when the pair interaction becomes small. Hence weak pairs are correlated by very few PNOs. Therefore, the PNO expansion of the wavefunction is extremely compact and there only is a linear scaling number of significant excitation amplitudes that need to be considered. 

10. A great feature of the PNOs is that they are “self-adapting” to the correlation situation that they are supposed to describe. Hence, they are as delocalized as required by the physics and there is no ad-hoc assumption about their location in space. However, it is clear that the PNOs are located in the same region of space as the internal orbitals that they correlate because otherwise they would not contribute to the correlation energy. 

11. In the iterative local MP2, a set of PNOs is calculated for the MP2 calculation from the semicanonical amplitudes first using the cutoff TCutPNO _×_ LMP2ScaleTCutPNO. The size of the resulting PNO space should be comparable with DLPNO-MP2. After the iterations have converged, a (smaller) set of PNOs for the CCSD double excitation amplitudes is generated from the iterated local MP2 amplitudes in the (larger) PNO basis. The PNOs for the single excitation amplitudes are always calculated using the semicanonical MP2 amplitudes, as they require a much more conservative PNO truncation threshold. 

12. Capitalizing on this feature one can define generous domains and expand the PNOs in terms of the PAOs and auxiliary fit functions (for the RI approximations) that are contained in these domains. In ORCA this is controlled by the third significant truncation parameter _T_ CutMKN. This is the basis of the DLPNO method. In the older LPNO method, the PNOs are expanded in terms of the canonical virtual orbitals and _T_ CutMKN is only used for a local fit to the PNOs. In the linear-scaling DLPNO implementation the domains expanding the PNOs in terms of the PAOs are controlled via _T_ CutDO. 

13. PNO expansions have the amazing advantage that the PNOs converge to a well-defined set as the basis set is approaching completeness. Hence, the increase in the number of PNOs per electron pair is very small upon enlargement of the orbital basis. In other words, correlation calculations with large basis sets are not that much more expensive than correlation calculations with small basis sets. Thus, the advantage of PNO over canonical calculations increases with the size of the basis set. This is a great feature as large and flexible basis sets are a requirement for meaningful correlation calculations. 

14. In summary, DLPNO and LPNO calculations are controlled by only three cut-off parameters with well-defined meanings: a) _T_ CutPairs, the cut-off for the electron pairs to be included in the coupled-pair or coupled-cluster iterations, b) _T_ CutPNO which controls how many PNOs are retained for a given electron pair and c) _T_ CutMKN that 

   - controls how large the domains are that the PNOs expand over. For the linear-scaling DLPNO calculations the domain sizes are controlled via _T_ CutDO. 

15. It is clear that owing to the truncations a certain amount of error is introduced in the results. However, having the LMP2 results available, one can compensate for the errors coming from _T_ CutPairs and _T_ CutPNO. This is done in ORCA and the correction is added to the final correlation energy, thus bringing it very close (to mEh accuracy or better) to the canonical result. _T_ CutMKN is best dealt with by making it conservative (at 1e _−_ 3 to 1e _−_ 4 the domains are about 20–30 atoms large, which is sufficient for an accurate treatment). 

16. Note that the LPNO and DLPNO methods do not introduce any real space cut-offs. We refrain from doing so and insist in our method development by making all truncations based on wavefunction or energy parameters. We feel that this is the most unbiased approach and it involves no element of “chemical intuition” or “prejudice”. 

17. In the DLPNO method a highly efficient screening mechanism is operative. In this method one first obtains a (quadratically scaling) multipole estimate for the pair correlation energy that is extremely fast to compute (a few seconds, even for entire proteins). Only if this estimate is large enough, a given electron pair is even considered for a LMP2 treatment. Quite typically pairs with energy contributions of 1e _−_ 6 Eh and smaller are very well described by the dipole-dipole estimate. Specifically, we drop pairs with estimated energies _<_ 0 _._ 01 _× T_ CutPairs and add their multipole energy sum to the final correlation energy. These corrections tend to be extremely small, even for large molecules and are insignificant for the energy. However, importantly, the multipole estimate ensures linear scaling in the MP2 treatment. The pairs that then do not survive the pairprescreening are called “weak pairs” in the ORCA or DLPNO sense. They still play a role in the calculation of the triple excitation correction. 

18. The calculation of triple excitation contributions is more involved and one does not have a perturbative estimate available since the (T) contribution is perturbative itself. While the (T) contribution is much smaller than the CCSD correlation energy, the errors introduced by the various local and PNO approximations can be significant. We found that one has to include triples with at least one pair being a “weak” LMP2 pair (with its LMP2 amplitudes) in order to arrive at sufficiently accurate results. 

### **Basic Usage** 

The use of the DLPNO methods is simple and requires little special attention from the user: 

_# Local Pair Natural Orbital Test_ ! cc-pVTZ cc-pVTZ/C DLPNO-CCSD TightSCF %maxcore 2000 _# these are the default values - they need not to be touched!_ %mdci TCutPNO 3.33e-7 # cutoff for PNO occupation numbers. This # is the main truncation parameter TCutPairs 1e-4 # cut-off for estimated pair correlation energies. # This exploits the locality in the internal space TCutMKN 1e-3 # this is a technical parameter here that controls # the domain size for the local fit to the PNOs. # It is conservative. end * xyz 0 1 ... (coordinates) * 

The LPNO methods used to run in strict analogy to their canonical variants. In fact, one should not view the LPNO methods as new model chemistry - they are designed to reproduce the canonical results, including BSSE. This is different from the domain based local correlation methods that do constitute a new model chemistry with properties that are different from the original methods. 

In some situations, it may be appropriate to adapt the accuracy of the calculation. Sensible defaults have been determined from extensive benchmark calculations and are accessible via LoosePNO, NormalPNO and TightPNO keywords in the simple input line.[461] 

These keywords represent the recommended way to control the accuracy of DLPNO calculations as follows. Manual changing of thresholds beyond these specifying these keywords is usually discouraged. 

_# Tight settings for increased accuracy, e.g. when investigating # weak interactions or conformational equilibria_ ! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T) TightPNO TightSCF _# OR: Default settings (no need to give NormalPNO explicitly) # Useful for general thermochemistry_ ! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T) NormalPNO TightSCF _# OR: Loose settings for rapid estimates_ ! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T) LoosePNO TightSCF %maxcore 2000 * xyz 0 1 ... (coordinates) * 

Since ORCA 4.0, the linear-scaling DLPNO implementation described in reference [449] is the default DLPNO algorithm. However, for comparison, the first DLPNO implementation from references [445] and [448] can still be called by using the DLPNO2013 prefix instead of the DLPNO- prefix. 

_# DLPNO-CCSD(T) calculation using the 2013 implementation_ ! cc-pVTZ cc-pVTZ/C DLPNO2013-CCSD(T) _# DLPNO-CCSD(T) calculation using the linear-scaling implementation_ ! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T) * xyz 0 1 ... (coordinates) * 

Until ORCA 4.0, the “semi-canonical” approximation is used in the perturbative triples correction for DLPNOCCSD. It was found that the “semi-canonical” approximation is a very good approximation for most systems. However, the “semi-canonical” approximation can introduce large errors in rare cases (particularly when the HOMOLUMO gap is small), whereas the DLPNO-CCSD is still very accurate. To improve the accuracy of perturbative triples correction, since 4.1, an improved perturbative triples correction for DLPNO-CCSD is available, DLPNOCCSD(T1)[452]. In DLPNO-CCSD(T1), the triples amplitudes are computed iteratively, which can reproduce more accurately the canonical (T) energies. 

It is necessary to clarify the nomenclature used in ORCA input files. The keyword to invoke “semi-canonical” perturbative triples correction approximation is DLPNO-CCSD(T). While, the keyword of improved iterative approximation is DLPNO-CCSD(T1). However, in our recent paper[452], the “semi-canonical” perturbative triples correction approximation is named DLPNO-CCSD(T0), whereas the improved iterative one is called DLPNO-CCSD(T). Thus, the names used in our paper are different from those in ORCA input files. An example input file to perform improved iterative perturbative triples correction for DLPNO-CCSD is given below, 

_# DLPNO-CCSD(T1) calculation using the iterative triples correction_ ! cc-pVTZ cc-pVTZ/C DLPNO-CCSD(T1) %mdci TNOSCALES 10.0 #TNO truncation scale for strong triples, # TNOSCALES*TCutTNO. Default setting is 10.0 TNOSCALEW 100.0 #TNO truncation scale for weak triples, # TNOSCALEW*TCutTNO Default setting is 100.0 TriTolE 1e-4 #(T) energy convergence tolerance # Default setting is 1e-4 %end * xyz 0 1 ... (coordinates) * 

Since ORCA 4.2, the improved iterative perturbative triples correction for open-shell DLPNO-CCSD is available as 

well. The keyword of open-shell DLPNO-CCSD(T) is the same as that of the closed-shell case. 

Since ORCA 4.0, the high-spin open-shell version of the DLPNO-CISD/QCISD/CCSD implementations have been made available on top of the same machinery as the 2016 version of the RHF-DLPNO-CCSD code. The present UHF-DLPNO-CCSD is designed to be an heir to the UHF-LPNO-CCSD and serves as a natural extension to the RHF-DLPNO-CCSD. A striking difference between UHF-LPNO and newly developed UHF-DLPNO methods is that the UHF-DLPNO approach gives identical results to that of the RHF variant when applied to closed-shell species while UHF-LPNO does not. Usage of this program is quite straightforward and shown below: 

_# (1) In case of ROHF reference_ ! ROHF DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO _# (2) In case of UHF reference, the QROs are constructed first and used for # the open-shell DLPNO-CCSD computations_ ! UHF DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO _# (3) In case that UKS is specified, the QROs are constructed first and used as # "unconverged" UHF orbitals for the open-shell DLPNO-CCSD computations. # This approach is useful when the converged UHF wavefunction is qualitatively # wrong but the UKS wavefunction is not_ 

! UKS CAM-B3LYP DLPNO-CCSD def2-TZVPP def2-TZVPP/C TightSCF TightPNO 

### ℹ **Note** 

DLPNO-CISD/QCISD/CCSD methods are dedicated to closed-shell and high-spin open-shell species, but not spin-polarized systems (e.g. open shell singlets or antiferromagnetically coupled transition metal clusters). Performing DLPNO-CISD/QCISD/CCSD calculations upon open shell singlet UHF/UKS wavefunctions will give results resembling the corresponding closed shell singlet calculations, because the DLPNO calculations will be done on the closed-shell determinant composed of the QRO orbitals. Similarly, calculations of spin-polarized systems other than open shell singlets may give qualitatively wrong results. Here, the UHF-LPNO-CCSD method or the DLPNO-NEVPT2 are better alternatives. 

The same set of truncation parameters as closed-shell DLPNO-CCSD is used also in case of open-shell DLPNO. The open-shell DLPNO-CCSD produces more than 99.9 % of the canonical CCSD correlation energy as in case of the closed-shell variant. The computational timings of the UHF-DLPNO-CCSD and RIJCOSX-UHF for linear alkane chains in triplet state are shown in Fig. 3.14. 

Fig. 3.14: Computational times of RIJCOSX-UHF and UHF-DLPNO-CCSD for the linear alkane chains ( _CnH_ 2n + 2) in triplet state with def2-TZVPP basis and default frozen core settings. 4 CPU cores and 128 GB of memory were used on a single cluster node. 

Although those systems are somewhat idealized for the DLPNO method to best perform, it is clear that the preceding RIJCOSX-UHF is the rate-determining step in the total computational time for large examples. In the open-shell DLPNO implementations, SOMOs are included not only in the occupied space but also in the PNO space in the preceding integral transformation step. This means the presence of more SOMOs may lead to more demanding PNO integral transformation and DLPNO-CCSD iterations. The illustrative examples include active site model of the [NiFe] hydrogenase in triplet state and the oxygen evolving complex (OEC) in the high-spin state, which are shown in Figures _7_ and _8_ , respectively. With def2-TZVPP basis set and NormalPNO settings, a single point calculation on [NiFe] hydrogenase (Fig. 3.15) took approximately 45 hours on a single cluster node by using 4 CPU cores of Xeon E5-2670. A single point calculation on the OEC compound (Fig. 3.16) with the same computational settings finished in 44 hours even though the number of AOs in this system is even fewer than the hydrogenase: the hydrogenase active site model and OEC involve 4007 and 2606 AO basis functions, respectively. Special care should be taken if the system possesses more than ten SOMOs, since inclusion of more SOMOs may drastically increase the prefactor of the calculations. In addition, if the SOMOs are distributed over the entire molecular skeleton, each pair domain may not be truncated at all; in this case speedup attributed to the domain truncation will not be achieved at all. 

Fig. 3.15: Ni-Fe active center in the [NiFe] hydrogenase in its second-coordination sphere. The whole model system is composed of 180 atoms. 

Fig. 3.16: A model compound for the OEC in the S2 state of photosystem II which is composed of 238 atoms. In its high-spin state, the OEC possesses 13 SOMOs in total. 

Calculation of the orbital-unrelaxed density has been implemented for closed-shell DLPNO-CCSD. This permits analytical computation of first-order properties, such as multipole moments or electric field gradients. In order to reproduce conventional unrelaxed CCSD properties to a high degree of accuracy, tighter thresholds may be needed than given by the default settings. Reading of the reference[450] is recommended. Calculation of the unrelaxed density is requested as usual: 

%MDCI Density Unrelaxed End 

There are a few things to be noticed about (D)LPNO methods: 

- The DLPNO and LPNO methods obligatorily make use of the RI approximation. Hence, a correlation fit set must be provided. 

- The DLPNO-CCSD(T) method is applicable to closed-shell or high-spin open-shell species. When performing DLPNO calculations on open-shell species, it is always better to have UCO option: If preceding SCF converges to broken-symmetry solutions, it is not guaranteed that the DLPNO-CCSD gives physically meaningful results. 

- The open-shell version of the DLPNO approach uses a different strategy to the LPNO variant to define the 

open-shell PNOs. This ensures that, unlike the open-shell LPNO, the PNO space converges to the closed-shell counterpart in the closed-shell limit. Therefore, in the closed-shell limit, the open-shell DLPNO gives identical correlation energy to the RHF variant up to at least the third decimal place. The perturbative triples correction referred to as, (T), is also available for the open-shell species. 

- When performing a calculation on the open-shell species with either of canonical/DLPNO methods on top of the Slater determinant constructed from the QROs, special attention should be paid on the orbitals energies of those QROs. In some cases, the orbitals energy of the highest SOMO appear to be higher than that of the lowest VMO. Similarly to this, the orbital energy of the highest DOMO may appear to higher than that of the lowest SOMOs. In such cases, the CEPA/QCISD/CCSD iteration may show difficulty in convergence. In the worst case, it just diverges. Most likely, in such cases, one has to suspect the charge and multiplicity might be wrong. If they are correct, you may need much prettier starting orbitals and a bit of good luck! Apart from a careful choice of starting orbitals (in particular, DFT orbitals can be used in place of the default HF orbitals if the latter have qualitative deficiencies, including but not limited to severe spin contamination), changing the maximum DIIS expansion space size (MaxDIIS) and the level shift (LShift) in the %mdci block may alleviate the convergence problems to some extent. 

- DLPNO-CCSD(T)-F12 and DLPNO-CCSD(T1)-F12 (iterative triples) are available for both closed- and open-shell cases. These methods employ a perturbative F12 correction on top of the DLPNO-CCSD(T) correlation energy calculation. The F12 part of the code uses the RI approximation in the same spirit as the canonical RI-F12 methods (refer to section _Explicitly Correlated Methods: F12-MP2 and F12-CCSD(T)_ ). Hence, they should be compared with methods using the RI approximation for both CC and F12 parts. The F12 correction takes only a fraction (usually 10-30%) of the total time (excluding SCF) required to calculate the DLPNO-CCSD(T)-F12 correlation energy. Thus, the F12 correction scales the same (linear or nearlinear) as the parent DLPNO method. Furthermore, no new truncation parameters are introduced for the F12 procedure, preserving the black-box nature of the DLPNO method. The F12D approximation is highly recommended as it is computationally cheaper than the F12 approach which involves a double RI summation. Keywords: DLPNO-CCSD(T)-F12D, DLPNO-CCSD(T)-F12, DLPNO-CCSD(T1)-F12D, DLPNOCCSD(T1)-F12, DLPNO-CCSD-F12D, DLPNO-CCSD-F12. 

- There are three thresholds that can be user controlled that can all be adjusted in the %mdci block: (a) _T_ CutPNO controls the number of PNOs per electron pair. This is the most critical parameter and has a default value of 3 _._ 33 _×_ 10<sup>_−_7</sup> . (b) _T_ CutPairs controls a perturbative selection of significant pairs and has a default value of 10<sup>_−_4</sup> . (c) _T_ CutMKN is a technical parameter and controls the size of the fit set for each electron pair. It has a default value of 10<sup>_−_3</sup> . All of these default values are conservative. Hence, no adjustment of these parameters is necessary. All DLPNO-CCSD truncations are bound to these three truncation parameters and should almost not be touched (Hence they are also not documented :) ). 

- The preferred way to adjust accuracy when needed is to use the LoosePNO/NormalPNO/TightPNO keywords. In addition, TightPNO triggers the full iterative (DLPNO-MP2) treatment in the MP2 guess, whereas the other options use a semicanonical MP2 calculation. Table 3.52 and Table 3.54 contain the thresholds used by the current (2016) and old (2013) implementations, respectively. 

- Potential energy surfaces are virtually but not perfectly smooth (like any method that involves cut-offs). Numerical gradient calculations have been attempted and reported to have been successful. 

- The DLPNO methods do work together with RIJCOSX, RI-JK and also with ANO basis sets and basis set extrapolation. They also work for conventional integral handling. 

- The methods behave excellently with large basis sets. Thus, they stay efficient even when large basis sets are used that are necessary to obtain accurate results with wavefunction based _ab initio_ methods. This is a prerequisite for efficient computational chemistry applications. 

- For LPNO-CCSD, calculations with about 1000 basis functions are routine, calculations with about 1500 basis functions are possible and calculations with 2000-2500 basis functions are the limit on powerful computers. For DLPNO-CCSD much larger calculations are possible. There is virtually no crossover and DLPNO-CCSD is essentially always more efficient than LPNO-CCSD. Starting from about 50 atoms the differences become large. The largest DLPNO-CCSD calculation to date featured _>_ 1000 atoms and more than 20000 basis functions! 

- Using large main memory is not mandatory but advantageous since it speeds up the initial integral transformation significantly (controlled by “MaxCore” in the %mdci block, see section _Local correlation (DLPNO)_ ). 

- The open-shell versions are about twice as expensive as the corresponding closed-shell versions. 

- Analytic gradients are not available. 

- An unrelaxed density implementation is available for closed-shell DLPNO-CCSD, permitting calculation of first-order properties. 

As an example, see the following isomerization reaction that appears to be particularly difficult for DFT: 

Isomerizes to: 

The results of the calculations (closed-shell versions) with the def2-TZVP basis set (about 240 basis functions) are shown below: 

|**Method**|**Energy Difference(kcal/mol)**|**Time(min)**|
|---|---|---|
|CCSD(T)|-14.6|92.4|
|CCSD|-18.0|55.3|
|LPNO-CCSD|-18.6|20.0|
|CEPA/1|-12.4|42.2|
|LPNO-CEPA/1|-13.5|13.4|

The calculations are typical in the sense that: (a) the LPNO methods provide answers that are within 1 kcal/mol of the canonical results, (b) CEPA approximates CCSD(T) more closely than CCSD. The speedups of a factor of 2 – 5 are moderate in this case. However, this is also a fairly small calculation. For larger systems, speedups of the LPNO methods compared to their canonical counterparts are on the order of a factor _>_ 100–1000. 

### **PNO Selection** 

By default, all PNOs with an occupation number larger than _T_ CutPNO are selected. We refer to this as the **occupation criterion** . 

ORCA 7.0 introduces two additional criteria that allow a more rigorous PNO selection and thus higher accuracy: 

- **Energy criterion** : For each pair, the LMP2 pair correlation energy obtained with a PNO subset is compared to that obtained with the complete PAO set. PNOs are added until this ratio exceeds the threshold _T_ En. 

The energy criterion can be used either on its own (Energy) or in combination with the occupation criterion (OccNum_En): 

%mdci PNOSelection Energy TCutEn 0.99 #PNOSelection OccNum_En end 

- **Trace criterion** : For each pair, PNOs are added until the ratio of the summed occupation numbers of the PNO subset to that of the complete PAO set exceeds the threshold _T_ PNOTrace. The trace criterion can only be used in combination with both the occupation and the energy criterion (All): 

%mdci PNOSelection All TCutEn 0.99 TCutPNOTrace 0.99 end 

When several criteria are combined, a PNO is selected if at least one of them is fulfilled. 

To reduce the number of input parameters that need to be adjusted, ORCA 7.0 provides two new simple keywords (see Table 3.53): 

- NormalPNO/2026 

- TightPNO/2026 

Both combine all three selection criteria (PNOSelection All) and aim for higher accuracy. 

⚠ **Warning** 

Both NormalPNO/2026 and TightPNO/2026 use the iterative MP2 guess for the PNO construction, which is not available yet for open-shell calculations. We therefore recommend using the *PNO/2026 keywords for closed-shell calculations only. 

The improved accuracy of TightPNO/2026 (see Table 3.53) is demonstrated below for relative CCSD(T) energies of the ISOL18 [462] and S66 [327] benchmark sets. 

### TightPNO TightPNO/2026 

ISOL18 Reaction Energies: https://doi.org/10.1021/acs.jctc.3c00974 

<!-- Start of picture text -->
 1.6<br>24.09<br> 1.4<br> 1.2<br> 1<br>35.31<br> 0.8 23.9 5<br> 0.6<br>9.22<br> 0.4 1.21<br>24.76<br>39.13 32.22<br> 0.2 8.79 32.55 21.656.13 0.46 4.70 4.39 18.405.3611.02<br> 0<br>2 3 5 8 9 10 11 12 13 14 15 17 18 19 20 21 22 23<br>−1|ΔE| / kcal mol<br><!-- End of picture text -->

Fig. 3.17: DLPNO errors for CCSD(T)/cc-pVTZ reaction energies with TightPNO and TightPNO/2026. 

<!-- Start of picture text -->
TightPNO TightPNO/2026<br>S66 Interaction Energies: https://doi.org/10.1021/ct2002946<br> 0.6<br> 0.5<br> 0.4<br> 0.3<br> 0.2<br> 0.1<br> 0<br> 0  10  20  30  40  50  60<br>−1|ΔE| / kcal mol<br><!-- End of picture text -->

Fig. 3.18: DLPNO errors for CCSD(T)/haug-cc-pVTZ non-covalent interaction energies with TightPNO and TightPNO/2026. 

The higher accuracy of the *PNO/2026 keywords comes at a higher computational cost: in our experience so far, DLPNO-CCSD(T) calculations take 2 to 4 times longer than with the corresponding standard *PNO settings. 

### **Keywords** 

Only the three thresholds _T_ CutPairs, _T_ CutPNO and _T_ CutMKN should be touched by the user, unless very specific questions are addressed. The recommended way to control the accuracy of calculations is to specify TightPNO, NormalPNO or LoosePNO keywords, rather than to change numeric values of cutoffs. 

Table 3.52: Accuracy settings for DLPNO coupled cluster (current version). 

|Setting|_T_CutPairs|_T_CutDO|_T_CutPNO|_T_CutMKN|MP2pair treatment|Localization|
|---|---|---|---|---|---|---|
|LoosePNO|10<sup>_−_3</sup>|2_×_10<sup>_−_2</sup>|1_._00_×_10<sup>_−_6</sup>|10<sup>_−_3</sup>|semicanonical|AHFB|
|NormalPNO|10<sup>_−_4</sup>|1_×_10<sup>_−_2</sup>|3_._33_×_10<sup>_−_7</sup>|10<sup>_−_3</sup>|fully iterative|AHFB|
|MediumPNO[463]|10<sup>_−_5</sup>|1_×_10<sup>_−_2</sup>|3_._33_×_10<sup>_−_7</sup>|10<sup>_−_3</sup>|fully iterative|IAOIBO|
|TightPNO|10<sup>_−_5</sup>|5_×_10<sup>_−_3</sup>|1_._00_×_10<sup>_−_7</sup>|10<sup>_−_3</sup>|fully iterative|AHFB|
|VeryTightPNO|10<sup>_−_6</sup>|5_×_10<sup>_−_3</sup>|1_._00_×_10<sup>_−_8</sup>|10<sup>_−_4</sup>|fullyiterative|AHFB|

Table 3.53: Additional settings for the more accurate DLPNO coupled cluster keywords. 

|Setting|Localiza-<br>tion|PNO se-<br>lection|_T_CutPNOSingles|MP2 pair<br>treatment|(T) treat-<br>ment|_T_ScaleMP2Pairs|_T_En|_T_PNOTrace|
|---|---|---|---|---|---|---|---|---|
|NormalPNO/2026|IAOIBO|All|3_._33_×_10<sup>_−_10</sup><br>|fully itera-<br>tive|iterative|0.01|0.990|0.990|
|TightPNO/2026|IAOIBO|All|1_×_10<sup>_−_10</sup>|fully itera-<br>tive|iterative|0.1|0.997|0.999|

Table 3.54: Accuracy settings for DLPNO coupled cluster (deprecated 2013 version). 

|Setting|_T_CutPairs|_T_CutPNO|_T_CutMKN|MP2pair treatment|
|---|---|---|---|---|
|LoosePNO|10<sup>_−_3</sup>|1_._00_×_10<sup>_−_6</sup>|10<sup>_−_3</sup>|semicanonical|
|NormalPNO|10<sup>_−_4</sup>|3_._33_×_10<sup>_−_7</sup>|10<sup>_−_3</sup>|semicanonical|
|TightPNO|10<sup>_−_5</sup>|1_._00_×_10<sup>_−_7</sup>|10<sup>_−_4</sup>|full iterative|

Given these explanations the various cut-off parameters that can be controlled in LPNO and DLPNO calculations should be understandable and are listed below. 

Individual thresholds should normally not be changed, as the defaults are sensible and lead to good cost/performance ratios. 

|%mdci TCutPairs<br>1e-4<br>TCutPNO<br>3.33e-7|# cut-off for the pair truncation<br># cut-off for the PNO truncation|
|---|---|
|TCutDO<br>1e-2|# cut-off for the DLPNO domain construction|
|TCutMKN<br>1e-3|# cut-off for the local fit|
||# for DLPNO2013: also domain construction|
||#<br>remaining options, tied to the three main<br>#<br>cut-offs, EXPERTS ONLY!|
|PNOSelection<br>OccNum<br>|# Options: OccNum (default), Energy, OccNum_En, All<br>|
|TCutEn 0.99<br>|# cut-off for energy-criterion selection<br>|
|TCutPNOTrace 0.99|# cut-off for trace-criterion selection|
|Localize<br>true|# flag for using localized orbitals|
|LocMet<br>AHFB|# Localization method.<br># Options: PM, FB, IAOIBO, IAOBOYS, NEWBOYS, AHFB|
|LocTol<br>1e-6|# Absolute threshold for the localization procedure|
||# Automatically adjusted by default.|
|LocTolRel<br>1e-8|# Relative threshold for the localization procedure|
|LocMaxIter<br>128|# Maximum number of localization iterations|
|LocRandom<br>1|# default, take random seed for any localization|
||# For internal orbitals: choose best of 32|
||# localizations. Switched off for AHFB|
|0|# take constant seed for any localization<br>|
||# (for testing)|
|LocNAttempts<br>np|# number of localization attempts|
||# default: number of processes, minimum 8, if|
||# randomize true 1, if randomize false|
||# any number larger or equal np, if randomize true|
|PNONorm<br>MP2Norm|# default, old IEPANorm can also be used|
||(near identical results)|
|NrMP2Pairs_Trip<br>1|# number of MP2 pairs to be included in the triples<br>calculation|
|PAOOverlapThresh 1e-8|# generation of non-redundant PAOs from|
||# redundant ones<br>|
|UseFullLMP2Guess false|# Use iterative full LMP2 (for DLPNO)|
|SinglesFockUsePNOs true|# compute the Singles Fock matrix (SFM) in PNOs.|
||# DLPNO2013: default for SinglesFockUsePNOs is false,|
||#<br>by default RIJCOSX is used for the SFM, except|
||#<br>when RIJK is given. In that case the RIJK-SFM<br>#<br>is used.|
|LMP2MaxIter<br>50|# max no of iterations in the MP2 equations|
|LMP2TolE<br>1e-7|# LMP2 energy convergence tolerance<br>|
|LMP2TolR<br>5e-7|# LMP2 residual convergence tolerance|
|LMP2ScaleTCutPNO|# PNO cutoff for LMP2 is: TCutPNO*LMP2ScaleTCutPNO|
||# Default: TCutPNO(DLPNO-MP2)/TCutPNO(DLPNO-CCSD)|
||# with respective TCutPNOs specific to|
||# Loose/Normal/TightPNO|
|LMP2FCut<br>1e-5|# LMP2 neglect cut-off for|
||off-diagonal Fock matrix elements|
|TCutTNO<br>0<br><br>|# Cut-off for triples natural orbitals (0=automatic)<br>|
|TCutPNOSingles<br>-1|# -1= use 0.03*TCutPNO|
|TCutPreScr<br>-1|# -1= use 0.01*TCutPairs for|
||multipoleestimatebasedscreening|
|TCutDeloc<br>0.1|<br># delocalization threshold for specification<br>of extended domains.|
||Necessary because PAOs are not strictly localized|
|TCutOSV<br>1e-6|# orbital specific virtuals used for pre-screening.<br>No critical|

TScaleMP2Pairs 0.1 TScaleMKNStrong 10 TScaleMKNWeak 100 

For larger systems and tighter thresholds the disk I/O of a DLPNO calculation may become challenging. In this case, it might be useful to keep some integrals in memory, if enough RAM is available. With the following flag 

%mdci StorageType Shared end 

ORCA will try to store certain much-used integrals in shared memory. If the amount of memory is not sufficient, ORCA will fall back to on-disk storage. **NOTE:** This flag will only work if all processes work on the same node. 

### **Notes** 

### **Orbital Localization** 

- _Localized orbitals_ for DLPNO are obtained via the Foster-Boys method with an augmented Hessian converger (AHFB) by default. 

- The localization tolerance (LocTol) is coupled to the SCF gradient tolerance (TolG) with a constant factor by default. Selecting specific SCF convergence settings (such as TightSCF) therefore also ensures obtaining a set of appropriately well converged localized orbitals. This can be overridden by setting a different value for LocTol. 

- An important feature of the augmented Hessian converger is that it systematically approaches a local maximum of the localization function (even though convergence to the global maximum cannot be guaranteed). As opposed to that, the conventional localization method (FB) may stop, for example, at a saddle point. In bad cases, this can lead to deviations of several kJ/mol in the DLPNO energy. Likewise, it can contribute towards lack of reproducibility of results. 

- No similar procedure has been implemented for the other localization methods (such as Pipek-Mezey) yet. The same problems as with the FB converger can occur in these cases. 

- No randomization is used for the AHFB converger. 

The old default orbital localization settings of ORCA 4.0 can be reproduced with the following options: 

%MDCI LocMet FB LocTol 1.0e-6 LocRandom 1 End 

Regarding the methods that employ randomization (FB, PM, IAOIBO, IAOBOYS) only, the following notes apply: 

- Generally, better DLPNO results are obtained when several runs of localization are undertaken using different initial guesses. The different initial guesses are obtained using randomization (LocRandom). 

- However, randomization of the initial guess can lead to differently localized MOs in different calculations. This can yield non-identical correlation energies, varying in the sub-kJ/mol range, for different runs on the same machine. 

- In order to yield identical correlation energy results, randomization can be switched off (LocRandom 0). However, switching off randomization only leads to identical results on the same machine, but can still lead to slightly different results (in the sub-kJ/mol range) on different machines. 

- Reproducibility of the correlation energy is expected to increase further if LocNAttempts is set to higher values. 

### **Reproducing Canonical Results** 

The input below shows how to perform a DLPNO calculation with settings that exactly reproduce the canonical RIMP2 result. They are not recommended for production use, but merely to show that if the local approximations are pushed, then the result coincides with the canonical one. If one would set _T_ CutPNO to zero this would give canonical RI-CCSD. However, this is an absurdly inefficient calculation and hence not done. 

_#_ 

! def2-SV(P) def2/JK def2-SVP/C RI-JK DLPNO-CCSD VeryTightSCF RI-MP2 _# obtain a result that only contains errors from the PNO approximation # but no others_ %mdci TCutPairs 0 TCutMKN 0 UseFullLMP2Guess true LMP2FCut 1e-9 LMP2MaxIter 25 LMP2TolE 1e-10 LMP2TolR 1e-11 PAOOverlapThresh 1e-9 end 

- ! Bohrs * xyz 0 1 C -1.505246952209632 1.048213673267046 -3.005665895986369 C 1.289678561934891 0.246429688933291 -3.259735682020124 C 2.834670835163566 1.157307360133605 -0.990383454919828 C 1.924119415395082 -0.128330938291771 1.465070676514038 C -0.931529472233802 -0.722841293992075 1.397639867298547 C -2.347670084056626 1.213332291655600 -0.217984867773136 H 2.084955694093313 0.973408301535989 -5.037750251258102 H 1.426532559234904 -1.831017720289521 -3.371063003813707 H -1.795307501459984 2.891278294563413 -3.927855043896308 H -2.709613973668925 -0.308515546176734 -4.026627646697411 H -4.404246093821399 0.941639912907262 -0.071175054238094 H -1.962867323232915 3.122079490952855 0.528101313545138 H -1.245096579039474 -2.621186110634707 0.594784162223769 H -1.699155144887690 -0.782162821007662 3.328959985756973 H 2.347109421287126 1.104305785540561 3.087624818244846 H 2.990679065503112 -1.888017241218143 1.775287572161196 H 4.862301668284708 0.796425411350593 -1.279131939569907 H 2.634027658640572 3.226752635113244 -0.827936424652650 

- * 

### **Including (semi)core orbitals in the correlation treatment** 

In some chemical applications some or all of the chemical (semi)core electrons must be included in the correlation treatment. In this case, it is necessary to tighten the TCutPNO thresholds for electron pairs in which chemical (semi)core electrons are involved. This is now the default in DLPNO calculations. 

For instance, one can decide to switch off the frozen-core approximation and include all the electrons in the correlation treatment. In this case, the program will use tighter thresholds by default for all electron pairs and Singles that involve chemical core electrons. Note that, in this case, the use of properly optimized basis functions for correlating the inner electrons is highly recommended. 

! DLPNO-CCSD(T) def2-SVP def2-SVP/C NoFrozenCore %mdci TSCALEPNO_CORE 0.01 # scaling factor for TCutPNO for electron pairs and # Singles involving chemical core electrons end * xyz 0 1 Ti 0.0001595288 0.0000775041 0.0000000000 F 1.7595996122 0.0000634675 -0.0000000011 

F -0.5865076471 1.6586935196 0.0000000018 F -0.5866248292 -0.8294172469 -1.4362516915 F -0.5866248311 -0.8294172443 1.4362516907 * 

Another option is to choose the involved chemical core electrons by using an energy window. In this way all electron pairs and Singles that involve chemical core electrons, which are in the defined energy window, are affected by TScalePNO_CORE. 

! DLPNO-CCSD(T) def2-SVP def2-SVP/C %method FrozenCore FC_EWIN end %mdci EWIN -40, 10000 end * xyz 0 1 Ti 0.0001595288 0.0000775041 0.0000000000 F 1.7595996122 0.0000634675 -0.0000000011 F -0.5865076471 1.6586935196 0.0000000018 F -0.5866248292 -0.8294172469 -1.4362516915 F -0.5866248311 -0.8294172443 1.4362516907 * 

A summary with the number of electrons affected by TScalePNO_Core for the examples just discussed is shown in Table Table 3.55. 

Table 3.55: Number of chemical core electrons included in the DLPNO calculation and affected by TScalePNO_Core for the TiF4 examples 

|Keyword|Chemical Core Electrons||Valence Electrons|
|---|---|---|---|
||Frozen|Included<sup>_a_</sup>||
|FrozenCore (default)|18|0|40|
|NoFrozenCore|0|18|40|
|EWIN -40, 10000|16|2|40|

### _a_ using TScalePNO_Core. 

By default, ORCA provides a chemical meaningful definition for the number of electrons which belong to the chemical core of each element. As already discussed, these default values define which pairs are affected by TScalePNO_Core. However, the user can modify the number of chemical core electrons for a specific element via the NewNCore keyword. 

! DLPNO-CCSD(T) def2-SVP def2-SVP/C NoFrozenCore %method NewNCore Ti 8 end end * xyz 0 1 Ti 0.0001595288 0.0000775041 0.0000000000 F 1.7595996122 0.0000634675 -0.0000000011 F -0.5865076471 1.6586935196 0.0000000018 F -0.5866248292 -0.8294172469 -1.4362516915 F -0.5866248311 -0.8294172443 1.4362516907 * 

In the previous example, the number of chemical core electrons for Ti has been fixed to 8. 

Starting from ORCA 6.0, in DLPNO calculations, tightened TCutPNO thresholds are used by default for “semicore” electron pairs involving the 3s and 3p orbitals of first-row transition metals.[464] This improves not only the accuracy 

of the results noticeably but also the efficiency of the computations as the system size grows (ref.). To reproduce results obtained with earlier versions, the number of semicore orbitals on first-row transition metals needs to be set to zero (the old default) instead of eight (the current default), as done below for a Zn atom with the NewNSemiCore keyword in the method block: 

%method NewNSemiCore Zn 0 end end 

### ℹ **Note** 

- Of course, if electrons are replaced by ECPs, they are not included in the correlation treatment. 

- If ECPs are used, the number for NewNCore has to include the electrons represented by the ECPs as well. E.g. if an element is supposed to have 60 electrons in the ECP and additional 8 electrons should be frozen in the correlation calculation, NewNCore should be 68. 

- The different sets of orbitals (chemical core electrons included in the correlation treatment and valence electrons) are localized separately in order to avoid the mixing of core and valence orbitals. 

## **3.12.11 Multi-Level Calculations** 

In many applications events are investigated that are located in a relatively small region of the system of interest. In these cases, combined quantum-mechanics/molecular-mechanics (QM/MM) approaches have been proved to be extremely useful, especially in the modeling of enzymatic reactions. The basic idea of any QM/MM method is to treat a small region of the system at the QM level and to use an MM treatment for the remaining part of the system. Alternatively, QM/QM methods, where different parts of a system are studied at various quantum mechanical levels, are also available. Quantum mechanical methods are more computationally demanding than the molecular mechanics treatment, and this limits the applicability of all-QM approaches. Nevertheless, QM/QM methods retain some strong advantages over QM/MM schemes. For instance, force field parameters for the molecular mechanics part of the calculation are not necessary, and thus there are no restrictions on the type of chemical systems that can be treated. Moreover, problems usually caused by boundaries between QM and MM parts do not occur. Finally, the accuracy of an all-QM calculation is expected to be higher compared to the accuracy of QM/MM approaches, that is limited by the MM treatment. 

In ORCA, the different methods that can be used in a QM/QM calculations are: 

- DLPNO-CCSD(T) with TightPNO thresholds 

- DLPNO-CCSD(T) with NormalPNO thresholds 

- DLPNO-CCSD(T) with LoosePNO thresholds 

- DLPNO-CCSD 

- DLPNO-MP2 

- HF 

The user can define an arbitrary number of _fragments_ in the input, the level of theory to be used for each fragment and for the interaction between different fragments . Localized molecular orbitals are then assigned to a given fragment on the basis of their Mulliken populations. 

The following example shows the calculation of a benzene dimer, for which the individual monomers are calculated on MP2 level, and the interaction between the two monomers is calculated on TightPNO DLPNO-CCSD(T) level. More realistic use cases are discussed in ref. [403]. 

! DLPNO-CCSD(T) Def2-SVP Def2-SVP/C %mdci UseFullLmp2Guess True TightPNOFragInter {1 2} MP2FragInter {1 1} {2 2} end 

|*xyz 0 1||||
|---|---|---|---|
|C(1)|1.393|0.000|0.0|
|H(1)|2.474|0.000|0.0|
|C(1)|0.695|1.206|0.0|
|H(1)|1.238|2.143|0.0|
|C(1)|-0.695|1.206|0.0|
|H(1)|-1.238|2.143|0.0|
|C(1)|-1.393|0.000|0.0|
|H(1)|-2.474|0.000|0.0|
|C(1)|-0.695|-1.206|0.0|
|H(1)|-1.238|-2.143|0.0|
|C(1)|0.695|-1.206|0.0|
|H(1)|1.238|-2.143|0.0|
|C(2)|2.333|1.33|3.5|
|H(2)|3.414|1.33|3.5|
|C(2)|1.635|2.536|3.5|
|H(2)|2.178|3.473|3.5|
|C(2)|0.245|2.536|3.5|
|H(2)|-0.298|3.473|3.5|
|C(2)|-0.453|1.33|3.5|
|H(2)|-1.534|1.33|3.5|
|C(2)|0.245|0.124|3.5|
|H(2)|-0.298|-0.813|3.5|
|C(2)|1.635|0.124|3.5|
|H(2)<br>*|2.178|-0.813|3.5|

- For the calculation of the interaction energy, the energy of the individual benzene monomer should be calculated on the accuracy level of the monomer in the dimer calculation, i.e. using MP2 with full LMP2 guess for the above example. 

All possible settings for the multi-level calculation are listed below. 

_# The one-keyword line defines the default method for the multi-level calculation. # Options here are DLPNO-CCSD(T) or DLPNO-CCSD with the addition of the # LoosePNO, NormalPNO and TightPNO keyword_ !DLPNO-CCSD(T) _# The below given keywords define the changes with respect to the # above given default method. The user should take care that each intra- or # interfragment combination is defined only once (unlike in the # example given below)_ %mdci LoosePNOFragInter {1 1} {2 2} # use LoosePNO settings for the intrafragment # pair energies of fragments 1 and 2 NormalPNOFragInter {1 2} # use NormalPNO settings for the interfragment # pair energies between fragment 1 and 2 TightPNOFragInter {1 3} # use TightPNO settings for the interfragment # pair energies between fragment 1 and 3 NormalPNOTightPairFragInter {1 2} # use NormalPNO settings but with TCutPairs # 1.e-5 for the interfragment pair energies # between fragment 1 and 2 LoosePNOTightPairFragInter {1 3} # use LoosePNO settings but with TCutPairs 1.e-5 # for the interfragment pair energies between # fragment 1 and 3 NoTriplesFragments 1, 2 # if all MOs of a triple are located on fragment # 1 and / or 2, the triple is neglected MP2FragInter {1 1} {2 2} # compute the intrafragment pair energies of # fragments 1 and 2 on MP2 level HFFragInter {1 1} {2 2} # compute the intrafragment energies on HF 

(continued from previous page) UseFullLmp2Guess false # level default = false, # if MP2FragInter is used: default = true end *xyz 0 1 C(1) 1.393 0.000 0.0 H(1) 2.474 0.000 0.0 ... 

## **3.12.12 Multi-Level Calculations for IP and EA-EOM-DLPNO-CCSD** 

The multi-layer method can be used to include the environmental effect in IP-and EA-EOM-DLPNO-CCSD method. A typical input file for the multi-layer IP-EOM-CCSD method will look like 

! IP-EOM-DLPNO-CCSD TightSCF NORMALPNO def2-SVP def2-SVP/C def2/J RIJCOSX 

%mdci nroots 4 DTOl 1e-7 NORMALPNOFragInter { 1 1} LOOSEPNOFragInter { 1 1} HFFRAGMENTINTERACTION { 2 2} end *xyz 0 1 C(1) 2.782064 -1.456235 0.000000 C(1) 1.478695 -0.729491 0.000000 C(1) 0.274461 -1.343436 0.000000 N(1) -0.914790 -0.659079 0.000000 C(1) -0.988897 0.709718 0.000000 N(1) 0.241239 1.324758 0.000000 H(1) 0.224165 2.335424 0.000000 C(1) 1.507368 0.726274 0.000000 O(1) 2.518005 1.411594 0.000000 O(1) -2.043648 1.337449 0.000000 H(1) -1.808257 -1.143873 0.000000 H(1) 0.182931 -2.420317 0.000000 H(1) 2.626386 -2.532891 0.000000 H(1) 3.370859 -1.183830 -0.874506 H(1) 3.370859 -1.183830 0.874506 O(2) -3.661424 -0.883408 0.000000 H(2) -3.462053 0.068032 0.000000 H(2) -4.615649 -0.964529 0.000000 * 

Here the example is a mono-hydrated thymine molecule, where the thymine is treated at the main fragment and water is treated at the environment. It will result in the following output 

---------------------EOM-CCSD RESULTS (RHS) ---------------------IROOT= 1: 0.322826 au 8.785 eV 70852.1 cm**-1 Amplitude Excitation -0.689911 37 -> x Percentage singles character= 96.89 IROOT= 2: 0.364959 au 9.931 eV 80099.2 cm**-1 Amplitude Excitation -0.689956 35 -> x 

Percentage singles character= 95.49 IROOT= 3: 0.378175 au 10.291 eV 82999.9 cm**-1 Amplitude Excitation -0.691827 36 -> x Percentage singles character= 93.93 IROOT= 4: 0.403845 au 10.989 eV 88633.7 cm**-1 Amplitude Excitation -0.690254 34 -> x Percentage singles character= 96.55 The result of a full a IP-EOM-DLPNO-CCSD calculation with NormalPNO setting would have looked like IROOT= 1: 0.322576 au 8.778 eV 70797.3 cm**-1 Amplitude Excitation 0.689734 37 -> x Percentage singles character= 96.88 IROOT= 2: 0.364691 au 9.924 eV 80040.3 cm**-1 Amplitude Excitation -0.689947 35 -> x Percentage singles character= 95.50 IROOT= 3: 0.377966 au 10.285 eV 82954.0 cm**-1 Amplitude Excitation -0.691801 36 -> x Percentage singles character= 93.94 IROOT= 4: 0.402497 au 10.953 eV 88337.9 cm**-1 Amplitude Excitation -0.690138 34 -> x Percentage singles character= 96.50 

The result of a full a IP-EOM-DLPNO-CCSD calculation with NormalPNO setting would have looked like 

The results in multi-layer IP-EOM-DLPNO-CCSD method has been found to be in excellent agreement with standard variant. The _MP_ 2 _FragInter_ treatment is not available for the EOM method. To get a reasonable accuracy one need to treat the fragment from where the ionization is happening (thymine in the above example) at the highest possible level. The interaction between the main fragment (thymine) and environment (water) should be treated at the intermediate level accuracy. The environment can safely be treated with _HFFragInter_ for almost all the cases. One can decide the size of the main fragment by looking at HF occupied orbitals as the Koopmans’ approximation is a very good zeroth order guess for the IP values. The electron attached states are much less localized as compared to the ionization problem. Consequently, the multi-layer EA-EOM-DLPNO-CCSD requires much more tighter thresholds than the IP variant. An typical input file for multi-layer EA-EOM-DLPNO-CCSD will look as follows. 

! EA-EOM-DLPNO-CCSD NORMALPNO ma-def2-SVP RIJCOSX aug-cc-pVDZ/C def2/J 

%mdci NRoots 4 FollowCIS true TCutPNOSingles 1e-12 MaxIter 2000 DTol 1e-7 NDAV 10 NormalPNOFragInter { 1 1 } LoosePNOFragInter { 1 2 } { 2 2 } end * xyz 0 1 N(1) -1.114 -0.934 -3.554 C(1) -0.343 -0.202 -4.483 

|H(1)|-0.668|-0.311|-5.520|
|---|---|---|---|
|C(1)|0.635|1.107|-2.633|
|O(1)|1.241|2.018|-2.013|
|N(1)|0.022|0.050|-1.776|
|H(1)|-0.069|0.339|-0.800|
|C(1)|-0.975|-0.782|-2.233|
|O(1)|-1.697|-1.422|-1.333|
|C(1)|1.087|1.852|-4.986|
|H(1)|1.673|2.594|-4.418|
|H(1)|1.771|1.340|-5.697|
|H(1)|0.348|2.403|-5.609|
|H(1)|-1.823|-1.635|-3.888|
|N(2)|-4.904|-4.773|-4.958|
|H(2)|-4.634|-3.987|-5.572|
|C(2)|-4.875|-4.201|-3.599|
|C(2)|-3.704|-3.226|-3.310|
|H(2)|-5.818|-3.646|-3.423|
|H(2)|-4.859|-5.012|-2.850|
|O(2)|-3.026|-2.826|-4.301|
|H(2)|-4.078|-5.386|-5.029|
|O(2)|-3.559|-2.899|-2.077|
|H(2)|-2.494|-2.057|-1.754|
|C(2)<br>end|0.440|0.898|-4.018|

It is a thymine-glycine complex where the thymine is treated as the main fragment and glycine as the environment. One needs to use a more tighter value of _TCutPNOSingles_ for EA as in the case of standard EA-EOM-DLPNOCCSD. The _TCutPNOSingles_ for the respective fragments automatically gets adjusted based on their respective _TCutPNO_ values. The output will be 

---------------------EOM-CCSD RESULTS (RHS) ---------------------IROOT= 1: -0.039822 au -1.084 eV -8739.9 cm**-1 Amplitude Excitation 0.689012 x -> 53 Percentage singles character= 93.33 IROOT= 2: 0.025156 au 0.685 eV 5521.0 cm**-1 Amplitude Excitation -0.614385 x -> 54 0.139410 x -> 55 0.297903 x -> 59 Percentage singles character= 96.86 IROOT= 3: 0.044569 au 1.213 eV 9781.7 cm**-1 Amplitude Excitation 0.116867 x -> 54 0.684240 x -> 55 Percentage singles character= 98.16 IROOT= 4: 0.053677 au 1.461 eV 11780.7 cm**-1 Amplitude Excitation 0.695211 x -> 56 Percentage singles character= 98.12 

The results are in excellent agreement with the standard EA-EOM-DLPNO-CCSD method. 

---------------------EOM-CCSD RESULTS (RHS) 

---------------------IROOT= 1: -0.038862 au -1.057 eV -8529.3 cm**-1 Amplitude Excitation -0.689412 x -> 53 Percentage singles character= 93.47 IROOT= 2: 0.025448 au 0.692 eV 5585.2 cm**-1 Amplitude Excitation -0.654101 x -> 54 0.131404 x -> 55 0.207630 x -> 59 Percentage singles character= 97.47 IROOT= 3: 0.044651 au 1.215 eV 9799.8 cm**-1 Amplitude Excitation 0.112183 x -> 54 0.684562 x -> 55 Percentage singles character= 98.17 IROOT= 4: 0.053780 au 1.463 eV 11803.3 cm**-1 Amplitude Excitation 0.695635 x -> 56 Percentage singles character= 98.16 

To get the reasonable accuracy in multi-layer EA-EOM-CCSD one need to treat the environment and inter-fragment interaction atleast at _LoosePNOFragInter_ level. 

## **3.12.13 Excited States (EOM/STEOM/ADC)** 

The computation of excited states is described in section _Excited States Calculations_ . 

## **3.12.14 Keywords** 

The keywords for the “simple” input lines are listed in Table 3.56. The %mdci block options are listed below: 

%mdci citype CISD # CI singles+doubles QCISD # quadratic CI (singles+doubles) CCSD # coupled-cluster singles+doubles CEPA_1 # coupled-electron pair approximation ''1'' CEPA_2 # CEPA_3 # NCEPA_1 # our slightly modified versions of CEPA NCEPA_2 # and CPF NCEPA_3 # NCPF_1 # NCPF_2 # NCPF_3 # ACPF # averaged coupled-pair functional ACPF_2 # Gdanitz modification of it NACPF # our modification of it AQCC # Szalay + Bartlett SEOI # a strictly size extensive energy functional # maintaining unitary invariance (not yet # available for UHF) ewin -3,1e3 # orbital energy window to determine which # MOs are included in the treatment # (respects settings in %method block) Singles true # include single excitations in the 

(continued from previous page) # treatment (default true) Triples 0 # (T) correction in CCSD(T)/QCISD(T) # default is no triples 1 # Algorithm 1 (lots of memory, fast) 2 # Algorithm 2 (less memory, about 2x slower, # not yet available for UHF) Brueckner true # use Brueckner orbitals # (default false) Denmat none # no evaluation of density matrices linearized # density matrix obtained by retaining # only CEPA_0-like terms, i.e., those # linear in the excitation amplitudes unrelaxed # unrelaxed density matrices, i.e., # density matrices without orbital # relaxation orbopt # perform orbital optimization yielding # fully relaxed density matrices (if # citype chosen as CCSD or QCISD this option # implies evaluation of the Z vector). # (default: linearized) ZSimple true # simplified evaluation of the Z vector # in case of orbital optimized CCD # (citype chosen as CCSD or QCISD and # Denmat as orbopt) by using an # analytical formula false # explicit solution of Z vector # equations # in case of orbital optimized CCD # (default: false) UseQROs # use of quasi-restricted orbitals # (default false) Localize 0 # use localized MOs. Presently very little # use is made of locality. It may help # for interpretations. Localization is # incompatible with the (T) correction PM # Use Pipek-Mezey localized MOs FB # use Foster-Boys localized MOs NatOrbIters 0 # Perform natural orbital iterations. # default is none. Not possible for CCSD # and QCISD pCCSDAB # the three parameters for parametrized pCCSDCD # coupled-cluster (default is 1.0 which pCCSDEF # corresponds to normal CCSD # this defines how the rate limiting step is handled # MO and AOX need lots of disk and I/O but if they # can be done they are fast KCOpt KC_MO # Perform full 4-index transformation KC_AOBLAS# AO direct with BLAS (preferred) # (not yet available for UHF, switch to KC_AOX) KC_AO # AO direct handling of 3,4 externals # (not yet available for UHF, switch to KC_AOX) KC_RI # RI approximation of 3,4 externals # (not yet available for UHF) KC_RI2 # Alternative RI (not recommended) # (not yet available for UHF) KC_AOX # Do it from stored AO exchange integrals PrintLevel 2 # Control the amount of output. For 3 and # higher things like pair correlation # energies are printed. MaxIter 35 # Max. number of iterations # How the integral transformation is done. 

# Note that it is fine to do AOX or AO or AOBLAS # together with trafo_ri TrafoType trafo_jk # Partial trafo to J+K operators trafo_ri # RI transformation of all # integrals up to 2-externals # (3-ext for (T))and rest on the # fly trafo_full # Full four index transformation. # Automatically chosen for # KCOpt=KC_MO MaxCore 350 # Memory in MB - used for integral # trafos and batching and for storage of # integrals and amplitudes # don't be too generous STol 1e-5 # Max. element of the residual vector # for convergence check LShift 0.3 # Level shift to be used in update of # coefficients MaxDIIS 7 # Max number of DIIS vectors to be stored # this lets you control how much and what is residing # in central memory. May speed up things. Note that # MaxCore is not respected here InCore 0 # nothing in core 1 # + sigma-vector and amplitudes (default) 2 # + Jij(a,b) Kij(a,b) operators 3 # + DIIS vectors 4 # + 3-external integral Kia(b,c) 5 # + 4-external integrals Kab(c,d) # this is identical to ALL # the default is AUTO which means that incore # is chosen based on MaxCore #--------------------------------# DLPNO specific settings: # See local correlation section! #--------------------------------- 

end 

Table 3.56: Simple input keywords for the MDCI module. 

|Keyword|Description|
|---|---|
|_Canonical method selection_||
|CCSD|Coupled-cluster singles and doubles|
|CCSD(T)|Same with perturbative triples correction|
|CCSD-F12|CCSD with F12 correction|
|CCSD(T)-F12|CCSD(T) with F12 correction|
|CCSD-F12/RI|CCSD with RI-F12 correction|
|CCSD-F12D/RI|CCSD with RI-F12 correction employing the D approximation (less expensive)|
|CCSD(T)-F12/RI|CCSD(T) with RI-F12 correction|
|CCSD(T)-F12D/RI|CCSD(T) with RI-F12 correction employing the D approximation (less expensive)|
|QCISD|Quadratic Configuration interaction|
|QCISD(T)|Same with perturbative triples correction|
|QCISD-F12|QCISD with F12 correction|
|QCISD(T)-F12|QCISD(T) with F12 correction|
|QCISD-F12/RI|QCISD with RI-F12 correction|
|QCISD(T)-F12/RI|QCISD(T) with RI-F12 correction|
|NCPF/1|A “new” modified coupled-pair functional|
|CEPA/1|Coupled-electron-pair approximation|
|NCEPA/1|The CEPA analogue of NCPF/1|
|RI-CEPA/1-F12|RI-CEPA with F12 correction|
|MP3|MP3 energies|
|SCS-MP3|Grimme’s refined version of MP3|
|_Integral handling for the can_|_onical methods_|

continues on next page 

Table 3.56 – continued from previous page 

|Keyword|Description|
|---|---|
|AOX-<Method>|Compute the 3- and 4-external integrals from pre-stored AO integrals<br>l|
|AO-<Method>|Compute the 3- and 4-external contributions on the fly|
|MO-<Method>|(Default) Perform a full four index integral transformation|
|RI-<Method>|Use RI-approximation for all integrals|
|RI34-<Method>|Use RI-approximation for 3- and 4-external integrals|
|_Local correlation method se_|_lection_<br>|
|DLPNO-CCSD|Domain based local pair natural orbital coupled-cluster method with single and double excitations|
|DLPNO-CCSD(T)|DLPNO-CCSD with perturbative triple excitations|
|DLPNO-CCSD(T1)|DLPNO-CCSD with iterative perturbative triple excitations|
|DLPNO-CCSD-F12|DLPNO-CCSD with F12 correction employing an efficient form of the C approximation|
|DLPNO-CCSD-F12/D|DLPNO-CCSD-F12 with approach D (less expensive than the C approximation)<br>fi|
|DLPNO-CCSD(T)-F12|DLPNO-CCSD(T) with F12 correction employing an efficient form of the C approximation|
|DLPNO-CCSD(T)-F12/<br>D|DLPNO-CCSD(T)-F12 with approach D (less expensive than the C approximation)|
|DLPNO-CCSD(T1)-F12|DLPNO-CCSD(T1) with F12 correction employing an efficient form of the C approximation|
|DLPNO-CCSD(T1)-F12/<br>D<br>_Local correlation accuracy_|DLPNO-CCSD(T1)-F12 with approach D (less expensive than the C approximation)<br>_control_|
|LoosePNO|Selects loose DLPNO thresholds (cf. TableTable 3.52)|
|NormalPNO|Selects default DLPNO thresholds (cf. TableTable 3.52)|
|NormalPNO/2026|Slightly more accurate than default DLPNO thresholds (cf. TableTable 3.53)|
|MediumPNO|Selects medium DLPNO thresholds (cf. TableTable 3.52) proposed by Hansen et al.[463]|
|TightPNO|Selects tight DLPNO thresholds (cf. TableTable 3.52)|
|TightPNO/2026|More accurate than tight DLPNO thresholds (cf. TableTable 3.53)|
|VeryTightPNO|Selects very tight DLPNO thresholds (cf. TableTable 3.52)<br>i|
|DLPNO-HFC1|Tightened truncation setting for DLPNO-CCSD hyperfine coupling constants calculation|
|DLPNO-HFC2|Tighter truncation settingthan forDLPNO-HFC1|


