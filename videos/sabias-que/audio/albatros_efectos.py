"""Efectos y mezcla de EL ALBATROS.  python albatros_efectos.py carpeta_con_musica_y_voz salida"""
from tanda3 import *
let=lambda t,g=-16,n='',pan=0:A(modal([420,830,1500],[.06,.03,.02],[1,.5,.3],.2,.8,2),t,g,pan,name=n)
def grazna(t,g=-18,pan=0,k=1.,nombre=''):x=B('q_gaviota');A(np.interp(np.arange(0,len(x)-1,k),np.arange(len(x)),x),t,g,pan,small=-15,name=nombre)
def aletea(t,n,g=-22,pan=0,paso=.11,s=0):
    for i in range(n):A(norm(filt(np.random.default_rng(80+s+i).standard_normal(n_(.1)),250,1800))*env(.1,[(0,0),(.03,1),(.1,0)]),t+paso*i,g,pan,small=-14)
def olas(a,b,g,s0=0,nombre=''):cama('q_olas',a,b,[(a,0),(a+.25,1),(b-.2,1),(b,0)],g,120,6500,s0,nombre)
def tormenta(a,b,g,s0=0,nombre=''):cama('q_tormenta',a,b,[(a,0),(a+.4,1),(b-.2,1),(b,0)],g,90,6000,s0,nombre)
def trueno(t,g=-12,s=0,nombre=''):A(norm(filt(np.random.default_rng(90+s).standard_normal(n_(1.3)),35,420))*env(1.3,[(0,0),(.02,1),(.2,.55),(.45,.7),(1.3,0)]),t,g,.1,name=nombre)
# 1 el divorcio
golpe(0,-13,nombre='arranque');A(coro(1.9,(60,64,67,72),[(0,0),(.3,1),(1.7,.9),(1.9,0)],3,2600),.15,-23,big=-8);grazna(.55,-22,-.3,.95,'dos albatros');grazna(1.0,-23,.3,1.15)
A(barrido(.14,[(0,2600),(.14,500)],.7,[(0,0),(.05,1),(.14,0)],4),2.10,-18);A(sub(.3,150,60,.03,.09,2.1,.5),2.24,-11,name='¡pum! el divorcio');A(B('q_pagina'),2.25,-18)
f=B('q_firma');A(f[:n_(.42)],2.42,-20,-.1,name='firman los dos');A(f[n_(.9):n_(1.35)],2.62,-21,.1);A(barrido(.4,[(0,500),(.4,1500)],.7,[(0,0),(.1,1),(.4,0)],6),2.96,-23,.2);pop(3.1,-17,.9,'el pez es mio')
# 2 el album
aire(3.78,.28,-16,400,2600,-.2,8,'barrido');A(B('q_pagina'),3.98,-15,0,name='el album de fotos')
for i,(z,m) in enumerate(((4.34,76),(5.22,79),(6.28,84))):A(B('q_camara'),z,-24,-.3+.3*i);pop(z,-18,.9+.1*i);camp(z+.05,m,-20,-.3+.3*i,.8)
A(coro(2.6,(60,64,67,71),[(0,0),(.5,1),(2.2,.8),(2.6,0)],9,2300),4.9,-25,big=-9)
# 3 el mapa
aire(7.58,.28,-17,400,2600,.2,14);olas(7.72,12.3,-31,1.,'el mar');let(8.62,-18)
for i in range(13):tic(8.15+.15*i,-24,1.+.03*i,-.5+.08*(i%2)*10*.1)
aletea(8.2,4,-24,-.3,.26);aletea(8.3,4,-24,.3,.26,9);pop(9.72,-19,.7,'¿donde estas?');pop(9.84,-20,.8);tono(10.42,1.0,330,760,-25,.3,'y vuelven');aletea(10.5,5,-22,0,.18,14)
camp(11.46,84,-17,-.1,.9,'juntos otra vez');camp(11.54,88,-18,.1,.9);let(11.52,-20)
# 4 cien parejitas
aire(12.09,.28,-17,400,2600,-.2,20)
for i in range(18):pop(12.34+.022*i,-27,.8+.03*i,'cien parejitas' if i==0 else '')
let(12.77,-19)
for i in range(4):crac(14.52+.22*i,-22,i,'cuatro se apagan' if i==0 else '');A(B('q_apaga'),14.52+.22*i,-22,-.3+.2*i)
camp(14.54,79,-21,0,.6)
# 5 el mar se calienta
aire(16.52,.28,-17,400,2400,.2,26);olas(16.66,19.4,-30,2.);tono(17.6,1.3,170,720,-23,.5,'sube el termometro');cama('q_burbujas',17.9,19.4,[(17.9,0),(18.5,1),(19.2,1),(19.4,0)],-29,200,5000,0,'el mar hierve')
A(modal([1500,2900],[.12,.07],[1,.5],.3,.3,3),18.9,-20,name='llega arriba');let(18.42,-22)
# 6 el doble
A(barrido(.25,[(0,700),(.25,2600)],.7,[(0,0),(.1,1),(.25,0)],30),19.2,-22);let(19.44,-20)
for i in range(8):crac(19.63+.10*i,-28,i,'ocho se apagan' if i==0 else '')
A(sub(.35,120,48,.05,.12,2.1,.5),19.70,-20,name='el doble')
# 7 contigo, mar en calma
aire(20.84,.3,-16,400,2800,-.2,36,'barrido');olas(20.98,26.7,-32,0.,'mar en calma');let(21.47,-18);A(coro(5.0,(60,64,67,72),[(0,0),(.6,1),(4.4,.8),(5.,0)],37,2300),21.2,-27,big=-9)
for i in range(5):camp(22.98+.17*i,[84,88,86,91,88][i],-23,-.3+.15*i,.4,'con risas' if i==0 else '')
A(B('q_monedas')[n_(5.86):n_(6.36)],24.86,-19,0,name='con dinero') if len(B('q_monedas'))>n_(6.4) else camp(24.7,91,-18,0,.6,'con dinero');pop(24.62,-18,.8)
# 8 la tormenta
tormenta(26.5,33.3,-27,0.,'la tormenta');A(barrido(.9,[(0,250),(.7,1100),(.9,700)],1.,[(0,0),(.6,1),(.9,0)],50),26.5,-21,name='se oscurece');trueno(27.46,-15,0,'¡trueno!');trueno(27.87,-19,1);A(barrido(.6,[(0,900),(.6,250)],.7,[(0,0),(.2,1),(.6,0)],51),27.7,-24,.3);A(B('q_chapuzon'),28.28,-17,.4,name='se cae el dinero')
# 9 se quita el salvavidas
aire(28.59,.28,-20,300,2000,.2,56);A(barrido(.35,[(0,500),(.35,1500)],.6,[(0,0),(.15,1),(.35,0)],57),29.22,-24);A(barrido(.4,[(0,1200),(.4,350)],.7,[(0,0),(.1,1),(.4,0)],58),29.6,-22,-.1,name='tira el salvavidas');aletea(29.78,2,-15,.2,.2,60);pop(30.3,-22,.6)
# 10 vuela al mar tranquilo
aletea(30.62,8,-19,.1,.17,70);A(barrido(1.3,[(0,500),(.6,1700),(1.3,700)],.7,[(0,0),(.4,1),(1.3,0)],71),30.6,-24,.2,name='se va volando');rm_=B('q_remos')
for i in range(2):A(fade(rm_[n_(.1):n_(.9)],.02,.2),30.75+1.1*i,-26,-.5,name='tu sigues remando' if i==0 else '')
A(coro(1.2,(64,67,72),[(0,0),(.2,1),(1.,.8),(1.2,0)],72,2800),31.9,-24,.4,big=-9);camp(31.98,84,-22,.4,.8)
A(barrido(.55,[(0,180),(.55,1600)],1.1,[(0,0),(.5,1),(.55,0)],55),32.75,-20,name='crece con el redoble');A(B('q_apaga'),33.255,-6,.3,small=-10,big=-16,name='se apaga');A(sub(.7,95,34,.08,.26,2.,.4),33.3,-9,big=-14)
clip_final()
if __name__=='__main__':mezclar()
