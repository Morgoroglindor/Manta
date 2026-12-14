# **5.41 Static Ground State DFT (SGS-DFT)** 

## **5.41.1 Suitability of SGS-DFT for X-ray Spectroscopy** 

SGS-DFT reduces the complexity of many-electron systems to a one-electron framework by leveraging the KohnSham equations, focusing on electron density that is used to compute ground-state orbitals. In this concept, excited state problems can be constructed on the basis of orbital energy differences, in strict difference to excited state methodologies (e.g., TD-DFT, ROCIS, RASCI/CASCI/NEVPT2, MRCI/MREOM-CC). This simplicity makes it computationally efficient while still providing reliable results in a number of X-ray spectroscopy experiments, such as X-ray Absorption Spectroscopy (XAS), X-ray Emission Spectroscopy (XES), and Resonant Inelastic X-ray Scattering (RIXS). 

SGS-DFT has found significant applications in Valence-to-Core X-ray Emission Spectroscopy (VtC-XES), which probes valence orbitals via core-hole transitions, offering insights into ligand-metal interactions. It complements other one-electron methods like TD-DFT for XAS, as well as wavefunction-based approaches (ROCIS, RASCI/CASCI/NEVPT2, MRCI/MREOM-CC) and Ligand Field-based CI methods, balancing accuracy and computational cost. A collective review about all these methodologies their advantages and their limitationsisin computing X-ray spectroscopy spectra is provided in reference [521]. 

## **5.41.2 Summary of Cross Section Equations** 

In this section we sumarize the general, non-relativistic and releativistic expressions for cross sections in X-ray spectroscopy, including XAS, XES, and RIXS. 

Indices and Notations 

_ρ, ρ_<sup>_′_</sup> : Cartesian components of the dipole moment, summing over _x, y, z_ , i.e., _ρ, ρ_<sup>_′_</sup> _∈ x, y, z_ . 

_I_ : Initial state (ground state in general expressions). 

_F_ : Final state in general cross-section and XAS expressions, with summation over _F_ including all possible final states. 

_V, V_<sup>_′_</sup> : Intermediate states in RIXS expressions, with energies _ϵV , ϵV ′_ . 

_iσ, jσ_ : Occupied 1-electron orbitals in non-relativistic treatment, where _σ ∈ α, β_ denotes spin. 

- _aσ_ : Unoccupied 1-electron orbitals in non-relativistic treatment, with _σ ∈ α, β_ . 

- _νσ, νσ_<sup>_′_:Intermediate states in non-relativistic RIXS expressions, with</sup><sup>_σ∈α, β_.</sup> 

_ωex_ : Excitation energy (incident radiation frequency). 

_ωem_ : Emission energy (scattered radiation frequency in XES). 

_ωsc_ : Scattering energy (used in RIXS for scattered radiation frequency). 

∆ _ω_ : Energy transfer in RIXS, typically ∆ _ω_ = _ωex − ωsc_ . 

_ωF I_ : Transition energy between initial state _I_ and final state _F_ . 

_ωV I_ : Transition energy between initial state _I_ and intermediate state _V_ . 

_ωaσiσ_ : Transition energy between unoccupied orbital _aσ_ and occupied orbital _iσ_ , defined as _ϵaσ − ϵiσ_ . 

_ωjσiσ_ : Transition energy between occupied orbitals _jσ_ and _iσ_ , defined as _ϵjσ − ϵiσ_ . 

_ϵaσ , ϵiσ , ϵνσ , ϵν′σ_ : Orbital energies for unoccupied orbital _aσ_ , occupied orbital _iσ_ , and intermediate states _νσ, νσ_<sup>_′_.</sup> 

Γ _,_ Γ _νσ ,_ Γ _νσ′_ : Linewidth parameters for lifetime broadening. 

Γ _F_ : Linewidth parameter for final state _F_ . 

_c_ : Speed of light ( _∼_ 137 in atomic units). 

_m_ : Electric dipole transition operator, defined as _m_ =<sup>�</sup> _i_<sup>**r**</sup><sup>_i_+ �</sup> _A_<sup>**Z**</sup><sup>_A_</sup><sup>**R**</sup><sup>_A_, where</sup><sup>**r**</sup><sup>_i_are electron coordinates and</sup> **Z** _A_ **R** _A_ are nuclear contributions. 

General Expressions 

### • **XAS Cross Section** 

The XAS cross section, describing absorption from initial state _I_ to final state _F_ , is: 

<!-- Start of picture text -->
σ XAS( ωex ) = 4 3 π c ωex � F ρ∈{ � x,y,z} ( ωF I|⟨−F |ωmexρ ) |I 2 ⟩| + 2 1 4 Γ2<br><!-- End of picture text -->

or equivalently: 

<!-- Start of picture text -->
σ XAS( ωex ) = 4 3 π c ωex � � |⟨F |mρ|I⟩| 2 f ( ωex, ωex,  Γ)<br>F ρ∈{x,y,z}<br><!-- End of picture text -->

- **XES Cross Section** 

The XES cross section, describing emission from an intermediate state to a final state _F_ , is: 

<!-- Start of picture text -->
σ XES( ωem ) = 4 3 π c ωem � F ρ∈{ � x,y,z} ( ωF I|⟨−Fω|memρ| ) I 2 ⟩| + 2 1 4 Γ2<br><!-- End of picture text -->

- **RIXS Cross Section** 

The inelastic scattering cross section for RIXS is: 

<!-- Start of picture text -->
σ ( ωex, ωsc ) = 9 8 c π 4 ω ex 3 ωsc � |αρ,ρ′ ( ωex, ωsc ) | 2<br>ρ,ρ ′ ∈{x,y,z}<br><!-- End of picture text -->

### • **Polarizability Tensor** 

The polarizability tensor from the Kramers-Heisenberg-Dirac expression is: 

