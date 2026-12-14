# **2.13 Relativistic Calculations** 

ORCA features three different approximations to cover relativistic effects: 

1. The „Exact 2 component“ ( _X2C_ ) Hamiltonian 

2. The Douglas-Kroll-Hess ( _DKH_ ) Hamiltonian to second order 

3. The 0th order regular approximation ( _ZORA_ ) with a model potential 

Earlier versions of ORCA offered a number of additional approximations, which are no longer supported. 

The main relativistic Hamiltonian that will be pursued in further development is the X2C Hamiltonian. Of the three alternatives, we believe that X2C has the best feature set and we recommend to all of our users to preferentially use this method. 

All three relativistic model Hamiltonians are implemented for scalar relativistic energy calculations and these are carried through consistently through the entire program. Scalar relativity shows up as an additional effective potential that is added to the one-electron matrix. Scalar relativistic corrections to the two-electron interaction are not available in ORCA. Furthermore, self-consistent field calculations (HF, DFT, CASSCF) with inclusion of spin-orbit-coupling (SOC) are also not available in ORCA but we will not exclude the possibility to add this feature in a future version of the program. 

## **2.13.1 Basic Usage** 

The relativistic methods in ORCA are implemented in a fairly straightforward way but do require some caution from the user. The basic options are available via simple input keywords and finer control is possible through the %rel block – see Section 2.13.9 for a full list of keywords. There are also settings specific to each Hamiltonian – these are explained in the respective section below. 

The following three (mutually exclusive) input lines request, respectively: 

   - a TPSS optimization with the ZORA Hamiltonian, together with the _relativistically recontracted ZORA-def2-TZVP_ basis set and the SARC/J _auxiliary basis set_ ; 

   - a DLPNO-CCSD(T) energy calculation with the second order DKH Hamiltonian with, together with a matching _correlation-consistent basis set_ and suitable _AuxC_ ; 

   - a double-hybrid DFT NMR calculation with the X2C Hamiltonian and _appropriate basis sets_ . 

- ! TPSS Opt ZORA ZORA-def2-TZVP SARC/J _# or_ 

! DLPNO-CCSD(T) DKH cc-pVTZ-DK cc-pVTZ/C _# or_ 

! DSD-PBEP86/2013 NMR X2C x2c-TZVPall-s x2c/J 

See Section 2.13.6 for an explanation of the basis set requirements in relativistic calculations and Section 2.9.3 for a list of available basis sets. 

### ⚠ **Warning** 

- Older versions of ORCA made extensive use of automatic basis set substitution and aliasing when the use of the DKH or ZORA Hamiltonians was detected. This is no longer the case! Relativistic versions of basis sets now have to be requested explicitly with the appropriate prefix. SARC basis sets also have to be requested explicitly for elements beyond Kr. 

- Geometry optimizations with DKH and ZORA (but not X2C) automatically use the _one-center approximation_ . When computing relative energies, do not mix energies from single-point calculations without the one-center approximation with those from geometry optimizations that do make use of this feature. 

### **Scalar-Relativistic Gradients and Properties** 

Of the three model Hamiltonians, only X2C features analytic gradients. Hence, for geometry optimizations this is also the preferred method. For DKH and ZORA, the program automatically switches to the _one-center approximation_ . This requires some attention by the users since final single point energies obtained with the one-center approximation are inconsistent with energies obtained without it. The one-center approximation is usually of sufficient accuracy but we have observed cases in actual applications where it leads to clearly wrong geometries. Hence, we strongly recommend to use the X2C Hamiltonian (or even an ECP-based calculation) in this realm. 

If relativistic calculations are used for molecular properties there is a potential mismatch between non-relativistically calculated property integrals and the relativistic Hamiltonian. The procedure to remove these inconsistencies is referred to as “picture change”. It is controlled by the keyword PictureChange in %rel and is activated by default in most calculations. 

%rel FiniteNuc true # Invokes the Gaussian finite nucleus model. PictureChange 1 or 2 # First or second order picture change effects. # Second order is potentially more accurate and more expensive. end 

Picture change effects are implemented for DKH and X2C and to some extent also for ZORA. However, they are not implemented for all properties that ORCA can calculate. Please pay attention to the output of the property integral and property programs. Both programs will explicitly state which picture change effects are included in the molecular integrals. For more details, see Section 2.13.7. The example above also invokes the finite nucleus model – see Section 2.13.8. 

## **2.13.2 Approximate Relativistic Hamiltonians** 

In the relativistic domain, calculations are based on the one-electron, stationary Dirac equation in atomic units (rest mass subtracted) 

