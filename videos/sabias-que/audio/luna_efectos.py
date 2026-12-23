"""Efectos y mezcla de LA LUNA.  python luna_efectos.py carpeta_con_musica_y_voz salida"""
from efectos import *
def pasito(t,g=-12,pan=0,s=0,nombre=''):A(sub(.10,230,110,.012,.035,1.6,.4),t,g,pan,small=-14,name=nombre);A(toque(200+s),t,g-5,pan)
def grillos(a,b,p,g,s=0,nombre=''):   # noche: grillos hechos con codigo
    n=n_(b-a);t=np.arange(n)/SR;y=np.zeros(n)
    for f,r,h in((4300+60*s,2.9,.0),(4750,2.3,.21),(3900,1.7,.4)):y+=np.sin(TAU*f*t)*np.clip(np.sin(TAU*28*t),0,1)*(((t*r+h)%1)<.34)
    cubre(a,b,p,rms(y,.05),g,nombre)
def ciudad(a,b,p,g,nombre='',s0=0):cubre(a,b,p,rms(filt(B('q_ciudad',a=s0,b=min(14,s0+b-a+.05)),90,5000),.09),g,nombre)
def espacio(a,b,p,g,m=(40,47,52),nombre=''):   # vacio: notas largas y graves
    n=n_(b-a);t=np.arange(n)/SR;y=sum(np.sin(TAU*nota(k)*t*(1+.0008*i)+i)*(.7+.3*np.sin(TAU*.31*t+i)) for i,k in enumerate(m));cubre(a,b,p,rms(y+filt(np.random.default_rng(7).standard_normal(n),200,900)*.5,.08),g,nombre)
def laser(t,d,g,k=1.,pan=0,nombre=''):q=tt(d);f=1900*k*np.exp(-q/(d*.55))+260*k;A(norm(np.sin(TAU*np.cumsum(f)/SR)+.35*np.sign(np.sin(TAU*np.cumsum(f*.5)/SR)))*env(d,[(0,0),(.006,1),(d*.5,.4),(d,0)]),t,g,pan,small=-13,name=nombre)
def viaja(t,d,g,f0,f1,p0,p1,nombre=''):   # rayo de luz que va y viene
    q=tt(d);y=norm(filt(np.sin(TAU*np.cumsum(np.interp(q,[0,d],[f0,f1]))/SR)*(1+.5*np.sin(TAU*52*q)),200,7000))*env(d,[(0,0),(.05,1),(d*.9,.8),(d,0)]);w=np.linspace(p0,p1,len(y));A(np.stack([y*np.minimum(1,1-w*.75),y*np.minimum(1,1+w*.75)],1),t,g,small=-12,name=nombre)
def notif(t,g=-12,pan=-.2,alto=1.,nombre=''):   # aviso de mensaje
    for i,m in enumerate((83,88)):camp(t+.09*i,m*alto if alto==1 else m-alto,g-i,pan,.35,nombre if i==0 else '')
# ----------- 1 la luna se va de puntitas -----------
golpe(0,-12,nombre='arranque');ciudad(0,2.52,[(0,.8),(2.45,.8),(2.52,0)],-29,'ciudad de noche de verdad');grillos(0,2.52,[(0,1),(2.5,1),(2.52,0)],-37,nombre='grillos');camp(.02,71,-16,.2,1.5,'la luna')
for i,z in enumerate((1.04,1.46,1.88,2.24)):A(barrido(.2,[(0,500),(.1,1500),(.2,600)],.7,[(0,0),(.09,1),(.2,0)],i),z,-21,small=-14);pasito(z+.24,-11,.1,i,'pasito de puntitas' if i==0 else '');camp(z+.24,(76,74,72,71)[i],-20,.1,.4)
# ----------- 2 casi 4 centimetros -----------
aire(2.52,.3,-17,400,2600,.2,10);espacio(2.52,5.2,[(2.52,0),(2.8,1),(5.0,1),(5.2,0)],-27);A(modal([420,830,1500],[.06,.03,.02],[1,.5,.3],.2,.8,2),2.72,-14,.4,small=-13,name='la regla')
from bisect import bisect
def smo(k):return k*k*(3-2*k)
Z=np.linspace(3.0,4.35,600);V=np.array([3.8*smo((z-3)/1.35) for z in Z])
for i in range(1,39):
    k=np.searchsorted(V,i/10-1e-6)
    if k<600:tic(Z[k],-20 if i%10 else -13,1.0+.012*i,.3)
