# **3.2 Hartree-Fock Theory** 

The Hartree-Fock (HF) method [229, 230, 231] is a basic _ab initio_ quantum mechanical method that is used to approximate many-body electronic wavefunctions within mean-field theory. Many post-Hartree-Fock methods like Coupled-Cluster typically make use of HF reference wavefunctions. 

## **3.2.1 Basic Usage** 

A basic Hartree-Fock calculation can be invoked via the simple input keyword !HF: 

!HF 

or via the %method block: 

%method Method HF # equivalent to Method HFGTO end 

By default, ORCA will make use of the def2-SVP _basis set_ if not specified otherwise. Hartree-Fock calculations can be accelerated drastically by using different _RI approximations_ . 

### � **See also** 

ORCA provides several choices of wavefunction types like restricted (RHF), unrestricted (UHF), or restricted open-shell HF (ROHF). These options are documented in Section 3.1. HF is also an integral part of _hybrid_ and _double-hybrid_ DFT. 

### 💡 **Tip** 

Grimme and co-workers developed a low-cost method based on HF called _HF-3c_ that can be employed for very large systems. Some HF-based _semiempirical methods_ like AM1 or PM3 are also available. 

## **3.2.2 Keywords** 

Table 3.3: Simple input keywords for Hartree-Fock calculations. 

|Keyword|Description|
|---|---|
|HF|Activates Hartree-Fock theory|

Table 3.4: %method block input keywords relevant for Hartree-Fock calculations. 

|Keyword|Option|Description|
|---|---|---|
|Method|HF|Activates Hartree-Fock theory|
||HFGTO|Equivalent toMethod HF|


