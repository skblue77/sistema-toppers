"""Efectos y mezcla de EL OSITO DE AGUA (corto de 30 s).  python tardi_efectos.py carpeta_con_musica_y_voz salida"""
from tanda14 import *
A1,A2,A3,A4=PARTES(.2,.44,.64,.87)     # las mismas partes que motor/tardi.js
# 1 sobrevive hasta en el espacio
q=pal('que sobrevive')-.12;z=pal('hasta en')-.12;golpe(0,-15,nombre='arranque');fondo_mar(0,q,-29,1,'gota de agua');[bolita(.3+.24*i,-19,1+.1*(i%3),.2*(-1)**i) for i in range(int((q-.3)/.24))];corte(q,.2,3,-20);golpe(q+.15,-13,nombre='aguanta');alegre(q+.3,-19);corte(z,-.2,5,-20);vacio(z,cor('b')-.05,-24,(40,47,52));brilla(z+.4,-18,.2,'espacio')
# 2 se pone feo; se hace bolita
e=pal('se hace bolita')-.05;corte(cor('b'),.2,8,-20);temblor13(cor('b')+.1,cor('b')+.75,-17,'se pone feo',1);nieve12(cor('b')+.75,e+.1,-20,2);tono(e,.32,900,260,-14,.3,'se hace bolita');clon(e+.32,-13,1.3,0,'bolita')
# 3 en negro
arranque_negro()
# 4 sin voz: le cae todo encima, se tapa dias, abre la cortina, se levanta
corte(S4,.2,20,-20);w=A1-S4;lluvia11(S4,A1,-27);[golpe(S4+w*(.2*i+.21),-12+i,nombre='le cae encima' if i==0 else '') for i in range(3)]
corte(A1,-.2,22,-21);w=A2-A1;[respi(A1+.1+w*i/3,-18,-.2,.9,'respira' if i==0 else '') for i in range(3)]
for i in range(int(w/.25)):tic(A1+.12+.25*i,-20,1+.12*(i%2),.3*(-1)**i)
corte(A2,.2,24,-20);w=A3-A2;roce(A2+w*.1,.35,-15,900,6500,.4,6,'abre la cortina');acorde(A2+w*.2,w*.8,-18,(60,64,67,72,76),29,3000);roce(A2+w*.45,.3,-18,400,2600,0,8,'se destapa');campo(A2+w*.3,A3,-30,0.75)
corte(A3,-.2,28,-20);campo(A3,A4,-29,1.0);cristal13(A3+.05,6,-19,79,'flores');alegre(A3+(A4-A3)*.35,-17);risas(A3+(A4-A3)*.5,-20)
corte(A4,.2,34,-19);vacio(A4,CORTE-.05,-30);golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
