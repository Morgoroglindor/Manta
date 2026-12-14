# **3.9 Resolution of the Identity-Random Phase Approximation (RIRPA)** 

The random phase approximation (RPA) is a method for describing electron correlation within the AdiabaticConnection Fluctuation-Dissipation (ACFD) framework [368, 369, 370]. It expresses the correlation energy in terms of the frequency-dependent density response of the electronic system. The post-self-consistent-field (post-SCF) version of RPA, typically based on a Kohn-Sham DFT reference, is computationally more demanding than standard DFT but offers an attractive, non-empirical description of electron correlation. Its strengths include the description of long-range dispersion interactions and collective electronic response. The seminal work that established RPA in a quantum chemical context is due to Furche [371, 372] and is based on the foundational work of Langreth and Perdew [368]. 

The resolution of the identity ( _RI_ , or density fitting, DF) approximation reduces the scaling of RPA to _O_ � _N_<sup>4�</sup> by approximating the electron-repulsion integrals. In ORCA, the RI-RPA energy implementation closely follows the work of Görling and co-workers [373], whose contributions and assistance with the implementation are gratefully acknowledged. In addition, _σ_ -functional corrections [373] to the RPA correlation energy can substantially improve the accuracy while retaining the computational scaling of the underlying RI-RPA method. These corrections have demonstrated promising performance in chemical accuracy across different benchmarking datasets e.g. 1kcal/mol chemical accuracy in reaction and transition state energies [373]. 

ORCA provides relaxed densities and analytical nuclear gradients for regular RI-RPA and for RI-RPA with _σ_ - functional corrections. The implementation of analytical gradients for regular RI-RPA follows the work of Burow and co-workers [374], while the gradients for the _σ_ -functional-corrected method follow the approach of Neiss and co-workers [375]. In addition, RI-RPA and _σ_ -functional-corrected RI-RPA energies and first-order molecular properties are available with solvent effects described using the conductor-like polarizable continuum model _(CPCM)_ and the solvation model based on density _(SMD)_ . 

## **3.9.1 Theory** 

The regular RI-RPA correlation energy � _ERI_<sup>_C_</sup> _−RP A_ � is calculated using a set of reference orbitals and orbitals energies. In practice, PBE orbitals and energies are recommended but not limited to this reference. The calculation proceeds by a numerical integration over frequencies: 

<!-- Start of picture text -->
ERI C −RP A ≈ 2 1 π � wg � hK  ( ωg ) (3.38)<br>g K<br><!-- End of picture text -->

<!-- Start of picture text -->
hK ( ω ) = log (1 +  σK ( ω ))  − σK ( ω ) (3.39)<br><!-- End of picture text -->

where _σK_ are the eigenvalues of the RPA response matrix _Q_ ( _ω_ ) expressed in an auxiliary fitting basis (an auxiliary basis of the /C type). 

<!-- Start of picture text -->
{α,β}<br>QKL ( ω ) = 2 � � � XaK i,η · λia ( ω )  · X aL i,η (3.40)<br>η i a<br><!-- End of picture text -->

with 

<!-- Start of picture text -->
XaK i,η = ( iaη|K ) (3.41)<br><!-- End of picture text -->

and, 

<!-- Start of picture text -->
( ϵaη − ϵiη )<br>λiaη = (3.42)<br>( ϵaη − ϵiη ) 2 +  ω 2<br><!-- End of picture text -->

Here _ϵi, ϵa_ are occupied and virtual orbital energies from the SCF calculation, ( _iaη|K_ ) is an orthonormalized threeindex electron repulsion integral in the MO basis for _η_ spin. 

The _σ_ -functional corrections to energies are added using the reported [373, 376, 377] optimized functional _H_<sup>_σf_</sup> : 

<!-- Start of picture text -->
ERI C −RP A + σ ≈ 2 1 π � wg � hK  ( ωg )  − H σf [ σK  ( ωg )] (3.43)<br>g K<br><!-- End of picture text -->

The numerical integration is carried out using two schemes: 

**A** . Gauss-Legendre quadrature using the weights and frequencies given by [373]: 

<!-- Start of picture text -->
5<br>wg =  wg 0 (3.44)<br>(1  − ωg 0) 2<br><!-- End of picture text -->

<!-- Start of picture text -->
ωg = 5 (3.45)<br>2 � 1 +1  − ωωgg 00 �<br><!-- End of picture text -->

where _wg_ 0 and _ωg_ 0 are the Gauss-Legendre weights and roots mapped on the interval -1 to 1, and, 

