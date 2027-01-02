# Shorts de 1 minuto en 2D (1080x1920, 30 cuadros por segundo)
- `corto2d.html?t=TEMA` carga motor2d, gente, transiciones, largo_a, hab_a, corto2d, carguito, familia y estadio, y despues `TEMA2d.js` con `tiempos/TEMA.json` (voz, letras y escenas; sale de corto_ritmo.py).
- Temas: telefono, cargo, silla, efimera, sembro, mensaje y quedo (este ultimo solo desde 22.28 s: antes va el clip ORIGINAL pegado).
- Cada `TEMA2d.js` define funciones de escena `(t,d)` que devuelven `{brillo,vin,tono}` y `ESCENAS(j)` con `[funcion, segundo, transicion, color]`.
- Filmar: `node filma_corto.cjs TEMA carpeta desde hasta` (salta los cuadros que ya existen) o `=1.2,3.4` para segundos sueltos. Con 4 procesos tarda de 4 a 7 minutos por short (unos 10 los de más de un minuto).
- Unir: `ffmpeg -framerate 30 -i carpeta/%04d.jpg -i mezcla.wav ...` (libx264, crf 18, bt709, aac 256k).
- Cuidar: letras en y=1420 (lo importante entre 350 y 1350), marca arriba a la izquierda (y=286) y al centro (y=1152): `marca(K)` ya pone las dos; nombres `const` de arriba no se repiten entre archivos (si chocan, el archivo entero no carga); `encima` lleva numeros de brazo (0 o 1); cuerpos sin piernas solo si algo tapa el borde de abajo.

## Ayudantes (carpeta herramientas/)
- `v2d.sh tema cols "t1,t2" salida.jpg [ancho]`: hoja con los segundos que se pidan, para revisar una escena sin filmarla.
- `filma2d.sh tema`: filma todo en /tmp/f2_TEMA (4 procesos, unos 5 minutos). Salta los cuadros que ya existen: para corregir una escena, borrar solo sus cuadros y volver a llamarlo.
- `hoja.sh tema desde hasta salida.jpg`: hoja de movimiento con los cuadros ya filmados.
- `hojas.sh tema total`: las mismas hojas del video entero, en /tmp/h_TEMA_1.jpg y _2.jpg (usa hoja.sh en /tmp).
- `arma2d.sh tema carpeta salida.mp4`: une cuadros y sonido y revisa negros, congelados y volumen (las rutas del sonido están arriba del archivo).
- `oye_mp4.py video.mp4`: pasa el sonido final a texto para comparar con el guion.
- `entrega.sh video.mp4`: copia a la carpeta de entrega y comprueba que quedó igual.
- `cola.sh`: filma en orden los temas escritos en /tmp/cola.txt (uno por línea; `fin` la termina). Unir un tema SOLO cuando `/tmp/f2_TEMA.out` ya muestra la cuenta final de cuadros; si se une antes, el video sale con huecos. Nunca dos `arma2d.sh` del mismo archivo a la vez: queda dañado. Comprobar siempre con `ffmpeg -v error -i video.mp4 -f null -` (no debe decir nada).
- `junta.py` y `voznueva.sh`: para alargar un short (ver abajo).

## Alargar un short que ya existe (1 ene: pipo los quiere de más de un minuto)
Con historia nueva, nunca estirando lo que ya hay. La versión larga termina en `_1MIN` y la corta se guarda.
1. Grabar solo las frases nuevas con la misma voz. `junta.py vieja nueva destino "0,1,n0,n1,2" "pausas"` mezcla pedazos viejos y nuevos en orden.
2. Escribir `frases.txt` con bloques `@escena` nuevos y correr `voznueva.sh carpeta tema voz_vieja`: une la voz y deja los tiempos en `tiempos/TEMA.json`.
3. Dibujar una función por escena nueva y poner `ESCENAS` por NOMBRE (`Object.fromEntries(j.nom.map(...))`), no por número.
4. Sonidos: en `../TEMA_suena.py`, lo nuevo va dentro de `if 'escena' in E`, así la versión corta sigue saliendo igual. La música entra cuando ya se le habla a la persona. Correr con `ESC50=carpeta_de_ESC-50/audio/`. Volumen final: cerca de -14 LUFS.
5. Revisar con `v2d.sh`, filmar con la cola, hoja de movimiento, unir, oír y entregar.

