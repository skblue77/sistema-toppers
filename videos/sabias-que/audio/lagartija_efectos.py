"""Efectos y mezcla de LA LAGARTIJA.  python lagartija_efectos.py carpeta_con_musica_y_voz salida"""
from tanda3 import *
let=lambda t,g=-16,n='',pan=0:A(modal([420,830,1500],[.06,.03,.02],[1,.5,.3],.2,.8,2),t,g,pan,name=n)
def patitas(a,b,paso,g,p0=-.3,p1=.3,nombre=''):   # pasitos rapidos
    for i,z in enumerate(np.arange(a,b,paso)):pan=float(np.interp(z,[a,b],[p0,p1]));A(toque(520+60*(i%3)),z,g-(i%2)*2,pan,name=nombre if i==0 else '');A(norm(filt(np.random.default_rng(i).standard_normal(n_(.04)),1500,6000))*env(.04,[(0,1),(.04,0)]),z,g-7,pan,small=-15)
def corcho(t,g=-10,pan=0,nombre=''):A(B('q_corcho'),t,g,pan,small=-13,name=nombre)
def jardin(a,b,g,nombre='',s=0):grillos(a,b,[(a,0),(a+.2,1),(b-.2,1),(b,0)],g,s,nombre)
def viento(a,b,g,nombre='',s0=0):cama('q_ventisca',a,b,[(a,0),(a+.25,1),(b-.2,1),(b,0)],g,150,2600,s0,nombre)
# 1 la pisan
golpe(0,-13,nombre='arranque');jardin(0,5.45,-42,'jardin');patitas(.1,1.55,.105,-20,-.5,0,'corre')
A(barrido(.2,[(0,2200),(.2,400)],.8,[(0,0),(.1,1),(.2,.2)],4),1.44,-22,-.2);A(sub(.4,110,45,.04,.13,2.2,.5),1.63,-14,-.2,name='¡zas! la pisan');A(filt(np.random.default_rng(5).standard_normal(n_(.35)),300,3200)*env(.35,[(0,0),(.02,1),(.35,0)]),1.64,-27,-.2)
pop(2.33,-18,1.3,'se despide');tono(2.45,.55,260,620,-24,.4,'se estira',-.1);corcho(3.03,-10,0,'¡pop! suelta la cola');pop(3.05,-15,.7);patitas(3.16,3.7,.075,-19,0,.7)
# 2 viva
A(barrido(.5,[(0,500),(.4,2400),(.5,1800)],.8,[(0,0),(.2,1),(.5,.2)],7),3.8,-18,name='barrido');patitas(4.0,5.35,.085,-21,-.4,.2);let(4.76,-17,'¡viva!');camp(4.78,84,-20,0,.6);camp(4.86,88,-22,.1,.6)
# 3 pieza de juguete
aire(5.26,.28,-17,400,2600,-.2,12);A(sub(.25,150,65,.03,.08,2.,.5),5.70,-14,-.3,name='¡te tengo!');q=tt(.75);A(norm(filt(np.random.default_rng(13).standard_normal(len(q)),400,2400)*(.5+.5*np.sin(TAU*24*q)))*env(.75,[(0,0),(.6,1),(.75,0)]),6.2,-29)
A(modal([900,2100,3800],[.02,.012,.008],[1,.7,.4],.08,1.3,14),6.97,-12,0,name='¡clic! como juguete');corcho(6.98,-18)
# 4 baila sola
aire(7.4,.28,-16,400,2800,.2,20,'barrido')
bt=60/126
for i in range(8):   # musica de baile corta
    z=7.56+bt*i
    if z>11.0:break
    A(sub(.2,130,48,.03,.08,2.4,.5),z,-19,0,name='la cola baila' if i==0 else '');A(filt(np.random.default_rng(30+i).standard_normal(n_(.05)),6000,12000)*env(.05,[(0,1),(.05,0)]),z+bt/2,-28,.2)
    for j,m in enumerate((45,57,48,57)):A(np.tanh(2*np.sin(TAU*nota(m+[0,0,3,3,5,5,0,0][i])*tt(.10)))*env(.10,[(0,0),(.004,1),(.10,0)]),z+bt*j/4,-29,-.15)
