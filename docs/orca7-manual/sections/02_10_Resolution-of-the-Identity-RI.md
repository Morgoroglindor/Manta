# **2.10 Resolution-of-the-Identity (RI)** 

Resolution-of-the-identity (RI), also known as density fitting, provides an efficient and well-established way to accelerate Coulomb and exchange calculations.[111, 112, 113, 114, 115, 116, 117] Different approximations are available for the Coulomb and Hartree-Fock exchange contributions (cf. _Hartree-Fock_ and _Hybrid DFT_ ). The available choices include _RI-J_ , _Split-RI-J_ , _RIJONX_ , _RI-JK_ , and _RIJCOSX_ . 

### � **Some Notes on RI in ORCA** 

- Any RI approximation requires the choice of a sufficiently large _auxiliary basis set_ . 

- _Split-RI-J_ using the def2/J auxiliary basis is the default for _non-hybrid DFT_ . 

- _RIJCOSX_ using the def2/J auxiliary basis is the default for _hybrid DFT_ . 

- When _scalar relativistic Hamiltonians_ are used with all-electron basis sets, then SARC/J can be chosen as a general-purpose _auxiliary basis set_ . Other choices are documented in the _basis sets section_ . 

- The usage of RI is generally recommended as the introduced error is very small. The speedup further enables the usage of larger _basis sets_ for large systems which will improve the results significantly. 

- The default usage of RI approximations can be disabled by the !NoRI keyword (not recommended!). 

- If you do not want to depend on the RI approximation, a reasonable yet inconvenient approach is to converge a RI-J calculation and then take the resulting orbitals as initial guess for a calculation with exact Coulomb term. This should converge within a few cycles and the total execution time should still be lower than just converging the calculation directly with exact Coulomb treatment. 

## **2.10.1 RI-J** 

### ℹ **Note** 

This is the default for non-hybrid DFT! Can be turned off by using !NoRI. 

A very useful approximation that greatly speeds up DFT calculations unless the molecule gets very large is the so called “RI-approximation” 

RI stands for “Resolution of the identity”. In short, charge distributions arising from _products of basis functions_ are approximated by a linear combination of _auxiliary basis functions_ . 

<!-- Start of picture text -->
ϕi  ( ⃗r )  ϕj  ( ⃗r )  ≈ � c ij k ηk ( r ) (2.23)<br>k<br><!-- End of picture text -->

There are a variety of different possibilities to determine the expansion coefficients _c_<sup>_ij_</sup> _k_<sup>.Awhileago,Almlöfand</sup> coworkers [118] have shown that for the approximation of electron repulsion integrals, the best choice is to minimize the _residual repulsion_ . 

### ℹ **Note** 

The basic theory behind the RI method has been known for a long time and since at least the late sixties, methods similar to the RI approximation have been used — mainly in the context of “approximate ab initio methods” such as LEDO, PDDO, and MADO, but also in density functional theory in the mid and late seventies by Baerends, Dunlap, and others [111, 112, 113, 114] 

Define: 

<!-- Start of picture text -->
Rij ≡ ϕi  ( ⃗r )  ϕj  ( ⃗r )  − � c ij k ηk  ( ⃗r ) (2.24)<br>k<br><!-- End of picture text -->

and 

<!-- Start of picture text -->
1<br>Tij = Rij  ( ⃗r ) (2.25)<br>�� |⃗r −⃗r ′ | Rij  ( ⃗r )  d 3 rd 3 r′<br><!-- End of picture text -->

Determining the coefficients that minimize _Tij_ leads to 

<!-- Start of picture text -->
c ij =  V − 1 t ij (2.26)<br><!-- End of picture text -->

where: 

<!-- Start of picture text -->
t ij k = � ϕiϕj �� r 12 − 1�� ηk � (2.27)<br>Vij = � ηi �� r 12 − 1�� ηj � (2.28)<br><!-- End of picture text -->

Thus, an ordinary two-electron integral becomes 

<!-- Start of picture text -->
� ϕiϕj �� r 12 − 1�� ϕkϕl � ≈ � c ij p ckl q Vpq<br>p,q<br>=<br>� Vpq � � V − 1� pr t r ij � � V − 1� qs t s kl (2.29)<br>p,q r s<br>=<br>� � V − 1� rs t r ijtkl s<br>r,s<br><!-- End of picture text -->

and the total Coulomb energy becomes 

