"""Banda de efectos de WHY NOT NOW? (V2). Lee tiempos.json: cada sonido cae en el mismo instante que la animacion.
uso: python efectos.py musica.wav carpeta_salida   -> mezcla.wav, solo_efectos.wav y hoja_de_efectos.txt"""
import sys,os,json
from sonidos import *
Z=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tiempos.json')));E,X,BEAT,Q0=Z['E'],Z['X'],Z['BEAT'],Z['Q0'];Q=lambda n:Q0+BEAT*n;H=BEAT/2;T=E['fin']
M=Mezcla(T);AR=M.add;MU=Mezcla(T);U=MU.add;rr=np.random.default_rng(11)   # M: efectos. MU: cuerdas, piano y coro de la escena de la luz
lluvia1=esc('5-193339-A-10',.05,4.95,160);lluvia2=esc('4-181286-A-10',.05,4.95,160);viento=esc('3-117504-A-16',0,5,140,5000);rugido=esc('5-117773-A-16',0,5,90,3000)
P_piedra=golpes(esc('1-155858-E-25',lo=70),.25,.3);P_madera=golpes(esc('4-198962-B-25',lo=60),.35,.3)
MAD_=lambda:norm(filt(P_madera[1],70,1400))
def A(x,t,g=0,pan=0,small=None,big=None,name=''):AR(x,t,g,pan,None if small is None else small-7,None if big is None else big-5,name)   # con mucha reverberacion los sonidos reales dejan de reconocerse
def nom(t,n):M.log.append((round(t,3),n,0))
def paso(t,P,g,pan=0,k=1.,peso=-8,i=[0],**kw):  # paso real + cuerpo grave corto
    i[0]+=1;s=ritmo(P[(i[0]*5+3)%len(P)],k*(1+.05*rr.uniform(-1,1)));A(s,t-.03/k,g+rr.uniform(-1.2,.8),pan,**kw);A(sub(.14,150,72,.02,.045,1.6,.5),t,g+peso-5,pan)
def aire(t,kind,dur,g,pan=0,nombre='',**kw):A(respira(kind,dur,int(t*1000)),t,g,pan,name=nombre,**kw)
def trueno(t,clip,g,k=1.,pan=0,pre=.05,name='trueno'):
    x=pico(norm(esc(clip,0,5,35)),pre);x=ritmo(x,k);AR(fade(x,.004,1.2),t-pre/k,g,pan,big=-12,name=name);A(sub(1.6,85,34,.09,.5,2.4,.5),t,g-13)
SOP=norm(filt(banco('soplo'),60));PKS=np.argmax(media(SOP**2,.06))/SR;PAL=golpes(esc('1-115921-A-22',lo=80),.55,.2,.012,.18)[0]
def whoosh(t,dur,g,f0,f1,f2,pk=.5,bw=.8,pan=0,seed=0,name='',**kw):   # un soplo real; debajo, un barrido sintetizado que lo alarga
    k=float(np.clip(.8/dur,.42,1.7));A(norm(filt(ritmo(SOP,k),60,min(9000,f1*3.5))),t-PKS/k,g-1,pan,name=name,**({'big':-9}|kw));A(barrido(dur,[(0,f0),(dur*pk,f1),(dur,f2)],bw,[(0,0),(dur*pk*.6,.28),(dur*pk,1),(dur*(pk+(1-pk)*.4),.35),(dur,0)],seed),t-dur*pk,g-10,pan,**kw)
def golpe(t,g,f0=120,f1=40,dec=.32,ruido=900,name='golpe',boom=-7):
    A(sub(1.3,f0,f1,.06,dec,2.6,.45),t,g,name=name);x=filt(rr.standard_normal(n_(.5)),70,ruido)*np.exp(-tt(.5)/.09);A(norm(x),t,g-5,big=-10)
    if boom is not None:A(sonic('bd_boom',1.05),t-.004,g+boom,big=-16)
OSC=sonic('ambi_dark_woosh');OPK=np.argmax(media((OSC**2).mean(1),.12))/SR
def oscuro(t,g,k=1.,pan=0,name='',rev=False,**kw):  # la sombra se mueve: soplo grave, su punto mas fuerte cae en t
    x=np.stack([ritmo(OSC[:,c],k) for c in(0,1)],1);p=OPK/k
    if rev:x=x[::-1];p=len(x)/SR-p
    A(x,t-p,g,pan,name=name,**kw)
    if not rev:A(filt(ritmo(SOP,.72*k),60,5200),t-PKS/.72/k,g-5,pan,big=kw.get('big',-14))
TOMO=sonic('drum_tom_lo_hard',.62,30,900)
def pisada(t,g,pan=0,k=1.,piedra=True):  # paso de la sombra: pesa mucho mas que el chico
    A(np.stack([ritmo(TOMO[:,c],k) for c in(0,1)],1),t-.004,g,pan,big=-13);A(sub(.5,78,40,.05,.15,2.6,.5),t,g-3,pan)
    if piedra:A(ritmo(P_piedra[int(t*7)%len(P_piedra)],.62),t-.05,g-9,pan,big=-14)
HUM=sonic('ambi_haunted_hum',.927*.5,45,620)
def presencia(a,b,pts,g,pan=-.35,k=1.,seed=0,name='presencia de la sombra'):  # zumbido vivo que la acompana (Do#)
    d=b-a;t=tt(d);x=np.stack([bucle(ritmo(HUM[n_(4):n_(16),c],k),d,1.5) for c in(0,1)],1);v=np.tanh(3*(np.sin(TAU*nota(37)*k*t+1.5*np.sin(TAU*.7*t+seed))+.6*np.sin(TAU*nota(44)*k*t)+.3*np.sin(TAU*nota(49)*k*t)))*(.6+.4*np.sin(TAU*1.7*t+seed));y=rms(x,.1)*1.4+rms(filt(v,60,480),.06)[:,None]
    A(norm(y)*env(d,pts)[:,None],a,g,pan,big=-14,name=name)
def tela(t,dur,g,pan=0,f=1000,seed=0,name='',**kw):A(filt(barrido(dur,[(0,f*.7),(dur*.45,f*1.6),(dur,f*.6)],.85,[(0,0),(dur*.3,1),(dur*.55,.45),(dur*.7,.7),(dur,0)],900+seed),120),t,g,pan,name=name,**kw)
def tono_cuarto(a,b,lo,hi,r):
    d=b-a;A(rms(np.stack([filt(R.standard_normal(n_(d)),lo,hi) for _ in(0,1)],1),r)*env(d,[(0,0),(.35,1),(d-.35,1),(d,0)])[:,None],a,0)
