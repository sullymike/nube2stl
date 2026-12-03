"""Textura de la malla: la imagen del escaneo pegada a la malla, con el detalle de la nube y no el de los vértices.

El color por vértice (PLY, OBJ, 3MF) tiene tanto detalle como vértices tiene la malla: en el mural de Dot3D a 1:1,
con aristas de 13 mm en la cara, la imagen era unas 4 veces más basta que la nube (un punto cada 3 mm). Con una
textura, el color va en una imagen aparte, a la separación de los puntos, sean los triángulos grandes o pequeños.

Cómo se hace (solo numpy y scipy: va también en la versión de macOS, que no lleva PyMeshLab):
1. Trozos (cartas): cada triángulo se asigna a una de las 6 direcciones (±X, ±Y, ±Z) según su normal, y a «con
   escaneo» o «sin escaneo» (base, trasera y paredes que añade el programa). Los triángulos vecinos con la misma
   asignación forman un trozo.
2. Cada trozo se proyecta sobre el plano perpendicular a su dirección (la inclinación como mucho reduce la
   resolución a 1/√3) a un píxel por separación de los puntos; los trozos sin escaneo, 8 veces más bastos.
3. Los trozos se colocan en filas en una sola imagen, con 2 píxeles de margen.
4. Cada píxel toma el color de los puntos de la nube más cercanos a su punto de la malla (media ponderada por la
   distancia; la nube se lleva a la pieza con Result.xform). Sin escaneo cerca, el color de los vértices.
5. Los márgenes se rellenan con el color de al lado, para que no se vean costuras al ampliar.
"""
import numpy as np

MAX_TEXELS = 64_000_000           # tamaño máximo de la imagen (8000 × 8000); si no cabe, píxeles más grandes
MAX_SIDE = 16_384                 # lado máximo de la imagen (lo que aceptan las tarjetas gráficas)
COARSE = 8                        # los trozos sin escaneo, con píxeles 8 veces más grandes
PAD = 2                           # margen alrededor de cada trozo (píxeles)
MAX_CLOUD = 4_000_000


def _cloud_in_piece(r, p, rgb):
    T = np.asarray(r.xform, np.float64)
    if len(p) > MAX_CLOUD:
        k = np.random.default_rng(0).choice(len(p), MAX_CLOUD, replace=False)
        p, rgb = p[k], rgb[k]
    return np.asarray(p, np.float64) @ T[:3, :3].T + T[:3, 3], np.asarray(rgb)