<!-- Start of picture text -->
EJ = � � PijPkl � ϕiϕj �� r 12 − 1�� ϕkϕl �<br>i,j k,l<br>≈<br>� � PijPkl � � V − 1� rs t r ijt s kl<br>i,j k,l r,s (2.30)<br>= � � V − 1� rs � Pijtr ij � Pklt kl s<br>r,s i,j k,l<br>� �� � � �� �<br>X r X s<br><!-- End of picture text -->

### where **P** is the total density matrix. 

In a similar way, the Coulomb contribution to the Kohn-Sham matrix is calculated. There are substantial advantages from this approximation: the quantities to be stored are the matrix **V**<sup>_−_1</sup> — which depends only on two indices — and the three-index auxiliary integrals _t_<sup>_ij_</sup> _r_<sup>.This leads to a tremendous reduction of storage requirements compared to a</sup> four-index list of repulsion integrals. In addition, the two- and three-index electron repulsion integrals are easier to compute than the four-index integrals, leading to further reductions in processing time. Furthermore, the Coulomb energy and the Kohn-Sham matrix contributions can be quickly assembled by simple vector/matrix operations, leading to large time savings. This arises because each auxiliary basis function _ηk_ ( _⃗r_ ) appears in the expansion of many charge distributions _ϕi_ ( _⃗r_ ) _ϕj_ ( _⃗r_ ). Unfortunately, a similar strategy is less easily applied (or, at least, with less benefit) to the Hartree-Fock exchange term. 

If the auxiliary basis set _{η}_ is large enough, the approximation is also highly accurate. Since any DFT procedure already has a certain, sometimes sizable, error from the noise in the numerical integration of the XC part, it might be argued that a similarly large error in the Coulomb part is perfectly acceptable without affecting the overall accuracy of the calculation much. Furthermore, the errors introduced by the RI method are usually much smaller than the errors in the calculation due to basis set incompleteness. It is therefore recommended to use the RI procedure for pure DFs. However, one should probably not directly mix absolute total energies obtained from RI and non-RI calculations as the error in the total energy accumulates and will rise with increased molecular size, while the errors in the relative energies will tend to cancel. 

There are several choices for auxiliary basis sets described in the next section, which depend on the choice of the primary GTO basis set used to expand the molecular orbitals<sup>1</sup> . The RI procedure requires the inversion of the auxiliary basis metric **V** , which is often the most expensive matrix operation in the calculation, due to the O(N<sup>3</sup> ) scaling and the large size of the auxiliary basis. However, in ORCA this is done via an efficient Cholesky decomposition, which is only performed once during the startup phase of a single point caclulation. Hence, this step is usually of no concern in practice. 

In ORCA, the RI approximation is toggled by the input 

%method RI on # do use the RI-J approximation off # do not use the RI-J approximation end 

### ℹ **Note** 

If you use RI, you _must_ specify an auxiliary basis set (in the %basis section or using the appropriate simple keyword) or use the !AutoAux simple keyword. 

## **2.10.2 Split-RI-J** 

Split-RI-J is an improved implementation of the RI-J algorithm. It yields the same Coulomb energy as the standard RI-algorithm, but is significantly faster if the basis set contains many high angular momentum functions (d-, f-, g- functions). For small basis sets, there is virtually no difference between the two algorithms, except that Split-RI-J uses more memory than standard RI. However, calculations with ca. 2000 basis functions only need about an extra 13 MB for Split-RI-J, which is a trivial requirement on present-day hardware. 

The Split-RI-J algorithm is invoked with the !Split-RI-J simple keyword. 

> 1 It probably should be noted that a slightly awkward step in the procedure is the inversion of the auxiliary integral matrix V, which can easily become very large. Matrix inversion is an _O_ ( _N_<sup>3</sup> ) process such that for large molecules, this step takes some real time. However, in ORCA, this is only done once during the calculation, whereas other programs that constrain the fit to also exactly reproduce the number of electrons perform a similar process each iteration. A Cholesky decomposition is used instead of an explicit matrix inversion, avoiding an unnecessary bottleneck in the solution of the linear equation system. 

### ℹ **Note** 

- The Split-RI-J algorithm is the default if RI is turned on via !RI. If you do not want to use Split-RI-J, please also use the keyword !NoSplit-RI-J 

## **2.10.3 RIJONX** 

Alternatively, the RI method can be used for the Coulomb term and the standard treatment for the exchange term. This method is called RIJONX since the exchange term should tend towards linear scaling for large molecules. RIJONX can be invoked via the !RIJONX keyword for Hartree-Fock and hybrid DFT calculations. 

