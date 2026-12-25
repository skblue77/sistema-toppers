"""Efectos y mezcla de EL VICIO.  python vicio_efectos.py carpeta_con_musica_y_voz salida"""
from tanda3 import *
def bip(t,g=-14,f=1000,d=.09,pan=0,nombre=''):A(np.sin(TAU*f*tt(d))*env(d,[(0,0),(.005,1),(d-.012,1),(d,0)]),t,g,pan,small=-14,name=nombre)
let=lambda t,g=-13,n='',pan=0:A(modal([420,830,1500],[.06,.03,.02],[1,.5,.3],.2,.8,2),t,g,pan,name=n)
def latido(t,g=-9,nombre=''):A(sub(.22,95,48,.04,.08,2.2,.5),t,g,name=nombre);A(sub(.18,80,42,.04,.06,2.,.5),t+.17,g-4)
def zumba(a,b,g,f=50,n=''):   # maquina electrica
    q=tt(b-a);y=sum(np.sin(TAU*f*h*q+h)/h for h in(1,2,3,4,6));cubre(a,b,[(a,0),(a+.1,1),(b-.1,1),(b,0)],rms(filt(np.tanh(1.6*y),60,1800),.08),g,n)
MO=B('q_monedas')
def moneda(t,g=-11,nombre=''):A(fade(MO[n_(5.86):n_(6.36)],.004,.1),t+.34,g,-.1,small=-13,name=nombre);bolita(t+.36,-15,1.2,-.1);camp(t+.38,88,-17,-.1,.35)
def palanca(t,g=-13):
    for i in range(7):tic(t+.07*i,g-(i%2)*2,.55+.03*i,.2)
    A(sub(.12,170,90,.02,.04,1.7,.5),t+.5,g+1,.2)
# 1 la maquina de fotos
golpe(0,-12,nombre='arranque');zumba(0,4.45,-34,60);A(brillo(1.,[(0,8),(1.,3)],3,nota(83)),.25,-23)
moneda(1.35,-11,'metes una moneda');palanca(1.8,-14);A(filt(np.random.default_rng(1).standard_normal(n_(.55)),500,5000)*(.5+.5*np.sin(TAU*22*tt(.55)))*env(.55,[(0,0),(.05,1),(.5,.8),(.55,0)]),1.8,-23,.2,name='se revuelven las fotos')
tono(2.42,.3,700,260,-18,.2,'cae una foto');A(sub(.12,220,120,.02,.04,1.6,.5),2.72,-13,.1);A(B('q_pagina'),2.7,-17,.1);camp(2.95,83,-16,-.3,.7);camp(3.05,88,-17,-.3,.7);moneda(3.45,-12,'¡otra!');let(3.5,-15);palanca(3.93,-16)
# 2 quince en un escaner
aire(4.45,.32,-14,400,3000,-.2,8,'barrido');zumba(4.45,8.62,-28,50,'escaner')
for i in range(7):A(norm(np.sign(np.sin(TAU*(330 if i%2 else 392)*tt(.13))))*env(.13,[(0,0),(.01,1),(.12,1),(.13,0)]),4.75+.18*i,-27,.2,small=-14)
A(barrido(1.2,[(0,220),(1.2,520)],.6,[(0,0),(.1,1),(1.1,.9),(1.2,0)],9),4.7,-20,name='entra la camilla');A(B('q_escaner'),5.95,-15,.2)
for i in range(15):pop(6.1+.06*i,-17,.85+.05*i,'uno, dos… quince' if i==0 else '')
camp(6.98,79,-14,0,.6)
for i in range(5):crac(7.95+.05*i,-20,i,'quince corazones rotos' if i==0 else '')
crac(8.12,-13,7)
# 3 la foto de su ex
aire(8.62,.28,-17,400,2400,.2,14);zumba(8.62,11.1,-27,50);
for i in range(5):bip(8.8+.45*i,-24,880,.06,-.3)
A(barrido(.42,[(0,1800),(.3,500),(.42,500)],.7,[(0,0),(.1,1),(.42,0)],15),9.68,-14,name='baja la foto');A(sub(.12,230,130,.02,.04,1.6,.5),9.95,-13)
for i,z in enumerate((10.25,10.6,10.95)):latido(z,-11-i,'¡pum!' if i==0 else '')
crac(10.27,-22,5)
# 4 la ciudad del cerebro
aire(11.1,.32,-14,400,3000,-.2,20,'barrido');zumba(11.2,13.75,-32,60)
for i in range(16):tic(11.36+.07*i,-20,1.1+.05*(i%5),-.6+.08*i)
M.log.append((11.36,'se prenden las ventanas',-20));tono(12.02,.3,180,520,-22,.3,'se enciende la recompensa');A(B('q_zumbido',a=.25,b=.8),12.02,-24,.1,name='chispas');A(coro(1.2,(64,71,76,80),[(0,0),(.15,1),(.8,.7),(1.2,0)],21,2800),12.35,-23,big=-9);camp(12.32,88,-20,0,.8)
A(B('q_apaga'),13.78,-7,0,name='se apaga');pop(13.72,-17,1.);pop(13.86,-17,1.2)
A(B('q_prende'),14.17,-5,-.5,name='interruptor: su foto');A(coro(.45,(64,71,76,80),[(0,0),(.05,1),(.4,.7),(.45,0)],22,2800),14.3,-17,big=-9);camp(14.3,88,-15,-.3,.5);A(B('q_apaga'),14.68,-9,-.5)
A(B('q_prende'),14.95,-5,.5,name='interruptor: la droga');A(coro(.6,(64,71,76,80),[(0,0),(.05,1),(.5,.7),(.6,0)],23,2800),15.06,-17,big=-9);camp(15.08,88,-15,.3,.5,'la misma luz');let(15.14,-14)
# 5 a las tres de la mañana
aire(15.75,.32,-15,300,2000,-.2,28,'barrido');grillos(15.75,19.18,[(15.75,0),(16.,1),(19.,1),(19.18,0)],-37,1,'de madrugada')
for i in range(6):tic(15.9+.5*i,-22,.8 if i%2 else 1.,-.5)
pop(16.88,-16,1.2)
for i,(a,b) in enumerate(((16.95,17.3),(17.55,17.95),(18.25,18.7))):
    A(barrido(b-a+.06,[(0,600),(b-a,2400),(b-a+.06,2400)],.7,[(0,0),(.07,1),(b-a+.06,0)],30+i),a,-14,.1,small=-13,name='el dedo baja solo' if i==0 else '')
    for j in range(5):tic(a+.05+.065*j,-19,1.3+.05*j,.1)
