"""Efectos y mezcla de NEPTUNO (corto de 30 s).  python neptu_efectos.py carpeta_con_musica_y_voz salida"""
from tanda20 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/neptu.js
# 1 podrian llover diamantes
z=pal('podrían')-.14;golpe(0,-15,nombre='arranque');vacio(0,z,-22,(38,45,50),'espacio');brilla(pal('en Neptuno')+.05,-16,.2,'Neptuno');corte(z,.2,3,-20);viento10(z,cor('b'),-24,2);diamantes(z+.05,cor('b'),-15)
# 2 todo aprieta: el carbono se vuelve diamante
y=pal('que el carbono')-.14;x=pal('se vuelve')-.05;corte(cor('b'),-.2,8,-22);temblor13(cor('b')+.1,y,-17,'aprieta',2);viento10(cor('b')+.1,y,-20,4,'presión');golpe(pal('aprieta')-.05,-11,nombre='¡aprieta!');corte(y,.2,10,-22);temblor13(y,x,-18,'',3);cristal13(x,7,-12,84,'¡diamante!');brilla(x+.1,-11,.2);acorde(x+.05,cor('c')-x-.15,-15,(60,64,67,72,79),41,3200)
# 3 en negro
arranque_negro()
# 4 sin voz: cuentas; dos trabajos; las llaves; su negocio
w=A1-S4;corte(S4,.2,20,-20);[(hoja(S4+w*(.2+.12*i),-13,.2*(i-1),'cuentas' if i==0 else ''),golpe(S4+w*(.32+.12*i),-14)) for i in range(3)];triste(S4+w*.6,.6,-21)
w=A2-A1;corte(A1,-.2,22,-22);noche(A1,A2,-27,3);[golpe(A1+w*.22*i+.08,-10-i*.5,nombre='otra carga' if i==0 else '') for i in range(3)];pasos(A1+.1,A2-.1,.36,-15,-.1,.1,'sigue',3);aire(A1+w*.75,.4,-18,300,1500,0,5,'resopla')
w=A3-A2;corte(A2,.2,24,-22);metal19(A2+w*.15,-14,.1,'las llaves');toque(A2+w*.45,-12,.1,.9,'abre');brilla(A2+w*.6,-13,.2,'mi negocio');acorde(A2+w*.55,w*.42,-17,(60,64,67,72),43,2600)
w=A4-A3;corte(A3,-.2,28,-21);aplausos(A3,A4,-19,'clientes',2);dinero(A3+w*.2,-14,.2,'¡caja!');acorde(A3+.05,w*.95,-14,(60,64,67,72,76),29,2900);diamantes(A3+w*.1,A4-.1,-20,'',5,3)
corte(A4,.2,34,-20);vacio(A4,CORTE,-24);lat(A4+.65,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
