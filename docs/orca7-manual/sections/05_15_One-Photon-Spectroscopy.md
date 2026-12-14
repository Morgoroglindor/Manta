# **5.15 One Photon Spectroscopy** 

## **5.15.1 General Description** 

Introduced in Orca 6.0, the One Photon Spectroscopy (OPS) tool takes charge of computing one-photon absorption (OPA), emission (OPE), and natural electric circular dichroism (ECD) intensities. In each case, the intensity of the 

spectrum ( _I_ ( _ω_ )) resulting from a transition between an initial state _I_ and a final state _J_ is determined by the square modulus of the transition moment _TIJ_ = _⟨_ Ψ _I |H_<sup>ˆ</sup> 1 _|_ Ψ _J ⟩_ , weighted by the populations _NI_ and _NJ_ of states _I_ and _J_ , respectively. 

<!-- Start of picture text -->
I ( ω ) =  αω − 1 � ( NI − NJ ) |⟨ Ψ I |H ˆ 1 | Ψ J ⟩| 2 δ ( EJI ±  ℏ ω ) (5.101)<br>IJ<br><!-- End of picture text -->

Where, _α_ represents a positive constant, ℏ _ω_ stands for photon energy, and the expression for _H_<sup>ˆ</sup> 1 hinges on the specific modeling of photon-matter interaction. 

## **5.15.2 Light-matter interaction approaches** 

Expressions for _H_<sup>ˆ</sup> 1 can be derived from different theoretical perspectives. For instructional purposes, a classical electrodynamic approach is adopted here. By representing light classically through a vector potential ( **A** ) and a scalar potential ( _ϕ_ = 0), the radiation can be integrated into the Hamiltonian that models the molecular system. 

<!-- Start of picture text -->
N N<br>H ˆ = � 2 m 1 e � p ˆ i − e c A ( r i, t ) �2 − 2 mgeec � B ( r i, t )  ·  ˆ si  +  V  ( r 1 , ...,  r N )<br>i =1 i =1<br><!-- End of picture text -->

By disregarding the coupling between the magnetic field of light and the spin, as well as the _|_ **A** _|_<sup>2</sup> term, and applying Fermi’s golden rule, an expression for _⟨_ Ψ _I |H_<sup>ˆ</sup> 1 _|_ Ψ _J ⟩_ under the Full-Semiclassical Light-Matter interaction can be derived. 

<!-- Start of picture text -->
N<br>e<br>TIJ F F MIO = me � ⟨I| E · � e i k · r i p ˆ i � |J⟩ (5.102)<br>i =1<br><!-- End of picture text -->

Where _TIJ_<sup>_F F MIO_</sup> is the transition moment for the **F** ull (semiclassical) **F** ield- **M** atter **I** nteraction **O** perator (FFMIO), while _k_ and _E_ denote the wave and polarization vectors describing the light, respectively. **r** _i_ and **p** _i_ represent the position and linear momentum operators for the i-th electron. 

Proceeding from eq. (5.102) and approximating the exponential term of _TIJ_<sup>_F F MIO_</sup> with a Taylor expansion yields various orders of interaction. The zeroth order ( _TIJ_<sup>[0]) results in the electric dipolar velocity formulation (</sup><sup>_EDvel_),</sup> which, upon molecular orientational averaging, yields: 

<!-- Start of picture text -->
2<br>ϵED vel ( ω ) = �( NI − NJ ) |⟨ Ψ I |p ˆ | Ψ J ⟩| 2 δ ( EJI ±  ℏ ω ) (5.103)<br>3 EJI<br>IJ<br><!-- End of picture text -->

For exact solutions of the Hamiltonian, or in theories that satisfy the Hypervirial theorem by construction, equation (5.103) can be transformed into a length formulation (5.104) ( _ED len_ ). 

<!-- Start of picture text -->
ϵED len ( ω ) = �( NI − NJ ) 2 E 3 JI |⟨ Ψ I |µ ˆ | Ψ J ⟩| 2 δ ( EJI ±  ℏ ω ) (5.104)<br>IJ<br><!-- End of picture text -->

The absorption spectrum under _ED len_ and _ED vel_ formulations can be obtained in all Orca modules utilizing OPS by setting DoDipoleLength and DoDipoleVelocity to true, respectively, in the corresponding module’s block. The results are then presented in the following tables: 

--------------------------------------------------------------------------------------------- _�→_ ------ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS --------------------------------------------------------------------------------------------- _�→_ ------Transition Energy Energy Wavelength fosc(D2) D2 DX DY ␣ _�→_ DZ (eV) (cm-1) (nm) (au**2) (au) (au) ␣ _�→_ (au) --------------------------------------------------------------------------------------------- _�→_ ------0-1Ag -> 1-1B3g 2.507275 20222.5 494.5 0.000000000 0.00000 -0.00000 0.00000 ␣ _�→_ 0.00000 (continues on next page) 

