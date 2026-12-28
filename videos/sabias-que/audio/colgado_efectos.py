"""Efectos y mezcla de EL PAN COLGADO.  python colgado_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
from pocos import *
C=lambda k:cor(k)
S1b=pal('y te llevas')-.14;S1c=pal('Para alguien')-.14;S2b=pal('Si hay')-.14;S3b=pal('Y el que lo dejó')-.14;S4b=pal('Le dejas')-.14;S5b=pal('y quién solo')-.14;S6b=pal('y casi nunca')-.12
w=pal('pagas dos')-.1;golpe(0,-15,nombre='arranque');toque(w,-13,-.2,1.,'un pan',1);toque(w+.22,-13,.2,1.15,'dos panes',2);monedita(w+.5,-15,.3,88,'paga')
corte(S1b,.2,3);hoja(S1b+.2,-15,0,'la bolsa');pop(pal('solo uno')-.1,-13,.9,'SOLO UNO')
w=pal('colgado')-.12;corte(C('b'),-.2,8);metal19(w+.05,-14,-.3,'queda en el gancho');brilla(w+.15,-17,-.3,'')
corte(S1c,.2,10);pop(pal('no conoces')-.1,-14,.8,'PARA TI')
corte(C('c'),.2,14);pasos(C('c')+.1,C('c')+.9,.3,-19,-.6,-.2,'entra',3);pop(pal('hay pan colgado')-.1,-13,.8,'¿hay pan colgado?')
w=pal('sin pagar')-.12;corte(S2b,.2,16);hoja(S2b+.3,-14,.2,'le da la bolsa');acorde(w,max(.5,C('d')-w-.1),-15,(60,64,67,72),42,2600)
corte(C('d'),-.2,22);madera(pal('se lo dejó')-.1,-15,-.3,.9,'¿quién fue?',3)
w=pal('a quién ayudó')-.1;corte(S3b,.2,24);lat(w,-12,'ayudó')
corte(C('e'),.2,30);lat(C('e')+.2,-11,'tu cariño');lat(C('e')+.9,-13,'')
w=pal('ni las gracias')-.1;corte(S4b,-.2,32);metal19(pal('ahí colgado')-.05,-15,0,'lo cuelgas');pasos(w-.3,C('f')-.1,.32,-19,.2,.7,'se va',4);triste(w,1.,-16)
corte(C('f'),.2,40);acorde(C('f')+.2,max(.6,pal('fíjate')-C('f')-.3),-16,(57,60,64,69),42,2300);pop(pal('fíjate')-.1,-13,.9,'FÍJATE')
corte(S5b,-.2,42);[toque(S5b+.15+.24*i,-15,-.5+.25*i,1.+.1*i,'se los lleva' if i==0 else '',i) for i in range(4)];mal(pal('a llevárselo')-.05,-14,'SOLO PASA')
corte(C('g'),0,56);envia(C('g')+.3,pal('esa persona')+.8);pop(pal('nunca pide')-.1,-14,.8,'ESTO ES PARA TI')
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2)