FUE=[pico(esc(c,a,b,45),.004) for c,a,b in(('2-117615-B-48',1.24,2.42),('5-160614-D-48',.73,1.70),('2-117615-B-48',2.47,4.05),('1-160563-B-48',.39,2.2),('2-117615-B-48',.31,1.22),('1-160563-A-48',2.44,4.2),('2-117615-A-48',2.10,2.86),('2-117615-B-48',4.10,5))]
def fuego(t,g,pan=0,s=0,lejos=0,sube=.5):  # cohete: silbido que sube, estallido real y chisporroteo
    r=np.random.default_rng(700+s)
    if sube:u=tt(sube);p=TAU*np.cumsum(np.interp(u,[0,sube],[700,1900+r.uniform(-300,300)])*(1+.012*np.sin(TAU*17*u)))/SR;A(norm(np.sin(p)*.35+filt(r.standard_normal(len(u)),1200,5200)*.25)*env(sube,[(0,0),(sube*.5,.7),(sube*.9,1),(sube,0)]),t-sube,g-15,pan*.6,big=-10)
    x=ritmo(FUE[s%len(FUE)],r.uniform(.86,1.05));x=fade(norm(filt(x,50,900 if lejos else 9000)+(0 if lejos else .9)*filt(x,45,170)),.001,min(.5,len(x)/SR*.6));AR(x,t-.004,g,pan,big=-9 if lejos else -12)
    if not lejos:
        y=np.zeros(n_(1.5))
        for q in t*0+np.sort(r.exponential(.42,70)):
            if q<1.4:k=n_(q);e=filt(r.standard_normal(260),2200,9000)*np.exp(-np.arange(260)/r.uniform(18,60))*r.uniform(.2,1);y[k:k+260]+=e
        A(norm(y),t+.12,g-13,pan,big=-12)
def campanita(t,m,g,pan=0,d=1.6,**kw):f=nota(m);AR(modal([f,2*f,3*f,4.02*f,5.4*f],[d*.6,d*.42,d*.26,d*.18,d*.1],[1,.55,.3,.2,.1],d,.12,int(t*100),.0012),t,g,pan,big=-8,**kw)
def cristales(t,g,pan,n,dur,seed,name=''):
    r=np.random.default_rng(seed);y=np.zeros(n_(dur+.5))
    for i in range(n):
        e=modal(r.uniform(1500,6500)*np.array([1,1.63,2.41]),np.array([.09,.06,.03])*r.uniform(.5,1.5),[1,.5,.3],.3,.5,i+seed)*r.uniform(.15,1);k=n_(min(dur,r.exponential(dur*.2)));y[k:k+len(e)]+=e
    A(norm(y),t,g,pan,small=-10,big=-12,name=name)
def tormenta(a,b,pts,vien,g=0):
    d=b-a+.2;ll=np.stack([bucle(lluvia1,d),bucle(lluvia2,d)],1);A(rms(ll,.05)*env(d,pts)[:,None],a,g,name='lluvia');A(rms(np.stack([brisa(d,int(a)+3,190,1.8),brisa(d,int(a)+4,190,1.8)],1),.05)*env(d,vien)[:,None],a,g-1,name='viento')
L=lambda t,v:(t,v)
CAD=[pico(norm(filt(banco(n),180)),.02) for n in('cadena3','herrajes')]   # sin eco: con eco la cadena parecia un disparo
def cad(t,g,pan=0,dur=.5,k=1.,i=0,name=''):x=ritmo(CAD[i%2],k);d=min(dur,len(x)/SR-.01);A(fade(x[:n_(d)],.003,d*.6),t-.02/k,g,pan,name=name)
# ============ 1. LA ESCALERA: DEPRESSION, LA SOMBRA Y LA CADENA ============
T1=X['tiron'];C1=E['cuarto']
tormenta(0,C1+.1,[(0,1),(T1-.1,1),(T1+.35,.6),(C1-.05,.8),(C1+.03,0),(C1+.3,0)],[(0,.7),(T1-.2,.85),(T1+.4,1.6),(C1-.08,2.9),(C1+.03,0),(C1+.3,0)])
trueno(.12,'1-101296-A-19',-3,.95,-.2);trueno(2.342,'4-161519-A-19',-6,.95,-.3,name='trueno: se ve la sombra');trueno(4.098,'1-101296-B-19',-8,1,.3);trueno(5.289,'1-101296-A-19',-5,1.08,.1)
presencia(0,T1+.7,[(0,.35),(1.6,.5),(2.7,1),(T1,1.15),(T1+.25,1.3),(T1+.7,0)],-13)
for i,q in enumerate((.017,.433,1.017,1.6,2.192)):  # el pie toca en estos instantes (medidos en la animacion)
    paso(max(.035,q),P_piedra,-8,.22,.95-.02*i,-6)
    if i:aire(q+.10,'out' if i%2 else 'in',.40,-14,.28,small=-14)
