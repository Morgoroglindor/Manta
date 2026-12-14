# **5.37 Extended Transition State with Natural Orbitals for Chemical Valence (ETS-NOCV/EDA-NOCV)** 

### ℹ **Note** 

The EDA-NOCV implementation introduced in ORCA 5.0 [862] performs the required fragment calculations automatically. The earlier workflow requiring separate fragment single-point calculations is deprecated. 

In ORCA chemical bonds can be analyzed using the EDA-NOCV framework [862]. This framework combines the Extended Transition State (ETS) energy decomposition method with the Natural Orbitals for Chemical Valence (NOCV) to analyze the electron density rearrangement taking place upon bond formation [863]. The ETS method decomposes the energy associated with bond formation into four components: 

<!-- Start of picture text -->
∆ E int = ∆ E elstat + ∆ E Pauli + ∆ E orb + ∆ E disp (5.213)<br><!-- End of picture text -->

The interaction energy is defined relative to separately calculated molecular fragments at the geometries they adopt in the adduct. In the EDA construction, their frozen densities are brought together to form a promolecule, before electronic relaxation to the final adduct density. The electrostatic term describes the classical interaction between the frozen fragment charge distributions. The Pauli contribution accounts for the energy change associated with enforcing antisymmetry and the accompanying exchange-correlation contribution. 

<!-- Start of picture text -->
∆ EP auli = ∆ E ˜ P auli  + ∆ EXC 0 (5.214)<br><!-- End of picture text -->

It is important to highlight that the value reported in the EDA/ETS decomposition as Pauli Energy corresponds to _E_<sup>˜</sup> _P auli_ . 

The third term of the ETS decomposition corresponds to the energy associated with the interaction between the occupied and unoccupied orbitals of one molecular fragment and the other. Thus, it is associated with the change in electron density during bond formation. More specific correspond to the relaxation of the promolecule electron density into the final molecule electron density. 

Finally, the last term represents a “dispersion” contribution to the interaction and it is present when semiclassical correction schemes (e.g., Grimme’s D4 correction) or when Non-Local (e.g., NL and SCNL) correction are used. These corrections are available for local, hybrid and double-hybrid functionals, for further details refer to Sec. _Dispersion Corrections_ . 

A complementary framework to study in more detail the dispersion contribution is the Atomic Decomposition of London Dispersion Energy [864]( _ADLD_ ). The user can set this dispersion decomposition for _DFT-D_ corrections for both the fragments and the adducts. Then it can examine the atom-resolved changes in the dispersion contribution. 

The EDA-NOCV method decomposes this term into contributions associated with pairs of orbitals. These orbitals are obtained by diagonalizing the difference density matrix between the molecule and the “supermolecule” resulting from the non-interacting molecular fragments. 

<!-- Start of picture text -->
N /2<br>∆ Eorb = � ∆ Ek orb (5.215)<br>k =1<br><!-- End of picture text -->

## **5.37.1 Running an EDA-NOCV Analysis** 

ℹ **Note** 

The current implementation of the EDA-NOCV method supports mean-field methods for both open-shell and closed-shell calculations. 

To perform an EDA-NOCV analysis, three key components must be specified: 

1. **The type of calculation** : this defines the overall computational framework and determines whether the analysis will be conducted using restricted or unrestricted mean-field methods. 

2. **The method used for each fragment** : this includes the choice of basis sets and exchange-correlation functionals or other theoretical methods applied to each fragment individually. Typically, each fragment should be treated at the same level of theory as the adduct. 

3. **The atoms that correspond to each fragment** : this requires defining which atoms belong to each fragment in the molecular system, allowing ORCA to partition the molecule accordingly. 

The EDA-NOCV analysis is performed using the !EDA simple input keyword. In the following example, we have the input file for an EDA-NOCV analysis of the bond between the two carbon atoms in an ethane molecule. The new implementation allows the study of this system by considering two methyl groups as molecular fragments, with opposite spins for the unpaired electrons. 

_# # Example of an EDA-NOCV calculation for the CH3-CH3 system with triplet fragments #_ !BP86 TZVP EDA # EDA keyword %eda # EDA block Frag1 "BP86 TZVP" # Method for fragment 1 Frag2 "BP86 TZVP" # Method for fragment 2 Frag1_C 0 # Charge of fragment 1 Frag1_M 2 # Multiplicity of fragment 1 Frag1_FS True # Flip spin option for fragment 1 Frag2_C 0 # Charge of fragment 2 Frag2_M 2 # Multiplicity of fragment 2 Orbital_Approx 1 # Method used for calculating the Orbital Energy end *xyz 0 1 C 0.019664 -0.034069 0.009101 H 0.039672 -0.069395 1.109620 H 1.063205 -0.065727 -0.341092 H -0.474230 -0.953693 -0.341621 C -0.703210 1.217999 -0.497874 H -0.723753 1.252869 -1.598316 H -1.746567 1.250049 -0.147169 H -0.208833 2.137544 -0.147653 * %Frag # Fragment assignment using %frag block 

