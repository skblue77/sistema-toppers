"""Efectos y mezcla de EL PAN NUMERO TRECE (la docena del panadero).  python docena_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
C=lambda k:cor(k)
def bien(t,g=-14):camp(t,79,g,.1,.35,'¡bien!');camp(t+.11,84,g,.1,.7)
S1b=pal('y te daban')-.14;S1c=pal('Y no era')-.14;S1d=pal('La ley')-.14;S1e=pal('si el pan')-.14;S2b=pal('con el pan')-.14;S3b=pal('Por si')-.14;S4b=pal('Perdonas')-.14;S4c=pal('por miedo')-.14;S5b=pal('con tus doce')-.14;S6b=pal('que siempre')-.12
# 1 doce panes, cae el trece, no era regalo
golpe(0,-15,nombre='arranque');campanita=camp(.05,79,-15,-.3,.8,'la tienda');gente22(0,S1b,-25,'el mercado',2)
P=(S1b-.35-.25)/11.99
[toque(.25+P*i,-13,-.3+.05*i,.8+.03*i,'pone los panes' if i==0 else '',i) for i in range(12)]
w=pal('trece')-.1;corte(S1b,.2,3,-21);aletazo(w-.05,-15,0,'cae el trece',1);aplasta21(w+.22,-12,0,'cae blandito',.9);pop(w,-13,1.,'¡13!');brilla(w+.3,-16,.2,'')
g=pal('Y no era')+.2;corte(S1c,-.2,5,-21);mal(g,-12,'no era regalo');golpe(g,-13)
# 2 miedo; la ley; pesa de menos
f=pal('Era miedo')-.05;corte(C('b'),.2,8,-21);golpe(f,-9,nombre='MIEDO');latidos(C('b')+.05,S1d-.05,.42,-12,'el corazón');viento10(C('b'),S1d,-24,3,'')
q=pal('al panadero')-.1;corte(S1d,-.2,10,-21);roce(S1d+.05,.35,-13,700,4200,0,3,'baja el pergamino');golpe(S1d+.36,-11,nombre='LA LEY');campana22(q,-14,.2,'CASTIGO',.8,2.2)
w=pal('pesaba de')-.12;corte(S1e,.2,12,-21);metal19(S1e+.12,-15,-.3,'la balanza');metal19(w+.1,-13,.3,'se inclina');triste(w+.25,.8,-19)
# 3 lo pasean por la calle
corte(C('c'),.2,16,-21);galope(C('c'),S2b,-17,.3,-.3,'la carreta',2);gente22(C('c'),C('d'),-17,'la gente le grita',5);jiji(C('c')+.6,-17,-.4,'se ríen');jiji(C('c')+1.3,-18,.4,'',1.2);pop(pal('por la calle')-.1,-14,.8,'¡tramposo!')
w=pal('del cuello')-.15;corte(S2b,-.2,18,-21);toque(S2b+.2,-13,0,.6,'el pan al cuello',4);risas(S2b+.4,-20,'risas');golpe(w,-13);triste(w+.3,.9,-19)
# 4 uno de mas, por si acaso
w=pal('uno de más')-.12;corte(C('d'),.2,22,-21);campo(C('d'),S3b,-30,2);toque(w+.3,-12,.2,.9,'uno de más',6);brilla(w+.32,-16,.3,'+1')
a=pal('no alcanzaba')-.1;corte(S3b,-.2,24,-21);aletazo(S3b+.27,-16,.2,'',2);aplasta21(S3b+.6,-14,.2,'cae el trece',1.);metal19(a-.1,-15,.1,'se empareja');bien(a,-13)
# 5 tu tambien; perdonas, escribes; por miedo
w=pal('das trece')-.1;corte(C('e'),.2,30,-21);acorde(C('e')+.1,S4b-C('e')-.2,-16,(57,60,64,69),42,2300);lat(w,-11,'tu corazón');pop(w,-14,.9,'13')
corte(S4b,-.2,32,-22);D=(S4c-S4b)/7.6
[let(S4b+.05+D*i,-15,'mensaje tras mensaje' if i==0 else '',.1) for i in range(7)]
w=pal('se vaya')-.12;corte(S4c,.2,34,-22);viento10(S4c,C('f'),-22,7,'la puerta abierta');pasos(S4c+.2,C('f')-.3,.42,-17,.1,.5,'se va',3);triste(w+.1,1.,-18)
# 6 quien te quiere, con doce
corte(C('f'),.2,40,-21);acorde(C('f')+.1,S5b-C('f')-.1,-14,(60,64,67,72),42,2600);pop(pal('te quiere')-.05,-14,.8,'QUIEN TE QUIERE')
w=pal('le alcanza')-.12;corte(S5b,-.2,42,-21);acorde(S5b+.1,C('g')-S5b-.15,-13,(60,64,67,72,76),29,2800);abrazo(S5b+.3,-15,'abrazo');bien(w,-13);amores(w+.1,4,-18)
# 7 a esa persona
corte(C('g'),0,56,-22);envia(C('g')+.35,pal('a esa persona…')+.5);notif(S6b+.1,-14);brilla(pal('número trece')-.05,-15,.3,'pan n.º 13')
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2)