for i,q in enumerate((0,2*BEAT,4*BEAT)):cad(max(.03,q+.02),-8-i,.05,1.1,(1.1,.98,1.05)[i],1,name='la cadena se tensa' if i==0 else '')
for i,q in enumerate((.6,1.75,3.6,4.3)):cad(q,-17,.05,.8,(1.1,.9,1.05,.9)[i],(1,0,1,0)[i])
nom(0,'pasos pesados y respiracion');pisada(.492,-13,-.4);pisada(1.667,-11.5,-.4);pisada(3.117,-9,-.35);nom(.492,'pasos de la sombra detras');oscuro(2.72,-9,.85,-.25,'aparece la sombra',big=-14)
A(ritmo(P_piedra[2],.8),3.045-.03/.8,-5,.15);A(sub(.2,120,60,.03,.06,1.6,.4),3.045,-13,.15);tela(2.95,.45,-17,.15,900,1,small=-12);nom(3.05,'cae de rodillas');paso(3.16,P_piedra,-14,.25,1.25,-12)
for q,k,d,g in((2.55,'in',.42,-13),(3.32,'out',.62,-11),(4.02,'in',.42,-14),(4.5,'out',.6,-12)):aire(q,k,d,g,.18,small=-12)
nom(3.32,"respira sin fuerzas: I CAN'T DO THIS ANYMORE");oscuro(3.75,-14,1.25,-.1,'la sombra se le apoya encima')
cad(T1,-3.5,0,1.2,1.,1,name='TIRON de cadena');cad(T1+.005,-5,.1,1.3,.62,0);A(sub(.6,140,50,.04,.14,2.4,.5),T1,-11);A(barrido(.3,[(0,900),(.3,2600)],.7,[(0,0),(.04,1),(.3,0)],5),T1-.03,-9,.2,small=-10);aire(T1+.03,'in',.32,-7,.2,'jadeo',big=-14)
A(barrido(C1-T1-.02,[(0,300),(C1-T1-.1,2600),(C1-T1-.02,3200)],.9,[(0,0),(.4,.16),(1.2,.55),(C1-T1-.08,1),(C1-T1-.02,0)],6),T1,-6,0,name='caida: viento que crece');x=sonic('drum_cymbal_soft',.8)[::-1];A(x[-n_(1.6):]*env(1.6,[(0,0),(1.5,1),(1.6,0)])[:len(x[-n_(1.6):]),None],C1-1.6,-14)
# ============ 2. EL CUARTO: I'LL START TOMORROW / NEXT MONTH / NEXT YEAR ============
TI=X['cama'];A(sub(.3,105,52,.03,.07,1.6,.4),TI,-11);A(norm(filt(ritmo(SOP,.6),50,700)),TI-PKS/.6+.02,-6,small=-9,name='cae en la cama');A(norm(filt(banco('golpe_sordo'),45,2600))[:n_(.5)]*env(.5,[(0,1),(.2,.6),(.5,0)]),TI-.03,-10,small=-9)
TAP=golpes(esc('5-215005-A-32',lo=150),.4,.1,.006,.08);tap=lambda i:TAP[i%len(TAP)]
aire(TI+.15,'in',.40,-8,small=-10,nombre='despierta de golpe');aire(TI+.75,'out',.85,-14,small=-10);tono_cuarto(C1+.05,E['mama']+.05,70,420,.0065)
q=7.95;k=0
while q<11.75:
    if not any(abs(q-h)<.12 for h in X['hojas']):A(tap(k),q,-13.5+rr.uniform(-2,1),-.12+.1*(q>10));pass
    k+=1;q+=1/2.2
nom(7.95,'toques en la pantalla del celular')
x=sonic('ambi_glass_rub',1.369,500);A(x*env(len(x)/SR,[(0,0),(.7,1),(1.4,.5),(len(x)/SR,0)])[:,None],7.72,-26,-.1,big=-8,name='algo roza el vidrio: la sombra en la ventana')
presencia(7.6,12.35,[(0,0),(.6,.45),(1.45,.55),(1.55,.9),(2.9,.8),(3.1,1.25),(4.4,1.3),(4.75,0)],-16,-.1,seed=2)
HOJ=norm(filt(banco('hoja'),160))
for i,q in enumerate(X['hojas']):kh=(.7,.74,.66,.6)[i];A(fade(ritmo(HOJ,kh),.02,.1),q-.28/kh+.08,-5,.35-.25*(i>1),small=-11,name='pasa la hoja: '+('febrero, marzo...','se va el mes','se va la mitad del ano','NEXT YEAR')[i]);whoosh(q-.05,.7,-20,300,900,350,.5,1,.1,30+i)
tela(8.15,.4,-20,-.1,800,2,small=-12);tela(9.13,.4,-19,-.1,900,3,small=-12)
oscuro(X['hojas'][1]+.12,-13,1.15,.25,'la sombra ya esta en el rincon',big=-14);oscuro(X['hojas'][3]+.22,-8,.92,-.25,'la sombra lo abraza',big=-14);A(sub(.9,88,44,.08,.28,2.2,.5),X['hojas'][3]+.1,-12,-.2);tela(X['hojas'][3]+.1,.55,-18,-.3,700,4,small=-12)
for q,s,g in((11.32,3,-17),(11.72,5,-19)):fuego(q,g,-.45,s,1,0)
nom(11.32,'fuegos artificiales lejos: otro ano que se va');whoosh(12.36,.8,-8,180,1100,500,.88,.9,0,40,name='la camara atraviesa la puerta',big=-20)
# ============ 3. LA MAMA: DINNER IS READY, SON ============
TIC=golpes(esc('1-48413-A-38',0,5,300),.25,.3,.02,.16)
def tic(t,g,pan=.4):
    for i,(q,k) in enumerate(((t,0),(t+.5,-2.5))):A(TIC[(2*int(t)+i)%len(TIC)],q-.02,g+k,pan,small=-10,big=-22)
