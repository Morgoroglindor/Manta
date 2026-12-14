# **3.3 Density Functional Theory (DFT)** 

Due to its good cost-accuracy ratio, Kohn-Sham density functional theory (DFT) has become the workhorse of quantum chemistry. Over the last few decades, a whole zoo of density functionals has been developed that differ in terms of their construction and design philosophy. The so-called Jacob’s Ladder picture (Fig. 3.1) coined by Perdew [232] categorizes density functionals according to their basic physical ingredients into rungs . With higher rungs. the cost of the given functionals increased but also higher accuracy is conceptually expected. However, the accuracy of density functionals strongly varies and careful study of benchmark studies is generally recommended. 

Fig. 3.1: Jacob’s ladder picture of density functionals. 

ORCA features various density functionals of each rung either implemented natively or via the _LibXC Functional Library_ . These functionals can be combined with various _basis sets_ and _relativistic approaches_ . Further, ORCA features a useful toolkit of _resolution-of-identity (RI)_ methods to speed-up DFT calculations. 

For dispersion corrections that can be used with DFT and the respective available functional-specific parameters refer to the _Dispersion Corrections section_ . 

Also note that some functionals like the SCAN and Minnesota families may require enhanced _numerical integration grid settings_ . 

## **3.3.1 Basic Usage** 

All implemented DFT methods can be invoked via their respective keywords, e.g. !PBE using the simple input line: 

! PBE 

### ⚠ **Warning** 

If only a functional is defined, various default settings will be used including a small def2-SVP basis set, an appropriate _RI_ treatment and default _numerical integration grids_ ! To achieve higher accuracy, specifically the _basis set_ should be adjusted! 

Many functionals can also be invoked via the %method block even though double-hybrid functionals being not available due to technical reasons: 

|%method|
|---|
|Method DFT<br># equivalent to method DFGTO|

Functional PBE end 

ORCA further provides some more utility to construct and modify functionals via the %method block. These expert options are described in the respective sections of each functional rung. Various other functionals can also be invoked via the _LibXC Functional Library_ . 

### ⚠ **Warning** 

_RI_ / _RIJCOSX_ are only activated by default if a DFT functional is chosen in the simple input! If the %method block is used instead, these approximations should be specified explicitly via !RI or !RIJCOSX. 

## **3.3.2 Local Functionals** 

Local exchange-correlation functionals are the most basic examples of functionals constructed according to equation (3.1): 

<!-- Start of picture text -->
E XC =  E LSD X +  E LSD C (3.1)<br><!-- End of picture text -->

They typically the original Slater exchange functional with different local correlations functionals like VWN-V[233] or PW-LDA[171]. All available local functional that are available in ORCA can be found in Table 3.5. 

Table 3.5: List of available local functionals. 

|Functional|Keywords|Description|
|---|---|---|
|HFS|HFS|Hartree–Fock–Slater exchange only functional|
|LDA or LSD|LDA,LSD|Local density approximation (defaults to VWN5)|
|VWN-V [233]|VWN,VWN5|Vosko-Wilk-Nusair local density approx. parameter set “V”|
|VWN-III [233]|VWN3|Vosko-Wilk-Nusair local density approx. parameter set “III”|
|PW-LDA [171]|PWLDA|Perdew-Wang parameterization of LDA|
|PZ81 [171]|PZ81|Perdew-Zunger ‘81 LDA correlation functional with (Hartree–Fock–)Slater ex-<br>change|

## **3.3.3 Gradient Corrected Functionals: (meta-)GGAs** 

The next rung corresponds to gradient corrected functional of the generalized gradient approximation (GGA) and the meta-generalized gradient approximation (meta-GGA) types. A simplified exchange-correlation energy expression for these types of functionals is given in (3.2). (meta-)GGAs are specifically useful for _geometry optimizations_ and screening purposes due to their comparably small computational cost. 

<!-- Start of picture text -->
E XC =  E LSD X +  E GGA X +  E LSD C +  E GGA C (3.2)<br><!-- End of picture text -->

Table 3.6: List of available (meta-)GGA functionals. 

|Functional|Keyword|Description|
|---|---|---|
|**GGAs**|||
|BP86 [234,235]|BP86|Becke ‘88 exchange and Perdew ‘86 correlation|
|BLYP [236]|BLYP|Becke ‘88 exchange and Lee-Yang-Parr correlation|
|OLYP [237]|OLYP|Handy’s “optimal” exchange and Lee-Yang-Parr correlation|
|GLYP [238]|GLYP|Gill’s ‘96 exchange and Lee-Yang-Parr correlation|
|XLYP [239]|XLYP|The Xu and Goddard exchange and Lee-Yang-Parr correlation|
|PW91 [240]|PW91|Perdew-Wang ‘91 GGA functional|
|mPWPW [241]|MPWPW|Modified PW exchange and PW correlation|
|mPWLYP [241]|MPWLYP|<br>Modified PW exchange and LYP correlation|
|PBE [242]|PBE|Perdew-Burke-ErzerhoffGGA functional|
|RPBE [243]|RPBE|“Modified” PBE|
|revPBE [244]|REVPBE|“Revised” PBE|
|RPW86PBE [245]|RPW86PBE|PBE correlation with refitted Perdew ‘86 exchange|
|PWP [240]|PWP|Perdew-Wang ‘91 exchange and Perdew ‘86 correlation|
|**composite**|||
|B97-3c [246]|B97-3C|Composite DFT method by Grimme et al.|
|**meta-GGAs**|||
|B97M-V [247]|B97M-V|Head-Gordon’s DF B97M-V with VV10 non-local correlation|
|B97M-D3(BJ) [248]|B97M-D3BJ|Modified version of B97M-V with D3BJ correction by Najibi and Goerigk|
|B97M-D4 [249]|B97M-D4|i <br>Modified version of B97M-V with DFT-D4 correction by Najibi and Goerigk|
|SCAN [250]|SCANFUNC|<br>Perdew’s SCAN functional|
|rSCAN [251]|RSCAN|Regularized SCAN functional|
|r²SCAN [252]|R2SCAN|Regularized and restored SCAN functional by Furness, Sun et al.|
|Skala [253]|SKALA|<br>The Skala deep-learning meta-GGA functional|
|M06-L [254]|M06L|<br>The Minnesota M06-L meta-GGA functional|
|TPSS [255]|TPSS|The TPSS meta-GGA functional|
|revTPSS [256,257]|REVTPSS|Revised TPSS meta-GGA functional|
|**composite**|||
|r²SCAN-3c [258]|R2SCAN-3C|Composite DFT method byGrimme et al.|

### **Customization of Basic Functionals** 

Basic exchange-correlation functionals can also be constructed from their components via the %method block using the Exchange, Correlation, and LDAOpt keywords. These control the exchange and correlation parts of the functional as well as the local part of the correlation functional, respectively. For example BP86 (!BP86) is constructed from Becke’s ‘88 exchange via X_BECKE and Perdew’s ‘86 correlation functional via C_P86. 

%method Method DFT Exchange X_BECKE Correlation C_P86 LDAOpt C_PWLDA end 

For a full list of available components see Table 3.7. 

### ⚠ **Warning** 

Before ORCA 7.0, C_P86 employed Perdew and Wang’s LDA reparameterization[171] PWLDA for the local part of the GGA correlation functional (LDAOpt C_PWLDA). Since ORCA 7.0, the PZ81 local correlation functional[259] is available and used by default for P86, which is in agreement with the original article of Perdew.[235] This also affects all other functionals, e.g. hybrid and double hybrids, that make use of the P86 correlation functional. The old ORCA default can be restore by changing the LDA part of P86 in the input (LDAOpt C_PWLDA). 

The correct choice of the local part of the correlation functional is crucial to ensure reproducibility of the results. In ORCA, almost all functionals choose PWLDA[171] as the underlying LDA functional as it represents a slightly better fit to the uniform electron gas than VWN. For VWN (Vosko, Wilk, and Nusair[233]), several parameterizations exist. In their classic paper give two sets of parameters – one in the main body (parametrization of RPA results; known as VWN-III) and one in their table 5 of correlation energies (parametrization of the Ceperley/Alder Monte Carlo results; known as VWN-V). The results from PW-LDA are very similar to those of VWN-V, whereas VWN-III yields quite different values. Over the years, the usage of different parameterizations for the same functional name throughout different quantum chemistry programs caused some confusion and deviating results. A prominent example is the 

different implementation of the B3LYP _hybrid functional_ within ORCA and Gaussian. While ORCA uses VNW-V consistent with the TURBOMOLE program[260, 261, 262], the Gaussian program[263] employs VWN-III. Using the LDAOpt keyword, both variants can be constructed: 

_# consistent with TURBOMOLE_ %method Method DFT Functional B3LYP LDAOpt C_VWN5 end 

_# consistent with Gaussian_ %method Method DFT Functional B3LYP LDAOpt C_VWN3 end 

For convenience both functionals can be invoked separately via the simple input keywords !B3LYP for the ORCA/TURBOMOLE variant and !B3LYP/G for the Gaussian variant. 

### ℹ **Note** 

A special situation arises if LYP is the correlation functional [264] since LYP is _not_ a correction to the correlation, but rather includes the full correlation. It is therefore used in the B3LYP functional as: 

<!-- Start of picture text -->
E B3LYP C =  E LSD C +  c � E LYP C − E LSD C � (3.3)<br><!-- End of picture text -->

Some functionals further incorporate empirical parameters that can be changed to improve agreement with experiment. Currently, there are a few parameters that can be changed (other than the parameters used in the _hybrid functionals_ , which are described later). 

The first of these parameters is _α_ of Slater’s X _α_ method. Theoretically, it has a value of 2/3 and this is used in the HFS and LSD functionals. However, the exchange contribution is underestimated by about 10% by this approximation (quite significant!) and a value around 0.70-0.75 is recommended for molecules. 

The second parameter is the _β_ for Becke’s gradient-corrected exchange functional. Becke determined the value 0.0042 by fitting the exchange energies for rare gas atoms. There is some evidence that with smaller basis sets, a slightly smaller value such as 0.0039 gives improved results for molecules. 

The next parameter is the value _κ_ , which occurs in the PBE exchange functional. It has been given the value 0.804 by Perdew et al. in order to satisfy the Lieb-Oxford bound. Since then, other workers have argued that a larger value for this parameter (around 1.2) gives better energetics, which is explored in the revPBE functional. Note, however, that while revPBE gives slightly better energetics, it also gives slightly poorer geometries. 

