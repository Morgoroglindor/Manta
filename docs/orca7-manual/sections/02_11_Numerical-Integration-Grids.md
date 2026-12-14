# **2.11 Numerical Integration Grids** 

Many quantum chemical methods such as conventional DFT make use of numerical integration on predefined grids. Typically, these grids are constructed from assembling a set of atomic grids into a molecular one, using Becke’s approach. Each individual atomic grid is build based on optimized parameters for that atom, and is composed of an angular and a radial part, that are defined separately. 

Starting from version 5.0, ORCA uses new scheme for the quadratures used in numerical integration, the _DEFGRIDs_ . It is based on the same general ideas which were used for the old grids, except that we used machine-learning methods, together with some final hands-on optimization, to find the optimal parameters for all atoms up to the 6th row of the periodic table, with the 7th row being extrapolated from that. For further details look at Ref. [120]. We also realized that the _COSX_ and DFT grids have overall different requirements, which is why these were optimized separately. 

The underlying concepts and the construction of the DEFGRIDs are described in the following sections. 

### 💡 **Tip** 

Some DFT functionals such as Minnesota type functionals (M06-2X, M06…) or the SCAN functionals are more sensitive to the choice of the numerical integration grid than others.[123]. 

## **2.11.1 Angular Grid** 

The angular grid determines the number of grid points mapping spherical symmetry. The most commonly used angular grid schemes are the Lebedev grids of nth order that can be controlled via the %method block using the AngularGrid variable. The unpruned AngularGrids correspond to the respective Lebedev grids as shown below. Note that a simpler Gauss-Legendre angular grid as suggested by Treutler and Ahlrich [124] can be chosen by AngularGrid 0. For this grid, the number of _θ_ points is defined as 0 _._ 4 _nr_ by default and the number of _ϕ_ points is chosen as to avoid crowding close to the poles. The Gauss-Legendre grids are in general less efficient than the Lebedev ones, but are useful if one needs to construct extremely large grids for specific applications. 

### ⚠ **Important** 

By default, ORCA makes use of so called grid-pruning to improve the efficiency of the employed grids. Thus, by default, whenever an AngularGrid flag is chosen in ORCA the number will refer to the respective angluar grid scheme as described in Section 2.11.3. 

%method _# XC angular grids_ AngularGrid 1 #Lebedev50 2 #Lebedev110 3 #Lebedev194 4 #Lebedev302 5 #Lebedev434 6 #Lebedev590 7 #Lebedev770 0 #SimpleGrid end 

For COSX, the angular grids can be defined via the AngularGridX flag, followed by a list of employed angular grids. 

%method # COSX angular grids AngularGridX 1,1,2,4,5 # the first three are used in the SCF # the 4th in the MP2 gradient and # the 5th for MP2 second derivatives end 

## **2.11.2 Radial Grid** 

The number of radial grid points ( _nr_ ) for a given atom is defined using the equation first defined by Krack and Köster: 

<!-- Start of picture text -->
nr = (15  × ε − 40) +  b × ROW (2.42)<br><!-- End of picture text -->

where _ε_ is called the IntAcc of that grid in ORCA, _b_ is any number and ROW refers to the row of the periodic table for that atom. In its original formulation, _b_ was set to 5, but here it is now optimized and varies slightly depending on the AngularGrid schemes shown above. 

%method # XC radial grids IntAcc 5 end 

One important thing to note is that each increase of IntAcc by 1, adds 15 radial points to the atomic grids, as in the previous grid scheme. These IntAcc values were optimized for each angular grid: 

Table 2.73: Optimized IntAcc parameters for the exchange-correlation and COSX grids. 

|AngularGrid|XC|COSX|
|---|---|---|
|**1**|4.004|3.816|
|**2**|4.004|4.020|
|**3**|4.159|4.338|
|**4**|4.388|4.871|
|**5**|4.629|4.871|
|**6**|4.959|4.871|
|**7**|4.959|4.871|

After defining the number of radial points _nr_ , the actual radial grid is then defined from a Gauss-Chebyshev quadrature using the so-called M3 mapping from Treutler and Ahlrich: 

<!-- Start of picture text -->
ξ 2<br>r = ln 2 ln 1  − x (2.43)<br><!-- End of picture text -->

where _−_ 1 _≤ x ≤_ 1, and the center of the grid ( _x_ = 0) coincides with the value of _ξ_ . These _ξ_ parameters were also optimized for each atom type. 

