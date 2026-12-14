# **2.6 Stack Size Limit (Operating System Specific)** 

Some parts of ORCA, especially the more expensive AUTOCI methods (e.g. FIC-MRCCSD), allocate larger chunks of memory on the stack. Though still in the order of megabytes, this might exceed the default stack size limits on some operating systems (~ 8 MB). In such cases, random crashes are observed and the printed output does not help to identify the root cause. The stack size limitations are operating system specific and can be lifted by the user, e.g. under Linux with ulimit -s unlimited. Similar recipes exist for macOS and Windows operating systems. 

