# **4.1 Geometry Optimizations** 

ORCA is able to calculate equilibrium structures (minima and transition states) using the quasi Newton update procedure with the well known BFGS update [608, 609, 610, 611, 612, 613], the Powell or the Bofill update. The optimization can be carried out in either redundant internal (recommended in most cases) or Cartesian displacement coordinates. As initial Hessian the user can choose between a diagonal initial Hessian, several model Hessians (Swart, Lindh, Almloef, Schlegel), an exact Hessian and a partially exact Hessian (both recommended for transition state optimization) for both coordinate types. In redundant internal coordinates several options for the type of step to be taken exist. The user can define constraints via two different paths. He can either define them directly (as bond length, angle, dihedral, Cartesian, or generalized redundant constraints) or he can define several fragments and constrain the fragments internally and with respect to other fragments. The ORCA optimizer can be used as an external optimizer, i.e.the energy and gradient calculations done by ORCA. 

The usage of analytic gradients is necessary for efficient geometry optimization. In ORCA 5.0, the following methods provide analytic first derivatives 

- Hartree-Fock (HF) and DFT (including the RI, RIJK and RIJCOSX approximations) 

- MP2, RI-MP2 and DLPNO-MP2 

- TD-DFT for excited states 

- CAS-SCF 

When the analytic gradients are not available, it is possible to evaluate the first derivatives numerically by finite displacements. This is available for all methods. 

Some methods for locating transition states (TS) require second derivative matrices (Hessian), implemented analytically for HF, DFT and MP2. Additionally, several approaches to construct an initial approximate Hessian for TS optimization are available. A very useful feature for locating complicated TSs is the Nudged-Elastic Band method in combination with the TS finding algorithm (NEB-TS, ZOOM-NEB-TS). An essential feature for chemical processes involving excited states is the conical intersection optimizer. Another interesting feature are MECP (Minimum Energy Crossing Point) optimizations. 

For very large systems ORCA provides a very efficient L-BFGS optimizer, which makes use of the orca_md module. It can also be invoked via simple keywords described at the end of this section. 

## **4.1.1 Basic Usage** 

The use of the geometry optimization module is relatively straightforward.<sup>1</sup> Here are some typical examples: 

! BLYP SVP Opt * int 0 1 C 0 0 0 0.0000 0.000 0.00 

> 1 But that doesn’t mean that geometry optimization itself is straightforward! Sometimes, even when it is not expected the convergence can be pretty bad and it may take a better starting structure to come to a stationary point. In particular floppy structures with many possible rotations around single bonds and soft dihedral angle modes are tricky. It may sometimes be advantageous to compute a Hessian matrix at a “cheap” level of theory and then do the optimization in Cartesian coordinates starting from the calculated Hessian. 

O 1 0 0 1.2029 0.000 0.00 H 1 2 0 1.1075 122.016 0.00 H 1 2 3 1.1075 122.016 180.00 * 

ORCA employs the _RIJ_ by default. If this is not wanted, RI can be deactivated generally by using the !NoRI keyword. An optimization of the first excited state of ethylene: 

! LIBXC(BLYP) SVP OPT %tddft IRoot 1 end * xyz 0 1 C 0.000000 0.000000 0.666723 C 0.000000 0.000000 -0.666723 H 0.000000 -0.928802 1.141480 H -0.804366 -0.464401 -1.341480 H 0.000000 0.928802 1.241480 H 0.804366 0.464401 -1.241480 * 

### **Optimizing Only Selected Atoms** 

By default, all atoms are optimized. To optimize only a subset of the atoms, define the atoms that should be relaxed as ActiveAtoms in the %geom block: 

! BLYP SVP Opt %geom ActiveAtoms {9:11} end end *XYZ 0 1 O 125.579039 162.321955 143.128620 H 125.982719 163.172550 143.462957 H 124.973215 162.637830 142.414716 O 126.792073 164.807080 143.714209 H 126.835315 165.092624 142.773768 H 126.147575 165.416006 144.124886 O 126.710539 165.351346 140.915821 H 125.848133 165.590017 140.516837 H 127.327961 165.853193 140.351369 O 126.445020 162.340461 140.511452 H 126.726524 163.274879 140.540323 H 126.489551 162.091892 141.480564 O 128.862801 160.950711 140.757618 H 127.981852 161.079858 140.343626 H 129.193837 161.864525 140.706226 * 

For a normal geometry optimization with the ActiveAtoms keyword, only the active atoms are optimized. Atoms outside the list are held at their starting Cartesian positions by constraints. Their nuclear coordinates do not change during the optimization. 

The energy and gradient are still computed for the full system. The optimizer uses the gradient components of the extended active region, so the active atoms feel the static field of the fixed atoms even though the fixed atoms do not move. Atom indices and ranges are specified as for other atom selections, e.g. {0 2 5:8}, and several entries can be combined. 

### ⚠ **Warning** 

For multiscale simulations and molecular dynamics, define the active region in the %qmmm block instead (see _Active Atoms in Combination with Optimization, Frequency Calculation, MD_ ). 

### ⚠ **Warning** 

If ActiveAtoms is defined in the %geom block and a frequency calculation is requested in the same job, e.g. with !Opt Freq or !Freq, the frequency calculation is performed as a Partial Hessian Vibrational Analysis (PHVA). See _Partial Hessian Vibrational Analysis_ [603] for details. This applies to pure QM calculations as well, not only to multiscale calculations. Remove ActiveAtoms from %geom if frequencies of the full system are required. 

### **Geometry Optimization Thresholds** 

The convergence thresholds for geometry optimizations can generally be controlled via the %geom block (see _Geometry Optimization Keywords_ ). For convenience, ORCA offers some simple input keywords to choose reasonable sets of thresholds. The respective keywords are !CrudeOpt, !SloppyOpt, !LooseOpt, !Opt/!NormalOpt (default), !TightOpt, and !VeryTightOpt. The tolerance settings toggled by these keywords are summarized in Table 4.1. Individual keywords and more options to control the optimization thresholds can be found in Table 4.5. 

Table 4.1: Thresholds for geometry optimization convergence keywords. 

|Variable<br>Value|Comment|
|---|---|
|_Crude_(!CrudeOpt/Convergence crude)||
|TolE<br>4e-4|Max. allowed energy change in a.u.|
|TolMaxG<br>1e-2|Max. allowed gradient component in a.u.|
|TolRMSG<br>5e-3<br>|Max. allowed RMS gradient in a.u.<br>|
|TolMaxD<br>1000|Max. allowed displacement in a.u.|
|TolRMSD<br>1000<br>|Max. allowed RMS displacement in a.u.<br> f|
|TolESC<br>1000<br>|Max. allowed energy difference in surface crossing opt.|
|_Sloppy_(!SloppyOpt/Convergence sloppy)||
|TolE<br>8e-5|Max. allowed energy change in a.u.|
|TolMaxG<br>5e-3|Max. allowed gradient component in a.u.|
|TolRMSG<br>1e-3|Max. allowed RMS gradient in a.u.|
|TolMaxD<br>3e-2<br>|Max. allowed displacement in a.u.<br>|
|TolRMSD<br>2e-2|Max. allowed RMS displacement in a.u.|
|TolESC<br>3e-3|Max. allowed energy difference in surface crossing opt.|
|_Loose_(!LooseOpt/Convergence loose)||
|TolE<br>3e-5|Max. allowed energy change in a.u.|
|TolMaxG<br>2e-3|Max. allowed gradient component in a.u.|
|TolRMSG<br>5e-4|Max. allowed RMS gradient in a.u.|
|TolMaxD<br>1e-2|Max. allowed displacement in a.u.|
|TolRMSD<br>7e-3|Max. allowed RMS displacement in a.u.|
|TolESC<br>1e-3|Max. allowed energy difference in surface crossing opt.|
|_Normal_(!Opt/Convergence normal)||
|TolE<br>5e-6|Max. allowed energy change in a.u.|
|TolMaxG<br>3e-4|Max. allowed gradient component in a.u.|
|TolRMSG<br>1e-4|Max. allowed RMS gradient in a.u.|
|TolMaxD<br>4e-3|Max. allowed displacement in a.u.|
|TolRMSD<br>2e-3|Max. allowed RMS displacement in a.u.<br>f|
|TolESC<br>1e-4|Max. allowed energy difference in surface crossing opt.|
|_Tight_(!TightOpt/Convergence tight)||
|TolE<br>1e-6<br>|Max. allowed energy change in a.u.<br>|
|TolMaxG<br>1e-4|Max. allowed gradient component in a.u.|
|TolRMSG<br>3e-5|Max. allowed RMS gradient in a.u.|
|TolMaxD<br>1e-3|Max. allowed displacement in a.u.|
|TolRMSD<br>6e-4|Max. allowed RMS displacement in a.u.|
|TolESC<br>2e-5|Max. allowed energy difference in surface crossing opt.|
|_VeryTight_(!VeryTightOpt/Convergence veryt|ight)|
|TolE<br>2e-7|Max. allowed energy change in a.u.|
|TolMaxG<br>3e-5|Max. allowed gradient component in a.u.|
|TolRMSG<br>8e-6|Max. allowed RMS gradient in a.u.|
|TolMaxD<br>2e-4|Max. allowed displacement in a.u.|

