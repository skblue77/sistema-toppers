"""Efectos y mezcla de CRISTIANO (corto de 30 s).  python cris_efectos.py carpeta_con_musica_y_voz salida"""
from tanda16 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/cris.js
# 1 de nino pedia las hamburguesas que sobraban
z=pal('de niño,')-.12;q=pal('pedía')-.12;g=pal('que sobraban?')-.15;golpe(0,-14,nombre='arranque');publico(0,q,-23,1,'estadio');corte(z,.2,3,-20);pasos(z+.05,z+.5,.14,-16,-.7,-.3,'el niño');corte(q,-.2,5,-20);noche(q,cor('b'),-31,2);bip(q+.2,-20,.3,'mostrador');toque(q+.45,-19,.3,.8);aire(g+.15,.35,-17,400,1900,-.1,4,'se la da');alegre(g+.4,-18);mord(g+.75,-17,-.3)
# 2 ya famoso, quiso encontrarlas
k=pal('quiso encontrar')-.12;corte(cor('b'),.2,8,-20);[tic(cor('b')+.12+.21*i,-15,.8+.1*i,.4*(-1)**i) for i in range(4)];publico(cor('b'),k,-26,2,'fama');corte(k,-.2,10,-20);bur(k+.1,-17,.2);pop(k+.35,-14,.9,'¿dónde están?');acorde(k+.3,max(.8,cor('c')-k-.4),-21,(57,60,64,69),25,2300)
# 3 en negro
arranque_negro()
# 4 sin voz: la senora le da el lonche; ya grande lo recuerda, vuelve y la abraza
w=A1-S4;corte(S4,.2,20,-20);publico(S4,A1,-32,5,'comedor');loza(S4+.12,-22,.4);aire(S4+w*.5,.35,-17,400,1900,0,4,'el lonche');alegre(S4+w*.65,-17)
w=A2-A1;corte(A1,-.2,22,-21);teclas(A1+.08,5,-21,.12,'oficina');arruga(A1+w*.3,-17,.2,'la bolsita',3,5);bur(A1+w*.42,-17,.2);acorde(A1+w*.45,w*.55,-19,(60,64,67,71),25,2400)
w=A3-A2;corte(A2,.2,24,-20);publico(A2,A3,-32,6);pasos(A2,A2+w*.4,.19,-15,-.7,-.2,'vuelve');pop(A2+w*.47,-15,1.2,'se sorprende');lat(A2+w*.6,-12);brilla(A2+w*.55,-19)
w=A4-A3;corte(A3,-.2,28,-20);abrazo(A3+w*.12);acorde(A3+w*.15,w*.8,-16,(60,64,67,72,76),29,2800);amores(A3+w*.42,4,-19)
corte(A4,.2,34,-19);publico(A4,CORTE,-25,7);golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
