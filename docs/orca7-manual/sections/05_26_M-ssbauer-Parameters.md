# **5.26 Mössbauer Parameters** 

> 57Fe Mössbauer spectroscopy probes the transitions of the nucleus between the _I_ = <u>12</u><sup>ground state and the</sup><sup>_I_=</sup><sup><u>3</u></sup> 2 excited state at 14.4 keV above the ground state. The important features of the Mössbauer spectrum are the isomer shift ( _δ_ ) and the quadrupole splitting (∆ _E_ Q). An idealized spectrum is shown in Fig. 5.64. 

Fig. 5.64: An idealized Mössbauer spectrum showing both the isomer shift, _δ_ , and the quadrupole splitting, ∆ _E_ Q. 

## **5.26.1 Isomer Shift** 

The isomer shift measures the shift in the energy of the _γ_ -ray absorption relative to a standard, usually Fe foil. The isomer shift is sensitive to the electron density at the nucleus, and indirectly probes changes in the bonding of the valence orbitals due to variations in covalency and 3d shielding. Thus, it can be used to probe oxidation and spin states, and the coordination environment of the iron. 

Both the isomer shift and quadrupole splitting can be successfully predicted using DFT methods. The isomer shift is directly related to the s electron density at the nucleus and can be calculated using the formula 

<!-- Start of picture text -->
δ =  α ( ρ 0  − C ) +  β (5.180)<br><!-- End of picture text -->

where _α_ is a constant that depends on the change in the distribution of the nuclear charge upon absorption, and _ρ_ 0 is the electron density at the nucleus [799]. The constants _α_ and _β_ are usually determined via linear regression analysis of the experimental isomer shifts versus the theoretically calculated electron density for a series of iron compounds with various oxidation and spin states. Since the electron density depends on the functional and basis set employed, fitting must be carried out for each combination used. A compilation of calibration constants ( _α_ , _β_ and _C_ ) for various methods was assembled.[800] Usually an accuracy of better than 0.10 mm s<sup>_−_1</sup> can be achieved for DFT with reasonably sized basis sets. 

## **5.26.2 Quadrupole splitting** 

The quadrupole splitting arises from the interaction of the nuclear quadrupole moment of the excited state with the electric field gradient at the nucleus. The former is related to the non-spherical charge distribution in the excited state. As such it is extremely sensitive to the coordination environment and the geometry of the complex. 

The quadrupole splitting is proportional to the largest component of the **electric field gradient** (EFG) tensor at the 

nucleus and can be calculated using the formula: 

<!-- Start of picture text -->
2<br>∆ E Q = 1 1 + η 2 (5.181)<br>2 eQVzz � 3 � 1<br><!-- End of picture text -->

where _e_ is the electrical charge of an electron and _Q_ is the nuclear quadrupole moment of Fe (approximately 0.16 barns). _Vxx_ , _Vyy_ and _Vzz_ are the electric field gradient tensors and _η_ , defined as 

<!-- Start of picture text -->
Vxx − Vyy<br>η = (5.182)<br>���� Vzz ����<br><!-- End of picture text -->

is the asymmetry parameter in a coordinate system chosen such that _|Vzz| ≥|Vyy| ≥|Vxx|_ . 

The electric field gradient tensor is closely related to the dipole contribution to the hyperfine coupling. The main differences are that the electron instead of the spin density enters its calculation and that it contains a nuclear contribution due to the surrounding nuclei. It is calculated from 

<!-- Start of picture text -->
Vµν  ( N ) =  − � Pkl � ϕk �� rN− 5 �3 ⃗rNµ⃗rNν − δµνrN 2 ��� ϕl �<br>kl<br>(5.183)<br>+ � ZA⃗RAN − 5 3 ⃗RANµ⃗RANν − δµνRAN 2<br>� �<br>A̸ = N<br><!-- End of picture text -->

with _ZA_ as the nuclear charge of nucleus _A_ and _⃗RAN_ as a vector of magnitude _RAN_ that points from nucleus _A_ to nucleus _N_ . **P** is the first order density matrix. 

## **5.26.3 Basic usage** 

An example of how to calculate the electron density and quadrupole splitting of an iron center is as follows: 

%eprnmr nuclei = all Fe {fgrad, rho} end 

If a basis set with tight functions such as the CP(PPP) is employed, one might have to increase the radial integration accuracy for the iron atom. From ORCA 5.0, this is considered during grid construction and the defaults should work very well. However for very problematic cases it can be increased by controlling the SPECIALGRIDINTACC flag under %METHOD (see Sec. _Radial Grid_ for details). 

The output file should contain the following lines, where you obtain the calculated quadrupole splitting directly and the RHO(0) value (the electron density at the iron nucleus). To obtain the isomer shift one has to insert the RHO(0) value into the appropriate linear equation (Eq. (5.180)). 

Moessbauer quadrupole splitting parameter (proper coordinate system) e**2qQ = -0.406 MHz = -0.035 mm/s eta = 0.871 Delta-EQ=(1/2{e**2qQ}*sqrt(1+1/3*eta**2) = -0.227 MHz = -0.020 mm/s RHO(0)= 11581.352209571 a.u.**-3 # the electron density at the Fe nucleus. 

### ℹ **Note** 

- Following the same procedure, Mössbauer parameters can be computed with the CASSCF wavefunction. In case of a state-averaged CASSCF calculation, the averaged density is used in the subsequent Mössbauer calculation. 

## **5.26.4 Keywords** 

All properties tied to a given nucleus in the molecule (NMR shielding, hyperfine coupling, quadrupolar coupling) share a common input syntax. This syntax consists of a selection (the nuclei for which you want to do something) and a list of actions you want the program to take for these nuclei inside curly brackets. A complete list of possible keywords for the eprnmr module can be found in _EPRNMR - keywords for magnetic properties_ . It’s best explained on an example. The following 

%eprnmr nuclei = all O { aiso, adip, fgrad, shift, ist=17 } end 

would select all oxygen atoms in the molecule, pick the<sup>17</sup> _O_ isotope, and request isotropic + spin-dipolar hyperfine couplings, the electric field gradient, and NMR shielding to be calculated for them. 

### ⚠ **Warning** 

All nuclei specified on one line will be assigned with the same isotopic mass (and other parameters)! 

Table 5.27: %eprnmr block input keywords relevant for Mössbauer calculations 

|Keyword|Selection|What to do|Description|
|---|---|---|---|
|nuclei|all <type>||Selects all nuclei of ele-<br>ment<type>|
||i1,i2,i3...||Selects atomsi1,i2,<br>i3… (starts at 1!)|
|||{ rho }|Calculates density at nu-<br>cleus for selection|
|||{ fgrad }|Calculates EFG for se-<br>lection|
|||{ ist=<N> }|Selects isotope<N>for<br>selection|
|||{ QQQ=<N> }|Sets quadrupole moment<br>to<N>for selection|
|||{ III=<N> }|Sets nuclear spin to<N><br>for selection|
|||{ fgrad, rho, ist=57 }|Example requesting mul-<br>tiple actions for selection|


