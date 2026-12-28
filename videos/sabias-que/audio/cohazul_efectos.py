"""Efectos y mezcla de EL COHETE MAS DIFICIL.  python cohazul_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
from pocos import *
C=lambda k:cor(k)
S1b=pal('hay un color')-.14;S1c=pal('Y si la llama')-.14;S2b=pal('el azul se rompe')-.14;S3b=pal('Por eso')-.14;S4b=pal('Lo quisiste')-.14;S5b=pal('Es el que sigue')-.14
golpe(0,-15,nombre='arranque');revienta(.35,-15,-.3,1.,'cohete',1);revienta(1.3,-17,.35,.9,'cohete',2)
w=pal('El azul')-.14;corte(S1b,.2,3);cohete22(w,-11,0,'¡azul!',4)
corte(C('b'),-.2,8);roce(C('b')+.1,1.,-20,200,1500,0,4,'la llama');metal19(pal('del cobre')-.1,-13,0,'cobre')
corte(S1c,.2,10);viento10(S1c,C('c'),-25,3,'muy fría');triste(pal('casi ni se ve')-.1,.8,-18)
w=pal('de más')-.1;corte(C('c'),-.2,14);sube(C('c')+.1,max(.5,w-C('c')),-17,200,1300,6,0,'se calienta');golpe(w,-11,nombre='¡DE MÁS!')
w=pal('se rompe')-.1;corte(S2b,.2,16);crac13(w,-11,0,'se rompe el azul',5);mal(pal('desaparece')-.05,-15,'ADIÓS')
w=pal('el punto exacto')-.1;corte(C('d'),-.2,22);tictac(C('d')+.15,w-.1,.3,-18,0,'la aguja');camp(w,84,-13,0,.8,'en su punto')
w=pal('bien azul')-.12;corte(S3b,.2,24);cohete22(w,-12,.2,'cohete azul',6)
corte(C('e'),.2,30);lat(pal('esa persona')-.1,-11,'los dos')
w=pal('una sola noche')-.12;corte(S4b,-.2,32);[revienta(w+.22*i,-12-i,-.5+.33*i,1.,'todo de golpe' if i==0 else 'cohete',8+i) for i in range(4)]
w=pal('el que más truena')-.1;corte(C('f'),.2,40);golpe(w,-7,nombre='¡BUM!')
w=pal('sigue ardiendo')-.1;corte(S5b,-.2,42);acorde(w,max(.6,C('g')-w-.1),-15,(60,64,67,72),29,2300)
corte(C('g'),0,56);envia(C('g')+.3,pal('a tu amigo')+.8);pop(pal('en tres días')-.1,-14,.8,'¡TRES DÍAS!')
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2)
