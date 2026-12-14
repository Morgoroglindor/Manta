# **4.6 Intrinsic Reaction Coordinate** 

The Intrinsic Reaction Coordinate (IRC) represents a particular form of the minimum energy path (MEP) that connects a transition state (TS) to its nearest downhill intermediates. Determining the IRC is therefore useful to confirm whether a given transition state connects directly to specific reactants or products, ensuring that the proposed TS corresponds to the intended chemical transformation. 

Mathematically, the reaction path is obtained as the solution of a set of first-order ordinary differential equations that describe how the system evolves along the energy gradient starting from the TS: 

<!-- Start of picture text -->
− d x<br>(4.28)<br>ds = g c<br><!-- End of picture text -->

Where _<u>x</u>_ represents the set of atomic coordinates describing the system, _s_ is the arc length, _g_ is the energy gradient ( _∇xE_ ), and _c_ is its norm. 

## **4.6.1 Basic Usage: MEP calculation** 

The minimal input required to perform a MEP calculation in ORCA consists of the !IRC keyword and a starting geometry, which must correspond to the optimized transition state structure (obtainable using any of the methods described previous sections _Transition State Searches_ , _NEB_ , or _DHS_ ). 

! LIBXC(B3LYP) IRC * xyz 0 2 C 0.01736289893406 0.00791693702573 -0.00817401717219 H 1.25151793988625 0.05383618926782 -0.08163779336425 H -0.35412434554834 1.03939665056800 -0.05641939769132 H -0.27345648554559 -0.58471425182240 -0.88565362557099 H -0.22515418741629 -0.49038337416589 0.93906513372257 O 2.51620806331158 0.28090530152854 -0.01320924164059 H 2.49764611637833 0.97704254759821 0.67002894171676 * 

The calculation then begins with an evaluation of the energy, gradient, and Hessian for the provided TS geometry, after which the IRC banner and its settings are displayed. 

-------------------------------------------------------------------------------Intrinsic Reaction Coordinate Calculation 

IRC Settings: Nr. of atoms .... 7 Algorithm .... LQA Coordinate system following type .... Cartesian Max. no of cycles (MaxIter) .... 20 Direction .... Forward and backward Steep Lenght .... 0.150 bohr Initial displacement: Hessian type .... Read Hessian Filename .... CH4OH.hess Following Hessian mode .... 0 Initial displacement type .... Length Scaling normalized TS mode by .... 0.100 Convergence Tolerances: Energy Change .... 5.0000e-06 Eh Max. Gradient .... 3.0000e-04 Eh/bohr RMS Gradient .... 1.0000e-04 Eh/bohr Max. Displacement .... 4.0000e-03 bohr RMS Displacement .... 2.0000e-03 bohr 

LQA Settings: Hessian update type .... Bofill Update steep lenght .... YES t Stepsize .... Gradient-based adjusted t MAX int. Steps .... 1000000 LQA radius outside .... 6.0000e-01 LQA radius within .... 8.0000e-01 LQA radius outside .... 1.3000e+00 LQA radius within .... 1.5000e+00 Stepsize Max .... 3.0000e-01 Bohr Bulirsch-Stoer Correction .... YES Euler Initial Steps .... 100 Richardson Max extrapolations .... 20 Richardson error threshould .... 1.0000e-06 Apply BS correction on TS disp. .... YES Keep LQA direction .... NO LQA direction Theshould .... 1.0000e-01 Update Hessian and Gradient .... YES 

The calculation then proceeds by reporting the results for each step along both reaction directions from the TS. These directions, labeled as FORWARD and BACKWARD, are defined along the lowest-frequency normal mode, with _<u>x</u>_ in Eq. (4.28) representing the atomic cartesian coordinates. The displacement vector is normalized, and the assignment of FORWARD or BACKWARD is based on the sign of its dominant component, with positive values corresponding to FORWARD and negative values to BACKWARD. 

