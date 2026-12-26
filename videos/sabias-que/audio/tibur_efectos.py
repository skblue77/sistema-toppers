"""Efectos y mezcla de TIBURONES Y ÁRBOLES (corto de 30 s).  python tibur_efectos.py carpeta_con_musica_y_voz salida"""
from tanda19 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/tibur.js
# 1 la familia del tiburon es mas vieja que los arboles
z=pal('es más vieja')-.12;golpe(0,-15,nombre='arranque');fondo_mar(0,z,-24,1,'bajo el mar');bur(.25,-15,.3,.1,.9);viaja(.1,1.2,-17,160,320,-.6,.2,'llega el tiburón');corte(z,.2,3,-20);olas(z,cor('b'),-24,2,'olas');crece(z+.35,.7,-14,.3,'sale un árbol');alegre(z+.9,-17)
# 2 en la tierra no habia ni un bosque
y=pal('en la tierra')-.12;corte(cor('b'),-.2,8,-21);fondo_mar(cor('b'),y,-25,3);[bur(cor('b')+.3+.5*i,-16-i,.3*(-1)**i,.1,.7) for i in range(3)];corte(y,.2,10,-20);viento10(y,cor('c')-.02,-19,2,'tierra pelada');pop(pal('ni un bosque.')-.05,-12,.7);triste(pal('ni un bosque.')+.2,.7,-20)
# 3 en negro
arranque_negro()
# 4 sin voz: va de ultimo; sigue solo de noche; se van todos; llega
w=A1-S4;corte(S4,.2,20,-20);brazadas(S4+.05,A1,.3,-14,'todos nadan');pop(S4+.25,-13,.7,'último');silbato(S4+.05,.35,-20,.2)
w=A2-A1;corte(A1,-.2,22,-22);noche(A1,A2,-29,3);brazadas(A1+.05,A2,.46,-12,'nada solo');sube_num(A1+.1,A2-.1,14,-19,'vueltas')
w=A3-A2;corte(A2,.2,24,-20);lluvia11(A2,A3,-21,3);pop(A2+w*.1,-13,.9,'ya vámonos');pasos(A2+w*.3,A3,.3,-17,.2,.8,'se van');brazadas(A2+w*.1,A3,.46,-14,'')
w=A4-A3;corte(A3,-.2,28,-20);publico(A3,A4,-15,5,'¡llegó!');aplausos(A3,A4,-18,'',6);acorde(A3+.05,w*.95,-15,(55,60,64,67,72,76),29,3000);brilla(A3+w*.3,-15,.3)
corte(A4,.2,34,-19);fondo_mar(A4,CORTE,-26,7);bur(A4+.1,-15,.2,.1,.8);lat(A4+.65,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
