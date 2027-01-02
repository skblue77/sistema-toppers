# «Ella le enseñó a nadar» (historia de Denji y Reze contada con Nilo y Vera)
- `nado.js`: las 18 escenas propias y la linea de tiempo (`LIN`, `SUBN`), sobre el audio completo de pipo (denji.mp3), 64.2 s a 30 por segundo. Se abre con `nado.html`.
- `node filma_nado.cjs carpeta 0 1926`: cuadros en jpg (dividir en 4 partes a la vez; unos 6 minutos).
- `nado_suena.py vozn.wav guia.wav salida.wav [sin]`: voz, 28 sonidos y musica guia (el tramo sin voces del TikTok que mando pipo). La guia solo sirve para sincronizar; a TikTok se sube la version «sin» y pipo pone el audio original.
- El golpe de la musica cae en el segundo 51.4, con la zambullida.
- `nado_musica.py sin.wav voz.wav musica_sin_voces.wav guia.wav salida.wav [ritmo]`: version que se publica (1 ene, pedido de pipo): la musica del video de referencia suena desde el segundo 0, suave bajo la voz, y su golpe cae en la zambullida. La musica sin voces sale de la guia con demucs (htdemucs, --two-stems vocals). Se uso BAJO=5 y APARTA=3. Para la version de YouTube (59.3 s) el ritmo es 1.08263: acelera la voz y los sonidos, no la musica.
- La cancion es «in the pool», de kensuke ushio. El nombre sale de los datos de la pagina del video en TikTok (music.tt2dsp trae el id de Apple Music).
