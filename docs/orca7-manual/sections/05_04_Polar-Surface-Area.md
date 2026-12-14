# **5.4 Polar Surface Area** 

The polar surface area (PSA) is defined as the sum of the surfaces of polar atoms in a molecule.[668] This quantity is very relevant in fields such as drug discovery and medicinal chemistry, where it is used as a chemical descriptor. There are different techniques to calculate the PSA. In ORCA, we adopt the so-called 3D-PSA. In this approach, a cavity is build around the molecule, and the surface associated to the polar atoms is added up. The resulting surface is the polar surface area. 

The cavity around the solute is discretized using a gridpoint density of _≈_ 5 _._ 0Å<sup>_−_2</sup> , and the radii for each atom are those used for the Gaussian charge scheme within the C-PCM in ORCA (see section _Use of the Gaussian Charge Scheme_ for more details on the radii). The calculation of the PSA can be requested via the psa subblock in the %method block: 

%method psa DoPSA true end end 

By default the PSA algorithm considers as polar: 

1. Oxygen atoms 

2. Nitrogen atoms 

3. Hydrogen atoms attached to 1. and 2. 

In addition to the default polar atoms, the user can also define elements or individual atoms to be considered as polar. For elements, one has to specify the atomic number. In the following example, all sulphur atoms are treated as polar: 

%method psa DoPSA true Elements 16 end end 

For individual atoms, one has to specify the index of the atom (starting from 0 for the first atom): 

%method psa DoPSA true Atoms 20,21 end end 

The PSA-related data is printed then in the output file after the population analysis. For example, for the following input: 

!RHF def2-SVP %method psa DoPSA true end end *XYZ 0 1 H 2.8822066487827565 0.5421361617483789 - _�→_ 0.2169235519471963 H -1.0939237428396535 2.0333590908773291 ␣ _�→_ 0.8178382710821237 H -0.8671721485014933 -1.4404422652151212 - _�→_ 1.2883073049662963 O 1.4374912901264865 -1.0239218890932011 - _�→_ 1.1710647169631865 O -0.6987163223433933 -0.4465414490016609 ␣ _�→_ 1.6848317100318135 O 1.9962142246693064 0.7374533176783589 ␣ _�→_ 0.1365676742466137 O -1.0767951988352435 1.5167119511663789 - _�→_ 0.0004194112445863 O -1.4099882606077534 -0.7557861092053111 - _�→_ 0.8650470722603465 C 1.1399690255231270 -0.1513379111009111 - _�→_ 0.3870191737434063 P -0.6002353952178233 0.0073274685230089 ␣ _�→_ 0.2835692177170837 * 

the following block is printed in the ORCA output file: 

-------------------------------POLAR SURFACE AREA CALCULATION -------------------------------ATOM PSA(Angstroem^2) 0 H 6.735519 1 H 6.866059 2 H 5.870982 3 O 17.302148 4 O 18.547971 5 O 14.484736 6 O 14.809894 7 O 14.656963 Total 99.274272 

where ORCA prints the PSA associated to the polar atoms in the molecule, as well as the total PSA. 

The user can also request the calculation of the non-polar surface area, that is, the fraction of the molecular surface area corresponding to non-polar atoms. This feature is requested via the flag printnonpsa in the psa subblock (false by default): 

%method psa DoPSA true printnonpsa true end end 

The output is also separated into atomic and total contributions. For the input example from above, ORCA prints: 

----------------------------------NON-POLAR SURFACE AREA CALCULATION ----------------------------------ATOM Non-PSA(Angstroem^2) 8 C 9.124731 9 P 7.349373 Total 16.474104 

## **5.4.1 Keywords** 

Table 5.7: %method psa subblock input keywords for the polar surface area calculation. 

|Keyword|Option|Description|
|---|---|---|
|DoPSA|true|Activate the PSA calculation|
|Elements|<atomic numbers>|Additional elements to be treated as polar atoms|
|Atoms|<atom indices>|Additional individual atoms to be treated as polar atoms (starting|
|||from 0)|
|PrintnonPSA|true|Calculate the non-polar surface area|


