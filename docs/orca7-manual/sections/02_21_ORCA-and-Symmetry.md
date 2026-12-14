# **2.21 ORCA and Symmetry** 

For most of its life, ORCA did not take advantage of molecular symmetry. Starting from version 2.8 (released in September 2010), there has been at least limited use. On request (using the simple keyword UseSym for instance, see below), the program detects the point group, orients the molecule, cleans up the coordinates and produces symmetryadapted molecular orbitals. 

Only for geometry cleanup the full point group is taken into account. For all other purposes such as the construction of symmetry-adapted molecular orbitals and or to describe electronic states, only _D_ 2 _h_ and subgroups are currently supported. Here the use of symmetry helps to control the calculation and the interpretation of the results. 

## **2.21.1 Getting started** 

Utilization of symmetry is turned on by the simple keyword UseSymmetry (which may be abbreviated by UseSym), or if a %Symmetry (or %Sym) input block is present in the input. ORCA will then automatically determine the point group, reorient and center the molecule to align its symmetry elements with the coordinate system, and replace the input structure by a geometry that corresponds exactly to this point group and which minimizes the sum of square distances between the atoms of both structures. 

Any program that attempts to find the point group of an arbitrary atom cluster must be prepared to cope with some amount of numerical noise in the atom coordinates. ORCA by default allows each atom to deviate at most 10<sup>_−_4</sup> atomic units from the ideal position that is consistent with the point group being examined. The rationale behind this value is the rounding error that occurs when the user feeds Cartesian coordinates with five significant digits after the decimal point into the program which otherwise represent an exact (symmetry-adapted) geometry. A threshold that is about one order of magnitude higher than the numerical noise in the coordinates is usually very safe. 

If the maximum error in the Cartesian coordinates exceeds these 10<sup>_−_4</sup> atomic units, the symmetry module in ORCA will fail to recognize the expected point group. The user is strongly advised to always make sure that the detected point group meets their expectations. If the point group reported by the symmetry module appears to be too low, the user may try to increase the detection threshold to 10<sup>_−_3</sup> or 10<sup>_−_2</sup> Bohr radii using option SymThresh in the %Symmetry input block: 

%Sym SymThresh 0.01 End 

A great method to obtain a structure with perfect symmetry avoiding any expensive calculation is to use the simple keywords ! NoIter XYZFile with an appropriate threshold. The structure in the resulting file with the extension .xyz may then be used as input for the actual calculation. 

To give an illustrative example, coordinates for staggered ethane have been obtained by geometry optimization _without_ using symmetry. If symmetry is turned on, point group _Ci_ is recognized instead of the expected point group _D_ 3 _d_ due to the remaining numerical noise. To counter this, the detection threshold is increased to 10<sup>_−_2</sup> a. u. and a coordinate file with perfect symmetry is produced by the following input: 

! RHF def2-SVP NoIter XYZfile %sym SymThresh 1.0e-2 end *xyz 0 1 C -0.002822 -0.005082 -0.001782 C -0.723141 -1.252323 -0.511551 H 0.017157 0.029421 1.100049 H 1.042121 0.030085 -0.350586 H -0.495109 0.917401 -0.350838 H -0.743120 -1.286826 -1.613382 H -0.230855 -2.174806 -0.162495 H -1.768085 -1.287489 -0.162747 * 

If ORCA fails to find the expected point group even though a value of 10<sup>_−_2</sup> atomic units has been selected for SymThresh, the user is strongly advised to take a careful look at the structure by means of their favorite visualization tool before increasing this value any further. Look for any obvious distortions or even missing atoms. An especially tricky point may be the orientation of methyl groups or the conformation of floppy side chains. A small rotation about a single bond may be enough to push some atom positions above the limit. If the conformational deviations cannot be fixed using a molecular editor or modelling program, a possible alternative may be to pre-optimize the structure without symmetry using a less expensive method like PB86 and a small basis set like def2-SVP. Even several passes of pre-optimization and structure editing may be considered until all symmetry-equivalent side chains are locked in the same conformation so that ORCA finally detects the correct point group. 

