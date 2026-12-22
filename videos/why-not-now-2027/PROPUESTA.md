# WHY NOT NOW? (2027): análisis y propuesta

Short vertical 1080×1920, 30 fps. Texto en inglés, sin voz: solo música y efectos.

La versión 1 duró 47 s. **La versión 2, la vigente, dura 72 s** y está descrita en la sección 6; las secciones 2 y 3 cuentan la idea original.

## 1. Qué hacen las referencias

| | 47 s (ciclista), **estilo principal** | 29 s (escalada), **tono y rescate** | 22 s (boxeo), apoyo |
|---|---|---|---|
| Técnica | Mundo 3D con aspecto 2D | Capas 2D con parallax y contraluz | 2D con caras expresivas |
| Personaje | Cabeza blanca sin cara, cápsulas con borde negro | Igual, sin borde, con luz de contorno | Cara, cejas, lágrimas |
| Paleta | Azul noche / flashback cálido | Casi negro → atardecer naranja y morado | Neón / flashback gris |
| Giro | s 24: baja la música, corte y órbita de cámara | s 9.5: entra la música y aparece la mano | s 13.5: vuelve a la pelea |

**Estructura común:** lucha → recuerdo en silencio → golpe musical → regreso con más fuerza → abrazo.

### Cámara (referencia de 47 s, segundos 24 a 28)
1. Empieza de perfil exacto, con lente larga: parece un dibujo plano.
2. Gira hasta quedar casi detrás del personaje y sube un poco. Ahí se descubre la profundidad.
3. Vuelve al perfil. Todo con aceleración suave, sin cortar.
4. Refuerzos: siluetas desenfocadas en primer plano, fondo borroso por velocidad, objetos repetidos que marcan la fuga (vallas, focos, banderines), flotación leve de cámara.
5. El texto sigue al personaje en el espacio, pero siempre mira a la cámara.

### Acabado
Contorno negro uniforme, colores planos, luz pintada, resplandor, conos de luz, viñeta fuerte, grano, leve separación de color y desenfoque de movimiento.

### Audio
- Los tres usan la misma melodía. La del video de 29 s va unas 1.28× más rápida (y más aguda).
- Versión de 47 s: ~99.4 BPM (un pulso cada 0.604 s). Fuerte 0–5.8, tono suspendido 5.8–21, ambiente 21–24, **golpe en 24.1**, final en 41.7.
- Encima hay efectos sincronizados con la acción.

## 2. Historia

**Idea:** no le falta nada, pero no lo ve. La luz del teléfono le tapa los ojos como una **venda blanca**. Su enemigo es una sombra enorme de sí mismo llamada **TOMORROW**. En todo el video no tiene cara; los **ojos aparecen por primera vez cuando la luz le quita la venda**.

**Dios** no se nombra como personaje ni tiene rostro: es una mano de luz. La mamá reza detrás de la puerta y esa luz es la respuesta. Quien cree lo reconoce; quien no, ve esperanza.

| Tiempo | Música | Escena | Texto | Cámara | Efectos |
|---|---|---|---|---|---|
| 0.0–5.85 | Fuerte | Escalera infinita bajo tormenta, arrastra a TOMORROW. Resbala y cae | I CAN'T DO THIS ANYMORE | Perfil, empuje, giro al caer | Viento, trueno, pasos, tela |
| 5.85–10.8 | Tono suspendido | Cuarto y teléfono. Pasan los meses, él no se mueve | I'LL START TOMORROW | Órbita 2D→3D hasta la puerta | Zumbido, toques, hojas |
| 10.8–14.0 | El tono baja | La mamá deja un plato; él no abre | YOUR FOOD IS READY, SON. / I'M NOT HUNGRY. | Atraviesa la pared | Plato, pasos |
| 14.0–16.5 | Se apaga | 4:50 AM, el papá deja unos tenis nuevos | WHENEVER YOU'RE READY. | De la cara a las botas | Llaves, botas, caja |
| 16.5–18.7 | **Nada** | La mamá reza y llora detrás de la puerta | sin texto | Acercamiento muy lento | Llanto suave, respiración |
| 18.7–21.0 | **Nada** | 31 dic, 11:59 PM. Se apaga el teléfono, ve su reflejo | GOD... HELP ME. | Primer plano | Reloj, latido |
| 21.0–24.0 | **Nada** | La mano de luz quita la venda, aparecen sus ojos, se levanta y toma impulso | WHY NOT NOW? | Frontal, sube con él | Aire que crece, inhalación |
| **24.0**–33.06 | **Beat** | **Ya va corriendo** desde el primer cuadro. Entrena, ordena, come con su mamá, vuelve a la escalera | DAY 1 · DAY 90 · DAY 200 | Órbita completa de la referencia | Pisadas, respiración, pesas |
| 33.06–33.63 | El beat se corta | Resbala otra vez y **la mano lo atrapa** | sin texto | Congelado, giro corto | Roce, agarre |
| 33.63–42.42 | Beat | Sube con fuerza, TOMORROW se deshace en luz, llega a la cima | I DIDN'T DO IT ALONE | Órbita y grúa | Pasos, golpe de luz |
| 42.42–42.98 | El beat se corta | Abrazo con sus papás | sin texto | Cerca, casi quieta | Tela, respiración |
| 42.98–47.0 | Beat que se va | La escalera forma **2027** | DON'T WAIT FOR TOMORROW. | Alejamiento grande | Viento |

