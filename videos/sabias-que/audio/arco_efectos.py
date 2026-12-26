"""Efectos y mezcla de EL ARCOÍRIS (corto de 30 s).  python arco_efectos.py carpeta_con_musica_y_voz salida"""
from tanda21 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/arco.js
# 1 es un circulo completo
z=pal('es un círculo')-.14;golpe(0,-15,nombre='arranque');campo(0,z,-28,.2);piano([.15+.11*i for i in range(6)],[60,64,67,72,76,79],-17,'los colores');corte(z,.2,3,-20);cristal13(z+.05,7,-14,84,'¡completo!');acorde(z+.05,cor('b')-z-.1,-15,(60,64,67,72,79),40,3100);brilla(z+.6,-15,.3)
# 2 desde abajo solo ves un pedazo; el suelo tapa el resto
y=pal('El resto…')-.14;corte(cor('b'),-.2,8,-21);campo(cor('b'),y,-26,.6);pio(cor('b')+.4,-18,-.3,'pájaro');corte(y,.2,10,-22);roce(y+.1,.5,-15,200,1800,0,2,'bajo la tierra');golpe(pal('te lo tapa')-.05,-11,nombre='el suelo');acorde(y+.3,cor('c')-y-.4,-18,(57,60,64,69),41,2200)
# 3 en negro
arranque_negro()
# 4 sin voz: la loma enfrente; sube; mas alto; del otro lado
w=A1-S4;corte(S4,.2,20,-20);viento10(S4,A1,-22,2);triste(S4+w*.4,.8,-19)
w=A2-A1;corte(A1,-.2,22,-22);pasos(A1+.05,A2-.05,.3,-13,-.3,.2,'sube',3);viento10(A1,A2,-23,3);[pico_(A1+w*(.3+.3*i),-19,.8) for i in range(2)]
w=A3-A2;corte(A2,.2,24,-21);golpe(A2+w*.35,-9,nombre='¡arriba!');acorde(A2+w*.35,w*.6,-15,(57,60,64,69,72),43,2700);brilla(A2+w*.4,-14,.2);viento10(A2,A3,-24,5)
w=A4-A3;corte(A3,-.2,28,-20);aplausos(A3+.1,A4,-18,'lo esperaban',2);acorde(A3+.05,w*.95,-13,(60,64,67,72,76),29,3000);piano([A3+.1+.1*i for i in range(6)],[72,76,79,84,88,91],-17,'')
corte(A4,.2,34,-20);campo(A4,CORTE,-26,.3);lat(A4+.65,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