It is not recommended to run calculations using a value of SymThresh which is much too high or much too small since this may result in some really strange behavior of the symmetry module. Consider for instance the following input file which contains a perfectly octahedral geometry of a sulfur hexafluoride molecule. Its coordinates may be easily created by hand by placing the sulfur atom into the origin and two fluorine atoms on each coordinate axis at equal distances _r_ from the origin ( _r_ = 1 _._ 56 Åor approximately 2 _._ 95 atomic units). Using a value for SymThresh as large as 0 _._ 1 Bohr radii works fine in this case, resulting in the correct point group O _h_ . 

_# Sulfur hexafluoride (SF6), point group Oh._ 

! BP86 def2-SVP %sym SymThresh 0.1 end * xyz 0 1 S 0.00 0.00 0.00 F 1.56 0.00 0.00 F -1.56 0.00 0.00 F 0.00 1.56 0.00 F 0.00 -1.56 0.00 F 0.00 0.00 1.56 F 0.00 0.00 -1.56 * 

However, if SymThresh is increased further to _t_ = 0 _._ 5 atomic units, the point group detection algorithm breaks down (strange warnings are printed as a consequence) and the reported point group decreases to C _i_ (in which the center of inversion is the only non-trivial symmetry element). This is because the center of inversion is easy to detect and this is done by one of the early checks. The breakdown of the point group recognition may be explained as follows. During the process of point group detection the symmetry module is of course unaware that the given input geometry is exact. Hence it will be treated as any other input structure. A value of _t_ = 0 _._ 5 Bohr radii for SymThresh means that the unknown exact atom position is located within a sphere of radius _t_ = 0 _._ 5 atomic units around the input atom position. The input distance _a_ = _~~√~~_ 2 _r_ between two adjacent fluorine atoms is approximately _a ≈_ 2 _._ 21 

Å _≈_ 4 _._ 17 a. u., so their unknown exact distance _d_ may vary in the following interval (see the diagram in Fig. 2.30): 

<!-- Start of picture text -->
d min =  a − 2 t  = 3 . 17 a . u . ≤ d ≤ d max =  a  + 2 t  = 5 . 17 a . u .<br><!-- End of picture text -->

Analogously, the unknown exact distance _d_<sup>_′_</sup> between two opposite fluorine atoms with the input distance _a_<sup>_′_</sup> = 2 _r_ = 5 _._ 90 a. u. is: 

<!-- Start of picture text -->
d ′ min =  a′ − 2 t  = 4 . 90 a . u . ≤ d′ ≤ d′ max =  a′  + 2 t  = 6 . 90 a . u .<br><!-- End of picture text -->

Since the possible intervals of _d_ and _d_<sup>_′_</sup> overlap (due to _d_ max _> d_<sup>_′_</sup> min<sup>),</sup><sup>_all_fifteen F–F distances are considered equal.</sup> Since there is no solid with six vertices and fifteen equal inter-vertex distances in three dimensions, the point group detection algorithm fails. 

Fig. 2.30: The relation between the value _t_ of SymThresh, the distance _a_ of some input atom pair, and the allowed interval [ _d_ min _, d_ max] for the distance _d_ between the exact atom positions. This interval has the width _d_ max _− d_ min = 4 _t_ . 

## **2.21.2 Geometry optimizations using symmetry** 

If a geometry optimization is performed with symmetry turned on, ORCA will first determine the point group of the starting structure and replace the geometry that is presumed to contain numerical noise with one that has perfect symmetry. Starting with ORCA 6, the optimizer will clean up the gradient at every step of the optimization if requested by setting option CleanUpGradient true in the %Symmetry input block. The gradient cleanup is done by projecting out all components that are not totally symmetric. This way the symmetry of the molecule cannot decrease during the optimization. 

By default, the point group is determined from scratch again after the geometry has been updated at every step of the optimization. This behaviour may be switched off by setting option SymRelaxOpt false in the %Symmetry input block. In this case the point group of the molecule is actually frozen during the entire optimization. 

The following table summarizes the behaviour of the optimizer depending on the options SymRelaxOpt and CleanUpGradient: 

