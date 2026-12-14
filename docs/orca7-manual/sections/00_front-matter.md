

**ORCA Manual** **_Release 7.0_** 

**Max-Planck-Institut für Kohlenforschung** 

**Dec 08, 2026** 

# **PREFACE** 

|**Forewor**|**d**|**i**|
|---|---|---|
|0.1|Version 7.0.0 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>i|
|**ORCA 7**|**.0 Highlights**|**iii**|
|**How to**|**Cite ORCA**|**vii**|
|**How to**|**Use This Manual**|**xi**|
|**1**<br>**Quic**|**kstart Guide**|**1**|
|1.1|About ORCA . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>1|
|1.2|Installation<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>1|
|1.3|Graphical User Interfaces (GUI) . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>2|
|1.4|<br>Running ORCA . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>3|
|1.5|<br>Hello Water! Your First ORCA Calculation . . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>4|
|1.6|General Recommendations . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>6|
|1.7|Troubleshooting Problems in ORCA . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>10|
|**2**<br>**Esse**|**ntials**|**21**|
|2.1|The Input File. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>21|
|2.2|<br>Input of Coordinates . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>27|
|2.3|Basic Calculation Settings<br>. . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>34|
|2.4|Control of Output. . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>35|
|2.5|<br>Memory Handling<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>38|
|2.6|<br>Stack Size Limit (Operating System Specific) . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>39|
|2.7|Parallel and Multi-Process Runs . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>39|
|2.8|Self-Consistent-Field (SCF)<br>. . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>45|
|2.9|<br>Basis Sets . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . .<br>70|
|2.10|Resolution-of-the-Identity (RI) . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . 107|
|2.11|Numerical Integration Grids . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . 118|
|2.12|<br>Counterpoise Corrections . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . 125|
|2.13|Relativistic Calculations<br>. . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . 132|
|2.14|Implicit Solvation . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . 143|
|2.15|Pressure Models<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . 204|
|2.16|Integral Handling . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . 211|
|2.17|The SHARK Integral Package and Task Driver<br>. . . . . . . . . . . . .|. . . . . . . . . . . . . . 223|
|2.18|SCF Stability Analysis . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . 228|
|2.19|Finite Electric Fields . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . 231|
|2.20|Fragment Specification . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . 233|
|2.21|i<br>ORCA and Symmetry<br>. . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . 252|
|2.22|Initial Guess and SCF Restart<br>. . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . 259|
|2.23|Frozen Core Options . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . 263|
|2.24|<br>CP-SCF Options . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . 265|
|2.25|Numerical Gradients . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . 267|
|2.26|GPU Acceleration<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . . . 269|

