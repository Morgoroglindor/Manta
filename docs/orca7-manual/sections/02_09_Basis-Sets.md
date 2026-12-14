# **2.9 Basis Sets** 

ORCA provides a large number of natively implemented _orbital_ and _auxiliary basis sets_ alongside various _effective core potentials (ECPs)_ that can be combined with them. Among the all-electron orbital basis options are the _generally and partially generally contracted families_ , which provide systematic basis sets for non-relativistic and scalar-relativistic calculations. For use with _scalar-relativistic methods like ZORA, DKH, or X2C_ , specialized _relativistic basis sets_ are available as well. Furthermore, other basis sets can be _read from external files_ . Most built-in basis sets and ECPs were obtained from the Basis Set Exchange[3] or its predecessor, the EMSL library, and the input format in ORCA is closely related to the “GAMESS-US” format. 

## **2.9.1 Basic Usage** 

The easiest way to use orbital and auxiliary basis sets in ORCA is via the simple input keywords. All available orbital basis set keywords can be found in Section 2.9.2 and all auxiliary basis set options in Section 2.9.4. For example, the Karlsruhe def2-TZVP basis set can be invoked via the def2-TZVP keyword. 

! def2-TZVP 

### ℹ **Note** 

Some basis sets like the _Karlsruhe def2_ employ _ECPs_ by default for heavy elements, in this case the def2-ECP. The explicit control of the ECPs is described in Section 2.9.5. 

_Auxiliary basis sets_ needed for _resolution-of-the-identity (RI)_ can be defined in the same way. In this example, Weigend’s universal def2/J auxiliary basis is used. 

! def2-TZVP def2/J 

### ℹ **Note** 

Note that for many calculations, RI is activated by default (e.g. _RIJCOSX_ for _hybrid DFT_ ). Accordingly, the def2/J auxiliary basis is automatically invoked by default as well if not otherwise specified. In scalar relativistic calculations, the default is SARC/J instead. 

Note that there are three separate slots for auxiliary basis sets for RI: 

- AuxJ is the Coulomb-fitting basis for the _RI-J_ , _RIJDX/RIJONX_ , and _RIJCOSX_ approximations. 

- AuxJK is the Coulomb- and exchange-fitting basis used for _RI-JK_ . 

- AuxC is used for RI-based integral generation steps in post-SCF dynamical electron correlation methods, such as _RI-MP2_ , _RIJK-MP2_ , _DLPNO-MP2_ , and _DLPNO-CC_ . In RIJK-MP2, AuxC and AuxJK are checked for identity; using the same suitable fitting basis can allow RI intermediates to be reused in analytical gradients. The fitting basis must nevertheless be adequate for the correlation calculation. 

Finally, _F12 methods_ require a complementary auxiliary basis set (CABS), in addition to the _specialized orbital basis_ (and possibly AuxC), for example: 

! F12-RI-MP2 cc-pVDZ-F12 cc-pVDZ-F12-CABS cc-pVTZ-F12-MP2Fit 

Specifying an auxiliary basis with the simple input keyword, assigns it to the corresponding slot. However, each basis slot, as well as the ECP, can be assigned explicitly in the %basis block. For example, a “/JK” basis may be assigned to AuxJ in this way. 

%basis Basis "def2-TZVP" # The orbital expansion basis set ECP "def2-ECP" # Effective core potential AuxJ "def2/J" # RI-J auxiliary basis set AuxJK "def2/JK" # RI-JK auxiliary basis set AuxC "def2-TZVP/C" # Auxiliary basis set for correlated # calculations, e.g. RI-MP2 CABS "cc-pVDZ-F12-OptRI" # complementary auxiliary basis set # for F12 calculations end 

If required, all basis sets can be decontracted via simple input (e.g. ! DECONTRACT) or the %basis block with the respective keywords below. Note that if your basis set arises from general contraction, it will contain duplicate primitives in several contractions. These will be removed such that only unique primitives remain and there is no problem with redundancy. 

%basis DecontractBas false # if chosen "true" the program will # decontract the orbital basis set DecontractAuxJ false # if "true" - decontract the AuxJ basis set DecontractAuxJK false # if "true" - decontract the AuxJK basis set DecontractAuxC false # if "true" - decontract the AuxC basis set DecontractCABS true # if "false" - do not decontract the CABS Decontract false # if "true" - decontract all basis sets end 

- **Tip** 

   - Generally, basis sets can be _assigned to specific elements_ , to individual _atoms_ , or even to _structural fragments_ . 

   - Any built-in basis can be exported via the _orca_exportbasis utility_ . 

   - References for the built-in basis sets are usually printed at the start of the ORCA output, as well as by orca_exportbasis. 

### ⚠ **Warning** 

ORCA uses pure d and f functions (5D and 7F instead of Cartesian 6D and 10F) for all basis sets. This needs to be taken into account when results are compared with other programs, especially for Pople-style basis sets that were optimized with Cartesian (6D) functions. 

## **2.9.2 Orbital Basis Sets** 

In the following, we will give an outline of natively implemented basis sets from various families, like the _Karlsruhe def2_ , _correlation consistent_ , and _generally and partially generally contracted all-electron_ basis sets, and list which elements are covered by each. If an _ECP_ is necessary for heavy elements, it is documented in the respective table entries and invoked by default if the basis is selected in the simple input or via the basis keyword in the %basis block. 

### **Pople Basis Sets** 

Various basis sets of the Pople basis set family are available in ORCA. A list of all available Pople-style basis sets is given in Table 2.36. 

### � **Naming Convention of Pople Basis Sets** 

- * or (d) adds one set of first polarization functions on all atoms except H 

- ** or (d,p) adds one set of first polarization functions on all atoms 

- Further combinations: (2d), (2df), (2d,p), (2d,2p), (2df,2p), (2df,2pd) 

- + before “G” includes diffuse functions on all atoms except H (e.g. 6-31+G) 

- ++ before “G” includes diffuse functions on all atoms. Works only when H polarization is already included, e.g. 6-31++G(d,p) 

Table 2.36: Available Pople-style basis sets. 

|Basis Set|Elem.|ECP|Comment|
|---|---|---|---|
|STO-3G|H–Xe|–|Minimal basis set|
|3-21G|H–Cs|–||
|3-21GSP|H–Ar<br>|–||
|4-22GSP|H–Ar|–||
|6-31G|H–Zn|–||
|6-31G*|H–Kr|–|i|
|m6-31G|Sc–Cu|–|Modified 6-31G for 3d transition metals (Sc–Cu)|
|m6-31G*|Sc–Cu|–||
|6-31G**|H–Zn|–||
|6-31G(d)|H–Zn|–||
|6-31G(d,p)|H–Zn|–||
|6-31G(2d)|H–Zn|–||
|6-31G(2d,p)|H–Zn|–||
|6-31G(2d,2p)|H–Zn|–||
|6-31G(2df)|H–Zn|–||
|6-31G(2df,2p)|H–Zn|–||
|6-31G(2df,2pd)|H–Zn|–||
|6-31+G*|H–Kr|–||
|6-31+G**|H–Zn|–||
|6-31+G(d)|H–Zn|–||
|6-31+G(d,p)|H–Zn|–||
|6-31+G(2d)|H–Zn|–||
|6-31+G(2d,p)|H–Zn|–||
|6-31+G(2d,2p)|H–Zn|–||
|6-31+G(2df)|H–Zn|–||
|6-31+G(2df,2p)|H–Zn|–||
|6-31+G(2df,2pd)|H–Zn|–||
|6-31++G**|H–Zn|–||

continues on next page 

Table 2.36 – continued from previous page 

|Basis Set|Elem.|ECP<br>Comment|
|---|---|---|
|6-31++G(d,p)|H–Zn<br>|–|
|6-31++G(2d,p)|H–Zn<br>|–|
|6-31++G(2d,2p)|H–Zn|–|
|6-31++G(2df,2p)|H–Zn<br>|–|
|6-31++G(2df,2pd)|H–Zn|–|
|6-311G|H–Br<br>|–|
|6-311G*|H–Br|–|
|6-311G**|H–Br|–|
|6-311G(d)|H–Br|–|
|6-311G(d,p)|H–Br|–|
|6-311G(2d)|H–Br|–|
|6-311G(2d,p)|H–Br|–|
|6-311G(2d,2p)|H–Br|–|
|6-311G(2df)|H–Br<br>|–|
|6-311G(2df,2p)|H–Br|–|
|6-311G(2df,2pd)|H–Br<br>|–|
|6-311G(3df)|H–Br|–|
|6-311G(3df,3pd)|H–Br<br>|–|
|6-311+G*|H–Br|–|
|6-311+G**|H–Br<br>|–|
|6-311+G(d)|H–Br|–|
|6-311+G(d,p)|H–Br|–|
|6-311+G(2d)|H–Br|–|
|6-311+G(2d,p)|H–Br<br>|–|
|6-311+G(2d,2p)|H–Br|–|
|6-311+G(2df)|H–Br<br>|–|
|6-311+G(2df,2p)|H–Br|–|
|6-311+G(2df,2pd)|H–Br<br>|–|
|6-311+G(3df)|H–Br|–|
|6-311+G(3df,2p)|H–Br|–|
|6-311+G(3df,3pd)|H–Br|–|
|6-311++G**|H–Br|–|
|6-311++G(d,p)|H–Br|–|
|6-311++G(2d,p)|H–Br|–|
|6-311++G(2d,2p)|H–Br|–|
|6-311++G(2df,2p)|H–Br|–|
|6-311++G(2df,2pd)|H–Br|–|
|6-311++G(3df,3pd)|H–Br|–|

### **Ahlrichs Basis Sets** 

The older Ahlrichs basis sets implemented in ORCA cover all-electron basis sets and the basis sets automatically employing the def-ECP for all elements beyond Rb. A list of available Ahlrichs basis sets is given in Table 2.37. Relativistically recontracted variants are shown in Section 2.9.3. 

### ℹ **Note** 

Past versions of ORCA (ORCA <4.0) used to load all-electron basis sets also for elements Rb-I with the below keywords for double- and triple- _ζ_ basis sets. The Rb-I basis sets originated from non-relativistic all-electron basis sets of the Turbomole library (such as “TZVPAlls”). **This automatic substitution is now deprecated** . However, we offer temporarily the ability to reproduce that behavior by adding the prefix “old-” to the below keywords, e.g. old-TZVP. 

Table 2.37: Available all-electron Ahrlichs basis sets. 

|Basis Set|Elem.|ECP|Comment|
|---|---|---|---|
|SV|H–Kr|–|Valence double-zeta basis set.|
|SV(P)|H–Kr|–|Valence double-zeta with polarization only on heavy elements.|
|SVP|H–Kr|–|Polarized valence double-zeta basis set.|
|TZV|H–Kr|–|Valence triple-zeta basis set.|
|TZV(P)|H–Kr|–|Valence triple-zeta with polarization on heavy elements.|
|TZVP|H–Kr|–|Polarized valence triple-zeta basis set.|
|TZVPP|H–Kr|–|Doubly polarized triple-zeta basis set.|
|QZVP|H–Kr|–|Polarized valence quadruple-zeta basis set.|
|QZVPP|H–Kr|–|Doubly polarized quadruple-zeta basis set.|
|def-SV(P)|H–Lr|def-ECP(Rb–Lr)|Valence double-zeta with polarization only on heavy elements.|
|def-SVP|H–Lr|def-ECP(Rb–Lr)|Polarized valence double-zeta basis set.|
|def-TZVP|H–Lr|def-ECP(Rb–Lr)|Valence triple-zeta basis set with polarization functions.|
|def-TZVPP|H–Lr|def-ECP(Rb–Lr)|Doubly polarized triple-zeta basis set.|
|_Minimally augmented_|(scheme by Truhla<br>|r et al.[4])<br>||
|ma-def-TZVP|Fr–Lr|def-ECP(Fr–Lr)|Minimally augmented def-TZVP basis set.|
|_Legacy definitions (not_|_recommended!)_|||
|old-SV|H–I|–||
|old-SV(P)|H–I|–||
|old-SVP|H–I|–||
|old-TZV|H–I|–||
|old-TZV(P)|H–I|–||
|old-TZVP|H–I|–||
|old-TZVPP|H–I|–||

### **Karlsruhe def2 Basis Sets** 

The valence polarized basis sets of the Karlsruhe def2 family are all-electron for elements **H-Kr** , and automatically load Stuttgart-Dresden _effective core potentials_ for elements **Rb-Rn** . A list of available Karlsruhe def2 basis sets is given in Table 2.38. Relativistically recontracted variants are discussed in Section 2.9.3. 

Table 2.38: Available Karlsruhe def2 basis sets. 

|Basis Set|Elem.|ECP|Comment|
|---|---|---|---|
|def2-SVP|H–Rn|def2-ECP(Rb–Rn)|Polarized valence double-_ζ_.|
|def2-SV(P)|H–Rn|def2-ECP(Rb–Rn)|def2-SVPwith slightly reduced polarization.|
|def2-TZVP|H–Rn|def2-ECP(Rb–Rn)|Polarized valence triple-_ζ_. Quite similar to the older def-TZVPP for<br>main group elements and TZVP for H.|
|def2-TZVP(-f)|H–Rn|def2-ECP(Rb–Rn)|def2-TZVPwith f polarization removed from main group elements.|
|def2-TZVPP|H–Rn|def2-ECP(Rb–Rn)|Doubly polarized valence triple-_ζ_.|
|def2-QZVP|H–Rn|def2-ECP(Rb–Rn)|Polarized valence quadruple-_ζ_.|
|def2-QZVPP|H–Rn|def2-ECP(Rb–Rn)|Doubly polarized valence quadruple-_ζ_.|
|_Diffuse_(Rappoport et al.[|5,6])|||
|def2-SVPD|H–Rn|def2-ECP(Rb–Rn)|Diffuse def2-SVP basis set for property calculations|
|def2-TZVPD|H–Rn|def2-ECP(Rb–Rn)|Diffuse def2-TZVP basis set for property calculations|
|def2-TZVPPD|H–Rn|def2-ECP(Rb–Rn)|Diffuse def2-TZVPP basis set for property calculations<br>f|
|def2-QZVPD|H–Rn|def2-ECP(Rb–Rn)|Diffuse def2-QZVP basis set for property calculations<br>f|
|def2-QZVPPD|H–Rn|def2-ECP(Rb–Rn)|Diffuse def2-QZVPP basis set for property calculations|
|_Minimally augmented_(sc|heme by Truhl|ar et al.[4])||
|ma-def2-SVP|H–Rn|def2-ECP(Rb–Rn)|Minimally augmented def2-SVP basis set.|
|ma-def2-SV(P)|H–Rn|def2-ECP(Rb–Rn)|Minimally augmented def2-SV(P) basis set.|
|ma-def2-mSVP|H–Rn|def2-ECP(Rb–Rn)|Minimally augmented def2-mSVP basis set.|
|ma-def2-TZVP|H–Rn|def2-ECP(Rb–Rn)|Minimally augmented def2-TZVP basis set.|
|ma-def2-TZVP(-f)|H–Rn|def2-ECP(Rb–Rn)|Minimally augmented def2-TZVP(-f) basis set.|
|ma-def2-TZVPP|H–Rn|def2-ECP(Rb–Rn)|Minimally augmented def2-TZVPP basis set.|
|ma-def2-QZVPP|H–Rn|def2-ECP(Rb–Rn)|Minimallyaugmented def2-QZVPP basis set.|

### **Karlsruhe dhf Basis Sets** 

These basis sets are derived from the def2-XVP ones with small modifications for 5s, 6s, 4d, and 5d elements and iodine.[7] They are optimized for the revised Dirac-Fock ECPs (dhf-ECP) as opposed to the Wood–Boring ones (def2-ECP). For elements H–Kr these basis sets are equivalent to the respective _def2-XVP_ basis set. Versions for two-component methods are also available, e.g. dhf-TZVP-2c, **however, such methods are currently not implemented in ORCA** . A list of available Karlsruhe dhf basis sets is given in Table 2.39. 

Table 2.39: Available dhf basis sets. 

|Basis Set|Elem.|ECP|Comment|
|---|---|---|---|
|dhf-SV(P)|H–Rn|dhf-ECP(Rb–Rn)|based on def2-SV(P)|
|dhf-SVP|H–Rn|dhf-ECP(Rb–Rn)|based on def2-SVP|
|dhf-TZVP|H–Rn|dhf-ECP(Rb–Rn)|based on def2-TZVP|
|dhf-TZVPP|H–Rn|dhf-ECP(Rb–Rn)|based on def2-TZVPP|
|dhf-QZVP|H–Rn|dhf-ECP(Rb–Rn)|based on def2-QZVP|
|dhf-QZVPP|H–Rn|dhf-ECP(Rb–Rn)|based on def2-QZVPP|
|_Two-component variants:_||||
|dhf-SVP-2c|H–Rn|dhf-ECP-2c(Rb–Rn)|based on def2-SVP|
|dhf-TZVP-2c|H–Rn|dhf-ECP-2c(Rb–Rn)|based on def2-TZVP|
|dhf-TZVPP-2c|H–Rn|dhf-ECP-2c(Rb–Rn)|based on def2-TZVPP|
|dhf-QZVP-2c|H–Rn|dhf-ECP-2c(Rb–Rn)|based on def2-QZVP|
|dhf-QZVPP-2c|H–Rn|dhf-ECP-2c(Rb–Rn)|based on def2-QZVPP|

