# WHY NOT NOW? (2027): análisis y propuesta

Short vertical 1080×1920, 30 fps, unos 45 s. Texto en inglés, sin voz: solo música y efectos.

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

| Tiempo | Escena | Texto | Cámara | Sonido |
|---|---|---|---|---|
| 0.0–5.8 | Escalera infinita bajo tormenta. Sube arrastrando a TOMORROW. Resbala y cae | I CAN'T DO THIS ANYMORE | Perfil, empuje rápido, giro al caer | Viento, lluvia, trueno, pasos, tela |
| 5.8–10.9 | Cuarto oscuro con el teléfono. Pasan los meses por la ventana y él no se mueve. Pesas con polvo | I'LL START TOMORROW (×3) | **Órbita 2D→3D** hasta ver la puerta | Zumbido, toques de pantalla, hojas |
| 10.9–14.5 | La mamá deja un plato; él no abre. Ella se sienta afuera y reza | YOUR FOOD IS READY, SON. / I'M NOT HUNGRY. | Atraviesa la pared de un cuarto al otro | Plato, pasos, puerta |
| 14.5–17.6 | 4:50 AM. El papá, con botas gastadas, deja unos tenis nuevos en la puerta | WHENEVER YOU'RE READY. | Baja de la cara a las botas | Llaves, botas, caja |
| 17.6–21.4 | 31 dic, 11:59 PM. Se apaga el teléfono y ve su reflejo | GOD... HELP ME. | Acercamiento lento | Casi silencio, latido |
| 21.4–24.1 | La puerta se abre. La mano de luz le quita la venda. **Aparecen sus ojos** | WHY NOT NOW? | Frontal, primer plano | Aire, coro suave |
| **24.1**–30.2 | Golpe: amarra los tenis y corre al amanecer. TOMORROW lo persigue | DAY 1 | **Órbita completa**, como la referencia | Pisadas, respiración, viento |
| 30.2–35.0 | Flexiones, pesas, cuarto limpio, come con su mamá | DAY 30 · DAY 90 · DAY 200 | Un solo giro que cambia de escena | Pesas, cubiertos |
| 35.0–41.7 | La misma escalera. Resbala otra vez, **la mano lo sostiene**. TOMORROW se deshace en luz. Arriba esperan sus papás: abrazo | I DIDN'T DO IT ALONE | Grúa y órbita alrededor del abrazo | Trueno que se apaga, golpe, tela |
| 41.7–45.0 | La cámara se aleja: la escalera forma **2027** | DON'T WAIT FOR TOMORROW. | Alejamiento grande | Viento, última nota |

Los cortes van al pulso de la música. Los tiempos se pueden mover unas décimas al animar.

## 3. Cómo se hace (gratis, en la nube)
- **Imagen:** Three.js + Chromium, cuadro a cuadro. **Montaje:** ffmpeg.
- **Movimiento:** esqueleto con cinemática inversa, para que pies y manos no resbalen.
- **Efectos de sonido:** creados con código y colocados en el cuadro exacto.
- **Entregas:** (A) con la música de la referencia y (B) solo efectos, para añadir la canción oficial en TikTok o Instagram.

La prueba (`prueba/`) midió 0.45 s por cuadro con 3 procesos a la vez. Todavía no tiene animación del personaje, desenfoque de movimiento ni de profundidad, ni sonido.

Para repetirla: `cd prueba && npm install && node render.js 0 126 1 q`

## 4. Riesgos
- **Música:** las referencias traen la canción mezclada con sus propios efectos. Demucs ya corrió sobre el video de 47 s (16 s de proceso) y la divide en 4 pistas; falta comprobar de oído qué tan limpia queda. Entre 14 y 24 s casi no hay música en esa referencia, así que ese tramo hay que completarlo. Lo ideal es un archivo limpio de la canción. Usarla en la versión A puede causar silencio o reclamo por derechos.
- **Contenido propio:** se replica el estilo y la técnica, no los personajes, marcas ni escenas de esos creadores.

## 5. Control de calidad de la fase 2
1. Bocetos de las 10 escenas. 2. Animación en baja resolución. 3. Comparación lado a lado con la referencia. 4. Revisión cuadro a cuadro: pies, manos, bordes, texto legible y fuera de los botones de la app. 5. Sincronía de efectos y volumen (−14 LUFS). 6. Render final.

Después, el motor queda como plantilla: para otro video basta con dar el tema.
