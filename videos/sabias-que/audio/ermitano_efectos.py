"""Efectos y mezcla de EL CANGREJO ERMITANO.  python ermitano_efectos.py carpeta_con_musica_y_voz salida"""
from tanda3 import *
CL=golpes(banco('q_concha'),.25,.12,.01,.22)
def clac(t,g=-10,k=1.,pan=0,nombre=''):A(ritmo(CL[int(t*31)%len(CL)],k),t-.01,g,pan,small=-13,name=nombre);A(sub(.16,230*k,110,.02,.05,1.8,.4),t,g-2,pan)
def patas(a,b,g=-19,v=14,pan=0,nombre=''):   # patitas en la arena
    for i,z in enumerate(np.arange(a,b,1/v)):A(filt(np.random.default_rng(i+int(a*9)).standard_normal(n_(.03)),1800,8000)*np.exp(-tt(.03)/.006),z,g-2*(i%2),pan+.1*(-1)**i,name=nombre if i==0 else '')
def mar(a,b,g=-27,s0=0,n='',p=None):cama('q_olas',a,b,p or [(a,0),(a+.15,1),(b-.15,1),(b,0)],g,90,8000,s0,n)
def ding(t,g=-12,nombre=''):camp(t,83,g,.3,.6,nombre);camp(t+.16,79,g-1,.3,.9)
# 1 la fila
golpe(0,-12,nombre='arranque');mar(0,4.58,-26,0,'olas de verdad');ding(.92,-13,'turno 3');ding(1.5,-15);ding(2.1,-13,'turno 1');patas(.2,2.9,-22,12,0,'patitas')
A(barrido(2.2,[(0,400),(1.2,1300),(2.2,500)],1.,[(0,0),(1.,.9),(2.2,0)],3),.7,-24)
for i in range(4):clac(2.1+.13*i,-19,1+.1*i,.2*i)
A(modal([420,830,1500],[.06,.03,.02],[1,.5,.3],.2,.8,2),3.2,-11,name='SE RENTA');golpe(3.25,-14)
# 2 concha prestada
aire(4.58,.32,-14,400,3000,-.2,8,'barrido');mar(4.58,7.72,-28,4);patas(4.7,5.5,-16,16,-.2,'llega caminando');clac(5.6,-14,.8,0);pop(6.2,-13,1.1,'PRESTADA');A(modal([1500,2900,4300],[.05,.03,.02],[1,.5,.3],.2,.6,5),6.22,-16);tic(6.5,-20);tic(6.75,-22);pop(7.2,-20,1.6)
# 3 crece
aire(7.72,.2,-19,400,2200,.2,10);mar(7.72,9.76,-28,8)
def estira_(t,d,f0,f1,g,s=0,nombre=''):q=tt(d);f=np.interp(q,[0,d],[f0,f1])*(1+.05*np.sin(TAU*11*q));A(norm(filt(np.sign(np.sin(TAU*np.cumsum(f)/SR))*(.5+.5*np.random.default_rng(s).random(len(q))),300,3200))*env(d,[(0,0),(.04,1),(d*.8,.8),(d,0)]),t,g,0,small=-13,name=nombre)
estira_(7.85,.28,260,420,-18,1,'se estira: ya no cabe');estira_(8.18,.24,330,560,-16,2);crac(8.4,-10,3,'cruje la concha');pop(8.42,-16,.8)
patas(8.85,9.7,-17,18,0,'busca otra');A(barrido(.5,[(0,500),(.25,1700),(.5,600)],.9,[(0,0),(.25,1),(.5,0)],12),8.8,-19)
for i in range(3):pop(8.95+.22*i,-18,1.1+.15*i)
# 4 muy grande
aire(9.76,.3,-15,400,3000,.2,14,'barrido');mar(9.76,11.7,-28,2);patas(9.95,10.3,-16,18,.4);tono(10.2,.25,380,700,-17,.2,'se mete');clac(10.46,-15,.7,.2)
def eco(t,x,g,pan=0,nombre=''):
    for i in range(4):A(x,t+.13*i,g-5*i,pan,big=-8,name=nombre if i==0 else '')
