# **5.29 Decomposition of the Magnetic Exchange Coupling** 

The Decomposition method ([820, 821, 822, 823]) aims to extract the main physical contributions to the magnetic exchange coupling _Jab_ between two magnetic sites _A_ and _B_ based on successive relaxation of high-spin (HS) and broken symmetry determinants. The present implementation in ORCA refers to systems involving two magnetic centres and is based on the use of the Yamaguchi formula. For systems involving more centres, the Yamaguchi formula is invalid, and the decomposition implies a different strategy for which an input file generator to perform the decomposition with ORCA is available here.([824, 825]) 

Based on the Heisenberg-Dirac-van Vleck Hamiltonian, 

<!-- Start of picture text -->
H HDvV =  − 2 JAB⃗SA⃗SB<br><!-- End of picture text -->

magnetic exchange coupling may be decomposed into three main physical contributions: i) the ferromagnetic direct exchange _J_ 0 between the magnetic centres, ii) the antiferromagnetic kinetic exchange contribution ∆ _J_ KE reflecting the relaxation of the magnetic centres in the low-spin state, and iii) the spin polarisation effects ∆ _J_ SP which corresponds to the differential response of the core (non-magnetic) orbitals in the HS and BS determinants and which may be ferro- or antiferromagnetic, depending on the system. 

To extract these contributions from DFT or HF calculations, a set of starting orbital is obtained from an HS state calculation, either in the restricted open-shell formalism (HS.RO) or the quasi-restricted open-shell formalism (HS.qRO). This defines a set of doubly occupied molecular orbitals and a set of singly-occupied orbitals (SOMOs) according to the number of unpaired electrons. The SOMOs are then localised using by default the Pipek-Mezey method resulting in a set of localised magnetic orbitals. By flipping the spin of the electrons associated with one centre, a first BS determinant is obtained for which the energy is computed without optimising any orbital (BS.NOpt). Using the HS.RO and BS.NOpt determinants, the first direct exchange contribution may be calculated as, 

<!-- Start of picture text -->
E HS.RO  − E BS.NOpt<br>J 0 =  −<br>⟨S 2 ⟩ HS.RO  −⟨S 2 ⟩ BS.NOpt<br><!-- End of picture text -->

Or with the HS.qRO, 

<!-- Start of picture text -->
E HS.qRO  − E BS.NOpt<br>J 0 =  −<br>⟨S 2 ⟩ HS.qRO  −⟨S 2 ⟩ BS.NOpt<br><!-- End of picture text -->

To compute the second kinetic exchange contribution, from the BS.NOpt determinant, magnetic orbitals are relaxed in the field of the frozen core (non-magnetic) orbitals, resulting in a new BS frozen core determinant (BS.FC). Using the BS.FC and HS.RO or HS.qRO determinants and retrieving the direct exchange contribution, the kinetic exchange may be computed, 

<!-- Start of picture text -->
E HS.(q)RO  − E BS.FC<br>∆ J KE =  − − J 0<br>⟨S 2 ⟩ HS.(q)RO  −⟨S 2 ⟩ BS.FC<br><!-- End of picture text -->

The contribution from the spin polarisation effects is computed by allowing the relaxation of the core orbitals while keeping the magnetic orbitals frozen (FM) from the HS.RO/HS.qRO and the BS.NOpt determinants, resulting in the HS.FM and BS.FM determinants, respectively. Using these two new determinants and retrieving the direct exchange contribution, the spin polarisation effects may be evaluated as, 

<!-- Start of picture text -->
E HS.FM − E BS.FM<br>∆ J SP =  − − J 0<br>⟨S 2 ⟩ HS.(q)RO  −⟨S 2 ⟩ BS.Nopt<br><!-- End of picture text -->

In addition to the usual use of the Yamaguchi formula with fully relaxed HS and BS determinants, the magnetic exchange coupling may be evaluated by summing these three contributions up, the so-called Recomposition method, 

_J_ Σ = _J_ 0 + ∆ _J_ KE + ∆ _J_ SP 

In order to use the decomposition: 

%scf DecompositionPath NA,NB end 

with NA and NB the number of unpaired eletrons in the sites _A_ and _B_ , respectively. The program will then go through several steps to perform the decomposition as described above. To use the HS.RO as reference definition of the orbitals, HFTyp=ROHF must be used whilst, for HS.qRO, it must be HFTyp=UHF. 

� **Caution** 

Make sure that in your input coordinates “site A” is the site that contains the larger number of unpaired electrons! 

