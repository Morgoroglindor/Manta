@echo off
rem ==========================================================================================
rem  Builds Manta_Setup.exe, a normal Windows installer for Manta.
rem  Double-click this file. It checks for Python and Inno Setup and installs them if missing.
rem  Needs an internet connection the first time; takes about 10-20 minutes.
rem  Result: Manta_Setup.exe in ..\Installers (or installer_output)  (the people who use the programs need neither
rem  Python nor this folder: they just run Manta_Setup.exe)
rem ==========================================================================================
setlocal EnableExtensions
title Building Manta installer
cd /d "%~dp0"
rem  BUILD_INSTALLER.bat /auto : no pause and no Explorer window at the end (used by Installers\source\BUILD_ALL.bat)
set "AUTO="
if /i "%~1"=="/auto" set "AUTO=1"
rem  the installers of all the programs go to the Installers folder beside them; without it, to installer_output here
set "OUT=%~dp0installer_output"
if exist "%~dp0..\Installers\" set "OUT=%~dp0..\Installers"
echo.
echo  ============================================================
echo   Manta : installer builder
echo  ============================================================
echo.

rem ---------------------------------------------------------------- 1. Python
call :findpython
if not defined PYEXE (
    echo [1/5] Python 3.10 - 3.13 was not found on this computer. Installing Python 3.13 ...
    call :installpython
    call :findpython
)
if not defined PYEXE (
    echo.
    echo  Python could not be installed automatically.
    echo  Please install Python 3.13 from https://www.python.org/downloads/
    echo  ^(tick "Add python.exe to PATH" in the first screen^) and run this file again.
    goto :fail
)
echo [1/5] Python found: %PYEXE%

rem ---------------------------------------------------------------- 2. libraries
echo [2/5] Installing the libraries the programs need ...
if not exist ".venv\Scripts\python.exe" ( "%PYEXE%" -m venv .venv || goto :fail )
rem the full path, not activate.bat: that one keeps the folder the project was in when .venv was made
set "PY=%~dp0.venv\Scripts\python.exe"
"%PY%" -m pip install --upgrade pip >nul
"%PY%" -m pip install -r requirements-dev.txt || goto :fail
for /f "delims=" %%V in ('.venv\Scripts\python.exe -c "from version import __version__;print(__version__)"') do set "APPVER=%%V"
if not defined APPVER goto :fail
echo       version %APPVER%

rem ---------------------------------------------------------------- 3. programs
echo [3/5] Building the programs (this is the slow step) ...
rem  the details Windows shows in the program's Properties, so a computer says which build it has
"%PY%" tools/make_version_file.py "Manta" "ORCA calculations, from drawing to spectrum" || goto :fail
"%PY%" -m PyInstaller --noconfirm --clean --windowed --onedir --version-file version_info.txt --name Manta --icon manta.ico --paths . --paths ..\Kekulex ^
  --add-data "manta.ico;." --add-data "orcaapp\assets;orcaapp\assets" --add-data "orcaapp\fonts;orcaapp\fonts" --add-data "orcaapp\data;orcaapp\data" ^
  --hidden-import orcaapp.gui --hidden-import orcaapp.remote --hidden-import orcaapp.terminal --hidden-import version --hidden-import chem --hidden-import model ^
  --hidden-import matplotlib.backends.backend_qtagg --hidden-import PyQt6.QtSvg --collect-all rdkit --collect-all winpty ^
  --hidden-import shared --hidden-import update_all --hidden-import home_window --hidden-import shared_tools ^
  --hidden-import project --hidden-import scripts --hidden-import project_library --hidden-import project_docx --hidden-import samples ^
  --hidden-import project_dialog --hidden-import project_host --hidden-import library_dialog ^
  --hidden-import figure_style --hidden-import history --hidden-import si_paper --hidden-import pptx_out ^
  --hidden-import numberbox --hidden-import applog --hidden-import updates --hidden-import one_copy --hidden-import win_shell --hidden-import autosave --hidden-import tour --hidden-import tour_steps ^
  --exclude-module pandas --exclude-module scipy --exclude-module tkinter --exclude-module PyQt5 --exclude-module PySide2 --exclude-module PySide6 ^
  --exclude-module IPython --exclude-module ipywidgets --exclude-module notebook --exclude-module pytest ^
  manta_app.py || goto :fail