**B** . Minimax grid [378, 379] which is a specialized grid optimized for the RI-RPA correlation energy type of integrand (Eq. (3.42)) requiring only 10-20 grid points to get energy convergence. 

The Gauss-Legendre grid needs a higher number of points to reach convergence. By default, the more efficient Minimax grid with 15 grid points is employed for regular RI-RPA calculation. For the RI-RPA+ _σ_ calculations, a default of 50 Gauss-Legendre grid points are set since Minimax grids are not optimized for it. 

## **3.9.2 Basic Usage** 

### **Regular RI-RPA** 

The inclusion of RI-RPA correlation in ORCA calculation can be either invoked via the !RPAC simple input keyword (with a preceding reference DFT or HF calculation) 

! PBE RPAC def2-SVP def2/J def2-SVP/C 

_# we need a /C basis for RI-RPA and the /J basis for PBE_ 

%method RPACNPoints 50 # Number of numerical integration points 

# (default=15 Minimax grid points for regular RI-RPA and 50 Gauss-Legendre␣ _�→_ points for RI-RPA-Sigma) end 

or, via the %method block 

! PBE def2-SVP def2/J def2-SVP/C %method DFTRPAC true # Regular RI-RPA end 

Since, the _O_ ( _N_<sup>4</sup> ) scaling RI-RPA is achieved by employing Resolution of the identity/density fitting approach, an auxillary basis /C is imperative in the ORCA input for an RI-RPA calculation. 

### **RI-RPA with** _σ_ **-functional Correction** 

To add _σ_ -functional correction, RPA_Sigma has to be invoked in the %method block: 

! PBE def2-SVP def2/J def2-SVP/C 

%method DFTRPAC RPA_Sigma # Sigma functional correction to RI-RPA end 

The default optimized _σ_ -functional parameter datasets [376, 377] for the choice of Kohn-Sham DFT reference are "PBE_S1", "PBE0_S1", "TPSS_W1", "B3LYP_W1" for PBE, PBE0, TPSS and B3LYP respectively. Use of nondefault datasets can be specified in the method section with Sigma_DataSet keyword: 

! PBE def2-SVP def2/J def2-SVP/C 

%method DFTRPAC RPA_Sigma # Sigma functional correction to RI-RPA Sigma_DataSet "PBE_S2" # Choosing PBE_S2 optimized parameters instead of the default end 

### **Analytical Gradient and Solvent Models** 

The analytical nuclear gradient can be calculated by the !EnGrad keyword as used in a typical ORCA calculation. Solvent effects through CPCM can be added using the keyword: 

! PBE RPAC def2-SVP def2/J def2-SVP/C ! engrad ! CPCM(water) # Water as solvent, also same for SMD 

### ℹ **Note** 

- The method requires an integral transformation with scaling _O_ � _N_<sup>4�</sup> and on the order of 50 diagonalizations (for RPA_Sigma) of the response matrix which is of the dimension of RI basis (NAuxC). This can become expensive for large molecules. 

- For regular RI-RPA, Minimax grid is employed with 15 (default) integration points upto a maximum RPACNPoints of 30, beyond that the Gauss-Legendre quadrature takes over. 

## **3.9.3 Keywords** 

Table 3.40: Simple input keywords for the RI-RPA method. 

|Keyword|Description|
|---|---|
|RPAC|Activate the randomphase approximation correlation energy|

Table 3.41: %method block input keywords for the RI-RPA method. 

|Keyword|Option|Description|
|---|---|---|
|DFTRPAC|true/RPA_Default|Activate regular RI-RPA correlation|
||RPA_Sigma|Activate RI-RPA correlation with_σ_-functional correction|
|RPACNPoints|15|Number of numerical integration points for the RI-RPA fre-<br>quency quadrature (default =15(Minimax) for regular RI-RPA,<br>50(Gauss-Legendre) for RI-RPA+_σ_.)|
|Density|0/1/2|Density to be produced (default = 0for energy calculations (SCF<br>density),1for SCF + Unrelaxed and2for total RI-RPA densities)|
|Sigma_DataSet|"PBE_S1" "PBE_S2"<br>"PBE_W1" "PBE_P1"|Choice of_σ_-functional parameter datasets (S1, S2, W1 and P1)<br>for PBE (default ="PBE_S1").|
||"PBE0_S1" "PBE0_S2"<br>"PBE0_W1" "PBE0_W2"<br>"PBE0_W3"|(S1, S2, W1, W2 and W3) for PBE0 (default ="PBE0_S1").|
||"TPSS_W1"|(W1) for TPSS.|
||"B3LYP_W1"|(W1) for B3LYP.|