Definition 1 {0:3} end 2 {4:7} end end end 

All the parameters associated with the EDA-NOCV calculation can be specified within the %eda block. The method used for each fragment can be specified in two ways: by using keywords or by passing a file. The first method is done by using the Frag1 and Frag2 keywords for fragments 1 and 2, respectively. In quotes, you must specify the level of theory and basis set used for each fragment, as well as any other keyword options. It is standard to use the same level of theory for each fragment and for the molecule, but it is also possible to specify different ones. 

### � **Caution** 

The basis set used for each molecular fragment and the complete molecule must be consistent. Each molecular fragment may use a different basis set, but this must also be specified for the corresponding atoms/fragments in the molecule calculation using the %basis block. For example: 

!B3LYP EDA %basis FragBasis 1 "TZVP" FragBasis 2 "def2-SVP" end %eda Frag1 "B3LYP TZVP" Frag2 "B3LYP def2-SVP" end . . . 

If additional parameters are required for the calculations of the fragments it is possible to pass them in a separate file by using the keywords Frag1_MethodFile and Frag2_MethodFile. 

%eda Frag1_MethodFile "Method.txt" Frag2_MethodFile "Method.txt" end 

This option should be used especially when a method cannot be specified by using only keywords, but a method block must be used. For example, to specify unsupported solvents in implicit solvation methods, such as C-PCM. In this case, the method file would look like: 

BP86 TZVP %cpcm # CPCM block Epsilon 80 # Dielectric constant refrac 1.0 # Refractive index end 

ℹ **Note** 

The “!” symbol is not required when specifying methods for each fragment. Neither when using the Frag1 and Frag2 keywords in the %eda block nor in the method file when using Frag1_MethodFile and Frag2_MethodFile. 

### � **Caution** 

The fragment calculations do not automatically inherit most of the settings specified for the adduct. When using Frag1_MethodFile and Frag2_MethodFile, the electronic-structure method, basis set, numerical grid, SCF convergence settings, dispersion correction, implicit-solvation model, and any other method-specific options required for the fragments must be specified explicitly in the corresponding method files. 

Only the parallelization and memory settings (%pal and %maxcore) are automatically propagated to the fragment calculations and should not be included in the fragment method files. 

For a physically meaningful EDA-NOCV decomposition, the settings used for the fragments should be consistent with those used for the adduct, unless a different fragment reference is intentionally required. 

The current implementation allows for charged and open-shell fragments. To specify the charge of each fragment, the keywords Frag1_C and Frag2_C must be used. Similarly, the keywords Frag1_M and Frag2_M can be used to specify the multiplicity of each fragment. By default, each fragment is considered to be neutral and closed-shell unless specified otherwise. The total charge of the fragments must add up to the charge of the molecule. 

The new implementation also allows for specifying the spin of the unpaired electrons in one of the fragments. For example, in studying the CH3-CH3 system, the previous ORCA implementation only allowed the use of charged closed-shell fragments, CH<sup>+1</sup> 3 and CH<sup>_−_</sup> 3<sup>1.Now, it is possible to consider neutral open-shell methyl groups as molec-</sup> ular fragments. By default, the unpaired electrons in an open-shell system are considered spin-up electrons in ORCA, but this can be changed by using the keywords Frag1_FS and Frag2_FS. This adjustment allows for a reduction in Pauli repulsion between the two methyl fragments. The molecular fragments can be specified using the %Frag block or by indicating, next to each atom, to which molecular fragment they belong. This is done by placing the number 1 for the first fragment and the number 2 for the second fragment in parentheses next to each atom. 

_# # Example of an EDA-NOCV calculation for Li-NH3 bonding #_ !BP86 TZVP EDA %eda Frag1 "BP86 TZVP" Frag2 "BP86 TZVP" Frag1_M 1 Frag1_C 1 end *xyz 1 1 Li(1) -0.212072 1.951867 0.003088 N (2) -0.424027 -0.022414 -0.010889 H (2) -0.914047 -0.381589 -0.841562 H (2) -0.958117 -0.388240 0.789150 H (2) 0.468043 -0.535155 0.011083 * 

It is important to note that when using the %Frag block, the indices of the atoms start from 0. For example, in the previous input for Li<sup>+</sup> -NH3 the fragments can alternatively be specified as: 

%frag # Fragment assignment using frag block Definition 1 {0} end 2 {1:4} end end end 

### ℹ **Note** 

An additional keyword, Orbital_Approx, controls how the Orbital term is calculated in the EDA-NOCV analysis. 

- **Original work:** 

