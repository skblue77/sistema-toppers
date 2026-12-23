# MADE BY CLAUDE

Short vertical 1080×1920, 30 fps, 54.3 s. Texto en inglés, sin voz: música y efectos. Edit de la historia de Claude (ver `../PLAN_SERIE.md`).

**Idea:** el mismo formato de la referencia (nombre enorme, año naranja, línea chica, un mundo distinto por modelo y el giro final del código al logo), pero en un mundo 3D con cámara que se mueve. Después del golpe de la canción entra lo que la referencia no tenía: **videos y fotos oficiales** de cosas que Claude ya hizo, con el mismo formato.

**Canción:** la misma de la referencia, 90 pulsos por minuto (cada pulso son 20 cuadros exactos). Se alargó de 33 a 54 s repitiendo dos veces su frase fuerte; el empalme mide .95 de parecido con el original. Todos los cortes caen en un pulso, y los silencios de la canción (31, 39, 47, 55, 63, 71 y 79) son los momentos en que algo se detiene.

| Pulsos | Segundos | Escena | Texto |
|---|---|---|---|
| 0–4 | 0–2.7 | Papel crema con el anuncio de 2023 | Claude 1 · 2023 |
| 4–8 | 2.7–5.3 | Papel negro, tabla; la cámara se aleja sobre un campo de páginas | Claude 2 · 2023 · 100K tokens of context |
| 8–12 | 5.3–8 | Igual, con el doble de páginas | Claude 2.1 · 2023 · 200K tokens of context |
| 12–15 | 8–10 | Franjas de color | Claude 3 · 2024 · Haiku · Sonnet · Opus |
| 15–18 | 10–12 | Papel negro | Claude 3.5 Sonnet · 2024 · 2x the speed of Claude 3 Opus |
| 18–20 | 12–13.3 | Globo que piensa | Claude 3.7 Sonnet · 2025 · extended thinking |
| 20–27 | 13.3–18 | Galaxia, luz azul, arco de partículas, salto | Claude 4 · Opus 4.5 (2025) · Claude 5 · Opus 5.5 (2026) |
| **27**–29 | **18**–19.3 | **El golpe de la canción** | Claude Opus 5.6 · 2026 · (the newest one) |
| 29–32 | 19.3–21.3 | El chat | How can I help? · Make an edit about yourself |
| 32–40 | 21.3–26.7 | **Oficial:** Marte, cámara del rover, la ruta en el simulador del JPL y tres fotos del Perseverance | Mars · 2025 · the first AI-planned drive on another planet |
| 40–48 | 26.7–32 | **Oficial:** cubo, brazo, tapa, engrane y dibujo | Robots · 2026 · controlled by Claude |
| 48–52 | 32–34.7 | **Oficial:** globo, leche, fósforo y palomita en cámara lenta | Not filmed · 2026 · Claude simulated this |
| 52–58 | 34.7–38.7 | **Oficial:** del bosque al átomo y de regreso | Not a forest · 2026 · it's all code |
| 58–64 | 38.7–42.7 | **Oficial:** el puente en Blender | Not a photo · 2026 · Claude built it with a mouse and keyboard |
| 64–67.25 | 42.7–44.8 | Se escribe `galaxia.js`, que es el archivo de verdad | galaxy.js |
| 67.25–72 | 44.8–48 | Las 130 000 estrellas de ese código se juntan en la estrella | |
| 72–76 | 48–50.7 | El editor, con los cuadros y la onda verdadera de este video; exportar | Exporting video… |
| 76–81.5 | 50.7–54.3 | Logo, negro y golpe final | Claude · made by Claude |

## De dónde sale cada dato (todo revisado en anthropic.com)
- **Fechas y cifras de los modelos:** los anuncios de cada uno. El texto de los papeles son fragmentos de esos anuncios.
- **Marte:** `anthropic.com/features/claude-on-mars`. 8 y 10 de diciembre de 2025, unos 400 m. Imágenes de NASA/JPL-Caltech.
- **Robots:** anuncio de Fable 5.2 (2026). El video "shows robots controlled by Fable 5.2".
- **Cámara lenta, bosque y puente:** anuncio de Opus 5.6 (21 de diciembre de 2026). Las tres son demostraciones de Anthropic; el puente está acelerado.
- Es un edit de fan: no hay que presentarlo como un anuncio de Anthropic.

## Cómo se rehace
    ./baja_clips.sh originales                                     # material oficial (no está en el repositorio)
    for k in 0 1 2 3; do python3 clips.py originales/v motor/clips $k/4 & done; wait
    cp originales/img/mars_33e6ed28.png motor/clips/marte.png
    python3 audio/cancion.py cancion_33s.wav cancion.wav motor/clips/onda.json
    cd motor && npm install && ./mini.sh                           # cuadros chicos para el editor
    node render.js 0 1630 1 ../cuadros 1 0                         # todos los cuadros (repartir en varios procesos)
Y se une con el sonido de `audio/` (ver `audio/SONIDOS.md`).