||||||||(continued fr|om previous page)|
|---|---|---|---|---|---|---|---|---|
|0-1Ag ->|2-1Au|2.726731|21992.6|454.7|0.000000000|0.00000|-0.00000|0.00000<br>-|
|_�→_0.00000|||||||||
|0-1Ag ->|3-1B2g|3.892633|31396.2|318.5|0.000000000|0.00000|0.00000|0.00000<br>-|
|_�→_0.00000|||||||||
|0-1Ag ->|4-1B3u|4.973431|40113.4|249.3|0.301976959|2.47833|1.57427|-0.00000<br>-|
|_�→_0.00025|||||||||

|-----------<br>_�→_-------<br>-----------<br>_�→_-------<br>Transi<br>_�→_<br>PZ<br>_�→_(au)<br>-----------|--------<br>--------<br>tion<br>--------|----------<br>ABSORPTI<br>----------<br>Energy<br>(eV)<br>----------|----------<br>ON SPECTRU<br>----------<br>Energy<br>(cm-1)<br>----------|---------<br>M VIA TRA<br>---------<br>Waveleng<br>(nm)<br>---------|-------------<br>NSITION VELOC<br>-------------<br>th fosc(P2)<br>-------------|----------<br>ITY DIPOLE <br>----------<br>P2<br>(au**2)<br>----------|----------<br> MOMENTS<br>----------<br>PX<br>(au)<br>----------|------------<br>------------<br>PY<br>␣<br>(au)<br>␣<br>------------|
|---|---|---|---|---|---|---|---|---|
|_�→_-------<br>0-1Ag -><br>_�→_0.00000|1-1B3g|2.507275|20222.5|494.5|0.000000000|0.00000|0.00000|0.00000<br>-|
|0-1Ag -><br>_�→_0.00000|2-1Au|2.726731|21992.6|454.7|0.000000000|0.00000|0.00000|0.00000<br>-|
|0-1Ag -><br>_�→_0.00001|3-1B2g|3.892633|31396.2|318.5|0.000000001|0.00000|-0.00000|-0.00000<br>-|
|0-1Ag -><br>_�→_0.00002|4-1B3u|4.973431|40113.4|249.3|0.292852326|0.08029|-0.28335|0.00000<br>-|

Here, transitions are denoted using spectroscopic notation, such as 1-3B3g representing 1<sup>3</sup> _B_ 3 _g_ . If symmetry is not specified in the calculation (or is unavailable in the selected method), the system defaults to _C_ 1 point group. The **fosc(D2)** and **fosc(P2)** columns indicate the computed oscillator strengths in length and velocity formulations respectively. Additionally, **D2** , **P2** , **DX** , **DY** , **DZ** , **PX** , **PY** , and **PZ** represent the square modulus of the electric transition dipole moment, square modulus of the transition linear momentum, and its Cartesian components, respectively (with the imaginary unit in the linear momentum being implicit). 

Alternatively, intensity computation directly using _TIJ_<sup>_F F MIO_</sup> is achievable in OPS through the utilization of the keyword DoFullSemiclassical set to true. In this scenario, the orientational average is computed semi-numerically due to the absence of available analytical expressions. 

|-----------<br>-----------|--------<br>--------|-----------<br>ABSORPTIO<br>-----------|---------<br>N SPECTRU<br>---------|-----------<br>M VIA FULL <br>-----------|---------------------------<br> SEMI-CLASSICAL FORMULATION<br>---------------------------|
|---|---|---|---|---|---|
|Transi<br>-----------|tion<br>--------|Energy<br>(eV)<br>-----------|Energy<br>(cm-1)<br>---------|Wavelength<br>(nm)<br>-----------|fosc(FFMIO)<br>---------------------------|
|0-1Ag ->|1-1B3g|2.507275|20222.5|494.5|0.00000049901134|
|0-1Ag ->|2-1Au|2.726731|21992.6|454.7|0.00000000000260|
|0-1Ag ->|3-1B2g|3.892633|31396.2|318.5|0.00000116403914|
|0-1Ag ->|4-1B3u|4.973431|40113.4|249.3|0.29285049449335|

Contributions to the intensity can also be decomposed beyond the dipole approximation; however, origin dependence must be treated carefully and typically requires expert-level understanding of the theory. The first-order term ( _TIJ_<sup>[1]) in</sup> the Taylor expansion of _TIJ_<sup>_F F MIO_</sup> gives rise to the electric quadrupole velocity formulation and the magnetic dipole contributions. 

<!-- Start of picture text -->
ie<br>⟨ Ψ I | ( TEQvel ) αβ| Ψ J ⟩ = kαϵβ⟨ Ψ I |rαpβ +  pαrβ| Ψ J ⟩ (5.105)<br>2 me<br><!-- End of picture text -->

<!-- Start of picture text -->
ie<br>⟨ Ψ I |TMD| Ψ J ⟩ = ⟨ Ψ I | ( k × ϵ )( r × p ) | Ψ J ⟩ (5.106)<br>2 me<br><!-- End of picture text -->

Under the same conditions applied to the electric dipole transition moment, the quadrupole contribution can be 