##### ! HF RIJONX 

The requirements for the auxiliary basis are the same as for the normal RI-J method. 

## **2.10.4 RIJCOSX** 

Frustrated by the large difference in execution times between pure and hybrid functionals, we have been motivated to study approximations to the Hartree-Fock exchange term. The method that we have finally come up with is called the “chain of spheres” COSX approximation and may be thought of as a variant of the pseudo-spectral philosophy. Essentially, in performing two electron integrals, the first integration is done numerically on a grid and the second (involving the Coulomb singularity) is done analytically. For algorithmic and theoretical details see Refs. [119] and [120]. Upon combining this treatment with the _Split-RI-J_ method for the Coulomb term (thus, a Coulomb fitting basis is needed!), we have designed the RIJCOSX approximation that can be used to accelerate Hartree-Fock and hybrid DFT calculations. Note that this introduces another grid on top of the DFT integration grid which is usually significantly smaller. 

### ℹ **Note** 

- RIJCOSX is the default for hybrid DFT (and can be turned off using !NoCOSX), but it is not enabled by default for Hartree-Fock calculations. 

In particular for large and accurate basis sets, the speedups obtained in this way are very large - we have observed up to a factor of sixty! The procedure is essentially linear scaling such that large and accurate calculations become possible with high efficiency. The RIJCOSX approximation is basically available throughout the program. The default errors are on the order of 0.05 _±_ 0.1 kcal mol<sup>_−_1</sup> or less in the total energies as well as in energy differences and can be made smaller with larger than the default grids or by running the final SCF cycle without this approximation. The impact on bond distances is a fraction of a pm, angles are better than a few tenth of a degree and soft dihedral angles are good to about 1 degree. To the limited extent to which it has been tested, vibrational frequencies are roughly good to 0.1 wavenumbers with the default settings. 

The aim of this approximation is to efficiently compute the elements of exchange-type matrices as described in refs. [119, 120]: 

<!-- Start of picture text -->
Kµν = � Pκτ ( µκ|ντ ) (2.31)<br>κτ<br><!-- End of picture text -->

where **P** is some kind of density-type matrix (not necessarily symmetric) and the two-electron integrals are defined over the basis set _{φ}_ by: 

<!-- Start of picture text -->
( µκ|ντ ) = µ ( r 1) κ ( r 1) ν ( r 2) τ ( r 2) r 12 − 1 d r 1 d r 2 (2.32)<br>�<br><!-- End of picture text -->

The approximation pursued here can be written as follows: 

<!-- Start of picture text -->
Kµν ≈ � Xµg � Aυτ ( r g ) � Pκτ Xκg (2.33)<br>g τ κ<br><!-- End of picture text -->

Here, the index _g_ refers to grid points **r** _g_ and: 

<!-- Start of picture text -->
Xκg =  wg 1/2 κ ( r g ) (2.34)<br><!-- End of picture text -->

<!-- Start of picture text -->
Aυτ ( r g ) = (2.35)<br>� ν| r (  − r ) τ r ( g r | ) d r<br><!-- End of picture text -->

where _wg_ denotes the grid weights. Thus, the first integration is carried out numerically and the second one analytically. Note that this destroys the Hermitian character of the two-electron integrals. 

Equation (2.33) is perhaps best evaluated in three steps: 

<!-- Start of picture text -->
Fτg = ( PX ) τg (2.36)<br><!-- End of picture text -->

<!-- Start of picture text -->
Gνg = � Aντ ( r g ) Fτg (2.37)<br>τ<br><!-- End of picture text -->

<!-- Start of picture text -->
Kµν = ( XG + ) µν (2.38)<br><!-- End of picture text -->

As such, the equations are very similar to the pseudo-spectral method extensively developed and discussed by Friesner and co-workers since the mid 1980s and commercially available in the Jaguar quantum chemistry package. The main difference at this point is that instead of _Xκg_ there appears a least-square fitting operator _Qκg_ in Friesner’s formulation. Note that an analogue of the fitting procedure has also been implemented in ORCA and — in contrast to Friesner’s pseudo-spectral method — does not need specially optimized grids. The basic idea is to remove the grid errors within the basis set by “fitting” the numerical overlap to the analytical one. Due to its nature, overlap fitting is supposed to work better with larger basis sets. 

### **Basic Usage** 

The RIJCOSX approximation can be invoked by the !RIJCOSX keyword: 

- ! HF RIJCOSX 

