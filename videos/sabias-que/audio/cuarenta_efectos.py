"""Efectos y mezcla de EL WD-40 (corto de 30 s).  python cuarenta_efectos.py carpeta_con_musica_y_voz salida"""
from tanda16 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/cuarenta.js
# 1 se llama asi por su intento cuarenta
z=pal('su intento número 40?')-.1;golpe(0,-15,nombre='arranque');[toque(.15+.42*i,-19,.2*(-1)**i,1.1,'frascos' if i==0 else '',i) for i in range(3)];corte(z,.2,3,-20);golpe(z,-11,nombre='intento 40');aerosol(z+.4,.7);brilla(z+.2,-18)
# 2 los primeros 39 no funcionaron
q=pal('no funcionaron.')-.1;corte(cor('b'),.2,8,-20);sube_num(cor('b')+.1,q-.05,20,-17,'los intentos');golpe(q,-10,nombre='no funcionaron');[mal(q+.12+.2*i,-17-i) for i in range(2)]
# 3 en negro
arranque_negro()
# 4 sin voz: falla el primero, el 17, el 39, y entra el 40
w=A1-S4;corte(S4,.2,20,-20);campo(S4,A1,-30,.3);pop(S4+.05,-16,1.,'intento 1');aire(S4+w*.35,.4,-17,400,2200,.2,2,'tira');pelota(S4+w*.62,-11,.3,'se queda corto');pelota(S4+w*.8,-15,.4);triste(S4+w*.62,.7,-22)
w=A2-A1;corte(A1,-.2,22,-21);pop(A1+.05,-16,1.1,'intento 17');aire(A1+w*.25,.4,-17,400,2200,.2,3);aro(A1+w*.38,-12);guantazo(A1+w*.6,-11,-.1,'en la cabeza');[camp(A1+w*(.64+.08*i),84+2*(i%2),-20,.2*(-1)**i,.4) for i in range(4)]
w=A3-A2;corte(A2,.2,24,-21);noche(A2,A3,-31,2);pop(A2+.05,-16,.9,'intento 39');respi(A2+.15,-17,-.2,.8,'suspira');pasos(A2+w*.3,A2+w*.58,.15,-17,.8,.2,'llega la lata');pop(A2+w*.6,-14,1.3,'¡uno más!');lat(A2+w*.7,-12);pelota(A2+w*.82,-17,.1)
w=A4-A3;corte(A3,-.2,28,-21);pop(A3+.05,-16,1.2,'intento 40');aire(A3+w*.22,.5,-15,400,2600,.2,5);red(A3+w*.43,-10);golpe(A3+w*.43,-12);publico(A3+w*.42,A4,-20,3,'¡bien!');alegre(A3+w*.46,-14);acorde(A3+w*.46,w*.5,-18,(60,64,67,72,76),29,2900)
corte(A4,.2,34,-19);golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