************************************************************* * FORWARD IRC * ************************************************************* Iteration E(Eh) dE(kcal/mol) max(|G|) RMS(G) max(|S|) RMS(S) Displ. Convergence thresholds 0.003138 0.000300 0.000100 0.004000 0.002000 0 -116.083760 -0.322844 0.008663 0.002427 0.075910 0.021742 0.099633 1 -116.089707 -4.054789 0.020147 0.006323 0.203705 0.054923 0.253501 2 -116.093141 -6.209557 0.018028 0.004999 0.092785 0.028728 0.133342 3 -116.097869 -9.176543 0.009863 0.002839 0.205100 0.062893 0.292944 4 -116.099343 -10.101456 0.026136 0.007746 0.153897 0.062315 0.300001 ... ************************************************************* * BACKWARD IRC * ************************************************************* Iteration E(Eh) dE(kcal/mol) max(|G|) RMS(G) max(|S|) RMS(S) Displ. Convergence thresholds 0.003138 0.000300 0.000100 0.004000 0.002000 0 -116.083576 -0.207397 0.004093 0.001206 0.070073 0.021696 0.099423 1 -116.084183 -0.588592 0.005129 0.001451 0.074513 0.021683 0.100003 2 -116.085230 -1.245418 0.003904 0.001348 0.126880 0.036575 0.169002 3 -116.086422 -1.993077 0.008670 0.002605 0.179965 0.060959 0.285613 4 -116.086599 -2.104180 0.002414 0.000929 0.017235 0.005186 0.025074 ... 

Here, the energy at each step (E) is reported, together with the energy change relative to the TS energy (dE), as well as the current maximum and RMS values of the gradient and step size (max(|G|), RMS(G), max(|S|), RMS(S)). Displ. corresponds to the step size applied. 

A summary of the complete path is presented in the final table, with SDispl. representing the cumulative displacement measured from the initial TS geometry. 

--------------------------------------------------------------IRC PATH SUMMARY 

--------------------------------------------------------------All gradients are in Eh/Bohr. Step E(Eh) dE(kcal/mol) max(|G|) RMS(G) SDispl. ... 16 -116.086599 -2.104180 0.002414 0.000929 -0.679116 17 -116.086422 -1.993077 0.008670 0.002605 -0.654042 18 -116.085230 -1.245418 0.003904 0.001348 -0.368429 19 -116.084183 -0.588592 0.005129 0.001451 -0.199426 20 -116.083576 -0.207397 0.004093 0.001206 -0.099423 21 -116.083245 0.000000 0.000013 0.000007 0.000000 <= TS 22 -116.083760 -0.322844 0.008663 0.002427 0.099633 23 -116.089707 -4.054789 0.020147 0.006323 0.353134 24 -116.093141 -6.209557 0.018028 0.004999 0.486476 25 -116.097869 -9.176543 0.009863 0.002839 0.779419 26 -116.099343 -10.101456 0.026136 0.007746 1.079420 ... 

Additionally, the calculation stores the full trajectory in the _IRC_Full_trj.xyz file for further visualization. 

## **4.6.2 IRC and Isotopic Effects** 

Although ORCA allows the MEP to be obtained by solving (4.28) in nuclear Cartesian coordinates, the calculation of the IRC requires the use of mass-weighted Cartesian coordinates. This can be requested by including Follow_CoordType MassWeighted in the %irc block. 

When using mass-weighted coordinates, isotopic effects can be modeled explicitly by specifying atomic masses directly in the input file. This is done using the syntax M=value next to the atomic coordinates. For example: 

! LIBXC(B3LYP) IRC %IRC Follow_CoordType MassWeighted END * xyz 0 2 C 0.01736289893406 0.00791693702573 -0.00817401717219 M=12.0 H 1.25151793988625 0.05383618926782 -0.08163779336425 H -0.35412434554834 1.03939665056800 -0.05641939769132 H -0.27345648554559 -0.58471425182240 -0.88565362557099 H -0.22515418741629 -0.49038337416589 0.93906513372257 O 2.51620806331158 0.28090530152854 -0.01320924164059 M=16.0 H 2.49764611637833 0.97704254759821 0.67002894171676 * 

The produced output follows the same format as a standard MEP calculation; however, mass-weighted units ( _Bohr ∗ Dalton_<sup>0</sup><sup>_._5</sup> ) are used in the step size definition, as indicated in the IRC settings. 

