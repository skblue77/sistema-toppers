"""Efectos y mezcla de EINSTEIN (corto de 30 s).  python einst_efectos.py carpeta_con_musica_y_voz salida"""
from tanda20 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/einst.js
# 1 es mentira que reprobo matematicas
z=pal('que Einstein')-.12;golpe(0,-15,nombre='arranque');lapiz(.1,z-.1,-18,'tiza en la pizarra');mal(pal('es mentira')-.02,-14,'¡mentira!');corte(z,.2,3,-20);hoja(z+.15,-13,0,'el examen');mal(pal('reprobó')+.02,-16,'cero');roce(pal('reprobó')+.55,.2,-12,600,4200,.1,3,'tachado')
# 2 le ensenan la noticia; a los quince ya sabia calculo
y=pal('antes de los quince')-.14;corte(cor('b'),-.2,8,-22);hoja(cor('b')+.12,-12,-.1,'el periódico');risas(pal('Y dijo que')+.05,-16,'se ríe',.1);corte(y,.2,10,-21);lapiz(y+.1,cor('c')-.2,-17,'escribe la fórmula',2);brilla(pal('dominaba')+.1,-15,.3)
# 3 en negro
arranque_negro()
# 4 sin voz: hablan de el; estudia; pasan los libros; se gradua
w=A1-S4;corte(S4,.2,20,-20);pop(S4+.15,-13,.8,'dicen');pop(S4+.45,-14,.7);triste(S4+w*.5,.7,-20)
w=A2-A1;corte(A1,-.2,22,-22);noche(A1,A2,-26,3,'de noche');tictac(A1+.05,A2,.36,-18);hoja(A1+w*.3,-14,.1,'estudia');hoja(A1+w*.7,-15,-.1)
w=A3-A2;corte(A2,.2,24,-21);[madera(A2+.08+w*i/9,-15,.1*(-1)**i,.6+.05*i,'suben los libros' if i==0 else '',i) for i in range(9)];[camp(A2+.1+w*i/9,60+[0,2,4,7,9,12,14,16,19][i],-17,.2*(-1)**i,.4) for i in range(9)]
w=A4-A3;corte(A3,-.2,28,-20);aplausos(A3,A4,-17,'se gradúa',2);acorde(A3+.05,w*.95,-14,(60,64,67,72,76),29,2900);brilla(A3+w*.25,-14,.3)
corte(A4,.2,34,-20);viento10(A4,CORTE,-26,5);lat(A4+.65,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
