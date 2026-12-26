;  Inno Setup script - builds Manta_Setup.exe (a normal Windows installer wizard).
; Compiled by BUILD_INSTALLER.bat after PyInstaller has produced dist\Manta\.
#define AppName "Manta"
; the version comes from version.py (BUILD_INSTALLER.bat passes /DAppVersion=...); this is only the fallback
#ifndef AppVersion
#define AppVersion "1.0.0"
#endif
#define AppExe "Manta.exe"

[Setup]
AppId={{A02F1FC5-F73A-41F0-8480-FE6EE35CB7F4}
AppName={#AppName}
AppVersion={#AppVersion}
DefaultDirName={autopf}\Manta
DefaultGroupName=Manta
UninstallDisplayIcon={app}\{#AppExe}
SetupIconFile=manta.ico
OutputDir=installer_output
OutputBaseFilename=Manta_Setup
Compression=lzma2
SolidCompression=yes
; follows the light or dark theme of Windows; the pictures come from tools\make_installer_art.py
WizardStyle=modern dynamic
WizardImageFile=installer_art\panel_*.png
WizardSmallImageFile=installer_art\small_*.png
WizardImageFileDynamicDark=installer_art\panel_*.png
WizardSmallImageFileDynamicDark=installer_art\small_*.png
DisableWelcomePage=no
ShowLanguageDialog=auto
AppPublisher=Khemeia
AppVerName={#AppName} {#AppVersion}
VersionInfoVersion={#AppVersion}
VersionInfoProductName={#AppName}
VersionInfoDescription=Manta - ORCA calculations, from drawing to spectrum
ArchitecturesInstallIn64BitMode=x64compatible
; installs for the current user without asking for an administrator password (the user can still choose "all users")
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
DisableProgramGroupPage=yes

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"
#ifndef NOPT
Name: "ptbr"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"
#endif

[Tasks]
Name: "assoc"; Description: "Offer Manta for ORCA input and output files and for .xyz"; GroupDescription: "File types:"
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

; an update leaves nothing of the version before
[InstallDelete]
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\Manta\*"; DestDir: "{app}"; Flags: recursesubdirs createallsubdirs ignoreversion
Source: "README.md"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\Manta"; Filename: "{app}\{#AppExe}"; AppUserModelID: "Manta.ORCA"
Name: "{autodesktop}\Manta"; Filename: "{app}\{#AppExe}"; Tasks: desktopicon; AppUserModelID: "Manta.ORCA"


[Registry]
; Manta's own file types. OpenWithProgids only: .out, .log and .xyz belong to many programs, so Manta offers
; itself in "Open with" instead of taking them over.
Root: HKA; Subkey: "Software\Classes\Manta.out"; ValueType: string; ValueData: "ORCA output"; Flags: uninsdeletekey; Tasks: assoc
Root: HKA; Subkey: "Software\Classes\Manta.out\DefaultIcon"; ValueType: string; ValueData: "{app}\{#AppExe},0"; Tasks: assoc
Root: HKA; Subkey: "Software\Classes\Manta.out\shell\open\command"; ValueType: string; ValueData: """{app}\{#AppExe}"" ""%1"""; Tasks: assoc
Root: HKA; Subkey: "Software\Classes\Manta.inp"; ValueType: string; ValueData: "ORCA input"; Flags: uninsdeletekey; Tasks: assoc
Root: HKA; Subkey: "Software\Classes\Manta.inp\DefaultIcon"; ValueType: string; ValueData: "{app}\{#AppExe},0"; Tasks: assoc
Root: HKA; Subkey: "Software\Classes\Manta.inp\shell\open\command"; ValueType: string; ValueData: """{app}\{#AppExe}"" ""%1"""; Tasks: assoc
Root: HKA; Subkey: "Software\Classes\Manta.xyz"; ValueType: string; ValueData: "Atom positions (XYZ)"; Flags: uninsdeletekey; Tasks: assoc
Root: HKA; Subkey: "Software\Classes\Manta.xyz\DefaultIcon"; ValueType: string; ValueData: "{app}\{#AppExe},0"; Tasks: assoc
Root: HKA; Subkey: "Software\Classes\Manta.xyz\shell\open\command"; ValueType: string; ValueData: """{app}\{#AppExe}"" ""%1"""; Tasks: assoc
Root: HKA; Subkey: "Software\Classes\.out\OpenWithProgids"; ValueType: string; ValueName: "Manta.out"; ValueData: ""; Flags: uninsdeletevalue; Tasks: assoc
Root: HKA; Subkey: "Software\Classes\.log\OpenWithProgids"; ValueType: string; ValueName: "Manta.out"; ValueData: ""; Flags: uninsdeletevalue; Tasks: assoc
Root: HKA; Subkey: "Software\Classes\.inp\OpenWithProgids"; ValueType: string; ValueName: "Manta.inp"; ValueData: ""; Flags: uninsdeletevalue; Tasks: assoc
Root: HKA; Subkey: "Software\Classes\.xyz\OpenWithProgids"; ValueType: string; ValueName: "Manta.xyz"; ValueData: ""; Flags: uninsdeletevalue; Tasks: assoc


; Lets Windows offer Manta in Settings > Default apps and name it properly in "Open with".
; Without this the program was nowhere in that list, whatever file types it had registered.
Root: HKA; Subkey: "Software\Khemeia\Manta"; Flags: uninsdeletekeyifempty
Root: HKA; Subkey: "Software\Khemeia\Manta\Capabilities"; ValueType: string; ValueName: "ApplicationName"; ValueData: "Manta"; Flags: uninsdeletekey
Root: HKA; Subkey: "Software\Khemeia\Manta\Capabilities"; ValueType: string; ValueName: "ApplicationDescription"; ValueData: "ORCA calculations, from drawing to spectrum"
Root: HKA; Subkey: "Software\Khemeia\Manta\Capabilities\FileAssociations"; ValueType: string; ValueName: ".out"; ValueData: "Manta.out"
Root: HKA; Subkey: "Software\Khemeia\Manta\Capabilities\FileAssociations"; ValueType: string; ValueName: ".log"; ValueData: "Manta.out"
Root: HKA; Subkey: "Software\Khemeia\Manta\Capabilities\FileAssociations"; ValueType: string; ValueName: ".inp"; ValueData: "Manta.inp"
Root: HKA; Subkey: "Software\Khemeia\Manta\Capabilities\FileAssociations"; ValueType: string; ValueName: ".xyz"; ValueData: "Manta.xyz"
Root: HKA; Subkey: "Software\RegisteredApplications"; ValueType: string; ValueName: "Manta"; ValueData: "Software\Khemeia\Manta\Capabilities"; Flags: uninsdeletevalue
; the program's own name and the types it can open, for the "Open with" list
Root: HKA; Subkey: "Software\Classes\Applications\Manta.exe"; ValueType: string; ValueName: "FriendlyAppName"; ValueData: "Manta"; Flags: uninsdeletekey
Root: HKA; Subkey: "Software\Classes\Applications\Manta.exe\shell\open\command"; ValueType: string; ValueData: """{app}\{#AppExe}"" ""%1"""
Root: HKA; Subkey: "Software\Classes\Applications\Manta.exe\SupportedTypes"; ValueType: string; ValueName: ".inp"; ValueData: ""
Root: HKA; Subkey: "Software\Classes\Applications\Manta.exe\SupportedTypes"; ValueType: string; ValueName: ".log"; ValueData: ""
Root: HKA; Subkey: "Software\Classes\Applications\Manta.exe\SupportedTypes"; ValueType: string; ValueName: ".out"; ValueData: ""
Root: HKA; Subkey: "Software\Classes\Applications\Manta.exe\SupportedTypes"; ValueType: string; ValueName: ".xyz"; ValueData: ""

[Run]
Filename: "{app}\{#AppExe}"; Description: "{cm:LaunchProgram,{#AppName}}"; Flags: nowait postinstall skipifsilent
