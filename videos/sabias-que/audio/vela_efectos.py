"""Efectos y mezcla de EL PATO QUE VIGILA (corto de 30 s).  python vela_efectos.py carpeta_con_musica_y_voz salida"""
from tanda21 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/vela.js
# 1 el pato de la orilla, con un ojo abierto
z=pal('duerme con')-.14;golpe(0,-15,nombre='arranque');noche(0,cor('b'),-22,1,'el lago de noche');ronca(.45,-19,-.3,'duermen',1.5);cuac(pal('el pato')+.15,-12,.3,1.,'el de la orilla');corte(z,.2,3,-22);pop(pal('un ojo')-.05,-12,.8,'un ojo abierto');cuac(pal('un ojo')+.5,-15,0,.8,'')
# 2 mira hacia afuera; los del centro duermen
y=pal('Así los del')-.14;corte(cor('b'),-.2,8,-22);noche(cor('b'),cor('c'),-22,3);roce(cor('b')+.7,.3,-16,700,3600,-.3,2,'¿quién anda ahí?');lat(cor('b')+1.1,-12);corte(y,.2,10,-22);ronca(y+.3,-17,.1,'tranquilos',1.5);ronca(y+1.5,-18,-.2,'',1.7);acorde(y+.1,cor('c')-y-.2,-18,(57,60,64,69),41,2000)
# 3 en negro
arranque_negro()
# 4 sin voz: la fiebre; las 3 de la manana; ahora lo tapa a ella; juntos
w=A1-S4;corte(S4,.2,20,-21);noche(S4,A1,-24,2);tictac(S4+.05,A1,.5,-16,-.3);gotas(S4+w*.35,2,-16,.2,.3,'el paño');triste(S4+w*.5,.7,-21)
w=A2-A1;corte(A1,-.2,22,-22);noche(A1,A2,-24,4);tictac(A1+.05,A1+w*.5,.5,-15,.1,'las 3');madera(A1+w*.5,-12,.4,1.4,'llegó',2);respi(A1+w*.62,-16,-.1,.8,'uf, qué alivio')
w=A3-A2;corte(A2,.2,24,-22);noche(A2,A3,-25,6);ronca(A2+w*.1,-19,-.2,'se durmió',1.4);roce(A2+w*.35,.5,-14,300,1900,-.1,5,'la tapa');acorde(A2+w*.35,w*.6,-17,(57,60,64,69),43,2300)
w=A4-A3;corte(A3,-.2,28,-21);abrazo(A3+w*.15,-14,'abrazo');acorde(A3+.05,w*.95,-13,(60,64,67,72,76),29,2800);amores(A3+w*.3,4,-19)
corte(A4,.2,34,-20);noche(A4,CORTE,-23,8);cuac(A4+.25,-14,0,.8,'');lat(A4+.65,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