By default, RIJCOSX will make use of the def2/J _auxiliary basis set_ . Note that as the requirements for the SCF and correlation fitting bases are quite different an _correlation auxiliary basis set_ has to be defined additionally. This is e.g. the case for _RI-MP2_ or _double-hybrid DFT_ . 

! RI-MP2 def2-TZVPP def2/J def2-TZVPP/C RIJCOSX 

ℹ **Note** 

This is the default for hybrid DFT! The COSX part can be turned off by using the !NoCOSX keyword. 

### **COSX26: An Alternative COSX Implementation** 

The COSX exchange contribution can be evaluated with either the standard implementation or **COSX26** , an optimized implementation that is selected with the simple keyword !COSX26. Both implementations are based on the same semi-numerical exchange approximation described above: one integration is performed on the COSX grid, whereas the Coulomb-potential integrals are evaluated analytically. Combining either implementation with RI-J for the Coulomb term gives RIJCOSX. Thus, COSX26 does **not** define a different electronic-structure approximation or require a different auxiliary basis set. 

COSX26 reorganizes the exchange integral generation, screening, and matrix contractions within the SHARK framework. In particular, the implementation is designed to exploit efficient, blocked matrix operations and to reduce unnecessary work in the construction of the exchange matrix. The same choice of COSX grids, numerical accuracy parameters, overlap fitting (S-fitting), and relevant integral-symmetry settings applies. A request for COSX26 does not change the availability of analytical derivatives or properties, which remains determined by the electronicstructure method and its supported features. 

The implementation is **optional** , and the standard COSX implementation remains the default. It can be requested for a hybrid DFT calculation, for example, as follows: 

- ! B3LYP def2-TZVPP def2/J RIJCOSX COSX26 TightSCF 

- xyzfile 0 1 molecule.xyz 

For Hartree-Fock calculations, where RIJCOSX is not selected by default, both RIJCOSX and COSX26 should be specified: 

- ! RHF def2-TZVPP def2/J RIJCOSX COSX26 TightSCF 

- xyzfile 0 1 molecule.xyz 

### ℹ **Note** 

**Automatic use of the standard COSX implementation in selected steps.** Even when !COSX26 is specified, the program deliberately bypasses COSX26 for the **analytical gradient** , **explicit Hessian** , and **geometricperturbation right-hand-side (GeoPert RHS)** evaluations. Benchmarks showed the existing COSX implementation to be more efficient for these particular tasks. The program therefore uses the standard COSX code for those stages automatically, while COSX26 may still be used for other exchange evaluations in the same calculation. This is a performance choice, **not a restriction on the availability of gradients, Hessians, or response properties** . 

In many calculations COSX26 reduces the time required for exchange evaluation. The gain is not a fixed factor, however, and depends strongly on the size and contraction of the orbital basis, the molecular system, the machine architecture, and parallel execution. In particular, a speedup obtained on a single processor or for a moderate-size system should not be assumed to carry over unchanged to much larger systems or to many MPI processes. For demanding production calculations, it is useful to compare the two implementations for a representative input, using identical grids and convergence thresholds. Because both are numerical exchange algorithms, small differences in energies and derivatives associated with numerical details may occur; numerical accuracy should be assessed with the grid and fitting controls described in the following sections. 

### **RIJCOSX Gradient** 

Given the exchange matrix, the exchange energy is given by (a sum over spin cases is left out here for simplicity): 

<!-- Start of picture text -->
E X = 1 2 � PµνKµν ( P ) (2.39)<br>µν<br><!-- End of picture text -->

An earlier approximation to the gradient of the COSX exchange energy considered only selected derivatives: 

<!-- Start of picture text -->
∂EX ∂Fµg<br>∂λ ≈ 2 � � ∂λ Gνg (2.40)<br>g µν<br><!-- End of picture text -->

with 

<!-- Start of picture text -->
∂Fµg ∂Xµg<br>∂λ =  wg 1/2 � Pκµ ∂λ (2.41)<br>κ<br><!-- End of picture text -->

as published in the original implementation paper [119]. 

The implemented analytical COSX gradient includes the derivatives of all contributions, including grid weights, the overlap-fitting matrices, and the _F_ and _G_ intermediates. This substantially improves the consistency and numerical smoothness of the gradients. The earlier, approximate gradient can be recovered for comparison (not recommended) using: 

%method COSXGradType grad_n UseQGradFit false end 

### **COSX Numerical Grids** 

For expert users, the grid parameters for the exchange grids can be even more finely controlled: 

