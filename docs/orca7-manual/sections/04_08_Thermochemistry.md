# **4.8 Thermochemistry** 

The second thing that you get automatically as the result of a frequency calculation is a thermochemical analysis based on ideal gas statistical mechanics. This can be used to study heats of formation, dissociation energies and similar thermochemical properties. To correct for the breakdown of the harmonic oscillator approximation for low frequencies, entropic contributions to the free energies are computed, by default, using the Quasi-RRHO approach of Grimme.[322] To switch off the Quasi-RRHO method and use the RRHO method, use: 

%freq QuasiRRHO false CutOffFreq 35 # in cm-1 end 

where the CutOffFreq parameter controls the cut-off for the low-frequency modes excluded from the calculation of the thermochemical properties. Note that the default CutOffFreq is 1 cm<sup>_−_1</sup> when Quasi-RRHO is on, since QuasiRRHO behaves much more reasonably for low frequencies than RRHO does. In particular, the entropy contribution calculated by Quasi-RRHO approaches a constant value when the vibrational frequency approaches zero, while the RRHO contribution diverges. 

The Quasi-RRHO method smoothly interpolates between the entropy formulas of a harmonic oscillator and a rigid rotor, such that high-frequency vibrations behave like harmonic vibrations, and low-frequency vibrations behave like rotations with the same frequency. The frequency at which the entropy contribution is a half-half mixture of rotation and vibration is called the reference frequency _ω_ 0 of the Quasi-RRHO method, accessible via the QRRHORefFreq keyword in %freq (see _Vibrational Frequencies_ ). The default value (100 cm<sup>_−_1</sup> ) is consistent with the original QuasiRRHO paper [322], but other papers may choose different values, such as 50 cm<sup>_−_1</sup> . Meanwhile, ORCA’s QuasiRRHO implementation deviates from the original paper in the choice of average molecular moment of inertia _B_ av; while in the original paper it is chosen as a fixed value 10<sup>_−_44</sup> kg _·_ m<sup>2</sup> , in ORCA it is given as the isotropically averaged moment of inertia of the actual molecule at hand. This is theoretically more justified than using the same moment of inertia for molecules of different sizes, although the resulting difference in the Gibbs free energies is rather small, usually within 0.1 kcal/mol. 

Note that the rotational contribution to the entropy is calculated using the expressions given by Herzberg [642] including the symmetry number obtained from the order of the point group.<sup>1</sup> While this is a good approximation, one might want to modify the symmetry number or use a different expression [643]. For this purpose, the rotational constants (in cm<sup>_−_1</sup> ) of the molecule are also given in the thermochemistry output. 

## **4.8.1 Example: H** 2 **O** 2 **Dissociation** 

For example let us calculate a number for the oxygen-oxygen dissociation energy in the H2O2 molecule. First run the following jobs: 

_# Calculate a value for the O-O bond strength in H2O2_ ! B3LYP DEF2-TZVP OPT FREQ BOHRS * xyz 0 1 O -1.396288 -0.075107 0.052125 O 1.396289 -0.016261 -0.089970 H -1.775703 1.309756 -1.111179 H 1.775687 0.140443 1.711854 * 

_# Now the OH radical job_ ! B3LYP DEF2-TZVP OPT FREQ BOHRS 

> 1 The corresponding equation for the partition function (assuming sufficiently high temperatures) of a linear molecule is _Qint_ = _σhcBkT_<sup>and</sup> for non-linear molecules _Qint_ = _σ_ <u>1</u> ~~�~~ _ABCπ_<sup>(</sup><sup>_<u>kT</u>_</sup> _hc_<sup>)3.A,BandCarethecorrespondingrotationalconstants,</sup><sup>_σ_isthesymmetrynumber.If</sup> you want to choose a different symmetry number, ORCA also provides a table with the values for this entropy contribution for other symmetry numbers. Herzberg reports the following symmetry numbers for the point groups C1, C _i_ , C _s_ : 1; C2, C2 _v_ , C2 _h_ : 2; C3, C3 _v_ , C3 _h_ : 3; C4, C4 _v_ , C4 _h_ : 4; C6, C6 _v_ , C6 _h_ : 6; D2, D2 _d_ , D2 _h_ =V _h_ : 4; D3, D3 _d_ , D3 _h_ : 6; D4, D4 _d_ , D4 _h_ : 8; D6, D6 _d_ , D6 _h_ : 12; S6: 3; C _∞v_ : 1; D _∞h_ : 2; T, T _d_ : 12; O _h_ : 24. 

