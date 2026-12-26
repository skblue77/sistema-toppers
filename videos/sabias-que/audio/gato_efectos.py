"""Efectos y mezcla de EL GATO.  python gato_efectos.py carpeta_con_musica_y_voz salida"""
from tanda9 import *
# 1 no siempre ronronea porque esta feliz
n=pal('no siempre');q=pal('está feliz');golpe(0,-16,nombre='arranque');ronron(.05,cor('b')-.05,-16,0,0,'ronronea');pop(n,-17,.8,'¿eh?');pop(q,-17,1.2,'feliz');tono(q+.4,.3,300,430,-21,.4,'¿seguro?')
# 2 tambien ronronea herido, con miedo, o muy enfermo
h=pal('herido');m=pal('Con miedo');e=pal('O muy enfermo');corte(cor('b'),.2,8,-22);ronron(cor('b')+.05,m-.15,-18,0,1);triste(h,.6,-20,'herido');corte(m-.12,-.2,9,-21);A(B('q_trueno'),m-.05,-19,.2,small=-12,name='con miedo');ronron(m,e-.15,-18,0,2);corte(e-.12,.2,10,-22);ronron(e,cor('c')-.05,-20,0,3);respi(e+.4,-20,0,1.,'enfermo')
# 3 los veterinarios creen que asi se calma solito
v=pal('Los veterinarios');s=pal('se calma');corte(cor('c'),-.2,18,-21);ronron(cor('c')+.05,cor('d')-.05,-18,.2,4);tic(v+.1,-19,1.1);pop(v+.15,-18,1.1,'la veterinaria');lat(v+.5,-17);corte(s-.3,.2,20,-22)
for i in range(4):late(s-.15+[0,.5,1.15,2.][i],-15-i*1.2)
acorde(s-.1,cor('d')-s,-20,(60,64,67,72),21,2600,'se calma')
# 4 tu lo oyes y piensas que contento; a lo mejor se esta consolando
c=pal('qué contento');a=pal('Y a lo mejor')-.12;k=pal('se está consolando');corte(cor('d'),.2,28,-21);ronron(cor('d')+.05,a-.05,-17,.3,5);pop(c,-16,1.2,'qué contento');camp(c+.05,84,-20,-.2,.7);corte(a,-.2,30,-23);ronron(a+.05,cor('e')-.05,-18,.2,6);triste(k-.1,1.1,-20,'se consuela');gotas(k+.6,2,-20,.2)
# 5 tu tambien has hecho eso: de noche, bajito, sin decirle a nadie
o=pal('De noche')-.12;b=pal('Bajito');d=pal('Sin decirle');corte(cor('e'),0,38,-22);ronron(cor('e')+.05,o-.1,-21,.3,7);corte(o,.2,40,-24);noche(o,cor('f'),-34,2,'de noche');respi(o+.35,-19,-.2,1.2);respi(b,-22,-.2,.9,'bajito');gotas(d+.1,3,-20,-.2,.35);roce(d+.1,.12,-20,900,4000,.3,41);pop(d+.12,-22,.8,'0 mensajes')
# 6 no es ser debil; pero no siempre tienes que calmarte solo
l=pal('ser débil');p=pal('Pero no siempre')-.12;w=pal('calmarte');corte(cor('f'),.2,48,-21);roce(l+.28,.28,-14,900,6000,0,49,'débil, no');camp(l+.5,79,-19,0,.9);corte(p,-.2,50,-22);pasos(p+.4,w-.05,.3,-18,.7,.2,'llega alguien',51);roce(w,.3,-18,300,1800,.1,52,'se sienta');acorde(w-.1,cor('g')-w,-19,(60,64,67,72,76),53,2900,'no solo');lat(w+.4,-15)
# 7 a esa persona, y preguntale como esta; en serio
u=pal('a esa persona');y=pal('cómo está');z=pal('En serio');corte(cor('g'),0,56,-22);envia(cor('g')+.35,u+.4);corte(pal('y pregúntale')-.12,.2,58,-22);teclas(y-.55,5,-21,.09,'escribe');pop(y,-16,1.1,'¿cómo estás?');pop(z,-16,1.25,'en serio');tic(z+.5,-20,1.2)
redoble()
if __name__=='__main__':mezclar()
