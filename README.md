<p align="center">
  <img src="iconos/logo.png" width="110" alt="">
</p>

<h1 align="center">nube2stl</h1>

<p align="center">
  <b>De la nube de puntos de un escaneo a una pieza lista para imprimir en 3D.</b><br>
  Lápidas, relieves, frisos, columnas, grabados sobre roca, vasijas, fragmentos de cerámica, salas y terrenos.
</p>

<p align="center">
  <a href="https://github.com/sullymike/nube2stl/releases/latest"><img src="https://img.shields.io/github/v/release/sullymike/nube2stl?label=versi%C3%B3n&color=e8742b" alt="Versión"></a>
  <a href="https://github.com/sullymike/nube2stl/releases"><img src="https://img.shields.io/github/downloads/sullymike/nube2stl/total?label=descargas&color=2f6f86" alt="Descargas"></a>
  <a href="https://github.com/sullymike/nube2stl/actions/workflows/pruebas.yml"><img src="https://github.com/sullymike/nube2stl/actions/workflows/pruebas.yml/badge.svg" alt="Pruebas"></a>
  <img src="https://img.shields.io/badge/Windows%20%C2%B7%20Linux%20%C2%B7%20macOS-informational" alt="Windows, Linux y macOS">
  <a href="LICENSE"><img src="https://img.shields.io/badge/licencia-Apache%202.0-lightgrey" alt="Licencia Apache 2.0"></a>
  <a href="https://doi.org/10.5281/zenodo.24842255"><img src="https://zenodo.org/badge/DOI/10.5281/zenodo.24842255.svg" alt="DOI 10.5281/zenodo.24842255"></a>
</p>

<p align="center">
  <a href="https://github.com/sullymike/nube2stl/releases/latest"><b>⬇ Descargar</b></a> ·
  <a href="https://matelec.qfa.uam.es/es/nube2stl/#video"><b>▶ Vídeo</b></a> ·
  <a href="https://matelec.qfa.uam.es/es/nube2stl/">Web</a> ·
  <a href="#qué-hace">Qué hace</a> ·
  <a href="#ejemplos">Ejemplos</a> ·
  <a href="#cómo-se-usa">Cómo se usa</a> ·
  <a href="https://matelec.qfa.uam.es/es/nube2stl/manual/"><b>📖 Manual</b></a> ·
  <a href="ayuda.html">Ayuda de referencia</a>
</p>

<p align="center">
  <img src="docs/img/ventana.jpg" alt="Ventana de nube2stl con la réplica de un mural en la pestaña Malla 3D">
</p>

Escaneas una pieza con el móvil, un escáner de mano o fotogrametría y obtienes una **nube de puntos**: millones de
puntos sueltos, a veces con huecos, ruido y sin fondo. Con eso no se puede imprimir. **nube2stl** la convierte en una
**malla cerrada**, con base y paredes, a la medida y la resolución de tu impresora. También hace copias a tamaño real
(para fresar, para un visor web…) sin pensar en ninguna impresora.

Está pensado para **patrimonio, arqueología y museos**, pero vale para cualquier objeto escaneado. Todo se hace en tu
ordenador, sin conexión y sin enviar nada a ningún sitio.

## Vídeo: cómo se usa