* xyz 0 2 O -1.396288 -0.075107 0.052125 H -1.775703 1.309756 -1.111179 * 

The first job gives you the following output following the frequency calculation: 

-------------------------THERMOCHEMISTRY AT 298.15K -------------------------Temperature ... 298.15 K Pressure ... 1.00 atm Total Mass ... 34.01 AMU 

Throughout the following assumptions are being made: (1) The electronic state is orbitally nondegenerate (2) There are no thermally accessible electronically excited states (3) Hindered rotations indicated by low frequency modes are not treated as such but are treated as vibrations and this may cause some error (4) All equations used are the standard statistical mechanics equations for an ideal gas (5) All vibrations are strictly harmonic freq. 370.67 E(vib) ... 0.21 freq. 947.27 E(vib) ... 0.03 freq. 1313.46 E(vib) ... 0.01 freq. 1440.24 E(vib) ... 0.00 freq. 3739.49 E(vib) ... 0.00 freq. 3739.86 E(vib) ... 0.00 

-----------INNER ENERGY -----------The inner energy is: U= E(el) + E(ZPE) + E(vib) + E(rot) + E(trans) E(el) - is the total energy from the electronic structure calculation = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc) E(ZPE) - the zero temperature vibrational energy from the frequency calculation E(vib) - the finite temperature correction to E(ZPE) due to population of excited vibrational states E(rot) - is the rotational thermal energy E(trans)- is the translational thermal energy Summary of contributions to the inner energy U: Electronic energy ... -151.55083691 Eh Zero point energy ... 0.02631509 Eh 16.51 kcal/mol Thermal vibrational correction ... 0.00040105 Eh 0.25 kcal/mol Thermal rotational correction ... 0.00141627 Eh 0.89 kcal/mol Thermal translational correction ... 0.00141627 Eh 0.89 kcal/mol ----------------------------------------------------------------------Total thermal energy -151.52128823 Eh Summary of corrections to the electronic energy: (perhaps to be used in another calculation) Total thermal correction 0.00323359 Eh 2.03 kcal/mol Non-thermal (ZPE) correction 0.02631509 Eh 16.51 kcal/mol ----------------------------------------------------------------------Total correction 0.02954868 Eh 18.54 kcal/mol 

-------ENTHALPY -------The enthalpy is H = U + kB*T kB is Boltzmann's constant Total free energy ... -151.52129054 Eh Thermal Enthalpy correction ... 0.00094421 Eh 0.59 kcal/mol ----------------------------------------------------------------------Total Enthalpy ... -151.52034633 Eh Note: Rotational entropy computed according to Herzberg Infrared and Raman Spectra, Chapter V,1, Van Nostrand Reinhold, 1945 Point Group: C2, Symmetry Number: 2 Rotational constants in cm-1: 10.087644 0.882994 0.851333 Vibrational entropy computed according to the QRRHO of S. Grimme Chem.Eur.J. 2012 18 9955 

------ENTROPY ------The entropy contributions are T*S = T*(S(el)+S(vib)+S(rot)+S(trans)) S(el) - electronic entropy S(vib) - vibrational entropy S(rot) - rotational entropy S(trans)- translational entropy The entropies will be listed as multiplied by the temperature to get units of energy Electronic entropy ... 0.00000000 Eh 0.00 kcal/mol Vibrational entropy ... 0.00059250 Eh 0.37 kcal/mol Rotational entropy ... 0.00789993 Eh 4.96 kcal/mol Translational entropy ... 0.01734394 Eh 10.88 kcal/mol ----------------------------------------------------------------------Final entropy term ... 0.02583637 Eh 16.21 kcal/mol 

In case the symmetry of your molecule has not been determined correctly or in case you have a reason to use a different symmetry number we print out the resulting rotational entropy values for sn=1,12 : 

