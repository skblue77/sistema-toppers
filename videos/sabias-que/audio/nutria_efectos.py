"""Efectos y mezcla de LA NUTRIA.  python nutria_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
mar_=lambda a,b,g=-30,s0=0.,n='':amb('q_olas',a,b,g,60,6000,s0,n)
fon=lambda a,b,g=-30,s0=0.,n='':amb('q_agua',a,b,g,60,4000,s0,n)
def chilla(t,g=-20,p=0,k=1.,n=''):   # nutria: chillidito de agua (hecho con codigo)
    for i in range(2):
        d=.13;q=tt(d);f=k*(1300+180*i)*(1+.35*np.sin(np.pi*q/d));A((np.sin(TAU*np.cumsum(f)/SR)+.3*np.sin(2*TAU*np.cumsum(f)/SR))*env(d,[(0,0),(.02,1),(d*.6,.8),(d,0)]),t+.17*i,g-2*i,p,small=-14,name=n if i==0 else '')
def amarra(t,n=3,g=-18,nm=''):
    for i in range(n):roce(t+.24*i,.2,g,300,2600,.1*(-1)**i,30+i,nm if i==0 else '');glup(t+.12+.24*i,g-4,.1,.8+.15*i)
def zzz(a,b,g=-24):
    t=a
    while t<b-.4:A(B('q_respira',a=0,b=1.1),t,g,0,small=-15,name='duerme' if t==a else '');t+=1.6
# 1 se amarran mientras duermen
a=pal('se amarran');d=pal('mientras');mar_(0,cor('b'),n='el mar');golpe(0,-15,nombre='arranque');chilla(.25,-19,.1,1.,'la nutria');amarra(a-.05,3,-17,'se amarra');acorde(d-.2,cor('b')-d+.1,-23,(53,57,60,65),6,1900,'se duerme');zzz(d,cor('b'))
# 2 un alga; el mar no se las lleva
q=pal('un alga');h=pal('Así, el mar')-.12;w=pal('no se las');corte(cor('b'),.2,10);mar_(cor('b'),h,-30,2.);A(B('q_charco',a=0,b=.8),cor('b')+.1,-18,0,small=-12,name='gira en el agua');amarra(cor('b')+.35,3,-18);pop(q,-18,.9,'alga');corte(h,-.2,12,-22);mar_(h,cor('c'),-24,5.,'el mar bravo');A(B('q_viento',a=0,b=max(1.,cor('c')-h)),h,-26,0,small=-17);viaja(h+.1,1.6,-22,300,500,-.8,.8,'un tronco se va');camp(w+.1,84,-18,0,.9,'ella no');camp(w+.2,88,-20,0,.9)
# 3 la mama envuelve a su bebe
e=pal('envuelve');v=pal('y se va');k=pal('Y él flota')-.12;x=pal('esperándola');corte(cor('c'),.2,18);mar_(cor('c'),k,-31,1.);chilla(cor('c')+.2,-19,-.3,1.5,'el bebe');amarra(e-.05,3,-19,'lo envuelve');A(B('q_chapuzon'),v+.3,-14,.4,small=-10,name='se sumerge');bur(v+.6,-19,.4);pop(v+.5,-20,1.1,'comida');corte(k,0,20,-24);mar_(k,cor('d'),-32,3.);acorde(k+.1,cor('d')-k-.1,-25,(57,60,64,67),21,1800,'espera');chilla(x-.45,-21,-.2,1.5,'donde estas');chilla(x+.75,-23,.2,1.4)
# 4 por que aguanta; hasta el fondo
p=pal('Porque está')-.12;f=pal('hasta el fondo');corte(cor('d'),-.2,28,-21);mar_(cor('d'),p,-31,6.);pop(cor('d')+.05,-18,.7,'por que');corte(p,0,30,-24);fon(p,cor('e'),-27,0,'bajo el agua');tono(p,f-p+.2,420,70,-18,.4,'baja al fondo');bur(p+.3,-19,-.3);bur(p+.9,-20,.3);golpe(f+.25,-11,nombre='la roca');acorde(f+.2,cor('e')-f-.2,-19,(36,43,48,55),31,900,'agarrada')
# 5 una ola y se solto
o=pal('una ola');j=pal('Pero vino')-.12;s=pal('se soltó');corte(cor('e'),.2,38);mar_(cor('e'),j,-31,2.);roce(pal('te amarraste')-.1,.35,-18,300,2400,0,39,'el nudo');acorde(cor('e')+.1,j-cor('e'),-23,(60,64,67,71),40,2300,'los dos');amores(cor('e')+.4,4,-23,76);corte(j,-.2,42,-22);A(B('q_tormenta',a=0,b=max(1.5,cor('f')-j)),j,-23,0,small=-15,name='tormenta');sube(o-.3,s-o+.3,-15,60,1400,43,0,'la ola');A(B('q_chapuzon'),s-.05,-10,0,small=-7,big=-10,name='rompe');A(B('q_cinta',a=0,b=.5),s,-15,.1,small=-12,name='se suelta');tono(s+.15,1.,700,180,-19,.4,'se la lleva')
# 6 no fue el error
n=pal('no fue');corte(cor('f'),.2,50,-24);mar_(cor('f'),cor('g'),-32,4.);acorde(cor('f')+.1,cor('g')-cor('f')-.2,-24,(45,52,57,60),51,1600,'solo');pop(cor('f')+.12,-19,.7,'error');roce(n+.05,.2,-15,900,5000,0,52,'tachado');camp(n+.25,79,-19,0,1.,'no fue')
# 7 tambien iba flotando
t7=pal('que también')-.12;z=pal('iba flotando');corte(cor('g'),-.2,56,-22);mar_(cor('g'),33.25,-30,7.);roce(pal('fue agarrarte'),.3,-20,300,2400,0,57,'la cuerda');corte(t7,0,58,-26);tono(z-.35,.6,420,110,-18,.4,'no llega al fondo');bur(z-.2,-19,.3);pop(z+.05,-18,.8,'flota');pop(z+.3,-18,1.1,'aguanta');triste(z+.1,.9,-22);acorde(z+.3,33.2-z-.3,-18,(57,60,64,69,72),59,2800,'entiendes');lat(z+.35,-13)
redoble()
if __name__=='__main__':mezclar()
