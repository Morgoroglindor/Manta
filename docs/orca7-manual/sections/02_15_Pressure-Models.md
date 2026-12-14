# **2.15 Pressure Models** 

ORCA provides two models to simulate hydrostatic pressure applied on a molecular cavity: 

- **_pressure–volume work_** (pV) of the cavity, and 

- **_GOSTSHYP_** , which compresses the electron density with Gaussian potentials on the cavity surface. 

Both are components of MOIST [151] (Section _MOIST Solvation_ ). Their energies are added to the gas phase energy _E_ 0 of the molecule, together with those of any other MOIST component, such as a continuum solvation model: 

<!-- Start of picture text -->
E tot =  E 0 +  EpV +  E GOSTSHYP (+  E solv) . (2.122)<br><!-- End of picture text -->

High pressure changes molecular properties such as energies and geometries (e.g., [14]helicene in Fig. 2.20), and thus also reactivity and spectra. 

#### 1 GPa 

10 GPa 25 GPa 

Fig. 2.20: [14]Helicene at pressures of 1, 10 and 25 GPa, computed with NATIVE-GFN2-xTB and the pV model. 

High pressure simulations can also be used to study reactions under pressure, for example a pressure-induced Diels– Alder reaction in Fig. 2.21. With the Isodensity-DROP cavity (see _Choice of Cavity for Pressure Models_ ), such simulations also give pressure-dependent molecular volumes. 

(a) p = 0.4 GPa, V = 42.5 Å³ 

(b) p = 25.6 GPa, V = 34.3 Å³ 

(c) p = 51.2 GPa, V = 28.3 Å³ 

Fig. 2.21: Pressure-induced Diels–Alder reaction simulated with GOSTSHYP and the Isodensity-DROP cavity. The figure shows the geometries surrounded by the Isodensity-DROP cavity along the reaction path for three applied pressures _p_ , with the associated cavity volumes _V_ . 

## **2.15.1 Quick Start** 

The pressure is given with the keyword, in GPa or in bar; a unit is required: 

! wr2SCAN D4 def2-TZVP GOSTSHYP(10GPa) Opt # gas phase under 10 GPa ! Native-GFN2-xTB PV(1000bar) Opt # pressure-volume work at 0.1 GPa ! wr2SCAN D4 def2-TZVP IEFPCM(water) PV(1GPa) GOSTSHYP(1GPa) Opt 

Each keyword alone describes a molecule under pressure in the gas phase; no continuum model is needed. pV and GOSTSHYP can be combined with each other and with any MOIST continuum model, so that solvation and pressure are described on the same cavity (Section _Combining pV, GOSTSHYP and Continuum Models_ ). Both work with all MOIST cavities, although not all are recommended for GOSTSHYP (Section _Choice of Cavity for Pressure Models_ ). Analytic gradients for geometry optimizations under pressure are available for all cavities; the MT reference surfaces are limited to single points. 

In the %moist block, the pressure is given in GPa, either for both models at once with Pressure or for each model with PV_Pressure and GOSTSHYP_Pressure. These values override those of the keyword line: 

! wr2SCAN D4 def2-TZVP Opt %moist Do_PV true Do_GOSTSHYP true Pressure 2.0 # GPa, for pV and GOSTSHYP # PV_Pressure 2.0 # GPa, pV only # GOSTSHYP_Pressure 2.0 # GPa, GOSTSHYP only end 

As for all MOIST calculations, the default SvdW-DROP cavity is used unless another one is requested (Section _Cavities_ ). For pressure models, especially GOSTSHYP, the cavity is a crucial consideration, see _Choice of Cavity for Pressure Models_ . 

### � **pV or GOSTSHYP?** 

Choose pV if the main interest is the effect of pressure on the structure, e.g., geometries, conformer and reaction energies, or molecular volumes. It is the simpler and faster model, adds almost no cost on a static cavity, and is therefore well suited for very large systems and semiempirical methods such as GFN2-xTB; on the IsodensityDROP cavity, pV also compresses the electron density at only a small increase in computational cost. 

Choose GOSTSHYP if the electronic structure itself is of interest, e.g., orbital energies, gaps or spectra under pressure, since it acts directly on the electron density. It is more sensitive to the cavity and should be used with the SvdW-DROP or Isodensity-DROP cavity. It can also be beneficial to combine both models (Section _Combining pV, GOSTSHYP and Continuum Models_ ). 

## **2.15.2 Pressure–Volume Work (pV)** 

Fig. 2.22: pV pressure applied to an Isodensity-DROP cavity. 

The pV model [193, 194] adds the work of the applied pressure _p_ on the cavity volume _V_ , 