## La cancion de siempre (regla de pipo, 1 ene)
Todos los shorts llevan su cancion, menos los de un personaje que pida otra y los largos de YouTube. `/mnt/project-files/material-serie/cancion_completa.mp4` (60 s).
1. Mezcla sin musica, con los brillos afinados con ella: `CANCION=1 ESC50=... python3 ../TEMA_suena.py voz.wav tiempos.json base.wav sin`.
2. `python3 ../pon_cancion.py base.wav voz.wav cancion.wav K salida.wav`: suena al 10 % desde el inicio y su segundo 37 cae en el segundo K del video. Escoger K entre 37 y 40, donde se habla de esa persona, para que entre completa.
3. Cambiar solo el audio del mp4 (`-c:v copy`) y comparar con oye_mp4.py: si se pierden palabras, `APARTA=5.5`.
4. Sacar tambien una version de 59 s o menos para YouTube.

## Trucos que costaron tiempo
- `CEJ=-1;` al inicio de cada TEMA2d.js: cejas negativas son tristes y positivas enojadas. Sin esa línea las caras tristes parecen enojadas.
- Para desvanecer a un personaje, pasar `a` en la luz (`quien(...,{...LUZ,a:1-o})`); `c.globalAlpha` no le hace nada.
- Dentro de `ESCENAS(j)` usar `j`, porque `J` todavía no existe.
- Un personaje cortado en la cintura necesita algo delante (baranda, mesa, loma).
- En los sonidos, `aire(t,d,...,pico)`: `t` es el segundo del golpe más fuerte, no el inicio.

Revisar siempre: que ninguna mano o brazo salga suelto sin ser de nadie, que nada tape una cara y que el subtítulo no tape lo importante.

## Videos de enero 2027 (13)
- Uno por archivo: `<tema>2d.js`, `../<tema>_suena.py` y `guiones_enero/<tema>/` (guion.json con la voz de cada línea, frases.txt con las letras por escena, une.json con las tomas elegidas, los silencios y las escenas mudas).
- Piezas compartidas: `enero.js` (teléfono grande `celu`, mano `pulgarE`, mesa, casa de noche, persona invisible `quienV`).
- Orden de trabajo: voces en `p2/NN_toma.wav` → `herramientas/pone.py carpeta tema` (une y saca tiempos) → `herramientas/mezcla.sh carpeta tema K` (K = escena donde cae el segundo 37 de la canción) → `herramientas/filma2d.sh tema` → `herramientas/arma2d.sh tema vN SALIDA` → `revisa.py`.
- Antes de tener voz: `herramientas/prueba_t.py carpeta tema` pone tiempos de mentira; `herramientas/v2d.sh tema 8 "$(python3 herramientas/tt.py tema | tail -1)" hoja.jpg 250` saca dos cuadros por escena; `herramientas/prueba_sonido.sh tema` prueba los sonidos.
- `node herramientas/dup.js tema2d.js` avisa si un nombre ya existe en los archivos compartidos.
- En los `_suena.py` no usar la variable `M` (es la mezcladora).

### Enero, de la voz al archivo (2 ene)
En la carpeta de trabajo (`obra/ene`): `elige.py carpeta…` compara las dos tomas de cada frase; `pone.py tema tema`; `mezcla.sh tema tema ESCENA` (la escena donde cae el segundo 37 de la cancion; que empiece antes del 37 para que suene desde el 0; empareja todo a -14.6 LUFS). En los de rayo: `FUERTE=rayo,fin CALLA=ojos,ojos+.5`.
Se mira la hoja con los tiempos reales, se crea `tema/APROBADO` y `cola_ene.sh tema:SALIDA …` filma y arma uno tras otro (8 min cada uno) y borra los cuadros. Luego `revisa_uno.sh tema SALIDA`. Además, `entradas.py tema archivo.mp4` hace una hoja con dos fotos justo después de cada cambio de escena: ahí es donde aparecen los brazos sueltos o a medio entrar (así se encontraron los de la muñeca y el mono).
En la hoja buscar SIEMPRE: brazos que terminan a media pantalla o entran por donde no hay nadie, antebrazos sin mano, letras palidas en cajas blancas (el brillo las lava: caja oscura) y cajas fuera de la zona de arriba.