<!-- Start of picture text -->
hD Ψ = �( β − 1)  c 2 +  c α  ·  p  +  V � Ψ =  E Ψ . (2.49)<br><!-- End of picture text -->

The spinor Ψ can be decomposed in its so-called large and small components 

<!-- Start of picture text -->
Ψ L<br>Ψ = (2.50)<br>�Ψ S �<br><!-- End of picture text -->

These are obviously coupled through the Dirac equation. More precisely, upon solving for Ψ _S_ , the following relation is obtained: 

<!-- Start of picture text -->
Ψ S = 1 1 + E − V σ  ·  p Ψ L =  R Ψ L (2.51)<br>2 c � 2 c 2 � − 1<br><!-- End of picture text -->

Through the unitary transformation 

<!-- Start of picture text -->
−R + Ω<br>U =<br>� R ΩΩ++ Ω − �<br><!-- End of picture text -->

with 

<!-- Start of picture text -->
1 1<br>Ω+ = √ 1 +  R + R ,  Ω − = √ 1 +  RR +<br><!-- End of picture text -->

the Hamiltonian can be brought into block-diagonal form 

<!-- Start of picture text -->
0<br>U + hDU = (2.52)<br>� h ˜++0 h ˜ −− �<br><!-- End of picture text -->

The (electronic) large component thus has to satisfy the following relation 

<!-- Start of picture text -->
h ++Ψ L = Ω+ � h ++ +  h±R  +  R + ( h∓ +  h−−R )� Ω+Ψ L =  E +Ψ L. (2.53)<br><!-- End of picture text -->

The approximate relativistic schemes implemented in ORCA (DKH and ZORA) use different methods to substitute the exact relation (2.53) with approximate ones, while the X2C formalism solves the model one-electron problem exactly. 

### **One-Center Approximation** 

In the one-center approximation, which can be applied to any of the DKH, ZORA, or X2C methods, the model potential _V_ in (2.49) only contains one-center terms, i.e. interactions with other atoms are ignored. This has several benefits: 

- The unitary decoupling transformation (2.52) only needs to be solved for each atom type, within the atomic basis, not for the whole system. 

- There are no gauge noninvariance errors in ZORA or IORA. 

- Most importantly, there are no _picture-change effects_ for geometric perturbations (i.e. gradients/Hessians), because the relativistic correction is independent of the molecular geometry. Thus, all relativistic methods can be used for geometry optimizations and frequency calculations at negligible computational effort, relative to the non-relativistic calculation. 

Several papers in the literature show that this approximation is fairly accurate for the calculation of structural parameters and vibrational frequencies. Thus, it is enabled by default for DKH and ZORA calculations that require analytic gradients or Hessians, and indeed such calculations are not implemented without it (although fully numerical gradients/Hessians are available). For X2C, picture-change corrections for geometric perturbations are implemented, so the one-center approximation is not enabled by default. The approximation can be controlled explicitly via the simple keywords !Rel1C (on) and !RelFull (off), or the OneCenter keyword in the %rel block. 

⚠ **Warning** Energies obtained with and without the one-center approximation not comparable! 

## **2.13.3 The Regular Approximation** 

In the regular approximation, (2.53) is approximated by 

<!-- Start of picture text -->
c<br>R  = 2 c 2 − V σ  ·  p . (2.54)<br><!-- End of picture text -->

At the zeroth-order level (ZORA), Ω _±_ = 1, so that the ZORA transformation is simply 

<!-- Start of picture text -->
−R +<br>U ZORA = (2.55)<br>R 1<br>� 1 �<br><!-- End of picture text -->

and the corresponding Hamiltonian given by 

<!-- Start of picture text -->
1<br>h ˜ ZORA ++ =  V +  c σ  ·  p 2 c 2 − V c σ  ·  p . (2.56)<br><!-- End of picture text -->

At the infinite-order level (IORA), Ω _±_ is taken into account, so that 

<!-- Start of picture text -->
0<br>U IORA =  U ZORA (2.57)<br>0 Ω −<br>�Ω+ �<br><!-- End of picture text -->

and 

<!-- Start of picture text -->
1<br>h ˜ IORA ++ = Ω+ � V +  c σ  ·  p 2 c 2 − V c σ  ·  p � Ω+ (2.58)<br><!-- End of picture text -->

is the corresponding Hamiltonian. Note that despite the name – _infinite-order_ regular approximation – this is still _not_ exact. 

In ORCA, the spin-free (scalar-relativistic) variant of ZORA and IORA are implemented. These are obtained from those above through the replacement 