rem  the two Kekulex modules that read .sed drawings come from the Kekulex folder beside this one
if not exist "..\Kekulex\chem.py" echo  Note: without the Kekulex folder beside this one, this Manta cannot open .sed drawings.
if not exist "dist\Manta\Manta.exe" goto :fail

rem ---------------------------------------------------------------- 4. Inno Setup (makes the installer)
call :findiscc
if not defined ISCC (
    echo [4/5] Inno Setup was not found. Installing it ...
    call :installinno
    call :findiscc
)
if not defined ISCC (
    echo.
    echo  Inno Setup could not be installed automatically.
    echo  Please install it from https://jrsoftware.org/isdl.php and run this file again.
    goto :fail
)
echo [4/5] Inno Setup found: %ISCC%

rem ---------------------------------------------------------------- 5. installer
echo [5/5] Creating the installer ...
"%ISCC%" /O"%OUT%" /DAppVersion=%APPVER% installer.iss
if errorlevel 1 (
    echo Retrying without the Portuguese language file ...
    "%ISCC%" /O"%OUT%" /DAppVersion=%APPVER% /DNOPT installer.iss || goto :fail
)
if not exist "%OUT%\Manta_Setup.exe" goto :fail
echo.
echo  ============================================================
echo   Done.  %OUT%\Manta_Setup.exe
echo   Double-click it to install, or send it to colleagues.
echo  ============================================================
if not defined AUTO start "" explorer "%OUT%"
if not defined AUTO pause
exit /b 0

:fail
echo.
echo  The build did not finish. Scroll up to read the last messages.
if not defined AUTO pause
exit /b 1

rem ---------------------------------------------------------------- helpers
:findpython
set "PYEXE="
for %%V in (3.13 3.12 3.11 3.10) do (
    if not defined PYEXE (
        for /f "delims=" %%P in ('py -%%V -c "import sys;print(sys.executable)" 2^>nul') do set "PYEXE=%%P"
    )
)
if not defined PYEXE (
    python -c "import sys;sys.exit(0 if (3,10)<=sys.version_info[:2]<=(3,13) else 1)" >nul 2>&1
    if not errorlevel 1 (
        for /f "delims=" %%P in ('python -c "import sys;print(sys.executable)"') do set "PYEXE=%%P"
    )
)
if not defined PYEXE (
    for %%V in (313 312 311 310) do (
        if not defined PYEXE if exist "%LOCALAPPDATA%\Programs\Python\Python%%V\python.exe" set "PYEXE=%LOCALAPPDATA%\Programs\Python\Python%%V\python.exe"
    )
)
exit /b 0

:installpython
where winget >nul 2>&1
if not errorlevel 1 (
    winget install -e --id Python.Python.3.13 --scope user --silent --accept-package-agreements --accept-source-agreements
    exit /b 0
)
echo winget is not available: downloading the Python installer from python.org ...
powershell -NoProfile -ExecutionPolicy Bypass -Command "[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12; Invoke-WebRequest 'https://www.python.org/ftp/python/3.13.1/python-3.13.1-amd64.exe' -OutFile '%TEMP%\python-installer.exe'"
if exist "%TEMP%\python-installer.exe" "%TEMP%\python-installer.exe" /quiet InstallAllUsers=0 PrependPath=1 Include_launcher=1 Include_test=0
exit /b 0

:findiscc
set "ISCC="
for %%P in ("%LOCALAPPDATA%\Programs\Inno Setup 6\ISCC.exe" "%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe" "%ProgramFiles%\Inno Setup 6\ISCC.exe") do (
    if exist %%P if not defined ISCC set "ISCC=%%~P"
)
exit /b 0

:installinno
where winget >nul 2>&1
if not errorlevel 1 (
    winget install -e --id JRSoftware.InnoSetup --silent --accept-package-agreements --accept-source-agreements
    exit /b 0
)
echo winget is not available: downloading Inno Setup from jrsoftware.org ...
powershell -NoProfile -ExecutionPolicy Bypass -Command "[Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12; Invoke-WebRequest 'https://jrsoftware.org/download.php/is.exe' -OutFile '%TEMP%\innosetup.exe'"
if exist "%TEMP%\innosetup.exe" "%TEMP%\innosetup.exe" /VERYSILENT /SUPPRESSMSGBOXES /NORESTART /CURRENTUSER
exit /b 0
