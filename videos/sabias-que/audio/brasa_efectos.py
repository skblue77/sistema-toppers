"""Efectos y mezcla de EL PUEBLO QUE SE QUEMA POR DEBAJO.  python brasa_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
from pocos import *
C=lambda k:cor(k)
S1b=pal('Y casi no')-.14;S1c=pal('Y nadie')-.14;S2b=pal('y la carretera')-.14;S2c=pal('Casi toda')-.14;S3b=pal('Y por abajo')-.14;S4b=pal('Dices que')-.14;S5b=pal('un segundo')-.14;S6b=pal('ya lo superó')-.12
golpe(0,-14,nombre='arranque');viento10(0,S1b,-23,2,'el humo');golpe(pal('quemándose')-.1,-11,nombre='QUEMÁNDOSE')
corte(S1b,.2,3);viento10(S1b,C('b'),-27,3);pop(pal('el fuego.')-.4,-14,.8,'¿CUÁL FUEGO?')
w=pal('abajo')-.1;corte(C('b'),-.2,8);roce(w-.15,.6,-14,200,1200,0,4,'baja la tierra');crece(w,.8,-16,0,'las brasas',5)
corte(S1c,.2,10);roce(S1c+.2,.7,-15,1500,6000,0,7,'le echan agua');mal(pal('apagar')-.1,-14,'nadie pudo')
corte(C('c'),.2,14);viento10(C('c'),S2b,-20,6,'sale humo')
corte(S2b,.2,16);crac13(S2b+.35,-10,0,'se raja',3);golpe(S2b+.4,-12,nombre='SE RAJÓ')
corte(S2c,.2,18);pasos(S2c+.1,min(S2c+1.2,C('d')-.2),.32,-19,0,.4,'se van',5);triste(pal('se fue')-.1,.9,-17)
corte(C('d'),-.2,22);campo(C('d'),S3b,-26,4)
w=pal('doscientos')-.12;corte(S3b,.2,24);sube(S3b+.1,max(.4,w-S3b),-18,200,1200,6,0,'baja al carbón');golpe(w,-10,nombre='200 AÑOS MÁS')
corte(C('e'),.2,30);pop(C('e')+.05,-13,.9,'TÚ')
corte(S4b,-.2,32);crece(pal('sonríes')-.05,.7,-15,0,'por dentro',8);toque(pal('ya se apagó')-.1,-14,0,1.,'ya se apagó',2)
corte(C('f'),.2,40);let(pal('su nombre')-.12,-14,'el nombre')
w=pal('sale humo')-.15;corte(S5b,-.2,42);tictac(S5b+.05,w-.1,.3,-17,0,'un segundo');roce(w,.8,-11,1500,7000,0,9,'¡sale humo!')
corte(C('g'),0,56);envia(C('g')+.3,pal('a tu amigo')+.8);pop(pal('todavía')-.0,-14,.8,'SÍ, AJÁ')
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2)
