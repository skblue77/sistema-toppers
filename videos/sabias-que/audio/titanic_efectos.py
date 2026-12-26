"""Efectos y mezcla de EL TITANIC (corto de 30 s).  python titanic_efectos.py carpeta_con_musica_y_voz salida"""
from tanda12 import *
A1,A2,A3,A4=PARTES(.21,.41,.6,.86)     # las mismas partes que motor/titanic.js
# 1 siguieron tocando mientras se hundia (melodia propia, violin hecho con codigo)
q=pal('siguieron tocando')-.12;z=pal('se hundía?');golpe(0,-15,nombre='arranque');olas(0,cor('b'),-28,1,'el mar de noche');A(barrido(1.2,[(0,98),(1.2,96)],2.,[(0,0),(.1,1),(1.,.9),(1.2,0)],5),.15,-17,-.2,small=-8,name='sirena del barco');corte(q,.2,3,-21);melodia(q+.1,(69,72,71,67,69),(.42,.42,.42,.5,.8),-16,'violín');A(barrido(1.1,[(0,120),(1.1,48)],1.4,[(0,0),(.3,1),(1.1,0)],7),z,-15,0,small=-10,name='se hunde')
# 2 para que los demas no tuvieran miedo
e=pal('no tuvieran miedo.');corte(cor('b'),.2,8,-20);olas(cor('b'),cor('c'),-28,2);melodia(cor('b')+.15,(64,67,72,71,69,67,72),(.45,.45,.6,.4,.4,.5,1.),-17,'violín',.1);acorde(e,cor('c')-e-.1,-21,(48,55,60,64),11,1800)
# 3 en negro
arranque_negro()
# 4 sin voz: sonrie en la fiesta con el agua subiendo, escribe "todo bien", se hunde, y alguien le avienta el salvavidas
corte(S4,.2,20,-20);w=A1-S4;A(tomar('q_risa',0,1.1,1.,150,7000,.02,.3),S4+.15,-19,.2,small=-12,name='fiesta');fondo_mar(S4+w*.3,A1,-27,3,'sube el agua');alegre(S4+.3,-22)
corte(A1,-.2,22,-21);w=A2-A1;notif(A1+.15,-15);teclas(A1+w*.2,6,-17,.09,'sí, súper');pop(A1+w*.42,-15,1.2);fondo_mar(A1,A2,-25,4)
corte(A2,.2,24,-20);w=A3-A2;A(B('q_chapuzon'),A2+.05,-13,0,small=-10,name='se hunde');fondo_mar(A2,A3,-21,5,'bajo el agua');[bur(A2+w*(.15+.2*i),-16-.6*i,.2*(-1)**i) for i in range(4)];lat(A2+w*.5,-12);lat(A2+w*.8,-14)
corte(A3,-.2,28,-19);w=A4-A3;fondo_mar(A3,A3+w*.36,-24,6);roce(A3+w*.02,.35,-15,500,3500,0,33,'una mano');A(B('q_chapuzon'),A3+w*.36,-12,.1,small=-10,name='lo sacan');respi(A3+w*.42,-14,0,1.,'respira');acorde(A3+w*.45,w*.54,-17,(60,64,67,72),35,2900,'no estás solo');olas(A3+w*.36,A4,-27,6)
corte(A4,.2,34,-19);violin(A4+.05,57,.9,-15,0,'última nota');violin(A4+.05,64,.9,-18);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
