"""Efectos y mezcla de MARTE (corto de 30 s).  python marte_efectos.py carpeta_con_musica_y_voz salida"""
from tanda21 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/marte.js
# 1 en Marte los atardeceres son azules
z=pal('en Marte…')-.12;y=pal('los atardeceres')-.1;golpe(0,-15,nombre='arranque');vacio(0,z,-22,(38,45,50),'espacio');corte(z,.2,3,-20);viento10(z,cor('b'),-21,2,'viento de Marte');respi(z+.3,-18,.1,.9,'en el casco');cristal13(pal('son azules?')-.05,6,-13,84,'¡azules!');acorde(y,cor('b')-y-.1,-16,(57,60,64,69,71),40,2700)
# 2 de dia rojizo; al final del dia, azul
x=pal('Pero cuando')-.14;corte(cor('b'),-.2,8,-21);viento10(cor('b'),x,-22,4);zumbe(cor('b')+.1,x,-26,90,'de día');corte(x,.2,10,-22);tono(x+.1,1.1,520,240,-20,.3,'baja el sol');brilla(pal('se pinta')-.02,-13,.2,'se pinta de azul');acorde(pal('se pinta')-.1,cor('c')-pal('se pinta')-.1,-14,(60,64,67,71,76),41,3000)
# 3 en negro
arranque_negro()
# 4 sin voz: ultimo dia; lluvia; un cafe con amigos; mejor que antes
w=A1-S4;corte(S4,.2,20,-20);golpe(S4+w*.3,-10,nombre='último día');arruga(S4+w*.5,-16,.2,'su caja');triste(S4+w*.55,.6,-19)
w=A2-A1;corte(A1,-.2,22,-22);lluvia11(A1,A2,-19,2);pasos(A1+.1,A2-.1,.42,-16,-.3,.3,'camina solo',3);triste(A1+w*.5,.7,-21)
w=A3-A2;corte(A2,.2,24,-21);loza(A2+w*.2,-14,-.2,'café');loza(A2+w*.3,-16,.2,'',2);risas(A2+w*.4,-16,'amigos',.1);brilla(A2+w*.5,-15,.2,'una idea');acorde(A2+w*.3,w*.65,-17,(57,60,64,69),43,2300)
w=A4-A3;corte(A3,-.2,28,-20);aplausos(A3,A4,-17,'¡mejor que antes!',2);acorde(A3+.05,w*.95,-13,(60,64,67,72,76),29,3000);cristal13(A3+.15,7,-17,84,'')
corte(A4,.2,34,-20);viento10(A4,CORTE,-22,5);lat(A4+.65,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