The last two parameters are also related to PBE. Within the PBE correlation functional, there is _βC_ (not to be confused with the _β_ exchange parameter in Becke’s exchange functional), whose original value is _βC_ = 0 _._ 066725. Modified variants exist with different _βC_ values, e.g., the PBEsol functional and the _PBEh-3c composite method_ . Furthermore, the _µ_ parameter in the PBE exchange functional may be modified. In the original formulation, it is related to _βC_ via _µ_ = _βC_<sup>_<u>π</u>_</sup> 3<sup>2, but has been modified in later variants as well.</sup> 

Table 3.7: %method block input keywords to modify basic exchange-correlation functionals. 

|Keyword|Options|Description||
|---|---|---|---|
|_— Exchange Functionals —_||||
|Exchange|X_NOX|No exchange||
||X_SLATER|Slater’s local exchange||
||X_BECKE|Becke’s ‘88 exchange||
||X_B88|Alias forX_BECKE||
||X_PW91|Perdew-Wang (PW) ‘91 gradient exchange||
||X_PW|Alias forX_PW91||
||X_PBE|Perdew-Burke-Ernzerhof (PBE) exchange||
||||continues on next page|

Table 3.7 – continued from previous page 

|Keyword|Options|Description|
|---|---|---|
||X_RPBE<br>|Revised PBE exchange<br>ill ‘6 di h|
||X_G96|G 9 graent excange<br>|
||X_LB94|van Leeuwen-Baerends LB94 exchange potential|
||X_OPTX<br>|Handy-Cohen optimized exchange<br>|
||X_OPTX3|OPTX3 exchange|
||XX|Xu-Goddard exchange|
||_<br>X_M06L|<br>Exchange component of the M06-L meta-GGA<br>|
||X_M06|Exchange component of the M06 hybrid meta-GGA|
||X_M062X<br>|Exchange component of the M06-2X hybrid meta-GGA<br>|
||X_TPSS<br>X_REVTPSS|TPSS meta-GGA exchange<br>Revised TPSS meta-GGA exchange|
||X_MPW|<br>Adamo-Barone modification of PW exchange<br>|
||X_RPW86|Revised PW86 exchange|
||X_PW86<br>X_PW6|Perdew-Wang ‘86 exchange<br>PW6 exchange|
||X_B97BECKE|Becke’s original exchange for the B97 hybrid|
||X_B97D<br>X_WB97|Grimme’s modified exchange for the B97-D GGA<br>Exchange component of the_ω_B97 functional|
||X_WB97X|Exchange component of the_ω_B97X functional|
||X_WB97XD3|Exchange component of the_ω_B97X-D3 functional<br>|
||X_WB97X2TQZ|Exchange component of the_ω_B97X-2(TQZ) functional|
||XB973C|Exchange component of the B97-3c method|
||_<br>X_SCAN|<br>Exchange component of the SCAN meta-GGA|
||X_RSCAN|Exchange component of the rSCAN meta-GGA|
||X_R2SCAN|<br>Exchange component of the r²SCAN meta-GGA<br>|
||X_WR2SCAN|Range-separated r²SCAN exchange|
||XWB88|Short-range Becke ‘88 exchange for range-separated functionals|
||_<br>X_LRCPBE|<br>Long-range corrected PBE exchange|
||X_SRLDA|Short-range LDA exchange|
||X_SRPBE|<br>Short-range PBE exchange<br>|
||X_CTLDA|CT-LDA exchange|
|_— Correlation Functiona_|X_CTPBE<br>_ls —_|CT-PBE exchange|
|Correlation|C_NOC|Sets the local part of any correlation functional to no correlation|
||C_PWLDA<br>C_VWN5|Sets the local part of any correlation functional to PWLDA<br>Sets the local part of any correlation functional to VWN5|
||C_VWNA|VWN correlation corresponding toC_VWN5|
||C_VWN3|<br>Sets the local part of any correlation functional to VWN3<br>|
||C_VWNB|VWN correlation corresponding toC_VWN3|
||CPZ81|Perdew-Zunger correlation corresponding toPZ81|
||_<br>C_P86|<br>Perdew ‘86 correlation|
||C_PW91|Perdew-Wang ‘91 correlation|
||C_P|Alias forC_P86<br>|
||C_LYP|Lee-Yang-Parr correlation|
||C_PBE<br>|PBE correlation<br>|
||C_OP<br>C_M06L|OP correlation<br>Correlation component of the M06-L meta-GGA|
||C_M06<br>|<br>Correlation component of the M06 hybrid meta-GGA<br>|
||C_M062X<br>CTPSS|Correlation component of the M06-2X hybrid meta-GGA<br>TPSS meta-GGA correlation|
||_<br>C_REVTPSS|Revised TPSS meta-GGA correlation<br>|
||C_B95|Becke ‘95 correlation|
||CB97BECKE|Becke’s original correlation for the B97 hybrid|
||_<br>C_B97D|<br>Grimme’s modified correlation for the B97-D GGA|
||C_WB97<br>CWB97X|Correlation component of the_ω_B97 functional<br>Clti t f th B97X ftil|
||_<br>C_WB97XD3|orreaon componen o e_ω_uncona<br>Correlation component of the_ω_B97X-D3 functional|
||C_WB97X2TQZ<br>|Correlation component of the_ω_B97X-2(TQZ) functional<br>|
||C_B973C<br>C_SCAN|Correlation component of the B97-3c method<br>Correlation component of the SCAN meta-GGA|
||CRSCAN|<br>Correlation comonent of the rSCAN meta-GGA|
||_<br>C_R2SCAN|p<br>Correlation component of the r²SCAN meta-GGA|
||CSRLDA|Short-range LDA correlation|
||_<br>C_SRPBE|<br>Short-range PBE correlation<br>|
|_i  _|C_CTLDA<br>C_CTPBE<br>|CT-LDA correlation<br>CT-PBE correlation|
|_— Specific Parameters —_<br>XAlpha<br>|<br><real><br>|Modifies Slater’s_α_parameter (default 2/3)<br>MdifiBk’ t dflt 00042|
|XBeta<br>XKappa|<real><br><real>|oies eces_β_ parameer (eau .)<br>Modifies the PBE exchange_κ_ parameter (default 0.804)|

continues on next page 

Table 3.7 – continued from previous page 

|Keyword|Options|Description|
|---|---|---|
|XMuePBE|<real>|Modifies the PBE exchange_µ_parameter (default 0.21952)|
|CBetaPBE|<real>|Modifies the PBE correlation_β_ parameter (default 0.066725)|

## **3.3.4 Hybrid DFT** 

The idea of replacing a portion of the DFT exchange by exact exchange from Hartree-Fock theory (HFX) was introduced by Becke in 1993[265, 266]. This scheme is typically referred to as hybrid DFT and the most simple formulation of a one-parameter hybrid functional is depicted in equation (3.4) 

<!-- Start of picture text -->
E hyb XC =  aE HF X + (1  − a ) E GGA X +  E GGA C (3.4)<br><!-- End of picture text -->

A more general description is given by the adiabatic connection model (ACM). In the ACM, hybrid functionals are constructed with three parameters according to equation (3.5): 

<!-- Start of picture text -->
E XC =  aE HF X + (1  − a )  E LSD X +  bE GGA X +  E LSD C +  cE GGA C (3.5)<br><!-- End of picture text -->

Here, _E_ XC is the total exchange/correlation energy, _E_ HF<sup>XistheHartree–Fockexchange,</sup><sup>_E_</sup> LSD<sup>Xisthelocal(Slater)</sup> exchange, _E_ GGA<sup>Xis the gradient correction to the exchange,</sup><sup>_E_</sup> LSD<sup>Cis the local, spin-density based part of the correlation</sup> energy, and _E_ GGA<sup>Cis the gradient correction to the correlation energy.</sup> 

Over the years, various strategies to construct hybrid functionals have been developed. These range from physics motivated approaches relying on as few as possible parameters like the overall well-balanced PBE0 functional[267] to more empirical variants like the prominent three-parameter hybrid B3LYP[268]. Furthermore, various treatments of the HF exchange admixture were developed. The basic hybrids that use a static amount of HFX are typically referred to as _global hybrids_ while functionals with variable amounts of HFX include _range-separated hybrids_ and local hybrids. Various _global_ and _range-separated hybrid functionals_ are available in ORCA. Local hybrids may be implemented in a future version. 

ORCA also provides a sophisticated infrastructure to create and _customize global_ and _range-separated hybrid functionals_ . 

### ℹ **Note** 

As by theory hybrid functionals are significantly more costly than (meta-)GGAs, ORCA uses the sophisticated _RIJCOSX_ algorithm as a default to speed up hybrid DFT calculations. 

### **Global Hybrid Functionals** 

Global hybrid functionals employ a fixed amount of Hartree–Fock exact exchange. ORCA features various representatives with different compositions and amounts of HFX. The optimal amount of HFX is controversially discussed in the literature and many empirical functionals were constructed by fitting it to reproduce an experimental property. However, it has been argued from a theoretical viewpoint that the optimal mixing of HF exchange is 25% [269] and large amounts of HFX are known to be disadvantageous for transition metal complexes. 

A list of natively implemented global hybrid functionals is given in Table 3.8. 

Table 3.8: List of available global hybrid functionals. 

|Functional|Keyword||Description|
|---|---|---|---|
|**hybrid GGAs**||||
|B97 [270]|B97|19.43|Hybrid functional by Becke|
|B1LYP [271]|B1LYP|25|The one-parameter hybrid functional with Becke ‘88 exchange and<br>Lee-Yang-Parr correlation (25% HF exchange)<br>i|
|B3LYP [268]|B3LYP|20|The popular B3LYP functional (20% HF exchange) as defined in the<br>TurboMole program system (LDAOPT C_VWN5)|
|B3LYP/G [268]|B3LYP/G|20|The popular B3LYP functional (20% HF exchange) as defined in the<br>Gaussian program system (LDAOPT C_VWN3)|
|O3LYP [272]|O3LYP|11.61|The Handy hybrid functional|
|X3LYP [239]|X3LYP|21.8|The Xu and Goddard hybrid functional|
|B1P86 [235]|B1P86|25|The one-parameter hybrid version of BP86|
|B3P86 [265]|B3P86|20|The three-parameter hybrid version of BP86|
|B3PW91 [265]|B3PW91|20|The three-parameter hybrid version of PW91|
|PW1PW [267]|PW1PW|25|One-parameter hybrid version of PW91|
|mPW1PW [241]|MPW1PW|25|One-parameter hybrid version of mPWPW|
|mPW1LYP [241]|MPW1LYP|25|One-parameter hybrid version of mPWLYP|
|PBE0 [267]|PBE0|25|One-parameter hybrid version of PBE|
|revPBE0 [273]|REVPBE0|25|“Revised” PBE0|
|revPBE38 [273]|REVPBE38|37.5|“Revised” PBE0 with 37.5% HF exchange|
|BHandHLYP [265]|BHANDHLYP|50|Half-and-half hybrid functional by Becke|
|**hybrid meta-GGAs**||||
|M06 [274]|M06|27||
|M06-2X [274]|M062X|54||
|PW6B95 [275]|PW6B95|28||
|TPSSh [255]|TPSSH|10|The hybrid version of TPSS (10% HF exchange)|
|TPSS0 [276]|TPSS0|25|A 25% exchange version of TPSSh that yields improved energetics|
|r²SCANh [277]|R2SCANH|10|Global hybrid variant of r²SCAN with 10% HF exchange|
|r²SCAN0 [277]|R2SCAN0|25|Global hybrid variant of r²SCAN with 25% HF exchange|
|r²SCAN50 [277]|R2SCAN50|50|Global hybrid variant of r²SCAN with 50% HF exchange|
|**composite**||||
|PBEh-3c [278]|PBEH-3C|42|Composite DFT approach by Grimme et al.|
|B3LYP-3c [279]|B3LYP-3C|20|Composite DFT approach byGrimme et al.|

