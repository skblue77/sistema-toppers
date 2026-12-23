# Sonido de MADE BY CLAUDE

    node ../motor/tiempos.mjs > tiempos.json
    export ESC50=ESC-50/audio/  SONIC=/usr/share/sonic-pi/samples/  SF2=/usr/share/sounds/sf2/FluidR3_GM.sf2
    python cancion.py cancion_33s.wav cancion.wav onda.json        # alarga la canción 32 pulsos
    python efectos.py cancion.wav salida                           # mezcla.wav, solo_efectos.wav y hoja_de_efectos.txt

La caja de sonidos (`sonidos.py`) y el banco de grabaciones son los de `../../who-reaches-the-top/audio`; ahí están sus fuentes.

- La canción no se toca: su propia subida de volumen es la que hace fuerte el golpe del segundo 18. La música siempre va por encima de los efectos: casi todo el tiempo de 5 a 15 dB, y de 2 a 4 dB al enviar el mensaje y al exportar (medido en lo que reproduce un celular).
- Lo que tiene nota usa Do re mi sol la, 17 centésimos arriba: sirve en las dos partes de la canción (Do mayor y Fa mayor).
- Las burbujas de "pensar" y "exportar" son marimba: con tonos puros sonaban a teléfono ocupado.
- Volumen final: −14 LUFS, pico −1.5 dB.

## Grabaciones de ESC-50 (todas CC0)
| Archivo | Para qué |
|---|---|
| 3-155570-A-32, 3-155568-A-32 | teclado |
| 3-155556-A-31 | clic del mouse |
| 3-164594-A-15, 3-164593-A-15, 3-156907-A-15 | globo de agua y gota de leche |
| 4-181563-A-12 | fuego del fósforo |
| 4-187769-B-14, 4-223127-A-14 | pájaros del bosque |
| 5-208810-A-11, 5-208810-B-11 | mar bajo el puente |
| 4-195707-A-13 | grillos |

Lo demás es síntesis, FluidR3 GM (MIT) y muestras de Sonic Pi (CC0). La canción no está incluida en el repositorio.
