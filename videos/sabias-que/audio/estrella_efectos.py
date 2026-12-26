"""Efectos y mezcla de LA ESTRELLA (corto de 30 s).  python estrella_efectos.py carpeta_con_musica_y_voz salida"""
from tanda11 import *
A1,A2,A3,A4=PARTES(.24,.45,.64,.85)     # las mismas partes que motor/estrella.js
# 1 es mentira que ya esten muertas
q=pal('es mentira…');z=pal('muertas?');golpe(0,-15,nombre='arranque');noche(0,cor('b'),-34,1,'noche');brilla(.35,-19,.2,'estrellas');brilla(.9,-21,-.3,'',84);mal(q-.02,-15,'es mentira');clon(q+.02,-14);tono(z-.1,.9,392,208,-20,.25,'¿muertas?')
# 2 siguen ahi, brillando
s=pal('siguen ahí,');corte(cor('b'),.2,8,-20);[pop(cor('b')+.15+.12*i,-19,1.+.08*i) for i in range(6)];acorde(s-.05,1.9,-18,(60,64,67,72,76),11,3200,'siguen ahí');brilla(s+.1,-18);brilla(s+.6,-19,.4,'',91)
# 3 en negro
arranque_negro()
# 4 sin voz: la mira, llegan las nubes y cree que se apago, el viento las quita, y la luz le llega al pecho
corte(S4,.2,20,-21);noche(S4,A2,-34,2);camp(S4+.4,76,-18,.3,.9);camp(S4+.8,83,-19,.3,.9,'la estrella');roce(S4+1.1,.3,-20,700,3500,-.2,21)
corte(A1,-.2,24,-21);viento10(A1,A2,-23,1,'nubes',180,900);tono(A1+.2,(A2-A1)*.6,392,175,-20,.25,'se tapa');triste(A1+(A2-A1)*.66,.7,-20);gotas(A1+(A2-A1)*.7,2,-19,-.2)
corte(A2,.2,26,-20);viento10(A2,A3,-19,2,'se van las nubes',300,2200);sube(A2+.1,(A3-A2)*.7,-19,280,2200,27);brilla(A2+(A3-A2)*.7,-17,.2,'ahí seguía')
corte(A3,-.2,30,-20);aire(A3+.05,.5,-16,600,3000,0,31,'la luz baja');acorde(A3+.35,A4-A3-.3,-17,(60,64,67,72,76),32,3400);lat(A3+.5,-12);lat(A3+1.1,-11);brilla(A3+.7,-18,-.2)
corte(A4,.2,34,-19);lat(A4+.3,-11);lat(A4+.9,-10);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