<!-- Start of picture text -->
1 1<br>σ  ·  p 2 c 2 − V σ  ·  p  → p 2 c 2 − V p . (2.59)<br><!-- End of picture text -->

The regular Hamiltonians contain only part of the Darwin term and no mass-velocity term. A problem with relations (2.58) and (2.56) is that due to the non-linear dependence of the resulting regular Hamiltonians on _V_ , a constant change of _V_ , which in the Dirac and Schrödinger equations will result in a corresponding change of energy 

<!-- Start of picture text -->
E → E  + const<br><!-- End of picture text -->

does not so in the regular approximation. Several attempts have been made to circumvent this problem. The scaled ZORA variant is one such procedure. Another one is given through the introduction of model potentials replacing _V_ . Both approaches are available in ORCA. 

### **The Scaled ZORA Variant** 

This variant goes back to van Lenthe et al. [127]. The central observation is that the Hamiltonian 

<!-- Start of picture text -->
h ZORA<br>h scaledZORA =<br>1 + � Ψ L � � c σ  ·  p (2 c 2 − 1 V  ) 2 c σ  ·  p � � Ψ L � (2.60)<br><!-- End of picture text -->

produces constant energy-shifts _E → E_ + const when the potential _V_ is changed by a constant – _for hydrogenic ions_ . For many-electron systems, the scaled-ZORA Hamiltonian still does not yield simple, constant energy shift for _V → V_ + const. But it produces the exact Dirac energy for hydrogen-like atoms and performs better than the first-order regular approximation for atomic ionization energies. 

### **The Regular Approximation with Model Potential** 

The idea of this approach goes back to Van Wüllen [128], who suggested the procedure for DFT. However we also use it for other methods. The scalar relativistic ZORA self-consistent field equation is in our implementation (in atomic units): 

<!-- Start of picture text -->
c 2<br>� p 2 c 2 − V p  +  V eff � ψi =  εiψi (2.61)<br><!-- End of picture text -->

where _c_ is the speed of light. It looks like the normal nonrelativistic Kohn–Sham equation with the KS potential _V_ eff: 

<!-- Start of picture text -->
ZA ρ ( r ′ )<br>V eff ( r ) =  − � (2.62)<br>A | r  − R A| + � | r  − r ′ | d r ′  +  V xc [ ρ ] ( r )<br><!-- End of picture text -->

( _ZA_ is the charge of nucleus _A_ and _RA_ is its position; _ρ_ ( _r_ ) is the total electron density and _Vxc_ [ _ρ_ ] the exchangecorrelation potential – the functional derivative of the exchange-correlation energy with respect to the density). The kinetic energy operator _T_ = _−_ 2<sup><u>1</u></sup><sup>_∇_2of the nonrelativistic treatment is simply replaced by the ZORA kinetic energy</sup> operator: 

<!-- Start of picture text -->
c 2<br>T ZORA =  p (2.63)<br>2 c 2 − V p<br><!-- End of picture text -->

<!-- Start of picture text -->
135<br><!-- End of picture text -->

Clearly, in the regions where the potential _V_ is small compared to _c_<sup>2</sup> , this operator reduces to the nonrelativistic kinetic energy. _V_ could be the actual KS potential. However, this would require to solve the ZORA equations in a special way which demands recalculation of the kinetic energy in every SCF cycle. This becomes expensive and is also undesirable since the ZORA method is not gauge invariant and one obtains fairly large errors from such a procedure unless special precaution is taken. Van Wüllen [128] has therefore argued that it is a reasonable approximation to replace the potential _V_ with a model potential _V_<sup>˜</sup> model which is constructed as follows: 

<!-- Start of picture text -->
ZA<br>V ˜model =  − � xc � ρ model� ( r ) (2.64)<br>A | r  − R A| + � ρ model | r  − r ( r ′ |′ ) d r ′  +  V LDA<br><!-- End of picture text -->

The model density is constructed as a sum over spherically symmetric (neutral) atomic densities: 

<!-- Start of picture text -->
ρ model ( r ) = � ρ A ( r ) (2.65)<br>A<br><!-- End of picture text -->

Thus, this density neither has the correct number of electrons (for charged species) nor any spin polarization. Yet, in the regions close to the nucleus, where the relativistic effects matter, it is a reasonable approximation. The atomic density is expanded in a sum of s-type Gaussian functions like: 

<!-- Start of picture text -->
ρ A ( r ) = � di  exp � −αi | r  − R A| 2� (2.66)<br>i<br><!-- End of picture text -->

