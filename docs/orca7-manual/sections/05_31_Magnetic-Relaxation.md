# **5.31 Magnetic Relaxation** 

## **5.31.1 General description of the program.** 

For magnetic molecules, ORCA now offers the possibility of computing the magnetic relaxation times. This is done using the Orca_Magrelax module. In general, for a system with electronic and vibrational degrees of freedom, the 

Hamiltonian can be written as [826, 827]: 

<!-- Start of picture text -->
H ˆ = H ˆ spin  + H ˆ ph  + H ˆ sph<br>H ˆ sph = � α ∂∂QH ˆ spαin Q ˆ α  + 2 1 � αβ � ∂Q∂ 2 Hα ˆ ∂Qspinβ � Q ˆ α  ˆ Qβ +  . . .<br>=<br>� V ˆ α  ˆ Qα  + 1 2 � V ˆ α,βQ ˆ α  ˆ Qβ +  . . .<br>α αβ<br>H ˆ ph = � α hω ¯ α � n ˆ α  + 2 1 �<br><!-- End of picture text -->

Here _H_<sup>ˆ</sup> _spin_ is the electronic Hamiltonian and _H_<sup>ˆ</sup> _ph_ is the phononic (vibrational) Hamiltonian. These first two terms constitute the Born-Oppenheimer approach and if this all that the hamiltonian contained then the total wavefunction would just be the product of the electronic and phononic wavefunctions. The _H_<sup>ˆ</sup> _sph_ term is the term that introduces interaction between the electronic and phononic parts and makes the total wavefunction a linear combination of the aforementioned product states. 

The phononic Hamiltonian can be approximated as a harmonic oscillator. The coupling _H_<sup>ˆ</sup> _sph_ is usually expressed as a Herzberg-Teller expansion of _H_<sup>ˆ</sup> _spin_ . The _H_<sup>ˆ</sup> _spin_ has been expressed in literature [828, 829] as a parametric spin hamiltonian and more recently as a CASSCF Hamiltonian [830]. In our present methodology, the QDPT Hamiltonian is used as _H_<sup>ˆ</sup> _spin_ ( _Magnetic Properties Through Quasi Degenerate Perturbation Theory_ ). This allows for a parameter-free first-principles estimation of magnetic relaxation. The derivatives of the QDPT matrix are numerically computed. We use the Fermi golden rule to compute the elements of the rate matrix. 

<!-- Start of picture text -->
PF I = 2 π |⟨F |H ˆ pert µ |I⟩| 2 δ ( EF − EI ) ρ ( EF ) dEF<br>h ¯ �<br><!-- End of picture text -->

Where the _H_<sup>ˆ</sup> _pert_<sup>_µ_isthe</sup><sup>_µ_-orderperturbationtheoryexpansionofthetransitionoperator.Itisdescribedbythe</sup> expression[831]: 

<!-- Start of picture text -->
∞ 1<br>H ˆ pert µ = � H ˆ sph ( EI − H 0 +  i (0) + H ˆ sph )( µ− 1)<br>µ =1<br><!-- End of picture text -->

Thus we see that our implementation depends on the two infinite order expansions that must be truncated in a finite manner for practical considerations. The first is the Herzberg-Teller expansion and the second is the perturbation theory expression. 

Fig. 5.65: Mechanism of energy exchange between the electronic and phononic degrees of freedom. 

If we truncate both of these at the first order, we recover expressions for the one-phonon process, also known as the Orbach Relaxation. If one of these expressions is truncated to the second order, we get a component of the twophonon processes collectively known as the Raman processes. The second-order Herzberg-Teller gives the so-called Raman I component, and the second-order perturbation theory gives the Raman II component. 

The Raman I process is rapid and oscillatory and is presently assumed to average out to zero in our implementation [832]. This leaves the Orbach process, which dominates magnetic relaxation at higher temperatures, and the Raman Process, which dominates magnetic relaxation at lower temperatures. The resulting rate equations for Orbach process are as follows [833]: 

<!-- Start of picture text -->
Γ − F I = 2 π h ¯ � α � |VF I α | 2 n ¯( hω ¯ ) δ (∆ EF I −hω ¯ ) ρα ( hω ¯ ) dhω ¯<br>Γ + F i = 2 π h ¯ � α � |VF I α | 2(¯ n ( hω ¯ ) + 1) δ (∆ EF I + ¯ hω ) ρα ( hω ¯ ) dhω ¯<br><!-- End of picture text -->

and the Raman rate equations become[834]: 