reformulated in terms of a length representation. 

<!-- Start of picture text -->
⟨ Ψ I | ( TEQlen ) αβ| Ψ J ⟩ = eEJI � kαϵβ⟨ Ψ I |rαrβ| Ψ J ⟩ (5.107)<br>2 me<br>i<br><!-- End of picture text -->

By squaring the modulus of ( _TIJ_<sup>[0]+</sup><sup>_T_[1]</sup> _IJ_<sup>), six terms emerge in the oscillation strength:the dipole square contribution</sup> as listed previously in the dipole-approximation tables, a magnetic dipole square, an electric quadrupole square, and three cross-product terms: electric dipole-electric quadrupole, electric dipole-magnetic dipole, and magnetic dipoleelectric quadrupole. Enabling DecomposeFosc to true allows for the estimation of spectrum intensity by including all three squared terms in the calculation of the intensity. 

|-------------------<br>_�→_-----------------<br>_�→_ELECTRIC QUADRUPO<br>-------------------<br>_�→_-----------------<br>|----------<br>----------<br>ABSORPTI<br>LE SPECTRU<br>----------<br>----------<br>|----------<br>--------<br>ON SPECTRU<br>M<br>----------<br>--------<br>|-----------<br>M COMBINED <br>-----------<br>|---------<br>ELECTRIC <br>---------<br>|----------<br>DIPOLE + M<br>----------<br>|------------------------<br>AGNETIC DIPOLE +␣<br>------------------------<br>|
|---|---|---|---|---|---|---|
|Transition|Energy|Energy|Wavelength|fosc(D2)|fosc(M2)|fosc(Q2)<br>␣|
|_�→_fosc(D2+M2+Q2)<br>-------------------|D2/TOT<br>(eV)<br>----------|M2/TOT<br>(cm-1)<br>----------|Q2/TOT<br>(nm)<br>-----------|(au)<br>---------|(au*1e6)<br>----------|(au*1e6)<br>------------------------|
|_�→_-----------------<br>0-1Ag -><br>1-1B3g|----------<br>2.507275|--------<br>20222.5|494.5|0.00000|0.49891|0.00010<br>␣|
|_�→_0.00000049901544|0.00000|0.99979|0.00021||||
|0-1Ag -><br>2-1Au|2.726731|21992.6|454.7|0.00000|0.00000|0.00000<br>␣|
|_�→_0.00000000000000|0.00000|0.00000|0.00000||||
|0-1Ag -><br>3-1B2g|3.892633|31396.2|318.5|0.00000|1.12904|0.03298<br>␣|
|_�→_0.00000116202090|0.00000|0.97162|0.02838||||
|0-1Ag -><br>4-1B3u<br>_�→_0.30197695902797|4.973431<br>1.00000|40113.4<br>0.00000|249.3<br>0.00000|0.30198|0.00000|0.00000<br>␣|

|-------------------<br>_�→_-----------------<br>_�→_ELECTRIC QUADRUPO<br>-------------------<br>_�→_-----------------<br>|----------<br>----------<br>ABSORPTI<br>LE SPECTRU<br>----------<br>----------<br>|----------<br>--------<br>ON SPECTRU<br>M (Velocit<br>----------<br>--------<br>|-----------<br>M COMBINED <br>y)<br>-----------<br>|---------<br>ELECTRIC <br>---------<br>|----------<br>DIPOLE + M<br>----------<br>|------------------------<br>AGNETIC DIPOLE +␣<br>------------------------<br>|
|---|---|---|---|---|---|---|
|Transition<br>_�→_fosc(P2+M2+Q2)|Energy<br>P2/TOT|Energy<br>M2/TOT|Wavelength <br>Q2/TOT|fosc(P2)|fosc(M2)|fosc(Q2)<br>␣|
|-------------------|(eV)<br>----------|(cm-1)<br>----------|(nm)<br>-----------|(au)<br>---------|(au*1e6)<br>----------|(au*1e6)<br>------------------------|
|_�→_-----------------<br>0-1Ag -><br>1-1B3g|----------<br>2.507275|--------<br>20222.5|494.5|0.00000|0.49891|0.00010<br>␣|
|_�→_0.00000049901234|0.00000|0.99980|0.00020||||
|0-1Ag -><br>2-1Au|2.726731|21992.6|454.7|0.00000|0.00000|0.00000<br>␣|
|_�→_0.00000000000006|0.99964|0.00012|0.00024||||
|0-1Ag -><br>3-1B2g|3.892633|31396.2|318.5|0.00000|1.12904|0.03441<br>␣|
|_�→_0.00000116403924|0.00051|0.96993|0.02956||||
|0-1Ag -><br>4-1B3u<br>_�→_0.29285232633663|4.973431<br>1.00000|40113.4<br>0.00000|249.3<br>0.00000|0.29285|0.00000|0.00000<br>␣|

