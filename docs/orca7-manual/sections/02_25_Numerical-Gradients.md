# **2.25 Numerical Gradients** 

If the analytic gradient is not available, the numerical gradient can simply be requested via the !NumGrad simple input keyword: 

!NumGrad 

as in the following example: 

!CCSD(T) TZVPP !Opt NumGrad * Int 0 1 C 0 0 0 0 0 0 

O 1 0 0 1.2 0 0 H 1 2 0 1.1 120 0 H 1 2 3 1.1 120 180 * 

### ℹ **Note** 

- Be aware that the numerical gradient is quite expensive. The time for one gradient calculation is equal to 6 _×_ (number of atoms) _×_ (time for one single-point calculation). 

- The numerical gradient can be performed in a multi-process run, doing each displacement as a parallel calculation (see section _Parallel and Multi-Process Modules_ ). 

Additionally, the various settings for the numerical differentiation can be changed via the %numfreq block: 

%numgrad CentralDiff true # You should use two-sided numerical differentiation, but it # is possible to switch to one-sided numerical differentiation. DX 0.005 # Increment in bohr for the differentiation. TransInvar true # Take advantage of translation invariance Accuracy 2 # 2,4,6,8 - number of points used for numerical differentiation end 

### 💡 **Tip** 

- Numerical gradients with higher order of accuracy will be drastically more expensive than the normal (2point) numerical gradients, as they do twice (three or four times) the number of displacement calculations. 

- Choosing accuracy higher than 4 normally does not pay off (the increase in computational time is considerable, the increase in accuracy is only marginal). 

- For DFT, using higher accuracy than 4 can even be counterproductive, leading to accumulation of numerical noise. 

- Using RIJCOSX (or other methods that introduce an additional grid) for gradients of higher order of accuracy is strongly discouraged, as the numerical noise outweighs the gain in accuracy from the increased number of points. 

- Higher order of accuracy for numerical gradients cannot be combined with CentralDiff false. 

## **2.25.1 Keywords** 

Table 2.130: Simple input keywords for numerical gradients. 

|Keyword|Description|
|---|---|
|NumGrad|Activates numerical-gradient evaluation|

Table 2.131: %numgrad block input keywords for numerical gradients. 

|Keyword|Option|Description|
|---|---|---|
|CentralDiff|true<br>false|Use two-sided numerical differentiation<br>Use one-sided numerical differentiation|
|DX|<real>|Increment in bohr for the differentiation|
|TransInvar|true|Take advantage of translational invariance|
||false|Do not use translational invariance|
|Accuracy|2|Two-point numerical differentiation|
||4|Four-point numerical differentiation|
||6|Six-point numerical differentiation|
||8|Eight-point numerical differentiation|