%method IntAccX Acc1, Acc2, Acc3 GridX Ang1, Ang2, Ang3 end 

There are three grids involved: the smallest grid (Acc1, Ang1) that is used for the initial SCF iterations, the medium grid (Acc2, Ang2) that is used until the end of the SCF and the largest grid (Acc3, Ang3) that is used for the final energy and the gradient evaluations. UseFinalGridX can be used to turn this last grid on or off, though changing this is not generally recommended. More details about the grid constructions can be found in _Numerical Integration Grids_ . 

### **SFitting Parameters** 

To modify the overlap fitting parameters, the following input can be specified: 

%method UseSFitting false # Same as NoSFitting in the simple input # (Default is true) UseQGradFit false # Uses the SCF fitting matrix for gradient calculations # (Default is true) end 

Note that overlap fitting also works for HF and MP2 gradients without specifying any additional keyword. The UseQGradFit parameter uses the same fitting matrix for the gradients as for the energy calculation and is the default behavior. 

### **Partial Contraction Scheme** 

Generally-contracted basis sets can be handled efficiently by using an intermediate partially contracted (pc) atomicorbital basis for the exchange-matrix computation without affecting the results [120]. Depending on the basis set and element type, computational speedups by many orders of magnitude are possible. For testing or benchmark purposes, the K matrix computation can be done in the original basis by using the flag 

%method COSX_PartialContraction false # No intermediate basis for generally contracted shells # (Default is true) end 

### **Restoring Full Symmetry** 

The semi-numerical integration scheme in the default COSX algorithm breaks the permutational symmetry of the two-electron integrals. We have observed that this flaw is often the cause of convergence problems for iterative algorithms, in particular for multi-reference theories [121]. An input option is available to preserve the full eight-fold permutational symmetry of the two-electron integrals: 

%method COSX_IntSymmetry Full # Fully symmetrized integrals Standard # Original COSX algorithm end 

The full-symmetrization algorithm often improves the numerical stability and is enabled by default for TRAHCASSCF and CASSCF linear-response calculations. However, the full-symmetrization algorithm may come with additional costs that depend on the number of **F** intermediates. The number of **F** intermediates depends on the symmetry of the density matrix (symmetric (S), anti-symmetric (A), and non-symmetric (N)) and whether overlap fitting is employed, as summarized in the table below. 

Table 2.69: Number of COSX **F** intermediates per density matrix 

|S fitting|P symmetry(S, A, N)|Number of**F**intermediates|
|---|---|---|
|No|S / A|1|
|No|N|2|
|Yes|S / A|2|
|Yes|N|4|

Note that for symmetric (S) and anti-symmetric (A) densities, we symmetrize and anti-symmetrize, respectively, exchange matrices at the end, which reduces the number of **F** intermediates by a factor of 2. The actual computational costs usually do not increase linearly with the number of **F** intermediates since we compute the costly analytic integrals ( _Aντ_ ( **r** _g_ )) only once and then contract them with the additional **F** intermediates. From our experience the overhead of the full-symmetrization algorithm is roughly between 1.2 and 1.5 times that of the original algorithm. 

### **COSX Grid and Convergence Issues** 

**Symptoms of convergence issues:** Erratic convergence behavior, often starting from the first SCF step or possibly setting in at a later stage, which produce crazy energy values with “megahartree” jumps. If overlap fitting is on, the following error message may also be encountered: “Error in Cholesky inversion of numerical overlap”. 

Convergence issues may arise when the chosen grid has difficulties in representing the basis set. This is the “grid equivalent” of a linear dependence problem, as discussed in _Linear Dependence_ . It should also be mentioned that the grid-related problem discussed here often goes hand in hand with basis set linear dependence, although not necessarily. The most straightforward way of dealing with this is to increase the size of the integration grid. This, however, is not always desirable or possible. 

One way to avoid the Cholesky inversion issue is to turn overlap fitting off (!NoSFitting). However, this means that the numerical problems are still present, but are ignored. Due to the fact that overlap fitting operates with the numerical overlap and its inverse, it is more sensitive to linear dependence issues, so turning off the fitting procedure may lead to convergence. This may be a pragmatic — but by no means clean — solution, since it relies on the assumption that the numerical errors are small. 

On the other hand, overlap fitting also gives a similar tool to deal with linear dependence issues as the one discussed for basis sets. The eigenvalues of the numerical overlap can be similarly inspected and small values screened out. There is unfortunately no universal way to determine this screening parameter, but see _Linear Dependence_ for typical values. 

