"""Efectos y mezcla de EL PINGUINO.  python pinguino_efectos.py carpeta_con_musica_y_voz salida"""
from tanda3 import *
let=lambda t,g=-15,n='',pan=0:A(modal([420,830,1500],[.06,.03,.02],[1,.5,.3],.2,.8,2),t,g,pan,name=n)
def piedra(t,g=-14,pan=0,s=0,nombre=''):A(modal([420+40*s,980+30*s,2100],[.035,.02,.012],[1,.6,.35],.12,1.2,s),t,g,pan,small=-15,name=nombre);A(sub(.08,210,110,.01,.03,1.7,.5),t,g-3,pan)
def nieve(t,g=-20,pan=0,s=0,nombre=''):A(norm(filt(np.random.default_rng(60+s).standard_normal(n_(.13)),900,5200))*env(.13,[(0,0),(.02,1),(.06,.5),(.13,0)]),t,g,pan,small=-15,name=nombre);A(sub(.09,170,90,.012,.03,1.6,.5),t,g+1,pan)
def viento(a,b,g,nombre='',s0=0):cama('q_ventisca',a,b,[(a,0),(a+.25,1),(b-.2,1),(b,0)],g,150,2600,s0,nombre)
def colonia(a,b,g,nombre='',s0=0):cama('q_pinguinos',a,b,[(a,0),(a+.25,1),(b-.2,1),(b,0)],g,350,5000,s0,nombre)
def grito(t,d,g,pan=0,s0=0.,nombre=''):A(fade(filt(B('q_pinguinos'),350,6000)[n_(s0):n_(s0+d)],.02,.08),t,g,pan,small=-15,name=nombre)
def envia_(t,g,pan=0):A(barrido(.22,[(0,600),(.22,2600)],.7,[(0,0),(.06,1),(.22,0)],7),t,g,pan)
# 1 coquetean por una piedra
golpe(0,-13,nombre='arranque');viento(0,3.95,-36,'viento de hielo');colonia(0,3.9,-37,'colonia de pinguinos')
for i in range(6):nieve(.1+.29*i,-18,-.6+.06*i,i,'pasitos en la nieve' if i==0 else '')
pop(2.0,-17,1.3,'le guiña el ojo');A(coro(.9,(64,67,72,76),[(0,0),(.1,1),(.7,.7),(.9,0)],5,2800),2.0,-23,big=-8)
A(barrido(.3,[(0,2200),(.3,500)],.7,[(0,0),(.1,1),(.3,0)],6),2.84,-18);piedra(3.12,-12,0,1,'la piedra');camp(3.14,91,-20,.1,.8)
# 2 el nido
aire(3.78,.26,-17,400,2600,-.2,8);viento(3.9,8.95,-36,'',2.)
for i in range(24):piedra(4.06+.030*i,-27+(i%3),-.4+.035*i,i%6,'caen las piedritas' if i==0 else '')
A(barrido(.28,[(0,1500),(.26,500),(.28,500)],.7,[(0,0),(.1,1),(.28,0)],9),4.86,-27);pop(5.1,-19,.8,'el huevo');camp(5.2,84,-21,0,.7)
# 3 el agua helada
A(barrido(.35,[(0,500),(.3,2400),(.35,2400)],.8,[(0,0),(.1,1),(.35,0)],10),5.78,-19,name='se van las piedras')
for i in range(5):piedra(5.84+.05*i,-24,-.5+.25*i,i)
nieve(6.16,-14,0,3);cama('q_agua',6.45,8.9,[(6.45,0),(7.1,1),(8.6,1),(8.9,0)],-27,120,6000,0,'sube el agua helada')
q=tt(.8);A(np.sin(TAU*380*q)*np.clip(np.sin(TAU*17*q),0,1)*env(.8,[(0,0),(.08,1),(.7,.7),(.8,0)]),7.05,-27,-.1,name='¡brrr!');crac(8.06,-15,4,'¡crac!');A(modal([2400,3900,5600],[.12,.08,.05],[1,.6,.4],.25,.4,6),8.07,-21,.1)
# 4 los cientificos
aire(8.74,.28,-17,400,2400,.2,20);viento(8.88,14.9,-36,'',4.);let(10.15,-20,'¡!',-.2);let(10.21,-21,'',.2)
A(barrido(.5,[(0,900),(.5,300)],.5,[(0,0),(.1,1),(.5,0)],22),10.44,-30,.3);A(sub(.16,240,110,.02,.05,1.8,.5),10.92,-20,.3,name='se le cae el cafe');A(filt(np.random.default_rng(3).standard_normal(n_(.2)),400,3000)*env(.2,[(0,0),(.02,1),(.2,0)]),10.93,-26,.3)
# 5 su pareja
aire(11.08,.28,-17,400,2400,-.2,26);colonia(11.22,14.85,-37,'',3.);let(11.63,-17,'',-.3);grito(11.62,.45,-21,-.3,1.4,'su pareja la saluda')
for i in range(4):nieve(12.18+.15*i,-19,.2+.15*i,i+4)
# 6 al soltero
aire(12.62,.28,-18,400,2400,.2,30)
for i in range(4):nieve(12.82+.15*i,-18,-.6+.1*i,i+2,'da la vuelta' if i==0 else '')
A(B('q_corcho'),13.42,-15,-.2,name='se pinta el pico');pop(13.56,-19,1.4);let(13.81,-17,'',.3)
# 7 le coqueteaba
aire(14.64,.28,-18,400,2400,-.2,34);viento(14.78,20.55,-37,'',1.);A(coro(1.15,(60,64,67,71),[(0,0),(.25,1),(.95,.8),(1.15,0)],35,2500),14.9,-23,big=-8)
A(barrido(.3,[(0,1100),(.3,500)],.6,[(0,0),(.1,1),(.3,0)],36),15.0,-24,-.2,name='reverencia');A(barrido(.3,[(0,900),(.3,420)],.6,[(0,0),(.1,1),(.3,0)],37),15.3,-24,.2)
pop(16.02,-15,1.3,'ojos de corazon');A(coro(1.4,(64,67,72,76),[(0,0),(.1,1),(1.1,.8),(1.4,0)],38,3000),16.05,-23,.2,big=-8)
for i in range(3):A(filt(np.random.default_rng(39+i).standard_normal(n_(.16)),1500,7000)*env(.16,[(0,0),(.06,1),(.16,0)]),16.4+.36*i,-27,.3)
# 8 agarra la piedra y se va
aire(17.52,.28,-18,400,2200,.2,44);A(barrido(.4,[(0,900),(.4,400)],.6,[(0,0),(.1,1),(.4,0)],45),18.52,-25,-.1);piedra(19.0,-9,0,2,'¡tac! la agarra');camp(19.02,88,-21,0,.5)
for i in range(6):nieve(19.68+.13*i,-17,-.2-.12*i,i+8,'se va' if i==0 else '')
pop(19.97,-17,.7,'¿mi beso?')
# 9 sesenta y dos
aire(20.32,.3,-15,400,2800,-.2,50,'barrido')
for i,(z,m) in enumerate(((20.7,72),(21.05,76),(21.4,79),(21.8,84))):camp(z,m,-15 if i<3 else -12,0,.5+.2*(i==3),'1, 7, 23, 62' if i==0 else '')
golpe(21.8,-18)
for i in range(22):piedra(20.95+.105*i,-24,-.5+.045*i,i%6)
for i in range(16):tic(20.75+.15*i,-24,1.2 if i%2 else 1.,-.5)
let(22.73,-16,'una hora',-.3)
# 10 no reclamaba
aire(23.36,.28,-17,400,2400,.2,56);viento(23.5,25.4,-37,'',5.)
for i in range(9):A(norm(filt(np.random.default_rng(70+i).standard_normal(n_(.07)),700,3600))*env(.07,[(0,0),(.004,1),(.07,0)]),23.72+.349*i*.5,-22 if i<4 else -26,.1*(-1)**i,small=-15,name='y aplaude' if i==0 else '')
pop(24.36,-18,.7)
# 11 tu tampoco
aire(25.12,.28,-16,400,2600,-.2,60,'barrido');viento(25.26,29.55,-37,'',2.);let(25.52,-16)
for i,z in enumerate((26.31,27.22,28.24)):piedra(z+.02,-11,-.3+.3*i,i+1,'un favor, un prestamo, un ven por mi' if i==0 else '');A(barrido(.5,[(0,420),(.45,1700),(.5,1700)],.7,[(0,0),(.25,1),(.5,0)],61+i),z+.44,-20,.3)
# 12 el timbre
aire(29.36,.26,-18,400,2400,.2,66);camp(29.56,84,-13,.3,.9,'¡ding dong!');camp(29.86,80,-14,.3,1.1)
for i in range(4):pasito(29.76+.13*i,-18,-.4+.12*i,8*i)
for i in range(2):A(filt(np.random.default_rng(67+i).standard_normal(n_(.16)),1500,6500)*env(.16,[(0,0),(.06,1),(.16,0)]),30.42+.3*i,-25,0,name='te arreglas el pelo' if i==0 else '')
A(coro(.9,(64,67,72,76),[(0,0),(.2,1),(.7,.8),(.9,0)],69,2800),30.35,-24,big=-8)
# 13 por la piedra
aire(31.12,.28,-18,300,2000,-.2,70);viento(31.24,33.3,-31,'viento, y nadie mas',3.)
for i in range(4):nieve(31.32+.17*i,-18,.6-.12*i,i)
piedra(32.3,-13,.1,2,'se lleva la ultima')
for i in range(4):nieve(32.5+.19*i,-19-i,.2+.18*i,i+5)
A(barrido(.55,[(0,180),(.55,1600)],1.1,[(0,0),(.5,1),(.55,0)],55),32.75,-20,name='crece con el redoble');A(B('q_apaga'),33.255,-6,-.2,small=-10,big=-16,name='se apaga');A(sub(.7,95,34,.08,.26,2.,.4),33.3,-9,big=-14)
clip_final()
if __name__=='__main__':mezclar()