|**3**<br>**Mod**<br>3.1|**el Chemistries**<br>Wavefunction Types: RHF/RKS UHF/UKS ROHF/ROKS and More . . . . . . . . . . . .|**271**<br>. . . 271|
|---|---|---|
|3.2|, , ,<br>Hartree-Fock Theory . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 275|
|3.3|<br>Density Functional Theory (DFT)<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 276|
|3.4|<br>Dispersion Corrections . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 302|
|3.5|<br>Semiempirical Methods<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 313|
|3.6|SURFF: Simple, Universal and Robust Force Field<br>. . . . . . . . . . . . . . . . . . . . . .|. . . 323|
|3.7<br>|Composite Methods (3c Methods) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . <br>|. . . 331<br>|
|3.8|Analytic Density Functional Theory (ADFT). . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 335|
|3.9|<br>Resolution of the Identity-Random Phase Approximation (RI-RPA)<br>. . . . . . . . . . . . .|. . . 338|
|3.10|Perturbation Theory - MP2 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 341|
|3.11|Restricted Open-Shell Perturbation Theory - CSF-ROPT2. . . . . . . . . . . . . . . . . . .|. . . 370|
|3.12|<br>Coupled Cluster and CI Theories (MDCI) . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 374|
|3.13|Correlated Methods using Automatic Code Generation (AUTOCI) . . . . . . . . . . . . . .|. . . 425|
|3.14|<br>Arbitrary Order Coupled-Cluster (MRCC interface) . . . . . . . . . . . . . . . . . . . . . .|. . . 452|
|3.15|Complete and Incomplete Active Space Self-Consistent Field (CASSCF and RAS/ORMAS) .|. . . 453|
|3.16|<br>Approximate Full CI Calculations in Subspace: ICE-CI . . . . . . . . . . . . . . . . . . . .|. . . 541|
|3.17|<br>Density Matrix Renormalization Group (DMRG)<br>. . . . . . . . . . . . . . . . . . . . . . .|. . . 559|
|3.18|<br>N-Electron Valence State Perturbation Theory (NEVPT2) . . . . . . . . . . . . . . . . . . .|. . . 566|
|3.19|Complete Active Space Peturbation Theory (CASPT2 and CASPT2-K) . . . . . . . . . . . .|. . . 583|
|3.20|Linearized Adiabatic Connection (AC0) and NEVPT within Singles (NEVPTS) . . . . . . .|. . . 588|
|3.21|CASSCF and DFT . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 589|
|3.22|Multireference Configuration Interaction and Pertubation Theory (uncontracted) . . . . . . .|. . . 593|
|3.23|Multireference Equation of Motion Coupled-Cluster (MR-EOM-CC) . . . . . . . . . . . . .|. . . 649|
|3.24|Dynamic Correlation Dressed CAS (DCD-CAS) . . . . . . . . . . . . . . . . . . . . . . . .|. . . 675|
|3.25|Full Configuration Interaction<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 679|
|3.26|Molecular Mechanics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 683|
|**4**<br>**Stru**|**cture and Reactivity**|**697**|
|4.1|Geometry Optimizations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 697|
|4.2|Surface Scans . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 723|
|4.3|Transition State Searches . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 728|
|4.4|Nudged Elastic Band Method. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 736|
|4.5|Dewar–Healy–Stewart Method . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 754|
|4.6|<br>Intrinsic Reaction Coordinate. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 760|
|4.7<br>|Vibrational Frequencies<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . <br>|. . . 768<br>|
|4.8|Thermochemistry . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 774|
|4.9|Conical Intersections . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 782|
|4.10|Minimum Energy Crossing Points (MECP)<br>. . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 785|
|4.11|<br>GOAT: Global Geometry Optimization and Ensemble Generator...............|..789|
|4.12|<br>SOLVATOR: Automated Explicit Solvation . . . . . . . . . . . . . . . . . . . . . . . . . .|<br>. . . 802|
|4.13|DOCKER: Automated Docking Algorithm<br>. . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 812|
|**5**<br>**Spec**|**troscopy and Properties**|**827**|
|5.1|Population Analysis . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 827|
|5.2|<br>Natural Bond Orbital (NBO) Analysis . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 842|
|5.3|Fractional Occupation Number Weighted Density (FOD) . . . . . . . . . . . . . . . . . . .|. . . 853|
|5.4|<br>Polar Surface Area . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 859|
|5.5|Excited States Calculations . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 861|
|5.6|Excited State Dynamics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 881|
|5.7|Excited States via RPA, CIS, TD-DFT and SF-TDA . . . . . . . . . . . . . . . . . . . . . .|. . . 925|
|5.8|<br>Excited States via ROCIS and ROCIS/DFT<br>. . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 974|
|5.9|Excited States via MCRPA . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 997|
|5.10|Excited States via EOM-CCSD. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 1005|
|5.11|Excited States via STEOM-CCSD . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 1013|
|5.12|Excited States via IH-FSMR-CCSD . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 1020|
|5.13<br>5.14|Excited States via PNO-based coupled cluster . . . . . . . . . . . . . . . . . . . . . . . . . <br>Excited States via DLPNO-STEOM-CCSD . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . 1023<br>. . . 1025|

