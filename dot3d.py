"""Lectura de escaneos de Dot3D (DotProduct, ficheros .dp) como nube de puntos.

El formato no está documentado; esto es lo que se ha deducido de un escaneo de Dot3D 4.1.8 (ver
«Conversión de un escaneo Dot3D (.dp) a nube de puntos PLY», diciembre de 2026):

- Empieza por «DP_BINARY_DATA__» y una lista de registros (etiqueta uint32, longitud uint32, datos): 0 = número de
  fotogramas, 4 = matriz de la escena (9 + 3 doubles: R y t, en mm), 9 = texto del registro (versión, sensor,
  fecha, calibración).
- Luego una miniatura PNG, un bloque sin descifrar y los fotogramas clave. Cada fotograma: una cabecera (empieza
  por el entero 1000) con la pose R, t (mundo → cámara, en mm), los intrínsecos fx, fy, cx, cy, la distorsión radial
  k1, k2, k3 y la resolución; y tres PNG: color (RGB), profundidad (16 bits, mm; 0 = sin dato) y confianza (8 bits,
  mayor = mejor), las dos de 8 bits a la mitad de resolución.
- El mundo es el de la cámara del primer fotograma (Y hacia abajo). La matriz de la escena lo lleva al de Dot3D,
  con la Z hacia arriba (gravedad): p_escena = Rsᵀ (p_mundo − ts), como las poses.

Cada píxel de profundidad se pasa a un punto 3D (cámara estenopeica, sin la distorsión), con su color y una normal
calculada en la propia imagen de profundidad (hacia la cámara). Se quitan los píxeles de los saltos de profundidad
(«volantes», a medio camino entre el objeto y el fondo). Los fotogramas se juntan por vóxeles del tamaño de un píxel
a la distancia típica, para no repetir la misma superficie 10 o 20 veces: media de posición, color y normal, pesada
con la confianza (los puntos de poca confianza no se quitan, porque van por zonas y dejarían huecos, pero donde hay
otros mejores apenas cuentan).
"""
import io
import struct

import numpy as np

MAGIC = b'DP_BINARY_DATA__'
PNG = b'\x89PNG\r\n\x1a\n'
FRAME_MARK = struct.pack('<i', 1000)
MIN_CONF = 0               # confianza mínima (1–255) para usar un píxel. Quitar los de menos de 30 (donde el ruido se
                           # multiplica) dejaba huecos de 5–10 cm en la pared: la confianza baja va por zonas enteras
CONF_POWER = 2             # peso de cada punto en la media de su vóxel: (confianza / 255) ** CONF_POWER
JUMP = 0.02                # salto de profundidad con un vecino, relativo a la distancia, que marca un borde
MAX_MISSING = 3            # vecinos sin dato (de 4) a partir de los que se quita un píxel
CHUNK_FRAMES = 8           # fotogramas que se juntan de una vez (memoria acotada)


def is_dot3d(path):
    with open(path, 'rb') as f:
        return f.read(len(MAGIC)) == MAGIC


def _records(d):
    """Registros de la cabecera del fichero: {etiqueta: bytes}, hasta el texto del registro (9)."""
    out, i = {}, len(MAGIC)
    while i + 8 <= min(len(d), 1 << 16):
        tag, n = struct.unpack('<2I', d[i:i + 8])
        if tag > 64 or n > 1 << 16:
            break
        out[tag] = d[i + 8:i + 8 + n]
        i += 8 + n
        if tag == 9:
            break
    return out


def _pngs(d):
    pos, i = [], 0
    while (j := d.find(PNG, i)) >= 0:
        k = d.find(b'IEND', j)
        if k < 0:
            break
        pos.append((j, k + 8))
        i = k + 8
    return pos


def _png_kind(d, p):
    """(ancho, alto, bits, tipo de color) de la PNG en p."""
    a = p[0]
    w, h = struct.unpack('>II', d[a + 16:a + 24])
    return w, h, d[a + 24], d[a + 25]