### **Jensen Basis Sets** 

Jensen’s polarization-consistent generally contracted basis sets include various general purpose and sepcialized variants. A list of available Jensen basis sets is given in Table 2.40.[8, 9, 10, 11, 12, 13, 14] 

Table 2.40: Available Jensen basis sets. 

|Basis Set|Elem.|ECP|Comment|
|---|---|---|---|
|pc-0|H–Ca, Ga–Kr|–||
|pc-1|H–Kr<br>|–||
|pc-2|H–Kr|–||
|pc-3|H–Kr<br>|–||
|pc-4|H–Kr|–|f|
|aug-pc-0|H–Ca, Ga–Kr|–|pc-0augmented by diffuse functions|
|aug-pc-1|H–Kr|–|pc-1augmented by diffuse functions<br>f|
|aug-pc-2|H–Kr|–|pc-2augmented by diffuse functions|
|aug-pc-3|H–Kr|–|pc-3augmented by diffuse functions<br>f|
|aug-pc-4|H–Kr|–|pc-4augmented by diffuse functions|
|_Segmented contraction_|_variants:_|||
|pcseg-0|H–Kr|–||
|pcseg-1|H–Kr|–||
|pcseg-2|H–Kr<br>|–||
|pcseg-3|H–Kr|–||
|pcseg-4|H–Kr<br>|–|f|
|aug-pcseg-0|H–Kr|–|pcseg-0augmented by diffuse functions<br>f|
|aug-pcseg-1|H–Kr|–|pcseg-1augmented by diffuse functions|
|aug-pcseg-2|H–Kr|–|pcseg-2augmented by diffuse functions<br>f|
|aug-pcseg-3|H–Kr|–|pcseg-3augmented by diffuse functions|
|aug-pcseg-4|H–Kr|–|pcseg-4augmented by diffuse functions|
|_Optimized for nuclear_|_magnetic shieldings:_|||
|pcSseg-0|H–Kr|–||
|pcSseg-1|H–Kr|–||
|pcSseg-2|H–Kr|–||
|pcSseg-3|H–Kr|–||
|pcSseg-4|H–Kr|–||
|aug-pcSseg-0|H–Kr|–|pcSseg-0augmented by diffuse functions<br>f|
|aug-pcSseg-1|H–Kr|–|pcSseg-1augmented by diffuse functions|
|aug-pcSseg-2|H–Kr|–|pcSseg-2augmented by diffuse functions<br>f|
|aug-pcSseg-3|H–Kr|–|pcSseg-3augmented by diffuse functions|
|aug-pcSseg-4|H–Kr|–|pcSseg-4augmented by diffuse functions|
|_Optimized for spin-spin_|_coupling constants:_|||
|pcJ-0|H–He, B–Ne, Al–Ar|–||
|pcJ-1|H–He, B–Ne, Al–Ar|–||
|pcJ-2|H–He, B–Ne, Al–Ar|–||
|pcJ-3|H–He, B–Ne, Al–Ar|–||

continues on next page 

Table 2.40 – continued from previous page 

|Basis Set|Elem.|ECP|Comment|
|---|---|---|---|
|pcJ-4|H–He, B–Ne, Al–Ar|–|f|
|aug-pcJ-0|H–He, B–Ne, Al–Ar|–|pcJ-0augmented by diffuse functions<br>f|
|aug-pcJ-1|H–He, B–Ne, Al–Ar|–|pcJ-1augmented by diffuse functions<br>f|
|aug-pcJ-2|H–He, B–Ne, Al–Ar|–|pcJ-2augmented by diffuse functions<br>f|
|aug-pcJ-3|H–He, B–Ne, Al–Ar|–|pcJ-3augmented by diffuse functions<br>f|
|aug-pcJ-4<br>_i_|H–He, B–Ne, Al–Ar<br>|–|pcJ-4augmented by diffuse functions|
|_Optimized for hyperfi  _|_ne coupling constants:_|||
|pcH-1|H, He, B–Ne, Al–Ar|–||
|pcH-2|H, He, B–Ne, Al–Ar|–||
|pcH-3|H, He, B–Ne, Al–Ar|–||
|pcH-4|H, He, B–Ne, Al–Ar|–|f|
|aug-pcH-1|H, He, B–Ne, Al–Ar|–|pcH-1augmented by diffuse functions|
|aug-pcH-2|H, He, B–Ne, Al–Ar|–|pcH-2augmented by diffuse functions|
|aug-pcH-3|H, He, B–Ne, Al–Ar|–|pcH-3augmented by diffuse functions|
|aug-pcH-4|H, He, B–Ne, Al–Ar|–|pcH-4augmented by diffuse functions|
|_Optimized for core-sp_<br>|_ectroscopy:_<br>|||
|pcX-1|Li–Ar|–||
|pcX-2|Li–Ar|–||
|pcX-3|Li–Ar|–||
|pcX-4|Li–Ar|–||
|aug-pcX-1|Li–Ar|–|pcX-1augmented by diffuse functions|
|aug-pcX-2|Li–Ar|–|pcX-2augmented by diffuse functions|
|aug-pcX-3|Li–Ar|–|pcX-3augmented by diffuse functions|
|aug-pcX-4|Li–Ar|–|pcX-4augmented bydiffuse functions|

### **Property-Energy Consistent Basis Sets** 

Property-energy consistent basis sets by Rusakova et al. optimized for NMR properties. A list of available PEC basis sets is given in Table 2.41. In ORCA, the pecS-n variants from reference [15] are implemented.[15, 16, 17, 18, 19, 20, 21] 

Table 2.41: Available Property-Energy Consistent Basis Sets. 

|Basis Set|Elem.|ECP|Comment|
|---|---|---|---|
|_Optimized for nuclear ma_|_gnetic shieldings:_||i|
|pecS-1|H, C, N,<br>O, P|–|Modified versions for C, N, O[15]<br>i|
|pecS-2|H, C, N,<br>O, P|–|Modified versions for C, N, O[15]|
|_Augmented variants:_||||
|aug-pecS-1|H, C, N,<br>O, P|–||
|aug-pecS-2|H, C, N,<br>O, P|–||
|_Optimized for spin-spin c_|_oupling constants:_|||
|pecJ-1|H, C, N, F,<br>Si, P, Se|–||
|pecJ-2|H, C, N, F,<br>Si, P, Se|–||

### **Hydrogenic Gaussian Basis Sets** 

Lehtolas hydrogenic Gaussian basis sets (HGBS) were constructed as widely transferable and accurate basis sets based on one-electron model systems imitating real atoms and molecules.[22] A list of available HGBS basis sets is given in Table 2.42. 

### � **Naming convention of HGBS basis sets** 

- _m_ : represents the energy optimization threshold 10<sup>_−m_</sup> 

- P _n_ : represents the number of polarization shells 

- _A_ : indicates explicit augmentation by diffuse functions 

Table 2.42: Karlsruhe HGBS, HGBSP, AHGBS, and AHGBSP basis sets. 

|Basis Set|Elem.|ECP|Comment|
|---|---|---|---|
|HGBS-5|H–Og|–||
|HGBS-7|H–Og|–||
|HGBS-9|H–Og|–||
|HGBSP1-5|H–Og|–|Polarized variant|
|HGBSP1-7|H–Og|–||
|HGBSP1-9|H–Og|–||
|HGBSP2-5|H–Og|–||
|HGBSP2-7|H–Og|–||
|HGBSP2-9|H–Og|–||
|HGBSP3-5|H–Og|–||
|HGBSP3-7|H–Og|–||
|HGBSP3-9|H–Og|–||
|AHGBS-5|H–Og|–|Augmented by diffuse functions|
|AHGBS-7|H–Og|–||
|AHGBS-9|H–Og|–|f|
|AHGBSP1-5|H–Og|–|Polarized variant augmented by diffuse functions|
|AHGBSP1-7|H–Og|–||
|AHGBSP1-9|H–Og|–||
|AHGBSP2-5|H–Og|–||
|AHGBSP2-7|H–Og|–||
|AHGBSP2-9|H–Og|–||
|AHGBSP3-5|H–Og|–||
|AHGBSP3-7|H–Og|–||
|AHGBSP3-9|H–Og|–||

### **Sapporo Basis Sets** 

The Sapporo basis set family, named after the city of Sapporo, Japan, comprises segmented contracted all-electron Gaussian basis sets up to quadruple- _ζ_ quality.[23, 24, 25] They were developed as compact yet accurate basis sets focusing on calculations with correlated wavefunction methods. Variants optimized for the scalar-relativistic DKH3 Hamiltonian are also available. A list of available Sapporo basis sets is given in Table 2.43. Relativistic variants are discussed in Section 2.9.3. 

Table 2.43: List of available Sapporo basis sets. 

|Basis Set|Elem.|ECP|Comment|
|---|---|---|---|
|Sapporo-DZP-2012|H–Xe|–||
|Sapporo-TZP-2012|H–Xe|–||
|Sapporo-QZP-2012|H–Xe|–||

### **Partridge Basis Sets** 

The basis sets of the Partridge family are uncontracted RHF groundstate energy-optimized.[26, 27] A list of available Partridge basis sets is given in Table 2.44. 

Table 2.44: List of available Partridge basis sets. 

|Basis Set|Elem.|ECP|Comment|
|---|---|---|---|
|Partridge-1|H, Li–Sr|–||
|Partridge-2|H, Li–Kr|–||
|Partridge-3|H, Li–Zn|–||
|Partridge-4|Sc–Zn|–||

### **CRENB Basis Sets** 

The Christiansen-Ross-Ermler-Nash-Bursten (CRENB) basis sets and _effective core potentials_ are available for most elements.[28, 29, 30, 31, 32, 33, 34] Note that while the ECPs were originally designed for spin-orbit coupling (SOC) interactions, **SOC calculations with ECPs are currently not implemented in ORCA** . A list of availble CRENB basis sets is given in Table 2.45. 

Table 2.45: List of available CRENB basis sets. 

|Basis Set|Elem.|ECP|Comment|
|---|---|---|---|
|CRENBL|H, Li–Og|CRENBL-ECP(Li–Og)|_Large_basis version for use with_small_-core ECP|

### **LANL Basis Sets** 

The Los Alamos National Laboratory (LANL) basis sets and _effective core potentials_ were originally introduced in 1985 by Hay and Wadt.[35, 36, 37] Later polarized variants were proposed[38, 39] and the basis sets were extended by Roy et al.[40]. A list of available LANL basis sets is given in Table 2.46. 

Table 2.46: List of available LANL basis sets. 

|Basis Set|Elem.|ECP|Comment|
|---|---|---|---|
|LANL08|Na–La,<br>Hf–Bi|HayWadt(Na–La, Hf–<br>Bi)|uncontracted|
|LANL08(f)|Sc–Cu,<br>Y–Ag, La,<br>Hf–Au|HayWadt(Sc–Cu, Y–<br>Ag, La, Hf–Au)|uncontracted + polarization|
|LANL2DZ|H, Li–La,<br>Hf–Bi, U–<br>Pu|HayWadt(Na–La, Hf–<br>Bi, U–Pu)|double-_ζ_, D95V for H–Ne|
|LANL2TZ|Sc–Zn,<br>Y–Cd, La,<br>Hf–Hg|HayWadt(Sc–Zn, Y–<br>Cd, La, Hf–Hg)|triple-_ζ_|
|LANL2TZ(f)|Sc–Cu,<br>Y–Ag, La,<br>Hf–Au|HayWadt(Sc–Cu, Y–<br>Ag, La, Hf–Au)|triple-_ζ_ + polarization|

### **Correlation-consistent Basis Sets** 

The correlation-consistent basis sets were pioneered by Dunning and co-workers and manifold variants have been developed since. They are among the most widely used for application with correlated wave-function methods and are particularly suited for _basis set extrapolation_ . A list of available correlation-consisten basis sets is given in Table 2.47. Relativistic variants are discussed in Section 2.9.3. 

Table 2.47: List of available correlation-consistent basis sets. 

|Basis Set|Elem.|ECP|Comment|
|---|---|---|---|
|cc-pVDZ|H–Kr|–|Dunning correlation-consistent polarized double-_ζ_|
|cc-pVTZ|H–Kr, Y, Ag, Au|–|Dunning correlation-consistent polarized triple-_ζ_|
|cc-pVQZ|H–Kr|–|Dunning correlation-consistent polarized quadruple-_ζ_|
|cc-pV5Z|H–Ar, Ca–Kr|–|Dunning correlation-consistent polarized quintuple-_ζ_|
|cc-pV6Z|H–He, Be–Ne, Al–Ar|–|Dunning correlation-consistent polarized sextuple-_ζ_<br>f|
|aug-cc-pVDZ|H–Ar, Sc–Kr|–|cc-pVDZaugmented by diffuse functions|
|aug-cc-pVTZ|H–Ar, Sc–Kr, Ag, Au|–|cc-pVTZaugmented by diffuse functions|
|aug-cc-pVQZ|H–Ar, Sc–Kr|–|cc-pVQZaugmented by diffuse functions<br>f|
|aug-cc-pV5Z|H–Ar, Sc–Kr|–|cc-pV5Zaugmented by diffuse functions|
|aug-cc-pV6Z|H–He, B–Ne, Al–Ar|–|cc-pV6Zaugmented by diffuse functions|
|_With tight d functions:_||||
|cc-pVD(+d)Z|Na–Ar|–||
|cc-pVT(+d)Z|Na–Ar|–||
|cc-pVQ(+d)Z|Na–Ar|–||
|cc-pV5(+d)Z|Na–Ar|–||
|aug-cc-pVD(+d)Z|Al–Ar|–|cc-pVD(+d)Zaugmented by diffuse functions<br>f|
|aug-cc-pVT(+d)Z|Al–Ar|–|cc-pVT(+d)Zaugmented by diffuse functions<br>f|
|aug-cc-pVQ(+d)Z|Al–Ar|–|cc-pVQ(+d)Zaugmented by diffuse functions<br>f|
|aug-cc-pV5(+d)Z|Al–Ar|–|cc-pV5(+d)Zaugmented by diffuse functions|
|aug-cc-pV6(+d)Z|Al–Ar|–|cc-pV6(+d)Zaugmented by diffuse functions|
|_Partially augmented acco_|_rding to Truhlar et al.[41]:_||<br>f|
|apr-cc-pV(Q+d)Z|H–Ar|–|Augmented with sp diffuse functions on Li–Ca|
|may-cc-pV(T+d)Z|H–Ar|–|Augmented with sp diffuse functions on Li–Ca<br>f|
|may-cc-pV(Q+d)Z|H–Ar|–|Augmented with spd diffuse functions on Li–Ca<br>f|
|jun-cc-pV(D+d)Z|H–Ar|–|Augmented with sp diffuse functions on Li–Ca|
|jun-cc-pV(T+d)Z|H–Ar|–|Augmented with spd diffuse functions on Li–Ca|
|jun-cc-pV(Q+d)Z|H–Ar|–|Augmented with spdf diffuse functions on Li–Ca|
|jul-cc-pV(D+d)Z|H–Ar|–|Augmented with spd diffuse functions on Li–Ca|
|jul-cc-pV(T+d)Z|H–Ar|–|Augmented with spdf diffuse functions on Li–Ca<br>f|
|jul-cc-pV(Q+d)Z|H–Ar|–|Augmented with spdfgdiffuse functions on Li–Ca|

continues on next page 

Table 2.47 – continued from previous page 

