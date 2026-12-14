# **5.32 Simulation of (Magnetic) Circular Dichroism and Absorption Spectra** 

## **5.32.1 General description of the program** 

ORCA can now simulate optical spectra that include spin-orbit coupling contributions at all levels of theory by using a common implementation. [835] 

Following the energy-loss approach, the absorption cross section for a transition between states _P_<sup>˜</sup> and _Q_<sup>˜</sup> can be expressed as: 

<!-- Start of picture text -->
4 π 2<br>σ  ˜ P Q ˜ = P Q ˜ | 2 ,<br>c ( E  ˜ Q − E  ˜ P ) |T  ˜<br><!-- End of picture text -->

where c is the speed of light; _E_ ˜ _P_<sup>and</sup><sup>_E_˜</sup> _Q_<sup>are the energy of the states</sup><sup>_P_˜and</sup><sup>_Q_˜, respectively;</sup><sup>_T_˜</sup> _P Q_<sup>˜is the transition</sup> moment between states _P_<sup>˜</sup> and _Q_<sup>˜</sup> and it can be computed with different expressions based on the applied approximation. 

Under a dipolar approximation to the light-matter interaction, the transition moment takes the form: 

<!-- Start of picture text -->
N<br>T  ˜ P Q ˜ = � ⟨P ˜ | E ·  ˆ p i |Q ˜ ⟩,<br>i =1<br><!-- End of picture text -->

where the sum runs over all electrons _i_ ; ˆ **p** _i_ is the linear momentum operator; and _E_ is the polarization vector of the incident light. 

In order to take into account all the electric and magnetic mechanisms in the transition, it is necessary to use the full field-matter interaction operator (FFMIO). For transition moment, it leads to the equation (5.210). 

<!-- Start of picture text -->
N<br>T  ˜ P Q ˜ = m e e � ⟨P ˜ | E · � e i k · ˆ r i p ˆ i � |Q ˜ ⟩ (5.210)<br>i =1<br><!-- End of picture text -->

where _r_ ˆ _i_ is the position operator of i-th electron and **k** is the wave vector that points in the direction of the light propagation whose magnitude is related to the wavelength by _λ_ = 2 _π_ / _|_ **k** _|_ . 

For free-rotating molecules, it is necessary to consider all possible orientations of the molecule with respect to the direction of the incident light. In some cases, such as the absorption of linear-polarized light under a dipolar approximation, the effect of the orientation can be averaged analytically. However, numerical integration over some selected molecular orientations, labeled as _o_ in equation (5.211), is generally necessary. 

<!-- Start of picture text -->
4 π 2<br>< σ  ˜ P Q ˜ > = � wo P Q ˜ ( o ) | 2 (5.211)<br>o c ( E  ˜ Q ( o )  − E  ˜ P ( o )) |T  ˜<br><!-- End of picture text -->

where _wo_ is the weight of the orientation in the quadrature. 

The implementation has been designed to compute the absorption of circularly-polarized light on systems under the effect of an additional external magnetic field, B, which modifies the states _P_<sup>˜</sup> and _Q_<sup>˜</sup> for each orientation _o_ through a Zeeman perturbation. The computed results are presented as the difference in the absorption of the left (-) and right (+) circularly-polarized light (∆f _osc_ ) and as the sum of the oscillator strength (f _osc_ ), which corresponds to the linearly-polarized light absorption. The molecular orientations are constructed by using rotation matrices with three Euler angles: _χ_ , _θ_ , and _ϕ_ . Herein, _χ_ (the rotation angle on a plane perpendicular to the direction of external magnetic field/incident light) is integrated analytically whereas _θ_ and _ϕ_ are taken on a grid. 