tono_cuarto(E['mama']-.05,E['espaldas']+.1,90,300,.005);KN=golpes(esc('5-251426-A-30',0,1.7,60),.35,.12,.012,.2)
for i,q in enumerate(X['toc']):A(fade(KN[i+1],.001,.09),q-.012,-2.5-1.2*(i==1),-.12,big=-30,name='toca la puerta' if i==0 else '')
REL=norm(esc('3-164688-A-38',0,5,300));A(fade(REL,.4,.8),13.42,-20,.4,name='reloj del pasillo')
presencia(13.4,15.62,[(0,0),(.5,.7),(1.0,.8),(1.3,1.4),(1.9,1),(2.22,0)],-18,-.5,seed=4)
aire(13.58,'in',.5,-15,-.4,'el levanta la cabeza: casi contesta',small=-10);tela(13.6,.4,-20,-.4,900,6,small=-12)
oscuro(14.58,-9,1.5,-.45,'la sombra lo vuelve a sentar',big=-14);A(sub(.5,95,46,.05,.15,2.4,.5),14.6,-12,-.4);cad(14.56,-15,-.4,.8,1.1,1);aire(14.72,'out',.55,-16,-.4,small=-10)
tela(14.33,.5,-17,.3,850,7,small=-10,name='ella se agacha');PL=X['plato']
LOZ=norm(filt(banco('loza'),250));A(fade(ritmo(LOZ,.92)[:n_(.08)],.0008,.05),PL-.004,-11,.3,small=-8,name='deja el plato en el piso');A(fade(ritmo(LOZ,1.12)[:n_(.06)],.0008,.04),PL+.10,-18,.32,small=-8);A(filt(MAD_()[:n_(.2)],60,420),PL-.03,-14,.3)
A(respira('out',.75,1,1.13),15.08,-11,.3,small=-7,name='suspiro de la mama')
# ============ 4. EL PAPA, 4:50 DE LA MADRUGADA ============
g_=esc('4-187769-B-14',.8,4.95,1200);A(rms(filt(g_,1500,7000),.006)*env(len(g_)/SR,[(0,0),(.5,1),(2.6,1),(3.2,0),(5,0)]),15.65,0,.5,big=-6,name='primeros pajaros, muy lejos')
for q,g in((X['zapatos']-.09,-15),(X['zapatos'],-9.5)):A(filt(P_piedra[1],None,1600),q-.03,g+3,.05)
nom(X['zapatos'],'apoya las zapatillas');A(fade(ritmo(HOJ,.75),.02,.1),15.80,-15,.1,small=-11,name='la nota: Whenever you are ready');tela(16.02,.42,-17,.15,700,8,small=-10)
aire(16.55,'in',.5,-17,.15,small=-9);aire(17.05,'out',.75,-13,.15,'respira cansado',small=-9);tela(17.45,.5,-17,.1,900,9,small=-10)
PA=X['palma'];A(sub(.22,150,78,.03,.06,2,.5),PA,-10,-.05,small=-7,big=-14);A(filt(barrido(.2,[(0,700),(.2,300)],.9,[(0,1),(.03,.4),(.2,0)],52),90),PA,-10,-.05,small=-7,name='apoya la palma en la puerta');A(filt(barrido(.45,[(0,1500),(.45,900)],.6,[(0,0),(.15,1),(.45,0)],53),500),PA+.1,-25,-.05,small=-10);aire(PA+.25,'out',.75,-13.5,.1,small=-8)
# ============ 5. ESPALDA CON ESPALDA: SIN MUSICA ============
A(fade(REL[:n_(2.3)],.25,.4),21.38,-26,.4)
tono_cuarto(E['espaldas'],E['dios']+4.2,60,260,.0045)
LLA=banco('llanto')   # voz real remodelada (llanto.py); su segundo 0 es el 19.0 del video y los quejidos calzan con X.llanto
A(fade(filt(LLA[:n_(2.3)],170,7000),.01,.1),19.0,-10.5,.32,small=-7,big=-16,name='la mama llora en voz baja')
A(fade(filt(LLA[n_(2.55):n_(4.35)],170,2400),.01,.2),21.55,-16,.35,small=-5,big=-12,name='el llanto se oye detras de la puerta');A(norm(filt(banco('sorbida'),250,2600)),23.18,-22,.35,small=-6,big=-13)
for i,q in enumerate((20.30,20.41,20.55)):A(tap(60+i),q,-19,.38)
EN,LL=X['envio'],X['llega'];w=norm(filt(ritmo(SOP,1.35),450,9000));p_=np.linspace(.72,.28,len(w));A(w[:,None]*np.stack([np.cos(p_*np.pi/2),np.sin(p_*np.pi/2)],1)*1.3,EN+.02,-17,big=-9,name='mensaje enviado: cruza la pared');AR(brillo(.4,[(0,40),(.4,10)],33)*.6,EN+.05,-28,big=-10)
def zumbe(t,d,g,pan=0):u=tt(d);q_=np.random.default_rng(1);p=TAU*np.cumsum(172*(1+.012*np.interp(u,np.linspace(0,d,24),q_.standard_normal(24))))/SR;v=np.sign(np.sin(p))*.5+np.sin(p)*.5+.6*filt(q_.standard_normal(len(u)),200,1800)*(.5+.5*np.sin(p));A(norm(filt(v,110,1400))*env(d,[(0,0),(.02,1),(d-.04,1),(d,0)]),t,g,pan,small=-13)
zumbe(LL,.16,-19,-.3);nom(LL,'llega a su telefono')
# ============ 6. 11:59 - LEE EL MENSAJE Y SE APAGA ============
zumbe(X['vibra'],.42,-13);nom(X['vibra'],'vibra: mensaje de la mama');aire(22.45,'in',.5,-18,-.05,small=-10);DE=X['muere']
for q in(DE-.16,DE-.115,DE-.07):A(norm(filt(rr.standard_normal(n_(.018)),1200,7000)),q,-20)
t=tt(.75);f=70+900*np.exp(-t/.16);p=TAU*np.cumsum(f)/SR;A(norm((np.sin(p)+.25*np.sin(2*p))*np.exp(-t/.26)),DE,-11,small=-10,big=-14,name='el celular se muere');A(tap(5),DE,-11)
def latido(t,g,k=1.):A(sub(.3,85*k,37*k,.017,.1,1.38,.41),t,g);A(sub(.2,96*k,42*k,.017,.03,1.38,.41),t+.16,g-1.5)
for i,q in enumerate((23.98,24.98,25.98,26.98,27.92)):latido(q,-10-.7*i)
nom(23.98,'solo se oye su corazon')
# ============ 7. GOD... HELP ME. (lenta) ============
SU=X['suelta']
PLA=norm(filt(banco('plastico'),90));MAD=norm(filt(P_madera[1],70,1400))
for q,g,k in((SU,-8,.8),(SU+.143,-15,.92),(SU+.286,-20,1.02),(SU+.37,-25,1.1)):A(filt(ritmo(PLA,k),None,5000),q-.03,g,-.25);A(ritmo(MAD,k*1.2)[:n_(.2)],q-.03,g-2,-.25)
nom(SU,'el telefono cae al piso')
W_={n:norm(fade(esc(c_,0,5,220)[n_(a):n_(b)],.015,.04)) for n,c_,a,b in(('s1','1-30709-B-23',3.36,4.04),('s2','1-30709-B-23',1.41,2.40),('s3','1-30709-B-23',.14,1.03),('e1','5-235593-A-23',3.89,4.36),('e2','3-112557-A-23',2.55,2.94))}
for w,q,d,g,k in(('e1',24.84,.34,-14.2,1.12),('s1',25.2,.95,-12,1.02),('e2',26.12,.17,-14.7,1.19),('e2',26.34,.30,-12.7,1.12),('s2',26.7,1.05,-9.5,1.02),('e2',27.69,.17,-16.2,1.19),('e2',27.91,.30,-14.2,1.12),('s3',28.2,.6,-13,1.02)):   # el aire tiembla: entra en dos tirones y sale con el vapor que se ve
    x=ritmo(W_[w],k)[:n_(d)];A(norm(fade(x,.05 if w[0]=='e' else .02,len(x)/SR*(.35 if w[0]=='e' else .5))),q,g,-.05,big=-24)