|5.15<br>5.16|One Photon Spectroscopy<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1026<br>Core-Level Spectroscopy with Coupled Cluster Methods<br>. . . . . . . . . . . . . . . . . . . . . . 1035|
|---|---|
|5.17|<br>Simulation and Fit of Vibronic Structure in Electronic Spectra, Resonance Raman Excitation Pro-<br>i|
||files and Spectra with the orca_asa Program . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1049|
|5.18|Absorption and Fluorescence Bandshapes usingORCA_ASA . . . . . . . . . . . . . . . . . . . . . 1094|
|5.19|Vibrational Spectroscopy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1101|
|5.20|Anharmonic Analysis and Vibrational Corrections using VPT2/GVPT2 andorca_vpt2 . . . . . . 1118|
|5.21|Electrical Properties<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1124|
|5.22<br>|<br>Nuclear Magnetic Resonance (NMR) Parameters . . . . . . . . . . . . . . . . . . . . . . . . . . 1136<br> <br>|
|5.23|Electron Paramagnetic Resonance (EPR) Parameters<br>. . . . . . . . . . . . . . . . . . . . . . . . 1154|
|5.24|MP2 Level Magnetic Properties<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1171|
|5.25|<br>CASSCF Linear Response Properties<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1172|
|5.26|Mössbauer Parameters . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1177|
|5.27|The Spin-Orbit Coupling Operator . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1180|
|5.28|Broken-Symmetry Wavefunctions and Exchange Couplings . . . . . . . . . . . . . . . . . . . . . 1184|
|5.29|<br>Decomposition of the Magnetic Exchange Coupling . . . . . . . . . . . . . . . . . . . . . . . . . 1187|
|5.30|Magnetic Properties Through Quasi Degenerate Perturbation Theory . . . . . . . . . . . . . . . . 1188|
|531|Magnetic Relaxation1200|
|.<br>5.32|. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . <br>Simulation of (Magnetic) Circular Dichroism and Absorption Spectra . . . . . . . . . . . . . . . . 1206|
|5.33|Interface to SINGLE_ANISO Module . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1210|
|5.34|Interface to POLY_ANISO Module . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1227|
|5.35|DeltaSCF . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1238|
|5.36|DFT/MRCI . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1252|
|5.37|Extended Transition State with Natural Orbitals for Chemical Valence (ETS-NOCV/EDA-NOCV)<br>1253|
|5.38|Local Energy Decomposition.....................................1268|
|5.39|<br>The Hartree-Fock plus London Dispersion (HFLD) Method . . . . . . . . . . . . . . . . . . . . . 1292|
|5.40|ADLD(D/NL): Atomic Decomposition of DFT-D/NL London Dispersion Energy . . . . . . . . . 1295|
|5.41|Static Ground State DFT (SGS-DFT)<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1298|
|**6**<br>**Mult**|**iscale Simulations**<br>**1313**|
|6.1|Overview on ORCA’s Multiscale Implementation<br>. . . . . . . . . . . . . . . . . . . . . . . . . . 1313|
|6.2|<br>Multiscale Simulations of molecular systems . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1325|
|6.3|CRYSTAL-QMMM<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1331|
|6.4|QM/MM via Interfaces to ORCA<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1335|
|6.5|<br>Fast Multipole Method . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1340|
|**7**<br>**Mole**|**cular Dynamics**<br>**1347**|
|7.1|_Ab initio_Molecular Dynamics<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1347|
|**8**<br>**Worl**|**kflows and Automation**<br>**1375**|
|8.1|ORCA Python Interface (OPI) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1375|
|8.2|<br>Compound . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1375|
|8.3|More Details on Compound<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1382|
|8.4|Compound Examples . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1462|
|**9**<br>**Utilit**|**ies and Visualization**<br>**1495**|
|9.1|Orbital and Density Plots . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1495|
|9.2|Utility Programs<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1504|
|9.3|orca_2json . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1596|
|9.4|Property File . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1618|
|**10 Arch**|**itecture of ORCA**<br>**1709**|
|10.1|Components of ORCA . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1709|
|10.2|<br>The Architecture of ORCA . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1710|
|10.3|Units and Conversion Factors . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1714|
|**A Deta**|**iled Change Log**<br>**1715**|
|A.1|New Features . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1715|
|A.2|<br>Improvements. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1721|

|A.3|Changes to Defaults. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . 1723|
|---|---|---|
|A.4|Bug Fixes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . 1723|
|**B**<br>**Publ**|**ications Related to ORCA**|**1727**|
|B.1|Method development . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . 1727|
|B.2|Relevant Applications, Benchmarks and Reviews<br>. . . . . . . . . . . . . .|. . . . . . . . . . . . 1733|
|B.3|Classification by Topic . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . 1739|
|B.4|Applications that make use of or include the following . . . . . . . . . . . .|. . . . . . . . . . . . 1754|
|B.5|Reviews of interest . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|. . . . . . . . . . . . 1762|
|**C Glos**|**sary**|**1765**|
|**Bibliogr**|**aphy**|**1771**|

**- An** **_ab initio_ , DFT and semiempirical SCF-MO package -** 

### **Version 7.0** 

_Design and Scientific Directorship:_ **Frank Neese** _Technical Directorship:_ **Frank Wennmohs** 

Max-Planck-Institut für Kohlenforschung Kaiser-Wilhelm-Platz 1, 45470 Mülheim a. d. Ruhr, Germany department-mts@kofo.mpg.de 

_With contributions from:_ 

### _MPI für Kohlenforschung:_ 

