# Shorts de 1 minuto en 2D (1080x1920, 30 cuadros por segundo)
- `corto2d.html?t=TEMA` carga motor2d, gente, transiciones, largo_a, hab_a, corto2d, carguito, familia y estadio, y despues `TEMA2d.js` con `tiempos/TEMA.json` (voz, letras y escenas; sale de corto_ritmo.py).
- Temas: telefono, cargo, silla, efimera, sembro, mensaje y quedo (este ultimo solo desde 22.28 s: antes va el clip ORIGINAL pegado).
- Cada `TEMA2d.js` define funciones de escena `(t,d)` que devuelven `{brillo,vin,tono}` y `ESCENAS(j)` con `[funcion, segundo, transicion, color]`.
- Filmar: `node filma_corto.cjs TEMA carpeta desde hasta` (salta los cuadros que ya existen) o `=1.2,3.4` para segundos sueltos. Con 4 procesos tarda de 4 a 7 minutos por short.
- Unir: `ffmpeg -framerate 30 -i carpeta/%04d.jpg -i mezcla.wav ...` (libx264, crf 18, bt709, aac 256k).
- Cuidar: letras en y=1420 (lo importante entre 350 y 1350), marca en y=286; nombres `const` de arriba no se repiten entre archivos (si chocan, el archivo entero no carga); `encima` lleva numeros de brazo (0 o 1); cuerpos sin piernas solo si algo tapa el borde de abajo.