|Basis Set|Elem.|ECP|Comment|
|---|---|---|---|
|maug-cc-pV(D+d)Z|H–Ar|–|Equalsjun-cc-pV(D+d)Z|
|maug-cc-pV(T+d)Z|H–Ar|–|<br>Equalsmay-cc-pV(T+d)Z|
|maug-cc-pV(Q+d)Z|H–Ar|–|Equalsapr-cc-pV(Q+d)Z|
|_Core-olaried for core-v_|_lence electron correlation:_|||
|_pz_<br>cc-pCVDZ|<br>H–Ar, Ca, Ga–Kr|–|Equalscc-pVDZfor H and He|
|cc-pCVTZ<br>|H–Ar, Ca, Ga–Kr<br>|–|Equalscc-pVTZfor H and He<br>|
|cc-pCVQZ<br>cc-pCV5Z|H–Ar, Ca, Ga–Kr<br>H–Ar, Ca, Ga–Kr|–<br>–|Equalscc-pVQZfor H and He<br>Equalscc-pV5Zfor H and He|
|cc-pCV6Z|H–He, B–Ne, Al–Ar|–|Equalscc-pV6Zfor H and He<br>f|
|aug-cc-pCVDZ|H–Ar, Ga–Kr|–|cc-pCVDZaugmented by diffuse functions, equals<br>aug-cc-pVDZfor H and He|
|aug-cc-pCVTZ|H–Ar, Ga–Kr|–|<br>cc-pCVTZaugmented by diffuse functions, equals|
||||aug-cc-pVTZfor H and He|
|aug-cc-pCVQZ|H–Ar, Ga–Kr|–|cc-pCVQZaugmented by diffuse functions, equals<br>aug-cc-pVQZfor H and He|
|aug-cc-pCV5Z|H–Ar, Ga–Kr|–|cc-pCV5Zaugmented by diffuse functions, equals<br>aug-cc-pV5Zfor H and He|
|aug-cc-pCV6Z|H–He, B–Ne, Al–Ar|–|cc-pCV6Zaugmented by diffuse functions, equals<br>|
|_Core-polarized with weigh_|_ted core functions_:||aug-cc-pV6Zfor H and He|
|<br>cc-pwCVDZ|<br>H–Ar, Ca, Ga–Kr|–|Equalscc-pVDZfor H and He|
|cc-pwCVTZ|<br>H–Ar, Ca–Kr, Ag, Au|–|<br>Equalscc-pVTZfor H and He|
|cc-pwCVQZ|H–Ar, Ca–Kr|–|Equalscc-pVQZfor H and He|
|cc-pwCV5Z|H–Ar, Ca–Kr|–|Equalscc-pV5Zfor H and He|
|aug-cc-pwCVDZ|H–Ar, Ga–Kr|–|cc-pwCVDZaugmented by diffuse functions, equals<br>au-cc-VDZfor H and He|
|aug-cc-pwCVTZ|H–Ar, Sc–Kr, Ag, Au|–|gp <br>cc-pwCVTZaugmented by diffuse functions, equals<br>aug-cc-pVTZfor H and He|
|aug-cc-pwCVQZ|H–Ar, Sc–Kr|–|cc-pwCVQZaugmented by diffuse functions, equals<br>aug-cc-pVQZfor H and He|
|aug-cc-pwCV5Z|H–Ar, Sc–Kr|–|cc-pwCV5Zaugmented by diffuse functions, equals<br>|
|_Pseudo-potential (ECP) v_|_riants:_||aug-cc-pV5Zfor H and He|
|<br>cc-pVDZ-PP|<br>Ca, Cu–Kr, Sr–Xe, Ba,<br>Hf–Rn, Ra, U|SK-MCDHF-RSC<br>(Ca, Cu–Kr, Sr–<br>Xe, Ba, Hf–Ra,<br>U)||
|cc-pVTZ-PP|Ca, Cu–Kr, Sr–Xe, Ba,<br>Hf–Rn, Ra, U|SK-MCDHF-RSC<br>(Ca, Cu–Kr, Sr–<br>Xe, Ba, Hf–Ra,<br>U)||
|cc-pVQZ-PP|Ca, Cu–Kr, Sr–Xe, Ba,<br>Hf–Rn, Ra, U|SK-MCDHF-RSC<br>(Ca, Cu–Kr, Sr–<br>Xe, Ba, Hf–Ra,<br>U)||
|cc-pV5Z-PP|Ca, Cu–Kr, Sr–Xe, Ba,<br>Hf–Rn, Ra|SK-MCDHF-RSC<br>(Ca, Cu–Kr, Sr–<br>Xe, Ba, Hf–Ra,<br>U)||
|aug-cc-pVDZ-PP|Ca Cu–Kr Sr–Xe Ba|SK-MCDHF-RSC|cc-pVDZ-PPaugmented by diffuse functions|
||, , , ,<br>Hf–Rn, Ra|(Ca, Cu–Kr, Sr–<br>Xe, Ba, Hf–Ra,|f|
|||U)||
|aug-cc-pVTZ-PP|Ca, Cu–Kr, Sr–Xe, Ba,<br>Hf–Rn, Ra|SK-MCDHF-RSC<br>(Ca, Cu–Kr, Sr–<br>Xe, Ba, Hf–Ra,<br>U)|cc-pVTZ-PPaugmented by diffuse functions|
|aug-cc-pVQZ-PP|Ca, Cu–Kr, Sr–Xe, Ba,<br>|SK-MCDHF-RSC<br>|cc-pVQZ-PPaugmented by diffuse functions|
||Hf–Rn, Ra|(Ca, Cu–Kr, Sr–<br>Xe, Ba, Hf–Ra,<br>U||
|aug-cc-pV5Z-PP|Ca, Cu–Kr, Sr–Xe, Ba,|)<br>SK-MCDHF-RSC|cc-pV5Z-PPaugmented by diffuse functions|
||Hf–Rn, Ra|(Ca, Cu–Kr, Sr–<br>Xe, Ba, Hf–Ra,|f|
|||U)||
|cc-pCVDZ-PP|Ca, Sr, Ba, Ra|SK-MCDHF-RSC<br>(Ca, Sr, Ba, Ra)||
|cc-pCVTZ-PP|Ca, Sr, Ba, Ra|<br>SK-MCDHF-RSC||
|||(Ca, Sr, Ba, Ra)||

continues on next page 

Table 2.47 – continued from previous page 

|Basis Set|Elem.|ECP|Comment|
|---|---|---|---|
|cc-pCVQZ-PP|Ca, Sr, Ba, Ra<br>|SK-MCDHF-RSC<br>(Ca, Sr, Ba, Ra)||
|cc-pCV5Z-PP|Ca, Sr, Ba, Ra|SK-MCDHF-RSC<br>(Ca, Sr, Ba, Ra)|f|
|aug-cc-pCVDZ-PP|Ca, Sr, Ba, Ra|SK-MCDHF-RSC<br>(Ca, Sr, Ba, Ra)|cc-pCVDZ-PPaugmented by diffuse functions<br>f|
|aug-cc-pCVTZ-PP|Ca, Sr, Ba, Ra|SK-MCDHF-RSC<br>(Ca, Sr, Ba, Ra)|cc-pCVTZ-PPaugmented by diffuse functions<br>f|
|aug-cc-pCVQZ-PP|Ca, Sr, Ba, Ra|SK-MCDHF-RSC<br>(Ca, Sr, Ba, Ra)|cc-pCVQZ-PPaugmented by diffuse functions|
|aug-cc-pCV5Z-PP|Ca, Sr, Ba, Ra|SK-MCDHF-RSC<br>(Ca, Sr, Ba, Ra)|cc-pCV5Z-PPaugmented by diffuse functions|
|cc-pwCVDZ-PP|Ca, Cu–Kr, Sr–Xe, Ba,<br>Hf–Rn, Ra, U|SK-MCDHF-RSC<br>(Ca, Cu–Kr, Sr–<br>Xe, Ba, Hf–Ra,<br>||
|||U)||
|cc-pwCVTZ-PP|Ca, Cu–Kr, Sr–Xe, Ba,<br>Hf–Rn, Ra, U|SK-MCDHF-RSC<br>(Ca, Cu–Kr, Sr–<br>Xe, Ba, Hf–Ra,<br>U)||
|cc-pwCVQZ-PP|Ca, Cu–Kr, Sr–Xe, Ba,<br>Hf–Rn, Ra, U|SK-MCDHF-RSC<br>(Ca, Cu–Kr, Sr–<br>Xe, Ba, Hf–Ra,<br>U)||
|cc-pwCV5Z-PP|Ca, Cu–Kr, Sr–Xe, Ba,<br>Hf–Rn, Ra|SK-MCDHF-RSC<br>(Ca, Cu–Kr, Sr–<br>Xe, Ba, Hf–Ra,<br>U)|f|
|aug-cc-pwCVDZ-PP|Ca, Cu–Kr, Sr–Xe, Ba,<br>Hf–Rn, Ra|SK-MCDHF-RSC<br>(Ca, Cu–Kr, Sr–<br>Xe, Ba, Hf–Ra,<br>U)|cc-pwCVDZ-PPaugmented by diffuse functions|
|aug-cc-pwCVTZ-PP|Ca, Cu–Kr, Sr–Xe, Ba,<br>Hf–Rn, Ra|SK-MCDHF-RSC<br>(Ca, Cu–Kr, Sr–<br>Xe, Ba, Hf–Ra,<br>U)|cc-pwCVTZ-PPaugmented by diffuse functions|
|aug-cc-pwCVQZ-PP|Ca, Cu–Kr, Sr–Xe, Ba,<br>Hf–Rn, Ra|SK-MCDHF-RSC<br>(Ca, Cu–Kr, Sr–<br>Xe, Ba, Hf–Ra,<br>U)|cc-pwCVQZ-PPaugmented by diffuse functions|
|aug-cc-pwCV5Z-PP|Ca, Cu–Kr, Sr–Xe, Ba,<br>Hf–Rn, Ra|SK-MCDHF-RSC<br>(Ca, Cu–Kr, Sr–<br>Xe, Ba, Hf–Ra,<br>U)|cc-pwCV5Z-PPaugmented by diffuse functions|
|_Optimized for hyperfine co_|_upling constants:_||i|
|aug-cc-pVTZ-J<br>|H, B–F, Al–Cl, Sc–Zn,<br>Se|–|Sauer’s basis set for accurate hyperfine coupling|
|_W4 theory:_||||
|<br>haV(T+d)Z|H–Ar|–|cc-pVTZ(H–Be, Na, Mg),aug-cc-pVTZ(B–Ne),<br>aug-cc-pVT(+d)Z(Al–Ar)|
|haV(Q+d)Z|H–Ar|–|cc-pVQZ(H–Be, Na, Mg),aug-cc-pVQZ(B–Ne),<br>aug-cc-pVQ(+d)Z(Al–Ar)|
|haV(5+d)Z|H–Ar|–|<br>cc-pV5Z(H–Be, Na, Mg),aug-cc-pV5Z(B–Ne),<br>aug-cc-pV5(+d)Z(Al–Ar)|

### **SIGMA Basis Sets** 

Serially Improved Gaussian-Type Orbital (SIGMA) basis sets by de la Vega _et al._ The original basis sets are labeled SIGMA2 ((a) _σ_ XZ2), [42, 43] while the reduced variants are labeled SIGMA0 ((a) _σ_ XZ0).[44] A list of all available SIGMA basis sets is given in Table 2.48. For RI calculations, the SIGMA basis sets may be combined with the corresponding Dunning auxiliary basis sets. Alternatively, AutoAux can be used. 

Table 2.48: List of available SIGMA basis sets. 

|Basis Set|Elem.|ECP|Comment|
|---|---|---|---|
|SIGMADZ2|H–Ar|–||
|SIGMATZ2|H–Ar|–||
|SIGMAQZ2|H–Ar|–|f|
|AUG-SIGMADZ2|H–Ar|–|Augmented by diffuse functions<br>f|
|AUG-SIGMATZ2|H–Ar|–|Augmented by diffuse functions|
|AUG-SIGMAQZ2|H–Ar|–|Augmented by diffuse functions|
|_Reduced Variants:_||||
|SIGMADZ0|H–Ar|–||
|SIGMATZ0|H–Ar|–||
|SIGMAQZ0|H–Ar|–|f|
|AUG-SIGMADZ0|H–Ar|–|Augmented by diffuse functions|
|AUG-SIGMATZ0|H–Ar|–|Augmented by diffuse functions<br>f|
|AUG-SIGMAQZ0|H–Ar|–|Augmented bydiffuse functions|

### **F12 Basis Sets** 

Special orbital basis sets for _F12 calculations_ (larger than the regular D, T, Q-zeta basis sets!). A list of available F12 basis sets is given in Table 2.49. See Table 2.64 for the required complementary auxiliary basis sets (CABS). 

Table 2.49: F12 basis sets. 

|Basis Set|Elem.|ECP|Comment|
|---|---|---|---|
|cc-pVDZ-F12|H–Ar|–||
|cc-pVTZ-F12|H–Ar|–||
|cc-pVQZ-F12|H–Ar|–||
|_Core-polarized:_||||
|cc-pCVDZ-F12|Li–Ar|–||
|cc-pCVTZ-F12|Li–Ar|–||
|cc-pCVQZ-F12|Li–Ar|–||
|_Pseudo-potential (ECP) va_|_riants:_|||
|cc-pVDZ-PP-F12|Ga–Kr,|SK-MCDHF-RSC(Ga–||
||In–Xe,<br>Tl–Rn|Kr, In–Xe, Tl–Rn)||
|cc-pVTZ-PP-F12|Ga–Kr,<br>In–Xe,<br>Tl–Rn|SK-MCDHF-RSC(Ga–<br>Kr, In–Xe, Tl–Rn)||
|cc-pVQZ-PP-F12|Ga–Kr,<br>In–Xe,<br>Tl–Rn|SK-MCDHF-RSC(Ga–<br>Kr, In–Xe, Tl–Rn)||

### **Atomic Natural Orbital Basis Sets** 

Atomic natural orbitals are a special class of basis sets. They are represented by the orthonormal set of orbitals that diagonalizes a spherically symmetric, correlated atomic density. The idea is to put as much information as possible into each basis functions such that one obtains the best possible result with the given number of basis functions. This is particularly important for correlated calculations where the number of primitives is less an issue than the number of basis functions. The classical ANO-pVnZ sets are based on the cc-pV6Z (or pc-4 where missing) primitives.[45] These are very accurate and can approach the basis-set limit more rapidly than the cc-pV _n_ Z counterparts with a similar number of contracted basis functions, at the price of much larger primitive sets. A list of the classical ANO basis sets is given in Table 2.50. More economical, systematically constructed ANO and partially generally contracted families are described in _ORCA-Specific Generally and Partially Generally Contracted All-Electron Basis Sets for Relativistic and Nonrelativistic Applications_ . 

### ℹ **Note** 

- **aug-ANO-pVnZ:** full augmentation with _spd_ , _spdf_ , _spdfg_ set of polarization functions. Almost as expensive as the next higher basis set. In fact, aug-ANO-pVnZ = ANO-pV( _n_ + 1)Z with the highest angular momentum polarization function deleted. 

- **saug-ANO-pVnZ:** augmentation with a single set of _sp_ functions. Greatly enhances the accuracy of the SCF energies but not for correlation energies. 

Table 2.50: Available atomic natural orbital (ANO) basis sets. 

|Basis Set|Elem.|ECP|Comment|
|---|---|---|---|
|ANO-SZ|H–Ar,<br>Sc–Zn|–||
|ANO-pVDZ|H–Ar,<br>Sc–Zn|–||
|ANO-pVTZ|H–Ar,<br>Sc–Zn|–||
|ANO-pVQZ|H–Ar,<br>Sc–Zn|–||
|ANO-pV5Z|H–Ar,<br>Sc–Zn|–||
|ANO-pV6Z|H–Ar,<br>Sc–Zn|–||
|aug-ANO-pVDZ|H–Ar,<br>Sc–Zn|–|ANO-pVDZaugmented by diffuse functions|
|aug-ANO-pVTZ|H–Ar,<br>Sc–Zn|–|ANO-pVTZaugmented by diffuse functions|
|aug-ANO-pVQZ|H–Ar,<br>Sc–Zn|–|ANO-pVQZaugmented by diffuse functions|
|aug-ANO-pV5Z|H–Ar,<br>Sc–Zn|–|ANO-pV5Zaugmented by diffuse functions|
|saug-ANO-pVDZ|H–Ar,<br>Sc–Zn|–|ANO-pVDZaugmented by by a single set of diffuse sp functions|
|saug-ANO-pVTZ|H–Ar,<br>Sc–Zn|–|ANO-pVTZaugmented by by a single set of diffuse sp functions|
|saug-ANO-pVQZ|H–Ar,<br>Sc–Zn|–|ANO-pVQZaugmented by by a single set of diffuse sp functions|
|saug-ANO-pV5Z|H–Ar,<br>Sc–Zn|–|ANO-pV5Zaugmented by by a single set of diffuse sp functions|

### **Efficient Calculations with ANO Basis Sets** 

ANO basis sets are generally contracted: within a given angular momentum, a large primitive set contributes to several contracted functions. Without suitable integral algorithms, the resulting primitive integrals can make direct calculations expensive. The SHARK integral machinery provides algorithms for general contractions, including partially generalized contraction strategies that recover screening benefits. In particular, the **conventional (in-core) RI-JK implementation (RIJK/CONV)** is an attractive way to perform ANO calculations efficiently: Coulomb and exchange are evaluated using three-index RI integrals instead of explicit four-index exchange, and the optimized matrix contractions can handle general contractions effectively. Consequently, ANO-based SCF calculations and geometry optimizations need not rely on storing four-index integrals. As with other exchange algorithms, the best performance depends on the basis set, system size, and hardware; RIJK/CONV is especially worth considering for small and medium-sized calculations. 

The classical ANO-pVnZ bases in the preceding table use particularly extensive primitive sets. For calculations where the cost of primitive integrals matters, the more compact _GARC, PARC, adef2, and EP-VnZ families_ are often preferable. For geometry optimizations, a suitable RI-JK treatment should be considered; the best choice can depend on the calculation. 

The following example illustrates a calculation using a classical ANO basis and stored four-index integrals: 

! ano-pVTZ Conv TightSCF CCSD(T) 

%maxcore 2000 * int 0 1 C 0 0 0 0 0 0 O 1 0 0 1.2 0 0 H 1 2 0 1.1 120 0 H 1 2 3 1.1 120 180 * 

This yields: 

ano-pVTZ: E(SCF) = -113.920388785 E(corr)= -0.427730189 

Compare to the cc-pVTZ value of: 

cc-pVTZ: E(SCF) = -113.911870901 E(corr)= -0.421354947 

Thus, the ANO-based SCF energy is ca. 8.5 mEh lower and the correlation energy about 6.4 mEh lower than with the cc-basis set of the same size. Usually, the ANO results are much closer to the basis set limit than the cc-results. Also, ANO values extrapolate very well (see section _Automatic extrapolation to the basis set limit_ ) 

