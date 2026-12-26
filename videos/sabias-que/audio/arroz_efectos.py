"""Efectos y mezcla de LA MURALLA CHINA (corto de 30 s).  python arroz_efectos.py carpeta_con_musica_y_voz salida"""
from tanda18 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/arroz.js
# 1 pegadas con arroz
z=pal('pegadas con arroz?')-.15;golpe(0,-15,nombre='arranque');campo(0,z,-28,.1);viento10(0,z,-27,1,'en lo alto');corte(z,.2,3,-20);[golpe(z+.06+.1*i,-15+i*.5,nombre='las piedras' if i==0 else '') for i in range(5)];jalea(z+.35,-14,0,'la mezcla',.7);loza(z+.5,-13,0,'el cuenco',2);alegre(z+.6,-17)
# 2 del que se come; siglos despues siguen de pie
q=pal('siglos después…')-.35;y=pal('siguen de pie.')-.12;corte(cor('b'),-.2,8,-21);palillos(cor('b')+.1,q-.05,-15);mord(cor('b')+.6,-17,.3,1.);corte(q,.2,10,-20);viento10(q,y,-17,4,'siglos de tormentas');sube_num(q+.02,y-.05,16,-18,'los años');temblor13(q+.1,y,-20);trueno13(q+.35,-15);golpe(y+.05,-10,nombre='¡de pie!');alegre(y+.2,-14);brilla(y+.5,-17)
# 3 en negro
arranque_negro()
# 4 sin voz: se gradua; quien madrugo; quien lo sostiene debajo; el abrazo
w=A1-S4;corte(S4,.2,20,-20);aplausos(S4,A1,-15,'aplausos',2);publico(S4,A1,-22,2);alegre(S4+w*.2,-15)
w=A2-A1;corte(A1,-.2,22,-22);noche(A1,A2,-30,3);[tic(A1+.1+.16*i,-15,.9,-.1) for i in range(max(3,int((w/2-.15)/.16)))];loza(A1+w*.3,-16,.2,'le prepara la comida',3);corte(A1+w/2,.2,23,-22);pasos(A1+w/2+.05,A2-.05,.3,-12,-.3,.3,'carga de noche');respi(A1+w*.75,-16,0,.7)
w=A3-A2;corte(A2,-.2,24,-20);aplausos(A2,A3,-21,'',3);sube(A2+w*.1,w*.5,-18,1500,240,25,0,'lo que hay debajo');latidos(A2+w*.35,A3,.62,-11,'lo sostienen');acorde(A2+w*.4,w*.58,-17,(48,55,60,64),26,1800)
w=A4-A3;corte(A3,.2,28,-20);abrazo(A3+w*.06,-14);acorde(A3+.03,w*.95,-14,(60,64,67,72,76),29,2900);lat(A3+w*.3,-11);brilla(A3+w*.6,-17,.3,'gracias')
corte(A4,.2,34,-19);viento10(A4,CORTE,-24,7);lat(A4+.5,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