<!-- Start of picture text -->
⟨F |mρ′ |V ⟩⟨V |mρ|I⟩<br>αρ,ρ ′ ( ωex, ωsc ) = � �<br>V F ( ωV I − ωex − 2 i Γ) + ⟨F ( ω |m V I ρ| + V  ω ⟩⟨ sc V  − |m 2 iρ′ Γ) |I⟩<br><!-- End of picture text -->

## **5.41.3 Orbitals, States, and Energies** 

The present treatment is based on a single one-electron approach. The orbitals come from a density functional theory (DFT) calculation and satisfy the Kohn-Sham equations 

<!-- Start of picture text -->
F KS |ρ k ⟩ =  ε k |ρ k ⟩<br><!-- End of picture text -->

where _F_<sup>KS</sup> is the Kohn-Sham operator, _|ρ_ **k** _⟩_ is a spin-orbital with spin _σ_ **k** = 0 _, β_ and _ε_ **k** is the orbital energy. The Kohn-Sham operator is: 

<!-- Start of picture text -->
F KS =  h  + d r ′ +  V xc [ ρ ( r )]<br>�� | r ρ − ( r ′ r ) ′ | �<br><!-- End of picture text -->

where _h_ is the one-electron Hamiltonian (kinetic energy plus electron-nuclear potential together with possibly present other external potentials), the second term presents the Coulomb repulsion where 

<!-- Start of picture text -->
ρ ( r ) =  ρ α ( r ) +  ρ β ( r ) = � |ρ α ( k ) | 2 + � |ρ β ( k ) | 2<br>k k<br><!-- End of picture text -->

is the electron density and the exchange correlation potential is: 

<!-- Start of picture text -->
V xc [ ρ ( r )] = δE xc[ ρ ]<br>δρ ( r )<br><!-- End of picture text -->

The quantity _E_ xc[ _ρ_ ] is the exchange-correlation functional. Associated with the Kohn-Sham procedure is the KohnSham determinant: 

<!-- Start of picture text -->
|I⟩ =  |i . . . j . . . n|<br><!-- End of picture text -->

In general, occupied orbitals of the electronic ground state are labeled with _i, j, k, . . ._ and unoccupied ones with _a, b, c, . . ._ . In the one-electron approach, the initial, intermediate, and final states are constructed as: 

<!-- Start of picture text -->
|I⟩ =  |i . . . j . . . n|<br>|V ⟩ =  |a . . . j . . . n|<br>|F ⟩ =  |a . . . i . . . n|<br><!-- End of picture text -->

In the specific application at hand, orbital _i_ is a core-orbital, e.g., the metal 1s derived orbital of a given absorber atom, _a_ is an arbitrary unoccupied orbital (but most importantly an empty metal d-based orbital) and _j_ is another core-level orbital of the same atom. 

Rather than trying to obtain accurate total energies for all of these states, the simple approximations are adopted: 

<!-- Start of picture text -->
ωjk ≈ ε k  − ε j<br><!-- End of picture text -->

This is of course fairly simplistic. In terms of time-dependent DFT, it can be shown that the orbital energy difference is a well-defined approximation to the state energy difference if no Hartree-Fock exchange is present in the DFT potential. For a semi-quantitative discussion it should be good enough since the substantial errors of the presently used DFT potentials prevent the calculations from predicting accurate transition energies anyways. 

## **5.41.4 Non-Relativistic Treatment in 1-Electron Orbital Basis** 

In the non-relativistic treatment, states are expressed using 1-electron orbitals. The initial state is a Slater determinant of occupied orbitals _iσ_ , and the final state involves excitations to unoccupied orbitals _aσ_ , with _σ ∈ α, β_ denoting the spin. 

### • **Non-Relativistic XAS** 

The non-relativistic XAS cross section is: 

<!-- Start of picture text -->
σ XAS( ωex ) = 4 3 π c ωex i � σ,aσ ρ∈{ � x,y,z} ( ϵaσ −|⟨ϵaiσσ|−mωρ|exiσ ) ⟩| 22 + 4 1 Γ2<br><!-- End of picture text -->

or equivalently: 

<!-- Start of picture text -->
σ XAS( ωex ) = 4 3 π c ωex � � |⟨aσ|mρ|iσ⟩| 2 f ( ωaσiσ , ωex,  Γ)<br>iσ,aσ ρ∈{x,y,z}<br><!-- End of picture text -->

- **Non-Relativistic XES** 

The non-relativistic XES cross section is: 

<!-- Start of picture text -->
σ XES( ωem ) = 4 3 π c ωem � � |⟨jσ|mρ|iσ⟩| 2 f ( ωjσiσ , ωem,  Γ)<br>iσ,jσ ρ∈{x,y,z}<br><!-- End of picture text -->

- **Non-Relativistic Polarizability Tensor** 

The non-relativistic polarizability tensor is: 

<!-- Start of picture text -->
1 1<br>αρ,ρ ′ ( ω ex , ω sc) = � � � ⟨aσ|mρ|iσ⟩⟨iσ|mρ ′ |jσ⟩<br>iσ jσ aσ � ϵaσ − ϵiσ − ω ex  − 2 i Γ + ϵaσ − ϵjσ +  ω sc  − 2 i Γ �<br><!-- End of picture text -->

Alternatively, if _ω_ ex is tuned to resonance with an intermediate state, the dominant term is: 

<!-- Start of picture text -->
Γ<br>|αρλ ( εa σ − εσ i , ω sc) | 2 = � � |⟨aσ|mρ|iσ⟩⟨iσ|mλ|jσ⟩| 2<br>iσ jσ � � ε σ a − ε σ j +  ω sc � 2 + 41 Γ2 �<br><!-- End of picture text -->