|SymRelaxOpt|CleanUpGradient|Behaviour|
|---|---|---|
|true|true|Symmetry may increase but not decrease.|
|true|false|Symmetry may change freely.|
|false|true|Symmetry will be frozen.|
|false|false|Settingnot recommended.|

Setting both switches false would allow the point group to change during the optimization but at the same time, a change would be impossible to detect. Therefore this setting is strongly discouraged. 

## **2.21.3 Default alignment of the symmetry elements with the coordinate system** 

If ORCA determines the point group of a molecule and the user has not selected any special options, the following principles apply to the manner in which the symmetry elements of the full point group are aligned with the coordinate system: 

1. The center of mass of the molecule will be shifted into the origin by default.<sup>1</sup> If the point group leaves one _unique_ vertex invariant to all symmetry operations, the center of mass agrees with this vertex. This is the case for all point groups except _Cs_ , _Cn_ ( _n ≥_ 1), _Cnv_ ( _n ≥_ 2), and _C∞v_ . 

2. If the molecule exhibits a unique axis of symmetry with the highest number of positions, this axis will become the _z_ axis. This applies to all point groups except _C_ 1, _Ci_ , _Cs_ , _D_ 2, _D_ 2 _h_ , the cubic point groups, and _Kh_ . 

3. For point group _Cs_ , the mirror plane will become the _xy_ plane. 

4. For point groups _Cnv_ ( _n ≥_ 2), one of the vertical mirror planes will become the _xz_ plane. 

5. For point groups _Dn_ ( _n ≥_ 3), _Dnh_ ( _n ≥_ 3), and _Dnd_ ( _n ≥_ 2), one of the two-fold rotation axes perpendicular to the axis with the highest number of positions will become the _x_ axis. 

6. For point groups _D_ 2, _D_ 2 _h_ , _T_ , and _Th_ , the three mutually orthogonal _C_ 2 axes will become the coordinate axes. 

7. For point groups _Td_ , _O_ , and _Oh_ , the three mutually orthogonal four-fold rotation or rotation-reflection axes will become the coordinate axes. 

8. Finally, for point groups _I_ and _Ih_ , one of the five sets of three mutually orthogonal _C_ 2 axes will become the coordinate axes. The pair of _C_ 5 or _S_ 10 axes closest to the _z_ axis will be located in the _yz_ plane. 

9. In general the orientation of the molecule will be changed as little as possible to meet the criteria above. If the input geometry meets these criteria already, the molecule will not be moved or rotated at all. 

If the point group of the system is _Dnd_ with _n ≥_ 2 or _Td_ and the user has selected subgroup _C_ 2 _v_ using option PreferC2v, the following rules apply instead: 

- For point group _Dnd_ with _n ≥_ 2, one of the diagonal mirror planes will become the _xz_ plane. 

- For point group _Td_ , one of the diagonal mirror planes containing the _z_ axis will become the _xz_ plane, i. e. the molecule will be rotated by 45 degrees about the _z_ axis compared to the default orientation. 

Table 2.117 gives an overview over all point groups and the way in which the symmetry elements of the reduced point group (the largest common subgroup of _D_ 2 _h_ ) are aligned with the coordinate system. 

Table 2.117: Point groups and their corresponding subgroups suitable for electronic-structure calculations. 

|Full|Index|Unique|Consistent|Chosen|Alignment|
|---|---|---|---|---|---|
|point|_n_|cen-<br>ter<sup>Page 256, 2</sup>|with planar|subgroup|of the|
|group|||molecule<sup>Page 2</sup>|<sup>56, 3</sup>|subgroup<sup>Page 256, 4</sup>|
|_C_1||no|no|_C_1||
|_Ci_||_i_|no|_Ci_||
|_Cs_||no|yes|_Cs_||

continues on next page 

> 1 In the very special case that the Z matrix contains no atoms with mass, the geometric center will be used instead. 

Table 2.117 – continued from previous page 