Finally, the states _P_<sup>˜</sup> and _Q_<sup>˜</sup> are obtained from QDPT by expanding the states over non-relativistic eigenstates of _H_<sup>ˆ</sup> 0 ( _{I, J}_ ) and the coefficients of the expansion ( _dIQ_ ˜<sup>) are obtained from the diagonalization of the complex matrix,</sup> which contains _H_<sup>ˆ</sup> 0 as well as the SOC and Zeeman contributions (and SSC, if it is implemented in the selected electronic structure theory) expressed in _{I, J}_ . 

<!-- Start of picture text -->
⟨ Ψ I SM | H ˆ 0 + H ˆ SOC + H ˆ Zeeman | Ψ S J ′M ′ ⟩ =  δIJ δSS′ δMM ′ EI S +  ⟨ Ψ I SM | H ˆ SOC + H ˆ Zeeman | Ψ S J ′M ′ ⟩ (5.212)<br><!-- End of picture text -->

## **5.32.2 Running and analyzing MCD calculations in TDDFT module** 

A minimum input to compute the Magnetic Circular Dichroism (MCD) requires setting the keyword DoMCD to true and to include an intensity for the external magnetic field B (in Gauss). An example input for the TD-DFT module is as follows: 

! B3LYP def2-QZVPP %tddft TDA False NRoots 10 DoSOC True DoMCD True B 50000.0 end *xyz 0 1 O 0.24287127056830 0.00033994295362 0.29479344369591 C 0.13113617562040 0.00013705972874 1.65093880501262 C 1.35780003491446 -0.00017874911331 2.22574232397512 C 2.30247996517358 -0.00017814489451 1.14947275232337 C 1.57300244613625 0.00013652073221 0.00793218434497 H -0.86951534119903 0.00025858475406 2.04160438459058 H 1.56899490845286 -0.00038874637444 3.28047030533440 H 3.37570289422870 -0.00038632501973 1.22171814100713 H 1.83015664610447 0.00025985723335 -1.03506234028415 * 

In the output file of this job, the estimated oscillator strengths (f _osc_ ) and the difference between left and right circularly polarized light absorption (∆f _osc_ ) are provided: 

-----------------------------------------------------------------------------MCD Transitions via transition electric dipole moments B = 50000.00 Gauss T = 300.000 K ------------------------------------------------------------------------------ 

|||||(continued from previous page)|
|---|---|---|---|---|
||dfosc|fosc|dfosc/fosc||
|0 -> 1|-0.0000000000|0.0000000003|-0.0663180503||
|0 -> 2|0.0000000000|0.0000000005|0.0000209714||
|0 -> 3|0.0000000000|0.0000000003|0.0661609417||
|0 -> 4|-0.0000000001|0.0000000004|-0.2991916107||
|0 -> 5|-0.0000000000|0.0000000006|-0.0009270335||
|0 -> 6|0.0000000001|0.0000000004|0.2984154405||
|0 -> 7|0.0000000003|0.0000000008|0.3721777693||
|0 -> 8|-0.0000000000|0.0000000009|-0.0002960328||
|0 -> 9|-0.0000000003|0.0000000008|-0.3689867758||
|0 ->10|-0.0000050986|0.1741092913|-0.0000292840||

These results may not be accurate when the energetic order of the states changes with respect to the relative orientation between the molecule and the external magnetic field. To obtain accurate results, it is necessary to perform a postprocessing step for all orientations using the orca_mapspc program, which saves the results in a file that has the .cis-el.dipole-length.1.mcd extension: 

orca_mapspc fur-mcd.cis-el.exact.1.mcd MCD -x050000 -x155000 -n10000 -w2000 

In this example, we generate the spectrum (M<sup>_−_1</sup> ) between 50000 and 55000 cm<sup>_−_1</sup> (-x050000 -x155000), using 10000 points (-n10000) and including a broadened normalized Gaussian function with a full width at half maximum of 2000cm<sup>_−_1</sup> (-w2000). 

Multiple MCD calculations can be performed in one run by setting multiple values for B. Transition moments can be also obtained through ED velocity formulation and FFMIO operator by setting the keywords DoDipoleVelocity and DoFullSemiClassical to true, respectively: 