In this conventional CCSD(T) example the four-index integrals are stored for reuse. This can be advantageous for the correlation step, but the cost and storage requirements of the primitive integrals grow quickly. The example is not intended to imply a general size limit for ANO calculations or a requirement to use conventional integral storage for SCF, RI-MP2, or other RI-based methods. 

Yet, the burden of generating and storing all four-index integrals quickly becomes rather heavy. Hence, the combination of ANO basis sets with the RI-JK technique is particularly powerful and efficient. For example: 

! ano-pVTZ cc-pVTZ/JK RI-JK Conv TightSCF RI-CCSD(T) 

This provides an efficient SCF reference and is also attractive for canonical RI-MP2 calculations. For correlation methods that subsequently require four-index integrals, a different option is to use RI for integral generation and reconstruct the four-index representation for the selected correlation algorithm. This is available through the RI-AO keyword: 

! ano-pVTZ cc-pVTZ/JK RI-AO Conv TightSCF AO-CCSD(T) 

In this particular example either AO-CCSD(T) or MO-CCSD(T) can be used. Reconstructing and storing four-index integrals retains the associated storage cost; an RI correlation algorithm avoids this storage when it is available. The RI approximation introduces an error of less than 0.1 mEh in the example. 

### ℹ **Note** 

For RI-based four-index integral transformations, the fitting basis and transformation settings must be used consistently. This should not be confused with the separate AuxJK and AuxC slots supported by RI-JK and RIJK-MP2, where distinct fitting bases are permitted and, when identical, may offer additional opportunities for reuse. 

### **ORCA-Specific Generally and Partially Generally Contracted All-Electron Basis Sets for Relativistic and Nonrelativistic Applications** 

ORCA provides a set of related all-electron basis-set families that combine a systematic progression in basis-set quality with contractions suitable for efficient integral evaluation. The central distinction is between the **essential space** of core and valence functions and the **polarization space** needed to describe changes in the electronic distribution and dynamical correlation. The families differ in how these two spaces are constructed and contracted. In particular, some use atomic natural orbitals (ANOs) throughout, whereas others retain general contractions only for the essential part and employ uncontracted polarization functions. 

The main families are available at double-, triple-, and quadruple-zeta (DZ, TZ, QZ) quality, with selected singlezeta (SZ) variants. Contractions are provided for nonrelativistic (NR) and scalar-relativistic (DKH, X2C, and ZORA) Hamiltonians. They are **all-electron** sets and therefore do not replace core electrons by an ECP. The main GARC, PARC, adef2 and EP-VnZ families cover elements from H through Rn **excluding the f-block elements** , subject to the availability of the individual basis-set variant. The ccano and acc families cover the lighter elements through Kr. 

The naming patterns in Table 2.51 summarize the families. Here n denotes the cardinal number (D, T, Q, or S where available) and <ham> the Hamiltonian suffix. Optional core-polarization and diffuse modifications are indicated 

schematically by <c> or <cp> and <D>. These are **placeholders describing naming patterns** , not literal input strings. Use the actual basis-set name, such as EP-VTZ-X2C. 

### ℹ **Note** 

Diffuse and core-polarization extensions are **not universally available** . In several families these additional functions are available only for parts of the periodic table, often ending at Kr, even when the unaugmented basis extends to Rn. Availability also depends on the cardinal number. The existence of a parent basis set does not imply that the corresponding diffuse or core-polarized variant exists. For core correlation, a standard valence basis without the required core-polarization functions should not be assumed to provide a balanced description. 

Table 2.51: Generally and partially generally contracted all-electron basis-set families. 

|Family/ naming pattern|Elements|Construction andprincipal use|
|---|---|---|
|GARC-ANO(n)-<ham>|H–Rn (excluding the f-<br>block)|Extensive primitive spaces and full general contraction; high-accuracy<br>ANO references.|
|GARC-nZ-<ham>|H–Rn (excluding the f-<br>block)|Compact, fully generally contracted ANOs with cardinality-adapted<br>primitive sets.|
|PARC-<cp>nZVP<D>-<ham>|H–Rn (excluding the f-<br>block)|GARC-like generally contracted essential functions with extended, un-<br>contracted polarization functions.|
|adef2-<cp>nZVP<D>-<ham>|H–Rn (excluding the f-<br>block)|Recontracted def2-type essential space with the parent def2 polariza-<br>tion pattern.|
|<c>EP-VnZ<D>-<ham>|H–Rn (excluding the f-<br>block)|adef2 essential space combined with extended PARC-type polariza-<br>tion; balanced SCF and correlation quality.|
|ccano-nZ-<ham>|H–Kr|Fully generally contracted ANOs based on correlation-consistent prim-<br>itive sets.|
|<aug>-acc-<pwC>VnZ-<ham>|H–Kr|Generally contracted ANO essential space with polarization and op-<br>tional extensions from theparent correlation-consistent basis sets.|

### **GARC-ANO and GARC-nZ** 

The **GARC-ANO** family uses extensive primitive sets to provide a nearly saturated starting space for the ANO contractions: cc-pV5Z primitives are used for H–Kr, with ANO-RCC-type primitives for the heavier elements. This makes the sets useful for high-accuracy reference calculations and for assessing the quality of more economical contractions. The large primitive space can also be computationally demanding, particularly when explicit four-index integrals are generated. 

The **GARC-nZ** family follows the same ANO philosophy but reduces the primitive set substantially. For a given cardinal number, it seeks the flexibility of a higher-quality underlying primitive basis without retaining the very large primitive expansions of GARC-ANO. The primitive sets are based on cleaned-up def2 and all-electron x2c families, with higher-cardinality primitives where applicable. GARC-nZ is therefore an attractive choice for correlated wavefunction calculations where the number of contracted basis functions is the main cost factor. 

### **PARC: extended polarization with a GARC essential space** 

In **PARC** , the core and valence (essential) part follows the GARC construction, but the polarization functions are represented by individually uncontracted Gaussians. Their radial exponents and angular-momentum composition are designed to span both the polarization space needed for an accurate SCF description and that needed for electron correlation. The resulting polarization spaces can be larger and more radially flexible than in conventional basis sets of the same cardinality, but this additional flexibility improves the balance between SCF and correlation energies. 

The optional diffuse and core-polarization extensions are intended for applications that require them; their availability is element- and cardinality-dependent, as noted above. 

### **adef2: economical all-electron recontractions** 

The **adef2** family retains the primitive sets and polarization functions of the corresponding def2 basis sets while using generally contracted functions for the essential core and valence space. It is intended to reproduce the favorable accuracy and computational cost of the def2 family while providing consistent **all-electron** contractions for nonrelativistic and scalar-relativistic Hamiltonians. Compared with the more heavily polarized PARC and EP-VnZ families, 

adef2 is generally the more economical option at a given cardinal number. 

### **EP-VnZ: balancing SCF and correlation accuracy** 

The **EP-VnZ** ( _extended polarization_ ) family combines the adef2 essential space with the more flexible, uncontracted polarization space developed for PARC. This is motivated by the observation that the ANO essential space is not necessarily superior to a suitably recontracted def2 essential space for molecular calculations, whereas the improved polarization space benefits both the SCF energy and the treatment of electron correlation. EP-VnZ therefore aims for a useful compromise between computational cost and systematic accuracy. 

The EP-VDZ, EP-VTZ, and EP-VQZ series provides successively larger polarization spaces and increasing basis-set quality. The corresponding adef2 sets are useful lower-cost alternatives. When available, diffuse (D) variants may be appropriate for anions, diffuse densities, and response properties. Core-polarization extensions should be considered when core electrons are correlated; the unaugmented EP-VnZ basis sets are not automatically core-valence correlation bases. 

### **ccano and acc families** 

The **ccano-nZ** family explores fully generally contracted ANOs built from correlation-consistent primitives, typically drawn from the next higher cardinal number. It retains a close connection to the correlation-consistent hierarchy and offers a useful comparison with GARC basis sets built from def2-derived primitives. 

The **acc-pVnZ** family instead recontracts the _essential_ part of the corresponding correlation-consistent basis in ANO form, retaining the parent basis-set polarization functions as separate functions. Where implemented, diffuse functions and core-polarization functions can be supplied from the respective augmented or core-valence correlationconsistent families. In contrast to fully generally contracted ccano, this is a **partially generally contracted** construction. 

### **Choosing a basis set and auxiliary basis** 

For efficient all-electron calculations with consistent Hamiltonian coverage, **adef2** is a useful economical starting point. **EP-VnZ** is particularly attractive when a more balanced description of SCF and correlation energies is desired. **GARC-nZ** and **GARC-ANO** emphasize the ANO construction, whereas **PARC** and **acc** offer partially generally contracted alternatives. The relative performance of these families depends on the calculation, the desired accuracy, and the integral algorithm; practical advice on the use of general contractions, including RIJK/CONV, is given in _Efficient Calculations with ANO Basis Sets_ . 

For scalar-relativistic calculations, the orbital basis and Hamiltonian should be chosen consistently. For example: 

! RHF X2C EP-VTZ-X2C RIJK AutoAux TightSCF * xyz 0 1 O 0.000000 0.000000 0.000000 H 0.000000 0.757160 0.586260 H 0.000000 -0.757160 0.586260 * 

The AutoAux keyword generates auxiliary fitting bases for the selected orbital basis. Dedicated optimized AuxJ, AuxJK, or AuxC fitting sets do not exist for every member of these families. When using RI-JK or a correlated method, the fitting basis should be sufficiently large for the intended accuracy, and the actual basis selection can be checked with !PrintBasis. For _RIJK-MP2_ , using a sufficiently accurate identical AuxC and AuxJK basis can permit the reuse of RI intermediates in analytical gradients. 

### **Miscellaneous and Specialized Basis Sets** 

A list of further available specialized and miscellaneous basis sets is given in Table 2.52. 

Table 2.52: Collection of available miscellaneous and specialized basis sets. 

|Basis Set|Elem.|ECP|Comment|
|---|---|---|---|
|D95|H, Li, B–Ne, Al–<br>Cl|–|Dunning’s double-_ζ_ basis set|
|D95p|H, Li, B–Ne, Al–<br>Cl|–|Polarized version ofD95|
|EPR-II|H, B–F<br>|–|Barone’s double-_ζ_ basis set for EPR calculations<br>|
|EPR-III|H, B–F|–|Barone’s triple-_ζ_ basis set for EPR calculations|
|IGLO-II|H, B–F, Al–Cl|–|<br>Kutzelnigg’s basis set for NMR and EPR calculations.|
|IGLO-III|H, B–F, Al–Cl|–|Kutzelnigg’s larger basis set for NMR and EPR calcu-<br>lations.|
|UGBS|H–Th, Pu–Am,|–|Universal Gaussian basis set.|
||Cf–Lr<br>|||
|CP|Sc–Zn|–||
|CP(PPP)|Sc–Zn|–||
|Wachters+f|Sc–Cu|–||
|W1-mtsmall|H–Ar|–|W1 theory basis set|
|W1-DZ|H–Ar|–|W1 theory basis set|
|W1-TZ|H–Ar|–|W1 theory basis set|
|W1-QZ|H–Ar<br>|–|W1 theory basis set<br>|
|W1-Opt|H–Ar|–|W1 theory basis set|
|MINI|H–Ca|–|Huzinaga’s minimal basis set.|
|MINIS|H–Ca<br>|–|<br>Scaled version of the MINI<br>|
|MIDI|H–Na, Al–K|–|Huzinaga’s valence double-_ζ_ basis set|
|MINIX|H–Lr|def-ECP(Rb–Lr)|Combination of small basis sets by Grimme (seeTable<br>3.35). Used in_HF-3c_.|
|qavg-vSZPs|H–La, Hf–Rn|q-vSZP-ECP(Li–La, Hf–Rn)|Polarized, minimal Gaussian basis set by Grimme et<br>al. Non-adaptive variant.[46]|
|def2-mSVP|H–Lr|def2-ECP(Rb–Rn),def-ECP|Used in_PBEh-3c_and_B3LYP-3c_|
|||(Fr–Lr)||
|def2-mTZVP|H–Lr|def2-ECP(Rb–Rn),def-ECP|Used in_B97-3c_|
|||(Fr–Lr)||
|def2-mTZVPP|H–Lr|def2-ECP(Rb–Rn),def-ECP<br>(Fr–Lr)|Used in_r²SCAN-3c_|
|vDZP|H–Rn|vDZP-ECP(B–Rn)|Molecule-optimized polarized valence double-_ζ_ basis<br>set by Grimme et al. Used in_ωB97X-3c_.[47]|
|MP-SVP|H–Rn|def2-ECP(Rb–Rn)|def2-SVP basis set modified for MP calculations by<br>Adamo and co-workers.[48]|
|DH-SVPD|H–Rn|def2-ECP(Rb–Rn)|def2-SVPD basis set modified for _double-hybrid_ cal-<br>culations of weak non-covalent systems by Adamo and<br>co-workers.[49]|
|lcecp-0-SV(P)|La–Yb|lcecp-0(La–Yb)|Large-core ECP basis sets for the lanthanides by<br>Weigend and co-workers.[50]|
|lcecp-0-SVP|La–Yb|lcecp-0(La–Yb)||
|lcecp-0-TZVP|La–Yb|lcecp-0(La–Yb)||
|lcecp-0-TZVPP|La–Yb|lcecp-0(La–Yb)||
|lcecp-0-QZVP|La–Yb|lcecp-0(La–Yb)||
|lcecp-0-QZVPP|La–Yb|lcecp-0(La–Yb)||
|lcecp-1-SV(P)|La–Lu|lcecp-1(La–Lu)|Large-core ECP basis sets for the lanthanides by<br>Weigend and co-workers.[50]|
|lcecp-1-SVP|La–Lu|lcecp-1(La–Lu)||
|lcecp-1-TZVP|La–Lu|lcecp-1(La–Lu)||
|lcecp-1-TZVPP|La–Lu|lcecp-1(La–Lu)||
|lcecp-1-QZVP|La–Lu|lcecp-1(La–Lu)||
|lcecp-1-QZVPP|La–Lu|lcecp-1(La–Lu)||
|lcecp-2-SV(P)|Ce–Nd, Tb–Dy|lcecp-2(Ce–Nd, Tb–Dy)|Large-core ECP basis sets for the lanthanides by<br>Weigend and co-workers.[50]|
|lcecp-2-SVP|Ce–Nd, Tb–Dy|lcecp-2(Ce–Nd, Tb–Dy)||
|lcecp-2-TZVP|Ce–Nd, Tb–Dy|lcecp-2(Ce–Nd, Tb–Dy)||
|lcecp-2-TZVPP|Ce–Nd, Tb–Dy<br>|lcecp-2(Ce–Nd, Tb–Dy)<br>||
|lcecp-2-QZVP|Ce–Nd, Tb–Dy<br>|lcecp-2(Ce–Nd, Tb–Dy)<br>||
|lcecp-2-QZVPP|Ce–Nd, Tb–Dy|lcecp-2(Ce–Nd, Tb–Dy)||

## **2.9.3 Relativistic Basis Sets** 

Scalar-relativistic calculations with the _DKH_ , _ZORA_ or _X2C_ approaches typically require specifically optimized or recontracted basis sets – see _Basis Sets in Relativistic Calculations_ for details. ORCA provides various suitable basis sets for such calculations like the recontracted _Karlsruhe_ , the _SARC_ , and _SARC2_ , and various optimized all-electron _correlation-consistent_ basis sets. Suitable auxiliary basis options like SARC/J or AutoAux can be found in Section 

### 2.9.4. 

### **Recontracted Ahlrichs Basis Sets** 

A list of available relativistically recontracted variants of the original Ahlrichs basis sets is given in Table 2.53. Refer to the section _Ahlrichs Basis Sets_ for the origin of the legacy definitions with the prefix “old-“. 

Table 2.53: Relativistically recontracted Ahlrichs basis sets. RH = relativistic Hamiltonian. 

|Basis Set|Elem.|RH|Comment|
|---|---|---|---|
|DKH-SV(P)|H–Kr|DKH2||
|DKH-SVP|H–Kr|DKH2||
|DKH-TZV(P)|H–Kr|DKH2||
|DKH-TZVP|H–Kr|DKH2||
|DKH-TZVPP|H–Kr|DKH2||
|DKH-QZVP|H–Kr|DKH2||
|DKH-QZVPP|H–Kr|DKH2||
|ZORA-SV(P)|H–Kr|ZORA||
|ZORA-SVP|H–Kr|ZORA||
|ZORA-TZV(P)|H–Kr|ZORA||
|ZORA-TZVP|H–Kr|ZORA||
|ZORA-TZVPP|H–Kr|ZORA||
|ZORA-QZVP|H–Kr|ZORA||
|ZORA-QZVPP|H–Kr|ZORA||
|_Legacy definitions (not re_|_commended!)_<br>|||
|old-DKH-SV(P)|H–I|DKH2||
|old-DKH-SVP|H–I|DKH2||
|old-DKH-TZV(P)|H–I|DKH2||
|old-DKH-TZVP|H–I|DKH2||
|old-DKH-TZVPP|H–I|DKH2||
|old-ZORA-SV(P)|H–I|ZORA||
|old-ZORA-SVP|H–I|ZORA||
|old-ZORA-TZV(P)|H–I|ZORA||
|old-ZORA-TZVP|H–I|ZORA||
|old-ZORA-TZVPP|H–I|ZORA||

