# **5.27 The Spin-Orbit Coupling Operator** 

Several variants of spin-orbit coupling operators can be used for property calculations [801]. They are based on effective potential and mean-field approaches, and have various parameters that can be selected via the %rel block. Note that the SOMF operator depends on the density matrix, so the operator itself can differ for example between a CASSCF and an MRCI calculation. 

By default, the SOMF integral approximation follows the approximation used to construct the SCF Fock matrix, unless a different SOC operator is selected explicitly. For example, an RIJK SCF calculation uses RIJK-SOMF, RIJCOSX uses RIJCOSX-SOMF, and RIJONX uses RIJONX-SOMF. These choices may be overridden by an explicit SOC simple-input keyword or by setting SOCFlags in the %rel block. There is no single SOCFlags tuple representing this automatic selection. 

For example, the fully analytical SOMF operator can be selected explicitly using the following input: 

%rel SOCType 3 SOCFlags 1,4,4,0 end 

This is equivalent to the simple input keyword SOMF. The available simple input keywords and their equivalent %rel settings are listed in Table 5.28, and the individual %rel block options are documented in Table 5.29. The SOC operators are described in more detail in [801]. 

More details on the (deprecated) AMFI-A approach which uses pre-calculated atomic densities can be found in [802]. 

The Breit-Pauli spin-orbit coupling operator is given by: 

<!-- Start of picture text -->
H ˆSOC = H ˆSOC (1) + H ˆ SOC (2) (5.184)<br><!-- End of picture text -->

with the one- and two-electron contributions 

<!-- Start of picture text -->
( r i − R A )  × p i<br>H ˆSOC (1) = α 2 2 � i � A ZA | r i − R A| 3 s ˆ i ≡ α 2 2 � i � A ZAriA − 3 ^l iA ^s i (5.185)<br>( r i − r j )  × p i<br>H ˆSOC (2) =  − α 2 2 � i � j̸ = i | r i − r j| 3 ( ^s i  + 2 ^s j ) (5.186)<br>≡− α 2<br>2 � � ^l ijrij − 3 ( ^s i  + 2 ^s j ) (5.187)<br>i j̸ = i<br><!-- End of picture text -->

### ℹ **Note** 

One attractive possibility is to represent the SOC by the spin-orbit mean-field (SOMF) method developed by Hess et al.,[803] widely used in the AMFI program by Schimmelpfennig [804] and discussed in detail by Berning et al.[805] as well as in ref. [801]. In terms of an (orthonormal) one-electron basis, the matrix elements of the SOMF operator are: 

<!-- Start of picture text -->
h K pq ;SOC = � p ��� h ˆ K 1 el− SOC��� q �<br>+ � Prs �� pq �� g ˆ K SOC�� rs � − 3 2 � pr �� g ˆ K SOC�� sq � − 3 2 � sq �� g ˆ K SOC�� pr �� (5.188)<br>rs<br><!-- End of picture text -->

and: 

<!-- Start of picture text -->
h ˆ 1 k el− SOC ( r i ) = α 2 2 � � ZAriA − 3 ^l iA ; k (5.189)<br>i A<br>g ˆ k SOC ( r i, r j ) =  − α 2 2 ^l ij ; krij − 3 (5.190)<br><!-- End of picture text -->

**^l** _iA_ = ( **^r** _i −_ **R** _A_ ) _×_ **^p** _i_ is the angular momentum of the _i_ ’th electron relative to nucleus _A_ . The vector **^r** _iA_ = **^r** _i −_ **R** _A_ of magnitude _riA_ is the position of the _i_ ’th electron relative to atom _A_ . Likewise, the vector **^r** _ij_ = **^r** _i −_ **^r** _j_ of magnitude _rij_ is the position of the _i_ th electron relative to electron _j_ and<sup>**^**</sup> **l** _ij_ = ( **^r** _i −_ **^r** _j_ ) _×_ **^p** _i_ is its angular momentum relative to this electron. **P** is the charge density matrix of the electron ground state ( _Ppq_ = �0 _SS_ �� _Eqp_ �� 0 _SS_ �with _Eq_<sup>_p_=</sup><sup>_a_+</sup> _pβ_<sup>_aqβ_+</sup><sup>_a_</sup> _pα_<sup>+</sup><sup>_aqα_where</sup><sup>_a_+</sup> _pσ_<sup>and</sup><sup>_aqσ_are the usual Fermion creation and</sup> annihilation operators). 

