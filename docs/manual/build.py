"""Monta el manual: site/index.html (web) y site/nube2stl_manual.pdf (A4), con las imágenes en site/img/.

El texto está en parte1…5.html y el estilo en estilo.css. Las capturas (out/*.png) se hacen con el programa real
y no están en el repositorio; el manual publicado está en https://matelec.qfa.uam.es/es/nube2stl/manual/
Uso: python3 build.py [versión] [--pdf]   (el PDF necesita google-chrome)."""
import html
import os
import re
import subprocess
import sys
import unicodedata

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, 'site')
IMG = os.path.join(SITE, 'img')
os.makedirs(IMG, exist_ok=True)
VERSION = sys.argv[1] if len(sys.argv) > 1 else '0.28.2'
FECHA = 'diciembre de 2026'
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))


def slug(t):
    t = unicodedata.normalize('NFKD', html.unescape(re.sub(r'<[^>]+>', '', t))).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')[:48]


# ---------------------------------------------------------------- cuerpo
body = ''.join(open(os.path.join(HERE, f'parte{i}.html'), encoding='utf-8').read() for i in range(1, 6))

# ids para los h3 que no lo tengan
used = set(re.findall(r'id="([^"]+)"', body))


def add_id(m):
    attrs, text = m.group(1), m.group(2)
    if 'id=' in attrs:
        return m.group(0)
    s = base = slug(text) or 'apartado'
    k = 2
    while s in used:
        s = f'{base}-{k}'
        k += 1
    used.add(s)
    return f'<h3{attrs} id="{s}">{text}</h3>'


body = re.sub(r'<h3([^>]*)>(.*?)</h3>', add_id, body, flags=re.S)

# numeración de las figuras, por capítulo
def renumber(m):
    sec = m.group(0)
    num = re.search(r'<span class="chnum">Capítulo (\d+)</span>', sec)
    k = [0]

    def one(_):
        k[0] += 1
        return f'<b>Figura {num.group(1)}.{k[0]}.</b>' if num else f'<b>Figura A.{k[0]}.</b>'
    return re.sub(r'<b>Figura [0-9A-Z]+\.\d+\.</b>', one, sec)


body = re.sub(r'<section class="ch".*?</section>', renumber, body, flags=re.S)

# índice
toc = []
for sec in re.finditer(r'<section class="ch" id="([^"]+)">(.*?)</section>', body, flags=re.S):
    sid, inner = sec.group(1), sec.group(2)
    num = re.search(r'<span class="chnum">(.*?)</span>', inner).group(1)
    title = re.search(r'<h2>(.*?)</h2>', inner, flags=re.S).group(1)
    n = num.replace('Capítulo ', '')
    subs = re.findall(r'<h3[^>]*id="([^"]+)"[^>]*>(.*?)</h3>', inner, flags=re.S)
    toc.append((sid, n, re.sub(r'<[^>]+>', '', title), [(a, re.sub(r'<[^>]+>', '', b)) for a, b in subs]))


def toc_html(deep):
    out = ['<ol>']
    for sid, n, title, subs in toc:
        lab = f'{n}. {title}' if n.isdigit() else f'{n}: {title}'
        out.append(f'<li><a href="#{sid}">{html.escape(lab, quote=False)}</a>')
        if deep and subs:
            out.append('<ol>' + ''.join(f'<li><a href="#{a}">{html.escape(b, quote=False)}</a></li>' for a, b in subs)
                       + '</ol>')
        out.append('</li>')
    out.append('</ol>')
    return ''.join(out)


# ---------------------------------------------------------------- imágenes
def jpg(src, name, maxw=1800):
    dst = os.path.join(IMG, name)
    if os.path.exists(dst) and os.path.getmtime(dst) >= os.path.getmtime(src):
        return
    im = Image.open(src).convert('RGB')
    if im.width > maxw:
        im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    im.save(dst, quality=84, optimize=True, progressive=True)


needed = sorted(set(re.findall(r'src="img/([^"]+)"', body)))
missing = []
for n in needed:
    stem = n[:-4]
    for cand in (os.path.join(HERE, 'out', stem + '.png'), os.path.join(REPO, 'ayuda_img', stem + '.png'),
                 os.path.join(HERE, 'extra', stem + '.png'), os.path.join(HERE, 'extra', stem + '.jpg')):
        if os.path.exists(cand):
            jpg(cand, n)
            break
    else:
        missing.append(n)
jpg(os.path.join(HERE, 'out', '03_malla_textura.png'), 'portada.jpg')
Image.open(os.path.join(REPO, 'iconos', 'logo.png')).convert('RGBA').resize((128, 128)).save(
    os.path.join(IMG, 'logo.png'))
if missing:
    print('FALTAN', len(missing), 'imágenes:', ' '.join(missing))