continues on next page 

Table 4.1 – continued from previous page 

|Variable|Value|Comment|
|---|---|---|
|TolRMSD|1e-4|Max. allowed RMS displacement in a.u.|
|TolESC|4e-6|Max. allowed energydifference in surface crossingopt.|

## **4.1.2 Initial Hessian for Minimization** 

The convergence of a geometry optimization crucially depends on the quality of the initial Hessian. In the simplest case it is taken as a unit matrix (in redundant internal coordinates we use 0.5 for bonds, 0.2 for angles and 0.1 for dihedrals and improper torsions). However, simple model force-fields like the ones proposed by Schlegel, Lindh, Swart or Almlöf are available and lead to much better convergence. The different guess Hessians can be set via the InHess option which can be either unit, Almloef, Lindh, Swart or Schlegel in redundant internal coordinates, further shown in the keywords list found within Section _Geometry Optimization Keywords_ . Since version 2.5.30, these model force-fields (built up in internal coordinates) can also be used in optimizations in Cartesian coordinates. 

For minimizations we recommend the Almloef Hessian, which is the default for minimizations. The Lindh and Schlegel Hessian yield a similar convergence behaviour. There is also the option for the Swart model Hessian, which is less parametrized and should improve for weakly interacting and/or unusual structures. Of course the best Hessian is the exact one. Read may be used to input an exact Hessian or one that has been calculated at a lower level of theory (or a “faster” level of theory). From version 2.5.30 on this option is also available in redundant internal coordinates. But we have to point out that the use of the exact Hessian as initial one is only of little help, since in these cases the convergence is usually only slightly faster, while at the same time much more time is spent in the calculation of the initial Hessian. 

To sum it up: we advise to use one of the simple model force-fields for minimizations. 

## **4.1.3 Coordinate Systems for Optimizations** 

The coordinate system for the optimization can be chosen by the coordsys variable that can be set to cartesian or redundantwithin the %geom block. The default is the redundant internal coordinate system. If the optimization with redundant fails, you can still try cartesian. If the optimization is then carried out in Cartesian displacement coordinates with a simple model force-field Hessian, the convergence will be only slightly slower. With a unit matrix initial Hessian very slow convergence will result. 

A compound job two_step_opt.inp that first computes a semi-empirical Hessian to start from is shown below: 

* int 0 1 C 0 0 0 0 0 0 O 1 0 0 1.3 0 0 H 1 2 0 1.1 110 0 H 1 2 3 1.1 110 180 * %compound _# Step 1: semiempirical calculation of the Hessian_ New_Step ! AM1 NumFreq Step_End _# Step 2: optimization starting from previous Hessian_ New_Step !B3LYP def2-svp def2/J Opt %geom InHess Read InHessName "two_step_opt_Compound_1.hess" _# this file must be either a .hess file from a # frequency run or, a .opt/.carthess file left over from a # previous geometry optimization_ end 

Step_End 

End 

### 💡 **Tip** 

- For transition metal complexes MNDO, AM1 or PM3 Hessians are not available. You can use ZINDO/1 or NDDO/1 Hessians instead. They are of lower quality than MNDO, AM1 or PM3 for organic molecules but they are still far better than the standard unit matrix choice. 

- If the quality of the initial semi-empirical Hessian is not sufficient you may use a “quick” RI-DFT job (e.g. BP def2-sv(p) defgrid1) 

- In semi-empirical geometry optimizations on larger molecules or in general when the molecules become larger the redundant internal space may become large and the relaxation step may take a significant fraction of the total computing time. 

For condensed molecular systems and folded molecules (e.g. a U-shaped carbon chain) atoms can get very close in space, while they are distant in terms of number of bonds connecting them. As damping of optimization steps in internal coordinates might not work well for these cases, convergence can slow down. ORCA’s automatic internal coordinate generation takes care of this problem by assigning bonds to atom pairs that are close in real space, but distant in terms of number of bonds connecting them. See keywords AddExtraBonds, AddExtraBonds_MaxLength, and AddExtraBonds_MaxDist within the keyword list found in Section _Geometry Optimization Keywords_ . 

For solid systems modeled as embedded solids the automatically generated set of internal coordinates might become very large, rendering the computing time spent in the optimization routine unnecessarily large. Usually, in such calculations the cartesian positions of outer atoms, coreless ECPs and point charges are constrained during the optimization - thus most of their internal coordinates are not needed. By requesting ReduceRedInts true within the %geom block only the required needed internal coordinates (of the constrained atoms) are generated. 

OBS: If the step in redundant fails badly and only Cartesian constrains are set (or no constrains), ORCA will fallback to a cartesian step automatically. This can be turned off by setting CARTFALLBACK to FALSE. 

### **Redundant Internal Coordinates** 

Redundant internal coordinates work in a space of internal coordinates (stretches, bends, dihedral angles, and improper torsions), with an additional type of bend used when a normal bend would be close to 180<sup>_◦_</sup> . In redundant internal coordinates the full primitive set is retained, and the Hessian and gradient are transformed into this – potentially large – space. In redundant internal coordinates, this space may be 2-4 times larger than the nonredundant subspace, which has a dimension of 3 _N_ atoms _−_ 6(5). Since diagonalization or inversion scales cubically, the computational overhead relative to nonredundant coordinates can easily reach a factor of 8–64. As a result, redundant internal coordinates involve many unnecessary operations, which can become time-consuming when the number of primitive internal coordinates exceeds ~2000 (a not uncommon situation). This timing issue can be particularly severe in semiempirical calculations, where energy and gradient evaluations are relatively inexpensive. 

We briefly outline the theoretical background which is not difficult to understand: 

Suppose, we have a set of _nI_ (redundant) primitive internal coordinates **q** constructed by some recipe and a set of _nC_ = 3 _N_ atoms Cartesian coordinates **x** . The B-matrix is defined as: 

<!-- Start of picture text -->
Bij = ∂qi (4.1)<br>∂xj<br><!-- End of picture text -->

This matrix is rectangular. In order to compute the internal gradient one needs to compute the “generalized inverse” of **B** . However, since the set of primitive internals is redundant the matrix is rank-deficient and one has to be careful. In practice one first computes the _nI × nI_ matrix **G** : 

<!-- Start of picture text -->
G  =  BB T (4.2)<br><!-- End of picture text -->

The generalized inverse of **G** is denoted **G**<sup>_−_</sup> and is defined in terms of the eigenvalues and eigenvectors of **G** : 

<!-- Start of picture text -->
Λ − 1 0<br>G − = (4.3)<br>R 0 0 R<br>� U � T � �� U �<br><!-- End of picture text -->

Here **U** are the eigenvectors belonging to the nonzero eigenvalues **Λ** which span the nonredundant space and **R** are the eigenvectors of the redundant subspace of the primitive internal space. If the set of primitive internals is carefully chosen, then there are exactly 3 _N_ atoms _−_ 6(5) nonzero eigenvalues of **G** . Using this matrix, the gradient in internal coordinates can be readily computed from the (known) Cartesian gradient: 

<!-- Start of picture text -->
g q =  G − Bg x (4.4)<br><!-- End of picture text -->

The initial Hessian is formed directly in the redundant internal space and then itself or its inverse is updated during the geometry optimization. 

Before generating the Newton step we have to ensure that the displacements take place only in the nonredundant part of the internal coordinate space. For this purpose a projector _P_<sup>_′_</sup> : 

<!-- Start of picture text -->
P ′ =  GG − =  G − G (4.5)<br><!-- End of picture text -->

is applied on both the gradient and the Hessian: 

<!-- Start of picture text -->
g ˜ q =  P ′ gq (4.6)<br><!-- End of picture text -->

<!-- Start of picture text -->
H ˜ q =  P ′ HqP ′ +  α  ( 1  − P ′ ) (4.7)<br><!-- End of picture text -->

The second term for _H_<sup>˜</sup> sets the matrix elements of the redundant part of the internal coordinate space to very large values ( _α_ = 1000). 

### **Modifying Redundant Internal Coordinates** 

ORCA automatically builds a set of redundant internal coordinates from the initial geometry provided. This default set can, however, be customized by the user through the manual addition or removal of selected coordinates using specific input directives. Introducing particular redundant coordinates can be advantageous–or even necessary– in certain cases. For example, explicitly adding key bonds may significantly accelerate _transition-state geometry optimizations_ , while a generalized redundant coordinate must be defined when performing _constrained optimizations_ or _scans_ along a given coordinate. 

Simple internal coordinate modifications can be requested via the modify_internal block within %geom. Each coordinate specification is enclosed in curly braces {}. The first character indicates the coordinate type: B(ond), A(ngle), D(ihedral), C(artesian X, Y, and Z components), or X, Y, Z for individual Cartesian components. This is followed by the atomic indices involved (counting from zero), as required by the coordinate type. The wildcard * may be used to denote any atom. Finally, the action to be performed is specified as A(dd) or R(emove). Some representative examples are: 