Along the _ω_ sc axis, this is a resonance centered at _ε_<sup>_σ_</sup> _j_<sup>_−ε_</sup> _a_<sup>_σ_.This suggests providing a list of (</sup><sup>_iσ, jσ_) with transition</sup> energies _Eω_ ex = _εa_<sup>_σ−εσ_</sup> _i_<sup>,</sup><sup>_Eω_</sup> sc<sup>=</sup><sup>_ε_</sup> _a_<sup>_σ−εσ_</sup> _j_<sup>, and values</sup><sup>_|⟨aσ|mρ|iσ⟩|_2</sup><sup>_|⟨iσ|mλ|jσ⟩|_2.Tools like orca_mapspc can</sup> read the linewidth and convolute peaks with a lineshape function, such as: 

<!-- Start of picture text -->
Γ V Γ F<br>f ( EV I , EV F , ωex,  ∆ ω,  Γ V ,  Γ F  ) =<br>� ( EV I − ωex ) 2 + 4 1 Γ2 �� ( EV F − ∆ ω ) 2 + 1 4 Γ F 2 �<br><!-- End of picture text -->

This emphasizes that RIXS effectively measures L or M-edges through excitation at, e.g., the K-edge. Other lineshapes (Lorentzian, Gaussian, Voigt) are possible, as explained in sections (placeholder mapspc). 

### • **Non-Relativistic RIXS** 

Hence the non-relativistic RIXS cross section becomes: 

<!-- Start of picture text -->
σ RIXS( ωex, ωsc ) = 8 π ex ωsc<br>9 c 4 ω 3<br>× � � � f (∆ ωaσiσ ,  ∆ ωjσiσ , ωex,  ∆ ω,  Γ V ,  Γ F  )<br>iσ jσ aσ<br>×<br>� |⟨aσ|mρ′ |iσ⟩⟨iσ|mρ|jσ⟩| 2<br>ρ,ρ ′ ∈{x,y,z}<br><!-- End of picture text -->

## **5.41.5 Inclusion of Relativistic Effects** 

There are two leading types of relativistic effects: scalar relativistic (spin free) relativistic effects and spin-orbit coupling. 

### • **Scalar Relativistic Effects** 

Scalar relativistic effects can be included employing various schemes as described in _Relativistic Calculations_ by modifying the one-electron part of the HamiltonianThe scalar relativistic effects show up as an attractive potential close to the nucleus. Hence _s_ -, and _p_ -orbitals are stabilized, _d_ - and _f_ -orbitals are destabilized. Concomitant with these effects, the radial functions of _s_ - and _p_ -orbitals will contract those of _d_ -orbitals will expand. Hence, transition dipole moments will also be modified 

### • **Spin-Orbit Coupling (SOC)** 

The spin-orbit coupling is much more problematic since the SOC is a two-electron operator that couples different spin-manifold and pure-spin multiplets. A good approximation is the spin-orbit meanfield (SOMF) treatment _The Spin-Orbit Coupling Operator_ In this case, the SOC shows up as an effective one-electron operator of the form:: 

_H_ SOMF =<sup>�</sup> **k**<sup>_h_SOC</sup><sup>_s_</sup><sup>**k**</sup> 

### • **Inclusion of SOC in 1-electron framework** 

In \textit{ab initio} quantum chemistry one can use the Wigner–Eckart algebra in order to explicitly couple all _Ms_ substates for states of total spin _S_ . This corresponds roughly to LS coupling in the atomic case. For the SGS-DFT approach that we use here this is not an option and hence we are tied to _jj_ coupling type treatments. The more rigorous version of this approach are two-component DFT approaches. Here we try a simple version of this more elaborate procedure. It consists of diagonalizing the Kohn–Sham and SOC operators in the basis of the converged non- or scalar relativistic spin-orbitals. Hence, the eigenvalue equation is: 

<!-- Start of picture text -->
0 h SOC z h SOC x − ih SOC y<br>� ϵ 0 α ϵ β � + 2 1 � h SOC x +  ih SOC y −h SOC z �� pp αβ � =  ϵn � pp αβ �<br><!-- End of picture text -->

The matrix elements are in more detail: 

<!-- Start of picture text -->
⟨pα|F α +  szh SOC z |qα⟩ =  δpqϵ α p +  i 1<br>2 Lpαqα<br>⟨pβ|F β +  szhz SOC |qβ⟩ =  δpqϵ β p − i 1<br>2 Lpβ qβ<br>⟨pα|F β +  sxh SOC x |qβ⟩ =  i 1<br>2 Lpαqβ<br>⟨pβ|F α +  sxhx SOC |qα⟩ =  i 1 2 Lpβ qα<br>⟨pα|F β +  syh SOC y |qβ⟩ =  −i 1 2 Lpαqβ<br>⟨pβ|F α +  syhx SOC |qα⟩ =  i 1 2 Lpβ qα<br><!-- End of picture text -->

The matrix elements _Lpq_ , are the spatial parts of the SOC operator and have the property that they are antisymmetric _Lpq_ = _−Lpq_ . 

The diagonalization of this complex Hermitian matrix yields SOC corrected orbital energies and ‘two component’ orbitals that are linear combinations of the spin-free spin-orbitals: 

<!-- Start of picture text -->
|p⟩ = � Vrαp|rα⟩ + � Vrβ p|rβ⟩<br>rα rβ<br><!-- End of picture text -->

From these orbitals one readily calculates the transition moments: 

<!-- Start of picture text -->
⟨p| m |p⟩ = � Vr ∗ αp Vs α q⟨rα| m |sα⟩ + � Vr ∗ β p Vs β q⟨rβ| m |sβ⟩<br>rαrα rβ rβ<br><!-- End of picture text -->

where the _V_ ’s are the eigenfunctions of the **F** + **h**<sup>SOC</sup> matrix. With these transition moments and orbital energies all XAS, XES and RIXS is computed as before; one simply has the spin-orbit label _p_ . 

## **5.41.6 Computations of X-ray spectroscopic properties** 

In the following examples we present a variety of X-ray spectroscopic employing the conventional BP86 in conjuctuon with the X2C relativstic hamiltonian and the reseoctive triple-zeta basis set. However in principle any relativistic scheme can be used instead _Basis Sets in Relativistic Calculations_ 