Ahmet Altun, Daniel Aravena, Michael Atanasov, Alexander A. Auer, Ute Becker, Giovanni Bistoni, Markus Bursch, Dmytro Bykov, Marcos Casanova-Páez, Vijay G. Chilkuri, Pauline Colinet, Dipayan Datta, Achintya Kumar Dutta, Nicolas Foglia, Dmitry Ganyushin, Miquel Garcia-Rates, Tiago L. C. Gouveia, Yang Guo, Andreas Hansen, Ingolf Harden, Benjamin Helmich-Paris, Lee Huntington, Róbert Izsák, Riya Kayal, Emily Kempfer, Christian Kollmar, Axel Koslowski, Simone Kossmann, Lucas Lang, Marvin Lechner, Spencer Leger, Dagmar Lenk, Dimitrios G. Liakos, Dimitrios Manganas, Soubhik Mondal, Dimitrios A. Pantazis, Anastasios Papadopoulos, Taras Petrenko, Petra Pikulová, Peter Pinski, Shashank V. Rao, Christoph Reimann, Marius Retegan, Christoph Riplinger, Michael Roemelt, Masaaki Saitow, Barbara Sandhöfer, Yorick L. A. Schmerwitz, Kantharuban Sivalingam, Bernardo de Souza, Georgi L. Stoychev, Van Anh Tran, Mihkel Ugandi, Willem Van den Heuvel, Zikuan Wang, Hang Xu 

### _FACCTs GmbH:_ 

Markus Bursch, Nicolas Foglia, Miquel Garcia-Rates, Ingolf Harden, Benjamin Helmich-Paris, Hagen Neugebauer, Mustafa C. Ozdemir, Anastasios Papadopoulos, Christoph Plett, Gianluca Regni, Christoph Riplinger, Bernardo de Souza, Pit Steinbach, Georgi L. Stoychev 

### _Other institutions:_ 

Vilhjálmur Åsgeirsson, Christoph Bannwarth, Giovanni Bistoni, Martin Brehm, Ronald Cardenas, Garnet Chan, Martina Colucci, Sebastian Ehlert, Robin Feldmann (Reiher group), Marvin Friede, Lars Goerigk, Stefan Grimme, Waldemar Hujo, Mihály Kállay, Holger Kruse, Marcel Müller, Jiri Pittner, Philipp Pracht, Gianluca Regni, Kalman Szenes (Reiher group), Liviu Ungur, Edward Valeev, Lukas Wittmann 

_Additional contributions to the manual from:_ 

Wolfgang Schneider, Gregor Giesen, Johannes Grün 

**PREFACE** 

**PREFACE** 

# **FOREWORD** 

# **0.1 Version 7.0.0** 

On June 17th, 2025, a little less than 18 months ago, we released ORCA 6.1. When ORCA 6 was released on July 1st, 2024, following the monumental rewrite of the program, we promised that the new and much more streamlined infrastructure would allow us to develop the program at a pace that had not been possible before. ORCA 6.1 gave a first indication of what this would mean in practice. With ORCA 7, I think we can safely say that the enormous effort that went into ORCA 6 has paid off. ORCA 7 is a much larger and more comprehensive release, and we are incredibly proud to present to you what is, in our view, by far the most efficient and most powerful version of the program that we have ever created. 

ORCA has grown enormously in popularity since the release of ORCA 6. The number of registered academic users has been growing roughly quadratically with time for several years and, at the time of writing, has surpassed 150000. Likewise, FACCTs has been remarkably successful in the commercial market, with more than 80 companies having licensed ORCA, among them some of the largest players in the pharmaceutical, chemical, materials, and software industries. These are numbers that I could not remotely have imagined when I started writing ORCA some 30 years ago. The enthusiasm of the user community is a tremendous source of motivation for us to continue pushing the boundaries of what is possible with quantum chemistry and, more generally, with theoretical chemistry. Our aim is to provide our users with tools that are easy to use, make accurate predictions and offer state-of-the-art performance. We want ORCA to act as a bridge between the world of practising chemists, biochemists, materials scientists and spectroscopists (to name just a few of our user groups) and the quantum world governed by the first principles of physics. It is particularly rewarding when the results of a calculation not only help to understand the outcome of an experiment but give rise to new ideas and, ultimately, inspire new experiments. In ORCA 7, we have continued to invest heavily in the computational infrastructure. This has led to significant speedups for many of the “bread and butter” tasks of computational chemistry, such as the calculation of structures, energies, vibrational frequencies, spectra and reaction paths with density functional theory or correlated wavefunction methods. Many calculations now run 20-30% faster, some even 50-60% faster than before. We consider this substantial progress for a program that already enjoys a reputation for being highly efficient. Among the many developments in ORCA 7 are faster integrals, a greatly enhanced RI-JK infrastructure, analytic RI-JK Hessians, a highly efficient implementation of _RPAC_ (and the sigma functional) and a new linear-scaling approximation to the Coulomb term ( _COS-BUPO/J_ ). The full list of new features can be found in the changelog. 

