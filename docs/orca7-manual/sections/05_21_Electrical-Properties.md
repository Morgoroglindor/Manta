# **5.21 Electrical Properties** 

Electric dipole and quadrupole moments and electric polarizabilities can be requested through the %elprop input block. The response equations depend on the electronic-structure method: CP-SCF for HF and DFT ( _CP-SCF Options_ ), CP-CASSCF for CASSCF ( _CASSCF Linear Response Properties_ ), and coupled-cluster response equations for the AUTOCI methods ( _AUTOCI Response Properties via Analytic Derivatives_ ). 

### ℹ **Note** 

For a fixed electronic-structure method, analytic response avoids the finite-field step-size error of numerical differentiation. Numerical derivatives require tightly converged electronic equations and a suitable field increment. A large increment increases truncation error; a very small increment amplifies numerical noise. 

Details on the respective calculations are given in the following chapters. 

## **5.21.1 Electric Moments and Polarizabilities** 

A few basic electric properties can be calculated in ORCA although this has never been a focal point of development. The properties can be accessed straightforwardly through the %elprop block: 

! B3LYP def2-SVP TightSCF 

%elprop Dipole true # dipole moment Quadrupole true # quadrupole moment Polar true # dipole-dipole polarizability 1 # equivalent to true (for backward compatibility) # Note: the flags "Polar 2" and "Polar 3" for # seminumeric and fully numeric polarizabilities are # not supported anymore! For numerical polarizability # calculations please use the respective compound scripts Hyperpol true # the dip/dip/dip hyperpolarizability PolarVelocity true # polarizability w.r.t. velocity perturbations PolarDipQuad true # dipole-quadrupole polarizability PolarQuadQuad true # quadrupole-quadrupole polarizability end * Int 0 1 C 0 0 0 0 0 0 H 1 0 0 1.09 109.4712 0 H 1 2 0 1.09 109.4712 0 H 1 2 3 1.09 109.4712 120 H 1 2 3 1.09 109.4712 240 * 

The polarizability (dipole-dipole, dipole-quadrupole, quadrupole-quadrupole) is calculated analytically through the coupled-perturbed SCF equations for HF and DFT runs ( _CP-SCF Options_ ) and through the CP-CASSCF equations for CASSCF runs ( _CASSCF Linear Response Properties_ ). Analytic static polarizabilities are also available for AUTOCI CC2, CCSD, CCSD(T) and CC3, with RHF and UHF references (see _RI-Transformed Integrals for Electric Response_ ), RI-MP2 and DLPNO-MP2, and double-hybrid DFT methods. For canonical MP2 one can use AUTOCI for analytic 

calculations or differentiate the analytical dipole moment calculated with relaxed densities, subject to the frozen-core restriction described below. Methods without analytic response require numerical differentiation. 

--------------------------------------------------STATIC POLARIZABILITY TENSOR (Dipole/Dipole) --------------------------------------------------Method : SCF Type of density : Electron Density Type of derivative : Electric Field (Direction=X) Multiplicity : 1 Irrep : 0 Relativity type : Basis : AO The raw cartesian tensor (atomic units): 12.852429555 -0.002199911 0.000000170 -0.002199911 12.860507003 -0.000000346 0.000000170 -0.000000346 12.868107945 diagonalized tensor: 12.851869269 12.861067290 12.868107945 Orientation: 0.969064588 -0.246807263 0.000017958 0.246807263 0.969064586 -0.000050696 -0.000004890 0.000053560 0.999999999 Isotropic polarizability : 12.86035 

As expected the polarizability tensor is isotropic. 

Dipole-quadrupole polarizability tensors are printed as a list of 18 different components, with the first index running over x,y,z and the second index running over xx,yy,zz,xy,xz,yz. This is known as the “pure Cartesian” version of the tensor, although other conventions may exist in the literature that differ from the ORCA values by a constant factor. 

--------------------------------------------------STATIC POLARIZABILITY TENSOR (Dipole/Quadrupole) --------------------------------------------------Method : SCF Type of density : Electron Density Type of derivative : Electric Field (Direction=X) Multiplicity : 1 Irrep : 0 Relativity type : Basis : AO The raw cartesian tensor (atomic units): X- X X : 11.577165985 X- Y Y : -5.795339382 X- Z Z : -5.797320742 X- X Y : 0.001285565 X- X Z : 0.000000155 X- Y Z : -0.000000077 Y- X X : 0.001386387 Y- Y Y : 8.200445841 Y- Z Z : -8.198375727 Y- X Y : -5.794687548 Y- X Z : 0.000000228 Y- Y Z : -0.000000121 Z- X X : -0.000000151 Z- Y Y : 0.000000627 Z- Z Z : -0.000000812 

