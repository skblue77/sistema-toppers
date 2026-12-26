"""Efectos y mezcla de BRUNO MARS (corto de 30 s).  python bruno_efectos.py carpeta_con_musica_y_voz salida"""
from tanda19 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/bruno.js
# 1 vivio en un parque de aves abandonado
z=pal('vivió en un')-.12;golpe(0,-15,nombre='arranque');publico(0,z,-19,1,'el público');ritmo(.05,z,110,-19,'en el escenario');corte(z,.2,3,-20);viento10(z,cor('b'),-25,2);pio(z+.3,-15,-.4,'pájaros');pio(z+.9,-17,.5,'',1.2);golpe(pal('abandonado?')-.05,-12,nombre='abandonado')
# 2 sin bano; todos en una cama
y=pal('Y dormían todos…')-.12;corte(cor('b'),-.2,8,-22);noche(cor('b'),cor('c')-.02,-24,2,'de noche');pasos(cor('b')+.1,y-.1,.26,-14,-.4,.3,'va a oscuras');corte(y,.2,10,-22);ronca(y+.2,-15,-.3,'duermen');ronca(y+1.0,-17,.3,'',1.2)
# 3 en negro
arranque_negro()
# 4 sin voz: come solo; mira la casa grande; el de la grande come solo; todos juntos
w=A1-S4;corte(S4,.2,20,-20);loza(S4+.15,-17,0,'come poquito',1);tictac(S4+.1,A1,.4,-19);triste(S4+w*.4,.7,-21)
w=A2-A1;corte(A1,-.2,22,-22);noche(A1,A2,-27,3);brilla(A1+w*.3,-17,.3,'la casa grande');aire(A1+w*.6,.4,-19,400,1800,.1,3,'suspira')
w=A3-A2;corte(A2,.2,24,-22);vacio(A2,A3,-23);loza(A2+w*.2,-15,.1,'come solo',2);pop(A2+w*.5,-14,.7,'solo');triste(A2+w*.55,.8,-20)
w=A4-A3;corte(A3,-.2,28,-21);risas(A3+w*.05,-14,'la familia');risas(A3+w*.5,-16,'',.4);loza(A3+w*.2,-16,-.3,'',3);acorde(A3+.05,w*.95,-14,(60,64,67,72,76),29,2800);amores(A3+w*.3,5,-17,76)
corte(A4,.2,34,-20);viento10(A4,CORTE,-26,5);pio(A4+.1,-17,.3);lat(A4+.65,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