### **Customization of Global Hybrids** 

Global hybrid functional parameters can be customized via the %method block. For the customization of the basic exchange and correlation components see the _Customization of Basic Functionals_ section. The important parameters for hybrid functionals are those used in the ACM model (cf. equation (3.5)). In this case, we will recreate the PBE0 functional (25% HFX) by using the ACM syntax: 

! RIJCOSX _# PBE0_ %method Method DFT Functional PBE ACM_A 0.25 # fraction of Hartree-Fock exchange ACM_B 0.75 # fraction of the GGA exchange ACM_C 1.00 # fraction of the GGA correlation ScalLDAC 1.00 # fraction of LDA correlation, must be # equal to ACM_C end 

For simplicity, the ACM parameters can also be given as one string. 

! RIJCOSX _# PBE0_ %method Method DFT Functional PBE ACM 0.25, 1.00, 1.00 # as ACM ACM-A, ACM-B, ACM-C ScalLDAC 1.00 # fraction of LDA correlation, # must be equal to ACM_C end 

As the ACM formalism can be non-intutive, ORCA provides an equivalent syntax to control the respective parameters. 

! RIJCOSX _# PBE0_ %method Method DFT Functional PBE ScalHFX 0.25 # fraction of Hartree-Fock exchange ScalDFX 0.75 # fraction of GGA exchange ScalGGAC 1.00 # fraction of GGA correlation ScalLDAC 1.00 # fraction of LDA correlation, # must be equal to ScalGGAC end 

### ⚠ **Warning** 

Note that Functional chooses specific predefined values for the variables Exchange, Correlation, LDAOpt and ACM described below. If given as a simple input keyword, in some cases, it will also activate a dispersion correction. You can explicitly give these variables instead or in addition to Functional. However, make sure that you specify these variables _after_ you have assigned a value to Functional or the others will be reset to the values chosen by Functional. 

Table 3.9: %method block input keywords to modify global hybrid functionals. 

|Keyword|Options|Description|
|---|---|---|
|ACM|<real, real, real>|Defines the ACM-A, ACM-B, and ACM-C parameters<br>i|
|ACM_A|<real>|Defines the ACM-A parameter (fraction of Hartree-Fock exchange)<br>i|
|ACM_B|<real>|Defines the ACM-B parameter (fraction of GGA exchange)<br>i|
|ACM_C|<real>|Defines the ACM-C parameter (fraction of GGA correlation)|
|ScalHFX|<real>|Controls the fraction of Hartree-Fock exchange, equiv. toACM_A|
|ScalDFX|<real>|Controls the fraction of GGA exchange, equiv. toACM_B|
|ScalGGAC|<real>|Controls the fraction of GGA correlation, equiv. toACM_C|

### **Range-Separated Hybrid Functionals** 

Unlike _global hybrids_ , range-separated hybrid (RSH) split the two-electron operator used for the exchange into a short-range (SR) and a long-range (LR) regime wherein the short-range part is typically described by DFT exchange and the long-range part by Hartree-Fock exchange. In ORCA, all range-separated hybrids use the error function splitting approach by Hirao and coworkers to distinguish both regimes (cf. equation (3.6)).[280] This allows the definition of DFT functionals that dominate the short-range part by an adapted exchange functional of _LDA_ , _GGA or meta-GGA_ level and the long-range part by Hartree-Fock exchange. 

<!-- Start of picture text -->
r 12 − 1 = erfc( µ · r 12)  · r 12 − 1 + erf( µ · r 12)  · r 12 − 1<br>� �� � � �� � (3.6)<br>SR LR<br><!-- End of picture text -->

where erf( _x_ ) = _~~√~~_ <u>2</u> _<u>π</u>_ �0 _x_<sup>exp(</sup><sup>_−t_2)</sup><sup>_dt_and erfc(</sup><sup>_x_) = 1</sup><sup>_−_erf(</sup><sup>_x_).Note that the splitting is only applied to the exchange</sup> contribution; all other contributions (one-electron parts of the Hamiltonian, the electron-electron Coulomb interaction and the approximation for the DFT correlation) are not affected. Later, Handy and coworkers[281] generalized the ansatz to: 

<!-- Start of picture text -->
r 12 − 1 = 1  − [ α  + β ·  erf( µ · r 12)] + α  + β ·  erf( µ · r 12)<br>r 12 r 12 (3.7)<br>� �� � � �� �<br>SR LR<br><!-- End of picture text -->

This form of the splitting used in ORCA is shown visually (according to Handy and coworkers) in Fig. 3.2. 

Fig. 3.2: Graphical description of the range-separation ansatz. The gray area corresponds to Hartree-Fock exchange. _α_ and _β_ follow Handy’s terminology [281]. 

⚠ **Important** 

Currently, RSH functionals can be used for integral-direct single-point calculations, calculations involving the first nuclear gradient (i.e. geometry optimizations), frequency calculations, TDDFT, TDDFT nuclear gradient, and EPR/NMR calculations. As with the _global hybrids_ , _RIJCOSX_ is used by default to drastically speed up the calculations. Alternatively, only RIJONX can be used. 

A list of available range-separated hybrid functionals is given in Table 3.10 

Table 3.10: List of available range-separated hybrid functionals. _µ_ is the range-separation parameter. 

|Functional|Keyword||_µ_/ bohr<sup>_−_1</sup>||
|---|---|---|---|---|
|**hybrid GGAs**|||||
|_ω_B97 [282]|WB97|0 – 100|0.40|—|
|_ω_B97X [282]|WB97X|15.7706 – 100|0.30|—|
|_ω_B97X-V [283]|WB97X-V|16.7 – 100|0.30|—|
|_ω_B97X-D3 [284]|WB97X-D3|19.5728 – 100|0.25|—|
|_ω_B97X-D3(BJ) [248]|WB97X-D3BJ|16.7 – 100|0.30|—|
|_ω_B97X-D4 [249]|WB97X-D4|16.7 – 100|0.30|—|
|_ω_B97X-D4rev [47]|WB97X-D4REV|16.7 – 100|0.30|—|
|CAM-B3LYP [281]|CAM-B3LYP|19 – 65|0.33|35%|
|LC-BLYP [285]|LC-BLYP|0 – 100|0.33|—|
|LRC-PBE [280]|LRC-PBE|0 – 100|0.47|—|
|**hybrid meta-GGAs**|||||
|COACH [286]|COACH|22.878981 – 100|0.27|—|
|_ω_B97M-V [287]|WB97M-V|15 – 100|0.30|—|
|_ω_B97M-D3(BJ) [248]|WB97M-D3BJ|15 – 100|0.30|—|
|_ω_B97M-D4 [249]|WB97M-D4|15 – 100|0.30|—|
|_ω_B97M-D4rev [47]|WB97M-D4REV|15 – 100|0.30|—|
|_ω_r²SCAN [288]|WR2SCAN|0 – 100|0.30|—|
|**Composite**|||||
|_ω_B97X-3c [47]|WB97X-3C|16.7 – 100|0.30|—|

### ℹ **Note** 

The !COACH simple keyword uses the LibXC implementation and automatically employs the SC-NL and DFT-D4 three-body (ATM) dispersion corrections as described in the reference paper.[286] 

### **Customizing Range-Separated Hybrids** 

Range-separated hybrid functional parameters can also be customized via the %method block. For the customization of the basic exchange and correlation components see the _Customization of Basic Functionals_ section. Basic hybridrelated keywords and the respective ACM model are described in the _Hybrid DFT_ and _Customization of Global Hybrids_ sections. 

In this example, we will recreate the LRC-PBE functional: 

! RIJCOSX _# LRC-PBE_ %method Method DFT Exchange X_LRCPBE Correlation C_PBE LDAOpt C_PWLDA ACM_A 0.00 # fraction of static Hartree-Fock exchange ACM_B 0.00 # fraction of static GGA exchange ACM_C 1.00 # fraction of GGA correlation ScalLDAC 1.00 # fraction of LDA correlation, must be equal to ScalGGAC RangeSepEXX true # activates range-separated exchange RangeSepMu 0.47 # range-separation parameter, should be >0 RangeSepScal 1.00 # fraction of variable HFX, should sum to 1 # with ACM-A and ACM-B end 

Which is equivalent to the ScalX syntax described before. 

! RIJCOSX _# LRC-PBE_ %method Method DFT Exchange X_LRCPBE Correlation C_PBE LDAOpt C_PWLDA 

ScalHFX 0.00 # fraction of static Hartree-Fock exchange ScalDFX 0.00 # fraction of static GGA exchange ScalGGAC 1.00 # fraction of GGA correlation ScalLDAC 1.00 # fraction of LDA correlation, must be equal to ScalGGAC RangeSepEXX true # activates range-separated exchange RangeSepMu 0.47 # range-separation parameter, should be >0 RangeSepScal 1.00 # fraction of variable HFX, should sum to 1 # with ScalHFX and ScalDFX end 

### ⚠ **Warning** 

The amount of fixed DFT Exchange (ACM_B or ScalDFX) can only be changed for CAM-B3LYP and LC-BLYP. Accordingly, ACM-B is ignored by the _ω_ B97 approaches as no corresponding _µ_ -independent exchange functional has been defined. While it is technically possible to choose an exchange functional that has no _µ_ -dependence, this makes no sense conceptually. 

Table 3.11: %method block input keywords to modify range-separated hybrid functionals. 