This operator would be hard to handle exactly; therefore it is common to introduce mean field and/or effective potential approaches in which the operator is written as an effective one-electron operator: 

<!-- Start of picture text -->
H ˆSOC ∼ = � ^h ( i eff) ^s i (5.191)<br>i<br><!-- End of picture text -->

The simplest approximation is to simply use the one-electron part and regard the nuclear charges as adjustable parameters. Reducing their values from the exact nuclear charge is supposed to account in an average way for the screening of the nuclear charge by the electrons. In our code we use the effective nuclear charges of Koseki et al. ([806, 807, 808]) This approximation introduces errors which are usually smaller than 10% but sometimes are larger and may approach 20% in some cases. The approximation is best for first row main group elements and the first transition row (2p and 3d elements). For heavier elements it becomes unreliable. 

A much better approximation is to take the two-electron terms into account precisely. Without going into details here – the situation is as in Hartree-Fock (or density functional) theory and one gets Coulomb, exchange and correlation terms. The correlation terms (evaluated in a local DFT fashion) are negligible and can be safely neglected. They are optionally included and are not expensive computationally. The Coulomb terms is (after the one-electron term) the second largest contribution and is expensive to evaluate exactly. The situation is such that in the Coulomb-part the spin-other orbit interaction (the second term in the two-electron part) does not contribute and one only has to deal with the spin-own-orbit contribution. The exact evaluation is usually too expensive to evaluate. The RI and seminumeric approximation are much more efficient and introduce only minimal errors (on the order of usually not more than 1 ppm in g-tensor calculations for example) and are therefore recommended. The RI approximation is computationally 

more efficient. Please note that you have to specify an auxiliary basis set to take advantage of the RI approximation, even if the preceding SCF calculation does not make use of any form of RI. The one-center approximation to the Coulomb term introduces much larger errors. The fully numeric method is both slower and less accurate and is not recommended. 

The exchange term has contributions from both the spin-own-orbit and spin-other-orbit interaction. These are taken both into account in the mean-field approximation which is accessed by Flag 3 = 3. Here a one-center approximation is much better than for the Coulomb term since both the integrals and the density matrix elements are short ranged. Together with the Coulomb term this gives a very accurate and inexpensive SOC operator. More complete exchange treatments are described below. The DFT-Veff operator suffers from not treating the spin-other-orbit part in the exchange, which gives significant errors (also, local DFT underestimates the exchange contributions from the spin-same-orbit interaction by some 10% relative to HF but this is not a major source of error). However, it is interesting to observe that in the precise analytical evaluation of the SOMF operator, the spin-other-orbit interaction is exactly -2 times the spin-own-orbit interaction. Thus, in the DFT framework one gets a _much_ better SOC operator if the sign of the DFT exchange term is simply reversed! This is accessed by Flag 3 = 2. 

## **5.27.1 Integral Approximations for SOMF** 

The SOMF approximation reduces the two-electron spin-orbit interaction to an effective one-electron operator that depends on the density matrix. The remaining Coulomb-like and exchange-like contributions can be evaluated with different integral approximations. The following implementations use the same integral strategies as the SCF calculation: 

- **RIJK-SOMF** uses resolution of the identity for both the Coulomb-like contribution (RI-J) and the exchange-like contribution (RI-K). 

- **RIJCOSX-SOMF** combines RI-J for the Coulomb-like contribution with the chain-of-spheres (COSX) seminumerical approximation for the exchange-like contribution. 

- **RIJONX-SOMF** uses RI-J for the Coulomb-like contribution and evaluates the exchange-like contribution analytically, without the RI-K or COSX approximation. 