|Full<br>point<br>group|Index<br>_n_|Unique<br>center<sup>2</sup>|Consistent<br>with planar<br>molecule<sup>3</sup>|Chosen<br>subgroup|Alignment<br>of the<br>subgroup<sup>4</sup>|
|---|---|---|---|---|---|
|_Cn_|odd|no|no|_C_1||
||even|no|no|_C_2|_z_axis|
|_Cnv_|odd|no|no|_Cs_|_xz_plane|
||even|no|for_n_= 2|_C_2_v_|_z_,_xz_,_yz_|
|_Cnh_|odd|yes|yes|_Cs_|_xy_plane|
||even|_i_|yes|_C_2_h_|_z_,_xy_|
|_Dn_|odd|yes|no|_C_2|_x_axis|
||even|yes|no|_D_2||
|_Dnh_|odd|yes|yes|_C_2_v_|_x_,_xy_,_xz_|
||even|_i_|yes|_D_2_h_||
|_Dnd_|odd|_i_|no|_C_2_h_|_x_,_yz_|
||even|yes|no|_D_2||
|||||_C_2_v_|_z_,_xz_,_yz_|
|_S_2_n_|odd|_i_|no|_Ci_||
||even|yes|no|_C_2|_z_axis|
|_T_||yes|no|_D_2||
|_Th_||_i_|no|_D_2_h_||
|_Td_||yes|no|_D_2||
|||||_C_2_v_|_z_,_xz_,_yz_|
|_O_||yes|no|_D_2||
|_Oh_||_i_|no|_D_2_h_||
|_I_||yes|no|_D_2||
|_Ih_||_i_|no|_D_2_h_||
|_C∞v_||no|no|_C_2_v_|_z_,_xz_,_yz_|
|_D∞h_||_i_|no|_D_2_h_||
|_Kh_||_i_|no|_D_2_h_||

## **2.21.4 Irreducible representations of** _D_ 2 _h_ **and its subgroups** 

Table 2.118, Table 2.119, and Table 2.120 contain lists of the irreducible representations (also called species) and the corresponding characters of the point groups supported for electronic structure calculations in ORCA, and the product tables of these irreducible representations. Where the data depends on the alignment of the symmetry elements with the coordinate system, Mulliken’s recommendations [211] are followed. This approach is in line with the recommendations by the IUPAC [212]. 

Table 2.118: Species and species product table of point group _C_ 2 _v_ . The species table for _C_ 2 _v_ corresponds to Table III in [211]. The directions of the two-fold axis and the mirror planes in each column are related to each other by cyclic permutations. 

|_C_2_v_|_E_|_C_2(_z_)<br>_C_2(_x_)|_σv_(_xz_)<br>_σv_(_xy_)|_σv_(_yz_)<br>_σv_(_xz_)||||||
|---|---|---|---|---|---|---|---|---|---|
|||_C_2(_y_)|_σv_(_yz_)|_σv_(_xy_)|_×_|_A_1|_A_2|_B_1|_B_2|
|_A_1|+1|+1|+1|+1|_A_1|_A_1|_A_2|_B_1|_B_2|
|_A_2|+1|+1|_−_1|_−_1|_A_2|_A_2|_A_1|_B_2|_B_1|
|_B_1|+1|_−_1|+1|_−_1|_B_1|_B_1|_B_2|_A_1|_A_2|
|_B_2|+1|_−_1|_−_1|+1|_B_2|_B_2|_B_1|_A_2|_A_1|

> 2 A center of inversion is denoted _i_ . “yes” indicates the existence of a _unique_ vertex that remains invariant to all symmetry operations of the point group. 

> 3 This column indicates whether the given point group may be the _full_ point group of a planar molecule. 

> 4 This column contains the elements (axes or planes) of the coordinate system that coincide with the symmetry elements of the reduced point group (the largest common subgroup of the full point group and _D_ 2 _h_ ) by _default_ . If the full point group contains a unique principle axis of symmetry (with the highest number of positions), this axis is presumed to coincide with the _z_ axis. 

Table 2.119: Species and species product table of point group _D_ 2. The species table for _D_ 2 has been obtained by dropping the center of inversion and the mirror planes from the species table for _D_ 2 _h_ (see Table 2.120). 

