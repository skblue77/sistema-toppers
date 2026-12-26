"""Efectos y mezcla de EL OSO POLAR (corto de 30 s).  python osopo_efectos.py carpeta_con_musica_y_voz salida"""
from tanda15 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/osopo.js
# 1 tiene la piel negra
q=pal('la piel negra?')-.1;golpe(0,-15,nombre='arranque');viento10(0,q,-24,3,'viento helado');corte(q,.2,3,-20);tono(q,.4,500,180,-15,.3,'se ve la piel');golpe(q+.25,-12)
# 2 el pelo no tiene color
z=pal('No tiene color.')-.12;corte(cor('b'),.2,8,-20);pop(cor('b')+.15,-15,1.,'blanco');mal(cor('b')+.6,-19);cristal13(z,7,-17,84,'transparente');brilla(z+.3,-18)
# 3 en negro
arranque_negro()
# 4 sin voz: la foto, se quita la sonrisa, le preguntan, lo abrazan
corte(S4,.2,20,-20);w=A1-S4;risas(S4+.05,-15);clon(S4+w*.55,-11,1.2,0,'foto');campo(S4,A1,-29,.5)
corte(A1,-.2,22,-21);w=A2-A1;vacio(A1,A2-.05,-26);roce(A1+w*.35,.3,-14,700,4200,.2,5,'se quita la sonrisa');triste(A1+w*.62,1.1,-20)
corte(A2,.2,24,-20);w=A3-A2;pasos(A2,A2+w*.34,.2,-16,.7,.2,'llega un amigo');pop(A2+w*.42,-14,.9,'¿cómo estás de verdad?');acorde(A2+w*.5,w*.5,-20,(57,60,64,69),25,2400)
corte(A3,-.2,28,-20);abrazo(A3+.05);acorde(A3+.1,A4-A3-.1,-17,(60,64,67,72,76),29,2900);amores(A3+.5,4,-20)
corte(A4,.2,34,-19);viento10(A4,CORTE,-26,5);golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
