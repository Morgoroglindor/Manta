# **5.28 Broken-Symmetry Wavefunctions and Exchange Couplings** 

A popular way to estimate the phenomenological parameter _J_ AB that enters the Heisenberg–Dirac–van Vleck Hamiltonian which parameterizes the interaction between two spin systems is the “broken-symmetry” formalism. The 

phenomenological Hamiltonian is: 

<!-- Start of picture text -->
H HDvV =  − 2 J AB ⃗S A ⃗S B (5.192)<br><!-- End of picture text -->

It is easy to show that such a Hamiltonian leads to a “ladder” of spin states from _S_ = _S_ A + _S_ B down to _S_ = _|S_ A _− S_ B _|_ . If the parameter _J_ AB is positive the systems “A” and “B” are said to be _ferromagnetically_ coupled because the highest spin-state is lowest in energy while in the case that _J_ AB is negative the coupling is _antiferromagnetic_ and the lowest spin state is lowest in energy. 

In the broken symmetry formalism one tries to obtain a wavefunction that breaks spatial (and spin) symmetry. It may be thought of as a “poor man’s MC-SCF” that simulates a multideterminantal character within a single determinant framework. Much could be said about the theoretical advantages, disadvantages, problems and assumptions that underly this approach. Here, we only want to show how this formalism is applied within ORCA. 

For _N_ A unpaired electrons localized on “site A” and _N_ B unpaired electrons localized on a “site B” one can calculate the parameter _J_ AB from two separate spin-unrestricted SCF calculations: (a) the calculation for the high-spin state <u>(</u> _N_ A+ _N_ B) <u>(</u> _N_ A _−N_ B) with _S_ = 2 and (b) the “broken symmetry” calculation with _MS_ = 2 that features _N_ A spin-up electrons that are quasi-localized on “site A” and _N_ B spin-down electrons that are quasi-localized on “site B”. Several formalisms exist to extract _J_ AB: [810, 811, 812, 813, 814, 815]. 

<!-- Start of picture text -->
J AB =  − ( E HS  − E BS) (5.193)<br>( S A +  S B) 2<br><!-- End of picture text -->

<!-- Start of picture text -->
( E HS  − E BS)<br>J AB =  − (5.194)<br>( S A +  S B) ( S A +  S B + 1)<br>( E HS  − E BS)<br>J AB =  − (5.195)<br>⟨S 2 ⟩ HS  −⟨S 2 ⟩ BS<br><!-- End of picture text -->

We prefer the last definition (Eq. (5.195)) because it is approximately valid over the whole coupling strength regime while the first equation implies the weak coupling limit and the second the strong coupling limit. 

In order to apply the broken symmetry formalism use: 

%scf BrokenSym NA,NB end 

The program will then go through a number of steps. Essentially it computes an energy and wavefunction for the high-spin state, localizes the orbitals and reconverges to the broken symmetry state. 

� **Caution** 

Make sure that in your input coordinates “site A” is the site that contains the larger number of unpaired electrons! 

Most often the formalism is applied to spin coupling in transition metal complexes or metal-radical coupling or to the calculation of the potential energy surfaces in the case of homolytic bond cleavage. In general, hybrid DFT methods appear to give reasonable semiquantitative results for the experimentally observed splittings. 

As an example consider the following simple calculation of the singlet–triplet splitting in a stretched Li2 molecule: 

_# # Example of a broken symmetry calculation #_ ! B3LYP DEF2-SVP TightSCF %scf BrokenSym 1,1 end * xyz 0 3 Li 0 0 0 Li 0 0 4 * 

There is a second mechanism for generating broken-symmetry solutions in ORCA. This mechanism uses the individual spin densities and is invoked with the keywords FlipSpin and FinalMs. The strategy is to exchange the _α_ and _β_ spin blocks of the density on certain user-defined centers after converging the high-spin wavefunction. With this method arbitrary spin topologies should be accessible. The use is simple: 

_# # Example of a broken symmetry calculation using the "FlipSpin" feature #_ ! B3LYP DEF2-SVP TightSCF %scf FlipSpin 1 # Flip spin is a vector and you can give a list of atoms # on which you want to have the spin flipped. For example # FlipSpin 17,38,56 # REMEMBER: counting starts at atom 0! FinalMs 0 # The desired Ms value of the broken symmetry determinant. # This value MUST be given since the program cannot determine it by itself. end * xyz 0 3 Li 0 0 0 Li 0 0 4 * 

Finally, you may attempt to break the symmetry by using the SCF stability analysis feature (see Section _SCF Stability Analysis_ ). The ground spin state can be obtained by diagonalizing the above spin Hamiltonian through **ORCA-ECA** utility (see _orca_eca_ ). 

## **5.28.1 Approximate Spin Projection Method** 

The approximate spin projection (AP) method, proposed by Yamaguchi and co-workers, is a technique to remove the spin contamination from exchange coupling constants.[814, 816, 817] In this scheme, the energy of a system is given by 

<!-- Start of picture text -->
E AP =  αE BS  − ( α − 1)  E HS (5.196)<br><!-- End of picture text -->

The parameter _α_ is calculated as 

<!-- Start of picture text -->
α  = S HS � S HS + 1� − SZ BS � SZ BS + 1 � (5.197)<br>⟨ S ˆ2 ⟩ HS −⟨ S ˆ2 ⟩ BS<br><!-- End of picture text -->

Here, _SZ_<sup>BSis the</sup><sup>_z_-component of the total spin for the BS state (</sup><sup>_S_</sup> _Z_<sup>BS= (</sup><sup>_Nα −Nβ_)/2).Alternatively, one can adopt</sup> Noodleman’s scheme,[812] where _α_ is calculated as follows 

<!-- Start of picture text -->
α  = S HS � S HS + 1� − SZ BS � SZ BS + 1 � (5.198)<br>( S HS ) 2<br><!-- End of picture text -->

or Ruiz’s scheme,[818] with _α_ equal to 

<!-- Start of picture text -->
α  = S HS � S HS + 1� − SZ BS � SZ BS + 1 � (5.199)<br>S HS ( S HS + 1)<br><!-- End of picture text -->

The AP method is requested via the tag APMethod in the %scf block: 

%scf BrokenSym NA,NB APMethod 3 # 1 = Noodleman # 2 = Ruiz # 3 = Yamaguchi end 

The default is APMethod 0, which corresponds to a normal BS calculation. Yamaguchi’s AP method is available for single point energy calculations and geometry optimizations. If we run a geometry optimization in the context of Yamaguchi’s AP method, then, the gradient of equation (5.196) w.r.t a nuclear displacement _X_ reads as 

<!-- Start of picture text -->
∂E AP =  α ∂E BS (5.200)<br>∂X ∂X − ( α − 1) ∂E ∂X HS + ∂X ∂α ( E BS  − E HS)<br><!-- End of picture text -->

The last term contains the derivative _∂X_<sup>_<u>∂α</u>_.ORCA uses the formalism proposed by Saito and Thiel,which involves</sup> solving the CP-SCF equations in each geometry optimization cycle.[819] The cost of such a calculation is higher than using Noodleman’s or Ruiz’s schemes, where _∂X_<sup>_<u>∂α</u>_= 0.</sup> 