eco(10.80,modal([310,620,930],[.09,.05,.03],[1,.5,.3],.3,.3,6),-13,.2,'eco: le queda nadando');A(sub(.3,150,70,.05,.1,1.8,.3),10.78,-11)
# 5 espera
aire(11.7,.25,-19,400,2200,0,16);mar(11.7,13.3,-26,6);A(sub(.13,200,100,.02,.04,1.6,.5),11.8,-14,.2,name='deja la maleta')
for i in range(11):tic(12.24+.095*i,-15,.85 if i%2 else 1.05,.4)
M.log.append((12.24,'pasa la tarde',-15));A(barrido(1.0,[(0,400),(.5,1200),(1.,400)],1.1,[(0,0),(.5,1),(1.,0)],18),12.3,-21);A(modal([420,830,1500],[.06,.03,.02],[1,.5,.3],.2,.8,2),12.12,-14)
# 6 por tamaño
aire(13.3,.3,-15,400,3000,-.2,20,'barrido');mar(13.3,16.08,-28,1)
for i,z in enumerate((13.45,13.85,14.2,14.5,14.8)):patas(z,z+.5,-18,18,.5-.2*i,'llegan otros' if i==0 else '');clac(z+.52,-14,.9+.12*i,.4-.15*i)
for i,m in enumerate((67,71,74,79,83)):camp(15.22+.09*i,m,-16,-.4+.2*i,.35,'se ordenan solos' if i==0 else '');clac(15.7+.02*i,-20,1+.1*i,-.4+.2*i)
A(barrido(.4,[(0,500),(.2,2200),(.4,700)],.7,[(0,0),(.2,1),(.4,0)],22),15.25,-17);A(modal([420,830,1500],[.06,.03,.02],[1,.5,.3],.2,.8,2),15.36,-14)
# 7 clac clac clac
mar(16.08,19.32,-29,5);aire(16.08,.25,-19,400,2200,0,24)
q=tt(.9);A(norm(filt(np.random.default_rng(3).standard_normal(len(q)),200,3000))*np.clip(np.sin(TAU*np.cumsum(np.interp(q,[0,.9],[9,24]))/SR),0,1)*env(.9,[(0,.2),(.85,1),(.9,0)]),16.2,-19,name='redoble')
for j,z in enumerate((17.1,18.05,18.27,18.49,18.71,18.93)):
    tono(z,.18,300*(1+.12*j),700*(1+.12*j),-17,.2);clac(z+.2,-6 if j==0 else -8,.72+.13*j,-.5+.2*j,'¡CLAC!' if j==0 else '¡clac, clac, clac!' if j==1 else '')
    if j==0:golpe(z+.2,-10)
A(B('q_domino',a=.2,b=1.2),18.1,-17,0,name='como domino');camp(19.15,83,-17,.4,.5)
# 8 vacia
aire(19.32,.5,-20,300,1500,0,30);mar(19.32,22.15,-25,8,'solo el mar');cubre(19.6,22.15,[(19.6,0),(20.6,1),(21.8,1),(22.15,0)],norm(brisa(2.6,8,320,2,1.)),-22,'viento')
for i in range(7):A(filt(np.random.default_rng(40+i).standard_normal(n_(.09)),900,6000)*np.exp(-tt(.09)/.025),20.75+.2*i,-20,-.6+.2*i,name='rueda una planta seca' if i==0 else '')
A(modal([nota(76),nota(76)*2.01],[.5,.2],[1,.3],1.2,.05,5),21.1,-19,.1,big=-8,name='vacia')
# 9 no de un dia para otro
aire(22.15,.32,-15,400,2600,-.2,34,'barrido');A(sub(.12,240,130,.02,.04,1.6,.5),22.3,-15,name='un cuadro');camp(22.35,79,-18,0,.8)
A(brillo(.8,[(0,14),(.8,3)],35,nota(86)),23.25,-17,name='en el reflejo…');A(coro(1.1,(40,46,52),[(0,0),(.6,1),(1.1,.2)],36,900),23.3,-18,big=-9)
for i in range(4):tic(23.45+.11*i,-17,1.2,-.3+.2*i)
A(modal([420,830,1500],[.06,.03,.02],[1,.5,.3],.2,.8,2),23.92,-13,name='¿turno 2?')
# 10 en la fila mientras te abrazaba
aire(24.48,.3,-18,400,2200,.2,38);A(B('q_tela',a=.1,b=.6),24.5,-17,0,name='te abraza');A(barrido(.6,[(0,300),(.35,1200),(.6,400)],.9,[(0,0),(.35,1),(.6,0)],39),24.95,-16);ding(25.62,-10,'su turno era el 2');A(barrido(.6,[(0,400),(.35,1200),(.6,300)],.9,[(0,0),(.35,1),(.6,0)],40),26.55,-19)
A(B('q_latido'),26.2,-17,0,name='tu corazon') if len(banco('q_latido'))<n_(3) else A(B('q_latido',a=0,b=1.6),26.1,-17,0,name='tu corazon')
pop(27.44,-20,1.2,'te amo');camp(27.98,83,-16,.2,.6);camp(28.06,88,-18,.3,.5)
# 11 su hogar
aire(28.2,.3,-15,400,2600,-.2,42,'barrido');grillos(28.2,30.2,[(28.2,0),(28.4,1),(30.,1),(30.2,0)],-40,2);tono(28.3,.3,900,320,-20,.2);A(sub(.3,180,70,.04,.09,2.,.4),28.58,-9,name='le pusiste techo');clon(28.58,-21,.8);A(B('q_prende'),29.0,-8,-.1,name='prendes la luz');camp(29.05,76,-15,-.1,.9);camp(29.12,83,-17,0,.9);A(modal([420,830,1500],[.06,.03,.02],[1,.5,.3],.2,.8,2),29.3,-16)
# 12 eras la concha
aire(30.22,.4,-18,300,1800,0,46);mar(30.22,33.3,-24,3,'sube la marea',[(30.22,0),(30.5,.6),(32.2,1),(33.2,1.1),(33.3,0)]);clac(30.62,-12,.6,-.2,'quedas de concha');tono(31.55,.3,420,140,-18,.3,'se te cae el techo');A(sub(.25,160,60,.04,.08,2.,.5),31.84,-11);clac(31.86,-13,.6,-.2)
tono(31.75,.35,330,720,-16,.2,'ella salta a la otra',.2);clac(32.35,-11,1.2,.5);camp(32.38,83,-16,.5,.7)
A(filt(tomar('q_agua',0,1.2) if len(banco('q_agua'))>n_(1.2) else B('q_agua'),80,1800),32.0,-20)
final_nota(31.1)
clip_final()
if __name__=='__main__':mezclar()
