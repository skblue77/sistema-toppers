"""Efectos y mezcla de EL PEZ MAS FEO (corto de 30 s).  python feo_efectos.py carpeta_con_musica_y_voz salida"""
from tanda17 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/feo.js
# 1 en el concurso; y en su mar es otro
z=pal('no es feo?')-.12;golpe(0,-15,nombre='arranque');publico(.05,z-.03,-27,1,'el público');risas(.7,-19,'se ríen',.4);triste(max(.9,z-1.),.8,-22);corte(z,.2,3,-20);fondo_mar(z,cor('b'),-28,1,'el mar');bur(z+.05,-15,.2,.1,.7,'burbujas');alegre(z+.4,-17)
# 2 vive en lo mas hondo; lo sacan y se deforma
q=pal('sacaron…')-.2;d=pal('se deformó.')-.12;fondo_mar(cor('b'),q,-27,2);bur(cor('b')+.3,-19,-.3);corte(q,-.2,9,-20);sube(q+.05,max(.4,d-q-.1),-17,200,1700,9,0,'lo suben');corte(d,.2,11,-20);jalea(d+.04,-11,0,'se deforma',.8);jalea(d+.3,-15,.1,'',.65);triste(d+.5,.8,-20)
# 3 en negro
arranque_negro()
# 4 sin voz: en la oficina no encaja; se va; en la pista de baile brilla
w=A1-S4;corte(S4,.2,20,-20);teclas(S4+.1,6,-22,.12,'la oficina');[mal(S4+w*(.3+.3*i),-20-i,'regaños' if i==0 else '') for i in range(2)];triste(S4+w*.6,.8,-20)
w=A2-A1;corte(A1,-.2,22,-21);madera(A1+w*.06,-14,.4,.7,'abre la puerta');sube(A1+w*.1,w*.4,-23,300,1500,23);pasos(A1+w*.38,A2-.05,.2,-15,-.2,.4,'se va')
corte(A2,.2,24,-19);baile(A2+.04,A4-.05,124,-14);w=A3-A2;alegre(A2+w*.3,-17)
w=A4-A3;corte(A3,-.2,28,-20);publico(A3,A4,-26,4);alegre(A3+w*.2,-16,'',(76,79,84,88));brilla(A3+w*.6,-17,.3)
corte(A4,.2,34,-19);fondo_mar(A4,CORTE,-28,5);bur(A4+.1,-17);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