### **Recontracted Karlsruhe def2 Basis Sets** 

A list of available adapted _DKH_ and _ZORA_ versions of the def2 basis sets (i.e., for the all-electron def2 basis sets) is given in Table 2.54. These basis sets retain the original def2 exponents but have only one contracted function per angular momentum (and hence are somewhat larger), with contraction coefficients suitable for the respective scalar relativistic Hamiltonian. These basis sets can be combined with the _SARC_ and _SARC2_ basis sets for the heavier elements. 

Table 2.54: Relativistically recontracted Karlsruhe basis sets. RH = relativistic Hamiltonian. 

|Basis Set|Elem.|RH|Comment|
|---|---|---|---|
|DKH-def2-SVP|H–Kr|DKH2||
|DKH-def2-SV(P)|H–Kr|DKH2||
|DKH-def2-TZVP|H–Kr|DKH2||
|DKH-def2-TZVP(-f)|H–Kr|DKH2||
|DKH-def2-TZVPP|H–Kr|DKH2||
|DKH-def2-QZVPP|H–Kr|DKH2||
|ZORA-def2-SVP|H–Kr|ZORA||
|ZORA-def2-SV(P)|H–Kr|ZORA||
|ZORA-def2-TZVP|H–Kr|ZORA||
|ZORA-def2-TZVP(-f)|H–Kr|ZORA||
|ZORA-def2-TZVPP|H–Kr|ZORA||
|ZORA-def2-QZVPP|H–Kr|ZORA||
|_Minimally augmented_(scheme by Truhlar et al.[4])||||
|ma-DKH-def2-SVP|H–Kr|DKH2||
|ma-DKH-def2-SV(P)|H–Kr|DKH2||
|ma-DKH-def2-TZVP|H–Kr|DKH2||
|ma-DKH-def2-TZVP(-f)|H–Kr|DKH2||
|ma-DKH-def2-TZVPP|H–Kr|DKH2||
|ma-DKH-def2-QZVPP|H–Kr|DKH2||
|ma-ZORA-def2-SVP|H–Kr|ZORA||
|ma-ZORA-def2-SV(P)|H–Kr|ZORA||
|ma-ZORA-def2-TZVP|H–Kr|ZORA||
|ma-ZORA-def2-TZVP(-f)|H–Kr|ZORA||
|ma-ZORA-def2-TZVPP|H–Kr|ZORA||
|ma-ZORA-def2-QZVPP|H–Kr|ZORA||

### **SARC Basis Sets** 

Segmented all-electron relativistically contracted (SARC) basis sets for use with the DKH2 and ZORA Hamiltonians.[51, 52, 53, 54, 55, 56] A list of available SARC basis sets is given in Table 2.55. 

### 💡 **Tip** 

Specifically for wavefunction-based calculations of lanthanide systems we recommend the more heavily polarized _SARC2 basis sets_ [57]. 

Table 2.55: Relativistic SARC basis sets. RH = relativistic Hamiltonian. 

|Basis Set|Elem.|RH|Comment|
|---|---|---|---|
|SARC-DKH-SVP|Hf–Hg|DKH2||
|SARC-DKH-TZVP|Rb–Rn,<br>Ac–Lr|DKH2||
|SARC-DKH-TZVPP|Rb–Rn,<br>Ac–Lr|DKH2||
|SARC-ZORA-SVP|Hf–Hg|ZORA||
|SARC-ZORA-TZVP|Rb–Rn,<br>Ac–Lr|ZORA||
|SARC-ZORA-TZVPP|Rb–Rn,<br>Ac–Lr|ZORA||

ℹ **Note** 

_SARC/J is the general-purpose Coulomb-fitting auxiliary for all SARC orbital basis sets._ 

### **SARC2 Basis Sets** 

SARC basis sets of valence quadruple-zeta quality for lanthanides, with NEVPT2-optimized (3g2h) polarization functions (SARC2).[57] Suitable for accurate calculations using correlated wavefunction methods. A list of available SARC2 basis sets is given in Table 2.56. 

Table 2.56: Relativistic SARC2 basis sets. RH = relativistic Hamiltonian. 

|Basis Set|Elem.|ECP|Comment|
|---|---|---|---|
|SARC2-DKH-QZV|La–Lu|DKH2||
|SARC2-DKH-QZVP|La–Lu|DKH2||
|SARC2-ZORA-QZV|La–Lu|ZORA||
|SARC2-ZORA-QZVP|La–Lu|ZORA||

### ℹ **Note** 

Each basis set has a large dedicated /JK auxiliary basis set for simultaneous Coulomb and exchange fitting (cf. Table 2.62). 

### **Karlsruhe x2c Basis Sets** 

For calculations with the X2C Hamiltonian, all-electron basis sets up to Rn are available.[58] The “-s” variants, e.g. x2c-TZVPall-s, are augmented with additional tight functions for NMR shielding calculations.[59] The “-2c” variants, e.g. x2c-TZVPall-2c, are intended for two-component calculations including spin-orbit coupling ( **Note that two-component calculations are not implemented in** **_ORCA_** ). A list of available basis sets of this family is given in Table 2.57. 

### 💡 **Tip** 

The x2c/J and AutoAux auxiliary basis set options can be used for these basis sets. 

Table 2.57: Karlsruhe basis sets optimized for the x2c Hamiltonian.[58] RH = relativistic Hamiltonian. 

|Basis Set|Elem.|RH|Comment|
|---|---|---|---|
|x2c-SV(P)all|H–Rn|X2C||
|x2c-SVPall|H–Rn|X2C||
|x2c-TZVPall|H–Rn|X2C||
|x2c-TZVPPall|H–Rn|X2C||
|x2c-QZVPall|H–Rn|X2C||
|x2c-QZVPPall|H–Rn|X2C||
|_NMR shielding optimized_[5|9]|||
|x2c-SV(P)all-s|H–Rn|X2C||
|x2c-SVPall-s|H–Rn|X2C||
|x2c-TZVPall-s|H–Rn|X2C||
|x2c-TZVPPall-s|H–Rn|X2C||
|x2c-QZVPall-s|H–Rn|X2C||
|x2c-QZVPPall-s|H–Rn|X2C||
|_Two-component variants_(n<br>|o matching H<br>|amiltonian yet!)<br>||
|x2c-SV(P)all-2c|H–Rn|SO-X2C||
|x2c-SVPall-2c|H–Rn|SO-X2C||
|x2c-TZVPall-2c|H–Rn|SO-X2C||
|x2c-TZVPPall-2c|H–Rn|SO-X2C||
|x2c-QZVPall-2c|H–Rn|SO-X2C||
|x2c-QZVPPall-2c|H–Rn|SO-X2C||
|x2c-QZVPall-2c-s|H–Rn|SO-X2C||
|x2c-QZVPPall-2c-s|H–Rn|SO-X2C||

### **Relativistic Sapporo Basis Sets** 

A list of relativistic variants of the _Sapporo basis sets_ that were optimized for the DKH3 Hamiltonian and finite nucleus are given in Table 2.58. 

Table 2.58: Relativistic Sapporo basis sets. RH = relativistic Hamiltonian. 

|Basis Set|Elem.|RH|Comment|
|---|---|---|---|
|Sapporo-DKH3-DZP-2012|K–Rn|DKH3|Optimized for DKH3 and finite nucleus|
|Sapporo-DKH3-TZP-2012|K–Rn|DKH3||
|Sapporo-DKH3-QZP-2012|K–Rn|DKH3||

### **Relativistic Correlation-Consistent Basis Sets** 

A list of relativistic variants of the _correlation-consistent basis sets_ is given in Table 2.59. 

Table 2.59: Relativistic correlation-consistent basis sets. RH = relativistic Hamiltonian. 

|Basis Set|Elem.|RH|Comment|
|---|---|---|---|
|_DKH_||||
|cc-pVDZ-DK|H–Ar, Sc–Kr|DKH2||
|cc-pVTZ-DK|H–Ar, Sc–Kr, Y–Xe,<br>Hf–Rn|DKH2||
|cc-pVQZ-DK|H–Ar, Sc–Kr, In–Xe,<br>Tl–Rn|DKH2||
|cc-pV5Z-DK|H–Ar, Sc–Kr|DKH2||
|cc-pVDZ-DK3|Cs–Lu, Fr–Lr|DKH3|For use with 3rd-order DKH|
|cc-pVTZ-DK3|In–Xe, Cs–Lu, Tl–Rn,<br>Fr–Lr|DKH3||
|cc-pVQZ-DK3|In–Xe, Cs–Lu, Tl–Rn,<br>Fr–Lr|DKH3|f|
|aug-cc-pVDZ-DK|H–Ar, Sc–Kr<br>|DKH2<br>|cc-pVDZ-DKaugmented by diffuse functions<br>f|
|aug-cc-pVTZ-DK|H–Ar, Sc–Kr, Y–Xe,<br>Hf–Rn|DKH2|cc-pVTZ-DKaugmented by diffuse functions|
|aug-cc-pVQZ-DK|H–Ar, Sc–Kr, In–Xe,<br>Tl–Rn|DKH2|cc-pVQZ-DKaugmented by diffuse functions<br>f|
|aug-cc-pV5Z-DK|H–Ar, Sc–Kr|DKH2|cc-pV5Z-DKaugmented by diffuse functions|
|cc-pwCVDZ-DK|H–Be, Na–Mg, Ca–Zn|DKH2|Equalscc-pVDZ-DKfor H and He|
|cc-pwCVTZ-DK|H–Be, Na–Mg, Ca–Zn,<br>Y–Xe, Hf–Rn|DKH2|Equalscc-pVTZ-DKfor H and He|
|cc-pwCVQZ-DK|H–Be, Na–Mg, Ca–Zn,<br>In–Xe, Tl–Rn|DKH2|Equalscc-pVQZ-DKfor H and He|
|cc-pwCV5Z-DK|H–Be, Na–Mg, Ca–Zn|DKH2|Equalscc-pV5Z-DKfor H and He|
|cc-pwCVDZ-DK3|U|DKH3||
|cc-pwCVTZ-DK3|U|DKH3||
|cc-pwCVQZ-DK3|U|DKH3|f|
|aug-cc-pwCVDZ-DK|H–Be, Na–Mg, Sc–Zn|DKH2|cc-pwCVDZ-DKaugmented by diffuse functions, equals<br>aug-cc-pVDZ-DKfor H and He|
|aug-cc-pwCVTZ-DK|H–Be, Na–Mg, Sc–Zn,<br>Y–Xe, Hf–Rn|DKH2|cc-pwCVTZ-DKaugmented by diffuse functions, equals<br>aug-cc-pVTZ-DKfor H and He<br>f|
|aug-cc-pwCVQZ-DK|H–Be, Na–Mg, Sc–Zn,<br>In–Xe, Tl–Rn|DKH2|cc-pwCVQZ-DKaugmented by diffuse functions, equals<br>aug-cc-pVQZ-DKfor H and He|
|aug-cc-pwCV5Z-DK|H–Be, Na–Mg, Sc–Zn|DKH2|cc-pwCV5Z-DKaugmented by diffuse functions, equals<br>aug-cc-pV5Z-DKfor H and He|
|_X2C_||||
|cc-pVDZ-X2C|K, Ca, Rb, Sr, Cs, Ba, Fr,<br>Ra, La-Lu, Ac-Lr|X2C|For use with X2C|
|cc-pVTZ-X2C|K, Ca, Rb, Sr, Cs, Ba, Fr,<br>Ra, La-Lu, Ac-Lr|X2C|For use with X2C|
|cc-pVQZ-X2C|K, Ca, Rb, Sr, Cs, Ba, Fr,<br>Ra, La-Lu, Ac-Lr|X2C|For use with X2C|

### **Relativistically Contracted ANO Basis Sets** 

The relativistic contracted ANO basis sets of Roos and coworkers were developed for the DKH2 Hamiltonian. The full list is given in Table 2.60. 

Table 2.60: Relativistic contracted ANO basis sets. RH = relativistic Hamiltonian. 

|Basis Set|Elem.|RH|Comment|
|---|---|---|---|
|ANO-RCC-Full|H–Cm|DKH2|Complete ANO-RCC basis sets.|
|ANO-RCC-DZP|H–Cm|DKH2|Double-_ζ_ contraction ofANO-RCC-Full.|
|ANO-RCC-TZP|H–Cm|DKH2|Triple-_ζ_ contraction ofANO-RCC-Full.|
|ANO-RCC-QZP|H–Cm|DKH2|Quadruple-_ζ_ contraction ofANO-RCC-Full.|

## **2.9.4 Auxiliary Basis Sets** 

_Resolution-of-the-idendity (RI)_ techniques can be used to speed up various types of calculations. Any RI method requires the definition of a reasonable auxiliary basis set in addition to the chosen _orbital basis set_ . ORCA provides various built-in auxiliary basis set options for _AuxJ_ , _AuxJK_ , _AuxC_ , and _CABS_ and an automatic auxiliary basis set generation called _AutoAux_ . Auxiliary basis sets can further be read from external files as described in Section 2.9.9. 

ℹ **Note** 

The distinction beweeen AuxJ, AuxJK, AuxC, and CABS, as well as how to correctly assign them, is _explained above_ . 

### **Coulomb-fitting auxiliary basis sets (AuxJ)** 

The auxiliary basis sets listed in Table 2.61 are suited for the _RI-J_ , _RIJDX/RIJONX_ , and _RIJCOSX_ approximations. 

Table 2.61: Available Coulomb-fitting auxiliary basis sets. 

|Keyword|Elements|Comment|
|---|---|---|
|def2/J|H–Lr|Weigend’s “universal” Coulomb-fitting basis suitable for all_def2_and<br>_def_ type basis sets. Assumes the use of ECPs beyond Kr (do not use<br>with DKH/ZORA/X2C).|
|def2-mTZVP/J|H–Lr||
|def2-mTZVPP/J|H–Lr|i|
|x2c/J|H–Rn|Weigend’s Coulomb-fitting basis for the all-electron_x2c-XVPall_basis<br>sets|
|SARC/J|H–Rn, Ac–Lr|General-purpose Coulomb-fitting basis set for all-electron calcula-<br>tions. Consists of the decontracted def2/J up to Kr and of our own<br>auxiliary basis sets for the rest of the periodic table. Appropriate for<br>use in DKH or ZORA calculations with the_recontracted versions of_<br>_the all-electron def2_basis sets (up to Kr) and the_SARC_ basis sets for<br>the heavier elements.|

### **Coulomb- and exchange-fitting auxiliary basis sets (AuxJK)** 

The auxiliary basis sets listed in Table 2.62 are optimized for the _RI-JK_ approximation. They can safely be used for _RI-J_ , _RIJDX/RIJONX_ , or _RIJCOSX_ , but in that case they must be assigned to AuxJ via the %basis block. 

Table 2.62: Available Coulomb- and exchange-fitting auxiliary basis sets. 

|Keyword|Elements|Comment|
|---|---|---|
|def2/JK|H–Rn|Coulomb+Exchange fitting for all_def2_basis sets|
|def2/JKsmall|H–Ra, Th–Lr|reduced version ofdef2/JK|
|cc-pVTZ/JK|H, B–F, Al–Cl, Ga–Br|For use with the respective cc-pV_n_Z orbital basis|
|cc-pVQZ/JK|H, B–F, Al–Cl, Ga–Br||
|cc-pV5Z/JK|H, B–F, Al–Cl, Ga–Br||
|aug-cc-pVTZ/JK|H, B–F, Al–Cl, Ga–Br|For use with the respective aug-cc-pV_n_Z orbital basis|
|aug-cc-pVQZ/JK|H, B–F, Al–Cl, Ga–Br||
|aug-cc-pV5Z/JK|H, B–F, Al–Cl, Ga–Br||
|SARC2-DKH-QZV/JK|La–Lu||
|SARC2-DKH-QZVP/JK|La–Lu||
|SARC2-ZORA-QZV/JK|La–Lu||
|SARC2-ZORA-QZVP/JK|La–Lu||

### **Auxiliary basis sets for correlated methods (AuxC)** 

The available auxiliary basis sets suitable for post-(CAS)SCF dynamical electron correlation methods are listed in Table 2.63. 

Table 2.63: Available auxiliary basis sets for correlated methods. 