The fit coefficients were determined in three different ways by near basis set limit scalar relativistic atomic HF calculations and are stored as a library in the program. The fitting densities are available for elements up to Rn, as well as the actinoids. Through the variable ModelDens the user can choose between these fits and study the dependence of the results in this choice (it should be fairly small except, perhaps, with the heavier elements and the HF densities which are not recommended). The individual components of the model potential (eq. (2.64)) can be turned on or off through the use of the variable ModelPot. The available options for these keywords are listed in Section 2.13.9. For example: 

! ZORA ZORA-def2-TZVP SARC/J _# for more detail use_ %rel ModelPot 1,1,1,1 ModelDens rhoZORA end 

### � **Attention** 

The ZORA method is highly dependent on numerical integration and it is very important to pay attention to the subject of radial integration accuracy! By default, from ORCA 5.0 we consider that during the grid construction and the defaults should work very well. Only for very problematic cases, consider using a higher _IntAcc parameter_ or at least to increase the radial integration accuracy around the heavy atoms using SpecialGridAtoms and SpecialGridIntAcc (see Section 2.11.4). 

## **2.13.4 The Douglas-Kroll-Hess Method** 

The Douglas-Kroll-Hess (DKH) method expands the exact relation (2.53) in the external potential V. In ORCA the first- and second-order DKH methods are implemented. The first-order DKH Hamiltonian is given by 

<!-- Start of picture text -->
h ˜ (1) ++ =  Ep +  ApV Ap +  BpV ( p ) Bp, (2.67)<br><!-- End of picture text -->

with 

<!-- Start of picture text -->
Ep  +  c 2 c<br>EP = � c 4 +  c 2 p 2 , Ap = , Bp = (2.68)<br>� 2 Ep � 2 Ep ( Ep  +  c 2 )<br><!-- End of picture text -->

At second order, it reads 

<!-- Start of picture text -->
h ˜ (2) ++ = ˜ h (1) ++ + 1 (2.69)<br>2 [ Wp, O ]<br><!-- End of picture text -->

where 

<!-- Start of picture text -->
cσp<br>{Wp, Ep}  =  βO, O =  Ap  [ Rp, V  ]  Ap, Rp = (2.70)<br>Ep  +  c 2<br><!-- End of picture text -->

define the second-order contribution. In ORCA, the spin-free part of _h_<sup>˜(2)</sup> ++ 

> <sup>(2)</sup> ++<sup>is implemented.</sup> 

The occurrence of the relativistic kinetic energy, _EP_ , which is not well-defined in position space, makes a transformation to the _p_<sup>2</sup> -eigenspace necessary. Thus any DKH calculation will start with a decontraction of the basis set, to ensure a good resolution of the identity. Then the non-relativistic kinetic energy is diagonalized and the _EP_ - dependent operators calculated in that space. The potential _V_ and _V_<sup>(</sup><sup>_p_)</sup> are transformed to _p_<sup>2</sup> -eigenspace. After all contributions are multiplied to yield the (first- or second-order) Hamiltonian, the transformation back to AO space is carried out and the basis is recontracted. 

The (spin-free) DKH-Hamiltonians contain all spin-free, relativistic correction terms, e.g. the mass-velocity and Darwin terms. As the potential enters linearly, no scaling or model potential is necessary to introduce the correct behaviour of the energy under a change 

<!-- Start of picture text -->
V → V + const .<br><!-- End of picture text -->

In all these respects the DKH Hamiltonians are much cleaner than the regular approximation Hamiltonians. 

The first- or second-order DKH method be requested via the simple input keywords DKH1 or DKH2, respectively (DKH is an alias for the latter), together with appropriate basis sets: 

! DKH DKH-def2-TZVP SARC/J 

For most calculations, no other settings are needed. A full list of available keywords is given in Section 2.13.9. 

### **Magnetic Properties with DKH** 

For magnetic properties, the DKH transformation and consequently the DKH Hamiltonian and the corresponding property operators are not unique. Depending on whether the magnetic field is included in the free-particle Foldy– Wouthuysen (fpFW) transformation carried out in the first step of the DKH protocol or not, two different Hamiltonians result. If the magnetic field is included in the fpFW transformation, the resulting Hamiltonian is a function of the gauge invariant momentum 

<!-- Start of picture text -->
π =  p  +  A .<br><!-- End of picture text -->

It is therefore gauge invariant under gauge transformations of the magnetic vector potential **A** and thus are the property operators derived from it. This is referred to as f _π_ FW DKH Hamiltonian. If the magnetic field is not included in the FW transformation, the resulting Hamiltonian is a function of the kinetic momentum **p** only and thus is not gauge invariant. The latter Hamiltonian is referred to as fpFW DKH Hamiltonian. A comparison of both Hamiltonians is given in Table Table 2.84. 

