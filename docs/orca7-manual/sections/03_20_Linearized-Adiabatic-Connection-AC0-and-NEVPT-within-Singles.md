# **3.20 Linearized Adiabatic Connection (AC0) and NEVPT within Singles (NEVPTS)** 

The Linearized Adiabatic Connection (AC0) method developed by Pernal,[559, 560] and the N-Electron Valence Perturbation Theory within Singles (NEVPTS) developed by Guo,[561] are two multireference perturbation theories (MRPT) available in ORCA for computing dynamic correlation on top of a CASSCF or CASCI reference. 

In conventional second-order MRPT, e.g. NEVPT2 and CASPT2, the wave functions incorporate double excitations. However, in both AC0 and NEVPTS, the wave function can be considered as constructed using single excitations from CAS-RPA or CAS-CIS. It is demonstrated that the equations governing the _Sijab_ , _Siab_ , and _Sija_ subspaces in AC0 and NEVPTS are identical to those in FIC-NEVPT2.[562] 

In conventional NEVPT2 and CASPT2 calculations, the construction of fourth-order reduced density matrices (RDMs) is required. In contrast, AC0 or NEVPTS necessitate only second-order or third-order RDMs, respectively. Consequently, the computational costs of these methods follow the order: FIC-NEVPT2 > NEVPTS > AC0. Correspondingly, the accuracy of these methods is generally expected to follow the same trend: FIC-NEVPT2 > NEVPTS > AC0.[561] 

The methods are requested in the %casscf block as follows: 

%casscf ... # mandatory PTMethod AC0 # AC0 NEVPTS # NEVPTS # optional TrafoStep RI # optional RI approximation for CASSCF and AC0/NEVPTS end 

## **3.20.1 Keywords** 

Table 3.64: %casscf keywords relevant to AC0 and NEVPTS calculations. 

|Keyword|Option|Description|
|---|---|---|
|PTMethod|AC0|Use the Linearized Adiabatic Connection method|
||NEVPTS|Use N-Electron Valence Perturbation Theory within Singles|
|TrafoStep|RI|Use the RI approximation for CASSCF and AC0/NEVPTS|