### Por qué el silencio (referencia de 47 s)
- 5.8–17.4: solo queda el tono largo, que se va apagando.
- 17.4–24.0: **no hay canción**. Alargaron unos 6 s la pausa original con sonidos: llanto (18.4–20.7, en el abrazo de los papás) y lluvia que sube de golpe en 21.
- 24.03: entra el beat en el mismo cuadro en que ya va pedaleando en la carrera.
- 33.2–33.8: la canción corta el beat medio segundo y ahí colocaron la meta.

Duración propia: 47 s, definida por la historia y por los cortes de la canción. Sin créditos, usuario ni marca.

## 3. Cómo se hace (gratis, en la nube)
- **Imagen:** Three.js + Chromium, cuadro a cuadro. **Montaje:** ffmpeg.
- **Movimiento:** esqueleto con cinemática inversa, para que pies y manos no resbalen.
- **Efectos de sonido:** creados con código y colocados en el cuadro exacto.
- **Entrega:** el video completo con la canción recortada y todos los efectos mezclados. Copia extra solo con efectos, por si hace falta.
- **Canción:** se usa el archivo de 60 s (102.6 BPM): 0 % de muestras saturadas y el doble de tasa de bits. El de 37 s está acelerado y tiene 8 % de muestras saturadas. El montaje está en `audio/montar_musica.py`.
- **La prueba del cuarto es solo un ejemplo:** no se usa en el video final. Personaje, escenarios, animación y luz se rehacen.

La prueba (`prueba/`) midió 0.45 s por cuadro con 3 procesos a la vez. Todavía no tiene animación del personaje, desenfoque de movimiento ni de profundidad, ni sonido.

Para repetirla: `cd prueba && npm install && node render.js 0 126 1 q`

## 4. Riesgos
- **Canción en la app:** la pista está recortada y con pausa añadida, así que no coincide con el sonido original de TikTok. El sonido original debe ir casi en 0 % para que no se oigan dos canciones desfasadas.
- **Llanto y respiración:** son lo más difícil de crear con código; conviene partir de grabaciones reales libres.
- **Contenido propio:** se replica el estilo y la técnica, no los personajes, marcas ni escenas de esos creadores.

## 5. Control de calidad de la fase 2
1. Bocetos de las 12 escenas. 2. Animación en baja resolución. 3. Comparación lado a lado con la referencia. 4. Revisión cuadro a cuadro: pies, manos, bordes, texto legible y fuera de los botones de la app. 5. Sincronía de efectos y volumen (−14 LUFS). 6. Render final.

Después, el motor queda como plantilla: para otro video basta con dar el tema.

## 6. Versión 2 (72 s)

### Qué se pidió
Escenas y textos más lentos, que se note TOMORROW, una etiqueta de estado al inicio como la de la referencia de 29 s, la venda quitada despacio con "tú eres mi hijo" y mejor animación.

