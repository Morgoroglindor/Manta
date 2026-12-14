# **3.8 Analytic Density Functional Theory (ADFT)** 

The method that has come to be known as “analytic density functional theory” (ADFT) is a variant of DFT that avoids the very common use of numerical integration. Early approaches to a grid DFT were relying on diagonalizing the density matrix and applying the DFT functional to the eigenvalues of the density followed by back transformation. These methods work but have been abandoned in favor of numerical integration. 

ORCA features an alternative approach, that is, however, still limited to the most elementary of all density functionals, namely the Hartree-Fock Slater (HFS) or, in a slightly parameterized form, the X-Alpha method. The method is based on fitting the Coulomb and exchange potentials to separate auxiliary basis sets. In the case of the Coulomb interaction, this is very well known in form of the RI-J approximation. For the exchange, the ADFT construction is based on a related but more tricky development given the nonlinear dependency of the Slater-exchange on the density. 

The exchange energy is: 

Leading to the exchange potential: 

<!-- Start of picture text -->
EX σ =  − 3 4 � π 6 � 3 1 � ρ 4/3 σ ( r ) (3.25)<br>3<br>VX σ ( r ) =  − ρ 1/3 σ ( r ) (3.26)<br>� π 6 � 1<br><!-- End of picture text -->

<!-- Start of picture text -->
3<br>CX =  − =  − 1 . 24  . . . (3.27)<br>� π 6 � 1<br><!-- End of picture text -->

Replacing _CX_ by<sup><u>3</u></sup> 2<sup>_αC_</sup> _X_<sup>leads to the X-Alpha method.Here,</sup><sup>_α_is an empirical parameter with default value 2/3 in</sup> order to recover the HFS method. Empirically, it has been found, however, that values between 2/3 and 1 are more suitable with the value 0.7 being a widely accepted default. 

We now have to deal with the odd power law, using techniques developed by Cook and also by Dunlap and co-workers. <u>1</u> The idea here is to expand _ρσ_ ( _r_ ) 3 itself in another auxiliary basis set: 

<!-- Start of picture text -->
ρσ  ( r ) 1/3 = � a σ K AK ( r ) (3.28)<br>K<br><!-- End of picture text -->

It turns out that we also need (or perhaps not need but want): 

<!-- Start of picture text -->
ρσ  ( r ) 2/3 = � b σ K BK ( r ) (3.29)<br>K<br><!-- End of picture text -->

The functions {A} and {B} are uncontracted exchange auxiliary basis functions. The easiest choice for these auxiliary basis sets is to derive them from the Coulomb fitting basis set, possibly with restricting the maximum angular momentum. Alternatively, the program can provide one of presently four fitting basis of increasing size called !XFit/1 through !XFit/4. 

Based on theoretical arguments, the exponents of these fitting bases are scaled differently. The exponents of the A- basis are scaled by the factor 1/3 whereas those of the B-basis are scaled by 2/3. Dunlap remarked that it is sufficient to scale the exponents of the s-functions and we have followed that recommendation but have not observed large differences to scaling all exponents. 

The determination of the fitting coefficients {a} and {b} leads to a set of nonlinear equations that can, for example, be solved by a Newton-Raphson procedure. They can be more efficiently also calculated by numerical integration, but that defeats the purpose of the methodology. The equations to be satisfied are: 

<!-- Start of picture text -->
∂E<br>∂a σ K =  CX �� µν Pµν σ ( µνAK )  − � LM a σ L bσ M ( AKALBM ) � (3.30)<br><!-- End of picture text -->

<!-- Start of picture text -->
∂E<br>∂b σ M = 1 2 CX � − � KL a σ K aσ L ( AKALBM ) + � N b σ N ( BM BN ) � (3.31)<br><!-- End of picture text -->

Where ( _AKALBM_ ) are 3-center overlap integrals, _µ, ν_ are basis functions and _P_<sup>_σ_</sup> is the density matrix for spin _σ_ = _α, β_ . One can bring that into the form: 

<!-- Start of picture text -->
� H ( a ) AB S − 1 H ( a ) AB + � a  =  P X (3.32)<br><!-- End of picture text -->

With 

<!-- Start of picture text -->
PK X ; σ = � Pµν σ ( µνAL ) (3.33)<br>µν<br><!-- End of picture text -->

<!-- Start of picture text -->
SMN = ( BM BN ) (3.34)<br><!-- End of picture text -->

<!-- Start of picture text -->
HKM AB ; σ = � a σ L ( AKALBM ) (3.35)<br>L<br><!-- End of picture text -->

Which needs to be solved for _a_ . We then obtain _b_ from 

<!-- Start of picture text -->
b  = S − 1 H ( a ) AB + a (3.36)<br><!-- End of picture text -->

