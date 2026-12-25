"""Efectos y mezcla de LAS DOS CARAS.  python sepia_efectos.py carpeta_con_musica_y_voz salida"""
from tanda3 import *
let=lambda t,g=-14,n='',pan=0:A(modal([420,830,1500],[.06,.03,.02],[1,.5,.3],.2,.8,2),t,g,pan,name=n)
def mar(a,b,g,nombre='',s0=0):   # bajo el agua: ruido grave que respira y burbujas
    n=n_(b-a);q=np.arange(n)/SR;cubre(a,b,[(a,0),(a+.2,1),(b-.15,1),(b,0)],rms(filt(np.random.default_rng(int(a*10)).standard_normal(n),60,420)*(1+.4*np.sin(TAU*.4*q)),.08),g,nombre);cama('q_burbujas',a,b,[(a,0),(a+.3,1),(b-.2,1),(b,0)],g-1,200,5000,s0)
def linea(t,g=-17,d=.5,nombre=''):   # la linea que divide
    q=tt(d);A(norm(np.sin(TAU*110*q)+.6*np.sin(TAU*220.7*q)+.4*np.sin(TAU*331*q)+.25*np.sin(TAU*1760*q))*env(d,[(0,0),(.01,1),(d,0)]),t,g,name=nombre);A(modal([1760,2640,3520],[.25,.18,.12],[1,.5,.3],.4,.3,4),t,g+1)
def piel(t,m,i=0,nombre=''):   # cambia de piel
    A(filt(np.random.default_rng(20+i).standard_normal(n_(.18)),900,6000)*env(.18,[(0,0),(.05,1),(.18,0)]),t,-20);pop(t+.02,-17,.8+.12*i,nombre);camp(t+.04,m,-18,-.2+.13*i,.5)