We choose to describeexplicitely the X-ray computed spectra of the octagedral Fe<sup>III</sup> complex [Fe<sup>III</sup> Cl6]<sup>3</sup><sup>_−_</sup> . 

!BP86 X2C x2c-TZVPall-s x2c/J %xes #------------------------------# General Definitions #------------------------------CoreOrb 0,0 OrbOp 0,1 CoreOrbSOC 0,1 #------------------------------# Spectroscopic Properties #------------------------------DoXAS true DoSOC true #------------------------------# Spectra Intensities #------------------------------DoDipoleLength true DoFullSemiclassical true end 

* xyz -1 6 Fe -0.008368229 0.000000000 0.012210784 Cl -1.375773751 -1.142123897 -0.186609497 Cl -0.530592683 1.387798468 1.019718298 Cl 0.513856225 0.592852206 -1.597007114 Cl 1.359037292 -0.838526778 0.812741448 * 

As the core of the SCF-XES or SGS-XES method involves the derivation of all important quantities in orbital and spin-orbital basis for computing the K-edge Fe XAS as well as the resepctive Mainline XES and the corresponding (Valence to Core) VtC-XES spectra one chooses the list of the desired core orbitals here the Fe1 _s_ with the resepctive Orbital (0 and 1) and SOC Orbital operators (here 0 and 1). 

CoreOrb 0,0 OrbOp 0,1 CoreOrbSOC 0,1 

And we compute both the: 

- _Kα_ : Fe 2 _p →_ Fe 1 _s_ (Mainline XES) 

- _Kβ_ 1 _,_ 3 : Fe 3 _p →_ Fe 1 _s_ (Mainline XES) 

- _Kβ_ 2 _,_ 5 / _Kβ′_ : (Cl 2 _p_ + Fe 3 _d_ ) _→_ Fe 1 _s_ (VtC-XES) 

besides the K-edge Fe XAS spectra 

In the non relativistic section one then obtains the XAS and XES spectra within the ORCA’s One-Photon Spectroscopy framework 

-------------------------------------CALCULATION OF X-RAY EMISSION SPECTRUM -------------------------------------Reading and Transforming integrals ... Generating transition densities between Orbitals ...␣ _�→_ done Reading integrals ... Reading the Dipole integrals ... done Calculating the Full-semiclassical Transition moment on transition block:0 ... 10% done 20% done 30% done 40% done 50% done 60% done 70% done 80% done 90% done 100% done All done in ( 29.14 sec) -------------------------------------------------------------------Using One-Photon Spectroscopy Tool ---------------------------------------------------------------------------------------------------------------------------------------------------------------- _�→_ ------X-RAY EMISSION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS --------------------------------------------------------------------------------------------- _�→_ ------Transition Energy Energy Wavelength fosc(D2) D2 DX DY ␣ _�→_ DZ (eV) (cm-1) (nm) (au**2) (au) (au) ␣ _�→_ (au) (continues on next page) 

|-----------|--------------------------------|-------|--------------|(c<br>----------|ontinued from<br>----------|previous page)<br>---------|
|---|---|---|---|---|---|---|
|_�→_-------<br>1a-a<br>-><br>_�→_0.00000|0a-a<br>4243.560625 34226628.2<br>-0.00000|0.3|0.000000000|0.00000|0.00000|-|
|2a-a<br>-><br>_�→_0.00000|0a-a<br>4243.562891 34226646.5<br>0.00000|0.3|0.000000000|0.00000|0.00000|␣|
|3a-a<br>-><br>_�→_0.00000|0a-a<br>4243.563723 34226653.2<br>-0.00000|0.3|0.000000000|0.00000|-0.00000|␣|
|4a-a<br>-><br>_�→_0.00000|0a-a<br>4243.563845 34226654.2<br>-0.00000|0.3|0.000000000|0.00000|0.00000|␣|
|1b-a<br>->|0b-a<br>4243.609379 34227021.5|0.3|0.000000000|0.00000|0.00000|-|
|_�→_0.00000|-0.00000||||||
|2b-a<br>-><br>_�→_0.00000|0b-a<br>4243.611639 34227039.7<br>0.00000|0.3|0.000000000|0.00000|0.00000|␣|
|3b-a<br>-><br>_�→_0.00000|0b-a<br>4243.612467 34227046.4<br>0.00000|0.3|0.000000000|0.00000|0.00000|-|
|4b-a<br>->|0b-a<br>4243.612590 34227047.4|0.3|0.000000000|0.00000|0.00000|␣|
|_�→_0.00000|-0.00000||||||
|5a-a<br>-><br>_�→_0.00000|0a-a<br>6174.919612 49804090.7<br>0.00000|0.2|0.000000000|0.00000|-0.00000|␣|
|5b-a<br>-><br>_�→_0.00000|0b-a<br>6176.509051 49816910.3<br>0.00000|0.2|0.000000000|0.00000|-0.00000|␣|
|6a-a<br>->|0a-a<br>6296.393596 50783844.5|0.2|0.101316564|0.00066|-0.02354|␣|
|_�→_0.00780|-0.00648||||||
|7a-a<br>-><br>_�→_0.00037|0a-a<br>6296.393628 50783844.8<br>0.02474|0.2|0.101316573|0.00066|-0.00668|␣|
|8a-a<br>->|0a-a<br>6296.393675 50783845.1|0.2|0.101316586|0.00066|-0.00762|-|
|_�→_0.02441|-0.00169||||||
|6b-a<br>-><br>_�→_0.00783|0b-a<br>6297.611741 50793669.5<br>0.00303|0.2|0.101563788|0.00066|0.02425|-|
|7b-a<br>-><br>_�→_0.00003|0b-a<br>6297.611770 50793669.7<br>0.02546|0.2|0.101563797|0.00066|-0.00317|␣|
|8b-a<br>-><br>_�→_0.02443|0b-a<br>6297.611810 50793670.1<br>-0.00094|0.2|0.101563807|0.00066|-0.00777|-|

