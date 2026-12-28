"""Efectos y mezcla de LA REBANADA QUE GUARDAS (la vasilopita).  python rebana_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
from pocos import *
C=lambda k:cor(k)
S1b=pal('Es un pastel')-.14;S1c=pal('Y al que')-.14;S2b=pal('es para la')-.5;S3b=pal('el que está lejos')-.3;S4b=pal('Por alguien')-.14;S4c=pal('dejas de')-.14;S5b=pal('Pero este')-.14;S6b=pal('y todavía')-.12
# 1 cohetes; el cuchillo parte el 2027; la moneda
w=pal('se parte')-.1;fiesta22(0,S1b,-20,'año nuevo en Grecia',4,1.5);golpe(0,-15,nombre='arranque');pop(.15,-15,.8,'');metal19(max(.5,w-.35),-16,.1,'el cuchillo');roce(w,.22,-14,900,5000,0,3,'corta');aplasta21(w+.2,-11,0,'¡zas!',.8);loza(w+.24,-15,0,'el plato',2)
w=pal('una moneda')-.12;corte(S1b,.2,3,-21);jalea(S1b+.2,-16,0,'el pastel',1.);monedita(w,-11,.1,91,'la moneda');brilla(w+.1,-14,.2,'');pop(w,-14,.9,'')
# 2 para cada quien; la suerte
corte(C('b'),-.2,8,-21);gente22(C('b'),S1c,-24,'la familia',3);[loza(C('b')+.5+.32*i,-14,-.45+.3*i,'los platos' if i==0 else '',i+4) for i in range(4)];pop(pal('para cada quien')-.1,-14,.8,'PARA CADA QUIEN')
a=pal('sale la moneda')-.05;s=pal('la suerte')-.1;corte(S1c,.2,10,-21);monedita(a,-11,0,91,'¡le salió!');sube(a,.4,-18,500,3000,3,0,'');brilla(a+.35,-14,.2,'');golpe(s,-11,nombre='¡LA SUERTE!');jiji(s+.1,-15,0,'se ríe',1.3);acorde(s,C('c')-s-.1,-14,(60,64,67,72,76),42,2900);revienta(s+.35,-16,.4,1.,'cohete',3)
# 3 el que no esta; para la casa
w=pal('no está')-.1;corte(C('c'),.2,14,-21);acorde(C('c')+.1,S2b-C('c')-.2,-17,(57,60,64,69),42,2100);tictac(C('c')+.1,S2b,.5,-20,.4,'el reloj');triste(w,.9,-18)
w=pal('para la casa')-.12;corte(S2b,-.2,18,-21);loza(S2b+.25,-13,0,'una rebanada',9);pop(w,-13,.9,'PARA LA CASA');madera(w+.05,-14,-.1,1.1,'la casa salta',3);madera(w+.45,-17,.1,1.2,'',4);brilla(w+.1,-17,.2,'')
# 4 guardan otra; el que esta lejos
w=pal('guardan')-.1;corte(C('d'),.2,22,-21);campo(C('d'),S3b,-32,2);loza(w+.5,-12,.3,'la tapa de vidrio',12);camp(w+.55,91,-17,.3,1.2,'');acorde(w+.6,max(.4,S3b-w-.65),-17,(60,64,67),42,2200)
corte(S3b,-.2,24,-22);viento10(S3b,C('e'),-20,5,'la nieve, lejos');notif(S3b+.35,-15,.1);triste(pal('está lejos')+.1,1.,-18)
# 5 tu tambien; ya no viene; la tuya
corte(C('e'),.2,30,-21);loza(C('e')+.1,-14,.3,'tú guardas una',15);lat(C('e')+.5,-11,'tu corazón');lat(C('e')+1.1,-12)
w=pal('ya no viene')-.12;corte(S4b,-.2,32,-22);tictac(S4b+.05,S4c,.35,-14,-.3,'pasa el tiempo');golpe(w,-14);triste(w+.1,.9,-18)
w=pal('la tuya')-.12;corte(S4c,.2,34,-21);respi(S4c+.2,-17,0,1.,'suspira');acorde(S4c+.1,C('f')-S4c-.2,-17,(57,60,64),42,1900);pop(w,-13,.7,'¿Y LA TUYA?')
# 6 su lugar, si; la moneda en tu plato
corte(C('f'),.2,40,-21);roce(S5b-1.0,.6,-16,400,2200,.3,4,'le hace lugar');acorde(C('f')+.1,S5b-C('f')-.1,-16,(60,64,67,72),42,2400);pop(pal('su lugar')-.1,-14,.8,'SU LUGAR, SÍ')
w=pal('puede estar')-.1;v=pal('en tu plato')-.12;corte(S5b,-.2,42,-21);sube(S5b+.3,max(.4,w-S5b-.2),-18,400,2600,6,0,'');monedita(w+.15,-11,.2,91,'¡la moneda!');brilla(w+.3,-13,.2,'');acorde(w+.1,C('g')-w-.15,-13,(60,64,67,72,76),29,2900);golpe(v,-10,nombre='EN TU PLATO')
# 7 a quien esta lejos
corte(C('g'),0,56,-22);envia(C('g')+.3,pal('a quien está lejos…')+.5);notif(S6b+.1,-14);q=pal('en tu mesa');brilla(q-.4,-15,.3,'sigue aquí');lat(q,-12)
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2)