|Keyword|Options|Description|
|---|---|---|
|RangeSepEXX|true|Activates range-separated exchange|
|RangeSepMu|<real>|Controls the range-separation parameter, should be >0|
|RangeSepScal|<real>|Controls the fraction of variable Hartree-Fock exchange|

## **3.3.5 Double-Hybrid DFT** 

In addition to mixing the HF-exchange into a given density functional, Grimme has proposed to mix in a fraction of the _MP2 correlation energy_ as calculated with hybrid DFT orbitals [289]. Such functionals may be referred to as “double-“hybrid functionals. The original expression by Grimme is: 

<!-- Start of picture text -->
E XC =  aE X HF + (1  − a )  E X DFT + (1  − c )  E C DFT +  cE C MP2 (3.8)<br><!-- End of picture text -->

The first proposed double-hybrid functional by Grimme was B2PLYP.[289] This double-hybrid functional utilizes the B88 exchange functional and the LYP correlation functionals. It introduces 53% of Hartree-Fock exchange ( _a_ = 0 _._ 53) and replaces 27% of the DFT correlation energy by MP2 correlation energy ( _c_ = 0 _._ 27). Since then many other DH-DFT approaches that deviate from the original theme were developed. For example Grimme proposed DH functionals like PWPB95[290] that use spin-component-scaled MP2. Further, functionals whose composition was empirically fitted against databases without any physical constraints or restrictions as previously proposed in (3.8) like Martin’s DSD (dispersion corrected, spin-component scaled double-hybrid) functionals[291, 292, 293] were developed and refined with revDSD-PBEP86-D4[294] being one of the most well known representatives. Functionals of the XYG _n_ family[295] or Head-Gordon’s _ω_ B97M(2)[296] employ differently constructed densities for the DFT and the perturbation-theory parts with the latter also basing on a _range-separated hybrid functional_ . In principle, other correlated methods like dRPA or higher order MP theory may be used within the double hybrid scheme. However, the most common approach employs classical _MP2_ or its spin-component-scaled variants. The _DLPNO approximation to MP2_ is also available within ORCA and can be used to massively speed up the energy and gradient calculations for large systems. The accuracy and efficiency of DLPNO-DHs was extensively studied by Bursch, Neese and co-workers[297]. Common to almost all double-hybrid functionals is a comparably large amount of HartreeFock exchange of 50% and more. Most classical double-hybrid functionals following the scheme by Grimme can be utilized for single point calculations, analytic gradients (and thus also geometry optimizations[298], relaxed scans, and transition state searches), dipole moments and other first order properties, magnetic second order properties (chemical shifts and g-tensors without the frozen core approximation in the MP2 part), as well as for numerical polarizabilities and frequencies. 

Some double-hybrid functionals were further optimized for excited state applications and will make use of a _Doubles Corrections_ to correct the singles-only excited states within the _time-dependent DFT (TD-DFT)_ framework. Some of them, like SCS-PBE-QIDH only make use of spin-component-scaling for the CIS(D) component of the calculation. However, many of them have recently also been tested for ground-state properties.[299] 

### ℹ **Note** 

ORCA employs the _RIJCOSX_ and _RI-MP2_ by default. If this is not wanted, RI can be deactivated generally by using the !NoRI keyword or if only the RI approximation of the MP2 part should be deactivated via the %mp2 block: 

%mp2 RI false end 

Indeed, there is hardly ever any reason to use conventional MP2. 

### ℹ **Note** 

Note that per default no MP2 response density is calculated as its construction adds significant overhead. In this case, only the double-hybrid energy is correct. The computation of the MP2 response density that is consistent with first-order properties from analytic first-derivatives can be requested via the %mp2 density relaxed end statement in the %mp2 block. The considerably less costly unrelaxed (expectation value-like) density may instead requested by %mp2 density unrelaxed end. However, this is not recommended since the changes to the relaxed density are considerable in our experience and the unrelaxed density has a much weaker theoretical status than its relaxed counterpart. 

### **Global Double-Hybrid Functionals** 

Global double-hybrid functionals are based on the respective _global hybrid functionals_ and employ static admixtures of _Hartree-Fock_ exchange and _the MP2 correlation energy_ . A list of currently implemented global double-hybrid functionals is given in Table 3.12. The revDSD-PBEP86-D4[294] by Martin and co-workers has proven to be accurate for most thermochemistry applications. 

### ⚠ **Warning** 

For some functionals of the DSD/DOD family, different parameters for the same functional name were provided by the authors. The employed parameterization is indicated by the (year-of-publication) suffix of the functional and the respective keywords. Also not that for some of them, the basic parameters change in presence of different _dispersion corrections_ . Please carefully check, if the employed parameters agree with your expectations! 

### � **Hint** 

For most natively implemented double-hybrids you can simple add the DLPNO- prefix to the respective functional simple input keyword, e.g. DLPNO-B2PLYP. For all others, the DLPNO treatment can be activated via the %mp2 block using the DLPNO true keyword. 

Table 3.12: List of available global double-hybrid functionals. PS is the opposite-spin, PT the same-spin scaling parameter. Excited-states optimized functionals only employ spin-component-scaling for the _CIS(D) doubles correction_ within the the TD-DFT framework. Same-spin indirect term (CTss), opposite-spin indirect term (CTos), same-spin direct term (CUss), and opposite-spin direct term (CUos) parameters are given in the footnotes. 

|Functional|Keywords|%HFX|%DFX|%GGAC|%MP2C|PS|PT|
|---|---|---|---|---|---|---|---|
|DSD-BLYP [291]|DSD-BLYP D3BJ|69|31|54|100|0.46|0.37|
|DSD-BLYP-NoDisp(2013)<br>[293]|DSD-BLYP/2013|75|25|53|100|0.46|0.60|
|DSD-BLYP-D3(BJ)(2013)<br>[293]|DSD-BLYP/2013 D3BJ|71|29|54|100|0.47|0.40|
|DSD-PBEP86 [292]|DSD-PBEP86 D3BJ|70|30|43|100|0.53|0.25|

continues on next page 

Table 3.12 – continued from previous page 

|Functional|Keywords|%HFX|%DFX|%GGAC|%MP2C|PS|PT|
|---|---|---|---|---|---|---|---|
|DSD-PBEP86-NoDisp(2013)|DSD-PBEP86/2013|72|28|44|100|0.51|0.36|
|[293]||||||||
|DSD-PBEP86-D3(BJ)(2013)|DSD-PBEP86/2013|69|31|44|100|0.52|0.22|
|[293]|D3BJ|||||||
|DSD-PBEB95-NoDisp [293]|DSD-PBEB95|70|30|52|100|0.48|0.22|
|DSD-PBEB95-D3(BJ) [293]|DSD-PBEB95 D3BJ|66|34|55|100|0.46|0.09|
|B2PLYP [289]|B2PLYP|53|47|73|27|||
|mPW2PLYP [300]|mPW2PLYP|55|45|75|25|||
|B2GP-PLYP [301]|B2GP-PLYP|65|35|64|36|||
|B2K-PLYP [302]|B2K-PLYP|72|28|58|42|||
|B2T-PLYP [302]|B2T-PLYP|60|40|69|31|||
|B2NC-PLYP [303]|B2NC-PLYP|81|19|45|55|||
|PWPB95 [290]|PWPB95|50|50|73.1|26.9|1.0|0.0|
|PBE-QIDH [304]|PBE-QIDH|69|31|67|33|||
|PBE0-DH [305]|PBE0-DH|50|50|87.5|12.5|||
|revDSD-PBEP86(2021) [294]|REVDSD-PBEP86/2021|69|31|42.24|100|0.5935|0.0566|
|revDSD-PBEP86-D4(2021)|REVDSD-PBEP86-D4/|69|31|42.24|100|0.5935|0.0566|
|[294]|2021|||||||
|revDOD-PBEP86(2021) [294]|REVDOD-PBEP86/2021|69|31|43.01|100|0.6131|0.0|
|revDOD-PBEP86-D4(2021)|REVDOD-PBEP86-D4/|69|31|43.01|100|0.6131|0.0|
|[294]|2021|||||||
|SOS1-r²SCAN-CIDH [288]|R2SCAN-CIDH|55|45|83.33|16.67|1.333|0.0|
|SOS1-r²SCAN-QIDH [288]<br>|R2SCAN-QIDH|69.34|30.76|66.67|33.33|1.333|0.0|
|SOS1-r²SCAN0-2 [288]|R2SCAN0-2|79.37|20.63|50|50|1.333|0.0|
|SOS1-r²SCAN0-DH [288]|R2SCAN0-DH|50|50|87.50|12.50|1.333|0.0|
|Pr²SCAN50 [288]|PR2SCAN50|50|50|75|25|1.333|0.0|
|Pr²SCAN69 [288]|PR2SCAN69|69.34|30.76|55.56|44.44|1.333|0.0|
|_κ_Pr²SCAN50 [288]|KPR2SCAN50|50|50|70|30|1.333|0.0|
|**excited state opt.**||||||||
|<br>SCS/SOS-B2PLYP21 [306,<br>307]|SCS/SOS-B2PLYP21|53|47|73|100|0.334<sup>1</sup>|0<sup>1</sup>|
|SCS-PBE-QIDH [306,307]|SCS-PBE-QIDH|69|31|67|100|0.515<sup>2</sup>|0.70<sup>2</sup>|
|SOS-PBE-QIDH [306,307]|SOS-PBE-QIDH|69|31|67|100|0.547<sup>3</sup>|0<sup>3</sup>|
|SCS-B2GP-PLYP21 [306,307]|SCS-B2GP-PLYP21|65|35|64|100|0.475<sup>4</sup>|0.018<sup>4</sup>|
|SOS-B2GP-PLYP21 [306,307]|SOS-B2GP-PLYP21|65|35|64|100|0.489<sup>5</sup>|0<sup>5</sup>|

### **Range-Separated Double-Hybrid Functionals** 

Range-separated double-hybrids employ variable amounts of Hartree-Fock exchange much like _range-separated hybrid functionals_ and static amounts of _MP2 correlation_ . A list of available range-separated double-hybrid functionals is given in Table 3.13. 

### � **Hint** 

For most natively implemented double-hybrids you can simple add the DLPNO- prefix to the respective functional simple input keyword, e.g. DLPNO-WPR2SCAN50. For all others, the DLPNO treatment can be activated via the %mp2 block using the DLPNO true keyword. 

