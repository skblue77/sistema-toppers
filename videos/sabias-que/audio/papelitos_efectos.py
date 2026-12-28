"""Efectos y mezcla de LOS DESEOS QUE CAEN DEL CIELO.  python papelitos_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
from pocos import *
C=lambda k:cor(k)
S1b=pal('Y muchos papelitos')-.14;S1c=pal('O los manda')-.14;S2b=pal('Y a las doce')-.14;S3b=pal('y leer')-.14;S4b=pal('El mismo nombre')-.14;S5b=pal('Este año')-.14
golpe(0,-15,nombre='arranque');gente22(0,S1b,-20,'la gente en la plaza',2);camp(pal('la medianoche')-.1,79,-13,0,.7,'medianoche');roce(pal('papel del cielo')-.15,.9,-15,1500,6500,0,3,'cae papel')
corte(S1b,.2,3);brilla(pal('un deseo')-.1,-14,0,'UN DESEO')
corte(C('b'),-.2,8);lapiz(C('b')+.2,S1c-.3,-14,'escribe',3)
corte(S1c,.2,10);tono(S1c+.3,.5,420,900,-19,0,'se envía');pop(pal('cualquier país')-.12,-13,.9,'DESDE DONDE SEA')
w=pal('más de una tonelada')-.1;corte(C('c'),.2,14);[madera(C('c')+.1+.14*i,-14,-.3+.3*i,.7,'cajas' if i==0 else 'caja',i) for i in range(2)];golpe(w,-11,nombre='+1 TON')
w=pal('todo cae')-.15;corte(S2b,-.2,16);camp(S2b+.15,84,-12,0,.8,'las doce');gente22(w,C('d'),-17,'¡feliz año!',4);roce(w,1.1,-14,1200,6000,0,5,'cae todo')
corte(C('d'),.2,22);hoja(pal('levantar tu papel')-.05,-13,-.2,'lo levanta')
corte(S3b,.2,24);lat(pal('más querías')-.1,-12,'que vuelva')
corte(C('e'),.2,30);pop(pal('cada año')-.1,-13,.9,'CADA AÑO')
corte(S4b,-.2,32);[toque(S4b+.12+.28*i,-14,-.2+.2*i,1.+.1*i,'otro papel' if i==0 else '',i) for i in range(3)];triste(pal('en otro papel')-.05,1.,-17)
corte(C('f'),.2,40);[roce(C('f')+.25+.63*i,.32,-15,700,4500,.3,6+i,'la escoba') for i in range(3)]
w=pal('para ti')-.12;corte(S5b,-.2,42);acorde(w,max(.6,C('g')-w-.1),-14,(60,64,67,72,76),29,2800)
corte(C('g'),0,56);envia(C('g')+.3,pal('a tu amigo')+.8);pop(pal('el mismo deseo')-.1,-14,.8,'OTRO')
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2)