-------------------------------------------------------------------------------Intrinsic Reaction Coordinate Calculation -------------------------------------------------------------------------------IRC Settings: Nr. of atoms .... 7 Algorithm .... LQA Coordinate system following type .... Mass-Weighted Max. no of cycles (MaxIter) .... 20 Direction .... Forward and backward Steep Lenght .... 0.150 bohr Dalton^(1/2) 

The mass-weighted cumulative displacement, measured from the initial TS geometry, is reported in the FORWARD, BACKWARD, and summary tables, as illustrated below. 

<!-- Start of picture text -->
*************************************************************<br>* FORWARD IRC *<br>*************************************************************<br>Iteration E(Eh) dE(kcal/mol) max(|G|) RMS(G) max(|S|) RMS(S) MW-Displ.<br>Convergence thresholds 0.003138 0.000300 0.000100 0.004000 0.002000<br>0 -116.083525 -0.175446 0.006247 0.001954 0.089444 0.020670 0.099703<br>1 -116.087663 -2.771785 0.022156 0.006977 0.234938 0.053268 0.253502<br>2 -116.090574 -4.598533 0.025599 0.006670 0.119600 0.027358 0.133342<br>...<br>*************************************************************<br>* BACKWARD IRC *<br>*************************************************************<br>Iteration E(Eh) dE(kcal/mol) max(|G|) RMS(G) max(|S|) RMS(S) MW-Displ.<br>Convergence thresholds 0.003138 0.000300 0.000100 0.004000 0.002000<br>0 -116.083380 -0.084590 0.004340 0.001090 0.073970 0.018644 0.097734<br>1 -116.083547 -0.189436 0.006090 0.001548 0.039931 0.011217 0.066669<br>2 -116.084024 -0.488633 0.006202 0.001629 0.073088 0.024789 0.190407<br>...<br>---------------------------------------------------------------<br>IRC PATH SUMMARY<br>---------------------------------------------------------------<br>All gradients are in Eh/Bohr.<br>Step E(Eh) dE(kcal/mol) max(|G|) RMS(G) SMW-Displ.<br>...<br>18 -116.084024 -0.488633 0.006202 0.001629 -0.354809<br>19 -116.083547 -0.189436 0.006090 0.001548 -0.164402<br>20 -116.083380 -0.084590 0.004340 0.001090 -0.097734<br>21 -116.083245 0.000000 0.000013 0.000007 0.000000 <= TS<br>22 -116.083525 -0.175446 0.006247 0.001954 0.099703<br>23 -116.087663 -2.771785 0.022156 0.006977 0.353205<br>24 -116.090574 -4.598533 0.025599 0.006670 0.486546<br>...<br><!-- End of picture text -->

## **4.6.3 Direction** 

In the previous examples, both forward and backward directions, defined in terms of the lowest-frequency mode of the provided geometry, were computed. However, ORCA allows other options to be specified in the input file. The Hessian eigenvector used to select the displacement direction can be modified using the keyword HessMode, which, as mentioned above, defaults to the lowest-frequency mode (HessMode 0). 

The displacement direction can also be controlled using the Direction keyword in the %irc block. If only one direction is desired, it can be computed by including either Direction forward or Direction backward in the %irc block. 

Additionally, Direction down can be selected to continue a downhill calculation on an unconverged IRC calculation, starting from a geometry where the gradient is not negligible. 

## **4.6.4 Method** 

The IRC implementation in ORCA allows the numerical integration of Eq. (4.28) to be carried out either by following the nuclear (mass-weighted) gradient using a steepest-descent (SD) algorithm, or by incorporating Hessian information through a Local Quadratic Approximation (LQA) method [638], which is the default option. This choice is controlled by the keyword Method (Morokuma or LQA) in the %irc block. 

### **Initial Step** 

In both the forward and backward directions, the displacement obtained from the normalized selected eigenvector is scaled by a constant factor. By default, this scaling factor is controlled by the keyword Scale_Init_Displ. Alternatively, the displacement can be estimated based on the expected energy change associated with the selected vibrational mode, assuming a zero gradient. This option is enabled by including Init_Displ DE and specifying the expected energy change with DE_Init_Displ. 

