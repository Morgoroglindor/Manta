# **2.5 Memory Handling** 

The available methods in ORCA differ significantly in their memory requirements, and in particular, wavefunctionbased methods typically require large scratch arrays. Accordingly, each ORCA module has its own independent variable to control the dominant scratch array. However, since these modules never run simultaneously, ORCA provides the global variable MaxCore, which allocates a corresponding amount of scratch memory to all of these modules. MaxCore is given in megabyte (MB) **per processing core.** 

%MaxCore 2000 

Note that this memory setting always refers to the dominant work area, thus **ORCA can take more memory** than defined via %MaxCore! Accordingly, only about 75-80% of the physically available memory should be allocated. The default memory in ORCA is 4096 MB, i.e., %MaxCore 4096 which will be sufficient for most _DFT_ calculations. For coupled cluster, at least 8000 MB are recommended. Some memory-hungry operations will take longer if given less than the required memory, while others will abort completely if MaxCore is insufficient. 

For some methods, ORCA tries to estimate the memory needed early on during the calculation. If this estimation is larger than MaxCore, ORCA will abort. You will then have to increase MaxCore in the input file and run the job again. Note that this estimate applies per processing core. For parallel runs, the total required memory is the estimated value multiplied by the number of parallel processes. 

If MaxCore is insufficient for the calculation to proceed, a typical error message is Please increase MaxCore. Note, however, that the exact error message may vary or may not be printed in the output, depending on the method used.” 

Error (ORCA_SCF): Not enough memory available! Memory available for SCF calculation: 1.0 MB Memory needed (estimated) : 5.2 MB ====> Please increase MaxCore to more than: 5.2 MB 

Error (ORCA_SCF): ... aborting the run 

To check, if a certain job can be run with a given amount of MaxCore, you can ask for the estimation of memory requirements by performing a dry run of ORCA using DryRun true within the %scf block. 

%scf DryRun true end 

Using this, ORCA will finish execution after having printed the estimated amount of memory needed. If you want to run the calculation (if doable), and only are interested in the estimated memory consumption, you can activate the printing via 

%scf Print[P_SCFMemInfo] 1 end 

