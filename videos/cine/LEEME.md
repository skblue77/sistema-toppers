# cine: nuestro muchacho en 3D (Blender 4.5)

Mismo personaje de los videos (cabeza grande, ojos grandes, suéter azul de dos tonos, bufanda roja), con luz, reflejos, niebla y cámara de cine. Todo con código, para cambiar una escena sin rehacer las demás.

- `muneco.py`: el personaje, la máscara, la capa, el rayo, el mar, el cielo, las rocas, la niebla y la salida.
- `muestras.py`: dos escenas de prueba (`trono_mar`, `rayo`).

En la PC (con tarjeta de video):
`blender -b --python muestras.py -- trono_mar C:\ruta\trono_mar.png 1080 192 gpu`

En la nube (sin tarjeta): `python muestras.py trono_mar salida.png 540 24`, con `pip install "bpy>=4.5,<4.6"` y Python 3.11.

Video de prueba (un tramo de cuadros a 24 por segundo; si se corta, sigue donde iba):
`blender -b --python muestras.py -- trono_mar C:\ruta\cuadros 1080 96 gpu 0-95`
`ffmpeg -framerate 24 -i C:\ruta\cuadros\%04d.png -c:v libx264 -crf 14 -preset slow -pix_fmt yuv420p -movflags +faststart C:\ruta\prueba.mp4`

Publicaciones (foto con texto, 4:5): `posts.py` hace la escena y `texto_posts.py` le pone la frase. Letra Montserrat (variable `FUENTE`). En la nube tarda 1 a 2 minutos por imagen: `python posts.py luna luna.png 1080 48`. Imágenes sin texto en /mnt/project-files/posts-proyeccion/sin-texto/.
