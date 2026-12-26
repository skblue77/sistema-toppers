"""Efectos y mezcla de FREDDIE MERCURY.  python fredi_efectos.py carpeta_con_musica_y_voz salida"""
from tanda20 import *
C=lambda k:cor(k)
# 1 nunca se arreglo los dientes, por miedo
a=pal('nunca se arregló')-.14;b=pal('por miedo')-.14;golpe(0,-15,nombre='arranque');publico(0,a,-18,1,'el público');acorde(.05,a-.1,-17,(48,55,60,64,67),40,2400);corte(a,.2,3,-20);brilla(a+.35,-14,.2,'los dientes');corte(b,-.2,5,-21);piano([b+.15,b+.4,b+.65,b+.9],[76,72,69,64],-17,'se va la voz');triste(b+1.0,.7,-20)
# 2 le daba pena; se los tapaba en la tele
d=pal('Cuando salía')-.12;corte(C('b'),.2,8,-21);aire(C('b')+.2,.5,-18,300,1500,0,3,'suspira');corte(d,-.2,10,-21);radio(d+.05,d+.4,-19,'prende la tele');publico(d+.3,C('c'),-24,2);roce(pal('se los tapaba')-.1,.22,-13,500,2600,.1,4,'se tapa')
# 3 podia arreglarselos, pero
e=pal('Pero creía')-.14;corte(C('c'),.2,14,-21);toque(C('c')+.25,-13,.3,1.4,'el dentista');viento10(C('c')+.1,e,-22,3,'aparatos',1500,5200);corte(e,-.2,16,-21);mal(e+.2,-16,'no');crac13(pal('ya no iba'),-11,0,'se rompe la nota');triste(pal('ya no iba')+.25,.8,-19)
# 4 un estadio entero
f=pal('puso a cantar')-.14;corte(C('d'),.2,20,-20);golpe(C('d')+.05,-9,nombre='¡con esos dientes!');acorde(C('d')+.05,f-C('d')-.1,-15,(48,55,60,64,67),43,2800);corte(f,-.2,22,-19);publico(f,C('e'),-12,5,'canta el estadio');aplausos(f+.1,C('e'),-17,'palmas',3,90);acorde(f+.05,C('e')-f-.1,-14,(53,60,65,69,72),44,3000)
# 5 lo que tu te tapas
g=pal('Tu risa.')-.12;h=pal('Tu nariz.')-.12;i=pal('Tu forma de')-.12;corte(C('e'),.2,30,-21);roce(pal('que te tapas')-.15,.22,-14,500,2600,.1,6,'se tapa');corte(g,-.2,32,-21);risas(g+.1,-13,'se ríe');corte(h,.2,34,-21);brilla(h+.15,-19,.2,'el espejo');corte(i,-.2,36,-21);pop(i+.35,-14,.7,'ehh…');risas(i+.6,-19,'')
# 6 ahi esta tu voz
j=pal('ahí está tu voz.')-.14;corte(C('f'),.2,42,-21);acorde(C('f')+.1,j-C('f')-.1,-19,(57,60,64),45,1700);corte(j,-.2,44,-20);publico(j,C('g'),-17,7,'¡canta!');acorde(j+.05,C('g')-j-.1,-13,(60,64,67,72,76),46,3000);piano([j+.1+.16*q for q in range(6)],[72,76,79,84,79,88],-16,'')
# 7 a esa persona
u=pal('a esa persona…');z=pal('cuando se ríe.');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(pal('que se tapa')+.05,-15);risas(z+.1,-14,'se ríe sin taparse',.1);lat(z-.1,-12);lat(z+.6,-13)
redoble()
if __name__=='__main__':mezclar()
