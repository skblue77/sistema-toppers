"""Efectos y mezcla de LA LUCIERNAGA.  python luciernaga_efectos.py carpeta_con_musica_y_voz salida"""
from tanda3 import *
def foco(t,g=-14,m=83,pan=0,d=.3,nombre=''):   # cada destello suena a campanita de vidrio
    camp(t,m,g,pan,d,nombre);A(np.sin(TAU*nota(m-12)*tt(.12))*env(.12,[(0,0),(.01,1),(.12,0)]),t,g-6,pan,small=-14)
def codigo(L,g,m,pan=0,nombre=''):
    for i,(a,d) in enumerate(L):foco(a,g,m,pan,.2+d,nombre if i==0 else '')
noche=lambda a,b,g=-33,n='':(cama('q_grillos',a,b,[(a,0),(a+.15,1),(b-.15,1),(b,0)],g,1500,9000,(a*1.7)%3,n))
# 1 gancho
golpe(0,-12,nombre='arranque');noche(0,4.0,-30,'noche con grillos de verdad')
codigo([(.35,.16),(.95,.16),(1.25,.34),(1.95,.16),(2.5,.16),(2.8,.4)],-14,83,.1,'luz coqueta');aire(2.4,1.2,-20,300,1500,.1,3)
for i in range(3):pop(1.62+.4*i,-21,1.4+.1*i)
A(modal([2300,3900,5600,7400],[.35,.22,.14,.08],[1,.7,.5,.3],1.2,.6,4),4.0,-13,.2,big=-10,name='cuchillo y tenedor');golpe(4.02,-12,nombre='¡para comer!',f=130);A(barrido(.3,[(0,3000),(.3,7000)],.6,[(0,0),(.05,1),(.3,0)],5),4.32,-20,.3)
# 2 cada especie, su codigo
aire(4.85,.32,-14,400,3000,-.2,8,'barrido');noche(4.85,8.24,-35)
for i in range(3):pop(4.97+.26*i,-16,1+.15*i)
C=[[(0,.13)],[(0,.13),(.32,.13)],[(0,.42),(.62,.13)]]
for j in range(3):
    for i in range(3):
        if 5.05+1.28*j>4.97+.26*i:codigo([(5.05+1.28*j+a,d) for a,d in C[i]],-18,(76,81,88)[i],(-.4,0,.4)[i],'tres codigos distintos' if i+j==0 else '')
# 3 el macho espera
aire(8.24,.28,-17,400,2600,.2,11);noche(8.24,11.62,-31);codigo([(8.62,.13),(8.94,.13),(9.2,.13)],-11,83,-.3,'el brilla')
q=tt(1.4);A(norm(filt(np.random.default_rng(2).standard_normal(len(q)),200,2500))*(.5+.5*np.sin(TAU*17*q))*env(1.4,[(0,0),(.1,1),(1.3,1),(1.4,0)]),8.3,-31,-.3,name='alitas')
for i in range(5):tic(9.7+.2*i,-19,.85 if i%2 else 1.,0)
for z in(9.98,10.28):A(np.sin(TAU*4600*tt(.22))*np.clip(np.sin(TAU*30*tt(.22)),0,1)*env(.22,[(0,0),(.03,1),(.18,1),(.22,0)]),z,-20,.5,name='cri… cri…' if z<10 else '')
codigo([(10.72,.13),(11.04,.13),(11.3,.13)],-12,88,.5,'¡le contestan!');A(coro(.8,(64,71,76),[(0,0),(.2,1),(.8,0)],20,2400),10.8,-20,big=-8)
# 4 otra se sabe el codigo
aire(11.62,.3,-16,300,1800,-.2,14);noche(11.62,14.45,-34);A(coro(2.6,(40,47,53),[(0,0),(.5,1),(2.2,1),(2.6,0)],21,900),11.75,-20,big=-9,name='algo trama')
A(B('q_pagina'),11.75,-11,.1,name='su libreta de codigos');codigo([(12.2,.13),(12.42,.13)],-15,76,.1);codigo([(12.95,.4)],-15,81,.1);A(B('q_pagina'),12.55,-17,.1);codigo([(13.55,.13),(13.87,.13),(14.13,.13)],-12,83,.1,'¡este!');A(modal([420,830,1500],[.06,.03,.02],[1,.5,.3],.2,.8,2),13.5,-14)
# 5 le contesta igualito, y el baja
aire(14.45,.28,-17,400,2600,.2,17);noche(14.45,19.2,-34)
for a in(14.75,15.0,15.24,15.9,16.15,16.39):foco(a,-14,83,-.4,.25,'los dos al mismo ritmo' if a<14.8 else '');foco(a+.02,-15,88,.4,.25)
A(modal([420,830,1500],[.06,.03,.02],[1,.5,.3],.2,.8,2),16.05,-13);aire(17.05,.25,-17,400,2600,0,19)
q=tt(1.6);A(norm(filt(np.random.default_rng(5).standard_normal(len(q)),250,3000))*(.5+.5*np.sin(TAU*19*q))*env(1.6,[(0,0),(.1,1),(1.5,1),(1.6,0)]),17.15,-24,0,name='baja volando')
q=tt(1.55);A(norm(np.sin(TAU*np.cumsum(np.interp(q,[0,1.55],[1250,420])*(1+.03*np.sin(TAU*7*q)))/SR))*env(1.55,[(0,0),(.1,1),(1.4,.8),(1.55,0)]),17.2,-20,0,small=-14,name='feliz')
for i,m in enumerate((76,79,83,88)):camp(17.3+.14*i,m,-18,-.2+.1*i,.4)
A(coro(1.1,(40,46,52),[(0,0),(.8,1),(1.1,.6)],22,900),18.1,-17,big=-9,name='lo estan esperando')
# 6 ñam
A(barrido(.42,[(0,300),(.4,2600),(.42,2600)],.9,[(0,0),(.38,1),(.42,0)],23),19.2,-12);clon(19.6,-10,.7,0,'¡ÑAM!');A(B('q_mordida'),19.61,-9,0,big=-10,name='mordida de verdad');golpe(19.62,-10,f=140)
tono(19.75,.55,900,260,-17,.2,'cae el corbatin');bolita(20.35,-16,.8,0);bolita(20.55,-21,.9,0)
# 7 a ti tambien
aire(20.7,.3,-15,400,3000,-.2,26,'barrido')
for i,(a,b) in enumerate(((21.1,1),(21.55,0),(21.95,1),(22.35,0))):
    if b:envia(a,-17,.2,30+i,'le escribes' if i==0 else '')
    else:notif(a,-14,.3,0,'contesta perfecto' if i==1 else '')