The parameters influencing the method used for inversion and obtaining the fitting matrix are: 

%method SFitInvertType Cholesky # Cholesky inversion (default) Cholesky_Q # Cholesky + full Q matrix Diag # Inversion via diagonalization Diag_Q # Diag + full Q matrix SInvThresh 1e-8 # Inversion threshold for Diag and Diag_Q (default 1e-8) end 

By default, the inversion procedure proceeds through Cholesky decomposition as it is the fastest option. Ideally, the overlap matrix is non-singular if the basis set is not linearly dependent. For singular matrices, the Cholesky procedure will fail. It should be noted at this point that the numerical overlap can become linearly dependent even if the overlap of basis functions is not, and so a separate parameter will be needed to take care of grid-related issues. To achieve this, a diagonalization procedure (Diag) can be used instead of Cholesky with the corresponding parameter to screen out eigenvectors belonging to eigenvalues below a threshold (SInvThresh). For both Cholesky and diagonalization procedures, a “full Q” approach is also available (Cholesky_Q and Diag_Q), which corresponds to the use of a more accurate (untruncated) fitting matrix. 

## **2.10.5 RI-JK** 

The RI-JK approximation, originally developed by Kendall and Früchtl [115], uses density fitting for both the Coulomb and Hartree-Fock exchange contributions. In contrast to RIJCOSX, the exchange matrix is evaluated entirely from analytical integrals, without a numerical exchange grid. An auxiliary basis designed for fitting both Coulomb and exchange is needed (see _Basis Sets_ ). For example, def2/JK and def2/JKsmall are available for the 

Karlsruhe basis sets. A Coulomb-fitting basis such as def2/J is not a suitable substitute for the exchange-fitting basis. 

RI-JK is available for Hartree-Fock and hybrid DFT single-point energies, **analytical gradients and analytical SCF Hessians** , for the supported reference types and calculation settings. Thus, RI-JK can also be used for geometry optimizations and analytical vibrational-frequency calculations, as well as SCF stability analyses. The integral approximation is retained consistently in the derivatives; an RI-JK calculation does not require numerical differentiation merely because RI-JK is used. 

Both direct and conventional RI-JK integral-handling modes are available. The conventional implementation can reuse integral intermediates and employs efficient blocked matrix contractions in the exchange construction. It is often attractive for compact and moderately sized systems and for generally contracted orbital bases, provided that sufficient memory is available. The direct implementation can be preferable when storage or memory constraints dominate. The most efficient choice is system- and hardware-dependent. 

Compared with RIJCOSX, RI-JK avoids numerical exchange-grid error and generally gives a smooth dependence of the energy on the molecular geometry. Its accuracy still depends on the completeness of the auxiliary basis. RIJCOSX often has the advantage for large, spatially extended systems, but there is no universal crossover: basis-set contraction, the density of the molecule, the integral implementation, and parallel scaling all influence the relative performance. 

### ℹ **Note** 

- RI-JK requires an auxiliary basis set for **both** Coulomb and exchange fitting (AuxJK), for example def2/ JK. An appropriate auxiliary basis must be used for each orbital basis and Hamiltonian. 

- RI-JK can be used in both restricted and unrestricted SCF calculations. In unrestricted calculations two spin-dependent exchange matrices are required, so the exchange work may be appreciably higher than in a restricted calculation. 

- The availability of analytical SCF Hessians does not imply that every post-SCF method or every combination of options has an analytical Hessian. The individual method sections describe any additional restrictions. 

### **Basic Usage** 

RI-JK can be selected with either !RIJK or !RI-JK: 

! RHF def2-TZVPP def2/JK RIJK 

For geometry optimizations and analytical frequency calculations the same RI-JK approximation can be retained: 

! RHF def2-TZVPP def2/JK RIJK Opt 

! RHF def2-TZVPP def2/JK RIJK AnFreq 

## **2.10.6 RI-Transformed MO Integrals for Response and Excited States** 

In CIS/TDA, RPA/TD-DFT, coupled-perturbed SCF (CP-SCF), and SCF stability calculations, the integral contributions to the iterative matrix-vector products can be evaluated in different ways. Besides integral-direct construction, ORCA can transform RI integrals to the molecular-orbital (MO) basis **once** and reuse them in successive iterations or for multiple roots and perturbations. For medium-sized molecules, this is often the fastest approach, provided sufficient memory is available. 

Two related representations are offered. In the **four-index MO** route, selected MO two-electron integral blocks are reconstructed from the RI approximation and stored or reused in the ensuing response calculation. In the **threeindex MO** route, the RI three-index integrals are transformed to the MO basis and retained in this factorized form. Schematically, 

