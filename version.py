"""Versión, autoría e historial de cambios de nube2stl."""

__version__ = '0.28.5'
AUTHOR = 'Jorge Sánchez'
YEAR = '2026'
# repositorio de GitHub donde se publican las versiones («usuario/nube2stl»); '' = aún sin publicar
GITHUB_REPO = 'sullymike/nube2stl'

# (versión, fecha, cambios) — la más reciente primero
HISTORY = [
    ('0.28.5', 'diciembre 2026', [
        'Windows: abrir OBJ grandes, unas 5 veces más rápido (un OBJ de 436 MB, de 105 a 22 s; uno de 2,2 GB '
        'tardaba 10 minutos). La conversión del texto en números que se usaba es 10 veces más lenta en Windows que '
        'en Linux; la nueva da exactamente los mismos números',
        'Valores automáticos a la vista: Resolución, Profundidad Poisson y Simplificar dicen en el propio campo el '
        'valor que se va a usar, p. ej. «automática (0,044 mm)», y cambia al momento con el tipo de pieza, la '
        'calidad o el tamaño. Así se pueden cambiar sabiendo de dónde se parte',
    ]),
    ('0.28.4', 'diciembre 2026', [
        'Abrir mallas OBJ grandes, la mitad de tiempo: con 9,6 M vértices y 19 M triángulos, de 121 a 64 s. Los '
        'tramos seguidos de vértices o de triángulos se convierten de una vez, sin repasar línea a línea, y las '
        'coordenadas de textura y normales que no se usan se saltan. Se leen igual que antes',
        'Repartir los puntos por una malla (OBJ, STL, PLY con caras): la búsqueda de cada punto en la malla va en '
        'orden y no salta por toda la memoria (de 16 a 1 s con 8 M de puntos y 19 M de triángulos)',
        'Windows: los ejecutables se construyen con PyOpenGL 3.x; con la 4.0 el empaquetado fallaba',
    ]),
    ('0.28.3', 'diciembre 2026', [
        'Windows: la simplificación vuelve a ir en paralelo, un proceso por procesador. Fallaba siempre con '
        '«WinError 32: el archivo está siendo usado por otro proceso» y se hacía en un solo proceso (un 4–6 % de la '
        'CPU en un equipo de 24 hilos, y mucho más lenta con mallas grandes). Los ficheros con el resultado de cada '
        'trozo se quedaban abiertos al borrar la carpeta temporal, cosa que Windows no permite',
    ]),
    ('0.28.2', 'diciembre 2026', [
        'Sin cambios en el programa: es la 0.28.1 archivada en Zenodo, con DOI, para poder citarla',
        'Datos de la cita en CITATION.cff (GitHub: «Cite this repository»), web del programa en '
        'matelec.qfa.uam.es/es/nube2stl/ con un vídeo de cómo se usa',
    ]),
    ('0.28.1', 'diciembre 2026', [
        'Guardar la malla: al cambiar de formato, el nombre cambia de extensión (mural.ply → mural.glb). En Linux '
        'se usa el cuadro de Qt: el de GTK (XFCE, GNOME) no la cambiaba. Los cuadros de Qt, en español',
        'Malla 3D: casilla «Textura» (y tecla T) para ver la malla con la imagen del escaneo o sin ella',
        'Abrir: el cuadro empieza en la carpeta de la última nube abierta (también el del lote y el de cargar '
        'ajustes), no en la carpeta desde la que se lanzó el programa',
        'Copia sin impresora: la base que se propone es el 2 % del lado mayor (90 mm en un mural de 4,5 m; antes '
        '25 mm) y se pone también al abrir una nube con ese destino ya elegido (antes se quedaba la de impresión, '
        '3 mm). Orientar ya no habla del lado mayor de impresión, sino de la escala de la copia',
        'Rótulo en copias sin impresora: letras automáticas a la escala de la pieza (en el mural, 137 mm y 11 mm de '
        'hondo, no 8 mm) y «Altura del texto» hasta 2 m',
        'Textura: la imagen se aprovecha mejor (los trozos se colocan «en horizonte», no en filas: un 16 % más '
        'pequeña) y nuevo formato GLB, para visores web y de móvil, con la textura dentro',
        'Rótulo en piezas grandes: en una copia a 1:1 de un mural (base de 4,5 × 2,6 m) el rótulo usaba 24 GB de '
        'memoria y casi 3 minutos (la estimación decía 3,3 GB) y al final «no cabía». El sitio se buscaba en una '
        'rejilla de 0,15 mm de toda la base: 517 millones de celdas, casi vacías. Ahora la rejilla se adapta a la '
        'base (como mucho 1,5 millones de celdas) y las letras se siguen recortando a 0,15 mm: 2 s y 3,6 GB',
        'Rótulo y pieza hueca: la pieza conserva su color (antes se perdía con el rótulo o el hueco, y con él la '
        'textura)',
        'La base vuelve a quedar plana tras simplificar (se ondulaba unas décimas de mm y el rótulo decía que no '
        'había cara de apoyo)',
        'Copia sin impresora con color: la simplificación automática cuida también el color, no solo la forma. En '
        'un muro plano la forma permitía quedarse en muy pocos triángulos y el color de los vértices salía borroso '
        '(el mural de Dot3D con base de 300 mm: 35.000 triángulos y 1,4 MB de OBJ); ahora se para antes de que el '
        'color pierda más de 10 niveles en el 90 % de la superficie (280.000 triángulos, 12 MB)',
        'Malla 3D: color «imagen», la malla con el color del escaneo encima, tal como irá en el OBJ o el PLY. '
        'Se elige solo si la nube tiene color',
        'Copia sin impresora con color: el OBJ lleva una textura, la imagen del escaneo en un .jpg aparte (con su '
        '.mtl), con el detalle de la nube y no el de los vértices. En el mural de Dot3D a 1:1, píxeles de 2 mm '
        'frente a aristas de 13 mm: se ven las manchas y vetas de la piedra. La vista Malla 3D la enseña en el '
        'color «imagen»',
        'Socavados (método 3D): la zona más baja de la cara, que se aplana a la altura del fondo, conserva el color '
        'del escaneo. Desde la 0.28.0 salía gris: en vez de sus puntos llevaba un frente sintético sin color; ahora '
        'lleva sus propios puntos de delante, subidos al fondo',
    ]),
    ('0.28.0', 'diciembre 2026', [
        'Formato nuevo: escaneos de Dot3D (.dp), abiertos directamente. Cada fotograma clave (imagen de profundidad, '
        'foto y posición de la cámara) se pasa a puntos con color y se juntan todos en cubos del tamaño de un píxel '
        '(unos 3 mm): de 17,5 millones de puntos sale una nube de 1,8 millones, en 15 s',
        'Dot3D: sin los puntos «volantes» de los bordes, con la distorsión de la lente corregida (sin ella salían '
        'capas dobles: la pared medía 0,88 mm de grueso en vez de 0,40), normales hacia la cámara y la escena '
        'derecha (la vertical de Dot3D como Z); unidades en mm sin preguntar. Sin huecos que no tenga el escaneo: '
        'los puntos de poca confianza y los de zonas con datos salteados se conservan',
        'Socavados (método 3D, Poisson): ya no sale un bulto inventado en la zona más baja de la cara. El mapa de '
        'alturas aplana su 5 % más bajo y el modo 3D quitaba los puntos que quedaban por debajo; si esa zona era '
        'ancha, se quedaba sin frente y Poisson la cerraba con una cúpula (17 mm sobre una pared de 3 mm en un '
        'mural). Ahora lleva el frente aplanado, como en el mapa de alturas',
        'Socavados: la trasera sintética, más densa (1 punto cada 2 celdas): con 1 cada 3, Poisson podía hacer un '
        'globo bajo la pieza que salía como una falda abierta junto a la base',
        'Escala en el rótulo: si se fija la escala (Escala 1:N) para imprimir, el rótulo de la base lleva debajo '
        '«Escala 1:N» (o solo eso, sin otro texto). Casilla «Escala en el rótulo», en Acabados',
    ]),
    ('0.27.0', 'diciembre 2026', [
        'Ejecutables e instaladores para Windows, Linux y macOS, sin instalar Python: instalador .exe y .zip portátil '
        '(Windows), AppImage, .deb y .tar.gz (Linux), .dmg y .zip para Apple Silicon y para Intel (macOS). Los '
        'construye GitHub al publicar cada versión y antes de subirlos comprueba en cada sistema que la ventana '
        'arranca y que salen piezas en mapa de alturas y con Poisson',
        'Buscar actualizaciones: «Descargarla» baja directamente el fichero que corresponde a este equipo (el '
        'instalador en Windows, el .dmg de su procesador en macOS, la AppImage, el .deb o el .tar.gz en Linux)',
        'Las notas de cada versión llevan una tabla de descargas por sistema',
        'Zonas de detalle también en las piezas de dos caras: las zonas van en la cara y el reverso sigue con la '
        'resolución general (antes las zonas se ignoraban con reverso)',
        'Si Open3D no se puede cargar, el aviso dice por qué',
    ]),
    ('0.26.0', 'noviembre 2026', [
        'Zonas de detalle con Poisson (objeto, terreno, bloque, 3d): mucha menos memoria. Antes las zonas subían la '
        'profundidad de Poisson en toda la pieza; ahora Poisson se hace con la resolución general y después, solo en '
        'las zonas, la malla se parte en triángulos más pequeños que se ajustan a los puntos del escaneo, cosidos '
        'con el resto sin rendijas',
        'Medido: en un terreno de 35 × 15 m con 60 zonas, 4,4 GB en vez de los 23–35 GB que pedía antes; en la '
        'prueba de la esfera con bultos de 0,8 mm, error en la zona de 0,08 mm (0,07 antes) con los mismos '
        'triángulos',
        'Simplificación por zonas: un solo vértice algo alejado ya no deja la malla entera sin simplificar (en un '
        'modelo grande quedaban 4,4 millones de triángulos y 220 MB de STL)',
        'La nota de «Resolución de las zonas» (Avanzado) y la ayuda explican el método nuevo',
    ]),
    ('0.25.1', 'noviembre 2026', [
        'Memoria: los OBJ y STL grandes se leen por bloques (un OBJ de 2,5 GB y 19 M triángulos pasaba de 8 GB al '
        'leerlo, en la propia ventana; ahora unos 2 GB y la ventana se queda en 0,7 GB). La textura del OBJ sigue '
        'leyéndose (la primera imagen del .mtl)',
        'Memoria: la estimación cuenta la base y las paredes de «Abierto por abajo» y volver a leer la malla; antes se '
        'quedaba hasta un 40 % corta en esos casos',
        'Memoria: si el equipo se queda sin memoria, el sistema cierra antes el cálculo que la ventana (Linux); la '
        'simplificación lanza menos procesos a la vez si no caben, y el vigilante de memoria mira cada 0,1 s',
    ]),
    ('0.25.0', 'noviembre 2026', [
        'Zonas de detalle también en el mapa de alturas (relieve, curvo, grabado): la rejilla se parte en celdas más '
        'finas y la parte pintada se hace con los puntos de la zona, con la misma forma de la roca que el resto y '
        'una transición suave; fuera queda lisa y al simplificar se queda con triángulos grandes. En una prueba, el '
        'error en la zona bajó de 0,30 a 0,10 mm (0,09 con toda la pieza fina)',
        'La simplificación por zonas mira también el error máximo: ya no mete las esquinas de la pared',
        'Recortar › «👆 una parte (clic)»: un clic sobre una pieza separada del resto (una estatua entre varias, '
        'un fragmento suelto) deja solo lo que está unido a ese punto, o lo quita',
        'Recortar › «▣ caja con medidas…»: x, y, z mínimos y máximos en mm, con la caja dibujada en la vista; para '
        'recortes exactos o repetir el mismo en otra nube con las mismas coordenadas',
        'Unir nubes: color «separación», a cuánto queda la nube añadida de la principal en la zona común (blanco, '
        'rojo por encima, azul por debajo): un lado rojo y otro azul delata una alineación girada',
        'Unir nubes: «Igualar el color con la principal» corrige el color de la tanda añadida con la zona común, '
        'para que no se note la costura entre dos tandas con distinta luz',
        'Unir nubes: en la zona común se queda la nube con menos ruido, y se quita mejor la doble piel',
        'Añadir el reverso: si las dos nubes se tocan o traen el canto, propone unirlas (sale la pieza real con su grosor)',
        '«Mirar desde: auto» ya no da la vuelta a las lápidas con marco o moldura (el ejemplo de la lápida salía del revés)',
        'Copia sin impresora: «Superficie abierta», solo lo escaneado, sin base ni paredes (para archivo, medir o modelar)',
        'Zonas de detalle en el mapa de alturas: la rejilla fina solo en la caja de las zonas, cosida con la general '
        '(menos de la mitad de triángulos y la cuarta parte de tiempo, con el mismo detalle)',
        'Comparar varias fechas (serie): cada una frente a la primera, evolución en los mismos lugares, ritmo en mm/año '
        'e informe PDF; también en la consola (comparar.py a b c … informe.pdf --fechas)',
    ]),
    ('0.24.0', 'noviembre 2026', [
        'Zonas de detalle con pincel: botón propio «🖌 Zona de detalle» en la vista de la nube (antes estaba escondido '
        'en el desplegable del recorte). Se pinta arrastrando sobre la pieza, con cuatro tamaños de pincel, y solo '
        'se marca la superficie que se ve, no lo que queda detrás. También con lazo o rectángulo, y con «borrar» se '
        'quita de las zonas lo que se toca',
        'Ctrl + botón izquierdo gira la vista sin soltar el recorte o el pincel; «Sin recortes» se llama ahora '
        '«Quitar todo»',
        'Avanzado › Malla: «Resolución de las zonas» va justo debajo de «Resolución» y lleva debajo una nota con la '
        'celda dentro y fuera de las zonas y la profundidad de Poisson que sale de ella (avisa si no hay zonas, si '
        'no cambian nada o si la profundidad puesta a mano no llega)',
        'El panel Avanzado ya no se sale por la derecha cuando la impresora tiene un nombre largo (no se veían los '
        'botones «?»)',
    ]),
    ('0.23.0', 'noviembre 2026', [
        'Recorte con lazo: junto a ✂ Recortar se elige rectángulo o lazo; el lazo se dibuja a mano alzada alrededor '
        'de lo que interesa y se cierra al soltar',
        'Zonas de detalle: en el mismo desplegable del recorte, «zona de detalle» marca una parte de la nube (en '
        'naranja) que se hace con más resolución que el resto, sin que la pieza entera cueste más. Dentro, la celda '
        'de «Resolución de las zonas» (Avanzado › Malla; por defecto, la del escaneo); Poisson se afina solo ahí y '
        'la simplificación usa allí un error admisible más fino. Para los tipos con Poisson (objeto, terreno, '
        'bloque, 3d); el plan de Tamaño y la memoria prevista las cuentan. En una prueba, el error en la zona bajó '
        'de 0,38 a 0,08 mm',
        'Bloque con «Resolución» manual gruesa (2 mm o más con escaneos finos): se perdían los laterales escaneados '
        'y la pieza salía deformada (200 × 200 en vez de 200 × 142) y abierta. También en automático entran ahora '
        'más puntos de los laterales',
        'Malla 3D, Color › «zonas de detalle»: pinta en naranja dónde han quedado las zonas en la pieza, con el '
        'número de triángulos y su tamaño dentro y fuera (con «Triángulos» se ve la diferencia)',
    ]),
    ('0.22.0', 'noviembre 2026', [
        'Copia sin impresora: dos botones arriba del panel Parámetros, «Imprimir una réplica» y «Copia sin '
        'impresora». La segunda hace una copia para archivo, fresado, gran formato o medir, a tamaño real o a la '
        'escala exacta que se fije (1:10, 1:50, 2:1…): sin boquilla, cama ni realce, detalle del escaneo, '
        'simplificación según el uso (nuevo parámetro «Uso»), base proporcional a la pieza, y en Tamaño la medida, '
        'el detalle (en la pieza y en el original) y hasta dónde llega Poisson. Al guardar propone el formato del uso '
        'y pone la escala en el nombre',
        'Asistente: empieza preguntando «¿Para qué es?»; la copia sin impresora tiene su propio paso (unidades, '
        'escala, uso y detalle) en lugar de Impresora y Tamaño',
        'Avanzado › Impresora: lista para elegir la impresora (las guardadas, las de OrcaSlicer, Bambu Studio, '
        'PrusaSlicer o Cura y modelos habituales), como en el asistente; rellena boquilla, capa y cama, y la pestaña '
        'Tamaño dice cuál se usa',
        'Unidades dudosas: si las supuestas pueden estar mal (una malla de fotogrametría de 37 «mm», una pieza de '
        'menos de 5 cm, algo tomado por metros), al abrir la nube se pregunta, diciendo cuánto mediría en cada unidad',
        '«Profundidad máx.» automática (nuevo valor por defecto): 250 mm, o la cuarta parte del lado mayor de la cara '
        'en piezas grandes. Con 250 fijos una fachada de 37 m perdía la mitad de la nube',
        'Piezas de decenas de metros: la simplificación ya no deja la malla abierta (se hace con la malla reducida a '
        'una escala normal y luego se devuelve a su tamaño), y la fidelidad al escaneo solo mide donde hay escaneo '
        'cerca (antes, en piezas grandes, comparaba con la otra cara de un pilar o con el terreno desde la base)',
        'Mallas (OBJ, STL, PLY con caras): no se les aplica el alisado del ruido, que a tamaño real se comía hasta 2 cm '
        'de detalle; y si vienen georreferenciadas (UTM) se lleva el origen cerca antes de pasar a precisión simple, '
        'como ya se hacía con las nubes (antes perdían hasta medio metro)',
        'A tamaño real, el registro, la ficha y la consola dan medidas en m y volumen en m³ en vez de gramos de PLA, y '
        'avisan si la base es una lámina para el tamaño de la pieza',
    ]),
    ('0.21.1', 'noviembre 2026', [
        'Piezas enormes a escala real (un acueducto de 37 m): «Abierto por abajo» ya no llena la memoria. Sus paredes '
        'y su base no pasan del doble de los puntos de la nube (antes, con celda de 5 mm, 106 millones de puntos y '
        '18 GB; ahora 1,8 GB)',
        'Al cargar unos ajustes con otras unidades se vuelve a leer la nube: antes la ventana seguía midiéndola con '
        'las de antes (un acueducto en metros tomado por 36 mm) y la estimación de memoria salía mil veces corta',
        'La estimación de memoria cuenta la celda a la que de verdad llega Poisson (en piezas muy grandes, más gruesa '
        'que la resolución pedida)',
        'La reconstrucción se vigila mientras trabaja: si el equipo se queda sin memoria se para a tiempo (sin '
        'atascarlo) y el aviso dice en qué paso iba y cuánto gastaba; los ajustes del intento quedan en '
        'ultimo_fallo.json, en la carpeta de configuración',
        'Asistente: las descripciones de dos líneas ya no se montan sobre la opción siguiente (la página se desplaza '
        'si no cabe) y la ventana es más alta si la pantalla lo permite',
    ]),
    ('0.21.0', 'noviembre 2026', [
        'Ventana más despejada: los parámetros ocupan todo el alto (el fichero pasa a la derecha, cargar/guardar '
        'ajustes van en el botón «Ajustes» y la propuesta del tipo de pieza en una sola línea); cabe todo sin barra '
        'de desplazamiento en una pantalla de 1080 líneas salvo Avanzado',
        'Menú Ver: Parámetros, Fichero, Resultado y Registro son paneles que se ponen a la izquierda o a la '
        'derecha, en pestañas, sueltos en otra pantalla o se cierran; la disposición se recuerda',
        'Buscar actualizaciones: «Cerrar» cierra sin más (antes enseñaba «Actualizado… Reiniciar»); cerrar mientras '
        'busca ya no puede hacer caer el programa, y mientras instala espera a que acabe',
    ]),
    ('0.20.0', 'noviembre 2026', [
        '«Realzar lo pequeño» en todos los tipos de pieza: en los hechos con Poisson (objeto, fragmento, interior, '
        'terreno, bloque, socavados) se aplica a la malla, siguiendo las curvas de la pieza y sin tocar aristas vivas',
        'El realce mide cada detalle respecto a la mediana de su entorno: una letra gastada junto a una letra grande '
        'o una moldura ya se realza (antes el canto grande lo apagaba todo alrededor)',
        '«Realzar desde», «hasta» y «anchura» en mm de la piedra (lo que se mide en la nube): no cambian al cambiar el '
        'tamaño de la pieza; «auto» por defecto, y una nota dice cuánto es cada uno en la pieza',
        'Vista Orientación › «Detalle de la pieza»: el mapa de alturas de verdad con el realce, sin generar la malla '
        '(el realce se ve al momento), y «Capas» para ver lo que dejará la impresora',
        'Unir nubes: los puntos de la arista se marcan en orden (abajo y luego arriba), así nunca se da la vuelta; '
        'la unión se puede guardar en un solo PLY, y «Guardar ajustes» recuerda la nube para volver a abrirlo todo; '
        'la alineación reutiliza lo ya calculado y es unas tres veces más rápida',
        'Los parámetros que no cuentan para el tipo de pieza se quitan sin dejar huecos, y la barra de desplazamiento '
        'solo sale si hace falta',
        'Publicado en GitHub: Ayuda › «Buscar actualizaciones…» enseña las novedades de la última versión y la instala '
        '(git pull, o copiando los ficheros nuevos y guardando los de antes); al abrir avisa en la barra de estado si '
        'hay una nueva (como mucho una vez al día). En la consola: --actualizar',
    ]),
    ('0.18.0', 'noviembre 2026', [
        '«Por la arista» aprovecha una franja de la otra cara si un escaneo dobla un poco la esquina: mide el '
        'ángulo en ella (el escrito no cuenta), sabe de qué lado está la piedra y afina la unión con la zona común, '
        'también a lo largo de la arista (de 1 mm a 0,05–0,16 mm en las pruebas)',
        '«Realzar lo pequeño» (modo alturas): solo los detalles de poco relieve, hacia fuera y hacia dentro, con '
        'un aumento que baja según crecen (×2 a 0,1 mm, nada a 0,5 mm, ajustable) y sin tocar las formas grandes',
        'Ejemplos nuevos: lápida gastada (letras de menos de 1 mm); la esquina del friso lleva dentículos',
    ]),
    ('0.17.0', 'noviembre 2026', [
        'Unir dos caras escaneadas por separado que solo comparten una arista («Por la arista»): se marcan los '
        'extremos de la arista en cada nube y el ángulo entre las caras; el plano y el borde de cada cara se ajustan '
        'solos. «Por puntos» avisa si los puntos marcados están en línea',
        'Esquinas (tipo Bloque, «Esquina (dos caras)»): cada cara con su propio mapa de alturas y todo su '
        'tratamiento; la pieza es el bloque detrás de las dos, cerrada siempre (tetraedros en marcha)',
        'Al abrir una nube con dos caras grandes en ángulo se propone la esquina, y «Plano de la cara» avisa de que '
        '«nube» la miraría desde la esquina. Ejemplo nuevo: esquina de un friso',
        'Plano de la cara «cara» más fiable: la franja de búsqueda no depende de cómo esté girada la nube y puntúa '
        'lo cerca que están los puntos (MSAC)',
    ]),
    ('0.16.0', 'noviembre 2026', [
        'Tipo «Fragmento»: la vasija entera a partir de un fragmento de cerámica a torno (eje de revolución, sección '
        'y giro), con el perfil para el dibujo arqueológico en SVG',
        'Superficies cono y revolución en «Curvo»: desarrollo exacto del cono y desenrollado de vasijas abombadas a '
        'lo largo de su perfil',
        'Piezas de dos caras (monedas, medallas, tablillas): Archivo › Añadir el reverso; se encaja por el contorno',
        'Tipo «Interior» (salas, cuevas, cisternas): maqueta en corte sin techo o el hueco en negativo',
        'Comparar dos escaneos de la misma pieza (deterioro): alineación robusta, mapa de pérdidas y ganancias, '
        'informe PDF; también comparar.py en la consola',
        'LiDAR por clases (LAS/LAZ): elegir suelo, edificios…; sin clases, el suelo se calcula',
        'Calidad: relleno de huecos «suave» (biarmónico), suavizado que respeta las aristas, plano de la cara robusto '
        'o por tres puntos, aviso de valores de Avanzado cambiados y profundidad del grabado en Orientar',
    ]),
    ('0.15.0', 'noviembre 2026', [
        'Unir varias nubes en una pieza (Archivo › Unir otra nube…): ya alineadas (mismas coordenadas, también '
        'georreferenciadas), por pares de puntos marcados con clic y afinadas con la zona común (ICP), o automática con '
        'solape (FPFH + RANSAC + ICP, comprobada al revés). La ventana mide el solape y la separación y avisa de las '
        'alineaciones dudosas (piezas lisas que resbalan, piezas simétricas)',
        'Sin puntos repetidos en la zona común; la unión se guarda en los ajustes (Repetir, registro, consola) y se '
        'puede quitar. Consola: --unir para nubes ya alineadas',
        'Los visores 3D de varias ventanas comparten el contexto OpenGL',
    ]),
    ('0.14.0', 'noviembre 2026', [
        'Tipo «Curvo»: relieves e inscripciones sobre un cilindro (miliarios, columnas, aras). Se ajusta el cilindro '
        'y la cara se desenrolla como una placa plana, con las medidas reales a lo largo del arco',
        'Tipo «Grabado»: grabados sobre roca irregular (petroglifos, grafitos, icnitas). Se quita la forma general de '
        'la roca («Quitar forma de la roca») y queda solo el grabado; el cálculo de impresión ya lo tiene en cuenta',
        'Al abrir una nube se propone el tipo de pieza según su forma, con el motivo; si ya lo habías elegido, se '
        'ofrece como enlace',
        'Barra de pasos encima de las vistas (abrir, revisar, tipo y tamaño, orientar, vista previa, generar, '
        'guardar): dónde estás, lo hecho y lo pendiente; al cambiar parámetros, avisa de que hay que volver a generar',
        'Medir en el visor: distancia entre dos puntos en la nube (mm reales) y en la malla (mm de la pieza y reales)',
        'Nubes de ejemplo de cada tipo (Ayuda › Abrir un ejemplo y ejemplos.py) para aprender y enseñar; las mismas '
        'que usan las pruebas',
    ]),
    ('0.13.1', 'noviembre 2026', [
        'Ayuda: los parámetros van en el orden de la ventana (tipo de pieza y pestaña por pestaña), atajos de teclado, '
        'la casilla «Suave» del visor, ejemplos de consola para terrenos y fachadas, y la introducción y las mejoras '
        'al día',
        'La ficha PDF muestra cuántos recortes y grupos conservados hay (antes, la lista en bruto) y escribe los '
        'ajustes de forma compacta',
        'Textos de la portada y de los avisos actualizados a las pestañas nuevas',
        'Pruebas de coherencia entre la ventana, la ayuda, las recetas y la ficha',
    ]),
    ('0.13.0', 'noviembre 2026', [
        'Botones «¿Qué has escaneado?» encima de los parámetros (relieve, bloque, objeto, terreno): eligen el método '
        'y dejan a la vista solo los parámetros que cuentan con él; «Tiene partes que vuelan» pasa al método 3D',
        'Pestañas de parámetros reordenadas: Tamaño, Pieza, Orientar, Acabados y Avanzado (impresora, malla y '
        'suavizados, que lo normal es no tocar); línea con la impresora en la pestaña Tamaño',
        'Asistente: primero qué has escaneado y después qué quieres hacer, solo si hay donde elegir; recuerdo y pieza '
        'de exposición pasan a atajos del paso Tamaño, y el altorrelieve a «Estado del escaneo»',
        'La lista de impresoras del asistente ya no ensancha la ventana con nombres largos de los laminadores',
    ]),
    ('0.12.0', 'noviembre 2026', [
        'Recortar la nube en la propia vista (rectángulo, dejar o quitar lo de dentro, varios seguidos, deshacer); '
        'los recortes se guardan con los ajustes y en el registro',
        'Modo objeto «Abierto por abajo» para terrenos, ruinas y monumentos sacados por fotogrametría: paredes y base '
        'sintéticas en lugar de la burbuja que inventaba Poisson; los arcos y vanos siguen pasantes',
        'Aviso cuando Poisson inventa superficie lejos del escaneo',
        '«Mirar desde» (frente, arriba, lados…) en los modos alturas, 3D y bloque: fachadas en relieve',
        'Avisos de «Profundidad máx.» cuando deja fuera muchos puntos y de unidades en mallas de fotogrametría',
        'Recetas nuevas: maqueta de terreno o monumento y fachada en relieve',
    ]),
    ('0.11.1', 'noviembre 2026', [
        'Limpieza a la vista: la nube se abre entera y los grupos de puntos sueltos se pintan en rojo; activar o '
        'desactivar «Quitar grupos sueltos» se aplica al momento sin volver a leer el fichero',
        'Clic en un grupo suelto de la vista de la nube para conservarlo (verde) o volver a quitarlo',
        'Enlace «ver el mapa de desviación» en el resultado',
    ]),
    ('0.11.0', 'noviembre 2026', [
        'Mapa de desviación: cuánto se separa la pieza del escaneo en cada punto (color en el visor, resumen en el '
        'resultado y página propia en la ficha PDF)',
        'Vista de corte en el visor de la malla (eje y posición del plano, contorno en rojo)',
        'Exportación a 3MF (milímetros y metadatos dentro); el número de la pieza, la escala y la versión se graban '
        'también en la cabecera del STL',
        'Registro de piezas: cada pieza guardada se anota con un número, sus ajustes, la nube de origen y una '
        'miniatura; ventana para buscar, anotar y repetir; carpeta compartible entre ordenadores y registro.csv',
        'Normales de las mallas de entrada comprobadas (se invierten o se recalculan si vienen mal)',
        'Limpieza al abrir ajustada a la densidad de la nube (ya no se come partes de nubes poco densas)',
        'Aviso cuando las unidades se han supuesto o la pieza sale diminuta',
        'El hueco se resta con booleana si se acerca a la piel; peso de las piezas huecas bien rotulado',
        'Las nubes de texto georreferenciadas (XYZ/CSV) ya no pierden precisión',
    ]),
    ('0.10.0', 'noviembre 2026', [
        'Abre nubes LAS/LAZ, E57, XYZ/PTS/TXT/CSV y mallas OBJ/STL (y PLY con caras), además de PLY',
        'Unidades de la nube (auto, mm, cm, m, pulgadas): todo se pasa a mm al abrir; escala exacta 1:N',
        'Limpieza al abrir: quita los grupos de puntos separados de la pieza antes de nada',
        'Vista previa rápida (resolución 3 veces más gruesa) antes de la generación definitiva',
        'Pieza hueca con grosor de pared y agujeros de drenaje; rótulo grabado en la base',
        'Ficha PDF de la pieza (vistas, medidas, nube de origen, parámetros, registro y ajustes)',
        'Lotes: elegir ficheros o carpeta, ficha PDF por pieza y resumen lote_resumen.csv',
        'Pruebas automáticas (pruebas.py) con datos sintéticos',
    ]),
    ('0.9.9', 'noviembre 2026', [
        'Alisado (3D) en los modos bloque y objeto: quita el ruido de medida antes de Poisson; la superficie ya no '
        'sale granulada y la malla necesita la mitad de triángulos',
        'Visor de la malla: sombreado suave (casilla «Suave», marcada en bloque y objeto); los objetos altos se '
        'ven casi de lado',
        'Profundidad máx.: debajo del campo y en el asistente, las medidas de la nube (hasta dónde llegan los '
        'puntos por detrás de la cara) y el grosor del bloque que saldría',
        'Botón «Limpiar» en el registro; las pestañas de parámetros se desplazan si no caben',
    ]),
    ('0.9.8', 'noviembre 2026', [
        'Método «bloque»: la cara del relieve y los laterales del bloque que trae el escaneo, como superficie real, '
        'cerrado con una trasera plana a la profundidad máxima y paredes verticales donde no hay lateral',
        'Propósito «Bloque con sus laterales» en el asistente',
    ]),
    ('0.9.7', 'noviembre 2026', [
        'Método «objeto» para piezas escaneadas por todos los lados (estatuas, vasijas, capiteles): reconstrucción 3D '
        'completa, sin cara frontal ni mapa de alturas',
        'Normales orientadas hacia fuera por propagación y visibilidad, o las del propio PLY si las trae',
        'Base plana para imprimir de pie (Corte de la base) y elección del eje que va arriba, con vista de frente '
        'en tiempo real',
        'Propósito «Objeto completo» en el asistente y generador de una nube sintética de prueba '
        '(generar_objeto_sintetico.py)',
    ]),
    ('0.9.6', 'noviembre 2026', [
        'Ejecutable para Windows (y Linux) con PyInstaller: construir_windows.bat / construir_linux.sh',
        'Línea de comandos en su propio módulo (consola.py) y ejecutable de consola nube2stl-consola',
        'Textos del registro en UTF-8 también en Windows',
    ]),
    ('0.9.5', 'noviembre 2026', [
        'Pestaña «Orientación»: la pieza como saldrá (giro, espejo, forma, marco) a su tamaño en mm, en tiempo real, '
        'con guías en mm y ejes centrales',
        'Cuadrar el giro con una línea de referencia dibujada sobre la vista (queda horizontal o vertical)',
        'Alinear con las líneas talladas del relieve, enderezar por contorno, giros de ±90°, ±1°, ±0,1° y deshacer',
        'El giro admite centésimas de grado',
    ]),
    ('0.9.4', 'noviembre 2026', [
        'Visor 3D nuevo para nube y malla: doble clic fija el centro de giro, zoom hacia el cursor, desplazar con '
        'botón derecho, central o Mayús',
        'Vistas rápidas (inicial, encuadrar, de frente, rasante, perfil) y teclado (flechas, +/−, R, F)',
        'Malla: luz rasante que sigue a la cámara, luz frontal o fija, y aristas de los triángulos',
        'Nube: hasta un millón de puntos y tamaño de punto ajustable',
    ]),
    ('0.9.3', 'noviembre 2026', [
        'Aviso de memoria antes de generar, en una ventana que hay que aceptar, con los parámetros que bajan el '
        'consumo, valores sugeridos y la estimación al momento',
        'La misma ventana si el sistema corta la generación por falta de memoria, para reintentar',
        'Modelo de memoria medido con los ficheros de ejemplo (±6 %)',
    ]),
    ('0.9.2', 'noviembre 2026', [
        'El asistente carga las impresoras que ya tienes en OrcaSlicer, Bambu Studio, PrusaSlicer, SuperSlicer y Cura',
        'Impresoras propias: «Guardar como mía…» y «Quitar»',
    ]),
    ('0.9.1', 'noviembre 2026', [
        'Logo propio: icono de la aplicación, cabecera, Acerca de y portada de arranque',
        'Portada de arranque con nombre, versión y autor',
    ]),
    ('0.9.0', 'noviembre 2026', [
        'Asistente opcional: objetivo, impresora, escaneo y tamaño, con explicaciones y preguntas que cambian '
        'según lo elegido; rellena las mismas pestañas',
        'Recetas e impresoras en un único fichero (recetas.py) que usan el asistente y la ayuda',
        'El cálculo de impresión estima la altura del relieve y las capas antes de generar',
    ]),
    ('0.8.1', 'noviembre 2026', [
        'Detección de procesadores que respeta afinidad, contenedores y cuotas de CPU',
        'Núcleos físicos detectados también en Windows y macOS (con psutil)',
        'La simplificación en paralelo no trocea mallas pequeñas en franjas demasiado finas',
    ]),
    ('0.8.0', 'noviembre 2026', [
        'Ventana «Acerca de» con versión, autor e historial',
        'Ayuda con ejemplos medidos e imágenes de cómo cambia la pieza con cada parámetro',
        'Valores de ejemplo recomendados para cada parámetro',
    ]),
    ('0.7.0', 'noviembre 2026', [
        'Pestaña Impresión: tamaño final, boquilla, capa, cama y calidad',
        'Resolución y simplificación automáticas calculadas a partir de la impresora',
        'Aviso si la pieza no cabe en la cama o el relieve ocupa pocas capas',
    ]),
    ('0.6.0', 'noviembre 2026', [
        'Nuevo diseño: colores, parámetros en pestañas sin desplazamiento, panel de resultados',
    ]),
    ('0.5.0', 'noviembre 2026', [
        'Estimación del tamaño de los ficheros durante la generación',
        'Uso de todos los procesadores: ordenación y simplificación en paralelo',
    ]),
    ('0.4.0', 'noviembre 2026', [
        'Modo 3D (Poisson apantallado) que conserva socavados',
        'Simplificación adaptativa con medida del error',
        'Exportación PLY/OBJ con color, procesado por lotes y ajustes guardables',
    ]),
    ('0.3.0', 'noviembre 2026', [
        'Ayuda por parámetro, guía paso a paso y análisis de pérdidas',
        'Más opciones: limpieza, marco, molde, espejado y enderezado',
    ]),
    ('0.2.0', 'noviembre 2026', [
        'Primera interfaz gráfica en Qt: abrir nube, ver nube y relieve, generar y guardar',
    ]),
    ('0.1.0', 'noviembre 2026', [
        'Conversión de nube de puntos PLY a STL cerrado mediante mapa de alturas',
    ]),
]
