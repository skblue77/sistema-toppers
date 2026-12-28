"""Efectos y mezcla de LA FIESTA SIN INVITADOS.  python hawk_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
from pocos import *
C=lambda k:cor(k)
S1b=pal('y no llegó')-.14;S1c=pal('Cuando la fiesta')-.14;S2b=pal('Quería saber')-.14;S3b=pal('y la puerta')-.14;S4b=pal('Con todo listo')-.14;S5b=pal('Pero va a')-.14
golpe(0,-15,nombre='arranque');tronpa(pal('una fiesta')-.1,.7,-14,0,'¡FIESTA!');loza(pal('y champán')-.05,-15,.3,nombre='brindis')
w=pal('nadie')-.12;corte(S1b,.2,3);viento10(S1b,C('b'),-24,2,'nadie');golpe(w,-11,nombre='0 INVITADOS')
corte(C('b'),-.2,8);[hoja(C('b')+.3+.3*i,-14,-.2,'las cartas' if i==0 else '') for i in range(2)];pop(pal('al día siguiente')-.12,-13,.9,'DÍA 29')
corte(S1c,.2,10);triste(pal('ya había pasado')-.1,1.,-16)
corte(C('c'),.2,14);brilla(pal('Stephen Hawking')-.1,-15,0,'STEPHEN HAWKING')
w=pal('del futuro')-.12;corte(S2b,-.2,16);sube(w-.35,.8,-15,180,1900,6,.2,'se abre el tiempo');acorde(w+.3,.9,-18,(62,65,69,74),42,2600)
corte(C('d'),.2,22);tictac(C('d')+.1,S3b-.1,.42,-14,.2,'pasan las horas')
corte(S3b,.2,24);viento10(S3b,C('e'),-25,4);madera(pal('nunca se abrió')-.1,-13,.3,.6,'cerrada',3)
corte(C('e'),.2,30);lat(pal('esa persona')-.1,-11,'esperas')
corte(S4b,-.2,32);loza(S4b+.2,-16,-.2,nombre='la mesa');triste(S4b+.9,.9,-17)
w=pal('te va a buscar')-.12;corte(C('f'),.2,40);[madera(w+.2*i,-12,-.3,.8,'toc toc',4+i) for i in range(2)]
corte(S5b,-.2,42);crac13(pal('ya pasó')-.12,-14,-.2,'se acabó',5);mal(pal('llegar tarde')-.1,-14,'LLEGÓ TARDE')
corte(C('g'),0,56);envia(C('g')+.3,pal('a tu amigo')+.8);pop(pal('no va a llegar')-.1,-14,.8,'YA NO ESPERES')
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2)
