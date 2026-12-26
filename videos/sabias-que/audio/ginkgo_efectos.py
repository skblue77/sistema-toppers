"""Efectos y mezcla de LOS ÁRBOLES DE HIROSHIMA.  python ginkgo_efectos.py carpeta_con_musica_y_voz salida"""
from tanda19 import *
C=lambda k:cor(k)
# 1 arboles que sobrevivieron
a=pal('que sobrevivieron')-.12;b=pal('a la bomba atómica?')-.1;golpe(0,-15,nombre='arranque');campo(0,b,-25,.3);hojas16(0,b,-21,'hojas al viento',1);pio(.4,-17,-.4,'pájaros');corte(a,.2,3,-21);brilla(a+.2,-15,.2);barre(b+.05,-8)
# 2 Hiroshima; 75 anos sin nada
d=pal('Decían que ahí')-.12;corte(C('b'),-.2,8,-23);viento10(C('b'),C('c'),-20,2,'viento solo');golpe(pal('Hiroshima.')-.05,-13);vacio(C('b')+.2,d,-23);corte(d,.2,10,-22);mal(pal('no iba a crecer')+.05,-14,'nada');tictac(pal('en 75 años.')-.1,C('c')-.05,.18,-17);triste(pal('en 75 años.'),.8,-20)
# 3 quemados, sin una hoja
e=pal('Sin una sola hoja.')-.12;f=pal('Parecían muertos.')-.12;corte(C('c'),.2,14,-22);viento10(C('c'),C('d'),-21,3,'cenizas');[crac13(C('c')+.3+.45*i,-15-i,.3*(-1)**i,'ramas quemadas' if i==0 else '',i,4) for i in range(3)];corte(e,-.2,16,-22);pop(e+.1,-12,.6,'cero hojas');corte(f,.2,18,-22);lat(f+.2,-14,'casi no late');lat(f+1.2,-18);triste(f+.3,1.,-20)
# 4 en primavera, hojitas verdes
g=pal('les salieron')-.12;corte(C('d'),.2,24,-22);campo(C('d')+.3,C('e'),-25,.6);sube(C('d')+.2,max(.8,g-C('d')-.3),-18,300,1600,3,0,'sale el sol');corte(g,-.2,26,-21);brota(g+.1,8,-13,'hojitas verdes',76,max(.1,(C('e')-g-.6)/9));acorde(g+.05,C('e')-g-.1,-15,(60,64,67,72,76),44,2900);pio(g+.6,-15,.4)
# 5 la raiz seguia viva
h=pal('la raíz seguía viva.')-.15;corte(C('e'),.2,34,-22);viaja(C('e')+.1,max(.8,h-C('e')-.2),-15,320,120,-.2,.2,'bajo la tierra');roce(C('e')+.2,.7,-18,200,1400,0,4,'tierra');corte(h,-.2,36,-22);latidos(h+.05,C('f')-.05,.62,-9,'la raíz late');acorde(h+.05,C('f')-h-.1,-16,(52,59,64,68,71),46,2300);brilla(h+.4,-15,.2)
# 6 te dejaron sin nada; y mirate
k=pal('Y mírate.')-.15;corte(C('f'),.2,44,-22);noche(C('f'),k,-27,5);golpe(pal('te dejaron sin nada')-.05,-13,nombre='sin nada');triste(pal('te dejaron sin nada')+.3,.9,-19);corte(k,-.2,46,-20);acorde(k+.05,C('g')-k-.1,-13,(60,64,67,72,76,79),48,3000);hojas16(k,C('g'),-20,'hojas doradas',5);alegre(k+.15,-14);brilla(k+.5,-14,.3)
# 7 a esa persona
u=pal('a esa persona…');z=pal('volviendo a florecer.');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(pal('que está')+.05,-15);lat(z-.1,-12);lat(z+.6,-13)
redoble()
if __name__=='__main__':mezclar()
