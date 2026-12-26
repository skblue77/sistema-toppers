"""Efectos y mezcla de SATURNO (corto de 30 s).  python satur_efectos.py carpeta_con_musica_y_voz salida"""
from tanda19 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/satur.js
# 1 esta perdiendo sus anillos
z=pal('está perdiendo')-.12;golpe(0,-15,nombre='arranque');vacio(0,cor('b'),-20,nombre='el espacio');brilla(.3,-14,.3,'los anillos');brilla(.8,-17,-.3);corte(z,.2,3,-20);[cristal13(z+.15+.3*i,4,-15-i,80-3*i,'se le caen' if i==0 else '') for i in range(3)];triste(z+.9,.8,-20)
# 2 le caen encima, como lluvia
y=pal('Un día')-.12;corte(cor('b'),-.2,8,-21);w=y-cor('b');[toque(cor('b')+.12+w*.85*i/12,-15-(i%3),.5*(-1)**i,1.1+.1*(i%5),'lluvia de hielo' if i==0 else '',i) for i in range(12)];roce(cor('b')+.1,max(.4,w-.2),-22,2500,9000,0,5);corte(y,.2,10,-20);vacio(y,cor('c')-.02,-22);golpe(pal('sin ellos.')-.05,-12);pop(pal('sin ellos.')+.05,-13,.6,'cero')
# 3 en negro
arranque_negro()
# 4 sin voz: carro y amigos; se los llevan; llega uno en bici; se rien
w=A1-S4;corte(S4,.2,20,-20);baile(S4,A1,124,-17,'fiesta');brilla(S4+w*.3,-15,.3);publico(S4,A1,-22,4)
w=A2-A1;corte(A1,-.2,22,-21);motor14(A1+w*.1,A2,-17,.4,'se llevan el carro',3,34);pasos(A1+w*.25,A2,.26,-17,.2,.8,'se van');triste(A1+w*.5,.8,-19)
w=A3-A2;corte(A2,.2,24,-21);noche(A2,A3,-29,3);pedalea(A2+.05,A2+w*.5,-16,.4);timbre(A2+w*.5,-12,.2);pop(A2+w*.62,-13,1.1,'¡súbete!')
w=A4-A3;corte(A3,-.2,28,-21);campo(A3,A4,-26,.6);pedalea(A3,A4,-19,0,'');risas(A3+w*.1,-14,'se ríen');acorde(A3+.05,w*.95,-15,(60,64,67,72,76),29,2800);timbre(A3+w*.6,-16,.3,'')
corte(A4,.2,34,-20);vacio(A4,CORTE,-22);brilla(A4+.2,-16,.2);lat(A4+.65,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