<!-- Start of picture text -->
Γ −− F I = h π ¯ � �� | � ∆ ECIVF C α −hω ¯ ′ + ∆ ECIVCI α −hω ¯ | 2<br>α,β C<br>n ¯( hω ¯ )¯ n ( hω ¯ ′ ) δ (∆ EF I −hω ¯  −hω ¯ ′ ) ρα ( hω ¯ ) ρβ ( hω ¯ ′ ) dhωd ¯ hω ¯ ′<br>Γ ++ F I = h π ¯ � �� | � ∆ ECIVF C α + ¯ hω ′ + ∆ ECIVCI α + ¯ hω | 2<br>α,β C<br>(¯ n ( hω ¯ ) + 1)(¯ n ( hω ¯ ′ ) + 1) δ (∆ EF I + ¯ hω  + ¯ hω ′ ) ρα ( hω ¯ ) ρβ ( hω ¯ ′ ) dhωd ¯ hω ¯ ′<br>Γ − F I + = h π ¯ � �� | � ∆ ECIVF C α −hω ¯ ′ + ∆ ECIVCI α + ¯ hω | 2<br>α,β C<br>(¯ n ( hω ¯ ) + 1)¯ n ( hω ¯ ′ ) δ (∆ EF I −hω ¯  + ¯ hω ′ ) ρα ( hω ¯ ) ρβ ( hω ¯ ′ ) dhωd ¯ hω ¯ ′<br>Γ + F I − = h π ¯ � �� | � ∆ ECIVF C α + ¯ hω ′ + ∆ ECIVCI α −hω ¯ | 2<br>α,β C<br>n ¯( hω ¯ )(¯ n ( hω ¯ ′ ) + 1) δ (∆ EF I + ¯ hω −hω ¯ ′ ) ρα ( hω ¯ ) ρβ ( hω ¯ ′ ) dhωd ¯ hω ¯ ′<br><!-- End of picture text -->

Here, _VF I_<sup>_α_=</sup><sup>_⟨F|_ˆ</sup><sup>_Vα|I⟩_isamatrixelementofthelinearspin-phononcouplingforthemode</sup><sup>_α_ontheelectronic</sup> basis. The convention _α ≥ β_ for the phonon modes is a convenient choice. This convention introduces a factor of (1 _−_ ( _δαβ_ /2)) inside the first summation. The diagonal element of the rate matrix is determined by Γ _II_ = � _F̸_ = _I_<sup>_−_Γ</sup><sup>_F I_.This rate matrix can be diagonalised to give eigenvalues that are</sup><sup>_−τ −_</sup> _k_<sup>1</sup> for each mode of relaxation _k_ . The lowest eigenvalue corresponds to the system being in equilibrium. The second lowest value is the magnetic relaxation rate. 

## **5.31.2 Computing magnetic relaxation times using Orca_Magrelax.** 

Orca_Magrelax can be used either from an Orca input or as a standalone module. The following example shows how such a calculation can be run from the ORCA main program for a [ _DyF_ 2]<sup>2+</sup> toy system. ‘dyf2casoptfreq’ is a separately converged geometry optimisation + hessian calculation in ORCA, and ‘dyf2cas’ is a converged CASSCF calculation on the optimised geometry. The use of magrelax inside orca requires the following additions to a typical CASSCF calculation. Inside the CASSCF block, ‘projectHSOC’ must be set to true, and the keyword ‘projectedstates’ must be set to the multiplicity of the lowest multiplet of the magnetic system. In the example, the lowest multiplet is<sup>6</sup> _H_ 15/2 state, which has a multiplicity of 16. The keyword ‘domagrelax’ must be set to true in the rel block of CASSCF. The ‘%qgprop’ block tells the program to compute numerical derivatives for the QDPT matrix. Then the magrelax block itself provides additional details on the computation of the magnetic relaxation rates. 

!DKH2 DKH-def2-TZVP AutoAux moread %moinp "dyf2cas.gbw" # converged CASSCF single point calculation %rel # picture change effects for DKH2 picturechange 2 end %basis # SARC2 basis for the Dy atom NewGTO Dy "SARC2-DKH-QZV" end NewAuxGTO Dy "SARC/J" end end %casscf #CASSCF settings nel 9 # number of electrons in valence norb 7 # number of orbitals in valence mult 6 # list of multiplicities to be considered nroots 21 # number of roots corresponding to each multiplicity trafostep RI # Use RI maxiter 400 # maximum iterations for CASSCF projectHSOC true # project H_SOC = QDPT matrix to the lowest multiplet projectedstates 16 # number of states in the lowest multiplet 

rel dosoc true # enables generation of QDPT matrix domagrelax true # stores data from the QDPT driver needed for magrelax end end %qgprop #quantized geometry properties module (generates derivatives of H_SOC) MODE DERIV # compute derivatives COORDSTYPE ENWNORMAL # displace energy weighted distance along normal modes STEPSIZE 0.00005 # base displacement HESSIAN "dyf2casoptfreq.hess" # hessian file DERHSOC true # property for which derivatives are needed (H_SOC) end %magrelax #magrelax settings magfld 0.0, 0.0,0.01 # magnetic field in x, y, z directions (in Tesla) # use if casscf and qgprop blocks are in a separate file: # inputfile "dyf2test_magrelax2_maxsoc" HESSIAN "dyf2casoptfreq.hess" # hessian file temperature 2,150,1 # temperature range start, finish, step size (K) degenThresh 0.1 # energy threshold for detecting degeneracy (in cm-1) doRaman false # orbach is always true raman can be selected gridMax 8000 # upper limit of integration (Raman only) gridMin 0 # lower limit of integration (Raman only) nGrid 2000 # no of integration grid points of integration (Raman only) keepData true # keep coupling constants for future runs end *xyzfile 1 6 dyf2casoptfreq.xyz #optimized geometry 