|-------<br>-------|----<br>----|-------<br>X-RA<br>-------|-------------<br>Y<br>EMISSION <br>-------------|------------<br> SPECTRUM VIA <br>------------|--------<br> FULL SE<br>--------|--------------------------<br>MI-CLASSICAL FORMULATION<br>--------------------------|
|---|---|---|---|---|---|---|
|Tr<br>-------|ansi<br>----|tion<br>-------|Energy<br>(eV)<br>-------------|Energy<br>Wav<br>(cm-1)<br>(<br>------------|elength<br>nm)<br>--------|fosc(FFMIO)<br>--------------------------|
|1a-a|->|0a-a|4243.560625|34226628.2|0.3|0.00000000000264|
|2a-a|->|0a-a|4243.562891|34226646.5|0.3|0.00000000000270|
|3a-a|->|0a-a|4243.563723|34226653.2|0.3|0.00000000000328|
|4a-a|->|0a-a|4243.563845|34226654.2|0.3|0.00000000000163|
|1b-a|->|0b-a|4243.609379|34227021.5|0.3|0.00000000000264|
|2b-a|->|0b-a|4243.611639|34227039.7|0.3|0.00000000000270|
|3b-a|->|0b-a|4243.612467|34227046.4|0.3|0.00000000000327|
|4b-a|->|0b-a|4243.612590|34227047.4|0.3|0.00000000000163|
|5a-a|->|0a-a|6174.919612|49804090.7|0.2|0.00000000000007|
|5b-a|->|0b-a|6176.509051|49816910.3|0.2|0.00000000000006|
|6a-a|->|0a-a|6296.393596|50783844.5|0.2|0.10239197992333|
|7a-a|->|0a-a|6296.393628|50783844.8|0.2|0.10239199025533|
|8a-a|->|0a-a|6296.393675|50783845.1|0.2|0.10239200379726|
|6b-a|->|0b-a|6297.611741|50793669.5|0.2|0.10265622291301|
|7b-a|->|0b-a|6297.611770|50793669.7|0.2|0.10265623313526|
|8b-a|->|0b-a|6297.611810|50793670.1|0.2|0.10265624471656|

|CALCULATIO<br>----------|N OF X-RAY ABSORPTION SPECTRUM<br>------------------------------|||(|continued from previous page)|
|---|---|---|---|---|---|
|Reading in<br>Reading th|tegrals<br>e Dipole integrals|||...<br>... done||
|Calculatin<br>10% done<br>20% done<br>30% done<br>40% done<br>50% done<br>60% done<br>70% done<br>80% done<br>90% done<br>100% done<br>All done i|g the Full-semiclassical Transiti<br>n<br>(<br>105.64 sec)|on momen|t on transiti|on block:0|...|
|----------<br>Using One-<br>----------<br>----------<br>_�→_-------<br>----------<br>_�→_-------|---------------------------------<br>Photon Spectroscopy Tool<br>---------------------------------<br>---------------------------------<br>X-RAY ABSORPTION SPECTRUM VIA <br>---------------------------------|--------<br>--------<br>--------<br> TRANSIT<br>--------|-------------<br>-------------<br>-------------<br>ION ELECTRIC <br>-------------|----<br>----<br>----------<br> DIPOLE MOM<br>----------|-------------------<br>ENTS<br>-------------------|
|Trans<br>_�→_<br>DZ<br>_�→_(au)<br>----------|ition<br>Energy<br>Energy<br>Wav<br>(eV)<br>(cm-1)<br>(<br>---------------------------------|elength <br>nm)<br>--------|fosc(D2)<br>(<br>-------------|D2<br>au**2)<br>----------|DX<br>DY<br>␣<br>(au)<br>(au)<br>␣<br>-------------------|
|_�→_-------||||||
|0b-a<br>-> <br>|45b-a<br>6988.978848 56369921.9<br>|0.2|0.000000000|0.00000|0.00000<br>␣|
|_�→_0.00000|-0.00000|||||
|0b-a<br>->|46b-a<br>6988.978999 56369923.1|0.2|0.000000000|0.00000|0.00000<br>-|
|_�→_0.00000|-0.00000|||||
|0b-a<br>->|47b-a<br>6990.167972 56379512.8|0.2|0.000111632|0.00000|-0.00045<br>␣|
|_�→_0.00053|0.00040|||||
|0b-a<br>->|48b-a<br>6990.168059 56379513.5|0.2|0.000111638|0.00000|-0.00048<br>-|
|_�→_0.00060|0.00026|||||
|0b-a<br>-> <br>|49b-a<br>6990.168100 56379513.8<br>|0.2|0.000111637|0.00000|-0.00047<br>␣|
|_�→_0.00010|-0.00065|||||
|0a-a<br>->|50a-a<br>6992.570956 56398894.2|0.2|0.000000000|0.00000|0.00000<br>␣|
|_�→_0.00000|0.00000|||||
|0b-a<br>->|50b-a<br>6992.689756 56399852.4|0.2|0.000000000|0.00000|-0.00000<br>␣|
|_�→_0.00000|0.00000|||||
|0a-a<br>->|51a-a<br>6995.905926 56425792.5|0.2|0.000037002|0.00000|-0.00036<br>-|
|_�→_0.00006|0.00029|||||
|0a-a<br>->|52a-a<br>6995.906125 56425794.1|0.2|0.000036975|0.00000|0.00006<br>-|
|_�→_0.00046|-0.00003|||||
|0a-a<br>->|53a-a<br>6995.906494 56425797.1|0.2|0.000037064|0.00000|-0.00029<br>-|
|_�→_0.00002|-0.00036|||||
|0a-a<br>->|54a-a<br>6996.058845 56427025.9|0.2|0.000006536|0.00000|0.00010<br>-|
|_�→_0.00009|0.00014|||||
|0a-a<br>->|55a-a<br>6996.059201 56427028.8|0.2|0.000006569|0.00000|0.00016<br>␣|
|_�→_0.00010|-0.00005|||||
|0a-a<br>->|56a-a<br>6996.05931156427029.7|0.2|0.000006619|0.00000|-0.00004<br>␣|
|<br>_�→_0.00014|<br> <br>0.00013|||||
|0b-a<br>-> <br>_�→_0.00015|51b-a<br>6996.206394 56428216.0<br>-0.00013|0.2|0.000014342|0.00000|0.00021<br>-|