def _charts(V, F, scanned):
    """Etiqueta de trozo de cada triángulo y su dirección (0..5: +X −X +Y −Y +Z −Z)."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    ax = np.abs(n).argmax(1)
    direction = 2 * ax + (n[np.arange(len(F)), ax] < 0)
    label = direction * 2 + scanned
    e = np.sort(np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]), 1).astype(np.int64)
    fid = np.tile(np.arange(len(F)), 3)
    key = e[:, 0] * (len(V) + 1) + e[:, 1]
    o = np.argsort(key, kind='stable')
    key, fid = key[o], fid[o]
    same = key[1:] == key[:-1]
    a, b = fid[:-1][same], fid[1:][same]
    keep = label[a] == label[b]
    g = coo_matrix((np.ones(keep.sum()), (a[keep], b[keep])), shape=(len(F), len(F)))
    _, comp = connected_components(g, directed=False)
    return comp, direction


def _pack(sizes):
    """Coloca rectángulos (w, h) en filas. -> (posiciones (n, 2), ancho, alto)."""
    order = np.argsort(-sizes[:, 1], kind='stable')
    W = int(max(np.ceil(np.sqrt((sizes[:, 0] * sizes[:, 1]).sum() * 1.08)), sizes[:, 0].max()))
    pos = np.zeros((len(sizes), 2), np.int64)
    x = y = rowh = 0
    for i in order:
        w, h = sizes[i]
        if x + w > W:
            x, y, rowh = 0, y + rowh, 0
        pos[i] = (x, y)
        x += w
        rowh = max(rowh, h)
    return pos, W, y + rowh


def _layout(V, F, comp, direction, scanned_c, texel):
    """Coordenadas de cada esquina de triángulo en la imagen (píxeles) y tamaño de la imagen."""
    drop = direction // 2                                   # eje que se pierde al proyectar
    keep = np.array([[1, 2], [0, 2], [0, 1]])[drop]          # (nF, 2)
    W3 = V[F]                                               # (nF, 3, 3)
    uv = np.take_along_axis(W3, np.repeat(keep[:, None, :], 3, 1), 2)   # (nF, 3, 2) en mm
    scale = np.where(scanned_c[comp], 1.0 / texel, 1.0 / (texel * COARSE))
    uv = uv * scale[:, None, None]
    nc = comp.max() + 1
    lo = np.full((nc, 2), np.inf)
    hi = np.full((nc, 2), -np.inf)
    np.minimum.at(lo, comp, uv.min(1))
    np.maximum.at(hi, comp, uv.max(1))
    sizes = np.ceil(hi - lo).astype(np.int64) + 2 * PAD + 1
    pos, Wd, Ht = _pack(sizes)
    uv = uv - lo[comp][:, None, :] + PAD + pos[comp][:, None, :]
    return uv, Wd, Ht


def _raster(uv, chunk=200_000):
    """Píxeles cuyo centro cae dentro de cada triángulo: (triángulo, x, y, coordenadas baricéntricas (n, 3))."""
    out = []
    for s in range(0, len(uv), chunk):
        t = uv[s:s + chunk]
        x0 = np.floor(t[:, :, 0].min(1) - 0.5).astype(np.int64)
        y0 = np.floor(t[:, :, 1].min(1) - 0.5).astype(np.int64)
        x1 = np.ceil(t[:, :, 0].max(1) - 0.5).astype(np.int64)
        y1 = np.ceil(t[:, :, 1].max(1) - 0.5).astype(np.int64)
        nx, ny = x1 - x0 + 1, y1 - y0 + 1
        cnt = nx * ny
        tid = np.repeat(np.arange(len(t)), cnt)
        k = np.arange(cnt.sum()) - np.repeat(np.cumsum(cnt) - cnt, cnt)
        px = x0[tid] + k % nx[tid]
        py = y0[tid] + k // nx[tid]
        a, b, c = t[tid, 0], t[tid, 1], t[tid, 2]
        cx, cy = px + 0.5, py + 0.5
        d = (b[:, 1] - c[:, 1]) * (a[:, 0] - c[:, 0]) + (c[:, 0] - b[:, 0]) * (a[:, 1] - c[:, 1])
        d = np.where(np.abs(d) < 1e-12, 1e-12, d)
        l0 = ((b[:, 1] - c[:, 1]) * (cx - c[:, 0]) + (c[:, 0] - b[:, 0]) * (cy - c[:, 1])) / d
        l1 = ((c[:, 1] - a[:, 1]) * (cx - c[:, 0]) + (a[:, 0] - c[:, 0]) * (cy - c[:, 1])) / d
        l2 = 1 - l0 - l1
        ins = (l0 >= -1e-6) & (l1 >= -1e-6) & (l2 >= -1e-6)
        out.append((tid[ins] + s, px[ins], py[ins], np.c_[l0, l1, l2][ins]))
    return [np.concatenate(z) for z in zip(*out)]


def _dilate(img, filled, n):
    """Rellena n píxeles alrededor de lo pintado con la media de los vecinos pintados (márgenes sin costuras)."""
    img = img.astype(np.float32)
    for _ in range(n):
        acc = np.zeros_like(img)
        cnt = np.zeros(filled.shape, np.float32)
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            sf = np.roll(filled, (dy, dx), (0, 1))
            acc += np.roll(img * filled[..., None], (dy, dx), (0, 1))
            cnt += sf
        new = ~filled & (cnt > 0)
        img[new] = acc[new] / cnt[new][:, None]
        filled = filled | new
    return img, filled


def bake(r, p, rgb, log=lambda s: None):
    """Textura de r a partir de la nube p (mm, sin transformar) con colores rgb (uint8). -> dict(uv=(nF, 3, 2)
    coordenadas de textura de cada esquina (0..1, v hacia arriba), image=(H, W, 3) uint8, texel=mm por píxel), o
    None si no se puede (sin color o sin la transformación nube -> pieza)."""
    from scipy.spatial import cKDTree
    if rgb is None or p is None or not len(p) or r.xform is None:
        return None
    Q, C = _cloud_in_piece(r, p, rgb)
    V, F = np.asarray(r.verts, np.float64), np.asarray(r.tris, np.int64)
    tree = cKDTree(Q)
    sub = Q[:: max(1, len(Q) // 20_000)]
    sp = float(np.median(tree.query(sub, 2, workers=-1)[0][:, 1]))       # separación de los puntos (mm de la pieza)
    near = max(3 * sp, 2 * r.cell, 0.5)
    d0 = tree.query(V[F].mean(1), 1, distance_upper_bound=near, workers=-1)[0]
    scanned = np.isfinite(d0)
    comp, direction = _charts(V, F, scanned.astype(np.int64))
    scanned_c = np.zeros(comp.max() + 1, bool)
    scanned_c[comp[scanned]] = True
    texel = max(sp, 1e-6)
    for _ in range(12):
        uv, Wd, Ht = _layout(V, F, comp, direction, scanned_c, texel)
        if Wd * Ht <= MAX_TEXELS and max(Wd, Ht) <= MAX_SIDE:
            break
        texel *= max(1.15, np.sqrt(Wd * Ht / MAX_TEXELS) * 1.02, max(Wd, Ht) / MAX_SIDE * 1.02)
    tid, px, py, bc = _raster(uv)
    pts = (V[F[tid]] * bc[:, :, None]).sum(1)
    img = np.zeros((Ht, Wd, 3), np.float32)
    filled = np.zeros((Ht, Wd), bool)
    fallback = (np.asarray(r.vcolors, np.float32)[F[tid]] * bc[:, :, None]).sum(1) if r.vcolors is not None \
        else np.full((len(tid), 3), 140.0, np.float32)
    col = fallback.copy()
    for s in range(0, len(pts), 1_000_000):
        d, j = tree.query(pts[s:s + 1_000_000], 4, distance_upper_bound=near, workers=-1)
        ok = np.isfinite(d)
        w = np.where(ok, 1.0 / (d + 0.25 * sp), 0.0)
        ws = w.sum(1)
        has = ws > 0
        jj = np.where(ok, j, 0)
        c = (C[jj].astype(np.float32) * w[:, :, None]).sum(1) / np.maximum(ws, 1e-12)[:, None]
        col[s:s + 1_000_000][has] = c[has]
    img[py, px] = col
    filled[py, px] = True
    img, _ = _dilate(img, filled, PAD + 1)
    uv01 = np.empty_like(uv)
    uv01[..., 0] = uv[..., 0] / Wd
    uv01[..., 1] = 1 - uv[..., 1] / Ht                      # en OBJ, v = 0 es el borde de abajo de la imagen
    log(f'Textura: {Wd} × {Ht} píxeles de {texel:.2f} mm ({comp.max() + 1:,} trozos; '
        f'{100 * scanned.mean():.0f} % de los triángulos con escaneo)')
    return dict(uv=uv01.astype(np.float32), image=np.clip(img + 0.5, 0, 255).astype(np.uint8), texel=texel,
                chart=comp)


def write_obj(path, r, meta_line):
    """OBJ con textura: path (.obj) + mismo nombre .mtl y .jpg. Los vértices llevan también su color (para los
    programas que no leen la textura)."""
    import os
    from PIL import Image
    tex = r.texture
    stem = os.path.splitext(path)[0]
    name = os.path.basename(stem)
    Image.fromarray(tex['image']).save(stem + '.jpg', quality=92)
    with open(stem + '.mtl', 'w', encoding='utf-8') as f:
        f.write(f'# {meta_line}\nnewmtl escaneo\nKa 1 1 1\nKd 1 1 1\nKs 0 0 0\nillum 1\nmap_Kd {name}.jpg\n')
    F = np.asarray(r.tris, np.int64)
    # una coordenada de textura por (vértice, trozo): los vecinos del mismo trozo la comparten
    key = F * (int(tex['chart'].max()) + 1) + np.asarray(tex['chart'], np.int64)[:, None]
    ukey, first, inv = np.unique(key.ravel(), return_index=True, return_inverse=True)
    vt = tex['uv'].reshape(-1, 2)[first]
    with open(path, 'w', encoding='utf-8') as f:
        f.write(f'# {meta_line}\nmtllib {name}.mtl\n')
        if r.vcolors is not None:
            np.savetxt(f, np.c_[r.verts, r.vcolors / 255.0], fmt='v %.4f %.4f %.4f %.3f %.3f %.3f')
        else:
            np.savetxt(f, r.verts, fmt='v %.4f %.4f %.4f')
        np.savetxt(f, vt, fmt='vt %.6f %.6f')
        f.write('usemtl escaneo\n')
        t = inv.reshape(-1, 3) + 1
        np.savetxt(f, np.c_[F[:, 0] + 1, t[:, 0], F[:, 1] + 1, t[:, 1], F[:, 2] + 1, t[:, 2]],
                   fmt='f %d/%d %d/%d %d/%d')
    return [stem + '.mtl', stem + '.jpg']
