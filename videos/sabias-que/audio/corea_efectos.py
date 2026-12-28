"""Efectos y mezcla de EL BEBE QUE CUMPLIO DOS ANOS EN UN DIA.  python corea_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
from pocos import *
C=lambda k:cor(k)
S1b=pal('Al día siguiente')-.14;S1c=pal('Al nacer')-.14;S1d=pal('Y en Año Nuevo')-.14;S2b=pal('El primero de enero')-.14;S3b=pal('Y en una sola')-.14;S4b=pal('creciste diez')-.14;S5b=pal('Pero tú sí')-.14;S6b=pal('creció más')-.12
golpe(0,-15,nombre='arranque');brilla(.25,-17,0,'nace');hoja(pal('31 de diciembre')-.1,-13,.3,'31 DE DICIEMBRE')
w=pal('dos años')-.12;corte(S1b,.2,3);golpe(w,-10,nombre='DOS AÑOS');camp(w+.05,79,-14,.1,.6,'¡dos!');camp(w+.2,84,-15,-.1,.8)
corte(C('b'),-.2,8);pop(pal('en Corea')-.1,-13,.9,'EN COREA')
corte(S1c,.2,10);madera(pal('uno')-.25,-14,0,1.1,'1',2)
w=pal('todos sumaban')-.12;corte(S1d,.2,12);revienta(S1d+.25,-17,-.3,.9,'cohete',3);[toque(w+.12*i,-14,-.4+.27*i,1.2+.1*i,'+1' if i==0 else '',i) for i in range(4)]
corte(C('c'),.2,14);golpe(pal('tu cumpleaños')+.25,-12,nombre='tachado')
w=pal('el país entero')-.1;corte(S2b,.2,18);gente22(S2b,C('d')-.1,-19,'todos celebran',4);tronpa(w,.7,-15,0,'TODOS A LA VEZ')
w=pal('la ley')-.1;corte(C('d'),-.2,22);golpe(w,-9,nombre='sello de la ley')
w=pal('más jóvenes')-.12;corte(S3b,.2,24);sube_num(w-.5,w+.2,2,-16,'baja la edad');acorde(w+.1,max(.5,C('e')-w-.3),-15,(60,64,67,72),42,2600)
corte(C('e'),.2,30);viento10(C('e'),S4b,-25,5,'noche triste');triste(pal('esa persona')-.1,1.,-17)
w=pal('diez años')-.1;corte(S4b,-.2,32);sube(S4b+.05,max(.4,w-S4b),-18,220,900,6,0,'creces de golpe');golpe(w,-11,nombre='+10')
corte(C('f'),.2,40);triste(pal('nadie te cantó')-.1,.9,-18)
w=pal('cuánto creciste')-.12;corte(S5b,.2,42);acorde(w,max(.6,C('g')-w-.1),-14,(60,64,67,72,76),29,2800)
corte(C('g'),0,56);envia(C('g')+.3,pal('a tu amigo')+.8);pop(pal('en toda su vida')-.1,-14,.8,'CRECISTE')
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2)