q=tt(1.35);A(norm(np.sin(TAU*np.cumsum(np.interp(q,[0,1.35],[150,330]))/SR)+.3*np.sin(TAU*2*np.cumsum(np.interp(q,[0,1.35],[150,330]))/SR))*env(1.35,[(0,0),(.2,1),(1.2,1),(1.35,0)]),3.0,-20,small=-14,name='se va separando');camp(4.36,79,-13,.1,.9,'3.8')
# ----------- 3 las uñas -----------
aire(5.2,.32,-14,400,3000,-.2,12,'barrido')
q=tt(1.65);f=np.interp(q,[0,1.65],[260,700]);A(norm(filt(np.sign(np.sin(TAU*np.cumsum(f)/SR))*(.6+.4*np.sin(TAU*14*q)),250,2600))*env(1.65,[(0,0),(.2,.8),(1.5,1),(1.65,0)]),5.5,-23,small=-14,name='crece la uña')
Vz=np.array([smo(k) for k in np.linspace(0,1,600)])
for i in range(12):z=5.5+1.6*np.interp(i/12,Vz,np.linspace(0,1,600));A(pagina(i),z,-17,.1,small=-14,name='pasan los meses' if i==0 else '');tic(z,-19,.9+.03*i)
A(sub(.18,190,80,.02,.05,2.,.5),7.1,-11,name='1 AÑO');camp(7.12,76,-16,.1,.7)
# ----------- 4 nadie lo nota -----------
aire(7.6,.3,-17,400,2600,.2,14);ciudad(7.6,9.62,[(7.6,0),(7.8,1),(9.5,1),(9.62,0)],-25,'gente en la calle',5)
for i,z in enumerate((7.72,8.02,8.55,8.95,9.3)):tic(z,-19,1.6+.1*(i%3),(-.7,.3,-.2,.7,.1)[i]);tic(z+.09,-21,1.7,(-.7,.3,-.2,.7,.1)[i])
M.log.append((7.72,'todos en el celular',-19))
q=tt(.34);f=np.interp(q,[0,.1,.34],[620,980,640]);A(norm(filt(sum(np.sin(TAU*h*np.cumsum(f)/SR)/h**.8 for h in range(1,9)),500,5000))*env(.34,[(0,0),(.05,1),(.22,.8),(.34,0)]),8.30,-15,-.4,small=-13,name='el gato si lo ve: miau');pop(8.3,-16,1.3)
# ----------- 5 los espejos -----------
aire(9.62,.3,-17,400,2600,-.2,16);espacio(9.62,12.42,[(9.62,0),(9.9,1),(12.2,1),(12.42,0)],-24,(38,45,52),'silencio del espacio')
B0=np.pi/7.5
for i in range(1,3):A(sub(.22,130,60,.02,.08,1.7,.3),9.6+B0*i,-12,-.4+.2*i,name='saltitos en la luna' if i==1 else '');A(barrido(.16,[(0,1500),(.16,500)],.9,[(0,1),(.16,0)],20+i),9.6+B0*i,-21)
def radio(t,d,s,g=-19):   # voz por radio, sin palabras
    q=tt(d);r=np.random.default_rng(s);f=150*(1+.12*np.interp(q,np.linspace(0,d,7),r.uniform(-1,1,7)));y=sum(np.sin(TAU*h*np.cumsum(f)/SR)/h**.6 for h in range(1,20))*np.clip(np.sin(TAU*5.5*q),0,1);A(norm(np.tanh(3*filt(y,700,2300))+.12*filt(r.standard_normal(len(q)),700,3000))*env(d,[(0,1),(d-.01,1),(d,0)]),t,g,.5,small=-15)