|_D_2|_E_|_C_2(_z_)|_C_2(_y_)|_C_2(_x_)|_×_|_A_|_B_1|_B_2|_B_3|
|---|---|---|---|---|---|---|---|---|---|
|_A_|+1|+1|+1|+1|_A_|_A_|_B_1|_B_2|_B_3|
|_B_1|+1|+1|_−_1|_−_1|_B_1|_B_1|_A_|_B_3|_B_2|
|_B_2|+1|_−_1|+1|_−_1|_B_2|_B_2|_B_3|_A_|_B_1|
|_B_3|+1|_−_1|_−_1|+1|_B_3|_B_3|_B_2|_B_1|_A_|

Table 2.120: Species and species product table of point group _D_ 2 _h_ . The species table for _D_ 2 _h_ corresponds to Table IV in [211]. 

|_D_2_h_|_E_|_C_2(_z_|)<br>_C_|2(_y_)|_C_2(_x_)|_i_|_σ_(_xy_)|_σ_(_xz_|)<br>_σ_|(_yz_)|
|---|---|---|---|---|---|---|---|---|---|---|
|_Ag_|+1|+1||+1|+1|+1|+1|+1||+1|
|_B_1_g_|+1|+1||_−_1|_−_1|+1|+1|_−_1||_−_1|
|_B_2_g_|+1|_−_1||+1|_−_1|+1|_−_1|+1||_−_1|
|_B_3_g_|+1|_−_1||_−_1|+1|+1|_−_1|_−_1||+1|
|_Au_|+1|+1||+1|+1|_−_1|_−_1|_−_1||_−_1|
|_B_1_u_|+1|+1||_−_1|_−_1|_−_1|_−_1|+1||+1|
|_B_2_u_|+1|_−_1||+1|_−_1|_−_1|+1|_−_1||+1|
|_B_3_u_|+1|_−_1||_−_1|+1|_−_1|+1|+1||_−_1|
||_×_|_Ag_|_B_1_g_|_B_2_g_|_B_3_g_|_Au_|_B_1_u_|_B_2_u_|_B_3_u_||
||_Ag_|_Ag_|_B_1_g_|_B_2_g_|_B_3_g_|_Au_|_B_1_u_|_B_2_u_|_B_3_u_||
||_B_1_g_|_B_1_g_|_Ag_|_B_3_g_|_B_2_g_|_B_1_u_|_Au_|_B_3_u_|_B_2_u_||
||_B_2_g_|_B_2_g_|_B_3_g_|_Ag_|_B_1_g_|_B_2_u_|_B_3_u_|_Au_|_B_1_u_||
||_B_3_g_|_B_3_g_|_B_2_g_|_B_1_g_|_Ag_|_B_3_u_|_B_2_u_|_B_1_u_|_Au_||
||_Au_|_Au_|_B_1_u_|_B_2_u_|_B_3_u_|_Ag_|_B_1_g_|_B_2_g_|_B_3_g_||
||_B_1_u_|_B_1_u_|_Au_|_B_3_u_|_B_2_u_|_B_1_g_|_Ag_|_B_3_g_|_B_2_u_||
||_B_2_u_|_B_2_u_|_B_3_u_|_Au_|_B_1_u_|_B_2_g_|_B_3_g_|_Ag_|_B_1_u_||
||_B_3_u_|_B_3_u_|_B_2_u_|_B_1_u_|_Au_|_B_3_g_|_B_2_g_|_B_1_g_|_Ag_||

## **2.21.5 ORCA and MOLPRO** 

Due to claims by some artificial intelligence that MOLPRO uses different conventions for the irreducible representations of the point groups _C_ 2 _v_ , _D_ 2, and _D_ 2 _h_ than ORCA, we draw a detailed comparison of the orbital irreps and demonstrate that the conventions used by both programs are exactly identical in all cases. 

### **Point group** _D_ 2 _h_ 