Table 2.84: Comparison of the properties of the fpFW and fπFW DKH Hamiltonians. For details see Ref. [129]. 

|Criterion|fpFW Hamiltonian|fπFW Hamiltonian|
|---|---|---|
|Convergence of Eigenvalues to Dirac Eigenvalues|?|yes|
|1st order is bounded|no|yes|
|Reproduces Pauli Hamiltonian|no|yes|
|Gauge invariance|no|yes|
|Lorentz invariance|no|no|

From this Table, it becomes clear that the f _π_ FW DKH Hamiltonian is clearly preferred over the fpFW Hamiltonian. To obtain the property operators, it is however necessary to take the derivatives of these Hamiltonians. It turns out that in the case of the hyperfine-coupling tensor, the necessary derivatives produce divergent property operators in the case of the f _π_ FW DKH Hamiltonian. This may be due to the unphysical assumption of a point-dipole as a source of the magnetic field of the nucleus. As a physical description of the magnetization distribution of the nucleus is not available due to a lack of experimental data, the magnetization distribution is assumed to be the same as the charge distribution of the nucleus, see Section _Finite Nucleus Model_ . This is unphysical as the magnetization is caused by the one unpaired nucleon in the nucleus whereas the charge distribution is generated by the protons in the nucleus. So, physically, the magnetization should occupy a larger volume in space than the charge. This might also be the reason 

why the resulting finite-nucleus model is insufficient to remedy the divergences in the f _π_ FW hyperfine-coupling tensor. Consequently, the hyperfine-coupling tensor is only implemented in the version resulting from the fpFW DKH Hamiltonian. In the case of the g-tensor both versions are implemented and accessible via the keyword 

%rel fpFWtrafo true/false end 

By default, this keyword is set to true. A detailed form of the property operators used for the g-tensor and hyperfinetensors can be found in Ref. [129]. 

## **2.13.5 Exact Two-Component Theory (X2C)** 

The X2C implementation in ORCA closely follows that of Franzke, Weigend, and their coworkers, described in the references: [130] (energy), [131] (gradient), [132] (EPR hyperfine coupling), [133] (NMR spin–spin coupling), [134] (NMR shielding). These are also consistent with the work of Gauss and coworkers in refs: [135] (gradient, electric properties), [136] (Hessian), [137] (NMR shielding). However, despite the name, only a scalar relativistic (spin-free) version is available at present, resulting effectively in a one-component method (more aptly called “SF-X2C-1e”), very similar to the DKH and ZORA approaches described above. The main difference to the latter two is that the decoupling of the one-electron Dirac Hamiltonian is exact, rather than approximate. SF-X2C-1e is implemented in ORCA for energies, gradients, and various properties (see below) with both a point- and finite nucleus model. 

We briefly describe the working equations here, using the notation of the aforementioned references, which differs somewhat from that in the previous sections. The one-electron Dirac equation is solved directly: 

<!-- Start of picture text -->
DC = MCE , C = + C L − (2.71)<br>� CC S +L C S − �<br><!-- End of picture text -->

to obtain the unitary transformation matrix: 

<!-- Start of picture text -->
U = U + − = 1 − X † 0<br>� UU − +++ U −− � � X 1 �� R0 R ′ �<br>X  =  C S C L<br>+ � +� − 1<br>1<br>R  =  S − 2 1 � S − 1 2 SS ˜ − 2 1 � − 2 1 S 2<br>S ˜ =  S  + 1<br>2 c 2 X † TX<br><!-- End of picture text -->

which exactly block-diagonalizes the Hamiltonian: 

<!-- Start of picture text -->
h + 0<br>U † DU = (2.72)<br>0 h −<br>� �<br><!-- End of picture text -->

<!-- Start of picture text -->
h + =  R † LR (2.73)<br><!-- End of picture text -->

<!-- Start of picture text -->
L  =  V  +  TX  +  X † T  +  X † � 41 c 2 W  − T � X (2.74)<br><!-- End of picture text -->

where **V** , **T** , **S** , and **W** are the potential, kinetic, overlap, and relativistic potential ( _p_ ˆ _V_<sup>ˆ</sup> _p_ ˆ) integral matrices. **h**<sup>+</sup> is thus the matrix form of the relativistically-corrected one-electron Hamiltonian used for the rest of the calculation. 

Note that the potential operator _V_<sup>ˆ</sup> used in the above equations only includes the electron–nuclear Coulomb interaction. External point charges may optionally be included via %rel ModelPot[4]=1 (default 0). This option affects energy and NMR shielding calculations but it is presently not available for gradients or Hessians. 

