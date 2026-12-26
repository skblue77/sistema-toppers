"""Efectos y mezcla de EL CUERVO.  python cuervo_efectos.py carpeta_con_musica_y_voz salida"""
from tanda4 import *
G5=[(.05,.32),(.64,.90),(1.15,1.42),(1.80,2.08),(2.50,2.78),(3.20,3.48)]
def craa(t,g=-15,k=0,pan=0,n=''):a,b=G5[k%6];A(tomar('q_cuervo',a-.03,b+.05,1.,200,9000,.01,.06),t,g,pan,small=-14,name=n)
def parque(a,b,g=-36,s0=0.):cama('q_carricero',a,b,[(a,0),(a+.2,1),(b-.2,1),(b,0)],g,900,9000,s0,'parque' if s0==0 else '')
ala=lambda t,g=-19,p=0,n='':A(B('q_alas',a=0,b=.7),t,g,p,small=-14,name=n)
# 1 no olvida la cara
n=pal('no olvida');d=pal('de quien');parque(0,cor('b'));golpe(0,-14,nombre='arranque');craa(.02,-18,0,-.1,'cuervo');roce(n-.12,.2,-20,900,5000,.3,1,'cartel');let(n,-18);tono(d-.05,1.,220,150,-24,.3,'el dano');roce(d-.05,.18,-21,900,4500,.3,2,'tacha');roce(d+.12,.18,-21,900,4500,.3,3);craa(d+.42,-17,2,-.1)
# 2 la mascara
p=pal('se puso');b=pal('y atrapó')-.12;s=pal('a siete');corte(cor('b'),-.2,8);A(B('q_tela'),p+.05,-19,0,small=-14,name='se pone la mascara');let(p+.4,-19);corte(b,.2,10,-16,'red')
for i in range(7):pop(b+.1+.13*i,-22,.8+.06*i,'atrapa' if i==0 else '')
golpe(b+.32,-15,nombre='cae la red')
for i,k in enumerate((1,3,4)):craa(b+.42+.3*i,-19-i,k,-.4+.4*i,'gritan' if i==0 else '')
# 3 los marco, los solto
m=pal('marcó')-.06;h=pal('soltó')-.12;corte(cor('c'),.2,16);let(m+.12,-13,'clic: anillo');camp(m+.14,88,-26,.2,.8);corte(h,-.2,18)
for i in range(6):ala(h+.03+.14*i,-19-i*.6,-.4+.16*i,'vuelan' if i==0 else '')
craa(h+.5,-22,5,.4)
# 4 anos despues
q=pal('salió');z=pal('la misma');corte(cor('d'),.2,24)
for i in range(6):A(tomar('q_pagina',.02,.16,1.15,500,9000,.004,.05),cor('d')+.12+.12*i,-23,-.3,small=-15,name='pasan los anos' if i==0 else '')
for i in range(int((cor('e')-q)/.39)):pasito(q+.05+.39*i,-22,-.4+.08*i,i,'pasos' if i==0 else '')
craa(z+.25,-15,0,.4,'lo reconocio');craa(z+.6,-16,3,.4)
# 5 los 53
g=pal('gritaron')-.62;corte(cor('e'),-.2,32);parque(cor('e'),g,-34,1.)
for i in range(18):patita(cor('e')+.16+.066*i,-25,-.7+.08*i,i,'se posan' if i==0 else '')
golpe(g+.05,-14,nombre='gritan todos');cama('q_cuervos',g,cor('f')+.1,[(g,0),(g+.05,1),(cor('f')-.1,1),(cor('f')+.1,0)],-16,250,9000,.2,'47 cuervos gritando')
# 6 solo siete
s=pal('a siete',1);corte(cor('f'),.2,40);tono(cor('f')+.1,.9,300,180,-25,.3,'se apagan');parque(cor('f'),cor('g'),-37,2.)
for i in range(3):camp(s-.72+.09*i,(76,79,84)[i],-23,.1,.7,'los siete' if i==0 else '')
# 7 a la primera
p=pal('a la primera');corte(cor('g'),-.2,46);A(B('q_lapiz',a=.1,b=.9),cor('g')+.2,-24,.2,small=-14,name='pizarra');golpe(p+.02,-13,nombre='sello');craa(p+.4,-21,1,-.2)
# 8 una vez, dos, tres
corte(cor('h'),.2,52)
for i,w in enumerate(('una vez','Dos','Tres')):a=pal(w);golpe(a-.02,-13+i,nombre='golpe' if i==0 else '');crac(a+.02,-20,i+1);roce(a+.12,.12,-23,1500,6000,0,60+i,'curita' if i==0 else '')
# 9 vuelve; le abres
v=pal('vuelve');z=pal('con la misma');p=pal('la puerta');h=pal('le abres')-.12;corte(cor('i'),-.2,60)
for i in range(4):pasito(cor('i')+.15+.3*i,-21+i,0,i,'pasos' if i==0 else '')
acorde(v,1.5,-26,(57,60,64,69),61,2000);A(B('q_camara'),z+.02,-22,0,small=-14,name='la misma cara');corte(h,.2,62)
for i in range(4):craa(h+.12+.33*i,-18,i,-.7,'el cuervo avisa' if i==0 else '')
for i in range(3):A(sub(.09,190,120,.006,.03,1.6,.5),h+.05+.13*i,-18,.2,small=-12,name='toc toc' if i==0 else '')
A(B('q_puerta'),p-.6,-17,.1,small=-10,name='abre la puerta')
redoble()
if __name__=='__main__':mezclar()