Z- X Y : -0.000000312 Z- X Z : -5.798359323 Z- Y Z : -8.205110537 

After this, the “traceless” version of the tensor is printed, which is usually denoted by _Ax,xx, Ax,xy_ etc. in the literature [767, 768, 769]. This is the preferred format for reporting dipole-quadrupole polarizability tensors. Certain references use the opposite sign convention than reported here, but generally the conventions of traceless polarizability tensors are more unified than those of pure Cartesian polarizability tensors. 

------------------------------------------------------------STATIC TRACELESS POLARIZABILITY TENSOR (Dipole/Quadrupole) ------------------------------------------------------------Method : SCF Type of density : Electron Density Type of derivative : Electric Field (Direction=X) Multiplicity : 1 Irrep : 0 Relativity type : Basis : AO The raw cartesian tensor (atomic units): X- X X : 17.373496046 X- Y Y : -8.685262003 X- Z Z : -8.688234043 X- X Y : 0.001928347 X- X Z : 0.000000232 X- Y Z : -0.000000116 Y- X X : 0.000351329 Y- Y Y : 12.298940512 Y- Z Z : -12.299291841 Y- X Y : -8.692031322 Y- X Z : 0.000000342 Y- Y Z : -0.000000181 Z- X X : -0.000000058 Z- Y Y : 0.000001109 Z- Z Z : -0.000001050 Z- X Y : -0.000000468 Z- X Z : -8.697538984 Z- Y Z : -12.307665806 

The quadrupole-quadrupole polarizability tensor is similarly printed in both the pure Cartesian and traceless forms. Again, the traceless form (usually denoted as _Cxx,xx, Cxx,xy_ etc. [767, 768, 769]) is the preferred format for reporting. 

--------------------------------------------------STATIC POLARIZABILITY TENSOR (Quadrupole/Quadrupole) --------------------------------------------------The order in each direction is XX, YY, ZZ, XY, XZ, YZ Method : SCF Type of density : Electron Density Type of derivative : Quadrupolar Field (Direction=X) Multiplicity : 1 Irrep : 0 Relativity type : Basis : AO The raw cartesian tensor (atomic units): 60.656194448 8.024072323 8.017351959 -0.002591466 ␣ (continues on next page) 

||||(continued fr|om previous page)|
|---|---|---|---|---|
|_�→_0.000000801|-0.000000184||||
|8.024072323|55.906127614|12.837825709|-6.821368242|-|
|_�→_0.000000954|-0.000000529||||
|8.017351959|12.837825709|55.938851507|6.815300773|␣|
|_�→_0.000000232|0.000000422||||
|-0.002591466|-6.821368242|6.815300773|16.716647772|␣|
|_�→_0.000000169|-0.000000030||||
|0.000000801|-0.000000954|0.000000232|0.000000169|␣|
|_�→_16.715850196|6.818791255||||
|-0.000000184|-0.000000529|0.000000422|-0.000000030|␣|
|_�→_6.818791255|21.534628724||||
|diagonalized tensor:|||||
|11.893291534|13.566719080|26.357187387|46.234564137|␣|
|_�→_52.663246003|76.753292120||||
|Orientation:|||||
|-0.000000018|-0.000019986|-0.000000013|-0.001433194|␣|
|_�→_0.817436692|0.576016666||||
|0.000000006|0.219691224|0.000000038|0.673107563|-|
|_�→_0.405967809|0.577799371||||
|0.000000008|-0.219450737|-0.000000021|-0.671194117|-|
|_�→_0.408640606|0.578232381||||
|-0.000000035|0.950566746|-0.000000034|-0.310519906|-|
|_�→_0.000497156|-0.000034103||||
|0.816443231|0.000000038|0.577425709|-0.000000037|␣|
|_�→_0.000000027|0.000000000||||
|-0.577425709|-0.000000003|0.816443231|-0.000000036|␣|
|_�→_0.000000002|-0.000000003||||
|Isotropic polarizabi|lity :<br>37.91138||||

------------------------------------------------------------STATIC TRACELESS POLARIZABILITY TENSOR (Quadrupole/Quadrupole) 

