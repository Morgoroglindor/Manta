# **8.3 More Details on Compound** 

In this part we describe “Compound” in more detail. 

## **8.3.1 Commands** 

Below is a list of all available commands available in _Compound_ 

### **—————————– AutoDeltaSCF Related —————————-** 

- AutoDeltaSCF ( _AutoDeltaSCF_ ) 

- GetNumberOfExcitations ( _AutoDeltaSCF.GetNumberOfExcitations_ ) 

- GetOccupationString ( _AutoDeltaSCF.GetOccupationString_ ) 

- IsROHFGroundState ( _AutoDeltaSCF.IsROHFGroundState_ ) 

- IsTripletGroundState ( _AutoDeltaSCF.IsTripletGroundState_ ) 

- MakeTripletConstraintStringAlpha ( _AutoDeltaSCF.MakeTripletConstraintStringAlpha_ ) 

- MakeTripletConstraintStringBeta ( _AutoDeltaSCF.MakeTripletConstraintStringBeta_ ) 

- MakeTripletOccupationStringAlpha ( _AutoDeltaSCF.MakeTripletOccupationStringAlpha_ ) 

- MakeTripletOccupationStringBeta ( _AutoDeltaSCF.MakeTripletOccupationStringBeta_ ) 

- PrintSpectrum ( _AutoDeltaSCF.PrintSpectrum_ ) 

- PrintSpectralLine ( _AutoDeltaSCF.PrintSpectralLine_ ) 

- SetInitialConfigurations ( _AutoDeltaSCF.SetInitialConfigurations_ ) 

- SetStartOfExcitedStateCalculations ( _AutoDeltaSCF.SetStartOfExcitedStateCalculations_ ) 

- TripletGetAlphaConstraintString ( _AutoDeltaSCF.TripletGetAlphaConstraintString_ ) 

- TripletGetAlphaOccupationString ( _AutoDeltaSCF.TripletGetAlphaOccupationString_ ) 

- TripletGetBetaConstraintString ( _AutoDeltaSCF.TripletGetBetaConstraintString_ ) 

- TripletGetBetaOccupationString ( _AutoDeltaSCF.TripletGetBetaOccupationString_ ) 

### **——————————— Dataset Related ——————————–** 

- Dataset( _Dataset_ ) 

- MakeReferenceFromDir( _D.MakeReferenceFromDir_ ) 

- Print( _D.Print_ ) 

### **—————————— File Handling Related —————————–** 

- CloseFile ( _CloseFile_ ) 

- OpenFile ( _OpenFile_ ) 

**——————————-** **_For_ Loop Related ——————————-** 

- Break ( _Break_ ) 

- Continue ( _Continue_ ) 

- EndFor ( _EndFor_ ) 

- For ( _For_ ) 

### **——————————– Geometry Related ——————————-** 

- Geometry( _Geometry_ ) 

- BohrToAngs( _G.BohrToAngs_ ) 

- CreateBSSE( _G.CreateBSSE_ ) 

- CreateFragments( _G.CreateFragments_ ) 

- DisplaceAtom( _G.DisplaceAtom_ ) 

- FollowNormalMode( _G.FollowNormalMode_ ) 

- GetAngle( _G.GetAngle_ ) 

- GetAtomicNumbers( _G.GetAtomicNumbers_ ) 

- GetBondDistance( _G.GetBondDistance_ ) 

- GetCartesians( _G.GetCartesians_ ) 

- GetGhostAtoms( _G.GetGhostAtoms_ ) 

- GetNumOfAtoms( _G.GetNumOfAtoms_ ) 

- MoveAtomToCenter( _G.MoveAtomToCenter_ ) 

- Read( _G.Read_ ) 

- RemoveAtoms( _G.RemoveAtoms_ ) 

- RemoveElements( _G.RemoveElements_ ) 

- WriteXYZFile( _G.WriteXYZFile_ ) 

### **——————————– GΟΑΤ Related ——————————-** 

- GOAT( _GOAT_ ) 

- Get_Energy ( _Goat.Get_Energy_ ) 

- Get_Num_Of_Geometries ( _Goat.Get_Num_Of_Geometries_ ) 

- ParseEensembleFfile ( _Goat.ParseEnsembleFile_ ) 

- Set_Basename ( _Goat.Set_Basename_ ) 

- Print ( _Goat.Print_ ) 

- WriteXYZFile ( _Goat.WriteXYZFile_ ) 

**——————————** **_If_ block Related ——————————** 

- If ( _If_ ) 

### **—————————- Linear Algebra Related —————————-** 

- Diagonalize( _Diagonalize_ ) 

- InvertMatrix( _InvertMatrix_ ) 

- Mat_p_Mat( _Mat_p_Mat_ ) 

- Mat_x_Mat( _Mat_x_Mat_ ) 

- Mat_x_Scal( _Mat_x_Scal_ ) 

### **————————— ORCA calculation Related —————————** 

- Basenames( _Basenames_ ) 

- ReadMOs( _ReadMOs_ ) 

### **—————————– Program flow Related —————————–** 

- Abort ( _Abort_ ) 

- End ( _End_ ) 

- EndRun ( _EndRun_ ) 

- GoTo ( _GoTo_ ) 

### **————————— Property File Related —————————-** 

- GetNumOfInstances( _GetNumOfInstances_ ) 

- ReadProperty( _ReadProperty_ ) 

### **————————– String Handling Related ————————–** 

- GetBasename ( _S.GetBasename_ ) 

- GetChar ( _S.GetChar_ ) 

- GetSuffix ( _S.GetSuffix_ ) 

- Print ( _Print_ ) 

- Write2File ( _Write2File_ ) 

- Write2String ( _Write2String_ ) 

### **——————————— Step Related ———————————** 

- & ( _&_ ) 

- Alias ( _Alias_ ) 

### **—————————– Timer Related ————————————** 

- Timer ( _Timer_ ) 

- Last ( _T.Last_ ) 

- Reset ( _T.Reset_ ) 

- Start ( _T.Start_ ) 

- Stop ( _T.Stop_ ) 

- Total ( _T.Total_ ) 

### **————————— Variables Related ———————————-** 

- Variables ( _Variables - General_ ) 

- Variables - Assignment ( _Variables - Assignment_ ) 

- Variables - Declaration ( _Variables - Declaration_ ) 

- Variables - Functions ( _Variables - Functions_ ) 

- Variable - With ( _With_ ) 

- GetBool() _V.GetBool()_ 

- GetDim1() _V.GetDim1()_ 

- GetDim2() _V.GetDim2()_ 

- GetDouble() _V.GetDouble()_ 

- GetInteger() _V.GetInteger()_ 

- GetSize() _V.GetSize()_ 

- GetString() _V.GetString()_ 

- PrintMatrix() _V.PrintMatrix()_ 

- Write2File ( _Write2File_ ) 

- Write2String ( _Write2String_ ) 

### **&** 

The _&_ symbol has a special meaning in the compound block. Using this symbol inside the _NewStep_ - _StepEnd_ block the user can use variables that are defined outside the block. Both string and numerical variables are allowed. 

### **Syntax:** 

**&{** **_variable_ }** 

### **Example** 

_# -------------------------------------------# This script checks the options for the # '&' symbol # --------------------------------------------_ %Compound Variable method = "BP86"; #string variable' Variable basis = "def2-TZVP def2/J"; Variable name = "base"; Variable number = 0; #integer variable Variable distance = 0.8; #double variable New_step ! &{method} &{basis} TightSCF %base "&{name}_&{number}" #combination of variables *xyz 0 1 H 0.0 0.0 0.0 H 0.0 0.0 &{distance} * Step_End # -----------------------------------------# Add some printing # -----------------------------------------print("SUMMARY OF VARIABLES\n"); print("Method: %s\n", method); print("Basis: %s\n", basis); print("Name: %s\n", name); print("Number: %d\n", number); print("Distance: %.2lf\n", distance); End 

### **Abort** 

_Abort_ is used when the user wants to exit the program instantly. **Syntax:** Abort; **or alternatively:** Abort 

**Example:** 

%Compound for i from 0 to 4 do print("i: %d\n", i); if (i=2) then abort; endif endfor End 

### **Alias** 

_Alias_ is used to replace an integer number with a more representative string. It is useful when one performs more than one calculations and the step numbers become too complicated to evaluate. In this case using Alias_Step after the Step_End command will connect the preceeding calculation step number with the provided name. 

**Syntax:** Alias _name_ ; **or alternatively:** Alias _name_ **Example:** 

_# ---------------------------------# This script checks 'alias' keyword # ----------------------------------_ Variable numOfSteps = 20; Variable Range = 4.0; Variable distStart = 0.4; Variable Step = Range/numOfSteps; Variable distance; Variable Energies[numOfSteps]; Variable simpleInput = "BP86 def2-SVP def2/J"; For index from 0 to numOfSteps-1 Do Distance = distStart+ index*Step; New_Step !&{simpleInput} *xyz 0 1 H 0.0 0.0 0.0 H 0.0 0.0 &{Distance} * Step_End Alias currStep; print("Current step: %d\n", currStep); Read Energies[index] = JOB_INFO_TOTAL_EN[currStep]; EndFor print("--------------------------------------\n"); print(" Compound Printing \n"); print("%s %12s %16s \n","Step", "Distance", "Energy"); print("--------------------------------------\n"); For index from 0 to numOfSteps - 1 Do Distance = distStart + index*Step; print("%4d %12.4lf %16.8lf \n", index, Distance, Energies[index]); 

EndFor End 

ℹ **Note** 

For the **Alias** command the final ‘;’ is optional. 

### **AutoDeltaSCF** 

Since DeltaSCF calculations are state-specific, the calculation of a DeltaSCF one-photon absorption spectrum requires setting up at least one DeltaSCF calculation per spectral line, which quickly adds up to a large amount of setup work. _Compound_ features _AutoDeltaSCF_ objects with which this task can be automized. 

_AutoDeltaSCF_ objects are created with an explicit declaration: 

### **Syntax:** 

AutoDeltaSCF myAutoDeltaSCF; 

In this declaration, additional settings can be passed to the _AutoDeltaSCF_ object, which are necessary for using spin purification or a spin-restricted open-shell (ROHF) formalism. 

### **Syntax:** 

AutoDeltaSCF myAutoDeltaSCF(SpinPurification = true) _# Set up for spin purification_ AutoDeltaSCF myAutoDeltaSCF(AutoDeltaSCFROHF = true) _# Set up for ROHF_ 

_AutoDeltaSCF_ objects have the following functionalities: 

- AutoDeltaSCF ( _AutoDeltaSCF_ ) 

- GetNumberOfExcitations ( _AutoDeltaSCF.GetNumberOfExcitations_ ) 

- GetOccupationString ( _AutoDeltaSCF.GetOccupationString_ ) 

- IsROHFGroundState ( _AutoDeltaSCF.IsROHFGroundState_ ) 

- IsTripletGroundState ( _AutoDeltaSCF.IsTripletGroundState_ ) 

- MakeTripletConstraintStringAlpha ( _AutoDeltaSCF.MakeTripletConstraintStringAlpha_ ) 

- MakeTripletConstraintStringBeta ( _AutoDeltaSCF.MakeTripletConstraintStringBeta_ ) 

- MakeTripletOccupationStringAlpha ( _AutoDeltaSCF.MakeTripletOccupationStringAlpha_ ) 

- MakeTripletOccupationStringBeta ( _AutoDeltaSCF.MakeTripletOccupationStringBeta_ ) 

- PrintSpectrum ( _AutoDeltaSCF.PrintSpectrum_ ) 

- PrintSpectralLine ( _AutoDeltaSCF.PrintSpectralLine_ ) 

- SetInitialConfigurations ( _AutoDeltaSCF.SetInitialConfigurations_ ) 

- SetStartOfExcitedStateCalculations ( _AutoDeltaSCF.SetStartOfExcitedStateCalculations_ ) 

- TripletGetAlphaConstraintString ( _AutoDeltaSCF.TripletGetAlphaConstraintString_ ) 

- TripletGetAlphaOccupationString ( _AutoDeltaSCF.TripletGetAlphaOccupationString_ ) 

- TripletGetBetaConstraintString ( _AutoDeltaSCF.TripletGetBetaConstraintString_ ) 

- TripletGetBetaOccupationString ( _AutoDeltaSCF.TripletGetBetaOccupationString_ ) 

In the following example, the ground and HOMO-LUMO excited states of a molecule are evaluated. 

### **Example:** 

_# Example for the usage of AutoDeltaSCF objects in compound_ %Compound variable vInputXYZ = "inp.xyz"; variable vMultiplicity = "1"; variable vCharge = "0"; variable vSolvent = ""; variable vSpinRestriction = "UKS"; variable vMethod = "PBE"; variable vBasis = "def2-SVP"; variable vNRoots = 1; Print("\nStarting ground state calculation.\n"); New_Step ! &{vSpinRestriction} &{vMethod} &{vBasis} KeepInts *xyzfile &{vCharge} &{vMultiplicity} &{vInputXYZ} Step_End Alias aGSStep; # Ground state step variable GroundStateEnergy; Read GroundStateEnergy = JOB_INFO_TOTAL_EN[aGSStep]; variable vOccStr; # Occupation string AutoDeltaSCF DSCF; # AutoDeltaSCF variable DSCF.SetInitialConfigurations(StepID = aGSStep, AutoDeltaSCFNRoots = vNRoots); DSCF.SetStartOfExcitedStateCalculations(StepID = aGSStep); variable vExE; # Excited state energy Print("\nPerforming excited state calculation."); ReadMOs(aGSStep); vOccStr = DSCF.GetOccupationString(ExcitationID = 1); New_Step ! &{vSpinRestriction} &{vMethod} &{vBasis} DeltaSCF FRSOSCF %scf AlphaConf &{vOccStr} DoMOM 0 end Step_End Alias aExcitedStateStep; Read vExE = JOB_INFO_TOTAL_EN[aExcitedStateStep]; Print("Initial occupation: %s; Final energy: %21.16lf\n", vOccStr, vExE); End 

In this calculation, the singly excited HOMO->LUMO DeltaSCF state breaks the spin symmetry. This is a general property of singly excited DeltaSCF states in a UHF formalism, and the resulting properties need to be corrected. This is done by applying spin purification to all relevant properties. To do so, the corresponding DeltaSCF triplet excitation has to be evaluated in addition to each singlet (or better mixed-spin) excitation. If spin purification is used, triplet transitions are automatically available in the spectrum. Spin purified DeltaSCF spectra can be calculated automatically with _AutoDeltaSCF_ , as shown in this example: _Spin-purified spectrum_ 

To avoid breaking the spin symmetry in the construction of the DeltaSCF wave function and having to correct all properties _a posteriori_ , a single-configuration-state-function formalism can be adopted using ROHF. In this case, pure singlet wave functions are obtained for the singly excited DeltaSCF states, which can be used without further action. Triplet transitions can additionally be evaluated and added to the spectrum. ROHF DeltaSCF spectra can be calculated automatically with _AutoDeltaSCF_ , as shown in this example: _ROHF spectrum_ 

If point group symmetry is to be used in the _AutoDeltaSCF_ spectrum, point group symmetry must be used in all spectral line calculation steps. 

Currently, the spin-restricted open-shell formalism is limited to ROHF. ROKS may become available in the future. 

### **AutoDeltaSCF.GetNumberOfExcitations** 

### **Syntax:** 

res = myAutoDeltaSCF.GetNumberOfExcitations() 

### Where: 

res: An integer **with** the number of excitations to be calculated. 

myAutoDeltaSCF: An AutoDeltaSCF variable on which SetInitialConfigurations has already been called. 

### **Example:** 

See example in _AutoDeltaSCF_ . 

### **AutoDeltaSCF.GetOccupationString** 

### **Syntax:** 

res = myAutoDeltaSCF.GetOccupationString(ExcitationID = myExcitationID) 

### Where: 

res: A string containing the occupation numbers around the HOMO **and** LUMO **for** the single excitation corresponding to myExcitationID. 

myExcitationID: The ID of the excitation. 

myAutoDeltaSCF: An AutoDeltaSCF variable on which SetInitialConfigurations has already been called. 

### **Example:** 

See example in _AutoDeltaSCF_ 

### **AutoDeltaSCF.IsROHFGroundState** 

### **Syntax:** 

res = myAutoDeltaSCF.IsROHFGroundState(ExcitationID = myExcitationID) 

### Where: 

res: A Boolean indicating whether the DeltaSCF excited ROHF state calculation (singlet **or** triplet) **with** the ID *myExcitationID* corresponds to a calculation of the ROHF ground state (singlet **or** triplet). 

myAutoDeltaSCF: An AutoDeltaSCF variable on which SetInitialConfigurations has already been called. 

### **Example:** 

See example in _ROHF spectrum_ 

### **AutoDeltaSCF.IsTripletGroundState** 

### **Syntax:** 

res = myAutoDeltaSCF.IsTripletGroundState(ExcitationID = myExcitationID) 

Where: 

res: A Boolean indicating whether the DeltaSCF excited triplet state calculation **with** the ID myExcitationID corresponds to a calculation of the triplet ground state. 

myAutoDeltaSCF: An AutoDeltaSCF variable on which SetInitialConfigurations has already been called. 

### **Example:** 

See example in _Spin-purified spectrum_ 

### **AutoDeltaSCF.MakeTripletConstraintStringAlpha** 

### **Syntax:** 

res = myAutoDeltaSCF.MakeTripletConstraintStringAlpha(myOccupationString) 

### Where: 

res: The AlphaConstr constraint string of the triplet excitation corresponding to myOccupationString. 

myAutoDeltaSCF: An AutoDeltaSCF variable on which SetInitialConfigurations has already been called. 

myOccupationString: The AlphaConf occupation number string of the spin-mixed excitation. 

### **Example:** 

See example in _Spin-purified spectral line_ 

### **AutoDeltaSCF.MakeTripletConstraintStringBeta** 

### **Syntax:** 

res = myAutoDeltaSCF.MakeTripletConstraintStringBeta(myOccupationString) 

### Where: 

res: The BetaConstr constraint string of the triplet excitation corresponding to myOccupationString. 

MyAutoDeltaSCF: An AutoDeltaSCF variable on which SetInitialConfigurations has already been called. 

myOccupationString: The AlphaConf occupation number string of the spin-mixed excitation. 

### **Example:** 

See example in _Spin-purified spectral line_ 

### **AutoDeltaSCF.MakeTripletOccupationStringAlpha** 

### **Syntax:** 

res = myAutoDeltaSCF.MakeTripletOccupationStringAlpha(myOccupationString) 

### Where: 

res: The AlphaConf occupation number string of the triplet excitation corresponding to myOccupationString. 

MyAutoDeltaSCF: An AutoDeltaSCF variable on which SetInitialConfigurations has already been 

called. 

myOccupationString: The AlphaConf occupation number string of the spin-mixed excitation. 

### **Example:** 

See example in _Spin-purified spectral line_ 

### **AutoDeltaSCF.MakeTripletOccupationStringBeta** 

### **Syntax:** 

res = myAutoDeltaSCF.MakeTripletOccupationStringBeta(myOccupationString) 

### Where: 

res: The BetaConf occupation number string of the triplet excitation corresponding to myOccupationString. 

MyAutoDeltaSCF: An AutoDeltaSCF variable on which SetInitialConfigurations has already been called. 

myOccupationString: The AlphaConf occupation number string of the spin-mixed excitation. 

### **Example:** 

See example in _Spin-purified spectral line_ 

### **AutoDeltaSCF.PrintSpectrum** 

### **Syntax:** 

myAutoDeltaSCF.PrintSpectrum(PrintROHFTriplets = false, PrintGMH = false) 

### Where: 

myAutoDeltaSCF: An AutoDeltaSCF variable on which SetInitialConfigurations **and** SetStartOfExcitedStateCalculations have already been called. All DeltaSCF calculations must already have been performed. 

PrintROHFTriplets: Whether triplet transitions should be printed **in** ROHF (default: false). If true, the triplet DeltaSCF calculations are assumed to follow their corresponding singlet calculations directly, such that every second calculation **is** a triplet calculations. In simple mixed-spin AutoDeltaSCF calculations, triplet transitions cannot be printed, **as if** they are calculated, spin purification should be applied. If spin purification **is** applied, the triplet transitions are always printed. 

PrintGMH: Whether to evaluate **and** print generalized Mulliken-Hush diabatic couplings **for** all excited electronic states **with** respect to the ground state. 

### **Example:** 

See examples in _AutoDeltaSCF_ 

### **AutoDeltaSCF.PrintSpectralLine** 

Prints a spectrum containing a single specified spectral line. 

### **Syntax:** 

myAutoDeltaSCF.PrintSpectralLine( OccupationString = myOccupationString, PrintROHFTriplets = false, PrintGMH = false) 

### Where: 

myAutoDeltaSCF: An AutoDeltaSCF variable on which SetInitialConfigurations **and** SetStartOfExcitedStateCalculations have already been called. All DeltaSCF calculations must already have been performed. myOccupationString: The chosen spin-mixed *AlphaConf* occupation number string corresponding to the excitation. PrintROHFTriplets: Whether triplet transitions should be printed **in** ROHF (default: false). If true, the triplet DeltaSCF calculations are assumed to follow their corresponding singlet calculations directly, such that every second calculation **is** a triplet calculations. In simple mixed-spin AutoDeltaSCF calculations, triplet transitions cannot be printed, **as if** they are calculated, spin purification should be applied. If spin purification **is** applied, the triplet transitions are always printed. 

PrintGMH: Whether to evaluate **and** print generalized Mulliken-Hush diabatic couplings **for** all excited electronic states **with** respect to the ground state. 

### **Example:** 

See examples in _AutoDeltaSCF_ 

### **AutoDeltaSCF.SetInitialConfigurations** 

The function _SetInitialConfigurations_ sets the number of DeltaSCF excited states to be evaluated as well as their initial configurations. The ground state SCF calculation must have been performed already and the corresponding _Compound_ step ID available. 

### **Syntax:** 

myAutoDeltaSCF.SetInitialConfigurations( StepID = myGroundStateStepID, AutoDeltaSCFNRoots = myNRoots) myAutoDeltaSCF.SetInitialConfigurations( StepID = myGroundStateStepID, EnergyInterval = myEnergyInterval) 

### Where: 

myGroundStateStepID: The ID of the ground state SCF calculation Compound step. myNRoots: Number of roots/excitations to target. The initial configurations are generated **for** single excitations **in** order of increasing energy difference between the occupied **and** virtual orbital until the requested number **is** reached. myEnergyInterval: Maximum allowed orbital energy difference. All initial configurations are generated **for** single excitations **with** an energy difference between the occupied **and** virtual orbital below this value. 

Exactly one of the keywords _AutoDeltaSCFNRoots_ or _EnergyInterval_ has to be specified, as the keywords can be in conflict if specified simultaneously. 

### **Example:** 

See example in _AutoDeltaSCF_ 

### **AutoDeltaSCF.SetStartOfExcitedStateCalculations** 

### **Syntax:** 

myAutoDeltaSCF.SetStartOfExcitedStateCalculations(StepID = myGroundStateStep) 

Where: 

myGroundStateStep: The ID of the ground state SCF calculation Compound step. 

myAutoDeltaSCF: An AutoDeltaSCF variable. 

### **Example:** 

See examples in _AutoDeltaSCF_ 

### **AutoDeltaSCF.TripletGetAlphaConstraintString** 

### **Syntax:** 

res = myAutoDeltaSCF.TripletGetAlphaConstraintString(ExcitationID = myExcitationID) 

### Where: 

res: A string containing the freeze- **and** -release constrained orbital indices **in** the alpha spin channel **for** the triplet excitation corresponding to the single excitation corresponding to myExcitationID. 

myExcitationID: The ID of the excitation. 

myAutoDeltaSCF: An AutoDeltaSCF variable on which SetInitialConfigurations has already been called. 

### **Example:** 

See example in _Spin-purified spectrum_ 

### **AutoDeltaSCF.TripletGetAlphaOccupationString** 

### **Syntax:** 

res = myAutoDeltaSCF.TripletGetAlphaOccupationString(ExcitationID = myExcitationID) 

### Where: 

res: A string containing the alpha occupation numbers around the HOMO **and** LUMO **for** the triplet excitation corresponding to the single excitation corresponding to myExcitationID. 

myExcitationID: The ID of the excitation. 

myAutoDeltaSCF: An AutoDeltaSCF variable on which SetInitialConfigurations has already been called. 

### **Example:** 

See example in _Spin-purified spectrum_ 

### **AutoDeltaSCF.TripletGetBetaConstraintString** 

### **Syntax:** 

res = myAutoDeltaSCF.TripletGetBetaConstraintString(ExcitationID = myExcitationID) 

