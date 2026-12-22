# LAST PLACE

Short vertical 1080×1920, 30 fps, 78.8 s. Texto en inglés, sin voz: música y efectos. Fase 1 de la serie (ver `../PLAN_SERIE.md`).

**Idea:** va ganando la carrera de su vida y lo pasa TOO LATE, un carro que no hace ruido y tiene un reloj por cabeza. Cae hasta el último lugar. Lo que lo levanta no es él: son los sacrificios de sus papás. El enemigo no es otro piloto, es creer que ya es tarde.

**Que se entienda que es Fórmula 1:** monoplaza con halo, alerones y ruedas descubiertas, volante con pantalla y luces de cambio, semáforo de cinco luces, torre de posiciones, pianos rojos y blancos, radio del equipo y podio. Sin logo oficial, escuderías ni personajes de otras películas.

| Segundos | Escena | Texto | Sonido |
|---|---|---|---|
| 0–2.2 | Parrilla bajo la lluvia, cinco luces rojas | THIS RACE IS YOUR LIFE. | Toda la parrilla acelerando en vacío, lluvia, cinco avisos |
| 2.2–5.3 | Sale en primera persona; la cámara atraviesa el halo | GO GO GO | **Entra la canción**, motor |
| 5.3–11.5 | Va P1. En el espejo aparece una luz azul; TOO LATE se le pone al lado y lo mira | P1 · TOO LATE | Turbina, reloj 0:00 |
| 11.5–16.2 | Lo pasa como si nada. Lo pasan todos: P1 → P20 | la torre de posiciones | Golpe, un motor por cada carro |
| 16.2–22.4 | Trompo en cámara lenta. Queda solo | LAST PLACE | La canción se frena y **se calla** |
| 22.4–26 | Dentro del casco, a oscuras. Un dibujo pegado en la cabina | IT'S OVER. | Lluvia en el casco, respiración |
| 26–30.2 | El dibujo cobra vida: carrito de cartón | YOUR FIRST RACE. | Ruedas, risa, pájaros |
| 30.2–35.7 | El papá vende su carro para comprarle el kart | HE SOLD HIS CAR SO YOU COULD DRIVE YOURS. | Carro viejo, pasos |
| 35.7–41.4 | La mamá cose de madrugada | SHE GAVE UP HER SLEEP SO YOU COULD DREAM. | Máquina de coser, grillos |
| 41.4–44.7 | El viento da vuelta al dibujo; de aquí hasta la meta corre con esa frase enfrente | "God is with you. — Mom" | Papel, coro lejano |
| 44.7–47.9 | Los papás siguen en la grada vacía | WE'RE STILL HERE, SON. | Radio, latido |
| 47.9–49.5 | Abre los ojos, baja la visera | FINAL LAP | Visera, motor que sube |
| **49.47**–57.2 | **Ya va acelerando.** Rompe PRESSURE, DOUBT y FEAR | P4 · P3 · P2 | **Vuelve la canción** en ese cuadro |
| 57.2–64.6 | Duelo con TOO LATE; el reloj vuelve a correr: 0:01 | NEVER TOO LATE | Dos motores juntos |
| 64.6–65 | Todo se detiene | | **Silencio**, un latido |
| 65–68 | Gana | P1 · WINNER | La canción y la tribuna |
| 68–72.7 | Le da el trofeo a sus papás. La foto se vuelve el dibujo de cuando era niño | THIS IS YOURS. | Trofeo, crayón |
| 72.7–78.8 | El dibujo vuelve a ser real: los papás empujan el carrito hacia el sol | THEY GAVE UP EVERYTHING SO YOU WOULD NEVER GIVE UP. | Ruedas, risa |

## Reglas que se cumplen
- Cada frase se ve completa al menos 1.5 s, o más si es larga (`node motor/revisa_textos.js` lo mide).
- La cámara nunca está fija. En la mitad de la carrera hay tomas de perfil que parecen un dibujo plano y luego giran.
- Los recuerdos son lentos y cálidos; la carrera, rápida y fría.

## Cómo se rehace
    cd motor && npm install
    node render.js 0 2364 1 ../../../cuadros 1 0          # todos los cuadros (con 4 procesos: 0 2364 4, 1 2364 4, ...)
    ffmpeg -framerate 30 -i cuadros/%04d.jpg ...          # y se une con el sonido de audio/ (ver audio/SONIDOS.md)