<!-- Start of picture text -->
EpV =  p V,<br><!-- End of picture text -->

<!-- Start of picture text -->
(2.123)<br><!-- End of picture text -->

which makes the total energy an enthalpy-like quantity. From the surface of the cavity, the volume follows from the divergence theorem, _V_ = 3<sup><u>1</u></sup> � _i_<sup>_ai_(</sup><sup>**r**</sup><sup>_i −_</sup><sup>**c**)</sup><sup>_·_</sup><sup>**n**</sup><sup>_i_, with the areas</sup><sup>_ai_, positions</sup><sup>**r**</sup><sup>_i_and normals</sup><sup>**n**</sup><sup>_i_of the surface points,</sup> measured from the nuclear centroid **c** . 

On a cavity built from atomic radii (e.g., SvdW-DROP, iSwiG), the volume depends on the nuclear positions only. pV then acts on the geometry and generally favors compact structures, but does _not_ change the electronic structure at a fixed geometry. Since it needs only the cavity surface and no integrals over the density, its cost is negligible compared to the SCF, which makes pV the method of choice for large systems and for cost-effective methods such as GFN2-xTB. Using the Isodensity-DROP cavity, the volume depends on the electron density, and pV also compresses the density; the energy is fully variational and enters the Fock matrix. This is a significant advantage and additionally allows for pressure-dependent molecular volumes. Analytic gradients are available for all cavities; the MT reference surfaces are limited to single points. 

! wr2SCAN D4 def2-TZVP PV(1GPa) ISODENSITY Opt 

For a cavity from atomic radii, the cavity volume is printed with the cavity during the MOIST setup. For the Isodensity-DROP cavity, the final volume is printed after SCF convergence: 

------------MOIST SUMMARY 

Isodensity cavity results (at converged density):: Grid points ... 851 Surface area ... 413.8310 Bohr^2 Volume ... 645.6424 Bohr^3 

## **2.15.3 GOSTSHYP** 

Fig. 2.23: GOSTSHYP pressure applied to an Isodensity-DROP cavity. 

Gaussians On Surface Tesserae Simulate HYdrostatic Pressure (GOSTSHYP) [195, 196] is a more sophisticated pressure model and applies the pressure directly to the electron density. Each surface point _i_ of the cavity, with position **c** _i_ , area _ai_ and outward normal **n** _i_ , carries a normalized Gaussian potential 

<!-- Start of picture text -->
Gi ( r ) = e −ωi| r − c i| 2 , ωi = π  ln 2 . (2.124)<br>� ωπi �3/2 ai<br><!-- End of picture text -->

Its amplitude _pi_ is chosen so that the force on the density along the normal equals the applied pressure _p_ on the area _ai_ . With the normal-gradient trace _fi_ = � _ρ_ **n** _i · ∇Gi_ d **r** , the amplitude is defined as 

<!-- Start of picture text -->
pi = p ai . (2.125)<br>fi<br><!-- End of picture text -->

The energy is then given by the amplitudes and the overlap _gi_ = � _ρ Gi_ d **r** as 

<!-- Start of picture text -->
E GOSTSHYP = � pi gi. (2.126)<br>i<br><!-- End of picture text -->

Since the amplitudes depend on the density, GOSTSHYP enters the Fock matrix and the analytic gradients through both moments ( _g_ and _f_ ). GOSTSHYP compresses the electron density and, through it, the geometry, and thus also captures the electronic effects of pressure, such as shifts of orbital energies, gaps and spectra. 

- ! wr2SCAN D4 def2-TZVP GOSTSHYP(50GPa) Opt 

On the Isodensity-DROP cavity, GOSTSHYP compresses the electron density and thus the cavity. This directly yields pressure-dependent molecular volumes (Fig. 2.24). For H<sup>+</sup> 2<sup>, these volumes agree well with those of the spherical-box</sup> model at the same pressures [178, 197], although they depend on the chosen isodensity value _ρ_ iso. 

> ! HF cc-pV5Z GOSTSHYP(100GPa) ISODENSITY Opt 

(a) SCF at 100 GPa: the pressure compresses the electron density and thus the cavity; surface points colored by their contribution to the GOSTSHYP energy 

(b) Total energy and cavity volume against the applied pressure, with the geometry optimized at every pressure, for three isodensity values ρ_iso (Isodensity-DROP, ρ-DROP) and three reference models 

Fig. 2.24: H<sup>+</sup> 2<sup>under pressure with GOSTSHYP on the Isodensity-DROP cavity (HF/cc-pV5Z). The reference models</sup> in (b) are GOSTSHYP on a van der Waals cavity [198], HCFF [199] and the spherical-box model [197]. 