### ⚠ **Important** 

- The quality of the TS geometry is crucial for an accurate IRC calculation. If the TS is not sufficiently well-converged, resulting in a non-negligible gradient, the initial step in each direction may be inaccurate. Additionally, a non-negligible gradient may cause both directions to converge to the same final geometry. 

### **IRC Iteration Step** 

After the initial displacement, when using Direction forward, Direction backward, Direction both, or during the first step if Direction down is selected, the IRC iterations proceed according to the chosen method, either SD or LQA. Additional correction steps can be applied depending on the selected method. For the SD approach, a corrector step may be introduced, as suggested by Morokuma and coworkers [639]. In the LQA approach, a Bulirsch-Stoer (BS) correction can be used to refine the step size [640]. The relevant keywords to enable these corrections are listed in Table 4.9. Further details on the SD and LQA methods are provided in the following subsections. 

### **LQA/LQA-BS** 

Under the LQA scheme (Method LQA), each iteration proceeds through the following steps. 

First, an optimal step size is determined to perform the LQA step. For a given step size ∆ _s_ , an auxiliary step size ∆ _t_ is obtained by numerically integrating 

<!-- Start of picture text -->
ds |g ′ 2 (4.29)<br>dt = �� 0 i | 2 e− 2 λiit � 1<br>i<br><!-- End of picture text -->

This integration may reduce the selected step size ∆ _s_ , particularly for geometries close to convergence. The LQA step is then carried out as 

<!-- Start of picture text -->
x ( t ) =  x 0 +  A ( t ) g 0 (4.30)<br><!-- End of picture text -->

where the matrix _A_ ( _t_ ) is constructed from the eigenvalues and eigenvectors of the Hessian as 

<!-- Start of picture text -->
A ( t ) =  Uα ( t ) U † (4.31)<br><!-- End of picture text -->

<!-- Start of picture text -->
αii ( t ) = e−λiit − 1 (4.32)<br>λii<br><!-- End of picture text -->

If adaptive scaling is requested using Adapt_Scale_Displ true in the %irc block, the energy change resulting from the LQA step is compared with the predicted energy change. If it falls outside a predefined trust region, ∆ _s_ is readjusted and the procedure returns to the ∆ _t_ determination. This adjustment can be repeated up to ten times according to the following criteria: 

1. If ∆ _E_ <u>∆</u> _LQAE_<sup>is less than Rout or greater than 2 - Rout => ∆</sup><sup>_s_is decreased AlphaDec times.</sup> 

2. If ∆ _E_ <u>∆</u> _LQAE_<sup>is greater than Rwith and less than 2 - Rwith => ∆</sup><sup>_s_is increased by the factor AlphaInc.</sup> 

3. Otherwise the LQA step is accepted. 

### ℹ **Note** 

The value of ∆ _s_ is restricted to the range 1/64 - 16 times its initial value. ∆ _s_ also has a secondary maximum limit and cannot exceed the value specified by SZMax. 

After the LQA step is accepted, the Hessian is either computed or updated according to the method specified by LQAHess in the input file. The Hessian can be recomputed numerically at each step using LQAHess LQACalc_NumFreq, or analytically, if available in ORCA, using LQAHess LQACalc_AnFreq. Alternatively, it can be updated based on the gradient change from the previous displacement using one of several update schemes: LQACalc_RuedenbergUpdate, LQACalc_MSUpdate, LQACalc_PSBUpdate, or LQACalc_BofillUpdate (default). These options allow balancing computational cost and accuracy during the IRC iterations. 

Finally, a Bulirsch-Stoer (BS) correction can be applied following the LQA step. This correction constructs a fitted, distance-weighted interpolant of the PES based on the energy, gradient, and Hessian of both the initial and final geometries. An Euler integration of Eq. (4.28) is then performed using the number of steps specified by BSNEuler, followed by Richardson extrapolation until either the threshold BSRichThresh is reached or the maximum number of iterations BSRichMaxIter is exceeded. 

