# «7 hábitos para que 2027 no sea otro 2026» (video largo, 5:47)

La misma persona en dos apartamentos, dentro de un año. 67 escenas, sin música y sin rayo. Motor: `motor2d.js`, `gente.js`, `largo_a.js`, `transiciones.js` (ver LEEME_LARGO.md).

- `hab_a.js`: piezas (cuarto `depa`, `vive`, ciudad, edificio, planta que crece con cada hábito, focos, bloques, letreros).
- `hab_b.js`: inicio y hábito 7. `hab_c.js`: 6. `hab_d.js`: 5, regreso y 4. `hab_e.js`: 3 y 2. `hab_f.js`: 1, la pregunta y el final.
- `hab_z.js`: transiciones nuevas y línea de tiempo `LIN` (escena, segundo, transición, color). `O1` y `O2` son los segundos donde empiezan los otros dos pedazos de voz.
- `habitos.html`: la página. Todo lo que filma o saca cuadros usa `PAG=habitos.html`.

## Cambiar la voz
1. Poner la voz en 24 o 48 kHz, con 3 segundos de silencio después de «¿cuál era el número siete?» (ahí va el conteo 3, 2, 1).
2. `doom3d/tiempos.py` sobre una copia de 16 kHz para sacar el segundo de cada palabra.
3. `python3 habitos_letras.py habitos_subs.js t1.txt 0 habitos_frases.txt t2.txt O1 habitos_frases_1b.txt t3.txt O2 habitos_frases_2.txt`. Las frases con ~ se oyen y no se escriben.
4. Mover los segundos de `LIN` a la voz nueva; dentro de cada escena, los tiempos cuentan desde que empieza.
5. `ESC50=.../ESC-50-master/audio/ python3 habitos_suena.py voz.wav mezcla.wav` (mover igual los tiempos).

## Filmar
Lista de pedazos de 150 cuadros y `xargs -P 4 -L 1 sh -c 'node filma_largo.cjs CARPETA $0 $1'`. Son 10,410 cuadros a 30 por segundo. Las escenas con los dos cuartos son las más lentas.
