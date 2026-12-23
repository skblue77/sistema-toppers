# Sonido de LAST PLACE

Todo sale de la misma línea de tiempo que la animación. Si cambia una escena, el sonido la sigue.

    node ../motor/tiempos.mjs > tiempos.json                  # línea de tiempo
    node ../motor/exporta_sonido.js pista.json                # dónde está cada carro y la cámara, 60 veces por segundo
    export ESC50=ESC-50/audio/  SONIC=/usr/share/sonic-pi/samples/  SF2=/usr/share/sounds/sf2/FluidR3_GM.sf2
    python montar_musica.py cancion.wav pistas musica         # canción cortada + música de los recuerdos
    python carros.py motores                                  # un motor por carro
    python efectos.py musica motores salida                   # efectos y mezcla

Sale `mezcla.wav` (canción + efectos), `solo_efectos.wav` y `hoja_de_efectos.txt` (qué suena en cada segundo).
`pistas/` son las cuatro pistas de la canción separadas con demucs. En Ubuntu: `apt install ffmpeg fluidsynth fluid-soundfont-gm sonic-pi-samples` y `pip install numpy scipy soundfile soxr`. ESC-50: `git clone https://github.com/karolpiczak/ESC-50`.

## Los dos relojes
Las escenas están animadas en su propio tiempo (el *guion*). `../motor/tiempos.mjs` dice en qué pulso de la canción cae cada momento (`ANCLAS`) y `tiempo.py` hace la misma cuenta para el sonido. Para cambiar de canción solo se tocan `PULSO`, `G0`, `V0` y `ANCLAS`; imagen, motores y efectos se acomodan solos.

La canción es la del primer video (WHY NOT NOW?). Medidas: pulso real 0.585135 s; el ritmo vuelve en 21.321 s; Do menor, 17 centésimos por encima de La 440. Sus partes, en pulsos desde ese golpe: −36…−20 bombo cada medio pulso; −20…−4 tono suspendido que cae; 0…64 el golpe, con micro-silencios en 15, 31, 47 y 63. Se acelera 0.3 % para que dos pulsos sean 35 cuadros exactos.

## Cómo está hecho
- **Motores (`motores.py`, `carros.py`):** cada carro suena según sus revoluciones, su distancia y su velocidad en la escena, con efecto Doppler. El carro de YOU cambia de marcha en los mismos instantes que se ven en el volante, y casi siempre en un golpe de la canción. Con ritmo, los motores bajan un poco en cada golpe para dejarlo pasar.
- **TOO LATE no tiene motor:** es una turbina real. Por eso da miedo: casi no se oye hasta que está al lado.
- **Música:** la canción se cae en el trompo (16.2 s) y vuelve en el primer cuadro de la remontada (49.7 s). En los recuerdos suena su misma melodía con piano, cajita y cuerdas. Al bajo se le suman armónicos: esta canción vive por debajo de 60 Hz y un celular no llega ahí.
- **Silencio (65.6–66.0 s):** es el micro-silencio de la propia canción. Se callan también los motores y el público. Solo quedan un latido y el aire que toma.

## Reglas que funcionaron
- Los sonidos reales van casi secos.
- Una máquina con ritmo (coser, motor) no se puede repetir al revés para hacerla más larga: deja de sonar a máquina.
- Los pasos necesitan su cola completa (medio segundo) para sonar a pasos.
- El público se arma con 3 capas cercanas y 14 lejanas. Con menos, parece gente hablando.
- Cada sonido se revisó solo y dentro de la mezcla con un clasificador (YAMNet) y se midió que no quedara tapado.
- La música va 3 a 7 dB por encima de los efectos mientras hay carrera, también medida solo en lo que reproduce un celular (320–9000 Hz).
- Volumen final: −13.9 LUFS, pico −1.5 dB.

## Fuentes
Todo es CC0 (dominio público), salvo FluidR3 GM, que es MIT. La canción no está incluida en el repositorio.
**Instrumentos:** FluidR3 GM y muestras de Sonic Pi (bd_boom, ambi_haunted_hum, elec_blip2, drum_cymbal_soft, drum_splash_hard).

### `banco/`
Los números son de freesound. SS14 = space-wizards/space-station-14; tg = tgstation. Solo se usaron archivos marcados CC0.

