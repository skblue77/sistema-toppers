"""Efectos y mezcla de SELENA.  python selena_efectos.py carpeta_con_musica_y_voz salida"""
from tanda21 import *
C=lambda k:cor(k)
# 1 canta en espanol sin saber hablarlo
a=pal('empezó a cantar')-.14;b=pal('sin saber')-.14;golpe(0,-15,nombre='arranque');publico(0,a,-14,1,'el público');acorde(.05,a-.1,-17,(53,57,60,65,69),40,2600);corte(a,.2,3,-20);ritmo(a+.02,b,96,-17,'canta');rasga(a+.1,(50,57,62,66,69),-15,.2,'guitarra');rasga(a+.8,(52,57,61,64,69),-16,.2);corte(b,-.2,5,-22);pop(b+.3,-14,.8,'¿?');pop(b+.6,-15,1.1);triste(b+.8,.5,-21)
# 2 Texas, en ingles; su papa, sonido por sonido
d=pal('Su papá')-.14;corte(C('b'),.2,8,-21);campo(C('b'),d,-26,.4);pop(C('b')+(d-C('b'))*.45,-14,1.1,'hello!');pop(C('b')+(d-C('b'))*.7,-14,1.2);corte(d,-.2,10,-21);[rasga(d+.25+.75*i,[(50,57,62,65),(48,55,60,64),(53,57,60,65),(48,55,60,64)][i%4],-15,-.2,'su papá en la guitarra' if i==0 else '') for i in range(max(2,int((C('c')-d-.4)/.75)))];e=pal('sonido por sonido.');[pop(e+.05+.3*i,-13,.9+.12*i,'a · mor · pro' if i==0 else '') for i in range(3)]
# 3 en la tele: diecicuatro
f=pal('y dijo:')-.14;corte(C('c'),.2,16,-21);radio(C('c')+.05,C('c')+.4,-18,'prende la tele');publico(C('c')+.4,f,-23,3);brilla(pal('catorce')-.05,-15,.2,'14');corte(f,-.2,18,-21);golpe(pal('diecicuatro.')-.05,-9,nombre='¡diecicuatro!');mal(pal('diecicuatro.')+.55,-16,'¡ups!')
# 4 se rio; ¿me entienden, verdad?
g=pal('Y preguntó:')-.14;corte(C('d'),.2,24,-21);risas(C('d')+.1,-13,'se ríe');corte(g,-.2,26,-21);publico(g,C('e'),-19,5);h=pal('¿pero me entienden,');aplausos(h+.7,C('e'),-15,'¡síííí!',3,90);publico(h+.8,C('e'),-13,6);acorde(h+.7,C('e')-h-.75,-15,(55,60,64,67,72),43,2900)
# 5 te quedas callado por miedo
i=pal('por miedo')-.14;corte(C('e'),.2,32,-21);toque(C('e')+.35,-14,-.2,1.2,'la clase');mal(pal('te quedas')-.02,-15,'…');corte(i,-.2,34,-22);[pop(i+.12+.28*j,-15,.7+.08*j,'¿y si me equivoco?' if j==0 else '') for j in range(3)];latidos(i+.2,C('f')-.1,.62,-14,'')
# 6 dilo como te salga; te entiende
j=pal('El que te quiere…')-.14;corte(C('f'),.2,42,-20);[pop(C('f')+.15+.2*q,-12,.9+.12*q,'¡hola! ¡jola! ¡ola!' if q==0 else '') for q in range(3)];acorde(C('f')+.1,j-C('f')-.2,-15,(57,60,64,69,72),45,2700);corte(j,-.2,44,-21);abrazo(j+.4,-16,'te quiere');lat(pal('te entiende.')-.05,-10);acorde(j+.2,C('g')-j-.3,-15,(60,64,67,72,76),46,2700)
# 7 a tu amigo, al que le da pena hablar
u=pal('a tu amigo…');z=pal('al que le da')+.9;corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(pal('al que le da')+.05,-15);lat(z-.1,-12);lat(z+.6,-13)
redoble()
if __name__=='__main__':mezclar()
