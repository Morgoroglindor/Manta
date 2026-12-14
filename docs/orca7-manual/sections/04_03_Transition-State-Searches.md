# **4.3 Transition State Searches** 

## **4.3.1 Transition State Search Theory** 

As transition state finder we implemented the well-established eigenvector following algorithm using a P-RFO step as implemented by Baker [613]. This algorithm is a quasi-Newton like algorithm. 

The Taylor series of the energy, truncated after the quadratic term, is: 

<!-- Start of picture text -->
E =  E 0 +  gq +∆ qq  + 1 (4.19)<br>2 ∆ q  +H q ∆ q<br><!-- End of picture text -->

The Newton-Raphson step to get from the actual point to a stationary point is: 

<!-- Start of picture text -->
− V i + gqVi<br>∆ q =  − H − q 1 gq = � (4.20)<br>bi<br><!-- End of picture text -->

with _Vi_ and _bi_ as eigenvectors and eigenvalues of the Hessian H _q_ . This step leads to the nearest stationary point on the PES. This stationary point can be a minimum or a saddle point, according to the curvature of the PES at the actual point. 

With a simple shift of the Hessian eigenvalues _bi_ in this equation one can guide the step to a stationary point with the required characteristics (Hessian with exactly one negative eigenvalue). The transition state search is separated into two different optimization problems. The energy is maximized along one Hessian eigenmode and minimized along the remaining 3 _N −_ 7(6) eigenmodes. We introduce two different shift parameters _λp_ and _λn_ , where _λp_ is the shift parameter for the eigenmode being maximized and _λn_ shifts the Hessian eigenvalues of the modes being minimized. This method allows us to maximize along any mode, not only the one with smallest eigenvalue. Starting from two different RFO-matrices for the different optimization problems (see description above) we get for _λp_ and _λn_ : 

<!-- Start of picture text -->
λp = 1 2 bk  + 2 1 � b 2 k + 4 F  2 k and � λnF −i 2 bi =  λn (4.21)<br>i̸ = k<br><!-- End of picture text -->

whereas _Fi_ = _Vi_<sup>+</sup><sup>_g_is the component of</sup><sup>_g_along the Hessian eigenmode</sup><sup>_Vi_and</sup><sup>_λn_has to get solved iteratively.The</sup> solution for _λn_ has to be negative and lower than _b_ 2 (or lower than _b_ 1, if not the lowest mode is being followed). If the Hessian has more than one negative eigenvalue, these properties might not be fulfilled, and the Hessian would have to be modified. In our implementation the Hessian diagonal elements are either shifted or reversed in such a case. 

Once the shift parameters are known the P-RFO step _h_ is calculated as follows: 

<!-- Start of picture text -->
F ¯ kVk F ¯ iVi<br>∆ qk =  − and ∆ qi =  − with i  = 1  . . . n, i̸  =  k (4.22)<br>bk − λp bi − λn<br>n<br>∆ q = � ∆ qj (4.23)<br>j =1<br><!-- End of picture text -->

## **4.3.2 Introduction to Transition State Searches** 

If you provide a good estimate for the structure of the transition state (TS) structure, then you can find the respective transition state with the following keywords OptTS and ScanTS (in this example we take the structure with highest energy of the above relaxed surface scan): 

! B3LYP SV(P) TightSCF SlowConv OptTS _# performs a TS optimization with the EF-algorithm # Transition state: H-atom abstraction from CH4 to OH-radical_ %geom Calc_Hess true # calculation of the exact Hessian # before the first optimization step end * int 0 2 C 0 0 0 0.000000 0.000 0.000 H 1 0 0 1.285714 0.000 0.000 H 1 2 0 1.100174 107.375 0.000 H 1 2 3 1.100975 103.353 119.612 H 1 2 3 1.100756 105.481 238.889 O 2 1 3 1.244156 169.257 17.024 H 6 2 1 0.980342 100.836 10.515 * 

### ℹ **Note** 

- You need a good guess of the TS structure. Relaxed surface scans can help in almost all cases (see also example above). 

- For TS optimization (in contrast to geometry optimization) an exact Hessian, a Hybrid Hessian or a modification of selected second derivatives is necessary. 

- Analytic Hessian evaluation is available for HF and SCF methods, including the RI and RIJCOSX approximations and canonical MP2. 