| Archivo | Para qué | Autor y número | Vía |
|---|---|---|---|
| v10_bajo, v10_medio, v10_alto | motores de la carrera | kevp888 649889 | Speed Dreams, luuke42/omegasim |
| chorro, chorro_enciende | turbina de TOO LATE | kyles 453408 | SS14, jet_active y jet_ignite |
| derrape | salida, trompo y frenada | Landeplage | Kenney Starter-Kit-Racing |
| maquina_coser | la mamá cose | sukaton 60640 | SS14, uniformprinter |
| rueda1, rueda2 | carrito y kart | Ben Burnes (abstractionmusic) | lavenderdotpet/CC0-Public-Domain-Sounds, Chair Roll |
| trofeo1, trofeo2 | trofeo | Kenney | Impact Sounds, impactMetal_light |
| crayon1, crayon5 | la foto se vuelve dibujo | PDaefaul 631971 | SS14, paper_scribble |
| bandera | bandera a cuadros | estupe 186357 | SS14, plasticflaps |
| casco, casco_suelta | visera y casco | cupido-1 614199 | SS14, helmet |
| trinquete, trinquete2 | visera y clic de la foto | FilmOrbit 554299 | SS14, utilityknife |
| servo | la cabeza de TOO LATE gira | chainsaw_dinner_party 403075 | SS14, hydraulic_press |
| carton | carrito de cartón | Crinkem 492027 | SS14, card_tube_bonk |
| charco | charcos | deadrobotmusic 609953 | SS14, splash |
| metal_cierra | puerta del carro viejo | Nox_Sound 556648 | SS14, toolbox_close |
| metal1 | golpe de NEVER | magnuswaker 614063 | SS14, metal_hit |
| vapor | el motor caliente | kyles 453642 | SS14, gas_vent |
| soplo | telas y movimientos rápidos | Nightflame 368615 + Qat 108332 | SS14, nightmare_poof |
| golpe_sordo | golpes blandos | philRacoIndie 512483 | SS14, largethud |
| plastico | clic de la foto | martian 338854 | SS14, plastic_drop |
| roce | cuerda, cinta | Tao7891 | SS14, card_drag |
| hoja | papel | gynation 82378 | tg, paper_flip |
| radio_estatica, tribuna, confeti | radio, público, confeti | soundza | soundkit |

### ESC-50 (`audio/*.wav`)
| Archivo | Nombre original | Autor y número | Para qué |
|---|---|---|---|
| 1-155858-E-25 | Footsteps in Factory Hall on Wood and Concrete.wav | RutgerMuller 155858 | pasos en la calle |
| 4-218304-A-25 | 01-21 Footsteps, sneakers on gravel and leaves.wav | MentalSanityOff 218304 | pasos en el campo |
| 4-198962-B-25 | footsteps on wood | Mydo1 198962 | gradas |
| 5-193339-A-10 | rain.mp3 | soundman9826 193339 | lluvia |
| 4-181286-A-10 | Wind and Sprinkling Rain | asbestos bill 181286 | lluvia |
| 2-139748-A-15 | water dripping 1 | hybu 139748 | gotas en el casco |
| 4-161519-A-19 | 20120720Thunder.wav | daveincamas 161519 | trueno |
| 1-48413-A-38 | clock.wav | cynical 48413 | reloj de TOO LATE |
| 2-173559-A-39 | 002.wav | gevaroy 173559 | los nombres se rompen |
| 4-204777-A-39 | Breaking Glass | ngruber 204777 | los nombres se rompen |
| 1-160563-A-48, B | Fireworks July 3, 2012 | daveincamas 160563 | fuegos artificiales, escape |
| 5-160614-D-48 | Fireworks July 4, 2012 | daveincamas 160614 | fuegos artificiales |
| 2-117615-A-48, B | Fireworks - explode and fizz.wav | soundmary 117615 | fuegos artificiales, escape |
| 2-25292-A-22 | Bye_Bye_Claps_ses1.wav | freesound 25292 | aplausos |
| 5-221567-A-22 | cheering and clapping crowd 2 | AlaskaRobotics 221567 | público |
| 5-221568-A-22 | cheering and clapping crowd 1 | AlaskaRobotics 221568 | público |
| 1-30709-B-23 | breath.wav | UncleSigmund 30709 | respiración |
| 3-112557-A-23 | Frightened Breathing.aiff | nickrave 112557 | respiración |
| 4-164243-A-26 | Young girl laughing uncontrollably.mp3 | caculo 164243 | risa |
| 3-154758-A-44 | Car Engine Idling.wav | jpkweli 154758 | carro del papá en marcha |
| 3-141240-A-44 | Renault 19 underhood acceleration | lovretta 141240 | el carro arranca |
| 4-186940-A-44 | engine3_idle_loop.wav | ReadeOnly 186940 | el carro se aleja |
| 4-195707-A-13 | Evening_crickets.wav | adneonlux 195707 | grillos |
| 4-223127-A-14 | general birdsong.wav | keweldog 223127 | pájaros |
| 4-187769-B-14 | binaural-birds-06-05-2013.flac | dwareing 187769 | pájaros |