For COSX, the radial grid points can be controlled via the IntAccX flag followed by a list. 

%method # COSX radial grids IntAccX 3.56,-1,4.5,-1,-1 # if a -1 is given, the default IntAcc is used. # the first three are used in the SCF # the 4th in the MP2 gradient and # the 5th for MP2 second derivatives end 

## **2.11.3 Grid Pruning** 

Instead of using a single angular grid throughout the whole atom, most schemes apply a so-called grid pruning in order to reduce the number of grid points outside of the most important regions. The most basic pruning in ORCA will split the atomic grids into five regions represented by Lebedev grids with the following number of points: 

Table 2.74: Different angular grid schemes used in ORCA. The numbers indicate the Lebedev grids used. 

|AngularGrid|Region 1|Region 2|Region 3|Region 4|Region 5|
|---|---|---|---|---|---|
|**1**|14|26|50|50|26|
|**2**|14|26|50|110|50|
|**3**|26|50|110|194|110|
|**4**|26|110|194|302|194|
|**5**|26|194|302|434|302|
|**6**|50|302|434|590|434|
|**7**|110|434|590|770|590|

The ideal cutoffs between those regions were subjected to optimization, and are defined for all atoms. Even though, the basic grid pruning described above increases the efficiency of the respective grids by lowering the number of grid points close to the nucleus, and far away from the bonding region, this may not be optimal if the basis set has polarized functions close to the nuclei, or diffuse Gaussians. Thus, ORCA employs an adaptive pruning scheme by default that automatically improves the grids for such problems. The adaptive pruning detects core-polarization, diffuse functions and steep basis-set orbitals by analyzing the expectation value of the position operator, _⟨r_ ˆ _⟩_ , and fixes the grid accordingly. This can increase the grids in these cases by 10-20%, but gives significantly better results. 

The grid pruning can be controlled via the %method block. 

|%method|||
|---|---|---|
|GridPruning|Adaptive|# default (and recommended)|
||OldPruning|# the old pruning pre ORCA 5.0|
||Unpruned|# no Pruning|
|HGridReduced|true|# Reduce grids for H and He by one|
|||# unit (default and recommended)|
|BFCut|1e-10|# basis fcn. cut. Is adjusted according to|
|||# convergence tolerances|
|WeightCut|1e-14|# grid weight cut. default: 1e-14|
|end|||

## **2.11.4 Further Options** 

There are some further options to modify the default grid options. However, as ORCA’s adaptive grid adjustment will take care of modifying the grid according to the system and method specific requirements, manual changes to the grid are typically not required. 

#### **SpecialGrid** 

Sometimes, you might want to increase the integration accuracy for some atoms that need special care, while it is not necessary to enlarge the grid generally. ORCA provides you with a basic SpecialGrid mechanism to increase the radial integration accuracy for a few atoms while maintaining the chosen grid for all others. 

%method # a maximum of 64 assignments can be made 

# in = 0 : no changes are made # in > 0 : the grid will be changed for all atoms with # atomic number=in to IntAcc=an # in < 0 : only the specific n'th atom will have its # IntAcc value changed to an SpecialGridAtoms i1, i2, i3,..., in; SpecialGridIntAcc a1, a2, a3,..., an; end 

### ℹ **Note** 

Starting from ORCA 5.0 it is not necessary to use this option anymore unless you have very specific reasons. The basis set is considered during the grid construction and that is automatically extended if needed. 

## **2.11.5 Method Specific Grid Control** 

For some methods like TD-DFT, CP-SCF, or Hessian calculations, the grids are controlled in their respective input blocks or via specific keywords. 

### **Grid Options for TD-DFT and CIS** 

The grids used in CIS or TD-DFT can be changed in their respective blocks: 

%tddft # or %cis, they are equivalent # XC grids IntAccXC 3.467 GridXC 1 # COSX grids IntAccX 3.076 GridX 1 end 

### **Grid Options for CP-SCF** 

The CP-SCF grids are changed in the %method block: 

%method # XC grids Z_IntAccXC 3.467 Z_GridXC 1 # COSX grids Z_IntAccX 3.076 Z_GridX 1 Z_GridX_RHS 2 end 

### ℹ **Note** 

The Z_GridX_RHS is only used in MP2 and the number here has a different meaning. It refers to which of the COSX grids used in the SCF will be chosen, rather than an AngularGrid scheme. The default is to use the second COSX grid. 