These methods retain the full exchange contribution within their respective integral approximations, rather than restricting it to one-center integrals as in RI-SOMF(1X). For comparison, SOMF evaluates both Coulomb and exchange analytically, whereas RI-SOMF(1X) uses RI-J together with the one-center exchange approximation. 

**Automatic selection.** Unless the user requests a particular SOC operator, ORCA selects the SOMF integral approximation corresponding to the SCF integral treatment. An SCF calculation using RIJK, RIJCOSX, or RIJONX therefore selects RIJK-SOMF, RIJCOSX-SOMF, or RIJONX-SOMF, respectively. Fully analytic exchange and Coulomb correspond to SOMF. The selection can be overridden with the corresponding simple-input keyword (for example, RIJK-SOMF) or by setting the four SOCFlags explicitly in %rel. 

All RI-based variants require an appropriate auxiliary basis for the Coulomb contribution, and RIJK-SOMF also needs an auxiliary basis suitable for RI-K. If the SCF calculation does not already provide the required auxiliary basis, one must be supplied separately. The available keywords and their equivalent %rel settings are collected in Table 5.28. 

## **5.27.2 Exclusion of Atomic Centers** 

In ORCA it is possible to change the spin-orbit coupling operator in order to exclude contributions from user-defined atoms. This approach can be useful, for example, in quantifying the contribution of the ligands to the zero-field splitting (ZFS); for an application of this method see Ref. [809]. 

This is illustrated for the calculation of the SOC contribution to the ZFS of the triplet oxygen molecule. Using the input below we start by a normal calculation of the ZFS, including both oxygen atoms. Note that we use here the effective nuclear charge operator. This is required as not all implemented SOC operators are compatible with the decomposition in terms of individual centers contributions. 

! def2-TZVP def2-TZVP/C %casscf Nel 8 NOrb 6 

Mult 3,1 NRoots 1,3 rel DoSOC true end end %rel SOCType 1 end *XYZ 0 3 O 0 0 0 O 0 0 1.207 * 

The calculated value of the D parameter is approximately 2.573 cm<sup>_−_1</sup> . In a second calculation we exclude the contribution from the first oxygen atom. For this we change the %rel block to the one below. 

%rel SOCType 1 SOCOff 0 end 

Now the D parameter is calculated to be approximately 0.643 cm<sup>_−_1</sup> , a result that deviates quite significantly from half of the value calculated previously, implying that non-additive effects are important. In addition to the effective nuclear charge operator, the AMFI-A operator described previously can be used. Given that this is based on precalculated atomic densities, it might be preferred for heavier elements where the effective nuclear charge operator becomes unreliable. The method is not limited to CASSCF calculations as described above, and can be used in DFT, MRCI and ROCIS calculations. 

## **5.27.3 Keywords** 

Table 5.28: Simple input keywords for selecting the SOC operator and their equivalent %rel block settings. 

|Keyword|SOCType|SOCFlags|SOCMaxCenter|Description|
|---|---|---|---|---|
|ZEFF-SOC|1|||Effective nuclear charge approximation|
|SOMF|3|1,4,4,0|4|Fully analytical Coulomb and exchange contributions|
|RIJONX-SOMF|3|1,3,4,0|4|RI-J Coulomb and fully analytical exchange contribu-<br>tions|
|RIJK-SOMF|3|1,3,5,0|4|RI-J Coulomb and RI-K exchange contributions|
|RIJCOSX-SOMF|3|1,3,6,0|4|RI-J Coulomb and COSX exchange contributions|
|SOMF(1X)|3|1,2,3,0|4|Seminumerical Coulomb and one-center exchange<br>contributions|
|RI-SOMF|3|1,3,3,0|4|Alias forRI-SOMF(1X)|
|RI-SOMF(1X)|3|1,3,3,0|4|RI-J Coulomb and one-center exchange contributions|
|SOMF(4X)|3|1,2,4,0|4|Seminumerical Coulomb and fully analytical exchange<br>contributions|
|RI-SOMF(4X)|3|1,3,4,0|4|RI-J Coulomb and fully analytical exchange contribu-<br>tions; equivalent toRIJONX-SOMF|
|VEFF-SOC|3|1,3,1,1|4|Effective potential with RI-J Coulomb, local X-alpha<br>exchange and local DFT correlation contributions|
|VEFF(-2X)-SOC|3|1,3,2,1|4|Effective potential as inVEFF-SOC, but with the sign<br>of the local exchange contribution reversed|
|AMFI|3|1,4,3,0|1|Atomic mean-field approximation with one-center in-<br>tegrals|