-------------------------------------------------------| sn= 1 | S(rot)= 0.00855439 Eh 5.37 kcal/mol| | sn= 2 | S(rot)= 0.00789993 Eh 4.96 kcal/mol| | sn= 3 | S(rot)= 0.00751710 Eh 4.72 kcal/mol| | sn= 4 | S(rot)= 0.00724548 Eh 4.55 kcal/mol| | sn= 5 | S(rot)= 0.00703479 Eh 4.41 kcal/mol| | sn= 6 | S(rot)= 0.00686265 Eh 4.31 kcal/mol| | sn= 7 | S(rot)= 0.00671710 Eh 4.22 kcal/mol| | sn= 8 | S(rot)= 0.00659102 Eh 4.14 kcal/mol| | sn= 9 | S(rot)= 0.00647981 Eh 4.07 kcal/mol| | sn=10 | S(rot)= 0.00638033 Eh 4.00 kcal/mol| | sn=11 | S(rot)= 0.00629034 Eh 3.95 kcal/mol| | sn=12 | S(rot)= 0.00620819 Eh 3.90 kcal/mol| -------------------------------------------------------- 

------------------GIBBS FREE ENERGY ------------------The Gibbs free energy is G = H - T*S Total enthalpy ... -151.52034633 Eh Total entropy correction ... -0.02583637 Eh -16.21 kcal/mol ----------------------------------------------------------------------Final Gibbs free energy ... -151.54618270 Eh For completeness - the Gibbs free energy minus the electronic energy G-E(el) ... 0.00465413 Eh 2.92 kcal/mol 

And similarly for the OH-radical job. 

-----------INNER ENERGY -----------The inner energy is: U= E(el) + E(ZPE) + E(vib) + E(rot) + E(trans) E(el) - is the total energy from the electronic structure calculation = E(kin-el) + E(nuc-el) + E(el-el) + E(nuc-nuc) E(ZPE) - the zero temperature vibrational energy from the frequency calculation E(vib) - the finite temperature correction to E(ZPE) due to population of excited vibrational states E(rot) - is the rotational thermal energy E(trans)- is the translational thermal energy Summary of contributions to the inner energy U: Electronic energy ... -75.73492538 Eh Zero point energy ... 0.00837287 Eh 5.25 kcal/mol Thermal vibrational correction ... 0.00000000 Eh 0.00 kcal/mol Thermal rotational correction ... 0.00094418 Eh 0.59 kcal/mol Thermal translational correction ... 0.00141627 Eh 0.89 kcal/mol ----------------------------------------------------------------------Total thermal energy -75.72419205 Eh Summary of corrections to the electronic energy: (perhaps to be used in another calculation) Total thermal correction 0.00236045 Eh 1.48 kcal/mol Non-thermal (ZPE) correction 0.00837287 Eh 5.25 kcal/mol ----------------------------------------------------------------------Total correction 0.01073332 Eh 6.74 kcal/mol -------ENTHALPY -------The enthalpy is H = U + kB*T kB is Boltzmann's constant Total free energy ... -75.72419205 Eh Thermal Enthalpy correction ... 0.00094421 Eh 0.59 kcal/mol ----------------------------------------------------------------------Total Enthalpy ... -75.72324785 Eh Note: Rotational entropy computed according to Herzberg Infrared and Raman Spectra, Chapter V,1, Van Nostrand Reinhold, 1945 

Point Group: C2v, Symmetry Number: 1 Rotational constants in cm-1: 0.000000 18.628159 18.628159 Vibrational entropy computed according to the QRRHO of S. Grimme Chem.Eur.J. 2012 18 9955 ------ENTROPY ------The entropy contributions are T*S = T*(S(el)+S(vib)+S(rot)+S(trans)) S(el) - electronic entropy S(vib) - vibrational entropy S(rot) - rotational entropy S(trans)- translational entropy The entropies will be listed as multiplied by the temperature to get units of energy Note: Rotational entropy computed according to Herzberg Infrared and Raman Spectra, Chapter V,1, Van Nostrand Reinhold, 1945 Point Group: C2v, Symmetry Number: 1 Rotational constants in cm-1: 0.000000 18.628159 18.628159 Vibrational entropy computed according to the QRRHO of S. Grimme Chem.Eur.J. 2012 18 9955 ------ENTROPY ------The entropy contributions are T*S = T*(S(el)+S(vib)+S(rot)+S(trans)) S(el) - electronic entropy S(vib) - vibrational entropy S(rot) - rotational entropy S(trans)- translational entropy The entropies will be listed as multiplied by the temperature to get units of energy Electronic entropy ... 0.00065446 Eh 0.41 kcal/mol Vibrational entropy ... 0.00000000 Eh 0.00 kcal/mol Rotational entropy ... 0.00321884 Eh 2.02 kcal/mol Translational entropy ... 0.01636225 Eh 10.27 kcal/mol ----------------------------------------------------------------------Final entropy term ... 0.02023555 Eh 12.70 kcal/mol ------------------GIBBS FREE ENERGY ------------------The Gibbs free energy is G = H - T*S Total enthalpy ... -75.72324785 Eh Total entropy correction ... -0.02023555 Eh -12.70 kcal/mol ----------------------------------------------------------------------Final Gibbs free energy ... -75.74348340 Eh For completeness - the Gibbs free energy minus the electronic energy 