### ℹ **Note** 

- When a Bulirsch-Stoer correction is requested, part of the initial displacement may be further adjusted by includeing InitBSCorrector true in he input file. 

### **SD/Morokuma** 

Under the SD/Morokuma scheme (Method Morokuma), each iteration consists of two main steps, each of which involves multiple single-point (SP) and gradient calculations: 

1. Initial steepest descent (SD) step: 

   1. The gradient (grad0) of the starting geometry (G0) is normalized, scaled by Scale_Displ_SD, and the resulting displacement vector (SD1) is applied to G0. 

   2. Optional (if SD_ParabolicFit is true): If SD1 increases the energy, a linear search is performed along the direction of the displacement vector: 

      1. The displacement vector SD1 is scaled by 0.5 (SD2 = 0.5 x SD1) and again added to G0. 

      2. A parabolic fit for finding the displacement vector (SD3) which leads to minimal energy is carried out using the three SP energies (G0, geometry after SD1 and after SD2 step). SD3 has the same direction as SD1 and SD2, but can have a different length. 

      3. The keyword Interpolate_only controls whether the length of SD3 has to be in between 0 and the length of SD1. If that is the case, the maximum length is determined by SD1, the minimum length is zero. 

   3. At the resulting geometry G1 (G0+SD1 or G0+SD3) the gradient is calculated (grad1). 

2. Optional (if Do_SD_Corr is true): Correction to the steepest descent step: 

   1. Based on grad0 and grad1 a vector is computed which represents a correction to the first SD (SD1 or SD3) step. This correction brings the geometry closer to the IRC. 

   2. This vector is normalized, scaled by Scale_Displ_SD_Corr times the length of SD1 or SD3, and the resulting displacement vector (SDC1) is applied to G1. 

   3. Optional (if SD_Corr_ParabolicFit is true): 

      1. If the energy increases after applying step SDC1, SDC1 is scaled by 0.5 (SDC2 = 0.5 x SD1), if the energy decreases, SDC1 is scaled by 2 (SDC2 = 2 x SD1). SDC2 is then added to G1. 

      2. A parabolic fit for finding the displacement vector (SDC3) which leads to minimal energy is carried out using the three SP energies (G1, geometry after SDC1 and after SDC2 step). SDC3 has the same direction as SDC1 and SDC2, but can have a different length. 

      3. The keyword Interpolate_only controls whether the length of SDC3 has to be in between 0 and the length of SDC1. If that is the case, the maximum length is determined by SDC1, the minimum length is zero. 

   4. At the resulting geometry G2 (G1+SDC1 or G1+SDC3) the gradient is calculated (grad2). 

3. The gradient at the new geometry is checked for convergence. 

4. Optional (if Adapt_Scale_Displ is true): 

   1. If the resulting overall step size is smaller than 0.5 times Scale_Displ_SD, Scale_Displ_SD is multiplied by 0.5. 

   2. If the resulting overall step size is larger than 2 times Scale_Displ_SD, Scale_Displ_SD is multiplied by 2. 

   3. Scale_Displ_SD may not become smaller than 1/16 times the initial Scale_Displ_SD and not larger than 4 times the initial Scale_Displ_SD. 

## **4.6.5 Convergency** 

Once an IRC calculation is requested, each direction can perform a maximum of MaxIter steps until a geometry satisfying the selected convergence thresholds TOLMAXG, TOLRMSG, TOLMAXD, TOLRMSD, and TOLE is obtained. These values are defined analogously to those used in _geometry optimization_ , but IRC values are independent from the geometry optimization ones and should be specified in the %irc block. 

### ⚠ **Important** 

- Convergence criteria are computed using nuclear Cartesian coordinates, even when mass-weighted coordinates are requested. 

As in geometry optimization, IRC calculations include predefined sets of convergence defaults, summarized in Table 4.8, which follow the same criteria as Table 4.1. 

Table 4.8: Simple input keywords for IRC calculations. 

|Keyword|Description|
|---|---|
|IRC|Optimization with default convergence tolerance (Alias: NormalIRC)|
|LooseIRC|Optimization with looser convergence tolerance|
|NormalIRC|Optimization with normal convergence tolerance|
|TightIRC|Optimization with tight convergence tolerance|
|VeryTightIRC|Optimization with verytight convergence tolerance|

