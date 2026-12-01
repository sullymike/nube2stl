#!/bin/sh
# Paquetes de Linux a partir de dist/nube2stl (pyinstaller nube2stl.spec). Uso: empaquetar/linux.sh VERSIÓN
# Deja en paquetes/:
#   nube2stl-VERSIÓN-linux-x86_64.AppImage   un solo fichero que se ejecuta sin instalar (chmod +x y doble clic)
#   nube2stl_VERSIÓN_amd64.deb               instalador para Debian, Ubuntu, Mint… (menú de aplicaciones, /usr/bin)
#   nube2stl-VERSIÓN-linux-x86_64.tar.gz     la carpeta del programa, para descomprimir donde se quiera
set -e
cd "$(dirname "$0")/.."
V=${1:?falta la versión}
OUT=paquetes
mkdir -p "$OUT" build/paquetes
B=build/paquetes

DESKTOP='[Desktop Entry]
Type=Application
Name=nube2stl
GenericName=Nube de puntos a pieza imprimible
Comment=De la nube de puntos de un relieve a una pieza imprimible en 3D
Exec=nube2stl %f
Icon=nube2stl
Terminal=false
Categories=Graphics;3DGraphics;Science;
MimeType=application/x-ply;model/stl;model/obj;
Keywords=nube;puntos;STL;3D;relieve;'

# ---- carpeta comprimida
tar -C dist -czf "$OUT/nube2stl-$V-linux-x86_64.tar.gz" nube2stl

# ---- AppImage
APP=$B/nube2stl.AppDir
rm -rf "$APP"
mkdir -p "$APP/usr/lib" "$APP/usr/share/icons/hicolor/256x256/apps"
cp -a dist/nube2stl "$APP/usr/lib/nube2stl"
printf '%s\n' "$DESKTOP" > "$APP/nube2stl.desktop"
cp iconos/logo.png "$APP/nube2stl.png"
cp iconos/logo.png "$APP/usr/share/icons/hicolor/256x256/apps/nube2stl.png"
cat > "$APP/AppRun" <<'EOF'
#!/bin/sh
# «--cli», «--version»… van al ejecutable de consola; lo demás, a la ventana
HERE="$(dirname "$(readlink -f "$0")")"
case "$1" in
  --cli|--version|-V|--actualizar|--proceso|--decimar) exec "$HERE/usr/lib/nube2stl/nube2stl-consola" "$@" ;;
esac
exec "$HERE/usr/lib/nube2stl/nube2stl" "$@"
EOF
chmod +x "$APP/AppRun"
TOOL=$B/appimagetool
if [ ! -x "$TOOL" ]; then
  curl -fsSL -o "$TOOL" \
    https://github.com/AppImage/appimagetool/releases/download/continuous/appimagetool-x86_64.AppImage
  chmod +x "$TOOL"
fi
# sin FUSE (en GitHub): la herramienta se desempaqueta y se ejecuta
ARCH=x86_64 APPIMAGE_EXTRACT_AND_RUN=1 "$TOOL" --no-appstream "$APP" "$OUT/nube2stl-$V-linux-x86_64.AppImage"

# ---- .deb
DEB=$B/deb
rm -rf "$DEB"
mkdir -p "$DEB/DEBIAN" "$DEB/opt" "$DEB/usr/bin" "$DEB/usr/share/applications" \
         "$DEB/usr/share/icons/hicolor/256x256/apps"
cp -a dist/nube2stl "$DEB/opt/nube2stl"
ln -s /opt/nube2stl/nube2stl "$DEB/usr/bin/nube2stl"
ln -s /opt/nube2stl/nube2stl-consola "$DEB/usr/bin/nube2stl-consola"
printf '%s\n' "$DESKTOP" > "$DEB/usr/share/applications/nube2stl.desktop"
cp iconos/logo.png "$DEB/usr/share/icons/hicolor/256x256/apps/nube2stl.png"
SIZE=$(du -sk "$DEB" | cut -f1)
cat > "$DEB/DEBIAN/control" <<EOF
Package: nube2stl
Version: $V
Section: graphics
Priority: optional
Architecture: amd64
Installed-Size: $SIZE
Depends: libc6 (>= 2.35), libgl1, libegl1, libxkbcommon-x11-0, libxcb-cursor0, libgomp1
Maintainer: nube2stl <https://github.com/sullymike/nube2stl>
Homepage: https://github.com/sullymike/nube2stl
Description: De la nube de puntos de un relieve a una pieza imprimible en 3D
 Lee nubes PLY, XYZ, LAS/LAZ y E57 (y mallas OBJ/STL), hace la superficie como mapa de
 alturas o con Poisson y la cierra con paredes y base, a la medida de la impresora.
EOF
dpkg-deb --root-owner-group --build "$DEB" "$OUT/nube2stl_${V}_amd64.deb"
ls -la "$OUT"