The order in each direction is XX, YY, ZZ, XY, XZ, YZ 

Method : SCF Type of density : Electron Density Type of derivative : Quadrupolar Field (Direction=X) Multiplicity : 1 Irrep : 0 Relativity type : Basis : AO The raw cartesian tensor (atomic units): 26.331642600 -13.160050722 -13.171591878 0.000221134 ␣ _�→_ 0.000000581 -0.000000065 -13.160050722 22.733889017 -9.573838294 -5.113861448 - _�→_ 0.000000735 -0.000000324 -13.171591878 -9.573838294 22.745430172 5.113640314 ␣ _�→_ 0.000000154 0.000000389 0.000221134 -5.113861448 5.113640314 12.537485829 ␣ _�→_ 0.000000127 -0.000000022 0.000000581 -0.000000735 0.000000154 0.000000127 ␣ _�→_ 12.536887647 5.114093442 -0.000000065 -0.000000324 0.000000389 -0.000000022 ␣ _�→_ 5.114093442 16.150971543 

### ℹ **Note** 

- **Like the quadrupole moments themselves, the dipole-quadrupole and quadrupole-quadrupole polarizabilities depend on the gauge origin of the %elprop module. The latter can be changed using the Origin keyword in %elprop; see section** **_Electrical Properties_ .** 

### **RI-Transformed Integrals for Electric Response** 

For HF and DFT polarizabilities, the CP-SCF response equations may be solved with integral-direct, conventional RI, or RI-transformed MO intermediates. In particular, RITrafo(CPSCF) (synonym RI4IndexMO(CPSCF)) selects RI-approximated four-index MO integrals, which can be reused for several perturbations or response iterations. This may be especially efficient for medium-sized systems. The RI3IndexMO alternative keeps the metric-orthogonalized three-index MO integrals rather than constructing the four-index blocks and can reduce storage at the expense of additional contractions. The unqualified RI3IndexMO flag applies to other response tasks as well. 

For example: 

! PBE0 RIJK def2-TZVP def2/JK TightSCF RITrafo(CPSCF) %elprop Polar true end * xyz 0 1 O 0.000000 0.000000 0.000000 H 0.000000 0.757000 0.586000 H 0.000000 -0.757000 0.586000 * 

### ℹ **Note** 

The task-specific RI3IndexMO(CPSCF) has a known input-parser inconsistency in one response consumer; use the unqualified RI3IndexMO setting instead if its broader scope is acceptable. The four-index task-specific option is unaffected. See _RI-Transformed MO Integrals in CP-SCF_ and _RI-Transformed MO Integrals for Response and Excited States_ for details. 

### **Coupled-cluster moments and static polarizabilities** 

AUTOCI provides dipole and quadrupole moments at the CC2, CCSD, CCSD(T), CC3 and CCSDT levels with RHF or UHF references. Static dipole polarizabilities in the length and velocity gauges, and static dipole–quadrupole and quadrupole–quadrupole polarizabilities, are available at CC2, CCSD, CCSD(T) and CC3. The method coverage is summarized in _AUTOCI Response Properties via Analytic Derivatives_ . 

For a static electric field **F** at fixed nuclear geometry, the length-gauge dipole polarizability is 

<!-- Start of picture text -->
d 2 E<br>αij =  − . (5.111)<br>d Fi  d Fj ���� F =0<br><!-- End of picture text -->

The following input requests moments and length-gauge multipole polarizabilities from an orbital-relaxed CCSD calculation: 

! AUTOCI-CCSD RHF aug-cc-pVDZ TightSCF %autoci Density Relaxed end %elprop Dipole true Quadrupole true Polar true PolarDipQuad true 

PolarQuadQuad true end * xyz 0 1 O 0.000000 0.000000 0.000000 H 0.000000 0.757000 0.587000 H 0.000000 -0.757000 0.587000 * 

PolarVelocity true in the %elprop block requests the static velocity-gauge dipole polarizability. Density Unrelaxed selects an orbital-unrelaxed calculation, while Density Relaxed includes the response of the HF orbitals. The CC2/CC3 unrelaxed formulation is currently disabled because of the known bug described in _Coupledcluster Fermi-contact spin-spin couplings_ . This orbital relaxation does not optimize the orbitals with respect to the CC energy. CC response solvers are selected through %autoci RespSolver, separately from the CPSCF Solver option in %elprop. These additions concern static polarizabilities; they do not extend the dynamic-polarizability, hyperpolarizability or atomic decomposition capabilities described below. 