Table 3.13: List of available range-separated double-hybrid functionals. PS is the opposite-spin, PT the same-spin scaling parameter. _µ_ is the range-separation parameter. Excited-states optimized (ES-Opt.) functionals only employ spin-component-scaling for the _CIS(D) doubles correction_ within the the TD-DFT framework. Same-spin indirect term (CTss), opposite-spin indirect term (CTos), same-spin direct term (CUss), and opposite-spin direct term (CUos) parameters are given in the footnotes. 

> 1 SCS/SOS-B2PLYP21: CTss: 0.000; CTos: 0.334; CUss: 0.000; CUos: 0.283. 

- 2 SCS-PBE-QIDH: CTss: 0.070; CTos: 0.515; CUss: 0.096; CUos: 0.524. 

- 3 SOS-PBE-QIDH: CTss: 0.000; CTos: 0.547; CUss: 0.000; CUos: 0.573. 

- 4 SCS-B2GP-PLYP21: CTss: 0.018; CTos: 0.475; CUss: 0.000; CUos: 0.468. 

- 5 SOS-B2GP-PLYP21: CTss: 0.000; CTos: 0.489; CUss: 0.000; CUos: 0.484. 

|Functional|Keywords|%HFX|_µ_<br>/<br>bohr<sup>_−_1</sup>|%GGAC|%MP2C|PS|PT|
|---|---|---|---|---|---|---|---|
|_ω_B97M(2)<sup>6 </sup>[296]|WB97M(2)|62.194<br>- 100|0.30|100|34.096|•|•|
|_ω_B97X-2(TQZ) [308]|WB97X-2|63.6158<br>-|0.30|100|100|0.44710|5<br>0.529319|
|||95.1661||||||
|_ω_Pr2SCAN50 [288]|WPR2SCAN50|50 -<br>100|0.21401|3<br>65|35|1.333|0.000|
|RSX-QIDH [309]|RSX-QIDH|69 -<br>100|0.27|67|33|•|•|
|RSX-0DH [310]|RSX-0DH|50 -<br>100|0.33|87.5|12.5|•|•|
|_ω_B2PLYP [311]|WB2PLYP|53 -<br>100|0.30|73|27|•|•|
|_ω_B2GP-PLYP [311]|WB2GP-PLYP|65 -<br>100|0.27|64|36|•|•|
|_ω_B88PP86 [311]|WB88PP86|65 -<br>100|0.20|58|42|•|•|
|_ω_PBEPP86 [311]|WPBEPP86|70 -<br>100|0.18|68|48|•|•|
|**excited state opt.**||||||||
|SCS/SOS-_ω_B2PLYP [306,307]|SCS/SOS-WB2PLYP|53 -<br>100|0.30|73|100|0.433<sup>7</sup>|0<sup>7</sup>|
|SCS-_ω_B2GP-PLYP [306,307]|SCS-WB2GP-PLYP|65 -<br>100|0.27|64|100|0.571<sup>8</sup>|0<sup>8</sup>|
|SOS-_ω_B2GP-PLYP [306,307]|SOS-WB2GP-PLYP|65 -<br>100|0.27|64|100|0.570<sup>9</sup>|0<sup>9</sup>|
|SCS-RSX-QIDH [306,307]|SCS-RSX-QIDH|69 -<br>100|0.27|67|100|0.541<sup>10</sup>|0<sup>10</sup>|
|SOS-RSX-QIDH [306,307]|SOS-RSX-QIDH|69 -<br>100|0.27|67|100|0.632<sup>11</sup>|0<sup>11</sup>|
|SCS-_ω_B88PP86 [306,307]|SCS-WB88PP86|65 -<br>100|0.20|58|100|0.557<sup>12</sup>|0<sup>12</sup>|
|SOS-_ω_B88PP86 [306,307]|SOS-WB88PP86|65 -<br>100|0.20|58|100|0.559<sup>13</sup>|0<sup>13</sup>|
|SCS-_ω_PBEPP86 [306,307]|SCS-WPBEPP86|70 -<br>100|0.18|68|100|0.610<sup>14</sup>|0<sup>14</sup>|
|SOS-_ω_PBEPP86 [306,307]|SOS-WPBEPP86|70 -<br>100|0.18|68|100|0.613<sup>15</sup>|0<sup>15</sup>|

### _ω_ **B97M(2)** 

Some double-hybrid functionals, such as _ω_ B97M(2)[296] must be applied to orbitals converged with a different functional. This can be accomplished with a two-step calculation using MORead and MaxIter=1. Note that because the orbitals are not obtained self-consistently, only single point energies can be computed in this way, i.e. no density, gradient, or properties! The usage of such functionals may be automatized using the _Compound script language_ . An exemplary compound script for a _ω_ B97M(2) single-point calculation is given below: 

*xyz 0 1 H 0.0 0.0 0.0 F 0.0 0.0 0.9 * 

> 6 Must be used with ωB97M-V orbitals (cf. Section 3.3.5). 

> 7 SCS/SOS- _ω_ B2PLYP: CTss: 0.000; CTos: 0.433; CUss: 0.000; CUos: 0.460. 

> 8 SCS- _ω_ B2GP-PLYP: CTss: 0.000; CTos: 0.571; CUss: 0.135; CUos: 0.558. 

> 9 SOS- _ω_ B2GP-PLYP: CTss: 0.000; CTos: 0.570; CUss: 0.000; CUos: 0.610. 

> 10 SCS-RSX-QIDH: CTss: 0.174; CTos: 0.541; CUss: 0.586; CUos: 0.424. 

> 11 SOS-RSX-QIDH: CTss: 0.000; CTos: 0.632; CUss: 0.000; CUos: 0.714. 

> 12 SCS- _ω_ B88PP86: CTss: 0.000; CTos: 0.557; CUss: 0.092; CUos: 0.545. 

> 13 SOS- _ω_ B88PP86: CTss: 0.000; CTos: 0.559; CUss: 0.000; CUos: 0.599. 

> 14 SCS- _ω_ PBEPP86: CTss: 0.000; CTos: 0.610; CUss: 0.297; CUos: 0.540. 

> 15 SOS- _ω_ PBEPP86: CTss: 0.000; CTos: 0.613; CUss: 0.000; CUos: 0.669. 

_# -----------------------------------------------------------------------------------# Energy calculation with the wB97M(2) double-hybrid functional, as defined in # N. Mardirossian, M. Head-Gordon, J. Chem. Phys. 2018, 148, 241736. # The final energy is calculated non-variatonally using wB97M-V orbitals. # Note that FrozenCore is on default - one can turn it off using kw2 = "NoFrozenCore". # Author: Georgi L. Stoychev # -----------------------------------------------------------------------------------# Optional variables:_ Variable molecule = "water.xyz"; Variable charge = 0; Variable mult = 1; Variable NLOpt = "SCNL"; # Consistent with Q-Chem. "NL" likely very similar. Only␣ _�→_ matters for Step 1. Variable Basis = "def2-TZVP"; # Should be TZ or higher for reliable results Variable AuxC = "def2-TZVP/C"; # RI-MP2 is used by default. Must be compatible with the␣ _�→_ Basis Variable AuxJ = "def2/J"; # RIJCOSX is used by default Variable RIMP2 = True; # Set to false to turn off RI-MP2 Variable Grid = "defGrid2"; # Should be OK. Variable kw1 = ""; # Additional simple input keywords for step 1 Variable kw2 = ""; # Additional simple input keywords for step 2 _# Output variables_ Variable EwB97MV, EwB97M2; # Will hold the final energies _# Step 1: wB97M-V calculation to obtain the orbitals_ NewStep ! wB97M-V &{NLOpt} &{Grid} &{kw1} *xyzfile &{charge} &{mult} &{molecule} %basis Basis "&{Basis}" AuxJ "&{AuxJ}" end StepEnd EwB97MV.ReadProperty(propertyName="DFT_Total_En"); _# Step 2: single iteration with the wB97M(2) functional + MP2 correlation to get the final_ ␣ _�→energy_ ReadMOs(1); NewStep ! wB97M(2) &{NLOpt} &{Grid} &{kw2} NoIter CalcGuessEnergy %basis Basis "&{Basis}" AuxC "&{AuxC}" AuxJ "&{AuxJ}" end %scf IgnoreConv 1 end %mp2 RI &{RIMP2} end Step_End EwB97M2.ReadProperty(propertyName="MP2_Total_Energy"); Print(""); Print("================================================================================\n"); Print(" wB97M-V Energy: %20.10lf\n",EwB97MV); Print(" wB97M(2) Energy: %20.10lf\n",EwB97M2); End 

### **Customization of Double-Hybrids** 

As double-hybrid functionals make use of customizable components of _global hybrids_ or _range-separated hybrids_ they can can be constructed and customized in similar fashion. The MP2 correlation treatment for double-hybrids can be controlled via the DoMP2 true and ScalMP2C keywords within the %method block. Moreover, the MP2 treatment can be further customized via the %mp2 block. For example, the spin-composite-scaled, range-separated double-hybrid functional _ω_ Pr²SCAN50 can be constructed as follows: 

! RIJCOSX def2-TZVP/C NOTRAH _# wPr2SCAN50_ %method Method DFT DoMP2 true # activates MP2 correlation part Exchange X_WR2SCAN Correlation C_R2SCAN LDAOpt C_PWLDA ScalHFX 0.50 # fraction of static Hartree-Fock exchange ScalDFX 0.00 # fraction of static GGA exchange ScalGGAC 0.65 # fraction of GGA correlation ScalLDAC 0.65 # fraction of LDA correlation, must be equal to ScalGGAC ScalMP2C 0.35 # fraction of MP2 correlation RangeSepEXX true # activates range-separated exchange RangeSepMu 0.214013 # range-separation parameter, should be >0 RangeSepScal 0.50 # fraction of variable HFX, should sum to 1 with ScalHFX and␣ _�→_ ScalDFX end %mp2 DoSCS true # activates spin-component-scaling RI true # activate RI-MP2 PS 1.333 # opposite-spin-scaling parameter PT 0.000 # same-spin-scaling parameter end 

Many other MP2 related options like the DLPNO treatment and regularization can be found in the _MP2_ section of the manual. 

Table 3.14: Most important %method block input keywords to customize double-hybrid functionals. 

|Keyword|Options|Description|
|---|---|---|
|DoMP2|true|Activates MP2 correlation part|
|ScalMP2C|<real>|Controls the fraction of MP2 correlation|

Table 3.15: Most important %mp2 block input keywords to customize double-hybrid functionals. For more details see the _MP2 section_ . 

|Keyword|Options|Description|
|---|---|---|
|DoSCS|true|Activates spin-component-scaling of MP2 part|
|PS|<real>|Controls the opposite-spin-scaling parameter|
|PT|<real>|Controls the same-spin-scaling parameter|
|RI|true|Activates RI-MP2|
|DLPNO|true|Activates DLPNO-MP2|