Here, the columns **fosc(D2+M2+Q2)** and **fosc(P2+M2+Q2)** refer to the total oscillator strengths obtained in length and velocity formulations, respectively, while the columns **fosc(D2)** (or **fosc(P2)** ), **fosc(M2)** , and **fosc(Q2)** refer to the individual contributions of each term. 

In scenarios where the dipolar contribution to the intensity is non-zero, dividing the total intensity into **D2** (or **P2** ), **M2** , and **Q2** contributions becomes challenging due to the dependence of **M2** and **Q2** terms on the chosen origin. To address this origin-dependence issue, OPS offers additional formulations to the multipolar expansion. One possible approach devised by our group describes each transition from an origin that minimizes the contributions of **M2** and **Q2** , thereby redistributing the intensity from these terms to all other components in the expansion of _e_<sup>_i_</sup><sup>**k**</sup><sup>_·_</sup><sup>**r**</sup><sup>_i_</sup> . This refined formulation is readily accessible in an “origin-adjusted” table. [752], [725] 

|-------------------<br>_�→_-----------------<br>_�→_ELECTRIC QUADRUPO<br>-------------------<br>_�→_-----------------<br>|-----------<br>-----------<br>ABSORPTIO<br>LE SPECTRUM<br>-----------<br>-----------<br>|---------<br>-------<br>N SPECTRU<br> (origin <br>---------<br>-------<br>|-----------<br>M COMBINED <br> adjusted)<br>-----------<br>|---------<br>ELECTRIC <br>---------<br>|----------<br>DIPOLE + M<br>----------<br>|------------------------<br>AGNETIC DIPOLE +␣<br>------------------------<br>|
|---|---|---|---|---|---|---|
|Transition<br>_�→_fosc(D2+M2+Q2)<br>-------------------|Energy<br>D2/TOT<br>(eV)<br>-----------|Energy<br>M2/TOT<br>(cm-1)<br>---------|Wavelength <br>Q2/TOT<br>(nm)<br>-----------|fosc(D2)<br>(au)<br>---------|fosc(M2)<br>(au*1e6)<br>----------|fosc(Q2)<br>␣<br>(au*1e6)<br>------------------------|
|_�→_-----------------<br>0-1Ag -><br>1-1B3g<br>_�→_0.00000049901544|-----------<br>2.507275<br>0.00000|-------<br>20222.5<br>0.99979|494.5<br>0.00021|0.00000|0.49891|0.00010<br>␣|
|0-1Ag -><br>2-1Au<br>_�→_0.00000000000000|2.726731<br>0.00000|21992.6<br>0.00000|454.7<br>0.00000|0.00000|0.00000|0.00000<br>␣|
|0-1Ag -><br>3-1B2g<br>_�→_0.00000116202090|3.892633<br>0.00000|31396.2<br>0.97162|318.5<br>0.02838|0.00000|1.12904|0.03298<br>␣|
|0-1Ag -><br>4-1B3u<br>_�→_0.30197695902797|4.973431<br>1.00000|40113.4<br>0.00000|249.3<br>0.00000|0.30198|0.00000|0.00000<br>␣|

Alternatively, the intensity described through a truncated expansion of _e_<sup>_i_</sup><sup>**k**</sup><sup>_·_</sup><sup>**r**</sup><sup>_i_</sup> be achieved in an origin-independent manner. In this scenario, the cross-terms between the electric dipole moment and the electric octupole, as well as between the electric dipole moment and the magnetic quadrupole moments, arise from the second-order expansion ( _TIJ_<sup>[2]), resolving the origin dependence on the</sup><sup>**D2**,</sup><sup>**M2**, and</sup><sup>**Q2**contributions.This formulation is provided in both</sup> length and velocity representations for the electric operators by setting the keyword DecomposeFosc to true, and the results are presented in the tables “Origin Independent, Length” and “Origin Independent, Velocity,” respectively.” 

|-------------------<br>_�→_-----------------<br>_�→_ELECTRIC QUADRUPO<br>-------------------<br>_�→_-----------------<br>|------------<br>------------<br>ABSORPTION<br>LE SPECTRUM <br>------------<br>------------<br>|--------<br>------<br> SPECTRU<br> (Origin <br>--------<br>------<br>|-----------<br>M COMBINED <br>Independent<br>-----------<br>|---------<br>ELECTRIC <br>, Length)<br>---------<br>|----------<br>DIPOLE + M<br>----------<br>|------------------------<br>AGNETIC DIPOLE +␣<br>------------------------<br>|
|---|---|---|---|---|---|---|
|Transition<br>_�→_fosc(D2+M2+Q2+DM+<br>-------------------|Energy<br>DO) D2/TOT<br>(eV)<br>------------|Energy<br>M2/TOT<br>(cm-1)<br>--------|Wavelength <br>Q2/TOT<br>(nm)<br>-----------|fosc(D2)<br>(au)<br>---------|fosc(M2)<br>(au*1e6)<br>----------|fosc(Q2)␣<br>(au*1e6)<br>------------------------|
|_�→_-----------------<br>0-1Ag -><br>1-1B3g<br>_�→_0.00000049901544|------------<br>2.507275<br>0.00000|------<br>20222.5<br>0.99979|494.5<br>0.00021|0.00000|0.49891|0.00010<br>␣|
|0-1Ag -><br>2-1Au<br>_�→_0.00000000000000|2.726731<br>0.00000|21992.6<br>0.00000|454.7<br>0.00000|0.00000|0.00000|0.00000<br>␣|
|0-1Ag -><br>3-1B2g|3.892633|31396.2|318.5|0.00000|1.12904|0.03298<br>␣|
|_�→_0.00000116202090|0.00000|0.97162|0.02838||||
|0-1Ag -><br>4-1B3u<br>_�→_0.30197506344159|4.973431<br>1.00001|40113.4<br>0.00000|249.3<br>0.00000|0.30198|0.00000|0.00000<br>␣|