nom(25.2,'GOD... respira temblando');nom(26.7,'HELP ME. se quiebra')
gota=fade(pico(norm(esc('4-212604-B-15',0,2.5,300)),.004)[:n_(.35)],.001,.15);LA=X['lagrima']+.95   # la lagrima cae: gota real con un eco que se aleja
for i in range(5):A(gota,LA+.31*i,-9-8*i,(-.1,.25,-.3,.35,-.35)[i],name='la lagrima cae: un eco en el silencio' if i==0 else '');gota=filt(gota,None,2200)
# ============ 8. LA MANO DE LUZ. YOU ARE MY SON. ============
LU,TQ,HI,PQ,AG,CO=E['luz'],X['toque'],X['hijo'],X['porque'],X['agarre'],E['cordones']
bell=ritmo(esc('5-219044-A-46',1.60,4.95,120),.765);AR(fade(norm(bell),.003,1.6),LU+.02,-11,.25,big=-5,name='campana de medianoche a lo lejos: ya es 2027')
oscuro(LU+.45,-10,1.05,-.4,'la sombra no soporta la luz',big=-12);presencia(LU-.5,LU+1.5,[(0,.3),(.6,1),(1.1,.8),(2.0,0)],-17,-.4,1.12,5,'')
br_=esc('1-17808-A-12',0,1.6,500);A(norm(br_)*env(1.6,[(0,0),(.4,1),(1.1,.8),(1.6,0)]),LU+.15,-15,-.35,small=-10,big=-14,name='se deshace en brasas')
AR(brillo(5.6,[(0,3),(1.4,10),(1.75,80),(2.6,40),(3.4,16),(5.6,12)],5),LU+.05,-15,big=-9,name='destellos');gh=sonic('ambi_glass_hum',2**(TUN/12),120);AR(gh[n_(1.2):n_(7.2)]*env(6,[(0,0),(1.6,.8),(3.0,.7),(4.6,0),(6,0)])[:,None],LU,-19,big=-10,name='la luz vibra (cristal)')
campanita(TQ,80,-12,0,2.4,name='LA TOCA: toque de luz');campanita(TQ+.02,85,-19,.2);A(sub(.8,110,64,.06,.22,1.8,.4),TQ,-13);latido(TQ+.02,-15)
cristales(TQ+.05,-16,.05,40,1.5,840,'la palabra DEPRESSION se rompe');A(barrido(1.15,[(0,1500),(.4,3800),(1.15,6500)],.6,[(0,0),(.15,.6),(.5,1),(1.15,0)],61),X['venda']-.08,-14,big=-10,small=-10,name='la venda se desliza y se hace polvo')
aire(X['ojos']+.1,'in',.75,-9.5,.05,'abre los ojos: respira hondo',small=-9,big=-18);aire(X['ojos']+1.0,'out',.95,-13,.05,small=-9)
LS=X['lagrimaSeca'];tela(LS-.1,.4,-20,.1,1300,10,small=-9,name='le seca la lagrima');campanita(LS+.02,83,-20,.1,1.3)
tela(AG-.62,.62,-18,-.25,1100,12,small=-10,name='estira el brazo hacia la luz');A(filt(PAL,None,6000),AG-.012,-6.5,name='le da la mano');A(sub(.3,130,70,.03,.09,2,.5),AG+.03,-24);tela(AG+.05,.5,-17,0,800,11,small=-10)
for i,q in enumerate((PQ+.02,PQ+.6)):latido(q,-13+i)
A(barrido(CO-AG-.12,[(0,300),(.6,3400),(CO-AG-.12,4600)],.9,[(0,0),(.35,.28),(CO-AG-.2,1),(CO-AG-.12,0)],63),AG+.12,-8,big=-16,name='se pone de pie')
# musica de la luz: VI - III - V de la cancion, con instrumentos reales; se corta antes de los cordones
s1=orq([(0,[45,57,61,64],3.2,52),(1.4,[69],1.8,48)],49,3.9);U(s1*env(3.9,[(0,0),(1.7,.7),(2.7,1),(3.3,.6),(3.9,0)])[:,None],LU+.1,-17,big=-10)
s2=orq([(0,[40,52,59,64,68],3.1,74),(1.0,[71],2.1,66)],49,3.8);U(s2*env(3.8,[(0,0),(.55,.8),(1.6,1),(2.9,.85),(3.3,0),(3.8,0)])[:,None],HI-.35,-11.5,big=-10)
s3=orq([(0,[44,56,60,63,68],1.5,88)],49,1.8);U(s3*env(1.8,[(0,.15),(.4,.55),(1.1,1.1),(1.2,0),(1.8,0)])[:,None],PQ-.05,-10,big=-14)
U(orq([(0,[59,64],2.9,62),(1.05,[68],1.8,66)],52,3.6)*env(3.6,[(0,0),(.7,.8),(1.6,1),(2.8,.7),(3.3,0),(3.6,0)])[:,None],HI-.1,-15,big=-8)
U(orq([(0,[52],2.6,48),(0,68,.5,66),(.45,71,.5,68),(.9,[64,76],1.6,76),(2.0,75,.45,58),(2.45,71,.6,54),(2.95,[56,72],.4,64),(3.2,75,.4,70),(3.45,80,.7,80)],0,5.2),HI+.02,-9.5,small=-12,big=-9);U(orq([(.9,88,1,60),(3.45,92,1,60)],10,5),HI+.02,-19,big=-8)
nom(HI,'YOU ARE MY SON: piano, cuerdas y coro')
# ============ 9. CORDONES Y PUERTA: SILENCIO. SU CORAZON MARCA EL PULSO QUE VUELVE ============
CN=X['cordon'];ROC=norm(filt(banco('roce'),300));A(fade(ritmo(ROC,1.5)[n_(.2):n_(.46)],.03,.08),CO+.16,-11,.1,small=-9);A(fade(ritmo(ROC,1.8)[n_(.4):n_(.68)],.05,.02),CN-.27,-7,-.1,small=-9,name='ajusta los cordones');A(filt(PAL,None,1800),CN-.012,-16,small=-9);A(sub(.1,170,90,.02,.03),CN,-14)
for i in(3,2,1):latido(Q(-i),-8+(3-i)*1.2)
nom(Q(-3),'latidos: ya es el mismo pulso de la cancion');CL,AB,CA=X['clic'],X['abre'],E['carrera']
aire(CN+.08,'in',.36,-10,small=-14,nombre='toma aire');MAN=norm(filt(banco('manija'),80));A(ritmo(MAN,.85),CL-.2/.85,-6.5,.05,small=-8,name='gira la perilla: clic');A(sub(.12,210,95,.02,.035),CL,-14,.05)
cr=norm(esc('1-51805-B-33',2.2,3.4,250));A(fade(cr[:n_(.46)],.03,.14),AB-.05,-10,0,small=-8,name='se abre la puerta');A(barrido(CA-AB+.02,[(0,500),(CA-AB,5200)],1.0,[(0,0),(.1,.35),(CA-AB,1),(CA-AB+.02,0)],73),AB,-7,0,big=-14,name='entra la luz de la calle')
# ============ 10. LA CARRERA: VUELVE EL RITMO ============
golpe(Q0,-4.5,130,38,.42,1400,'GOLPE: primer paso, vuelve la cancion',-5);whoosh(Q0-.02,.8,-8,400,2600,700,.35,1,0,70);tela(CA,.25,-14,0,1200,12);A(sonic('drum_splash_hard',.9,400),Q0,-17,big=-14)
FL,PE,CC,RE=E['flexiones'],E['pesas'],E['cocina'],E['regreso']
d=FL-Q0+.1;w=np.stack([brisa(d,21,220,2.2),brisa(d,22,220,2.2)],1);A(rms(w,.05)*env(d,[(0,1.4),(.5,1),(d-.6,1),(d-.15,1.7),(d,0)])[:,None],Q0-.02,0,name='viento de la carrera')
for j in range(1,99):
    q=Q0+j*H
    if q>FL:break
    paso(q,P_piedra,-3.5,.12*(-1)**j+.1,1.12,-7)