We use ethene as an example of a molecule with point group _D_ 2 _h_ . In the restricted Hartree-Fock calculation using the cc-pVDZ basis set shown in Table 2.121, the C=C bond is aligned with the _x_ axis and the H atoms are located in the _xy_ plane. It can be checked that a rotation of the molecule about the _x_ axis interchanges the axes 1 and 2 in the irreducible representations (because axis 3 corresponds to the _x_ axis), and a cyclic permutation of the coordinate axes of the molecule is consistent with a cyclic permutation of the axes 1, 2, and 3. 

Table 2.121: Ethene, C atoms on the _x_ axis, H atoms in the _xy_ plane. 

|||||Orbital|Occup.|Energy|Irrep.|
|---|---|---|---|---|---|---|---|
|||||0|2|_−_11_._237417|1-_Ag_|
|Atom|_x_/|/|_z_/|1|2|_−_11_._235810|1-_B_3_u_|
|||_y_||2|2|_−_1029644|2-_A_|
|C|+06695|00000|00000|||_._|_g_|
||_._|_._|_._|3|2|0788557|2_B_|
|C|06695|00000|00000|||_−._|-3_u_|
||_−._|_._|_._|4|2|_−_0638736|1-_B_|
|H|+12321|+09289|00000|||_._|2_u_|
||_._|_._|_._|5|2|_−_0580339|3_A_|
|H|12321|09289|00000|||_._|-_g_|
||+_._|_−._|_._|6|2|_−_0504036|1-_B_|
|H|_−_12321|+09289|00000|||_._|1_g_|
||_._|_._|_._|7|2|_−_0372710|1_B_|
|H|_−_12321|_−_09289|00000|||_._|-1_u_|
||_._|_._|_._|8|0|0_._166860|1-_B_2_g_|
|||||24|0|1_._130432|1-_B_3_g_|
|||||28|0|1_._291218|1-_Au_|

### **Point group** _D_ 2 

We twist the H–C=C–H dihedral angle of the ethene molecule by 5 degrees to reduce the point group to _D_ 2. The results of the RHF/cc-pVDZ calculation are shown in Table 2.122. As in the previous example, a rotation of the molecule about the _x_ axis interchanges the axes 1 and 2 in the irreducible representations and a cyclic permutation of the coordinate axes of the molecule is consistent with a cyclic permutation of the axes 1, 2, and 3. 

Table 2.122: Twisted ethene, C atoms on the _x_ axis, H atoms near the _xy_ plane. 

|||||Orbital|Occup.|Energy|Irrep.|
|---|---|---|---|---|---|---|---|
|Atom|_x_/|/|_z_/|0|2|_−_11_._237424|1-_A_|
|||_y_||1|2|_−_11235818|1-_B_|
|C|06695|00000|00000|||_._|3|
||+_._|_._|_._|2|2|_−_1029652|2-_A_|
|C|_−_06695|00000|00000|||_._||
||_._|_._|_._|3|2|_−_0788570|2_B_|
|H|+12321|+09280|+00405|||_._|-3|
||_._|_._|_._|4|2|_−_0638600|1_B_|
|H|+12321|_−_09280|_−_00405|||_._|-2|
||_._|_._|_._|5|2|0580350|3_A_|
|H|12321|09280|00405|||_−._|-|
||_−._|+_._|_−._|6|2|0504549|1_B_|
|H|_−_1_._2321|_−_0_._9280|+0_._0405|7|2|_−._<br>_−_0_._372071|-1<br>2-_B_1|
|||||8|0|0_._166293|2-_B_2|

### **Point group** _C_ 2 _v_ 

Formaldehyde is used as an example for point group _C_ 2 _v_ . The C=O bond is aligned with the _z_ axis and the molecular plane coincides with the _z_ axis. The results of the RHF/cc-pVDZ calculation are shown in Table 2.123. A rotation about the _z_ axis interchanges the irreducible representations _B_ 1 and _B_ 2 and a cyclic permutation of the coordinate axes of the molecule has no effect. 

Table 2.123: Formaldehyde, C=O bond on the _z_ axis, molecular plane in the _xz_ plane. 

