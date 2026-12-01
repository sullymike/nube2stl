# -*- mode: python -*-
# PyInstaller: genera la carpeta dist/nube2stl con dos ejecutables que comparten las librerías:
#   nube2stl          la aplicación (ventana, sin consola)
#   nube2stl-consola  línea de comandos (--cli …) y procesos auxiliares de la generación (--proceso, --decimar)
# Son dos ejecutables porque PyMeshLab trae su propio Qt, incompatible con el de PyQt5, y PyInstaller carga PyQt5
# al arrancar cualquier ejecutable que lo incluya: el de consola se construye sin PyQt5.
# Uso:  pyinstaller --noconfirm nube2stl.spec      (Windows: construir_windows.bat · Linux: construir_linux.sh)
# En macOS sale además dist/nube2stl.app. Los paquetes de cada sistema (AppImage, .deb, instalador de Windows,
# .dmg) los hace GitHub al publicar una versión: .github/workflows/construir.yml y la carpeta empaquetar/.
import sys
from PyInstaller.utils.hooks import collect_all, collect_dynamic_libs, collect_submodules

datas = [('ayuda.html', '.'), ('ayuda_img', 'ayuda_img'), ('iconos', 'iconos')]
binaries, hidden = [], []
for pkg in ('pymeshlab',):                      # PyMeshLab carga sus filtros como plugins: hay que llevarlos todos
    d, b, h = collect_all(pkg)
    datas, binaries, hidden = datas + d, binaries + b, hidden + h
# Open3D (modo 3D y medida del error): sin las extensiones de PyTorch/TensorFlow ni los ejemplos
binaries += [x for x in collect_dynamic_libs('open3d') if not any(k in x[0] for k in ('torch_ops', 'tf_ops'))]
hidden += collect_submodules('open3d', filter=lambda n: not n.startswith(('open3d.examples', 'open3d._ml3d')))
hidden += ['proceso', 'decimar', 'recon3d', 'objeto3d', 'bloque3d', 'entrada', 'acabado', 'ficha', 'version', 'psutil',
           'desviacion', 'registro', 'corte', 'superficie', 'unir', 'revolucion', 'comparar', 'interior', 'ejemplos', 'esquina',
           'laspy', 'lazrs', 'pye57', 'actualizar']
common_excludes = ['tkinter', 'IPython', 'jupyter', 'notebook', 'PyQt6', 'PySide2', 'PySide6', 'torch',
                   'tensorflow', 'pkg_resources']
try:                                    # Open3D 0.18 (la de Mac Intel) carga scikit-learn y pandas al importarse
    from importlib.metadata import version as _ver, PackageNotFoundError
    try:
        _o3d = _ver('open3d')
    except PackageNotFoundError:
        _o3d = _ver('open3d-cpu')
    if tuple(int(x) for x in _o3d.split('.')[:2]) >= (0, 19):
        common_excludes += ['pandas', 'sklearn']
except Exception:                       # noqa: BLE001
    common_excludes += ['pandas', 'sklearn']

# ---- consola: sin PyQt5 ni nada que lo cargue
con_a = Analysis(['consola.py'], pathex=['.'], datas=datas, binaries=binaries, hiddenimports=hidden,
                 excludes=common_excludes + ['PyQt5', 'pyqtgraph', 'OpenGL', 'matplotlib.backends.backend_qtagg',
                                             'matplotlib.backends.backend_qt', 'gi'])
# ---- ventana (pyqtgraph sin sus ejemplos ni Jupyter: al recorrerlos abren ventanas y PyInstaller se cae sin pantalla)
from PyInstaller.utils.hooks import collect_data_files
d = collect_data_files('pyqtgraph', excludes=['**/examples/**'])
b = collect_dynamic_libs('pyqtgraph')
h = collect_submodules('pyqtgraph', filter=lambda n: not n.startswith(('pyqtgraph.examples', 'pyqtgraph.jupyter')))
gui_a = Analysis(['nube2stl.py'], pathex=['.'], datas=datas + d, binaries=binaries + b,
                 hiddenimports=hidden + h + collect_submodules('OpenGL') +
                 ['consola', 'asistente', 'memoria', 'orientar', 'visor', 'impresoras', 'recetas', 'ventana_registro'],
                 excludes=common_excludes)

icon = {'win32': 'iconos/logo.ico', 'darwin': 'iconos/logo.png'}.get(sys.platform)   # macOS: Pillow lo pasa a .icns
gui_pyz, con_pyz = PYZ(gui_a.pure), PYZ(con_a.pure)
gui = EXE(gui_pyz, gui_a.scripts, [], exclude_binaries=True, name='nube2stl', console=False, icon=icon, upx=False)
con = EXE(con_pyz, con_a.scripts, [], exclude_binaries=True, name='nube2stl-consola', console=True, icon=icon,
          upx=False)
coll = COLLECT(gui, gui_a.binaries, gui_a.datas, con, con_a.binaries, con_a.datas, name='nube2stl', upx=False)
if sys.platform == 'darwin':          # macOS: aplicación nube2stl.app (la consola va dentro, en Contents/MacOS)
    sys.path.insert(0, SPECPATH)
    import version
    app = BUNDLE(coll, name='nube2stl.app', icon=icon, bundle_identifier='io.github.sullymike.nube2stl',
                 version=version.__version__,
                 info_plist={'CFBundleName': 'nube2stl', 'CFBundleDisplayName': 'nube2stl',
                             'CFBundleShortVersionString': version.__version__,
                             'NSHighResolutionCapable': True, 'LSMinimumSystemVersion': '11.0',
                             'CFBundleDocumentTypes': [{'CFBundleTypeName': 'Nube de puntos o malla',
                                                        'CFBundleTypeRole': 'Viewer',
                                                        'CFBundleTypeExtensions': ['ply', 'xyz', 'pts', 'las', 'laz',
                                                                                   'e57', 'obj', 'stl']}]})