|-------<br>-------|----<br>----|------<br>X-R<br>------|--------------<br>AY ABSORPTION <br>--------------|------------<br> SPECTRUM VIA <br>------------|--------<br> FULL SE<br>--------|--------------------------<br>MI-CLASSICAL FORMULATION<br>--------------------------|
|---|---|---|---|---|---|---|
|Tr<br>-------|ansi<br>----|tion<br>------|Energy<br>(eV)<br>--------------|Energy<br>Wav<br>(cm-1)<br>(<br>------------|elength<br>nm)<br>--------|fosc(FFMIO)<br>--------------------------|
|0b-a|->|45b-a|6988.978848|56369921.9|0.2|0.00000231997701|
|0b-a|->|46b-a|6988.978999|56369923.1|0.2|0.00000232027335|
|0b-a|->|47b-a|6990.167972|56379512.8|0.2|0.00011661916478|
|0b-a|->|48b-a|6990.168059|56379513.5|0.2|0.00011662652902|
|0b-a|->|49b-a|6990.168100|56379513.8|0.2|0.00011662384321|
|0a-a|->|50a-a|6992.570956|56398894.2|0.2|0.00000000000014|
|0b-a|->|50b-a|6992.689756|56399852.4|0.2|0.00000000000008|
|0a-a|->|51a-a|6995.905926|56425792.5|0.2|0.00004544364720|
|0a-a|->|52a-a|6995.906125|56425794.1|0.2|0.00004540088165|
|0a-a|->|53a-a|6995.906494|56425797.1|0.2|0.00004552596978|
|0a-a|->|54a-a|6996.058845|56427025.9|0.2|0.00001087977536|
|0a-a|->|55a-a|6996.059201|56427028.8|0.2|0.00001092658019|
|0a-a|->|56a-a|6996.059311|56427029.7|0.2|0.00001099716202|
|0b-a|->|51b-a|6996.206394|56428216.0|0.2|0.00001669184884|

The program the proceeds to generate the SOC corrected orbitals 

|----<br>XES/<br>----|----<br>XAS <br>----|-------------<br> SPECTRUM WITH<br>-------------|----<br> SPI<br>----|---------<br>N ORBIT C<br>---------|---<br>OUP<br>---|----<br>LING<br>----||||||
|---|---|---|---|---|---|---|---|---|---|---|---|
|Read|ing|the SOC integ|rals|||... d|one|||||
|Form|ing|the SOC Hamil|toni|an||... d|one|||||
|Diag<br>---|onal<br>----|izing the SOC<br>------------|Ham<br>---|iltonian<br>------||... d|one|||||
|SOC <br>|CORR<br>|ECTED OCCUPIE<br>|D OR<br>|BITALS<br>||||||||
|----<br>E[|----<br>0]|-------------<br> = -6987.772|----<br> eV:|------<br> ( -0.512|+<br>|-0.859|*i)||0a>||||
|E[|1]|= -6987.756|eV:|(<br>0.002|+<br>|-1.000|*i)||0b>||||
|E[|2]|= -2744.212|eV:|(<br>0.383|+<br>|-0.924|*i)||1a>||||
|E[|3]|= -2744.209|eV:|( -0.772|+<br>|-0.636|*i)||2a>||||
|E[|4]|= -2744.208|eV:|( -0.952|+|0.307|*i)||3a>||||
|E[|5]|= -2744.208|eV:|( -0.923|+|0.384|*i)||4a>||||
|E[|6]|= -2744.147|eV:|( -0.001|+<br>|-1.000|*i)||1b>||||
|E[|7]|= -2744.144|eV:|(<br>0.001|+<br>|-1.000|*i)||2b>||||
|E[|8]|= -2744.144|eV:|(<br>0.244|+|0.970|*i)||3b>||||
|E[|9]|= -2744.143|eV:|(<br>0.025|+<br>|-1.000|*i)||4b>||||
|E[|10]|=<br>-812.853|eV:|(<br>0.512|+<br>|-0.859|*i)||5a>||||
|E[|11]|=<br>-811.247|eV:|(<br>0.163|+|0.987|*i)||5b>||||
|E[|12]|=<br>-698.833|eV:|(<br>0.548|+<br>|-0.181|*i)||6a>|(<br>0.155|+<br>-0.009 *i)||7a> ( ␣|
|_�→_0.|177|+<br>0.568 *i)|||8a> ( -0.|534|+<br>-0|.000|*i)||7b>|||
|E[|13]|=<br>-698.431|eV:|(<br>0.072|+<br>|-0.139|*i)||6a>|( -0.275|+<br>0.529 *i)||7a> ( ␣|
|_�→_0.|393|+<br>-0.388 *i)|||6b> (<br>0.|392|+<br>0|.394|*i)||8b>|||
|E[|14]|=<br>-687.512|eV:|( -0.671|+|0.134|*i)||6a>|( -0.165|+<br>0.082 *i)||7a> ( ␣|
|_�→_0.|150|+<br>0.689 *i)|||8a>||||||||
|E[|15]|=<br>-687.067|eV:|( -0.092|+|0.176|*i)||6a>|(<br>0.350|+<br>-0.673 *i)||7a> ( ␣|
|_�→_0.|309|+<br>-0.305 *i)|||6b> (<br>0.|308|+<br>0|.310|*i)||8b>|||
|E[|16]|=<br>-686.654|eV:|( -0.349|+|0.116|*i)||6a>|( -0.113|+<br>-0.362 *i)||8a> ( -|
|_�→_0.|837|+<br>-0.000 *i)|||7b>||||||||
|E[|17]|=<br>-686.266|eV:|(<br>0.500|+|0.493|*i)||6b>|(<br>0.499|+<br>-0.501 *i)||8b>|