In the original EDA-NOCV paper [863], the Orbital term was computed using the **mid-point rule** , to calculate the difference between adduct and promolecule energies. 

- **Current ORCA implementation:** 

ORCA extends this by providing higher-order numerical approximations, including **Simpson’s rule** and **Boole’s rule** . 

- **Default behavior:** 

By default, **Simpson’s rule** is used, as it offers an excellent balance between precision and computational efficiency for most cases. 

- **Special cases:** 

In situations where the electron densities of the promolecule and the molecule diverge strongly, **Boole’s rule** may be preferable. However, this requires the calculation of additional Fock operators, making it more computationally demanding (each extra Fock operator costs roughly as much as one SCF iteration). 

- **Available options for Orbital_Approx:** 

   - 0: Mid-point rule (rarely used) 

   - 1: Simpson’s rule ( **default** , recommended for most applications) 

   - 2: Boole’s rule (more accurate for problematic cases, but more expensive) 

## **5.37.2 EDA-NOCV Output File** 

The EDA-NOCV output is divided into two sections. The first section corresponds to the ETS Energy Decomposition Analysis. In this section, each energy term of the ETS decomposition method is printed in Hartree and kcal/mol units. Additionally, if dispersion corrections are used in the calculation, the difference between the dispersion correction for the molecule and that for the molecular fragments is printed. Here is the EDA-NOCV results for the Li<sup>+</sup> -NH3 input shown in the previous section: 

|-------------------------------<br>Energy <br>-------------------------------|--------------------<br> Decomposition Analy<br>--------------------|-----------------------------<br>sis<br>-----------------------------|
|---|---|---|
|Energy Term<br>-------------------------------|Hartree<br>--------------------|Kcal/mol<br>-----------------------------|
|Bond Energy|-0.0606951779|-38.09|
|Orbital Energy|-0.0181138301|-11.37|
|Electrostatic Energy|-0.0698943902|-43.86|
|Pauli Energy|0.0311314946|19.54|
|Delta E^0(XC)|-0.0038170134|-2.40|
|Delta Dispersion|0.0000000000|0.00|

The second part corresponds to the orbital energy decomposition in terms of the NOCVs. In this section, the positive and negative eigenvalues associated with each NOCV pair are printed. The orbital energy contribution for each NOCV pair is given in kcal/mol. Additionally, each contribution is further divided into kinetic and potential energy components. The sum of all orbital contributions must match the total shown in the Energy Decomposition section. 

-------------------------------------------------------------------------------NOCV analysis -------------------------------------------------------------------------------negative eigen. positive eigen. DE_k DT_k DV_k (e) (e) (Kcal/mol) (Kcal/mol) (Kcal/mol) --------------------------------------------------------------------------------0.1972432025 0.1972432025 -7.50 -104.45 96.96 

|||||(continued from previous page)|
|---|---|---|---|---|
|-0.0804518243|0.0804518243|-1.84|37.57|-39.41|
|-0.0804301830|0.0804301830|-1.84|37.56|-39.40|
|-0.0193872139|0.0193872139|-0.16|7.73|-7.89|
|-0.0062264967|0.0062264967|-0.03|-14.21|14.19|
|-0.0006108673|0.0006108673|-0.00|1.68|-1.68|
||Sum_k:|-11.37|-34.13|22.76|

In the case that an open-shell system, or molecular fragment is used, the NOCV section is divided into two parts. One for the spin-up (Alpha) and other for the spin down (Beta) NOCV pairs. The Energy Decomposition section remains the same. Here is the EDA-NOCV results for the CH3 _·_ and CH3 _·_ input shown in the previous section: 

|-------------------------------<br>Energy <br>-------------------------------|--------------------<br> Decomposition Analy<br>--------------------|-----------------------------<br>sis<br>-----------------------------|
|---|---|---|
|Energy Term<br>-------------------------------|Hartree<br>--------------------|Kcal/mol<br>-----------------------------|
|Bond Energy|-0.1776418532|-111.47|
|Orbital Energy|-0.2616245160|-164.17|
|Electrostatic Energy|-0.2105241711|-132.11|
|Pauli Energy|0.4120105303|258.54|
|Delta E^0(XC)|-0.1174259863|-73.69|
|Delta Dispersion|0.0000000000|0.00|

