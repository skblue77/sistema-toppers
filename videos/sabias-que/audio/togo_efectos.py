"""Efectos y mezcla de TOGO.  python togo_efectos.py carpeta_con_musica_y_voz salida"""
from tanda21 import *
C=lambda k:cor(k)
# 1 el perro mas famoso no fue el que mas corrio
a=pal('no fue')-.14;golpe(0,-15,nombre='arranque');nieve12(0,a,-24,1);ladra(.3,-11,0,.9,'ladrido',2);acorde(.05,a-.1,-18,(48,55,60,64,67),40,2400);brilla(pal('de la nieve…'),-14,.2,'el más famoso');corte(a,.2,3,-21);golpe(a+.15,-9,nombre='¿y el otro?');aire(a+.3,.7,-17,200,1100,.3,3,'misterio')
# 2 un pueblo enfermo; la medicina en trineos
b=pal('Y la medicina…')-.14;corte(C('b'),-.2,8,-21);nieve12(C('b'),b,-23,2);triste(pal('se estaba')+.05,.9,-19);triste(pal('se estaba')+.8,.6,-22);corte(b,.2,10,-20);cascabel21(b+.05,C('c')-.05,.29,-15);corredores(b+.05,C('c')-.05,-19,'los perros',-.3,.5);nieve12(b,C('c'),-24,3);ladra(b+.6,-14,.3,1.)
# 3 Balto corrio el ultimo tramo; la estatua
d=pal('Y a él…')-.14;corte(C('c'),.2,18,-21);ladra(C('c')+.15,-12,-.1,.9);jadea21(C('c')+.5,d-.1,-19,-.1);brilla(pal('el último tramo.'),-15,.3,'la meta');corte(d,-.2,20,-20);aplausos(d+.05,C('d'),-16,'su estatua',2);martilla([d+.25,d+.5,d+.75],-14,.1,'bronce');acorde(d+.1,C('d')-d-.2,-14,(55,60,64,67,72),42,2900)
# 4 Togo, de 12 anos; casi cinco veces mas
e=pal('corrió casi')-.14;corte(C('d'),-.2,28,-21);nieve12(C('d'),e,-23,5);ladra(C('d')+.4,-11,.1,.8,'ladrido viejo');golpe(pal('llamado Togo…')-.05,-10,nombre='Togo');corte(e,.2,30,-20);cascabel21(e+.05,C('e')-.2,.24,-17,0,'corre y corre');sube_num(e+(C('e')-e)*.2,e+(C('e')-e)*.85,14,-16,'420 kilómetros');golpe(e+(C('e')-e)*.88,-9)
# 5 lo mas largo y peligroso; casi nadie supo su nombre
f=pal('Y casi nadie…')-.14;corte(C('e'),-.2,38,-20);nieve12(C('e'),f,-17,7,'tormenta');viento10(C('e'),f,-17,8,'',300,1900);cascabel21(C('e')+.05,f-.1,.24,-19,0,'');crac13(pal('y peligroso.')-.02,-11,.1,'el hielo cruje');corte(f,.2,40,-22);mal(f+.35,-16,'¿y Togo?');triste(f+.7,.9,-18)
# 6 la parte mas dura; no sale en la foto
g=pal('y no sale')-.14;corte(C('f'),-.2,46,-21);loza(C('f')+.25,-14,.2,'los trastes');loza(C('f')+.65,-15,.3,'',2);gotas(C('f')+.9,3,-16,.2,.2);loza(C('f')+1.3,-14,.2,'',3);corte(g,.2,48,-21);foto(g+.4,-10,-.1);triste(g+.75,.7,-19)
# 7 a esa persona, que hace todo
u=pal('a esa persona…');z=pal('sin que nadie');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(pal('que hace todo,')+.05,-15);lat(z-.1,-12);lat(z+.6,-13)
redoble()
if __name__=='__main__':mezclar()