in following all spectra are recomputed in the OPS framework in the presence of SOC 

Generating transition densities between SOC_Corrected_Orbitals 

... done 

|CALCULATION OF SOC C<br>--------------------|ORRECTED X-RAY <br>---------------|EMISSION SPECTRUM<br>-------------------||(continu|ed from previous page)|
|---|---|---|---|---|---|
|Reading integrals<br>Reading the Dipole i|ntegrals||...<br>...|done||
|Calculating the Full<br>|-semiclassical|Transition moment o|n transition b|lock:0|...|
|10% done<br>20% done<br>30% done<br>40% done<br>50% done<br>60% done<br>70% done<br>80% done<br>90%done||||||
|<br>100% done<br>All done in<br>(<br>--------------------|58.75 sec)<br>---------------|-------------------|--------------|||
|Using One-Photon Spe<br>--------------------<br>--------------------<br>_�→_-----------<br>SPIN-ORBIT X-RAY<br>--------------------|ctroscopy Tool<br>---------------<br>---------------<br>EMISSION SPEC<br>---------------|-------------------<br>-------------------<br>TRUM VIA TRANSITION <br>-------------------|--------------<br>--------------<br> ELECTRIC DIPO<br>--------------|----------<br>LE MOMENTS<br>----------|---------------<br><br>---------------|
|_�→_-----------||||||
|Transition<br>_�→_<br>|DZ||Energy|Energy<br>Wavelength|fosc(D2)|D2||DX|<br>|DY|␣|
|_�→_<br>(au)<br>--------------------|(eV)<br>---------------|(cm-1)<br>(nm)<br>-------------------|(<br>--------------|au**2)<br>----------|(au)<br>(au)␣<br>---------------|
|_�→_-----------<br>2-a<br>-><br>0-a|4243.560625|34226628.2<br>0.3|0.000000000|0.00000|0.00000<br>␣|
|_�→_0.00000<br>0.00000||||||
|2-a<br>-><br>1-a|4243.544569|34226498.7<br>0.3|0.000000000|0.00000|0.00000<br>␣|
|_�→_0.00000<br>0.00000||||||
|3-a<br>-><br>0-a|4243.562891|34226646.5<br>0.3|0.000000000|0.00000|0.00000<br>␣|
|_�→_0.00000<br>0.00000||||||
|3-a<br>-><br>1-a|4243.546835|34226517.0<br>0.3|0.000000000|0.00000|0.00000<br>␣|
|_�→_0.00000<br>0.00000||||||
|4-a<br>-><br>0-a<br><br>|4243.563723|34226653.2<br>0.3|0.000000000|0.00000|0.00000<br>␣|
|_�→_0.00000<br>0.00000<br>4-a<br>-><br>1-a<br><br>|4243.547667|34226523.7<br>0.3|0.000000000|0.00000|0.00000<br>␣|
|_�→_0.00000<br>0.00000||||||
|5-a<br>-><br>0-a|4243.563845|34226654.2<br>0.3|0.000000000|0.00000|0.00000<br>␣|
|_�→_0.00000<br>0.00000||||||
|5-a<br>-><br>1-a|4243.547790|34226524.7<br>0.3|0.000000000|0.00000|0.00000<br>␣|
|_�→_0.00000<br>0.00000||||||
|6-a<br>-><br>0-a|4243.625435|34227151.0<br>0.3|0.000000000|0.00000|0.00000<br>␣|
|_�→_0.00000<br>0.00000||||||
|6-a<br>-><br>1-a|4243.609379|34227021.5<br>0.3|0.000000000|0.00000|0.00000<br>␣|
|_�→_0.00000<br>0.00000||||||
|7-a<br>-><br>0-a|4243.627694|34227169.2<br>0.3|0.000000000|0.00000|0.00000<br>␣|
|_�→_0.00000<br>0.00000||||||
|7-a<br>-><br>1-a|4243.611639|34227039.7<br>0.3|0.000000000|0.00000|0.00000<br>␣|
|_�→_0.00000<br>0.00000||||||
|8-a<br>-><br>0-a|4243.628523|34227175.9<br>0.3|0.000000000|0.00000|0.00000<br>␣|
|_�→_0.00000<br>0.00000||||||
|8-a<br>-><br>1-a<br><br>|4243.612467|34227046.4<br>0.3|0.000000000|0.00000|0.00000<br>␣|
|_�→_0.00000<br>0.00000<br>9-a<br>-><br>0-a|4243.628646|34227176.9<br>0.3|0.000000000|0.00000|0.00000<br>␣|

|_�→_0.00000|0.00000||||(continu|ed from previo|us page)|
|---|---|---|---|---|---|---|---|
|9-a|-><br>1-a|4243.612590 34227047.4|0.3|0.000000000|0.00000|0.00000|␣|
|_�→_0.00000|0.00000|||||||
|10-a|-><br>0-a|6174.919612 49804090.7|0.2|0.000000000|0.00000|0.00000|␣|
|_�→_0.00000|0.00000|||||||
|10-a|-><br>1-a|6174.903556 49803961.2|0.2|0.000000000|0.00000|0.00000|␣|
|_�→_0.00000|0.00000|||||||
|11-a|-><br>0-a|6176.525107 49817039.8|0.2|0.000000000|0.00000|0.00000|␣|
|_�→_0.00000|0.00000|||||||
|11-a|-><br>1-a|6176.509051 49816910.3|0.2|0.000000000|0.00000|0.00000|␣|
|_�→_0.00000|0.00000|||||||
|12-a|-><br>0-a|6288.939050 50723719.5|0.2|0.072768392|0.00047|0.01537|␣|
|_�→_0.01537|0.00000|||||||
|12-a|-><br>1-a|6288.922994 50723590.0|0.2|0.029738152|0.00019|0.00000|␣|
|_�→_0.00000|0.01389|||||||
|13-a|-><br>0-a|6289.340683 50726958.9|0.2|0.039112694|0.00025|0.00000|␣|
|_�→_0.00000|0.01593|||||||
|13-a|-><br>1-a|6289.324627 50726829.4|0.2|0.063473047|0.00041|0.01435|␣|
|_�→_0.01435|0.00000|||||||
|14-a|-><br>0-a|6300.260175 50815030.6|0.2|0.100751569|0.00065|0.01807|␣|
|_�→_0.01807|0.00000|||||||