### **Grid Options for Hessians** 

The XC grids used to compute the DFT terms in the Hessian are automatically chosen to be one unit higher than the SCF grids. Because of the second-derivative terms, we found that it is better to have a slightly higher XC grid here. The COSX grid can be changed freely: 

%freq HessGridX = 2,2,2,2 end 

These four numbers refer to the possible usages of COSX in the Hessian, as explained in Sec. _Vibrational Frequencies_ 

### **Grid Options for Non-local Functionals** 

The default non-local grid (for VV10 and alike) is defined by AngularGrid 2, and is not recommended to be changed. In any case, these can be altered by using: 

%method # non-local grids VdwAngularGrid 2 # same scheme as the SCF ones VdwIntAcc 5.0 # determines no. of radial points VdwGridPruning Adaptive # default VdwDistTCut 10 # cutoff distance between grid points, in angstroem end 

## **2.11.6 The DEFGRIDs** 

The DEFGRIDs represent the most recent gird scheme available in ORCA and have the big advantage of being significantly more accurate and robust than the old schemes while keeping the same number of grid points.[120] Based on throughout tests for energies, geometries, frequencies, excitation energies and properties, three new DEFGRID options were developed: !DEFGRID1, !DEFGRID2 and !DEFGRID3. These grid schemes will automatically fix all grids that are used in the calculations. DEFGRID1 behaves essentially like the pre ORCA 5.0 defaults, but is more robust. DEFGRID2 is the default in ORCA and is expected to yield sufficiently small errors for all kinds of applications. DEFGRID3 is a heavier, high-quality grid setup that is close to the limit if one considers an enormous grid as a reference. !REFGRID will create a very tight, basically converged, grid with drastically increased computational cost and was implemented as a reference option. 

### ℹ **Note** 

The IntAcc values for TD-DFT and the CP-SCF are 3.467 for the XC and 3.067 for the COSX instead of the default. These numbers can be smaller here and we exploit this to increase the overall speed. 

From Table 2.75 one can see, for instance, that the default SCF XC grid now is defined from AngularGrid 4 (with no extra final integration in the end). The default COSX uses a 1,2,3 grid scheme, with the third COSX grid being used to update the energy after the SCF converges and for the gradients. 

Table 2.75: Detailed grid settings for DEFGRID1, DEFGRID2, DEFGRID3, and REFGRID. 

|Setting|DEFGRID1|DEFGRID2|DEFGRID3|REFGRID|
|---|---|---|---|---|
|**SCF:**|||||
|GridPruning|Adaptive|Adaptive|Adaptive|Unpruned|
|HGridReduced|true|true|true|false|
|AngularGrid|3|4|6|7|
|IntAcc|-1|-1|-1|10|
|AngularGridX|1,1,2,3,1|1,2,3,4,2|2,3,4,4,3|7,7,7,7,7|
|IntAccX|-1,-1,-1,-1,<br>-1|-1,-1,-1,-1,<br>-1|-1,-1,-1,-1,<br>-1|10,10,10,10,<br>10|
|**Non-Local:**|||||
|VdWGridPruning|Adaptive|Adaptive|Adaptive|Unpruned|
|VdwAngularGrid|1|2|3|7|
|VdwIntAcc|-1|-1|-1|10|
|**TD-DFT & CIS:**|||||
|GridX|1|1|2|7|
|IntAccX|3.067|3.067|3.067|10|
|GridXC|1|1|3|7|
|IntAccXC|3.467|3.467|3.467|10|
|**CP-SCF:**|||||
|Z_GridX|1|1|2|7|
|Z GridXC|1|1|3|7|
|Z_GridX_RHS|2|2|2|3|
|Z_IntAccX|3.067|3.067|3.067|10|
|Z_IntAccXC|3.467|3.467|3.467|10|
|**Hessian:**|||||
|HessGridX|3,3,-1,3|2,2,-1,3|3,3,-1,3|3,3,3,3|

## **2.11.7 When to Change from the Default Grids?** 

In general, the errors from the default grids are rather small and reasonable for most applications. After benchmarking against the GMTKN55 test set with the default !DEFGRID2, we found an error of about 0 _._ 01 _±_ 0 _._ 03 kcal/mol from DFT (compared to a reference grid), and 0 _._ 05 _±_ 0 _._ 10 kcal/mol for the COSX (compared to the analytical integration). We also benchmarked geometries, excitation energies and frequencies, and all errors are systematically low. 

