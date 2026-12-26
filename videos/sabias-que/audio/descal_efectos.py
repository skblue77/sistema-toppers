"""Efectos y mezcla de ABEBE BIKILA (corto de 30 s).  python descal_efectos.py carpeta_con_musica_y_voz salida"""
from tanda16 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/descal.js
# 1 gano el maraton olimpico descalzo
z=pal('descalzo?')-.14;golpe(0,-15,nombre='arranque');corredores(.05,z-.05,-14);publico(0,z,-28,1,'gente en la calle');viento10(0,z,-28,2);corte(z,.2,3,-20);golpe(z+.05,-9,nombre='descalzo');[guantazo(z+.12+.3*i,-13,.2*(-1)**i,'pies descalzos' if i==0 else '') for i in range(max(2,int((cor('b')-z-.2)/.3)))]
# 2 no habia zapatos que le quedaran; y rompio el record
q=pal('Y rompió')-.12;corte(cor('b'),.2,8,-20);[toque(cor('b')+.15+.32*i,-15,.3*(-1)**i,.5,'zapatos' if i==0 else '',i) for i in range(max(2,int((q-cor('b')-.3)/.32)))];mal(cor('b')+.5,-17);corte(q,-.2,10,-20);golpe(q+.08,-9,nombre='¡récord!');publico(q,cor('c')-.05,-16,3,'lo celebran');alegre(q+.2,-15);roce(q+.1,.3,-16,600,4500,0,3,'la cinta')
# 3 en negro
arranque_negro()
# 4 sin voz: no le alcanza; empieza con carbon; pinta la pared
w=A1-S4;corte(S4,.2,20,-21);publico(S4,A1,-32,5,'calle');respi(S4+.1,-18,0,.7,'suspira');bip(S4+w*.35,-18,.3,'muy caro');triste(S4+w*.45,.9,-21)
w=A2-A1;corte(A1,-.2,22,-21);campo(A1,A2,-32,.4);toque(A1+w*.15,-17,-.1,.5,'recoge un carbón');lapiz(A1+w*.36,A2-.03,-14)
w=A3-A2;corte(A2,.2,24,-21);lapiz(A2+.05,A2+w*.45,-15,'',9);sube(A2+w*.3,w*.6,-17,300,2600,3,0,'aparece el color');fila([A2+w*(.35+.1*i) for i in range(6)],(60,64,67,72,76,79),-15)
w=A4-A3;corte(A3,-.2,28,-20);pasos(A3,A3+w*.35,.14,-17,-.7,.6,'llega la gente');aplausos(A3+w*.25,A4,-16,'aplauden',2);acorde(A3+w*.25,w*.7,-18,(60,64,67,72,76),29,2800);amores(A3+w*.5,4,-20)
corte(A4,.2,34,-19);golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