- Check the eigenmodes of the optimized structure for the eigenmode with a single imaginary frequency. You can also visualize this eigenmode with orca_pltvib (section _Animation of Vibrational Modes_ ) or any other visualization program that reads ORCA output files. 

- If the Hessian is calculated during the TS optimization, it is stored as basename.001.hess, if it is recalculated several times, then the subsequently calculated Hessians are stored as basename.002.hess, basename.003.hess, … 

- If you are using the Hybrid Hessian, then you have to check carefully at the beginning of the TS optimization (after the first three to five cycles) whether the algorithm is following the correct mode (see TIP below). If this is not the case you can use the same Hybrid Hessian again via the inhess read keyword and try to target a different mode (via the TS_Mode keyword, see below). 

In the example above the TS mode is of local nature. In such a case you can directly combine the relaxed surface scan with the TS optimization with the 

! ScanTS 

command, as used in the following example: 

! B3LYP SV(P) TightSCF SlowConv 

! ScanTS # perform a relaxed surface scan and TS optimization # in one calculation %geom 

scan B 1 0 = 2.0, 1.0, 15 end end * int 0 2 C 0 0 0 0.000000 0.000 0.000 H 1 0 0 1.999962 0.000 0.000 H 1 2 0 1.095870 100.445 0.000 H 1 2 3 1.095971 90.180 119.467 H 1 2 3 1.095530 95.161 238.880 O 2 1 3 0.984205 164.404 27.073 H 6 2 1 0.972562 103.807 10.843 * 

### ℹ **Note** 

- The algorithm performs the relaxed surface scan, aborts the Scan after the maximum is surmounted, chooses the optimized structure with highest energy, calculates the second derivative of the scanned coordinate and finally performs a TS optimization. 

- If you do not want the scan to be aborted after the highest point has been reached but be carried out up to the last point, then you have to type: 

%geom fullScan true # do not abort the scan with !ScanTS end 

As transition state finder we implemented the quasi-Newton like Hessian mode following algorithm.[603, 608, 609, 610, 611, 612, 613, 615, 616] This algorithm maximizes the energy with respect to one (usually the lowest) eigenmode and minimizes with respect to the remaining 3 _N −_ 7(6) eigenmodes of the Hessian. 

### 💡 **Tip** 

- You can check at an early stage if the optimization will lead to the “correct” transition state. After the first optimization step you find the following output for the redundant internal coordinates: 

|--------<br>|-----<br>|------|------<br>Redu<br>(|------------<br>ndant Intern<br>Angstroem an<br>|----------<br>al Coordin<br>d degrees)<br>|--------<br>ates<br><br>|----------<br>|---<br>|-------<br>|
|---|---|---|---|---|---|---|---|---|---|
|Defin|ition|||Value|dE/dq|Step|New-Value|com|p.(TS mode)|
|--------|-----|------|------|------------|----------|--------|----------|---|--------|
|1. B(H|1,C|0)||1.2857|0.013136|0.0286|1.3143||0.58|
|2. B(H|2,C|0)||1.1002|0.014201|-0.0220|1.0782|||
|3. B(H|3,C|0)||1.1010|0.014753|-0.0230|1.0779|||
|4. B(H|4,C|0)||1.1008|0.014842|-0.0229|1.0779|||
|5. B(O|5,H|1)||1.2442|-0.015421|-0.0488|1.1954||0.80|
|6. B(H|6,O|5)||0.9803|0.025828|-0.0289|0.9514|||
|7. A(H|1,C|0,H|2)|107.38|-0.001418|-0.88|106.49|||
|8. A(H|1,C|0,H|4)|105.48|-0.002209|-0.46|105.02|||
|9. A(H|1,C|0,H|3)|103.35|-0.003406|0.08|103.43|||
|10. A(H|2,C|0,H|4)|113.30|0.001833|0.35|113.65|||
|11. A(H|3,C|0,H|4)|113.38|0.002116|0.26|113.64|||
|12. A(H|2,C|0,H|3)|112.95|0.001923|0.45|113.40|||
|13. A(C|0,H|1,O|5)|169.26|-0.002089|4.30|173.56|||
|14. A(H|1,O|5,H|6)|100.84|0.003097|-1.41|99.43|||
|15. D(O|5,H|1,C|0,H|2)<br>17.02|0.000135|0.24|17.26|||
|16. D(O|5,H|1,C|0,H|4) -104.09|-0.000100|0.52|-103.57|||
|17. D(O|5,H|1,C|0,H|3)<br>136.64|0.000004|0.39|137.03|||
|18. D(H<br>--------|6,O<br>-----|5,H<br>------|1,C<br>------|0)<br>10.52<br>------------|0.000078<br>----------|-0.72<br>--------|9.79<br>----------|---|--------|

