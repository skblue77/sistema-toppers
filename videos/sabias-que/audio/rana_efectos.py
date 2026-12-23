"""Efectos y mezcla de LA RANA.  python rana_efectos.py carpeta_con_musica_y_voz salida"""
from efectos import *
def croa(t,g=-10,k=1.,pan=0,nombre=''):A(tomar('q_rana',.10,.50,k,150,9000,.005,.06),t,g,pan,small=-13,name=nombre)
def ranita(t,d,g,k=1.,pan=0,nombre=''):A(tomar('q_ranita',0,d*k,k,300,9000,.02,.08),t,g,pan,small=-14,name=nombre)
def hierve(a,b,p,g,k=.7,s=0,nombre=''):   # agua hirviendo: burbujas de verdad, mas graves y encimadas
    n=n_(b-a);y=np.zeros(n);B0=B('q_burbujas')
    for i,(q,v) in enumerate(((k,1.),(k*1.35,.7),(k*.8,.8))):
        z=ritmo(B0,q);z=np.tile(z,int(np.ceil((n+SR)/len(z)))+1)[n_(.7*i+s*.37):][:n];y+=v*z
    cubre(a,b,p,rms(filt(y,140,5200),.09),g,nombre)
def gas(a,b,p,g,nombre=''):   # hornilla de gas de verdad, en bucle
    x=B('q_hornilla',a=2.5,b=6.2);n=n_(b-a);x=np.tile(x,int(np.ceil(n/len(x)))+1)[:n];cubre(a,b,p,rms(filt(x,180,6500),.08),g,nombre)
