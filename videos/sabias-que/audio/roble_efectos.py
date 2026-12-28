"""Efectos y mezcla de EL ARBOL QUE RECIBE CARTAS.  python roble_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
from pocos import *
C=lambda k:cor(k)
S1b=pal('Tiene su')-.14;S1c=pal('El papá')-.14;S1d=pal('y se dejaban')-.14;S2b=pal('Y la gente')-.14;S3b=pal('Y cuentan')-.14;S4b=pal('Pero está')-.14;S5b=pal('La tuya')-.14;S6b=pal('que escribe')-.12
# un sonido por escena, el del momento que importa
golpe(0,-15,nombre='arranque');campo(0,S1b,-31,2);w=pal('recibe cartas')-.1;hoja(w,-13,0,'llegan las cartas')
corte(S1b,.2,3);madera(pal('propia dirección')-.1,-14,.3,1.,'el letrero',2);pop(pal('hasta cartero')-.12,-13,.9,'EL CARTERO')
corte(C('b'),-.2,8);lat(pal('dos novios')-.05,-11,'los novios')
corte(S1c,.2,10);golpe(pal('no quería')-.1,-11,nombre='¡QUE NO!')
corte(S1d,.2,14);toque(pal('en el hueco')+.1,-13,0,1.,'cae en el hueco',3)
w=pal('se casaron')-.1;corte(C('c'),.2,18);camp(w,79,-14,.1,.6,'campanas');camp(w+.3,84,-15,-.1,.8);acorde(w,S2b-w-.1,-14,(60,64,67,72,76),42,2700)
corte(S2b,.2,20);roce(S2b+.1,.5,-16,900,4200,0,4,'lluvia de cartas')
corte(C('d'),.2,24);roce(pal('abrir una carta')-.1,.25,-14,1200,5000,.2,6,'abre la carta');pop(pal('contestarla')-.1,-14,.9,'Y CONTESTAR')
w=pal('más de cien')-.12;corte(S3b,.2,26);golpe(w,-12,nombre='+100 BODAS');acorde(w,max(.5,C('e')-w-.1),-15,(60,64,67,72),42,2600)
corte(C('e'),.2,30);acorde(C('e')+.1,S4b-C('e')-.2,-18,(57,60,64),42,1800)
corte(S4b,-.2,32);teclas(S4b+.1,5,-16,.1,'borradores');triste(pal('hace meses')-.1,1.,-17)
w=pal('se animó')-.1;corte(C('f'),.2,40);tono(w-.1,.5,420,900,-19,0,'vuela la carta');acorde(w+.3,max(.5,S5b-w-.4),-14,(60,64,67,72,76),29,2800)
corte(S5b,-.2,42);mal(pal('en tu teléfono')-.1,-15,'ahí sigue')
corte(C('g'),0,56);envia(C('g')+.3,pal('a tu amigo')+.8);pop(pal('y nunca'),-14,.8,'¡YA MÁNDALO!')
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2)
