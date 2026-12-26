"""Efectos y mezcla de UN DIA EN VENUS (corto de 30 s).  python venus_efectos.py carpeta_con_musica_y_voz salida"""
from tanda17 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/venus.js
# 1 un dia dura mas que un ano
z=pal('un día')-.12;q=pal('dura más que')-.12;golpe(0,-15,nombre='arranque');vacio(0,cor('b')-.05,-28);brilla(.6,-19,.2,'Venus');corte(z,.2,3,-21);pop(z+.1,-14,1.2,'un día');sube_num(q+.05,q+.8,14,-18,'crece');golpe(q+.85,-11);triste(q+.95,.7,-22)
# 2 gira lento; primero termina la vuelta al sol
r=pal('que primero termina')-.12;corte(cor('b'),.2,8,-21);vacio(cor('b'),cor('c')-.05,-28,(36,43,48));tono(cor('b')+.1,max(.6,r-cor('b')-.2),110,98,-17,.6,'gira lento');corte(r,-.2,10,-21);viaja(r+.05,max(.7,cor('c')-r-.5),-17,300,1500,-.6,.6,'da la vuelta al sol');camp(cor('c')-.35,88,-14,.4,.7,'un año')
# 3 en negro
arranque_negro()
# 4 sin voz: un dia que no se acaba; de noche tampoco; amanece; y ya es otro dia
w=A1-S4;corte(S4,.2,20,-20);tictac(S4+.05,A1-.05,.42,-13);[hoja(S4+w*(.2+.2*i),-19,.4) for i in range(3)];triste(S4+w*.5,.9,-20)
w=A2-A1;corte(A1,-.2,22,-21);noche(A1,A2,-31,3);tictac(A1+.05,A2-.05,.62,-15,-.3,'');respi(A1+w*.3,-17,0,.9,'no duerme')
w=A3-A2;corte(A2,.2,24,-21);sube(A2+.05,w*.7,-20,260,1500,24,0,'amanece');campo(A2+w*.3,A3,-26,.8);acorde(A2+w*.25,w*.7,-16,(60,64,67,72),25,2700)
w=A4-A3;corte(A3,-.2,28,-20);campo(A3,A4,-29,.2);alegre(A3+w*.1,-16);risas(A3+w*.35,-18,'con amigos',-.2);amores(A3+w*.6,4,-20)
corte(A4,.2,34,-19);vacio(A4,CORTE,-29);golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
