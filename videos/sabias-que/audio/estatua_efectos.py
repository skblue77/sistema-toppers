"""Efectos y mezcla de EL PAJARO DE PIEDRA.  python estatua_efectos.py carpeta_con_musica_y_voz salida"""
from tanda3 import *
let=lambda t,g=-14,n='',pan=0:A(modal([420,830,1500],[.06,.03,.02],[1,.5,.3],.2,.8,2),t,g,pan,name=n)
def piedra(t,g=-12,pan=0,s=0,nombre=''):A(modal([310+20*s,720,1540],[.05,.03,.015],[1,.6,.35],.18,1.2,s),t,g,pan,small=-14,name=nombre);A(sub(.14,170,80,.015,.045,1.9,.5),t,g+1,pan)
def grazna(t,g=-15,pan=0,k=1.,nombre=''):   # el graznido, mas grave o agudo segun k
    x=B('q_gaviota');A(np.interp(np.arange(0,len(x)-1,k),np.arange(len(x)),x),t,g,pan,small=-15,name=nombre)
def aletea(t,n,g=-20,pan=0,paso=.11,s=0):
    for i in range(n):A(norm(filt(np.random.default_rng(80+s+i).standard_normal(n_(.1)),250,1800))*env(.1,[(0,0),(.03,1),(.1,0)]),t+paso*i,g,pan,small=-14)
def olas(a,b,g,s0=0,nombre=''):cama('q_olas',a,b,[(a,0),(a+.25,1),(b-.2,1),(b,0)],g,120,6500,s0,nombre)
# 1 enamorado de...
golpe(0,-13,nombre='arranque');olas(0,4.3,-34,0,'olas de la isla')
for i in range(4):pasito(.12+.24*i,-19,-.4+.05*i,10*i,'va con su flor' if i==0 else '')
A(coro(1.6,(60,64,67,72),[(0,0),(.4,1),(1.2,.8),(1.6,0)],3,2600),1.0,-22,big=-8);camp(1.55,84,-20,.1,.8);pop(2.1,-19,1.3)
A(B('q_cincel'),2.84,-13,.1,name='es de piedra');piedra(2.86,-10,.1,1);A(B('q_piedritas'),2.98,-24,.1);let(3.06,-15)
# 2 la isla
aire(4.0,.32,-15,400,2800,-.2,8,'barrido');olas(4.15,6.1,-29,3.0);A(barrido(.36,[(0,2200),(.33,500),(.36,500)],.7,[(0,0),(.1,1),(.36,0)],9),4.7,-20);pop(5.03,-13,.7,'el punto en el mapa');let(5.17,-16)
# 3 aves de concreto, una por una
aire(5.88,.3,-17,400,2400,.2,12);olas(6.03,11.3,-35,1.0)
for i in range(4):piedra(6.30+.22*i,-13-(i==0)*2,-.5+.32*i,i,'¡tum! aves de concreto' if i==0 else '')
let(7.18,-17)
for i in range(4):tic(7.3+.12*i,-21,.8,.6)
# 4 la bocina que las llama
aire(7.72,.28,-18,400,2400,-.2,16)
for i,(z,k) in enumerate(((7.95,1.),(8.32,1.15),(8.62,1.),(9.05,1.2))):
    x=filt(B('q_gaviota'),500,2600);A(np.interp(np.arange(0,len(x)-1,k),np.arange(len(x)),x),z,-19,-.5,small=-15,name='la bocina canta' if i==0 else '')