### Where: 

res: A string containing the freeze- **and** -release constrained orbital indices **in** the beta spin channel **for** the triplet excitation corresponding to the single excitation corresponding to myExcitationID. 

myExcitationID: The ID of the excitation. 

myAutoDeltaSCF: An AutoDeltaSCF variable on which SetInitialConfigurations has already been called. 

### **Example:** 

See example in _Spin-purified spectrum_ 

### **AutoDeltaSCF.TripletGetBetaOccupationString** 

### **Syntax:** 

res = myAutoDeltaSCF.TripletGetBetaOccupationString(ExcitationID = myExcitationID) 

### Where: 

res: A string containing the beta occupation numbers around the HOMO **and** LUMO **for** the triplet excitation corresponding to the single excitation corresponding to myExcitationID. 

myExcitationID: The ID of the excitation. myAutoDeltaSCF: An AutoDeltaSCF variable on which SetInitialConfigurations has already been called. 

### **Example:** 

See example in _Spin-purified spectrum_ 

### **Basenames** 

_Basenames_ in a variable that is automatically created in _Compound_ everytime a _NewStep_ is used and it holds the name of this step. It can be used to recover this name during running of a calculation. It practically is a vector were value zero corresponds to the main calculation before any _new_step_ command. 

### **Example:** 

*xyz 0 1 H 0.0 0.0 0.0 H 0.0 0.0 0.8 * %Compound new_step !BP86 step_end alias lala; print("Basaenames[0]: %s\n", basenames[0]); print("Basaenames[1]: %s\n", basenames[lala]); End 

### **Break** 

_Break_ can be used inside a _For_ loop (see (see _For_ )) when one needs to break the loop under certain conditions. The syntax is the following: 

### **Syntax:** 

_For variable From Start value To End value Do commands_ **break ;** _commands EndFor;_ 

**NOTE** both versions _break_ and _break;_ are legal. 

What break actually does is to set the running index of the loop to the last allowed value and then jump to the _EndFor_ (see _EndFor_ )). 

### **Example:** 

_# # This a script to check Compound 'break' command #_ %Compound print(" Test for 'break'\n"); print(" It should print 0, 1 and 2\n"); for i from 0 to 6 Do if (2*i > 4) then break endIF print("index: %d\n", i); EndFor print("Continued outside the 'for' loop\n"); End 

### **CloseFile** 

When a file is opened in _Compound_ using the _openFile_ command (see _OpenFile_ ), then it must be closed using the _closeFile_ command. 

### **Syntax:** 

_closeFile_ (file); 

_file_ is the file pointer created from the _openFile_ command. For an example see paragraph _OpenFile_ . 

### **Continue** 

_Continue_ can be used inside a _For_ loop (see (see _For_ )) when one needs to skip the current step of the loop and proceed to the next one. The syntax is the following: 

### **Syntax:** 

_For variable From Start value To End value Do commands_ **continue ;** _commands EndFor;_ 

**NOTE** both versions _continue_ and _continue;_ are legal. 

What continue actually does is to jump to the _EndFor_ (see _EndFor_ )). 

### **Example:** 

_# ----------------------------------------------------# This is a script to check Compound 'continue' command # ----------------------------------------------------_ %Compound print(" Test for 'continue'\n"); print(" It should print 0, 1, 2 and 4\n"); for i from 0 to 4 Do if ( i=3) then continue; endIf print("index: %d\n", i); EndFor End 

### **Dataset** 

In _Compound_ we have _Dataset_ objects. These objects can be treated like normal variables of type ‘ _compDataset_ ’. An important difference between normal variables and _Dataset_ variables is the declaration. Instead of the normal: 

Variable x; 

we excplicitly have to declare that this is a dataset. So the syntax for a dataset declaration is: 

**Syntax:** 

Dataset mySet; 

**NOTE** in the case of datasets we do not allow multiple dataset declarations per line. 

Below is a list of functions that work on _Dataset_ . 

- MakeReferenceFromDir( _D.MakeReferenceFromDir_ ) 

- Print( _D.Print_ ) 

In addition, the following functions are available. The setter/getter functions read or change one attribute of the dataset and are used as _mySet.SetAttributeName(value);_ and _value = mySet.GetAttributeName();_ respectively. 

Table 8.1: Dataset functions. 

|Function|Description|
|---|---|
|SetSetName/GetSetName|Name of the dataset.|
|SetSource/GetSource|Source (e.g. literature reference) of the dataset.<br>i|
|SetRefFile/GetRefFile|Name of the JSON reference file of the dataset.|
|SetRunCMPFile/<br>GetRunCMPFile|Name of the_.cmp_method file used to run the calculations of the dataset.|
|SetReadCMPFile/|Name of the_.cmp_method file used to read back the results of the dataset.|
|GetReadCMPFile||
|SetRunCommand/<br>GetRunCommand|Command used to run the calculations of the dataset.|
|SetIsPredefined/<br>GetIsPredefined|Whether the dataset is a predefined one.|
|SetSuperset/GetSuperset|Name of a superset this dataset belongs to.|
|SetORCAHeadDir/<br>GetORCAHeadDir|Head directory of ORCA used for the dataset runs.|
|SetORCADatasetDir/|Directory where the datasets are stored.|
|GetORCADatasetDir||
|SetGeometriesDir/<br>GetGeometriesDir|Directory that contains the geometries of the dataset.|
|SetResultsDir/|Directory where the results of the dataset runs are stored.|
|GetResultsDir||
|SetReadProperty/<br>GetReadProperty|Property alias that is read back from the calculations.|
|SetStep/GetStep|Step number associated with the dataset.|
|GetMolecule<br>/|Access to the molecules of the dataset and their number.|
|GetNumOfMolecules||
|GetReaction<br>/|Access to the reactions of the dataset and their number.|
|GetNumOfReactions||
|GetSPValue<br>/|Reference value of a single-point calculation / of a reaction.|
|GetReactionValue||
|GetCharges/GetCharge|Charges of the dataset molecules.|
|GetMultiplicities/|Multiplicities of the dataset molecules.|
|GetMultiplicity||
|ReadReferenceFile|Reads the JSON reference file of the dataset (see the example in the<br>_D.MakeReferenceFromDir_section).|
|RunORCA|Runs all (or the selected) calculations of the dataset, using the_.cmp_method<br>file.|
|ReadORCA|Reads back the results of the dataset calculations.|
|GatherResults|Collects the results of the dataset calculations into the reference file.|

### **Example:** 

_# ---------------------------------------------------# This is an example script for dataset definition # -----------------------------------------------------_ %Compound dataset mySet; mySet.Print(); End 

### **D.MakeReferenceFromDir** 

_MakeReferenceFromDir_ command acts on a dataset object (see _Dataset_ ). It creates a json reference file based on the *xyz files of the current folder. **NOTE** By default all charges and multplicities will be set to 0 and 1 respectively. 

### **Syntax:** 

_mySet.MakeReferenceFromDir(dirName);_ 

Where: 

- _mySet_ is a dataset object that is already declared 

- _dirName_ The name of a directory that should contain some xyz files. 

### **Example:** 

%Compound # -----------------------------------# This is a compound script that will # check dataset.MakeReferenceFromDir # function # NOTE: The script assumes that some # xyz files rest in the current # directory # -----------------------------------# First some definitions Variable name = "mySet"; Variable numOfMolecules = 0; dataset mySet; Variable myDir="./"; mySet.MakeReferenceFromDir(myDir); mySet.ReadReferenceFile(); mySet.Print(); End 

### **D.Print** 

_Print_ command acts on a dataset object (see _Dataset_ ). It prints all details of the specific dataset object. 

### **Syntax:** 

_mySet.Print();_ 

Where: 

- _mySet_ is a dataset object that is already declared 

### **Example:** 

_# ---------------------------------------------------# This is an example script for dataset definition # -----------------------------------------------------_ %Compound dataset mySet; mySet.Print(); End 

### **Diagonalize** 

_Compound_ can peform matrix algebraic operations, one of the available algebraic operation is matrix diagonalization. Be carefull that the matrix, that is to be diagonalized, **must be** a square symmetric matrix. It is also important to remember that only the upper triangle part of the matrix will be used for the diagonalization. If everything proceeds smoothly then the function will return the eigenvectors and eigenvalues of the matrix. 

### **Syntax:** 

_A.Diagonalize(eigenValues, eigenVectors);_ 

Where: 

- _A:_ The matrix to be diagonalized. 

- _eigenValues:_ The vector with the eigenvalues 

- _eigenVectors:_ The square matrix with the eigenvectros of the initial matrix. 

### **Example:** 

_# ---------------------------------------------------# This is an example script for diagonalization # -----------------------------------------------------_ %Compound Variable Dim=3; Variable A[Dim][Dim]; Variable eigenVal; Variable eigenVec; for i from 0 to Dim-1 Do for j from 0 to Dim-1 Do if (i<=j) then A[i][j] = i+j+1; else A[i][j] = A[j][i]; EndIf EndFor EndFor A.Diagonalize(eigenVal, eigenVec); A.PrintMatrix(); eigenVal.PrintMatrix(); eigenVec.PrintMatrix(); End 

### **DoNotRunStep** 

_DoNotRunStep_ is placed inside a _New_Step - Step_End_ block (see _NewStep_ ) and prevents the step from being submitted as a normal job. The input for the step is still fully prepared (variables substituted, files written) but the actual ORCA run is skipped. This is meant to be used in combination with the _ORCAFunctions_ class (see _ORCAFunctions_ ), with which the user can run individual parts of a calculation manually. 

### **Syntax:** 

DoNotRunStep; 

### **Example:** 

_# -----------------------------------------------------------------# Prepare a step but do not run it. It can be driven manually # with the ORCAFunctions class (see the ORCAFunctions section). # ------------------------------------------------------------------_ %Compound New_Step DoNotRunStep; ! B3LYP def2-SVP TightSCF *xyz 0 1 H 0.0 0.0 0.0 H 0.0 0.0 0.8 * Step_End ORCAFunctions.ORCA_SinglePoint(0); End 

### **End** 

_End_ is the final command each compound script must have (unless there is an _EndRun_ command (see _EndRun_ )). After _Compound_ executes what is written in the script then it passes control again to normal ORCA input reading. ORCA will continue analyze the input that rests after the _Compound_ part but it will not run any calculation. 

### **EndRun** 

#EndRun* is an alternative to the _End_ command (see _EndRun_ ) for ending the execution of a _Compound_ script. The difference between _end_ and _EndRun_ is that _EndRun_ ignores everything after the _Compound_ block. This makes it even easier to use _Compound_ as a full workflow run. 

### **EndFor** 

All _For_ loops (see _For_ ) must finish with _EndFor_ . The syntax and an example is shown in the _For_ section (see _For_ ). 

**NOTE** For _EndFor_ both _EndFor_ and _EndFor;_ are possible. 

### **For** 

_For_ loops are used to perform repetitive tasks. The syntax is the following: 

### **Syntax:** 

**For** _variable_ **From** _Start value_ **To** _End value_ **Do** 

_commands_ 

### **EndFor** or **EndFor;** 

_Variable_ should be a variable name not previously defined. _Start value_ and _End value_ should be integers defining the start and end value of the _variable_ . _Start value_ and _End value_ can be numbers, predefined variables or functions of previously defined variables. The only requirement is that they should be **integers** . Keep in mind that the loop will be performed from the first value to the _End value_ , including the _End value_ . 

### **Example:** 

_# --------------------------------------# This is a script to check 'for' loops # --------------------------------------# --------------------------------# Some necessary initial definitions # ----------------------------------_ Variable x = {0.0, 1.0, 2.0, 3.0, 4.0}; Variable f; Variable loopStart; Variable upLimit; _# ----------------------------------# Case 1. # Constant Start / Constant End # -----------------------------------_ print(" -------------Case 1 --------------\n"); print(" Constant Start / Constant End \n"); print(" f = index*x[index] \n"); print( " for index from 0 to 4 Do \n"); print(" -------------------------------------\n"); for index from 0 to 4 Do f = index*x[index]; print("Index: %3d x[index]: %.2lf f: %.2lf\n", index, x[index], f); EndFor loopStart = 0; upLimit = 4; print(" -------------Case 2 --------------\n"); print(" Variable Start / Variable End \n"); print(" f = index*x[index] \n"); print( " for index from loopStart to upLimit Do\n"); print(" -------------------------------------\n"); for index from loopStart to upLimit Do 

f = index*x[index]; print("Index: %3d x[index]: %.2lf f: %.2lf\n", index, x[index], f); EndFor loopStart = 1; upLimit = 3; print(" -------------Case 3 -------------\n"); print(" function Start / function End \n"); print(" f = index*x[index] \n"); print( " for index from start-1 to upLimit+1 Do\n"); print(" ------------------------------------\n"); for index from loopStart-1 to upLimit+1 Do f = index*x[index]; print("Index: %3d x[index]: %.2lf f: %.2lf\n", index, x[index], f); EndFor End 

### **Geometry** 

In _Compound_ we have _Geometry_ objects. These objects can be treated like normal variables of type ‘ _compGeometry_ ’. An important difference between normal variables and _Geometry_ variables is the declaration. Instead of the normal: 

Variable myGeom; 

we excplicitly have to declare that this is a geometry. So the syntax for a geometry declaration is: 

### **Syntax:** 

Geometry myGeom; Geometry myGeom1, myGeom2; 

Using the second definition one can define two geometry objects in the same line. 

Below is a list of functions that work on _Geometry_ objects. 

- BohrToAngs( _G.BohrToAngs_ ) 

- CreateBSSE ( _G.CreateBSSE_ ) 

- CreateFragments( _G.CreateFragments_ ) 

- DisplaceAtom( _G.DisplaceAtom_ ) 

- FollowNormalMode ( _G.FollowNormalMode_ ) 

- GetAngle( _G.GetAngle_ ) 

- GetAtomicNumbers( _G.GetAtomicNumbers_ ) 

- GetBondDistance( _G.GetBondDistance_ ) 

- GetCartesians( _G.GetCartesians_ ) 

- GetGhostAtoms( _G.GetGhostAtoms_ ) 

- GetNumOfAtoms( _G.GetNumOfAtoms_ ) 

- MoveAtomToCenter( _G.MoveAtomToCenter_ ) 

- Read( _G.Read_ ) 

- RemoveAtoms( _G.RemoveAtoms_ ) 

- RemoveElements( _G.RemoveElements_ ) 

- WriteXYZFile( _G.WriteXYZFile_ ) 

### **G.BohrToAngs** 

_BohrToAngs_ command acts on a geometry object (see see _Geometry_ ). It will transform the geometry of the loaded geometry object from Bohr to Angstroms. Practically it will just multiply the coordinates with the factor _0.529177249_ . 

### **Syntax:** 

_myGeom.BohrToAngs();_ 

Where: 

- _myGeom_ is a geometry object that already contains a geometry 

### **Example:** 

_# ---------------------------------------------------# This is a script to check the BohrToAngs function # -----------------------------------------------------_ *xyz 0 1 O -1.69296787 -0.05579265 0.00556629 H -2.01296504 0.84704339 -0.01586469 H -0.73325076 0.04238910 0.00084302 * %Compound Geometry myGeom; Variable CC; New_Step !BP86 Step_End myGeom.Read(); myGeom.BohrToAngs(); CC = myGeom.GetCartesians(); CC.PrintMatrix(); End 

### **G.CreateBSSE** 

_CreateBSSE_ command acts on a geometry object (see see _Geometry_ ). In the case that the geometry object contains _ghost_ atoms then _CreateBSSE_ will create five new files: 

- myFilename_FragmentA.xyz 

- myFilename_MonomerA.xyz 

- myFilename_FragmentB.xyz 

- myFilename_MonomerB.xyz 

- myFilename_Total.xyz 

### **Syntax:** 

_myGeom.CreateBSSE(filename=myFilename);_ 

Where: 

- _myGeom_ is a geometry object that already contains a geometry 

- _filename_ is a base filename for the created files. 

### **Example:** 

_# -------------------------------------------------------# This is a scrtipt to check the geom.CreateBSSE command # -------------------------------------------------------_ 

<!-- Start of picture text -->
*xyz 0 1<br>o: -1.69296787 -0.05579265 0.00556629<br>h: -2.01296504 0.84704339 -0.01586469<br>h: -0.73325076 0.04238910 0.00084302<br>o 1.23009925 0.02698440 -0.00375550<br>h 1.60672086 -0.41139567 0.76236888<br>h 1.60236356 -0.44922858 -0.74915800<br>*<br>%Compound<br>Geometry monomerA;<br>variable myFilename = "BSSE";<br>Variable method = "BP86";<br># --------------------------------------<br># Calculation for Fragment A<br># --------------------------------------<br>New_Step<br>!&{method}<br>Step_End<br># -------------------------------------<br># Read the geometry of Fragment A<br># -------------------------------------<br>monomerA.Read();<br># -------------------------------------<br># Create the missing xyz files<br># -------------------------------------<br>monomerA.CreateBSSE(filename=myFilename);<br>End<br><!-- End of picture text -->

**NOTE** The files will contain XYZ geometries in **BOHRS** . 

### **G.CreateFragments** 

_CreateBSSE_ command acts on a geometry object (see see _Geometry_ ). In the case that the geometry object contains _ghost_ atoms then _CreateBSSE_ will create five new files: 

- myFilename_FragmentA.xyz 

- myFilename_MonomerA.xyz 

- myFilename_FragmentB.xyz 

- myFilename_MonomerB.xyz 

- myFilename_Total.xyz 

### **Syntax:** 

_myGeom.CreateBSSE(filename=myFilename);_ 

Where: 

- _myGeom_ is a geometry object that already contains a geometry 

- _filename_ is a base filename for the created files. 

### **Example:** 

_# -------------------------------------------------------# This is a scrtipt to check the geom.CreateBSSE command # -------------------------------------------------------_ 

<!-- Start of picture text -->
(continued from previous page)<br><!-- End of picture text -->

<!-- Start of picture text -->
*xyz 0 1<br>o: -1.69296787 -0.05579265 0.00556629<br>h: -2.01296504 0.84704339 -0.01586469<br>h: -0.73325076 0.04238910 0.00084302<br>o 1.23009925 0.02698440 -0.00375550<br>h 1.60672086 -0.41139567 0.76236888<br>h 1.60236356 -0.44922858 -0.74915800<br>*<br>%Compound<br>Geometry monomerA;<br>variable myFilename = "BSSE";<br>Variable method = "BP86";<br># --------------------------------------<br># Calculation for Fragment A<br># --------------------------------------<br>New_Step<br>!&{method}<br>Step_End<br># -------------------------------------<br># Read the geometry of Fragment A<br># -------------------------------------<br>monomerA.Read();<br># -------------------------------------<br># Create the missing xyz files<br># -------------------------------------<br>monomerA.CreateBSSE(filename=myFilename);<br>End<br><!-- End of picture text -->

**NOTE** The files will contain XYZ geometries in **BOHRS** . 

### **G.FollowNormalMode** 

_FollowNormalMode_ command acts on a geometry object (see see _Geometry_ ). It will displace the loaded geometry following a chosen normal mode of vibtation 

### **Syntax:** 

_myGeom.FollowNormalMode(vibrationSN=myVibration, [ScalingFactor=myScalingFactor]);_ 

Where: 

- _myGeom_ is a geometry object that already contains a geometry 

- _vibrationSN_ is the serial number of the vibration. **NOTE** Please remember that counting starts with 1. 

- _scalingFactor_ is the scaling of the normal mode of vibration. This argument is optional. 

### **Example:** 

<!-- Start of picture text -->
# ----------------------------------------------------<br># This is a script to check the followNormalMode function<br># -----------------------------------------------------<br>*xyz 0 1<br>O -1.69296787 -0.05579265 0.00556629<br>H -2.01296504 0.84704339 -0.01586469<br>H -0.73325076 0.04238910 0.00084302<br>*<br><!-- End of picture text -->

%Compound Geometry myGeom; Variable CC, normalModes; Variable res = -1; New_Step !BP86 Freq Step_End myGeom.Read(); myGeom.FollowNormalMode(vibrationSN=7, scalingFactor=0.8); CC = myGeom.GetCartesians(); CC.PrintMatrix(); End 

### **G.DisplaceAtom** 

Function _DisplaceAtom_ acts on geometry objects and moves the cartesian coordintates of a given atom of the current geometry. The displacement is in Bohrs. 

### **Syntax:** 

_res = geom.DisplaceAtom(atomID, dx, dy, dz)_ 

Where: 

_geom_ A geometry object previously loaded. 

_atomID_ The index of the atom we want to move. Please note that counting starts with zero. 

_dx_ The displacement in the x axis in Bohrs. 

_dy_ The displacement in the y axis in Bohrs. 

_dz_ The displacement in the z axis in Bohrs. 

### **Example:** 

_# -----------------------------------# This is to test Geometry function # DisplaceAtom # ------------------------------------_ %Compound Variable dist=0.1; Geometry myGeom; NewStep !BP86 *xyz 0 1 O 0.000 0.000 0.394 H -0.755 0.000 -0.197 H 0.755 0.000 -0.197 * StepEnd myGeom.Read(); myGeom.DisplaceAtom(0, 0.0, 0.0, -dist); #Move the z coordinate of Oxygen myGeom.WriteXYZFile(filename="displaced.xyz"); End 

### **G.GetAngle** 

Function _GetAngle_ acts on geometry objects and returns the angle between three atoms in **Degrees** . 

### **Syntax:** 

_res = geom.GetAngle(atomA, atomB, atomC)_ 

Where: 

_res_ The angle between atoms atomA, atomB and atomC. 

_geom_ A geometry object previously loaded. 

_atomA_ The index of atomA in the geometry. 

_atomB_ The index of atomB in the geometry. 

_atomC_ The index of atomC in the geometry. 

**NOTE** Please not that the ordering of atoms is important 

### **Example:** 

_# -----------------------------------# This is to test Geometry function # GetAngle # ------------------------------------_ %Compound Variable dist; Geometry myGeom; New_Step !BP86 *xyz 0 1 O 0.00000000 0.00000000 0.39393904 H -0.75503878 0.00000000 -0.19696952 H 0.75503878 0.00000000 -0.19696952 * Step_End myGeom.Read(); #Reads teh geometry of the previous step print( " -------------------------------------------------------\n"); print( " Compound Geometry functions test (GetAngle) \n"); print( " It should print 103.9051 Degrees\n"); print( " -------------------------------------------------------\n"); print( " The angle between atom %d, atom %d and atom %d is: %.4lf Degreess\n", 1, 0, 2, myGeom.GetAngle(1,0,2)); End 

### **G.GetAtomicNumbers** 

Function _GetAtomicNumbers_ acts on geometry objects and returns and array with the atomic numbers of the elements in the working geometry. 

**Syntax:** _atomNumbers = geom.GetAtomicNumbers()_ 

_atomNumbers_ A variable that will be filled with the values of the atomic numbers 

_geom_ A geometry object that should already be loaded. 

### **Example:** 

*xyz 0 1 O -1.69296787 -0.05579265 0.00556629 H -2.01296504 0.84704339 -0.01586469 H -0.73325076 0.04238910 0.00084302 * %Compound Geometry myGeom; Variable atomicNumbers; New_Step !BP86 

Step_End myGeom.Read(); atomicNumbers = myGeom.GetAtomicNumbers(); print("\nCompound \n"); for i from 0 to atomicNumbers.GetSize()-1 Do print("Atom '%d': atomic number: %d\n", i, atomicNumbers[i]); EndFor End 

### **G.GetBondDistance** 

Function _GetBondDistance_ acts on geometry objects and returns the distance between two atoms **in Bohrs** . 

### **Syntax:** 

_res = geom.GetBondDistance(atomA, atomB)_ 

Where: 

_res_ The distance between atoms atomA and atomB. 

_geom_ A geometry object previously loaded. 

_atomA_ The index of atomA in the geometry. 

_atomB_ The index of atomB in the geometry. 

**NOTE** indices start counting from 0 

### **Example:** 

_# -----------------------------------# This is to test Geometry function # GetBondDistance # ------------------------------------_ %Compound Variable dist; Geometry myGeom; New_Step !BP86 *xyz 0 1 H 0.0 0.0 0.0 H 0.0 0.0 0.8 * Step_End myGeom.Read(); #Reads teh geometry of the previous step print( " -------------------------------------------------------\n"); print( " Compound Geometry functions test (GetBondDistance) \n"); print( " It should print 1.5118\n"); print( " -------------------------------------------------------\n"); print( " The distance between atom %d and atom %d is: %.4lf Bohr\n", 0, 1, myGeom.GetBondDistance(0,1)); End 

### **G.GetCartesians** 