In the simplest case, it is sufficient to add the X2C simple keyword to the input and choose an appropriate basis set: 

> ! X2C X2C-TZVPall X2C/J 

### **DLU Approximation** 

The diagonal local approximation to the unitary transformation matrix (DLU), as introduced by Peng and Reiher,[138] reduces the computational cost of the X2C transformation by approximating U (i.e., **R** and **X** ) as an atomic-block-diagonal matrix. It leads to very minor loss of accuracy and is particularly suited for gradient/Hessian calculations. 

<!-- Start of picture text -->
R  ≈ � R A X  ≈ � X A<br>A A<br><!-- End of picture text -->

where<sup>�</sup> _A_<sup>denotes a direct sum of atomic diagonal blocks.Eqs (2.71)–(2.74) can then be solved independently for</sup> diagonal atomic blocks **h**<sup>+</sup> _AA_<sup>.Off-diagonal blocks</sup><sup>**h**+</sup> _AB_<sup>are obtained as:</sup> 

<!-- Start of picture text -->
h + AB =  R † A L AB R B<br><!-- End of picture text -->

<!-- Start of picture text -->
L AB =  V AB +  T AB X B +  X † A T AB +  X † A X B<br>� 41 c 2 W AB − T AB �<br><!-- End of picture text -->

It is also possible to approximate light atoms _a, b_ (below a certain atomic number) as non-relativistic: 

<!-- Start of picture text -->
X a =  R a =  I<br>W ab =  W aB =  0<br>h + ab =  V ab  +  T ab<br>h + aB = ( V aB +  T aB X B )  R B<br><!-- End of picture text -->

Unlike the one center approximation (which is also available for X2C), all nuclei are included in the potential operator _V_ ˆ . 

The DLU approximation can be requested via the simple input keyword !DLU-X2C. Additional options are available in the %rel block (see also Section 2.13.9): 

%rel DLU false # default - not used true # turn DLU on LightAtomThresh 0 # (default) highest atomic number treated as non-relativistic end 

### **X2C Derivatives and Properties** 

As discussed in Section 2.13.7, when computing properties with relativistic methods, derivatives need to be taken of the correct Hamiltonian, namely **h**<sup>+</sup> (eq. (2.73)) in the X2C case. These include contributions due to the derivatives of **R** and **X** , which are often small. Therefore, it is possible to neglect them and save some computational time via the following option: 

%rel PictureChange 2 # compute the full relativistic Hamiltonian derivative 1 # neglect derivatives of R and X 0 # (default) use the non-relativistic operator end 

The same setting is applied to all properties for which the X2C correction is implemented. Currently, these are: geometric gradients, electric dipoles, quadrupoles, and polarizabilities, electric field gradients, EPR hyperfine couplings, and NMR shieldings and spin–spin couplings. For the Hessian, the X2C correction is implemented in a semi-numeric fashion. The DLU approximation is applied throughout, if requested, and reduces the computational effort dramatically. Note that for magnetic properties, the restricted magnetic balance (RMB) for the small component basis functions is used whenever GIAOs are requested (e.g. NMR shielding), while the restricted kinetic balance (RKB) is used otherwise (e.g. NMR coupling). The spin–orbit coupling integrals used for various properties only include a relativistic correction to the one-electron term, as is the case for DKH. 

For second derivative properties whose number is proportional to the number of atoms, e.g. the DSO term of NMR couplings, first derivatives of various intermediate quantities required for the full X2C second derivative are stored on disk. The storage requirements can be reduced via the StorageLevel keyword and the missing intermediates will be recomputed on-the-fly, which of course increases the computation time. 

%rel StorageLevel 0 # do not store anything - not always available 1 # store integral derivatives 2 # 1 + derivatives of R and X (default, minimum for DLU) 3 # 2 + derivatives of L 4 # 3 + derivatives of S-tilde 5 # 4 + derivatives of D and M end 

## **2.13.6 Basis Sets in Relativistic Calculations** 

The different scalar relativistic potentials have different shapes in the core region. Consequently, each one of them requires specialized all electron basis sets that are optimized for the Hamiltonian at hand. Such basis sets have been designed, both as DKH and ZORA recontractions of the _Ahlrichs_ and _Karlsruhe_ basis sets for elements up to Kr (for which the original non-relativistic versions are all-electron), and as purpose-built segmented all-electron relativistically contracted (SARC) basis sets for elements beyond Kr.[51, 52, 53, 54, 55, 56] For X2C calculations, the _“x2c-XVPall” basis sets_ and their variants are available.[58, 59] All available built-in choices are listed in the section _Relativistic Basis Sets_ . 

