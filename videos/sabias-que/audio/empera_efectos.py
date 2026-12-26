"""Efectos y mezcla de LOS PINGÜINOS EMPERADOR (corto de 30 s).  python empera_efectos.py carpeta_con_musica_y_voz salida"""
from tanda20 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/empera.js
# 1 se turnan para aguantar el frio
z=pal('se turnan')-.14;golpe(0,-15,nombre='arranque');nieve12(0,z,-19,1,'ventisca');gaviota(.35,-20,-.3,'pingüinos',2,.7);corte(z,.2,3,-20);nieve12(z,cor('b'),-24,2,'');pasos(z+.1,cor('b')-.1,.2,-15,-.4,.4,'cambian de lugar');brilla(z+.25,-16,.2,'se turnan')
# 2 pasito a pasito; a todos les toca
y=pal('Y así,')-.12;corte(cor('b'),-.2,8,-22);nieve12(cor('b'),y,-25,3,'');pasos(cor('b')+.05,y-.05,.333,-12,-.2,.2,'pasito a pasito',2);corte(y,.2,10,-22);abrazo(y+.35,-15,'el calor');amores(y+.7,5,-17,76);acorde(y+.1,cor('c')-y-.2,-18,(57,60,64,69),41,2000)
# 3 en negro
arranque_negro()
# 4 sin voz: cuidar a la abuela por turnos
w=A1-S4;corte(S4,.2,20,-21);maquina(S4+.1,A1,.95,-22,.3);tictac(S4+.05,A1,.5,-22);aire(S4+w*.4,.5,-19,300,1500,-.2,3,'cabecea')
w=A2-A1;corte(A1,-.2,22,-22);maquina(A1+.1,A2,.95,-24,.3,'');pasos(A1+.05,A1+w*.5,.28,-14,-.4,-.1,'llega su mamá');pop(A1+w*.4,-12,.9,'me toca a mí');acorde(A1+w*.4,w*.55,-19,(57,60,64,69),42,1900)
w=A3-A2;corte(A2,.2,24,-22);noche(A2,A3,-26,3);roce(A2+w*.15,.4,-15,300,2400,0,4,'lo tapan');ronca(A2+w*.4,-16,0,'duerme');ronca(A2+w*.75,-18,0,'')
w=A4-A3;corte(A3,-.2,28,-21);campo(A3,A4,-28,.4);risas(A3+w*.1,-15,'todos juntos');acorde(A3+.05,w*.95,-14,(60,64,67,72,76),29,2800);amores(A3+w*.3,5,-17,76)
corte(A4,.2,34,-20);nieve12(A4,CORTE,-22,5,'');lat(A4+.65,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
