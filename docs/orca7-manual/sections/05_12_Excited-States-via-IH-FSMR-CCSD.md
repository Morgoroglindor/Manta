# **5.12 Excited States via IH-FSMR-CCSD** 

An alternative approach for decoupling the singles excitation space from the space of double and higher excitations is to use the so-called Fock space multireference coupled cluster (FSMRCC) method. The method is similar to STEOM-CCSD, but much more flexible in terms of formulation. 

FSMRCC is originally based on an effective Hamiltonian (EH). The basic idea of EH theory is to obtain some selective eigenvalues of the Hamiltonian operator from the total eigenvalue spectrum. For this purpose, the entire configuration space is divided into a model and an outer space with projection operators _PM_ and _QM_ , respectively (see Fig. 5.30). The diagonalization of the EH takes care of the non-dynamic correlation coming from the interactions between the model space configurations. On the other hand, the dynamic correlation arises due to the interactions of the model space configurations with the outer space configurations. This interaction is introduced through a universal wave operator Ω, which is parametrized such that it generates the exact wave function when acting on the model space. The valence universal wave operator Ω has the form 

<!-- Start of picture text -->
S ˜ ( p,h )<br>Ω=  e (5.90)<br><!-- End of picture text -->

where the braces indicate normal ordering of the cluster operators and _S_<sup>˜(</sup><sup>_p,h_)</sup> is defined as 

<!-- Start of picture text -->
p h<br>S ˜ ( p,h ) = � � S ˜ ( k,l ) (5.91)<br>k =0 l =0<br><!-- End of picture text -->

The cluster operator _S_<sup>˜(</sup><sup>_k,l_)</sup> is capable of destroying exactly k active particles and l active holes, in addition to creation of holes and particles. The _S_<sup>˜(</sup><sup>_p,h_)</sup> subsumes all lower sector Fock space _S_<sup>˜(</sup><sup>_k,l_)</sup> operators. The _S_<sup>˜(0</sup><sup>_,_0)</sup> is equivalent to standard single-reference coupled cluster _T_<sup>ˆ</sup> operator. The EH for the ( _p, h_ ) valence system can be defined as 

<!-- Start of picture text -->
H ˆ eff =  PM ( p,h ) Ω − 1 H ˆ Ω PM ( p,h ) (5.92)<br><!-- End of picture text -->

However, Ω<sup>_−_1</sup> may not be well defined in all cases. Therefore, the above definition for the EH is seldom used. Instead, the Block-Lindgren approach is generally used for solving the equations, which is defined by 

<!-- Start of picture text -->
PM ( p,h ) H ˆ Ω − Ωˆ Heff PM ( p,h ) = 0 (5.93)<br>� �<br>Q ( M p,h ) H ˆ Ω − Ωˆ Heff PM ( p,h ) = 0 (5.94)<br>� �<br><!-- End of picture text -->

Fig. 5.30: Division of the configuration space into model and outer space in effective Hamiltonian (EH) theory and into model, intermediate, and outer space in intermediate Hamiltonian (IH) theory. _P_ and _Q_ denote the respective projection operators. 

When the model space is not energetically well separated from the outer space, this method faces convergence problems. This is commonly termed as the intruder state problem. In the intermediate Hamiltonian (IH) formulation, configuration space is divided into three subspaces, namely, the main (M), intermediate (I), and outer (O) spaces (see Fig. 5.30) with projection operators _PM_ , _PI_ and _QO_ , respectively. The intermediate space acts as a buffer between the model and the outer space. Upon diagonalization of the IH, a subset of the eigenvalues corresponds to the main space obtained through EH theory. The IH for the singly excited-state sector (1 _,_ 1) is defined as 

<!-- Start of picture text -->
HI (1 , 1) =  PO (1 , 1) HP ¯ O (1 , 1) +  PO (1 , 1) HY ¯ (1 , 1) PM (1 , 1) (5.95)<br><!-- End of picture text -->

where 

<!-- Start of picture text -->
Y (1 , 1) =  Q (1 O , 1) S 2 (0 , 1) +  S 2 (1 , 0) +  S 2 (0 , 1) S 1 (1 , 0) +  S 2 (1 , 0) S 1 (0 , 1) +  S 2 (1 , 0) S 2 (0 , 1) PM (1 , 1) (5.96)<br>� �<br><!-- End of picture text -->

The _S_<sup>(1</sup><sup>_,_0)</sup> and _S_<sup>(0</sup><sup>_,_1)</sup> are extracted from converged EOMIP-CCSD and EOMEA-CCSD calculations, respectively, by invoking intermediate normalization on the suitably chosen eigenvectors corresponding to active holes and active particles. The total procedure can be described as follows: 

- solve the ground state coupled cluster equations 