Every time magrelax is run from Orca, it generates a magrelax input file which can be modified to run for different experimental conditions. It will read the files generated by the previous run. The file contains all the keywords that can be called from within ORCA, described with the comments next to each line. This file can be run from the command line as ‘orca_magrelax dyf2.magrelaxinp’ as long as the main orca program is in the path directory. 

none #DMAGRELAXINP InputFile dyf2casoptfreq.hess #DMAGRELAXINP Hessfile 2.000000 150.000000 1.000000 #DMAGRELAXINP templist start, stop, stepsize 0.000000 0.00000000 0.010000 #DMAGRELAXINP magfld x, y, z 1 0 1 0 #DMAGRELAXINP ratemodes, doRaman, keepData, debug 0.10 #DMAGRELAXINP degenThresh 1000.00 0.00 1000 #DMAGRELAXINP gridmax, gridmin, ngrid 10.00 #DMAGRELAXINP gamma 

## **5.31.3 Running Orca_Magrelax calculations in various modules** 

It is also possible to compute magnetic relaxation in other modules, which produce a QDPT matrix in ORCA, such as NEVPT2 or HQD-NEVPT2. These can be simply enabled in the CASSCF and they will be automatically used for the magrelax calculations. For calculations that involve the %mrci block the magrelax keywords must not be put in the CASSCF block and instead included in the respective mrci input block. If calculation such as MREOM, MRCEPA or MRACPF that requires an mrci block is run then the magrelax related keywords would still go into the mrci block. 

%casscf nel 9 norb 7 trafostep RI maxiter 400 mult 6 nroots 21 

rel dosoc true end end %mrci newblock 6 * nroots 21 refs cas(9,7) end excitations cis end soc dosoc true domagrelax true projectHSOC true projectedstates 16 end end 

## **5.31.4 Fixing common issues** 

- Single point crashes: QGPROP will generate 2 geometries per vibrational mode. This can result in (3 _N −_ 6) _×_ 2 geometries which have to be run in single point. These are named ‘<Basename>.geom-<geometry index>’. A user can rerun any geometry that didn’t run with modified settings if needed. 

- Modified settings don’t show up in computation of linear spin phonon coupling constants: Each time QGPROP is run, it looks if the displaced geometries have converged from a previous run. If converged files are found, they are not recomputed to save on compute time. If the data of a previous run is not need by user ‘keepData false’ in the magrelax block will delete magrelax and qgprop related data after each run. 

- Integration Grid: The Raman computation involves a numerical integration over phonon energies. The upper limit, lower limit and the number of grid points can be selected using the keywords ‘gridMax’, ‘gridMin’ and ‘nGrid’. 

- Differentiation grid: Since linear derivatives are calculated numerically, the step size given to qgprop can have influence the numerical stability of the results. Currently, the displacement of each vibrational mode is weighted by the reciprocal of energy. The ‘Stepsize’ keyword in qgprop can be used to scale a base displacement of 1 Angstrom. 

- Magnetic Field misaligned: Current implementation requires the user to input the magnetic field to be parallel with the axis of anisotropy. The ground KD g-tensor in CASSCF provides a rotation matrix that can be used to rotate from the molecular frame z-axis. 

## **5.31.5 Magrelax Keywords** 

Table 5.31: %method block input keywords relevant for Magrelax calculations 

|Keyword|Options|Description|
|---|---|---|
|domagrelax|true|Store data needed for magrelax|
|projectHSOC|‘true’|project QDPT ground multiplet (always true)|
|projectedstates|number|multiplicityofground multiplet|

Table 5.32: %qgprop block input keywords relevant for Magrelax calculations 

|Keyword|Options|Description|
|---|---|---|
|MODE|DERIV|Calculate derivatives|
|COORDSTYPE|ENWNORMAL|Use energy weighted displacements for normal modes|
|STEPSIZE|number|scaling of the unweighted step size|
|HESSIAN|name|hessian file name|
|DERHSOC|true|Calculate derivatives of the QDPT hamiltonian with SOC|

Table 5.33: %magrelax block input keywords relevant for Magrelax calculations 

|Keyword|Options|Description|
|---|---|---|
|magfld|vector|magnetic field (T)|
|inputfile|name|input file name (no file extension) for data if casscf and qgprop is skipped (op-<br>tional)|
|HESSIAN|name|hessian file name|
|temperature|start, end,<br>step|temperature start,end, step size (K)|
|degenThresh|threshold|threshold of degeneracy (states within this are ignored) (cm-1)|
|doRaman|‘true’/’false’|include raman relaxation (orbach always on)|
|gridMax|number|upper limit for numerical integration (raman only)|
|gridMin|number|lower limit for numerical integration (raman only)|
|nGrid|number|number of grid points for numerical integration (raman only)|
|keepData|‘true’/’false’|keepDatagenerated bymagrelax for future run|


