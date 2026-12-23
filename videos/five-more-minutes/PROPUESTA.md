# FIVE MORE MINUTES

Short vertical 1080×1920, 30 fps, 70.2 s. Texto en inglés, sin voz: música y efectos. Video de fútbol de la serie (ver `../PLAN_SERIE.md`).

**Idea:** se acaba la práctica y la pregunta queda arriba todo el video: **WHO STAYS?** Cinco jugadores con su etiqueta (MOTIVATION, TALENT, EXCUSES, EGO y DISCIPLINE) se van uno por uno, y con cada uno se apaga un reflector. DISCIPLINE pide lo mismo todas las noches: "five more minutes". En la final, el árbitro levanta un tablero que dice **+5**: los cinco minutos que nadie quería son los que deciden el partido.

**Personaje:** general. Sin nombre, sin logo, sin número ni gesto de ningún jugador real. Los equipos y el torneo ("THE FINAL") son inventados. Tampoco hay rol de fe: es solo motivación.

**Canción:** la del primer video, 35/60 s por pulso. Se cae cuando DISCIPLINE se queda solo y vuelve en el cuadro en que el velador prende las luces; se vuelve a cortar con la chilena en el aire y regresa cuando le pega.

| Segundos | Escena | Texto |
|---|---|---|
| 0–2.9 | Cinco espaldas, cinco nombres; la cámara se abre | PRACTICE IS OVER. / WHO STAYS? |
| 2.9–5.2 | Los cinco tiran; la cámara está detrás de la red | |
| 5.2–8.7 | MOTIVATION sale con todo y se sienta | I'LL START MONDAY. |
| 8.7–12.2 | TALENT hace trucos; DISCIPLINE no deja de tirar al fondo | I'M ALREADY GOOD. |
| 12.2–15.4 | Llueve; EXCUSES abre un paraguas | BUT IT'S RAINING. |
| 15.4–19.2 | EGO posa para las fotos y se va | DID THEY FILM ME? |
| 19.2–22.4 | DISCIPLINE intenta la chilena y falla | |
| 22.4–27.2 | El velador apaga la luz; cinco dedos | GO HOME, KID. / FIVE MORE MINUTES. |
| 27.2–31.8 | De niño, lo mismo en la calle; la mamá prende el foco | FIVE MORE MINUTES, MOM! |
| 31.8–33.8 | El velador duda, sonríe y sube la palanca | |
| **33.8**–38.5 | **Vuelve el golpe.** Noches 1, 47, 121 y 214: lluvia, nieve y por fin le pega; el velador se queda a mirar | NIGHT 1 … NIGHT 214 |
| 38.5–43.2 | La final, 0–0. Cada uno falla por lo mismo de siempre | |
| 43.2–45.5 | La banca | WHO'S STILL READY? |
| 45.5–48.1 | El tablero del árbitro: +5 | FIVE MORE MINUTES. |
| 48.1–51.9 | DISCIPLINE la roba y los cinco juegan juntos; EGO por fin la pasa | |
| 51.9–55.9 | En el aire. La misma chilena con lluvia, con nieve y de niño | |
| **55.9**–59.7 | **Le pega.** Gol, red, pasto | NOBODY SAW THE NIGHTS. |
| 59.7–62.9 | Lo cargan; los demás se van y él levanta cinco dedos | EVERYONE SAW THE GOAL. |
| 62.9–65.3 | El estadio se vacía y se apaga; el velador otra vez | YOU WON. GO HOME. |
| 65.3–68.2 | Vuelven los cuatro, y con cada uno se prende una luz | FIVE MORE MINUTES. |
| 68.2–70.2 | El balón solo | WILL YOU STAY? |

Cosas que se repiten a propósito: los cinco dedos (noche, niño, final, cierre), las luces que se apagan y se prenden, la misma chilena en cuatro lugares con el cuerpo en la misma posición, y los grillos del final, que son los del principio (el video se repite sin que se note).

## Cómo se rehace
    cd motor && npm install
    node tiempos.mjs > ../audio/tiempos.json          # línea de tiempo: la usan la animación y el sonido
    node revisa_textos.js                             # cuánto dura cada texto, si se pisan o se salen
    node render.js 0 2105 1 ../cuadros 1 0            # todos los cuadros (repartir en varios procesos; SKIP=1 retoma)
Y se une con el sonido de `audio/` (ver `audio/SONIDOS.md`).

`motor/`: `cancha.js` (cancha, reflectores, lluvia y nieve), `estadio.js`, `calle.js`, `elenco.js` y `futbol.js` (jugadores, balón, red y poses), `hud.js` (textos fijos y marcador), `escenas/` y `guion.js` (el orden).
