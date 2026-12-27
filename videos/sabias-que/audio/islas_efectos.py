"""Efectos y mezcla de LA ISLA DE AYER (Diomedes).  python islas_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
C=lambda k:cor(k)
# 1 mira enfrente; es manana
a=pal('Lo que estás')-.14;w=pal('es mañana')-.1;golpe(0,-14,nombre='arranque');viento10(0,a,-21,1,'la isla de noche');olas(0,a,-22,1,'el mar');pop(pal('mira')-.05,-13,.8,'mira enfrente');corte(a,.2,3,-21);fiesta22(a,C('b'),-18,'cohetes enfrente',1,2.2);gente22(a+.1,C('b')-.1,-22,'celebran',1);golpe(w,-9,nombre='MAÑANA')
# 2 menos de 4 km; 21 horas
b=pal('4 kilómetros')-.2;d=pal('y casi')-.14;e=pal('un día')-.1;corte(C('b'),-.2,8,-21);fondo_mar(C('b'),C('c'),-25,2,'el mapa');sube(C('b')+.2,b-C('b')-.1,-18,400,2200,3,-.2,'mide');camp(b+.05,79,-15,.2,.6,'cerquita');corte(d,.2,10,-22);sube_num(d+.05,e+.4,12,-17,'21 horas');golpe(e+.4,-11,nombre='un día entero')
# 3 31 de diciembre / ano nuevo
f=pal('En la otra')-.14;z=pal('Año Nuevo')-.12;corte(C('c'),.2,14,-21);viento10(C('c'),f,-20,4,'nieva');tictac(C('c')+.1,f,.5,-15,.3,'falta poco');corte(f,-.2,16,-21);fiesta22(f,C('d'),-15,'es Año Nuevo',3,2.6);gente22(f+.05,C('d')-.1,-19,'¡feliz año!',2);cohete22(z,-9,0,'2027',7);acorde(z,C('d')-z-.1,-14,(60,64,67,72,76),42,3000)
# 4 hielo; prohibido
g=pal('Se podría')-.14;h=pal('está prohibido')-.12;corte(C('d'),.2,20,-22);viento10(C('d'),C('e'),-20,7,'ventisca');[hielo22(C('d')+.3+.5*i,-14,.4*(-1)**i,'se congela' if i==0 else '',i) for i in range(3)];corte(g,.2,22,-22);pasos(g+.1,h,.3,-14,-.2,.2,'camina por el hielo',5);golpe(h,-8,nombre='PROHIBIDO');mal(h+.05,-12,'no se puede')
# 5 con esa persona
k=pal('La ves')-.14;m=pal('en otro año')-.12;corte(C('e'),-.2,30,-22);olas(C('e'),C('f'),-23,4,'');pop(pal('esa persona')-.05,-15,.8,'tú');pop(pal('esa persona')+.18,-14,1.1,'esa persona');corte(k,.2,32,-22);fiesta22(k,C('f'),-21,'su fiesta',5,2.);bip(k+.35,-16,-.3,'en línea');golpe(m,-10,nombre='otro año');triste(m+.3,1.,-19)
# 6 esta en manana; la isla de ayer
n=pal('en mañana')-.12;o=pal('Y tú te')-.14;r=pal('en la isla')-.12;corte(C('f'),.2,40,-22);roce(C('f')+.1,.3,-15,900,4200,-.2,3,'catalejo');fiesta22(n,o,-19,'allá es mañana',6,2.);camp(n,81,-15,.2,.8);corte(o,.2,42,-22);viento10(o,C('g'),-18,9,'tu isla');tictac(o+.1,C('g'),.6,-15,-.2,'el reloj no avanza');golpe(r,-10,nombre='AYER');lat(r+.35,-12)
# 7 a tu amigo
u=pal('a tu amigo…');q=pal('al año nuevo.');corte(C('g'),0,56,-22);envia(C('g')+.35,u+.4);notif(pal('que todavía')+.05,-15);lat(q-.1,-12);lat(q+.6,-13)
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2)