--------------------------------------------------------------------------------------------- _�→_ -----------------------------------ABSORPTION SPECTRUM COMBINED ELECTRIC DIPOLE + MAGNETIC DIPOLE +␣ _�→_ ELECTRIC QUADRUPOLE SPECTRUM (Origin Independent, Velocity) --------------------------------------------------------------------------------------------- _�→_ -----------------------------------Transition Energy Energy Wavelength fosc(P2) fosc(M2) fosc(Q2)␣ _�→_ fosc(P2+M2+Q2+PM+PO) P2/TOT M2/TOT Q2/TOT (eV) (cm-1) (nm) (au) (au*1e6) (au*1e6) --------------------------------------------------------------------------------------------- _�→_ -----------------------------------0-1Ag -> 1-1B3g 2.507275 20222.5 494.5 0.00000 0.49891 0.00010 ␣ _�→_ 0.00000049901234 0.00000 0.99980 0.00020 0-1Ag -> 2-1Au 2.726731 21992.6 454.7 0.00000 0.00000 0.00000 ␣ (continues on next page) 

|_�→_0.0000000|0000006|0.99962|0.00012|0.00024||||
|---|---|---|---|---|---|---|---|
|0-1Ag ->|3-1B2g|3.892633|31396.2|318.5|0.00000|1.12904|0.03441<br>␣|
|_�→_0.0000011|6403924|0.00051|0.96993|0.02956||||
|0-1Ag ->|4-1B3u|4.973431|40113.4|249.3|0.29285|0.00000|0.00000<br>␣|
|_�→_0.2928504|9443551|1.00001|0.00000|0.00000||||

The tables presented in this section can be generated using the following input example: 

- !B3LYP def2-TZVPP UseSym %sym SymThresh 1.0e-2 end %CIS Nroots 4 Tda false DoDipoleLength true DoDipoleVelocity true DecomposeFosc true DoFullSemiclassical true 

- END * xyz 0 1 C -0.03361342468929 0.00165373985356 -0.01949461738929 C 0.00156939445126 0.00011912087577 1.46272959096597 C 1.15884465742251 0.00010247651897 2.13104196345420 C 2.45992795249087 0.00152015393852 1.42032876326693 C 2.42474592208737 0.00010359895701 -0.06189678799337 C 1.26746963770198 0.00012121580349 -0.73020920027406 H -0.96132586605922 -0.00069823088896 1.95925560299438 H 1.20967888389840 -0.00071666462249 3.21322810501222 O 3.51487697965937 -0.00034474583300 2.02878006087658 H 3.38764113128475 -0.00071842966522 -0.55842278191419 H 1.21663501697728 -0.00069837665390 -1.81239534279079 O -1.08856228522528 -0.00044385828375 -0.62794535620861 

- * 

## **5.15.3 Natural electric circular dichroism** 

In the case of ECD modeling, intensity is determined by computing the difference between two absorption spectra: one acquired using left-circularly polarized light and the other utilizing right-circularly polarized light. 

∆ _I_ ( _ω_ ) = _Ileft_ ( _ω_ ) _− Irigth_ ( _ω_ ) 

To initiate these calculations, the keyword DoCD should be set to true. There are three available implementations, which involve utilizing the length or velocity representations for the electric dipole moment, and also using the FFMIO, selected by including the keywords DoDipoleLength, DoDipoleVelocity, and DoFullSemiclassical respectively. 

|-------<br>-------|----<br>----|-------<br>-------|------------<br>CD SPECTR<br>------------|---------<br>UM VIA TR<br>---------|--------<br>ANSITION <br>--------|-----------<br> ELECTRIC D<br>-----------|----------<br>IPOLE MOME<br>----------|----------<br>NTS<br>----------|------------<br>------------|
|---|---|---|---|---|---|---|---|---|---|
|Tr|ansi|tion|Energy|Energy|Wavelen|gth<br>R|MX|MY|MZ|
|-------|----|-------|(eV)<br>------------|(cm-1)<br>---------|(nm)<br>--------|(1e40*cgs<br>-----------|)<br>(au)<br>----------|(au)<br>----------|(au)<br>------------|
|0-1A|->|1-1A|5.858500|47252.0|211.6|-9.15001|-0.01149|0.10351|-0.06803|
|0-1A|->|2-1A|6.859736|55327.5|180.7|-10.82714|0.13087|0.17869|0.25077|
|0-1A|->|3-1A|7.025193|56662.0|176.5|10.05878|-0.00526|-0.09041|-0.13618|
|0-1A|->|4-1A|7.837041|63210.0|158.2|33.15402|0.02541|-0.23067|0.15096|

