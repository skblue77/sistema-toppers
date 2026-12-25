"""Efectos y mezcla de EL CORAZON DE HIELO.  python hielo_efectos.py carpeta_con_musica_y_voz salida"""
from tanda3 import *
let=lambda t,g=-15,n='',pan=0:A(modal([420,830,1500],[.06,.03,.02],[1,.5,.3],.2,.8,2),t,g,pan,name=n)
def viento(a,b,g,nombre='',s0=0):cama('q_ventisca',a,b,[(a,0),(a+.25,1),(b-.2,1),(b,0)],g,150,2600,s0,nombre)
def pip(t,g=-20,d=.10,nombre='',pan=.15):q=tt(d);A(norm(np.sin(TAU*980*q)+.15*np.sin(TAU*1960*q))*env(d,[(0,0),(.006,1),(d-.02,.9),(d,0)]),t,g,pan,small=-14,name=nombre)
def cuac(t,g=-20,k=1.,pan=0,s=0,nombre=''):d=.17;q=tt(d);f=np.interp(q,[0,.04,d],[210,260,170])*k;x=np.mod(np.cumsum(f)/SR,1)*2-1;A(norm(filt(x,700,2300))*env(d,[(0,0),(.015,1),(.09,.8),(d,0)]),t,g,pan,small=-15,name=nombre)
def cruje(t,g=-18,i=0,pan=0,nombre=''):a,b=((3.95,4.35),(.42,.75),(1.28,1.7),(4.75,5.0))[i%4];A(tomar('q_hielo',a,b,1.,180,9000,.004,.08),t,g,pan,small=-14,name=nombre)
def cruje2(t,g=-22,i=0,pan=0,nombre=''):a,b=((.08,.34),(3.08,3.4),(4.18,4.45),(5.5,5.75))[i%4];A(tomar('q_hielo2',a,b,1.,300,9000,.004,.06),t,g,pan,small=-14,name=nombre)
def gota(t,g=-18,i=0,pan=0,k=1.,nombre=''):a,b=((.02,.42),(.48,.95),(3.32,3.8))[i%3];A(tomar('q_goteo',a,b,k,250,9000,.004,.10),t,g,pan,small=-12,name=nombre)
def hielo_(t,g=-18,k=1.,pan=0,nombre=''):A(modal(np.array([1500,2650,4300])*k,[.05,.03,.02],[1,.55,.3],.22,.7,int(t*53)),t,g,pan,small=-14,name=nombre);A(sub(.07,260,130,.01,.03,1.7,.5),t,g-2,pan)
def lat(t,g=-11,nombre=''):A(sub(.26,92,46,.02,.08,2.,.5),t,g,0,name=nombre);A(sub(.22,78,42,.02,.07,2.,.5),t+.17,g-4)
# 1 el monitor
golpe(0,-13,nombre='arranque')
for i,z in enumerate((.35,1.0,1.65,2.3)):pip(z,-21,nombre='pip... pip... del monitor' if i==0 else '')
A(sub(.35,110,40,.02,.12,2.,.4),2.96,-15,name='se para');pip(3.0,-29,.78,'linea plana');pop(3.52,-17,1.3,'guiña el ojo')
# 2 se van los patos
aire(3.88,.28,-17,400,2600,-.2,8,'barrido');viento(4.0,7.3,-35,'llega el frio')
for i,(z,k) in enumerate(((4.12,1.),(4.42,1.12),(4.92,.94),(5.2,1.06))):cuac(z,-25,k,-.5+.32*i,i,'cuac, se van los patos' if i==0 else '')
for i in range(8):A(norm(filt(np.random.default_rng(20+i).standard_normal(n_(.09)),250,1400))*env(.09,[(0,0),(.03,1),(.09,0)]),4.1+.17*i,-29,-.5+.13*i)
# 3 se tapa y se congela
pop(5.5,-18,.8);A(norm(filt(np.random.default_rng(31).standard_normal(n_(.34)),1200,7000))*env(.34,[(0,0),(.06,1),(.2,.5),(.34,0)]),5.78,-23,name='se tapa con una hoja');A(sub(.1,190,95,.012,.035,1.6,.5),6.1,-19)
A(barrido(.34,[(0,900),(.34,5200)],.6,[(0,0),(.2,1),(.34,0)],33),6.36,-27,name='se congela');cruje(6.6,-19,0,0,'¡cric!');cruje2(6.78,-25,1,.3);vidrio(6.95,-25,1.2,3,.2)
# 4 no respira, no se mueve, no late
aire(7.27,.26,-18,400,2400,.2,40);viento(7.4,10.3,-37,'',3.)
for i,z in enumerate((7.85,8.95,9.85)):A(sub(.14,240-20*i,95,.015,.05,1.8,.6),z,-15-(i==2),.15,small=-14,name='tres sellos' if i==0 else '');A(toque(210+i),z,-21,.15)
# 5 alaska
aire(10.36,.28,-17,400,2400,-.2,50);viento(10.5,13.3,-32,'nieva en Alaska',1.);A(coro(2.7,(52,59,64,67),[(0,0),(.5,1),(2.2,.8),(2.7,0)],51,1800),10.55,-27,big=-10)
for i in range(7):A(tomar('q_pagina',.02,.2,1.1,500,9000,.004,.05) if len(banco('q_pagina'))>n_(.25) else toque(230+i),10.75+.34*i,-24,.35,small=-15,name='pasan los meses' if i==0 else '')
let(12.57,-18,'',.0)
# 6 el zorro
aire(13.34,.26,-18,400,2400,.2,60);viento(13.45,15.1,-36,'',4.)
for i,z in enumerate((13.62,13.74,14.1)):hielo_(z,-19,1.,-.3,'toc toc en el hielo' if i==0 else '')
A(barrido(.2,[(0,700),(.2,1500)],.6,[(0,0),(.08,1),(.2,0)],62),14.45,-26,.2,name='se quita el gorro');pop(14.62,-20,.9,'le deja una flor');A(coro(.75,(57,60,64),[(0,0),(.15,1),(.55,.8),(.75,0)],63,1700),14.35,-26,big=-9)
# 7 azucar
aire(15.12,.3,-17,300,2200,-.2,70,'barrido');A(coro(3.3,(60,64,67,72),[(0,0),(.8,.6),(2.4,1),(3.3,0)],71,2400),15.3,-26,big=-8,name='por dentro')
for i in range(20):pasito(15.4+.155*i,-25,-.5+.05*i,i)
for i in range(15):A(sub(.11,170+8*(i%4),85,.012,.04,1.6,.5),16.51+.10*i,-22,-.4+.055*i,small=-15,name='sacos de azucar' if i==0 else '')
for i in range(8):camp(16.6+.2*i,(84,88,91,96)[i%4],-31,-.4+.1*i,.4)
camp(17.82,79,-19,0,.9,'protegido');camp(17.90,84,-21,.2,.9);A(barrido(.45,[(0,700),(.4,2600),(.45,2600)],.7,[(0,0),(.2,1),(.45,0)],72),17.62,-25)
# 8 primavera
aire(18.7,.3,-17,400,2800,.2,80,'barrido');cama('q_carricero',18.9,21.5,[(18.9,0),(19.7,1),(21.2,1),(21.5,0)],-35,900,9000,0,'pajaritos de primavera');camp(18.98,76,-21,-.2,.7);A(coro(2.5,(60,67,72,76),[(0,0),(.8,1),(2.1,.8),(2.5,0)],81,2800),18.95,-26,big=-8)
for i,z in enumerate((19.25,19.62,20.0,20.35,20.62,20.98,21.3)):gota(z,-21,i,-.4+.13*i,1.+.05*(i%3),'gotea el hielo' if i==0 else '')
# 9 el corazon
cruje(21.50,-26,1,.1,'se raja');lat(21.86,-9,'¡PUM!');A(sub(.5,84,38,.05,.17,2.,.4),21.86,-13,big=-12);cruje(21.90,-23,0,-.1);vidrio(21.95,-26,1.1,5,.2)
for i in range(6):A(modal([2300+300*i,3900+200*i],[.03,.02],[1,.5],.1,.5,i),22.05+.06*i,-29,-.5+.2*i)
lat(22.28,-10)
# 10 te congelaste
aire(22.73,.3,-16,400,2400,-.2,90,'barrido');viento(22.85,25.6,-32,'entra la nieve por la puerta',2.)
A(barrido(.7,[(0,700),(.7,4200)],.6,[(0,0),(.4,1),(.7,0)],91),23.42,-28,-.2);
for i,z in enumerate((23.5,23.78,24.02,24.25)):(cruje if i%2 else cruje2)(z,-24,i,-.3+.1*i,'te vas congelando' if i==0 else '')
for i in range(5):A(norm(filt(np.random.default_rng(92+i).standard_normal(n_(.13)),900,5200))*env(.13,[(0,0),(.02,1),(.06,.5),(.13,0)]),24.52+.2*i,-20-1.5*i,.5,small=-15,name='ella se va' if i==0 else '')
# 11 todo rebota
aire(25.6,.26,-18,400,2400,.2,100);A(coro(2.6,(50,57,62,65),[(0,0),(.4,1),(2.1,.8),(2.6,0)],101,1500),25.75,-28,big=-10)
for i,z in enumerate((26.15,26.65,27.4,27.9)):hielo_(z,-16,1.+.06*i,-.4 if i%2 else .4,'todo rebota en el hielo' if i==0 else '');A(barrido(.22,[(0,1500),(.22,500)],.6,[(0,0),(.05,1),(.22,0)],102+i),z+.03,-26,-.4 if i%2 else .4)
# 12 estas en invierno
aire(28.37,.28,-18,400,2400,-.2,110);let(28.64,-19);A(barrido(.18,[(0,900),(.18,2600)],.6,[(0,0),(.08,1),(.18,0)],111),29.0,-22,name='tacha roto')
A(barrido(.6,[(0,400),(.5,2200),(.6,2200)],.7,[(0,0),(.3,1),(.6,0)],112),29.05,-24,name='se abre la ventana');A(coro(1.7,(60,64,67,72,76),[(0,0),(.7,.8),(1.3,1),(1.7,0)],113,3000),29.35,-23,big=-8,name='asoma el sol');camp(29.74,79,-20,0,.8);viento(29.1,30.95,-39,'',5.)
# 13 tambien se derrite
aire(30.97,.28,-18,300,2000,.2,120)
for i,z in enumerate((31.35,31.95,32.45,32.85)):lat(z,-15+1.6*i,'late bajo el hielo' if i==0 else '')
cruje(31.5,-24,2,.1);cruje2(32.3,-26,1,-.2)
for i,z in enumerate((31.72,32.02,32.27,32.52,32.72)):gota(z,-19 if i==0 else -22,i,(0,-.3,.3,-.15,.2)[i],1.+.04*i,'cae una gota' if i==0 else '')
A(barrido(.55,[(0,180),(.55,1600)],1.1,[(0,0),(.5,1),(.55,0)],55),32.75,-20,name='crece con el redoble');A(B('q_apaga'),33.255,-6,-.2,small=-10,big=-16,name='se apaga');A(sub(.7,95,34,.08,.26,2.,.4),33.3,-9,big=-14)
clip_final()
if __name__=='__main__':mezclar()