The choice of cavity is crucial for GOSTSHYP (see _Choice of Cavity for Pressure Models_ ). If a significant part of the electron density lies outside the cavity, or the cavity has crevices that cut into the molecule, negative pressure amplitudes ( _pi <_ 0) can occur. Such points are kept, and ORCA prints a warning in every SCF iteration with their number: 

------------------------------------------D-I-I-S-----------------------------------------Iteration Energy (Eh) Delta-E RMSDP MaxDP DIISErr Damp Time(sec) ------------------------------------------------------------------------------------------[Warning] GOSTSHYP: 9 negative pressure amplitudes; 0 suppressed 1 -20.9077781746763272 0.00e+00 1.16e-02 1.48e-01 5.25e-01 0.700 0.3 [Warning] GOSTSHYP: 8 negative pressure amplitudes; 0 suppressed 2 -20.8715180740982582 3.63e-02 3.97e-03 5.19e-02 8.90e-02 0.700 0.3 

Negative amplitudes destabilize the SCF and can lead to crashes or non-convergence. A smooth cavity (SvdW-DROP, the default) reduces them, and the Isodensity-DROP cavity eliminates them by construction. If they persist on static cavities, removing the surface points of small weight can help in some cases: these points carry narrow Gaussians and often sit in crevices, so raising the pruning level, e.g. WLeb_Prune 4 in %drop (Section _The DROP Construction_ ), removes them smoothly. On the iSwiG cavity, the switching cutoffs Cut_A and Cut_F in %iswig remove such points, at the price of a discontinuous potential energy surface (Section _iSwiG_ ). 

! wr2SCAN D4 def2-TZVP GOSTSHYP(50GPa) Opt %moist %drop WLeb_Prune 4 # remove small-weight surface points (default: 2) end end 

💡 **Tip** 

**If the SCF oscillates or does not converge with GOSTSHYP** , the following SCF settings can help: 

SlowConv or VerySlowConv for stronger damping (Section _Table of Convergence Tolerances_ ), and a lower DirectResetFreq, which performs a full Fock matrix build every _n_ iterations instead of incremental updates, with 1 in every iteration (Section _Integral Handling_ ). Switching off SOSCF with NoSOSCF (Section _SOSCF_ ) can also help in many cases. With these settings, the SCF can take more iterations, so the maximum number of SCF cycles may be raised as well: 

! wr2SCAN D4 def2-TZVP GOSTSHYP(50GPa) VerySlowConv NoSOSCF 

%scf DirectResetFreq 1 MaxIter 250 end 

In the ORCA implementation, small traces are smoothly regularized and very narrow Gaussians are also removed smoothly. The number of points with a negative amplitude and the number of points switched off because of a too narrow Gaussian are also given in the header of the basename.gostshyp file, which lists for every surface point its Gaussian, the density moments _gi_ and _fi_ , the amplitude and its contributions to the energy and the volume (Section _Output and Files_ ). 

**Example: basename.gostshyp output of GOSTSHYP on the Isodensity-DROP cavity** ; the file is shortened to the first surface point. 

13 # Number of atoms 1223 # Number of surface points 13 # MOIST cavity (Isodensity-DROP) 26 # MOIST radii (GAUSS) 3 # Print level 10.000000000 # GOSTSHYP pressure (GPa) 3.398930921743e-04 # GOSTSHYP pressure (Eh/bohr**3) 0 # Points with a negative pressure amplitude 237 # Points switched off (Gaussian too narrow) 641.291607848 # Volume 413.634525477 # Area -0.062138257 # MOIST energy 0.053529936 # GOSTSHYP energy -0.249832296 # One-electron operator energy _#-----------------------------------------------------------# CARTESIAN COORDINATES (A.U.) + RADII (A.U.) + ATOMIC NUMBER #------------------------------------------------------------_ -3.484787272 3.888546158 0.305001798 3.855041294 6 -0.914514065 2.709810584 -0.338884588 3.855041294 6 -3.745437197 3.994503102 2.386270573 2.494438484 1 -5.033871373 2.731296770 -0.511265406 2.494438484 1 -3.625496280 5.824476095 -0.495127144 2.494438484 1 1.202432739 4.323428833 0.708250458 3.855041294 6 1.420790594 6.516493806 0.025870351 3.446860451 8 2.876654505 3.367643149 2.373628305 3.446860451 8 -0.781704113 0.115141013 0.637631392 3.514890592 7 -1.005069742 0.093446957 2.602644215 2.494438484 1 0.959168294 -0.695173553 0.166900612 2.494438484 1 -0.713636177 2.649414937 -2.432039740 2.494438484 1 -2.206746590 -0.981750521 -0.183379024 2.494438484 1 _#-----------------------------------------------------------# SURFACE POINTS (A.U.) GOSTSHYP: n outward unit normal; a unit Gaussian # G_i = (omega/pi)^1.5 exp(-omega |r - r_i|^2) per point, omega = pi ln2/area # (0: switched off); gt = <G_i> (density), ftilde = -2 omega n.<(r - r_i) G_i>_ 

