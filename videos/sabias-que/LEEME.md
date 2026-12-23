# LA POLILLA — cómo se hizo

Primer video de la serie "¿Sabías que…?". 45.67 s, 1080×1920, 30 cuadros por segundo. Todo con herramientas gratis.

## Línea de tiempo
| Segundo | Qué se ve | Qué se oye además de la voz y la canción |
|---|---|---|
| 0–2.3 | La polilla choca dos veces con el foco; el corazón se le rompe | aleteo, dos toques en el vidrio, crujido |
| 2.3–4.0 | Los científicos y las dos cámaras. COSTA RICA | barrido, grillos |
| 4.0–7.0 | Cámara lenta: la polilla mira triste, cae una lágrima | clic, tiempo que se frena, alas lentas |
| 7.0–10.8 | De 150 millones de años a HOY, siempre con la luna arriba | contador, dinosaurio, campanitas |
| 10.8–16 | Se pone de espaldas a la luz. Una ráfaga la voltea y se endereza. ARRIBA | viento, campanita |
| 16.1–21.2 | Cae un foco, se prende, y ella empieza a dar vueltas. 1, 19, 63… +99 | interruptor, vueltas de un oído al otro |
| 21.2–23.7 | No es amor: la brújula sin norte | corazón roto, aguja |
| 23.7–27 | El mismo dibujo, contigo dando vueltas alrededor de ella | pasos, corazón que se desinfla |
| 27–31 | A oscuras, con lluvia, llega un mensaje: "hola, ¿estás?" | lluvia, notificación |
| 31–33.3 | Dentro del ojo está su cielo. La luna era un foco | crece con el redoble, parpadeo |
| 33.3 | Alguien apaga el foco | interruptor, silencio |
| 33.9–45.7 | Clip horizontal centrado, con la letra. AMOR en 34.93 | la canción a todo volumen |

## Piezas
- `motor/`: dibujos y animación (Canvas 2D en Chromium). `base.js` sirve para toda la serie; `polilla.js` es este video.
  `CLIP=carpeta node render.js polilla inicio fin paso carpeta_de_salida muestras`
- `audio/`: `voz.py` (narración por frases), `arma.py` (canción alargada + voz + tiempo de cada palabra),
  `polilla_efectos.py` (efectos y mezcla), `sonidos.py` (caja de sonidos).
- `clip/`: endereza la pantalla filmada, quita los cuadritos de compresión, corrige el tinte violeta.

## Voz y sonidos
Voz: Piper, `es_ES-davefx-medium` (CC0), medio tono más grave. Todo lo de abajo es CC0, revisado el 23 de diciembre de 2026.

| Archivo | Para qué | Autor y número |
|---|---|---|
| q_polilla | aleteo de una polilla de verdad | HYPERBLOODHELL 693457 (Freesound) |
| q_prende, q_apaga | interruptor | xkeril 613150 (Freesound) |
| q_camara | cámara | louis0118 467880 (Freesound) |
| 4-195707-A-13 | grillos | adneonlux 195707 (ESC-50) |
| 5-193339-A-10, 4-181286-A-10 | lluvia | soundman9826 193339, asbestos bill 181286 (ESC-50) |

Lo demás está sintetizado. Limpieza del clip: Real-ESRGAN `realesr-general-x4v3` (BSD-3). Tipografías: Montserrat y
Libre Baskerville (OFL). La canción y el clip son de terceros y no están en el repositorio.