|-------<br>-------<br>|---<br>---<br>|--------<br>--------<br>|-----------<br>CD SPECT<br>-----------<br>|----------<br>RUM VIA TR<br>----------<br>|--------<br>ANSITION <br>--------<br>|------------<br> VELOCITY DI<br>------------<br><br>|----------<br>POLE MOMEN<br>----------<br>|---------<br>TS<br>---------<br>|------------<br>------------<br>|
|---|---|---|---|---|---|---|---|---|---|
|Tr|ans|ition|Energy|Energy|Wavelen|gth<br>R|MX|MY|MZ|
|-------|---|--------|(eV)<br>-----------|(cm-1)<br>----------|(nm)<br>--------|(1e40*cgs)<br>------------|(au)<br>----------|(au)<br>---------|(au)<br>------------|
|0-1A|->|1-1A|5.858500|47252.0|211.6|-10.85364|-0.01149|0.10351|-0.06803|
|0-1A|->|2-1A|6.859736|55327.5|180.7|-15.54410|0.13087|0.17869|0.25077|
|0-1A|->|3-1A|7.025193|56662.0|176.5|12.44178|-0.00526<br>|-0.09041|-0.13618|
|0-1A|->|4-1A|7.837041|63210.0|158.2|38.90662|0.02541<br>|-0.23067|0.15096|
|-------<br>-------|---<br>---|--------<br>--------|-----------<br>CD SPECT<br>-----------|----------<br>RUM VIA FU<br>----------|--------<br>LL SEMI-<br>--------|------------<br>CLASSICAL FO<br>------------|---------<br>RMULATION<br>---------|||
|Tr|ans|ition|Energy|Energy|Wavelen|gth<br>R||||
|-------|---|--------|(eV)<br>-----------|(cm-1)<br>----------|(nm)<br>--------|(1e40*cgs)<br>------------|---------|||
|0-1A|->|1-1A|5.858500|47252.0|211.6|-10.85394||||
|0-1A|->|2-1A|6.859736|55327.5|180.7|-15.54405||||
|0-1A|->|3-1A|7.025193|56662.0|176.5|12.44211||||
|0-1A|->|4-1A|7.837041|63210.0|158.2|38.90630||||

The following input example may be used to generate the CD tables presented in this section: 

!B3LYP def2-QZVPP %CIS Nroots 4 Tda false Docd true DoDipoleLength true DoDipoleVelocity true DoFullSemiclassical true END * xyz 0 1 O 0.00292203187063 -0.00094788357265 0.00607763745451 H -0.01058222980812 0.00702286262037 0.97110447138368 O 1.43049571483128 -0.00638910838156 -0.24427444074129 H 1.54056670040621 -0.87944353346616 -0.64068822569690 * 

## **5.15.4 SOC and SSC corrected spectrum** 

All the OPS keywords and tables listed above are available for the cases in which spin-orbit coupling and spin-spin coupling effects are taken into account by a QDPT formulation (when the method is available in the selected ORCA module). In those cases, ORCA 6.0 does not provide symmetry after the relativistic correction; therefore, _C_ 1 group symmetry transitions are reported. Additionally, the multiplicity of the relativistically corrected roots are not well defined anymore; therefore, the average value is reported. 

For the last case example presented in this section, when DoSOC is set to true in the input, OPS reports: 

<!-- Start of picture text -->
---------------------------------------------------------------------------------------------<br>�→ -----------<br>SOC CORRECTED ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS<br>---------------------------------------------------------------------------------------------<br>�→ -----------<br>Transition Energy Energy Wavelength fosc(D2) D2 |DX| |DY|␣<br>�→ |DZ|<br>(eV) (cm-1) (nm) (au**2) (au) (au)␣<br>�→ (au)<br>(continues on next page)<br><!-- End of picture text -->