### **Numerical polarizabilities** 

For methods that do not support analytic polarizabilities, one can calculate numeric dipole-dipole and quadrupolequadrupole polarizabilities, either by finite differentiation of dipole/quadrupole moments with respect to a finite dipole/quadrupole electric field, or by double finite differentiation of the total energy with respect to a finite dipole/quadrupole electric field. The latter can be done using compound scripts (see _Compound_ , _Compound Examples_ ). 

At the MP2 level, polarizabilities can currently be calculated analytically using the RI ( _RI-MP2 and Double-Hybrid DFT Response Properties_ ) or DLPNO ( _Local MP2 Second Derivatives and Response Properties_ ) approximations or in all-electron canonical calculations, but for canonical MP2 with frozen core orbitals the dipole moment has to be differentiated numerically in order to obtain the polarizability tensor. In general in such cases, you should keep in mind that tight SCF convergence is necessary in order to not get too much numerical noise in the second derivative. Also, you should experiment with the finite field increment in the numerical differentiation process. 

As an example, the following Compound job can be used to calculate the seminumeric polarizability at the MP2 level (replacing the now deprecated usage of Polar 2): 

*XYZ 0 1 O 0.00000000000000 0.05591162058341 0.05591162058342 H 0.00000000000000 -0.06629333722358 1.01038171664016 H 0.00000000000000 1.01038171664017 -0.06629333722358 * %Compound "semiNumericalPolarizability.cmp" with method = "MP2"; basis = "aug-cc-pVDZ cc-pVDZ/C"; restOfInput = "VeryTightSCF PModel NoFrozenCore"; end 

with the file semiNumericalPolarizability.cmp containing: 

_# --------------------------------------------------------------------# Authors: Dimitrios G. Liakos and Frank Neese # Date : March-May of 2024 # # This is a compound script that calculates the # raw polarizability tensor semi-numerically # using the dipole moments. # # The idea is the following: #_ 

_# 1. Calculate dipole moment in the field free case # # 2. Loop over directions I=X,Y,Z # - put a small E-field in direction I+Delta # - Solve equations to get the dipole moment D+ # - put s small E-field in direction I-Delta # - Solve equations to get the dipole moment D- # - Polarizability alpha(I,J). (D+(I)-D-(I))/(2Delta) # - Diagonalize to get eigenValues, eigenVectors, a_iso # # 3. Print polarizability # # NOTE: We use the last dipole_moment found in the file. If a specific # one is needed the 'myProperty' option should be accordingly # adjusted and remove the 'property_Base = true' option. # # NOTE: This is not the most general version. It is adjusted for testsuite # with 'method' and 'mp2' blocks. # ---------------------------------------------------------------------# ---------------------------------------------------------------------# ---------------------Variables -----------------------------# # --- Variables to be adjusted (e.g. using 'with' ---------------------_ Variable molecule = "h2o.xyz"; # xyz file with coordinates Variable charge = 0; Variable mult = 1; Variable method = "HF"; Variable basis = " " ; Variable restOfInput = "NoFrozenCore VeryTightSCF"; Variable E_Field = 0.0001; # Size of Electric field Variable myProperty = "Dipole_Moment_Total"; Variable removeFiles = true; # Remove files in the end of the calculation _# --------------------------------------------------------------------# -------------- Rest of the variables --------------------------------_ Variable D_Free, D_Minus, D_Plus, a[3][3]; #dipole moment and polarizability Variable aEigenValues[3], aEigenVectors[3][3], a_iso; Variable FFieldStringPlus, FFieldStringMinus; Variable res = -1; _# ---------------------------------------------------------------------# Field Free # ----------------------------------------------------------------------_ New_Step !&{method} &{basis} &{restOfInput} %Method z_tol 1e-8 End %MP2 Density Relaxed End #*xyzFile &{charge} &{mult} &{molecule} Step_End res = D_Free.readProperty(propertyName=myProperty, property_Base=true); _# -----------------------------------------------------------------# Loop over the x, y, z directions and create the appropriate string # ------------------------------------------------------------------_ for direction from 0 to 2 Do #Create the appropriate direction oriented field string if (direction = 0) then #( X direction) write2String(FFieldStringPlus, " %lf, 0.0, 0.0", E_Field); 

