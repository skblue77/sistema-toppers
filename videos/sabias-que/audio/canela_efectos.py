"""Efectos y mezcla de LA LLUVIA DE CANELA.  python canela_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
from pocos import *
C=lambda k:cor(k)
S1b=pal('tus amigos')-.14;S1c=pal('Y algunos')-.14;S2b=pal('ya no es canela')-.14;S3b=pal('Viajaban tanto')-.14;S4b=pal('Pero cada')-.14;S5b=pal('Tarde es')-.14;S6b=pal('antes de que')-.12
golpe(0,-15,nombre='arranque');camp(pal('25 años')-.1,79,-15,.1,.6,'cumpleaños');mal(pal('sigues soltero')-.1,-14,'SOLTERO')
w=pal('te bañan')-.15;corte(S1b,.2,3);jiji(S1b+.2,-18,-.3,'los amigos');roce(w,.9,-11,900,5000,0,4,'¡canela!')
corte(C('b'),-.2,8);roce(C('b')+.15,.45,-15,300,1800,0,5,'lo amarran');z=pal('por puños')-.15;[roce(z+.3*i,.22,-14,1200,6000,-.4+.4*i,6+i,'puños de canela' if i==0 else '') for i in range(3)]
w=pal('huevo')-.12;corte(S1c,.2,10);[crac13(w+.2*i,-13,-.3+.3*i,'huevo' if i==0 else '',i) for i in range(3)];pop(pal('se pegue')-.1,-14,.8,'PARA QUE PEGUE')
w=pal('a los 30')-.1;corte(C('c'),.2,14);golpe(w,-12,nombre='30');triste(w+.3,.8,-18)
w=pal('pimienta')-.15;corte(S2b,.2,16);madera(S2b+.2,-14,0,.7,'baja el pimentero',3);roce(w,.8,-11,1800,7000,0,8,'¡pimienta!')
corte(C('d'),-.2,22);pop(pal('de especias')-.1,-13,.9,'ESPECIAS');campo(C('d'),S3b,-27,4)
w=pal('nunca se casaban')-.1;corte(S3b,.2,24);pasos(S3b+.1,w-.1,.34,-19,-.3,.4,'viaja',5);mal(w,-14,'nunca se casaban')
corte(C('e'),.2,30);brilla(pal('estás bien solo')-.1,-17,0,'ESTOY BIEN')
corte(S4b,-.2,32);tictac(S4b+.1,pal('el mensaje')-.1,.5,-19,0,'esperas');triste(pal('el mensaje')-.05,1.,-16)
corte(C('f'),.2,40);acorde(pal('llegar tarde')-.1,max(.5,S5b-pal('llegar tarde')),-15,(60,64,67,72),42,2600)
w=pal('ya no te quieren')-.1;corte(S5b,-.2,42);crac13(w,-13,0,'corazón roto',5);lat(w+.3,-13,'')
corte(C('g'),0,56);envia(C('g')+.3,pal('a tu amigo')+.8);roce(pal('la pimienta')-.1,.6,-14,1800,7000,0,9,'le cae pimienta')
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2)