|----------<br>_�→_--------<br>0-1.0A<br>|------------<br>---<br>-><br>1-3.0A|-----------<br>4.620455|----------<br>37266.5|--------<br>268.3|---------------<br>0.000000105|---------<br>0.00000|------------------<br>0.00079<br>␣|
|---|---|---|---|---|---|---|---|
|_�→_0.00024|0.00049|||||||
|0-1.0A<br>|-><br>2-3.0A|4.620460|37266.5|268.3|0.000000009|0.00000|0.00003<br>␣|
|_�→_0.00024|0.00016|||||||
|0-1.0A<br>|-><br>3-3.0A|4.620491|37266.8|268.3|0.000000126|0.00000|0.00093<br>␣|
|_�→_0.00034|0.00035|||||||
|0-1.0A<br>|-><br>4-3.0A|5.626046|45377.1|220.4|0.000003140|0.00002|0.00043<br>␣|
|_�→_0.00397|0.00261|||||||
|0-1.0A<br>|-><br>5-3.0A|5.626322|45379.4|220.4|0.000000070|0.00000|0.00056<br>␣|
|_�→_0.00020|0.00040|||||||
|0-1.0A<br>|-><br>6-3.0A|5.626327|45379.4|220.4|0.000000003|0.00000|0.00002<br>␣|
|_�→_0.00013|0.00009|||||||
|0-1.0A<br>|-><br>7-1.0A|5.858722|47253.8|211.6|0.003490904|0.02432|0.01409<br>␣|
|_�→_0.12986|0.08520|||||||
|0-1.0A<br>|-><br>8-3.0A|6.537246|52726.4|189.7|0.000000006|0.00000|0.00017<br>␣|
|_�→_0.00005|0.00008|||||||
|0-1.0A<br>|-><br>9-3.0A|6.537246|52726.5|189.7|0.000000225|0.00000|0.00011<br>␣|
|_�→_0.00099|0.00065|||||||
|0-1.0A<br>|-> 10-3.0A|6.537257|52726.5|189.7|0.000000032|0.00000|0.00004<br>␣|
|_�→_0.00037|0.00025|||||||
|0-1.0A<br>|-> 11-1.0A|6.859693|55327.2|180.7|0.002900797|0.01726|0.12934<br>␣|
|_�→_0.02129|0.00891|||||||
|0-1.0A<br>|-> 12-1.0A|7.025210|56662.1|176.5|0.011980549|0.06961|0.23240<br>␣|
|_�→_0.08590|0.09066|||||||
|0-1.0A<br>|-> 13-3.0A|7.448215|60073.9|166.5|0.000000040|0.00000|0.00018<br>␣|
|_�→_0.00022|0.00037|||||||
|0-1.0A<br>|-> 14-3.0A|7.448216|60073.9|166.5|0.000000003|0.00000|0.00002<br>␣|
|_�→_0.00011|0.00006|||||||
|0-1.0A<br>|-> 15-3.0A|7.448231|60074.0|166.5|0.000000533|0.00000|0.00116<br>␣|
|_�→_0.00078|0.00098|||||||
|0-1.0A<br><br>_�→_0.21144|-> 16-1.0A<br>0.13867|7.837071|63210.2|158.2|0.012389093|0.06452|0.02426<br>␣|

In this case, due to the complex nature of the relativistically-corrected wave functions, dipole moments are not necessarily real values, and their modulus are reported in the “|DX|”, “|DY|”, and “|DZ|” columns. Real and imaginary components may be obtained in extended tables by increasing the selected print level. In this instance, selecting Printlevel 4 in the %CIS block. 

<!-- Start of picture text -->
---------------------------------------------------------------------------------------------<br>�→ --------------------------------------------------------------------------------<br>SOC CORRECTED ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS (- Extended -)<br>---------------------------------------------------------------------------------------------<br>�→ --------------------------------------------------------------------------------<br>Transition Energy Energy Wavelength fosc(D2) D2 ␣<br>�→ DX(re) DX(im) DY(re) DY(im) DZ(re) DZ(im)<br>(eV) (cm-1) (nm) (au**2) ␣<br>�→ (au) (au) (au) (au) (au) (au)<br>---------------------------------------------------------------------------------------------<br>�→ --------------------------------------------------------------------------------<br>0-1.0A -> 1-3.0A 4.620455 37266.5 268.3 1.05e-07 9.31e-07 ␣<br>�→ 4.10e-04 6.80e-04 -1.22e-04 -2.02e-04 -2.55e-04 -4.24e-04<br>0-1.0A -> 2-3.0A 4.620460 37266.5 268.3 9.18e-09 8.11e-08 -<br>�→ 2.25e-05 1.30e-05 2.05e-04 -1.18e-04 -1.35e-04 7.78e-05<br>0-1.0A -> 3-3.0A 4.620491 37266.8 268.3 1.26e-07 1.11e-06 ␣<br>�→ 4.17e-04 -8.35e-04 1.51e-04 -3.01e-04 1.58e-04 -3.17e-04<br>0-1.0A -> 4-3.0A 5.626046 45377.1 220.4 3.14e-06 2.28e-05 -<br>�→ 4.31e-04 5.49e-07 3.97e-03 -5.06e-06 -2.61e-03 3.32e-06<br>0-1.0A -> 5-3.0A 5.626322 45379.4 220.4 7.04e-08 5.11e-07 ␣<br>�→ 1.13e-04 5.45e-04 -4.10e-05 -1.98e-04 -8.13e-05 -3.92e-04<br>(continues on next page)<br><!-- End of picture text -->

