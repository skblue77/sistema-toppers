"""Efectos y mezcla de EL ROBOT.  python robot_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
def bip(t,ms=(84,88,91),g=-20,p=0,paso=.09,n='',baja=0):   # el robot habla: pitidos redondos
    for i,m in enumerate(ms):
        d=.10;q=tt(d);f=nota(m)*(1-.10*baja*q/d);A((np.sin(TAU*np.cumsum(f)/SR)+.18*np.sin(3*TAU*np.cumsum(f)/SR))*env(d,[(0,0),(.008,1),(d-.03,.8),(d,0)]),t+paso*i,g,p,small=-14,name=n if i==0 else '')
marte=lambda a,b,g=-31,s0=0.,n='':amb('q_viento',a,b,g,80,3500,s0%3,n)
CAN=[(0,72,.42),(.42,76,.42),(.84,79,.62),(1.5,77,.4),(1.9,76,.4),(2.3,74,.62),(3.0,72,.42),(3.42,76,.42),(3.84,81,.9)]   # vals propio, no es la cancion real
def tocadisco(t,b,g=-18,n='',lo=250,hi=3800):
    q=tt(b-t);cr=rng(7).standard_normal(len(q))*(rng(8).random(len(q))>.9992);A(filt(cr+.012*rng(7).standard_normal(len(q)),600,6000)*env(b-t,[(0,0),(.1,1),(b-t-.1,1),(b-t,0)]),t,g-9,0,small=-20,name='disco viejo' if n else '')
    for h,m,d in CAN:
        if t+h+d>b+.2:break
        d=d+.25;u=tt(d);y=sum(np.sin(TAU*np.cumsum(nota(m)*k*(1+.006*np.sin(TAU*5.2*u)))/SR)/k**1.4 for k in(1,2,3,4));A(filt(y,lo,hi)*env(d,[(0,0),(.05,1),(d-.18,.75),(d,0)]),t+h,g,-.05,small=-13,name=n if h==0 else '')
        if h in(0,1.5,3.0):acorde(t+h,1.3,g-7,(48,55,60,64) if h!=1.5 else (47,53,59,62),7,1500)
# 1 noventa dias, casi quince anos
r=pal('mandaron');m=pal('a Marte');d=pal('por 90');a=pal('y aguantó');q=pal('casi 15');vacio(0,r,-31,(38,45,50),'espacio');golpe(0,-15,nombre='arranque');A(B('q_quindar',a=0,b=.5),.1,-22,.2,small=-14,name='radio');aire(r-.3,m-r+.3,-17,1500,250,0,3,'baja');marte(r,cor('b'),n='viento de Marte');golpe(m+.1,-12,nombre='aterriza');A(B('q_boing',a=0,b=.5),m+.28,-20,0,small=-15);bip(m+.45,(84,88,91),-19,0,.09,'hola');pop(d,-19,.9,'90');sube_num(a,q+.3,15,-20,'15 anos');camp(q+.3,84,-18,0,1.2);bip(q+.55,(88,91,96),-20)
# 2 vivia del sol; una tormenta
h=pal('Hasta que')-.12;k=pal('se lo tapó');corte(cor('b'),.2,10);marte(cor('b'),h,-34,1.);acorde(cor('b')+.1,h-cor('b'),-21,(60,64,67,72),11,2800,'el sol');bip(cor('b')+.3,(79,84,88),-21);corte(h,-.2,12,-24);A(B('q_ventisca',a=0,b=max(2.,cor('d')-h)),h,-19,0,small=-13,big=-12,name='la tormenta');sube(h,k-h,-19,70,700,13);golpe(k,-13,nombre='lo tapa');tono(k+.05,1.,500,130,-19,.4,'se le va la luz');triste(k+.3,.8,-23)
# 3 sus ultimos datos
b=pal('me queda')-.12;p=pal('poca batería');n=pal('y se está')-.12;e=pal('de noche');corte(cor('c'),0,20,-22);amb('q_control',cor('c'),b,-32,150,6000,0,'control');teclas(cor('c')+.1,9,-22,.13,'llegan los datos')
corte(b,.2,22);marte(b,cor('d'),-30,3.);bip(b+.1,(81,77,74),-19,0,.13,'me queda poca',1)
for i in range(3):pip(p-.2+.42*i,-20,.12,740,'bateria baja' if i==0 else '')
corte(n,0,24,-25);bip(n+.15,(76,72,69,65),-20,0,.16,'se hace de noche',1);tono(e,.9,320,90,-20,.4);vacio(n,cor('d'),-32,(36,43,48))
# 4 mil veces; no contesto
w=pal('más de mil');z=pal('No contestó')-.12;corte(cor('d'),.2,30);noche(cor('d'),z,-37,0,'noche');sube_num(cor('d')+.1,w+.75,14,-22,'mil veces')
for i in range(4):A(B('q_quindar',a=0,b=.4),cor('d')+.15+.5*i,-20,-.2,small=-13,name='lo llaman' if i==0 else '')
corte(z,0,32,-26);marte(z,cor('e'),-29,5.);vacio(z,cor('e'),-31,(36,41,48),'silencio');triste(z+.25,1.2,-21,'no contesta')
# 5 una cancion
l=pal('le pusieron')-.12;corte(cor('e'),.2,38,-23);noche(cor('e'),l,-36,3.);A(B('q_tela',a=0,b=.5),l-.35,-20,-.2,small=-14,name='ponen la aguja');corte(l,0,40,-26);marte(l,cor('f'),-34,1.);tocadisco(l+.05,cor('f')+.1,-15,'una cancion')
# 6 tu tambien llamaste, esperaste
y=pal('Tú también',1)-.12;corte(cor('f'),.2,46)
q0=cor('f')+.25
while q0<y-.35:pip(q0,-21,.35,425,'llamando' if q0<cor('f')+.3 else '');q0+=.75
corte(y,0,48,-24);noche(y,cor('g'),-35,1.)
for i in range(int((cor('g')-y-.2)/.5)):tic(y+.15+.5*i,-23,.8+.2*(i%2),-.3)
triste(pal('esperaste'),1.,-22,'esperaste')
# 7 ponle una cancion y dejalo ir
s=pal('Ponle una')-.12;x=pal('déjalo ir');j=x-.12;corte(cor('g'),-.2,54,-23);A(B('q_respira',a=0,b=1.2),cor('g')+.15,-23,0,small=-14,name='respira');corte(s,.2,56,-24);tocadisco(s+.05,j+.1,-16,'su cancion');acorde(x-.05,33.2-x,-15,(60,64,67,72,76),57,3700,'dejalo ir');sube(x,1.2,-24,400,4200,58);bip(x+.35,(84,88,91,96),-21,.2,.1,'adios');lat(x+.1,-14)
redoble()
if __name__=='__main__':mezclar()
