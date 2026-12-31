# Lo que falta del video de Doom (segundo 13.7 a 63.2), con escenas propias
- `mascara3d.py`: las 18 escenas (sin rayo: pipo no lo autorizo, 30 dic, 8:54 p. m.; no volver a ponerlo sin preguntarle). En la PC: `blender -b --python mascara3d.py -- C:\Users\pedro\cine-loqueteiba\cuadros-resto 1080 96 gpu 0-1187` (sigue donde iba si se corta; `PASO=2` hace uno de cada dos). El cuadro 0 es el segundo 13.7083, a 24 por segundo; son 1188.
- `mascara_voz.py doom.wav voz67.wav`: la voz completa; solo acomoda pausas. Luego se nivela con dynaudnorm y acompressor.
- `mascara_suena.py voz67n.wav inicio.wav musica.wav salida.wav [sin]` con GAN=1.42: sonidos y cancion. Los wav ya hechos estan en material-serie/doom3d/resto/.
- `mascara_letras.cjs carpeta 0 1516`: letras y marca en PNG transparentes.
- Los primeros 13.7 segundos salen tal cual de material-serie/doom3d/mudo/DOOM_INICIO_mudo.mp4 (329 cuadros, sin letras).
- `mascara_arma.sh inicio_mudo.mp4 resto_mudo.mp4 letras con63.wav salida.mp4`: union final (329 + 1188 cuadros). Audios vigentes: con63.wav y sin63.wav en material-serie/doom3d/resto/.
- Otra cancion (31 dic, audio de pipo): variables RA (segundo del video), ANC (segundo de la cancion que cae ahi) y CUR (curva de volumen) en `mascara_suena.py`. Usado: RA=57.1 ANC=22.65 GAN=1.42, entra en 41.4; voz63n.wav. Luego solo se cambia el sonido del mp4 con `-c:v copy`.
- Vigente (31 dic, 1:35 p. m.): la musica suena en TODO el video. `audio_nuevo_extendido.wav` = la cancion con su entrada (4 compases, 6.99 s) repetida y el volumen emparejado. RA=0 ANC=0 DUCK=5 FXG=1.5 GAN=1.42 CUR='[(0,-7),(.5,-5.5),(1.6,-3.5),(60.7,-3.5),(61.1,-.5),(62.3,-1),(63.12,-60)]'. La musica queda unos 6 dB debajo de la voz.
