"""Efectos y mezcla de EL CARACOL.  python caracol_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
jar=lambda a,b,g=-33,s0=0.,n='':amb('q_pajaros',a,b,g,400,9000,s0,n)
desl=lambda t,d=.5,g=-22,p=0,n='',s=0:roce(t,d,g,300,2200,p,s,n)   # caracol que se desliza
# 1 nacio al reves
p=pal('no podía');r=pal('porque nació');a=pal('al revés');jar(0,cor('b'),n='jardin');golpe(0,-15,nombre='arranque');desl(.2,.6,-20,0,'se desliza');amores(p-.05,4,-24,76,'todos con pareja');triste(p+.5,.7,-24);sube(r-.15,.45,-22,300,1500,1);A(B('q_casete'),a-.15,-21,0,small=-14,name='al reves')
# 2 concha al otro lado; uno en un millon
o=pal('para el otro');m=pal('Uno en un')-.12;corte(cor('b'),.2,8);jar(cor('b'),m,-34,1.);viaja(cor('b')+.2,.5,-21,500,1100,-.3,.3,'giran asi');viaja(o-.05,.5,-20,1100,500,.3,-.3,'el, al otro lado');pop(o,-19,.7);corte(m,-.2,10)
for i in range(16):tic(m+.1+.07*i,-23,1+.04*i,(-1)**i*.4)
mal(m+.5,-20,'uno en un millon')
# 3 noticias; dos como el
b=pal('Y aparecieron')-.12;d=pal('dos como');corte(cor('c'),.2,18,-21);hoja(cor('c')+.02,-14,0,'periodico');A(B('q_firma',a=0,b=.5),cor('c')+.4,-26,.2,small=-15);corte(b,.2,20);jar(b,cor('d'),-34,2.);desl(b+.05,.6,-19,-.5,'llegan dos');desl(b+.3,.6,-19,.5,'',5);alegre(d,-19,'dos como el',(72,76,79,84))
# 4 se gustaron entre ellos
s=pal('se gustaron')-.12;e=pal('entre ellos');corte(cor('d'),-.2,26);jar(cor('d'),s,-34,.5);desl(cor('d')+.1,.7,-20,-.4,'los juntan');desl(cor('d')+.15,.7,-20,.4,'',8);corte(s,.2,28,-20);acorde(s+.1,e-s+.3,-23,(60,64,67,71),29,2400,'se gustan');amores(e-.1,5,-22,79);lat(e-.05,-15)
# 5 y el ahi, mirando
w=pal('Mirando');corte(cor('e'),0,34,-22);noche(cor('e'),cor('f'),-34,0,'solo');triste(w-.1,1.2,-20,'mirando');A(B('q_goteo',a=0,b=.5),w+1.,-23,-.1,small=-15,name='lagrima')
# 6 tu tambien
q=pal('el que mira');corte(cor('f'),.2,40);noche(cor('f'),cor('g'),-34,1,'noche');A(B('q_risa'),cor('f')+.25,-24,.5,small=-13,name='ellos se rien');lat(q+.1,-14,'tu miras');triste(q+.2,.9,-24)
# 7 espera, falta el final
x=pal('espera');f=pal('Falta');corte(cor('g'),0,46,-22);golpe(x-.03,-13,nombre='espera');A(B('q_casete',a=0,b=.5),x+.02,-23,0,small=-15);hoja(f-.15,-13,.1,'pasa la hoja');camp(f+.4,83,-20,.2,.9,'falta el final')
# 8 lo eligio a el
u=pal('uno de los dos');z=pal('lo eligió');k=pal('lo eligió')-.12;corte(cor('h'),.2,52);jar(cor('h'),cor('i'),-34,1.5)
for i in range(5):tic(cor('h')+.15+(k-cor('h')-.2)*i/5,-20,1.);
for i in range(5):camp(cor('h')+.17+(k-cor('h')-.2)*i/5,72+2*i,-25,-.2+.1*i,.4,'pasan los meses' if i==0 else '')
desl(u-.1,.8,-19,.4,'viene hacia el');desl(k,.5,-19,.3,'',12);golpe(z+.15,-14,nombre='lo eligio');acorde(z+.1,1.4,-18,(64,67,71,76,79),53,3400,'');amores(z+.2,5,-21,79);lat(z+.2,-12)
# 9 todavia falta tu final
t_=pal('Todavía falta');y=pal('tu final');corte(cor('i'),-.2,58,-21);acorde(cor('i')+.1,t_-cor('i')-.1,-27,(53,57,60,65),59,1700,'no llegaste tarde');pasos(t_+.1,y+.3,.3,-19,.7,.2,'alguien llega',50);acorde(y-.1,33.2-y,-17,(60,64,67,72,76),60,3600,'tu final');alegre(y+.1,-19);lat(y+.1,-13)
redoble()
if __name__=='__main__':mezclar()
