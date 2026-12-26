"""Efectos y mezcla de LA PALETA DE HIELO (corto de 30 s).  python paleta_efectos.py carpeta_con_musica_y_voz salida"""
from tanda18 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/paleta.js
# 1 la invento un niño de once años
z=pal('la inventó')-.12;golpe(0,-15,nombre='arranque');brilla(.25,-17,-.2,'paleta');[bolita(.5+.3*i,-17,.9+.1*i,.3*(-1)**i) for i in range(4)];corte(z,.2,3,-20);risas(z+.15,-15,'el niño',-.2);alegre(pal('un niño de once')-.05,-16)
# 2 la olvido afuera y amanecio congelada
q=pal('se le olvidó.')-.3;y=pal('Amaneció congelada.')-.12;corte(cor('b'),-.2,8,-21);viento10(cor('b'),y,-24,3,'noche helada');loza(cor('b')+.4,-13,-.3,'deja el vaso',2);pasos(q,min(q+.9,y),.2,-15,0,.6,'se va a dormir');ronca(min(q+.8,y-.7),-19,.5,'',1.2);corte(y,.2,11,-20);congela(y+.08,-13,-.2,'congelada');brilla(y+.7,-15,.1,'¡una paleta!')
# 3 en negro
arranque_negro()
# 4 sin voz: se le va el bus, llueve, y bajo el mismo techo hay alguien
w=A1-S4;corte(S4,.2,20,-20);bus18(S4+.03,A1,-15);pasos(S4,A1-.1,.17,-13,-.5,-.1,'corre');mal(S4+w*.8,-16)
w=A2-A1;corte(A1,-.2,22,-21);trueno13(A1+.05,-15);lluvia11(A1,A3,-19,2);triste(A1+w*.15,.8,-20);pasos(A1+w*.38,A1+w*.75,.16,-14,.8,.2)
w=A3-A2;corte(A2,.2,24,-22);patita(A2+w*.12,-16,0,3,'le ofrece una');mord(A2+w*.5,-14,.2,1.2,'crunch');risas(A2+w*.45,-15,'se ríen',.1);amores(A2+w*.6,4,-18,78,'corazón')
w=A4-A3;corte(A3,-.2,28,-20);campo(A3,A4,-26,.6);brilla(A3+w*.05,-14,0,'arcoíris');acorde(A3+.05,w*.95,-14,(60,64,67,72,76),29,3000);pio(A3+w*.3,-19,.4);lat(A3+w*.5,-12)
corte(A4,.2,34,-19);vacio(A4,CORTE,-28);lat(A4+.5,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
