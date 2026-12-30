# «La máscara» en 3D
- `muneco.py`: el muchacho, la máscara, la capa, cámara, luz, mar. `personajes.py`: Thor, Loki, Ant-Man, el Capitán, ella y los objetos (caricaturas hechas con el mismo cuerpo).
- `doom.py`: las 16 escenas quietas (mapa). `python doom.py 1,5 carpeta 360 16`
- `doom_anim.py` + `doom_tiempos.py`: el inicio en movimiento (13.7 s, 24 cuadros por segundo; cuadros 0 a 328). Si se corta, sigue donde iba:
  `blender -b --python doom_anim.py -- C:\ruta\cuadros 1080 96 gpu 0-328`
  Se puede repartir (0-164 y 165-328). Los `.tmp.png` son cuadros a medio guardar.
