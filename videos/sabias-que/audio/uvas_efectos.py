"""Efectos y mezcla de LAS UVAS.  python uvas_efectos.py carpeta_con_musica_y_voz salida"""
from tanda4 import *
def mono_(t,n=3,g=-22,k=1.,pan=0,nombre=''):   # uh uh uh hecho con codigo
    for i in range(n):
        d=.12;q=tt(d);f=np.interp(q,[0,.05,d],[330,520,360])*k*(1+.06*i);A(norm(np.sin(TAU*np.cumsum(f)/SR)+.45*np.sin(TAU*2*np.cumsum(f)/SR)+.2*np.sin(TAU*3*np.cumsum(f)/SR))*env(d,[(0,0),(.02,1),(.08,.7),(d,0)]),t+.17*i,g,pan,small=-14,name=nombre if i==0 else '')
def masca(t,g=-22,pan=0,s=0,nombre=''):A(B('q_mordida',a=0,b=.35),t,g,pan,small=-15,name=nombre)
# 1 no acepta migajas
m=pal('migajas');d=pal('deja de');golpe(0,-13,nombre='arranque');mono_(.32,2,-26,1.,-.2);pop(1.0,-20,1.3);sube(d-.2,.5,-24,500,1600,1);tono(d+.05,.4,260,170,-24,.4,'no le gusta')
A(sub(.15,240,90,.015,.05,1.8,.6),m+.18,-14,.2,name='¡no!');roce(m+.2,.3,-21,900,5000,.4,2,'vuelan las migajas')
for i in range(6):A(toque(20+i),m+.35+.07*i,-27,.3+.08*i)
# 2 pepino para todos
p=pal('con pepino');c=pal('y todos cont')-.12;corte(cor('b'),.2,8);sube(pal('les pagaban')-.1,.5,-24,400,1500,9);pop(p+.03,-17,1.1,'pepino');corte(c,-.1,12,-20)
for i in range(4):masca(c+.18+.3*i,-24,-.3+.2*i,i,'mascan contentos' if i==0 else '')
mono_(c+.35,3,-26,1.2,.3);acorde(c+.05,1.3,-26,(64,67,72,76),13)
# 3 uvas para la de al lado
v=pal('uno vio');l=pal('a la de al')-.12;u=pal('le daban uvas');corte(cor('c'),-.2,16);masca(cor('c')+.2,-26);tono(v+.07,.3,320,620,-22,.4,'¿?');corte(l,.2,18,-20)
sube(u-.3,.36,-22,2400,600,19);camp(u+.05,79,-17,.3,.9,'uvas');camp(u+.13,84,-18,.3,.9);acorde(u,1.4,-22,(60,64,67,72,76),20,3000);mono_(u+.4,2,-26,1.35,.4)
# 4 por hacer lo mismo
corte(cor('d'),.1,24,-19);let(ini('d')+.0,-18,'misma ficha',-.3);let(ini('d')+.12,-18,'',.3);pop(pal('lo mismo')+.02,-19,.9);mal(pal('lo mismo')+.12,-21,'distinto pago')
# 5 lo avento
p=pal('pepino',1);z=pal('lo aventó');corte(cor('e'),-.2,30);sube(ini('e')+.1,.7,-26,400,1200,31);tono(p+.08,.45,250,150,-22,.45,'¿otra vez?');c=pal('y hubo quien')-.12;corte(c,.1,33,-21)
for i in range(3):A(barrido(.2,[(0,3000),(.2,5200)],.5,[(0,0),(.05,1),(.2,0)],34+i),c+.12+.2*i,-27,(-.3,.3,-.3)[i],name='echa humo' if i==0 else '')
sube(z,.4,-17,400,3000,38);A(sub(.3,150,48,.03,.1,2.,.5),z+.4,-10,big=-13,name='¡plaf!');A(B('q_mordida',a=0,b=.2),z+.41,-15);roce(z+.42,.3,-20,500,4000,0,39)
# 6 a ti tambien
p=pal('te daban pep');corte(cor('f'),.2,44,-16,'barrido');acorde(ini('f')+.05,1.3,-24,(57,60,64,69),45,2000);pop(p+.05,-18,.8,'para ti')
# 7 mensajes
a=pal('Un: luego');b=pal('Un: ando');corte(cor('g'),-.2,50);notif(a+.28,-17,.1,0,'luego te llamo');corte(b-.12,.2,52,-20);notif(b+.18,-19,.1,2,'ando ocupada')
for i in range(6):tic(b+.6+.25*i,-27,1. if i%2 else 1.2)
# 8 y a otro las uvas
u=pal('le tocaban');r=pal('Su tiempo');s=pal('Sus risas');corte(cor('h'),.2,58);acorde(ini('h')+.05,2.2,-23,(60,64,67,72,76),59,2800);pop(ini('h')+.2,-18,1.2);camp(u+.2,84,-22,.2,.7);corte(r-.1,-.1,62,-20)
grillos(r-.1,cor('i'),[(r-.1,0),(r+.2,1),(cor('i')-.2,1),(cor('i'),0)],-38)
for i in range(4):tic(r+.05+.18*i,-24,1.2 if i%2 else 1.)
for i in range(4):pop(s+.02+.09*i,-22,1.+.15*i,'ja ja' if i==0 else '')
# 9 dignidad
r=pal('rápido');corte(cor('i'),.2,68);acorde(ini('i')+.1,1.9,-23,(60,64,67,72,76),69,3000);A(sub(.12,300,140,.012,.04,1.6,.5),r+.05,-16,name='se pone los lentes');camp(r+.12,88,-18,0,.9,'dignidad');mono_(r+.4,2,-25,1.)
# 10 tu, comiendo pepino
g=pal('que te gusta');corte(cor('j'),-.2,74);grillos(cor('j'),33.25,[(cor('j'),0),(cor('j')+.3,1),(33.0,1),(33.25,0)],-37,0,'grillos');A(modal([1900,3100,5200],[.12,.08,.05],[1,.5,.3],.35,.5,3),ini('j')+.05,-25,.1,name='el plato');masca(g+.35,-25,0,2,'se lo come')
redoble()
if __name__=='__main__':mezclar()