codigo([(21.15,.12),(21.38,.12),(21.6,.12),(22.0,.12),(22.23,.12),(22.45,.12)],-19,83,0,'el mismo ritmo de luz')
# 8 coincidencias
for s,(a,b) in enumerate(((23.02,24.72),(25.68,27.32))):
    aire(a,.3,-15,400,3000,.2*(-1)**s,34+s);pop(a+.18,-14,1.);camp(a+.95,79,-15,-.3,.5,'te gustaba' if s==0 else 'querias algo serio');pop(b,-13,1.25);camp(b+.18,84,-13,.3,.6,'a ella tambien' if s==0 else 'ella tambien');A(modal([420,830,1500],[.06,.03,.02],[1,.5,.3],.2,.8,2),b+.3,-13)
for i,m in enumerate((71,74,76)):camp(23.45+.16*i,m,-17,0,.5,'una cancion' if i==0 else '')
A(brillo(.7,[(0,18),(.7,4)],36,nota(88)),26.1,-19,name='anillo')
A(coro(.85,(40,46,52),[(0,0),(.5,1),(.85,.2)],37,900),27.6,-18,big=-9,name='se asoma');codigo([(27.75,.12),(28.0,.12)],-20,83,.5)
# 9 no era tu alma gemela
aire(28.42,.28,-17,400,2600,0,38);A(barrido(.5,[(0,400),(.45,1800),(.5,1800)],.8,[(0,0),(.45,1),(.5,0)],39),28.55,-17);golpe(29.05,-11,nombre='encajan');camp(29.05,83,-13,0,.8);camp(29.1,88,-15,.2,.8)
A(barrido(.25,[(0,800),(.12,2600),(.25,900)],.7,[(0,0),(.12,1),(.25,0)],40),29.48,-14,.2);A(sub(.12,260,150,.02,.03,1.6,.5),29.70,-10,.2,name='es de carton');A(filt(np.random.default_rng(8).standard_normal(n_(.12)),300,2500)*np.exp(-tt(.12)/.02),29.70,-14,.2);tono(29.74,.35,300,170,-19,.5)
A(sub(.12,220,120,.02,.04,1.6,.5),30.2,-15,.2)
# 10 tu codigo
aire(30.25,.32,-14,400,2600,-.2,44,'barrido');noche(30.25,33.25,-36);A(B('q_pagina'),30.3,-13,0,name='su libreta');
for i in range(4):A(tomar('q_lapiz',.2+.4*i,.45+.4*i,1.1) if len(banco('q_lapiz'))>n_(2.2) else toque(i),30.66+.2*i,-15,-.2,name='tu codigo, copiado' if i==0 else '');tic(30.72+.2*i,-16,1.2)
A(B('q_pagina'),31.80,-6,0,small=-12,name='pasa la pagina: el que sigue');golpe(32.38,-13)
final_nota(31.1)
for z in(32.72,32.80,32.88):A(modal([3200,5100],[.01,.006],[1,.5],.05,.7,int(z*100)),z,-20,name='parpadea' if z<32.75 else '')
clip_final()
if __name__=='__main__':mezclar()
