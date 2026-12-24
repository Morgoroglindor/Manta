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
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

; an update leaves nothing of the version before
[InstallDelete]
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\Manta\*"; DestDir: "{app}"; Flags: recursesubdirs createallsubdirs ignoreversion
Source: "README.md"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\Manta"; Filename: "{app}\{#AppExe}"
Name: "{autodesktop}\Manta"; Filename: "{app}\{#AppExe}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#AppExe}"; Description: "{cm:LaunchProgram,{#AppName}}"; Flags: nowait postinstall skipifsilent
