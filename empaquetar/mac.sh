#!/bin/sh
# Paquetes de macOS a partir de dist/nube2stl.app (pyinstaller nube2stl.spec). Uso: empaquetar/mac.sh VERSIÓN ARQ
# ARQ: arm64 (Apple Silicon, M1…) o x86_64 (Intel). Deja en paquetes/:
#   nube2stl-VERSIÓN-macos-ARQ.dmg   instalador: se abre y se arrastra nube2stl a Aplicaciones
#   nube2stl-VERSIÓN-macos-ARQ.zip   la aplicación sola, para descomprimir y abrir
# No va firmada por Apple: la primera vez hay que abrirla con clic derecho › Abrir (lo explica LEEME.txt).
set -e
cd "$(dirname "$0")/.."
V=${1:?falta la versión}
A=${2:?falta la arquitectura}
OUT=paquetes
mkdir -p "$OUT"
APP=dist/nube2stl.app
# firma «ad hoc» de toda la aplicación (sin ella, en Apple Silicon no arranca nada que se haya tocado al empaquetar)
# la consola va en Resources/consola (con su propio Qt): sus binarios se firman uno a uno, luego la aplicación
find "$APP/Contents/Resources/consola" -type f | while read -r f; do
  if file "$f" | grep -q Mach-O; then codesign --force --sign - "$f"; fi
done
codesign --force --deep --sign - "$APP"
codesign --verify --deep "$APP" && echo "firma ad hoc correcta"
ditto -c -k --sequesterRsrc --keepParent "$APP" "$OUT/nube2stl-$V-macos-$A.zip"

STAGE=build/dmg
rm -rf "$STAGE"
mkdir -p "$STAGE"
cp -R "$APP" "$STAGE/"
ln -s /Applications "$STAGE/Aplicaciones"
cat > "$STAGE/LEEME.txt" <<EOF
nube2stl $V para macOS ($A)

1. Arrastra nube2stl a la carpeta Aplicaciones.
2. La primera vez, abre Aplicaciones, haz clic derecho (o Control + clic) en nube2stl y elige «Abrir»; en el aviso,
   pulsa «Abrir» otra vez. macOS lo pide porque la aplicación no está firmada por Apple. Las siguientes veces se abre
   con doble clic.
   Si dice que «está dañada», en el Terminal:  xattr -dr com.apple.quarantine /Applications/nube2stl.app

Línea de comandos: /Applications/nube2stl.app/Contents/Resources/consola/nube2stl-consola --help
Más información: https://github.com/sullymike/nube2stl
EOF
hdiutil create -volname "nube2stl $V" -srcfolder "$STAGE" -ov -format UDZO "$OUT/nube2stl-$V-macos-$A.dmg"
ls -la "$OUT"
