; Instalador de Windows (Inno Setup 6) a partir de dist\nube2stl. Lo usa .github/workflows/construir.yml:
;   iscc /DVersion=0.27.0 empaquetar\windows.iss
; Instala para el usuario (sin pedir permisos de administrador; se puede elegir para todos), con acceso en el
; menú Inicio, icono en el escritorio opcional y desinstalador. Las nubes .ply se pueden abrir con él.
#ifndef Version
  #define Version "0.0.0"
#endif

[Setup]
AppId={{6E2F1C9A-4B7D-4C1E-9A43-2B5D8E7F0C11}
AppName=nube2stl
AppVersion={#Version}
AppVerName=nube2stl {#Version}
AppPublisher=nube2stl
AppPublisherURL=https://github.com/sullymike/nube2stl
AppSupportURL=https://github.com/sullymike/nube2stl/issues
AppUpdatesURL=https://github.com/sullymike/nube2stl/releases
DefaultDirName={autopf}\nube2stl
DefaultGroupName=nube2stl
UninstallDisplayIcon={app}\nube2stl.exe
SetupIconFile=..\iconos\logo.ico
LicenseFile=..\LICENSE
OutputDir=..\paquetes
OutputBaseFilename=nube2stl-{#Version}-windows-x64-instalador
Compression=lzma2/max
SolidCompression=yes
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
WizardStyle=modern
ChangesAssociations=yes

[Languages]
Name: "es"; MessagesFile: "compiler:Languages\Spanish.isl"

[Tasks]
Name: "escritorio"; Description: "Crear un icono en el escritorio"; GroupDescription: "Iconos:"
Name: "ply"; Description: "Abrir las nubes .ply con nube2stl"; GroupDescription: "Ficheros:"; Flags: unchecked

[Files]
Source: "..\dist\nube2stl\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{group}\nube2stl"; Filename: "{app}\nube2stl.exe"
Name: "{group}\Desinstalar nube2stl"; Filename: "{uninstallexe}"
Name: "{autodesktop}\nube2stl"; Filename: "{app}\nube2stl.exe"; Tasks: escritorio

[Registry]
Root: HKA; Subkey: "Software\Classes\.ply\OpenWithProgids"; ValueType: string; ValueName: "nube2stl.ply"; ValueData: ""; Flags: uninsdeletevalue; Tasks: ply
Root: HKA; Subkey: "Software\Classes\nube2stl.ply"; ValueType: string; ValueName: ""; ValueData: "Nube de puntos"; Flags: uninsdeletekey; Tasks: ply
Root: HKA; Subkey: "Software\Classes\nube2stl.ply\DefaultIcon"; ValueType: string; ValueName: ""; ValueData: "{app}\nube2stl.exe,0"; Tasks: ply
Root: HKA; Subkey: "Software\Classes\nube2stl.ply\shell\open\command"; ValueType: string; ValueName: ""; ValueData: """{app}\nube2stl.exe"" ""%1"""; Tasks: ply

[Run]
Filename: "{app}\nube2stl.exe"; Description: "Abrir nube2stl"; Flags: nowait postinstall skipifsilent