# 1 dos caras
golpe(0,-13,nombre='arranque');mar(0,4.3,-33,'bajo el mar');pop(.7,-22,1.3)
A(barrido(.62,[(0,300),(.45,2400),(.62,900)],.9,[(0,0),(.35,1),(.62,.1)],5),1.74,-15,name='da la vuelta')
linea(2.34,-13,.7,'dos caras');golpe(2.34,-15);A(coro(.7,(64,68,71),[(0,0),(.05,1),(.7,0)],6,2600),2.36,-24,-.5,big=-9);A(coro(.7,(52,55,58),[(0,0),(.05,1),(.7,0)],7,1500),2.36,-24,.5,big=-9);let(2.98,-17,'',-.4);let(3.18,-17,'',.4)
# 2 se prueba colores
aire(4.0,.3,-15,400,2800,-.2,8,'barrido');mar(4.15,7.5,-34,'',1.);let(4.55,-15)
for i,(z,m) in enumerate(((5.55,72),(5.98,76),(6.40,79),(6.82,67))):piel(z,m,i,'cambia de color' if i==0 else '')
A(sub(.2,170,80,.03,.07,1.8,.5),6.84,-15,name='sillon')
# 3 enamorado
aire(7.25,.28,-16,400,2400,.2,14);mar(7.38,9.3,-34,'',2.);A(coro(1.7,(60,64,67,72),[(0,0),(.4,1),(1.3,.8),(1.7,0)],15,2600),7.45,-22,big=-8)
for i in range(4):camp(7.8+.32*i,[84,88,91,88][i],-23,-.2+.15*i,.4)
pop(8.3,-19,1.3)
# 4 el rival
A(barrido(.42,[(0,160),(.4,620),(.42,500)],1.,[(0,0),(.35,1),(.42,.2)],22),9.34,-20,.4,name='se acerca');A(sub(.45,95,42,.05,.16,2.2,.5),9.72,-8,.2,name='¡el rival!');crac(9.74,-24,2);mar(9.2,10.6,-35,'',3.);glup(9.96,-15,-.4,1.,'¡glup!')
# 5 el cierre
aire(10.36,.28,-18,400,2200,-.2,26);mar(10.5,12.5,-35,'',4.)
x=B('q_cierre');x=np.interp(np.arange(0,len(x)-1,len(x)/SR/1.24),np.arange(len(x)),x);A(x,10.72,-16,0,small=-14,name='¡zzzip! se parte en dos');A(barrido(1.24,[(0,500),(1.24,2600)],.7,[(0,.2),(1.1,1),(1.24,0)],27),10.72,-24)
linea(11.98,-14,.45,'la linea')
# 6 este lado / el otro
aire(12.24,.3,-18,400,2600,-.2,30);mar(12.38,17.1,-35,'',1.5);let(12.64,-17,'',-.3)
for i in range(8):A(sub(.12,120,55,.02,.04,2.,.5),12.95+.22*i,-22,-.3);
for i in range(8):tic(13.06+.22*i,-24,1.6,-.3)
A(coro(1.7,(64,67,71,76),[(0,0),(.3,1),(1.4,.8),(1.7,0)],31,3000),12.8,-23,-.3,big=-8,name='colores de amor')
A(barrido(.55,[(0,2200),(.55,420)],.8,[(0,0),(.25,1),(.55,0)],33),14.42,-18,.2,name='al otro lado');let(14.94,-17,'',.3)
for i in range(3):A(filt(np.random.default_rng(34+i).standard_normal(n_(.12)),1500,7000)*env(.12,[(0,0),(.04,1),(.12,0)]),15.62+.22*i,-24,.4,name='se maquilla' if i==0 else '')
pop(16.38,-13,1.25,'el moño');camp(16.42,86,-17,.3,.6)
# 7 lo que ve cada uno
aire(16.82,.3,-17,400,2600,.2,40);mar(16.98,21.2,-35,'',.5);let(17.22,-17,'',-.4);pop(17.92,-16,1.1);camp(17.94,84,-18,-.4,.7);camp(18.02,88,-20,-.4,.7)
A(B('q_prende'),18.97,-12,.4,name='el otro lado de la pantalla');let(19.14,-18,'',.4);pop(20.3,-16,.8);A(sub(.16,150,80,.03,.06,1.8,.5),20.32,-17,.4);A(barrido(.45,[(0,500),(.45,1600)],.8,[(0,0),(.2,1),(.45,0)],44),20.62,-19,.5,name='el rival se va')
# 8 contigo
aire(20.98,.3,-15,400,2600,-.2,50,'barrido');A(coro(1.2,(52,57,60),[(0,0),(.2,1),(1.2,0)],51,1500),21.2,-23,big=-9)
A(barrido(.4,[(0,2600),(.4,500)],.7,[(0,0),(.1,1),(.4,.2)],52),22.24,-18);tic(22.32,-15,1.2,-.4);tic(22.47,-15,1.,.4);linea(22.62,-14,.6,'dos lados')
# 9 los dos chats
aire(23.44,.28,-17,400,2400,.2,60);envia(23.95,-19,-.4,61);A(modal([900,1500],[.02,.012],[1,.5],.05,.5,3),24.6,-24,-.4)
notif(25.16,-20,-.45,0,'mi vida');
for z,g in((25.5,-19),(25.9,-20)):A(sub(.2,95,48,.04,.08,2.2,.5),z,g,-.3)
A(B('q_apaga'),25.96,-13,-.4);A(B('q_prende'),26.02,-13,.4,name='la otra pantalla');envia(26.3,-20,.4,62);notif(27.1,-15,.45,7,'estoy sola')
# 10 el vidrio
aire(28.08,.28,-18,400,2400,-.2,70)
for i in range(4):pasito(28.28+.14*i,-17,-.5+.09*i,8*i)
A(sub(.3,150,60,.03,.10,2.2,.6),28.82,-10,-.1,name='¡pum! chocas');A(modal([620,1480,2730,4100],[.35,.25,.16,.1],[1,.6,.4,.2],.6,.4,8),28.83,-16,0,name='como un vidrio')
# 11 tu lado
A(barrido(1.3,[(0,500),(1.3,1500)],.9,[(0,0),(.4,1),(1.3,0)],80),29.9,-22,name='la camara se aleja');A(coro(2.2,(57,60,64,69),[(0,0),(.7,1),(1.8,.8),(2.2,0)],81,2100),30.0,-22,big=-8);let(31.14,-18,'',-.3)
A(B('q_apaga'),32.1,-13,.5,name='se apaga el otro lado');tono(32.12,.36,420,140,-22,.2,'',.5)
A(barrido(.55,[(0,180),(.55,1600)],1.1,[(0,0),(.5,1),(.55,0)],55),32.75,-20,name='crece con el redoble');A(B('q_apaga'),33.255,-6,-.2,small=-10,big=-16,name='se apaga');A(sub(.7,95,34,.08,.26,2.,.4),33.3,-9,big=-14)
clip_final()
if __name__=='__main__':mezclar()