nom(Q0,'zancadas: una por medio pulso');
for i in range(0,8):
    if Q(i)>FL-.4:break
    aire(Q(i)+(.10 if i==0 else -.02),('out','in')[i%2],.5,(-9.5,-12.5)[i%2],.12,small=-20)
nom(Q0+.1,'respiracion corriendo')
for j,q in enumerate((38.45,39.35,40.2,41.0,41.6)):whoosh(q,.5,-15,700,1500,500,.5,.7,(-1)**j*.6,71+j,name='poste que pasa' if j==0 else '')
SA=Q0+.42;oscuro(SA+.55,-11,1.0,-.45,'TOMORROW sale a perseguirlo',big=-14)
for n in range(1,8):
    q=Q(n)-.023;f_=np.interp(q,[SA,SA+1,Q0+2.8,FL],[-18,-15,-16,-25]);pisada(q,f_,np.interp(q,[SA,Q0+2,FL],[-.5,-.35,-.7]),1.,False)
nom(Q(1),'pisadas de la sombra: caen en cada golpe');presencia(SA-.05,FL-.1,[(0,0),(.7,1),(2.3,1),(3.2,.35),(FL-SA-.05,0)],-20,-.45,1.12,3)
# ============ 11. LOS DIAS: DAY 30, DAY 90, DAY 200 ============
for i,q in enumerate((FL,PE,CC-.02,RE)):whoosh(q,.42,-10,500,2600,800,.5,.9,(.4,-.4,.4,-.2)[i],80+i,name='barrido de camara')
tono_cuarto(FL,CC,70,400,.006)
for i in range(8,12):   # arriba en el pulso, abajo en el medio pulso
    aire(Q(i)-.2,'out',.36,-12.5,.1)
    if Q(i)+H<PE:aire(Q(i)+H-.10,'in',.3,-18.5,.1)
nom(Q(8)-.2,'flexiones: exhala al subir')
for i,q in enumerate((42.6,43.1,43.7)):A(tap(30+i),q,-23,-.45)
ME1=pico(norm(filt(banco('metal1'),180)),.004)
for i in(12,13,14):
    A(fade(ritmo(ME1,(.8,.84,.78)[i-12])[:n_(.5)],.001,.35),Q(i)-.004,-14,.05,small=-11,name='mancuernas');aire(Q(i)-.2,'out',.34,-14.5)
    if Q(i)+H<CC:A(fade(ritmo(ME1,.72)[:n_(.3)],.001,.2),Q(i)+H,-22,.05,small=-9);aire(Q(i)+H-.08,'in',.3,-20)
x=esc('4-223127-A-14',0,5,1500);dd=RE-FL;A(bucle(rms(x,.02),dd)*env(dd,[(0,0),(.3,1),(dd-.6,1),(dd-.1,0),(dd,0)]),FL+.05,0,-.4,big=-10,name='pajaros de la manana')
for i,(q,f,g,pan) in enumerate(((CC+.06,3100,-17,-.4),(CC+.2,4200,-18,.35),(CC+.33,2750,-15,.4),(X['bocado']-.05,3600,-17,-.35),(47.35,3300,-17,.2),(47.7,2900,-20,.4),(48.2,3900,-19,-.1),(48.62,3050,-19,.35))):A(fade(ritmo(LOZ,f/2700)[:n_(.055)],.0008,.035),q-.004,g+3,pan,small=-7,name='cubiertos: el primer bocado, en silencio' if i==0 else '')
RI=X['risa'];ma=norm(esc('5-244526-A-26',.42,1.98,150));A(fade(ma,.01,.35),RI-.03,-15,.38,small=-7,big=-18,name='la mama se rie');pa=norm(ritmo(esc('3-119459-A-26',2.0,3.95,100),.95));A(fade(pa,.01,.3),RI+.10,-15.5,0,small=-7,big=-18,name='el papa tambien');hi=norm(ritmo(esc('1-36164-B-26',1.2,2.5,150),.84));A(fade(hi,.02,.4),RI+.42,-19,-.4,small=-7,big=-18)
tono_cuarto(CC,RE,120,900,.005)
# ============ 12. DAY 364: TOMORROW VUELVE, GIGANTE ============
AT,SB,MZ,GR=E['atrapa'],E['subida'],X['manotazo'],X['agarra'];AM=X['amanece'];d=AM+.8-RE
tormenta(RE-.03,AM+.6,[(0,0),(.12,1),(AT-RE,1.05),(AT-RE+.1,1.15),(SB-RE,.9),(AM-RE,.9),(AM-RE+.2,.35),(d-.25,0),(d+.2,0)],[(0,0),(.1,1.1),(MZ-RE,1),(AT-RE,1),(AM-RE,1),(AM-RE+.6,0),(d+.2,0)])
trueno(49.27,'1-101296-A-19',-5,.9,-.3);trueno(51.69,'4-161519-A-19',-7,1.05,.2);trueno(55.78,'1-101296-B-19',-8,.97,-.3)
def braam(t,notas,g,dur=1.9,name=''):  # metales graves reales, saturados
    y=orq([(0,notas,dur-.5,122)],57,dur)+.8*orq([(0,notas,dur-.5,122)],58,dur)+.5*orq([(0,[n+12 for n in notas],dur-.5,112)],60,dur);y=np.tanh(2.6*norm(y));t_=tt(dur)[:,None];y=filt(y,45,2600)*np.exp(-t_/1.1);A(norm(fade(y,.02,.4)),t,g,-.1,big=-11,name=name)