and so on for the rest of the spectra tables 

All Spectra are generated using orca_mapspc with [Options] for XAS, XES, XASFFMIO and XESSFFMIO, including electric dipole (ED), with full field matter interaction operator (FFMIO) with and without SOC: 

orca_mapspc FileName.out [Options] -x06000 -x18000 -w2.0 -n10000 

The computed XAS spectra in the electric dipole approximation EDA, and employing the FFMIO semicalssical operator with and wthout SOC are shown in Figure Fig. 5.73. 

Fig. 5.73: Comparison of the calculated SGS-DFT Fe K-edge XAS spectra of [ _FeCl_ 4]<sup>1</sup><sup>_−_</sup> . within the EDA (blue) and FFMIO (red) approximations. 

In following the computed _Kα_ : Mainline XES spectra employing the FFMIO semicalssical operator with and wthout SOC are shown in Figure Fig. 5.74. In the case of SOC one observes explicitely the SOC splitting owning to the 2p core-hole in the 2p _→_ Fe 1 _s_ (Mainline XES) electron decay process. 

Fig. 5.74: Comparison of the calculated SGS-DFT _Kα_ : Mainline XES spectra of [ _FeCl_ 4]<sup>1</sup><sup>_−_</sup> . employing the FFMIO semicalssical operator with SOC (red) and without SOC (blue) corrections. 

in this state to orbital approach where in principle every orbital excitation constitute a state withing the SGS-DFT framework, in the same calculation setup, one also obtains in addition all accesible electron decay processes. This means that in addition to the 

_Kβ_ 1 _,_ 3 : Fe 3 _p →_ Fe 1 _s_ (Mainline XES) as well as the _Kβ_ 2 _,_ 5 / _Kβ_<sup>_′_</sup> : (Cl 2 _p_ + Fe 3 _d_ ) _→_ Fe 1 _s_ (VtC-XES) maybe accessed as is shown in Figure Fig. 5.75. 

Fig. 5.75: Calculated SGS-DFT _Kβ_ : Mainline XES (red) and VtC XES (blue) spectra of [ _FeCl_ 4]<sup>1</sup><sup>_−_</sup> . employing the FFMIO semicalssical operator with SOC corrections 

In the same framework one can also compute Simple RIXS spectra in the Direct RIXS fashion… To become available in the next minor release. For more information about the RIXS spectra theory and generation please have a look in section: _Resonant Inelastic Scattering Spectroscopy_ 

The entire keyword setup in the %xes block of SCF-XES or SSS-DFT method is given below 

%xes 

#------------------------------# Core Orbital Definitions #------------------------------CoreOrb 0,0 # list of core orbitals (alpha,-beta) OrbOp 0,1 # operators for core-orbitals (0=alpha,1=beta) CoreOrbSOC 0,1 # core orbitals for SOC calculations #------------------------------# RIXS Orbital Definitions #------------------------------RIXSOrb 6,7,8,6,7,8 # RIXS final orbitals RIXSOrbOp 0,0,0,1,1,1 # operators for these orbitals RIXSOrbSOC 12,13,14,15,16,17 # same for SOC #------------------------------# Virtual Orbital Definitions #------------------------------MaxNVirt 200 #max number of virtual Orbitals #------------------------------# Spectroscopic Properties #------------------------------DoXAS true # Do calculate XAS spectra in addition to XES DoSOC true # Do calculate SOC corrected spectra DoRIXS true # Do calculate RIXS spectra #------------------------------# Spectra Intensities 

#------------------------------DoDipoleLength true # Calculate Spectra in Electric Dipole EDA (Length/Velocity) DoFullSemiclassical true # Calculate Spectra in Semiclassical FFMIO framework end 

### ℹ **Note** 

It is in general not recomended to compute X-ray spectra with complex multiplet structure via the SGS-DFT approach. This involves e.g. metal L/M-edge XAS spectra, _Kα_ : Fe 2 _p →_ Fe 1 _s_ and _Kβ_ 1 _,_ 3 : Fe 3 _p →_ Fe 1 _s_ (Mainline XES) as well as RIXS spectra. The computation of such spectroscopic problem is preferably tackled on the basis of wavefunction methodologies: 

- ROCIS and CASCI/RASCI (in combination with NEVPT2) or multirefernce approaches (e.g. MREOMCC) and MCRPA are able to tackle a variety of such complex spectroscopes, see discussions in _Transition Metal L-Edges with ROCIS or DFT/ROCIS_ , _Resonant Inelastic Scattering Spectroscopy_ , _Core Excited Spectra: CAS-CI/RAS-CI XES_ , _Excited States via MCRPA_ 

- In a similar framework TD-DFT has been proven instrumental in computing metal and ligand K-edge spectra, see discussions in _Excited States via RPA, CIS, TD-DFT and SF-TDA_ . 

- Core level spectroscopy spectra (presently Metal/Ligand K-edge XAS) can also be computed with couplecluster (EOM-CC, STEOM-CC) methods see discussions in _Core-Level Spectroscopy with Coupled Cluster Methods_ 

**CHAPTER SIX** 

# **MULTISCALE SIMULATIONS** 