(continued from previous page) G-E(el) ... -0.00855802 Eh -5.37 kcal/mol 

Let us calculate the free energy change for the reaction: _H_ 2 _O_ 2 _→_ 2 _OH_ . 

The individual energy terms are: 

Electronic Energy: -151.46985 a.u. -(-151.55084) a.u. = 0.08099 a.u. (50.82 kcal/mol) Zero-point Energy: 0.01675 a.u. - 0.02631 a.u. = -0.00956 a.u. (-6.00 kcal/mol) Thermal Correction (translation/rotation): 0.00472 a.u. - 0.00283 a.u. = 0.00189 a.u. (1.19 kcal/mol) Thermal Enthalpy Correction: 0.00189 a.u. - 0.00094 a.u. = 0.00095 a.u. (0.60 kcal/mol) Entropy: -0.04047 a.u. -(-0.02584) a.u. = -0.01463 a.u. (-9.18 kcal/mol) 

Final ∆ _G_ : 37.43 kcal/mol 

Thus, both the zero-point energy and the entropy terms contribute significantly to the total free energy change of the reaction. The entropy term is favoring the reaction due to the emergence of new translational and rotational degrees of freedom. The zero-point correction is also favoring the reaction since the zero-point vibrational energy of the O-O bond is lost. The thermal correction and the enthalpy correction are both small. 

💡 **Tip** 

- You can run the thermochemistry calculations at several user-defined temperatures and pressures by providing the program with a list of temperatures and pressures: 

%freq Temp 290, 295, 300 # in Kelvin Pressure 1.0, 2.0, 3.0 # in atm end 

- Once a Hessian is available you can rerun the thermochemistry analysis at several user-defined temperatures and pressures by providing the keyword PrintThermoChem and the name of the Hessian file: 

! PrintThermoChem %geom InHessName "FreqJob.hess" # default: job-basename.hess end %freq Temp 290, 295, 300 # in Kelvin Pressure 1.0, 2.0, 3.0 # in atm end 

## **4.8.2 Diagonal Born-Oppenheimer Correction** 

For high-accuracy thermochemistry, one of the higher-order corrections to the energy that is required is the diagonal Born-Oppenheimer correction (DBOC). The expression for the DBOC correction is derived by first-order perturbation theory and reads: 

<!-- Start of picture text -->
EDBOC = �Ψ e  ( r ,  R )  |T � N | Ψ e  ( r ,  R )� (4.33)<br><!-- End of picture text -->

In order to evaluate the DBOC correction it is required to calculate the response of the orbitals (and the density) with respect to nuclear perturbations, which is the most expensive step of an analytic Hessian calculation. The correction is therefore best evaluated in parallel with the usual thermochemical corrections. The implementation in ORCA covers the SCF level (e.g. closed-shell and spin-unrestricted Hartree-Fock and DFT). 

! DBOC _# or NoDBOC to turn it off (which is the default)_ 

### **Relevant Papers:** 

1. Handy, Nicholas C.; Yamaguchi, Yukio; Schaefer, Henry F., III. The diagonal correction to the Born– Oppenheimer approximation: Its effect on the singlet–triplet splitting of CH2 and other molecular effects. _J. Chem. Phys._ , **1986** , 84 (8), 4481–4484. DOI: 10.1063/1.450020. 

## **4.8.3 Spin-Orbit Coupling Correction To The Total Energy** 

Another correction that is required for high-accuracy thermochemistry is the estimation of the energetic effect of spin-orbit coupling (SOC) on the total energy. While most of ORCA treats the SOC as a perturbation and estimates its effect on molecular properties and spectra, the total energy contribution would require relativistic two-component theory. This is not yet implemented in ORCA. Thus, for the time being, there is a first-order perturbation correction for the SOC that proceeds as follows. 

