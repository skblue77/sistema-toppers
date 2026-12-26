"""Efectos y mezcla de LAS COPAS (corto de 30 s).  python copas_efectos.py carpeta_con_musica_y_voz salida"""
from tanda13 import *
A1,A2,A3,A4=PARTES(.22,.44,.62,.87)     # las mismas partes que motor/copas.js
# 1 crecen juntos sin tocarse
q=pal('que crecen juntos…')-.12;z=pal('pero sin tocarse?')-.12;golpe(0,-15,nombre='arranque');campo(0,z,-31,1);sube(q-.1,.75,-15,200,1500,3,0,'crecen');corte(z,.2,4,-19);viento10(z,cor('b'),-28,2,'hojas',900,5200);cristal13(z+.2,4,-20,79,'sin tocarse')
# 2 un espacio; el viento
b=pal('Quizás…')-.12;e=pal('un espacio.');l=pal('lastimarse.');corte(cor('b'),.2,8,-20);brilla(e,-17,0,'el espacio');acorde(cor('b')+.2,b-cor('b')-.3,-23,(60,64,67),9,2400);corte(b,-.2,9,-20);viento10(b+.05,cor('c')-.1,-22,5,'viento');[roce(b+.4+.9*i,.35,-19,700,4600,.3*(-1)**i,12+i,'ramas' if i==0 else '') for i in range(int((cor('c')-b-.6)/.9)+1)];toque(l,-17,0,.7,'')
# 3 en negro
arranque_negro()
# 4 sin voz: la aprieta, los arboles le ensenan, cada uno con su espacio
corte(S4,.2,20,-20);w=A1-S4;campo(S4,A1,-34,2);roce(S4+w*.15,.4,-16,300,1800,0,30,'la aprieta');mal(S4+w*.55,-15,'no puede respirar');lat(S4+w*.62,-12);lat(S4+w*.8,-12)
corte(A1,-.2,22,-21);w=A2-A1;viento10(A1,A2,-29,7,'bosque',900,5200);acorde(A1+w*.3,w*.68,-19,(57,64,69,73),24,2600);brilla(A1+w*.36,-17,0,'el espacio')
corte(A2,.2,24,-20);w=A3-A2;pasos(A2+w*.15,A2+w*.7,.24,-17,0,.3,'un paso atrás');respi(A2+w*.5,-16,.3,.9,'respira');lat(A2+w*.68,-12)
corte(A3,-.2,28,-20);w=A4-A3;campo(A3,A4,-32,3);[rasga(A3+.05+.55*i,((48,55,60,64,67),(53,60,65,69,72),(55,62,67,71,74),(48,55,60,64,72))[i%4],-18,-.3,'guitarra' if i==0 else '') for i in range(int((w-.1)/.55))];[A(tomar('q_lapiz',.1*i,.3+.1*i,1.1),A3+.3+.6*i,-20,.4,small=-15,name='pinta' if i==0 else '') for i in range(int((w-.4)/.6))];amores(A3+w*.3,5,-20)
corte(A4,.2,34,-19);viento10(A4,CORTE-.05,-29,6,'',900,5200);golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