|-------------------<br>-------------------<br>|------------------<br>NOCV ana<br>------------------<br>|------------<br>lysis<br>Alpha<br>------------<br>|-------------<br><br>-------------<br>|------------------<br>------------------<br>|
|---|---|---|---|---|
|negative eigen.|positive eigen.|DE_k|DT_k|DV_k|
|(e)<br>-------------------|(e)<br><br>------------------|(Kcal/mol)<br>------------|(Kcal/mol)<br>-------------|(Kcal/mol)<br>------------------|
|-0.4750327845|0.4750327845|-75.83|-124.63|48.80|
|-0.0599933854|0.0599933854|-1.69|8.51|-10.19|
|-0.0599917403|0.0599917403|-1.69|8.51|-10.20|
|-0.0510118074|0.0510118074|-0.85|-32.69|31.84|
|-0.0510053349|0.0510053349|-0.85|-32.68|31.83|
|-0.0412188369|0.0412188369|-0.92|9.08|-10.00|
|-0.0252608236|0.0252608236|-0.28|-19.31|19.04|
|-0.0006887548|0.0006887548|-0.00|-6.18|6.18|
|-0.0003325354|0.0003325354|0.00|4.22|-4.21|
||Sum_k Alpha:|-82.09|-185.17|103.09|
|-------------------<br>-------------------|------------------<br>NOCV ana<br>------------------|------------<br>lysis<br>Beta<br>------------|-------------<br>-------------|------------------<br>------------------|
|negative eigen.|positive eigen.|DE_k|DT_k|DV_k|
|(e)<br>-------------------|(e)<br><br>------------------|(Kcal/mol)<br>------------|(Kcal/mol)<br>-------------|(Kcal/mol)<br>------------------|
|-0.4750299362|0.4750299362|-75.83|-124.66|48.84|
|-0.0599969082|0.0599969082|-1.69|8.47|-10.16|
|-0.0599919936|0.0599919936|-1.69|8.50|-10.18|
|-0.0510107218|0.0510107218|-0.85|-32.65|31.80|
|-0.0510066746|0.0510066746|-0.85|-32.66|31.82|
|-0.0412230078|0.0412230078|-0.92|9.10|-10.01|
|-0.0252605237|0.0252605237|-0.28|-19.31|19.04|
|-0.0006887767|0.0006887767|-0.00|-6.19|6.18|
|-0.0003325489|0.0003325489|0.00|4.21|-4.21|
||Sum_k<br>Beta:|-82.09|-185.20|103.11|

Additionally, the NOCV orbitals are saved in a file named BaseName.NOCV.gbw. These orbitals can be visualized 

with standard visualization programs such as Molden or Avogadro. 

## **5.37.3 Visualization of Deformation Density Contributions Using orca_plot** 

The deformation density can be expressed as a set of contributions associated with the paired NOCVs: 

<!-- Start of picture text -->
n /2 n /2<br>∆ ρ ( r ) = � vk � −ψ− 2 k +  ψ k 2 � = � ∆ ρk ( r ) (5.216)<br>k =1 k =1<br><!-- End of picture text -->

The new ORCA implementation allows for the visualization of these deformation density contributions. These densities are saved in the density container generated during the EDA-NOCV analysis. It is possible to visualize these densities by converting them into a readable format for standard visualization programs using orca_plot. To do this, the following command needs to be used: 

orca_plot GbwFilename -i 

This will show a set of different options to generate the corresponding files. 

1 - Enter type of plot 

- 2 - Enter no of orbital to plot 

- 3 - Enter operator of orbital (0=alpha,1=beta) 

- 4 - Enter number of grid intervals 

- 5 - Enter grid boundaries 6 - Select output file format 7 - Plot CIS/TD-DFT difference densities 8 - Plot CIS/TD-DFT transition densities 9 - Set AO(=1) vs MO(=0) to plot 

- 10 - List all available densities 11 - Perform Density Algebraic Operations 

12 - Generate the plot 13 - exit this program 

Option 10 lists all the densities saved during the EDA-NOCV calculation. The densities corresponding to the NOCV pairs are denoted by BaseName.NOCV0_0.tmp, where “BaseName” is the name of the input file, and the number before the .tmp extension corresponds to the contribution to the deformation density. The first five density contributions are saved, so this number ranges from 0 to 4. In the case of an open-shell calculation, the first five spin-up and spin-down contributions are saved. They are labeled .NOCV0 for spin-up and .NOCV1 for spin-down contributions. It is possible to specify additional density contributions to be saved with the NOCVPrint keyword, by default it is set to 5. 

Index: Name of Density -----------------------------------------------------------------------0: BaseName.scfp 1: BaseName.scfr 2: BaseName.P0.tmp 3: BaseName.P1.tmp 4: BaseName.NOCV0_0.tmp 5: BaseName.NOCV0_1.tmp 6: BaseName.NOCV0_2.tmp 7: BaseName.NOCV0_3.tmp 8: BaseName.NOCV0_4.tmp 9: BaseName.NOCV1_0.tmp 10: BaseName.NOCV1_1.tmp 11: BaseName.NOCV1_2.tmp 12: BaseName.NOCV1_3.tmp 13: BaseName.NOCV1_4.tmp 

To generate the plot, first select option 1 - Enter type of plot from the main menu. Then a secondary menu will be open: 

1 - molecular orbitals 2 - (scf) electron density ...... (scfp ) => AVAILABLE 3 - (scf) spin density ...... (scfr ) => AVAILABLE 4 - natural orbitals . . 