let(8.96,-18,'',.3);pop(9.8,-17,1.)
for i in range(11):tic(9.86+.08*i,-21,1.+.04*i,.4)
camp(10.76,86,-18,.4,.9,'media hora')
# 5 el gato
aire(11.08,.28,-17,400,2400,-.2,44);jardin(11.22,14.9,-42);q=tt(2.6);A(norm(np.sin(TAU*np.cumsum(330+60*np.sin(TAU*1.6*q))/SR))*env(2.6,[(0,0),(.4,1),(2.2,.8),(2.6,0)]),12.15,-31,0,big=-10,name='hipnotizado');pop(12.42,-19,.6)
for i in range(6):A(norm(filt(np.random.default_rng(45+i).standard_normal(n_(.09)),500,2600))*env(.09,[(0,0),(.03,1),(.09,0)]),11.35+.55*i,-26,.1*(-1)**i)
patitas(13.05,14.7,.12,-24,-.7,.7,'ella ya se fue');let(13.34,-20,'',-.4)
# 6 le cuesta
aire(14.66,.28,-18,400,2200,.2,50);jardin(14.8,17.75,-42);patitas(14.95,17.6,.33,-20,-.1,.1,'corre lento');pop(15.02,-19,.5)
A(barrido(1.4,[(0,300),(1.,900),(1.4,500)],.7,[(0,0),(.8,1),(1.4,0)],51),16.1,-27,.0,name='la rebasa un caracol');A(modal([1250,2300],[.12,.08],[1,.5],.3,.3,9),17.02,-21,.3)
# 7 le crece otra
aire(17.52,.28,-17,400,2600,-.2,56)
for i in range(5):A(B('q_pagina'),17.8+.28*i,-20,-.3,name='pasan los meses' if i==0 else '')
tono(18.3,1.0,240,820,-25,.3,'le crece',.2);corcho(19.27,-17,.2);A(B('q_premio'),19.3,-27,0,name='una cola nueva');camp(19.32,88,-21,.2,.8);let(19.57,-20)
# 8 el hilo
aire(20.18,.28,-17,300,2000,.2,60);viento(20.32,23.3,-36,'noche con viento');tono(20.45,.5,150,190,-28,.4);let(21.67,-19,'',.3)
for i in range(3):A(barrido(.3,[(0,500),(.15,1100),(.3,500)],.6,[(0,0),(.15,1),(.3,0)],61+i),22.42+.24*i,-27,.3)
# 9 mensaje, foto, tal vez
viento(23.1,26.95,-37,'',3.)
for i,z in enumerate((23.32,24.49,25.49)):tono(z-.02,.16,190,430,-19,.5,'un tiron del hilo' if i==0 else '',.1);A(sub(.12,170,90,.02,.04,1.8,.5),z+.02,-18,0)
notif(23.42,-20,.3,0,'mensaje');A(B('q_camara'),24.62,-21,.3,name='foto');pop(25.6,-17,.8);camp(25.66,79,-22,.3,.8,'tal vez')
# 10 es el viento
viento(26.8,29.95,-28,'solo es el viento',5.);A(coro(2.0,(52,59,64),[(0,0),(.8,1),(1.6,.7),(2.0,0)],70,1500),27.3,-26,big=-9);let(28.82,-19)
# 11 sueltalo
aire(29.66,.28,-18,300,2000,0,74);viento(29.8,31.0,-34,'',1.);tono(29.95,.22,170,150,-28,.4);A(barrido(.7,[(0,400),(.45,2600),(.7,3600)],.8,[(0,0),(.2,1),(.7,0)],75),30.26,-20,.1,name='lo sueltas')
for i,m in enumerate((76,79,83)):camp(30.34+.09*i,m,-23,-.2+.2*i,.9)
# 12 doler y salvar
A(sub(.22,95,48,.04,.08,2.2,.5),31.05,-15,name='late');A(sub(.18,80,42,.04,.06,2.,.5),31.22,-19);A(sub(.22,95,48,.04,.08,2.2,.5),31.6,-16);A(sub(.18,80,42,.04,.06,2.,.5),31.77,-20)
A(coro(1.45,(60,64,67,72,76),[(0,0),(.4,1),(1.2,1),(1.45,0)],80,3200),31.85,-19,big=-7,name='caminas a la luz')
for i in range(3):pasito(32.05+.39*i,-22,0,6*i)
A(barrido(.55,[(0,180),(.55,1600)],1.1,[(0,0),(.5,1),(.55,0)],55),32.75,-21,name='crece con el redoble');A(sub(.7,95,34,.08,.26,2.,.4),33.3,-9,big=-14)
clip_final()
if __name__=='__main__':mezclar()
