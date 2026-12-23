# WHO REACHES THE TOP?

Short vertical 1080×1920, 30 fps, 59.5 s. Texto en inglés, sin voz: música y efectos. Fase 2 de la serie (ver `../PLAN_SERIE.md`).

**Idea:** cinco escaladores salen a las 5:00 AM hacia la misma cima. Cada uno lleva su nombre: MOTIVATION, TALENT, EGO, DISCIPLINE y FAITH. El que más cae es el que no puede solo, y es al que sostienen. La vuelta final: la montaña era la cobija de alguien que todavía está en la cama. Los cinco son las voces que uno oye cuando suena el despertador.

**Dura menos de un minuto** y va sincronizado con la canción del primer video (WHY NOT NOW?). Un pulso son 17.5 cuadros.

| Segundos | Escena | Texto | Sonido |
|---|---|---|---|
| 0–2.2 | Cinco faros se encienden, uno por golpe. 4:59 → 5:00 | WHO REACHES THE TOP? | La canción apagada, viento, un clic por faro, bip del reloj |
| 2.2–4.5 | Arrancan. La vista plana gira y aparece el vacío | los cinco nombres y los metros | **Entra la canción** |
| 4.5–6.9 | La cámara baja del primero al último. A FAITH se le va un pie | | Manos y pies de cada uno, piedras |
| 6.9–11.5 | MOTIVATION se queda sin aire y se deja resbalar | MAYBE TOMORROW. | Viento, suspiro. Suelta la cuerda en el micro-silencio de la canción |
| 11.5–14.4 | TALENT salta a una repisa con una mano y se duerme | I HAVE TIME. | Nieve, ronquido |
| 14.4–18.5 | EGO le corta la cuerda a FAITH | NO ROOM FOR TWO. | Risa, navaja, hebras; el corte cae en el micro-silencio |
| 18.5–21.2 | FAITH cae. DISCIPLINE estira la mano y no llega | | La canción **se cae** con el cuerpo; latido |
| 21.2–27.6 | En la repisa, a oscuras. De rodillas | GOD… I CAN'T SEE THE TOP. | Viento, respiración, piano con la melodía de la canción |
| 27.6–30 | Baja una cuerda de luz | I CAN. | Coro y cuerdas; la melodía sube |
| 30–32.5 | Corre y salta al vacío | I'VE GOT YOU. | Pasos, latido, aire |
| **32.5**–37.2 | **Agarra la cuerda.** Sube y pasa a TALENT, que sigue dormido | FAITH | **Vuelve la canción** en ese cuadro |
| 37.2–39 | EGO celebra solo y se le rompe la cornisa | | Risa, hielo que se raja, la corona |
| 39–44.2 | A DISCIPLINE se le acaban las fuerzas y se suelta. FAITH le agarra la mano | I CAN'T HOLD ON. · I'VE GOT YOU. | Se suelta en el micro-silencio; la mano cae en el golpe |
| 44.2–51.2 | Suben al mismo paso, cruzan las nubes y llegan. La cámara se aleja: era una cobija | TOGETHER. | Platillo, aire, pájaros; el despertador en el micro-silencio |
| 51.2–54.4 | Abre los ojos. Los cinco están en su cama | ALL FIVE WAKE UP WITH YOU. | Sábanas, cinco campanitas |
| 54.4–58.2 | Pone los pies en el piso y se levanta | WHICH ONE GETS YOU UP? | Dos pies en la madera, se estira |
| 58.2–59.5 | Negro | TOMORROW 4:59 AM | Último golpe |

## Reglas que se cumplen
- Cada frase se ve completa al menos 1.5 s, o más si es larga (`node motor/revisa_textos.js` lo mide).
- La cámara nunca está fija.
- FAITH repite lo que le dijeron: "I'VE GOT YOU." se lo dicen y después lo hace.

## Cómo se rehace
    cd motor && npm install
    node render.js 0 1785 1 ../../../cuadros 1 0          # todos los cuadros (con 4 procesos: 0 1785 4, 1 1785 4, ...)
    ffmpeg -framerate 30 -i cuadros/%04d.jpg ...          # y se une con el sonido de audio/ (ver audio/SONIDOS.md)