Here, we select the second option 2 - (scf) electron density. Then it will ask if BaseName.scfp is the density we want to use or not. This corresponds to the total density so we must say no. Then, it will require the name of the density we decided to use. Here, we put the name of the NOCV contribution that we are interested that was listed when we select option 10 - List all available densities in the main menu. 

It is also possible to select the format of the file we are going to generate by using 6 - Select output file format in the main menu as well as the grid used in option 4 - Enter number of grid intervals. Finally, the plot file is generated by using option 12 - Generate the plot. Fig. 5.68 shows the deformation density contributions of the first four NOCVs. 

� **Caution** 

Do not confuse BaseName.gbw with BaseName.NOCV.gbw when wanting to plot the deformation densities. The former contains the deformation density associated to the NOCVs while the later contains the NOCVs orbitals. 

Fig. 5.68: Deformation density associated to the first four NOCVs for the Li<sup>+</sup> -NH3 

## **5.37.4 Dealing With Fragments With Ground-State Degeneracy** 

In systems where the electronic configuration for the fragments ground state is degenerate one might be required to take additional precautions to obtain accurate results for the EDA-NOCV decomposition. When dealing with degenerate fragments, the partially occupied molecular orbitals of the promolecule and molecule might not have the same orientation. This is reflected by obtaining integer values for the eigenvalues of the NOCV decomposition and having a higher orbital energy. This is caused by having an inappropiate orbital occupation when creating the promolecule molecular orbitals from the fragments molecular orbitals due to the degeneracy of the ground state electron configuration of the fragments. 

One example of this is the C-O system when considering the C and O fragments in their triplet ground state. In this case, the C atom has an electron configuration 2 _s_<sup>2</sup> 2 _p_<sup>2</sup> while the O atom has a configuration 2 _s_<sup>2</sup> 2 _p_<sup>4</sup> . The 2p orbitals in both fragments are degenerate. When they come together to make a bond, the molecular fragments are combined as shown in Fig. 5.69. Thus, the orbitals containing unpaired electrons in one fragment should be consistent with the ones of the other fragment. This is done by ensuring that the partially occupied orbitals in both fragments are in the same orientation. 

Fig. 5.69: Molecular orbitals of CO molecule 

So in case of C-O system, we must ensure that the two unpaired electrons of C atom are in the corresponding 2 _p_<sup>1</sup> _y_ and 2 _p_<sup>1</sup> _z_<sup>orbitals such as they can combine with the two corresponding unpaired electrons of the 2</sup><sup>_p_1</sup> _y_<sup>and 2</sup><sup>_p_</sup> _z_<sup>1orbitals</sup> of the O atom. In this case, it would correspond to exchange the first partially occupied 2 _p_<sup>1</sup> _x_<sup>withtheunoccupied</sup> orbital 2 _p_<sup>0</sup> _z_<sup>of the C atoms.In order to do this we need to first run a single-point calculation for the fragment that</sup> needs to be modified. Then, we can use the orbitals of that calculation as input for the C fragment calculation within the EDA-NOCV analysis by specifying the Moread keyword in the method file for the corresponding fragment and then passing the .gbw file by using the %moinp word. Then we need to specify the molecular orbitals of the fragment we want to exchange. This can be done by using the Rotate feature in the %scf block. 

%scf Rotate { MO1, MO2, Angle } { MO1, MO2, Angle, Operator1, Operator2 } { MO1, MO2} # Shortcut to swap MO1 and MO2. Angle=90 degrees. end end 

Where MO1 and MO2 refer to the indices of the molecular orbitals we want to exchange. For more detail see Section _Changing the Order of Initial Guess MOs and Breaking the Initial Guess Symmetry_ . 

ℹ **Note** 

The indices for molecular orbitals starts at zero. 

The next input corresponds to the calculation of the C-O system from fragment in their triplet ground state. The keyword Frag1_FS is used to flip the spin of the unpaired electrons of the C atom. 

!BP86 TZVPP EDA %eda Frag1_MethodFile "Frag1.method" Frag2 "BP86 TZVPP" Frag1_M 3 Frag1_FS True Frag2_M 3 end *xyz 0 1 C(1) 0.00000000000000 0.00000000000000 0.0 O(2) 0.00000000000000 0.00000000000000 1.136 * 

