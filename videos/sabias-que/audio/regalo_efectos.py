"""Efectos y mezcla de EL REGALO VACIO.  python regalo_efectos.py carpeta_con_musica_y_voz salida"""
from tanda4 import *
def pajaritos(a,b,g=-37,nombre='',s0=0):cama('q_carricero',a,b,[(a,0),(a+.3,1),(b-.2,1),(b,0)],g,900,9000,s0,nombre)
def patas(a,b,n,g=-25,p0=-.4,p1=.3,nombre=''):
    for i in range(n):patita(a+(b-a)*i/n,g+(i%3),p0+(p1-p0)*i/n,i,nombre if i==0 else '')
# 1 el regalo
golpe(0,-13,nombre='arranque');pajaritos(0,cor('b'),nombre='jardin');patas(.1,pal('hay ara')+.3,12,-24,-.6,-.1,'patitas')
acorde(.4,1.5,-26,(64,67,72,76),1);pop(pal('hay ara')+.35,-18,1.2);sube(pal('que regalan')+.1,.4,-24,500,1800,2)
w=pal('paquetes vac');tono(w+.1,.35,520,260,-24,.3,'por dentro no hay nada');mal(w+.38,-21,'vacio')
# 2 atrapa, envuelve, lleva
j=pal('un insecto')-.25;b1=pal('lo envuelve')-.1;c1=pal('y se lo lleva')-.1
corte(cor('b'),-.2,8);cama('q_moscas',cor('b'),j,[(cor('b'),0),(cor('b')+.1,1),(j-.02,1),(j,0)],-30,200,6000,0,'mosca');sube(j-.35,.33,-20,500,2600,9);A(sub(.16,240,90,.015,.05,1.8,.6),j,-13,name='¡zas!');A(toque(12),j,-17)
for i in range(11):roce(b1+.12+.12*i,.13,-23+(i%2),1800,7500,.3*(-1)**i,i,'la envuelve en seda' if i==0 else '')
camp(c1-.13,88,-20,.2,.6);patas(c1,c1+.6,7,-24,-.3,0);acorde(c1+.05,1.2,-25,(64,67,72,76),12)
# 3 no caza nada
n=pal('no cazan');corte(cor('c'),.2,16);pajaritos(cor('c'),cor('e'),-38,s0=3.);cama('q_moscas',cor('c'),cor('d'),[(cor('c'),0),(cor('c')+.2,1),(cor('d')-.1,1),(cor('d'),0)],-34,200,6000,1.,'pasan moscas');tono(n+.05,.5,300,190,-22,.4,'que flojera');pop(n+.02,-19,.8)
# 4 basura
corte(cor('d'),-.2,20)
for i,q in enumerate(('Envuelven','Cáscaras','Lo que sob')):
    a=pal(q);let(a+.03,-18);sube(a+.05,.3,-28,1800,500,21+i);A(sub(.12,170-20*i,80,.012,.045,1.7,.6),a+.42,-15,.25,name='cae la basura' if i==0 else '');roce(a+.43,.16,-23,700,4200,.25,25+i)
# 5 se ve bonito
b=pal('se ve bon');corte(cor('e'),.2,30);pajaritos(cor('e'),cor('f'),-38,s0=1.);acorde(ini('e')+.1,2.7,-24,(60,64,67,72,76),31,3000)
for i in range(6):camp(pal('porque el')+.12*i,(76,79,84,88,91,96)[i],-25,-.2+.1*i,.6,'brilla el mono' if i==0 else '')
pop(b+.02,-17,1.3,'¡que lindo!')
# 6 nada
a=pal('se da cuenta');v=pal('se va.');corte(cor('f'),-.2,36);A(B('q_corcho'),a-.05,-17,.1,name='abre la caja');tono(a+.12,.55,420,170,-21,.4,'nada adentro')
for i in range(9):A(B('q_polilla',a=.1*i,b=.1*i+.07),a+.15+.1*i,-29,.1+.05*i,small=-15,name='sale una polilla' if i==0 else '')
A(toque(40),a+.45,-19,.4);patas(v-.05,v+.7,10,-21,.2,.8,'se va')
# 7 a ti tambien
corte(cor('g'),.2,42,-16,'barrido');acorde(ini('g')+.05,2.2,-23,(60,64,67,72,76),43,2800);sube(ini('g')+.25,.6,-25,500,1500,44);camp(pal('paquetes bon')+.03,84,-18,0,.8,'para ti')
# 8 te amo, te lo juro, manana cambio
corte(cor('h'),-.2,48)
for i,q in enumerate(('Te amo','Te lo juro','Mañana')):
    a=pal(q);sube(a-.04,.24,-25,1800,500,49+i);A(sub(.13,210+30*i,100,.012,.05,1.7,.6),a+.2,-14,.0,name='se apilan' if i==0 else '');camp(a+.22,(79,83,86)[i],-19,.1*i,.6)
# 9 no habia nada
n=pal('y no hab');corte(cor('i')+.02,.0,54,-19);A(B('q_corcho'),ini('i')+.05,-18,.0,name='abre la suya');espacio(ini('i')+.2,cor('j'),[(ini('i')+.2,0),(n,1),(cor('j')-.1,1),(cor('j'),0)],-29,(36,43,48),'vacio')
tono(n+.05,.7,330,150,-22,.4,'nada')
# 10 la arana se va
v=pal('se va.',1);d=pal('cuando lo des');corte(cor('j'),.2,60);pajaritos(cor('j'),cor('k'),-37,s0=4.);A(B('q_cierre',a=0,b=.5),d+.1,-22,-.2,name='hace la maleta');patas(v-.1,v+.75,11,-20,0,.8,'se va con la cabeza en alto');pop(v+.02,-18,.9)
# 11 gracias
g=pal('las gracias');corte(cor('k'),-.2,66);grillos(cor('k'),33.25,[(cor('k'),0),(cor('k')+.3,1),(33.0,1),(33.25,0)],-37,0,'grillos')
for i in range(5):pasito(ini('k')+.1+.38*i,-21-i,.3+.12*i,i,'ella se va' if i==0 else '')
pop(g+.02,-19,.8)
redoble()
if __name__=='__main__':mezclar()
