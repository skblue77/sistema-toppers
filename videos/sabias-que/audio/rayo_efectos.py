"""Efectos y mezcla de EL RAYO (corto de 30 s).  python rayo_efectos.py carpeta_con_musica_y_voz salida"""
from tanda14 import *
A1,A2,A3,A4=PARTES(.22,.4,.64,.87)     # las mismas partes que motor/rayo.js
# 1 es mentira: cae dos veces en el mismo lugar
q=pal('no cae dos veces')-.1;z=pal('en el mismo lugar')-.02;m=pal('es mentira')+.05;golpe(0,-15,nombre='arranque');lluvia11(0,cor('b')-.05,-29);pop(m,-14,1.,'mentira');zap14(q+.2,-11,-.1,'primer rayo',1);zap14(z+.45,-9,.1,'segundo rayo',2)
# 2 mas de veinte al ano
corte(cor('b'),.2,8,-20);lluvia11(cor('b'),cor('c')-.1,-30,1);L=cor('c')-cor('b')
for i in range(int((L-.2)/.54)):zap14(cor('b')+.54*i,-14,.4*(-1)**i,'rayos al edificio' if i==0 else '',i+3,i%2)
sube_num(cor('b')+.35,pal('más de veinte')+.65,12,-20,'veintitrés')
# 3 en negro
arranque_negro()
# 4 sin voz: «ya cambié», le cae el rayo, «¿volvemos?», «no», le cae al lado con paraguas
corte(S4,.2,20,-20);w=A1-S4;pop(S4+w*.1,-15,1.1,'ya cambié');pasos(S4+w*.3,S4+w*.62,.17,-17,-.6,0,'vuelve');amores(S4+w*.55,4,-20);A(norm(filt(rng(981).standard_normal(n_(.9)),35,180))*env(.9,[(0,0),(.4,1),(.9,0)]),S4+w*.6,-17,.3,small=-12,name='trueno lejos')
corte(A1,-.2,22,-21);w=A2-A1;zap14(A1+w*.22,-8,0,'le cae otra vez',9);crac(A1+w*.32,-12,4,'se le rompe');pasos(A1+w*.4,A2-.05,.16,-18,.4,.9)
corte(A2,.2,24,-20);w=A3-A2;lluvia11(A2,A2+w*.62,-28,2);notif(A2+w*.12,-15,.3);notif(A2+w*.3,-15,.3);teclas(A2+w*.5,4,-18,.07,'escribe');pop(A2+w*.64,-12,.8,'no');acorde(A2+w*.66,w*.34,-18,(60,64,67,72,76),29,3000)
corte(A3,-.2,28,-20);w=A4-A3;pasos(A3+.05,A3+w*.4,.16,-16,-.4,.2,'se quita');zap14(A3+w*.55,-12,-.6,'cae donde estaba',12);alegre(A3+w*.7,-17)
corte(A4,.2,34,-19);vacio(A4,CORTE-.05,-30);golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
