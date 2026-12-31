# «7 hábitos para que 2027 no sea otro 2026» (video largo, 5:47)

La misma persona en dos apartamentos, dentro de un año. 67 escenas, sin música y sin rayo. Motor: `motor2d.js`, `gente.js`, `largo_a.js`, `transiciones.js` (ver LEEME_LARGO.md).

- `hab_a.js`: piezas (cuarto `depa`, `vive`, ciudad, edificio, planta que crece con cada hábito, focos, bloques, letreros).
- `hab_b.js`: inicio y hábito 7. `hab_c.js`: 6. `hab_d.js`: 5, regreso y 4. `hab_e.js`: 3 y 2. `hab_f.js`: 1, la pregunta y el final.
- `hab_z.js`: transiciones nuevas y línea de tiempo `LIN` (escena, segundo, transición, color). `O1` y `O2` son los segundos donde empiezan los otros dos pedazos de voz.
- `habitos.html`: la página. Todo lo que filma o saca cuadros usa `PAG=habitos.html`.

## Cambiar la voz (se ajusta solo)
1. Unir las partes de la voz nueva en un wav, con unos 0.5 s entre partes y 3 segundos de silencio después de «¿cuál era el número siete?» (ahí va el conteo 3, 2, 1). Dejar 2.4 s al final.
2. `doom3d/tiempos.py` sobre una copia de 16 kHz: da `nueva.txt`, con el segundo de cada palabra. Necesita unos 4 GB de memoria: no correrlo dos veces a la vez.
3. `python3 habitos_ritmo.py habitos_guia.txt nueva.txt FIN habitos_ritmo.js`: casa la voz nueva con la de guía. El video y los sonidos se estiran con eso, sin mover escenas. Probado con una voz 8 % más lenta y 8 % más rápida: error de 0.07 s.
4. Subtítulos: juntar los tres archivos de frases en uno y `python3 habitos_letras.py habitos_subs.js nueva.txt 0 frases.txt`.
5. Sonidos: `RIT=habitos_ritmo.js ESC50=.../ESC-50-master/audio/ python3 habitos_suena.py voz.wav mezcla.wav`.
6. Filmar los cuadros que dé FIN x 30.

La voz de guía y su reconocimiento: `/mnt/project-files/estilo-cine/habitos7/guia/` y `habitos_guia.txt`.

## Filmar
Lista de pedazos de 150 cuadros y `xargs -P 4 -L 1 sh -c 'node filma_largo.cjs CARPETA $0 $1'`. Son 10,410 cuadros a 30 por segundo. Las escenas con los dos cuartos son las más lentas.