The SCF energy is: 

<!-- Start of picture text -->
ESCF =  ENuc  + 1 (4.34)<br>2 Tr  ( P ,  H  +  F )<br><!-- End of picture text -->

In two-component theory, the Fock operator is: 

<!-- Start of picture text -->
F = 0 F0 β + 1 x 12 − T zi y 12 T −x + 1 2 iz T y (4.35)<br>� F α � � 2 T 2 T 2 T �<br><!-- End of picture text -->

where _T_<sup>_x,y,z_</sup> are the 3 components of the SOC matrix. 

We then solve the eigenvalue problem: 

<!-- Start of picture text -->
FC = ε S C (4.36)<br><!-- End of picture text -->

With the two-component overlap matrix 

<!-- Start of picture text -->
S 0<br>S = (4.37)<br>0 S<br>� �<br><!-- End of picture text -->

Now we calculate the 2C density matrix from the eigenvectors 

<!-- Start of picture text -->
P  = C ˘ ∗ C ˘ T (4.38)<br><!-- End of picture text -->

where _C_<sup>˘</sup> is the occupied part of _C_ . This then leads to the approximate 2-component energy: 

<!-- Start of picture text -->
E 2 C =  ENuc  + 1 2 Tr � P , H + F � (4.39)<br><!-- End of picture text -->

And the SOC correction is then simply: 

<!-- Start of picture text -->
∆ SOC =  E 2 C − ESCF (4.40)<br><!-- End of picture text -->

<!-- Start of picture text -->
= 1 2 Tr � P , H + F � − 1 2 Tr  ( P ,  H  +  F ) (4.41)<br><!-- End of picture text -->

This is obviously neglecting the relaxation of the orbitals due to the SOC. The approximation is necessarily rather crude and consequently, this term does require a bit of empirical scaling in actual applications to reach high accuracy. 

### **Relevant Papers:** 

• Kayal, R.; Neese, F. **2025** , in preparation 

## **4.8.4 High Accuracy Thermochemistry: The HEAT Protocol** 

The HEAT (High accuracy Extrapolated Ab initio Thermochemistry) protocol was established by Gauss, Stanton, Kallay and co-workers and aims at high-accuracy total energies that are systematically within 1 kJ/mol of the most accurate experimental energies. 

The original HEAT formula contains eight terms: 

<!-- Start of picture text -->
EHEAT =  EHF ∞ + ∆ E CCSD ∞ ( T  ) + ∆ ECCSDT + ∆ ECCSDT Q  + ∆ Erel  + ∆ EZP E + ∆ EDBOC + ∆ ESOC<br>(4.42)<br><!-- End of picture text -->

### where the individual contributions are: 

Table 4.12: Original HEAT terms and their implementation in ORCA. 