def parse(path):
    """-> dict(frames=[dict(R, t, K, dist, color, depth, conf) con las PNG como (inicio, fin)], scene=(R, t)|None,
    text, data). No decodifica las imágenes."""
    with open(path, 'rb') as f:
        d = f.read()
    if not d.startswith(MAGIC):
        raise ValueError('No es un escaneo de Dot3D (falta la firma DP_BINARY_DATA__)')
    rec = _records(d)
    scene = None
    if len(rec.get(4, b'')) == 96:
        v = np.frombuffer(rec[4], '<f8')
        R = v[:9].reshape(3, 3)
        if np.allclose(R @ R.T, np.eye(3), atol=1e-4):
            scene = (R.copy(), v[9:].copy())
    text = rec.get(9, b'').decode('utf-8', 'replace')
    text = text[text.find('='):] if '=' in text else text
    pngs = _pngs(d)
    frames = []
    for n in range(1, len(pngs) - 2):
        kinds = [_png_kind(d, pngs[n + i]) for i in range(3)]
        # color RGB de 8 bits, profundidad gris de 16 y confianza gris de 8, seguidas
        if not (kinds[0][3] == 2 and kinds[0][2] == 8 and kinds[1][3] == 0 and kinds[1][2] == 16
                and kinds[2][3] == 0 and kinds[2][2] == 8):
            continue
        m = d.rfind(FRAME_MARK, pngs[n - 1][1], pngs[n][0])
        if m < 0 or m + 144 > pngs[n][0]:
            continue
        R = np.array(struct.unpack('<9d', d[m + 8:m + 80])).reshape(3, 3)
        t = np.array(struct.unpack('<3d', d[m + 80:m + 104]))
        K = struct.unpack('<4f', d[m + 108:m + 124])
        dist = struct.unpack('<3f', d[m + 124:m + 136])
        wh = struct.unpack('<2i', d[m + 136:m + 144])
        if not np.allclose(R @ R.T, np.eye(3), atol=1e-3) or tuple(wh) != kinds[1][:2]:
            continue
        frames.append(dict(R=R, t=t, K=K, dist=dist, color=pngs[n], depth=pngs[n + 1], conf=pngs[n + 2]))
    if not frames:
        raise ValueError('El escaneo de Dot3D no tiene fotogramas legibles (¿otra versión del formato?)')
    return dict(frames=frames, scene=scene, text=text, data=d)


def _img(d, p):
    from PIL import Image
    return np.array(Image.open(io.BytesIO(d[p[0]:p[1]])))


def _undistort(x, y, k):
    """Coordenadas normalizadas sin la distorsión radial k1, k2, k3 (inversa por iteración, como OpenCV)."""
    k1, k2, k3 = k
    xu, yu = x.copy(), y.copy()
    for _ in range(5):
        r2 = xu * xu + yu * yu
        f = 1 + r2 * (k1 + r2 * (k2 + r2 * k3))
        xu, yu = x / f, y / f
    return xu, yu


def frame_points(d, fr, min_conf=None, jump=None):
    """Puntos de un fotograma en el mundo (mm) -> (P float64, color uint8, normal float32, peso float64)."""
    min_conf = MIN_CONF if min_conf is None else min_conf
    jump = JUMP if jump is None else jump
    z = _img(d, fr['depth']).astype(np.float64)
    h, w = z.shape
    col = _img(d, fr['color'])[..., :3]
    conf = _img(d, fr['conf'])
    sy, sx = col.shape[0] / h, col.shape[1] / w
    fx, fy, cx, cy = fr['K']
    v, u = np.mgrid[0:h, 0:w]
    x, y = _undistort((u - cx) / fx, (v - cy) / fy, fr['dist'])
    pc = np.stack([x * z, y * z, z], -1)                  # (h, w, 3) en la cámara
    ok = z > 0
    # bordes: salto grande con algún vecino válido (los píxeles «volantes»), o casi aislados (MAX_MISSING de los 4
    # vecinos sin dato). Quitar todo píxel junto a uno sin dato vaciaba las zonas con datos salteados
    zp = np.pad(z, 1)
    edge = np.zeros_like(ok)
    missing = np.zeros(z.shape, np.int8)
    for dv, du in ((0, 1), (1, 0), (2, 1), (1, 2)):
        nb = zp[dv:dv + h, du:du + w]
        missing += nb <= 0
        edge |= (nb > 0) & (np.abs(nb - z) > jump * z)
    edge |= missing >= MAX_MISSING
    cs = conf[np.minimum((v * sy).astype(int), conf.shape[0] - 1), np.minimum((u * sx).astype(int), conf.shape[1] - 1)]
    keep = ok & ~edge & (cs >= min_conf)
    # normal: producto de las diferencias en la imagen (centrales, o de un lado si al otro no hay dato, o un salto),
    # hacia la cámara. Sin ningún vecino bueno en una dirección no hay normal: el píxel se quita
    good = ok & ~edge
    gp = np.pad(good, 1)
    pp = np.pad(pc, ((1, 1), (1, 1), (0, 0)))

    def diff(a, b, ga, gb):                           # a: el vecino de delante, b: el de detrás
        both = (ga & gb)[..., None]
        fwd, bwd = a - pc, pc - b
        return np.where(both, (a - b) / 2, np.where(ga[..., None], fwd, bwd)), ga | gb

    du_, oku = diff(pp[1:-1, 2:], pp[1:-1, :-2], gp[1:-1, 2:], gp[1:-1, :-2])
    dv_, okv = diff(pp[2:, 1:-1], pp[:-2, 1:-1], gp[2:, 1:-1], gp[:-2, 1:-1])
    keep &= oku & okv
    n = np.cross(du_, dv_)
    n /= np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-12)
    flip = (n * pc).sum(-1) > 0
    n[flip] *= -1
    vv, uu = np.nonzero(keep)
    R, t = fr['R'], fr['t']
    P = (pc[vv, uu] - t) @ R                              # Rᵀ (p − t): la pose va del mundo a la cámara
    N = n[vv, uu] @ R
    C = col[np.minimum((vv * sy).astype(int), col.shape[0] - 1), np.minimum((uu * sx).astype(int), col.shape[1] - 1)]
    W = (np.maximum(cs[vv, uu], 1) / 255.0) ** CONF_POWER
    return P, C, N.astype(np.float32), W


