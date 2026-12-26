"""Efectos y mezcla de MICHAEL JORDAN (corto de 30 s).  python jordan_efectos.py carpeta_con_musica_y_voz salida"""
from tanda18 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/jordan.js
# 1 el que volaba no quedo en el primer equipo
z=pal('no quedó')-.12;golpe(0,-15,nombre='arranque');publico(0,z,-21,1,'el público');tenis18(.12,-17,-.2);aire(.15,max(.5,z-.35),-15,400,2400,-.2,3,'vuela');foto(.5,-17,.4,'fotos');foto(.85,-19,-.4,'');corte(z,.2,3,-20);golpe(z+.1,-9,nombre='no quedó');mal(z+.25,-15);dribla(z+.5,z+1.5,.3,-15,.4,'el balón se aleja');triste(z+1.,.9,-20)
# 2 busco su nombre en la lista
y=pal('Y no estaba.')-.12;corte(cor('b'),-.2,8,-21);n=max(4,int((y-cor('b')-.2)/.22));[tic(cor('b')+.12+.22*i,-14,1+.04*i,.2) for i in range(n)];roce(cor('b')+.1,.5,-19,1200,6000,.2,8,'busca su nombre');lat(y-.5,-13);corte(y,.2,10,-20);vacio(y,cor('c')-.02,-24);golpe(y+.05,-11);gotas(y+.3,3,-15,0,.3,'')
# 3 en negro
arranque_negro()
# 4 sin voz: no lo eligen; entrena solo; la mete; ahora lo levantan
w=A1-S4;corte(S4,.2,20,-20);dribla(S4+.05,S4+w*.4,.26,-15,.5);pop(S4+w*.18,-12,.7,'tú no');risas(S4+w*.5,-17,'se van',.5);pasos(S4+w*.45,A1,.2,-15,.2,.8)
w=A2-A1;corte(A1,-.2,22,-22);noche(A1,A2,-28,3);lluvia11(A1,A2,-24,3);dribla(A1+.03,A2-.03,.417,-9,.2,'entrena de noche');[tenis18(A1+w*(.2+.3*i),-20,-.1,i,'') for i in range(3)];[tic(A1+w*i/14,-18,1.1,.3) for i in range(14)]
w=A3-A2;corte(A2,.2,24,-20);tenis18(A2+.05,-17);aire(A2+w*.12,w*.42,-15,500,2200,-.2,4,'tiro');red(A2+w*.55,-9,.3);dribla(A2+w*.85,A3,.2,-13,.3,'');publico(A2+w*.55,A3,-19,4,'¡adentro!');alegre(A2+w*.6,-14)
w=A4-A3;corte(A3,-.2,28,-20);publico(A3,A4,-15,5,'lo levantan');aplausos(A3,A4,-18,'',6);acorde(A3+.05,w*.95,-15,(55,60,64,67,72,76),29,3000);brilla(A3+w*.3,-15,.3,'la copa')
corte(A4,.2,34,-19);vacio(A4,CORTE,-28);dribla(A4+.05,A4+.6,.26,-14,0,'');lat(A4+.65,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