bip(17.64,-15,740,.10,0,'3:00 a. m.');bip(17.8,-15,740,.10);bip(17.96,-15,740,.10)
# 6 no eres debil
aire(19.18,.28,-17,400,2400,.2,34);q=tt(1.0);A(norm(filt(np.random.default_rng(4).standard_normal(len(q)),200,1600)*(.5+.5*np.sin(TAU*13*q)))*env(1.,[(0,0),(.2,1),(.8,.8),(1.,0)]),19.25,-26,name='tiemblas');let(19.55,-14);A(B('q_lapiz',a=.2,b=.45),19.92,-9,.1,name='tachado');A(barrido(.2,[(0,900),(.2,3200)],.6,[(0,0),(.05,1),(.2,0)],35),19.92,-15)
A(sub(.16,220,110,.02,.05,1.8,.5),20.46,-10,name='el frasco');rz=[20.5,20.58,20.67,20.78,20.9]
for i,z in enumerate(rz):bolita(z,-15,.7+.06*i,-.2+.1*i)
let(20.62,-15);pop(21.0,-14,.9,'salta otra foto');A(B('q_pagina'),21.02,-17,.3);camp(21.35,81,-17,.4,.6)
# 7 vieron algo mas
aire(22.12,.3,-16,300,2200,-.2,40,'barrido');zumba(22.12,23.95,-32,60)
for i in range(3):bip(22.35+.5*i,-22,1040,.07,.3)
A(modal([2900,4700,6900],[.03,.02,.012],[1,.6,.4],.12,.3,6),22.97,-15,.1,name='se quita los lentes');A(coro(1.,(52,59,64,71),[(0,0),(.7,1),(1.,.2)],41,1800),22.95,-17,big=-8);let(23.06,-15)
# 8 una luz que baja
aire(23.95,.3,-16,400,2600,.2,44,'barrido');zumba(23.95,27.97,-34,60)
for i in range(20):tic(24.35+.165*i,-17,1.0+.01*i,0)
M.log.append((24.35,'pasan los dias',-17))
for i in range(7):A(B('q_pagina'),24.4+.46*i,-19,.1)
pop(25.28,-14,1.1,'una de esas zonas');tono(25.5,2.1,520,170,-21,.25,'se va apagando',.5)
for i in range(6):A(modal([1300,2500],[.012,.007],[1,.5],.05,.5,i),25.9+.3*i,-17-i,.5)
let(26.6,-14);camp(26.62,79,-16,0,.7)
# 9 hoy
aire(27.97,.3,-17,400,2600,0,50);A(coro(1.8,(64,71,76),[(0,0),(.6,1),(1.8,0)],51,2400),28.1,-21,big=-8)
A(B('q_pagina'),28.95,-5,.1,small=-12,name='arrancas la hoja');A(barrido(.3,[(0,1500),(.3,4200)],.7,[(0,0),(.05,1),(.2,.6),(.3,0)],52),28.95,-15,.2);camp(29.5,83,-13,0,1.,'solo hoy');camp(29.58,88,-15,.2,1.)
# 10 no abras la foto
aire(30.05,.35,-17,300,2000,-.2,56)
for i,z in enumerate((30.4,30.95,31.4,31.75,32.05)):latido(z,-13+1.2*i,'el corazon se acelera' if i==0 else '')
q=tt(1.4);A(norm(np.sin(TAU*np.cumsum(np.interp(q,[0,1.4],[330,660])*(1+.01*np.sin(TAU*9*q)))/SR))*env(1.4,[(0,0),(1.1,1),(1.4,0)]),30.9,-25,.1,name='casi la tocas')
let(31.98,-14);A(barrido(.3,[(0,500),(.15,1800),(.3,600)],.8,[(0,0),(.15,1),(.3,0)],57),32.3,-15,.4,name='quitas el dedo')
A(B('q_apaga'),32.70,-4,.4,small=-10,big=-14,name='bloqueas el telefono');A(modal([1500,2600],[.03,.02],[1,.5],.08,.6,9),32.72,-10,.4);tono(32.74,.3,700,120,-18,.2)
A(barrido(.55,[(0,180),(.55,1600)],1.1,[(0,0),(.5,1),(.55,0)],55),32.75,-20);A(sub(.7,95,34,.08,.26,2.,.4),33.3,-9,big=-14)
clip_final()
if __name__=='__main__':mezclar()