An uncontracted all-electron basis set of sufficient size will always work. Likewise, uncontracted fitting basis sets in all forms of RI calculations are always appropriate. Use the _!Decontract keyword_ to decontract the chosen basis set and make it suitable for any relativistic Hamiltonian, as well as comparisons between them. 

If large, uncontracted basis sets are used in scalar relativistic calculations, there is a distinct danger of variational collapse. This behavior is related to the fact that the relativistic orbitals will diverge for a point nucleus. ORCA features the Gaussian finite nucleus model of Dyall and Visscher for DKH and X2C. We recommend to always use this feature (FiniteNuc) in relativistic calculations (see Section 2.13.8). 

Given the fact relativistic all-electron calculations on heavy element compounds feature very steep core basis functions, numeric integration, such as in DFT and COSX, may be challenging. ORCA features automatic procedures that adapt the integration grids for the presence of steep basis functions. However, in case you experience strange results, the numeric integration is one potential source of problem. The cure is to go to larger integration grids and, in particular, increase the _radial integration accuracy_ (IntAcc). 

## **2.13.7 Picture-Change Effects** 

Irrespective of which Hamiltonian has been used in the determination of the wave function, the calculation of properties requires some special care. This can be understood in two ways: First of all, we changed from the ordinary Schrödinger Hamiltonian to a more complicated Hamiltonian. As properties are defined as derivatives of the energy, it is clear that a new Hamiltonian will yield a new expression for the energy and thus a new and different expression for the property in question. Another way of seeing this is that through the transformation _U_ , we changed not only the Hamiltonian but also the wave function. To obtain the property at hand as the expectation value of the property operator with the wave function, we have to make sure that property operator and wave function are actually given in the same space. This is done through a transformation of either the property operator or the wave function. 

In any case, the difference between the non-relativistic and (quasi) relativistic property operator, evaluated over the (quasi) relativistic wave function, is called the _picture-change effect_ . From what was said above, this is clearly not a physical effect. It describes how consistently the quasi relativistic calculation is carried out. A fully consistent calculation requires the determination of the wave function on the (quasi) relativistic level as well, as the use of the (quasi) relativistic property operator. This is obtained by enabling the PictureChange option in the %rel block: 

%rel PictureChange 1 # or 2 - see below end 

It may be that the (quasi) relativistic and non-relativistic property operator do produce similar results. In this case, a calculation with picture-change turned off (PictureChange=0) may be a good approximation. This is often the case for valence shell-dominated properties, such as the eletric dipole and polarizability. On the other hand, property calculations involving operators that carry inverse powers of the electron-nucleus distance can be wildly inaccurate 

if picture change effects are ignored. It is therefore highly recommended to turn on picture-change in all (quasi) relativistic property calculations! 

For DKH2, the fully consistent picture-change effects are obtained using the same transformation order for the property operator as for the one-electron Hamiltonian, i.e. setting PictureChange=2, while with PictureChange=1 only first-order changes on the property operators are taken into account, which reduces the computational cost. However, since this is in no way a significant reduction, this choice is not recommended. 

A similar argument applies to X2C, where PictureChange=2 is the formally correct approach and PictureChange=1 is an approximate treatment (see _X2C Derivatives and Properties_ ). 

By default, ORCA tries to choose the most appropriate value of the PictureChange variable depending on the requested properties, as described below (and issues a warning at the start of the output), but explicit user input is always respected. 

- For geometric perturbations with DKH or ZORA the _one-center approximation_ is activated and picture-change corrections are not needed. With X2C, PictureChange=1 is chosen, because it significantly reduces the computational cost. 

- For other properties, in particular core-sensitive ones (i.e. in EPR/NMR), the full picture-change correction is applied. 

- Certain combinations of relativistic Hamiltonian and property operator are not implemented, in which case ORCA prints a warning, or aborts entirely if picture change effects are expected to be significant. 

## **2.13.8 Finite Nucleus Model** 

Composite particles like nuclei have, as opposed to elementary particles, a certain spatial extent. While the pointcharge approximation for nuclei is in general very good in nonrelativistic calculations, in relativistic calculations it might lead to non-negligible errors. A finite-nucleus model is implemented in ORCA – the Gaussian nucleus model of Ref. [139] – and is available for DKH and X2C (but not ZORA) calculations in the ORCA program package. It is accessible from the %rel block via 

%rel FiniteNuc true end 

By default, this keyword is set to false. If the keyword is set to true, finite-nucleus effects are considered in the following integrals: 