Every Hessian eigenmode can be represented by a linear combination of the redundant internal coordinates. In the last column of this list the internal coordinates, that represent a big part of the mode which is followed uphill, are labelled. The numbers reflect their magnitude in the TS eigenvector (fraction of this internal coordinate in the linear combination of the eigenvector of the TS mode). Thus at this point you can already check whether your TS optimization is following the right mode (which is the case in our example, since we are interested in the abstraction of H1 from C0 by O5. 

- If you want the algorithm to follow a different mode than the one with lowest eigenvalue, you can either choose the number of the mode or you can give an internal coordinate that should be strongly involved in this mode using the TS_Mode keyword. 

### 💡 **Tip** 

- If you look for a TS of a breaking bond the respective internal coordinate might not be included in the list of redundant internal coordinates due to the bond distance being slightly too large, leading to slow or even no convergence at all. In order to prevent that behavior a region of atoms that are active in the TS search can be defined, consisting of e.g. the two atoms of the breaking bond. During the automatic generation of the internal coordinates the bond radii of these atoms (and their neighbouring atoms) are increased, making it more probable that breaking or forming bonds in the TS are detected as bonds. See keywords TS_Active_Atoms and TS_Active_Atoms_Factor in the keywords list below. 

### **Hessians for Transition State Calculations** 

For transition state (TS) optimization a simple initial Hessian, which is used for minimization, is not sufficient. In a TS optimization we are looking for a first order saddle point, and thus for a point on the PES where the curvature is negative in the direction of the TS mode (the TS mode is also called transition state vector, the only eigenvector of the Hessian at the TS geometry with a negative eigenvalue). Starting from an initial guess structure the algorithm used in the ORCA TS optimization has to climb uphill with respect to the TS mode, which means that the starting structure has to be near the TS and the initial Hessian has to account for the negative curvature of the PES at that point. The simple force-field Hessians cannot account for this, since they only know harmonic potentials and thus positive curvature. 

The most straightforward option in this case would be (after having looked for a promising initial guess structure with the help of a relaxed surface scan) to calculate the exact Hessian before starting the TS optimization. With this Hessian (depending on the quality of the initial guess structure) we know the TS eigenvector with its negative eigenvalue and we have also calculated the exact force constants for all other eigenmodes (which should have positive force constants). For the HF, DFT methods and MP2, the analytic Hessian evaluation is available and is the best choice, for details see section Frequencies ( _Vibrational Frequencies_ ). 

When only the gradients are available (most notably the CASSCF), the numerical calculation of the exact Hessian is very time consuming, and one could ask if it is really necessary to calculate the full exact Hessian since the only special thing (compared to the simple force-field Hessians) that we need is the TS mode with a negative eigenvalue. 

Here ORCA provides two different possibilities to speed up the Hessian calculation, depending on the nature of the TS mode: the Hybrid Hessian and the calculation of the Hessian value of an internal coordinate. For both possibilities the initial Hessian is based on a force-field Hessian and only parts of it are calculated exactly. If the TS mode is of very local nature, which would be the case when e.g. cleaving or forming a bond, then the exactly calculated part of the Hessian can be the second derivative of only one internal coordinate, the one which is supposed to make up the TS mode (the formed or cleaved bond). If the TS mode is more complicated and more delocalized, as e.g. in a concerted proton transfer reaction, then the hybrid Hessian, a Hessian matrix in which the numerical second derivatives are calculated only for those atoms, which are involved in the TS mode (for more details, see section _Geometry Optimizations_ ), should be sufficient. If you are dealing with more complicated cases where these two approaches do not succeed, then you still have the possibility to start the TS optimization with a full exact Hessian. 

Numerical Frequency calculations are quite expensive. You can first calculate the Hessian at a lower level of theory or with a smaller basis set and use this Hessian as input for a subsequent TS optimization: 

%geom inhess Read # this command comes with: InHessName "yourHessian.hess" # filename of Hessian input file end 

Another possibility to save computational time is to calculate exact Hessian values only for those atoms which are crucial for the TS optimization and to use approximate Hessian values for the rest. This option is very useful for big systems, where only a small part of the molecule changes its geometry during the transition and hence the information of the full exact Hessian is not necessary. With this option the coupling of the selected atoms are calculated exactly and the remaining Hessian matrix is filled up with a model initial Hessian: 

%geom Calc_Hess true Hybrid_Hess {0 1 5 6} end # calculates a Hybrid Hessian with # exact calculation for atoms 0, 1, 5 and 6 end 

For some molecules the PES near the TS can be very far from ideal for a Newton-Raphson step. In such a case ORCA can recalculate the Hessian after a number of steps: 

%geom Recalc_Hess 5 # calculate the Hessian at the beginning # and recalculate it after 5,10,15,... steps end 

Another solution in that case is to switch on the trust radius update, which reduces the step size if the Newton-Raphson steps behave unexpected and ensures bigger step size if the PES seems to be quite quadratic: 

%geom Trust 0.3 # Trust <0 - use fixed trust radius (default: -0.3 au) # Trust >0 - use trust radius update, i.e. 0.3 means: # start with trust radius 0.3 and use trust radius update end 

### **Special Coordinates for Transition State Optimizations** 

When searching for a transition state involving the breaking (or forming) of a bond, the corresponding internal coordinate may not be automatically included in the set of redundant internal coordinates. Adding such coordinates can significantly improve convergence. In these cases - and others where manual control is required - you can explicitly add or remove coordinates from the autogenerated redundant internal coordinate set (alternatively, check the TS_Active_Atoms keyword). 

Internal coordinates can be manually adjusted through the _modify_internal_ block within %geom. 

## **4.3.3 ScanTS option** 

For TS modes of rather local nature (involving only one bond or an angle; no concerted movements over multiple atoms) we implemented the ScanTS feature. Here the user can carry out a relaxed surface scan and a TS optimization in one calculation. After the relaxed surface scan the algorithm chooses the optimized structure of the scan with highest energy as initial guess structure and the two neighbouring structures for the calculation of the second derivative of the scanned coordinate (e.g., if scan step number 4 gives the structure with highest energy, then structure basename.004.xyz is the initial guess for the TS optimization; the structures basename.003.xyz and basename.005.xyz are used for the calculation of the second derivative). Before the first step of the subsequent TS optimization the energies and gradients for all three structures are calculated. The gradients are then transformed to internal coordinates. The diagonal Hessian value of the scanned coordinate is then calculated via finite difference of the internal gradients of the two given structures (003 and 005 in our example). 

For the construction of the initial Hessian a model force field Hessian is built up (this Hessian has got only diagonal entries and zeros as off-diagonal elements). The exactly calculated diagonal Hessian value replaces the model force field Hessian entry for the respective internal coordinate. 

If the user already performed a regular relaxed surface scan without the subsequent TS optimization, then he can nevertheless use these structures for the same procedure. A relaxed surface scan always gives you the xyz-files and gbw-files of the optimized structures of each scan step. A separate TS optimization can be carried out where the structure with highest energy is the starting structure. Additionally the two files with the two adjacent structures (as explained above) have to be provided (via the Hess_Internal keyword, see below). Furthermore, the internal coordinate, for which the diagonal Hessian value has to be calculated, has to be given (the previously scanned coordinate). This exact Hessian calculation is only possible for one internal coordinate: 

%geom Hess_Internal {B 1 0 C} # previously scanned coordinate XYZ1 "scanName.003.xyz" # the xyz-files of the structures XYZ2 "ScanName.005.xyz" # next to the highest energy point GBW1 "ScanName.003.gbw" # the gbw-files of the structures GBW2 "ScanName.005.xyz" # next to the highest energy # the gbw-files are optional end end 

Additionally the manipulation of the diagonal Hessian values of the internal Hessian is possible for further internal coordinates, but without an extra calculation. Here the user can just define a value (in Eh/Bohr<sup>2</sup> ). 

Hess_Internal {A 3 2 1 D 2.0} # define a diagonal Hessian value of # 2 Eh/Bohr2 for the angle between # atoms 3 2 1 {B 1 0 D -0.5} # define a diagonal Hessian value of # -0.5 Eh/Bohr2 for the bond between # atoms 1 and 0 end 

The definition of such Hessian (diagonal) elements is possible for multiple internal coordinates. These just replace the values of the force field model Hessian. 

## **4.3.4 Hybrid Hessian** 

We implemented the calculation of a “Hybrid Hessian” as an alternative to the full Hessian calculation for TS optimization. Here only those parts of the Hessian, that are important for the TS optimization, are calculated exactly. For this calculation we define two kinds of atoms: atoms whose couplings with the other atoms are treated exactly (E) and atoms whose couplings are treated approximately (A). 

In a first step an Almloef model Hessian is built up in redundant internal coordinates and transformed to Cartesian coordinates. This Hessian gives the second derivative elements for atom pairs A/A. In a second step the second derivative elements between pairs E/E and E/A are calculated numerically as in a numerical frequency calculation: 

<!-- Start of picture text -->
∆ E = ∆ E = gj, i,B C − g j, eq. C (4.24)<br>∆ iB ∆ jC ∆ jC ∆ iB displ.<br><!-- End of picture text -->

with: 

_<mark>i, j</mark>_ <mark>x-, y- or z-direction</mark> _<mark>B, C</mark>_ <mark>pairs of E/E, E/A, A/E</mark> _<mark>displ.</mark>_ <mark>magnitude of displacement</mark> _<mark>g</mark> j,C_<sup>_eq._</sup> <mark>force on atom</mark> _<mark>C</mark>_ <mark>in direction</mark> _<mark>j</mark>_ <mark>in current geometry</mark> _<mark>g</mark> j,C_<sup>_i,B_</sup> <mark>force on atom</mark> _<mark>C</mark>_ <mark>in direction</mark> _<mark>j</mark>_ <mark>after displacement of atom</mark> _<mark>B</mark>_ <mark>in direction</mark> _<mark>i</mark>_ 

## **4.3.5 Partial Hessian Vibrational Analysis** 

We implemented the Partial Hessian Vibrational Analysis (PHVA), as published by Li, Jensen in [603], for the analysis of the nature of stationary points of structures obtained with QM/MM optimizations. 

_# PHVA after a QM/MM optimization in the (dispersion-/PC-) field # caused by the MM-atoms_ ! NumFreq %LJCoefficients "temp.LJ" # file with the Lennard Jones # coefficients for dispersion interaction # obtained from last QM/MM run %pointcharges "temp.pc" # file with the point charges for # electrostatic interaction # obtained from last QM/MM run # %freq PARTIAL_Hess {0 1 2} # atoms which are "frozen" and which make # the boundary to the MM-system end end 

### ℹ **Note** 

- This procedure should be used for QM/MM optimized structures only to verify the nature of the stationary point and have an estimate of the ZPE. 

Here we shortly describe the procedure: In PHVA we divide the system into two parts _B_ (of size _n_ atoms) and _C_ (size _N − n_ ). Let the atom set _B_ belong to the region where the chemical change is localized. The Partial Hessian matrix is built up as follows: 

<!-- Start of picture text -->
0<br>(4.25)<br>� K 0 BB KCC ε �<br><!-- End of picture text -->

With: 

<!-- Start of picture text -->
KBB :  x, y, z direction<br> ε 0 0<br>KCC ε = 0 ... 0 (4.26)<br>0 0 ε<br>  , ε  = 10 − 8 au ,<br><!-- End of picture text -->

this corresponds to using near-infinite masses for the atoms in _C_ . 

With this procedure we get the following eigenvalue structure: 

- Six zero eigenvalues with modes corresponding to translational and rotational motion of the entire molecule. 

- 3( _N −n_ ) _−_ 6 small (less than 1 cm<sup>_−_1</sup> ) eigenvalues with modes corresponding mainly to internal motion within region _C_ . 

- Three eigenvalues (typically less than 10 cm<sup>_−_1</sup> ) with modes corresponding mainly to motion of region _C_ relative to region _B_ . 

- (3 _n−_ 3) eigenvalues with modes corresponding mainly to relative motion of _B_ and _C_ as well as internal motion within region _B_ . 

## **4.3.6 Tranistion State Theory Keywords** 

Table 4.7: %geom block input keywords and options for transition state geometry optimization. 

|Keyword|Option / Value|Description|
|---|---|---|
|OptTS||Transition structure optimization. Included as!OptTS|
|Scan||Must include!ScanTSfor transition state scan.|
|||S t 1 t t 2 bd dit f 1 t 2 i|
||B 1 2 = v1, v2, N end|can aom  o aom  on sance rom v o v n<br>|
|||N steps.|
||B 1 2 [v1 v2 ...] end|Scan atom 1 to atom 2 bond with custom step values.|
||A 1 2 3 end<br>|Scan an angle using atoms 1,2,3.<br>|
||D 1 2 3 4 end|Scan a dihedral of atoms 1,2,3,4.|
|Simul_Scan|true|Enable simultaneous multidimensional scans (up to 3<br>coordinates).|
|FullScan|true|Forces full surface scan before TS optimization (!<br>STS)|
|TS_search|EF|can.<br>Enable TS search using Eigenvector Following.|
|TSMode|{M 0} end|Follow eigenvector 0 (lowest mode).|
|_|{B 0 1} end|<br>Follow bond between atoms 0 and 1.|
||{A 2 1 0} end|Follow angle between atoms 2, 1, and 0.|
||{D 3 2 1 0} end|Follow dihedral between atoms 3, 2, 1, and 0.|
|TS_Active_Atoms|{ 1 2 3 } end|Atoms that are involved in TS, e.g. for proton transfer<br>|
|||the proton, its acceptor and its donor<br>f|
|TS_Active_Atoms_Factor|1.5|Factor by which the cutoff for bonds is increased for<br>the above defined atomsDefault 15 ieincreased by|
|||i . ., ..  <br>50%|
|inhess|unit|Start optimization with a unit matrix Hessian.|
||Read|Read Hessian from external file. Requires<br>InHessName.|
|InHessName|"filename.hess"|Specifies file containing the Hessian (e.g.,.hess,.<br>optcarthess)|
||Lindh|,..<br>Use Lindh’s model Hessian (only for redundant coor-|
|||dinates).|
||Almloef|Use Almloef’s model Hessian.|
||Schlegel|Use Schlegel’s model Hessian.|
||Swart|Use Swart and Bickelhaupt’s model Hessian.|
||XTB0|Use GFN0-xTB Hessian.|
||XTB1|Use GFN1-xTB Hessian.|
||XTB2<br>GFNFF|Use GFN2-xTB Hessian.<br>Use GFN-FF Hessian.|
|Calc_Hess|true|Calculate numerical Hessian at the beginning of opti-<br>mization.|
|Recalc_Hess|5|Recalculate Hessian every 5 cycles.|
|Hybrid_Hess|{0 1 5 6} end|Calculate exact Hessian for specified atoms, use model<br>for the rest.|
|NumHess|true|Request numerical Hessian.|
|Hess_Internal|{A 3 2 1 D 2.0}|Manually set Hessian value (Eh/Bohr²) for angle be-|
|||tween atoms 3-2-1.|
||reset 5|Reset modified Hessian values after 5 cycles.|
||{B10C}|Coordinates for Hessian refinement after a relaxed sur-|
|||i<br>face scan.|
||XYZ1 "scanName.003.xyz"|Structure file before maximum in scan.|
||XYZ2 "ScanName.005.xyz"|Structure file after maximum in scan.|
||GBW1 "ScanName.003.gbw"|Optional GBW file before max in scan.|
||GBW2 "ScanName.005.xyz"|Optional GBW file after max in scan.|
|Update|Powell|Use Powell update for Hessian.<br> i|
||Bofill|Use Bofill update (default for TS optimization).|
||BFGS|Use BFGS update (default for geometry optimization).<br>|
|HESS_Modification|Shift_Diag|Shift diagonal elements of Hessian (default).|
||EVReverse|Reverse sign of diagonal elements.|
|HESS_MinEV|_<br>0.0001|<br>Minimum allowed Hessian eigenvalue.|
|NResetHess|20|<br>Rebuild model Hessian after 20 steps (BFGS only).|
|NStepsInResetHess|5|Number of previous steps used to inform new model|
|||<br>Hessian.|
|Trust|-0.3|Use fixed trust radius of 0.3 au (negative sign indicates<br>fixed)|
|modify_internal|{B 10 0 A} end<br>|i.<br>Add bond between atoms 0 and 10.<br>R l b  8  d 10|
||{A 8 9 10 R} end<br>{D 7 8 9 10 R} end|emove ange etween atoms , 9, an .<br>Remove dihedral between atoms 7, 8, 9, and 10.|