! B3LYP def2-QZVPP %tddft TDA False NRoots 10 DoSOC True DoMCD True DoDipoleVelocity True DoFullSemiClassical True B 50000.0, 0.0 end 

The results are printed separately in the output file for each setting: 

<!-- Start of picture text -->
------------------------------------------------------------------------------<br>MCD Transitions via transition electric dipole moments<br>B = 50000.00 Gauss T = 300.000 K<br>------------------------------------------------------------------------------<br>dfosc fosc dfosc/fosc<br>0 -> 1 -0.0000000000 0.0000000003 -0.0663180503<br>.<br>.<br>.<br>------------------------------------------------------------------------------<br>MCD Transitions via transition velocity dipole moments<br>B = 50000.00 Gauss T = 300.000 K<br>------------------------------------------------------------------------------<br>dfosc fosc dfosc/fosc<br>0 -> 1 -0.0000000001 0.0000000013 -0.0477214281<br><!-- End of picture text -->

(continued from previous page) . . . -----------------------------------------------------------------------------MCD Transitions via full Semi-classical formulation B = 50000.00 Gauss T = 300.000 K -----------------------------------------------------------------------------dfosc fosc dfosc/fosc 0 -> 1 -0.0000000001 0.0000000016 -0.0731029604 . . . 

Post-processing results are saved in the files having the .cis-el.dipole-length.1.mcd, .cis-el. dipole-vel.1.mcd, and .cis-el.exact.1.mcd extensions. 

**NOTE:** It is worth emphasizing that the computed values of ∆f _osc_ correspond to the difference in absorption between left and right circularly polarized light for the selected transition moments. In the case of both ED approximations, ∆f _osc_ corresponds to the MCD signal. The sum of natural circular dichroism and magnetic-induced circular dichroism is obtained when the FFMIO is requested. To obtain only the MCD spectrum in an FFMIO scheme, it is necessary to subtract the natural circular dichroism by setting B to 0.0. 

## **5.32.3 Running MCD calculations in other modules** 

The MCD implementation can also be used in other modules such as STEOM-CCSD, CAS, ROCIS, and MRCI (see the input file examples given below) by using the same keywords as those described for the TDDFT module. 

%mrci DoDipoleLength true DoDipoleVelocity true DoFullSemiClassical true Soc DoSoc true DoMCD true B 50000.0 end end 

%casscf DoDipoleLength true DoDipoleVelocity true DoFullSemiClassical true rel DoSoc true DoMCD true B 50000.0 end end 

%rocis DoDipoleLength true DoDipoleVelocity true DoFullSemiClassical true rel DoSOC true DoMCD true B 50000.0 

end end %mdci DoSOC true DoMCD true DoDipoleLength true DoDipoleVelocity true B 50000.0 end 

It is important to keep in mind that the calculation of the MCD relies on the proper description of the transition moments and angular momentum for calculating the Zeeman perturbation. Therefore, the user is responsible for selecting the proper electronic structure method. 

## **5.32.4 List of related keywords** 

%selected module DoMCD false # Enables the use of the MCD module DoDipoleVelocity true # Use the electric dipolar velocity formulation # for the light-matter interaction DoFullSemiClassical false # Use the full semiclassical light-matter # interaction transition moments MCDGridType 1 # Grid for the molecular orientational average # 1 = Lebedev grid (default) # 2 = Regular grid MCDLebedev 14 # Number of points if Lebedev grid is selected # 6, 12, 14(default), 26, 50, 110, 194, 302, 434, 590, 770 NPointsPhi 10 # Number of points for phi angle if regular grid is selected NPointsTheta 10 # Number of points for theta angle if regular grid is selected B 3000.0 # Magnetic field in Gauss Temperature 300.0 # Self-explanatory. One temperature must be defined # for each B value end 

