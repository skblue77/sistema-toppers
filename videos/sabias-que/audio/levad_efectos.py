"""Efectos y mezcla de LA QUE LEVANTA EL PAN (la levadura).  python levad_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
C=lambda k:cor(k)
def bien(t,g=-14):camp(t,79,g,.1,.35,'¡bien!');camp(t+.11,84,g,.1,.7)
S1b=pal('Y todos')-.14;S1c=pal('que en una')-.14;S2b=pal('Por eso')-.14;S3b=pal('El pan da')-.14;S3c=pal('y ella')-.16;S4b=pal('Le diste')-.14;S4c=pal('y la que')-.14;S5b=pal('No naciste')-.14;S6b=pal('la que siempre')-.12
# 1 la masa respira; adentro hay millones; todos levantan
w=pal('millones')-.12;golpe(0,-14,nombre='arranque');jalea(.15,-14,0,'la masa',.7);jalea(.55,-15,.1,'',.8);sube(w-.3,.4,-17,500,3000,2,0,'entra a la masa');golpe(w+.12,-12,nombre='MILLONES');burbuja21(w,S1b,-19,8,'burbujitas',1);[pio(w+.3+.3*i,-20,.4*(-1)**i,'vocecitas' if i==0 else '',1.3,3,i) for i in range(4)];pop(w+.35,-13,.9,'¡están vivos!')
corte(S1b,.2,3,-21);P=np.pi/7
[jadea21(S1b+.1,C('b')-.1,-20,0,'empujan',.45)];[jalea(S1b+.2+P*i,-16,.2*(-1)**i,'sube la masa' if i==0 else '',.8+.08*i) for i in range(int((C('b')-S1b-.3)/P))];brilla(pal('para que otro')-.1,-17,.2,'')
# 2 la levadura, chiquita; cucharadita
q=pal('tan chiquito')-.1;corte(C('b'),-.2,8,-21);pop(pal('la levadura')-.1,-13,.8,'LA LEVADURA');tono(q,.45,900,260,-17,.2,'se hace chiquita');loza(q+.5,-18,.2,'la lupa',2)
w=pal('miles de millones')-.12;corte(S1c,.2,10,-21);metal19(S1c+.12,-16,.3,'la cucharita');burbuja21(S1c+.2,C('c'),-19,12,'saltan todas',3);golpe(w,-10,nombre='MILES DE MILLONES');golpe(w+.12,-12);brilla(w+.2,-16,.2,'')
# 3 come, respira, burbujas; sube
a=pal('Come')-.1;r=pal('respira')-.1;b=pal('de burbujas')-.4;corte(C('c'),.2,14,-21);mord(a+.12,-13,.2,1.,'come');mord(a+.42,-14,.2,1.1,'');respi(r+.05,-15,0,.8,'respira');burbuja21(r+.2,S2b,-15,12,'burbujas',5);pop(b,-13,.8,'BURBUJAS')
w=pal('el pan sube')-.05;corte(S2b,-.2,18,-21);crece(S2b+.05,max(.6,w+.5-S2b),-14,0,'el pan sube',3);golpe(w+.4,-13);acorde(w+.1,C('d')-w-.15,-16,(60,64,67,72),42,2600)
# 4 en el horno; el estiron; se muere
w=pal('último esfuerzo')-.1;corte(C('d'),.2,22,-21);viento10(C('d'),S3b,-19,6,'el fuego',160,900);temblor13(w,S3b,-17,'empuja con todo');lat(C('d')+.4,-13);lat(w,-11);lat(w+.4,-11)
w=pal('estirón')-.12;corte(S3b,.2,24,-21);crece(S3b+.1,max(.4,w+.2-S3b),-13,0,'el estirón',7);golpe(w+.1,-11,nombre='¡ESTIRÓN!');bien(w+.15,-15)
w=pal('se muere')-.1;corte(S3c,-.2,26,-22);triste(w-.2,1.2,-16);acorde(w,max(.5,C('e')-w-.05),-16,(57,60,64),45,1500);brilla(w+.5,-20,0,'se va al cielo')
# 5 asi quisiste tu; tiempo, calma; crecio
corte(C('e'),.2,30,-21);lat(C('e')+.2,-11,'tu corazón');lat(C('e')+.75,-12)
a=pal('tu tiempo')-.1;b=pal('tu calma')-.1;corte(S4b,.2,32,-22);tictac(a,a+.7,.25,-13,0,'tu tiempo');viaja14(a,.65,-16,-.5,.5,2,'');viaja14(b,.65,-16,-.5,.5,3,'tu calma');acorde(b,.7,-17,(60,64,67),60,2000)
w=pal('creció')-.1;corte(S4c,-.2,34,-21);crece(S4c+.1,max(.6,w+.4-S4c),-14,.3,'crece esa persona',9);golpe(w+.35,-11,nombre='CRECIÓ');tono(S4c+.1,.6,520,240,-20,.2,'tú, chiquita',-.5);triste(w+.6,.7,-19)
# 6 no eres levadura; crece tu
w=pal('no eres')-.1;corte(C('f'),.2,40,-21);mal(w,-13,'no');golpe(w,-12,nombre='NO ERES LEVADURA')
w=pal('por nadie')-.12;corte(S5b,-.2,42,-21);crece(S5b+.1,max(.6,w-S5b),-14,0,'creces tú',11);acorde(S5b+.4,C('g')-S5b-.45,-13,(60,64,67,72,76),29,2900);golpe(w,-12);brilla(w,-14,.2,'CRECE TÚ')
# 7 a esa amiga
corte(C('g'),0,56,-22);envia(C('g')+.3,pal('a esa amiga…')+.5);notif(S6b+.1,-14);brilla(pal('da de más'),-15,.3,'')
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2)