In order to have the right occupancies, it is needed to exchange the molecular orbitals of the C fragment. The next input corresponds to the method file for the C fragment. By using the keywords MoRead in the simple input line and %moinp the .gbw file is passed that contains the molecular orbitals of a previous single point calculation for the C atom. In the Rotate subsection, the 2 _p_<sup>1</sup> _x_<sup>and 2</sup><sup>_p_0</sup> _z_<sup>orbitals are exchanged, which corresponds to the indices 2 and 4</sup> (indices are example-specific). So that the _p_ orbital of carbon goes from 2 _p_<sup>1</sup> _x_<sup>2</sup><sup>_p_1</sup> _y_<sup>2</sup><sup>_p_</sup> _z_<sup>0to 2</sup><sup>_p_0</sup> _x_<sup>2</sup><sup>_p_1</sup> _y_<sup>2</sup><sup>_p_</sup> _z_<sup>1that is aligned</sup> with the one of oxygen 2 _p_<sup>2</sup> _x_ 2 _p_<sup>1</sup> _y_<sup>2</sup><sup>_p_</sup> _z_<sup>1.</sup> 

BP86 TZVPP MoRead %moinp "Carbon.gbw" %scf Rotate {2,4} end end 

This ensures consistency between the promolecule and molecule orbitals and minimizes the orbital energy. 

## **5.37.5 EDA-NOCV and Double-Hybrid Functionals** 

Double-hybrid functionals can be used in EDA-NOCV calculations. They add an MP2 correlation contribution to the DFT energy. The EDA output therefore includes an MP2 correlation term corresponding to the difference between the MP2 correlation energies of the adduct and its fragment references. For example, the energy decomposition may contain: 

MP2 correlation ... ... 

For the adduct and both fragments, specify whether the MP2 density is Relaxed or Unrelaxed using the %mp2 block. For example, the adduct input may contain: 

! B2PLYP def2-TZVP def2-TZVP/C EDA %mp2 Density Relaxed end 

The fragment method specifications must independently include the corresponding MP2-density settings; these are not automatically inherited from the adduct. 

The NOCV decomposition itself is constructed from the DFT-level density. In addition, the MP2-related contribution to the deformation density can be obtained as _DPmp_ 2 contribution_ = ∆ _Pmp_ 2 level −_ ∆ _PDF T_  level_ . For restricted calculations this is saved as BaseName.DP0.mp2. For unrestricted calculations, BaseName.DP0.mp2 and BaseName.DP1.mp2 contain the alpha and beta contributions, respectively. 

For double-hybrid calculations with BSSE False, the fragment atoms must be ordered consecutively to ensure correct mapping of MP2-related densities. See _Basis-Set Superposition Error Correction_ for details. 

## **5.37.6 EDA-NOCV with Implicit Solvation** 

The EDA-NOCV implementation can be combined with implicit solvation models such as C-PCM and SMD ( _The Conductor-like Polarizable Continuum Model (C-PCM)_ ). When implicit solvation is used, the corresponding solvent model should normally be specified consistently for the adduct and for both molecular fragments. 

For example, an EDA-NOCV calculation of the water dimer in water can be performed as: 

! B3LYP def2-TZVP CPCM(Water) EDA %eda Frag1 "B3LYP def2-TZVP CPCM(Water)" Frag2 "B3LYP def2-TZVP CPCM(Water)" end * xyz 0 1 ... * 

If additional solvent parameters must be specified through an input block, the corresponding fragment calculations can instead be defined using Frag1_MethodFile and Frag2_MethodFile. 

For example: 

! B3LYP def2-TZVP CPCM(Water) EDA %eda Frag1_MethodFile "Frag1.method" Frag2_MethodFile "Frag2.method" end * xyz 0 1 ... * 

with a corresponding fragment method file such as: 

B3LYP def2-TZVP %CPCM 

end 

### � **Caution** 

The fragment calculations do not automatically inherit solvation settings from the adduct. Specify a consistent solvent model and compatible parameters for both fragments and the adduct. If custom CPCM or SMD settings are used, check the generated fragment outputs (BaseName_frag1.out and BaseName_frag2.out). Different solvent settings define different fragment reference environments and require careful interpretation. 

### **Solvation Contributions to the Interaction Energy** 

When C-PCM is active, the EDA output contains an additional contribution labeled: 

Delta CPCM Dielectric 

This term corresponds to the change in the dielectric contribution associated with formation of the adduct from the molecular fragments. 

When SMD is used, an additional contribution can also be reported as: 

Delta SMD CDS correction 

The corresponding terms are included in the interaction energy together with the standard EDA contributions. 

A representative output has the form: 

-------------------------------------------------------------------------------Energy Decomposition Analysis -------------------------------------------------------------------------------Energy Term Hartree Kcal/mol -------------------------------------------------------------------------------Bond Energy ... Orbital Energy ... Electrostatic Energy ... Pauli Energy ... Delta E^0(XC) ... Delta Dispersion ... Delta CPCM Dielectric ... Delta SMD CDS correction ... 

Only the solvent-dependent terms that are active for the selected model are printed. 

The total interaction energy is calculated relative to the chosen fragment reference states, with the fragments evaluated at the geometries they adopt in the adduct: 