A major highlight of ORCA 7 is the _SURFF_ force field developed by Bernardo de Souza at FACCTs. SURFF integrates smoothly with ORCA, combines high accuracy with excellent computational efficiency and allows us to deal with systems of millions of atoms. Perhaps even more exciting are the possibilities that arise from using SURFF in conjunction with other parts of ORCA, such as _QM/MM_ , _molecular dynamics_ , _GOAT_ , _DOCKER_ and _SOLVATOR_ . 

We have also spent considerable effort on improving the interoperability of ORCA. The _JSON_ interface, the compound functionality and the property files have all been further enhanced. In addition, we have connected ORCA to a number of exciting external developments, including Microsoft’s _Skala_ functional and _NVIDIA’s cuEST library_ . With the latter, ORCA can already perform spectacularly efficient Hartree-Fock and DFT energy and gradient calculations on NVIDIA GPUs. This is, of course, only the prelude to more extensive GPU support in future versions of ORCA. 

Creating ORCA 7 was a tour de force. Much of the work that goes into an ORCA release is not immediately apparent to the users of the program. What gives me enormous pleasure is to see how much joy there is in the teams despite the humungous amount of work involved. I consider it a great privilege to work with so many highly talented people who are so passionate for this project. My heartfelt thanks go to all members of the development teams at the MaxPlanck-Institut für Kohlenforschung and at FACCTs, as well as to our many collaborators around the world, for their skill, their creativity, their dedication and, not least, their patience in making ORCA 7 a reality. 

To you, the ORCA community, thank you very much for your loyalty to the project and for your continuing enthusiasm! We hope that something of the joy that went into creating ORCA 7 will come across when you work with it. Above all, we hope that it will help you do great science. Now it is your turn - enjoy ORCA 7! 

Frank Neese 

On behalf of the ORCA development teams 

December 4th, 2026 

# **ORCA 7.0 HIGHLIGHTS** 

- **_SURFF_** 

   - Simple, Universal and Robust Force Field, fully integrated with GOAT, DOCKER, SOLVATOR, MD and QM/SURFF. 

- **_SCF_** 

   - New _SCF solvers_ : SmartSCF, SmartSCF(AH) and SmartSCF(BFGS). 

   - New _RIJK_ machinery with improved performance for energies, gradients and response properties, including generally contracted basis sets. 

   - Analytical SCF Hessians using RIJK for RHF/UHF references, including support for range-separated functionals. 

   - _RI-transformed MO integrals (RITrafo)_ : optional four-index and three-index representations for efficient CIS/TD-DFT, CP-SCF and stability calculations. 

   - Extended _ROHF stability analysis_ , including RIJK and transformed-integral variants. 

   - New _COS-BUPO/J_ linearly scaling, semi-numerical chain-of-spheres method for the Coulomb interaction in Hartree–Fock and DFT. 

- **_GPU Acceleration_** 

   - NVIDIA cuEST acceleration for RIJK. 

- **_DeltaSCF_** 

   - Transition density matrices between nonorthogonal DeltaSCF states. 

   - Transition dipole moments and corresponding oscillator strengths in the dipole-length representation. 

   - Generalized Mulliken–Hush diabatic couplings. 

   - Gradient-expansion and Davidson-update preconditioners. 

   - _AutoDeltaSCF_ for automated excited-state spectra with restricted open-shell and unrestricted references, including optional spin purification. 

- **_CIS/TD-DFT_** 

   - _Analytical excited-state Hessians_ in the Tamm–Dancoff approximation for HF and DFT, including CPCM. 

   - _General ROHF CIS/TDA and RPA_ implementations. 

- **_RI-RPA_** 

   - RI-RPA with KS and HF reference orbitals: relaxed densities and analytical gradients. 

   - RI-RPA with Görling’s sigma-functionals: energies, relaxed densities and analytical gradients. 

   - RI-RPA with implicit solvation (CPCM and SMD): energies, relaxed densities and analytical gradients. 

   - RI-RPA with _ADFT_ reference orbitals: energies, relaxed densities and analytical gradients. 

- **_RIJKMP2_** 

   - Dedicated RIJK-MP2 and spin-component-scaled MP2 implementation based on RI-JK reference states, with substantial speedups 

   - Energies and analytical gradients, with or without frozen core, for RHF, UHF and high-spin ROHF references; CPCM support. 

   - Orbital-optimized RIJK-MP2 with several optimization strategies, and applications in double-hybrid DFT. 

- **_CSF-ROPT2_** 

   - Second-order restricted open-shell perturbation theory for arbitrary CSF-ROHF reference wavefunctions. 