<!-- Start of picture text -->
(continued from previous page)<br># (normal density gradient), amplitude = dE/dgt, dE = amplitude*gt, dV = dE/p;<br># dE adds up to the GOSTSHYP share<br>#------------------------------------------------------------<br>X Y Z area nx ␣<br>�→ ny nz omega gt ftilde ␣<br>�→ amplitude dE dV atom<br>-7.240898409 3.854924240 0.281592760 0.835924530 -0.923911664 ␣<br>�→ 0.313996079 0.218617700 2.605003217093e+00 1.606477365736e-03 ␣<br>�→ 3.965694022829e-03 7.164571238818e-02 1.150972153037e-04 3.386276978076e-01 0<br><!-- End of picture text -->

## **2.15.4 Choice of Cavity for Pressure Models** 

Pressure models, especially GOSTSHYP, are generally more sensitive to the choice of cavity than regular continuum models. This is due to the construction of GOSTSHYP and the occurrence of negative pressure amplitudes, but also because of the effect shown in Fig. 2.25. On a union-of-spheres cavity such as iSwiG, the crevices cut into the molecule, so that the pressure pushes the electrons and atoms apart. Such a cavity is therefore a worse physical foundation for pressure model calculations. 

(a) iSwiG van der Waals cavity 

(b) Isodensity-DROP cavity 

Fig. 2.25: Applied pressure (arrows) of the pressure models on two cavities. 

### 💡 **Tip** 

<!-- Start of picture text -->
Use the SvdW-DROP cavity (the default) or the Isodensity-DROP cavity with GOSTSHYP.<br>! wr2SCAN D4 def2-TZVP GOSTSHYP(1GPa) Opt # SvdW-DROP<br>! wr2SCAN D4 def2-TZVP GOSTSHYP(1GPa) ISODENSITY Opt # Isodensity-DROP<br><!-- End of picture text -->

- **iSwiG and other unions of spheres** are not recommended. The partially buried points between overlapping spheres have small areas, which give narrow Gaussians, and the crevices place surface points close to the density of neighboring atoms, where the trace _fi_ becomes small or negative. 

- **SvdW-DROP** gives a smooth, evenly discretized surface without crevices (Section _The DROP Construction_ ) and needs only atomic radii; because of this, it is significantly better than a vdW-type cavity, but can still suffer from negative pressure amplitudes. Its volume changes with the geometry only. 

- **Isodensity-DROP** follows the electron density (Section _Applications_ ). On an isodensity surface, the density decreases along the outward normal at every point, so the traces _fi_ are positive and no negative amplitudes can occur. The cavity is compressed with the density (Fig. 2.14b). 

## **2.15.5 Combining pV, GOSTSHYP and Continuum Models** 

pV and GOSTSHYP describe different effects of the same pressure, and they can be used together: 

- **pV** acts on the volume of the cavity, and so mainly on the geometry. 

- **GOSTSHYP** acts on the electron density at the surface, and so on the electronic structure. 

Both can also be combined with any continuum model of MOIST, such as CPCM, IEF-PCM or LPB, to describe a solute in a solvent under pressure. All terms share one cavity, and their energies add (Section _MOIST Solvation_ ). The MOIST output lists the energy of each component separately. 

_# solute in water at 10 GPa, on the Isodensity-DROP cavity_ ! wr2SCAN D4 def2-TZVP ISODENSITY SSVPE(water) PV(10GPa) GOSTSHYP(10GPa) Opt 

The effect of pressure on the permittivity of the solvent is not included: the solvent descriptors are those at ambient pressure, and can be changed in the %solvent subblock of %moist (Section _Solvents_ ). 

## **2.15.6 Keyword Summary** 

Table 2.105: Simple input keywords and %moist settings of the pressure models. 

|Keyword|Description|
|---|---|
|PV(p)|Pressure–volume work at the pressurep, e.g. PV(1GPa)orPV(1000bar)|
|GOSTSHYP(p)|GOSTSHYP at the pressurep, e.g. GOSTSHYP(1GPa)orGOSTSHYP(1000bar)|
|Do_PV,Do_GOSTSHYP(%moist)|Switch pV or GOSTSHYP on or off(true,false)|
|Pressure(%moist)|Pressure in GPa for both models|
|PV_Pressure,GOSTSHYP_Pressure(%moist)|Pressure in GPa for one model|