## **3.3.6 LibXC Functional Library** 

It is possible to use the functionals provided by LibXC within the ORCA framework<sup>16</sup> . The LibXC version used by ORCA is printed at the beginning of the output. The LibXC reference should be cited when LibXC is used as part of your calculations. For reference, see [312]. 

The complete list of functionals available via the LibXC interface can always be inspected by typing at the command line 

> 16 https://libxc.gitlab.io 

orca -libxcfunctionals 

The list of functionals has the following form: 

Functionals available via LibXC: No.: ID / Keyword - Name 0: 18 / lda_c_1d_csc - Casula, Sorella & Senatore 1: 26 / lda_c_1d_loos - P-F Loos correlation LDA 2: 15 / lda_c_2d_amgb - AMGB (for 2D systems) 3: 16 / lda_c_2d_prm - PRM (for 2D systems) 4: 552 / lda_c_br78 - Brual & Rothstein 78 ... 

The list is grouped by “level” of functional (LDA, GGA, meta-GGA, etc.) and then by part of the energy it models (correlation, exchange, exchange-correlation). Correlation functionals carry a ’_c_’ in their names, exchange functionals an ’_x_’, and combined exchange-correlation functionals an ’_xc_’. Additional information for a specific functional can be requested using 

orca -libxcinfo [functional name] 

where the functional name is the keyword in the above list. 

Specification of LibXC functionals in the ORCA input follows the standard format: 

%method Method DFT Functional hyb_gga_xc_b3lyp end 

or in the case of separate exchange and correlation specifications: 

%method Method DFT Exchange mgga_x_m06_l Correlation mgga_c_m06_l end 

CAM-type range-separated functionals are supported through the LibXC interface since ORCA 5.0. So are functionals that include non-local (VV10) correlation (see _Non-Local Dispersion Correction (VV10): DFT-NL_ ). The VV10 part is computed internally by ORCA. Other non-local functionals, such as BEEF-vdW, are not supported. MetaGGA functionals that depend on the kinetic energy density _τ_ are supported, but not those that depend on the Laplacian of the density _∇_<sup>2</sup> _ρ_ . 

Double-hybrid functionals can be constructed with LibXC components as described in the previous customization sections, but only with separate exchange and correlation components. So exchange=gga_x_pbe and correlation=gga_c_pbe can be used, but functional=hyb_gga_xc_pbeh **cannot** be used in a double-hybrid formulation. Beware that the exchange and correlation contributions calculated by LibXC are simply scaled by ScalDFX and ScalGGAC, respectively, and no care is taken to separately scale LDA components or alter other internal parameters! 

### **Screening Thresholds** 

When the density is smaller than a certain threshold, LibXC skips the evaluation of the functional and instead sets all the output quantities to zero in order to avoid under- and/or overflows. The default thresholds for different functionals are set by the LibXC developers, but may sometimes be too low. We have not performed extensive testing, but allow the user to set the threshold. Similarly, there are thresholds for minimum values of _ζ_ and _τ_ in order to avoid division by zero. The default values are functional-independent and can be changed using the following keywords. 

%method LibXCDensityThreshold 1e-12 # seems to be reasonable 

(continued from previous page) LibXCZetaThreshold 2e-16 # default value in LibXC LibXCTauThreshold 1e-20 # default value in LibXC end 

### **Modifying LibXC Functional Parameters** 

Starting with ORCA 5.1 it is possible to modify the “external parameters” of a functional that the LibXC interface provides. The available parameters and their default values can be seen in the output or with the orca -libxcinfo command above. Please exercise caution when using this interface and if using a published functional reparametrization, make sure you can reproduce results from the original publication. The syntax requires one of the ExtParamX, ExtParamC, or ExtParamXC keywords (depending on which functional is modified), followed by the parameter name in quotation marks, and finally the new value. For example, here is an input for the PWPB95 double-hybrid functional, where the simple input keyword is used to set most parameters (such as the MP2 scaling factors) and only the exchange and correlation parameters of the mPW91 and B95 LibXC functionals, respectively, are modified. 

! Opt PWPB95 def2-SVP def2-SVP/C %method Exchange gga_x_mpw91 Correlation mgga_c_bc95 ExtParamX "_bt" 0.00444 ExtParamX "_alpha" 19.823391 ExtParamX "_expo" 3.7868 ExtParamC "_css" 0.03241 ExtParamC "_copp" 0.00250 end *xyz 0 1 H 0 0 0 F 0 0 0.9 * 

Note that the variable definitions in LibXC may be different from the ones used internally in ORCA or in the original publication, due to various constant factors, etc. When in doubt, please consult the LibXC documentation or source code repository — we simply provide access to the interface. 

### **Simple Input of LibXC Functionals** 

Some LibXC functionals are accessible via the simple input keyword !LibXC(Keyword), e.g. !LibXC(TPSS). The keywords match those of the natively implemented functionals in ORCA. Using this syntax, parameters for the _DFTD dispersion corrections_ are also set automatically (if implemented). Table Table 3.16 lists the available functionals and their LibXC names. 

Table 3.16: LibXC functionals available via the simple input !LibXC(Keyword) 

|Keyword|LibXC components|Notes|
|---|---|---|
|**LDA**|||
|PWLDA|lda_x+gga_c_pw||
|VWN5|lda_x+gga_c_vwn||
|**GGA**|||
|B97-D|gga_xc_b97_d|Uses D2|
|B97-D3|gga_xc_b97_d|Uses D3(0)|
|B97-D4|gga_xc_b97_d|Uses D4|
|DLB97|gga_xc_dlb97||
|EDF1|gga_xc_edf1||
|HCTH120|gga_xc_hcth_120||
|HCTH147|gga_xc_hcth_147||
|HCTH407|gga_xc_hcth_407||

continues on next page 

Table 3.16 – continued from previous page 

|Keyword|LibXC components|Notes|
|---|---|---|
|HCTH407P|gga_xc_hcth_407P||
|HCTH93|gga_xc_hcth_93||
|HCTHP14|gga_xc_hcth_p14||
|HCTHP76|gga_xc_hcth_p76||
|HLE16|gga_xc_hle16||
|KT1<br>|gga_xc_kt1<br>||
|KT2|gga_xc_kt2||
|KT3|gga_xc_kt3||
|MOHLYP|gga_xc_mohlyp||
|MOHLYP2|gga_xc_mohlyp2||
|MPWLYP1W|gga_xc_mpwlyp1w||
|NCAP|gga_xc_ncap||
|PBE1W|gga_xc_pbe1w||
|PBELYP1W|gga_xc_pbelyp1w||
|TH1|gga_xc_th1||
|TH2|gga_xc_th2||
|TH3|gga_xc_th3||
|TH4|gga_xc_th4||
|THFC|gga_xc_th_fc||
|THFCFO|gga_xc_th_fcfo||
|THFCO|gga_xc_th_fco||
|THFL|gga_xc_th_fl||
|XLYP|gga_xc_xlyp||
|BLYP|gga_x_b88+gga_c_lyp||
|BPBE|gga_x_b88+gga_c_pbe||
|BPW91|gga_x_b88+gga_c_pw91||
|BVWN|gga_x_b88+lda_c_vwn||
|GLYP|gga_x_g96+gga_c_lyp||
|MPWLYP|gga_x_mpw91+gga_c_lyp||
|MPWPW|gga_x_mpw91+gga_c_pw91||
|OPBE|gga_x_optx+gga_c_pbe||
|OLYP|gga_x_optx+gga_c_lyp||
|PBE|gga_x_pbe+gga_c_pbe||
|RPW86PBE|gga_x_rpw86+gga_c_pbe||
|PW86PBE|gga_x_pw86+gga_c_pbe||
|PW91|gga_x_pw91+gga_c_pw91||
|AM05|gga_x_am05+gga_c_am05||
|APBE|gga_x_apbe+gga_c_apbe||
|CHACHIYO|gga_x_chachiyo+gga_c_chachiyo||
|GAM|gga_x_gam+gga_c_gam||
|HCTH-A|gga_x_hcth_a+gga_c_hcth_a||
|N12|gga_x_n12+gga_c_n12||
|PBEMOL|gga_x_pbe_mol+gga_c_pbe_mol||
|PBESOL|gga_x_pbe_sol+gga_c_pbe_sol||
|PBEFE|gga_x_pbefe+gga_c_pbefe||
|PBEINT|gga_x_pbeint+gga_c_pbeint||
|Q2D|gga_x_q2d+gga_c_q2d||
|RGE2|gga_x_rge2+gga_c_rge2||
|SG4|gga_x_sg4+gga_c_sg4||
|SOGGA11|gga_x_sogga11+gga_c_sogga11||
|SPBE|gga_x_spbe+gga_c_spbe||
|RPBE|gga_x_rpbe+gga_c_pbe||
|SSB|gga_x_ssb+gga_c_spbe||
|XPBE|ggaxxpbe+ggacxpbe||
|REVPBE|____<br>gga_x_pbe+gga_c_pbe|_κ_=1.245|

continues on next page 

Table 3.16 – continued from previous page 

