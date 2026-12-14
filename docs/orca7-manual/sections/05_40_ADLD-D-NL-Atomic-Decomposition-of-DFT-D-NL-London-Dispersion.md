# **5.40 ADLD(D/NL): Atomic Decomposition of DFT-D/NL London Dispersion Energy** 

Starting from version 6.1, ORCA offers a method to quantify London dispersion (LD) energy with atomic resolution in conjunction with a wide range of electronic structure techniques, as described in [887] and [864]. Special cases of this decomposition scheme are the atomic decomposition of the _DFT-D_ LD (e.g. ADLD(D4) for DFT-D4), available for D2, D3, and D4 and, since version 7, the atomic decomposition of _DFT-NL_ non-local LD. The original scheme for DLPNO-based LED methods is documented in the _ADLD(LED) section_ . 

## **5.40.1 ADLD(D): Atomic Decomposition of DFT-D London Dispersion Energy** 

### **Theory** 

The atomic LD energy for DFT-D is assessed by assigning half of the pairwise contribution to each atom of the pair and iterating over all atoms: 

<!-- Start of picture text -->
E disp DFT-D ( AB ) = � ϵ DFT-D AB = 2 1 � � ϵ DFT-D AB = � ϵ DFT-D A ( AB ) (5.227)<br>A>B A B̸ = A A<br><!-- End of picture text -->

If three-body effects are included in the calculation, the decomposition includes them as well: 

<!-- Start of picture text -->
E disp DFT-D ( ABC ) = � ϵ DFT-D ABC = 1 6 � � � ϵ DFT-D ABC = � ϵ DFT-D A ( ABC ) (5.228)<br>A>B>C A B̸ = A̸ = C C̸ = A̸ = B A<br><!-- End of picture text -->

### **Basic Usage** 

The atomic decomposition of LD energy is invoked using the !ADLD keyword in the simple input line. 

! PBE D3 def2-TZVP ADLD 

### **Example** 

As an example, the atomic dispersion energies at the B3LYP-D4/def2-TZVP level of a water dimer can be analyzed using the following input file: 

! B3LYP D4 def2-TZVP ADLD _# H2O dimer geometry optimized at the B3LYP-D4/def2-TZVP level._ * xyz 0 1 O 0.00736774224494 0.01160693915772 0.01654049355157 H 0.96923953706804 0.01163512314627 -0.00786387302697 H -0.23645852051665 0.94172445362186 -0.01797690491825 O -0.98965374142797 -1.29474095640989 2.41552530001642 H -0.69837507632022 -0.90508483715064 1.57804074703869 H -1.52582551183659 -2.04783550111168 2.15519678840530 * 

The corresponding output file is reported below. The LD energy in atomic units is printed for each atom, along with the total dispersion. The output format remains consistent for the other -D corrections. 

-----------------------------------------------------------ADLD - Atomic Decomposition of London Dispersion -----------------------------------------------------------Atom Type Dispersion (a.u.) --------------------------------1 O -0.000523477 2 H -0.000128807 3 H -0.000128264 4 O -0.000477971 5 H -0.000163561 6 H -0.000120093 Total dispersion -0.001542174 

### **Keywords** 

Table 5.49: Simple input keywords for ADLD(D). 

|Keyword|Description|
|---|---|
|ADLD|Activates atomic decomposition of LD|

## **5.40.2 ADLD(NL): Atomic Decomposition of DFT-NL London Dispersion Energy** 

### **Theory** 

VV10 correlation energy _Ec_<sup>VV10</sup> consist of a non-local contribution _Ec_<sup>NL</sup> plus a constant term _βN_ : 

_Ec_<sup>VV10</sup> = _Ec_<sup>NL</sup> + _βN_ (5.229) 

The non-local term accounts for long-range dispersion interactions, whereas the constant _βN_ ensures that _Ec_<sup>VV10</sup> vanishes in the uniform electron gas limit. This prevents double counting of the correlation energy already described by the functional to which the correction is coupled. In ADLD(NL), only the double integral _Ec_<sup>NL</sup> is decomposed. Evaluating this term on the Becke-partitioned atomic grid gives: 

<!-- Start of picture text -->
Ec NL = 1 2 � � � � ϵ AB ij , ϵ AB ij =  wAi n ( rAi )  wBj n ( rBj )  ϕ ( rAi, rBj ) (5.230)<br>A i∈A B j∈B<br><!-- End of picture text -->

where _wAi_ are the quadrature weights and the grid points _rAi_ = _RA_ + _ri_ are generated from the one-center grid _ri_ centered at nucleus _A_ . 

In analogy to _ADLD(D)_ , each pairwise term _ϵ_<sup>_AB_</sup> _ij_ is distributed equally between the two interacting centers, so that the contribution of atom _A_ reads: 

<!-- Start of picture text -->
Ec,A NL = 1 2 � � � ϵ AB ij , � Ec,A NL =  E c NL (5.231)<br>i∈A B j∈B A<br><!-- End of picture text -->

The decomposition is applicable to both the post-SCF (NL) and the self-consistent (SCNL) evaluation of the nonlocal term. 

### � **General Advice** 

The partitioning is very sensitive to the atomic grid, so if a higher accuracy is required, the number of radial points can be increased with the keyword VdWIntAcc in %method section. You can find more information in Section 2.11.5. 

### **Basic Usage** 

The atomic decomposition of non-local LD energy is invoked using the !ADLD keyword in the simple input line. 

! B3LYP NL def2-TZVP ADLD 

### **Example** 

As an example, the atomic dispersion energies at the B3LYP-NL/def2-TZVP level of a water dimer can be analyzed using the following input file: 

! B3LYP NL def2-TZVP ADLD _# H2O dimer_ * xyz 0 1 O 0.00736774224494 0.01160693915772 0.01654049355157 H 0.96923953706804 0.01163512314627 -0.00786387302697 H -0.23645852051665 0.94172445362186 -0.01797690491825 O -0.98965374142797 -1.29474095640989 2.41552530001642 H -0.69837507632022 -0.90508483715064 1.57804074703869 H -1.52582551183659 -2.04783550111168 2.15519678840530 * 

The corresponding output file is reported below. The LD energy in atomic units is printed for each atom, along with the total sum. 

-----------------------------------------------------------ADLD - Atomic Decomposition of London Dispersion -----------------------------------------------------------Atom Type Dispersion (a.u.) --------------------------------1 O -0.006872107 

2 H -0.001730968 3 H -0.001698711 4 O -0.006913180 5 H -0.002298695 6 H -0.001728019 Total dispersion -0.021241680 

### **Keywords** 

Table 5.50: Simple input keywords for ADLD(NL). 

|Keyword|Description|
|---|---|
|ADLD|Activates atomic decomposition of LD|