<!-- Start of picture text -->
∆ E int =  E adduct  − E frag1  − E frag2 . (5.217)<br><!-- End of picture text -->

Thus, the solvent contributions reported by the EDA correspond to contributions to the interaction energy for the selected solvent model. They should not be interpreted as the difference between a gas-phase and a solvated EDA calculation. 

### ℹ **Note** 

If the effect of the solvent relative to the gas phase is of interest, separate gas-phase and solvated EDA-NOCV calculations should be performed using the same molecular geometry. Changes in the individual EDA components can then be compared independently. 

The solvent reaction field can also change the electronic densities entering the electrostatic, Pauli, and orbital terms. Therefore, the explicitly reported solvent contribution is not the only difference relative to a gas-phase decomposition. 

### **Solvent Treatment of the Promolecule** 

The solvent reaction field is included when the Fock operators required by the EDA-NOCV procedure are evaluated. Consequently, the promolecule and the intermediate densities involved in the ETS calculation are treated within the selected solvent model. 

The Orbital_Approx option controls only the numerical approximation used for evaluating the orbital interaction contribution and does not alter the definition of the separately reported solvent contribution. 

## **5.37.7 Atomic Decomposition of London Dispersion in EDA-NOCV** 

When a dispersion correction is used together with EDA-NOCV, ORCA performs an Atomic Decomposition of London Dispersion ( _ADLD(D/NL): Atomic Decomposition of DFT-D/NL London Dispersion Energy_ ) analysis for the adduct and molecular fragments. 

This analysis is available for the dispersion models supported by the EDA-NOCV implementation, including: 

- D2 

- D3 

- D4 

- NL 

- SCNL 

The corresponding dispersion model must be specified consistently for the adduct and fragments. 

No additional EDA keyword is required to activate the atomic decomposition. When EDA is requested together with a supported dispersion model, the atom-wise dispersion contributions are evaluated automatically. 

For example: 

! B3LYP D4 def2-TZVP EDA %eda Frag1 "B3LYP D4 def2-TZVP" Frag2 "B3LYP D4 def2-TZVP" end * xyz 0 1 ... * 

The usual EDA dispersion contribution is defined as 

<!-- Start of picture text -->
∆ E disp =  E disp adduct − E disp frag1 − E disp frag2 . (5.218)<br><!-- End of picture text -->

In addition to this total contribution, ORCA evaluates the corresponding change for each atom. Thus, for atom _A_ , 

<!-- Start of picture text -->
∆ E disp ,A =  E disp adduct ,A − E disp fragment ,A , (5.219)<br><!-- End of picture text -->

where the fragment reference is taken from the fragment to which atom _A_ belongs. 

The atom-wise differences are printed in an additional section following the standard EDA energy decomposition: 

-----------------------------------------------------------ADLD Interaction Dispersion Decomposition -----------------------------------------------------------Atom Type Frag Delta_Disp (Hartree) Delta_Disp (Kcal/mol) 

... ... ... Total interaction dispersion: ... 

The columns have the following meaning: 

- Atom: atom index in the complete molecular system. 

- Type: chemical element. 

- Frag: molecular fragment to which the atom belongs. 

- Delta_Disp: change in the atomic dispersion contribution between the adduct and the corresponding isolated fragment. 

The sum of all atom-wise contributions gives the total dispersion contribution to the interaction: 

<!-- Start of picture text -->
� ∆ E disp ,A = ∆ E disp . (5.220)<br>A<br><!-- End of picture text -->

### ℹ **Note** 

The detailed definition of the atomic dispersion energy associated with each dispersion model is discussed in the corresponding _ADLD(D/NL): Atomic Decomposition of DFT-D/NL London Dispersion Energy_ and _Dispersion Corrections_ sections of the manual . The EDA-NOCV implementation uses these atomic contributions to construct the difference between the adduct and fragment dispersion energies. 

For non-local dispersion corrections, the same interpretation applies: EDA-NOCV reports the atom-wise change in the NL or SCNL dispersion contribution between the adduct and fragments. 

An important distinction is that NL is evaluated as an energy correction after the SCF procedure, whereas SCNL is included self-consistently and therefore also affects the converged electron density. Consequently, an SCNL calculation may indirectly modify the electrostatic, Pauli and orbital contributions in addition to its explicitly reported dispersion contribution. 

### � **Caution** 

ADLD contributions are a decomposition of the selected dispersion model. They should not be interpreted as uniquely defined observable atomic energies. 

Comparisons are most meaningful when the same dispersion model, electronic-structure method and molecular geometry are used. 

### **Atom Ordering** 

The atomic contributions from the fragment calculations are mapped back to the corresponding atoms of the complete molecular system. Non-contiguous fragment definitions are therefore supported. 

Nevertheless, preserving the atom order between related calculations and placing the atoms belonging to each fragment consecutively is recommended, particularly when EDA-NOCV is combined with other features requiring basisset or orbital matching. 

