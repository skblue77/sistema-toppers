"""Efectos y mezcla de EL ARBOL DUENO DE SI MISMO (corto de 30 s).  python dueno_efectos.py carpeta_con_musica_y_voz salida"""
from tanda17 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/dueno.js
# 1 un arbol que es dueno de si mismo
z=pal('que es')-.12;golpe(0,-15,nombre='arranque');campo(0,z,-28,.3);hojas16(.2,z,-24,'sus hojas');corte(z,.2,3,-20);hoja(z+.08,-13,.3,'su papel');golpe(z+.35,-11,nombre='sello');alegre(z+.5,-17)
# 2 un senor lo queria tanto que se lo regalo a el
q=pal('se lo regaló')-.15;corte(cor('b'),.2,8,-21);campo(cor('b'),cor('c')-.05,-30,.6);pasos(cor('b')+.05,cor('b')+.65,.17,-15,-.7,-.3,'se acerca');lat(cor('b')+.9,-12);corte(q,-.2,10,-21);hoja(q+.1,-12,.1,'se lo da');brilla(q+.45,-15,.2);acorde(q+.3,max(.7,cor('c')-q-.4),-18,(60,64,67,72),21,2600)
# 3 en negro
arranque_negro()
# 4 sin voz: todos opinan; hace fila por un permiso; lo rompe y firma el; se va contento
w=A1-S4;corte(S4,.2,20,-20);publico(S4,A1,-24,4,'todos opinan');[mal(S4+w*(.2+.3*i),-20) for i in range(2)];triste(S4+w*.55,.8,-21)
w=A2-A1;corte(A1,-.2,22,-20);let(A1+w*.12,-16,'la ventanilla');let(A1+w*.2,-17);golpe(A1+w*.55,-7,nombre='¡sello!');mal(A1+w*.6,-15,'negado')
w=A3-A2;corte(A2,.2,24,-20);rompe(A2+w*.12,-10);corte(A2+w*.42,.1,26,-19);lapiz(A2+w*.55,A2+w*.85,-15,'firma él');camp(A2+w*.88,88,-14,.2,.8,'listo')
w=A4-A3;corte(A3,-.2,28,-19);campo(A3,A4,-27,.1);pasos(A3+.03,A4-.05,.19,-15,-.4,.2,'camina feliz');acorde(A3+.1,w*.85,-15,(60,64,67,72,76),29,3000);alegre(A3+w*.4,-16)
corte(A4,.2,34,-19);hojas16(A4,CORTE-.2,-24,'',5);golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
