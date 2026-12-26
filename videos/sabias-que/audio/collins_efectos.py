"""Efectos y mezcla de MICHAEL COLLINS.  python collins_efectos.py carpeta_con_musica_y_voz salida"""
from tanda17 import *
C=lambda k:cor(k)
# 1 uno de los tres que fueron a la luna no la piso
a=pal('que fueron')-.12;n=pal('no la pisó?')-.12;golpe(0,-15,nombre='arranque');vacio(0,a,-28);[pop(.5+.25*i,-15,1.+.12*i,'los tres' if i==0 else '') for i in range(3)];corte(a,.2,3,-20);gas13(a+.02,n,-15,'cohete',1,200,2600);nave15(a,n,-20);corte(n,-.2,5,-20);vacio(n,C('b')-.05,-29,(36,43,48));golpe(n+.1,-13,nombre='en la luna');mal(n+.25,-16,'falta uno')
# 2 se quedo arriba, cuidando la nave
b=pal('Se quedó arriba…')-.12;corte(C('b'),.2,8,-21);acorde(C('b')+.1,max(.8,b-C('b')-.1),-18,(60,64,67,72),8,2600);brilla(C('b')+.3,-17,0,'Michael Collins');corte(b,-.2,10,-21);nave15(b,C('c')-.05,-21,'la nave');bip(b+.6,-20,.3);bip(b+1.4,-21,.3)
# 3 mas de 40 minutos sin hablar con nadie
m=pal('más de 40 minutos…')-.12;s=pal('sin hablar')-.12;corte(C('c'),.2,14,-21);viaja(C('c')+.05,max(.6,m-C('c')-.1),-18,300,1300,-.6,.6,'da la vuelta');corte(m,-.2,16,-21);vacio(m,s,-27,(33,40,45));sube_num(m+.05,s-.15,16,-18,'los minutos');corte(s,.2,17,-21);radio(s+.05,C('d')-.05,-18);[bip(s+.3+.5*i,-19,.4) for i in range(2)]
# 4 sin el, los otros dos no volvian
v=pal('no volvían')-.12;corte(C('d'),.2,20,-21);vacio(C('d'),v,-28);viaja(C('d')+.1,max(.7,v-C('d')-.2),-20,500,900,-.5,.6,'pasa la nave');triste(C('d')+.4,.8,-23);corte(v,-.2,22,-20);nave15(v,C('e')-.05,-20,'a casa');acorde(v+.2,max(.9,C('e')-v-.3),-15,(60,64,67,72,76),23,2800);lat(v+.5,-12)
# 5 en tu vida tambien hay alguien asi
e=pal('te esperó')-.12;f=pal('tomó la foto.')-.12;corte(C('e'),.2,34,-21);aplausos(C('e')+.05,e-.05,-19,'aplausos',5);brilla(C('e')+.35,-17,-.2,'tu premio');corte(e,-.2,36,-21);noche(e,f,-32,5);tictac(e+.05,e+.6,.27,-14);madera(e+.55,-13,.5,.7,'abre la puerta');lat(e+.95,-12);corte(f,.2,38,-20);risas(f+.1,-18,'todos juntos',.3);foto(f+.5,-9,-.3)
# 6 no todos salen en la foto; sin ellos, nadie llega
k=pal('sin ellos,')-.12;corte(C('f'),.2,44,-21);madera(C('f')+.12,-15,0,.8,'el cuadro');mal(C('f')+.38,-17);triste(C('f')+.7,.9,-22);corte(k,-.2,46,-20);w=C('g')-k;sube(k+.03,w*.5,-18,240,1900,46,0,'lo levantan');brilla(k+w*.55,-13,0,'¡llega!');acorde(k+w*.4,w*.55,-14,(60,64,67,72,76),47,3000)
# 7 a esa persona
u=pal('esa persona…');z=pal('de lejos.');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(pal('que siempre te cuidó')+.1,-15);lat(z-.1,-12);lat(z+.5,-13)
redoble()
if __name__=='__main__':mezclar()