# ---------------------------------------------------------------- página
css = open(os.path.join(HERE, 'estilo.css'), encoding='utf-8').read()
page = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Manual de nube2stl</title>
<meta name="description" content="Manual de uso de nube2stl, con capturas: de la nube de puntos de un escaneo 3D a la pieza imprimible o la copia digital.">
<link rel="icon" href="img/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">
<style>
{css}
</style>
</head>
<body>
<header class="top">
  <div class="in">
    <a class="brand" href="#"><img src="img/logo.png" alt="">nube2stl · Manual</a>
    <span class="sp"></span>
    <a class="btn" href="/es/nube2stl/">Web del programa</a>
    <button class="btn" id="themebtn" type="button" aria-label="Cambiar tema">◐</button>
    <a class="btn pri" href="nube2stl_manual.pdf" download>⬇ PDF</a>
  </div>
</header>

<div class="cover">
  <div class="in">
    <div>
      <div class="kick">Manual de uso · versión {VERSION}</div>
      <h1>De la nube de puntos <span>a la pieza impresa</span></h1>
      <p>Guía completa de nube2stl con capturas del programa: cómo abrir un escaneo, elegir el tipo de pieza, ajustar el
      tamaño y la orientación, generar una pieza cerrada, comprobar su fidelidad y guardarla para imprimir o archivar.</p>
      <div class="meta">Jorge Sánchez-Marcos · Dpto. de Química Física Aplicada, Universidad Autónoma de Madrid ·
      {FECHA}<br>Software libre (Apache 2.0) · github.com/sullymike/nube2stl · DOI 10.5281/zenodo.24842255</div>
    </div>
    <div class="shot"><img src="img/portada.jpg" alt="Réplica de un mural en la ventana de nube2stl"></div>
  </div>
  <div class="bar"></div>
</div>

<div class="layout">
  <nav class="toc" aria-label="Índice">
    <div class="h">Índice</div>
    {toc_html(True)}
  </nav>
  <main>
    <div class="toc-print">
      <h2>Índice</h2>
      {toc_html(True)}
    </div>
{body}
  </main>
</div>

<footer><div class="in">nube2stl {VERSION} · Manual de uso · {FECHA} · <a href="https://github.com/sullymike/nube2stl">GitHub</a> ·
<a href="https://doi.org/10.5281/zenodo.24842255">DOI 10.5281/zenodo.24842255</a></div></footer>

<dialog id="lb"><img alt=""></dialog>
<script>
(function(){{
  var root = document.documentElement, KEY = "nube2stl-theme";
  try {{ var t = localStorage.getItem(KEY); if (t) root.setAttribute("data-theme", t); }} catch (e) {{}}
  document.getElementById("themebtn").addEventListener("click", function(){{
    var dark = root.getAttribute("data-theme") === "dark" ||
      (!root.getAttribute("data-theme") && matchMedia("(prefers-color-scheme: dark)").matches);
    var t = dark ? "light" : "dark"; root.setAttribute("data-theme", t);
    try {{ localStorage.setItem(KEY, t); }} catch (e) {{}}
  }});
  var lb = document.getElementById("lb"), li = lb.querySelector("img");
  document.querySelectorAll("main figure img").forEach(function(im){{
    im.addEventListener("click", function(){{ li.src = im.src; li.alt = im.alt;
      if (lb.showModal) lb.showModal(); }});
  }});
  lb.addEventListener("click", function(){{ lb.close(); }});
  var links = {{}}; document.querySelectorAll("nav.toc a").forEach(function(a){{ links[a.getAttribute("href").slice(1)] = a; }});
  if ("IntersectionObserver" in window) {{
    var io = new IntersectionObserver(function(es){{
      es.forEach(function(e){{ if (e.isIntersecting) {{
        document.querySelectorAll("nav.toc a.on").forEach(function(x){{ x.classList.remove("on"); }});
        var a = links[e.target.id]; if (a) a.classList.add("on"); }} }});
    }}, {{rootMargin: "-20% 0px -70% 0px"}});
    document.querySelectorAll("main section.ch, main h3[id]").forEach(function(s){{ io.observe(s); }});
  }}
}})();
</script>
</body>
</html>
'''
open(os.path.join(SITE, 'index.html'), 'w', encoding='utf-8').write(page)
print('index.html', len(page) // 1024, 'kB ·', len(needed), 'imágenes')

if '--pdf' in sys.argv:
    pdf = os.path.join(SITE, 'nube2stl_manual.pdf')
    # para el PDF, las imágenes se cargan todas (sin «lazy»)
    tmp = os.path.join(SITE, '_print.html')
    open(tmp, 'w', encoding='utf-8').write(page.replace(' loading="lazy"', ''))
    subprocess.run(['google-chrome', '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                    '--run-all-compositor-stages-before-draw', '--virtual-time-budget=20000',
                    f'--print-to-pdf={pdf}', 'file://' + tmp], check=True, stderr=subprocess.DEVNULL,
                   timeout=300)
    os.remove(tmp)
    print('PDF', os.path.getsize(pdf) // 1024, 'kB')
