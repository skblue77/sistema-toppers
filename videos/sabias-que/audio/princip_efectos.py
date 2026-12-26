"""Efectos y mezcla de EL PRINCIPITO.  python princip_efectos.py carpeta_con_musica_y_voz salida"""
from tanda19 import *
C=lambda k:cor(k)
# 1 el autor desaparecio en el cielo
a=pal('desapareció en')-.12;golpe(0,-15,nombre='arranque');noche(0,a,-29,1);hoja(.2,-13,-.2,'pasa la página');lapiz(.5,max(1.1,a-.2),-19,'escribe');brilla(.4,-16,.3);corte(a,.2,3,-20);avion15(a,C('b'),-14,-.5,.7,'su avión');viento10(a+.6,C('b'),-20,2,'desaparece')
# 2 un ano despues de publicarlo, no volvio
b=pal('salió en su avión.')-.12;d=pal('Y no volvió.')-.12;corte(C('b'),-.2,8,-21);brilla(C('b')+.1,-13,0,'el libro');acorde(C('b')+.05,b-C('b')-.1,-17,(60,64,67,71),41,2300);hoja(pal('de publicarlo,')-.3,-14,.4,'un año');corte(b,.2,10,-21);motor14(b,min(b+.7,d),-17,-.2,'despega',2,38);avion15(b+.2,d,-15,-.4,.6,'');corte(d,-.2,12,-21);olas(d,C('c')-.05,-22,3,'el mar');triste(d+.4,.9,-19)
# 3 nadie supo; cincuenta y cuatro anos
e=pal('Y así pasaron…')-.12;corte(C('c'),.2,14,-21);hoja(C('c')+.12,-12,0,'el periódico');publico(C('c'),e,-26,4,'murmullo');mal(pal('qué le pasó.')-.05,-16,'');corte(e,-.2,16,-21);olas(e,C('d')-.05,-22,5,'pasan los años');sube_num(e+.15,C('d')-.5,27,-15,'54 años');tictac(e+.1,C('d')-.2,.25,-20)
# 4 el pescador, la red y la pulsera
f=pal('y entre los pescados,')-.12;g=pal('una pulsera.')-.15;corte(C('d'),.2,20,-21);olas(C('d'),C('e'),-23,6,'el barco');gaviota(C('d')+.2,-17,.4);roce(C('d')+.7,max(.5,f-C('d')-.9),-15,400,3200,.2,4,'saca la red');[madera(C('d')+.7+.28*i,-17,.2,.7,'',i) for i in range(4)];corte(f,-.2,22,-21);[jalea(f+.1+.16*i,-14-i%3,.4*(-1)**i,'peces' if i==0 else '',1.2) for i in range(6)];brilla(g-.4,-13,0,'algo brilla');corte(g,.2,24,-20);metal19(g+.12,-10);alegre(g+.5,-16)
# 5 su nombre y el de su esposa
h=pal('Y a la par,')-.12;j=pal('Consuelo.')-.15;corte(C('e'),.2,34,-21);roce(C('e')+.2,max(.5,h-C('e')-.4),-16,900,5000,0,5,'la limpia');metal19(C('e')+.3,-17,.1,'');brilla(h-.35,-14,.2,'el nombre');corte(h,-.2,36,-21);acorde(h+.05,C('f')-h-.1,-15,(60,64,67,72,76),46,2700);lat(j+.05,-11);amores(j+.1,4,-16,76,'Consuelo')
# 6 hay nombres que ni el mar borra
k=pal('ni el mar borra.')-.15;corte(C('f'),.2,40,-21);olas(C('f'),C('g'),-23,7,'la playa');[roce(C('f')+.12+.17*i,.13,-16,900,4200,.1*i-.2,i,'escribe en la arena' if i==0 else '') for i in range(max(3,int((k-C('f')-.2)/.17)))];corte(k,-.2,42,-22);roce(k+.1,1.0,-13,300,3400,0,8,'la ola');brilla(k+1.2,-14,.2,'sigue ahí');acorde(k+.05,C('g')-k-.1,-16,(57,60,64,69,72),47,2500)
# 7 a tu amigo
u=pal('a tu amigo…');z=pal('ha podido borrar uno.');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(pal('el que tampoco')+.05,-15);lat(z-.1,-12);lat(z+.6,-13)
redoble()
if __name__=='__main__':mezclar()
