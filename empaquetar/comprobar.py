"""Comprueba un ejecutable ya construido, como lo usaría alguien: la consola da la versión y hace dos piezas (mapa
de alturas y Poisson, con sus procesos auxiliares y PyMeshLab y Open3D dentro del paquete) y la ventana arranca y
se cierra sola. Lo usa .github/workflows/construir.yml en cada sistema; también se puede lanzar a mano.

Uso: python empaquetar/comprobar.py CARPETA_DE_LOS_EJECUTABLES [carpeta_de_trabajo]
     (dist/nube2stl, o dist/nube2stl.app/Contents/MacOS en macOS)
"""
import os
import subprocess
import sys
import tempfile
import time

import numpy as np


def cloud(path, n=80_000):
    """Una losa de 120 × 80 mm con un relieve de bultos de 2 mm (PLY binario, en mm)."""
    rng = np.random.default_rng(0)
    x, y = rng.uniform(0, 120, n), rng.uniform(0, 80, n)
    z = 2 * np.sin(x / 6) * np.cos(y / 5) + rng.normal(0, 0.05, n)
    P = np.c_[x, y, z].astype('<f4')
    with open(path, 'wb') as f:
        f.write((f'ply\nformat binary_little_endian 1.0\ncomment nube2stl unidades: mm\nelement vertex {n}\n'
                 'property float x\nproperty float y\nproperty float z\nend_header\n').encode())
        f.write(P.tobytes())


def sphere(path, n=60_000):
    """Una esfera de 30 mm de radio con bultos de 1 mm: un objeto cerrado para el modo objeto (Poisson)."""
    rng = np.random.default_rng(1)
    u, th = rng.uniform(0, 2 * np.pi, n), np.arccos(rng.uniform(-1, 1, n))
    r = 30 + np.sin(8 * u) * np.sin(8 * th)
    P = np.c_[r * np.sin(th) * np.cos(u), r * np.sin(th) * np.sin(u), r * np.cos(th)].astype('<f4')
    with open(path, 'wb') as f:
        f.write((f'ply\nformat binary_little_endian 1.0\ncomment nube2stl unidades: mm\nelement vertex {n}\n'
                 'property float x\nproperty float y\nproperty float z\nend_header\n').encode())
        f.write(P.tobytes())


def run(args, timeout=900, env=None):
    t = time.time()
    p = subprocess.run(args, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=timeout,
                       env=env)
    out = (p.stdout or '') + (p.stderr or '')
    print(f'$ {" ".join(os.path.basename(a) if i == 0 else a for i, a in enumerate(args))}  '
          f'({time.time() - t:.0f} s, código {p.returncode})')
    print('\n'.join('    ' + ln for ln in out.strip().splitlines()[-12:]))
    if p.returncode:
        raise SystemExit(f'FALLO: {os.path.basename(args[0])} terminó con el código {p.returncode}')
    return out


def main(folder, work=None):
    for s in (sys.stdout, sys.stderr):                # la consola de Windows (cp1252) no admite «›», «≈»…
        s.reconfigure(encoding='utf-8', errors='replace')
    ext = '.exe' if sys.platform == 'win32' else ''
    con = os.path.join(folder, 'nube2stl-consola' + ext)
    if not os.path.isfile(con):                       # macOS: Contents/Resources/consola
        con = os.path.join(folder, '..', 'Resources', 'consola', 'nube2stl-consola')
    gui = os.path.join(folder, 'nube2stl' + ext)
    for f in (con, gui):
        if not os.path.isfile(f):
            raise SystemExit(f'FALLO: no está {f}')
    work = work or tempfile.mkdtemp(prefix='nube2stl_comprobar_')
    os.makedirs(work, exist_ok=True)
    src, ball = os.path.join(work, 'losa.ply'), os.path.join(work, 'esfera.ply')
    cloud(src)
    sphere(ball)
    out = run([con, '--version'])
    if 'nube2stl' not in out:
        raise SystemExit('FALLO: --version no dice la versión')
    run([gui, '--version'])                           # la ventana pasa la orden a la consola (y la encuentra)
    for mode, cloud_, extra in (('alturas', src, []), ('objeto', ball, ['--poisson_depth', '8', '--cut', '0'])):
        stl = os.path.join(work, f'{mode}.stl')
        run([con, '--cli', cloud_, stl, '--mode', mode, '--target_len', '100', '--units', 'mm'] + extra)
        size = os.path.getsize(stl) if os.path.exists(stl) else 0
        if size < 10_000:
            raise SystemExit(f'FALLO: {mode}: el STL no se ha escrito ({size} bytes)')
        print(f'    {mode}: {size / 1e6:.1f} MB')
    flag = os.path.join(work, 'arranque.txt')
    env = dict(os.environ, NUBE2STL_PRUEBA_ARRANQUE=flag, NUBE2STL_NO_UPDATE='1', NUBE2STL_NO_SPLASH='1',
               XDG_CONFIG_HOME=os.path.join(work, 'config'), XDG_DATA_HOME=os.path.join(work, 'datos'))
    if sys.platform.startswith('linux') and not os.environ.get('DISPLAY'):
        env['QT_QPA_PLATFORM'] = 'offscreen'
    run([gui], timeout=300, env=env)
    if not os.path.exists(flag):
        raise SystemExit('FALLO: la ventana no llegó a abrirse')
    print('    ventana:', open(flag, encoding='utf-8').read().strip())
    print('Todo bien.')


if __name__ == '__main__':
    main(*sys.argv[1:3])