If no SOC operator is explicitly selected, the SOMF integral approximation is chosen automatically according to the integral treatment used in the SCF calculation. See _Integral Approximations for SOMF_ for details. 

Table 5.29: %rel block keywords relevant to the construction of the spin-orbit coupling operator. 

|Keyword|Option|Suboption|Description|
|---|---|---|---|
|**SOC Operator S**|**election**|||
|SOCType|0||No spin-orbit coupling operator|
||1||Effective nuclear charge approximation|
||2<br>||Deprecated<br>if|
||3||Default: mean-field/effective potential operator|
||4||Deprecated|
|**Construction of t**|**he Mean-Field/Effective P**|**otential Operator**||
|SOCFlags|1,4,4,0||Example setting for the fully analytical SOMF operator.<br>Specifies the treatment of the one-electron, Coulomb, ex-<br>change and correlation contributions, respectively. Only op-<br>erative forSOCType 3. If not explicitly set, the integral ap-<br>proximation is selected automatically.|
||Flag 1||_One-electron contribution_|
|||0|Neglect the one-electron contribution|
|||1|Include the one-electron contribution|
||Flag 2||_Coulomb contribution_|
|||0|Neglect the Coulomb contribution|
|||1|Fully numerical evaluation (not recommended)<br>|
|||2|Seminumerical evaluation<br>|
|||3|Resolution-of-the-identity approximation (RI-J)|
|||4|Fully analytical evaluation|
||Flag 3||_Exchange contribution_<br>|
|||0|Neglect the exchange contribution<br>|
|||1|Local X-alpha exchange approximation<br>|
|||2|Local X-alpha exchange approximation with reversed sign|
|||3|<br>Analytical one-center exchange integrals, including the spin-<br>other-orbit interaction|
|||4|Fully analytical exchange integrals|
|||5|Resolution-of-the-identity approximation for exchange (RI-<br>K)<br>|
|||6|Chain-of-spheres approximation for exchange (COSX)|
||Flag 4||<br>_Correlation contribution_|
|||0|Neglect local DFT correlation|
|||1|Include local DFT correlation using VWN5|
|Xalpha|0.7||Default X-alpha parameter for the local exchange approxi-<br>mation (SOCFlagsFlag 3 =1or2)|
|SOCMaxCenter|4||Default: maximum number of atomic centers included in the|
||||integrals. Values other than 4are not fully consistently im-<br>plemented; it is recommended to retain4for general SOMF<br>calculations.|
||1||Restrict the integrals to one-center contributions, as in the|
|**f  **|||AMFI approximation|
|**Effective Nuclear**|**Charges**|||
|Zeff[Z]|0.0||Example value for the effective nuclear charge of the ele-|
||||ment with atomic numberZ. Operative forSOCType 1. For<br>f|
||||example, Zeff[26] 0.0 sets the effective nuclear charge<br>|
||||of iron to zero.|
|**Exclusion of Ato**|**mic Centers**|||
|SOCOff|0,5||Example list of atomic indices for which SOC contributions|
||||are excluded. Atomic indices are zero-based. Applicable to|
||||SOC operators that support decomposition into individual<br>atomic-center contributions.|

Table 5.30: %casscf block keywords relevant to spin-orbit coupling calculations. 

|Keyword<br>Option|Suboption|Description|
|---|---|---|
|**Relativistic Settings - rel Subblock**|||
|rel…end||Open and close the relativistic settings subblock|
|DoSOC|true|Enable spin-orbit couplingcalculations|