<!-- Start of picture text -->
( pq|rs )RI = � Bpq P B rs P ,<br>P<br><!-- End of picture text -->

where _Bpq_<sup>_P_denotes a metric-orthogonalized three-index MO integral.The four-index route can make repeated re-</sup> sponse matrix-vector products very fast, at the expense of storing the relevant four-index MO blocks. Keeping the three-index representation avoids explicitly forming these four-index blocks but requires additional contractions during the iterations. Which route is preferable depends on the number of roots or right-hand sides, orbital and auxiliary basis dimensions, available memory, and hardware. 

### **Simple Input Keywords** 

The four-index implementation is selected by RITrafo or the synonymous RI4IndexMO keyword. RI3IndexMO selects the three-index alternative. These options can be requested for all supported tasks or restricted to one task family by the suffix (CIS), (CPSCF), or (STAB). 

|Scope|Four-index MO representation|Three-index MO representation|
|---|---|---|
|All supported tasks|RITrafoorRI4IndexMO|RI3IndexMO|
|CIS/TDA and RPA/TD-DFT|RITrafo(CIS) or<br>RI4IndexMO(CIS)|RI3IndexMO(CIS)|
|Electric and magnetic CP-|RITrafo(CPSCF) or|RI3IndexMO(global workaround;|
|SCF/response|RI4IndexMO(CPSCF)|see below)|
|SCF stability analysis|RITrafo(STAB) or<br>RI4IndexMO(STAB)|RI3IndexMO(STAB)|

Each option also has a **NO-prefixed form** to disable the corresponding route, for example NoRITrafo, NoRI4IndexMO(CIS), NoRI3IndexMO(CPSCF), or NoRITrafo(STAB). The unqualified options act on all the task families listed above, whereas the parenthesized options act only on the indicated family. Thus, for example, RITrafo(CIS) need not change the integral treatment chosen for CP-SCF or stability analysis. 

### ⚠ **Warning** 

The task-specific RI3IndexMO(CPSCF) switch currently has a parser inconsistency: for one of the response consumers it selects the four-index rather than the three-index flag. Until this is corrected, do not rely on this taskspecific switch to select the three-index algorithm consistently throughout CP-SCF. The unqualified RI3IndexMO keyword sets the three-index flag correctly for all the relevant response consumers, but also changes CIS/TDA, RPA/TD-DFT, and stability calculations. Use it only when this broader selection is acceptable. The four-index RITrafo(CPSCF)/RI4IndexMO(CPSCF) selection is not affected. 

The transformed-integral choices are separate from the selection of the SCF Coulomb/exchange approximation. A suitable RI fitting basis must be available; an appropriate /JK basis is a reliable choice when exchange integrals need to be reconstructed accurately. See _Coulomb- and exchange-fitting auxiliary basis sets (AuxJK)_ . 

For example, to use stored RI-approximated four-index MO integrals in a CIS/TDA calculation: 

! RHF RIJK def2-TZVPP def2/JK RITrafo(CIS) 

%cis NRoots 5 end 

* xyzfile 0 1 molecule.xyz 

To request the factorized three-index MO route instead, replace RITrafo(CIS) by RI3IndexMO(CIS). The same options can be applied to ROHF-based TDA and RPA calculations (see the CIS/TD-DFT chapter). 

### ℹ **Note** 

- These options affect the **integral representation and response algorithm** , not the underlying choice of electronic-structure approximation. Within the same RI approximation, the different routes should 

converge to the same result, apart from numerical effects. 

- The transformed routes have an up-front integral-generation and transformation cost; for a single righthand side or very large systems, integral-direct evaluation may be preferable. A particularly favorable case is a calculation with many excited states or CP-SCF right-hand sides. 

## **2.10.7 Performance of RIJCOSX and RI-JK** 

The performance of _RIJCOSX_ and _RI-JK_ depends strongly on system size, orbital basis, contraction scheme, hardware, and parallel execution. The historical comparison in Table 2.70 illustrates the behavior of implementations and computer architectures used in Ref. [122]; its absolute times and crossovers should not be interpreted as general predictions for current calculations. 

Table 2.70: Historical comparison of wall-clock times in seconds for a full SCF for (gly)2, (gly)4, and (gly)8. Data taken from Ref. [122]; timings refer to the hardware and implementations used in that study. 

