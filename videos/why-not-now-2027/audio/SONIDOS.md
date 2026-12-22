# Sonido de WHY NOT NOW? (V2)

`sonidos.py` es la caja de sonidos y `efectos.py` los coloca en el segundo exacto de la animación.
Los dos leen `tiempos.json`, que sale de la misma línea de tiempo que usan las escenas. Si cambia una escena, el sonido la sigue.

    node ../motor/tiempos.mjs > tiempos.json               # línea de tiempo
    git clone https://github.com/karolpiczak/ESC-50        # grabaciones
    python montar_musica.py cancion.wav musica.wav         # canción montada (entrada: 44.1 kHz)
    export ESC50=ESC-50/audio/  SONIC=/usr/share/sonic-pi/samples/  SF2=/usr/share/sounds/sf2/FluidR3_GM.sf2
    python efectos.py musica.wav salida                    # unos 20 s

Sale `mezcla.wav` (canción + efectos), `solo_efectos.wav` y `hoja_de_efectos.txt` (qué suena en cada segundo).
En Ubuntu: `apt install ffmpeg fluidsynth fluid-soundfont-gm sonic-pi-samples` y `pip install numpy scipy soundfile soxr`.
`banco/llanto.flac` ya viene hecho. Para rehacerlo: `pip install pyworld` y `python llanto.py voz.ogg` (voz: freesound 252239).

## Reglas que funcionaron
- Los sonidos reales van casi secos. Con mucho eco, un reloj parece platos y una cadena parece un disparo.
- Un tono grave sintético debajo de una grabación la hace sonar a batería. Mejor no ponerlo, o ponerlo muy bajo.
- Cada sonido se comprobó solo y dentro de la mezcla con un clasificador (YAMNet): tiene que reconocerse como lo que es.
- Volumen final: −14.3 LUFS, pico −1.5 dB. También se simuló el parlante de un teléfono.

## Fuentes
Todo es CC0 (dominio público), salvo FluidR3 GM, que es MIT. La canción no está incluida en el repositorio.

**Instrumentos:** muestras de Sonic Pi (CC0) y FluidR3 GM (cuerdas, piano, coro, arpa y campanas de la escena de la luz y del amanecer).

### `banco/`
| Archivo | Para qué | Autor y número en freesound | Vía |
|---|---|---|---|
| hoja | hojas del calendario que pasan | gynation 82378 | tgstation, paper_flip |
| sorbida | la mamá sorbe por la nariz | SpliceSound 218307 | tgstation, female_sniff |
| plastico | el teléfono cae | martian 338854 | SS14, plastic_drop |
| loza | plato y cubiertos | tcrocker68 235602 | tgstation, glass_pick_up |
| piedra_rota | los escalones se rompen | Bertsz 524312 | tgstation, rock_break |
| cadena3 | cadena | MWsfx 575388 | SS14, fence_rattle3 |
| herrajes | cadena, tirón | Nox_Sound 556648 | SS14, toolbox_open |
| metal1 | mancuernas | magnuswaker 614063 | SS14, metal_hit |
| soplo | telas y movimientos rápidos | Nightflame 368615 + Qat 108332 | SS14, nightmare_poof |
| golpe_sordo | cae en la cama | philRacoIndie 512483 | SS14, largethud |
| manija | perilla de la puerta | Hotlavaman 108673 | tgstation, metal_pick_up |
| roce | cordones de los tenis | Tao7891, pull 37363 de SS14 | SS14, card_drag |
| llanto | la mamá llora | Reitanna 252239 + dos respiraciones de ESC-50 | armado con `llanto.py` |

SS14 = space-wizards/space-station-14. En los dos repositorios se usaron solo archivos marcados CC0.

### ESC-50 (`audio/*.wav`)
| Archivo | Nombre original | Autor y número en freesound | Para qué |
|---|---|---|---|
| 1-101296-A-19 | thunderstorm.wav | raoul_slayer 101296 | trueno |
| 1-101296-B-19 | thunderstorm.wav | raoul_slayer 101296 | trueno |
| 1-115921-A-22 | Clapping, Small audience, far away.wav | issalcake 115921 | agarres y manos |
| 1-155858-E-25 | Footsteps in Factory Hall on Wood and Concrete.wav | RutgerMuller 155858 | pasos y carrera |
| 1-160563-A-48 | Fireworks July 3, 2012 | daveincamas 160563 | fuegos artificiales |
| 1-160563-B-48 | Fireworks July 3, 2012 | daveincamas 160563 | fuegos artificiales |
| 1-17808-A-12 | Foc.WAV | Everard 17808 | la venda se deshace en brasas |
| 1-30709-B-23 | breath.wav | UncleSigmund 30709 | respiración |
| 1-36164-B-26 | laughs2.wav | sagetyrtle 36164 | risas |
| 1-48413-A-38 | clock.wav | cynical 48413 | reloj de fondo |
| 1-51805-B-33 | door hinge squeak creak o,c.aiff | kyles 51805 | se abre la puerta |
| 2-117615-A-48 | Fireworks - explode and fizz.wav | soundmary 117615 | fuegos artificiales |
| 2-117615-B-48 | Fireworks - explode and fizz.wav | soundmary 117615 | fuegos artificiales |
| 2-173559-A-39 | 002.wav | gevaroy 173559 | la sombra se rompe |
| 2-25292-A-22 | Bye_Bye_Claps_ses1.wav | freesound 25292 | gente festejando a lo lejos |
| 3-112557-A-23 | Frightened Breathing.aiff | nickrave 112557 | respiración, llanto |
| 3-117504-A-16 | winter wind 01a.aiff | klangfabrik 117504 | viento |
| 3-119459-A-26 | Male Laughter.wav | Eneasz 119459 | risas |
| 3-164688-A-38 | Ticking_clock.wav | Adam_N 164688 | reloj |
| 4-161519-A-19 | 20120720Thunder.wav | daveincamas 161519 | trueno |
| 4-181286-A-10 | Wind and Sprinkling Rain | asbestos bill 181286 | lluvia |
| 4-187769-B-14 | binaural-birds-06-05-2013.flac | dwareing 187769 | pájaros |
| 4-198962-B-25 | footsteps on wood | Mydo1 198962 | pasos sobre madera |
| 4-204777-A-39 | Breaking Glass | ngruber 204777 | la sombra se rompe |
| 4-212604-B-15 | Water droplets | l3ardoc 212604 | lágrima que cae |
| 4-223127-A-14 | general birdsong.wav | keweldog 223127 | pájaros |
| 5-117773-A-16 | roaring wind.aiff | klangfabrik 117773 | viento fuerte |
| 5-160614-D-48 | Fireworks July 4, 2012 | daveincamas 160614 | fuegos artificiales |
| 5-193339-A-10 | rain.mp3 | soundman9826 193339 | lluvia |
| 5-215005-A-32 | Computer Dell Keyboard Typing.wav | EthanolProductions 215005 | toques en la pantalla |
| 5-219044-A-46 | Church Clock Strikes 12.wav | JarredGibb 219044 | campana de iglesia |
| 5-235593-A-23 | Girl_Heavy_Breathing.wav | tcrocker68 235593 | respiración, llanto |
| 5-244526-A-26 | laugh.mp3 | smartxxd 244526 | risas |
| 5-251426-A-30 | pukanie1.wav | colo777 251426 | golpes en la puerta |

**Hecho con código:** viento, zumbido del teléfono, latidos, aire que crece y golpes graves.
