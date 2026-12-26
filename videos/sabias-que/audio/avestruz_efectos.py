"""Efectos y mezcla de EL AVESTRUZ.  python avestruz_efectos.py carpeta_con_musica_y_voz salida"""
from tanda8 import *
sabana=lambda a,b,g=-34,s=0.,n='':(amb('q_viento',a,b,g,120,3000,s,n),noche(a,b,g-4,int(s)))
def arena(t,d=.25,g=-17,p=0,s=0,n=''):roce(t,d,g,500,3600,p,s,n)
# 1 no esconde la cabeza en la arena
e=pal('no esconde');a=pal('en la arena');sabana(0,cor('b'),n='la sabana');golpe(0,-15,nombre='arranque');arena(.25,.5,-17,-.1,2,'cabeza en la arena');mal(e+.05,-17,'no');pop(a,-18,.8,'¿?');arena(a+.2,.3,-19,.1,3)
# 2 es mentira: escarba porque ahi hace su nido
m=pal('Es mentira');g_=pal('Se agacha')-.12;s=pal('a escarbar');h=pal('hace su nido');corte(cor('b'),.2,8);sabana(cor('b'),cor('c'),-35,2.);mal(m+.05,-17,'mentira');pop(m+.1,-17,.8);corte(g_,.2,10)
for i in range(6):arena(s-.05+.2*i,.17,-16,.15*(-1)**i,11+i,'escarba' if i==0 else '')
A(B('q_huevo',a=0,b=.4),h+.1,-17,.1,small=-12,name='su nido');pop(h+.35,-17,1.1);alegre(h+.4,-20)
# 3 se echa; corre a 70
p=pal('si ve peligro');q=pal('se echa');d=pal('si lo descubren')-.2;c=pal('corre a');corte(cor('c'),-.2,18);sabana(cor('c'),d,-35,4.);golpe(p+.05,-16);tono(p+.1,.5,180,140,-20,.5,'peligro');arena(q,.35,-15,0,19,'se echa');pop(q+.35,-18,.9,'soy una piedra');corte(d,.2,20);pop(d+.3,-16,1.2,'¡lo vieron!');pasos(c-.1,cor('d')-.1,.13,-15,-.5,.5,'corre',21);A(B('q_viento'),c,-24,0,small=-15);sube_num(c,c+.9,14,-22,'70 por hora')
# 4 el que esconde la cabeza eres tu
t_=pal('eres tú');corte(cor('d'),.2,28,-21);arena(cor('d')+.35,.4,-18,0,29,'esconde la cabeza');golpe(t_,-13);pop(t_,-15,.9,'tú')
# 5 ves las señales y dices que no es nada
v=pal('Ves las señales');w=pal('ya no es igual');y=pal('Y dices')-.12;z=pal('seguro no');corte(cor('e'),0,38,-22);vacio(cor('e'),cor('f'),-34)
for i in range(3):pop(v+.2+.3*i,-18,.9+.1*i,'señales' if i==0 else '');tic(v+.22+.3*i,-20,1.2)
mal(w+.1,-20);triste(w+.3,.7,-23);corte(y,.2,40,-22);arena(y+.3,.35,-17,0,41,'cabeza abajo');pop(z,-19,.8,'seguro no es nada')
# 6 levanta la cabeza, mira bien, y si toca correr corre
l=pal('Levanta');b=pal('Mira bien');k=pal('Y si toca')-.12;x=pal('corre',2);corte(cor('f'),.2,48);arena(l+.05,.3,-16,0,49,'levanta la cabeza');pop(l+.35,-17,1.1);tic(b,-19,1.3);camp(b+.1,84,-19,.1,.9,'mira bien');corte(k,-.2,50,-19);pop(k+.3,-20,.9);golpe(x,-13);pasos(x,cor('g')-.05,.14,-15,-.4,.5,'¡corre!',51);acorde(x,cor('g')-x,-19,(60,64,67,72,76),52,3400)
# 7 a tu amigo, el que no quiere ver
n=pal('a tu amigo');u=pal('el que no')-.12;corte(cor('g'),0,56,-22);envia(cor('g')+.35,n+.4);corte(u,.2,58,-22);sabana(u,33.2,-35,1.);arena(u+.3,.4,-17,0,59,'escondido');pop(u+.8,-18,1.1,'te llegó algo');arena(u+1.05,.3,-18,.1,60)
redoble()
if __name__=='__main__':mezclar()
