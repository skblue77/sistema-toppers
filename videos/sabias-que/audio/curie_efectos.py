"""Efectos y mezcla de MARIE CURIE (corto de 30 s).  python curie_efectos.py carpeta_con_musica_y_voz salida"""
from tanda20 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/curie.js
# 1 sus cuadernos todavia son radiactivos
z=pal('todavía')-.14;golpe(0,-15,nombre='arranque');jalea(.15,-16,.2,'el frasco');jalea(.8,-18,.3,'',1.2);lapiz(pal('los cuadernos'),z-.1,-19,'escribe');corte(z,.2,3,-20);zumbe(z,cor('b'),-20,98);contador(z+.05,cor('b'),-17);golpe(z+.4,-12,nombre='radiactivos')
# 2 cajas de plomo; firmar un permiso
y=pal('Y para verlos')-.14;corte(cor('b'),-.2,8,-22);contador(cor('b')+.05,cor('b')+(y-cor('b'))*.7,-20,12,'',4);madera(cor('b')+(y-cor('b'))*.35,-13,0,.5,'entra a la caja');golpe(cor('b')+(y-cor('b'))*.8,-9,nombre='caja de plomo');metal19(cor('b')+(y-cor('b'))*.82,-18,.1,'');corte(y,.2,10,-22);hoja(y+.15,-13,.2,'el permiso');lapiz(pal('hay que firmar'),pal('hay que firmar')+.9,-13,'firma',2)
# 3 en negro
arranque_negro()
# 4 sin voz: el abuelo hace una banca; se sientan; pasan los anos; los nietos
w=A1-S4;corte(S4,.2,20,-21);campo(S4,A1,-28,.2);martilla([S4+.1+.35*i for i in range(int((w-.1)/.35))],-12,.1,'martilla la banca')
w=A2-A1;corte(A1,-.2,22,-22);campo(A1,A2,-28,.6);pop(A1+.35,-13,.9,'corazón');acorde(A1+.1,w*.85,-17,(57,60,64,69),42,2200);risas(A1+w*.5,-18,'')
w=A3-A2;corte(A2,.2,24,-22);hojas16(A2,A2+w*.34,-18,'otoño',2);nieve12(A2+w*.33,A2+w*.68,-19,3,'invierno');campo(A2+w*.66,A3,-24,.9);pio(A2+w*.75,-15,.3,'primavera');[camp(A2+w*q,m,-16,0,.8) for q,m in((.02,64),(.35,60),(.68,67))]
w=A4-A3;corte(A3,-.2,28,-21);campo(A3,A4,-28,.4);risas(A3+w*.1,-15,'con su hija');acorde(A3+.05,w*.95,-14,(60,64,67,72,76),29,2800);amores(A3+w*.3,5,-17,76)
corte(A4,.2,34,-20);zumbe(A4,CORTE,-24,98,'');lat(A4+.65,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