|||||(continued from previous page)|
|---|---|---|---|---|
|0-1.0A<br>->|6-3.0A<br>5.626327<br>45379.4|220.4|3.42e-09|2.48e-08<br>-|
|_�→_1.52e-05|-1.15e-07<br>1.31e-04|9.97e-07|-8.58e-05|-6.51e-07|
|0-1.0A<br>->|7-1.0A<br>5.858722<br>47253.8|211.6|3.49e-03|2.43e-02<br>-|
|_�→_1.41e-02|-2.11e-05<br>1.30e-01|1.94e-04|-8.52e-02|-1.28e-04|
|0-1.0A<br>->|8-3.0A<br>6.537246<br>52726.4|189.7|6.35e-09|3.97e-08<br>-|
|_�→_1.24e-04|1.22e-04<br>3.61e-05|-3.56e-05|5.89e-05|-5.80e-05|
|0-1.0A<br>->|9-3.0A<br>6.537246<br>52726.5|189.7|2.25e-07|1.40e-06<br>␣|
|_�→_1.10e-04|1.07e-06<br>-9.87e-04|-9.61e-06|6.46e-04|6.29e-06|
|0-1.0A<br>->|10-3.0A<br>6.537257<br>52726.5|189.7|3.24e-08|2.02e-07<br>-|
|_�→_4.25e-05|-5.39e-08<br>3.73e-04|4.74e-07|-2.47e-04|-3.13e-07|
|0-1.0A<br>->|11-1.0A<br>6.859693<br>55327.2|180.7|2.90e-03|1.73e-02<br>␣|
|_�→_4.49e-02|1.21e-01<br>7.39e-03|2.00e-02|3.09e-03|8.35e-03|
|0-1.0A<br>->|12-1.0A<br>7.025210<br>56662.1|176.5|1.20e-02|6.96e-02<br>-|
|_�→_2.18e-01|8.17e-02<br>-8.04e-02|3.02e-02|-8.49e-02|3.19e-02|
|0-1.0A<br>->|13-3.0A<br>7.448215<br>60073.9|166.5|3.95e-08|2.17e-07<br>␣|
|_�→_6.65e-05|-1.67e-04<br>-8.19e-05|2.05e-04|-1.37e-04|3.42e-04|
|0-1.0A<br>->|14-3.0A<br>7.448216<br>60073.9|166.5|2.93e-09|1.61e-08<br>-|
|_�→_2.09e-05|6.86e-07<br>1.12e-04|-3.68e-06|-5.57e-05|1.83e-06|
|0-1.0A<br>->|15-3.0A<br>7.448231<br>60074.0|166.5|5.33e-07|2.92e-06<br>-|
|_�→_6.54e-04|-9.63e-04<br>-4.40e-04|-6.48e-04|-5.48e-04|-8.07e-04|
|0-1.0A<br>->|16-1.0A<br>7.837071<br>63210.2|158.2|1.24e-02|6.45e-02<br>-|
|_�→_2.40e-02|3.67e-03<br>2.09e-01|-3.20e-02|-1.37e-01|2.10e-02|

## **5.15.5 OPS full list of keywords** 

The following list of keywords may be included directly in the corresponding module block to trigger OPS compute the corresponding intensities. 

DoCD _# request circular dichroism calculation_ DoDipoleLength _# request the use of electric moments in a # length formulation_ DoDipoleVelocity _# request the use of electric moments in a # velocity formulation_ DoFullSemiclassical _# request the calculation of complete # semiclassical multipolar moments_ DecomposeFosc _# request the decomposition of the oscillator # strengths in a multipolar expansion_ 

In Orca 6.1, the modules in which OPS is available are: %cis, %tddft, %rocis, %casscf, %mrci, %mdci, %lft, %mcrpa, %rasci and %xes. Starting from ORCA 7.0, the One Photon Spectroscopy (OPS) driver is also accessible from the AUTOCI module through the OPS subblock of %autoci. 

This extension enables the computation of optical spectra within the fully internally contracted multireference framework, including calculations based on CAS, RAS, ORMAS and individually selected reference configurations. 

For corresponding input examples, we refer to _Incomplete Active Spaces and Spectroscopic Properties_ . 

## **5.15.6 Notes** 

1. All values in the OPS tables are expressed in atomic units (au) unless otherwise specified. 

2. Keyword corrections are done internally when necessary. 

3. **IMPORTANT** : Input keywords have been standardized across all OPS-utilizing modules; Orca 5.x are no longer valid. 

4. **IMPORTANT** : In CASSCF and MRCI, keywords controlling the absorption and ECD spectrum no longer belong in the %rel block. 

5. Origin-adjusted formulation is approximated in SOC/SSC formulations. 

6. OPS is not available for sTDDFT and sTDADFT. 

7. The MDCI module reports spectra using left, right, and both solutions. 

8. ADC2 and EOM-CCSD methods exclusively utilize ED length tables. 

9. Starting in ORCA 6.1, the keywords DoHigherMoments, DecomposeFoscLength and DecomposeFoscVelocity have been consolidated into a single, simplified keyword: DecomposeFosc. 