%geom modify_internal { B 10 0 A } # add a bond between atoms 10 and 0 { B 10 * A } # add all bonds to atom 10 { B * * A } # add all possible bonds { A 8 9 10 R } # remove the angle defined by 8-9-10 { A 8 9 * R } # remove all angles defined by 8-9-* { A 8 * 9 R } # remove all angles of the form 8-*-9 { A * * 9 R } # remove all angles *-*-9 { A * * * R } # remove all angles { D 7 8 9 10 R } # remove dihedral 7-8-9-10 { D 7 8 9 * R } # remove all dihedrals 7-8-9-* { D 7 8 * * R } # remove all dihedrals 7-8-*-* { D 7 * * * R } # remove all dihedrals 7-*-*-* { C 7 A } # add X, Y, Z Cartesian coordinates of atom 7 { X 7 A } # add X Cartesian of atom 7 

{ Y 7 A } # add Y Cartesian of atom 7 { Z 7 A } # add Z Cartesian of atom 7 { Z * A } # add Z Cartesian for all atoms ... end end 

### ⚠ **Important** 

- The modify_internal input is limited to 200 pairs of curly braces {}. 

- The total number of redundant internal coordinates is limited to 20.000 bonds and Cartesian coordinates, 40.000 angles, and 60.000 dihedrals. Use wildcards * with caution, as they may generate a very large number of coordinates. 

- Any angle close to linearity will be automatically excluded when using * together with A(dd). 

- When a model Hessian is used, Cartesian components are obtained by transforming the Hessian back from internal coordinates. Removing B(ond), A(ngle), or D(ihedral) coordinates may therefore affect the model Hessian values assigned to Cartesian components. (if all Bonds, Angles, and Dihedrals are removed Model Hessian defaults to identity) 

- A user-defined value for the initial Hessian on Cartesian components can be specified by setting DCARTINHESS true and DCARTIHESS to the desired value in the %geom block. 

- Modifications to redundant internal coordinates are applied sequentially, in the order specified within the modify_internal block. 

- Redundant coordinates are constructed in internal-coordinate space by default; therefore, Cartesian coordinates cannot be removed. 

### ⚠ **Warning** 

- Modifying redundant internal coordinates is an advanced feature. Removing essential coordinates may lead to convergence problems or even program crashes if matrices become zero-dimensional. 

### **Including Generalized Internal Coordinates** 

ORCA additionally accepts user-defined generalized internal coordinates (GICs) expressed as linear combinations of up to eight terms involving bonds, angles, dihedrals, and/or Cartesian components. These definitions must be provided within the Add_GIC (add generalized internal coordinate) block in %geom. In this case, each GIC is defined within a pair of curly braces {}, inside which the corresponding linear combination is specified. 

For example, the difference between the bond distances 0–4 and 0–5 may be included as follows: 

%geom Add_GIC { 1.0 {B 0 4} -1.0 {B 0 5} } end end 

This coordinate can be found in the ORCA output at the end of the Redundant Internal Coordinates table. 

--------------------------------------------------------------------------Redundant Internal Coordinates (Angstroem and degrees) Definition Value dE/dq Step New-Value ---------------------------------------------------------------------------... (continues on next page) 

18. GC( 1.0000 B(Cl 4,C 0) -1.0000 B(Br 5,C 0) ) -1.01 -0.020964 0.00 -1.01 

In the same manner, angle terms are specified using the format {A - - - }, dihedral terms using {D - - - - }, and Cartesian components using {X - }, {Y - }, and {Z - }. 

Multiple GICs can be defined within a single Add_GIC block, and multiple Add_GIC blocks can be included in a single input. For example, the input below: 

%geom Add_GIC {1.0 {B 0 4} - 1.0 {B 0 5}} {-0.73 {A 0 1 2} + 0.44 {D 4 0 1 5} + 0.33 {X 4}} end Add_GIC {0.95 {Y 4} - 0.55 {Z 5}} end end 

Produces the following output: 

|-----------|-----------<br>Redund|----<br>ant|---------<br>Internal|---------------<br> Coordinates|---------------|
|---|---|---|---|---|---|
|-----------<br>Defini<br>-----------|-----------<br>tion<br>-----------|----<br>----|---------<br>---------|---------------<br>Initial Value<br>---------------|---------------<br>Approx d2E/dq<br>---------------|
|...||||||
|23. GC(||||||
|1.0000|B(Cl<br>4,C|0)||||
|-1.0000|B(Br<br>5,C|0)||||
|)||||-1.3531|0.331883|
|24. GC(||||||
|-0.7300|A(C<br>0,H|1,H|2)|||
|0.4400|D(Br<br>5,H|1,C|0,Cl|4)||
|0.3300|C_X(Cl<br>4)|||||
|)||||0.7802|0.010000|
|25. GC(||||||
|0.9500|C_Y(Cl<br>4)|||||
|-0.5500|C_Z(Br<br>5)|||||
|)<br>-----------|-----------|----|---------|0.1772<br>---------------|0.176705<br>---------------|

### ⚠ **Important** 

- The definition of Add_GIC requires the user to provide a numerical coefficient for every component of the linear combination. Therefore, definitions like { {B 0 4} - {B 0 5} } or using parentheses, as in { 0.5 ({B 0 4} - {B 0 5}) }, are **not** allowed. In this case, the coefficients must be explicit; for example: { 0.5 {B 0 4} - 0.5 {B 0 5} }. 

- Each GIC definition may contain up to 8 terms in the linear combination. 

- ORCA does not check for duplicate GICs; it is the user’s responsibility to ensure that no duplicates are defined. 

- Unlike Redundant Internal Coordinates, GICs have no hard limit in ORCA. However, the components included in a GIC are automatically included as Redundant Internal Coordinates, which effectively imposes a soft limit on the total number of coordinates that can be used. 

- Inclusion of angles that are close to linearity is not allowed, as the corresponding Internal Coordinate 

become problematic. 

- GICs may duplicate Redundant Internal Coordinates. For example, defining Add_GIC { 1.0 {B 0 4} } end results in the duplication of Bond 0–4. This is not entirely harmless, as the geometry optimization step in redundant coordinates will be distributed between the duplicated coordinates, potentially leading to numerical differences in the geometry optimization results. 

### **Coordinate Steps** 

A Quasi-Newton (QN) step is the simplest choice to update the coordinates and is given by: 

<!-- Start of picture text -->
∆ q =  −H ˜ q − 1 g ˜ q (4.8)<br><!-- End of picture text -->

A more sophisticated step is the rational function optimization step which proceeds by diagonalizing the augmented Hessian: 

<!-- Start of picture text -->
g q<br>=  v (4.9)<br>� Hg qq 0 ��∆1 q � �∆1 q �<br><!-- End of picture text -->

The lowest eigenvalue _ν_ 0 approaches zero as the equilibrium geometry is approached and the nice side effect of the optimization is a step size control. Towards convergence, the RFO step is approaching the quasi-Newton step and before it leads to a damped step is taken. In any case, each individual element of ∆ **q** is restricted to magnitude MaxStep and the total length of the step is restricted to Trust. In the RFO case, this is achieved by minimizing the predicted energy on the hypersphere of radius Trust which also modifies the direction of the step while in the quasi-Newton step, the step vector is simply scaled down. 

Thus, the new geometry is given by: 

<!-- Start of picture text -->
q new =  q old + ∆ q (4.10)<br><!-- End of picture text -->

However, which Cartesian coordinates belong to the new redundant internal set? This is a somewhat complicated problem since the relation between internals and Cartesians is very nonlinear and the step in internal coordinates is not infinitesimal. Thus, an iterative procedure is taken to update the Cartesian coordinates. First of all consider the first (linear) step: 

<!-- Start of picture text -->
∆ x  =  A ∆ q (4.11)<br><!-- End of picture text -->

with **A** = **B**<sup>_T_</sup> **G**<sup>_−_</sup> . With the new Cartesian coordinates **x** _k_ +1 = **x** _k_ +∆ **x** a trial set of internals **q** _k_ +1 can be computed. This new set should ideally coincide with **q** new but in fact it usually will not. Thus, one can refine the Cartesian step by forming 

<!-- Start of picture text -->
∆∆ q  =  q new  − q k +1 (4.12)<br><!-- End of picture text -->

which should approach zero. This leads to a new set of Cartesians ∆ **x**<sup>_′_</sup> = **A** ∆∆ **q** which in turn leads to a new set of internals and the procedure is iterated until the Cartesians do not change and the output internals equal **q** _new_ within a given tolerance (10<sup>_−_7</sup> RMS deviation in both quantities is imposed in ORCA). 

### **Constrained Optimization** 

Constraints on the redundant internal coordinates can be imposed by modifying the above projector _P_<sup>_′_</sup> with a projector for the constraints _C_ : 

<!-- Start of picture text -->
P  =  P ′ − P ′ C  ( CPC ) − 1 CP ′ (4.13)<br><!-- End of picture text -->

_C_ is a diagonal matrix with 1’s for the constraints and 0’s elsewhere. The gradient and the Hessian are projected with the modified projector: 

<!-- Start of picture text -->
g ˜ q =  Pgq (4.14)<br><!-- End of picture text -->

<!-- Start of picture text -->
H ˜ q =  PHqP +  α  (1  − P ) (4.15)<br><!-- End of picture text -->

<!-- Start of picture text -->
705<br><!-- End of picture text -->

### **Running Constrained Optimizations - Examples** 

You can perform constrained optimizations which can, at times, be extremely helpful. This works as shown in the following example: 