- nucleus potential _V_ and its nuclear derivatives; 

- relativistic potential integral _V_<sup>(</sup><sup>_p_)</sup> in DKH and X2C; 

- one-electron part of the spin-orbit (SOC) integrals; 

- electric-field gradient (EFG); 

- contact density integral; 

- Fermi-contact and spin-dipole terms of the EPR hyperfine coupling; and NMR indirect spin-spin coupling tensors; 

- nucleus-orbit coupling integral; 

- angular-momentum integral; 

- NMR shielding integrals over GIAOs. 

## **2.13.9 Keywords** 

Table 2.85: Simple input keywords for relativistic methods. 

|Keyword|Description|
|---|---|
|DKH1|Activate the first-order DKH Hamiltonian|
|DKH2|Activate the second-order DKH Hamiltonian|
|DKH|Activate the second-order DKH Hamiltonian|
|ZORA|Activate the ZORA Hamiltonian|
|IORA|Activate the IORA Hamiltonian|
|X2C|Activate the X2C Hamiltonian|
|DLU-X2C|Activate the X2C Hamiltonian in the DLU approximation|
|RelDLU|Enable the_DLU approximation_(X2C only)|
|Rel1C|Enable the_one-center approximation_|
|RelFull|Disable the one-center and DLU approximations|

Table 2.86: %rel block input keywords for relativistic methods. 

|Keyword|Options|Description|
|---|---|---|
|Method|DKH|Aktivate DKH scalar relativistic Hamiltonian|
||ZORA|Aktivate ZORA scalar relativistic Hamiltonian|
||IORA|Aktivate IORA scalar relativistic Hamiltonian|
||IORAmm|Aktivate IORA scalar relativistic Hamiltonian with van Wuellens<br>modified metric|
||X2C|Aktivate X2C scalar relativistic Hamiltonian|
|ModelPot|1,1,1,1,0|<VeN>, <VC>, <VXa>, <VLDA>, <VPC>Flags for model poten-<br>tial (1: included, 0: not included). <VeN>: nuclear attraction;<VC>:<br>Coulomb (ZORA/IORA only);<VXa>: Xalpha (ZORA/IORA only);<br><VLDA>: VWN-5 correlation (ZORA/IORA only); <VPC>: point<br>charges (X2C only)|
|ModelDens|rhoDKH|Use DKH4 model densities (default). Defines the type of fitted|
|||atomic density that enters the Coulomb potential part of the model<br>potential (has no effect when using DKH).|
||rhoZORA|Use ZORA model densities.|
||rhoHF|Use Hartree-Fock model densities.|
|OneCenter|false|If true, use the_one-center approximation_. Results in an approximate<br>treat-ment of relativistic effects but enables geometry optimizations<br>with all methods and potentials. In addition one gets no gauge nonin-<br>variance errors in ZORA or IORA.|
|C|137.0359895|Specify speed of light used (in a.u.). Synonyms: VELIT,Velocity|
|PictureChange|0|No_picture change_for properties. Determined automatically by de-<br>fault.|
||1|Include_picture change_for properties.|
||2|For DKH use second-order DKH transformation (see section_picture_<br>_change_). For X2C include the response of the unitary decoupling|
|||transformation (see section_Exact Two-Component Theory (X2C)_)|
|FiniteNuc|false/true|Whether to use the_finite nucleus model_(DKH or X2C). Default =<br>false.|
|PrintLevel|1|How much relativistics-related output to print (0-4). Alias for<br>%output Print[P_Rel]|
|_DKH specific:_|||
|Order|2|Set order of DKH Hamiltonian (1 or 2)|
|fpFWtrafo|true/false|Kind of Foldy-Wouthuysen transformation used for EPR with DKH<br>(seeSection 2.13.4). true: fpFW;false: fπFW|
|_ZORA specific:_|||
|ScaleZORA|false/true|Whether to scale the orbital energies (single points only)<br>f|
|Xalpha<br>_i_|0.7|Default value for Xalpha potential. Has effect only if VXa is included|
|_X2C specific:_|||
|DLU|false/true|If true, use the_DLU approximation_for X2C (mutually exclusive with<br>OneCenter)|
|LightAtomThresh|0|Highest atomic number treated as non-relativistic in the_DLU approx-_<br>_imation_.|
|StorageLevel|0|X2C intermediate storage level. 0= do not store anything (not always<br>available).|
||1|Store integral derivatives.|
||2|<br>1+ derivatives of R and X (default, minimum for DLU).|
||3|2+ derivatives of L.|
||4<br>5|3+ derivatives of \tilde{S}.<br>4+ derivatives of of D and M.|


