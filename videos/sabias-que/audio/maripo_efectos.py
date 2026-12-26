"""Efectos y mezcla de LA MARIPOSA (corto de 30 s).  python maripo_efectos.py carpeta_con_musica_y_voz salida"""
from tanda16 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/maripo.js
# 1 beben lagrimas de tortuga
z=pal('que beben')-.12;q=pal('lágrimas de tortuga?')-.1;golpe(0,-15,nombre='arranque');campo(0,cor('b'),-26,.3);aleteo9(.05,z,18,-20,0,1,'mariposa');corte(z,.2,3,-20);aleteo9(z,z+.42,30,-19,-.3,2);olas(z,cor('b'),-29,2,'río');gotas(q+.1,3,-15,.1,.3,'lágrimas');glup(q+.8,-17,-.1,1.6,'bebe')
# 2 buscan la sal; en las flores no hay
k=pal('porque en las')-.12;x=pal('no hay.')-.1;corte(cor('b'),.2,8,-20);campo(cor('b'),cor('c'),-29,.5);aleteo9(cor('b'),k,14,-23,0,3);pop(cor('b')+.1,-15,1.1,'la sal');[roce(cor('b')+.35+.2*i,.1,-18,3000,9500,.2,i,'salero' if i==0 else '') for i in range(3)];corte(k,-.2,10,-20);aleteo9(k,k+.45,24,-20,-.2,4);glup(k+.45,-18,0,1.3);mal(x+.05,-15,'no hay')
# 3 en negro
arranque_negro()
# 4 sin voz: llora sobre la maceta, brota, jardin, la regala
w=A1-S4;corte(S4,.2,20,-21);lluvia11(S4,A1,-24,1.);gotas(S4+.15,4,-14,.2,w*.2,'llora');triste(S4+w*.3,1.,-21)
w=A2-A1;corte(A1,-.2,22,-22);lluvia11(A1,A1+w*.45,-28,2.);crece(A1+w*.22,w*.6,-15,.2,'brota');brilla(A1+w*.82,-15,.2,'la flor')
w=A3-A2;corte(A2,.2,24,-21);campo(A2,A3,-25,.6);roce(A2+.05,w*.9,-22,1800,7500,.3,7,'riega');fila([A2+w*(.08+.11*i) for i in range(6)],(60,64,67,72,76,79),-15,'florecen');aleteo9(A2+w*.4,A3,18,-23,.5,5)
w=A4-A3;corte(A3,-.2,28,-21);campo(A3,A4,-26,.8);aire(A3+w*.45,.35,-18,400,1900,.1,4,'le da la flor');alegre(A3+w*.58,-15);acorde(A3+w*.4,w*.58,-18,(60,64,67,72,76),29,2800);aleteo9(A3,A4,15,-26,-.2,6)
corte(A4,.2,34,-19);aleteo9(A4,CORTE-.1,16,-22,0,7);golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