write2String(FFieldStringMinus, "-%lf, 0.0, 0.0", E_Field); else if (direction = 1) then #( Y direction) write2String(FFieldStringPlus, " 0.0, %lf, 0.0", E_Field); write2String(FFieldStringMinus, " 0.0, -%lf, 0.0", E_Field); else #( Z direction) write2String(FFieldStringPlus, " 0.0, 0.0, %lf", E_Field); write2String(FFieldStringMinus, " 0.0, 0.0, -%lf", E_Field); EndIf # ---------------------------------------# Perform the calculations. # First the plus (+) one # ---------------------------------------ReadMOs(1); New_Step !&{method} &{basis} &{restOfInput} %SCF EField = &{FFieldStringPlus} End %Method z_tol 1e-8 End %MP2 Density Relaxed End Step_End res = D_Plus.readProperty(propertyName=myProperty, property_Base=true); # ---------------------------------------# And the minus (-) one # ---------------------------------------ReadMOs(1); New_Step !&{method} &{basis} &{restOfInput} %SCF EField = &{FFieldStringMinus} End %Method z_tol 1e-8 End %MP2 Density Relaxed End Step_End res = D_Minus.readProperty(propertyName=myProperty, property_Base=true); # -----------------------------------------# Construct and store SCF polarizability # -----------------------------------------a[direction][0] = (D_Plus[0]-D_Minus[0])/(2*E_Field); a[direction][1] = (D_Plus[1]-D_Minus[1])/(2*E_Field); a[direction][2] = (D_Plus[2]-D_Minus[2])/(2*E_Field); EndFor _# ----------------------------------------# Diagonalize # -----------------------------------------_ a.Diagonalize(aEigenValues, aEigenVectors); _# ----------------------------------------# Do some printing # -----------------------------------------_ 

(continued from previous page) print( "\n\n"); print( " -------------------------------------------------------\n"); print( " COMPOUND \n"); print( " Semi analytical calculation of polarizability\n"); print( " -------------------------------------------------------\n"); print( " Method: %s\n", method); print( " Basis : %s\n", basis); print( " The electric field perturbation used was: %.5lf a.u.\n", E_Field); print( " \n\n"); print( " -------------------------------------------------------\n"); print( " Raw electric semi-analytical polarizability tensor\n"); print( " -------------------------------------------------------\n"); For i from 0 to 2 Do print("%13.8lf %13.8lf %13.8lf\n", a[i][0], a[i][1], a[i][2]); EndFor print( " -------------------------------------------------------\n"); print("\n"); print( " -------------------------------------------------------\n"); print( " Raw electric semi-analytical polarizability Eigenvalues\n"); print( " -------------------------------------------------------\n"); print("%13.8lf %13.8lf %13.8lf\n", aEigenValues[0], aEigenValues[1], aEigenValues[2]); print( " -------------------------------------------------------\n"); print("\n"); print( " -------------------------------------------------------\n"); print( " Raw electric semi-analytical polarizability Eigenvectors\n"); print( " -------------------------------------------------------\n"); For i from 0 to 2 Do print("%13.8lf %13.8lf %13.8lf\n", aEigenVectors[i][0], aEigenVectors[i][1],␣ _�→_ aEigenVectors[i][2]); EndFor print( "\n a isotropic value : %.5lf\n",␣ _�→_ (aEigenValues[0]+aEigenValues[1]+aEigenValues[2])/3.0); _# # # --------------------------------------------------# Maybe remove unnecessary files # ---------------------------------------------------_ if (removeFiles) then sys_cmd("rm *_Compound_* *.bas* "); EndIf End 

For more details on Compound jobs in general, see _Compound_ . 

For other correlation methods, where not even relaxed densities are available, only a fully numeric approach (using compounds scripts) is possible and requires obnoxiously tight convergence. 

Note that polarizability calculations have higher demands on basis sets. A rather nice basis set for this property is the Sadlej one (see _Orbital Basis Sets_ ). In relation to electric properties, it might be interesting to know that it is possible to carry out finite electric field calculations in ORCA. See section _Finite Electric Fields_ for more information on such calculations. 

The static hyperpolarizability tensor is calculated as an analytical third derivative of the energy with respect to three dipole perturbations. It is currently available for SCF methods (HF, DFT). For example, consider the input: 

! RHF def2-SVP TightSCF 