|Keyword|Elements|Comment|
|---|---|---|
|def2-SVP/C|H–Rn|For use with the respective def2 orbital basis|
|def2-TZVP/C|H–Rn||
|def2-TZVPP/C<br>|H–Rn<br>||
|def2-QZVPP/C<br>|H–Rn<br>||
|def2-SVPD/C<br>|H–La, Hf–Rn<br>||
|def2-TZVPD/C|H–La, Hf–Rn<br>||
|def2-TZVPPD/C|H–La, Hf–Rn<br>||
|def2-QZVPPD/C|H–La, Hf–Rn||
|cc-pVDZ/C|H–Ar, Ga–Kr|For use with the respective cc-pV_n_Z orbital basis|
|cc-pVTZ/C|H–Ar, Sc–Kr||
|cc-pVQZ/C|H–Ar, Sc–Kr||
|cc-pV5Z/C|H–Ar, Ga–Kr||
|cc-pV6Z/C|H–He, B–Ne, Al–Ar||
|aug-cc-pVDZ/C|H–He, Be–Ne, Mg–Ar, Ga–Kr|For use with the respective aug-cc-pV_n_Z orbital basis|
|aug-cc-pVTZ/C|H–He, Be–Ne, Mg–Ar, Sc–Kr||
|aug-cc-pVQZ/C|H–He, Be–Ne, Mg–Ar, Sc–Kr||
|aug-cc-pV5Z/C|H–Ne, Al–Ar, Ga–Kr||
|aug-cc-pV6Z/C|H–He, B–Ne, Al–Ar||
|cc-pwCVDZ/C|H–He, B–Ne, Al–Ar, Ga–Kr|For use with the respective cc-pwCV_n_Z orbital basis, equals|
|cc-pwCVTZ/C|H–He, B–Ne, Al–Ar, Sc–Kr|cc-pV$n$Z/Cfor H and He|
|cc-pwCVQZ/C|H–He, B–Ne, Al–Ar, Ga–Kr||
|cc-pwCV5Z/C|H–Ne, Al–Ar||
|aug-cc-pwCVDZ/C|H–He, B–Ne, Al–Ar, Ga–Kr|For use with the respective aug-cc-pwCV_n_Z orbital basis, equals|
|aug-cc-pwCVTZ/C|H–He, B–Ne, Al–Ar, Sc–Kr|aug-cc-pV$n$Z/Cfor H and He|
|aug-cc-pwCVQZ/C|H–He, B–Ne, Al–Ar, Ga–Kr||
|aug-cc-pwCV5Z/C|H–Ne, Al–Ar||
|cc-pVDZ-PP/C|Cu–Kr, Y–Xe, Hf–Rn|For use with the respective cc-pV_n_Z-PP orbital basis|
|cc-pVTZ-PP/C|Cu–Kr, Y–Xe, Hf–Rn||
|cc-pVQZ-PP/C|Cu–Kr, Y–Xe, Hf–Rn||
|aug-cc-pVDZ-PP/C|Cu–Kr, Y–Xe, Hf–Rn|For use with the respective aug-cc-pV_n_Z-PP orbital basis|
|aug-cc-pVTZ-PP/C|Cu–Kr, Y–Xe, Hf–Rn||
|aug-cc-pVQZ-PP/C|Cu–Kr, Y–Xe, Hf–Rn||
|cc-pwCVDZ-PP/C|Cu–Kr, Y–Xe, Hf–Rn|For use with the respective cc-pwCV_n_Z-PP orbital basis|
|cc-pwCVTZ-PP/C|Cu–Kr, Y–Xe, Hf–Rn||
|cc-pwCVQZ-PP/C|Cu–Kr, Y–Xe, Hf–Rn||
|aug-cc-pwCVDZ-PP/C|Cu–Kr, Y–Xe, Hf–Rn|For use with the respective aug-cc-pwCV_n_Z-PP orbital basis|
|aug-cc-pwCVTZ-PP/C|Cu–Kr, Y–Xe, Hf–Rn||
|aug-cc-pwCVQZ-PP/C|Cu–Kr, Y–Xe, Hf–Rn||
|cc-pVDZ-F12-MP2Fit|H–Ar|For use with the respective cc-pV_n_Z-F12 orbital basis|
|cc-pVTZ-F12-MP2Fit|H–Ar||
|cc-pVQZ-F12-MP2Fit|H–Ar||
|cc-pVDZ-PP-F12-MP2Fit|Ga–Kr, In–Xe, Tl–Rn|For use with the respective cc-pV_n_Z-PP-F12 orbital basis|
|cc-pVTZ-PP-F12-MP2Fit|Ga–Kr, In–Xe, Tl–Rn||
|cc-pVQZ-PP-F12-MP2Fit|Ga–Kr, In–Xe, Tl–Rn||
|cc-pCVDZ-F12-MP2Fit|Li–Ar|For use with the respective cc-pCV_n_Z-F12 orbital basis|
|cc-pCVTZ-F12-MP2Fit|Li–Ar||
|cc-pCVQZ-F12-MP2Fit|Li–Ar||

**Complementary auxiliary basis sets for F12 (CABS)** 

The available CABS options for _F12 methods_ are listed in Table 2.64. 

Table 2.64: Available complementary auxiliary basis sets for F12 methods. 

|Keyword|Elements|Comment|
|---|---|---|
|cc-pVDZ-F12-CABS|H, B–Ne, Al–Ar|For use with the respective cc-pV_n_Z-F12 orbital basis|
|cc-pVTZ-F12-CABS|H, B–Ne, Al–Ar||
|cc-pVQZ-F12-CABS|H, B–Ne, Al–Ar||
|cc-pVDZ-F12-OptRI|H–Ar|Identical to the cc-pV_n_Z-F12-CABS basis above|
|cc-pVTZ-F12-OptRI|H–Ar||
|cc-pVQZ-F12-OptRI|H–Ar||
|cc-pVDZ-PP-F12-OptRI|Ga–Kr, In–Xe, Tl–Rn|For use with the respective cc-pV_n_Z-PP-F12 orbital basis|
|cc-pVTZ-PP-F12-OptRI|Ga–Kr, In–Xe, Tl–Rn||
|cc-pVQZ-PP-F12-OptRI|Ga–Kr, In–Xe, Tl–Rn||
|aug-cc-pVDZ-PP-OptRI|Cu–Zn, Ag–Cd, Au–Hg|For use with the respective aug-cc-pV_n_Z-PP-F12 orbital basis|
|aug-cc-pVTZ-PP-OptRI|Cu–Zn, Ag–Cd, Au–Hg||
|aug-cc-pVQZ-PP-OptRI|Cu–Zn, Ag–Cd, Au–Hg||
|aug-cc-pV5Z-PP-OptRI|Cu–Zn, Ag–Cd, Au–Hg||
|cc-pCVDZ-F12-OptRI|Li–Ar|For use with the respective cc-pCV_n_Z-PP-F12 orbital basis|
|cc-pCVTZ-F12-OptRI|Li–Ar||
|cc-pCVQZ-F12-OptRI|Li–Ar||
|aug-cc-pwCVDZ-PP-OptRI|Cu–Zn, Ag–Cd, Au–Hg|For use with the respective aug-cc-pwCV_n_Z-PP-F12 orbital basis|
|aug-cc-pwCVTZ-PP-OptRI|Cu–Zn, Ag–Cd, Au–Hg||
|aug-cc-pwCVQZ-PP-OptRI|Cu–Zn, Ag–Cd, Au–Hg||
|aug-cc-pwCV5Z-PP-OptRI|Cu–Zn, Ag–Cd, Au–Hg||

### **Automatic Generation of Auxiliary Basis Sets (AutoAux)** 

If no auxiliary basis set is available for your chosen orbital basis set, one can be generated automatically by ORCA using the keyword AutoAux. This is specified as any other fitting basis set: as a value to the AuxJ/AuxJK/AuxC variables in the %basis block or as a separate keyword in the simple input line (in which case all three Aux slots are populated with identical fitting basis sets). AutoAux can also be assigned to individual elements or atoms – see sections _Assigning or Adding Basis Functions to an Element_ and _Assigning or Adding Basis Functions to Individual Atoms_ . The generated basis sets can be used for Coulomb, exchange and correlation fitting and are as accurate as the optimized auxiliary basis sets at the cost of being up to twice as large.[60] The available settings for AutoAux are given in Table 2.68 with their default values. 

### ℹ **Note** 

The generation procedure in ORCA 3.1 was significantly different and does not produce the same results! For compatibility, the old version is still accessible via the setting OldAutoAux true in the %basis block. 

Note that if the orbital basis set contains diffuse functions, as is the case for the aug-cc-pVXZ sets, the AutoAux fitting basis may contain (near-)linear dependencies. In this case, the Cholesky decomposition of the Coulomb metric will fail and the program will likely crash. One may print the offending auxiliary basis using !PrintBasis and manually remove the most diffuse s- and/or p-functions, which will usually resolve the problem. An alternative, automatic solution is also implemented – see section _Removal of Redundant Basis Functions_ . 

### **Automatic Augmentation of Auxiliary Basis Sets** 

If the orbital basis set contains diffuse functions, AutoAux may result in an auxiliary basis set with linear dependencies. At the same time, the default auxiliary basis sets may not have optimal quality for use with augmented orbital basis sets. A different approach to improve the quality of the results is to add diffuse functions to an existing auxiliary basis. ORCA features an automated procedure to do this, which can be requested with the simple input keyword !CheckAuxDiffuse. By default, auxiliary basis functions with a maximum angular momentum of 2 will be added. This can be changed using !CheckAuxDiffuse(L), where L is the requested maximum angular momentum. 

## **2.9.5 Effective Core Potentials** 

Starting from version 2.8.0, ORCA features effective core potentials (ECPs). They are a good alternative to scalar relativistic all-electron calculations if heavy elements are involved. This pertains to geometry optimizations and energy calculations but may not be true for property calculations. 

In order to reduce the computational effort, the usually highly contracted and chemically inert core basis functions can be eliminated by employing ECPs. ECP calculations comprise a “valence-only” basis and thus are subject to the frozen 

core approximation. Contributions due to the core orbitals are accounted for by an effective one-electron operator _U_<sup>core</sup> which replaces the interactions between core and valence electrons and accounts for the indistinguishability of the electrons. Its radial parts _Ul_ ( _r_ ) are generally expressed as a linear combination of Gaussian functions, while the angular dependence is included through angular momentum projectors _|Sm_<sup>_l⟩_.</sup> 

<!-- Start of picture text -->
L− 1 l<br>U core =  UL ( r ) + � � �� Sml ⟩ [ Ul ( r )  − UL ( r )]  ⟨S m l ��<br>l =0 m = −l<br>Ul = � dklr nkl exp( −αklr 2 )<br>k<br><!-- End of picture text -->

The maximum angular momentum _L_ is generally defined as _l_ max<sup>atom+ 1.Theparameters</sup><sup>_nkl_,</sup><sup>_αkl_and</sup><sup>_dkl_thatare</sup> necessary to evaluate the ECP integrals have been published by various authors, among them the well-known Los Alamos (LANL) [35] and Stuttgart–Dresden (SD) [61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106] parameter sets. Depending on the specific parametrization of the ECP, relativistic effects can be included in a semiempirical fashion in an otherwise nonrelativistic calculation. Introducing _U_<sup>core</sup> into the electronic Hamiltonian yields two types of ECP integrals, the local (or type-1) integrals that arise because of the maximum angular momentum potential _UL_ and the semi-local (or type-2) integrals that result from the projected potential terms. An earlier implementation of these integrals followed the scheme published by Flores-Moreno et al.[107]. The integral evaluation used in ORCA is described below. 

### **ECP Integral Evaluation and Derivatives** 

ORCA uses a dedicated analytic ECP integral implementation (ECPINT) for the local and semi-local parts of the effective core potential. In addition to the ECP contribution to the one-electron Hamiltonian, the same implementation supplies the ECP integrals and derivatives required for several response and property calculations: 

- ECP matrix elements for SCF energies and other calculations using ECPs; 

- first nuclear derivatives, both for analytic gradients and for the geometric CP-SCF right-hand side; 

- explicit second nuclear derivatives of the ECP operator, needed in analytic SCF Hessian calculations; 

- first magnetic-field derivatives with GIAOs, as required for magnetic response calculations; 

- explicit second magnetic-field derivatives of the GIAO-dependent ECP operator, as required for the electronic magnetizability ( _Electronic Magnetizability_ ). 

The explicit ECP Hessian contribution is evaluated at fixed density; the corresponding density relaxation belongs to the response equations. Consequently, the availability of these ECP derivatives does **not** by itself imply that analytic Hessians are available for every correlated method. The implementation is designed to evaluate the different ECP integrals efficiently and can provide substantial performance improvements, particularly for derivative and magneticresponse tasks. 

These routines concern the scalar (spin-independent) ECP operator and do not imply that spin–orbit ECP contributions are available. 

The choice of an ECP and its associated orbital basis set is unchanged. The ECP integral implementation is selected automatically; no additional input keyword is required. 

A selection of ECP parameters and associated basis sets is directly accessible in ORCA through the internal ECP library (see Table 2.65 for a listing of keywords). 

Table 2.65: Overview of library keywords for ECPs and associated basis sets available in ORCA. 

|ECP keyword|Core<br>size<sup>Page 96, 1</sup>|<br>Elements|Valence basis sets|
|---|---|---|---|
|_Recommended_||||
|def-ECP|78|Fr–Ra|Karlsruhe def basis sets:<br>def-SV(P), def-SVP, def-TZVP, def-TZVPP, ma-def-TZVP|
||60|Ac–Lr|MINIX|
|def2-ECP|28|Rb–Xe|Karlsruhe def2 basis sets:|
||46|Cs–La|def2-SVP, def2-TZVP, etc.|
||28|Ce–Lu|def2-SVPD, def2-TZVPD, etc.|
||60|Hf–Rn|ma-def2-SVP, ma-def2-TZVP, etc.|

<u>continues on next page</u> 

Table 2.65 – continued from previous page 

|ECP keyword|Core<br>size<sup>1</sup>|Elements|Valence basis sets|
|---|---|---|---|
|SK-MCDHF-RSC|10<br>|Ca, Cu–Kr<br>|Correlation-consistent basis sets:<br>|
||28<br>|Sr–Xe<br>|cc-pV_n_Z-PP, aug-cc-pV_n_Z-PP, cc-pCV_n_Z-PP, aug-cc-pCV_n_Z-PP,<br>|
||46<br>|Ba<br>|cc-pwCV_n_Z-PP, aug-cc-pwCV_n_Z-PP (_n_ = D, T, Q, 5) cc-pV_n_Z-<br>|
||60|Hf–Rn|PP (_n_=D, T, Q)|
||78|Ra||
||60|U||
|HayWadt<sup>2</sup>|10<br>|Na–Cu<br>|LANL basis sets:<br>|
||18|Zn|LANL2DZ, LANL2TZ, LANL2TZ(f), LANL08, LANL08(f)|
||28<br>|Ga–Ag<br>||
||36|Cd||
||46<br>|In–La<br>||
||60<br>|Hf–Au<br>||
||68|Hg–Tl||
||78|Pb–Bi, U–Pu||
|dhf-ECP|28|Rb–Xe|Karlsruhe dhf basis sets: dhf-SVP, dhf-TZVP, etc.|
||46|Cs–Ba||
||60|Hf–Rn, U||
|vDZP-ECP|2|B–Mg|vDZP|
||10|Al–Zn|_uniquely compiled for the use with vDZP_|
||28|Ga–Cd||
||46|In–Lu||
||60|Hf–Hg||
||78|Tl–Rn||
|q-vSZP-ECP|2<br>|Li–Ne<br>|q<sup>_avg_</sup>-vSZPs|
||10|Na–Ar||
||18<br>|K–Cu<br>||
||28|Zn–Kr||
||36|Rb–Ag||
||46|Cd–Xe||
||54|Cs–La||
||68|Hf–Au||
||78|Hg–Rn||
|CRENBL-ECP|2|Li–Mg|CRENBL|
||10<br>|Al–Zn<br>||
||28|Rb–Cd||
||36|In–Xe||
||46|Cs–La||
||54<br>|Ce–Lu<br>||
||60|Hf-Hg||
||68|Tl-Rn||
||78|Fr-Ts||
||92|Og||
|lcecp-0|47|La|Weigend lcecp-0-XVP basis sets|
||48|Ce||
||49|Pr||
||50|Nd||
||51|Pm||
||52|Sm||
||53|Eu||
||54|Gd||
||55|Tb||
||56<br>|Dy||
||57<br>|Ho<br>||
||58<br>59|Er<br>Tm||
||60|Yb||

continues on next page 

|||Table 2.65 – con|tinued frompreviouspage|
|---|---|---|---|
|ECP keyword|Core|Elements|Valence basis sets|
||size<sup>1</sup>|||
|lcecp-1|46|La|Weigend lcecp-1-XVP basis sets|
||47<br>|Ce<br>||
||48<br>|Pr<br>||
||49|Nd||
||50<br>|Pm<br>||
||51<br>52|Sm<br>Eu||
||53|Gd||
||54|Tb||
||55<br>|Dy<br>||
||56|Ho||
||57<br>|Er<br>||
||58|Tm||
||59<br>|Yb||
||60|Lu||
|lcecp-2|46<br>|Ce<br>|Weigend lcecp-2-XVP basis sets|
||47<br>|Pr<br>||
||48|Nd||
||53|Tb||
||54|Dy||
|_Legacy definitions_||||
|_i_<br>def2-SD|28,MWB|Rb–Cd||
||28,MDF<sup>3</sup><br>|In–Xe<br>||
||46,MWB<br>|Cs–La<br>||
||60,MWB<br>|Hf–Pt||
||60,MDF<sup>4</sup>|Au–Rn||
|def-SD|28,MWB|Rb–Cd||
||46,MWB|In–La||
||28,MWB|Ce–Lu||
||60,MWB<br>|Hf–Pt||
||60,MDF<sup>4</sup>|Au, Hg, Rn||
||78,MWB|Tl–At||
||78,MDF|Fr, Ra||
||60,MWB|Ac–Lr||
|SDD|2,SDF|Li, Be||
||2,MWB|B–Ne||
||10,SDF<br>|Na, Mg<br>||
||10,MWB|Al–Ca||
||10,MDF|Sc–Ni||
||10,MWB|Cu-Zn||
||28,MWB|Ga–Sr||
||28,MHF|Y–Cd||
||28,MDF|Ge–Br, Rb–Xe||
||46,MWB<br>|In–Ba<br>||
||28,MWB|La–Lu||
||60,MWB<br>|Hf–Hg<br>||
||78,MWB<br>60MWB|Tl–Rn<br>Ac–Lr||
|LANL1|,<br>10|Na–Ar||
||18|K–Zn||
||28|Ga–Kr||
||36|Rb–Cd||
||46|In–Xe||
||54|Cs–La||
||68|Hf–Tl||
||78|Pb, Bi||
|LANL2|10|K–Cu||
||28<br>46|Rb–Ag<br>CL||
||60|s–a<br>Hf–Au||