|Keyword|LibXC components|Notes|
|---|---|---|
|B97-3c|gga_xc_b97_3c|Activates_B97-3c_|
|**meta-GGA**|||
|B97M-V|mgga_xc_b97m_v|Uses VV10|
|B97M-D3BJ|mgga_xc_b97m_v|Uses D3(BJ)|
|B97M-D4|mgga_xc_b97m_v|Uses D4|
|CC06|mgga_xc_cc06||
|HLE17|mgga_xc_hle17||
|LAK[313]|mgga_x_lak+mgga_c_lak||
|LP90|mgga_xc_lp90||
|t-HLE17|mgga_xc_t_hle17||
|TPSSLYP1W|mgga_xc_tpsslyp1w||
|ZLP|mgga_xc_zlp||
|M06L|mgga_x_m06_l+mgga_c_m06_l||
|M11L|mgga_x_m11_l+mgga_c_m11_l||
|MN12L|mgga_x_mn12_l+mgga_c_mn12_l||
|MN15L|mgga_x_mn15_l+mgga_c_mn15_l||
|MTASK-LDA|mgga_x_mtask+lda_c_pw_mod||
|MTASK-SCAN|mgga_x_mtask+mgga_c_scan||
|REVTM|mgga_x_revtm+mgga_c_revtm||
|R2SCAN|mgga_x_r2scan+mgga_c_r2scan||
|RSCAN|mgga_x_rscan+mgga_c_r2scan||
|SCAN|mgga_x_scan+mgga_c_scan||
|TASK-CCALDA|mgga_x_task+mgga_c_ccalda||
|TASK-CC|mgga_x_task+mgga_c_cc||
|TASK-LDA|mgga_x_task+lda_c_pw_mod||
|TASK-SCAN|mgga_x_task+mgga_c_scan||
|TM|mgga_x_tm+mgga_c_tm||
|TPSS<br>|mgga_x_tpss+mgga_c_tpss||
|**Hybrid LDA**|||
|HFLDA|lda_x+lda_c_pw||
|**Hybrid GGA**|||
|APBE0|hyb_gga_xc_apbe0||
|APF|hyb_gga_xc_apf||
|B1LYP|hyb_gga_xc_b1lyp||
|B1PW91|hyb_gga_xc_b1pw91||
|B1PW|gga_x_b88+gga_c_pw91|Custom mixing|
|B1WC|hyb_gga_xc_b1wc||
|B1PBE|gga_x_b88+gga_c_pbe|Custom mixing|
|B3LYP|hyb_gga_xc_b3lyp5||
|B3LYP/G|hyb_gga_xc_b3lyp||
|B3LYP-MCM1|hyb_gga_xc_b3lyp_mcm1||
|B3LYP-MCM2|hyb_gga_xc_b3lyp_mcm2||
|B3LYPS|hyb_gga_xc_b3lyps|B3LYP*, 15% HFX|
|BLYP35|hyb_gga_xc_blyp35||
|B3PW91|hyb_gga_xc_b3pw91|Custom mixing|
|B5050LYP|hyb_gga_xc_b5050lyp||
|B97|hyb_gga_xc_b97||
|B97-1|hyb_gga_xc_b97_1||
|B97-1P|hyb_gga_xc_b97_1p||
|B97-2|hyb_gga_xc_b97_2||
|B97-3|hyb_gga_xc_b97_3||
|B97-K|hyb_gga_xc_b97_k||
|BHANDHLYP|hyb_gga_xc_bhandhlyp||
|BLYP35|hybggaxcblyp35||
|CAM-B3LYP|___<br>hyb_gga_xc_cam_b3lyp|Custom mixing|

continues on next page 

Table 3.16 – continued from previous page 

|Keyword|LibXC co|mp|onents<br>Notes|
|---|---|---|---|
|CAM-O3LYP|hyb_gga_|xc|_cam_o3lyp|
|CAM-PBEH|hyb_gga_|xc|_cam_pbeh|
|CAM-QTP-00|hyb_gga_|xc|_cam_qtp_00|
|CAM-QTP-01|hyb_gga_|xc|_cam_qtp_01|
|CAM-QTP-02|hyb_gga_|xc|_cam_qtp_02|
|CAMH-B3LYP|hyb_gga_|xc|_camh_b3lyp|
|CAMY-B3LYP|hyb_gga_|xc|_camy_b3lyp|
|CAMH-BLYP|hyb_gga_|xc|_camh_blyp|
|CAMY-PBEH|hyb_gga_|xc|_camy_pbeh|
|CAP0|hyb_gga_|xc|_cap0|
|CASE21|hyb_gga_|xc|_case21|
|cQTP25|hyb_gga_|xc|_cqtp25<br>|
|FX175-WPBE|hyb_gga_|xc|_lc_wpbe_whs<br>_ω_=0.175|
|HAPBE|hyb_gga_|xc|_hapbe|
|HFLYP|hyb_gga_|xc|_hflyp|
|HJS-B88|hyb_gga_|xc|_hjs_b88|
|HJS-B97X|hyb_gga_|xc|_hjs_b97x|
|HJS-PBE|hyb_gga_|xc|_hjs_pbe|
|HJS-PBESOL|hyb_gga_|xc|_hjs_pbe_sol|
|HPBEINT|hyb_gga_|xc|_hpbeint|
|HSE03|hyb_gga_|xc|_hse03|
|HSE06|hyb_gga_|xc|_hse06|
|HSE12|hyb_gga_|xc|_hse12|
|HSE12S|hyb_gga_|xc|_hse12s|
|HSESOL|hyb_gga_|xc|_hse_sol|
|KMLYP|hyb_gga_|xc|_kmlyp|
|LB07|hyb_gga_|xc|_lb07|
|LC-BLYP|hyb_gga_|xc|_lc_blyp|
|LC-BLYP-EA|hyb_gga_|xc|_lc_blyp_ea|
|LC-BLYPR|hyb_gga_|xc|_lc_blypr|
|LC-BOP|hyb_gga_|xc|_lc_bop|
|LC-PBEOP|hyb_gga_|xc|_lc_pbeop|
|LC-QTP|hyb_gga_|xc|_lc_qtp|
|LC-WPBE|hyb_gga_|xc|_lc_wpbe|
|LC-WPBE08-WHS|hyb_gga_|xc|_lc_wpbe08_whs|
|LC-WPBE-WHS|hyb_gga_|xc|_lc_wpbe_whs|
|LC-WPBEH-WHS|hyb_gga_|xc|_lc_wpbeh_whs|
|LC-WPBESOL-WHS|hyb_gga_|xc|_lc_wpbesol_whs|
|LCY-BLYP|hyb_gga_|xc|_lcy_blyp|
|LCY-PBE|hyb_gga_|xc|_lcy_blyp|
|LRC-WPBE|hyb_gga_|xc|_lrc_wpbe|
|LRC-WPBEH|hyb_gga_|xc|_lrc_wpbeh|
|MB3LYP-RC04|hyb_gga_|xc|_mb3lyp_rc04|
|MCAM-B3LYP|hyb_gga_|xc|_mcam_b3lyp|
|MPW1K|hyb_gga_|xc|_mpw1k|
|MPW1LYP|hyb_gga_|xc|_mpw1lyp|
|MPW1PBE|hyb_gga_|xc|_mpw1pbe|
|MPW1PW|hyb_gga_|xc|_mpw1pw|
|MPW3LYP|hyb_gga_|xc|_mpw3lyp|
|MPW3PW|hyb_gga_|xc|_mpw3pw|
|MPWLYP1M|hyb_gga_|xc|_mplyp1m|
|OPB3LYP|hyb_gga_|xc|_opb3lyp|
|PBE0-1/3|hyb_gga_|xc|_pbe0_13|
|PBE38<br>PBE50|hyb_gga_<br>hyb_gga_|xc<br>xc|_pbe38<br>_pbe50|

continues on next page 

Table 3.16 – continued from previous page 

|Keyword|LibXC components|Notes|
|---|---|---|
|PBE0-2X|hyb_gga_xc_pbe0_2x||
|PBEMOL0|hyb_gga_xc_pbe_mol0||
|PBEMOLBETA0|hyb_gga_xc_pbe_molb0||
|PBESOL0|hyb_gga_xc_pbe_sol0||
|PBEBETA0|hyb_gga_xc_pbeb0||
|PW91_0|gga_x_pw91+gga_c_pw91|Custom mixing|
|PW1PW|gga_x_pw91+gga_c_pw91|Custom mixing|
|G1LYP|gga_x_g96+gga_c_lyp|Custom mixing|
|QTP17<br>|hyb_gga_xc_qtp17<br>||
|RCAM-B3LYP|hyb_gga_xc_rcam_b3lyp||
|RELPBE0|hyb_gga_xc_relpbe0||
|REVB3LYP|hyb_gga_xc_revb3lyp||
|SB98-1A|hyb_gga_xc_sb98_1a||
|SB98-1B|hyb_gga_xc_sb98_1b||
|SB98-1C|hyb_gga_xc_sb98_1C||
|SB98-2A|hyb_gga_xc_sb98_2a||
|SB98-2B|hyb_gga_xc_sb98_2b||
|SB98-2C|hyb_gga_xc_sb98_2c||
|TUNED-CAM-B3LYP|hyb_gga_xc_tuned_cam_b3lyp||
|REVPBE0|gga_x_pbe+gga_c_pbe|_κ_=1.245|
|REVPBE38|gga_x_pbe+gga_c_pbe|37.5% HFX,_κ_=1.245|
|WB97|hyb_gga_xc_wb97||
|WB97X|hyb_gga_xc_wb97x||
|WB97X-D3|hyb_gga_xc_wb97x_d3|Uses D3(0)|
|WB97X-V|hyb_gga_xc_wb97x_v|Uses VV10|
|WB97X-D3BJ|hyb_gga_xc_wb97x_v|Uses D3(BJ)|
|WB97X-D4|hyb_gga_xc_wb97x_v|Uses D4|
|WB97X-D4REV|hyb_gga_xc_wb97x_v|Uses D4 with revised parameters|
|WHPBE0|hyb_gga_xc_whpbe0||
|WP04|hyb_gga_xc_wp04||
|N12-SX|hyb_gga_x_n12_sx+gga_c_n12_sx||
|SOGGA11-X|hyb_gga_x_sogga11_x+||
||gga_c_sogga11_x||
|**Hybrid meta-GGA**|||
|B0KCIS|hyb_mgga_xc_b0kcis||
|B86B95|hyb_mgga_xc_b86b95||
|B88B95|hyb_mgga_xc_b88b95||
|B94HYB|hyb_mgga_xc_b94_hyb||
|B98|hyb_mgga_xc_b98||
|BB1K|hyb_mgga_xc_bb1k||
|BR3P86|hyb_mgga_xc_br3p86||
|COACH|hyb_mgga_xc_coach||
|EDMGGAH|hyb_mgga_xc_edmggah||
|GAS22|hyb_mgga_xc_gas22||
|LC-TMLYP|hyb_mgga_xc_lc_tmlyp||
|MPW1B95|hyb_mgga_xc_mpw1b95||
|MPW1KCIS|hyb_mgga_xc_mpw1kcis||
|MPWB1K|hyb_mgga_xc_mpwb1k||
|MPWKCIS1K|hyb_mgga_xc_mpwkcis1k||
|PBE1KCIS|hybmggaxcpbe1kcis||
|PI-M06-2X|___<br>hyb_mgga_x_pi_m06_2x+||
||mgga_c_pi_m06_2x||
|PI-M06-2X-DL|hyb_mgga_x_pi_m06_2x_dl+||
|PW6B95|mgga_c_pi_m06_2x_dl<br>hyb_mgga_xc_pw6b95||

continues on next page 

Table 3.16 – continued from previous page 

