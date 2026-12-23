# Sonido de WHO REACHES THE TOP?

Todo sale de la misma línea de tiempo que la animación.

    node ../motor/tiempos.mjs > tiempos.json                  # línea de tiempo
    export ESC50=ESC-50/audio/  SONIC=/usr/share/sonic-pi/samples/  SF2=/usr/share/sounds/sf2/FluidR3_GM.sf2
    python montar_musica.py cancion.wav pistas musica         # canción cortada + música de la oración
    python efectos.py musica salida                           # efectos y mezcla

Sale `mezcla.wav` (canción + efectos), `solo_efectos.wav` y `hoja_de_efectos.txt` (qué suena en cada segundo).
`pistas/` son las cuatro pistas de la canción separadas con demucs. Lo que hay que instalar está en `../../last-place/audio/SONIDOS.md`.

## Cómo está hecho
- **La canción** es la del primer video. Se cae cuando se corta la cuerda (17.95 s), calla en la oración y vuelve en el cuadro en que FAITH agarra la cuerda de luz (32.53 s). Los tres micro-silencios de la canción son: MOTIVATION se suelta, DISCIPLINE se suelta y suena el despertador.
- **La oración** tiene la misma melodía de la canción en piano y chelo; cuando baja la luz, sube y pasa a mayor.
- **Trepar:** cada mano y cada pie suena en el instante en que toca (la mano a .44 del paso y el pie a .84), por separado para los cinco.
- **La cuerda que cruje** es madera vieja de un muelle: suena igual que una cuerda tensa. Las versiones sintetizadas sonaban a trompeta.
- La música va por encima de los efectos (4 a 8 dB en las partes con ritmo), también medida solo en lo que reproduce un celular (320–9000 Hz).
- Cada sonido se revisó solo con un clasificador (YAMNet) y dentro de la mezcla. Volumen final: −13.8 LUFS, pico −1.5 dB.

## Fuentes
Todo es CC0 (dominio público), salvo FluidR3 GM, que es MIT. La canción no está incluida en el repositorio.
**Instrumentos:** FluidR3 GM y muestras de Sonic Pi (bd_boom, ambi_dark_woosh, drum_cymbal_soft).

### `banco/`
Los números son de freesound. SS14 = space-wizards/space-station-14; tg = tgstation. Solo archivos marcados CC0.

| Archivo | Para qué | Autor y número | Vía |
|---|---|---|---|
| snowstep1–4 | nieve, golpes en la nieve | alexo400 543385 | SS14, snowstep |
| coin3 | la corona cae | Sorce 425130 | SS14 |
| roce | manos en la cuerda | Tao7891 | SS14, card_drag |
| soplo | telas y movimientos rápidos | Nightflame 368615 + Qat 108332 | SS14, nightmare_poof |
| golpe_sordo | golpes blandos | philRacoIndie 512483 | SS14, largethud |
| piedra_rota | la cornisa y las piedras | Bertsz 524312 | tg, rock_break |
| casco | faros y equipo | cupido-1 614199 | SS14, helmet |
| trinquete, trinquete2 | faros, navaja | FilmOrbit 554299 | SS14, utilityknife |
| metal1 | navaja | magnuswaker 614063 | SS14, metal_hit |
| bandera | la capa | estupe 186357 | SS14, plasticflaps |
| plastico | clics | martian 338854 | SS14, plastic_drop |

### ESC-50 (`audio/*.wav`)
| Archivo | Nombre original | Autor y número | Para qué |
|---|---|---|---|
| 1-30709-B-23 | breath.wav | UncleSigmund 30709 | respiración |
| 3-112557-A-23 | Frightened Breathing.aiff | nickrave 112557 | respiración |
| 1-73123-A-26 | 0524laugh.wav | sagetyrtle 73123 | la risa de EGO |
| 2-52001-A-28 | Snorking#05.aif | scarfield 52001 | ronquido |
| 3-151557-A-28 | Snoring | Erik Pritzens 151557 | ronquido |
| 2-91912-A-33 | Dock,Wood,Creak,Water,Laping.wav | Filipe Chagas 91912 | cuerda y cama que crujen |
| 4-187769-B-14 | binaural-birds-06-05-2013.flac | dwareing 187769 | pájaros |
| 4-223127-A-14 | general birdsong.wav | keweldog 223127 | pájaros |
| 4-198962-B-25 | footsteps on wood | Mydo1 198962 | los pies en el piso |
| 4-218304-A-25 | 01-21 Footsteps, sneakers on gravel and leaves.wav | MentalSanityOff 218304 | pasos en la montaña |