Function _GetCartesians_ acts on geometry objects (see _Geometry_ ) and returns the distance xyz cartesian coordinates. Please remember that it alsways returns the cooridnates in **BOHRS** . 

### **Syntax:** 

_coords = geom.GetCartesians()_ 

Where: 

_coords_ : A ( _nAtoms_ ,3) array with the cartesian coordinates in **BOHRS** . 

_geom_ : A geometry object previously loaded. 

**Example:** 

_# ---------------------------------------------------# This is a script to check the GetCartesians function # NOTE: It always return it in Bohrs! # -----------------------------------------------------_ *xyz 0 1 O -1.69296787 -0.05579265 0.00556629 H -2.01296504 0.84704339 -0.01586469 H -0.73325076 0.04238910 0.00084302 * %Compound Geometry myGeom; Variable CC; New_Step !BP86 Step_End myGeom.Read(); CC = myGeom.GetCartesians(); for i from 0 to CC.GetDim1()-1 Do print("%12.9lf %12.9lf %12.9lf\n", CC[i][0], CC[i][1], CC[i][2]); endFor End 

### **G.GetGhostAtoms** 

Function _GetGhostAtoms_ acts on geometry objects (see _Geometry_ ). It returns a vector of size nAtoms where for each atom the value will be -1 if it is a ghost atom, otherwise the atomic number of the element 

### **Syntax:** 

_ghostAtoms = geom.GetGhostAtoms()_ 

Where: 

_ghostAtoms_ : A ( _nAtoms_ ,1) integer vector with values -1 or the atomic number of the atom, in case it is not a ghost atom. 

_geom_ : A geometry object previously loaded. 

**Example:** 

_# ---------------------------------------------------# This is a script to check the getGhostAtoms function # -----------------------------------------------------_ *xyz 0 1 o: -1.69296787 -0.05579265 0.00556629 h: -2.01296504 0.84704339 -0.01586469 h: -0.73325076 0.04238910 0.00084302 o 1.23009925 0.02698440 -0.00375550 h 1.60672086 -0.41139567 0.76236888 h 1.60236356 -0.44922858 -0.74915800 * %Compound Geometry myGeom; Variable ghostAtoms; New_Step !BP86 

Step_End myGeom.Read(); ghostAtoms = myGeom.GetGhostAtoms(); ghostAtoms.PrintMatrix(); End 

### **G.GetGeomFromXYZFile** 

_GetGeomFromXYZFile_ reads a geometry from an _xyz_ file into a geometry variable. 

### **Syntax:** 

_myGeom.GetGeomFromXYZFile(Filename=”myFilename”, [GeometryNumber=myNumber], [UseBohr=true/false]);_ Where: 

_myGeom:_ A previously declared geometry variable (see _Geometry_ ). 

_Filename:_ An obligatory string with the name of the _xyz_ file. 

_GeometryNumber:_ An optional integer that selects the geometry when the file contains more than one geometry. The default value is 1 (the first geometry). 

_UseBohr:_ An optional boolean (default _False_ ). If set to _True_ the coordinates in the file are interpreted as Bohrs instead of Angstroems. 

### **Example:** 

_# ---------------------------------------------------# This is a script to test Geometry function # GetGeomFromXYZFile # -----------------------------------------------------_ %Compound Geometry myGeom; myGeom.GetGeomFromXYZFile(Filename="test.xyz", GeometryNumber=2, UseBohr=False); myGeom.WriteXYZFile(Filename="copy.xyz"); End 

### **G.GetNumOfAtoms** 

_GetNumOfAtoms_ returns an integer with the number of atoms of the working geometry. 

### **Syntax:** 

_res = geom.GetNumOfAtoms();_ 

Where: 

_res_ is the resulting number of atoms 

_geom_ is the name of a geometry variable (see _Geometry_ ) we are using. 

### **Example:** 

*xyz 0 1 O -1.69296787 -0.05579265 0.00556629 H -2.01296504 0.84704339 -0.01586469 H -0.73325076 0.04238910 0.00084302 * %Compound Geometry myGeom; Variable numOfAtoms = 0; New_Step !BP86 

Step_End Alias currStep; myGeom.Read(currStep); numOfAtoms = myGeom.GetNumOfAtoms(); print("\nCompound \n"); print("Number of atoms: %d (it should print 3)\n", numOfAtoms); End 

### **G.GetNumOfGeomsInXYZFile** 

_GetNumOfGeomsInXYZFile_ returns the number of geometries contained in an _xyz_ file. It is useful in combination with _GetGeomFromXYZFile_ (see _G.GetGeomFromXYZFile_ ). 

### **Syntax:** 

_num = myGeom.GetNumOfGeomsInXYZFile(Filename=”myFilename”);_ 

Where: 

_myGeom:_ A previously declared geometry variable (see _Geometry_ ). 

_Filename:_ An obligatory string with the name of the _xyz_ file. 

_num:_ An integer that receives the number of geometries found in the file. 

### **Example:** 

_# ---------------------------------------------------# This is a script to test Geometry function # GetNumOfGeomsInXYZFile # -----------------------------------------------------_ %Compound Variable numGeoms; Geometry myGeom; numGeoms = myGeom.GetNumOfGeomsInXYZFile(Filename="test.xyz"); print("The file contains %d geometries\n", numGeoms); End 

### **G.MoveAtomToCenter** 

Function _MoveAtomToCenter_ acts on geometry objects (see _Geometry_ ). It will adjust the cartesian coordinates so that the chosen atom will rest at (0.0 0.0 0.0). 

### **Syntax:** 

_geom.MoveAtomToCenter(atom serial nubmer);_ 

Where: 

_geom_ : A geometry object previously loaded. 

_atom serial number_ : The serial number of the atom in the geometry. 

### **Example:** 

_# ---------------------------------------------------# This is a script to check the moveAtomToCenter function # -----------------------------------------------------_ *xyz 0 1 O -1.69296787 -0.05579265 0.00556629 H -2.01296504 0.84704339 -0.01586469 H -0.73325076 0.04238910 0.00084302 * 

%Compound Geometry myGeom; Variable CC; New_Step !BP86 Step_End myGeom.Read(); myGeom.MoveAtomToCenter(0); myGeom.BohrToAngs(); CC = myGeom.GetCartesians(); CC.PrintMatrix(); End 

**NOTE** Please remember that counting **starts with 0** , meaning that the first atom is 0 and not 1! 

### **G.Read** 

Function _Read_ acts on geometry objects (see _Geometry_ ) and reads a geometry from a property file related to a previous step. 

### **Syntax:** 

_geom.Read([stepID=myStepID], propertySN=myPropertySN)_ 

Where: 

_geom_ : A geometry object that will be updated. 

_stepID_ : The step from which we are going to read the geometry. If not given the previous step will be used. 

_propertySN_ : The serial number the geometry in the property file. If not given the last available geometry will be used. 

### **Example:** 

_# ---------------------------------------------------# This is a script to check the Read function for # geometries # -----------------------------------------------------_ *xyz 0 1 O -1.69296787 -0.05579265 0.00556629 H -2.01296504 0.84704339 -0.01586469 H -0.73325076 0.04238910 0.00084302 * %Compound Geometry myGeom; Variable CC; New_Step !BP86 opt Step_End myGeom.Read(propertySN=2); End 

### **G.RemoveAtoms** 

Function _RemoveAtoms_ acts on geometry objects (see _Geometry_ ). It accepts a list of atoms and removes them from the loaded geometry. In the end the geometry object will be updated. 

### **Syntax:** 

_geom.RemoveAtoms(atom1, atom2, …);_ 

Where: 

_geom_ : A geometry object previously loaded. 

_atom1, atom2, …_ : The serial number of the atoms in the geometry. 

### **Example:** 

_# ---------------------------------------------------# This is a script to check the RemoveAtoms function # -----------------------------------------------------_ *xyz 0 1 O -1.69296787 -0.05579265 0.00556629 H -2.01296504 0.84704339 -0.01586469 H -0.73325076 0.04238910 0.00084302 * %Compound Geometry myGeom; Variable numOfAtoms; New_Step !BP86 Step_End myGeom.Read(); numOfAtoms = myGeom.GetNumOfAtoms(); print("Number of atoms before: %d (It should print 3)\n", numOfAtoms); myGeom.RemoveAtoms(0); #Remove the first atom numOfAtoms = myGeom.GetNumOfAtoms(); print("Number of atoms after : %d (It should print 2)\n", numOfAtoms); End 

**NOTE** Please remember that counting **starts with 0** , meaning that the first atom is 0 and not 1! 

### **G.RemoveElements** 

Function _RemoveElements_ acts on geometry objects (see _Geometry_ ). It will remove from the loaded geometry all atoms with an atomic number given in the list. 

### **Syntax:** 

_geom.RemoveElements(atomNumber1, atomicNumber2, …);_ 

Where: 

_geom_ : A geometry object previously loaded. 

_atomicNumber1, atomicNumber2, …_ : The atomic number of elements to be removed from the current geometry. 

### **Example:** 

_# ---------------------------------------------------# This is a script to check the RemoveElements function # -----------------------------------------------------_ *xyz 0 1 O -1.69296787 -0.05579265 0.00556629 H -2.01296504 0.84704339 -0.01586469 H -0.73325076 0.04238910 0.00084302 * %Compound Geometry myGeom; Variable numOfAtoms; Variable CC; New_Step !BP86 Step_End myGeom.Read(); numOfAtoms = myGeom.GetNumOfAtoms(); CC = myGeom.GetCartesians(); 

CC.PrintMatrix(); print("Number of atoms before: %d (It should print 3)\n", numOfAtoms); myGeom.RemoveElements(8); #Remove the oxygen numOfAtoms = myGeom.GetNumOfAtoms(); print("Number of atoms after : %d (It should print 2)\n", numOfAtoms); CC = myGeom.GetCartesians(); CC.PrintMatrix(); End 

### **G.WriteXYZFile** 

Function _WriteXYZFile_ acts on geometry objects (see _Geometry_ ) and writes on disc an xyz file with the coordinates of the current goemetry object. Please remember that by default it writes the coordinates in **Angstroems** . 

### **Syntax:** 

_res = geom.WriteXYZFile(filename=myFilename, [useBohr=True/False])_ 

Where: 

_res_ : An integer that returns ‘0’ if everything worked smoothly. 

_myFilename_ The name of the file that will contain the coordinates. 

_useBohr_ : A boolean that can take the value of “True” or “False”. This is an optional argument and the default value is “False”. 

_geom_ : A geometry object previously loaded. 

**NOTE:** Please note that we changed the default units. Now by default we write the xyz file in Angstroems. We added the parameter UseBohr that is set by default to “False” but if it is used with the value “True” then the geometry is saved in Bohrs. 

### **Example:** 

_# ------------------------------------------------------# This is a script to check the WriteXYZ function # NOTE: By default it write the coordinates in Angstroems! # -------------------------------------------------------_ *xyz 0 1 O -1.69296787 -0.05579265 0.00556629 H -2.01296504 0.84704339 -0.01586469 H -0.73325076 0.04238910 0.00084302 * %Compound Geometry myGeom; Variable res=-1; New_Step !BP86 Step_End myGeom.Read(); res = myGeom.WriteXYZFile(filename="myGeom.xyz",useBohr=false); End 

### **GOAT** 

In _Compound_ we have _GOAT_ objects. These objects can be treated like normal variables of type ‘ _compGOAT_ ’. An important difference between normal variables and _GOAT_ variables is the declaration. Instead of the normal: 

Variable myGoat; 

we excplicitly have to declare that this is a GOAT object. So the syntax for a goat declaration is: 

### **Syntax:** 

GOAT myGoat; 

Below is a list of functions that work on _Geometry_ objects. 

- Get_Energy ( _Goat.Get_Energy_ ) 

- Get_Num_Of_Geometries ( _Goat.Get_Num_Of_Geometries_ ) 

- ParseEensembleFile ( _Goat.ParseEnsembleFile_ ) 

- Set_Basename ( _Goat.Set_Basename_ ) 

- Print ( _Goat.Print_ ) 

- WriteXYZFile ( _Goat.WriteXYZFile_ ) 

### **Example:** 

_# Example for the usage of GOAT objects in compound # # NOTE: The file 'test.finalensemble.xyz' # should be availablie in the directory_ %Compound goat myGoat; variable myFilename; myGoat.Set_Basename("test"); myGoat.ParseEnsemblefile(); for myGeomID from 1 to myGoat.Get_Num_of_Geometries() Do write2String(myFilename, "goatGeom_%d.xyz", myGeomID); myGoat.WriteXYZFile(geomID=myGeomID, filename=myFilename); print("geomID: %d Energy: %lf\n", myGeomID, myGoat.Get_Energy(geomID=myGeomID)); EndFor myGoat.Print(); EndRun 

### **Goat.Get_Energy** 

Function _Get_Energy_ acts on goat objects (see _GOAT_ ) and returns a double with the energy of the requested structure. 

### **Syntax:** 

_res = myGoat.Get_Energy(geomID=myGeomID)_ 

Where: 

_res_ : A double with the energy of the requested structure. 