## **4.6.6 Options available in the %irc input block** 

Table Table 4.9 provides the complete set of options available within the %irc input block, which allow fine-tuning of the algorithm, Hessian handling, step-size control, and convergence thresholds. 

Table 4.9: %irc block input keywords. 

|Keyword|Option / Value|Description|
|---|---|---|
|Printlevel|Integer|Controls verbosity of IRC output.|
|Direction|both|Computeforwardandbackwarddirections. (default)|
||forward|Compute the “positive” direction, following the initial eigenmode of<br>the Hessian.|
||backward|Compute the “negative” direction, opposite to the initial eigenmode<br>of the Hessian.|
||down|Proceed in the downhill direction.|
|MaxIter|Integer|Maximum number of IRC steps per direction (default: 20)|
|Method|Morokuma|Use a steepest-descent algorithm to integrate Eq. (4.28).|
|||continues on next page|

Table 4.9 – continued from previous page 

|Keyword|Option / Value|Description|
|---|---|---|
||LQA|Use a local-quadratic-approximation algorithm to integrate Eq.<br>(4.28). (default)|
|Follow_CoordType|Cartesian<br>MWihtd|Use cartesian coordinates in Eq. (4.28). (default)<br>Use mass-eihted coordinates in E(428)|
||assege<br>|wg   q. ..<br> i|
|InitHess|read|Read the initial Hessian from file.|
||Calcanfreq|Compute the initial Hessian analytically (may conflict with other input|
||_|l<br>otions)|
||Calc_numfreq|p.<br>Compute the initial Hessian numerically.|
|HessMode|Integer<br>|Mode of the Hessian used for the initial displacement (default: 0).<br>|
|Hess_Filename|String|File containing the input Hessian (must be used withInitHess<br>read).|
|Init_Displ|length|Use a fixed step size for the initial displacement.|
||DE|Estimate the step size from a predicted energy change.|
|Scale_Init_Displ|Float|<br>Step size for initial displacement from TS. (default option 0.1_Bohr_<br>or_Bohr ∗Dalton_<sup>0</sup><sup>_._5 </sup>)|
|DE_Init_Displ|Float|Target energy difference for initial displacement based on provided<br>Hessian (Default: 2 mEh)|
|LQAHess|LQACalc_AnFreq|<br>Recompute the Hessian analytically after each LQA step.|
||LQACalc_NumFreq|Recompute the Hessian numerically after each LQA step.|
||LQACalc_RuedenbergUpdate|Update the Hessian using the Ruedenberg scheme after each LQA<br>|
||LQACalcMSUpdate|step.<br>Update the Hessian using the Murtagh-Sargent (SR1) scheme after|
||_|<br>each LQA step.|
||LQACalc_PSBUpdate|<br>Update the Hessian using the Powell-Symmetric-Broyden (PSB)<br>scheme after each LQA ste|
||LQACalc_BofillUpdate|p.<br>Update the Hessian using the Bofill scheme after each LQA step. (de-|
|||fault)|
|Scale_Displ_SD|Float|Initial step size for normal IRC steps (default: 0.15_Bohr_or_Bohr ∗_<br>_Dalton_<sup>0</sup><sup>_._5 </sup>)|
|Adapt_Scale_Displ|Boolean<br>|Allow automatic adjustment of Scale_Displ_SD (default: true).<br>|
|Scale_Displ_SD_Corr|Float|Scaling factor for scaling the correction step to the SD step. It is<br>multiplied by the length of the final 1st SD step (default: 0.333)|
|Do_SD_Corr|Boolean|i<br>Apply a correction to the 1st SD step onMethod Morokuma. (de-<br>fault: true)|
|SD_ParabolicFit|Boolean|Do a parabolic fit for finding an optimal SD step length onMethod<br>Morokuma. (default: true)|
|SD_Corr_ParabolicFit|Boolean|Do a parabolic fit for finding an optimal correction step length on<br>MethodMorokuma.(default:true)|
|Interpolate_only|Boolean|<br>Only allow interpolation for parabolic fit, not extrapolation on<br>MethodMorokuma.|
|TStepSize|Float|<br>Stepsize for integration of equation (4.29). (default: Gradient-based<br>adaptive).|
|NTSteps|Integer|Maximum number of integration steps for Eq. (4.29). (default10<sup>6</sup>)|
|Rout|Float|Trust radius beyond which LQA prediction is considered unreliable<br>inLQA(default 06)|
|Rwith|Float|.  .<br>Trust radius within which LQA prediction is considered really accu-<br>rate inLQA. (default 0.8)|
|AlhaInc|Float|<br>Factor to increase trust radius ionLQA(default 130)|
|p<br>AlphaDec|float|.  .<br>Factor to decrease trust radius inLQA. (default 1.50)|
|SZMax|Float|Maximum allowed step size inLQA. (default 0.3_Bohr_or_Bohr ∗_<br>_Dalton_<sup>0</sup><sup>_._5</sup>)|
|BSCorrector|Boolean|Enables the Bulirsch-Stoer (BS) corrector step after each accepted<br>LQAstep (default:false)|
|InitBSCorrector|Boolean|.<br>Applies a BS corrector step to the very first displacement from the TS.<br>RequiresMethod LQAandBSCorrector true(default: false).|
|BSLQADirThresh|Float|<br>Threshold value that triggers BS correction when<br>InitBSCorrector true.|
|BSNEuler|Integer|Number of Euler integration steps performed during the BS corrector<br>ste (default:100)|
|BSRichMaxIter|Integer|p <br>Maximum number of Richardson extrapolation iterations allowed<br>(dflt20)|
|BSRichThresh|Float|eau: <br>Convergence threshold for Richardson extrapolation (default: 10<sup>_−_6</sup>)|
|BSUpdateHG|Boolean|Iftrue, the Hessian is updated after completing a BS corrector step.|
|TolE|Float|<br>Convergence threshold for energy change (a.u.).|
|TolRMSG|Float|Convergence threshold for RMS gradient (a.u.).|
|TolMaxG|Float|Convergence threshold for maximum gradient component (a.u.).|
|TolRMSD|Float|<br>Convergence threshold for RMS displacement (a.u.).|
|TolMaxD<br>RtPfil|Float<br>Bln|Convergence threshold for maximum displacement (a.u.).<br>Str Enr (nd it driti)   in  IRCt fil|
|eporroe<br>Monitor_Internals|ooea|oe egy a s evaves vs s  a ..ouie.<br>Print upto three user-defined internal coordinates.|