|Keyword|LibXC components|Notes|
|---|---|---|
|PW86B95|hyb_mgga_xc_pw86b95||
|PWB6K|hyb_mgga_xc_pwb6k||
|R2SCAN0|hyb_mgga_xc_r2scan0||
|R2SCAN50|hyb_mgga_xc_r2scan50||
|R2SCANH|hyb_mgga_xc_r2scanh||
|R2SCAN38|hyb_mgga_xc_r2scanh|37.5% HFX|
|REVTPSSH|hyb_mgga_xc_revtpssh||
|TPSS0|hyb_mgga_xc_tpss0||
|TPSS1KCIS|hyb_mgga_xc_tpss1kcis||
|TPSSH|hyb_mgga_xc_tpssh||
|WB97M-V|hyb_mgga_xc_wb97m_v|Uses VV10|
|WB97M-D3BJ|hyb_mgga_xc_wb97m_v|Uses D3(BJ)|
|WB97M-D4|hyb_mgga_xc_wb97m_v|Uses D4<br>|
|WB97M-D4REV|hyb_mgga_xc_wb97m_v|Uses D4 with revised parameters|
|X1B95|hyb_mgga_xc_x1b95||
|XB1K|hyb_mgga_xc_xb1k||
|M05|hyb_mgga_x_m05+mgga_c_m05||
|M052X|hyb_mgga_x_m05_2x+<br>mgga_c_m05_2x||
|M06|hyb_mgga_x_m06+mgga_c_m06||
|M062X|hyb_mgga_x_m06_2x+<br>mgga_c_m06_2x||
|M06SX|hyb_mgga_x_m06_sx+||
||mgga_c_m06_sx||
|M06-HF|hyb_mgga_x_m06_hf+<br>mgga_c_m06_hf||
|M08-HX|hyb_mgga_x_m08_hx+<br>mgga_c_m08_hx||
|M08-SO|hyb_mgga_x_m08_hx+<br>mgga_c_m08_so||
|M11|hyb_mgga_x_m11+mgga_c_m11||
|MN12-SX|hyb_mgga_x_mn12_sx+<br>mgga_c_mn12_sx||
|MN15|hyb_mgga_x_mn15+mgga_c_mn15||
|SCAN0|hyb_mgga_x_scan0+mgga_c_scan||
|CF22D|hyb_mgga_x_cf22d+mgga_c_cf22d||
|DLDF|hyb_mgga_x_dldf+mgga_c_dldf||
|REVM06|hyb_mgga_x_revm06+<br>mgga_c_revm06||
|REVM11|hyb_mgga_x_revm11+<br>mgga_c_revm11||
|wR2SCAN|hyb_mgga_x_wr2scan+<br>||
||mgga_c_r2scan||
|**Double-hybrid GGA**|||
|B2PLYP|gga_x_b88+gga_c_lyp|Custom mixing|
|B2GP-PLYP|gga_x_b88+gga_c_lyp|Custom mixing|
|B2T-PLYP|gga_x_b88+gga_c_lyp|Custom mixing|
|B2K-PLYP|gga_x_b88+gga_c_lyp|Custom mixing|
|B2NC-PLYP|gga_x_b88+gga_c_lyp|<br>Custom mixing|
|MPW2-PLYP|gga_x_mpw91+gga_c_lyp|<br>Custom mixing|
|PBE0-DH|gga_x_pbe+gga_c_pbe|Custom mixing|
|PBE0-2|gga_x_pbe+gga_c_pbe|Custom mixing|
|PBE-QIDH|gga_x_pbe+gga_c_pbe|Custom mixing|
|wB97X-2|hybggaxcwb97x|Custom mixing andExtParam’s|
|**Double-hybrid meta-**|___<br>**GGA**||

continues on next page 

Table 3.16 – continued from previous page 

|Keyword|LibXC components|Notes|
|---|---|---|
|PWPB95|gga_x_mpw91+mgga_c_bc95|Custom mixing andExtParam’s|
|DSD-PBEB95-D3|gga_x_pbe+mgga_c_bc95|Custom mixing, uses D3(BJ)|
|DSD-PBEB95-D4|gga_x_pbe+mgga_c_bc95|Custom mixing, uses D4|
|PR2SCAN50|mgga_x_r2scan+mgga_c_r2scan|Custom mixing|
|PR2SCAN69|mgga_x_r2scan+mgga_c_r2scan|Custom mixing|
|SOS1-R2SCAN0-DH|mgga_x_r2scan+mgga_c_r2scan|Custom mixing|
|SOS1-R2SCAN-CIDH|mgga_x_r2scan+mgga_c_r2scan|Custom mixing|
|SOS1-R2SCAN-QIDH|mgga_x_r2scan+mgga_c_r2scan|Custom mixing|
|SOS1-R2SCAN0-2|mgga_x_r2scan+mgga_c_r2scan|Custom mixing|

## **3.3.7 Skala Functional** 

Deep-learning-based DFT functionals have become an alternative to traditional functionals. The Skala functional, developed by Microsoft Research AI for Science is one of the best examples. 

Skala is a scalable deep-learning meta-GGA XC functional that aims to overcome the traditional trade-off between computational cost and predictive accuracy.[253] It combines a neural network architecture capable of learning nonlocal electronic representations from simple semi-local density-based features with a training strategy built on a large dataset of high-accuracy wavefunction-based energy differences (400.000 data points). This enables Skala to achieve accuracy competitive with or exceeding that of leading hybrid functionals across a broad range of maingroup chemistry (weighted total mean absolute deviation of 2.80 kcal/mol on the GMTKN55 benchmark set), while retaining the asymptotic computational scaling of semi-local DFT and enabling GPU acceleration. 

To use Skala in ORCA, the user can request it via the simple input with the following flag: 

! Skala 

or through the %method block: 

%method Method DFT Functional Skala end 

A dispersion D3 correction with BJ damping (with B3LYP parameters) is added to the final energy. 

The Skala functional is available for: 

- single point energy calculations 

- analytical gradient (geometry optimization) 

Due to the fact that the calculation of the second derivatives of the Skala functional w.r.t the different quantities (density, gradient invariants, etc) is not yet implemented in ORCA, Skala can not be currently used in combination with TRAH, analytical SCF Hessians, or excited state properties. Actually, any property/method which requires functional derivatives from 2nd order on will not work with Skala. 

ORCA uses by default the Skala1.1 version of the functional (the latest). The functional is available through the corresponding skala.fun checkpoint file, which is located with the rest of executables when downloading ORCA. Previous Skala versions, like the Skala1.0 can be used with ORCA. The user needs to download them from the corresponding website. For Skala1.0 that is https://huggingface.co/microsoft/skala-1.0, while for Skala1.1 is https: //huggingface.co/microsoft/skala-1.1. After that, the file needs to be renamed as skala.fun (for Skala1.1 nothing needs to be done as it is the default in ORCA). ORCA automatically detects which version is used, and proceeds accordingly. 

If the user wants to provide a different path for the skala.fun checkpoint file, it can be done through the %method block: 

%method Skalacheckpoint "PATH_to_the file" end 

### **Speed-up calculations with Skala** 

Skala works a bit different than other functionals, where the different functional derivatives are computed on-the-fly based on the values for the density, gradient invariants or kinetic energy density. The ORCA/Skala workflow works as follows: 

1. The quantities needed by the Skala functional on the grid are stored in files 

2. ORCA calls an executable that retrieves the files and through the checkpoint Skala file calculates the derivatives of the functional w.r.t the different quantities. The functional and derivatives are stored in output files. 

3. The output files from step 2 are processed by ORCA, which calculates then the XC potential and related quantities as done for the rest of functionals 

Steps 1 and 3 run in parallel over batches, as for any other functional. For step 2, we optimize the computational cost by using as many OpenMP threads as there are MPI processes. For a single-point or gradient calculation with PAL2, Skala is therefore called with OMP_NUM_THREADS=2. For calculations that use work-group parallelism (such as NumFreq, GOAT, or NEB), Skala is called with the value of NProcs_Group. For example, a NumFreq calculation with !PAL(4x2) spawns 4 groups of 2 workers each, so Skala is again called with OMP_NUM_THREADS=2. 

The user can also request a different number of threads to call Skala via the NThreads_Skala flag in the %method block: 

%method Nthreads_Skala 4 end 

However, this path is in general not encouraged/needed, and if chosen, the user has to make sure that the submission script accounts for the requested resources. 

Further details on parallelism can be found in _Multi-Process Calculations_ . Note also that setting the processor binding to none, as described in that section, can improve performance. 

### **Installing LibTorch** 

A big difference between the ORCA/Skala interface with respect to the usual ORCA/DFT workflow is that ORCA needs access to the libtorch library. These libraries are not distributed with the rest of the ORCA executables and must be installed separately. Although there are several LibTorch versions available, the version 2.14.1 is the one used in the compilation/testing of ORCA with Skala, so we recommend the user to stick to it. 

General information about installation and available download options can be found on the PyTorch website: https: //pytorch.org/. The easiest way, is to download a pre-built LibTorch version. For instance, for Linux with CPU support, download and extract the precompiled LibTorch 2.14.1 distribution using: 

wget https://download.pytorch.org/libtorch/cpu/libtorch-shared-with-deps-2.14. 1%2Bcpu.zip 

Afterwards, unzip the downloaded file: 

unzip 'libtorch-shared-with-deps-2.14.1+cpu.zip' 

This creates a libtorch directory containing the headers and shared libraries required by Skala. Other available distributions can be found on the LibTorch CPU download page: 

https://download.pytorch.org/libtorch/cpu/ 

Alternatively, users can compile LibTorch themselves by following the instructions on the PyTorch C++ documentation website: 

https://docs.pytorch.org/cppdocs/installing.html 

The source code and build instructions are also available on: 

https://github.com/pytorch/pytorch 

When compiling from source, one has to select version 2.14.1 and ensure that the resulting libraries are compatible with the Skala executable. 

The Skala executable was compiled with the option -D_GLIBCXX_USE_CXX11_ABI=1. Therefore, the downloaded LibTorch distribution must be compatible with this ABI setting. One has to ensure that the selected precompiled version satisfies this requirement. 

After installing LibTorch, the directory containing its shared libraries (the lib subdirectory) must be included in the LD_LIBRARY_PATH environment variable. This allows the system to locate the libraries required by Skala at runtime. Suppose LibTorch was extracted to /home/user/libtorch. The library directory would then be /home/user/ libtorch/lib. After that, from a bash shell one has to execute: 

export LD_LIBRARY_PATH="/home/user/libtorch/lib:\$LD_LIBRARY_PATH" 

From a tcsh shell, the command would be: 

setenv LD_LIBRARY_PATH "/home/user/libtorch/lib" 

In both cases, one has to replace /home/user/libtorch/lib with the actual path to the LibTorch library directory, and then one can run calculations with ORCA in combination with the Skala functional. 

