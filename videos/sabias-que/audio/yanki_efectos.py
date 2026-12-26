"""Efectos y mezcla de DADDY YANKEE (corto de 30 s). El disparo no se oye: solo un golpe grave.  python yanki_efectos.py carpeta_con_musica_y_voz salida"""
from tanda20 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/yanki.js
# 1 iba a ser beisbolista; una bala perdida
z=pal('iba a ser')-.14;v=pal('una bala perdida')-.2;golpe(0,-15,nombre='arranque');publico(0,z,-19,1,'el público');ritmo(.05,z,94,-17,'su música');corte(z,.2,3,-20);publico(z,v,-22,3);bateo(z+(v-z)*.5,-8,.1);publico(z+(v-z)*.52,v,-17,5,'¡va!');corte(v,-.2,5,-21);noche(v,cor('b'),-25,2);aire(v+.02,.24,-13,900,4200,.5,3,'pasa');golpe(v+.25,-6,nombre='golpe');lat(v+.7,-9);lat(v+1.3,-11)
# 2 en la pierna; se acabo el beisbol; empezo la musica
y=pal('Se acabó')-.14;x=pal('y empezó')-.14;corte(cor('b'),-.2,8,-22);triste(cor('b')+.15,.8,-19);roce(cor('b')+.3,.3,-17,400,2600,.2,3,'la venda');corte(y,.2,10,-22);lluvia11(y,x,-22,2);madera(y+.2,-13,-.2,.8,'cae el bate',2);triste(y+.4,.8,-20);corte(x,-.2,12,-21);ritmo(x+.05,cor('c')-.05,94,-13,'empieza la música');acorde(x+.05,cor('c')-x-.15,-17,(57,60,64,67,72),41,2600)
# 3 en negro
arranque_negro()
# 4 sin voz: la puerta cerrada; el puesto de comida; cocina; su lugar
w=A1-S4;corte(S4,.2,20,-21);golpe(S4+w*.4,-6,nombre='portazo');madera(S4+w*.4,-9,.2,.6,'',3);triste(S4+w*.55,.6,-20)
w=A2-A1;corte(A1,-.2,22,-22);noche(A1,A2,-26,3);roce(A1+w*.2,w*.7,-18,2500,9000,.4,4,'la plancha');brilla(A1+w*.45,-16,.3,'una idea')
w=A3-A2;corte(A2,.2,24,-21);roce(A2+.05,w*.9,-20,2500,9000,0,5,'cocina');[monedita(A2+w*(.15+.17*i),-14,.2,86+i*2,'vende' if i==0 else '') for i in range(5)];palillos(A2+.1,A3-.1,-20,'')
w=A4-A3;corte(A3,-.2,28,-21);aplausos(A3,A4,-17,'su propio lugar',2);acorde(A3+.05,w*.95,-14,(60,64,67,72,76),29,2900);ritmo(A3+.05,A4,94,-20,'')
corte(A4,.2,34,-20);publico(A4,CORTE,-25,5);lat(A4+.65,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