continues on next page 

Table 4.9 – continued from previous page 

|Keyword|Option / Value|Description|
|---|---|---|
||{B 0 1}|(B)onds definition.|
||{A 0 1 2}|(A)ngles definition.|
||{D 0 1 2 3}|(D)ihedrals definition.|
||{I 0 1 2 3}|(I)mpropers definition.|
|end||Monitor_Internalsshould be closed with anend|

### ℹ **Note** 

- If an initial Hessian is provided, the same method and basis set used for optimization and frequency calculations should also be used for the IRC run. 

- The IRC keyword can be requested without, but also together with OptTS, ScanTS, NEB-TS, AnFreq and NumFreq keywords. 

- By default, ORCA checks whether a Hessian is available before starting the IRC. If no Hessian is specified in the %irc block and none was computed previously, a new Hessian will be calculated at the beginning of the IRC run. Analytical frequencies are requested by default; however, these may be incompatible with other keywords in the input file. In such cases, ORCA may switch to numerical frequencies automatically or abort the calculation. If the latter occurs, numerical frequencies should be explicitly requested in the input file. 

- A final trajectory (_IRC_Full_trj.xyz) is generated which contains both directions, forward and backward, by starting from one endpoint and going to the other endpoint, visualizing the entire IRC. Forward (_IRC_F_trj.xyz and _IRC_F.xyz) and backward (_IRC_B_trj.xyz and _IRC_B.xyz) trajectories and xyz files contain the IRC and the last geometry of that respective run. 