aletea(8.6,8,-23,0,.13,5);pop(9.24,-17,.6)
# 5 llega Nigel
A(barrido(.42,[(0,1900),(.42,420)],.7,[(0,0),(.1,1),(.42,.2)],20),9.62,-17,-.5,name='baja en picada');aletea(9.68,3,-20,-.4,.1,9)
A(B('q_golpebox2') if 0 else sub(.2,190,70,.02,.06,2.,.6),10.04,-9,-.3,name='aterriza de panza');A(filt(np.random.default_rng(6).standard_normal(n_(.5)),300,3800)*env(.5,[(0,0),(.04,1),(.5,0)]),10.05,-22,-.2);aletea(10.42,4,-20,-.2,.07,14);let(10.44,-16);grazna(10.74,-13,-.1,1.,'¡hola!')
# 6 escoge a una
aire(11.05,.28,-18,400,2400,.2,24);olas(11.2,16.95,-35,2.)
for i in range(5):pasito(11.3+.15*i,-20,-.4+.12*i,8*i)
A(coro(.6,(67,71,74,79),[(0,0),(.06,1),(.45,.6),(.6,0)],25,3000),12.02,-20,big=-9);camp(12.06,86,-15,.2,.8,'esta')
# 7 el nido
for i in range(3):A(filt(np.random.default_rng(30+i).standard_normal(n_(.2)),700,5200)*(.4+.6*np.abs(np.sin(TAU*31*tt(.2))))*env(.2,[(0,0),(.02,1),(.2,0)]),12.68+.36*i,-20,.1,name='ramitas del nido' if i==0 else '')
# 8 le limpia las plumas
aire(13.68,.3,-18,400,2400,-.2,33)
for i in range(4):A(filt(np.random.default_rng(40+i).standard_normal(n_(.26)),1200,6500)*env(.26,[(0,0),(.12,1),(.26,0)]),14.0+.5*i,-24,.2,name='la peina' if i==0 else '')
A(B('q_cincel'),15.85,-9,.2,name='¡toc! es cemento');piedra(15.86,-12,.2,3);A(B('q_piedritas'),16.0,-21,.2,name='caen piedritas')
# 9 llegan otros
aire(16.68,.3,-17,400,2400,.2,44);olas(16.84,19.7,-34,.5);aletea(17.32,9,-22,.4,.1,50)
for i,z in enumerate((17.85,18.1,18.35)):pasito(z,-17,.2+.2*i,12*i)
A(B('q_gaviotas2'),17.75,-27,.4,name='alcatraces de verdad');grazna(18.17,-19,.4,1.18,'¡hola!');let(18.74,-17)
# 10 siguio con ella
aire(19.4,.3,-18,300,2000,-.2,55);olas(19.56,21.75,-34,2.6);aletea(20.4,2,-23,-.2,.18,60);A(coro(2.2,(57,60,64,69),[(0,0),(.7,1),(1.7,.8),(2.2,0)],56,2000),20.45,-22,big=-8);camp(21.2,81,-20,0,.9)
# 11 una pluma
aire(21.56,.3,-20,300,1800,.2,60);cama('q_ciudad',21.7,23.72,[(21.7,0),(21.95,1),(22.5,.8),(23.72,0)],-36,300,5200,0,'pasan las lluvias')
for i in range(14):tic(21.98+.043*i,-28,1.4+.1*(i%4),-.5+.07*i)
olas(22.2,23.8,-33,1.5);tono(22.75,.9,620,330,-24,.12,'cae una pluma',-.2);camp(23.42,76,-19,-.2,1.1)
# 12 le hablabas
aire(23.48,.32,-16,400,2600,.2,70,'barrido');A(coro(.5,(52,57,61),[(0,0),(.1,1),(.5,0)],71,1500),23.86,-22,big=-9)
for i,z in enumerate((24.5,25.0,25.5,26.1)):envia(z,-18,-.2,72+i,'mensaje' if i==0 else '');piedra(z+.33,-13,.3,i,'rebota en la piedra' if i==0 else '');pop(z+.95,-20,.6)
let(26.32,-16)
# 13 ni timida ni ocupada
aire(27.05,.3,-17,400,2600,-.2,80)
for i,(a,b) in enumerate(((27.62,28.2),(28.82,29.42))):
    A(barrido(.18,[(0,1600),(.18,500)],.7,[(0,0),(.05,1),(.18,0)],81+i),a,-18);let(a+.16,-14,'se cuelga el letrero' if i==0 else '')
    A(modal([240,610,1130,2100],[.05,.04,.025,.015],[1,.8,.5,.3],.2,1.4,7+i),b,-10,0,small=-13,name='se parte' if i==0 else '');crac(b+.01,-16,i)
# 14 a una piedra
aire(29.94,.32,-18,300,2000,.2,90);A(coro(1.9,(60,64,67,72),[(0,0),(.7,1),(1.6,.8),(1.9,0)],91,2300),30.35,-21,big=-8,name='le das tu corazon')
for z in (30.6,31.05,31.5):A(sub(.22,95,48,.04,.08,2.2,.5),z,-15);A(sub(.18,80,42,.04,.06,2.,.5),z+.17,-19)
tono(32.1,.44,700,160,-19,.2,'se cae',.1);A(B('q_cincel'),32.56,-17,.1,name='¡toc!');crac(32.57,-20,5);piedra(32.57,-17,.1,2)
A(barrido(.55,[(0,180),(.55,1600)],1.1,[(0,0),(.5,1),(.55,0)],55),32.75,-20,name='crece con el redoble');A(B('q_apaga'),33.255,-6,small=-10,big=-16,name='se apaga');A(sub(.7,95,34,.08,.26,2.,.4),33.3,-9,big=-14)
clip_final()
if __name__=='__main__':mezclar()