braam(Q(20)-.06,[28,35,40],-10.5,2.1,'rugido: aparece el gigante');oscuro(RE+.45,-7,.72,-.2,'',big=-12);presencia(RE,AT,[(0,0),(.4,1),(MZ-RE,1.1),(GR-RE,1.3),(AT-RE-.02,1.3),(AT-RE,0)],-12,-.3,.94,6,'presencia de la sombra, enorme')
for i,q in enumerate(np.arange(AT-14*H,AT-.1,H)-.012):
    f_=np.interp(q,[RE,RE+1.4,MZ,AT],[-19,-15,-9.5,-7.5]);paso(max(RE,q),P_piedra,f_,.15+.08*(-1)**i,1.08,-7,small=-12,big=-20)
    if q>49.9 and i%2==0:aire(q,('out','in')[i//2%2],.48,f_-(3,6)[i//2%2],.15,small=-14)
nom(RE,'sube corriendo');whoosh(MZ-.03,.75,-7,160,900,300,.85,1,-.1,99,name='baja la mano')
golpe(MZ,-6.5,120,34,.42,1800,'MANOTAZO del gigante',-4);braam(MZ-.03,[32,39,44],-8,1.8);r=np.random.default_rng(8);y=np.zeros(n_(1.5))
for i in range(40):s_=ritmo(P_piedra[r.integers(len(P_piedra))],r.uniform(.7,1.7))*r.uniform(.1,.9);k=n_(min(1.0,r.exponential(.24)));m=min(len(s_),len(y)-k);y[k:k+m]+=s_[:m]
A(norm(y),MZ+.03,-10,-.1,small=-10,big=-12,name='saltan pedazos de piedra');A(ritmo(norm(filt(banco('piedra_rota'),45)),.9),MZ-.005,-5,-.1,big=-13)
A(filt(ritmo(PAL,.7),None,2400),GR-.016,-5,-.05,small=-8,name='le agarra el tobillo');cad(GR,-4,-.05,.6,1.,1);cad(GR+.005,-6,-.05,.6,.62,0);A(sub(.35,150,58,.03,.1,2.4,.5),GR,-7);aire(GR+.05,'in',.22,-8,.1,big=-16)
SO=X['sostiene'];A(barrido(.24,[(0,900),(.24,2800)],.7,[(0,0),(.03,1),(.24,0)],100),AT-.01,-9,.1,small=-8,big=-16,name='resbala (la musica se corta)');aire(AT+.03,'in',.18,-7,.1,big=-14);whoosh(SO-.01,.3,-9,300,1500,900,.6,.9,0,101)
A(filt(PAL,None,6000),SO-.012,-1,name='LA MANO LO SOSTIENE');A(sub(.5,170,62,.03,.12,2.4,.5),SO+.04,-19);AR(brillo(.8,[(0,110),(.3,40),(.8,8)],13),SO+.08,-21,big=-9);AR(coro(SB-SO+.06,[56,63,68,72,75],[(0,0),(.08,.6),(.36,1),(.41,.3),(SB-SO+.06,0)],14),SO+.03,-15,big=-10)
# ============ 13. LA SUBIDA, LA SOMBRA SE ROMPE Y AMANECE ============
golpe(SB,-5,130,40,.36,1300,'GOLPE: lo levanta, vuelve la cancion',-6);whoosh(SB+.1,.9,-8,500,2400,900,.3,1,0,103);A(sonic('ambi_choir',.9937,300),SB,-17,big=-9)
pies=[54.866,55.196]+[55.488+k*H for k in range(22)]+[61.946,62.338,62.63];pies=[q for q in pies if q<62.7]
for i,q in enumerate(pies):
    luzv=q>AM+.3;paso(q,P_piedra,-8.5 if not luzv else (-10 if q<61.7 else -11.5),.12*(-1)**i,1.04,-9,small=-14,big=-22)
    if (q<AM-.5 or q>60.6) and i%2==0:aire(q,('out','in')[i//2%2],.48,(-13,-16)[i//2%2],.1,small=-16)
nom(54.87,'pasos en cada escalon')
for q in(54.605,55.03,55.42,55.88,56.23,56.663,57.113,57.42):pisada(q,np.interp(q,[54.6,57.4],[-13,-8.5]),-.4,1.05,False)
presencia(SB,AM,[(0,0),(.5,.7),(AM-SB-.5,1.2),(AM-SB-.1,1.7),(AM-SB,0)],-14,-.4,1.12,7,'la sombra lo alcanza');A(barrido(.85,[(0,280),(.78,2600),(.85,3600)],.9,[(0,0),(.45,.3),(.78,1),(.85,0)],104),AM-.80,-8)
golpe(AM,-7,150,44,.34,2200,'LA SOMBRA SE ROMPE',-5)
for c,a,b,g,k,q in(('2-173559-A-39',.05,1.6,-8,.86,AM),('4-204777-A-39',1.93,3.0,-15,.7,AM+.12)):x=pico(esc(c,a,b,350),.002);A(fade(norm(filt(ritmo(x,k),350,9500)),.001,.4),q,g,-.2,big=-11)
cristales(AM,-10,-.15,46,.9,300,'cristales');cad(AM+.05,-6,.1,1.3,1.,1,name='la cadena cae');cad(AM+.2,-7,.1,1.2,.9,0);cad(AM+.62,-13,.1,.8,1.1,1);AR(brillo(1.9,[(0,100),(.6,60),(1.9,6)],15),AM+.04,-12,big=-9,name='polvo de oro');oscuro(AM+.2,-14,1.4,-.4,rev=False)
AR(orq([(0,[52,59,64],1.8,84),(.05,68,1.7,80),(.10,71,1.7,82),(.15,76,1.6,86),(.20,80,1.5,84)],46,2.6)+.35*orq([(0,[64,71,76],1.8,80)],14,2.6),AM+.02,-10,big=-8,name='arpa y campanas: amanece');whoosh(AM+.75,1.6,-13,300,1300,3200,.45,1,0,105,name='amanece')
d=71.4-AM;A(rms(np.stack([brisa(d,31,185,1.7),brisa(d,32,185,1.7)],1),.022)*env(d,[(0,0),(.9,.8),(5.3,1),(d-1.0,1),(d,0)])[:,None],AM+.3,0,name='brisa en la cima')
d=11.4;x=np.stack([bucle(esc('4-223127-A-14',0,5,1400),d),bucle(esc('4-187769-B-14',.7,5,1400),d)],1);A(rms(x,.016)*env(d,[(0,0),(1,1),(3.6,1),(3.9,1.6),(5.6,1.3),(8,.8),(d,0)])[:,None],AM+.95,0,big=-14,name='pajaros')
# ============ 14. EL ABRAZO, 2027 Y START NOW ============
AZ,AL,FR,RO,AH,GO=X['abrazo'],X['aleja'],X['frase'],X['rompe'],X['ahora'],X['golpe']
A(sub(.2,120,70,.03,.06,1.8,.5),AZ,-11,small=-10);tela(AZ-.05,.55,-9,0,900,13,small=-9,name='abrazo (la musica calla)');aire(AZ+.1,'out',.5,-9,.1,'suelta el aire: al fin',small=-9);A(respira('out',.7,2,1.13),AZ+.24,-15,.3,small=-8)
golpe(AL,-9,110,44,.32,900,'la camara se abre');whoosh(AL+.07,1.2,-9,250,1500,600,.4,1,0,107)
for i,(q,m) in enumerate(zip(X['digitos'],(68,73,76,80))):   # 2-0-2-7 en Do# menor, afinado con la cancion
    campanita(q,m,-11.5,(-.45,-.15,.15,.45)[i],1.9,name='se enciende '+'2027'[i]);AR(brillo(.5,[(0,60),(.5,6)],70+i),q,-18,big=-10);A(sub(.3,140,60,.03,.09,2,.5),q,-12)
for i,(q,p_) in enumerate(zip(X['fuegos'],(-.55,.55,-.6,.6,-.1,.1,-.6,-.55,.55,-.05))):fuego(q,(-11.5,-11.5,-11.5,-11,-11,-10.5,-10.5,-7,-9,-10)[i],p_,i,0,.5 if i<8 else 0)
nom(X['fuegos'][0],'fuegos artificiales: uno por pulso')
cristales(RO,-13,.05,40,.9,560,'TOMORROW se deshace');A(filt(barrido(1.0,[(0,3000),(1.0,900)],.8,[(0,1),(.3,.5),(1.0,0)],108),300),RO,-16,big=-12);AR(brillo(1.1,[(0,90),(1.1,8)],17),RO,-17,big=-10)
A(barrido(GO-AH,[(0,300),(GO-AH-.05,3600),(GO-AH,4200)],1.0,[(0,0),(.4,.25),(GO-AH-.06,1),(GO-AH,0)],109),AH,-9,name='START NOW: sube');x=sonic('drum_cymbal_soft',.8)[::-1];A(x[-n_(1.0):]*env(1.0,[(0,0),(.95,1),(1.0,0)])[:len(x[-n_(1.0):]),None],GO-1.0,-13)
golpe(GO,-6,125,38,.45,1600,'GOLPE FINAL',-4);A(sonic('drum_splash_hard',.8,300),GO,-12,big=-10);AR(coro(1.8,[49,56,61,64,68,73,76],[(0,.9),(.3,1),(1.1,.7),(1.8,0)],21),GO,-13,big=-9);campanita(GO,76,-13,.1,1.8);campanita(GO,80,-15,-.2,1.8)
d=5.6;gr=bucle(esc('2-25292-A-22',2.0,4.95,200,5000),d);A(rms(gr,.05)*env(d,[(0,0),(1.6,.6),(4.2,1),(d-.5,.8),(d,0)]),FR+.1,-8,.1,big=-8,name='gente festejando a lo lejos')
# ============ MEZCLA ============
if __name__=='__main__':
    mus,sr=sf.read(sys.argv[1]);assert sr==SR;out=sys.argv[2];os.makedirs(out,exist_ok=True);N=M.N;mus=mus[:N] if len(mus)>=N else np.pad(mus,((0,N-len(mus)),(0,0)))
    fx=filt(M.out(),38);un=filt(MU.out(),60)
    # nivel de los efectos por tramo: con musica acompanan; sin musica quedan al frente
    AUT=[(0,-3.5),(C1-.02,-3.5),(C1+.1,-1),(12.2,0),(18.4,.5),(18.95,2.5),(21.3,2.5),(21.45,0),(24.3,0),(24.5,1.5),(28.6,1),(30.3,-1),(35.7,-1.5),(35.8,0),(37.2,-.5),(CA,-3),(Q0+.2,-3.5),(FL-.15,-4),(FL,-2),(FL+.2,1),(CC,1.5),(RE-.05,1.5),(RE,-3),(AT-.05,-3),(AT,-1),(SB-.05,-1),(SB,-3.5),(SB+.5,-4.5),(AM-.4,-4.5),(AM,-3),(AM+.8,-3),(AM+1.5,-.5),(62.5,0),(AZ,2),(AL-.05,2),(AL,-3),(64.4,-3),(64.55,-6),(66,-5),(GO-.1,-4),(GO,-2),(T,-2)]
    a_=db(np.interp(np.arange(N)/SR,*zip(*AUT)))[:,None];fx*=a_;fin=np.ones(N);a,b=n_(X['fundido']-.05),n_(T-.03);fin[a:b]=np.cos(np.linspace(0,np.pi/2,b-a));fin[b:]=0;fx*=fin[:,None]
    e=np.sqrt(media((fx**2).mean(1),.03));g=media(1-.25*np.clip((e-.10)/.18,0,1),.06)   # la musica cede un poco cuando suena un efecto importante
    mx=(mus*g[:,None]+un)*fin[:,None]+fx;ga=db(float(os.environ.get('GAN','3')))
    if os.environ.get('PARTES'):
        for n,y in(('musica',mus*g[:,None]*fin[:,None]*ga),('luz',un*ga),('efectos',fx*ga)):sf.write(out+f'/parte_{n}.wav',y,SR,subtype='FLOAT')
    sf.write(out+'/mezcla.wav',limitar(mx*ga),SR,subtype='PCM_24');sf.write(out+'/solo_efectos.wav',limitar(fx*ga),SR,subtype='PCM_24')
    open(out+'/hoja_de_efectos.txt','w').write('\n'.join(f'{t:6.2f}s  {n}' for t,n,_ in sorted(M.log)))