|||||Orbital|Occup.|Energy|Irrep.|
|---|---|---|---|---|---|---|---|
|||||0|2|_−_20_._576275|1-_A_1|
|||||1|2|_−_11_._346907|2-_A_1|
|Atom|_x_/|_y_/|_z_/|2|2|_−_1_._404234|3-_A_1|
|C|0_._0000|0_._0000|_−_0_._6027|3|2|_−_0_._863150|4-_A_1|
|O|0_._0000|0_._0000|+0_._6023|4|2|_−_0_._686742|1-_B_1|
|H|+0_._9432|0_._0000|_−_1_._1897|5|2|_−_0_._646114|5-_A_1|
|H|_−_0_._9432|0_._0000|_−_1_._1897|6|2|_−_0_._529657|1-_B_2|
|||||7|2|_−_0_._434972|2-_B_1|
|||||8|0|0_._135844|2-_B_2|
|||||19|0|1_._155023|1-_A_2|

## **2.21.6 Options available in the %Symmetry input block** 

Table 2.124 contains a list of the options available in the %Symmetry (or %Sym) input block. Options SymThresh and SymRelax can also be accessed in the %Method input block for backward compatibility. This use is deprecated and not recommended in new input files, however. 

Table 2.124: List of options in the %Symmetry (%Sym) input block 

|Option|Type|Default|Description|
|---|---|---|---|
|UseSymmetry|Boolean|True|By setting this option to False, symmetry may be switched<br>off even though the%Symmetryblock is present in the input<br>file.|
|UseSym|Boolean|True<br>|Same asUseSymmetry.|
|SymThresh|Real|10<sup>_−_4</sup>|Two vertices with a distance shorter than this threshold (in<br>atomic units) are considered identical during point group<br>recognition.|
|PreferC2v|Boolean|False|Indicates whether to prefer subgroup _C_2_v_ over _D_2 for<br>electronic-structure calculations where both choices are ap-<br>propriate (point groups_Dnd_ with odd_n_and_Td_).|
|PointGroup|String|Empty string|If the user specifies a point group using this option, point<br>group recognition will be skipped and the user must make<br>sure that the molecule is oriented in the coordinate system in<br>agreement with the conventions in _Default alignment of the_<br>_symmetry elements with the coordinate system_. Note that the|
||||point group label must be enclosed in double quotes. Other-<br>wise ORCA will complain about an invalid assignment.|
|SymRelaxSCF|Boolean|False|Indicates whether orbital occupation numbers of each irre-<br>ducible representation are allowed to change during SCF.|
|SymRelaxOpt|Boolean|True|Indicates whether the point group will be determined from<br>scratch in every step of a geometry optimization. A value<br>of Truewill allow the point group to change in an arbitrary<br>manner. Otherwise the initial point group will be imposed at<br>every step no matter how far the distances between the current<br>and the ideal structure exceedSymThresh.|
|CleanUpCoords|Boolean|True|Determines whether the molecular geometry will be cleaned<br>up using the automatically detected or user-specified point<br>group. Even ifCleanUpCoordsisFalse, symmetrized co-<br>ordinates will still be computed temporarily and a warning<br>will be printed if the largest deviation from the original ge-<br>ometry exceedsSymThresh.|
|CleanUpGeom|Boolean|True|Same asCleanUpCoords.|
|CleanUpGrad|Boolean|True|Indicates whether the full point group of the molecule shall be<br>used to remove all non-totally symmetric components from<br>the gradient. This ensures that the point group will not de-<br>crease throughout the optimization.|
|CleanUpGradient|Boolean|True|Same asCleanUpGrad.|
|Print|Integer|1|Determines the output size for symmetry handling in general<br>and point group detection in particular; 0 – No output dur-<br>ing point group detection; 1 – Normal output; 2 – Detailed<br>information; 3 – Debug print.|
|PrtSALC|Integer|0|<br>Specifies the output size for the construction of symmetry-<br>adapted linear combinations (SALCs) of atomic orbitals; 0 –<br>No output for symmetry-adapted orbitals; 1 – Normal output;<br>2 – Detailed information (e. g. the SALCs themselves); 3 –<br>Debug print.|


