"""Efectos y mezcla de EL PRIMERO QUE ENTRA.  python primero_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
from pocos import *
C=lambda k:cor(k)
S1b=pal('depende de una')-.14;S1c=pal('La primera')-.14;S1d=pal('Y si es')-.14;S2b=pal('Trae carbón')-.14;S2c=pal('y pan')-.14;S3b=pal('a ver quién')-.14;S4b=pal('para la misma')-.14;S5b=pal('Este año')-.14
golpe(0,-15,nombre='arranque');viento10(0,S1b,-24,2,'nieve');pop(pal('la suerte')-.1,-13,.9,'TU SUERTE')
corte(S1b,.2,3);golpe(pal('una persona')-.1,-12,nombre='UNA PERSONA')
w=pal('por tu puerta')-.15;corte(S1c,.2,5);crece(w-.2,.7,-16,0,'se abre la puerta',3);brilla(w+.1,-16,0,'la luz')
corte(C('b'),-.2,8);pasos(C('b')+.1,S1d-.1,.36,-17,-.5,.1,'llega por la nieve',4);camp(pal('la medianoche')-.1,72,-12,.3,1.2,'medianoche')
corte(S1d,.2,10);pop(pal('pelo oscuro')-.1,-13,.9,'PELO OSCURO')
corte(C('c'),.2,14);toque(pal('las manos vacías')-.1,-14,.2,1.,'el regalo',2)
w=pal('carbón')-.1;corte(S2b,.2,16);madera(w,-13,0,.7,'carbón',5);roce(pal('no haga frío')-.1,.8,-17,200,1800,-.3,6,'prende el fuego')
corte(S2c,.2,18);acorde(pal('y pan')+.05,max(.5,C('d')-pal('y pan')-.2),-16,(60,64,67,72),42,2400)
corte(C('d'),-.2,22);tictac(C('d')+.1,S3b-.1,.5,-15,-.3,'todos esperan')
w=pal('la puerta')-.35;corte(S3b,.2,24)
[golpe(w+.2*i,-13,nombre='toc toc') for i in range(2)]
corte(C('e'),.2,30);viento10(C('e'),S4b,-22,6,'la puerta abierta')
corte(S4b,-.2,32);[hoja(S4b+.14+.25*i,-14,0,'otra foto') for i in range(3)];triste(pal('de siempre')-.05,.9,-17)
corte(C('f'),.2,40);mal(pal('las manos vacías',1)-.1,-14,'Y SIN NADA')
w=pal('primero.')-.12;corte(S5b,-.2,42);acorde(w-.3,max(.7,C('g')-w+.2),-14,(60,64,67,72,76),29,2800)
corte(C('g'),0,56);envia(C('g')+.3,pal('a esa persona')+.8);pop(pal('las manos llenas')-.1,-14,.8,'GRACIAS')
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2)