- **_AUTOCI_** 

   - Renormalized internally contracted multireference coupled-cluster theory (RIC-MRCC). 

   - Magnetic properties and quasi-degenerate perturbation theory using energies from multireference methods (g-tensors, zero-field splitting and related properties). 

   - NEVPTX: arbitrary-order NEVPT(SD) correction. 

   - RHF/UHF-CC2 and CC3 analytical gradients. 

   - RHF/UHF-CC2 and CC3 second-order response (polarizabilities, NMR shieldings, EPR g-tensors, orbital hyperfine contributions and related properties). 

   - CC EPR g-tensors based on a common gauge origin and unrelaxed densities. 

   - Exact two-electron contribution to the CC EPR g-tensor PSO term, in addition to SOMF and effectivenuclear-charge approximations. 

   - Nuclear-orbit contribution to the CC EPR A-tensor (hyperfine coupling). 

   - Spin-spin contribution to the CC EPR D-tensor (zero-field splitting). 

   - CCSD NMR J-coupling (Fermi-contact contribution). 

   - EOM-CCSD: 

      - ∗RHF and UHF AUTOCI-EOMCCSD energies and gradients. 

      - ∗Absorption intensities through the OPS interface. 

      - ∗Root tracking for excited-state geometry optimization. 

- **_SHARK Integral Engine_** 

   - New _Obara–Saika/native hybrid integral engine_ with automatic selection of the more efficient algorithm for individual four-center integral batches. 

   - _COSX26_ : an alternative exchange implementation integrated into SHARK, offering speedups for suitable calculations. 

   - Substantially improved _analytical ECP integrals_ , including energies, gradients, explicit Hessian contributions, geometric CP-SCF right-hand sides and magnetic-field derivatives. 

- **Properties** 

   - _Electronic magnetizabilities_ for HF and DFT, including GGA, hybrid and gauge-invariant meta-GGA functionals, CPCM, ECPs and point charges. 

   - Unified _SOMF spin-orbit operator_ , including RIJK and RIJCOSX implementations, with the integral approximation selected consistently with the SCF treatment by default. 

   - The default common gauge origin for EPR g-tensors is now the center of spin density. 

   - _Polar surface area (PSA)_ . 

   - SCF linear response: SOC0 treatment of the second-order hyperfine A-tensor contribution (default), with the conventional treatment also available. 

   - Analytical gradients of isotropic Fermi-contact and spin-dipole hyperfine couplings for HF and DFT. 

   - QDPT and magnetic properties: 

      - ∗Support for FIC-NEVPT2, FIC-NEVPT3, FIC-NEVPT4(SD), FIC-MRCI and related multireference correlation methods. 

      - ∗ _g-tensors, zero-field splitting, magnetization, magnetic susceptibility and magnetic circular dichroism_ within the unified QDPT framework. 

   - _Dynamic polarizabilities_ with dipole–quadrupole and quadrupole–quadrupole electric perturbations. 

   - Improved Raman polarizability gradients, including XC-grid point and grid-weight derivatives. 

- **_Basis Sets_** 

   - SIGMA basis sets. 

   - Grimme’s non-adaptive qavg-vSZPs minimal basis set. 

   - New _basis-set families developed for ORCA_ , available for nonrelativistic and scalar-relativistic Hamiltonians: 

      - ∗ GARC-ANO(n): large ANO basis sets, n = 1–5. 

      - ∗ GARC-nZ: smaller def2-based ANOs (n = SZ, DZ, TZ, QZ). 

      - ∗ PARC-nZVP (n = D, T, Q): ANO essential part with uncontracted, extended primitive polarization sets. 

      - ∗ adef2-nZVP (n = D, T, Q): recontracted def2 bases, with diffuse and core-polarization extensions where available. 

      - ∗ EP-VnZ (n = D, T, Q): extended polarization with an adef2 essential space and PARC polarization; a recommended balanced choice. 

      - ∗ ccano-nZ: ANO basis sets based on correlation-consistent primitives. 

      - ∗ acc-pVnZ: ANO essential space with cc-pVnZ polarization functions; augmented and core-valence extensions where available. 

- **_DFT_** 

   - Microsoft’s _Skala_ functional. 

   - _LibXC_ 7.1.2 with COACH, LAK, SSB, CF22D, FX175-WPBE and many more functionals. 

- **_Solvation_** 

   - openCOSMO-RS _sigma profiles_ . 

   - _MOIST_ : Modular and Open-source Implicit Solvation Toolkit. 

- **_CASSCF_** 

   - MRPT2: linearized adiabatic connection (AC0) and NEVPTS, including ICE-SCF references; FCIDUMP export. 

   - Expanded _CASSCF and ICE-SCF linear response_ , including additional CI solvers and Pople, DIIS, conjugate-gradient and Davidson response solvers. 