radio(9.75,.6,3,-21);A(np.sin(TAU*2525*tt(.10))*env(.10,[(0,0),(.005,1),(.09,1),(.10,0)]),10.38,-23,.5,name='radio del astronauta')
clon(10.92,-10,1.4,.3,'pone el espejo');A(brillo(1.0,[(0,20),(1.0,3)],5,nota(83)),10.98,-18,.3,name='brillan los espejos');A(barrido(.16,[(0,600),(.08,1700),(.16,700)],.8,[(0,0),(.08,1),(.16,0)],25),11.5,-18,small=-14);pop(11.68,-17,1.1,'saludo')
# ----------- 6 el laser, 2.56 segundos de verdad -----------
aire(12.42,.34,-14,400,3000,.2,28,'barrido');grillos(12.42,18.6,[(12.42,.4),(12.7,1),(18.4,1),(18.6,0)],-38,1)
q=tt(.62);A(norm(np.sin(TAU*np.cumsum(np.interp(q,[0,.62],[120,900]))/SR)+.4*np.sin(TAU*2*np.cumsum(np.interp(q,[0,.62],[120,900]))/SR))*env(.62,[(0,0),(.58,1),(.62,0)]),12.62,-20,-.4,small=-14,name='carga el laser');A(modal([1500,2900],[.03,.02],[1,.5],.05,.6,8),13.22,-14,.3,name='cronometro')
laser(13.25,.5,-9,1.,-.4,'¡disparo!');golpe(13.25,-12);viaja(13.27,1.26,-23,500,1300,-.5,.5,'la luz sube')
for i in range(6):tic(13.25+.427*i,-19,1.3 if i%2 else 1.0,.4)
vidrio(14.53,-10,1.1,3,.5,'pega en el espejo');camp(14.53,88,-14,.5,.9);viaja(14.55,1.24,-23,1300,500,.5,-.5,'y baja');camp(15.81,83,-11,-.3,1.0,'llego: 2.56 segundos');A(modal([1500,2900],[.03,.02],[1,.5],.05,.6,9),15.81,-13,.3);golpe(15.81,-13)
# ----------- 7 cada año un poquito mas -----------
aire(16.2,.3,-17,400,2600,-.2,30)
for i,z in enumerate((16.24,16.78,17.32,17.86)):
    d=.17+.025*i;laser(z+.05,.16,-16,1.-.08*i,-.4,'1970, 1988, 2007, 2026' if i==0 else '');vidrio(z+.05+d,-17,1.1-.05*i,i,.4);camp(z+.05+2*d,(83,81,79,76)[i],-15,-.2,.6);A(barrido(.2,[(0,400),(.1,1200),(.2,500)],.8,[(0,0),(.1,1),(.2,0)],31+i),z,-21,small=-14)