- construct _H_<sup>ˆ¯</sup> = _e_<sup>_−T_ˆ</sup> _He_<sup>ˆ</sup><sup>_T_ˆ</sup> 

- solve the EOMIP and EOMEA equations 

- extract the _S_<sup>ˆ</sup> amplitudes 

- construct the second similarity transformed Hamiltonian as _HI_<sup>(1</sup><sup>_,_1)</sup> 

   - _I_ 

- diagonalize the _HI_<sup>(1</sup><sup>_,_1)</sup> in CIS space 

The automatic active space selection scheme and all the speed-up options which are available for STEOM-CCSD, including bt-PNO and COSX, are also available for IH-FSMR-CCSD. All the keywords controlling the IH-FSMRCCSD are similar to STEOM-CCSD as described in _Excited States via STEOM-CCSD_ . 

ℹ **Note** 

No UHF variant of IH-FSMR-CCSD is currently available. 

## **5.12.1 Basic Usage** 

The IH-FSMR-CCSD method can be invoked via the !IH-FSMR-CCSD simple input keyword. 

!IH-FSMR-CCSD 

Other options can be accessed via the %mdci block. 

!IH-FSMR-CCSD %mdci NRoots 8 DTol 1e-10 end 

## **5.12.2 Properties** 

The transition properties can be calculated using a simple CIS-like formulation, employing the converged IH-FSMRCC eigenvectors. The transition moments are computed by default in an IH-FSMR-CCSD calculation. 

## **5.12.3 Solvation Correction** 

Solvent effects can be approximated by a simple perturbative correction to the IH-FSMR-CCSD via 

<!-- Start of picture text -->
ωk =  ωk 0 + 1 V ¯ ∆ Q ¯ ∆ (5.97)<br>2<br><!-- End of picture text -->

where 

<!-- Start of picture text -->
ωk 0 = L ˆ KHI (1 , 1) R ˆ K (5.98)<br><!-- End of picture text -->

The CPCM correction directly enters _HI_<sup>(1</sup><sup>_,_1)</sup> through the modified Hartree–Fock orbitals. In the non-equilibrium regime, one can simply write the perturbative correction as 

<!-- Start of picture text -->
ωk neq =  ωk 0 ,neq + 1 2 V ¯ ( P ∆ neq ) Q ¯ ( P neq ∆ ) (5.99)<br><!-- End of picture text -->

where 

<!-- Start of picture text -->
P ∆ neq =  LkRk (5.100)<br><!-- End of picture text -->

A typical input file looks like 

! IH-FSMR-CCSD aug-cc-pVDZ CPCM(water) 

%mdci NRoots 8 DoSolv true DTol 1e-10 end *xyz 0 1 

O 0.0000 0.0000 0.1173 H 0.0000 0.7572 -0.4692 H 0.0000 -0.7572 -0.4692 * 

For the above input, the following output is obtained: 

--------------------------------CALCULATED SOLVENT SHIFTS CPCM MODEL --------------------------------Contributions of the 'fast' term to the solvent shift 

|State Shift(Eh) Shift(eV) <br>--------------------------|Shift(cm**-1) <br>--------------|Shift(nm) E_FSMRCC(eV)<br>------------------------|E_FSMRCC+SHIFT(eV)<br>---------------|
|---|---|---|---|
|0: -0.0058000 -0.158|-1273.0|3.3<br>7.814|7.656|
|1: -0.0133523 -0.363|-2930.5|5.0<br>9.650|9.287|
|2: -0.0053622 -0.146|-1176.9|1.8<br>10.144|9.998|
|3: -0.0078092 -0.212|-1713.9|2.2<br>10.958|10.746|
|4: -0.0040294 -0.110|-884.4|1.0<br>11.534|11.424|
|5: -0.0137147 -0.373|-3010.0|3.3<br>12.003|11.630|
|6: -0.0093172 -0.254|-2044.9|2.2<br>12.131|11.878|
|7: -0.0077514 -0.211|-1701.2|1.7<br>12.562|12.352|

The perturbative correction only changes the transition energies and neither the wave function nor the transition moments. 

## **5.12.4 Keywords** 

Table 5.17: Simple input keyword for the IH-FSMR-CCSD method. 

|Keyword|Description|
|---|---|
|IH-FSMR-CCSD|Request an IH-FSMR-CCSD excited-state calculation.|
|CPCM(<solvent>)|ApplyCPCM solvation. Requires settingDoSolv truein the%mdciblock.|

Table 5.18: %mdci block input keywords for the IH-FSMR-CCSD method. 

|Keyword|Options|Description|
|---|---|---|
|NRoots|8|Request eight excited-state roots.|
|DoSolv|true|Enable the perturbative solvation correction.|
|DTol|1e-10|Set the tolerance used in the example calculation.|


