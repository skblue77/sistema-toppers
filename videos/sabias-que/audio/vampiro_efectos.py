"""Efectos y mezcla de EL VAMPIRO.  python vampiro_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
def chilla(t,g=-21,p=0,k=1.,n=3,nm=''):   # murciélago: chilliditos agudos (hechos con codigo)
    for i in range(n):
        d=.065;q=tt(d);f=k*np.interp(q,[0,d*.3,d],[3900,5200,3300]);A(norm(np.sin(TAU*np.cumsum(f)/SR)+.25*np.sin(TAU*np.cumsum(f*1.5)/SR))*env(d,[(0,0),(.006,1),(d*.6,.7),(d,0)]),t+.105*i,g-1.5*(i%2),p,small=-11,name=nm if i==0 else '')
def aletea(t,d=.7,g=-19,p0=-.5,p1=.3,nm=''):
    n=int(d/.085)
    for i in range(n):A(filt(B('q_alas',a=.1,b=.3),200,3500),t+.085*i,g-2*(i%2),p0+(p1-p0)*i/max(1,n-1),small=-13,name=nm if i==0 else '')
cueva=lambda a,b,g=-31,s0=0.,n='':(amb('q_goteo',a,b,g,200,7000,s0%3,n),vacio(a,b,g-3,(36,43,48)))
def gota(t,g=-17,p=0,k=1.,n=''):glup(t,g,p,k,n)
# 1 los vampiros de verdad se salvan entre amigos
v=pal('de verdad');s=pal('se salvan');a=pal('entre amigos');golpe(0,-12,nombre='arranque');vacio(0,v,-26,(36,42,48),'noche de miedo');A(B('q_trueno',a=0,b=2.),.05,-15,-.2,small=-12,big=-11,name='trueno');aletea(.3,1.1,-17,-.6,.4,'aletea');corte(v-.1,.2,3,-14);noche(v,cor('b'),-33,0,'noche bonita');pop(v,-15,1.2,'¡era tierno!');chilla(v+.15,-20,0,.8,2,'chilla');aletea(s-.1,a-s+.2,-18,.8,.2,'llega su amigo');acorde(a-.05,cor('b')-a,-19,(60,64,67,72,76),5,3000,'abrazo');amores(a+.1,4,-21,79)
# 2 dos o tres noches; se muere
n=pal('vampiro no come');q=pal('en dos o tres')-.12;m=pal('se muere')-.12;corte(cor('b'),.2,8);cueva(cor('b'),cor('c'),-30,0,'la cueva');chilla(cor('b')+.2,-23,0,.75,2);pop(cor('b')+.5,-18,.9,'su comida');mal(n+.25,-21,'no come')
for i in range(3):
    t=q+(m-q)*i/3;golpe(t,-14+i,nombre=('una noche','dos noches','tres noches')[i]);camp(t+.03,67-3*i,-20,0,.8);tono(t+.1,.35,300-40*i,190-30*i,-25,.3)
corte(m,0,10,-22);triste(m+.1,1.1,-18,'se apaga');lat(m+.15,-13);lat(m+.75,-17)
# 3 un amigo le da de su comida
f=pal('un amigo');d=pal('su comida');b=pal('Boca a')-.12;corte(cor('c'),-.2,18,-21);cueva(cor('c'),cor('d'),-32,2.);aletea(f-.45,.8,-17,.8,.2,'llega volando');pop(f+.3,-17,1.,'su amigo');chilla(f+.4,-22,.3,.8,2);camp(d,76,-20,.2,.8,'comparte');corte(b,.2,20,-20)
for i in range(6):gota(b+.15+.2*i,-18-.4*i,.2-.06*i,.8+.09*i,'bebe' if i==0 else '')
acorde(b+.1,cor('d')-b-.1,-20,(57,60,64,69,72),21,2700,'vuelve a la vida');amores(b+.45,4,-23,76)
# 4 se acuerdan; al que dio le dan mas; al que dijo que no
h=pal('Al que ha')-.12;j=pal('le dan más');k=pal('Al que les')-.12;o=pal('que no');w=pal('a veces')-.1;corte(cor('d'),.2,28);cueva(cor('d'),k,-33,1.)
for i in range(3):pop(cor('d')+.2+.17*i,-18,.85+.13*i,'se acuerda' if i==0 else '')
corte(h,-.2,30);pop(h+.17,-17,1.,'ha dado');camp(h+.2,79,-20,.1,.7)
for i in range(4):gota(j-.15+.17*i,-16,.4*(-1)**i,.8+.12*i,'le dan más' if i==0 else '')
acorde(j,k-j,-20,(60,64,67,72),31,2900,'');corte(k,.2,32);cueva(k,cor('e'),-31,2.);mal(o+.05,-15,'dijo que no');roce(w,.3,-19,300,2600,-.4,33,'se voltean');roce(w+.06,.3,-19,300,2600,.4,34);triste(w+.4,1.2,-20,'con hambre')
# 5 tu tambien le diste
l=pal('le diste');z=pal('no tenía')-.3;corte(cor('e'),-.2,40);amb('q_pajaros',cor('e'),z,-35,300,8000,0,'de día');pop(cor('e')+.15,-17,.9,'tú');gota(l+.15,-15,0,1.,'le das');camp(l+.35,79,-19,.2,.9);acorde(l,z-l+.1,-22,(60,64,67,71),41,2600,'');corte(z,.2,42,-23);triste(z+.35,1.1,-22,'no tenía nada')
# 6 la noche que te toco a ti no contesto
t_=pal('que te tocó');x=pal('no contestó');corte(cor('f'),0,48,-22);noche(cor('f'),cor('g'),-35,1,'noche');lat(cor('f')+.3,-15);gota(cor('f')+.6,-21,-.4,.6,'queda poco');teclas(t_,4,-22,.12,'llamas')
for i in range(2):
    for y in(0,.12):pip(x-.12+i*.62+y,-20,.10,440,'llamando' if i+y==0 else '',.1)
for i in range(4):pop(x-.12+.11*i,-22,.7,'')
mal(x+.55,-17,'no contestó')
# 7 no eras su amigo, eras su cena
e=pal('su amigo');r=pal('eras su')-.12;c=pal('eras su cena');corte(cor('g'),-.2,56,-20);pop(cor('g')+.2,-18,1.,'amigos');vacio(cor('g'),r,-31,(41,47,53),'');roce(e+.1,.2,-13,700,5000,0,57,'tachado');triste(e+.25,.7,-20);corte(r,0,58,-15);golpe(r+.02,-8,nombre='eras su cena');A(B('q_trueno',a=0,b=1.6),r,-14,.1,small=-10,big=-10,name='trueno');acorde(r+.05,33.2-r,-17,(36,42,48,54),59,1500,'el vampiro')
for i in range(2):A(modal(np.array([2600,4100,6100,8300]),[.35,.25,.16,.1],[1,.6,.4,.3],1.,.4,60+i),c+.3+.28*i,-21,.4*(-1)**i,small=-11,name='cubiertos' if i==0 else '')
lat(c+.3,-13)
redoble()
if __name__=='__main__':mezclar()