This is essentially the procedure followed in the ORCA implementation. Optimized code has been written for the three center overlap integrals. 

The implementation in ORCA covers closed and spin-unrestricted energies, analytic geometry gradients, response properties and excitation energies as well as numerical Hessians. The efficiency of the implementation is such that energies are slower than with numeric integration while all other steps are executed faster. 

One unique opportunity that ADFT offers is to scale the exchange for each atom in the molecule differently. This seems warranted, because X-Alpha studies on atoms revealed that optimal _α_ values change between atoms. Some contemplation shows that this can be achieved by scaling the density matrix for the exchange calculation as follows: 

<!-- Start of picture text -->
Pµ σ AνB → P σ µAνB � 23 αA �3/8 � 23 αB �3/8 (3.37)<br><!-- End of picture text -->

Alpha-values can be chosen in a variety of ways other than assigning a global value of 0.7. For example, the alpha values can be fitted to reproduce atomic Hartree-Fock energies or atomic coupled-cluster energies. They could also be optimized to reproduce molecular energetics. 

### **Relevant Papers:** 

1. Werpetinski, Katrina S.; Cook, Michael. Grid-free density-functional technique with analytical energy gradients. _Phys. Rev. A_ , **1995** , 52, R3397–R3400. DOI: 10.1103/PhysRevA.52.R3397. 

2. Werpetinski, Katrina S.; Cook, Michael. A new grid-free density-functional technique: Application to the torsional energy surfaces of ethane, hydrazine, and hydrogen peroxide. _J. Chem. Phys._ , **1997** , 106 (17), 7124– 7138. DOI: 10.1063/1.473734. 

3. Zope, Rajendra R.; Dunlap, Brett I. Slater’s Exchange Parameters α for Analytic and Variational Xα Calculations. _J. Chem. Theory Comput._ , **2005** , 1 (6), 1193–1200. PMID: 26631663. DOI: 10.1021/ct050166w. 

- Neese, F. 2026, in preparation 

## **3.8.1 Basic Usage** 

ADFT can be requested via the !ADFT simple input keyword. Further options can be set within the %method block. All relevant keywords are documented in Table 3.38 and Table 3.39. 

! ADFT def2-SVP def2/J XFit/3 %method ADFTNRTol 1e-9 # tol. for NR equation solution (def=1e-9) ADFTNRMaxIter 6 # max no of NR iterations (def=15) ADFTLmaxAuxJ 5 # max L allowed in the AUXJ basis (def=3) ADFTLmaxAuxX 5 # max L allowed in the AUXX basis (def=2) ADFTXAlpha [36] 0.71337 # array with alpha values for each element end 

### ℹ **Note** 

- ADFT is really limited to the HFS/X-Alpha method. It makes no sense to input the name of any other functional. It will be ignored. This is due to the way the exchange is fitted which is very specific to this particular functional and the whole theory would be completely different for other functionals. 

- The implementation is experimental. It is motivated by the intellectual beauty of the construction and the fact that in early computational chemistry, users got a lot of mileage out of the method. Hence, this is a “back to the roots” kind of movement with the idea to perhaps take grid free DFT to new places in the future. 

## **3.8.2 Keywords** 

Table 3.38: Simple input keywords for ADFT. 

|Keyword|Description|
|---|---|
|ADFT|Activates the ADFT approximation with default parameters|
|ADFT(XAlpha)|Activates ADFT with the X_α_model|
|ADFT(HF)|Activates ADFT with parameters optimized for Hartree–Fock (default parameterization for ele-<br>ments H–Kr)|
|ADFT(CC)|Activates ADFT with parameters optimized for coupled-cluster calculations (default parameteri-<br>zation for elements H–Zn)<br>i|
|XFit/1|SelectsXFit/1fitting basis<br>i|
|XFit/2|SelectsXFit/2fitting basis|
|XFit/3|SelectsXFit/3fitting basis (recommended)<br>i|
|XFit/4|SelectsXFit/4fittingbasis (recommended)|

Table 3.39: %method block input keywords and options for ADFT. 

|Keyword|Option|Description|
|---|---|---|
|ADFTNRTol|<real>|Convergence tolerance for the Newton–Raphson equation solution<br>(default: 1e-9)|
|ADFTNRMaxIter|<int>|Maximum number of Newton–Raphson iterations (default: 15)|
|ADFTLmaxAuxJ|<int>|Maximum angular momentum allowed in the AUXJ basis (default:|
|||3)|
|ADFTLmaxAuxX|<int>|Maximum angular momentum allowed in the AUXX basis (de-<br>fault: 2)<br>i|
|ADFTXAlpha|[<element>] <value>|Arraycontainingelement-specific_α_values (e.g. [36] 0.71337)|