### Línea de tiempo final
| Tiempo | Música | Escena | Texto |
|---|---|---|---|
| 0.0–7.0 | Fuerte | Sube la escalera bajo la tormenta. La sombra lo jala con una cadena y cae | DEPRESSION · TOMORROW · I CAN'T DO THIS ANYMORE. |
| 7.0–12.4 | Tono suspendido | Cuarto y teléfono: pasan los meses | I'LL START TOMORROW. → NEXT MONTH. → NEXT YEAR. |
| 12.4–15.6 | El tono baja | La mamá toca la puerta con la cena; él no abre | MOM · DINNER IS READY, SON. |
| 15.6–18.95 | Se apaga | El papá deja unos tenis nuevos y sale a trabajar | nota: Whenever you're ready. — Dad |
| 18.95–21.35 | **Nada** | Espalda con espalda, la puerta en medio. Ella llora y le escribe | MOM · DEPRESSION |
| 21.35–24.35 | **Nada** | 11:59 PM: le llega el mensaje y el teléfono se apaga | Happy new year, son. I love you. |
| 24.35–28.65 | **Nada** | Reza | GOD… · HELP ME. |
| 28.65–35.75 | **Nada** | La mano de luz le quita la venda despacio, se ven sus ojos, le seca la lágrima y lo levanta | YOU ARE MY SON. → WHY NOT NOW? |
| 35.75–37.6 | Impulso | Cordones, perilla, puerta | — |
| **37.62** | **Beat** | **Ya va corriendo.** Flexiones, pesas, la mesa con sus papás. TOMORROW se encoge | DAY 1 · DAY 30 · DAY 90 · DAY 200 |
| 49.1–54.0 | Beat, luego se corta | Vuelve a la escalera, TOMORROW es gigante y lo tumba; **la mano lo atrapa** | DAY 364 |
| 54.0–62.8 | Beat | Sube con fuerza, amanece y TOMORROW se deshace. Sus papás lo esperan arriba | DAY 365 · MOM · DAD |
| 62.8–66.3 | Beat | Abrazo; la escalera resulta ser **2027** | SON · I DIDN'T DO IT ALONE. |
| 66.3–72.2 | Beat que se va | TOMORROW se rompe y queda la respuesta | DON'T WAIT FOR TOMORROW → START NOW. |

### Reglas para los próximos videos
- **Lectura:** cada frase se ve completa por lo menos 0.6 s + 1 s por cada 12 letras, y nunca menos de 1.5 s. Las etiquetas, 1 s o más. Se mide con `node revisa_textos.js`.
- **Momentos emotivos:** 4 s como mínimo, una sola acción por plano y cámara lenta pero nunca quieta.
- **Etiquetas sobre la cabeza:** nombran lo que el personaje carga (DEPRESSION, blanca), a su enemigo (TOMORROW, azul), a su familia (MOM, DAD, crema) y el avance (DAY N, naranja). La que abre el video vuelve cambiada al final: DEPRESSION pasa a ser SON.
- **El beat vuelve justo en el primer cuadro de la acción.** El hueco sin música se llena con efectos.
- **Poses:** un brazo o una rodilla que atraviesa otra parte del cuerpo rompe el contorno negro. Hay que mirar cada escena lenta en tamaño real antes del render final.
- **Contornos cortados:** si un personaje se apoya en la pared o el piso, su contorno negro queda a medias y salen puntas. Se arregla con `atras()` (empuja la pared en profundidad) y `sentado()` (quita esos contornos y pone una sombra de contacto).
- **Caras con luz cálida:** los ojos tienen que verse negros y nítidos. Umbral de resplandor `bt` de .92 o más y `uGlow` de .4 en la piel; con más resplandor la cara se lava.
- **Lágrimas:** clase `Lagrima` de `motor/lagrimas.js` (crece, resbala, deja rastro, cae y salpica).
- **Peso:** el archivo para TikTok, por debajo de 70 MB.

### Cómo se rehace
    cd motor && npm install                                  # three; además hace falta Playwright con Chromium
    node render.js 0 2166 1 ../cuadros 1 0                   # 1.3 s por cuadro con 4 a la vez (dividir el rango)
    node revisa_textos.js                                    # lectura, textos que se pisan, zona segura
    # sonido: ver audio/SONIDOS.md
    # video: color exacto y sin bandas en los fondos oscuros
    ffmpeg -framerate 30 -i ../cuadros/%04d.jpg -i mezcla.wav \
      -vf "scale=in_color_matrix=bt601:in_range=pc:out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int+full_chroma_inp+bicubic,format=yuv420p" \
      -c:v libx264 -preset slow -crf 19 -x264-params "aq-mode=3:deblock=-1,-1:psy-rd=1.0,0.20" \
      -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 320k -movflags +faststart video.mp4


Las fuentes de `motor/recursos/fuentes/` son libres (SIL Open Font License 1.1; la licencia va dentro de cada archivo).