- **_CrystalPrep_** 

   - Complete rewrite with improved robustness, performance, automatic region assignment and other new features. 

- **_DHS_** 

   - New method to locate first-order saddle points based on Dewar–Healy–Stewart ideas. 

- **_DLPNO-CCSD(T)_** 

   - New higher-accuracy presets: NormalPNO/2026 and TightPNO/2026. 

- **Energy Decomposition** 

   - BSSE correction for _EDA-NOCV_ . 

   - Atomic Decomposition of London Dispersion (EDA-ADLD). 

   - ADLD for nonlocal functionals ( _ADLD(NL)_ ). 

   - _Open-shell CovaLED_ . 

- **_External Methods_** 

   - ExtOpt interface to analytical Hessians. 

   - External/QM2 and External/MM gradients with electrostatic embedding. 

- **Geometry Input** 

Support for _MOL/SDF_ file formats and improved PDB file storage performance. 

- **Geometry Optimizations and Scans** 

   - _Generalized internal/redundant coordinates_ . 

- **_IRC_** 

   - Improved IRC with mass-weighted coordinates, LQA and Bulirsch–Stoer corrector steps, and new Hessian update methods. 

- **_MDCI_** 

**–** UHF IP-EOM-DLPNO. 

- **Periodic Boundary Conditions for MM** 

   - Smooth particle-mesh Ewald algorithm for _periodic boundary conditions_ . 

For a detailed change log of ORCA 7.0, please see the _detailed change log_ . 

# **HOW TO CITE ORCA** 

As ORCA is, and will always, be free for academic use, the people behind ORCA rely on being cited for their hard work developing it and making it the useful tool it actually is. Therefore, we kindly ask you to not only cite the actual generic ORCA reference of the used version but also the individual works relevant to the methods used in your ORCA calculations. To identify these more easily, we added an automated printout to ORCA 6 that provides you with recommendations. 

The generic reference for ORCA is: 

Neese, F. _The ORCA program system Wiley Interdiscip. Rev.: Comput. Mol. Sci._ , **2012** , _2_ , _1_ , 73–78 (DOI: 10.1002/wcms.81) 

### **BibTeX:** 

@article{ORCA, author = {Neese,F.}, title = {The ORCA program system}, journal = {Wiley Interdiscip. Rev. Comput. Mol. Sci.}, volume = {2}, number = {1}, pages = {73-78}, DOI = {10.1002/wcms.81}, year = {2012}, } 

The current update for ORCA 6 is: 

Neese, F. _Software update: the ORCA program system – Version 6.0 Wiley Interdiscip. Rev.: Comput. Mol. Sci._ , **2025** , _15_ , _2_ , e70019 (DOI: 10.1002/wcms.70019) 

### **BibTeX:** 

@article{ORCA6, author = {Neese, Frank}, title = {Software Update: The ORCA Program System—Version 6.0}, journal = {Wiley Interdiscip. Rev. Comput. Mol. Sci.}, volume = {15}, number = {2}, pages = {e70019}, doi = {10.1002/wcms.70019}, year = {2025} } 

Beside these ORCA provides you with a detailed list of recommended citations at the end of any ORCA run. For example for the input 

! PBE CPCM(Water) *XYZFILE 0 1 structure.xyz 

the end of the output will look like: 

-------------------------------SUGGESTED CITATIONS FOR THIS RUN -------------------------------Below you find a list of papers that are relevant to this ORCA run We neither can nor want to force you to cite these papers, but we appreciate if you do You receive ORCA, which is the product of decades of hard work by many enthusiastic␣ 

_�→_ individuals, for free The only thing we kindly ask in return is that you cite our papers, We deeply appreciate it, if you show your appreciation for ORCA by not just citing the␣ _�→_ generic ORCA reference. 

Please note that relegating all ORCA citations to the supporting information does *not* help␣ _�→_ us. SI sections are not indexed - citations you put there will not count into any citation␣ _�→_ statistics But we need these citations in order to attract the funding resources that allow us to do␣ _�→_ what we are doing 

Therefore, if you are a happy ORCA user, please consider citing a few of the papers listed␣ _�→_ below in the main body of your paper 

In addition to the list printed below, the program has created the file orca.bibtex that␣ _�→_ contains the list in bibtex format You can import this file easily into all common literature databanks and citation aid␣ _�→_ programs 

List of essential papers. We consider these as the minimum necessary citations 

1. Neese,F. Software update: the ORCA program system, version 6.0 WIRES Comput. Molec. Sci., 2025 15(2) e70019 doi.org/10.1002/wcms.70019 

