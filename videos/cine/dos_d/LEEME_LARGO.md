# Video largo horizontal (YouTube): «7 animales que explican por qué no lo superas»

1920x1080, 30 cuadros por segundo, 321 s (9,630 cuadros). 2D por capas, sin música, sin rayo.

- `largo.html` carga todo: `motor2d.js` (acepta ANCHO y ALTO), `gente.js`, `largo_subs.js` (subtítulos con su tiempo), `largo_a.js` (animales y objetos), `largo_b.js`, `largo_c.js`, `largo_d.js` (70 escenas), `largo_mini.js` (miniaturas).
- La lista `LIN` de `largo_d.js` dice qué escena va, en qué segundo entra y con qué transición: zoom, lat, giro, iris, raya, tela, hojas, agua, fundido, pepino.
- Filmar: `node filma_largo.cjs carpeta desde hasta`. Salta los cuadros que ya existen; se puede repartir en 4 procesos (unos 40 cuadros por segundo entre todos en la nube). No pasar dos procesos por el mismo tramo: chocan al guardar.
- Cada cuadro pesa unos 0.55 MB: hacen falta unos 5.5 GB libres.
- Sonido: `ESC50=carpeta/audio/ python3 largo_suena.py voz.wav salida.wav` (solo clips CC0). `largo_letras.py` hace los subtítulos con los tiempos de la voz.
- Miniaturas: `node mini_largo.cjs carpeta 0,1` (este video) y `2,3` (muestras de «7 hábitos»).
- Unir: ffmpeg con los cuadros a 30, libx264 crf 21 con tope de 9M (300 MB), bt709, aac 256k; copia ligera a 720p, crf 25 (31 MB).

Para un video largo nuevo: copiar `LIN`, las escenas y los subtítulos; el motor y las transiciones sirven igual.
