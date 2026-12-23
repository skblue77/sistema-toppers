# Sonido de FIVE MORE MINUTES

Todo sale de la misma línea de tiempo que la animación.

    node ../motor/tiempos.mjs > tiempos.json                  # línea de tiempo
    export ESC50=ESC-50/audio/  SONIC=/usr/share/sonic-pi/samples/  SF2=/usr/share/sounds/sf2/FluidR3_GM.sf2
    python montar_musica.py cancion.wav pistas musica         # canción cortada + música de la parte lenta
    python efectos.py musica salida                           # efectos y mezcla

Sale `mezcla.wav` (canción + efectos), `solo_efectos.wav` y `hoja_de_efectos.txt` (qué suena en cada segundo).
`pistas/` son las cuatro pistas de la canción separadas con demucs. Lo que hay que instalar está en `../../last-place/audio/SONIDOS.md`.

## Cómo está hecho
- **La tribuna, el gol, el "¡oooh!", el silbato, la red y las patadas son grabaciones reales.** Primero estaban sintetizadas y no servían: el clasificador (YAMNet) oía la tribuna como olas de mar y el silbato como una alarma.
- **Patada:** la grabación pone el cuero y debajo va un golpe grave sintetizado, para que se sienta en el celular. **Red:** la grabación, y detrás la malla que se queda ondeando.
- **El silbato** se alarga o se acorta por el medio; el ataque y la cola no se tocan.
- **Los reflectores** tienen contactor, zumbido de 100 Hz y metal que se enfría. Cada jugador que se va apaga el suyo, un poco más grave que el anterior; al final, los mismos sonidos vuelven a prenderse.
- **DISCIPLINE no para:** mientras los otros hablan, sus patadas siguen sonando lejos, cada dos pulsos.
- La música va por encima de los efectos en las partes con ritmo, también medida solo en lo que reproduce un celular (320–9000 Hz). En los silencios de la canción, los efectos pasan al frente.
- Volumen final: −13.9 LUFS, pico −1.5 dB.

## Fuentes
Todo es CC0 (dominio público), salvo FluidR3 GM, que es MIT. La canción no está incluida en el repositorio.
**Instrumentos:** FluidR3 GM y muestras de Sonic Pi (bd_boom, ambi_dark_woosh, drum_cymbal_soft, drum_splash_hard).

### `banco/`: grabaciones de Freesound (`r_*`)
La licencia CC0 de cada una se revisó en su página el 23 de diciembre de 2026.

| Archivo | Para qué | Autor y número |
|---|---|---|
| r_gol, r_publico | el gol y el rumor del estadio | D.jones 528799 |
| r_oooh | el tiro de EGO se va | Sandermotions 494362 |
| r_ruge | rugido, reclamos y festejo | felix.blume 612131 |
| r_lamento | el lamento | mrrap4food 619007 |
| r_aplauso, r_hinchada | aplausos; la tribuna reacciona | Philipp Feit / Sound of Sankt Pauli 829454, 829453 |
| r_silbato | silbato del árbitro | SpliceSound 218318 |
| r_pata1–4 | patadas | Luisa_Sanchez 813402, bittermelonheart 555042, 14FPanskaBubik_Lukas 418552, musita182 261267 |
| r_red | la red | Luisa_Sanchez 816989 |
| r_bote, r_toque, r_pared | botes, toques y la pared de la calle | NathanaelBray 650976, purchasing102 521825, 1skyland 543167 |

### `banco/`: los demás
SS14 = space-wizards/space-station-14. Solo archivos marcados CC0.

| Archivo | Para qué | Autor y número | Vía |
|---|---|---|---|
| snowstep1–4 | nieve | alexo400 543385 | SS14, snowstep |
| coin3 | llavero del velador | Sorce 425130 | SS14 |
| roce | la red, barrida | Tao7891 | SS14, card_drag |
| soplo | movimientos rápidos | Nightflame 368615 + Qat 108332 | SS14, nightmare_poof |
| golpe_sordo | caídas | philRacoIndie 512483 | SS14, largethud |
| trinquete, trinquete2 | reflectores, foco, paraguas, cámaras | FilmOrbit 554299 | SS14, utilityknife |
| metal1 | reflectores | magnuswaker 614063 | SS14, metal_hit |
| bandera | paraguas, malla | estupe 186357 | SS14, plasticflaps |
| plastico | cámaras | martian 338854 | SS14, plastic_drop |
| charco | charcos | deadrobotmusic 609953 | SS14, splash |
| confeti | confeti, agua del paraguas | soundza | soundkit |

### ESC-50 (`audio/*.wav`)
Solo clips marcados CC0 en su archivo LICENSE.

| Clip | Para qué | Autor |
|---|---|---|
| 5-193339-A-10, 4-181286-A-10 | lluvia | soundman9826, asbestos bill |
| 1-101296-A-19 | trueno | raoul_slayer |
| 4-195707-A-13 | grillos | adneonlux |
| 4-187769-B-14, 4-223127-A-14 | pájaros | dwareing, keweldog |
| 4-218304-A-25 | pasos en el pasto | MentalSanityOff |
| 4-198962-B-25 | pasos del túnel, la rodilla en la banca | Mydo1 |
| 2-25292-A-22, 2-25293-A-22 | aplausos | freesound |
| 2-91912-A-33 | palanca y banca que crujen | Filipe Chagas |
| 1-73123-A-26 | risas | sagetyrtle |