|||def2-SVP|def2-TZVP(-df)|def2-TZVPP|def2-QZVPP|
|---|---|---|---|---|---|
|(gly)2|_Default_|105|319|2574|27856|
||_RI-JK_|44|71|326|3072|
||_RIJCOSX_|70|122|527|3659|
|(gly)4|_Default_|609|1917|13965|161047|
||_RI-JK_|333|678|2746|30398|
||_RIJCOSX_|281|569|2414|15383|
|(gly)8|_Default_|3317|12505|82774||
||_RI-JK_|3431|5452|16586|117795|
||_RIJCOSX_|1156|2219|8558|56505|

The table shows why both approaches remain useful. RI-JK can be very competitive for smaller or compact systems, while RIJCOSX benefits from favorable scaling for large systems. However, the conventional RI-JK exchange algorithm can perform particularly well for some orbital bases and on processors with highly optimized dense matrix multiplication. On other machines, and especially when using several parallel processes, the performance balance can be quite different. It is therefore sensible to benchmark both methods on representative calculations rather than rely on a fixed basis-size or molecular-size cutoff. RIJCOSX also offers incremental Fock builds in the SCF procedure, whereas conventional RI-JK exchange does not use this form of incremental exchange construction. 

## **2.10.8 Keywords** 

Table 2.71: Simple input keywords for the RI approximations. 

|Keyword|Description|
|---|---|
|RI|Activates_RI-J_ (uses_Split-RI-J_ by default)|
|NoRI|Deactivates RI treatments|
|SplitRIJ,Split-RI-J|Activates_Split-RI-J_|
|NoSplitRIJK,NoSplit-RI-J|Disables_Split-RI-J_|
|RIJONX,RIJDX|Activates_RIJONX_|
|RIJCOSX|Activates_RIJCOSX_|
|NoRIJCOSX,NoCOSX|Deactivates RIJCOSX; RIJONX will be activated instead|
|RIJK,RI-JK|Activates_RI-JK_ for Coulomb and exchange fitting|
|COSX26|Selects the optional_COSX26 implementation_for semi-numerical exchange (standard COSX<br>remains the default)|
|RITrafo,RI4IndexMO|Use_RI-transformed four-index MO integral blocks_for CIS/TDA, RPA/TD-DFT, CP-<br>SCF/response, and stability analysis|
|RI3IndexMO|Use_transformed three-index MO RI integrals_for these tasks|
|RITrafo(CIS),RI4IndexMO(CIS),|Restrict the corresponding integral transformation option to CIS/TDA and RPA/TD-DFT|
|RI3IndexMO(CIS)||
|RITrafo(CPSCF),RI4IndexMO(CPSCF)|Select the four-index MO route for electric and magnetic CP-SCF/response tasks<br>f|
|RI3IndexMO(CPSCF)|Three-index CP-SCF selection (currently affected by a parser defect; use the global<br>RI3IndexMOif acceptable)|
|RITrafo(STAB),RI4IndexMO(STAB),|Restrict the corresponding option to stability analysis|
|RI3IndexMO(STAB)||
|NoRITrafo,<br>NoRI4IndexMO,<br>NoRI3IndexMO(also with task suffixes)|Deactivate the matching transformed-integral route, globally or for the chosen task|
|NoSFitting|Deactivates_SFitting_|

Table 2.72: %method block input keywords for the RI approximations. 

|Keyword|Options|Description|
|---|---|---|
|RI|on/off|Activates/deactivates RI (default: Split-RI-J)|
|IntAccX|<Acc1, Acc2, Acc3>|Control exchange grid accuracy parameters (cf. _Numerical Inte-_<br>_gration_)|
|GridX|<Ang1, Ang2, Ang3>|Controls exchange grid parameters (cf. _Numerical Integration_)|
|UseSFitting|true/false|Activates_SFitting_(default: true)|
|SFitInvertType|Cholesky|Uses Cholesky inversion (default)|
||Cholesky_Q|Uses Cholesky + full Q matrix|
||Diag|Activates inversion via diagonalization|
||Diag_Q|Activates diagonalization + full Q matrix|
|SInvThresh|<real>|Inversion threshold for Diag and Diag_Q (default: 1e-8)|
|UseQGradFit|true/false|Activates SCF fitting matrix for gradient calculations (default:<br>true)|
|COSX_PartialContraction|true/false|Activates intermediate basis for generally contracted shells (de-<br>fault: true)|
|COSX_IntSymmetry|full|Use fully symmetrized integrals|
||standard|Use original COSX algorithm|