List of papers to cite with high priority. The work reported in these papers was absolutely necessary for this run to complete. Our perspective: the developers of density functionals and basis sets usually get cited in␣ _�→_ chemistry papers Good! But without the algorithms to do something with them, the functionals or basis sets␣ _�→_ would not do anything. Hence, in our opinion, the algorithm design and method developments papers are equally␣ _�→_ worthy of getting cited 1. Neese,F. An improvement of the resolution of the identity approximation for the formation of the␣ _�→_ Coulomb matrix J. Comp. Chem., 2003 24(14)1740-1747 doi.org/10.1002/jcc.10318 2. Garcia-Rates,M.; Neese,F. Effect of the Solute Cavity on the Solvation Energy and its Derivatives within the␣ _�→_ Framework of the Gaussian Charge Scheme J. Comput. Chem., 2020 41 922-939 doi.org/10.1002/jcc.26139 3. Neese,F. The SHARK Integral Generation and Digestion System J. Comp. Chem., 2022 1-16 doi.org/10.1002/jcc.26942 List of suggested additional citations. These are papers that are important in the _�→_ 'surrounding' of of this run, or papers that preceded the highly important papers. If you like your results␣ _�→_ we are grateful for a citation. 1. Neese,F. The ORCA program system WIRES Comput. Molec. Sci., 2012 2(1)73-78 doi.org/10.1002/wcms.81 

2. Neese,F. Software update: the ORCA program system, version 4.0 WIRES Comput. Molec. Sci., 2018 8(1)1-6 doi.org/10.1002/wcms.1327 

3. Neese,F.; Wennmohs,F.; Becker,U.; Riplinger,C. The ORCA quantum chemistry program package J. Chem. Phys., 2020 152 Art. No. L224108 doi.org/10.1063/5.0004608 

List of optional additional citations 

1. Neese,F. Approximate second-order SCF convergence for spin unrestricted wavefunctions Chem. Phys. Lett., 2000 325(1-3)93-98 doi.org/10.1016/s0009-2614(00)00662-x 

Here you see, that even a simple single point calculation in implicit water makes use of various methods that may not be obvious at first glance but may be cited. For example ORCA uses an improved CPCM treatment that should be cited as: 

3. Garcia-Rates,M.; Neese,F. Effect of the Solute Cavity on the Solvation Energy and its Derivatives within the␣ _�→_ Framework of the Gaussian Charge Scheme J. Comput. Chem., 2020 41 922-939 doi.org/10.1002/jcc.26139 

For convenience, ORCA further provides a .bibtex file that contains BibTeX entries that can easily be exported to any reference manager or your LaTeX bibliography. 

# **HOW TO USE THIS MANUAL** 

The ORCA manual has been growing for decades and all developers take great care to document and describe all features or ORCA as good as they can. From ORCA 6.0 to ORCA 6.1 this manual has undergone a major restructuring. What you are looking at has been and is a huge team effort and should meet the needs of absolute beginners with little theory background as well as the requirements of experienced developers. 

� **Help us with your feedback** 

With the initial restructuring of the manual for ORCA 6.1, we made substantial changes that hopefully improve the readbility and general quality of the manual. However, this was only the beginning and we are glad to hear any constructive feedback from you via the ORCA forum on how to improve further future. 

The new structure starts with a _quickstart guide_ and a _guideline for installation_ that should get everyone started. The overall structure is ordered such that we first summarize the _essential elements of ORCA_ that a user needs to know when perfoming standard calcuations like _how to structure the input_ , which _basis sets_ and algorithms are available etc. Next, we outline the available _electronic structure approaches_ that can be used to compute energies, structures and properties ranging from _Hartree-Fock_ and _DFT_ to high level ab-initio methods. The next chapter focuses on _structure and reactivity_ and includes all approaches to optimize _geometries_ , find _transition states_ and compute relative (free) energies in various settings. _Molecular spectroscopy and properties_ includes everything that can be computed once a structure has been established and ranges from density and wavefunction analysis to ground- and excited state properties up to complex higher order properties like, for example, _MCD_ . The last few sections deal with important features for complex tasks like running _molecular dynamics_ , _multiscale approaches_ or orchestrating _automated workflows with ORCA_ using, e.g., the _compound_ script language. Last but not least we have notes on important [utilities] that can be used for post-processing and some technical notes on the _ORCA architecture_ . 

Most sections will start with a short outline of the theory with references and some simple examples to get you started, further details like keyword lists and advanced examples are typically found later on in the sections. 

We hope that you will find the manual useful and would be very happy if you give feedback online in the ORCA forum. 

**CHAPTER ONE** 

# **QUICKSTART GUIDE** 