> 1 Where applicable, reference method and data are given (S: single-valence-electron ion; M: neutral atom; HF: Hartree–Fock; WB: quasirelativistic; DF: relativistic). 

> 2 Corresponds to LANL2 and to LANL1 where LANL2 is unavailable. 

> 3 I: OLD-SD(28,MDF) for compatibility with TURBOMOLE. 

> 4 Au, Hg: OLD-SD(60,MDF) for compatibility with TURBOMOLE. 

### ℹ **Note** 

Requesting some basis sets automatically assigns the matching ECP (except when using the NewGTO keyword): for example, “def2” basis sets use the def2-ECP. For others, see the respective _basis set table entries_ . 

The simplest way to assign ECPs is by using the ECP keyword within the simple input line. The ECP keyword itself assigns _only_ the effective core potential, not a valence basis set! As an example for an explicitly named ECP you could use 

! def2-TZVP def2-SD 

This would assign the def2-SD ECP according to the definition given in the table above. Without the def2-SD keyword ORCA would default to def2-ECP. 

Assignment of ECPs can be done within the %basis block using the ECP and NewECP keywords, as in the following example: 

%basis ECP "def2-ECP" # All elements (for which the ECP is defined) NewECP Pt "def2-SD" end # Different ECP for Pt end 

A variant of the NewECP keyword can be used for individual atoms inside the geometry definition: 

* xyz ... ... S 0.0 0.0 0.0 NewECP "SDD" end ... * 

Note that these keywords also only affect the ECP and not the valence basis set! 

In case the basis set for an element/atom has been changed using the NewGTO keyword (see sections _Assigning or Adding Basis Functions to an Element_ and _Assigning or Adding Basis Functions to Individual Atoms_ above) it may be necessary to remove the ECP from that element/atom. This can be done with the DelECP keyword in the %basis block or coordinates input, respectively: 

! LANL2DZ # Uses HayWadt ECPs by default, starting from Na %basis NewGTO S "def2-TZVP" end # All-electron up to Kr DelECP S # Remove HayWadt ECP end * xyz ... ... Cu 0.0 0.0 0.0 DelECP # Remove HayWadt ECP NewGTO "def2-QZVPP" end # All-electron up to Kr ... * 

To remove all ECPs loaded by default (e.g. in case no global basis set is chosen) you can use the !NoECP simple keyword. 

### **Manual Input of ECP Parameters** 

To manually specify ECP parameters, the NewECP keyword is followed by the element for which an ECP is to be entered, the number of core electrons to be replaced (N_core) and the maximum angular momentum (lmax). The ECP specification is finished by giving the definitions of the individual shells that constitute the angular dependent potentials U _l_ . 

%basis NewECP <element> N_core <number of core electrons> lmax <max. angular momentum> [shells] end end 

For each ECP shell, first the angular momentum _l_ has to be given, followed by the number of primitives. The primitives themselves are then specified by giving a running index and the respective tuple of exponent _akl_ , expansion coefficient _dkl_ and radial power _nkl_ . 

_# ECP shell_ l <number of primitives> 1 a1l d1l n1l 2 a2l d2l n3l ... 

As an example, consider the SD(10,MDF) for Vanadium. The name indicates a Stuttgart–Dresden type ECP that replaces 10 core electrons and is derived from a relativistic calculation for the neutral atom. It consists of four shells with angular momentum _s_ , _p_ , _d_ , and _f_ . Note that the _f_ shell has an expansion coefficient of 0.0 and thus will not contribute at all to this effective core potential. This is typical for all SD potentials (but may be different for program packages like TURBOMOLE that do not support arbitrary angular momentum with respect to the ECP and therefore use recontractions of the original parameter sets). 

%basis # ECP SD(10,MDF) for V # M. Dolg, U. Wedig, H. Stoll, H. Preuss, # J. Chem. Phys. 86, 866 (1987). NewECP V N_core 10 lmax f s 2 1 14.4900000000 178.4479710000 2 2 6.5240000000 19.8313750000 2 p 2 1 14.3000000000 109.5297630000 2 2 6.0210000000 12.5703100000 2 d 2 1 17.4800000000 -19.2196570000 2 2 5.7090000000 -0.6427750000 2 f 1 1 1.0000000000 0.0000000000 2 end end 

### **ECPs and Ghost Atoms** 

When ghost atoms are defined in the input (see section _Special Definitions_ ), ECPs are **not** added to these atoms by default. If that is somehow needed, please add GhostECP true under the %basis block. 

%basis GhostECP true AllowGhostECP true # synonym end 

### **ECP Embedding** 

Computations on cluster models sometimes require the presence of embedding potentials in order to account for otherwise neglected repulsive terms at the border [108]. In order to simplify these kind of calculations with ORCA the ECP embedding can be accomplished quite easily: 

*xyz ... _# atom> charge x y z optional ECP declaration_ Zr> 4.0 0.0 0.0 0.0 NewECP "SDD" end ... * 

The declaration of such a coreless ECP center takes place in the coordinates section by appending a bracket “>” to the element symbol. Note that embedding ECPs are treated as point charges in ORCA, so the charge has to be given next. The coordinates of the coreless ECP center have to be specified as usual and may be followed by an optional ECP assignment. In general, calculations that employ an ECP embedding procedure should be single point calculations. However if the need arises to perform a geometry optimization, make sure to set up explicit Cartesian constraints for the coreless ECP centers. 

## **2.9.6 Assigning or Adding Basis Functions to an Element** 

In order to assign a new basis set to a given element, use: 

|%basis||
|---|---|
|NewG|TO 8<br># New basis for oxygen.|
|_# NewG_|_TO O_<br>_# This works as well._|
|S|3<br># s-shell|
|1|910.10034975<br>0.03280967|
|2|137.19711335<br>0.23422391|
|3|30.85279077<br>0.81490980|
|0|2<br># also an s-shell|
|1|1.72885887<br>0.27389659|
|2|0.39954770<br>0.79112437|
|P|1|
|1|8.35065975<br>1.00000000|
|end||
|end||

For simplicity and consistency the input format is the same as that used in the _basis set files_ . In this format, the first line carries the angular momentum of the shell to be added – either as an integer, or as a label ( _s_ , _p_ , _d_ , _f_ , _g_ , _h_ , _i_ , _k_ ) – and the number of primitives. Then for each primitive one line follows which has (a) the index of the primitive (1, 2, 3, …) (b) the exponent of the primitive and (c) the contraction coefficient (unnormalized). There also is the possibility to include a SCALE X statement after the number of primitives in the first line to indicate that the basis function exponents should be scaled. 

### ⚠ **Warning** 

- ORCA always uses spherical harmonic Gaussian functions. 

- Angular momentum 7 is labeled as “k” – there are no j-shells in accepted spectroscopic conventions. 

- Combined _s_ - and _p_ -shells are sometimes labelled as “L-shells” in other programs. This is not supported in the NewGTO format and to avoid confusion, shells with angular momentum 8 can only be specified with a number, and not with the label “l”. 

In order to add basis functions to the basis of a given element (for example because you do not like the standard polarization functions) use AddGTO instead of NewGTO. In NewGTO or AddGTO you can also use the nicknames of internally stored basis sets. An example is: 

%basis NewGTO 8 # new basis for oxygen "6-31G" D 1 1 0.4 1.0 end end 

In this example the 6-31G basis is assigned to oxygen and in addition a polarization function with exponent 0.4 is added to the oxygen basis. Note that the NewGTO keyword does not change the ECP for the given element – you must use NewECP or DelECP (see section _Effective Core Potentials_ ). 

A similar mechanism was established for the auxiliary basis sets in RI calculations: 

%basis NewAuxJGTO 8 # new auxiliary basis for oxygen s 1 1 350 1.0 ... etc end AddAuxJGTO 8 # add a shell to the auxiliary basis for # oxygen D 1 1 0.8 1.0 end end 

New basis functions can be specifically assigned to any auxiliary basis sets. The keywords NewAuxCGTO, AddAuxCGTO, NewAuxJKGTO, AddAuxJKGTO, NewCABSGTO, AddCABSGTO are used in the same way. The keywords NewAuxGTO and AddAuxGTO are the same as NewAuxJGTO and AddAuxJGTO, that is, they only influence the Coulomb auxiliary basis (AuxJ)! 

## **2.9.7 Assigning or Adding Basis Functions to Individual Atoms** 

Sometimes you may want to not treat all atoms of the same element with the same basis set but to assign a specific basis set to a specific atom in the molecules. This is also possible in ORCA and takes place in the coordinate section (%coords, *xyz, etc.). The format is the same as described above. An example may help to make things clear: 

*int 0 1 C 0 0 0 0.00 0.0 0.00 AddGTO D 1 1 1.0 1.0 end O 1 0 0 1.13 0.0 0.00 NewGTO "6-311G" D 1 1 1.2 1.0 end * 

In this example an extra d-shell with exponent 1.0 is added to the first carbon atom and the basis for the oxygen atom is changed to 6-311G with an extra d-function of exponent 1.2 added. 

Analogously, AUX basis functions can be assigned or added to individual atoms using the keywords NewAuxJGTO, AddAuxJGTO, NewAuxCGTO, AddAuxCGTO, NewAuxJKGTO, AddAuxJKGTO, NewCABSGTO, AddCABSGTO. 

A note on the use of AutoAux: if you change the basis set on a given atom and want to generate a fitting basis, you have to specify it again in the coordinates section, even if AutoAux is already present in the simple input line or in the %basis block. For example: 

! def2-SVP def2/JK %basis NewAuxJKGTO H "AutoAux" end end *xyz 0 1 O 0.00 0.00 0.00 H -0.25 0.93 0.00 H 0.96 0.00 0.00 AddGTO P 1 1 1.6 1.0 D 1 1 1.0 1.0 end NewAuxJKGTO "AutoAux" end * 

Here the oxygen atom is assigned the def2-SVP basis and the def2/JK fitting basis, the first hydrogen atom is assigned the def2-SVP basis and an automatically generated fitting basis and the second hydrogen atom is assigned the def2SVP basis with two additional polarization functions and a larger automatically generated fitting basis that accounts for these functions. 

💡 **Tip** When assigning custom basis sets it is always a good idea to print the basis set information (%output print[p_basis] 2 end or simply !PrintBasis) and check that everything is correct. 

## **2.9.8 Assigning Basis Sets and ECPs to Fragments** 

In multi-level or QM/QM calculations it may be convenient to assign different basis sets to different _fragments_ . This can be done with the keywords FragBasis, FragAuxJ, FragAuxJK, FragAuxC, FragCABS, and FragECP in the %basis block, followed by the number of the fragment (numbering starts at 1!) and a standard basis set or ECP from the ORCA library (see Section 2.9.2 and Table 2.65). Note that unlike the NewGTO keyword, FragBasis also changes the ECP, if applicable. Fragment basis sets will overload the global or element-specific (Section 2.9.6) choice but can be overloaded for individual atoms (Section 2.9.7). If AutoAux is requested for a fragment, it will be generated for the actual orbital basis set chosen for each atom, even if it is changed in the coordinates section. However, if AutoAux was requested for an element or in the simple input, the auxiliary basis will be generated before the fragment basis is assigned (which is not desired), therefore AutoAux must be requested again for the fragment. An example is given below: 

! PrintBasis PBE NoIter ! def2-SVP def2/J %basis FragBasis 1 "def2-TZVP" FragBasis 2 "cc-pVTZ-PP" FragAuxJ 2 "AutoAux" FragECP 3 "SK-MCDHF-RSC" FragAuxJ 3 "def2/JK" end *xyz 0 1 H(1) 0 0 0 I(1) 0 0 1.6 H(2) 0 5 0 NewGTO "cc-pVTZ" end I(2) 0 5 1.6 H(3) 5 0 0 

I(3) 5 0 1.6 * _# Final basis sets: # Atom Basis ECP AuxJ # 0H def2-TZVP def2-ECP def2/J # 1I def2-TZVP def2-ECP def2/J # 2H cc-pVTZ - AutoAux(cc-pVTZ) # 3I cc-pVTZ-PP SK-MCDHF-RSC AutoAux(cc-pVTZ-PP) # 4H def2-SVP - def2/JK # 5I def2-SVP SK-MCDHF-RSC def2/JK_ 

It is also possible to read fragment-specific basis sets from a file. The syntax is analogous, using the keywords ReadFragBasis, ReadFragAuxJ, ReadFragAuxJK, ReadFragAuxC, ReadFragCABS, and ReadFragECP. In this case, the input string is expected to be an existing basis set file in GAMESS-US format (see section _Reading Basis Sets from a File_ ). All other details above (e.g., regarding ECPs and AutoAux) also apply here. 

ℹ **Note** 

• Details regarding the assignment of fragments can be found in _Fragment Specification_ section. 

## **2.9.9 Reading Basis Sets from a File** 

By using the variables GTOName, GTOAuxJName, GTOAuxJKName, GTOAuxCName, and GTOCABSName (GTOAuxName is a synonym for GTOAuxJName) a basis set can be read from an ASCII file. In this way you can construct or modify your favorite standard basis set and load it easily into the program. 

%basis GTOName = "MyBasis.bas" # read orbital basis GTOAuxJName = "MyAuxJBasis.bas" # read Coulomb-fitting basis GTOAuxJKName = "MyAuxJKBasis.bas" # read Coulomb- and exchange-fitting basis GTOAuxCName = "MyAuxCBasis.bas" # read correlation-fitting basis GTOCABSName = "MyCABSBasis.bas" # read complementary auxiliary basis set end 

A word of caution: under Windows, backslashes directory assignments must be given twice to be correctly understood! The format is that used for “GAMESS-US” in the Basis Set Exchange[3]. To give an example of what this format looks like here is a part of the 3-21GSP basis of Buenker and coworkers [109, 110]: 

! lines in the beginning with '!' or '#' are comments ! BASIS="3-21GSP" !Elements References !----------------! H - Ne: A.V. Mitin, G. Hirsch, R. J. Buenker, Chem. Phys. Lett. 259, 151 (1996) ! Na - Ar: A.V. Mitin, G. Hirsch, R. J. Buenker, J. Comp. Chem. 18, 1200 (1997). ! $DATA ! Optional HYDROGEN ! (3s) -> [2s] Element symbols are also recognized S 2 1 4.50036231 0.15631167 2 0.68128924 0.90466909 S 1 1 0.15137639 1.00000000 CARBON ! (6s,3p) -> [3s,2p] S 3 1 499.24042249 0.03330322 2 75.25419194 0.23617745 3 16.86538669 0.81336259 L 2 ! L shells are a s and a p shell with identical exponents 1 0.89739483 0.24008573 0.46214684 

|||||(continued from previous page)|
|---|---|---|---|---|
|2|0.21746772|0.81603757|0.66529098||
|L<br>1|||||
|1|4.52660451|1.00000000|1.00000000||
|$END|! Optional||||

The file format for the auxiliary basis sets is exactly the same. Basis sets can be also exported in GAMESS-US format by the orca_exportbasis utility (section _orca_exportbasis_ ). Note that in order to read basis sets printed by ORCA (using !PrintBasis), the NewGTO and end keywords must be removed. 

### ⚠ **Warning** 

- Angular momentum 7 is labeled as “k” – there are no j-shells in accepted spectroscopic conventions. 

- To avoid confusion with combined _s_ - and _p_ -shells, shells with angular momentum 8 can only be specified with a number, and not with the label “l”. 

## **2.9.10 Linear Dependence** 

The previous sections describe the assessment of a desired molecular basis set from appropriately parametrized functions at various locations within the molecule (normally centered on atoms). The parametrization of these functions is such that the chance for redundancy is minimal. Since however, one is limited to work with finite numerical precision, and furthermore these parameters also depend on the molecular geometry, redundancies cannot be completely eliminated in advance. Redundancy means that the subspace spanned by the given basis functions at given values of parameters (including geometry), can be identically spanned by a smaller number of _linear independent_ basis functions. Linear dependent (redundant) function sets however may cause numerical instabilities. Linear dependence is normally identified by searching for zero eigenvalues of the overlap matrix. Note that the inverse of the overlap (or related matrices) are used for orthogonalization purposes, and it follows that if near zero eigenvalues are not treated properly, the inverse becomes ill-defined, and the SCF procedure numerically unstable. 

