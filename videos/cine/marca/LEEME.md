# Marca @loqueteibaacontar en videos ya hechos (regla de pipo, 1 ene)
Una arriba a la izquierda y otra al centro (60 % de la altura, encima de las letras y debajo de las caras), blanca y transparente.
Los videos nuevos en 2D ya la traen desde `dos_d/motor2d.js` y los de «Sabias que» desde `sabias-que/motor/marca.js`. Los 3D y los viejos: con esto.
1. Letra: pasar `dos_d/fuentes/montserrat-latin-800-normal.woff2` a `m800.ttf` con fontTools.
2. `alinea.py video.mp4`: si el primer numero pasa de .8, ya trae la marca chica y el segundo es su tamano (29 o 31): usar ese mismo para que no salga doble. Si no, 36.
3. `haz_marca.py marca36.png .40 .8 36 .6 70` (igual para 29 y 31).
4. `pon.sh 0 entrada.mp4 CODIGO tamano veryfast 13 [nombre_del_entero]`: conserva el audio y el ritmo de cuadros, comprueba todo y deja piezas de 24 MB. Nuevos: `faster 14`.
5. Videos horizontales (1920x1080): `haz_marca.py marcah31.png .40 .8 31 .6 70 1920 1080 52 70` y en `pon.sh` el tamano es `h31`. Comprobado: 31 calza exacto con la marca chica que ya trae el largo.
6. Muchos videos: `orden.txt` (una linea por video: entrada CODIGO tamano preset crf [nombre]) y dos `obrero.sh N` a la vez; cada uno toma el siguiente libre y lo anota en `tomados.txt`.
7. Si sale "No space left on device" al cortar, es la carpeta compartida llena (se lleno el 1 ene a las 9:16 p. m.), no el disco: quitar copias repetidas propias, sacar de `tomados.txt` los que fallaron y correr otra vez `obrero.sh`. El largo pesa mas de 10 piezas y `pon.sh` solo numera hasta 9: se deja entero.
8. La carpeta compartida le agrega 5,875 bytes (caja `uuid`) a la primera pieza; unidas, imagen y sonido quedan identicos (comprobado).