_myGoat_ A GOAT object that is already loaded (meaning it has already parse an ensemble file, see (see _Goat.ParseEnsembleFile_ ). 

_myGeomID_ : The geometry ID of the requested structure. Counting starts from 1. 

**Example:** 

see example in _GOAT_ 

### **Goat.Get_Num_Of_Geometries** 

Function _Get_Num_Of_Geometries_ acts on goat objects (see _GOAT_ ) and returns an integer with the number of structures available in the current _GOAT_ object. 

### **Syntax:** 

_res = myGoat.Get_Num_Of_Geometries()_ 

Where: 

_res_ : An integer with the number of geometries in the current _GOAT_ object. 

_myGoat_ A GOAT object that is already loaded (meaning it has already parse an ensemble file, see (see _Goat.ParseEnsembleFile_ ). 

### **Example:** 

see example in _GOAT_ 

### **Goat.ParseEnsembleFile** 

Function _ParseEnsembleFile_ acts on goat objects (see _GOAT_ ). It will read an ensemble file created by a GOAT run and then update the object with the geometries and energies of each geometry available in the current _GOAT_ object. 

### **Syntax:** 

_res = geom.ParseEnesembleFile(filename=myFilename)_ 

Where: 

_res_ : An integer that returns ‘0’ if everything worked smoothly. 

_myFilename_ The name of the file that will contain the coordinates. 

_myGoat_ : A GOAT object previously loaded. 

### **Example:** 

see example in _GOAT_ 

**NOTE:** The old syntax (Parse_Ensemble_File) is still compatible but please do not use it because in the future it will be deprecated. 

### **Goat.Set_Basename** 

Function _Set_Basename_ acts on goat objects (see _GOAT_ ). It set the basename of the ensemble file created by a GOAT run. It will automatically add the extension: '.finalensemble.xyz' in the end of the basename. 

### **Syntax:** 

_myGoat.Set_Basename(myFilename)_ 

Where: 

_myFilename_ The basename of the GOAT ensemble file ( **without the extension ‘finalensemble.xyz’** ). 

_myGOAT_ : A GOAT object previously loaded. 

### **Example:** 

see example in _GOAT_ 

### **Goat.Print** 

Function _Print_ acts on goat objects (see _GOAT_ ). It will print in the output the geometries of current GOAT object. 

### **Syntax:** 

_myGoat.Print()_ 

Where: 

_myGoat_ : A GOAT object previously loaded. 

### **Example:** 

see example in _GOAT_ 

### **Goat.WriteXYZFile** 

Function _WriteXYZFile_ acts on goat objects (see _GOAT_ ). It will write the requested geometry to an XYZ file on disk. It expects two arguments: 

1. The geometry ID of the geometry and 

2. The filename that it will use to store the geometry 

### **Syntax:** 

_myGoat.WriteXYZFile(geomID=myGeomID, filename=myFilename)_ 

Where: 

_myFilename:_ The name that it will be used to store the geometry on the disk. 

_myGeomID_ : The geometry ID of the requested structure. Counting starts from 1. 

### **Example:** 

see example in _GOAT_ 

### **GetNumOfInstances** 

The _GetNumOfInstances_ returns the number of instances of a specific object in a propertyfile. 

### **Syntax:** 

_[res=] GetNumOfInstances(propertyName=myName, [step=myStep], [filename=myFilename], [baseProperty=true/false])_ 

_Where:_ 

_res:_ An integer that returns the number of instances of the required property in the property file. 

_propertyName:_ A string alias that defines the variable the user wants to read. 

_step:_ The step from which we want to read the property. If not given the property file from the last step will be read. _filename:_ A filename of a property file. If a filename and at the same time a step are provided the program will ignore the step and try to read the property file with the given filename. 

**NOTE** please note that in the end of filename the extension _.property.txt_ will be added. 

_baseProperty:_ A true/false boolean. The default value is set to false. If the value is set to true then a generic property of the type asked will be read. This means if dipole moment is asked, it will return the last dipole moment, irrelevant if and MP2 or SCF one wad defined. 

### **Example** 

_# ---------------------------------------------------# This is an example script for readNumOfInstances # -----------------------------------------------------_ %Compound Variable res = 0; Variable myProperty="MP2_DIPOLE_TOTAL"; Variable myBaseProperty="DIPOLE_MOMENT_TOTAL"; New_Step !MP2 #%mp2 # density relaxed #end *xyz 0 1 H 0.0 0.0 0.0 H 0.0 0.0 0.8 * Step_End # First read the MP2 dipole moment 

(continued from previous page) res = GetNumOfInstances(propertyName=myProperty); print("Num of MP2 dipole moments : %d\n", res); res = GetNumOfInstances(propertyName=myBaseProperty, Property_Base=true); print("Num of total dipole moments : %d\n", res); End 

### **GoTo** 

The _GoTo_ command allows the ‘jump’ inside the normal flow of a _compound_ script. The syntax of the command can be best presented through an example. 

### **Example:** 

_# ---------------------------------------------------# This is an example script for GoTo # (It should print only 0,1,2,3) # -----------------------------------------------------_ %Compound Variable TCut=3; Variable Done; for i from 0 to 6 Do print("Index: %d\n", i); if (i >= TCut) then GoTo Done; EndIf EndFor Done: print("Done\n"); End 

Please note that the variable we use as a label for the _GoTo_ command should be previously defined like a normal variable. 

### **Help** 

The _Help_ functions provide on-line information about the properties that are known to _Compound_ (i.e. the aliases of the section _List of known Properties_ ). They can be used to list all available property aliases, filtered by category, and to check whether a specific alias exists. This is useful for writing robust scripts that read from the property file. 

### **Syntax:** 

_num = Help.GetNumOfProperties([PropertyCategory=”myCategory”]); names = Help.GetPropertyNames([PropertyCategory=”myCategory”]); valid = Help.PropertyIsValid(“myProperty”); Help.PrintProperties([PropertyCategory=”myCategory”]); Help.PrintPropertyCategories();_ 

Where: 

_num:_ An integer that receives the number of available property aliases (of the given category, if specified). 

_names:_ A previously declared string array that receives the names of all available property aliases (of the given category, if specified). 

_valid:_ A boolean that is _True_ if the given property alias is known to _Compound_ and _False_ otherwise. 

_myCategory:_ An optional string that restricts the results to one property category (e.g. “SCF”, “CASSCF”, “Electric Properties”). The list of available categories is printed by _Help.PrintPropertyCategories_ . 

_Help.PrintProperties_ prints all available aliases (of the given category, if specified) to the output, grouped by category. _Help.PrintPropertyCategories_ prints only the list of category names. 

Note that the property aliases are matched case-insensitively, exactly as in the _readProperty_ command (see _ReadProperty_ ). 

### **Example:** 

_# ---------------------------------------------------# This is an example script for the help functions # -----------------------------------------------------_ %Compound Variable numOfProps; Variable names[200]; Variable isValid; New_Step ! B3LYP TightSCF *xyz 0 1 H 0.0 0.0 0.0 H 0.0 0.0 0.8 * StepEnd numOfProps = Help.GetNumOfProperties(PropertyCategory="Electric Properties"); print("Number of electric property aliases: %d\n", numOfProps); names = Help.GetPropertyNames(PropertyCategory="Electric Properties"); for i from 0 to numOfProps-1 Do print(" %s\n", names[i]); EndFor isValid = Help.PropertyIsValid("SCF_Dipole_Magnitude"); if (isValid) then print("'SCF_Dipole_Magnitude' is a valid alias\n"); else print("'SCF_Dipole_Magnitude' is NOT a valid alias\n"); EndIf # Print all aliases of one category to the output Help.PrintProperties(PropertyCategory="SCF"); # Print all available categories Help.PrintPropertyCategories(); End 

### **If** 

The _if_ block allows the user to make decisions. The syntax in _Compound_ is the following: **Syntax:** 

**If** _(expression)_ **Then** _actions_ **Else if** _(expression)_ **Then** _actions_ **Else** _actions_ 

### **Endif** 

Below is an example of the usage of _if block_ in _compound_ . 

_# ------------------------------------------------------------# This is to check all available ways of 'if blocks' # -------------------------------------------------------------_ Variable x1 = 10.0; Variable y1 = 20.0; Variable b1 = False; Variable b2 = True; Variable s1 = "alpha"; Variable s2 = "beta"; Variable s3 = "alpha"; 

(continued from previous page) print( " --------------------------------------------------------- \n"); print( " ---------SUMMARY OF IF CASES -------------- \n"); print( " --------------------------------------------------------- \n"); print(" x1: %.1lf\n", x1); print(" y1: %.1lf\n", y1); print(" b1: %s\n", b1.GetString()); print(" b2: %s\n", b2.GetString()); print(" s1: %s\n", s1); print(" s2: %s\n", s2); print(" s3: %s\n", s3); _# **************************************************************** # DOUBLES # ****************************************************************_ print(" ------------------Doubles ---------------------- \n"); print(" Variable/constant / One operator / if (x1>5) \n"); print(" No else if/No else \n"); if (x1>5) then print(" %.2lf > 5 \n", x1); endif _# ----------------------------------------------------------------_ print(" function / Variable / One operator / if (3*x1>y1) \n"); print(" no else if / else \n"); if (3*x1>y1) then print(" 3*%.1lf > %.1lf\n", x1, y1); else print(" 3*%.1lf < %.1lf\n", x1, y1); endif _# ----------------------------------------------------------------_ print(" function / function / One operator / if (x1-y1>-10.0) \n"); print(" else if/else \n"); if (x1-y1>-10.0) then print(" %.2lf - %.2lf > -10.0\n", x1, y1); else if (x1-y1 < -10.0) then print(" %.2lf - %.2lf < -10.0\n", x1, y1); else print(" %.2lf - %.2lf = -10.0\n", x1, y1); endif _# **************************************************************** # BOOLEANS # ****************************************************************_ print(" --------------Booleans ---------------------------\n"); print(" Variable / No operator / if (b1) \n"); if (b1) then print("b1 is True\n"); else print("b1 is False\n"); endIf _# -------------------------------------------------------------------# ---------------------------------------------------------------------_ print(" Constant / No operator / if (true) \n"); if (True) then print( "True\n"); else print( "False"); endIf _# --------------------------------------------------------------------# ---------------------------------------------------------------------_ print(" Variable/Variable / AND operator / if (b1 and b2) \n"); if (b1 and b2) then print("(%s and %s) is true\n", b1.GetString(), b2.GetString()); (continues on next page) 

(continued from previous page) else print("(%s and %s) is not true\n", b1.GetString(), b2.GetString()); endIf _# --------------------------------------------------------------------# ---------------------------------------------------------------------_ print(" Variable/Variable / OR operator / if (b1 or b2) \n"); if (b1 OR b2) then print("(%s or %s) is true\n", b1.GetString(), b2.GetString()); else print("(%s or %s) is not true\n", b1.GetString(), b2.GetString()); endIf _# --------------------------------------------------------------------# ---------------------------------------------------------------------_ print(" Bool /Doubles Function / AND operator / if (b1 and x1>y1 )\n"); if (b1 and y1>x1) then print("(%s and %.1lf>%.1lf) is True\n", b1.GetString(), x1, y1); else print("(%s and %.1lf>%.1lf) is False\n", b1.GetString(), x1, y1); endIf _# --------------------------------------------------------------------# ---------------------------------------------------------------------_ print(" Nested if / if (b2) then if (y1>x1)\n"); if (b2) then if (y1 > x1) then print ( "(%s is True) and (%.1lf>%.1lf)\n", b2.GetString(), y1, x1); else print ( "(%s is True) and (%.1lf<%.1lf)\n", b2.GetString(), y1, x1); endIf else print ( "%s is False\n", b2.GetString()); endIf _# --------------------------------------------------------------------# ---------------------------------------------------------------------_ print(" ---------------Strings ---------------------------\n"); print(" -------------------------------------------------------------\n"); print(" -------------------------------------------------------------\n"); print(" Variable/Variable / if s1=s2\n"); if (s1=s2) then print("%s is same as %s \n", s1, s2); else print("%s is not same as %s \n", s1, s2); EndIf _# --------------------------------------------------------------------# ---------------------------------------------------------------------_ print(" ---------------Strings ---------------------------\n"); print(" -------------------------------------------------------------\n"); print(" -------------------------------------------------------------\n"); print(" Variable/constant / if s1=\"alpha\"\n"); if (s1="alpha") then print("%s is same as %s \n", s1, "alpha"); else print("%s is not same as %s \n", s1, "alpha"); EndIf End 

Some comments about the syntax: 

The _Else if_ or _Else_ blocks are not obligatory. 

The numerical operators that can be used are: _‘>’, ‘<’, ‘>=’, ‘<=’, ‘=’_ . 

The available logical operators are: _‘and’ and ‘or’_ . 

Unfortunately in the current version multi-parentheses are not allowed. 

There is now the possibility to compare strings. 

### **InvertMatrix** 

_Compound_ can peform matrix algebraic operations, one of the available algebraic operation is the inversion of a matrix. Be carefull that the matrix, whose the invert we are looking for, **must be** a real, square matrix. 

### **Syntax:** 

_AInvert = A.InvertMatrix();_ 

Where: 

- _A:_ The matrix to be inverted. 

- _AInvert:_ The invert of A. It can be A itself and then A will just be updated. 

### **Example:** 

_# ---------------------------------------------------# This is an example script for matrix inversion # -----------------------------------------------------_ %Compound Variable Dim=3; Variable A[Dim][Dim]; Variable invertA, C; Variable res=-1; for i from 0 to Dim-1 Do for j from 0 to Dim-1 Do if (i=j) then A[i][j] = i+1; else A[i][j] = 0.0; EndIf EndFor EndFor invertA = A.invertMatrix(); A.PrintMatrix(); invertA.PrintMatrix(); C = Mat_x_Mat(A,invertA,false, false, 1.0, 1.0); C.PrintMatrix(); End 

### **Mat_p_Mat** 

_Compound_ can peform matrix algebraic operations, one of the available algebraic operation is matrix addittion. In order to add two matrices they **must** have the same dimensions. 

### **Syntax:** 

_C=Mat_p_Mat(alpha, A, beta, B);_ 

Where: 

- _C:_ The resulting matrix. 

- _alpha:_ The coefficient for matrix A. 

- _A:_ The left matrix of the addition. 

- _beta:_ The coefficient for matrix B. 

- _B:_ The right matrix of the addition. 

### **Example:** 

_# ---------------------------------------------------# This is an example script for matrix addition # -----------------------------------------------------_ %Compound Variable Dim=3; Variable A[Dim][Dim]; Variable B[Dim][Dim]; Variable C; Variable res=-1; for i from 0 to Dim-1 Do for j from 0 to Dim-1 Do A[i][j] = 1.0; B[i][j] = 2.0; EndFor EndFor A.PrintMatrix(); B.PrintMatrix(); C = Mat_p_Mat(2.0, A, 3.0, B); C.PrintMatrix(); End 

### **Mat_x_Mat** 

_Compound_ can peform matrix algebraic operations, one of the available algebraic operation is matrix multiplication. In general we can multiply each matrix with constants _alpha_ and _beta_ so that the general multiplication is: 

_C=(alpha_ A) _(beta_ B) 

In addition each of matrices A and B are allowed to be transposed. 

### **Syntax:** 

_C=Mat_x_Mat(A, B, [transposeA], [transposeB], [alpha], [beta]);_ 

Where: 

- _C:_ The resulting matrix. 

- _A:_ The left matrix of the multiplication. 

- _B:_ The right matrix of the multiplication. 

- _transposeA:_ A boolean to state if matrix A should be transposed before the mutliplication (default: False). 

- _transposeB:_ A boolean to state if matrix B should be transposed before the multiplication (default: False). 

- _alpha:_ A scalar to multiply matrix A before the mutliplication (default 1.0). 

- _beta:_ A scalar to mutliply matrix B before the multiplication (default 1.0). 

### **Example:** 

_# ---------------------------------------------------# This is an example script for matrix multiplication # -----------------------------------------------------_ %Compound Variable Dim=3; Variable A[Dim][Dim]; Variable invertA; Variable C; Variable D; Variable res=-1; for i from 0 to Dim-1 Do for j from 0 to Dim-1 Do if (i=j) then A[i][j] = i+1; else 

A[i][j] = 0.0; EndIf EndFor EndFor A.invertMatrix(invertA); A.PrintMatrix(); invertA.PrintMatrix(); C = Mat_x_Mat(A,invertA,false, false, 1.0, 1.0); C.PrintMatrix(); C = Mat_x_Mat(A, invertA, true, true, 1.0, 1.0); C.PrintMatrix(); C = Mat_x_Mat(A, invertA, false, false, 2.0); C.PrintMatrix(); C = Mat_x_Mat(A, invertA, false, false, 2.0, 3.0); C.PrintMatrix(); End 

### **Mat_x_Scal** 

_Compound_ can peform matrix algebraic operations, one of the available algebraic operation is multiplication of the elements of a matrix with a scalar. The function returns the multiplied matrix that can be the one that we use as an argument in the parenthesis, meaning it is updated, or a different one. 

### **Syntax:** 

_C=Mat_x_Scal(alpha, A);_ 

Where: 

- _C:_ The resulting matrix. 

- _alpha:_ A scalar to multiply the elements of matrix A. 

- _A:_ The matrix to be mutliplied. 

### **Example:** 

_# ---------------------------------------------------# This is an example script for matrix times scalar # -----------------------------------------------------_ %Compound Variable Dim=3; Variable A[Dim][Dim]; Variable alpha=2.0; Variable C; for i from 0 to Dim-1 Do for j from 0 to Dim-1 Do A[i][j] = i+j; EndFor EndFor A.PrintMatrix(); C = Mat_x_Scal(alpha,A); A = Mat_x_Scal(alpha,A); A.PrintMatrix(); C.PrintMatrix(); End 

### **NewGeom** 

_NewGeom_ is a platform for geometry manipulation. The basic idea is to have functions that can read a geometry and then produce one or more new geometries with some characteristics that we need. For the moment under the umbrella of _NewGeom_ fall 4 different functions, and these are: Displace, Remove_Atom, Remove_Element. 

**NOTE:** The old syntax (New_Geom) is still compatible but please do not use it because in the future it will be deprecated. 

### **Displace** 

The idea behind “ _Displace’_ ” is to have a structure, perform an analytical frequncy calculation on it (currently we do not store numerical frequencies in the property file) and then read the Hessian from this calculation to adjust the geometry based on a normal mode of vibration that we choose. The syntax of this command is: 

**syntax:** NewGeom = (Displace, step, hessian, frequency, scaling) 

where: 

_step_ is the step from which we choose the original geometry _hessian_ is the hessian read from a property file _frequency_ defines which normal mode we will use and _scaling_ is a factor of how severe we want the displacement to be. 

We should note that _Displace_ is the only command of the _new_geom_ family of commands that will not store a geometry on disk but only internally pass the new geometry to the next calculation. An example of the usage of this command can be found in the script ‘iterativeOptimization’ that is given with ORCA. The relevant part is as follows: **example:** 

_# Define variables_ Variable MaxNTries = 25; Variable CutOff = -50; Variable displacement = 0.6; Variable NNegative = 0; Variable freqs[]; Variable modes[]; Variable NFreq; Variable limit; Variable done; Variable FinalEnergy; # =========================================================== # Start a for loop over number of tries # =========================================================== For itry From 1 To maxNTries Do # ---------------------------------# Run a geometry optimization # ---------------------------------New_Step ! tightopt freq verytightscf nopop def2-TZVP xyzfile Step_End Read freqs = THERMO_FREQS[itry]; Read modes = HESSIAN_MODES[itry]; Read NFreq = THERMO_NUM_OF_FREQS[itry]; limit = NFreq - 1; # ---------------------------------# check for sufficeintly negative # frequencies # ---------------------------------NNegative = 0; For ifreq From 0 to limit Do if ( freqs[ifreq] < CutOff ) then New_Geom = (Displace, itry, modes, ifreq, displacement); 

### **OpenFile** 

_Compound_ can write text files on disk. In order to write to a file a filepointer must be created. For this in _Compound_ exists the command _OpenFile_ . 

### **Syntax:** 

filePtr = _OpenFile_ ( _Filename_ , “ _open mode_ ”); 

_filePtr_ is a variable previously declared. 

_Filename_ can be a string or a variable of string type and represents the name of the file on disk. 

There are two available _opening modes_ : 

- ‘w’. In this mode a new file will be created and the user can write on it. If an old file with the same name exists, it’s contents will be deleted. 

- ‘a’. In this mode if a file already exists, the user will append to what already exists in the file. 

### **Example:** 

%Compound _# ------------------------------------------------------------# This is to check all available open and close # file options # -------------------------------------------------------------_ Variable myFilename = "myFile.txt"; Variable file; _# --------------------------# First open for writing # ---------------------------_ file = openFile(myFilename, "w"); write2File(file, "This is the first time we write.\n"); closeFile(file); _# --------------------------# Re-open to append # ---------------------------_ file = openFile(myFilename, "a"); write2File(file, "This is the second time we write.\n"); closeFile(file); End 

### **Remove_Atom** 

Remove_atom removes an atom from a geometry given its index. We should point out that counting of atoms in ORCA starts with 0. After this command is executed it will store on a disk a new geomety in a xyz format where only the atom with the given index will be missing. 

### **Syntax:** 

NewGeom = ( Remove_atom, atomIndex, “filename”, stepIndex, [geometry Index]); 

where: 

_atom Index_ is the number of the atom we want to remove. It can be an integer number or a variable. _filename_ is the name of the file that we want to use for the new xyz file. It can be a string in quotation marks or a variable already defined before. In the name the xyz extension will be automatically appended. _step Index_ the number of the step from which we will get the initial geometry. It has to be an integer number. _geometry Index_ In case there are more than one geometries in the corresponding property file we can choose one. If no number is given but default the program will use the last one. 

### **example:** 

if we use the normal ORCA input file: 

*xyz 0 1 O 2.220871067 0.026716792 0.000620476 

H 2.597492682 -0.411663274 0.766744858 H 2.593135384 -0.449496183 -0.744782026 * %Compound "removeAtom.cmp" 

together with the compound file “removeAtom.cmp” : 

Variable filename = "newGeom"; Variable atomIndex = 0; New_Step !BP86 Step_End New_Geom = ( Remove_atom, atomIndex, filename, 1); end 

then the xyz file ‘newGeom.xyz’ will be created that should look like: 

2 H 2.5974927 -0.4116633 0.7667449 H 2.5931354 -0.4494962 -0.7447820 

where the atom with _atomIndex = 0_ meaning the first atom, meaning the oxygen is removed. 

### **Remove_Element** 

Remove_element is similar to the Remove_atom but instead of using the index of the atom we use its atomic number. Thus the syntax is: 

**Syntax:** NewGeom = ( Remove_Element, atomic number, “filename”, stepIndex, [geometry Index]); 

where: 

_atomic number_ is the atomic number of the atom we want to remove. It can be an integer number or a variable. _filename_ is the name of the file that we want to use for the new xyz file. It can be a string in quotation marks or a variable already defined before. In the name the xyz extension will be automatically appended. _step Index_ the number of the step from which we will get the initial geometry. It has to be an integer number. _geometry Index_ In case there are more than one geometries in the corresponding property file we can choose one. If no number is given but default the program will use the last one. 

### **example:** 

if we use again the input from paragraph _1.1.7.2_ but instead of asking the compound file “removeAtom.cmp” we ask for the compound file “removeElement.cmp” that looks like: 

Variable filename = "newGeom"; New_Step !BP86 Step_End New_Geom = ( Remove_element, 8, filename, 1); end 

then we will get again the same xyz file that was crated in paragraph _Remove_Atom_ since the atom with atomic number 8 (meaning the Oxygen) will be removed from the original geometry. 

### **ORCAFunctions** 

The _ORCAFunctions_ class gives access to a small set of internal ORCA driver routines from within a _Compound_ script. It is a reserved object name (no declaration is needed) and it is meant for advanced, custom workflows, typically in combination with steps that are prepared with _DoNotRunStep_ (see _DoNotRunStep_ ). 

### **Syntax:** 

_res = ORCAFunctions.ORCA_SinglePoint(StepIndex); res = ORCAFunctions.ORCA_SCFGradient(StepIndex); res = ORCAFunctions.ORCA_WriteGStepInput(StepIndex, “gname”, [HessFlag], [GStepRunTyp]); res = ORCAFunctions.ORCA_UpdateOptFile(StepIndex); res = ORCAFunctions.ORCA_CallGStep(StepIndex, “gname”);_ 

Where: 

_StepIndex:_ An integer that selects the step (0 = main job before any _New_Step_ , 1 = first step, …). The functions operate on the input and data of this step. 

_ORCA_SinglePoint:_ Runs a full single-point calculation for the given step. 

_ORCA_SCFGradient:_ Runs the SCF gradient calculation for the given step. 

_ORCA_WriteGStepInput:_ Writes a geometry-step input file with the given name for the given step. The optional integer _HessFlag_ and _GStepRunTyp_ control whether a Hessian is used and the run type of the geometry step. 

_ORCA_UpdateOptFile:_ Reads the optimization file of the given step, adds the current coordinates, energy and gradient, and writes it back. 

_ORCA_CallGStep:_ Calls the internal geometry-step routine with the given input-file name for the given step. 

_res:_ An integer status code returned by the routine. 

ℹ **Note** 

The _Mat_p_Scal_ linear-algebra function is recognized by the parser but is not yet implemented. Use _Mat_x_Scal_ (see _Mat_x_Scal_ ) instead. 

### **Example:** 

_# ---------------------------------------------------# This is an example script for ORCAFunctions # -----------------------------------------------------_ %Compound Variable res; New_Step DoNotRunStep; ! B3LYP def2-SVP TightSCF *xyz 0 1 H 0.0 0.0 0.0 H 0.0 0.0 0.8 * StepEnd res = ORCAFunctions.ORCA_SinglePoint(1); print("SinglePoint returned: %d\n", res); End 

### **NewStep** 

NewStep signals the beginning of a new ORCA input. 

### **Syntax:** 

NewStep _…Normal ORCA input commands_ 

### StepEnd 

There is no restriction in the input of ORCA, except of course that it should not include another Compound block. It is important to remember that a _NewStep_ command should always end with a _Step_End_ command. Below we show a simple example. 

**NOTE:** The old syntax (New_Step/Step_End) is still compatible but please do not use it because in the future it will be deprecated. 

### **Example:** 

NewStep ! BP86 def2-SVP StepEnd 

There is only a basic fundamental difference with a normal ORCA input. Inside the _NewStep_ block it is not necessary to include a geometry. ORCA will automatically try to read the geometry from the previous calculation. Of course a geometry can be given and then ORCA will use it. 

### **Print** 

Printing in the ORCA outpug can be customized using the _print_ command. The syntax of the _print_ command closely follows the corresponding printf command from C/C++. So the usage of the _print_ command is: 

### **Syntax:** 

_print(format string, [variables]);_ 

For each variable there can be specifiers and flags for the specifiers. Currently _print_ command supports three datatypes namely integers, doubles and strings. 

A format specifier follows this prototype: _%[flags][width][.precision]specifier_ 

where details for the specifiers and flags can be found in table Table 8.2 

Table 8.2: compound print Specifiers 

<!-- Start of picture text -->
Specifer i<br>s strings<br>d integers<br>lf doubles<br>Flags<br>number width<br>.number number of decimal digits<br>-<br>left alignement (by default is right)<br><!-- End of picture text -->

Please note that there also ‘escape characters’ for strings. These are: 

‘”’ for ‘”’ ‘\%’ for ‘%’ 

### **Example:** 

_# ------------------------------------------------------------# This is to check all available print defintions # -------------------------------------------------------------_ Variable x1 = 2.0; Variable x2 = {10.0, 20.0, 30.0, 40.0}; Variable x3 = {10, 20, 30, 40}; Variable x4 = {"ten", "twenty", "thirty", "fourty"}; 

Variable x5 = "test"; Variable index = 2; print( " --------------------------------------------- \n"); print( " ------ SUMMARY OF PRINT DEFINITIONS --------- \n"); print( " --------------------------------------------- \n"); _# ---------- No variables ------------_ print( " No variables: \n" ); _# ------------- Doubles --------------_ print( " -------- Doubles --------------\n"); print( " constant double ( no format) : %lf\n", 3.5); print( " constant double (defined width) : %16lf\n",3.5); print( " constant double (defined width/accuracy) : %16.8lf\n", 3.5); print( " variable double (x1) : %lf\n", x1); print( " function double 2*x1*x1 : %lf\n", 2*x1*x1); print( " array element double : %lf\n", x2[2]); print( " array element double with var index : %lf\n", x2[index]); _#print( " array element double with function index : %lf\n", x2[index + 1]; # ------------ Integers --------------_ print( " -------- Integers --------------\n"); print( " constant integer ( no format) : %d\n", 3); print( " constant integeer (defined width) : %8d\n",3); print( " variable integer (index) : %d\n", index); print( " function integer 2*index*index : %d\n", 2*index*index); print( " array element : %d\n", x3[2]); print( " array element intteger with var index : %lf\n",x3[index]); _# -----------Strings --------------_ print( " -------- Strings --------------\n"); print( " constant string ( no format) : %s\n", "test"); print( " constant string (defined width) : %8s\n","test"); print( " variable string : %s\n", x5); print( " array element : %s\n", x4[2]); print( " array element intteger with var index : %s\n",x4[index]); print(" ----------------------------------------------\n"); print(" ----------------------------------------------\n"); End 

### **ReadProperty** 

One of the fundamental features of _Compound_ is the ability to easily read ORCA calculated values from the property file. 

### **Syntax:** 

_[res=] readProperty(propertyName=myName, [stepID=myStep], [filename=myFilename], [baseProperty=true/false], iEntry=iEntry)_ 

_Where: res:_ An integer that returns the index of the found property if the property was found in the property file, -1 if the property does not exist. This is not obligatory. 

_propertyName:_ A string alias that defines the variable the user wants to read. 

_stepID:_ The step from which we want to read the property. If not given the property file from the last step will be read. 

_filename:_ A filename of a property file. If a filename and at the same time a step are provided the program will ignore the step and try to read the property file with the given filename. 

**NOTE** please note that in the end of filename the extension _.property.txt_ will be added. 

_baseProperty:_ A true/false boolean. The default value is set to false. If the value is set to true then a generic property of the type asked will be read. This means if dipole moment is asked, it will return the last dipole moment, irrelevant if and MP2 or SCF one wad defined. 

_iEntry:_ An integer that chooses which instance of the property we need. By default it gets the first available one. 

### **Example** 

_# ---------------------------------------------------# This is an example script for readProperty # -----------------------------------------------------_ %Compound Variable enDirect=0.0; Variable enFilename=0.0; Variable myProperty="DFT_Total_en"; Variable basename="compound_example_properertFile_readProperty"; Variable newBasename ="newFilename"; Variable res = -1; NewStep !BP86 *xyz 0 1 H 0.0 0.0 0.0 H 0.0 0.0 0.8 * StepEnd NewStep !B3LYP StepEnd # First read the energy directly res = enDirect.ReadProperty(propertyName=myProperty, stepID=2); print("res : %d\n", res); # Now read the same energy through filename SysCmd("cp %s_Compound_2.property.txt %s.property.txt", basename, newBasename); enFilename.ReadProperty(propertyName=myProperty, filename=newBasename); print(" Energy direct : %.9lf\n", enDirect); print(" Energy from file : %.9lf\n", enFilename); print("Difference between 2 energies : %.12lf\n", enDirect-enFilename); End 

### **Read_Geom** 

Read_Geom will read the geometry from a previous step. 

### **Syntax:** 

### Read_Geom _number_ 

Here number is the number of the job that we want to read the geometry from. The directive should be positioned before a _NewStep_ - _StepEnd_ block. 

### **Example:** 

_#Compound Job 1_ New_Step !BP86 def2-SVP Step_End _#Compound Job 2_ New_Step !BP86 def2-SVP opt Step_End _#Compound Job 3_ Read_Geom 1 New_Step !CCSD def2-SVP Step_End End #Final End 

In this case the third calculation, through the _Read_MGeom 1_ command, will read the geometry from the first calculation. 

### **ReadMOs** 

ReadMOs reads the molecular orbitals from a previous step. 

### **Syntax:** 

_ReadMOs(stepNumber);_ 

Where: 

• _stepNumber:_ is the number of the step from which we want to read the orbitals. 

### **Example:** 

_# ---------------------------------------------------# This is an example script for ReadMOs # -----------------------------------------------------_ %Compound Variable step = 1; New_Step !BP86 *xyzfile 0 1 h2o.xyz Step_End ReadMOs(step); New_Step !BP86 Step_End End 

### **ReadBasis** 

_ReadBasis_ (also written as _Read_Basis_ ) instructs the next calculation step to read the basis set from the GBW file of a previous step, instead of the built-in basis set library. It works exactly like _ReadMOs_ (see _ReadMOs_ ) but for the basis set: the argument is either the number of a previous step or the alias of a previous step (see _Alias_ ). 

### **Syntax:** 

ReadBasis _step_ ; Read_Basis _step_ ; 

_step_ is either an integer step number or a step alias. 

### **Example:** 

_# ---------------------------------------------------# This is an example script for ReadBasis # -----------------------------------------------------_ %Compound New_Step ! BP86 def2-SVP TightSCF *xyz 0 1 H 0.0 0.0 0.0 H 0.0 0.0 0.8 * StepEnd Alias Step1; # The following step reads the basis from step 1 ReadBasis Step1; New_Step ! DLPNO-CCSD(T) TightSCF StepEnd End 

### **S.GetBasename** 

In _Compound_ strings have all the functionality of a normal variable. In addition they have some additional functions that act only on strings. On of these functions is the function _GetBasename_ . This function searches the string and if it contains a dot it will return the part of the string before the dot. 

### **Syntax:** 

_result = source.GetBasename();_ 

_Where:_ 

_result_ is the returned string. 

_source_ is the original string. 

**NOTE** If the original string contains no dot then the result string will be a copy of the source one. 

### **Example:** 

_# -----------------------------------------------------# This is an example script for string related functions: # - GetBasename # - GetSuffix # - GetChar # ------------------------------------------------------_ %Compound Variable original = "lala.xyz"; Variable basename, suffix; Variable constructed = ""; basename = original.GetBasename(); suffix = original.GetSuffix(); for i from 0 to original.stringlength()-1 Do write2String(constructed,"%s%s", constructed, original.GetChar(i)); endfor print("Original : %s\n", original); print("Basename : %s\n", basename); print("Sufix : %s\n", suffix); print("Constructed : %s\n", constructed); End 

### **S.GetChar** 

In _Compound_ strings have all the functionality of a normal variable. In addition they have some additional functions that act only on strings. On of these functions is the function _GetChar_ . This function searches the string and if it contains a dot it will return the part of the string after the dot. 

### **Syntax:** 

_result = source.GetChar(index);_ 

_Where:_ 

_result_ is the returned string. 

_index_ is the index of the curracter in the string. Keep in mind that counting starts with **0** and not 1. 

_source_ is the original string. 

**NOTE** If the index is larger than the size of the string or negative then the program will exit. 

### **Example:** 

_# -----------------------------------------------------# This is an example script for string related functions: # - GetBasename # - GetSuffix_ 

_# - GetChar # ------------------------------------------------------_ %Compound Variable original = "lala.xyz"; Variable basename, suffix; Variable constructed = ""; basename = original.GetBasename(); suffix = original.GetSuffix(); for i from 0 to original.stringlength()-1 Do write2String(constructed,"%s%s", constructed, original.GetChar(i)); endfor print("Original : %s\n", original); print("Basename : %s\n", basename); print("Sufix : %s\n", suffix); print("Constructed : %s\n", constructed); End 

### **S.GetSuffix** 

In _Compound_ strings have all the functionality of a normal variable. In addition they have some additional functions that act only on strings. On of these functions is the function _GetSuffix_ . This function searches the string and if it contains a dot it will return the part of the string after the dot. 

### **Syntax:** 

_result = source.GetSuffix();_ 

_Where:_ 

_result_ is the returned string. 

_source_ is the original string. 

**NOTE** If the original string contains no dot then the result string will be an empty string. 

### **Example:** 

_# -----------------------------------------------------# This is an example script for string related functions: # - GetBasename # - GetSuffix # - GetChar # ------------------------------------------------------_ %Compound Variable original = "lala.xyz"; Variable basename, suffix; Variable constructed = ""; basename = original.GetBasename(); suffix = original.GetSuffix(); for i from 0 to original.stringlength()-1 Do write2String(constructed,"%s%s", constructed, original.GetChar(i)); endfor print("Original : %s\n", original); print("Basename : %s\n", basename); print("Sufix : %s\n", suffix); print("Constructed : %s\n", constructed); End 

### **Statistics** 

_Compound_ provides a set of statistical functions that operate either on a previously declared double array (or integer array for _IMIN_ / _IMAX_ ), or directly on a list of values given in brackets. 

### **Syntax:** 

_result = func_ ( _myArray_ ); 

_result = func_ ( _[value1, value2, …]_ ); 

The following functions are available: 

- _MIN_ , _DMIN_ — minimum value of a double array/list 

- _MAX_ , _DMAX_ — maximum value of a double array/list 

- _IMIN_ — minimum value of an integer array/list 

- _IMAX_ — maximum value of an integer array/list 

- _MEAN_ — mean value of a double array/list 

- _MAD_ — mean absolute deviation of a double array/list 

- _VARIATION_ — variance of a double array/list 

- _STDDEV_ — standard deviation of a double array/list 

The result can be assigned to any numeric variable. 

### **Example:** 

_# ---------------------------------------------------# This is an example script for the statistics functions # -----------------------------------------------------_ %Compound Variable array[5]; Variable minVal, maxVal, meanVal, stdVal, listMin; array[0] = 3.0; array[1] = 1.0; array[2] = 4.0; array[3] = 1.5; array[4] = 2.5; minVal = MIN(array); maxVal = MAX(array); meanVal = MEAN(array); stdVal = STDDEV(array); print("MIN : %lf\n", minVal); print("MAX : %lf\n", maxVal); print("MEAN : %lf\n", meanVal); print("STDDEV : %lf\n", stdVal); # The same functions accept an inline list of values listMin = MIN([3.0, 1.0, 4.0, 1.5, 2.5]); print("List MIN: %lf\n", listMin); End 

In addition, the following arithmetic functions and constants can be used inside any _Compound_ expression: 

- _ABS, ACOS, ASIN, ATAN, COS, SIN, TAN, COSH, SINH, TANH, EXP, LOG, LN, SQRT, ROUND_ 

- the constants _PI_ and _E_ 

- the logical operators _AND_ , _OR_ , _NOT_ 

### **StepEnd** 

StepEnd signals the end of an ORCA Input. It should always be the last directive of an ORCA input inside the compound block that starts with _New_Step_ (see paragraph _NewStep_ ) 

**NOTE:** The old syntax (New_Step/Step_End) is still compatible but please do not use it because in the future it will be deprecated. 

### **Sys_cmd** 

Sys_cmd will read a system command and execute it. 

### **Syntax:** 

Sys_cmd _command_ 

### **Example:** 

SYS_CMD "orca_mapspc test.out SOCABS -x0700 -x1900 -w0.5 -eV -n10000 " 

### **Timer** 

A _timer_ is an object that can keep time for tasks in compound. Before a timer object is used it has to be declared. The declaration of a _timer_ is slightly different that the rest of variables, because it has to explicitly declare it’s type. 

### **Syntax** 

_timer myTimer;_ 

_where_ 

_timer_ is used instead of the normal _variable_ command to explicitly set the variable type to _compTimer_ . 

_myTimer_ is a normal instance of the object. 

### **Example:** 

_# ----------------------------------------------# This is to test timer functions. # --------------------------------_ timer tm; Variable x = 0.0; tm.start(); for index from 0 to 100000 Do x = x + 0.1; EndFor tm.stop(); x = tm.Total(); print( "------------------------------\n"); print( " Compound - Timer Results \n"); print( "------------------------------\n"); print( " First total time: %.2lf\n", x); x = tm.total(); tm.Reset(); tm.Start(); for index from 0 to 200000 Do x = x + 0.1; EndFor tm.Stop(); x = tm.total(); print( " Second total time: %.2lf\n", x); End 

Below is a lit of functions that work exclusively on _Timer_ objects. 

- Last ( _T.Last_ ) 

- Reset ( _T.Reset_ ) 

- Start ( _T.Start_ ) 

- Stop ( _T.Stop_ ) 

- Total ( _T.Total_ ) 

### **T.Last** 

Last is a function that works on a _timer_ object. It returns, as a real number, the last value of the timer. 

### **Syntax** 

_myTimer.Last();_ 

_Where:_ 

_myTimer:_ is the _timer_ object initialized before. 

### **Example:** 

_# ----------------------------------------------# This is to test timer functions. # --------------------------------_ timer tm; Variable x = 0.0; tm.start(); for index from 0 to 100000 Do x = x + 0.1; EndFor tm.stop(); x = tm.Total(); print( "------------------------------\n"); print( " Compound - Timer Results \n"); print( "------------------------------\n"); print( " First total time: %.2lf\n", x); x = tm.total(); tm.Reset(); tm.Start(); for index from 0 to 200000 Do x = x + 0.1; EndFor tm.Stop(); x = tm.total(); print( " Second total time: %.2lf\n", x); End 

**NOTE** Before using last the _timer_ object must, beside defined, be also initializee, using _Start_ (see _T.Start_ ) 

### **T.Reset** 

_Reset_ is a function that works on a _timer_ object. It resets the _timer_ object to its initial state. 

### **Syntax** 

_myTimer.Reset(); Where:_ 

_myTimer:_ is the _timer_ object initialized before. 

**Example:** 

_# ----------------------------------------------# This is to test timer functions. # --------------------------------_ timer tm; Variable x = 0.0; tm.start(); for index from 0 to 100000 Do x = x + 0.1; EndFor tm.stop(); x = tm.Total(); print( "------------------------------\n"); print( " Compound - Timer Results \n"); print( "------------------------------\n"); print( " First total time: %.2lf\n", x); x = tm.total(); tm.Reset(); tm.Start(); for index from 0 to 200000 Do x = x + 0.1; EndFor tm.Stop(); x = tm.total(); print( " Second total time: %.2lf\n", x); End 

### **T.Start** 

_Start_ is a function that works on a _timer_ object. It retunrs the _timer_ object to its initial state. 

### **Syntax** 

_myTimer.Start();_ 

_Where:_ 

_myTimer:_ is the _timer_ object initialized before. 

**Example:** 

_# ----------------------------------------------# This is to test timer functions. # --------------------------------_ timer tm; Variable x = 0.0; tm.start(); for index from 0 to 100000 Do x = x + 0.1; EndFor tm.stop(); x = tm.Total(); print( "------------------------------\n"); print( " Compound - Timer Results \n"); print( "------------------------------\n"); print( " First total time: %.2lf\n", x); x = tm.total(); tm.Reset(); tm.Start(); for index from 0 to 200000 Do x = x + 0.1; 

EndFor tm.Stop(); x = tm.total(); print( " Second total time: %.2lf\n", x); End 

### **T.Stop** 

_Stop_ is a function that works on a _timer_ object. It stops the timer from counting. 

### **Syntax** 

_myTimer.Stop();_ 

_Where:_ 

_myTimer:_ is the _timer_ object initialized before. 

### **Example:** 

_# ----------------------------------------------# This is to test timer functions. # --------------------------------_ timer tm; Variable x = 0.0; tm.start(); for index from 0 to 100000 Do x = x + 0.1; EndFor tm.stop(); x = tm.Total(); print( "------------------------------\n"); print( " Compound - Timer Results \n"); print( "------------------------------\n"); print( " First total time: %.2lf\n", x); x = tm.total(); tm.Reset(); tm.Start(); for index from 0 to 200000 Do x = x + 0.1; EndFor tm.Stop(); x = tm.total(); print( " Second total time: %.2lf\n", x); End 

### **T.Total** 

_Total_ is a function that works on a _timer_ object. It returns a real number with the total time. 

### **Syntax** 

_myTimer.Total(); Where: myTimer:_ is the _timer_ object initialized before. 

**Example:** 

_# ----------------------------------------------# This is to test timer functions. # --------------------------------_ timer tm; Variable x = 0.0; tm.start(); for index from 0 to 100000 Do x = x + 0.1; EndFor tm.stop(); x = tm.Total(); print( "------------------------------\n"); print( " Compound - Timer Results \n"); print( "------------------------------\n"); print( " First total time: %.2lf\n", x); x = tm.total(); tm.Reset(); tm.Start(); for index from 0 to 200000 Do x = x + 0.1; EndFor tm.Stop(); x = tm.total(); print( " Second total time: %.2lf\n", x); End 

### **Variables - General** 

Everything in the _Compound_ language is based on variables. Their meaning and usage are similar to those in any programming language: you need to declare a variable and then assign a value to it. Notably, in _Compound_ , a variable must be declared before it is assigned a value, following the syntax rules of languages like C. This differs from languages like Python, where you can assign a value to a variable without prior declaration. The only exception to this rule in Compound is the index in a for loop, which does not require prior declaration. 

In _Compound_ we support the following data types for variables: 

- Integer 

- Double 

- String 

- Boolean 

- File pointer 

In addition to these data types _Compound_ supports also variables of type _Geometry_ and _Timer_ but these are treated separately (see _Geometry_ and _Timer_ ). 

For each variable in _Compound_ there are 3 major categories of usage: 

- The declaration (see _Variables - General_ ) 

- The assignement (see _Variables - Assignment_ ) and 

- Variable functions (see _Variables - Functions_ ) 

### **Variables - Declaration** 

There are currently 6 different ways to declare a variable in _Compound_ . Their syntax is the following: 

### **Syntax:** 

- **A.** _Variable name;_ 

- **B.** _Variable name1, name2;_ 

- **C.** _Variable name=value;_ 

- **D.** _Variable name[n];_ 

- **E.** _Variable name[n_ 1 _][n_ 2 _];_ 

- **F.** _Variable name={value1, value2, …}_ ; 

**NOTE** In previous versions of _Compound_ for variables that were matrices but the size was not known one had to declare the variable using the following syntax: 

_Variable name = [];_ 

This is now changed and the empty brackets are no longer needed, so that this variable can be defined like a normal variable as in case _A_ . 

### **Example** 

_# ------------------------------------------------------------# This is to check all available ways of # Variable declaration in Compound # -------------------------------------------------------------_ Variable size = 5; Variable x1; #caseA Variable x2,x3; #caseB Variable x4 = 1.0; #caseC Variable x5 = 0; #caseC Variable x6 = "Test"; #caseC Variable x7 = True; #caseC Variable x8 = 2*x4; #caseC Variable x9 = x6; #caseC Variable x10 = x7; #caseC Variable x11; #caseA Variable x12[3]; #caseD Variable x12b[size-2]; #caseD Variable x12c[size][size-1]; #caseE x12b[1] = 4.0; x12c[2][2] = 7.0; Variable x13[3][3]; #caseE Variable x14 = {2.0, 4*x4, 2, "lala"}; #caseF Variable x15 = {0, 1, 2, 3, 4}; Variable x15b = {0, 1, 2, 3, 4}; Variable x15c[x15[x15b[2]-1]+2]; Variable x16, x17=x10, x18; Variable x19=2.0, x20, x21[2], x23[size][size]; print( " --------------------------------------------- \n"); print( " ---------- SUMMARY OF DEFINITIONS ----------- \n"); print( " --------------------------------------------- \n"); print( " x4 (1.0) : %.2lf\n", x4); print( " x5 (0) : %.2d\n", x5); print( " x6 (\"Test\") : %s\n", x6); if (x7) then print(" x7 (True) : TRUE\n"); else print(" x7 (True) : FALSE\n"); endIf print(" x8 (2*x4) : %.2lf\n", x8); print(" x9 (x6) : %s\n", x9); print(" x12b[1] (4.0) : %lf\n", x12b[1]); print(" x12c[2][2] (7.0) : %lf\n", x12c[2][2]); print(" Variable x14 = {2.0, 4*x4, 2, \"lala\"};\n"); print(" x14[0] : %lf\n", x14[0]); print(" x14[1] : %lf\n", x14[1]); 

print(" x14[2] : %d\n", x14[2]); print(" x14[3] : %s\n", x14[3]); print(" Variable x15 = {0, 1, 2, 3, 4};\n"); print(" Variable x15b = {0, 1, 2, 3, 4};\n"); print(" Variable x15c[x15[x15b[2]-1]+2];\n"); print(" x15c.GetSize() : %d\n", x15c.GetSize()); print(" ----------------------------------------------\n"); print(" ----------------------------------------------\n"); End 

Some comments for the different cases of variable declaration. 

**Case A** is the simplest one were we just declare the name of a variable. 

**Case B** is similar to _Case A_ but here more than one variables are declared simultaneously. 

In **Case C** we combine the variable declaration with the assignment of a value to the variable. It worth noting that in this case _Compound_ automatically deducts the type of the variable based on the given value. 

**Case D** declares a 1-Dimensional array of a defined size. 

**Case E** declares a 2-Dimensional array of defined size. For this case, and also accordingly for _Case E_ , one can use previously defined integer variables instead of numbers. 

**Case F** defines an array based on a list of given values. The array will automatically define it’s size based on the size of the list. The values in the list do not have to be all of the same type. 

**NOTE** In the past for _Case F_ empty brackets were needed after the name of the variable. This is no longer necessary. 

**NOTE** It is important not to forget the final **;** symbol in the end of each declaration because the result of omitting it is undefined. 

**Variables - Assignment** 

Assigning a value to a variable has a rather straightforward syntax. 

**Syntax:** _VariableName = CustomFunction;_ 

_Where:_ 

_VariableName_ is a variable already declared. 

_CustomFunction_ a mathematical expression. 

### **Example:** 

_# ------------------------------------------------------------# This is to check all available ways of variable assignement # (It does not take care of 'with' we will have a separate # file for this) # ------------------------------------------------------------# ----------------------------------# Some necessary initial declarations # -----------------------------------_ Variable x1, x2, x3, x4; Variable y1, y2, y3, y4; Variable x5[4]; Variable y5[4]; Variable x6[3][3]; Variable y6[3][3]; _# ----------------------------------# Now the assignements # -----------------------------------_ 

_#Scalars doubles_ x1 = 1.0; y1 = 2*x1; _#Scalars integers_ x2 = 1; y2 = 2*x2; _#Scalars strings_ x3 = "test"; y3 = x3; _#Scalars bools_ x4 = True; y4 = x4; _#1D Arrays_ x5[0] = 2.0; y5[0] = x5[0]; x5[1] = 1; y5[1] = 2*x5[1]; x5[2] = "test"; y5[2] = x5[2]; x5[3] = True; y5[3] = x5[3]; _#2D Arrays_ x6[0][0] = 1.0; y6[0][0] = 2*x6[0][0]; print( " --------------------------------------------- \n"); print( " ---------- SUMMARY OF ASSIGNMENTS ---------- \n"); print( " --------------------------------------------- \n"); print( " ---------------- Scalars -------------------- \n"); print( " x1 : %.2lf\n", x1); print( " y1 : %.2lf\n", y1); print( " x2 : %d\n", x2); print( " y2 : %d\n", y2); print( " x3 : %s\n", x3); print( " y3 : %s\n", y3); print( " ---------------- 1D - Arrays----------------- \n"); print( " x5[0] : %.2lf\n", x5[0]); print( " y5[0] : %.2lf\n", y5[0]); print( " x5[1] : %d\n", x5[1]); print( " y5[1] : %d\n", y5[1]); print( " x5[2] : %s\n", x5[2]); print( " y5[2] : %s\n", y5[2]); print( " ---------------- 2D - Arrays----------------- \n"); print( " x6[0][0] : %lf\n", x6[0][0]); print( " y6[0][0] : %lf\n", y6[0][0]); print(" ----------------------------------------------\n"); print(" ----------------------------------------------\n"); End 

**NOTE** It is important to remember to finish the variable assignment using the **‘;’** symbol. 

### **Variables - Functions** 

Variables in _Compound_ have a small number of functions that can help exctract information about them. In the current version of _Compound_ these functions are the following: 

### **Syntax:** 

VariableName.Function(); 

where _VariableName_ is a variable that is already declared. Then the function will return a value that depends on the _Function_ that we used. 

Currenlty _Compound_ supports the following functions: 

- GetBool() _V.GetBool()_ 

- GetDim1() _V.GetDim1()_ 

- GetDim2() _V.GetDim2()_ 

- GetDouble() _V.GetDouble()_ 

- GetInteger() _V.GetInteger()_ 

- GetSize() _V.GetSize()_ 

- GetString() _V.GetString()_ 

- PrintMatrix() _V.PrintMatrix()_ 

### **Example:** 

_# ------------------------------------------------------------# This is to check all available ways of variable assignement # (It does not take care of 'with' we will have a separate # file for this) # ------------------------------------------------------------# ----------------------------------# Some necessary initial declarations # -----------------------------------_ Variable x1, x2, x3, x4; Variable y1, y2, y3, y4; Variable x5[4]; Variable y5[4]; Variable x6[3][3]; Variable y6[3][3]; _# ----------------------------------# Now the assignements # ----------------------------------#Scalars doubles_ x1 = 1.0; y1 = 2*x1; _#Scalars integers_ x2 = 1; y2 = 2*x2; _#Scalars strings_ x3 = "test"; y3 = x3; _#Scalars bools_ x4 = True; y4 = x4; _#1D Arrays_ x5[0] = 2.0; y5[0] = x5[0]; x5[1] = 1; y5[1] = 2*x5[1]; x5[2] = "test"; y5[2] = x5[2]; x5[3] = True; y5[3] = x5[3]; _#2D Arrays_ x6[0][0] = 1.0; y6[0][0] = 2*x6[0][0]; print( " --------------------------------------------- \n"); print( " ---------- SUMMARY OF ASSIGNMENTS ---------- \n"); print( " --------------------------------------------- \n"); print( " ---------------- Scalars -------------------- \n"); 

print( " x1 : %.2lf\n", x1); print( " y1 : %.2lf\n", y1); print( " x2 : %d\n", x2); print( " y2 : %d\n", y2); print( " x3 : %s\n", x3); print( " y3 : %s\n", y3); print( " ---------------- 1D - Arrays----------------- \n"); print( " x5[0] : %.2lf\n", x5[0]); print( " y5[0] : %.2lf\n", y5[0]); print( " x5[1] : %d\n", x5[1]); print( " y5[1] : %d\n", y5[1]); print( " x5[2] : %s\n", x5[2]); print( " y5[2] : %s\n", y5[2]); print( " ---------------- 2D - Arrays----------------- \n"); print( " x6[0][0] : %lf\n", x6[0][0]); print( " y6[0][0] : %lf\n", y6[0][0]); print(" ----------------------------------------------\n"); print(" ----------------------------------------------\n"); End 

### **V.GetBool()** 

This function will return a boolean value in case the variable is boolean or integer. For integers it will return _false_ for 0 and _true_ for all other integer values. In all other cases the program will crash providing a relevant message. 

### **Syntax:** 

_myVar.GetBool();_ 

_where:_ 

_myVar_ is an already initialized variable. 

### **Example** 

_# ---------------------------------------------------# This is an example script for # Variable functions # -----------------------------------------------------_ %Compound Variable double=1.0; Variable integer=2; Variable iToBool = integer.GetBool(); Variable boolean=false; print("----------------------------------------\n"); print(" Results for translation functions \n"); print("Double to integer : %d (it should print 1)\n", double.GetInteger()); print("Integer to double : %.2lf (it should print 2.00)\n", integer.GetDouble()); print("Boolean to string : %s (it should print FALSE)\n", boolean.GetString()); print("Integer to boolean : %s (it should print TRUE)\n", iToBool.GetString()); print("Double to string : %s (it should print 1.00000000000000000000e+00)\n",␣ _�→_ double.GetString()); print("Integer to string : %s (it should print 2)\n", integer.GetString()); End 

### **V.GetDim1()** 

This function works on a variable. It will return the size of the first dimension of an array. If the variable is a scalar it will return 1. 

### **Syntax:** 

_myVar.GetDim1();_ 

_where:_ 

_myVar_ is an already initialized variable. 

### **Example** 

_# ---------------------------------------------------# This is an example script for # Variable functions # -----------------------------------------------------_ %Compound Variable dim1, dim2, size; Variable A; Variable B[3]; Variable C[3][2]; print("----------------------------------------\n"); print(" Results for scalar \n"); print("Dim1 : %d (it should print 1)\n", A.GetDim1()); print("Dim2 : %d (it should print 1)\n", A.GetDim2()); print("Size : %d (it should print 1)\n", A.GetSize()); print("----------------------------------------\n"); print(" Results for 1D-Array \n"); print("Dim1 : %d (it should print 3)\n", B.GetDim1()); print("Dim2 : %d (it should print 1)\n", B.GetDim2()); print("Size : %d (it should print 3)\n", B.GetSize()); print("----------------------------------------\n"); print(" Results for 2D-Array \n"); print("Dim1 : %d (it should print 3)\n", C.GetDim1()); print("Dim2 : %d (it should print 2)\n", C.GetDim2()); print("Size : %d (it should print 6)\n", C.GetSize()); End 

### **V.GetDim2()** 

This function works on a variable. It will return the size of the second dimension of an array. If the variable is a scalar or a 1-Dimensional array it will return 1. 

### **Syntax:** 

_myVar.GetDim2();_ 

_where:_ 

_myVar_ is an already initialized variable. 

### **Example** 

_# ---------------------------------------------------# This is an example script for # Variable functions # -----------------------------------------------------_ %Compound Variable dim1, dim2, size; Variable A; Variable B[3]; Variable C[3][2]; print("----------------------------------------\n"); print(" Results for scalar \n"); print("Dim1 : %d (it should print 1)\n", A.GetDim1()); print("Dim2 : %d (it should print 1)\n", A.GetDim2()); print("Size : %d (it should print 1)\n", A.GetSize()); 

print("----------------------------------------\n"); print(" Results for 1D-Array \n"); print("Dim1 : %d (it should print 3)\n", B.GetDim1()); print("Dim2 : %d (it should print 1)\n", B.GetDim2()); print("Size : %d (it should print 3)\n", B.GetSize()); print("----------------------------------------\n"); print(" Results for 2D-Array \n"); print("Dim1 : %d (it should print 3)\n", C.GetDim1()); print("Dim2 : %d (it should print 2)\n", C.GetDim2()); print("Size : %d (it should print 6)\n", C.GetSize()); End 

### **V.GetDouble()** 

This function works on a variable. It will return a double value in case the variable is integer or double. In all other cases the program will crash providing a relevant message. 

### **Syntax:** 

_myVar.GetDouble();_ 

_where:_ 

_myVar_ is an already initialized variable. 

### **Example** 

_# ---------------------------------------------------# This is an example script for # Variable functions # -----------------------------------------------------_ %Compound Variable double=1.0; Variable integer=2; Variable iToBool = integer.GetBool(); Variable boolean=false; print("----------------------------------------\n"); print(" Results for translation functions \n"); print("Double to integer : %d (it should print 1)\n", double.GetInteger()); print("Integer to double : %.2lf (it should print 2.00)\n", integer.GetDouble()); print("Boolean to string : %s (it should print FALSE)\n", boolean.GetString()); print("Integer to boolean : %s (it should print TRUE)\n", iToBool.GetString()); print("Double to string : %s (it should print 1.00000000000000000000e+00)\n",␣ _�→_ double.GetString()); print("Integer to string : %s (it should print 2)\n", integer.GetString()); End 

### **V.GetInteger()** 

This function works on a variable. It will return an integer value in case the variable is integer or double. In all other cases the program will crash providing a relevant message. 

### **Syntax:** 

_myVar.GetInteger();_ 

_where:_ 

_myVar_ is an already initialized variable. 

### **Example** 

_# ---------------------------------------------------# This is an example script for # Variable functions # -----------------------------------------------------_ %Compound Variable double=1.0; Variable integer=2; Variable iToBool = integer.GetBool(); Variable boolean=false; print("----------------------------------------\n"); print(" Results for translation functions \n"); print("Double to integer : %d (it should print 1)\n", double.GetInteger()); print("Integer to double : %.2lf (it should print 2.00)\n", integer.GetDouble()); print("Boolean to string : %s (it should print FALSE)\n", boolean.GetString()); print("Integer to boolean : %s (it should print TRUE)\n", iToBool.GetString()); print("Double to string : %s (it should print 1.00000000000000000000e+00)\n",␣ _�→_ double.GetString()); print("Integer to string : %s (it should print 2)\n", integer.GetString()); End 

### **V.GetSize()** 

This function works on a variable. If the variable is a scalar it will return 1. If the variable is a 1-Dimensional array it will return the size of the array which is the same with the _GetDim1()_ . If the variable is a 2-Dimensional array it will return the results Dim1*Dim2. 

### **Syntax:** 

_myVar.GetSize();_ 

_where:_ 

_myVar_ is an already initialized variable. 

### **Example** 

_# ---------------------------------------------------# This is an example script for # Variable functions # -----------------------------------------------------_ %Compound Variable dim1, dim2, size; Variable A; Variable B[3]; Variable C[3][2]; print("----------------------------------------\n"); print(" Results for scalar \n"); print("Dim1 : %d (it should print 1)\n", A.GetDim1()); print("Dim2 : %d (it should print 1)\n", A.GetDim2()); print("Size : %d (it should print 1)\n", A.GetSize()); print("----------------------------------------\n"); print(" Results for 1D-Array \n"); print("Dim1 : %d (it should print 3)\n", B.GetDim1()); print("Dim2 : %d (it should print 1)\n", B.GetDim2()); print("Size : %d (it should print 3)\n", B.GetSize()); print("----------------------------------------\n"); print(" Results for 2D-Array \n"); print("Dim1 : %d (it should print 3)\n", C.GetDim1()); print("Dim2 : %d (it should print 2)\n", C.GetDim2()); print("Size : %d (it should print 6)\n", C.GetSize()); End 

### **V.GetString()** 

This function works on a variable. It will return a string of the value of the variable. It works for doubles, integers and booleans. 

### **Syntax:** 

_myVar.GetString();_ 

_where:_ 

_myVar_ is an already initialized variable. 

### **Example** 

_# ---------------------------------------------------# This is an example script for # Variable functions # -----------------------------------------------------_ %Compound Variable double=1.0; Variable integer=2; Variable iToBool = integer.GetBool(); Variable boolean=false; print("----------------------------------------\n"); print(" Results for translation functions \n"); print("Double to integer : %d (it should print 1)\n", double.GetInteger()); print("Integer to double : %.2lf (it should print 2.00)\n", integer.GetDouble()); print("Boolean to string : %s (it should print FALSE)\n", boolean.GetString()); print("Integer to boolean : %s (it should print TRUE)\n", iToBool.GetString()); print("Double to string : %s (it should print 1.00000000000000000000e+00)\n",␣ _�→_ double.GetString()); print("Integer to string : %s (it should print 2)\n", integer.GetString()); End 

### **V.PrintMatrix()** 

This function works on variables. It will print print an array on a format with 8 columns. 

**Syntax:** _myVar.PrintMatrix([NCols=numOfColumns]);_ 

_where:_ 

_myVar_ is an already initialized variable. 

_numOfColumns_ is the desired number of columns for the printing. This is not obligatory and if not used then by default ORCA will print using **4** columns. 

### **Example** 

### **Example:** 

_# ---------------------------------------------# A script to check PrintMatrix # ----------------------------------------------_ %Compound Variable Dim1 = 5; Variable Dim2 = 16; Variable x[Dim1][Dim2]; for i from 0 to Dim1-1 Do for j from 0 to Dim2-1 Do x[i][j] = i+j; EndFor; EndFor; 

x.PrintMatrix(); # This should print with 4 columns x.PrintMatrix(NCols=8); # This should print with 8 columns EndRun 

**NOTE** In case of scalars it will only print the header without any values. 

**NOTE** It only works for arrays of type _‘double’_ or type _‘integer’_ . With all variables of other types the program will exit providing an error message. 

### **While** 

The _While_ block allows the repeated execution of a set of commands as long as a condition is fulfilled. The syntax is the following: 

### **Syntax:** 

**While** _(expression)_ **Do** _commands_ **End_While** 

The _expression_ follows the same rules as in the _If_ block (see _If_ ). As long as the expression evaluates to _True_ the commands between _While_ and _End_While_ are repeated. 

� **Caution** 

The _While_ block is a recent addition to _Compound_ and is still under development. Only one _While_ block per script is allowed, it cannot be nested and it should not be combined with _For_ loops or _If_ blocks. 

### **Example:** 

_# ---------------------------------------------------# This is an example script for the while block # (It should print 0, 1, 2, 3) # -----------------------------------------------------_ %Compound Variable i = 0; While (i < 4) Do print("i: %d\n", i); i = i + 1; End_While End 

### **With** 

The purpose of the “with” command is to add the ability to call compound while adjusting some of the variables that are already defined in the compound file. This means that if there is a variable defined in the compound file and a value is assigned to it, we can during the call change the assigned value of this variable. 

One can pass numbers, string or boolean variables. 

It should be noted that it is not possible to call array variables this way. Beside this restriction, the syntax of the variable assignment in the case of with is the same with the variable assignment in a normal _Compound_ script. 

An important note here is that in case we use the _With_ command the _%Compound_ block should end with an _‘End’_ even if we call a _Compound_ script file. **Syntax: % compound** _“filename”_ **With** _var1_ = _val1_ ; _var2_ = _val2_ ; 

### **End** 

### **Example:** 

_# ------------------------------------------------------------# This is to check all available ways of variable assignement # in combination with the 'with' calls. # ------------------------------------------------------------# --------------------------------# Some necessary initial definitions # ----------------------------------_ Variable x1, x2, x3, x4; _# ----------------------------------# Now the assignments # ----------------------------------#Scalars doubles_ x1 = 1.0; _#Scalars integers_ x2 = 1; _#Scalars strings_ x3 = "test"; _#Scalars bools_ x4 = True; print( " --------------------------------------------- \n"); print( " ------- SUMMARY OF WITH ASSIGNMENTS --------- \n"); print( " --------------------------------------------- \n"); print( " The calling input:\n"); print("%Compound \"0975.cmp\"\n"); print(" with\n"); print(" x1 = 3.0;\n"); print(" x2 = 2;\n"); print(" x3 = \"with\";\n"); print(" x4 = False;\n"); print("end\n"); print( " ---------------- Scalars -------------------- \n"); print( " x1 (1.0) : %.2lf\n", x1); print( " x2 (1) : %d\n", x2); print( " x3 (\"test\") : %s\n", x3); print( " x4 (True) : %s\n", x4.GetString()); _#print( " x6 : %s\n", x6); #if (x4) then # print(" x4 : TRUE\n"); #else # print(" x4 : FALSE\n"); #endIfo_ End 

### **Write2File** 

With the _Print_ command (see _Print_ ) one can write in the ORCA output. Nevertheless it might be that one would prefer to write to a different file. In _Compound_ one can achieve this using the _write2File_ command. The syntax follows closely the syntax of ‘fprintf’ command of the programming language C. The arguments definition and the syntax is identical with the syntax of the _Compound ‘Print’_ command with the addition that one should define a file object to send the printing. 

### **Syntax:** 

_Write2File(file variable, format string, [variables]);_ 

_Where:_ 

_file variable:_ is a predefined variable corresponding to an already open, through the _OpenFile_ command, file. 

_format string_ and _variables_ follow exactly the syntax of the _Print_ command, so for more details please refere to section 

_Print_ . 

**NOTE** Please remember once everything is writen to the file to close the file, using the _CloseFile_ command (see _CloseFile_ ). 

### **Example:** 

%Compound # ------------------------------------------------------------# This is to check all available write2String and # write2File options # ------------------------------------------------------------Variable xS = "test_"; Variable xI = 1; Variable final; Variable fp; Variable myFilename = "0955.txt"; #Create also a file object fp = OpenFile(myFilename, "w"); write2String(final, " ----- Test ----- \n"); write2File(fp, "%s", final); CloseFile(fp); print( " --------------------------------------------- \n"); print( " ------ SUMMARY OF WRITE2STRING AND --------- \n"); print( " -----WRITE2FILE --------- \n"); print( " --------------------------------------------- \n"); write2String(final, "%s", "constant" ); print( " Final : %s\n", final); write2String(final,"%s", "constant" ); #No space before the quotation marks print( " Final : %s\n", final); write2String(final, "%s", "constant" ); #More than one spaces before print( " Final : %s\n", final); write2String(final," %s", "constant" ); #No spaces before but more afterwards print( " Final : %s\n", final); write2String(final, " %s", "constant" ); #More spaces before and more afterwards print( " Final : %s\n", final); write2String(final, "%s", xS); print( " Final : %s\n", final); write2String(final, "%s_%d", xS, xI); print( " Final : %s_%d\n", final, xI); write2String(final, "%s_%d", xS,2*xI+1); print( " Final : %s\n", final); End 

### **Write2String** 

In case one needs to construct a string using some variables, _Compound_ provides the _Write2String_ command. The syntax of the command is identical with the _Write2File_ (see _Write2File_ ) command with the only exception that instead of a file we should provide the name of a variable that is already declared in the file. The syntax of the format and the variables used is identical with the _Print_ command (please refer to _Print_ . ) 

### **Syntax:** 

_Write2String(variable, format string, [variables]);_ 

_where:_ 

_variable:_ is the name of a variable that should already be declared. 

_format string_ and _variables_ follow exactly the syntax of the _Print_ command, so for more details please refer to section _Print_ . 

### **Example:** 

%Compound # ------------------------------------------------------------# This is to check all available write2String and # write2File options # ------------------------------------------------------------Variable xS = "test_"; Variable xI = 1; Variable final; Variable fp; Variable myFilename = "0955.txt"; #Create also a file object fp = OpenFile(myFilename, "w"); write2String(final, " ----- Test ----- \n"); write2File(fp, "%s", final); CloseFile(fp); print( " --------------------------------------------- \n"); print( " ------ SUMMARY OF WRITE2STRING AND --------- \n"); print( " -----WRITE2FILE --------- \n"); print( " --------------------------------------------- \n"); write2String(final, "%s", "constant" ); print( " Final : %s\n", final); write2String(final,"%s", "constant" ); #No space before the quotation marks print( " Final : %s\n", final); write2String(final, "%s", "constant" ); #More than one spaces before print( " Final : %s\n", final); write2String(final," %s", "constant" ); #No spaces before but more afterwards print( " Final : %s\n", final); write2String(final, " %s", "constant" ); #More spaces before and more afterwards print( " Final : %s\n", final); write2String(final, "%s", xS); print( " Final : %s\n", final); write2String(final, "%s_%d", xS, xI); print( " Final : %s_%d\n", final, xI); write2String(final, "%s_%d", xS,2*xI+1); print( " Final : %s\n", final); End 

## **8.3.2 Predefined Compound methods via the simple input** 

For a number of standard composite workflows, _Compound_ offers predefined method files ( _.cmp_ files that are distributed together with the program). These can be activated directly from the simple input line with the _!COMPOUND[NAME]_ keyword, where _NAME_ is one of the methods listed below. When such a keyword is found, _Compound_ is automatically activated and the corresponding _.cmp_ file is used to run the workflow. The predefined methods cover basis-set extrapolations, the _Gn_ , _Wn_ and _ccCA_ composite methods, ab initio ligand field theory, X-ray spectroscopy and solvation. 

### **Example:** 

_# G2(MP2) composite method through the simple input_ ! COMPOUND[G2-MP2] *xyz 0 1 H 0.0 0.0 0.0 H 0.0 0.0 0.8 * 

The following methods are available: 

Table 8.3: Predefined Compound methods. 

|Simple input keyword|Description|
|---|---|
|=== Information ===||
|COMPOUND[PRINT-ALLMETHODS]|Print all available predefined methods to the output.|
|COMPOUND[PRINT-ALLDESCRIPTI<br>=== Basis set extrapolations ===|ONS]<br>Print the description of all predefined methods to the output.|
|COMPOUND[EXTRAPOLATE-EP1-MD|CI]<br>First-order extrapolation of the MDCI correlation energy.|
|COMPOUND[EXTRAPOLATE-EP1-MP|2]<br>First-order extrapolation of the MP2 correlation energy.|
|COMPOUND[EXTRAPOLATE-EP2-DL|<br>PNO]<br>Second-order extrapolation of the DLPNO correlation energy.|
|COMPOUND[EXTRAPOLATE-EP2-MP|<br>2]<br>Second-order extrapolation of the MP2 correlation energy.|
|COMPOUND[EXTRAPOLATE-EP3-DL|PNO]<br>Third-order extrapolation of the DLPNO correlation energy.|
|COMPOUND[EXTRAPOLATE-EP3-MP|<br>2]<br>Third-order extrapolation of the MP2 correlation energy.|
|COMPOUND[EXTRAPOLATE-PETERS|ON]<br>Peterson basis set extrapolation.|
|COMPOUND[EXTRAPOLATE-XANTHE|AS-FELLER]<br>Xantheas-Feller basis set extrapolation.|
|COMPOUND[EXTRAPOLATE-PNO]|<br>PNO-based basis set extrapolation.|
|COMPOUND[DLPNO-CC-ENERGY]|<br>DLPNO-CC energies in a compound workflow.|
|COMPOUND[ITERATIVE_OPTIMIZA|TION]<br>Iterative optimization workflow.|
|=== Composite methods (Gn / Wn||
|/ ccCA) ===||
|COMPOUND[G2-MP2]|G2(MP2) composite method.|
|COMPOUND[G2-MP2-ATOM]|G2(MP2) composite method for atoms.|
|COMPOUND[G2-MP2-SV]|<br>G2(MP2/SV) composite method.|
|COMPOUND[G2-MP2-SV-ATOM]|<br>G2(MP2/SV) composite method for atoms.|
|COMPOUND[G2-MP2-SVP]|G2(MP2/SVP) composite method.|
|COMPOUND[G2-MP2-SVP-ATOM]|G2(MP2/SVP) composite method for atoms.|
|COMPOUND[W2-2]|W2.2 composite method.|
|COMPOUND[CCCA-DZ-QCISD-T]|ccCA with a DZ basis (QCISD(T) based).|
|COMPOUND[CCCA-DZ-QCISD-T-AT|OM]<br>ccCA with a DZ basis (QCISD(T) based) for atoms.|
|COMPOUND[CCCA-TZ-QCISD-T]|ccCA with a TZ basis (QCISD(T) based).|
|COMPOUND[CCCA-TZ-QCISD-T-AT|<br>OM]<br>ccCA with a TZ basis (QCISD(T) based) for atoms.|
|COMPOUND[CCCA-ATZ-QCISD-T]|ccCA with an aTZ basis (QCISD(T) based).|
|COMPOUND[CCCA-ATZ-QCISD-T-A|TOM]<br>ccCA with an aTZ basis (QCISD(T) based) for atoms.|
|COMPOUND[CCCA-CBS-1]|ccCA CBS variant 1 (QCISD(T) based).|
|COMPOUND[CCCA-CBS-1-ATOM]|ccCA CBS variant 1 (QCISD(T) based) for atoms.|
|COMPOUND[CCCA-CBS-2]|ccCA CBS variant 2 (QCISD(T) based).|
|COMPOUND[CCCA-CBS-2-ATOM]|ccCA CBS variant 2 (QCISD(T) based) for atoms.|
|=== Ab initio ligand field theory<br>===||
|COMPOUND[AILFT_1SHELL]|Ab initio ligand field theory for a single d-shell.|
|COMPOUND[AILFT_2SHELL]|Ab initio ligand field theory for two d-shells.|
|=== X-ray spectroscopy ===|i|
|COMPOUND[MRCI-XAS]|X-ray absorption spectrum at the MRCI level.|
|COMPOUND[CASCI-NEVPT2-XAS-X|<br>MCD]<br>X-ray absorption and XMCD spectra at the CASCI/NEVPT2 level.|
|COMPOUND[MREOM-XAS]|X-ray absorption spectrum with MR-EOM.|
|=== Solvation ===||
|COMPOUND[DFT-SOLVATION-ENER|GY]<br>DFT solvation free energy workflow.|
|COMPOUND[DFT-DIPOLE-MOMENT-|SOLVENT-INDUCTION]<br>DFT dipole moment solvent induction workflow.|

## **8.3.3 List of known Properties** 

The name and a sort explanation of all the known variables that can be automatically recovered, from the property file, are given in the next table: 

Table 8.4: Variables, known to the compound block, with short explanation. 

|Keyword|Description||
|---|---|---|
|=== AUTOCI ===|||
|||continues on next page|

Table 8.4 – continued from previous page 

|Keyword|Description|
|---|---|
|AUTOCI_REF_ENERGY<br>AUTOCI_CORR_ENERGY|AutoCI Reference Energy<br>AutoCI Correlation Energy|
|AUTOCI_TOTAL_ENERGY|AutoCI Total Energy|
|AUTOCINUCLEARGRADIENT|AutoCI Energy nuclear gradient|
|__<br>AUTOCI_NUCLEAR_GRADIENT_NORM|<br>AutoCI Norm of the nuclear gradient|
|AUTOCI_NUCLEAR_GRADIENT_ATOM_NUMBERS|AutoCI Atomic numbers of the atoms in the gradient|
|AUTOCI_DIPOLE_MAGNITUDE|<br>AutoCI Dipole moment magnitude|
|AUTOCI_DIPOLE_ELEC_CONTRIB|AutoCI Electronic contribution to dipole moment|
|AUTOCI_DIPOLE_NUC_CONTRIB|AutoCI Nuclear contribution to dipole moment<br>|
|AUTOCI_DIPOLE_TOTAL|AutoCI Total dipole moment|
|AUTOCI_POLAR_ISOTROPIC|AutoCI Isotropic polarizability|
|AUTOCI_POLAR_RAW|AutoCI Raw polarizability tensor<br>|
|AUTOCI_POLAR_DIAG_TENSOR|AutoCI Diagonalized polarizability tensor|
|AUTOCIPOLARORIENTATION|AutoCI Polarizability orientation (eigenvectors)|
|__<br>AUTOCI_QUADRUPOLE_MOMENT_ISOTROPIC|<br>AutoCI Isotropic quadrupole moment|
|AUTOCI_QUADRUPOLE_MOMENT_DIAG_TENSOR|AutoCI Diagonalized quadrupole tensor|
|AUTOCI_QUADRUPOLE_MOMENT_ELEC_CONTRIB|<br>AutoCI Electronic contribution to quadrupole moment<br>|
|AUTOCI_QUADRUPOLE_MOMENT_NUC_CONTRIB|AutoCI Nuclear contribution to quadrupole moment|
|AUTOCIQUADRUPOLEMOMENTTOTAL|AutoCI Total quadrupole moment|
|___<br>AUTOCI_D_TENSOR_EIGENVALUES|<br>AutoCI D tensor eigenvalues|
|AUTOCI_D_TENSOR_EIGENVECTORS|AutoCI D tensor eigenvectors|
|AUTOCIDTENSORRAW|<br>AutoCI raw D tensor|
|___<br>AUTOCI_D_TENSOR_D|<br>AutoCI D value of the D tensor|
|AUTOCI_D_TENSOR_E|AutoCI E value of the D tensor|
|AUTOCI_D_TENSOR_MULTIPLICITY|AutoCI multiplicity|
|AUTOCI_G_TENSOR_RAW|AutoCI Raw G Tensor|
|AUTOCI_G_TENSOR_ELEC<br>|AutoCI Electronic part of G Tensor<br>|
|AUTOCI_G_TENSOR_TOT|AutoCI Total G Tensor|
|AUTOCI_G_TENSOR_ISO<br>|AutoCI Isotropic g value<br>AtCI G T itti it|
|AUTOCI_G_TENSOR_ORIENTATION<br>=== CASSCF ===|uo  ensor orenaon (egenvecors)|
|DCDCAS_NUM_OF_MULTS<br>|Number of DCDCAS spin multiplicities<br>|
|DCDCAS_NUM_OF_ELECTRONS<br>DCDCAS_NUM_OF_ACTIVE_ELECTRONS|DCD-CASSCF number of electrons<br>DCD-CASSCF number of active electrons|
|DCDCAS_NUM_OF_ACTIVE_ORBITALS<br>DCDCAS_FINAL_ENERGY|DCD-CASSCF number of active orbitals<br>DCDCAS energy|
|MSPT2_NUM_OF_MULTS|MS-PT2 number of multiplicities (blocks)|
|MSPT2_NUM_OF_ELECTRONS|<br>MS-PT2 number of electrons<br>|
|MSPT2_NUM_OF_ACTIVE_ELECTRONS|MS-PT2 number of active electrons|
|MSPT2_NUM_OF_ACTIVE_ORBITALS<br>MSPT2_FINAL_ENERGY|MS-PT2 number of active orbitals<br>MS-PT2 final energy|
|MSPT2_ENERGIES|MS-PT2 total energy|
|PT2_NUM_OF_MULTS|<br>CASPT2 spin multiplicities|
|PT2_NUM_OF_ELECTRONS|PT2 number of electrons|
|PT2_NUM_OF_ACTIVE_ELECTRONS<br>|PT2 number of active electrons<br>|
|PT2_NUM_OF_ACTIVE_ORBITALS|PT2 number of active orbitals|
|PT2_FINAL_ENERGY|CASPT2 energy|
|PT2_ENERGIES|<br>PT2 total energy<br>|
|CASSCF_NUM_OF_MULTS|CASSCF number of multiplicities (blocks)|
|CASSCFNUMOFELECTRONS|CASSCF number of electrons|
|___<br>CASSCF_NUM_OF_ACTIVE_ELECTRONS|CASSCF number of active electrons|
|CASSCF_NUM_OF_ACTIVE_ORBITALS|CASSCF number of active orbitals|
|CASSCFFINALENERGY|CASSCF final ener|
|__<br>CASSCF_ENERGIES|igy<br>CASSCF total energy|
|CASSCF_DIPOLE_MAGNITUDE|CASSCF dipole moment magnitude|
|CASSCF_DIPOLE_ELEC_CONTRIB|<br>CASSCF electronic contribution to the dipole moment|
|CASSCF_DIPOLE_NUC_CONTRIB|CASSCF nuclear contribution to the dipole moment|
|CASSCFDIPOLETOTAL|CASSCF total dipole moment|
|__<br>CASSCF_POLAR_ISOTROPIC|<br>CASSCF isotropic polarizability|
|CASSCF_POLAR_RAW|CASSCF raw polarizability tensor|
|CASSCF_POLAR_DIAG_TENSOR|<br>CASSCF diagonalized polarizability tensor<br>|
|CASSCF_POLAR_ORIENTATION|CASSCF orientation (eigenvectors)|
|CASSCF_QUADRUPOLE_MOMENT_ISOTROPIC<br>|CASSCF isotropic quadrupole moment<br>|
|CASSCF_QUADRUPOLE_MOMENT_DIAG_TENSOR<br>CASSCF_QUADRUPOLE_MOMENT_ELEC_CONTRIB|CASSCF diagonalized quadrupole tensor<br>CASSCF electronic contribution to the quadrupole moment|
|CASSCF_QUADRUPOLE_MOMENT_NUC_CONTRIB|<br>CASSCF nuclear contribution to the quadrupole moment<br>|
|CASSCF_QUADRUPOLE_MOMENT_TOTAL|CASSCF total quadrupole moment|
|D_TENSOR_CASSCF_2NDORDER_EIGENVALUES<br>|CASSCF D tensor (2nd order) D tensor eigenvalues<br>|
|D_TENSOR_CASSCF_2NDORDER_RAW_EIGENVECTORS<br>D_TENSOR_CASSCF_2NDORDER_D|CASSCF D tensor (2nd order) raw D tensor eigenvectors<br>CASSCF D tensor (2nd order) D value of the D tensor|

continues on next page 

Table 8.4 – continued from previous page 

|Keyword|Description|
|---|---|
|D_TENSOR_CASSCF_2NDORDER_E<br>D_TENSOR_CASSCF_2NDORDER_MULTIPLICITY|CASSCF D tensor (2nd order) E value of the D tensor<br>CASSCF D tensor (2nd order) multiplicity|
|D_TENSOR_CASSCF_2NDORDER_ES_EIGENVALUES|CASSCF D tensor (2nd order, excited states) D tensor eigenvalues|
|D_TENSOR_CASSCF_2NDORDER_ES_RAW_EIGENVECTORS|CASSCF D tensor (2nd order, excited states) raw D tensor eigenvectors<br>|
|D_TENSOR_CASSCF_2NDORDER_ES_D|CASSCF D tensor (2nd order, excited states) D value of the D tensor|
|D_TENSOR_CASSCF_2NDORDER_ES_E|CASSCF D tensor (2nd order, excited states) E value of the D tensor|
|D_TENSOR_CASSCF_2NDORDER_ES_MULTIPLICITY|<br>CASSCF D tensor (2nd order, excited states) multiplicity|
|D_TENSOR_NEVPT2_2NDORDER_EIGENVALUES|NEVPT2 D tensor (2nd order) D tensor eigenvalues|
|D_TENSOR_NEVPT2_2NDORDER_RAW_EIGENVECTORS<br>|NEVPT2 D tensor (2nd order) raw D tensor eigenvectors<br>|
|D_TENSOR_NEVPT2_2NDORDER_D|NEVPT2 D tensor (2nd order) D value of the D tensor|
|D_TENSOR_NEVPT2_2NDORDER_E|NEVPT2 D tensor (2nd order) E value of the D tensor|
|D_TENSOR_NEVPT2_2NDORDER_MULTIPLICITY|NEVPT2 D tensor (2nd order) multiplicity<br>|
|D_TENSOR_NEVPT2_2NDORDER_ES_EIGENVALUES|NEVPT2 D tensor (2nd order, excited states) D tensor eigenvalues|
|DTENSORNEVPT22NDORDERESRAWEIGENVECTORS|NEVPT2 D tensor (2nd order, excited states) raw D tensor eigenvectors|
|______<br>D_TENSOR_NEVPT2_2NDORDER_ES_D|<br>NEVPT2 D tensor (2nd order, excited states) D value of the D tensor|
|D_TENSOR_NEVPT2_2NDORDER_ES_E|NEVPT2 D tensor (2nd order, excited states) E value of the D tensor|
|D_TENSOR_NEVPT2_2NDORDER_ES_MULTIPLICITY|NEVPT2 D tensor (2nd order, excited states) multiplicity<br>|
|D_TENSOR_CUSTOM_2NDORDER_EIGENVALUES|CAS-custom D tensor (2nd order) D tensor eigenvalues|
|D_TENSOR_CUSTOM_2NDORDER_RAW_EIGENVECTORS<br>|CAS-custom D tensor (2nd order) raw D tensor eigenvectors<br>2   l f h|
|D_TENSOR_CUSTOM_2NDORDER_D<br>D_TENSOR_CUSTOM_2NDORDER_E|CAS-custom D tensor (nd order) D vaue o te D tensor<br>CAS-custom D tensor (2nd order) E value of the D tensor|
|D_TENSOR_CUSTOM_2NDORDER_MULTIPLICITY<br>|<br>CAS-custom D tensor (2nd order) multiplicity<br>|
|D_TENSOR_CUSTOM_2NDORDER_ES_EIGENVALUES|CAS-custom D tensor (2nd order, excited states) D tensor eigenvalues|
|DTENSORCUSTOM2NDORDERESRAWEIGENVECTORS|CAS-custom D tensor (2nd order, excited states) raw D tensor eigenvectors|
|______<br>D_TENSOR_CUSTOM_2NDORDER_ES_D|<br>CAS-custom D tensor (2nd order, excited states) D value of the D tensor<br>|
|D_TENSOR_CUSTOM_2NDORDER_ES_E|CAS-custom D tensor (2nd order, excited states) E value of the D tensor|
|D_TENSOR_CUSTOM_2NDORDER_ES_MULTIPLICITY<br>|CAS-custom D tensor (2nd order, excited states) multiplicity<br>|
|CASSCF_D_TENSOR_EIGENVALUES|CASSCF D tensor eigenvalues|
|CASSCF_D_TENSOR_RAW_EIGENVECTORS<br>|CASSCF raw D tensor eigenvectors<br>CASSCF D l f th D t|
|CASSCF_D_TENSOR_D<br>CASSCF_D_TENSOR_E|vaue o e  ensor<br>CASSCF E value of the D tensor|
|CASSCFDTENSORMULTIPLICITY|CASSCF multiplicity|
|___<br>CASSCF_G_MATRIX_RAW|<br>CASSCF raw G tensor|
|CASSCF_G_MATRIX_ELEC|CASSCF electronic part of the G tensor|
|CASSCF_G_MATRIX_TOT|<br>CASSCF total G tensor<br>|
|CASSCF_G_MATRIX_ISO|CASSCF isotropic g value|
|CASSCFGMATRIXORIENTATION|CASSCF orientation (eigenvectors)|
|___<br>=== CIPSI ===||
|CIPSI_SPIN_MULTIPLICITY|CIPSI spin multiplicity|
|CIPSI_NUM_OF_ROOTS<br>|Number of roots in CIPSI<br>|
|CIPSI_FINAL_ENERGY|Final CIPSI energy|
|CIPSI_ENERGIES<br>=== CIS ===|All CIPSI energies|
|<br>CIS_REF_ENERGY<br>CISENERGIES|CIS reference state energy<br>CIS total energy|
|_<br>CIS_DO_TRIPLETS<br>CIS_MODE|<br>CIS whether triplets are calculated (multiplicity+1)<br>CIS calculation mode|
|CIS_MULTS|CIS multiplicity<br>|
|CIS_NUCLEAR_GRADIENT|CIS nuclear gradient|
|CISNUCLEARGRADIENTNORM|CIS norm of the nuclear gradient|
|___<br>CIS_NUCLEAR_GRADIENT_ATOM_NUMBERS|<br>CIS atomic numbers of the atoms in the gradient|
|CIS_DIPOLE_MAGNITUDE|CIS dipole moment magnitude|
|CISDIPOLEELECCONTRIB|<br>CIS electronic contribution to the diole moment|
|___<br>CIS_DIPOLE_NUC_CONTRIB|p<br>CIS nuclear contribution to the dipole moment|
|CISDIPOLETOTAL|CIS total dipole moment|
|__<br>CIS_POLAR_ISOTROPIC|<br>CIS isotropic polarizability<br>|
|CIS_POLAR_RAW|CIS raw polarizability tensor|
|CIS_POLAR_DIAG_TENSOR<br>CIS_POLAR_ORIENTATION|CIS diagonalized polarizability tensor<br>CIS orientation (eigenvectors)|
|CIS_QUADRUPOLE_MOMENT_ISOTROPIC|CIS isotropic quadrupole moment|
|CIS_QUADRUPOLE_MOMENT_DIAG_TENSOR<br>CIS_QUADRUPOLE_MOMENT_ELEC_CONTRIB|<br>CIS diagonalized quadrupole tensor<br>CIS electronic contribution to the quadrupole moment|
|CIS_QUADRUPOLE_MOMENT_NUC_CONTRIB<br>|CIS nuclear contribution to the quadrupole moment<br>|
|CIS_QUADRUPOLE_MOMENT_TOTAL|CIS total quadrupole moment|
|CIS_D_TENSOR_EIGENVALUES|CIS D tensor eigenvalues|
|CISDTENSORRAWEIGENVECTORS|<br>CIS raw D tensor eienvectors|
|____<br>CIS_D_TENSOR_D|g<br>CIS D value of the D tensor|
|CIS_D_TENSOR_E<br>|CIS E value of the D tensor<br>CIS lilii|
|CIS_D_TENSOR_MULTIPLICITY<br>CIS_G_MATRIX_RAW|mutpcty<br>CIS raw G tensor|

continues on next page 

Table 8.4 – continued from previous page 

|Keyword|Description|
|---|---|
|CIS_G_MATRIX_ELEC<br>CIS_G_MATRIX_TOT|CIS electronic part of the G tensor<br>CIS total G tensor|
|CIS_G_MATRIX_ISO|CIS isotropic g value|
|CIS_G_MATRIX_ORIENTATION<br>|CIS orientation (eigenvectors)|
|=== DBOC ===<br>DBOC_ENERGY<br>DFT|Diagonal Born-Oppenheimer energy correction|
|===  ===<br>DFT_NUM_OF_ALPHA_EL|Number of alpha electrons|
|DFTNUMOFBETAEL|Number of beta electrons|
|____<br>DFT_NUM_OF_TOTAL_EL|<br>Total number of electrons|
|DFT_TOTAL_EN|DFT Total energy|
|DFT_EXCHANGE_EN|<br>DFT Exchange energy<br>|
|DFT_CORR_EN|DFT Correlation energy|
|DFTXCEN|DFT Exchange-Correlation energy|
|__<br>DFT_NON_LOC_EN|<br>DFT Non-local correlation energy|
|DFT_EMBED_CORR|DFT Embedding correction|
|BS_HIGHSPIN_EN|<br>Broken symmetry energy of the high-spin state<br>|
|BS_BROKENSYM_EN|Broken symmetry energy of the broken-symmetry state|
|BS_HIGHSPIN_S<br>BS_HIGHSPIN_S2|Broken symmetry S value of the high-spin state<br>Broken symmetry S² value of the high-spin state<br>|
|BS_BROKENSYM_S2|Broken symmetry S² value of the broken-symmetry state|
|=== Electric Properties ===||
|<br>DIPOLE_MOMENT_METHOD|method|
|DIPOLE_MOMENT_DENSITY_TYPE<br>DIPOLE_MOMENT_DENSITY_LEVEL|density type<br>density level<br>|
|DIPOLE_MOMENT_MAGNITUDE|dipole moment magnitude|
|DIPOLE_MOMENT_ELEC_CONTRIB<br>|electronic contribution to the dipole moment<br>|
|DIPOLE_MOMENT_NUC_CONTRIB<br>DIPOLE_MOMENT_TOTAL|nuclear contribution to the dipole moment<br>total dipole moment|
|POLAR_ISOTROPIC|<br>isotropic polarizability<br>|
|POLAR_RAW|raw polarizability tensor|
|POLAR_DIAG_TENSOR<br>|diagonalized polarizability tensor<br>|
|POLAR_ORIENTATION<br>QUADRUPOLE_MOMENT_ISOTROPIC|orientation (eigenvectors)<br>isotropic quadrupole moment|
|QUADRUPOLE_MOMENT_DIAG_TENSOR|diagonalized quadrupole tensor<br>|
|QUADRUPOLE_MOMENT_ELEC_CONTRIB|electronic contribution to the quadrupole moment|
|QUADRUPOLEMOMENTNUCCONTRIB|nuclear contribution to the quadrupole moment|
|___<br>QUADRUPOLE_MOMENT_TOTAL<br>=== ESD ===|<br>total quadrupole moment|
|ESDFLUORRATECONSTANT|ESD fluorescence rate constant|
|___<br>=== Extrapolation ===|l|
|EXTRAP_SCF_ENERGIES<br>EXTRAPCBSSCF|SCF energies for various basis sets<br>Etltd SCF  (CBS liit)|
|__<br>EXTRAP_CORR_ENERGIES|xrapoae  energy  m<br>Correlation energies for different basis sets|
|EXTRAPCBSCORR|Extrapolated correlation energy|
|__<br>EXTRAP_CBS_TOTAL|<br>Extrapolated total energy|
|EXTRAP_CCSDT_X|(T) contribution to energy|
|EXTRAP_NUM_OF_ENERGIES<br>|<br>Number of basis sets used in extrapolation|
|=== gCP Correction ===<br>GCP_CORRECTION<br>|Geometrical counterpoise (gCP) energy correction|
|=== Hessian ===||
|HESSIAN_HESS|Hessian matrix|
|HESSIAN_MODES<br>=== ICE ===|Hessian matrix or vibrational modes|
|ICE_DIPOLE_MAGNITUDE|ICE dipole moment magnitude|
|ICE_DIPOLE_ELEC_CONTRIB|<br>ICE electronic contribution to the dipole moment|
|ICE_DIPOLE_NUC_CONTRIB|ICE nuclear contribution to the dipole moment|
|ICEDIPOLETOTAL|ICE total dipole moment|
|__<br>ICE_POLAR_ISOTROPIC|<br>ICE isotropic polarizability|
|ICE_POLAR_RAW|ICE raw polarizability tensor|
|ICE_POLAR_DIAG_TENSOR|<br>ICE diagonalized polarizability tensor<br>|
|ICE_POLAR_ORIENTATION|ICE orientation (eigenvectors)|
|ICEQUADRUPOLEMOMENTISOTROPIC|ICE isotropic quadrupole moment|
|___<br>ICE_QUADRUPOLE_MOMENT_DIAG_TENSOR|<br>ICE diagonalized quadrupole tensor|
|ICE_QUADRUPOLE_MOMENT_ELEC_CONTRIB<br>ICEUADRUPOLEMOMENTNUCCONTRIB|ICE electronic contribution to the quadrupole moment<br>ICE nuclear contribution to the uadruole moment|
|_Q___<br>ICE_QUADRUPOLE_MOMENT_TOTAL|qp<br>ICE total quadrupole moment|
|ICE_D_TENSOR_EIGENVALUES<br>|ICE D tensor eigenvalues<br>ICE  D  i|
|ICE_D_TENSOR_RAW_EIGENVECTORS<br>ICE_D_TENSOR_D|raw  tensor egenvectors<br>ICE D value of the D tensor|

continues on next page 

Table 8.4 – continued from previous page 

|Keyword|Description|
|---|---|
|ICE_D_TENSOR_E<br>ICE_D_TENSOR_MULTIPLICITY|ICE E value of the D tensor<br>ICE multiplicity|
|ICE_G_MATRIX_RAW|ICE raw G tensor|
|ICE_G_MATRIX_ELEC<br>ICE_G_MATRIX_TOT|ICE electronic part of the G tensor<br>ICE total G tensor|
|ICE_G_MATRIX_ISO|ICE isotropic g value|
|ICE_G_MATRIX_ORIENTATION<br>|<br>ICE orientation (eigenvectors)|
|=== General Job Information ===||
|JOB_INFO_MULT|Spin multiplicity<br>|
|JOB_INFO_CHARGE|Molecular charge|
|JOB_INFO_NUM_OF_ATOMS|Number of atoms|
|JOB_INFO_NUM_OF_EL|Number of electrons<br>|
|JOB_INFO_NUM_OF_FC_EL|Number of frozen core electrons|
|JOB_INFO_NUM_OF_CORR_EL<br>|Job info number of correlated electrons<br>|
|JOB_INFO_NUM_OF_BASIS_FUNCS|Number of basis functions|
|JOB_INFO_NUM_OF_AUXC_BASIS_FUNCS|Number of auxiliary C basis functions|
|JOB_INFO_NUM_OF_AUXJ_BASIS_FUNCS|Job info number of auxiliary (J) basis functions<br>|
|JOB_INFO_NUM_OF_AUXJK_BASIS_FUNCS|Number of auxiliary JK basis functions|
|JOB_INFO_NUM_OF_AUX_CABS_BASIS_FUNCS|Number of auxiliary JK CABS basis functions|
|JOB_INFO_TOTAL_EN<br>=== Job Status ===|<br>Final total energy|
|VERSION<br>|ORCA version string<br>|
|LAST_MODULE|Name of the last executed module|
|JOBSTATUS|Calculation status (Running / NORMAL TERMINATION / NOT NOR-|
|_|<br>MAL TERMINATION)|
|=== Magnetic Properties ===||
|NMR_NUM_OF_NUCS<br>|NMR number of nuclei<br>|
|NMR_S_ISO<br>D_TENSOR_EIGENVALUES|NMR isotropic shielding<br>D tensor D tensor eigenvalues|
|D_TENSOR_RAW_EIGENVECTORS|<br>D tensor raw D tensor eigenvectors<br>|
|D_TENSOR_D|D tensor D value of the D tensor|
|DTENSORE|D tensor E value of the D tensor|
|__<br>D_TENSOR_MULTIPLICITY|D tensor multiplicity|
|G_MATRIX_RAW|G tensor raw G tensor|
|G_MATRIX_ELEC<br>G_MATRIX_TOT|G tensor electronic part of the G tensor<br>G tensor total G tensor|
|G_MATRIX_ISO|G tensor isotropic g value|
|G_MATRIX_ORIENTATION|<br>G tensor orientation (eigenvectors)|
|MAGNETIZABILITY_RAW|Magnetizability magnetizability tensor (raw)|
|MAGNETIZABILITY_TOT<br>|Magnetizability total magnetizability<br>|
|MAGNETIZABILITY_ISO|Magnetizability isotropic magnetizability|
|MAGNETIZABILITY_ORIENTATION|Magnetizability orientation (eigenvectors)|
|EPRNMR_SSC_NUM_OF_NUC_PAIRS|<br>Nuclear pairs used for SSC calculations<br>|
|EPRNMR_SSC_NUM_OF_NUC_PAIRS_DSO|Nuclear pairs for DSO terms|
|EPRNMRSSCNUMOFNUCPAIRSPSO|Nuclear pairs for PSO terms|
|______<br>EPRNMR_SSC_NUM_OF_NUC_PAIRS_FC|<br>Nuclear pairs for Fermi Contact (FC) terms|
|EPRNMR_SSC_NUM_OF_NUC_PAIRS_SD|Nuclear pairs for Spin Dipole (SD) terms|
|EPRNMR_SSC_NUM_OF_NUC_PAIRS_SD_FC|<br>Nuclear pairs for SD/FC mixed terms<br>|
|EPRNMR_SSC_NUM_OF_NUCLEI_PSO|Nuclei involved in PSO perturbation|
|EPRNMRSSCNUMOFNUCLEIFC|Nuclei involved in SD/FC perturbation|
|_____<br>EPRNMR_SSC_PAIRS_INFO|<br>EPR/NMR spin-spin coupling pair information<br>|
|EPRNMR_SSC_PAIRS_DISTANCES<br>EPRNMR_SSC_PAIRS_TOTAL_SSCISO<br>|EPR/NMR spin-spin coupling pair distances<br>EPR/NMR spin-spin coupling total isotropic spin-spin coupling per pair|
|=== MCRPA ===<br>MCRPADIPOLEMAGNITUDE|MCRPA dipole moment magnitude|
|__<br>MCRPA_DIPOLE_ELEC_CONTRIB|<br>MCRPA electronic contribution to the dipole moment<br>|
|MCRPA_DIPOLE_NUC_CONTRIB<br>MCRPADIPOLETOTAL|MCRPA nuclear contribution to the dipole moment<br>MCRPA total dipole moment|
|__<br>MCRPA_POLAR_ISOTROPIC|<br>MCRPA isotropic polarizability|
|MCRPAPOLARRAW|MCRPA raw polarizability tensor|
|__<br>MCRPA_POLAR_DIAG_TENSOR|<br>MCRPA diagonalized polarizability tensor<br>|
|MCRPA_POLAR_ORIENTATION|MCRPA orientation (eigenvectors)|
|MCRPAQUADRUPOLEMOMENTISOTROPIC|MCRPA isotropic quadrupole moment|
|___<br>MCRPA_QUADRUPOLE_MOMENT_DIAG_TENSOR|<br>MCRPA diagonalized quadrupole tensor|
|MCRPA_QUADRUPOLE_MOMENT_ELEC_CONTRIB|MCRPA electronic contribution to the quadrupole moment|
|MCRPA_QUADRUPOLE_MOMENT_NUC_CONTRIB|<br>MCRPA nuclear contribution to the quadrupole moment<br>|
|MCRPA_QUADRUPOLE_MOMENT_TOTAL|MCRPA total quadrupole moment|
|MCRPA_D_TENSOR_EIGENVALUES<br>|MCRPA D tensor eigenvalues<br>i|
|MCRPA_D_TENSOR_RAW_EIGENVECTORS<br>MCRPA_D_TENSOR_D|MCRPA raw D tensor egenvectors<br>MCRPA D value of the D tensor|

continues on next page 

Table 8.4 – continued from previous page 

|Keyword|Description|
|---|---|
|MCRPA_D_TENSOR_E<br>|MCRPA E value of the D tensor<br>MCRPA ltiliit|
|MCRPA_D_TENSOR_MULTIPLICITY|mupcy<br>|
|MCRPA_G_MATRIX_RAW<br>MCRPA_G_MATRIX_ELEC|MCRPA raw G tensor<br>MCRPA electronic part of the G tensor<br>|
|MCRPA_G_MATRIX_TOT|MCRPA total G tensor|
|MCRPA_G_MATRIX_ISO<br>|MCRPA isotropic g value<br>|
|MCRPA_G_MATRIX_ORIENTATION<br>=== MDCI ===|MCRPA orientation (eigenvectors)|
|MDCI_REF_ENERGY<br>|MDCI reference energy<br>|
|MDCI_CORR_ENERGY|MDCI correlation energy|
|MDCI_TOTAL_ENERGY|MDCI total energy|
|MDCI_ALPHA_ALPHA_CORR_ENERGY|<br>MDCI alpha-alpha correlation energy contribution<br>|
|MDCI_BETA_BETA_CORR_ENERGY|MDCI beta-beta correlation energy contribution|
|MDCI_ALPHA_BETA_CORR_ENERGY<br>MDCI_DSINGLET_CORR_ENERGY|MDCI alpha-beta correlation energy contribution<br>MDCI doublet-singlet correlation energy contribution|
|MDCI_DTRIPLET_CORR_ENERGY|MDCI doublet-triplet correlation energy contribution|
|MDCI_SSINGLET_CORR_ENERGY|MDCI singlet-singlet correlation energy contribution<br>|
|MDCI_STRIPLET_CORR_ENERGY|MDCI singlet-triplet correlation energy contribution|
|MDCI_TRIPLES_ENERGY|MDCI triples energy contribution|
|MDCI_ALL_ELECTRONS|<br>MDCI total number of electrons<br>|
|MDCI_CORR_ELECTRONS|MDCI number of correlated electrons|
|MDCICORRALPHAELECTRONS|MDCI number of alpha correlated electrons|
|___<br>MDCI_CORR_BETA_ELECTRONS<br>MDCI_NUCLEAR_GRADIENT|<br>MDCI number of beta correlated electrons<br>MDCI nuclear gradient|
|MDCINUCLEARGRADIENTNORM|<br>MDCI norm of the nuclear radient|
|___<br>MDCI_NUCLEAR_GRADIENT_ATOM_NUMBERS|g<br>MDCI atomic numbers of the atoms in the gradient|
|MDCIDIPOLEMAGNITUDE|MDCI Dipole moment (Debye)|
|__<br>MDCI_DIPOLE_ELEC_CONTRIB|<br>MDCI Electronic contribution to dipole moment|
|MDCI_DIPOLE_NUC_CONTRIB|MDCI Nuclear contribution to dipole moment|
|MDCI_DIPOLE_TOTAL|MDCI Total dipole moment<br>|
|MDCI_POLAR_ISOTROPIC|MDCI Isotropic polarizability|
|MDCI_POLAR_RAW|MDCI Raw polarizability tensor|
|MDCI_POLAR_DIAG_TENSOR|<br>MDCI Diagonalised polarizability tensor|
|MDCI_POLAR_ORIENTATION|MDCI orientation (eigenvectors)|
|MDCIQUADRUPOLEISOTROPIC|MDCI Isotropic quadrupole moment|
|__<br>MDCI_QUADRUPOLE_DIAG_TENSOR|<br>MDCI Quadrupole moment diagonalised tensor|
|MDCI_QUADRUPOLE_ELEC_CONTRIB|MDCI Electronic contribution to quadrupole moment|
|MDCI_QUADRUPOLE_NUC_CONTRIB|<br>MDCI Nuclear contribution to quadrupole moment<br>|
|MDCI_QUADRUPOLE_TOTAL|MDCI Total quadrupole moment|
|MDCIDTENSOREIGENVALUES|MDCI D tensor eigenvalues|
|___<br>MDCI_D_TENSOR_RAW_EIGENVECTORS|<br>MDCI raw D tensor eigenvectors|
|MDCI_D_TENSOR_D|MDCI D value of the D tensor|
|MDCI_D_TENSOR_E|MDCI E value of the D tensor<br>|
|MDCI_D_TENSOR_MULTIPLICITY|MDCI multiplicity|
|MDCIGMATRIXRAW|MDCI raw G tensor|
|___<br>MDCI_G_MATRIX_ELEC|MDCI electronic part of the G tensor<br>|
|MDCI_G_MATRIX_TOT|MDCI total G tensor|
|MDCI_G_MATRIX_ISO<br>|MDCI isotropic g value<br>|
|MDCI_G_MATRIX_ORIENTATION<br>=== MP2 ===|MDCI orientation (eigenvectors)|
|MP2_REF_ENERGY|MP2 reference energy<br>|
|MP2_CORR_ENERGY|MP2 Correlation energy|
|MP2_TOTAL_ENERGY<br>|MP2 total energy<br>|
|MP2_NUCLEAR_GRADIENT|MP2 nuclear gradient|
|MP2_NUCLEAR_GRADIENT_NORM|MP2 norm of the nuclear gradient|
|MP2_NUCLEAR_GRADIENT_ATOM_NUMBERS|<br>MP2 atomic numbers of the atoms in the gradient<br>|
|MP2_DIPOLE_MAGNITUDE|MP2 Dipole moment (Debye)|
|MP2DIPOLEELECCONTRIB|MP2 Electronic contribution to dipole moment|
|___<br>MP2_DIPOLE_NUC_CONTRIB<br>MP2_DIPOLE_TOTAL|<br>MP2 Nuclear contribution to dipole moment<br>MP2 Total dipole moment|
|MP2POLARISOTROPIC|<br>MP2 Isotroic olarizabilit|
|__<br>MP2_POLAR_RAW|p py<br>MP2 Raw polarizability tensor|
|MP2_POLAR_DIAG_TENSOR<br>MP2_POLAR_ORIENTATION|MP2 Diagonalized polarizability tensor<br>MP2 orientation (eigenvectors)<br>|
|MP2_QUADRUPOLE_ISOTROPIC|MP2 Isotropic quadrupole moment|
|MP2QUADRUPOLEDIAGTENSOR|MP2 Diagonalized quadrupole tensor|
|___<br>MP2_QUADRUPOLE_ELEC_CONTRIB|<br>MP2 Electronic contribution to quadrupole moment|
|MP2_QUADRUPOLE_NUC_CONTRIB<br>2|MP2 Nuclear contribution to quadrupole moment<br>MP2 Ttl dl t|
|MP_QUADRUPOLE_TOTAL<br>MP2_D_TENSOR_EIGENVALUES|oa quarupoe momen<br>MP2 D tensor eigenvalues|

continues on next page 

Table 8.4 – continued from previous page 

|Keyword|Description|
|---|---|
|MP2DTENSORRAWEIGENVECTORS|MP2 raw D tensor eigenvectors|
|____<br>|<br>MP2 D l f h D|
|MP2_D_TENSOR_D|vaue o te  tensor<br>|
|MP2_D_TENSOR_E<br>MP2_D_TENSOR_MULTIPLICITY<br>|MP2 E value of the D tensor<br>MP2 multiplicity<br>|
|MP2_G_MATRIX_RAW|MP2 raw G tensor|
|MP2_G_MATRIX_ELEC<br>|MP2 electronic part of the G tensor<br>|
|MP2_G_MATRIX_TOT|MP2 total G tensor<br>|
|MP2_G_MATRIX_ISO|MP2 isotropic g value|
|MP2_G_MATRIX_ORIENTATION<br>=== MRCI ===|MP2 orientation (eigenvectors)|
|MRCI_DIPOLE_MAGNITUDE<br>MRCIDIPOLEELECCONTRIB|MRCI dipole moment magnitude<br>MRCI electronic contribution to the diole moment|
|___<br>MRCI_DIPOLE_NUC_CONTRIB<br>MRCIDIPOLETOTAL|p<br>MRCI nuclear contribution to the dipole moment<br>MRCI total dipole moment|
|__<br>MRCI_POLAR_ISOTROPIC|<br>MRCI isotropic polarizability|
|MRCI_POLAR_RAW|MRCI raw polarizability tensor|
|MRCI_POLAR_DIAG_TENSOR<br>MRCI_POLAR_ORIENTATION|<br>MRCI diagonalized polarizability tensor<br>MRCI orientation (eigenvectors)|
|MRCI_QUADRUPOLE_ISOTROPIC<br>|MRCI isotropic quadrupole moment<br>MRCI dilid dl|
|MRCI_QUADRUPOLE_DIAG_TENSOR|agonaze quarupoe tensor<br>|
|MRCI_QUADRUPOLE_ELEC_CONTRIB|MRCI electronic contribution to the quadrupole moment|
|MRCIQUADRUPOLENUCCONTRIB|MRCI nuclear contribution to the quadrupole moment|
|___<br>MRCI_QUADRUPOLE_TOTAL<br>MRCI_D_TENSOR_EIGENVALUES|<br>MRCI total quadrupole moment<br>MRCI D tensor eigenvalues|
|MRCI_D_TENSOR_RAW_EIGENVECTORS|<br>MRCI raw D tensor eigenvectors<br>|
|MRCI_D_TENSOR_D|MRCI D value of the D tensor|
|MRCIDTENSORE|MRCI E value of the D tensor|
|___<br>MRCI_D_TENSOR_MULTIPLICITY|MRCI multiplicity|
|MRCI_G_MATRIX_RAW|MRCI raw G tensor|
|MRCI_G_MATRIX_ELEC|MRCI electronic part of the G tensor<br>|
|MRCI_G_MATRIX_TOT|MRCI total G tensor|
|MRCI_G_MATRIX_ISO|MRCI isotropic g value|
|MRCI_G_MATRIX_ORIENTATION|<br>MRCI orientation (eigenvectors)|
|D_TENSOR_MRCI_2NDORDER_EIGENVALUES|MRCI D tensor (2nd order) D tensor eigenvalues|
|D_TENSOR_MRCI_2NDORDER_RAW_EIGENVECTORS<br>D_TENSOR_MRCI_2NDORDER_D|MRCI D tensor (2nd order) raw D tensor eigenvectors<br>MRCI D tensor (2nd order) D value of the D tensor|
|D_TENSOR_MRCI_2NDORDER_E|MRCI D tensor (2nd order) E value of the D tensor|
|D_TENSOR_MRCI_2NDORDER_MULTIPLICITY|<br>MRCI D tensor (2nd order) multiplicity<br>|
|D_TENSOR_MRCI_2NDORDER_ES_EIGENVALUES|MRCI D tensor (2nd order, excited states) D tensor eigenvalues|
|DTENSORMRCI2NDORDERESRAWEIGENVECTORS|MRCI D tensor (2nd order, excited states) raw D tensor eigenvectors|
|______<br>D_TENSOR_MRCI_2NDORDER_ES_D|<br>MRCI D tensor (2nd order, excited states) D value of the D tensor|
|D_TENSOR_MRCI_2NDORDER_ES_E|MRCI D tensor (2nd order, excited states) E value of the D tensor|
|D_TENSOR_MRCI_2NDORDER_ES_MULTIPLICITY<br>|MRCI D tensor (2nd order, excited states) multiplicity|
|=== Nuclear Gradient ===<br>NUCLEARGRADIENT|nuclear gradient|
|_<br>NUCLEAR_GRADIENT_NORM|<br>Nuclear gradient norm of the nuclear gradient<br>|
|NUCLEAR_GRADIENT_ATOM_NUMBERS<br>=== Population Analysis ===<br>|Nuclear gradient atomic numbers of the atoms in the gradient<br>|
|CHELPG_POP_NATOMS|CHELPG population number of atoms|
|CHELPGPOPATNOS|CHELPG population atomic numbers|
|__<br>CHELPG_POP_ATOMIC_CHARGES|<br>CHELPG population atomic charges<br>|
|HIRSHFELD_POP_NATOMS|Hirshfeld population number of atoms|
|HIRSHFELDPOPATNOS|Hirshfeld population atomic numbers|
|__<br>HIRSHFELD_POP_DENSA|<br>Hirshfeld population alpha electron populations|
|HIRSHFELD_POP_DENSB<br>HIRSHFELDPOPATOMICCHARGES|Hirshfeld population beta electron populations<br>Hirshfeld oulation atomic chares|
|___|pp  g<br>|
|HIRSHFELD_POP_SPIN<br>LOEWDINPOPNATOMS|Hirshfeld population atomic spin populations<br>Loewdin population number of atoms|
|__<br>LOEWDIN_POP_ATNOS<br>LOEWDIN_POP_ATOMIC_CHARGES|<br>Loewdin population atomic numbers<br>Loewdin population atomic charges|
|MAYERPOPNATOMS|<br>Maer oulation number of atoms|
|__<br>MAYER_POP_NBONDORDERSPRINT|y pp<br>Mayer population number of printed bond orders|
|MAYERPOPBONDTHRESH|Mayer population bond order printing threshold|
|___<br>MAYER_POP_COMPONENTS|<br>Mayer population components of the Mayer population analysis<br>|
|MAYER_POP_BOND_ORDERS|Mayer population bond orders|
|MAYERPOPATNOS|Mayer population atomic numbers|
|__<br>MAYER_POP_NA|<br>Mayer population effective nuclear charges|
|MAYER_POP_ZA<br>MAYERPOPA|Mayer population atomic numbers<br>Mr ltin Mr ln|
|__Q<br>MAYER_POP_VA|aye popuao aye vaeces<br>Mayerpopulation Mayer valence indices|

continues on next page 

Table 8.4 – continued from previous page 

|Keyword|Description|
|---|---|
|MAYER_POP_FA<br>|Mayer population Mayer free valences<br>MBIS li b f|
|MBIS_POP_NATOMS|popuaton numer o atoms<br>|
|MBIS_POP_ATNOS<br>MBIS_POP_THRESH<br>|MBIS population atomic numbers<br>MBIS population integration threshold<br>|
|MBIS_POP_NITER|MBIS population number of iterations|
|MBIS_POP_LARGEPRINT<br>|MBIS population large print flag<br>MBIS li lh l li|
|MBIS_POP_DENSA<br>MBIS_POP_DENSB|popuaton apa eectron popuatons<br>MBIS population beta electron populations|
|MBIS_POP_ATOMIC_CHARGES<br>MBIS_POP_SPIN|MBIS population atomic charges<br>MBIS population atomic spin populations|
|MBIS_POP_NPOPVAL<br>MBISPOPSIGMAVAL|MBIS population number of population values<br>MBIS lti i l|
|__<br>MBIS_POP_ATOMICDIPOLE|popuaon sgma vaues<br>MBIS population atomic dipoles|
|MBIS_POP_ATOMICQUADRUPOLE|MBIS population atomic quadrupole moments|
|MBIS_POP_ATOMICOCTUPOLE|<br>MBIS population atomic octupole moments<br>|
|MBIS_POP_THIRDRADIALMOMENT|MBIS population third radial moments|
|MULLIKEN_POP_NATOMS|<br>Mulliken population number of atoms<br>|
|MULLIKEN_POP_ATNOS|Mulliken population atomic numbers|
|MULLIKEN_POP_ATOMIC_CHARGES<br>=== RASCI ===|Mulliken population atomic charges<br>|
|RASCI_NUCLEAR_GRADIENT|RASCI nuclear gradient|
|RASCI_NUCLEAR_GRADIENT_NORM<br>|RASCI norm of the nuclear gradient<br>|
|RASCI_NUCLEAR_GRADIENT_ATOM_NUMBERS<br>RASCI_DIPOLE_MAGNITUDE|RASCI atomic numbers of the atoms in the gradient<br>RASCI dipole moment magnitude|
|RASCIDIPOLEELECCONTRIB|<br>RASCI electronic contribution to the diole moment|
|___<br>RASCI_DIPOLE_NUC_CONTRIB|p<br>RASCI nuclear contribution to the dipole moment|
|RASCIDIPOLETOTAL|RASCI total dipole moment|
|__<br>RASCI_POLAR_ISOTROPIC|<br>RASCI isotropic polarizability|
|RASCI_POLAR_RAW|RASCI raw polarizability tensor|
|RASCI_POLAR_DIAG_TENSOR|RASCI diagonalized polarizability tensor<br>|
|RASCI_POLAR_ORIENTATION|RASCI orientation (eigenvectors)|
|RASCI_QUADRUPOLE_MOMENT_ISOTROPIC|RASCI isotropic quadrupole moment|
|RASCI_QUADRUPOLE_MOMENT_DIAG_TENSOR|<br>RASCI diagonalized quadrupole tensor|
|RASCI_QUADRUPOLE_MOMENT_ELEC_CONTRIB|RASCI electronic contribution to the quadrupole moment|
|RASCI_QUADRUPOLE_MOMENT_NUC_CONTRIB<br>RASCI_QUADRUPOLE_MOMENT_TOTAL|RASCI nuclear contribution to the quadrupole moment<br>RASCI total quadrupole moment|
|RASCI_D_TENSOR_EIGENVALUES|RASCI D tensor eigenvalues|
|RASCI_D_TENSOR_RAW_EIGENVECTORS|<br>RASCI raw D tensor eigenvectors<br>|
|RASCI_D_TENSOR_D|RASCI D value of the D tensor|
|RASCIDTENSORE|RASCI E value of the D tensor|
|___<br>RASCI_D_TENSOR_MULTIPLICITY|<br>RASCI multiplicity|
|RASCI_G_MATRIX_RAW|RASCI raw G tensor|
|RASCI_G_MATRIX_ELEC|RASCI electronic part of the G tensor<br>|
|RASCI_G_MATRIX_TOT|RASCI total G tensor|
|RASCIGMATRIXISO|RASCI isotropic g value|
|___<br>RASCI_G_MATRIX_ORIENTATION<br>=== ROCIS ===|<br>RASCI orientation (eigenvectors)|
|ROCIS_MULTIPLICITIES|ROCIS multiplicities<br>|
|ROCIS_ENERGIES|ROCIS energies|
|ROCIS_REF_ENERGY|ROCIS reference energy|
|ROCIS_CORR_ENERGY<br>ROCIS_TOTAL_ENERGY|<br>ROCIS correlation energy<br>ROCIS total energy|
|ROCISDIPOLEMAGNITUDE|ROCIS dipole moment magnitude|
|__<br>ROCIS_DIPOLE_ELEC_CONTRIB|<br>ROCIS electronic contribution to the dipole moment|
|ROCIS_DIPOLE_NUC_CONTRIB|ROCIS nuclear contribution to the dipole moment|
|ROCIS_DIPOLE_TOTAL|<br>ROCIS total dipole moment<br>|
|ROCIS_POLAR_ISOTROPIC|ROCIS isotropic polarizability|
|ROCISPOLARRAW|ROCIS raw polarizability tensor|
|__<br>ROCIS_POLAR_DIAG_TENSOR<br>ROCIS_POLAR_ORIENTATION|<br>ROCIS diagonalized polarizability tensor<br>ROCIS orientation (eigenvectors)|
|ROCIS_QUADRUPOLE_ISOTROPIC<br>|<br>ROCIS isotropic quadrupole moment<br>|
|ROCIS_QUADRUPOLE_DIAG_TENSOR|ROCIS diagonalized quadrupole tensor|
|ROCIS_QUADRUPOLE_ELEC_CONTRIB<br>ROCIS_QUADRUPOLE_NUC_CONTRIB|ROCIS electronic contribution to the quadrupole moment<br>ROCIS nuclear contribution to the quadrupole moment<br>|
|ROCIS_QUADRUPOLE_TOTAL|ROCIS total quadrupole moment|
|ROCISDTENSOREIGENVALUES|ROCIS D tensor eigenvalues|
|___<br>ROCIS_D_TENSOR_RAW_EIGENVECTORS|<br>ROCIS raw D tensor eigenvectors|
|ROCIS_D_TENSOR_D<br>ROCISDTENSORE|ROCIS D value of the D tensor<br>ROCIS E l f th D t|
|___<br>ROCIS_D_TENSOR_MULTIPLICITY|vaue o e  ensor<br>ROCIS multiplicity|

continues on next page 

Table 8.4 – continued from previous page 

|Keyword|Description|
|---|---|
|ROCIS_G_MATRIX_RAW<br>ROCIS_G_MATRIX_ELEC|ROCIS raw G tensor<br>ROCIS electronic part of the G tensor<br>|
|ROCIS_G_MATRIX_TOT<br>ROCIS_G_MATRIX_ISO<br>|ROCIS total G tensor<br>ROCIS isotropic g value<br>|
|ROCIS_G_MATRIX_ORIENTATION|ROCIS orientation (eigenvectors)|
|=== RPA ===||
|RPA_DIPOLE_MAGNITUDE|RPA dipole moment magnitude<br>|
|RPA_DIPOLE_ELEC_CONTRIB|RPA electronic contribution to the dipole moment|
|RPA_DIPOLE_NUC_CONTRIB<br>RPA_DIPOLE_TOTAL|RPA nuclear contribution to the dipole moment<br>RPA total dipole moment|
|RPA_POLAR_ISOTROPIC|RPA isotropic polarizability|
|RPA_POLAR_RAW<br>|<br>RPA raw polarizability tensor<br>|
|RPA_POLAR_DIAG_TENSOR<br>RPAPOLARORIENTATION|RPA diagonalized polarizability tensor<br>RPA orientation (eigenvectors)|
|__<br>RPA_QUADRUPOLE_ISOTROPIC|<br>RPA isotropic quadrupole moment|
|RPA_QUADRUPOLE_DIAG_TENSOR|RPA diagonalized quadrupole tensor|
|RPA_QUADRUPOLE_ELEC_CONTRIB|<br>RPA electronic contribution to the quadrupole moment<br>|
|RPA_QUADRUPOLE_NUC_CONTRIB|RPA nuclear contribution to the quadrupole moment|
|RPA_QUADRUPOLE_TOTAL|RPA total quadrupole moment|
|RPA_D_TENSOR_EIGENVALUES|<br>RPA D tensor eigenvalues<br>|
|RPA_D_TENSOR_RAW_EIGENVECTORS<br>RPADTENSORD|RPA raw D tensor eigenvectors<br>RPA D value of the D tensor|
|___<br>RPA_D_TENSOR_E|<br>RPA E value of the D tensor|
|RPA_D_TENSOR_MULTIPLICITY|RPA multiplicity|
|RPA_G_MATRIX_RAW|<br>RPA raw G tensor<br>|
|RPA_G_MATRIX_ELEC|RPA electronic part of the G tensor|
|RPA_G_MATRIX_TOT<br>|RPA total G tensor<br>|
|RPA_G_MATRIX_ISO|RPA isotropic g value|
|RPA_G_MATRIX_ORIENTATION<br>=== SCF ===|RPA orientation (eigenvectors)|
|<br>SCF_ENERGY|SCF Energy|
|SCF_NUCLEAR_GRADIENT|SCF nuclear gradient|
|SCF_NUCLEAR_GRADIENT_NORM|<br>SCF norm of the nuclear gradient|
|SCF_NUCLEAR_GRADIENT_ATOM_NUMBERS|SCF atomic numbers of the atoms in the gradient|
|SCF_DIPOLE_MAGNITUDE<br>SCF_DIPOLE_ELEC_CONTRIB|SCF Dipole moment (Debye)<br>SCF Electronic contribution to dipole moment|
|SCF_DIPOLE_NUC_CONTRIB|SCF Nuclear contribution to dipole moment|
|SCF_DIPOLE_TOTAL|<br>SCF Total dipole moment<br>|
|SCF_POLAR_ISOTROPIC|SCF Isotropic polarizability|
|SCFPOLARRAW|SCF Raw polarizability tensor|
|__<br>SCF_POLAR_DIAG_TENSOR|<br>SCF Diagonalized polarizability tensor|
|SCF_POLAR_ORIENTATION|SCF polarizability orientation (eigenvectors)|
|SCF_QUADRUPOLE_ISOTROPIC|SCF Isotropic quadrupole moment<br>|
|SCF_QUADRUPOLE_DIAG_TENSOR|SCF Diagonalized quadrupole tensor|
|SCFQUADRUPOLEELECCONTRIB|SCF Electronic contribution to quadrupole moment|
|___<br>SCF_QUADRUPOLE_NUC_CONTRIB|<br>SCF Nuclear contribution to quadrupole moment|
|SCF_QUADRUPOLE_TOTAL|SCF Total quadrupole moment|
|SCF_D_TENSOR_EIGENVALUES<br>|SCF D tensor eigenvalues<br>|
|SCF_D_TENSOR_RAW_EIGENVECTORS<br>SCF_D_TENSOR_D|SCF raw D tensor eigenvectors<br>SCF D value of the D tensor|
|SCF_D_TENSOR_E|SCF E value of the D tensor<br>|
|SCF_D_TENSOR_MULTIPLICITY|SCF multiplicity|
|SCFGTENSORRAW|SCF Raw G Tensor|
|___<br>SCF_G_TENSOR_ELEC|<br>SCF Electronic part of G Tensor|
|SCF_G_TENSOR_TOT<br>SCFGTENSORISO|SCF Total G Tensor<br>SCF Isotroic  value|
|___<br>SCF_G_TENSOR_ORIENTATION|p g<br>SCF G Tensor orientation (eigenvectors)|
|SCFMAGNETIZABILITYRAW|SCF magnetizability tensor (raw)|
|__<br>SCF_MAGNETIZABILITY_TOT<br>SCF_MAGNETIZABILITY_ISO|<br>SCF total magnetizability<br>SCF isotropic magnetizability|
|SCF_MAGNETIZABILITY_ORIENTATION<br>|<br>SCF orientation (eigenvectors)|
|=== SOC Correction ===<br>SOC_NUCLEAR_ENERGY<br>2|Nuclear energy<br>Tt ttl|
|SOC_C_ENERGY<br>SOC_NON_SOC_ENERGY|wo-componen oa energy<br>Total energy without SOC|
|SOC_ENERGY_CORRECTION<br>|SOC energy correction|
|=== Spectroscopy ===<br>ABSORPTION_SPECTRUM_TEMPERATURE<br>ABSORPTIONSPECTRUMEXCITATIONENERGIES|Absorption spectrum temperature<br>Abti t itti i|
|___<br>ABSORPTION_SPECTRUM_MULTIPLICITIES|sorpon specrum excaon energes<br>Absorption spectrum multiplicities|

continues on next page 

Table 8.4 – continued from previous page 

|Keyword|Description|
|---|---|
|ABSORPTION_SPECTRUM_METHOD|Absorption spectrum method<br>l|
|ABSORPTION_SPECTRUM_REL_CORRECTION|Absorption spectrum relativistic correction flag|
|ABSORPTION_SPECTRUM_DENS_TYPE|Absorption spectrum density type<br>|
|ABSORPTION_SPECTRUM_DENS_LEVEL|Absorption spectrum density level<br>|
|ABSORPTION_SPECTRUM_NTRANS|Absorption spectrum number of transitions<br>|
|ABSORPTION_SPECTRUM_STATES|Absorption spectrum states<br>|
|ABSORPTION_SPECTRUM_DO_HIGHER_MOMENTS|Absorption spectrum whether higher moments were computed|
|ABSORPTION_SPECTRUM_REPRESENTATION|Absorption spectrum representation (length/velocity)<br>|
|ECD_SPECTRUM_TEMPERATURE|ECD spectrum temperature|
|ECD_SPECTRUM_EXCITATION_ENERGIES|ECD spectrum excitation energies|
|ECD_SPECTRUM_MULTIPLICITIES|ECD spectrum multiplicities|
|ECD_SPECTRUM_METHOD|ECD spectrum method|
|ECD_SPECTRUM_REL_CORRECTION|ECD spectrum relativistic correction flag|
|ECD_SPECTRUM_DENS_TYPE|ECD spectrum density type|
|ECD_SPECTRUM_DENS_LEVEL|ECD spectrum density level|
|ECD_SPECTRUM_NTRANS|ECD spectrum number of transitions|
|ECD_SPECTRUM_STATES|ECD spectrum states|
|ECD_SPECTRUM_DO_HIGHER_MOMENTS|ECD spectrum whether higher moments were computed|
|ECD_SPECTRUM_REPRESENTATION|ECD spectrum representation (length/velocity)|
|=== Thermochemistry ===||
|THERMO_TEMPERATURE|Temperature (°K)|
|THERMO_PRESSURE|Pressure (atm)|
|THERMO_TOTAL_MASS|Total molecular mass (AMU)|
|THERMO_SPIN_DEGENERACY|Electronic degeneracy|
|THERMO_ELEC_ENERGY|Electronic energy (Eh)<br>|
|THERMO_TRANS_ENERGY|Translational energy (Eh)|
|THERMO_ROT_ENERGY|Rotational energy (Eh)<br>|
|THERMO_VIB_ENERGY|Vibrational energy (Eh)<br>|
|THERMO_NUM_OF_FREQS|Number of vibrational frequencies<br>|
|THERMO_FREQS|Vibrational frequencies<br>|
|THERMO_ZPE|Zero-point energy (Eh)|
|THERMO_INNER_ENERGY_U|Inner energy U (Eh)|
|THERMO_ENTHALPY_H|Enthalpy H (Eh)|
|THERMO_ELEC_ENTROPY|(Electronic entropy) × T (Eh)|
|THERMO_ROT_ENTROPY|(Rotational entropy) × T (Eh)|
|THERMO_VIB_ENTROPY|(Vibrational entropy) × T (Eh)|
|THERMO_TRANS_ENTROPY|(Translational entropy) × T (Eh)|
|THERMO_ENTROPY_S|Total entropy × T (Eh)|
|THERMO_FREE_ENERGY_G<br>|Free energy G (Eh)|
|=== van der Waals Correction ===||
|VDW_CORRECTION|van der Waals correction|
|=== Orbitals ===||
|NATURAL_ORBS_NEL|Natural orbitals: number of electrons|
|NATURAL_ORBS_NUMBER|Number of natural orbitals|
|NATURAL_ORBS_OCCS<br>|Vector with the natural orbital (UNO) occupation numbers|
|=== VPT2 ===||
|VPT2_ZPE_ANHARMONIC_CORR|VPT2 anharmonic correction to the zero-point energy|