Los siete pasos en un minuto, con un escaneo real: de la nube de puntos de un mural a la réplica lista para imprimir.
Pulsa la imagen para verlo en la web del programa
([también en inglés](https://matelec.qfa.uam.es/en/nube2stl/#video)).

<p align="center">
  <a href="https://matelec.qfa.uam.es/es/nube2stl/#video"><img src="docs/img/video.jpg" width="820" alt="Vídeo: cómo se usa nube2stl"></a>
</p>

## Qué hace

- **Lee casi cualquier escaneo:** nubes PLY, XYZ, PTS, CSV y TXT, LiDAR LAS/LAZ, E57, escaneos de Dot3D (`.dp`) y
  mallas OBJ y STL. Con millones de puntos: calcula antes cuánta memoria va a hacer falta.
- **Propone el tipo de pieza** mirando la forma de la nube, y un **asistente** te lleva paso a paso.
- **Ocho maneras de reconstruir**, una para cada caso (ver [la tabla](#qué-puedes-escanear)).
- **Orienta la pieza:** busca el plano de la cara y cuadra el giro con los renglones de una inscripción.
- **La deja a la medida de tu impresora:** tamaño o escala (1:10, 1:20…), boquilla y altura de capa. Avisa si el
  relieve va a quedar en pocas capas y puede **realzar lo pequeño** (letras gastadas) sin deformar el resto.
- **Mapa de desviación:** cuánto se parece la pieza al escaneo, en milímetros, punto a punto.
- **Acabados:** base, marco, rótulo grabado con el nombre y la escala, molde (negativo) y piezas huecas para ahorrar
  material.
- **Color e imagen del escaneo:** guarda el OBJ con la foto del escaneo como textura, y el GLB para visores web.
- **Une varias nubes** (dos tandas de escaneo, la base aparte) y **compara dos escaneos** de la misma pieza para ver
  el deterioro.
- **Ficha PDF** de cada pieza y un **registro** con los ajustes usados, para poder repetirla igual.
- **Muchas nubes de una vez**, con un resumen en CSV, y línea de comandos para automatizar.

## Ejemplos

Dos escaneos reales. A la izquierda, la nube de puntos; a la derecha, lo que sale.

**Mural de hormigón** (escaneo de Dot3D, 1,9 millones de puntos, unos 4,5 × 2,6 m): réplica a escala 1:15, de
30 cm de ancho, con la imagen del escaneo encima.

<p align="center"><img src="docs/img/mural.jpg" alt="Nube de puntos de un mural y la réplica con su color"></p>

La misma pieza sin color, para ver la forma, y el relieve sombreado visto de frente:

<p align="center"><img src="docs/img/mural_forma.jpg" alt="La réplica del mural en color piedra y su relieve sombreado"></p>

**Bloque con letras en los laterales** (tres escaneos unidos, 29 millones de puntos): reconstruido como objeto
completo, a 20 cm, con las letras y los símbolos de la cara.

<p align="center"><img src="docs/img/laterales.jpg" alt="Nube de puntos de un bloque con letras y la pieza reconstruida"></p>

El programa trae además diez ejemplos sintéticos (lápida, columna, roca con grabados, vasija, fragmento de olla,
cisterna, terreno…) para probarlo sin tener ningún escaneo: *Ayuda › Abrir un ejemplo*.

## Qué puedes escanear

| Tipo de pieza | Para qué | Cómo lo hace |
|---|---|---|
| **Relieve** | Lápidas, frisos, placas, fachadas | Mapa de alturas de la cara, cerrado con paredes y base |
| **Curvo** | Columnas, miliarios, aras, vasijas | Ajusta un cilindro, un cono o una superficie de revolución y la desenrolla |
| **Grabado** | Petroglifos, grafitos, icnitas | Quita la forma de la roca para que el grabado no se pierda |
| **Bloque** | Sillares, esquinas de friso | La cara y lo que se ve de los laterales; las esquinas, cara por cara |
| **Objeto** | Estatuas, vasijas, capiteles | Reconstrucción completa (Poisson), cortada por abajo para que apoye |
| **Fragmento** | Bordes y panzas de cerámica a torno | Busca el eje y reconstruye la pieza entera o saca su perfil |
| **Interior** | Salas, cuevas, cisternas | Maqueta en corte, como una casa de muñecas, o el hueco como sólido |
| **Terreno** | Yacimientos, ruinas, LiDAR aéreo | Maqueta cerrada hasta una base plana |

## Descargar

Ve a la **[última versión](https://github.com/sullymike/nube2stl/releases/latest)** y, en *Assets*, baja el fichero
de tu sistema. No hace falta instalar Python.

| Sistema | Para instalar | Sin instalar |
|---|---|---|
| Windows 10 u 11 (64 bits) | `…-windows-x64-instalador.exe` | `…-windows-x64-portatil.zip` |
| Linux x86_64 (Ubuntu 22.04+) | `nube2stl_…_amd64.deb` | `…-linux-x86_64.AppImage` o `.tar.gz` |
| macOS Apple Silicon (M1…) | `…-macos-arm64.dmg` | `…-macos-arm64.zip` |
| macOS Intel | `…-macos-x86_64.dmg` | `…-macos-x86_64.zip` |

Los ejecutables no están firmados. En Windows, si sale el aviso azul: *Más información › Ejecutar de todas formas*.
En macOS, la primera vez: clic derecho › *Abrir*.

El programa avisa cuando hay una versión nueva y se actualiza desde *Ayuda › Buscar actualizaciones*.

## Cómo se usa

La barra de pasos de arriba de la ventana marca por dónde vas:

1. **Abrir** la nube.
2. **Revisar la nube:** quitar puntos sueltos y recortar lo que sobra (suelo, trípode, otras piezas).
3. **Tipo y tamaño:** qué has escaneado, y a qué tamaño o escala la quieres.
4. **Orientar:** qué va arriba y desde dónde se mira.
5. **Vista previa:** una versión rápida para ver si va bien.
6. **Generar** la pieza definitiva y mirar el mapa de desviación.
7. **Guardar** en STL, 3MF, OBJ, PLY o GLB, con su ficha PDF si quieres.

El **[manual de uso](https://matelec.qfa.uam.es/es/nube2stl/manual/)** lo explica todo paso a paso con capturas del
programa: 15 capítulos, de abrir el primer escaneo a unir nubes, comparar escaneos y documentar las piezas. También
en [PDF para imprimir](docs/manual/nube2stl_manual.pdf) (50 páginas).

La ayuda de referencia, con cada parámetro y ejemplos de cómo cambia la pieza, está dentro del programa (tecla
**F1**) y en [`ayuda.html`](ayuda.html).

---

## Cómo citar

Si nube2stl te ha sido útil en un trabajo, una exposición o una publicación, cítalo con su DOI de Zenodo:

> Sánchez-Marcos, J. (2026). *nube2stl: from point clouds of heritage scans to 3D-printable objects* [Software].
> Universidad Autónoma de Madrid. https://doi.org/10.5281/zenodo.24842255

```bibtex
@software{nube2stl,
  author    = {S{\'a}nchez-Marcos, Jorge},
  title     = {nube2stl: from point clouds of heritage scans to 3D-printable objects},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24842255},
  url       = {https://doi.org/10.5281/zenodo.24842255},
  license   = {Apache-2.0}
}
```

Ese DOI apunta siempre a la última versión. Cada versión tiene también el suyo propio, en
[Zenodo](https://doi.org/10.5281/zenodo.24842255) (columna *Versions*), por si quieres citar la que usaste. GitHub
da la cita en otros formatos con **Cite this repository**, a la derecha de la página (sale de `CITATION.cff`).

---

## Para desarrolladores

<details>
<summary><b>Instalar desde el código</b></summary>

Hace falta **Python 3.10, 3.11 o 3.12**, porque Open3D aún no existe para versiones más nuevas. También hace falta
**git**, para poder actualizar con un clic.

- Windows: Python de [python.org](https://www.python.org/downloads/windows/) y git de [git-scm.com](https://git-scm.com/).
- Ubuntu: `sudo apt install git python3-venv`.

```sh
git clone https://github.com/sullymike/nube2stl.git
cd nube2stl
./instalar_linux.sh          # Windows: doble clic en instalar_windows.bat
```

La instalación crea `.venv` dentro de la carpeta con las librerías de `requisitos.txt`. Ocupa unos 2 GB y tarda unos
minutos.

Para abrirlo:

- **Linux:** `python3 nube2stl.py`, que usa `.venv` solo.
- **Windows:** doble clic en `abrir_nube2stl.bat`. También puedes arrastrar un `.ply` encima del fichero.

Si no tienes git, descarga *Source code (zip)* de la última versión, descomprímela e instálala igual.

</details>

<details>
<summary><b>Actualizar</b></summary>

Al abrirse, el programa mira en GitHub si hay una versión nueva, como mucho una vez al día. Si la hay, lo avisa en la
barra de estado. **Ayuda › Buscar actualizaciones…** enseña las novedades y la instala:

- **Instalado con git:** hace `git pull`. Si has tocado a mano algún fichero, no actualiza y te dice cuáles son.
- **Instalado desde un .zip:** descarga la versión nueva y copia sus ficheros encima. Los ficheros de antes se guardan en
  `.anterior/<versión>/`.
- **Si ha cambiado `requisitos.txt`:** en los dos casos anteriores instala también las librerías nuevas.

Desde la consola:

```sh
python3 consola.py --actualizar               # busca e instala
python3 consola.py --actualizar --comprobar   # solo dice si hay una nueva
git pull                                      # lo mismo, a mano, si lo instalaste con git
```

A GitHub solo se le pregunta por la última versión; no se envía nada del usuario.

</details>

<details>
<summary><b>Línea de comandos</b></summary>

```sh
python3 nube2stl.py --cli entrada.ply salida.stl --ajustes mis_ajustes.json
python3 consola.py --help
```

</details>

<details>
<summary><b>Pruebas</b></summary>

```sh
.venv/bin/python pruebas.py            # todas (unos minutos)
.venv/bin/python pruebas.py rapidas    # sin las reconstrucciones 3D largas
```

Las pruebas hacen sus propios datos sintéticos, así que no hace falta ninguna nube real. También sirven de ejemplo de
uso de cada parte del programa. En GitHub las pruebas rápidas se lanzan solas en cada envío
(`.github/workflows/pruebas.yml`).

</details>

<details>
<summary><b>Publicar una versión nueva</b></summary>

1. Sube `__version__` en `version.py` y añade sus novedades al principio de `HISTORY`. Cambia también `version` y
   `date-released` en `CITATION.cff`.
2. Confirma y sube los cambios, y luego la etiqueta:

   ```sh
   git commit -am "Versión 0.21.0"
   git push
   git tag v0.21.0
   git push origin v0.21.0
   ```

3. GitHub publica la versión (*release*) con las novedades de `HISTORY` (`.github/workflows/publicar.yml`). La
   etiqueta tiene que coincidir con `version.py`. Esa versión es la que encuentra «Buscar actualizaciones» en los
   equipos donde está instalado. Después construye los ejecutables e instaladores de Linux, Windows y macOS y los
   añade a la versión, en unos 30 minutos (`.github/workflows/construir.yml`, con los guiones de `empaquetar/`).
   También se puede lanzar a mano en *Actions › construir*. En un equipo propio: `construir_windows.bat`,
   `construir_linux.sh` o, en macOS, `pyinstaller nube2stl.spec`.
4. Zenodo archiva la versión publicada y le da su DOI en unos minutos, sin hacer nada.

</details>

---

<p align="center">Creado por Jorge Sánchez · 2026 · Licencia <a href="LICENSE">Apache 2.0</a></p>