! RKS B3LYP/G SV(P) Opt %geom Constraints { B 0 1 1.25 C } { A 2 0 3 120.0 C } end end * int 0 1 C 0 0 0 0.0000 0.000 0.00 O 1 0 0 1.2500 0.000 0.00 H 1 2 0 1.1075 122.016 0.00 H 1 2 3 1.1075 122.016 180.00 * 

Constraining bond distances : { B N1 N2 value C } Constraining bond angles : { A N1 N2 N1 value C } Constraining dihedral angles : { D N1 N2 N3 N4 value C } Constraining cartesian coordinates : { C N1 C } Constraining only X-coordinates : { X N1 C } Constraining only Y-coordinates : { Y N1 C } Constraining only Z-coordinates : { Z N1 C } Constraining GIC defined in ADD_GIC: { G N1 value C } 

### ℹ **Note** 

- Like for normal optimizations you can use numerical gradients (see _Numerical Gradients_ .) for constrained optimizations. In this case the numerical gradient will be evaluated only for non-constrained coordinates, saving a lot of computational effort, if a large part of the structure is constrained. 

- “value” in the constraint input is optional. If you do not give a value, the present value in the structure is constrained. For cartesian constraints you can’t give a value, but always the initial position is constrained. 

- It is recommended to use a value not too far away from your initial structure. 

- For GIC constraints, the coordinate should be defined in the _Add_GIC_ block, and N1 refers to the GIC number, counted from zero. 

- For GIC constraints, positions and distances should be expressed in angstroms, and angles in radians. 

- For bonds, angles, and dihedrals, it is possible to constrain entire sets of coordinates using * as a wildcard. 

all bond lengths where N1 is involved : { B N1 * C} all bond lengths : { B * * C} all bond angles where N2 is the central atom: { A * N2 * C } all bond angles : { A * * * C } all dihedral angles with central bond N2-N3 : { D * N2 N3 * C } all dihedral angles : { D * * * * C } 

- For Cartesian constraints (full or X/Y/Z-only) lists of atoms can be defined: 

a list of atoms (10 to 17) with Cartesian constraints : { C 10:17 C} a list of atoms (0 to 5) with Cartesian Y constraints : { Y 0:5 C} 

- If there are only a few coordinates that have to be optimized you can use the invertConstraints option: 

%geom Constraints { B 0 1 C } end invertConstraints true # only the C-O distance is optimized # does not affect Cartesian coordinates end 

- In some cases it is advantageous to optimize only the positions of the hydrogen atoms and let the remaining molecule skeleton fixed: 

%geom optimizehydrogens true end 

### ℹ **Note** 

- In the special case of a fragment optimization (see next point) the optimizehydrogens keyword does not fix the heteroatoms, but ensures that all hydrogen positions are relaxed. 

- In Cartesian optimization, only Cartesian constraints are allowed. 

### **Constrained Fragments and Molecular Cluster Optimization** 

The constrained fragments option was implemented in order to provide a convenient way to handle constraints for systems consisting of several molecules. The difference to a common optimization lies in the coordinate setup. In a common coordinate setup the internal coordinates are built up as described in the following: 

In a first step, bonds are constructed between atom pairs which fulfill certain (atom type specific) distance criteria. If there are fragments in the system, which are not connected to each other (this is the case when there are two or more separate molecules), an additional bond is assigned to the nearest atom pair between the nonbonded fragments. All other internal coordinates are constructed on the basis of this set of bonds. Here, in a second step, bond angles are constructed between the atoms of directly neighboured bonds. If such an angle reaches more than 175<sup>_◦_</sup> , a special type of linear angles is constructed. In a third step, dihedral angles (and improper torsions) are constructed between the atoms of directly neighbouring angles. 

