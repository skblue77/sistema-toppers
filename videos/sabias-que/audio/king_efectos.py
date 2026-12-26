"""Efectos y mezcla de EL LIBRO (Stephen King, corto de 30 s).  python king_efectos.py carpeta_con_musica_y_voz salida"""
from tanda14 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/king.js
# 1 lo tiro a la basura; el libro que lo hizo famoso
q=pal('tiró a la basura')-.12;z=pal('el libro que')-.12;golpe(0,-15,nombre='arranque');vacio(0,z,-33,(43,50,55));[teclas(.15+.55*i,6,-19,.075,'máquina de escribir' if i==0 else '') for i in range(max(1,int((q-.3)/.55)))];arruga(q+.05,-14,0);aire(q+.4,.3,-19,700,2400,.2,2);clon(q+.72,-13,.8,.3,'cae en la basura');corte(z,.2,3,-20);brilla(z+.15,-17,0,'famoso');publico(z+.3,cor('b')-.05,-28,2,'aplausos')
# 2 tres paginas; su esposa las saco
e=pal('Su esposa')-.12;corte(cor('b'),.2,8,-20);[hoja(cor('b')+.12+.2*i,-14,.3*(i-1),'tres páginas' if i==0 else '') for i in range(3)];corte(e,-.2,10,-20);arruga(e+.4,-17,.1,'las saca',9);acorde(e+.3,cor('c')-e-.3,-19,(57,64,69,73),17,2700)
# 3 en negro
arranque_negro()
# 4 sin voz: arruga su dibujo, un amigo lo saca, los guardo todos, lo cuelgan
corte(S4,.2,20,-20);w=A1-S4;triste(S4+.1,.6,-22);arruga(S4+w*.35,-13,0,'lo arruga',21);aire(S4+w*.52,.3,-19,700,2400,.3,5);clon(S4+w*.84,-13,.8,.4,'a la basura')
corte(A1,-.2,22,-21);w=A2-A1;pasos(A1+.05,A1+w*.28,.17,-16,.8,.2,'llega su amigo');arruga(A1+w*.36,-17,0,'lo desarruga',31);brilla(A1+w*.72,-18)
corte(A2,.2,24,-20);w=A3-A2;[toque(A2+.1+.07*i,-15,.2*(-1)**i,1+.06*i,'pega los dibujos' if i==0 else '',i) for i in range(6)];acorde(A2+w*.35,w*.65,-18,(60,64,67,72,76),29,3000);lat(A2+w*.6,-13)
corte(A3,-.2,28,-20);publico(A3+.05,A4,-23,4,'aplausos');alegre(A3+.2,-17);risas(A3+(A4-A3)*.4,-20)
corte(A4,.2,34,-19);vacio(A4,CORTE-.05,-30);golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