pop(17.0,-15,1.2,'0.00000000025 segundos')
# ----------- 8 ya no va a poder tapar el sol -----------
aire(18.62,.34,-14,300,2200,.2,35,'barrido');q=tt(.62);A(norm(np.sin(TAU*np.cumsum(np.interp(q,[0,.62],[95,48]))/SR))*env(.62,[(0,0),(.4,1),(.62,.6)]),18.62,-12,name='la luna tapa el sol');A(coro(1.2,(52,59,64),[(0,0),(.3,1),(1.2,0)],20,1300),18.9,-19,big=-8,name='eclipse')
A(barrido(1.0,[(0,3000),(1.0,500)],.9,[(0,0),(.3,.7),(.9,1),(1.0,0)],36),19.75,-18,name='pasan 600 millones de años');q=tt(1.0);A(norm(np.sin(TAU*np.cumsum(np.interp(q,[0,1.],[420,190]))/SR))*env(1.,[(0,0),(.1,1),(.9,.7),(1.,0)]),19.75,-22,small=-14,name='se encoge')
A(coro(1.1,(64,71,76,80),[(0,0),(.12,1),(.7,.8),(1.1,0)],21,2800),20.66,-18,big=-8,name='ya no lo tapa');camp(20.7,88,-14,.2,1.2,'destello');A(sub(.2,170,90,.02,.06,1.6,.3),19.8,-14)
# ----------- 9 asi se fue ella -----------
aire(21.75,.36,-14,400,2600,0,38);ciudad(21.75,23.28,[(21.75,0),(21.95,1),(23.1,1),(23.28,0)],-29,'',9)
A(barrido(.36,[(0,500),(.18,2300),(.36,700)],.7,[(0,0),(.18,1),(.36,0)],39),21.80,-14,small=-13,name='la luna gira: es ella');camp(22.02,76,-16,0,1.0);A(barrido(.36,[(0,700),(.18,1700),(.36,400)],.7,[(0,0),(.18,1),(.36,0)],40),22.62,-14,small=-13,name='y te da la espalda');crac(23.02,-13,4,'se te parte')
# ----------- 10 un minuto, una hora, un dia -----------
aire(23.28,.3,-17,400,2600,.2,42);ciudad(23.28,28.52,[(23.28,0),(23.5,1),(28.3,1),(28.52,0)],-31,'',0)
for i,(a,b,c_) in enumerate(((23.80,24.13,24.93),(25.75,25.98,26.45),(27.25,27.48,27.98))):
    A(barrido(b-a+.05,[(0,500),(b-a,2600),(b-a+.05,2600)],.7,[(0,0),(.08,1),(b-a+.05,0)],43+i),a,-14,.1,small=-13,name='mandas mensaje' if i==0 else '');pop(a-.30,-15,1.1);pop(b,-19,1.4)
    for j in range(int((c_-b-.35)/(.2-.05*i))):tic(b+.1+j*(.2-.05*i),-18,.85 if j%2 else 1.05,-.3)
    if i==0:M.log.append((b,'el reloj corre',-18))
    A(barrido(.42,[(0,2400),(.42,700)],.7,[(0,0),(.3,1),(.42,0)],47+i),c_-.42,-19)
    if i==0:notif(c_,-11,-.2,1.,'contesta: ¡holaa!');pop(c_+.12,-16,1.5)
    elif i==1:camp(c_,81,-13,-.2,.4,'contesta: hola')
    else:A(modal([nota(64),nota(64)*2.],[.12,.05],[1,.3],.3,.3,5),c_,-13,-.2,name='contesta: ok');mal(c_+.1,-24)
for i,z in enumerate((25.36,26.86)):A(barrido(.36,[(0,700),(.2,1500),(.36,400)],.9,[(0,0),(.2,1),(.36,0)],50+i),z,-19,.4,name='ella se aleja' if i==0 else '')
# ----------- 11 no se fue de golpe -----------
aire(28.52,.34,-14,400,3000,-.2,52,'barrido')
for i in range(9):pasito(28.70+.143*i,-10-1.5*i,.0+.08*i,60+i,'paso a paso' if i==0 else '')
A(barrido(1.4,[(0,900),(1.4,300)],1.1,[(0,.3),(.8,1),(1.4,0)],53),28.75,-24)
# ----------- 12 igual de cerca -----------
aire(30.16,.5,-16,250,1700,0,54);cubre(30.2,33.3,[(30.2,0),(31.3,.8),(32.8,1),(33.25,.8),(33.3,0)],norm(brisa(3.12,8,320,2,1.)),-24,'viento de noche');grillos(30.3,33.3,[(30.3,.6),(32.5,.5),(33.3,0)],-40,2)
A(barrido(2.2,[(0,180),(2.2,2600)],1.1,[(0,.1),(1.4,.5),(2.16,1),(2.2,0)],55),31.1,-17,name='crece con el redoble');q=tt(1.9);A(norm(np.sin(TAU*np.cumsum(np.interp(q,[0,1.9],[nota(76),nota(64)]))/SR)+.2*np.sin(TAU*2*np.cumsum(np.interp(q,[0,1.9],[nota(76),nota(64)]))/SR))*env(1.9,[(0,0),(.3,1),(1.6,.5),(1.9,0)]),31.0,-23,.3,big=-7,name='se hace chiquita')
A(B('q_apaga'),33.255,-5,small=-9,big=-16,name='se apaga la luna');A(sub(.7,95,34,.08,.26,2.,.4),33.3,-9,big=-14)
clip_final()
if __name__=='__main__':mezclar()
