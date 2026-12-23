# LAST PLACE

Short vertical 1080×1920, 30 fps, 82.1 s. Texto en inglés, sin voz: música y efectos. Fase 1 de la serie (ver `../PLAN_SERIE.md`).

**Idea:** va ganando la carrera de su vida y lo pasa TOO LATE, un carro que no hace ruido y tiene un reloj por cabeza. Cae hasta el último lugar. Lo que lo levanta no es él: son los sacrificios de sus papás. El enemigo no es otro piloto, es creer que ya es tarde.

**Que se entienda que es Fórmula 1:** monoplaza con halo, alerones y ruedas descubiertas, volante con pantalla y luces de cambio, semáforo de cinco luces, torre de posiciones, pianos rojos y blancos, radio del equipo y podio. Sin logo oficial, escuderías ni personajes de otras películas.

**Va sincronizado con la canción del primer video (WHY NOT NOW?).** Un pulso son 17.5 cuadros. Cada corte, rebase, texto grande y cambio de marcha de la carrera cae en un pulso; en los recuerdos la canción calla.

| Segundos | Escena | Texto | Sonido |
|---|---|---|---|
| 0–2.2 | Parrilla bajo la lluvia, cinco luces rojas, una por golpe | THIS RACE IS YOUR LIFE. | La canción apagada, como dentro del casco; motores en vacío; silencio |
| 2.2–5.1 | Sale en primera persona; la cámara atraviesa el halo | GO GO GO | **Entra la canción**, motor |
| 5.1–11.5 | Va P1. En el espejo aparece una luz azul; TOO LATE se le pone al lado y lo mira | P1 · TOO LATE | Turbina, reloj 0:00. El susto cae en el micro-silencio de la canción |
| 11.5–16.2 | Lo pasa como si nada. Lo pasan todos: P1 → P20 | la torre de posiciones | Golpe, un motor por cada carro |
| 16.2–22.4 | Trompo en cámara lenta. Queda solo | LAST PLACE | La canción **se cae** y queda un tono que se apaga |
| 22.4–26 | Dentro del casco, a oscuras. Un dibujo pegado en la cabina | IT'S OVER. | Lluvia en el casco, respiración |
| 26–30.2 | El dibujo cobra vida: carrito de cartón | YOUR FIRST RACE. | Ruedas, risa, pájaros |
| 30.2–35.7 | El papá vende su carro para comprarle el kart | HE SOLD HIS CAR SO YOU COULD DRIVE YOURS. | Carro viejo, pasos |
| 35.7–41.4 | La mamá cose de madrugada | SHE GAVE UP HER SLEEP SO YOU COULD DREAM. | Máquina de coser, grillos |
| 41.4–44.7 | El viento da vuelta al dibujo; de aquí hasta la meta corre con esa frase enfrente | "God is with you. — Mom" | Papel, coro lejano |
| 44.7–47.9 | Los papás siguen en la grada vacía | WE'RE STILL HERE, SON. | Radio, latido |
| 47.9–49.7 | Abre los ojos, baja la visera | | Visera, bombo de lejos, la subida de la canción |
| **49.7**–57.3 | **Ya va acelerando.** Rompe PRESSURE, DOUBT y FEAR | FINAL LAP · P4 · P3 · P2 | **Vuelve la canción** en ese cuadro |
| 57.3–65.6 | Los papás gritan en el muro. Duelo con TOO LATE; el reloj vuelve a correr: 0:01 | NEVER TOO LATE | La tribuna en el micro-silencio (58.6); dos motores juntos |
| 65.6–66 | Todo se detiene | | **Silencio de la propia canción**, un latido |
| 66–69.5 | Gana | P1 | La canción y la tribuna |
| 69.5–74.8 | Le da el trofeo a sus papás. La foto se vuelve el dibujo de cuando era niño | THIS IS YOURS. | Trofeo, crayón |
| 74.8–82.1 | El dibujo vuelve a ser real: los papás empujan el carrito hacia el sol | THEY GAVE UP EVERYTHING SO YOU WOULD NEVER GIVE UP. | Ruedas, risa; la melodía termina en mayor y la canción da su último golpe |

## Reglas que se cumplen
- Cada frase se ve completa al menos 1.5 s, o más si es larga (`node motor/revisa_textos.js` lo mide).
- La cámara nunca está fija. En la mitad de la carrera hay tomas de perfil que parecen un dibujo plano y luego giran.
- Los recuerdos son lentos y cálidos; la carrera, rápida y fría.

## Cómo se rehace
    cd motor && npm install
    node render.js 0 2464 1 ../../../cuadros 1 0          # todos los cuadros (con 4 procesos: 0 2464 4, 1 2464 4, ...)
    ffmpeg -framerate 30 -i cuadros/%04d.jpg ...          # y se une con el sonido de audio/ (ver audio/SONIDOS.md)