def default_voxel(frames, d):
    """Tamaño del vóxel (mm): lo que mide un píxel a la distancia mediana del primer fotograma."""
    z = _img(d, frames[0]['depth'])
    z = z[z > 0]
    zm = float(np.median(z)) if z.size else 1000.0
    return max(0.5, zm / float(frames[0]['K'][0]))


def _fuse(P, C, N, W, voxel, origin):
    """Suma por vóxel, pesada con la confianza -> (claves, Σw, Σw·P, Σw·C, Σw·N)."""
    key = np.floor((P - origin) / voxel).astype(np.int64)
    lin = (key[:, 0] << 42) + (key[:, 1] << 21) + key[:, 2]
    k, inv = np.unique(lin, return_inverse=True)
    sw = np.bincount(inv, W, len(k))
    sp, sc, sn = np.zeros((len(k), 3)), np.zeros((len(k), 3)), np.zeros((len(k), 3))
    for s, x in ((sp, P), (sc, C), (sn, N)):
        for j in range(3):
            s[:, j] = np.bincount(inv, W * x[:, j], len(k))
    return k, sw, sp, sc, sn


def read(path, voxel=None, log=lambda s: None):
    """Escaneo .dp -> dict(xyz (mm, en la escena de Dot3D: Z arriba), rgb uint8, nrm float32, info)."""
    S = parse(path)
    d, frames = S['data'], S['frames']
    voxel = voxel or default_voxel(frames, d)
    origin = None
    acc = None
    total = 0
    for i in range(0, len(frames), CHUNK_FRAMES):
        Ps, Cs, Ns, Ws = zip(*(frame_points(d, fr) for fr in frames[i:i + CHUNK_FRAMES]))
        P, C, N = np.concatenate(Ps), np.concatenate(Cs).astype(np.float64), np.concatenate(Ns).astype(np.float64)
        W = np.concatenate(Ws)
        total += len(P)
        if origin is None:
            origin = np.floor(P.min(0) / voxel) * voxel - 1e5 * voxel      # cabe en 21 bits por eje
        part = _fuse(P, C, N, W, voxel, origin)
        if acc is None:
            acc = part
        else:                                             # juntar con lo anterior, sumando en los vóxeles comunes
            k = np.concatenate([acc[0], part[0]])
            u, inv = np.unique(k, return_inverse=True)
            cnt = np.bincount(inv, np.concatenate([acc[1], part[1]]), len(u))
            sums = []
            for a, b in zip(acc[2:], part[2:]):
                x = np.concatenate([a, b])
                sums.append(np.stack([np.bincount(inv, x[:, j], len(u)) for j in range(3)], 1))
            acc = (u, cnt, *sums)
    _, cnt, sp, sc, sn = acc
    P = sp / cnt[:, None]
    C = (sc / cnt[:, None]).round().clip(0, 255).astype(np.uint8)
    N = sn / np.maximum(np.linalg.norm(sn, axis=1, keepdims=True), 1e-12)
    if S['scene'] is not None:                            # a la escena de Dot3D: Z hacia arriba
        Rs, ts = S['scene']
        P = (P - ts) @ Rs
        N = N @ Rs
    log(f'Dot3D: {len(frames)} fotogramas, {total:,} puntos juntados en {len(P):,} (vóxel de {voxel:.1f} mm)'
        + ('' if S['scene'] is not None else '; sin la matriz de la escena: ejes de la primera cámara'))
    info = dict(frames=len(frames), raw=total, voxel=voxel, scene=S['scene'] is not None, text=S['text'])
    return dict(xyz=P, rgb=C, nrm=N.astype(np.float32), info=info)