def chapu(t,g=-9,k=1.,pan=0,nombre=''):A(tomar('q_chapuzon',0,.75,k,80),t,g,pan,small=-14,name=nombre)
def gotea(t,g=-18,k=1.,pan=.2):q=tt(.12);A(fade(np.sin(TAU*np.cumsum(np.interp(q,[0,.12],[700*k,1500*k]))/SR)*np.exp(-q/.035),.003,.03),t,g,pan,small=-14)
def grillo(t,d,g,pan=0,nombre=''):q=tt(d);A(fade(np.sin(TAU*4350*q)*np.clip(np.sin(TAU*31*q),0,1)*(((q*3.4)%1)<.55)+.3*np.sin(TAU*8700*q)*np.clip(np.sin(TAU*31*q),0,1)*(((q*3.4)%1)<.55),.01,.03),t,g,pan,small=-12,name=nombre)
def sube(t,d,g,f0,f1,nombre='',s=0):q=tt(d);f=np.interp(q,[0,d],[f0,f1]);A(norm(np.sin(TAU*np.cumsum(f)/SR)*(.8+.2*np.sin(TAU*9*q))+.25*np.sin(TAU*2*np.cumsum(f)/SR))*env(d,[(0,0),(.05,1),(d*.92,1),(d,0)]),t,g,.4,small=-14,name=nombre)
def fuego(t,g=-7,s=0,nombre=''):A(norm(filt(np.random.default_rng(s).standard_normal(n_(.8)),90,2600))*env(.8,[(0,0),(.05,1),(.2,.55),(.8,0)]),t,g,small=-12,name=nombre);A(sub(.4,120,45,.04,.14,2.2,.4),t,g+1);A(tomar('q_hornilla',.45,1.1,.8,120),t,g-4)
# ----------- 1 la rana en su jacuzzi -----------
golpe(0,-12,nombre='arranque');hierve(0,2.88,[(0,.7),(1.8,.7),(2.8,.7),(2.88,0)],-23,1.,0,'burbujas de jacuzzi');gas(0,2.88,[(0,.6),(2.8,.6),(2.88,0)],-32);croa(.04,-10,1.05,-.1,'rana de verdad')
for i,(z,m,d) in enumerate(((.62,76,.16),(.80,79,.16),(.98,83,.24),(1.30,79,.16),(1.48,76,.24))):q=tt(d);A(norm(np.sin(TAU*nota(m)*q+.5*np.sin(TAU*6*q)))*env(d,[(0,0),(.02,1),(d*.7,.7),(d,0)]),z,-24,-.3,small=-13,name='tararea' if i==0 else '')
A(barrido(.18,[(0,1700),(.18,600)],.7,[(0,0),(.06,1),(.18,0)],3),1.84,-15,small=-14,name='se baja los lentes');clon(1.98,-15,2.1);pop(1.88,-13,1.4,'!');camp(1.90,83,-15,.4,.7,'ve la salida');croa(2.44,-14,1.25,0)
# ----------- 2 el cuento -----------
aire(2.88,.32,-16,400,2600,.2,5);A(pagina(3),2.92,-10,small=-13,name='se abre el cuento');A(pagina(4),3.05,-14,.2);camp(3.12,76,-18,-.2,1.2);camp(3.24,79,-19,.2,1.2,'habia una vez')
gas(2.95,6.42,[(2.95,0),(3.4,.6),(6.2,1),(6.42,0)],-31);hierve(3.2,6.42,[(3.2,0),(4.4,.4),(6.2,1),(6.42,0)],-25,.85,1);sube(3.3,2.5,-27,230,480,'el agua se calienta despacito')
[A(sub(.12,120,70,.02,.04,1.5,.2),3.6+.5*i,-23,name='el caracol' if i==0 else '') for i in range(5)]
for i,z in enumerate((4.95,5.55)):A(respira('in',.35,i),z,-22,.2,name='ronquido' if i==0 else '');q=tt(.3);A(norm(filt(np.sign(np.sin(TAU*np.cumsum(np.interp(q,[0,.3],[70,55]))/SR)),60,700))*env(.3,[(0,0),(.08,1),(.3,0)]),z+.18,-23,.2)
A(sub(.35,150,50,.04,.10,2.4,.5),6.03,-5,big=-14,name='sello: ¿SEGURO?');A(toque(9),6.03,-9);A(pagina(6),6.05,-13)
# ----------- 3 la prueba de 1869 -----------
aire(6.42,.34,-13,400,3000,-.2,8,'barrido');cubre(6.42,15.94,[(6.42,0),(6.7,1),(15.7,1),(15.94,0)],rms(filt(np.random.default_rng(8).standard_normal(n_(9.53)),90,420),.08),-36)
for i,z in enumerate((6.7,7.2,7.7,8.2)):tic(z,-19,.62 if i%2 else .78,-.4)
M.log.append((6.7,'reloj de pared',-19));A(modal([nota(52),nota(52)*2.01,nota(52)*2.9],[.6,.4,.25],[1,.5,.3],1.4,.2,3),7.42,-11,big=-8,name='1869');clon(7.02,-17,2.);[A(sub(.10,150,80,.012,.035,1.6,.4),z,-13,-.4,name='llega el cientifico' if i==0 else '') for i,z in enumerate((8.34,8.52,8.68))]
A(modal([900,1500,2400],[.02,.014,.01],[1,.6,.4],.08,.7,2),9.30,-13,-.1,small=-13,name='gira la perilla');A(tomar('q_hornilla',.35,1.6,1.,120),9.36,-8,small=-13,name='prende la hornilla de verdad');gas(9.5,15.94,[(9.5,0),(9.9,1),(15.8,1),(15.94,0)],-27)
# ----------- 4 a los 25 grados -----------
aire(10.28,.3,-18,400,2600,.2,10);sube(10.45,1.05,-19,260,620,'sube el termometro')
for i in range(8):tic(10.45+.13*i,-19,.9+.06*i,-.5)
camp(11.5,83,-11,-.4,.9,'25 grados');croa(11.62,-9,1.2,0,'¿eh?');hierve(10.6,15.94,[(10.6,0),(11.6,.5),(13.0,.7),(15.8,.8),(15.94,0)],-27,.85,2)
for i,z in enumerate((12.12,12.48)):A(barrido(.13,[(0,700),(.07,1500),(.13,700)],.6,[(0,0),(.06,1),(.13,0)],i+20),z,-18,(-.5,.5)[i],small=-14,name='busca la salida' if i==0 else '')
A(tomar('q_boing',.42,1.0,1.25,120),12.96,-8,small=-13,name='¡salta! resorte de verdad');croa(13.0,-9,1.35,.1);chapu(13.0,-11,1.25,0,'salpica');A(barrido(.55,[(0,500),(.25,2000),(.55,600)],.8,[(0,0),(.2,1),(.55,0)],12),13.0,-15,.3);A(sub(.2,170,70,.02,.06,2.,.4),13.57,-8,.4,name='cae afuera');A(tomar('q_tela',2.5,2.66,.8,200),13.57,-13,.4);[gotea(13.66+.09*i,-20,1+.1*i,.4) for i in range(4)];[camp(13.64+.06*i,m,-15-i,.2,.9,'¡se fue!' if i==0 else '') for i,m in enumerate((76,79,83))]
# ----------- 5 una se quedo quieta -----------
aire(14.12,.3,-17,400,2600,-.2,14);[A(barrido(.12,[(0,500),(.06,1300),(.12,500)],.7,[(0,0),(.05,1),(.12,0)],i+30),14.98+.24*i,-20,.3*(-1)**i,small=-14,name='le mueve la mano' if i==0 else '') for i in range(4)];[pop(15.36+.14*i,-18,.7+.05*i,'...' if i==0 else '') for i in range(3)]
# ----------- 6 la que no tenia cerebro -----------
aire(15.94,.3,-18,400,2600,.2,16);q=tt(.36);A(norm(filt(np.sign(np.sin(TAU*np.cumsum(np.interp(q,[0,.36],[42,80]))/SR)),300,3500))*env(.36,[(0,.3),(.2,1),(.36,0)]),16.42,-17,small=-12,name='se abre la tapita');clon(16.78,-13,1.7);pop(16.88,-12,1.2,'SE RENTA')
A(np.r_[0,norm(filt(np.random.default_rng(3).standard_normal(n_(1.0)),200,700))*env(1.0,[(0,0),(.3,1),(1.,0)])],16.8,-27,big=-6,name='eco: vacio');A(tomar('q_boing',0,.35,1.8,300),17.22,-15,.1,small=-13);grillo(17.27,.85,-19,.4,'cri cri')
# ----------- 7 tu tambien -----------
aire(18.22,.36,-13,400,3000,-.2,18,'barrido');hierve(18.22,28.92,[(18.22,0),(18.5,.3),(20.2,.6),(21.8,.8),(23.1,1),(28.8,1),(28.92,0)],-23,.8,3,'el agua hierve');gas(18.22,28.92,[(18.22,0),(18.5,.5),(20.1,.9),(28.8,1),(28.92,0)],-29)
A(respira('out',.5,2),18.56,-24,0);[tic(19.0+.14*i,-15,.7+.03*i,-.1) for i in range(8)];M.log.append((19.0,'ella gira la perilla',-15));sube(19.0,1.15,-24,230,560);A(barrido(.35,[(0,3800),(.35,5200)],1.2,[(0,0),(.04,1),(.35,0)],19),20.24,-15,small=-13,name='¡quema!');pop(20.24,-14,1.2);mal(20.28,-20)
# ----------- 8 mentira, desprecio -----------
aire(20.82,.3,-18,400,2600,.2,20);[(fuego(z,-6,i+1,('MENTIRA','DESPRECIO')[i]),A(sub(.5,95,40,.06,.2,2.2,.4),z,-9,big=-12),sube(z+.02,.42,-22,(300,420)[i],(420,620)[i])) for i,z in enumerate((21.80,23.08))]
cubre(21.8,28.92,[(21.8,0),(22.2,.7),(23.4,1),(28.7,1),(28.92,0)],rms(filt(np.random.default_rng(9).standard_normal(n_(7.13)),80,700)*(1+.6*np.interp(np.arange(n_(7.13)),np.linspace(0,n_(7.13),90),np.random.default_rng(2).uniform(-1,1,90))),.08),-27,'fuego')
# ----------- 9 ya se le va a pasar -----------
aire(23.98,.28,-18,400,2600,-.2,22)
for i,z in enumerate(np.arange(24.1,26.6,.419/2)):A(barrido(.17,[(0,450),(.08,1100),(.17,450)],.9,[(0,0),(.08,1),(.17,0)],i+40),z,-22,.4,small=-14,name='se echa aire' if i==0 else '')
pop(25.02,-14,.9,'YA SE LE VA A PASAR');camp(25.06,76,-19,0,.6)
# ----------- 10 te fuiste acostumbrando -----------
aire(26.70,.36,-13,400,3000,.2,24,'barrido')
for i,z in enumerate((27.0,27.32,27.66,28.06)):pop(z,-13,(1.0,1.15,.95,.75)[i],('una lampara','un cuadro','una planta','una almohada')[i])
vidrio(27.02,-19,.8,2,-.5);A(toque(22),27.34,-13,.4,small=-14);A(tomar('q_tela',2.5,2.75,.9,200),28.08,-13,small=-14);sello=A(sub(.16,170,80,.02,.05,2.,.5),28.22,-13,name='MI CASITA');A(respira('out',.55,5),28.3,-23)
# ----------- 11 la rana no era cobarde -----------
aire(28.92,.34,-17,400,2600,-.2,26);hierve(28.92,33.3,[(28.92,0),(29.2,.6),(32.5,1),(33.2,.9),(33.3,0)],-24,.72,5);croa(29.0,-12,1.,.3);A(sub(.14,190,80,.02,.05,1.8,.3),29.12,-15,.3,name='su maletita')
A(coro(1.2,(64,71,76),[(0,0),(.2,1),(.9,.7),(1.2,0)],31,2200),29.75,-20,.3,big=-8);[camp(30.0+.06*i,m,-13-i,.3,1.1,'medalla: VALIENTE' if i==0 else '') for i,m in enumerate((76,80,83,88))]
# ----------- 12 ahi se iba a morir -----------
aire(30.86,.4,-18,250,1700,0,28)
for i in range(5):
    z=31.0+.42*i;A(tomar('q_boing',.42,.70,1.5+.05*i,200),z,-15-1.6*i,.4,small=-12,name='se va saltando' if i==0 else '');A(sub(.10,170,80,.012,.035,1.7,.4),z+.40,-13-1.6*i,.4)
croa(31.03,-15,1.15,.4);[glup(31.9+.32*i,-17,-.4,.75-.05*i,'te hundes' if i==0 else '') for i in range(3)]
A(barrido(2.2,[(0,180),(2.2,2600)],1.1,[(0,.1),(1.4,.5),(2.16,1),(2.2,0)],30),31.1,-17,name='crece con el redoble')
A(B('q_apaga'),33.255,-5,small=-9,big=-16,name='se apaga la hornilla');A(barrido(.35,[(0,2500),(.35,300)],1.2,[(0,1),(.35,0)],33),33.3,-15,big=-12);A(sub(.7,95,34,.08,.26,2.,.4),33.3,-9,big=-14)
clip_final()
if __name__=='__main__':mezclar()
