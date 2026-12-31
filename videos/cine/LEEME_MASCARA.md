# Lo que falta del video de Doom (segundo 13.7 a 67), con escenas propias
- `mascara3d.py`: las 19 escenas. En la PC: `blender -b --python mascara3d.py -- C:\Users\pedro\cine-loqueteiba\cuadros-resto 1080 96 gpu 0-1278` (sigue donde iba si se corta; `PASO=2` hace uno de cada dos). El cuadro 0 es el segundo 13.7083, a 24 por segundo; son 1279.
- `mascara_voz.py doom.wav voz67.wav`: la voz completa; solo acomoda pausas y abre 6 segundos para el rayo. Luego se nivela con dynaudnorm y acompressor.
- `mascara_suena.py voz67n.wav inicio.wav musica.wav salida.wav [sin]` con GAN=1.42: sonidos y cancion. Los wav ya hechos estan en material-serie/doom3d/resto/.
- `mascara_letras.cjs carpeta 0 1607`: letras y marca en PNG transparentes.
- Los primeros 13.7 segundos salen tal cual de material-serie/doom3d/mudo/DOOM_INICIO_mudo.mp4 (329 cuadros, sin letras).