When BSSE correction is active, ghost atoms are present in the fragment calculations. Since the dispersion calculation is performed for each generated fragment input, small contributions associated with ghost centers may appear depending on the selected dispersion model. 

## **5.37.8 Basis-Set Superposition Error Correction** 

By default, EDA-NOCV includes the basis-set superposition error (BSSE) correction (BSSE True). Each fragment is calculated in the basis set of the complete adduct: the atoms of the other fragment are retained as ghost centers, providing basis functions without nuclear charge or electrons. This is the recommended setting for standard EDANOCV calculations and requires no additional keyword. 

For comparisons with EDA implementations that do not apply BSSE correction, this treatment can be disabled using BSSE False in the %eda block: 

%eda BSSE False end 

With BSSE False, each fragment is calculated using only its own atoms and basis functions. The corrected and uncorrected interaction energies therefore use different fragment references: 

<!-- Start of picture text -->
∆ E int BSSE =  EAB AB − E A AB − EB AB,<br>(5.221)<br>∆ E int no BSSE =  EAB AB − E A A − E B B,<br><!-- End of picture text -->

Here, the superscript denotes the basis used for each calculation. No separate BSSE energy term is printed: changing this option changes the fragment reference states and can affect the interaction energy as well as the electrostatic, Pauli, and orbital contributions. Separate EDA-NOCV calculations are needed to compare both treatments. 

### � **Caution** 

When using BSSE False, consider the following: 

- **Atom ordering:** Place all atoms of fragment 1 first, followed by all atoms of fragment 2. Non-contiguous fragment definitions can require additional basis/orbital matching; check any warnings. **For double-hybrid functionals, contiguous fragment ordering is required to ensure correct MP2-related densities.** With BSSE True, the full atomic ordering is preserved through ghost centers, so this restriction does not apply. 

- **Basis-set consistency:** Ensure that the basis sets assigned to the fragments match those used for the corresponding atoms in the adduct. This is especially important when using custom or fragment-dependent basis sets. 

**CPCM cavity treatment.** When CPCM is combined with EDA-NOCV, the BSSE setting also determines how the fragment solvent cavities are constructed. With the default BSSE True, the complementary fragment is retained as ghost centers, which participate in cavity construction. The adduct and both fragment calculations therefore use the same CPCM cavity geometry. This provides a consistent cavity reference for the interaction-energy decomposition, avoiding changes in cavity geometry between the adduct and its fragments. The electronic densities and their response to the solvent reaction field can nevertheless differ, so the corresponding solvation energies need not be equal. 

With BSSE False, the complementary fragment is omitted and each fragment is evaluated with its own atoms, basis functions, and CPCM cavity. 

### ⚠ **Important** 

For CPCM calculations, changing BSSE True to BSSE False changes both the fragment basis sets and the solvent-cavity geometries. Differences in the interaction energy and individual EDA contributions may therefore reflect both effects; they should not be attributed solely to basis-set superposition error. 

The usual precautions for open-shell and degenerate fragments still apply; see _Dealing With Fragments With GroundState Degeneracy_ . For meaningful comparisons between codes, use consistent methods, basis sets, geometries, fragment definitions, and solvation settings. 

## **5.37.9 Keywords** 

Table 5.39: %eda Block Keywords for the EDA/ETS-NOCV Decomposition Analysis 

|Keyword|Default /<br>Options|Description|
|---|---|---|
|Frag1|"<keywords>"|Method for fragment 1, specified using simple-input keywords.<br>i|
|Frag2|"<keywords>"|Method for fragment 2, specified using simple-input keywords.<br>i|
|Frag1_MethodFi|le<br>"<filename>"|File containing the method specification for fragment 1, including simple-input keywords and/or input<br>blocks.<br>i|
|Frag2_MethodFi|le<br>"<filename>"|File containing the method specification for fragment 2, including simple-input keywords and/or input<br>blocks.|
|Frag1_C|0|Charge of molecular fragment 1.|
|Frag2_C|0|Charge of molecular fragment 2.|
|Frag1_M|1|Multiplicity of molecular fragment 1.|
|Frag2_M|1|Multiplicity of molecular fragment 2.<br>l|
|Frag1_FS|False|IfTrue, flips the spin of the unpaired electrons in fragment 1.|
|Frag2_FS|False|IfTrue, flips the spin of the unpaired electrons in fragment 2.|
|Orbital_Approx|1|Numerical approximation used to calculate the orbital interaction contribution: 0for the mid-point rule,<br>1for Simpson’s rule, and2for Boole’s rule.|
|BSSE|True|Enables BSSE correction by evaluating the fragments in the complete adduct basis using ghost atoms.|
|NOCVPrint|5|Number of NOCV deformation-densitycontributions to be saved.|