%elprop Hyperpol 1 end *XYZ 0 1 C 0.000000 -0.000000 -0.528012 O -0.000000 0.000000 0.650528 H -0.000000 0.931690 -1.116318 H -0.000000 -0.931690 -1.116318 * 

The hyperpolarizability can be found printed in the output as 

--------------------------------------------------STATIC HYPERPOLARIZABILITY TENSOR --------------------------------------------------Method : SCF Type of density : Electron Density Type of derivative : Electric Field (Direction=X) Multiplicity : 1 Irrep : 0 Basis : AO 

|The raw C|artesian tensor (atomic units):|
|---|---|
|( x x <br>|x ):<br>-0.000000<br><br>|
|( x x|y ):<br>-0.000000|
|( x x|z ):<br>7.076938|
|( x y|x ):<br>-0.000000|
|( x y|y ):<br>-0.000000|
|( x y|z ):<br>-0.000000|
|( x z|x ):<br>7.076938|
|( x z|y ):<br>-0.000000|
|( x z|z ):<br>-0.000000|
|( y x|x ):<br>-0.000000|
|( y x|y ):<br>-0.000000|
|( y x|z ):<br>-0.000000|
|( y y|x ):<br>-0.000000|
|( y y|y ):<br>0.000000|
|( y y|z ):<br>49.371503|
|( y z|x ):<br>-0.000000|
|( y z|y ):<br>49.371503|
|( y z|z ):<br>0.000000|
|( z x|x ):<br>7.076938|
|( z x|y ):<br>-0.000000|
|( z x|z ):<br>-0.000000|
|( z y|x ):<br>-0.000000|
|( z y|y ):<br>49.371503|
|( z y|z ):<br>0.000000|
|( z z|x ):<br>-0.000000|
|( z z|y ):<br>0.000000|
|( z z|z ):<br>44.368713|

## **5.21.2 Atomic Dipole Moment and Polarizabilities** 

ORCA includes a mechanism by which electric properties can be decomposed into atomic contributions. In a nutshell, the method relies on the partitioning of real space into atomic regions. These regions are defined by a smooth weighting function for atom A 

<!-- Start of picture text -->
ϱ (0) A ( r )<br>fA  ( r ) = (5.112)<br>� B ϱ B (0)( r )<br><!-- End of picture text -->

The quantities _ϱ_<sup>(0)</sup> _A_<sup>(</sup><sup>_r_)aresphericallysymmetricatomicdensities(expandedinareasonablylargesetofGaussian</sup> s-functions) for the neutral atoms that exit pretabulated in the code. 

Using these partitioning functions, an atomic multipole moment is defined as: 

<!-- Start of picture text -->
Q m l ( A ) = � Pµν µ ( r ) q � l mν ( r ) fA ( r )  d r (5.113)<br>�<br>µν<br><!-- End of picture text -->

Here **P** is the density matrix and ˆ _ql_<sup>_m_the operator for a multipole moment of order l with component m.For example,</sup> for the dipole moment l=1 and m=0,+1,-1. Likewise, for a quadrupole moment l=2, m=2,1,0,-1,-2 and so on. The partitioned integration over space is carried out by numerical integration. In the limit of exact numerical integration, the construction guarantees that the atomic moments sum to the overall multipole moment. Because numerical integration introduces a small error, the accumulated moments 

<!-- Start of picture text -->
Q m l = � Q m l ( A ) (5.114)<br>A<br><!-- End of picture text -->

will show small deviation from the analytically integrated moments that the program also calculates prints. 

Clearly, the same strategy can be used for response properties. For example, for polarizabilities, one decomposes it into the atomic components as follows: 

<!-- Start of picture text -->
∂Pµν<br>αKL ( A ) =  − � µ ( r ) r Lν ( r ) fA  ( r )  d r (5.115)<br>∂FK �<br>µν<br><!-- End of picture text -->

Here **F** is an external electric field and the derivative of the density matrix is the response density with respect to this field. 

In order to trigger this calculation use: 

%elprop Polar true PolarAtom true Dipole true DipoleAtom true Quadrupole true QuadrupoleAtom true end 

### ℹ **Note** 

- Atomic electric properties are available presently at the SCF level for dipole moments, quadrupole moments and polarizabilities. 

- The dipole moment is well-known to be gauge dependent for charged molecules. Hence, the way the dipole moment is decomposed here, the atomic dipole moments refer to the global origin and there is a gauge dependence for charged atoms. Consequently, one needs to proceed with some caution in the interpretation of these local dipole moments. 

