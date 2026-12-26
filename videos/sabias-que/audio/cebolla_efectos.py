"""Efectos y mezcla de LA CEBOLLA (corto de 30 s).  python cebolla_efectos.py carpeta_con_musica_y_voz salida"""
from tanda15 import *
A1,A2,A3,A4=PARTES(.22,.44,.66,.87)     # las mismas partes que motor/cebolla.js
# 1 te hace llorar porque la cortaste
q=pal('te hace llorar')-.1;z=pal('porque')-.05;golpe(0,-15,nombre='arranque');campo(0,q,-31,.5);gemido(q+.1,-15,-.3,1.1,'llora',2);gotas(q+.3,4,-17,-.3,.2,'lágrimas');roce(z+.1,.2,-13,2200,9000,.2,4,'cuchillo');toque(z+.36,-10,.2,.9,'corte',2);gas13(z+.45,cor('b')-.05,-21,'gas')
# 2 asi se defiende
d=pal('Así se defiende')-.12;corte(cor('b'),.2,8,-20);gas13(cor('b'),cor('c')-.1,-18,'se defiende',2);golpe(d+.12,-11);sube(d+.1,.6,-17,200,900,6)
# 3 en negro
arranque_negro()
# 4 sin voz: le grita, le ve las curitas, lo abraza, la cebolla curada
corte(S4,.2,20,-20);w=A1-S4;rugido(S4+w*.15,-13,-.3,.7,'grita');rugido(S4+w*.5,-15,-.3,.6,'',2);golpe(S4+w*.18,-12);gemido(S4+w*.78,-17,.3,1.2,'')
corte(A1,-.2,22,-21);w=A2-A1;pasos(A1,A1+w*.3,.2,-17,.2,.6,'se va');lat(A1+w*.45,-10);brilla(A1+w*.5,-19,0,'curitas');lat(A1+w*.75,-12)
corte(A2,.2,24,-20);abrazo(A2+.05);acorde(A2+.1,A3-A2-.1,-17,(57,60,64,69,72),25,2700)
corte(A3,-.2,28,-20);toque(A3+(A4-A3)*.38,-13,0,1.2,'curita',4);alegre(A3+(A4-A3)*.4,-16);amores(A3+(A4-A3)*.45,4,-20)
corte(A4,.2,34,-19);golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
