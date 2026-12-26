"""Efectos y mezcla de EL PUÑETAZO (corto de 30 s).  python puno_efectos.py carpeta_con_musica_y_voz salida"""
from tanda11 import *
A1,A2,A3,A4=PARTES(.2,.36,.58,.86)     # las mismas partes que motor/puno.js
def pum(t,g=-9,p=.2,n=''):A(B('q_golpebox'),t,g,p,small=-9,name=n);golpe(t,g-3)
# 1 pulpos que le pegan a los peces
q=pal('les pegan');z=pal('sin razón?');golpe(0,-15,nombre='arranque');fondo_mar(0,cor('b'),-31,1,'bajo el agua');glup(.4,-15,-.2,.9);glup(.75,-17,.3,1.2);pum(q,-10,.3,'puñetazo');aire(q+.05,.4,-17,900,2600,.5,4,'sale volando');mal(z+.1,-18,'sin razón')
# 2 cazando juntos, y de repente
c_=pal('cazando juntos…');u=pal('un puñetazo.');corte(cor('b'),.2,8,-20);fondo_mar(cor('b'),cor('c'),-31,2);alegre(c_,-19,'juntos');sube(u-.7,.65,-20,250,1400,11);pum(u,-9,.3,'¡pum!');glup(u+.35,-15,.4,1.3)
# 3 en negro
arranque_negro()
# 4 sin voz: el jefe le grita, llega a casa, le grita a su mama, y vuelve a pedir perdon
corte(S4,.2,20,-20);w=A1-S4;[mal(S4+w*(.15+.25*i),-14+.5*i,'el jefe le grita' if i==0 else '') for i in range(3)];golpe(S4+w*.75,-14)
corte(A1,-.2,24,-20);A(tomar('q_puerta',0,.6,1.),A1+.05,-13,-.3,small=-11,name='llega a casa');pop(A1+.17,-16,1.2,'¿cómo te fue?');alegre(A1+.25,-21);amb('q_hornilla',A1,A2,-33,200,6000,0.,'la cocina')
corte(A2,.2,26,-20);pum(A2+.12,-10,0,'¡déjame!');A(sub(.6,120,42,.02,.2,1.5,.3),A2+.14,-11,small=-11);w=A3-A2;vacio(A2+w*.3,A3,-30,(38,45,50),'silencio');triste(A2+w*.4,1.,-19);lat(A2+w*.75,-13)
corte(A3,-.2,30,-20);w=A4-A3;[toque(A3+w*.34+.18*i,-19,-.4+.12*i,.8,'vuelve' if i==0 else '',i) for i in range(5)];pop(A3+w*.56,-16,.9,'perdón');acorde(A3+w*.62,w*.42,-17,(60,64,67,72,76),32,3000,'lo abraza');lat(A3+w*.74,-12);amores(A3+w*.74,3,-21,76)
corte(A4,.2,34,-19);fondo_mar(A4,CORTE,-32,4);glup(A4+.15,-17);lat(A4+.6,-10);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