However, there might still be cases where an improved grid is needed: 

- If you need to be confident that your energy error is below 0.2 kcal/mol; 

- When dealing with anions with large negative charges ( _< −_ 3); 

- For very subtle intermolecular interactions; 

- When dealing with weird electronic structures; 

- With large conjugated systems - graphene-like structures and large polyaromatics. 

When needed, !DEFGRID3 is very large and conservative - it was built to cover almost all these cases. In contrast, !DEFGRID1 will yield grids of a size close to previous ORCA-version defaults, but still with increased accuracy. 

## **2.11.8 Keywords** 

Table 2.76: Simple input keywords for numerical integration grids. 

|Keyword|Description|
|---|---|
|DEFGRID1|Select the DEFGRID1 grid scheme|
|DEFGRID2|Select the DEFGRID2 grid scheme (default)|
|DEFGRID3|Select the DEFGRID3grid scheme|

Table 2.77: %method block input keywords for numerical integration grids. 

|Keyword|Option|Description|
|---|---|---|
|**XC grids (%method):**|||
|AngularGrid|0|Use the simple Gauss-Legendre angular grid|
||1|Use angular-grid scheme 1, Lebedev50|
||2|Use angular-grid scheme 2, Lebedev110|
||3|Use angular-grid scheme 3, Lebedev194|
||4|Use angular-grid scheme 4, Lebedev302|
||5|Use angular-grid scheme 5, Lebedev434|
||6|Use angular-grid scheme 6, Lebedev590|
||7|Use angular-grid scheme 7, Lebedev770|
|IntAcc|5.0|Controls the number of radial points|
|**COSX grids:**||i|
|AngularGridX|1,1,2,4,5|Define the COSX angular-grid schemes. First three are used in SCF,<br>fourth in MP2 gradient and fifth for MP2 2nd derivatives|
|IntAccX|3.56,-1,4.5|Define the COSX IntAcc values. With-1, the default value is used.|
|**General:**|||
|NThetaMax|0.4|Multiplier for_nr_ whenAngularGrid = 0|
|GridPruning|Adaptive|Use adaptive grid pruning (default)|
||OldPruning|Use the old grid pruning scheme|
||Unpruned|Deactivate grid pruning|
|HGridReduced|true/false|Reduce grids for H and He by one unit. Default =true(recom-<br>mended)|
|BFCut|1e-10|Basis-function cutoff. Adjusted according to convergence tolerances|
|WeightCut|1e-14|Grid-weight cutof|
|SpecialGridAtoms|i1, i2, i3,...,in|Define which atoms get special radial-grid settings. Maximum of 64<br>assignments allowed. For in = 0, no changes are made. For in ><br>0, the grid will be changed for all atoms with atomic number equal to<br>into IntAcc = an. For in < 0, only the specific n’th atom will<br>have itsIntAccvalue changed toan.|
|SpecialGridIntAcc|a1, a2, a3,...,an|Define the corresponding special IntAcc values|
|**CP-SCF:**|||
|Z_IntAccXC|3.467>|XC IntAcc for CP-SCF|
|Z_GridXC|1|XC angular grid for CP-SCF|
|Z_IntAccX|3.076|COSX IntAcc for CP-SCF|
|Z_GridX|1|COSX angular grid for CP-SCF|
|Z_GridX_RHS|2|<br>Select which SCF COSX grid is used on the RHS in MP2-related<br>cases|
|**Non-Local Methods:**|||
|VdwAngularGrid|2|Angular-grid scheme for non-local functionals|
|VdwIntAcc|5.0|Radial-grid accuracy for non-local functionals|
|VdwGridPruning|Adaptive|Adaptive pruning for the non-local grid (default)|
|VdwDistTCut|10|Cutoffdistance between non-localgridpoints in angstroem|

Table 2.78: %freq block input keywords for Hessian COSX grids. 

|Keyword|Option|Description|
|---|---|---|
|HessGridX|2,2,2,2|Define the COSXgrids used in the Hessian|

Table 2.79: %tddft and %cis block input keywords for numerical integration grids. 

|Keyword|Option|Description|
|---|---|---|
|IntAccXC|3.467|XC IntAcc for%tddftor%cis|
|GridXC|1|XC angular grid for%tddftor%cis|
|IntAccX|3.076|COSX IntAcc for%tddftor%cis|
|GridX|1|COSX angulargrid for%tddftor%cis|