### **Relevant Papers:** 

1. Grigorash, D.; Müller, S.; Heid, E.; Neese, F.; Liakos, D. G.; Riplinger, C.; Garcia-Ratés, M.; Paricaud, P.; Stenby, E. H.; Smirnova, I.; W., Yan. A comprehensive approach to incorporating intermolecular dispersion into the openCOSMO-RS model. Part 2: Atomic polarizabilities. _Chem. Eng. Sci._ , **2026** , 319, 122170. DOI: 10.1016/j.ces.2025.122170. 

## **5.21.3 Dynamic Electrical Properties** 

At the SCF level, ORCA can compute dynamic (frequency-dependent) polarizabilities at purely real or purely imaginary frequencies. The following electric operator pairs are supported: 

- dipole-dipole 

- dipole-quadrupole 

- quadrupole-quadrupole 

### **Input** 

The following example computes the dynamic dipole-dipole polarizability tensor (the default) at a single real frequency of 0.08 a.u.: 

%elprop Polar 1 #PolarDipQuad true #PolarQuadQuad true Freq_r 0.08 # purely real frequencies #Freq_i 0.08 # purely imaginary frequencies end 

To use an imaginary frequency instead, replace Freq_r with Freq_i. 

### **Computational Cost** 

For each frequency, ORCA solves one set of linear response equations per component of the perturbing operator: three for the electric dipole (one per Cartesian component) and six for the electric quadrupole. The cost therefore scales with the number of frequencies and operator components requested. 

Imaginary-frequency polarizabilities cost the same as real-frequency ones. They are especially useful because a simple contour integration over imaginary frequencies yields dispersion coefficients. 

### **Limitations** 

⚠ **Warning** 

Dynamic (frequency-dependent) velocity-gauge dipole polarizabilities are not yet available in ORCA. Dynamic (frequency-dependent) first hyperpolarizabilities based on analytic differentiation are not yet available in ORCA. 

ℹ **Note** 

Computing dynamic polarizabilities and hyperpolarizabilities by numerical differentiation is more involved [770]. A compound-script workflow for this is not yet available. 

## **5.21.4 Keywords** 

Table 5.21: %elprop block input keywords for electrical properties. 

|Keyword|Option|Description|
|---|---|---|
|Dipole|true|Request the electric dipole moment|
|DipoleAtom|true|Request atomic decomposition of the dipole moment|
|Quadrupole|true|Request the electric quadrupole moment|
|QuadrupoleAtom|true|Request atomic decomposition of the quadrupole moment|
|Polar|trueor1|Request the dipole-dipole polarizability|
|PolarAtom|true|Request atomic decomposition of the dipole-dipole polarizability|
|PolarVelocity|true|Request the polarizability with respect to velocity perturbations;<br>static AUTOCI coverage is described in_RI-Transformed Integrals_<br>_for Electric Response_|
|PolarDipQuad|true|Request the dipole-quadrupole polarizability|
|PolarQuadQuad|true|Request the quadrupole-quadrupole polarizability|
|Hyperpol|trueor1|Request the static first dip/dip/dip hyperpolarizability|
|Freq_r|0.00|Set a purely real frequency for dynamic polarizabilities|
|Freq_i|0.00|Set a purely imaginary frequency for dynamic polarizabilities|
|Solver|Pople|Select Pople linear-response solver (default)|
||DIIS|Select DIIS linear-response solver|
||CG|Select CG linear-response solver|
|MaxDIIS|5|Maximum DIIS subspace dimension|
|Shift|0.2|Level shift used in the DIIS solver|
|Tol|1e-3|Convergence threshold for the CP-SCF equations (norm of the<br>residual)|
|MaxIter|64|Maximum number of CP-SCF iterations|
|PrintLevel|2|Control%elpropoutput verbosity|
|Origin|CenterOfMass|Set gauge origin to center of mass (default)|
||CenterOfElCharge|Set gauge origin for origin-dependent electric properties to center<br>of electric charge|
||CenterOfNucCharge|Set gauge origin to center of nuclear charge|
||CenterOfSpinDens|Set gauge origin to center of spin density|
||N|Set gauge origin to position of atom N (starting at 0)|
||X,Y,Z|Set gauge origin to explicit position in coordinate input units<br>(Angstrom bydefault)|