From the previous discussion, it is evident that the crucial parameter for curing linear dependence is the threshold below which an overlap eigenvalue is considered zero. This parameter may be changed using the following keyword 

%scf sthresh 1e-6 # default 1e-7 end 

Although there is no strict limit for the value of the above parameter, it should reasonably be somewhere between 1e-5 and 1e-8 (the default is 1e-7). One may get away with 1e-9 or perhaps even lower without convergence problem, but there is a risk that the result is contaminated with noise caused by the near zero vectors. In difficult cases, an 1e-6 threshold was often found to work smoothly, and above that one risks throwing away more and more functions, which also influence comparability of results with other calculations. To monitor the behavior of the small eigenvalues, one should look for the following block in the output 

Diagonalization of the overlap matrix: Smallest eigenvalue ... -1.340e-17 Time for diagonalization ... 0.313 sec Threshold for overlap eigenvalues ... 1.000e-07 Number of eigenvalues below threshold ... 1 Smallest eigenvalue above threshold ... 6.013e-07 Time for construction of square roots ... 0.073 sec Total time needed ... 0.387 sec 

Here, the smallest eigenvalue is printed, along with the currently used overlap threshold, and the number of functions below this (which will be dropped). It is a recommended consistency check to look for an equal number of zero entries among orbital energies once the SCF procedure converged. Note that for functions belonging to zero eigenvalues _no level shifts_ are applied! 

In case that redundant vectors were removed from the basis, ! MORead NoIter should only be used in conjunction with the same SThresh as in the original calculation, otherwise the results will be inconsistent. ! MORead may still 

be used together with a change in SThresh, but a few SCF iterations will be required. 

### **Automatic Adjustments for Near Linear-Dependent Cases** 

Starting from ORCA6, there is now a keyword called DiffSThresh, which controls an automatic tightening of the integral cutoff parameters Thresh and TCut in case small eigenvalues of the overlap matrix are found. We found this to be important in some calculations using diffuse basis, and these parameters are set to a minimum value of Thresh=1e-12 and TCut=1e-13 in case the “Smallest eigenvalue” shown above gets below that number. If the cutoffs are already tighter than that, for instance when using !VeryTightSCF, than nothing will happen. 

We found empirically that these are safe numbers to mitigate noise and increase the robustness of the SCF procedure, thus they are enforced by default. The default is 1e-6 and this can be turned off by setting %SCF DiffSThresh -1 END on the input in case you don’t want this automatic adjustment to happen. 

### **Removal of Redundant Basis Functions** 

While the approach described above is usually successful in removing linear dependencies from the orbital basis set, the auxiliary basis used in RI is not orthogonalized the same way. Instead, the RI linear equation system is solved using a Cholesky decomposition (CD) of the auxiliary basis Coulomb metric. If the auxiliary basis is redundant, the CD fails and the program usually aborts. One simple solution implemented in ORCA is to perform a pivoted Cholesky decomposition (PCD) of the metric, terminating at a given threshold. Then, the shells contributing to the nullspace are removed from the basis at the beginning of the calculation. This can be requested for any of the basis sets using either the overlap or the Coulomb metric. It is most appropriate for the AuxJ/AuxJK/AuxC basis using the Coulomb metric. The truncated basis can be examined using the !PrintBasis keyword. Often, functions may be removed for some atoms of a given element, but kept for others. As long as the threshold is low enough, i.e. only truly redundant functions are removed, this should not affect the molecular symmetry of the results. 

%basis PCDTrimBas Overlap # Trim the orbital basis in the overlap metric PCDTrimAuxJ Coulomb # Trim the AuxJ basis in the Coulomb metric PCDTrimAuxJK Coulomb # Trim the AuxJK basis in the Coulomb metric PCDTrimAuxC Coulomb # Trim the AuxC basis in the Coulomb metric PCDThresh -1 # Threshold for the PCD: chosen automatically if <0 end 

## **2.9.11 Which Methods Need Which Basis Sets?** 

ORCA offers a variety of methods and a large choice of _orbital_ and _auxiliary_ basis sets to go with them. Pure (GGA or meta-GGA) _DFT_ functionals only require the calculation of Coulomb integrals, while _hybrid DFT_ , HF (and by extension, all post-HF electron correlation methods, such as _MP2_ and _coupled cluster_ ), as well as _CASSCF_ (and _NEVPT2_ ), require the calculation of Coulomb and exchange integrals. 

- An orbital basis set (<basis>) is always needed for these methods. 

- If RI is used for Coulomb integrals ( _RI-J_ , _RIJDX/RIJONX_ , _RIJCOSX_ ), AuxJ is needed (usually <basis>/J or def2/J). 

- If RI is also used for exchange integrals ( _RI-JK_ ), AuxJK is needed instead (usually <basis>/JK or def2/JK). 

- If RI is used for integral generation in post-SCF correlation methods, as in _RI-MP2_ (including _double-hybrid DFT_ ), _RIJK-MP2_ , _DLPNO-MP2_ , and _DLPNO-CC_ , AuxC is also needed (usually <basis>/C). In RIJK-MP2, AuxJK and AuxC may use the same fitting basis when it is accurate enough for correlation, allowing reuse of intermediates during analytical gradient calculations. 

- In _F12 methods_ , a specialized orbital basis is used (<basis>-F12) and CABS is needed in addition (usually <basis>-F12-CABS or <basis>-F12-OptRI). 

An overview of auxiliary basis requirements for an inexhaustive list of methods and approximations is given in Table 2.66. 

Table 2.66: Simple input keywords for basis sets and ECPs. 

|Method|Approximation|Basis sets|
|---|---|---|
|HF|NoRI (default)|<basis>|
|HF|RIJONX or RIJCOSX|<basis>+<basis>/J|
|HF|RI-JK|<basis>+<basis>/JK|
|pure DFT|RI (default)|<basis>+<basis>/J|
|hybrid DFT|NoRI|<basis>|
|hybrid DFT|RIJCOSX (default)|<basis>+<basis>/J|
|hybrid DFT|RI-JK|<basis>+<basis>/JK|
|CASSCF/NEVPT2||<basis>|
|CASSCF/NEVPT2|RI-JK|<basis>+<basis>/JK|
|CASSCF/NEVPT2|RIJCOSX|<basis>+<basis>/J+<basis>/C|
|CASSCF/NEVPT2|TrafoStep RI|<basis>+<basis>/JKor<basis>/C|
|NEVPT2-F12|TrafoStep RI|<basis>-F12+<basis>-F12-CABS+<basis>/JKor<basis>/C|
|TDDFT||<basis>|
|MP2||<basis>|
|RI-MP2||<basis>+<basis>/C|
|RI-MP2|RI-JK reference (con-<br>ventional MP2 module)|<basis>+<basis>/C+<basis>/JK|
|RIJK-MP2|RI-JK reference (dedi-<br>cated RIJK-MP2 mod-<br>ule)|<basis>+AuxJK+AuxC(may be the same sufficiently accurate fitting basis)|
|F12-MP2||<basis>-F12+<basis>-F12-CABS|
|F12-RI-MP2||<basis>-F12+<basis>-F12-CABS+<basis>/C|
|DLPNO-MP2||<basis>+<basis>/C|
|DLPNO-MP2|RIJCOSX|<basis>+<basis>/C+<basis>/J|
|F12-DLPNO-MP2||<basis>-F12+<basis>-F12-CABS+<basis>/C|
|CCSD||<basis>|
|RI-CCSD||<basis>+<basis>/C|
|DLPNO-CCSD||<basis>+<basis>/C|
|DLPNO-CCSD|RIJCOSX|<basis>+<basis>/C+<basis>/J|
|F12-CCSD||<basis>-F12+<basis>-F12-CABS|
|F12-RI-CCSD||<basis>-F12+<basis>-F12-CABS+<basis>/C|
|F12-RI-CCSD|RI-JK|<basis>-F12+<basis>-F12-CABS+<basis>/C+<basis>/JK|

## **2.9.12 Keywords** 

Table 2.67: Simple input keywords for basis sets and ECPs. 

|Keyword|Description|
|---|---|
|<BasisName>|Assign the respective_orbial basis set_to all elements|
|<AUXJName>|Assign the respective_AuxJ basis set_to all elements|
|<AUXJKName>|Assign the respective_AuxJK basis set_to all elements|
|<AUXCName>|Assign the respective_AuxJC basis set_to all elements|
|<CABSName>|Assign the respective_CABS_to all elements|
|AutoAux|Automatically generate AuxJ, AuxJK, and AuxC auxiliary basis sets (seeSection 2.9.4)<br>f|
|CheckAuxDiffuse|Augment auxiliary basis if diffuse functions are detected in orbital basis (maximum angular momen-<br>tum 2)<br>f|
|CheckAuxDiffuse(L)|Augment auxiliary basis if diffuse functions are detected in orbital basis (maximum angular momen-<br>tumL)<br>i|
|<ECPName>|Assign the respective ECP to all elements for which it is defined|
|NoECP|Remove the default ECP|
|Decontract|Decontract all (orbital and auxiliary) basis sets|
|DecontractBas|Decontract the orbital basis sets|
|NoDecontractBas|Do not decontract the basis set|
|DecontractAuxJ|Decontract the AuxJ basis set|
|NoDecontractAuxJ|Do not decontract the AuxJ basis|
|DecontractAuxJK|Decontract the AuxJK basis set|
|NoDecontractAuxJK|Do not decontract the AuxJK basis|
|DecontractAuxC|Decontract the AuxC basis set|
|NoDecontractAuxC|Do not decontract the AuxC basis|

Table 2.68: %basis block input keywords for basis sets and ECPs. 

|Keyword|Options|Description|
|---|---|---|
|Basis|"<BasisName>"|Define the_orbital basis set_<br>i|
|AuxJ|"<AuxName>"|Define the_J auxiliary basis set_<br>i|
|AuxJK|"<AuxName>"|Define the_JK auxiliary basis set_|

continues on next page 

Table 2.68 – continued from previous page 

|Keyword|Options|Description|
|---|---|---|
|AuxC<br>CABS|"<AuxName>"<br>"<CABSName>"|Define the_correlation auxiliary basis set_<br>Define the_complementary auxiliary basis set_for F12 calculations|
|ECP|"<ECPName>"|Assign the respective_ECP_to all elements for which it is available|
|GhostECP<br>AllowGhostECP|false<br>false|Activate ECPs on ghost atoms<br>Equivalent toGhostECP|
|Decontraction options|||
|Decontract|false|Iftrue, decontract all basis sets|
|DecontractBas|false|Iftrue, decontract the orbital basis set|
|DecontractAuxJ|false|Iftrue, decontract the AuxJ basis set<br>|
|DecontractAuxJK|false|Iftrue, decontract the AuxJK basis set|
|DecontractAuxC<br>|false<br>|Iftrue, decontract the AuxC basis set<br>|
|DecontractCABS<br>|true<br>|Iffalse, do not decontract the CABS|
|Setting basis sets for elem<br>NewGTO|ents (seeSection 2.9.6)<br><Element>"<BasisName>"|Define newBasisfor element via built-in name and/or custom shells|
||<br><shells> End|i|
|AddGTO|<Element> <shells> End|Add GTO shells to basis for element<br>i|
|NewAuxJGTO|<Element> "<AuxName>"<br><shells> End|Define newAuxJset for element via built-in name and/or custom<br>shells|
|AddAuxJGTO|<Element> <shells> End|Add GTO shells toAuxJfor element|
|NewAuxJKGTO|<Element> "<AuxName>"<br>|Define newAuxJKset for element via built-in name and/or custom<br>|
|AddAuxJKGTO|<shells> End<br><Element> <shells> End|shells<br>Add GTO shells toAuxJKfor element|
|NewAuxCGTO|<Element> "<AuxName>"<br><shells> End|Define newAuxCset for element via built-in name and/or custom<br>shells|
|AddAuxCGTO|<Element> <shells> End|Add GTO shells toAuxCfor element<br>i|
|NewCABSGTO|<Element> "<CABSName>"<br><shells>End|Define newCABSset for element via built-in name and/or custom<br>shells|
|AddCABSGTO|<br><Element> <shells> End|Add GTO shells toCABSfor element|
|NewECP|<Element> "<ECPName>" End|Define new built-in ECP for element|
||<Element> <shells> End|Manually define new ECP for element (seeSection 2.9.5)<br>|
|DelECP|<Element>|Remove the ECP for the element|
|Setting basis sets for frag<br>FragBasis|ments (seeSection 2.9.8)<br><FragID> "<BasisName>"|DefineBasisfor fragment<br>i|
|FragAuxJ|<FragID> "<AuxName>"|DefineAuxJfor fragment|
|FragAuxJK|<FragID> "<AuxName>"<br>|DefineAuxJKfor fragment<br>i|
|FragAuxC|<FragID> "<AuxName>"|DefineAuxCfor fragment|
|FragCABS|<FragID> "<CABSName>"|DefineCABSfor fragment|
|FragECP|<FragID> "<ECPName>"|i <br>DefineECPfor fragment<br> i|
|ReadFragBasis|<FragID> "<filename.bas>"|ReadBasisfor fragment from file|
|ReadFragAuxJ|<FragID> "<filename.bas>"|ReadAuxJfor fragment from file|
|ReadFragAuxJK|<FragID> "<filename.bas>"|i<br>ReadAuxJKfor fragment from file<br>i|
|ReadFragAuxC|<FragID> "<filename.bas>"|ReadAuxCfor fragment from file|
|ReadFragCABS|<FragID> "<filename.bas>"|ReadCABSfor fragment from file<br>i|
|ReadFragECP<br>|<FragID> "<filename.bas>"<br>i|ReadECPfor fragment from file|
|Reading basis sets from a<br>GTOName|file (seeSection 2.9.9)<br><filename.bas>|Read orbital basis from file<br>i|
|GTOAuxJName|<filename.bas>|ReadAuxJfrom file|
|GTOAuxName<br>|<filename.bas><br>|Equivalent toGTOAuxJName<br> i|
|GTOAuxJKName|<filename.bas>|ReadAuxJKfrom file|
|GTOAuxCName|<filename.bas>|ReadAuxCfrom file|
|GTOCABSName<br>|<filename.bas><br>|i<br>ReadCABSfrom file|
|Removal of linear depend|ence (seeSection 2.9.10)||
|PCDTrimBas<br>|Overlap<br>|Trim the orbital basis in the overlap metric<br>|
|PCDTrimAuxJ|Coulomb|Trim the AuxJ basis in the Coulomb metric|
|PCDTrimAuxJK<br>PCDTiAC|Coulomb<br>Clb|Trim the AuxJK basis in the Coulomb metric<br>Ti th AC bi i th Clb ti|
|rmux<br>PCDThresh|ouom<br>-1|rm e ux ass n e ouom merc<br>Threshold for the PCD (1e-16 to 1e-10 makes sense): chosen auto-|
|||matically if<0|
|AutoAux-related keywor|s (seeSection 2.9.4)|f|
|AutoAuxSize|0|Use minimal effective rather than minimal primitive exponent (suit-|
|||f<br>able for ANO basis sets)|
||1|<br>(default) Increases the maximal exponent for the shells with low an-|
||2|gular momenta.<br>Increases the maximal exonent for all shells|
||3|p<br>Directly uses the primitives and produces the largest fitting basis|
|AutoAuxLmax|false|Iftrue, increase the maximal angular momentum of the fitting basis<br>|
|||set to the highest value permitted by ORCA and by the orbital basis<br>set|
|AtoAxLLimit|-1|.<br>If >0 do not exceed the iven anular momentum|
|uu<br>AutoAuxF[0]|20.0|,     g g .<br>The factor to increase the maximal s-exponent|

continues on next page 

Table 2.68 – continued from previous page 

|Keyword|Options|Description|
|---|---|---|
|AutoAuxF[1]|7.0|Same for the p-shell|
|AutoAuxF[2]|4.0|Same for the d-shell|
|AutoAuxF[3]|4.0|Same for the f-shell|
|AutoAuxF[4]|3.5|Same for the g-shell|
|AutoAuxF[5]|2.5|Same for the h-shell|
|AutoAuxF[6]|2.0|Same for the i-shell|
|AutoAuxF[7]|2.0|Same for the k-shell|
|AutoAuxF[8]|2.0|Same for the l-shell|
|AutoAuxF[9]|2.0|Same for the m-shell|
|AutoAuxF[10]|2.0|Same for the n-shell|
|AutoAuxB[0]|1.8|Even-tempered expansion factor for the s-shell|
|AutoAuxB[1]|2.0|Same for the p-shell|
|AutoAuxB[2]|2.2|Same for the d-shell|
|AutoAuxB[3]|2.2|Same for the f-shell|
|AutoAuxB[4]|2.2|Same for the g-shell|
|AutoAuxB[5]|2.3|Same for the h-shell|
|AutoAuxB[6]|3.0|Same for the i-shell|
|AutoAuxB[7]|3.0|Same for the k-shell|
|AutoAuxB[8]|3.0|Same for the l-shell|
|AutoAuxB[9]|3.0|Same for the m-shell|
|AutoAuxB[10]|3.0|Same for the n-shell|
|AutoAuxTightB|true|Only useAutoAuxB[l]for shells with highlandAutoAuxB[0]for<br>the rest|
|OldAutoAux|false|Iftrue, selects the ORCA 3.1generationprocedure (deprecated)|


