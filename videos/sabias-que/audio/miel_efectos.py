"""Efectos y mezcla de LA MIEL (corto de 30 s).  python miel_efectos.py carpeta_con_musica_y_voz salida"""
from tanda18 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/miel.js
# 1 casi nunca se echa a perder
z=pal('casi nunca')-.12;golpe(0,-15,nombre='arranque');campo(0,cor('b'),-30,.2);loza(.35,-15,.1,'el frasco',2);corte(z,.2,3,-21);golpe(z+.12,-12,nombre='el sello');alegre(z+.25,-16);brilla(z+.5,-17,.2)
# 2 pasan los años y sigue dulce
q=pal('años y años.')-.3;y=pal('Y sigue dulce.')-.12;corte(cor('b'),-.2,8,-21);madera(cor('b')+.15,-14,0,1.3,'la tapa');loza(cor('b')+.3,-15,0,'',3);sube_num(q,y-.05,16,-18,'los años');viento10(q,y,-23,4,'pasa el tiempo');corte(y,.2,11,-20);jalea(y+.3,-14,.2,'miel espesa',.7);brilla(y+.45,-15,.2);alegre(y+.5,-17)
# 3 en negro
arranque_negro()
# 4 sin voz: la misma mesa toda una vida
w=A1-S4;corte(S4,.2,20,-20);risas(S4+w*.1,-16,'la pareja',-.2);loza(S4+w*.35,-16,0,'',4);amores(S4+w*.5,4,-18,76,'corazón')
w=A2-A1;corte(A1,-.2,22,-21);[tic(A1+w*i/16,-16+i*.2,.9+.02*i,.2*(-1)**i) for i in range(16)];sube(A1,w*.95,-22,300,1700,23,0,'pasan los años');sube_num(A1+.05,A2-.05,14,-19)
w=A3-A2;corte(A2,.2,24,-20);campo(A2,A4,-30,.4);patita(A2+w*.2,-18,0,3,'le da de comer');loza(A2+w*.45,-17,.1,'',5);risas(A2+w*.6,-17,'',.2)
w=A4-A3;corte(A3,-.2,28,-20);acorde(A3+.03,w*.95,-14,(60,64,67,72,76),29,2900);abrazo(A3+w*.1,-15);lat(A3+w*.3,-11);brilla(A3+w*.6,-17,.3)
corte(A4,.2,34,-19);vacio(A4,CORTE,-28);lat(A4+.5,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