|Term|Original Definition|ORCA Implementation|
|---|---|---|
|Geometry|Optimized using CCSD(T)/cc-pVQZ|Same|
|_E_<sup>_∞_</sup><br>_HF_|Complete basis set limit extrapolated Hartree-Fock en-<br>ergy using aug-cc-pCVXZ (X=T,Q,5) and the formula<br>_E_<sup>_X_</sup><br>_HF_ <sup>=</sup> <sup>_E∞_</sup><br>_HF_ <sup>+</sup><sup>_a_ exp(</sup><sup>_−bX_).</sup> <sup>_E∞_</sup><br>_HF_ <sup>,</sup> <sup>_a_, and</sup> <sup>_b_ are</sup><br>determined from the three energies.|Same|
|∆_E_<sup>_∞_</sup><br>_CCSD_(_T_)|Complete basis set limit extrapolated CCSD(T) en-<br>ergy using aug-cc-pCVXZ (X=Q,5) and the formula<br>_E_<sup>_X_</sup><br>_CCSD_(_T_) <sup>=</sup><sup>_E∞_</sup><br>_CCSD_(_T_) <sup>+</sup><sup>_aX−_3.</sup>|Same|
|∆_ECCSDT_|Compensation of the difference between CCSD(T) and<br>CCSDT. Difference between two-point extrapolated<br>frozen-core CCSDT and CCSD(T) using∆_ECCSDT_ =<br>_E_<sup>_T Q_</sup><br>_CCSDT_ <sup>(</sup><sup>_FC_)</sup><sup>_−ET Q_</sup><br>_CCSD_(_T_)<sup>(</sup><sup>_FC_).</sup>|Same|
|∆_ECCSDT Q_|Compensation of the difference between CCSDT<br>and CCSDTQ using the cc-pVDZ basis set.<br>∆_ECCSDT Q_<br>=<br>_E_<sup>_DZ_</sup><br>_CCSDT Q_<sup>(</sup><sup>_FC_)</sup><br>_−_<br>_E_<sup>_DZ_</sup><br>_CCSDT_ <sup>(</sup><sup>_FC_).</sup>|Same|
|∆_Erel_|Effects of scalar relativity.<br>Expectation value of the<br>CCSD(T)/aug-cc-pCVTZ-DK density with the Darwin<br>and mass-velocity Hamiltonians.|Estimated using the difference in CCSD(T) energies<br>between aug-cc-pCVTZ and aug-cc-pCVTZ-DK basis<br>sets (with the DKH Hamiltonian).|
|∆_EZP E_|Zero-point energy using an anharmonic force field calcu-<br>lated at CCSD(T)/cc-pVQZ. ∆_EZP E_ =<br>1<br>2<br>�<br>_i _<sup>_ωi_ +</sup><br>1<br>4<br>�<br>_i≤j _<sup>_xij_, where</sup> <sup>_ω_ and</sup> <sup>_x_ are harmonic and cubic</sup><br>force constants.|With the harmonic approximation at the CCSD(T)/cc-<br>pVQZ level with a scaling factor for linear and<br>symmetric-top molecules, with the VPT2 module for<br>the rest of the molecules.|
|∆_EDBOC_|Diagonal Born-Oppenheimer correction calculated at the<br>SCF level.|Same|
|∆_ESOC_|Spin-orbit-coupling correction.<br>Full-valence CASSCF<br>with singles- and doubles-CI together with spin-orbit ef-<br>fective corepotentials.|SCF-level first-order correction as described in _Spin-_<br>_Orbit Coupling Correction To The Total Energy_and em-<br>piricallyscaled.|

Thus, for the most part, the ORCA implementation follows the original prescription with some limited changes that arise from the unavailability of all energy components in ORCA. The HEAT protocol is computed by a _Compound_ script HEAT.cmp that is delivered with ORCA. 

### **Relevant Papers:** 

1. Tajti, Attila; Szalay, Péter G.; Császár, Attila G.; Kállay, Mihály; Gauss, Jürgen; Valeev, Edward F.; Flowers, Bradley A.; Vázquez, Juana; Stanton, John F. HEAT: High accuracy extrapolated ab initio thermochemistry. _J. Chem. Phys._ , **2004** , 121 (23), 11599–11613. DOI: 10.1063/1.1811608. 

- Kayal, R.; Neese, F. **2025** , in preparation 

## **4.8.5 Keywords** 

Table 4.13: Simple input keywords for thermochemistry-related options in this chapter. 

|Keyword|Description|
|---|---|
|DBOC|Activates calculation of the diagonal Born-Oppenheimer correction|
|NoDBOC|Deactivates the diagonal Born-Oppenheimer correction|
|PrintThermoChem|Prints thermochemistryinformation from an existingHessian|

Table 4.14: Block input keywords for thermochemistry-related options in this chapter. 

|Keyword|Option|Description|
|---|---|---|
|QuasiRRHO|true/false|Activates or deactivates the Quasi-RRHO treatment in%freq<br>f|
|CutOffFreq|<real>|Cutoff frequency in cm<sup>_−_1 </sup>for excluding low-frequency modes from<br>the thermochemical analysis|
|QRRHORefFreq|<real>|Reference frequency of the Quasi-RRHO interpolation in%freq|
|Temp|<T1, T2, ...>|List of temperatures in Kelvin for thermochemistry calculations|
|Pressure|<P1, P2, ...>|List of pressures in atm for thermochemistry calculations<br>i|
|InHessName|"filename.hess"|Name of the Hessian file used for a thermochemistry rerun in%geom|
|PrintHerzbergTable|true/false|Prints a table with the rotational entropy corrections for all symme-<br>try numbers as defined by Herzberg in case the user wants to correct<br>the rotational entropy contributions for symmetries which are not de-<br>tected byORCAproperly|


