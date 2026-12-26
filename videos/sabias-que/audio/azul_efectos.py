"""Efectos y mezcla de LA BALLENA AZUL (corto de 30 s).  python azul_efectos.py carpeta_con_musica_y_voz salida"""
from tanda21 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/azul.js
# 1 dos latidos por minuto
z=pal('el corazón')-.14;golpe(0,-15,nombre='arranque');fondo_mar(0,cor('b'),-24,1,'bajo el mar');burbuja21(.1,z,-19,6);ballena(.35,-13,.1,1.,'ballena');corte(z,.2,3,-22);lat(z+.25,-7,'latido');lat(pal('solo dos')+.05,-7);lat(cor('b')-.55,-9)
# 2 baja a lo mas hondo; se calma
y=pal('Se calma…')-.14;corte(cor('b'),-.2,8,-22);fondo_mar(cor('b'),cor('c'),-22,3);burbuja21(cor('b')+.05,y,-18,8,'baja',2);tono(cor('b')+.1,1.2,300,120,-20,.3,'más hondo');corte(y,.2,10,-23);lat(y+.35,-9);ballena(y+.7,-17,-.2,.8,'');acorde(y+.2,cor('c')-y-.3,-18,(50,57,60,64),41,1900)
# 3 en negro
arranque_negro()
# 4 sin voz: todo encima; se acelera y respira; una a la vez; sale
w=A1-S4;corte(S4,.2,20,-20);[notif(S4+w*(.08+.17*i),-14-(i%2),.3*(-1)**i,i%2,'mensajes' if i==0 else '') for i in range(5)];temblor13(S4+.05,A1,-22,'',2)
w=A2-A1;corte(A1,-.2,22,-22);latidos(A1+.05,A1+w*.5,.34,-10,'el corazón a mil');respi(A1+w*.5,-13,0,w*.45,'respira');lat(A1+w*.75,-10)
w=A3-A2;corte(A2,.2,24,-22);[(lapiz(A2+w*(.18+.26*i),A2+w*(.27+.26*i),-16,'una a la vez' if i==0 else '',i),brilla(A2+w*(.29+.26*i),-17,.2)) for i in range(3)];acorde(A2+.1,w*.85,-19,(57,60,64,69),43,2100)
w=A4-A3;corte(A3,-.2,28,-20);olas(A3,A4,-20,3,'sale a la orilla');gaviota(A3+w*.25,-17,.3);acorde(A3+.05,w*.95,-13,(60,64,67,72,76),29,3000);brilla(A3+w*.3,-14,.2)
corte(A4,.2,34,-20);fondo_mar(A4,CORTE,-23,5);lat(A4+.65,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
