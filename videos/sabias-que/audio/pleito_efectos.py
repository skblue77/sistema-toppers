"""Efectos y mezcla de EL PLEITO QUE SE ACABA ANTES DE ANO NUEVO.  python pleito_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
from pocos import *
C=lambda k:cor(k)
S1b=pal('que arregla')-.14;S1c=pal('Y primero')-.14;S2b=pal('Y al terminar')-.14;S3b=pal('La idea es')-.14;S4b=pal('Tú dices')-.14;S5b=pal('Pero ese abrazo')-.14
golpe(0,-15,nombre='arranque');gente22(0,S1b,-20,'la plaza',2);tronpa(pal('Andes de Perú')-.1,.7,-15,0,'ANDES')
w=pal('a puñetazos')-.15;corte(S1b,.2,3);golpe(w,-9,nombre='¡puñetazo!');golpe(w+.45,-11,nombre='otro')
corte(C('b'),-.2,8);pop(pal('a la plaza')-.1,-13,.9,'en la plaza')
corte(S1c,.2,10);roce(pal('un abrazo.')-.15,.35,-16,300,1800,0,4,'se abrazan');camp(pal('un abrazo.')-.05,79,-14,0,.8,'1. ABRAZO')
corte(C('c'),.2,14);roce(C('c')+.1,1.,-15,300,2500,0,5,'el revuelo');pop(pal('los cuida')-.1,-14,.8,'CON JUEZ')
w=pal('otro abrazo')-.1;corte(S2b,.2,16);gente22(w,C('d')-.1,-18,'aplauden',4);camp(w,84,-14,0,.8,'3. OTRO ABRAZO')
w=pal('se acabó')-.1;corte(C('d'),-.2,22);hoja(w,-11,0,'se rompe el pleito')
w=pal('año nuevo')-.12;corte(S3b,.2,24);pasos(S3b+.1,w-.2,.36,-19,-.3,.2,'camina',5);madera(w,-13,-.5,.6,'suelta la maleta',3);revienta(w+.25,-17,.3,.9,'cohete',6)
corte(C('e'),.2,30);viento10(C('e'),S4b,-23,7,'silencio')
corte(S4b,-.2,32);z=pal('te lo guardas')-.1;pop(pal('no pasa nada')-.1,-13,.8,'no pasa nada');[toque(z+.13*i,-14,.3,.8+.08*i,'otra maleta' if i==0 else '',i) for i in range(4)]
corte(C('f'),.2,40);mal(pal('que haya que pelear')-.1,-15,'SIN GOLPES')
w=pal('también pesa')-.12;corte(S5b,-.2,42);golpe(w,-10,nombre='pesa');triste(w+.3,.9,-17)
corte(C('g'),0,56);envia(C('g')+.3,pal('esa persona',1)+.8);pop(pal('acabe el año')-.1,-14,.8,'SÍ, HABLEMOS')
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2)
