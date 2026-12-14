# **8.1 ORCA Python Interface (OPI)** 

### ⚠ **Important** 

**For comprehensive information on OPI, please refer to the OPI documentation,the OPI GitHub repository and the OPI publication.** 

Please cite OPI as: 

1. Tetenberg, T.; Neugebauer, H.; Plett, C.; Santhosh, N.; Bursch, M.; Riplinger, C. ORCA Meets Python─The ORCA Python Interface OPI. _J. Chem. Theory Comput._ , **2026** , 22 (10), 4951–4967. DOI: 10.1021/acs.jctc.5c02141. 

The ORCA Python interface (OPI) is a versatile tool that provides seamless access to ORCA calculations through Python. The OPI library offers many functions and classes to easily define calculation settings, perform different kinds of ORCA calculations, and process the resulting output data. It is open-source and freely available at GitHub. For detailed installation instructions and usage examples, please refer to the official OPI documentation. 

Added in version 6.1.0: The first version of OPI was released with ORCA 6.1. Please note that OPI’s open-source development is managed independently of the ORCA software itself. For the latest updates and changes, consult the OPI GitHub repository and the OPI documentation. 

## **8.1.1 Installation** 

OPI can either be installed directly from PyPI: 

pip install orca-pi 

or from GitHub: 

git clone https://github.com/faccts/opi.git cd opi python3 -m venv .venv source .venv/bin/activate python3 -m pip install . 

In order to use OPI properly we recommend to install it in a venv environment. For more instructions refer to the OPI documentation. 

