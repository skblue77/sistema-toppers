"""Efectos y mezcla de LA GUERRA MAS CORTA (corto de 30 s).  python guerra_efectos.py carpeta_con_musica_y_voz salida"""
from tanda17 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/guerra.js
# 1 los dos bandos; duro menos de una hora
z=pal('duró menos')-.12;golpe(0,-13,nombre='arranque');[golpe(.35+.32*i,-15,nombre='tambor' if i==0 else '') for i in range(max(2,int((z-.5)/.32)))];corte(z,.2,3,-20);tictac(z+.1,cor('b')-.1,.28,-12);camp(z+.5,84,-15,.2,.8)
# 2 a las nueve; a las diez ya habia paz
q=pal('Y a las diez…')-.12;p=pal('ya había paz.')-.12;corte(cor('b'),.2,8,-20);canonazo(cor('b')+.15,-9,-.3);canonazo(cor('b')+.7,-11,.3,'');temblor13(cor('b')+.2,q-.05,-24,'',2);corte(q,-.2,10,-20);tictac(q+.08,p-.05,.2,-14);camp(p-.02,79,-13,0,1.4,'las diez');corte(p,.2,12,-21);campo(p,cor('c')-.05,-28,.4);acorde(p+.1,max(.7,cor('c')-p-.2),-17,(60,64,67,72),21,2700)
# 3 en negro
arranque_negro()
# 4 sin voz: anos sin hablarse; escribe y borra; por fin lo manda; se abrazan
w=A1-S4;corte(S4,.2,20,-20);sube_num(S4+.1,S4+w*.85,8,-18,'los años');[golpe(S4+w*(.1+.25*i),-17) for i in range(4)];triste(S4+w*.5,.9,-20)
w=A2-A1;corte(A1,-.2,22,-21);noche(A1,A2,-33,3);teclas(A1+w*.08,8,-16,w*.04,'escribe');teclas(A1+w*.55,8,-18,w*.037,'borra');respi(A1+w*.88,-19)
w=A3-A2;corte(A2,.2,24,-20);pop(A2+w*.2,-11,1.3,'enviado');notif(A2+w*.52,-10,.2,0,'le llega');lat(A2+w*.68,-10)
w=A4-A3;corte(A3,-.2,28,-19);campo(A3,A4,-29,.1);corredores(A3+.02,A3+w*.38,-14,'corren',-.7,.2);abrazo(A3+w*.4,-13,'se abrazan');acorde(A3+w*.38,w*.6,-15,(60,64,67,72,76),29,3000);amores(A3+w*.6,4,-20)
corte(A4,.2,34,-19);viento10(A4,CORTE,-28,3);golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