If the constrained fragments option is switched on, the set of bonds is constructed in a different way. The user defines a number of fragments (details on fragments definition can be found in _Fragment Specification_ section. 

For each fragment a full set of bonds (not seeing the atoms of the other fragments) is constructed as described above. When using this option, the user also has to define which fragments are to be connected. The connection between these fragments can either be user-defined or automatically chosen. If the user defines the connecting atoms N1 and N2, then the interfragmental bond is the one between N1 and N2. If the user does not define the interfragmental bond, it is constructed between the atom pair with nearest distance between the two fragments. Then the angles and dihedrals are constructed upon this (different) set of bonds in the already described fashion. 

Now let us regard the definition of the fragment constraints: A fragment is constrained internally by constraining all internal coordinates that contain only atoms of the respective fragment. The connection between two fragments A and B is constrained by constraining specific internal coordinates that contain atoms of both fragments. For bonds, one atom has to belong to fragment A and the other atom has to belong to fragment B. Regarding angles, two atoms have to belong to fragment A and one to fragment B and vice versa. With respect to dihedrals, only those are constrained where two atoms belong to fragment A and the other two belong to fragment B. 

Here is an example : if you want to study systems, which consist of several molecules (e.g. the active site of a protein) with constraints, then you can either use cartesian constraints (see above) or use ORCA’s fragment constraint option. ORCA allows the user to define fragments in the system. For each fragment one can then choose separately whether it should be optimized or constrained. Furthermore, it is possible to choose fragment pairs whose distance and orientation with respect to each other should be constrained. Here, the user can either define the atoms which make up the connection between the fragments, or the program chooses the atom pair automatically via a closest distance criterion. ORCA then chooses the respective constrained coordinates automatically. An example for this procedure is shown below. 

The coordinates are taken from a crystal structure [PDB-code 2FRJ]. In our gas phase model we choose only a small part of the protein, which is important for its spectroscopic properties. Our selection consists of a hemegroup (fragment 1), important residues around the reaction site (lysine (fragment 2) and histidine (fragment 3)), an important water molecule (fragment 4), the NO-ligand (fragment 5) and part of a histidine (fragment 6) coordinated to the heme-iron. In this constrained optimization we want to maintain the position of the heteroatoms of the heme group. Since the protein backbone is missing, we have to constrain the orientation of lysine and histidine (fragments 2 and 3) side chains to the heme group. All other fragments (the ones which are directly bound to the heme-iron and the water molecule) are fully optimized internally and with respect to the other fragments. Since the crystal structure does not reliably resolve the hydrogen positions, we relax also the hydrogen positions of the heme group. 

_# !! If you want to run this optimization: be aware # !! that it will take some time!_ ! BP86 SV(P) Opt %geom ConstrainFragments { 1 } end # constrain all internal # coordinates of fragment 1 ConnectFragments {1 2 C 12 28} # connect the fragments via the atom pair 12/28 and 15/28 and {1 3 C 15 28} # constrain the internal coordinates connecting # fragments 1/2 and 1/3 {1 5 O} {1 6 O} {2 4 O} {3 4 O} end optimizeHydrogens true # do not constrain any hydrogen position end * xyz 1 2 Fe(1) -0.847213 -1.548312 -1.216237 newgto "TZVP" end 

|N(5)|-0.712253|-2.291076|0.352054|(continued from previous page)<br>newgto"TZVP"end|
|---|---|---|---|---|
|O(5)|-0.521243|-3.342329|<br>0.855804|<br>newgto "TZVP" end|
|N(6)<br>|-0.953604<br>|-0.686422<br>|-3.215231 <br>|newgto "TZVP" end<br>|
|N(3)<br>N(3)|-0.338154<br>-0.868050|-0.678533<br>0.768738|3.030265 <br>4.605152|newgto "TZVP" end<br>newgto "TZVP" end|
|N(6)|-1.770675|0.099480|-5.112455|newgto "TZVP" end|
|N(1)<br>N(1)|-2.216029<br>-2.371465|-0.133298<br>-2.775999|-0.614782 <br>-1.706931|newgto "TZVP" end<br>newgto"TZVP"end|
|N(1)|0.489683|-2.865714|<br>-1.944343|<br>newgto "TZVP" end|
|N(1)|0.690468|-0.243375|-0.860813|newgto "TZVP" end|
|N(2)|1.284320|3.558259|6.254287||
|C(2)|5.049207|2.620412|6.377683||
|C(2)|3.776069|3.471320|6.499073||
|C(2)|2.526618|2.691959|6.084652||
|C3|-0599599|-0564699|6760567||
|()<br>|.<br>|.<br>|.<br>||
|C(3)<br>|-0.526122<br>|-0.400630<br>|5.274274<br>||
|C(3)|-0.194880|-1.277967|4.253789||
|C(3)|-0.746348|0.566081|3.234394||
|C(6)|0.292699|0.510431|-6.539061||
|C(6)|-0.388964|0.079551|-5.279555||
|C(6)|0.092848|-0.416283|-4.078708||
|C(6)|-2.067764|-0.368729|-3.863111||
|C(1)|-0.663232|1.693332|-0.100834||
|C(1)|-4.293109|-1.414165|-0.956846||
|C(1)<br>C(1)|-1.066190<br>2.597468|-4.647587<br>-1.667470|-2.644424<br>-1.451465||
|C(1)|-1.953033|1.169088|-0.235289||
|C(1)<br>|-3.187993<br>|1.886468<br>|0.015415<br>||
|C(1)|-4.209406|0.988964|-0.187584||
|C(1)|-3.589675|-0.259849|-0.590758||
|C(1)|-3.721903|-2.580894|-1.476315||
|C(1)|-4.480120|-3.742821|-1.900939||
|C(1)|-3.573258|-4.645939|-2.395341||
|C(1)|-2.264047|-4.035699|-2.263491||
|C(1)<br>C(1)|0.211734<br>1.439292|-4.103525<br>-4.787113|-2.488426<br>-2.850669||
|C(1)|2.470808|-3.954284|-2.499593||
|C(1)|1.869913|-2.761303|-1.932055||
|C(1)|2.037681|-0.489452|-0.943105||
|C(1)|2779195|0652885|-0459645||
|C(1)|.<br>1.856237|.<br>1.597800|.<br>-0.084165||
|C(1)|0.535175|1.024425|-0.348298||
|O(4)|-1.208602|2.657534|6.962748||
|H(3)|-0.347830|-1.611062|7.033565||
|H(3)|-1.627274|-0.387020|7.166806||
|H(3)|0.121698|0.079621|7.324626||
|H(3)|0134234|-2323398|4336203||
|H(3)|.<br>-1.286646|.<br>1.590976|.<br>5.066768||
|H(3)|-0.990234|1.312025|2.466155||
|H(4)|-2.043444|3.171674|7.047572||
|H(2)<br>H2|1.364935<br>0354760|4.120133<br>3035674|7.126900<br>6348933||
|()<br>H(2)|.<br>1.194590|.<br>4.240746|.<br>5.475280||
|H(2)|2.545448|2.356268|5.027434||
|H(2)|2.371622|1.797317|6.723020||
|H(2)|3.874443|4.385720|5.867972||
|2|3657837|3815973|7554224||
|H()<br>H(2)|.<br>5.217429|.<br>2.283681|.<br>5.331496||
|H(2)<br>6|5.001815<br>3086380|1.718797<br>046143|7.026903<br>3469767||
|H()<br>H(6)|-.<br>-2.456569|-.5<br>0.406212|-.<br>-5.813597||

|H(6)|1.132150|-0.595619|-3.782287|
|---|---|---|---|
|H(6)|0.040799|1.559730|-6.816417|
|H(6)|0.026444|-0.139572|-7.404408|
|H(6)|1.392925|0.454387|-6.407850|
|H(1)|2.033677|2.608809|0.310182|
|H(1)|3.875944|0.716790|-0.424466|
|H(1)|3.695978|-1.736841|-1.485681|
|H(1)|3.551716|-4.118236|-2.608239|
|H(1)|1.487995|-5.784645|-3.308145|
|H(1)|-1.133703|-5.654603|-3.084826|
|H(1)|-3.758074|-5.644867|-2.813441|
|H(1)|-5.572112|-3.838210|-1.826943|
|H(1)|-0.580615|2.741869|0.231737|
|H(1)|-3.255623|2.942818|0.312508|
|H(1)|-5.292444|1.151326|-0.096157|
|H(1)|-5.390011|-1.391441|-0.858996|
|H(4)|-1.370815|1.780473|7.384747|
|H(2)<br>*|5.936602|3.211249|6.686961|

### ℹ **Note** 

- You have to connect the fragments in such a way that the whole system is connected. 

- You can divide a molecule into several fragments. 

- Since the initial Hessian for the optimization is based upon the internal coordinates: Connect the fragments in a way that their real interaction is reflected. 

- This option can be combined with the definition of constraints, scan coordinates(see _Surface Scans_ ) and the optimizeHydrogens option (but: its meaning in this context is different to its meaning in a normal optimization run, relatively straightforward see section _Geometry Optimizations_ ). 

- Can be helpful in the location of complicated transition states (with relaxed surface scans), see _Surface Scans_ . 

- Since constraints must be defined manually, _Automatic Fragmentation_ will not be enabled automatically if there are unassigned atoms to fragments. However, it can be activated by including a %frag block. 

## **4.1.4 Optimization Assuming a Rigid Body** 

If you want to optimize one or multiple fragments assuming these as a “rigid bodies”, i.e. only allowing for movements of the center of mass and pure rotations for each fragment, the keyword !RIGIDBODYOPT can be used. 

It needs to be combined with one of the optimization flags, such as !OPT RIGIDBODYOPT or !L-OPT RIGIDBODYOPT, and all fragments which were defined in any way will be treated as such. 

For a more fine control, whenever fragments are defined for the system, each fragment can be optimized differently (similar to the fragment optimization described above). The following options are available: FixFrags,RelaxHFrags,RelaxFrags, and RigidFrags shown within Section _Geometry Optimization Keywords_ . 

A more complex example is depicted in the following: 

! L-Opt # or !COPT or !OPT *xyzfile 0 1 geometry.xyz %frag Definition 1 {0:12} end 2 {13:17} end 

3 {18:38} end 4 {39:53} end end end %geom RelaxFrags {1} end # Fragment 1 is fully relaxed RigidFrags {2 3 4} end # Fragments 2, 3 and 4 are treated as rigid bodies each. end 

### ℹ **Note** 

The manual definition of fragments have to be done after the coordinate input. 

### ⚠ **Important** 

- If there are atoms not assigned to any fragment, _Automatic Fragmentation_ will be enabled by default. Users can explicitly control this behavior, as described in _Fragment Specification_ . 

- Fragment enumeration will be reordered if manual assignments exceed the total number of fragments and _Automatic Fragmentation_ is enabled. However, the values of RelaxFrags and RigidFrags will not be updated accordingly. 

## **4.1.5 Bias Potentials** 

For some applications, it might be interesting to add arbitrary bias potentials during the geometry optimization. For example, if you want to optimize an intermolecular complex and need that both structures stick together, without one flying away during the optimization, you might want to add a wall bias. Or you might need a bond bias to guide the DOCKER to dock structures onto certain specific regions of others. 

### ℹ **Note** 

All these walls and biases are integrated with the other electronic-structure methods in ORCA, including their Hessian. 

### **Bond Bias Potentials** 

From ORCA 6.1, we introduced a bond bias potential that can be added between two arbitrary atoms. It will effectively create a fictitious bond between atoms A and B, using a symmetric Morse-like potential: 

_V_ = _EAB_ (1 _− e_<sup>_−α_(</sup><sup>_RAB−Rmin_</sup> )<sup>2</sup> ) 

where _EAB_ is the energy difference from the bottom of the well to the top, _Rmin_ is the equilibrium distance. _α_ is a decay parameter that will be automatically determined if not given such as to ensure 50% intensity at 2 _× Rmin_ . In practice, it looks like this: 

The input to create a simple bias between atoms 0 and 1 is: 

%GEOM BIAS { B 0 1 } END END 

Up to three other parameters can be given: _Rmin_ in _A_<sup>˚</sup> , _EAB_ in kcal/mol and the alpha. If none of those are given the default values are: sum of Van der Walls radii, 25 kcal/mol and _α_ will be chosen as described above. 

In order to define a bond with _Rmin_ = 1 _._ 5 _A_<sup>˚</sup> and a _EAB_ = 100 _kcal_ / _mol_ , for example: 

%GEOM BIAS { B 0 1 1.5 100 } END END 

If a star symbol (*) is used for any of those three, that quantity will be taken from the defaults. For example, in order to set the energy depth, but not the distance, simply use: 

%GEOM BIAS { B 0 1 * 100 } END END 

It is also possible to define multiple bias potentials. Take a look at the optimization of the water molecule with a bias potential on each of the O-H bonds: 

! Opt %geom bias { B 0 1 1.5 100 } end bias { B 0 2 1.5 100 } end end %paras R = 0.958 Alpha = 104.4776 end 

* int 0 1 O 0 0 0 0 0 0 H 1 0 0 {R} 0 0 H 1 2 0 {R} {Alpha} 0 * 

### ℹ **Note** 

A negative number on the _EAB_ will create the inverse, repulsive potential instead! 

### ⚠ **Important** 

The ORCA DOCKER has its own BIAS block and needs a different input than this to work there, please check Section _Adding a Bond Bias to the Docking Process_ for more details. 

### **Wall Potentials** 

### **Smooth Wall Potentials** 

Various kinds of arbitrary wall potentials can be defined via the %geom block. The type of wall potential is defined via the WallType variable where the default is WallType Smooth. 

%geom WallType Smooth end 

For this WallType, ellipsoid or sphere wall potentials take the form of 

<!-- Start of picture text -->
V = (4.16)<br>� |radius R  − O | � α<br><!-- End of picture text -->

with the origin **O** and the wall-exponent _α_ . 

Rectangular box potentials with six walls take the form 

<!-- Start of picture text -->
V =  e 5( R −wall ) . (4.17)<br><!-- End of picture text -->

The wall-exponent _α_ (default = 30) can be defined via the WallExponent variable. 

%geom WallExponent 30 end 

The wall potential can finally be defined in two ways. By explicitly defining the origin of the potential and its limits in Ångström, e.g: 

%geom EllipsePot 0,0,0,5,3,4 # the last are the a,b and c radii SpherePot 0,0,0,5 # the last is the radius BoxPot 0,0,0,4,-4,3,-3,6,-6 # maxx, minx, maxy, miny, maxz and minz last end 

where the first three numbers are the center and the last is the radius for the sphere (or a,b and c for the ellipsoid) and the max and min x,y and z dimensions of the box. 

The second option is only defining a single number. In this case, the walls will be automatically centered around the centroid of the molecule and the number will be added to the minimum sphere or box that is necessary to contain the molecule. For example: 

%geom SpherePot 2 BoxPot 2 end 

will build a minimum wall centered on the centroid that encloses the molecule and add 2 Å on top of it. Still on the sphere case, a negative number like 

%geom SpherePot -2 end 

will fix the total radius of the sphere to the respective positive value, in this case 2 Å. 

### ℹ **Note** 

This will apply to regular geometry optimizations, as well as to the Global Optimizer (GOAT), NEB, etc. 

### ⚠ **Important** 

The DOCKER and the SOLVATOR have their own internal ways of automatically building the walls based on a fixed radius/dimension and the centroid of the system. The **only** way to force a single fixed wall is to give it using the complete coordinate description, so full center + dimensions. Even in that case, the SOLVATOR might scale it in case the solvent molecules start to hit the predefined wall to create space for the new ones. 

### **Reflective Wall Potentials** 

A less continuous, reflective wall potential that has no influence inside the wall, only if the atoms move outside can be defined as well. 

This potential takes the following form for all cases: 

<!-- Start of picture text -->
V =  k  ( R − O ) α (4.18)<br><!-- End of picture text -->

This WallType Reflect can be invoked in the %geom block: 

%geom WallType Reflect end 

As for the other WallType, the wall exponent _α_ can be set using the WallExponent variable (default = 30). The wall force constant _k_ is controlled via the WallForceK variable (default = 25 au). 

%geom WallType Reflect WallExponent 30 WallForceK 25 end 

### ℹ **Note** 

The wall force constant _k_ only applies to the reflective wall potentials and won’t influence the default WallType Smooth. 

### **Keywords** 

Table 4.2: %geom block input keywords for the definition of wall bias potentials. 

|Keyword|Options|Description|
|---|---|---|
|WallType|Smooth|Use_smooth_wall potential type (default).<br>_l_|
||Reflect|Use_reflective_wall potential type.|
|WallExponent|30|Set wall exponent_α_(default = 30).|
|WallForceK|25|Set wall force constant_k_(default = 25). Only influencesWallType<br>Reflect.|
|EllipsePot|0,0,0,5,3,4|Set origin (first three values) and extent (next three values) for an ellip-<br>soid wall potential.|
|SpherePot|0,0,0,5|Set origin (first three values) and radius for an spherical wall potential.|
||2|Giving only one value will build a minimum wall centered on the cen-<br>troid that encloses the molecule and add the value in Å on top of it. A<br>negative value will fix the extent to the positive of this value.<br>i|
|BoxPot|0,0,0,4,-4,3,-3,6,-6|Set origin (first three values) and_xmax_,_xmin_,_ymax_,_ymin_,_zmax_,<br>_zmin_.|
||2|Giving only one value will build a minimum wall centered on the cen-<br>troid that encloses the molecule and add the value in Å on top of it. A<br>negative value will fix the extents to thepositive of this value.|

## **4.1.6 Constant External Force - Mechanochemistry** 

Constant external force can be applied on the molecule within the EFEI formalism[614] by pulling on the two defined atoms. To apply the external force, use the POTENTIALS in the geom block. The potential type is C for Constant force, indexes of two atoms (zero-based) and the value of force in nN. 

! def2-svp OPT %geom POTENTIALS { C 2 3 4.0 } end end * xyz 0 1 O 0.73020 -0.07940 -0.00000 O -0.73020 0.07940 -0.00000 H 1.21670 0.75630 0.00000 H -1.21670 -0.75630 0.00000 * 

The results are seen in the output of the SCF procedure, where the total energy already contains the force term. 

---------------TOTAL SCF ENERGY ---------------Total Energy : -150.89704913 Eh -4106.11746 eV Components: Nuclear Repulsion : 36.90074715 Eh 1004.12038 eV External potential : -0.25613618 Eh -6.96982 eV Electronic Energy : -187.54166010 Eh -5103.26802 eV 

## **4.1.7 Printing Hessian in Internal Coordinates** 

When a Hessian is available, it can be printed out in redundant internal coordinates as in the following example: 

! opt %geom inhess read inhessname "h2o.hess" 

PrintInternalHess true end *xyz 0 1 O 0.000000 0.000000 0.000000 H 0.968700 0.000000 0.000000 H -0.233013 0.940258 0.000000 * 

### ℹ **Note** 

- The Hessian in internal coordinates is (for the input printHess.inp) stored in the file printHess_internal.hess. 

- The corresponding lists of redundant internals is stored in printHess.opt. 

- Although the !Opt keyword is necessary, an optimization is not carried out. ORCA exits after storing the Hessian in internal coordinates. 

## **4.1.8 Using Model Hessian from Previous Calculations** 

If you had a geometry optimization interrupted, or for some reason want to use the model Hessian updated from a previous calculation, you can do that by passing a basename.opt file, a basename.carthess file or the initial Hessian on a new calculation. 

%GEOM InHess READ InHessName "basename.carthess" END 

## **4.1.9 Geometry Optimizations using the L-BFGS Optimizer** 

Optimizations using the L-BFGS optimizer are done in Cartesian coordinates. They can be invoked quite simple as in the following example: 

! L-Opt ! MM %MM ORCAFFFILENAME "CHMH.ORCAFF.prms" END *pdbfile 0 1 CHMH.pdb 

Using this optimizer systems with 100s of thousands of atoms can be optimized. Of course, the energy and gradient calculations should not become the bottleneck for such calculations, thus MM or QM/MM methods should be used for such large systems. 

The default maximum number of iterations is 200, and can be increased as follows: 

! L-Opt %GEOM maxIter 500 # default 200 END *pdbfile 0 1 CHMH.pdb 

Only the hydrogen positions can be optimized with the following command: 

! L-OptH 

But also other elements can be exclusively optimized with the following command: 

! L-OptH %GEOM OptElement F # optimize fluorine only when L-OptH is invoked. # Does not work with optimization in internal coordinates. END 

### ℹ **Note** 

If you want to use the previously (ORCA5 and ORCA6.0) available L-Opt option, you need to specify MD-L-Opt or MD-L-OptH. 

## **4.1.10 Optimizing with External Methods** 

Although ORCA features many electronic structure models, it cannot cover all available methods. Therefore, ORCA has an interface that allows you to use ORCA’s features with electronic structure methods and model potentials provided by external programs. In this way, one can utilize the latest MNDO based semi-empirical methods like PM7 or neural network potentials like AIMNet2 and UMA within the ORCA infrastructure, e.g. to _optimize structures_ , search transition states with _NEB-TS_ , or sample conformers with _GOAT_ . Other calculations which exclusively rely on energies, gradients, and Hessians are also supported. 

The external program infrastructure is activated via the ORCA simple input keyword !ExtOpt, which essentially replaces the electronic structure method used during a single point energy/gradient/Hessian calculation. This must be combined with other keywords like !Opt, !GOAT, or !Freq to select the specific run type. Other keywords related to the run type, such as constraints, can be used as usual. 

As every program typically provides differently formatted output, individual wrapper scripts are required to link ORCA and its external optimizer infrastructure. 

### � **Hint** 

The official GitHub repository contains a Python framework for wrapper scripts and already supports several programs and methods such as MOPAC, AIMNet2, and UMA. You are free to write your own wrappers to extend the available methods usable with ORCA. If you do so, please contribute to the repository via pull requests to share with the community. 

The full path to your wrapper script can be provided via the %method block in the ORCA input file: 

! ExtOpt %method ProgExt "/full/path/to/wrapperscript" Ext_Params "optional command line arguments" end 

Alternatively, you can also provide the script as a file or link named otool_external in the same directory as the ORCA executables, or by assigning the EXTOPTEXE environment variable to the _full path_ to the external program. 

Regardless of which option is used, the keyword Ext_Params can be used to specify the additional command line arguments as a single string. 

### ⚠ **Important** 

Any information that you give on the electronic structure – functional, basis set, implicit solvation, etc. – is **not transferred** to the external program. Such settings, where applicable, must be given in Ext_Params. 

### **External Script Input Syntax** 

After executing ORCA, it automatically writes an input file called basename_EXT.extinp.tmp in each step containing the following info: 

basename_EXT.xyz # xyz filename: string, ending in '.xyz' 0 # charge: integer 1 # multiplicity: positive integer 1 # NCores: positive integer 0 # do gradient: 0 or 1 pointcharges.pc # point charge filename: string (optional) 0 # do Hessian: 0 or 1 (optional) 

Comments from # until the end of the line should be ignored. The file basename_EXT.xyz will also be written to the working directory. While the energy is always requested, the gradient or Hessian are only calculated when needed. 

### **Point Charge File** 

The optional point charge file has the format: 

<NPointCharges> <Q> <X> <Y> <Z> ... 

where <Q> is the charge value (float) in atomic units and <X>, <Y>, and <Z> are the Cartesian coordinates in Angstrom. If applicable, point charges must be included in the energy and gradient calculations performed by the interfaced method. For gradient calculations, the interface must also provide the point charge gradients. See below for details. 

### **External Script Execution** 

ORCA then calls: 

scriptname basename_EXT.extinp.tmp [args] 

Here, args are the optional command line arguments provided defined with the Ext_Params in the ORCA input. They are passed to the external program without any changes. 

### **External Script Output Syntax** 

The external script starts the energy/gradient/Hessian calculation and finally provides the results in a file called basename_EXT.engrad using the same basename as the XYZ file. This file must have the following format: 

_# # Number of atoms: must match the XYZ #_ 3 _# # The current total energy in Eh #_ -5.504066223730 _# # The current gradient in Eh/bohr: Atom1X, Atom1Y, Atom1Z, Atom2X, etc. #_ -0.000123241583 0.000000000160 -0.000000000160 0.000215247283 -0.000000001861 0.000000001861 

-0.000092005700 0.000000001701 -0.000000001701 

Comments from # until the end of the line are ignored, as are any comment-only lines. 

The script may also print relevant output to STDOUT and/or STDERR. STDOUT will either be printed in the ORCA standard output, or redirected to a temporary file and removed afterwards, depending on the type of job (e.g., for NumFreq the output for the displaced geometries is always redirected) and the ORCA output settings: 

%output Print[P_EXT_OUT] 1 # (default) print the external program output end 

### **Point Charge Gradient** 

Starting with ORCA 7, if the gradient is requested and a point charge file is given, the script must also produce a basename_EXT.pcgrad file containing the gradient on the point charges themselves in Eh/bohr. The file has the format: 

<NPointCharges> <PC1GradX> <PC1GradY> <PC1GradZ> ... 

Note that ORCA currently does not support point charges together with a Hessian, so the two are mutually exclusive in practice. 

### **Hessian File** 

Starting with ORCA 7, the Hessian may be requested in the input file. If so, the script must also generate a file called basename_EXT.hess with the minimal contents: 

<!-- Start of picture text -->
$orca_hessian_file<br># Raw Cartesian Hessian in atomic units.<br>$hessian<br>9<br>0 1 2 3 ␣<br>�→ 4<br>0 2.4309659100E-01 7.4547259000E-02 -1.8841559650E-01 -6.0829219500E-02 -<br>�→ 1.0430097640E-01<br>1 7.4547259000E-02 4.1724966000E-01 1.7138810660E-01 -1.3382120690E-01 -<br>�→ 3.6300802930E-01<br>2 -1.8841559650E-01 1.7138810660E-01 2.7919598840E-01 -1.9773597200E-02 -<br>�→ 1.1150718580E-01<br>3 -6.0829219500E-02 -1.3382120690E-01 -1.9773597200E-02 5.3590756900E-02 ␣<br>�→ 1.0648762350E-01<br>4 -1.0430097640E-01 -3.6300802930E-01 -1.1150718580E-01 1.0648762350E-01 ␣<br>�→ 3.7848104580E-01<br>5 -2.6203284000E-03 -8.3366926900E-02 -4.5944037800E-02 1.0791008500E-02 ␣<br>�→ 1.1841363580E-01<br>6 -1.8226737150E-01 5.9273947900E-02 2.0818919380E-01 7.2384626000E-03 -<br>�→ 2.1866471000E-03<br>7 2.9753717400E-02 -5.4241630700E-02 -5.9880920800E-02 2.7333583400E-02 -<br>�→ 1.5473016500E-02<br>8 1.9103592490E-01 -8.8021179700E-02 -2.3325195060E-01 8.9825888000E-03 -<br>�→ 6.9064499000E-03<br>5 6 7 8<br>0 -2.6203284000E-03 -1.8226737150E-01 2.9753717400E-02 1.9103592490E-01<br>1 -8.3366926900E-02 5.9273947900E-02 -5.4241630700E-02 -8.8021179700E-02<br><!-- End of picture text -->

2 -4.5944037800E-02 2.0818919380E-01 -5.9880920800E-02 -2.3325195060E-01 3 1.0791008500E-02 7.2384626000E-03 2.7333583400E-02 8.9825888000E-03 4 1.1841363580E-01 -2.1866471000E-03 -1.5473016500E-02 -6.9064499000E-03 5 5.8519839600E-02 -8.1706801000E-03 -3.5046708900E-02 -1.2575801700E-02 6 -8.1706801000E-03 1.7502890890E-01 -5.7087300800E-02 -2.0001851370E-01 7 -3.5046708900E-02 -5.7087300800E-02 6.9714647200E-02 9.4927629600E-02 8 -1.2575801700E-02 -2.0001851370E-01 9.4927629600E-02 2.4582775230E-01 

$end 

The file consists of keyword lines starting with $, each of which may require a value in a specific format, followed by an empty line. The first keyword must be $orca_hessian_file and the last $end, neither of which has a value. 

The other mandatory key is $hessian, which must be followed by the size of the Hessian matrix (3 _N_ Atoms). The next lines are the raw Cartesian Hessian in atomic units, stored as a full symmetric matrix, with rows and columns in the same order as the gradient (Atom1X, Atom1Y, Atom1Z, Atom2X, etc.). Rows and columns are numbered, starting from 0, as in the example above. Each line contains 5 matrix columns (and the row index), except in the last block of columns which may be shorter. 

Comments are only allowed between sections and must start with #. Additional keywords like $atoms, $vibrational_frequencies, $dipole_derivatives, $ir_spectrum, etc. are allowed but ignored by ORCA, i.e. IR/Raman/VCD spectra are currently not supported. 

## **4.1.11 Optimization FAQs** 

**I can’t locate the transition state (TS) for a reaction expected to feature a low/very low barrier, what should I do?** 

For such critical case of locating the TS, running a very fine (e.g. 0.01 Å increment of the bond length) relaxed scan of the key reaction coordinate is recommended, see _Surface Scans_ . In this way the highest energy point on a very shallow surface can be identified and used for the final TS optimisation. 

**During the geometry optimisation some atoms merge into each other and the optimisation fails. How can this problem be solved?** 

This usually occurs due to the wrong or poor construction of initial molecular orbital involving some atoms. Check the basis set definition on problematic atoms and then the corresponding MOs! 

## **4.1.12 Some General Notes on Geometry Optimization** 

### ℹ **Note** 

- TightSCF in the SCF part is set as default to avoid the buildup of too much numerical noise in the gradients. 

- Even if the optimization does not converge, the ORCA output may still end with “****ORCA TERMINATED NORMALLY****”. Therefore do not rely on the presence of this line as an indicator of whether the geometry optimization is converged! Rather, one should instead rely on the fact that, an optimization job that terminates because the maximum number of iterations has been reached, will generate the following output message: 

### ⚠ **Warning** 

The optimization did not converge but reached the maximum number of optimization cycles. Please check your results very carefully. 

While a successfully converged job will generate the following message instead: 

***********************HURRAY******************** *** THE OPTIMIZATION HAS CONVERGED *** 

************************************************* 

### 💡 **Tip** 

- In rare cases the redundant internal coordinate optimization fails. In this case, you may try to use COPT (optimization in Cartesian coordinates). This will likely take many more steps to converge but should be stable. 

- For optimizations in Cartesian coordinates the initial guess Hessian is constructed in internal coordinates and thus these optimizations should converge only slightly slower than those in internal coordinates. Nevertheless, if you observe a slow convergence behaviour, it may be a good idea to compute a Hessian initially (perhaps at a lower level of theory) and use InHess read in order to improve convergence. 

- At the beginning of a TS optimization more information on the curvature of the PES is needed than a model Hessian can give. The best choice is analytic Hessian, available for HF, DFT and MP2. In other cases (e.g. CAS-SCF), the numerical evaluation is necessary. Nevertheless you do not need to calculate the full Hessian when starting such a calculation. With ORCA we have good experience with approximations to the exact Hessian. Here it is recommended to either directly combine the TS optimization with the results of a relaxed surface scan or to use the Hybrid Hessian as the initial Hessian, depending on the nature of the TS mode. Note that these approximate Hessians do never replace the exact Hessian at the end of the optimization, which is always needed to verify the minimum or first order saddle point nature of the obtained structure. 

## **4.1.13 Geometry Optimization Keywords** 

Table 4.3: Simple input keywords for geometry optimization. 

|Keyword|Description|
|---|---|
|CrudeOpt|Optimization with very crude convergence tolerance (cf. Table 4.1)|
|SloppyOpt|Optimization with sloppy convergence tolerance (cf. Table 4.1)|
|LooseOpt|Optimization with loose convergence tolerance (cf. Table 4.1)|
|Opt|Optimization with default convergence tolerance (Alias: NormalOpt, cf. Table 4.1)|
|TightOpt|Optimization with tight convergence tolerance (cf. Table 4.1)|
|VeryTightOpt|Optimization with very tight convergence tolerance (cf. Table 4.1)|
|COpt|Optimization in Cartesian coordinates (can be combined withTightOpt, etc.)|

Table 4.4: %method block input keywords and options for geometry optimization. 

|Keyword|Option / Value|Description|
|---|---|---|
|%method|RunTyp Opt|Sets geometry optimization as the run type.|
||RunTyp=Geom|Alternative syntax forgeometryoptimization.|

Table 4.5: %geom block input keywords and options for geometry optimization. 

|Keyword|Option / Value|Description|
|---|---|---|
|MaxIter|50|Maximum number of geometry iterations (default max(3N, 50)).|
|coordsys|redundant|Use redundant internal coordinates.|
||cartesian|Use Cartesian coordinates.|
|cartfallback|true|Use Cartesian step if internal coordinate step fails.|
|modify_internal|{B 10 0 A} end|A(dd)Bond between atoms0and10. *may be used as a wildcard.|
||{B 10 0 R} end|R(emove)Bond between atoms0and10. *may be used as a wildcard.|
||{A 8 9 10 A} end|A(dd) theAngle defined by atoms8-9-10. *may be used as a wild-<br>card.<br>i|
||{A 8 9 10 R} end|R(emove) theAngle defined by atoms8-9-10. *may be used as a<br>wildcard.<br>i|
||{D 7 8 9 10 A} end|A(dd) theDihedral angle defined by atoms7-8-9-10. *may be used<br>as a wildcard.<br>i|
||{D 7 8 9 10 R} end|R(emove) theDihedral angle defined by atoms7-8-9-10. *may be<br>used as a wildcard.|

continues on next page 

||Table 4.5 – continue<br>|d frompreviouspage<br>|
|---|---|---|
|Keyword|Option / Value|Description|
||{C 7 A} end|A(dd) the X, Y, and ZCartesian coordinates of atom7. *may be used<br>as a wildcard.|
||{X 7 A} end|<br>A(dd) theXCartesian coordinate of atom7. The same applies toY<br>andZ.*may be used as a wildcard.|
|Add_GIC|{ w1 {} + w2 {} + ... +<br>|<br>Add a generalized redundant coordinate. w1tow8should be specified<br>l|
||w8 {} }|as explicit floating-point numbers. The curly braces{}must enclose<br>a Bond ({B - -}), Angle ({A - - -}), Dihedral ({D - - -}), or<br>Cartesian component ({X -},{Y -}, or{Z -}).|
|setcartinhess|false|Assign diagonal elements for Cartesian components in the model Hes-<br>sian?|
|dcartinhess|1.0|Diagonal elements of Cartesian components in the model Hessian.|
|Constraints|{B 1 2 value C} end|Constrain bond between atoms 1 and N.|
||{A 1 2 3 value C} end|Constrain angle defined by atoms 1, 2, and 3.<br> i|
||{D 1 2 3 4 value C} end|Constrain dihedral defined by atoms 1-4.|
||{C 1 C} end|Constrain Cartesian position of atom 1.|
||{B 1 * C} end<br>{B * * C} end|<br>Constrain all bonds involving atom 1.<br>Constrain all bonds.|
||{A * 2 * C} end|Constrain all angles with atom 2 as central.|
||{A * * * C} end|Constrain all angles.|
||{D * 2 3 * C} end|Constrain all dihedrals with 2 and 3 as central atoms.|
||{D * * * * C} end<br>{G 0 value C} end|Constrain all dihedrals.<br>Constrain GIC 0, defined inAdd_GIC.|
|ReduceRedInts|true|Generates the internal coordinates of the constrains atoms.|
|ConnectFragments|{1 3 O} end<br>|Optimize internal coordinates connecting fragments 1 and 3.<br>|
||{1 3 O N1 N2} end|Connect fragments 1 and 3 via atoms N1 and N2.|
|ConstrainFragments|{1} end|Constrain all internal coordinates within fragment 1.|
|Frags|X {0:12}|Defining fragment X, containing atoms 0-12. Other atoms default to<br>fragment 1.|
|AUTOFRAG|true|<br>Automatically select fragments based on topology.|
|FixFrags|{1}|Freeze coordinates of all atoms in specified fragment(s).<br>i|
|RelaxHFrags|{1}|Relax hydrogen atoms of the specified fragment(s). Default if !L-<br>OptH is defined.|
|RelaxFrags|{1}|i<br>Relax all atoms of the specified fragment(s). Default if !L-Opt is<br>defined.|
|RigidFrags<br>|{1}<br>|i<br>Treat fragment(s) as rigid bodies, but relax position/orientation.<br>|
|optimizeHydrogens|true|Optimize coordinates involving H atoms while constraining others.|
|freezeHydrogens|true|Freeze H positions relative to heteroatoms.|
|ActiveAtoms|{0:2} end|<br>Optimize only the specified atoms. See_Optimizing Only Selected_<br>_At_|
|invertConstraints|true|_oms_.<br>Invert the defined constraints (only for redundant internals).|
|Step|qn<br>|Use quasi-Newton step.<br>|
||rfo|Use Rational Function Optimization step (default for!Opt).|
||prfo|Use partitioned RFO step (default for!OptTS).|
|MaxStep|0.3|<br>Maximum step length in internal coordinates (default: 0.3 au).<br>i|
|Trust|-0.3|Fixed trust radius of 0.3 au (negative indicates fixed).|
|TolE<br>TolRMSG|5e-6<br>1e-4|Convergence threshold for energy change (a.u.).<br>Convergence threshold for RMS gradient (a.u.).|
|TolMaxG|3e-4|Convergence threshold for max gradient component (a.u.).|
|TolRMSD<br>TolMaxD|2e-3<br>4e-3|Convergence threshold for RMS displacement (a.u.).<br>Convergence threshold for max displacement (a.u.).|
|Convergence|crude|Very crude convergence thresholds.|
||sloppy<br>loose|<br>Sloppy convergence thresholds.<br>Loose convergence thresholds.|
||normal|Default convergence thresholds.|
||tight|<br>Tight convergence thresholds.<br>|
|ProjectTR|verytight<br>false|Very tight convergence thresholds.<br>Disable translation and rotation projection (must be false for inter-|
|||<br>l)|
|inhess|unit|nas.<br>Start optimization with a unit matrix Hessian.|
||Read|Read Hessian from external file.RequiresInHessName.|
|InHessName|"filename.hess"|i  <br>File containing the Hessian (.hess,.opt,.carthess).|
||Lindh|Use Lindh’s model Hessian (only for redundant coordinates).|
||Almloef<br>|<br>Use Almloef’s model Hessian.<br>’|
||Schlegel<br>Swart<br>XTB0|Use Schlegels model Hessian.<br>Use Swart and Bickelhaupt’s model Hessian.<br>U GFN0TB Hi|
||XTB1|se -x essan.<br>Use GFN1-xTB Hessian.|
||XTB2<br>GFNFF|Use GFN2-xTB Hessian.<br>U GFNFF Hi|
|Calc_Hess|true|se - essan.<br>Calculate numerical Hessian at beginningof optimization.|

continues on next page 

Table 4.5 – continued from previous page 

|Keyword|Option / Value|Description|
|---|---|---|
|Recalc_Hess|5|Recalculate Hessian every 5 cycles.<br>i|
|Hybrid_Hess|{0 1 5 6} end|Calculate exact Hessian for specified atoms, model for rest.|
|NumHess|true|Request numerical Hessian.<br>|
|Hess_Internal|{A 3 2 1 D 2.0}|Set Hessian value (Eh/Bohr²) for angle between atoms 3-2-1.<br>i|
||reset 5|Reset modified Hessian values after 5 cycles.<br> i|
||{B 1 0 C}|Coordinates for Hessian refinement after relaxed surface scan.<br>i|
||XYZ1 "scanName.003.xyz"|Structure file before maximum in scan.|
||XYZ2 "ScanName.005.xyz"|Structure file after maximum in scan.<br>i|
||GBW1 "ScanName.003.gbw"|Optional GBW file before max in scan.|
||GBW2 "ScanName.005.xyz"|Optional GBW file after max in scan.|
|Update|Powell|Use Powell update for Hessian.<br>i|
||Bofill|Use Bofill update (default for TS optimization).|
||BFGS|Use BFGS update (default for geometry optimization).|
|HESS_Modification|Shift_Diag|Shift diagonal elements of Hessian (default).|
||EV_Reverse|Reverse sign of diagonal elements.|
|HESS_MinEV|0.0001|Minimum allowed Hessian eigenvalue.|
|NResetHess|20|Rebuild model Hessian after 20 steps (BFGS only).|
|NStepsInResetHess|5|Number of previous steps used to inform new model Hessian.|
|UseSOSCF|false|Use SOSCF after first point. May converge better than DIIS.<br>i|
|ReducePrint|true|Reduces printout after first point.|
|OptGuess||Initial guess control. Default isMORead.|
||OneElec|Use the one-electron matrix guess.|
||Hueckel|Use the extended Hückel guess.|
||PAtom|Use the PAtom guess.|
||PModel|Use the PModel guess.|
||MORead|Use MOs of the previous point. Default.|
|AddExtraBonds|true|Enable extra bonds between close atom pairs.|
|AddExtraBonds_MaxLength|10|Max number of bonds connecting two atoms for extra bonding.|
|AddExtraBonds_MaxDist|5|Max distance (Å) for considering extra bonding.|
|BIAS|{B 0 1}|Fictitious bond between atoms 1 and 2 for Morse-like potential.|
|ELLIPSEPOT|0,0,0,5,3,4|Ellipsoidal potential centered at (0,0,0), semi-axes a=5, b=3, c=4.|
|SPHEREPOT|0,0,0,5|Spherical potential centered at (0,0,0), radius 5.|
|BOXPOT|0,0,0,4,-4,3,-3,6,-6|Box potential: maxx=4, minx=-4, maxy=3, miny=-3, maxz=6,<br>minz=-6.|
|OptElement|N|Optimize element “N” atoms only (requires L-OptH; not for inter-<br>nals).|


