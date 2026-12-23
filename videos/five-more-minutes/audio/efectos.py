"""Banda de efectos y mezcla de FIVE MORE MINUTES. Lee tiempos.json: cada sonido cae en el mismo instante que la animacion.
uso: python efectos.py carpeta_musica carpeta_salida   -> mezcla.wav, solo_efectos.wav y hoja_de_efectos.txt
carpeta_musica: musica.wav y lento.wav (montar_musica.py)"""
import sys,os
from sonidos import *
from tiempo import E,X,FIN,PULSO as B,P,V,R as G,S0,V0,R0
M=Mezcla(FIN);AR=M.add;rr=np.random.default_rng(11)
def A(x,t,g=0,pan=0,small=None,big=None,name=''):AR(x,t,g,pan,None if small is None else small-6,None if big is None else big-5,name)
su=lambda a,b,x:(lambda k:k*k*(3-2*k))(np.clip((np.asarray(x)-a)/(b-a),0,1))
def cubre(a,b,pts,x,r=.05,g=0,name='',**kw):   # ambiente estereo entre a y b; pts = [(segundo del video, volumen)]
    n=n_(b-a);x=rms(x,r)[:n];x=x if x.ndim>1 else x[:,None]*np.array([.75,.75]);A(x*np.interp(a+np.arange(len(x))/SR,*zip(*pts))[:,None],a,g,name=name,**kw)
dos=lambda d,f:np.stack([f(1)[:n_(d)],f(2)[:n_(d)]],1)
# ============ HERRAMIENTAS ============
G_=lambda n,lo=60:norm(filt(banco(n),lo))
SOP=G_('soplo');PKS=np.argmax(media(SOP**2,.06))/SR;ROC=G_('roce',150);GOLS=G_('golpe_sordo');TRI1=G_('trinquete',300);TRI2=G_('trinquete2',300);BAN=G_('bandera',150);MET=G_('metal1',120);MON=G_('coin3',300);PLA=G_('plastico',200);CHA=G_('charco',90);CONF=G_('confeti',300)
import subprocess
def real(n,lo=60):   # grabacion en estereo del banco (Freesound, CC0)
    r=subprocess.run(['ffmpeg','-v','error','-i',os.path.join(os.path.dirname(os.path.abspath(__file__)),'banco',n+'.ogg'),'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout;y=np.frombuffer(r,np.float32).reshape(-1,2).astype(float);return norm(np.stack([filt(y[:,0],lo),filt(y[:,1],lo)],1))
GOLR,PUBR,OOHR,RUGE,LAM,APL,HIN=(real('r_'+k,90) for k in('gol','publico','oooh','ruge','lamento','aplauso','hinchada'));SILB=G_('r_silbato',900);RPATA=[pico(G_(f'r_pata{i}',50),.004) for i in(1,2,3,4)];RRED=pico(G_('r_red',90),.012);RBOT=pico(G_('r_bote',70),.004);RPAR=pico(G_('r_pared',60),.006);RTOQ=pico(G_('r_toque',70),.004)
def gente(x,t,dur,g,pts,a=0,name='',**kw):   # un pedazo de tribuna real, con su propia curva de volumen; pts en segundos desde t
    y=x[n_(a):n_(a+dur)];u=np.arange(len(y))/SR;A(fade(y*np.interp(u,*zip(*pts))[:,None],.01,.12),t,g,name=name,**({'big':-14}|kw))
def lazo(x,d,xf=1.):   # el rumor del estadio, dado vuelta de lado en cada pasada para que no se note que se repite
    k=n_(xf);w=np.sqrt(np.linspace(0,1,k))[:,None];s=x.copy();s[:k]*=w;s[-k:]*=w[::-1];o=np.zeros((n_(d)+2*len(x),2));i=0;f=0
    while i<n_(d)+k:q=s[:,::-1] if f%2 else s;o[i:i+len(s)]+=q;i+=len(s)-k;f+=1
    return o[k:k+n_(d)]
NIEVE=[pico(G_(f'snowstep{i}',90),.03) for i in(1,2,3,4)];PASTO=golpes(esc('4-218304-A-25',lo=60),.3,.3,.06,.55);MADERA=golpes(esc('4-198962-B-25',lo=60),.35,.3)
CRU=norm(esc('2-91912-A-33',0,5,120,5200));TRUENO=norm(esc('1-101296-A-19',0,5,35));GRI=lambda d:dos(d,lambda s:bucle(esc('4-195707-A-13',(0,1.5)[s-1],5,900),d+.1))
LLU=lambda d:dos(d,lambda s:bucle(esc(('5-193339-A-10','4-181286-A-10')[s-1],0,5,250),d+.1))
def whoosh(t,dur,g,f0,f1,f2,pk=.5,bw=.8,pan=0,seed=0,name='',**kw):   # un soplo real; debajo, un barrido sintetizado que lo alarga. t = donde suena mas fuerte
    k=float(np.clip(.8/dur,.42,1.7));A(norm(filt(ritmo(SOP,k),60,min(9000,f1*3.5))),t-PKS/k,g-1,pan,name=name,**({'big':-10}|kw));A(barrido(dur,[(0,f0),(dur*pk,f1),(dur,f2)],bw,[(0,0),(dur*pk*.6,.28),(dur*pk,1),(dur*(pk+(1-pk)*.4),.35),(dur,0)],seed),t-dur*pk,g-9,pan,**kw)
def golpe(t,g,f0=120,f1=40,dec=.32,ruido=900,name='golpe',boom=-7):
    A(sub(1.3,f0,f1,.06,dec,2.6,.45),t,g,name=name);x=filt(rr.standard_normal(n_(.5)),70,ruido)*np.exp(-tt(.5)/.09);A(norm(x),t,g-5,big=-11)
    if boom is not None:A(sonic('bd_boom',1.05),t-.004,g+boom,big=-17)
def latido(t,g,k=1.,name=''):A(sub(.3,85*k,37*k,.017,.1,1.38,.41),t,g,name=name);A(sub(.2,96*k,42*k,.017,.03,1.38,.41),t+.16,g-1.5)
def tela(t,dur,g,pan=0,f=1000,seed=0,name='',**kw):A(filt(barrido(dur,[(0,f*.7),(dur*.45,f*1.6),(dur,f*.6)],.85,[(0,0),(dur*.3,1),(dur*.55,.45),(dur*.7,.7),(dur,0)],900+seed),120),t,g,pan,name=name,**kw)
def aire(t,kind,dur,g,pan=0,name='',hp=420,sem=0,**kw):A(filt(respira(kind,dur,sem),hp),t,g,pan,name=name,**kw)
CAMP={}
def campanita(t,m,g,pan=0,d=1.6,name='',**kw):
    if (m,d) not in CAMP:
        f=nota(m);a=norm(orq([(0,[m],d*.85,112)],9,d).mean(1))+.6*norm(orq([(0,[m-12],d*.85,112)],14,d).mean(1));b=modal([f,2*f,3*f,4.02*f,5.4*f],[d*.6,d*.42,d*.26,d*.18,d*.1],[1,.55,.3,.2,.1],d,.12,m,.0012);n=min(len(a),len(b));CAMP[(m,d)]=norm(fade(a[:n]+.3*norm(b[:n]),.001,.25))
    AR(CAMP[(m,d)],t,g,pan,name=name,**({'big':-9}|kw))
_c=[0]
def paso(t,g,pan=0,k=1.,agua=0,nieve=0,name=''):   # tenis en el pasto; mojado o con nieve
    _c[0]+=1;i=_c[0];g+=rr.uniform(-1.3,.6)
    if nieve:A(ritmo(NIEVE[i%4],k),t-.03,g,pan,small=-16,name=name);return
    A(filt(fade(ritmo(PASTO[(i*5+3)%len(PASTO)],k*(1.05+.05*(i%3))),.004,.12),None,3400),t-.06/k,g,pan,small=-17,name=name);A(sub(.09,130*k,70*k,.012,.028,1.4,.3),t,g-7,pan)
    if agua:A(filt(ritmo(CHA,1.5+.12*(i%3))[:n_(.22)],300),t-.02,g-5+agua,pan,small=-16)
def corre(a,b,u,g,pan=0,k=1.,agua=0,name=''):   # escucha la animacion: dos pasos por cada vuelta de u
    q=np.arange(a,b,.001);v=np.array([2*u(z) for z in q])
    for i in np.flatnonzero(np.diff(np.floor(v))!=0):
        z=float(q[i]);gg=g(z) if callable(g) else g;p=pan(z) if callable(pan) else pan
        if gg>-36:paso(z,gg,p,k,agua,name=name);name=''
# --- el balon ---
def _pata(f,d,cuero,seed):   # empeine contra cuero inflado: golpe seco, cuerpo hueco que resuena y un soplo de aire
    r=np.random.default_rng(seed);u=tt(.34);y=1.0*sub(.34,f*1.9,f,.012,d,1.9,.30)+.55*np.sin(TAU*np.cumsum(f*2.7*(1+.35*np.exp(-u/.010)))/SR)*np.exp(-u/(d*.55))+.22*np.sin(TAU*f*5.1*u)*np.exp(-u/.018);n=filt(r.standard_normal(len(u)),700,cuero)*np.exp(-u/.0075);m=filt(r.standard_normal(len(u)),250,1600)*np.exp(-u/.030);return norm(fade(y+.50*norm(n)+.30*norm(m),.0005,.08))
def junta(a,b,g):n=max(len(a),len(b));y=np.zeros(n);y[:len(a)]+=a;y[:len(b)]+=g*b;return norm(fade(y,.0005,.05))
PATA=[junta(ritmo(RPATA[(0,1,0,2,1)[i]],(1,.92,.90,.95,1.02)[i]),_pata(74+5*i,.060+.004*i,2600,40+i),.38) for i in range(5)];TOQ=[junta(ritmo((RTOQ,RPATA[3],RBOT[:n_(.16)])[i%3],1+.05*i)[:n_(.16)],_pata(118+9*i,.030,2400,60+i)[:n_(.16)],.45) for i in range(5)]   # la grabacion pone el cuero; la sintesis, el cuerpo grave
def patada(t,g,pan=0,k=1.,agua=0,lejos=0,name=''):
    _c[0]+=1;x=ritmo(PATA[_c[0]%5],k);x=filt(x,None,max(900,6000-5000*lejos)) if lejos else x;A(x,t-.002,g,pan,small=-15,big=-17+9*lejos,name=name);A(filt(GOLS,120,2200)[:n_(.12)],t-.012,g-6,pan,small=-15)
    if agua:A(filt(ritmo(CHA,1.7)[:n_(.3)],350),t-.02,g-8+agua,pan,small=-15)
def toque(t,g,pan=0,k=1.,name=''):_c[0]+=1;A(ritmo(TOQ[_c[0]%5],k),t-.002,g,pan,small=-16,name=name)
def red(t,g,pan=0,s=0,dur=.55,name=''):   # la red real (hilos que frenan el balon) y debajo la malla que se queda ondeando
    _k=(1,.92,1.07,.97)[s%4];A(ritmo(RRED,_k),t-.012,g+1,pan,small=-14,big=-15,name=name);n=barrido(dur,[(0,1500),(.05,4300),(.2,2900),(dur,1700)],.95,[(0,0),(.03,.8),(.10,.62),(.18,.36),(.34,.14),(dur,0)],700+s);A(norm(n),t-.012,g-10,pan,small=-13,big=-14);A(sub(.16,120,62,.02,.04,1.6,.3),t,g-7,pan);A(filt(ritmo(ROC,1.25)[:n_(.3)],700),t+.03,g-10,pan)
    r=np.random.default_rng(700+s);u=tt(dur);n=barrido(dur,[(0,1500),(.05,4300),(.2,2900),(dur,1700)],.95,[(0,0),(.018,1),(.07,.62),(.16,.36),(.30,.14),(dur,0)],700+s);fl=media((r.random(len(u))<.010+.04*np.exp(-u/.05)).astype(float),.0016)*60;A(norm(n*(.45+np.clip(fl,0,1.6))),t-.012,g,pan,small=-13,big=-14,name=name);A(sub(.16,120,62,.02,.04,1.6,.3),t,g-6,pan);A(filt(ritmo(ROC,1.25)[:n_(.3)],700),t+.01,g-7,pan)
def silbato(t,dur,g,pan=0,seed=0,name='',**kw):   # silbato de arbitro de verdad; el cuerpo se alarga o se acorta sin tocar el ataque ni la cola
    x=SILB;a0,c0=n_(.10),n_(.40);cue=x[a0:c0];k=n_(.03);w=np.sqrt(np.linspace(0,1,k));L=max(n_(.02),n_(dur)-a0);o=np.zeros(L+2*len(cue)+k);i=0
    while i<L:q=cue.copy();q[:k]*=w;q[-k:]*=w[::-1];o[i:i+len(q)]+=q;i+=len(q)-k
    y=np.zeros(a0+L+len(x)-c0);y[:a0]=x[:a0];y[a0-k:a0]*=w[::-1];y[a0-k:a0-k+L+k]+=o[:L+k]*np.r_[np.ones(L),w[::-1]];y[a0+L-k:a0+L-k+len(x)-c0]+=x[c0:]*np.r_[w,np.ones(len(x)-c0-k)];A(ritmo(y,1+.012*seed),t-.03,g,pan,name=name,**({'small':-20,'big':-10}|kw))
# --- los reflectores ---
def contacto(t,g,k=1.,pan=0,big=-9,name=''):   # el contactor: metal pesado que cierra
    A(filt(ritmo(TRI2,.45*k)[:n_(.3)],70,2800),t-.012,g,pan,small=-12,big=big,name=name);A(filt(ritmo(MET,.42*k)[:n_(.5)],80,2600),t-.004,g-3,pan,big=big+1);A(sub(.4,95*k,46*k,.02,.10,2.2,.4),t,g-1,pan)
def reflector(t,on,g,pan=0,k=1.,big=-8,name=''):
    contacto(t,g,k,pan,big,name);d=.9 if on else .7;u=tt(d);f=100*k*(np.interp(u,[0,.25,d],[.55,1,1]) if on else np.interp(u,[0,d],[1,.38]));p=TAU*np.cumsum(f)/SR;y=filt(np.sign(np.sin(p))*.5+np.sin(p)+.4*np.sin(2*p),90,2600);A(fade(norm(y*(np.interp(u,[0,.05,.25,d],[0,1,.35,0]) if on else np.exp(-u/.20))),.003,.15),t+.01,g-11,pan,big=big)
    if on:A(barrido(.5,[(0,1200),(.12,6500),(.5,4000)],.8,[(0,0),(.06,1),(.5,0)],int(t*100)%997),t,g-13,pan,big=big)
    else:
        for i in range(4):A(modal([3100+700*i,5200+300*i],[.02,.012],[1,.5],.08,.4,i),t+.22+.13*i+.03*(i%2),g-19-2*i,pan+.1*i,big=big)
def zumba(a,b,pts,g,name=''):   # el zumbido de los reflectores prendidos
    u=tt(b-a);y=filt(np.sin(TAU*100*u)+.6*np.sin(TAU*200*u+.4)+.35*np.sin(TAU*300*u)+.25*np.sin(TAU*400*u+1),80,3000)*(1+.06*np.sin(TAU*.7*u));cubre(a,b,pts,y,.02,g,name)
# --- la gente ---
PAL=lambda d:dos(d,lambda s:bucle(esc(('2-25292-A-22','2-25293-A-22')[s-1],0,5,200),d+.1))
def camara(t,g,pan=0,name=''):   # obturador y carga del flash
    for q,k,d in((0,1.25,0),(.055,.95,-3)):A(ritmo(TRI1,k)[:n_(.07)],t+q-.006,g+d,pan,small=-15,name=name if q==0 else '');A(ritmo(PLA,1.5*k)[:n_(.05)],t+q-.004,g+d-5,pan)
    A(filt(rr.standard_normal(n_(.06)),2500,9000)*np.exp(-tt(.06)/.012),t,g-12,pan);u=tt(.3);A(np.sin(TAU*np.cumsum(np.interp(u,[0,.3],[5200,8200]))/SR)*np.interp(u,[0,.05,.3],[0,1,0]),t+.10,g-30,pan)
def bip(t,m,g,d=.075,pan=0,name=''):u=tt(d);f=nota(m);y=np.sin(TAU*f*u)+.33*np.sin(TAU*3*f*u)+.16*np.sin(TAU*5*f*u);A(filt(y*np.interp(u,[0,.002,d-.006,d],[0,1,.92,0]),500,9000),t,g,pan,small=-13,big=-10,name=name)
def llaves(t,g,pan=0,n=5,s=0,name=''):   # el llavero del velador
    r=np.random.default_rng(s)
    for i in range(n):A(ritmo(MON,1.3+r.uniform(0,.8))[:n_(.18)],t+.055*i+r.uniform(0,.03),g+r.uniform(-5,0),pan,small=-16,name=name if i==0 else '')
def cruje(t,dur,g,pan=0,k=.8,s=0,name=''):a=(3.40,2.90,3.52,2.42)[s%4];x=ritmo(CRU[n_(a):n_(a+dur*k+.05)],k);A(fade(norm(filt(x,140,4200)),dur*.12,dur*.45),t,g+3,pan,small=-14,name=name)
def cuerpo(t,g,k=1.,pan=0,name=''):A(ritmo(GOLS,.85*k),t-.01,g,pan,small=-14,name=name);A(sub(.4,105*k,42*k,.03,.10,2.,.4),t,g-1,pan);A(filt(ritmo(PASTO[2%len(PASTO)],.7),None,3000),t-.05,g-5,pan)
def viento(a,b,pts,g,f0=260,raf=1.6,alto=.8,s=0,r=.05,name=''):d=b-a+.05;cubre(a,b,pts,np.stack([brisa(d,60+s,f0,raf,alto),brisa(d,61+s,f0,raf,alto)],1),r,g,name)
def sube(a,b,g,f0,f1,s=0,name=''):d=b-a;A(barrido(d,[(0,f0),(d,f1)],1.,[(0,0),(d*.6,.4),(d*.97,1),(d,0)],s),a,g,name=name)
# ============ 0. SE ACABO LA PRACTICA ============
SA,MO,TA,EX,EG,VE,CI,CA,DU=(E[k] for k in('salida','motiv','talent','excusas','ego','velador','cinco','calle','duda'))
cubre(0,EX+.4,[(0,.9),(SA-.1,.9),(SA+.1,.35),(EX,.35),(EX+.4,0)],GRI(EX+.4),.045,-6,'noche: grillos');zumba(0,S0+3.2,[(0,1),(SA-.05,1),(SA,.55),(S0,.5),(S0+3.2,.5)],-7,'zumban los reflectores');viento(0,EX+.4,[(0,.6),(SA,.4),(EX+.4,.5)],-9,240,1.3,.7,0)
silbato(X['silbato'],.62,-13,0,1,'silbatazo: se acabo la practica')
for i,(q,m) in enumerate(zip(X['nombres'],(74,77,81,84,89))):whoosh(q-.02,.26,-15,500,2400,900,.6,.9,(-.4,-.2,0,.2,.4)[i],10+i,big=-14);campanita(q,m,-17+.6*i,(-.4,-.2,0,.2,.4)[i],.9,'se lee un nombre (x5)' if i==0 else '');A(sub(.2,150,70,.02,.05,1.7,.4),q,-15)
whoosh(2.45,1.0,-11,900,1700,320,.35,1.1,0,16,'la camara se abre: son cinco')
for i in range(5):paso(2.5+.07*i,-16,(-.5,-.25,0,.25,.5)[i])
# ============ 1. LOS CINCO TIRAN ============
golpe(SA,-7,128,44,.32,900,'golpe',-7)
ORD=[('M',.5),('T',.25),('X',-.25),('D',0),('E',-.5)];Z=dict(ORD)
for i,((k,p),q) in enumerate(zip(ORD,X['tiros'])):
    for j in range(3):paso(q-.58+.19*j,-13+1.5*j,p)
    patada(q,-3.5-.3*i,p,1+.05*(i%3),name='patada (x5)' if i==0 else '');whoosh(q+.13,.30,-13,600,2600,1300,.6,.8,p*.7,20+i)
    if k!='X':red(q+.30,-5-.5*(i>0),p*.6,i,name='la red (x4)' if i==0 else '')
    else:A(filt(ritmo(MET,.9),250,5000),q+.86,-15,-.5,big=-9,name='la de EXCUSES pega en la malla de atras');A(ritmo(BAN,1.3)[:n_(.4)],q+.87,-17,-.5,big=-10)
# ============ 2. MOTIVATION ============
nM=lambda t:(t-P(4))/B;vM=lambda t:float(np.interp(nM(t),[0,1.35,1.9],[-9.2,-1.1,0]));corre(MO,P(5.6),lambda t:(vM(t)+20)/2.5,-6.5,-.05,1.,name='MOTIVATION corre con todo');dD=lambda t:(np.interp(nM(t),[0,6],[-3.5,16])+20)/1.9
corre(MO+.4,TA-.1,dD,lambda t:-15-6*abs(t-P(6.4))/1.6,lambda t:float(np.interp(t,[MO,P(8.6)],[.5,-.7])),1.1,name='DISCIPLINE pasa trotando, siempre igual')
for i in range(4):toque(MO+.10+.22*i,-13,.05)
whoosh(MO+.12,.5,-11,350,1900,600,.35,.9,.1,31)
aire(P(5.55),'out',.40,-8,-.05,'se queda sin aire',sem=0);aire(P(6.05),'in',.30,-11,-.05,sem=1);cuerpo(P(6.75),-9,1.15,-.05,'se sienta');tela(P(6.3),.35,-15,-.05,800,32)
aire(P(7.4),'out',.45,-11,-.05,sem=1);aire(P(8.3),'in',.35,-14,-.05,sem=0);aire(P(8.9),'out',.75,-9.5,-.05,'suspira',sem=0,small=-13);tela(P(9.2),.35,-16,-.05,700,33)
reflector(X['apagaM'],0,-5,-.4,1.,name='se apaga su reflector')
# ============ 3. TALENT ============
def fondo(b0,ns,agua=0,name=''):   # DISCIPLINE, al fondo, no deja de tirar
    for i,n in enumerate(ns):
        q=b0+n*B
        for j in(2,1):paso(q-.17*j,-19,-.45,1.1)
        patada(q,-10.5,-.45,1.06,agua,.28,name if i==0 else '');red(q+.30,-14,-.35,40+i+int(b0))
for i in range(7):toque(P(10+.5*i),-7+(1.5 if i in(3,4) else 0),.05+.1*(-1)**i,1+.06*(i%2),'domina el balon' if i==0 else '')
fondo(P(10),(.75,2.75,4.75),name='DISCIPLINE sigue tirando');A(TOQ[1],P(13.42),-10,.05,small=-15,name='la duerme en la nuca');tela(P(13.05),.3,-17,.05,900,41);whoosh(P(13.95),.4,-15,400,1500,700,.6,.8,.05,42)
patada(X['tiroT'],-5,.05,1.18,name='taquito sin mirar');whoosh(X['tiroT']+.2,.42,-13,500,2100,1100,.6,.8,-.05,43);red(X['tiroT']+.42,-7,-.1,44,name='gol de taco');A(fade(norm(ritmo(esc('1-73123-A-26',0,1.,150),1.08)),.05,.3),P(14.95),-13,.05,small=-13,name='se rie, sobrado')
reflector(X['apagaT'],0,-4,-.2,1.05,name='se apaga su reflector')
# ============ 4. EXCUSES ============
A(fade(TRUENO[:n_(3.4)],.002,1.6),X['rayo']-.02,-4,big=-10,name='trueno');A(filt(rr.standard_normal(n_(.35)),1500,8000)*np.exp(-tt(.35)/.06),X['rayo'],-13,.2,big=-9)
cubre(EX,V0+.05,[(EX,0),(EX+.35,.75),(P(17),1),(EG,.8),(S0-.05,.8),(S0+.3,1.35),(VE,1.35),(VE+1.7,1.2),(CI,.9),(CA-.05,.6),(CA,0),(DU,0),(DU+.02,.9),(V0-.3,.9),(V0-.02,.2),(V0+.05,0)],LLU(V0-EX+.05),.05,1,'lluvia')
q=X['paraguas'];A(TRI1[:n_(.12)],q-.03,-9,.1,small=-14);A(ritmo(BAN,.72),q-.04,-6,.1,small=-13,name='abre el paraguas');A(sub(.16,170,75,.02,.045,1.7,.4),q+.06,-9,.1);A(ritmo(CONF,1.4)[:n_(.8)] if len(CONF)>n_(.9) else CONF,q+.3,-22,.1)
r_=np.random.default_rng(5);u=0.;                                            # gotas que tamborilean en la tela
while u<P(21.3)-q-.2:u+=r_.exponential(.035);A(sub(.05,520*r_.uniform(.7,1.3),260,.006,.010,1.3,.4),q+.2+u,-25+r_.uniform(-5,3),.1+r_.uniform(-.3,.3),name='gotas en el paraguas' if u<.06 else '')
fondo(P(16),(.35,2.35,4.35),3);aire(P(17.9),'out',.5,-13,.1,'se queja',sem=1)
for i,n in enumerate((20.2,20.75,21.3)):paso(P(n),-10,.1+.18*i,.95,3,name='se va caminando' if i==0 else '')
reflector(X['apagaX'],0,-4,.2,.97,name='se apaga su reflector')
# ============ 5. EGO ============
for i,q in enumerate(X['flash']):camara(q,-6.5-.5*(i%2),(.35,-.35)[i%2],'fotos (x6)' if i==0 else '');(tela(q+.07,.22,-15,0,1100,50+i) if i<5 else None)
whoosh(P(22.35),.35,-14,400,1600,700,.5,.8,0,56,'posa');fondo(P(21.5),(1.65,3.65,5.65),3)
for i in range(4):paso(P(25.6+.46*i),-10-2.5*i,-.02*i,.92,3,name='se va porque ya nadie lo graba' if i==0 else '')
reflector(X['apagaE'],0,-3.5,.4,.93,name='se apaga su reflector');A(fade(sonic('ambi_dark_woosh',1.5)[:n_(1.3)],.02,.7),X['apagaE']+.05,-17)
# ============ 6. SE QUEDO SOLO ============
aire(S0+.1,'out',.6,-13,.1,sem=0);patada(S0+.42,-9,.1,1.25,2,name='levanta el balon');tela(S0+.95,.4,-14,.05,800,61)
q=X['brinca'];paso(q-.18,-9,.05,.9,4);paso(q,-6,.05,.85,4,name='salta');whoosh(X['falla']+.02,.55,-6,300,2200,500,.5,.95,0,62,'patea... y no le pega')
q=X['cae'];cuerpo(q,-3,.9,0,'cae de espaldas');A(CHA,q-.03,-5,0,small=-13,name='charco');A(ritmo(CHA,1.4),q+.05,-11,.2);golpe(q,-9,105,38,.34,600,'',-8);aire(q+.06,'out',.35,-10,0,'se le va el aire',sem=1)
for i,(d,g) in enumerate(((.29,-12),(.74,-16),(1.19,-20))):toque(X['falla']+d,g,-.2-.1*i,.85,'el balon se va botando' if i==0 else '')
aire(q+.75,'in',.5,-13,0,sem=2);aire(q+1.0+.25,'out',.7,-13,0,sem=0)
# ============ 7. GO HOME, KID. ============
llaves(VE+.05,-15,.3,4,1,'llaves del velador');paso(VE+.02,-14,.3,.9,3);cruje(VE+1.40,.30,-12,.3,.7,1,'la palanca');tela(VE+1.35,.3,-16,.3,700,71);reflector(VE+1.75,0,-1.5,.3,.82,-6,'baja la palanca: se apaga todo');aire(VE+1.95,'out',.6,-15,-.2,sem=1)
# ============ 8. FIVE MORE MINUTES. ============
tela(CI+.02,.5,-12,-.1,700,81,'se levanta');A(filt(ritmo(CHA,1.3)[:n_(.3)],250),CI+.05,-15,-.1);aire(CI+.10,'in',.45,-12,-.05,'toma aire',sem=1)
tela(X['mano']-.42,.35,-12,.1,1100,82,'levanta la mano: cinco dedos')
for i in range(5):A(modal([nota(86+(0,3,7,10,12)[i]),nota(86+(0,3,7,10,12)[i])*2.01],[.05,.03],[1,.3],.18,.2,i),X['mano']-.10+.055*i,-20,.05*i,small=-13,big=-10)
campanita(X['mano']+.16,81,-15,.1,2.0);sube(CA-.85,CA,-13,350,3800,83,'la camara entra en la mano');whoosh(CA-.06,.7,-12,500,2400,700,.7,1.,0,84)
# ============ 9. LA CALLE ============
cubre(CA,DU,[(CA,0),(CA+.12,.9),(X['foco'],.75),(DU-.1,.8),(DU,0)],GRI(DU-CA),.05,1,'grillos del atardecer');PAJ=lambda d:dos(d,lambda s:bucle(esc(('4-187769-B-14','4-223127-A-14')[s-1],(.7,0)[s-1],5,1400),d+.1));cubre(CA,DU,[(CA,0),(CA+.2,.7),(CA+2,.4),(DU,0)],PAJ(DU-CA),.03,1,'pajaros')
campanita(CA+.02,86,-15,0,1.8,'el recuerdo');aire(CA+.20,'in',.3,-16,.0,hp=700,sem=1)
q=X['foco'];A(TRI1[:n_(.12)],q-.01,-6,.4,small=-13,name='la mama prende el foco');A(ritmo(TRI2,1.4)[:n_(.08)],q+.02,-12,.4);u=tt(.5);A(np.sin(TAU*118*u)*(1+.5*np.sin(TAU*236*u))*np.exp(-u/.12),q,-19,.3);campanita(q+.04,89,-11,.3,2.);campanita(q+.09,93,-14,.2,1.8);AR(brillo(1.3,[(0,60),(1.3,4)],12),q+.03,-19,big=-9)
NI=[pico(norm(filt(esc('1-36164-B-26',0,5),200)),.02)]
paso(E['calle']+1.80,-13,-.05,1.3);paso(E['calle']+1.97,-12,-.05,1.3,name='brinca de gusto')
q=X['brincaN']+.40;toque(q-.72,-12,-.1,1.25,'levanta el balon');paso(q-.40,-10,-.1,1.25,name='salta');whoosh(q,.42,-9,400,2300,800,.5,.9,-.1,91);patada(q+.02,-6,-.1,1.35,name='le pega')
A(RPAR,q+.285,-4,-.25,small=-11,big=-13,name='pega en la pared');A(ritmo(GOLS,1.15),q+.29,-11,-.25);toque(q+.29,-8,-.25,.9);cuerpo(X['caeN'],-6,1.35,-.2,'cae');A(PASTO[1%len(PASTO)],X['caeN']-.04,-11,-.2)
for i,(d,g) in enumerate(((.79,-12),(1.27,-16),(1.75,-20))):toque(q+d,g,-.3,1.1)
# ============ 10. LA DUDA ============
aire(DU+.35,'out',.9,-10,.1,'el velador suspira',sem=0,small=-13);cruje(DU+1.2,.35,-15,.25,.8,2);tela(DU+1.55,.35,-14,.2,700,101,'su mano en la palanca');latido(DU+.62,-13);latido(DU+1.24,-11.5);cruje(V0-.32,.3,-10,.25,.65,1,'sube la palanca');sube(V0-.55,V0-.02,-13,400,4200,102)
# ============ 11. SE PRENDEN TODAS ============
q=V0;golpe(q,-2.5,130,40,.42,1200,'vuelve la luz',-4)
for i in range(5):reflector(q+.012*i,1,-8.5-.5*i,(-.5,-.25,0,.25,.5)[i],.9+.06*i,name='se prenden los cinco reflectores' if i==0 else '')
xm=lambda t:6.0-3.4*np.clip((t-q-.25)/.95,0,1);corre(q+.2,V(2),lambda t:(t-q+1)*2.3,-7,0,1.05,name='corre por el balon');tela(q+.03,.35,-11,0,800,111);toque(q+.62,-11,0)
cubre(V(2),V(4),[(V(2),0),(V(2)+.03,1.3),(V(4)-.03,1.3),(V(4),0)],LLU(V(4)-V(2)),.06,2,'noche 47: aguacero');viento(V(4),V(6),[(V(4),0),(V(4)+.03,1.4),(V(6)-.03,1.4),(V(6),0)],3,330,3,1.,11,.05,'noche 121: nieve')
for n in(2,4,6,8):whoosh(V(n),.34,-10,500,2700,900,.6,.9,(-.2,.2)[n//2%2],110+n,big=-13)
for q,nv in((X['caida1'],0),(X['caida2'],1)):
    s=q-.46;paso(s-.40,-7,.05,.9,0 if nv else 4,nv,'salta' if not nv else '');whoosh(s+.02,.45,-6.5,350,2300,600,.5,.95,0,int(q*10));patada(s+.05,-11,0,1.3);cuerpo(q,-3.5,.95,0,'cae otra vez' if not nv else 'y otra vez')
    A(NIEVE[1] if nv else CHA,q-.03,-4,0,small=-14);A(ritmo(NIEVE[3],.7) if nv else ritmo(CHA,1.4),q+.03,-8,.1);aire(q+.05,'out',.3,-12,0,sem=int(nv))
q=X['pega'];paso(q-.40,-7,.05,.9);whoosh(q-.02,.4,-7,350,2300,700,.55,.95,0,117);patada(q,-1.5,.1,.95,name='¡noche 214: le pega!');golpe(q,-8,140,48,.26,1200,'',-10);campanita(q+.02,86,-14,.1,1.2);red(q+.27,-5,-.3,118,name='adentro');A(esc('2-25292-A-22',0,.62,250),q+.10,-13,-.4,small=-10,name='el velador aplaude');cuerpo(q+.46,-9,1.,.05);AR(brillo(.9,[(0,90),(.9,10)],15),q,-19,big=-10)
# ============ 12. LA FINAL ============
ES=E['estadio'];BA,TB,JU,AI,GO,RD,PS,FE,TU,VA,TO,NE=(E[k] for k in('banca','tablero','jugada','aire','gol','red','pasto','festejo','tunel','vacio','todos','negro'))
golpe(ES,-6,122,42,.34,900,'el estadio',-7)
amb=[(ES,0),(ES+.05,1.5),(V(9.5),1.1),(V(10),.75),(X['vuela']-.02,.85),(X['vuela'],.5),(V(16),.6),(V(16.1),.42),(V(20),.42),(X['mas5']-.05,.42),(X['mas5']+.25,1.0),(V(24.4),.7),(V(26),.9),(V(29),1.25),(AI-.04,1.7),(AI,.5),(AI+.9,.14),(AI+3.0,.10),(R0-.03,.25),(R0,.6),(X['entra']-.05,.8),(X['entra']+.12,1.3),(G(3.8),1.2),(G(4),.7),(G(6.4),.7),(G(6.5),1.3),(G(8.9),1.2),(G(9),.75),(G(11.9),.40),(G(12.6),0)]
cubre(ES,G(12.6),amb,lazo(PUBR,G(12.6)-ES),.060,0,'publico');gente(RUGE,ES-.02,2.6,-7,((0,0),(.05,1),(1.2,.8),(2.6,0)),.62,'ruge la tribuna')
corre(ES+.6,V(10),lambda t:t*2.4,-13,.1,1.);corre(ES+.65,V(10),lambda t:t*2.4+.3,-15,-.2,1.05);whoosh(ES+.35,1.1,-12,300,1500,500,.4,1.,0,122)
aire(V(10.1),'out',.32,-9,-.1,'MOTIVATION no puede respirar',sem=0);aire(V(10.65),'in',.28,-12,-.1,sem=1);aire(V(11.1),'out',.32,-10,-.1,sem=1);corre(V(10),V(11.5),lambda t:np.interp(t,[V(10),V(11.5)],[23,30.5])/2.5,lambda t:-11-5*abs(t-V(10.7)),lambda t:float(np.interp(t,[V(10),V(11.5)],[-.5,.6])),1.05,name='lo pasan')
for k in(1,2):toque(V(11.4+k/2.2),-7,0,1.05*k**.1,'TALENT se luce' if k==1 else '')
q=V(12.25);corre(V(11.5),V(13),lambda t:t*2.6,lambda t:-11-6*abs(t-q),lambda t:float(np.interp(t,[V(11.5),V(13)],[-.6,.6])),1.05);patada(q,-5,.05,1.2,name='le roban el balon');whoosh(q+.05,.35,-10,400,2000,700,.4,.9,.2,123);gente(LAM,q+.06,1.2,-15,((0,1),(.7,.7),(1.2,0)))
corre(V(13),V(14.5),lambda t:t*2.6,-15,.3,1.);tela(V(13.1),.4,-13,-.1,1000,124,'EXCUSES reclama');tela(V(13.8),.4,-14,-.1,1100,125);gente(RUGE,V(13.1),1.1,-13,((0,0),(.1,1),(.8,.8),(1.1,0)),1.2,'la tribuna reclama');silbato(V(13.55),.16,-17,.2,3,'el arbitro dice que no')
q=X['vuela'];corre(V(14.5),q-.05,lambda t:t*2.4,-10,.05,1.);patada(q,-1,.05,.92,name='EGO no la pasa: la manda a la tribuna');whoosh(q+.32,.75,-8,400,1900,900,.45,.9,.05,126,'el balon se va');gente(OOHR,q-.38,3.0,-3.5,((0,.1),(.45,.8),(.9,1),(1.9,.7),(3.0,0)),.35,'¡oooh!: la tribuna se lamenta');gente(LAM,q+.34,1.4,-9,((0,1),(.8,.8),(1.4,0)))
# ============ 13. LA BANCA ============
golpe(BA,-10,112,42,.26,700,'',-10);u=BA+.15
while u<V(17.1):A(MADERA[int(u*10)%len(MADERA)],u-.03,-21,.3,small=-15,name='la rodilla que no se queda quieta' if u<BA+.2 else '');u+=TAU/22
paso(BA+.25,-13,-.3,.9);paso(BA+.55,-14,-.3,.9);tela(X['listo']-.2,.4,-14,-.3,800,131,'el entrenador se voltea')
q=X['parate'];cruje(q-.02,.35,-12,.3,.9,0,'la banca cruje');tela(q-.02,.42,-9,.3,900,132,'DISCIPLINE se para');paso(q+.22,-8,.3,.9);paso(q+.30,-9,.35,.9);latido(q+.02,-9);latido(V(19),-9.5)
# ============ 14. +5 ============
whoosh(X['alza'],.42,-10,350,1700,700,.55,.9,.05,141,'el arbitro levanta el tablero');tela(X['alza']-.2,.35,-13,.1,900,141);q=X['mas5'];bip(q,86,-7,.10,.05,'+5');bip(q+.13,93,-7,.14,.05);u=tt(.6);A(filt(np.sign(np.sin(TAU*100*u))*np.exp(-u/.22),200,2500),q,-24,.05);golpe(q,-9,118,42,.26,800,'',-9);gente(HIN,q+.06,2.2,-9,((0,0),(.12,1),(1.1,.7),(2.2,0)),.0,'la tribuna reacciona')
q=X['guarda'];tela(q-.18,.42,-8.5,-.1,1000,142,'se ajusta el gorro');aire(q+.18,'in',.4,-11,-.1,sem=1);corre(q+.42,JU,lambda t:t*2.6,-8,-.1,1.05,name='entra corriendo')
# ============ 15. LA JUGADA ============
pa=X['pases'];golpe(JU,-8,124,42,.28,900,'',-9);q=pa[0];whoosh(q-.05,.5,-7,300,1700,500,.5,.95,0,151,'se barre');A(fade(ritmo(ROC,.8)[:n_(.45)],.02,.2),q-.12,-7,.1,small=-14);patada(q,-3.5,.05,1.05,name='DISCIPLINE roba el balon');A(filt(ritmo(PASTO[0],.6),None,3500),q,-8,.1)
BX=lambda n:float(np.interp(n,[24.5,24.7,26,26.45,27.15,27.45,28,28.5,28.9,29.3,29.6,30.,31],[41.3,40.7,33.6,28.9,23.6,20.9,18.5,15.6,12.6,11.2,8.9,7.6,6.]));nv=lambda t:(t-V0)/B
corre(JU+.30,AI,lambda t:(60-BX(nv(t)))/2.5,-7.5,0,1.05,name='corren todos');corre(JU+.5,AI,lambda t:(60-BX(nv(t)))/2.5+.27,-11,.3,1.1);corre(JU+.9,AI,lambda t:(60-BX(nv(t)))/2.5+.61,-12,-.3,.96)
for n in(25.1,25.5,26.75,27.7,28.15):toque(V(n),-9,.05,1.05)
for i,(q,nom) in enumerate(zip(pa[1:],('MOTIVATION recibe y la pasa','TALENT se quita a uno','EXCUSES la pasa aunque le peguen','EGO por fin la pasa'))):patada(q,(-4,-6,-4,-1.5)[i],(.1,0,-.1,0)[i],(1.05,1.2,1.08,.96)[i],name=nom);whoosh(q+.12,.34,-11,500,2400,1000,.5,.9,(-.2,.1,-.2,0)[i],152+i)
q=V(28.45);A(ritmo(GOLS,1.1),q,-7,-.1,small=-14);tela(q,.3,-11,-.1,900,156);gente(HIN,V(27.8),AI-V(27.8)+.05,-6,((0,.05),(.8,.35),(AI-V(27.8)-.15,1),(AI-V(27.8)+.05,0)),1.,'la tribuna se levanta')
whoosh(V(30)+.35,1.0,-8,400,1700,900,.6,.9,0,157,'el centro vuela')
# ============ 16. EN EL AIRE ============
A(sonic('drum_cymbal_soft',.7,300)[:n_(2.2)][::-1],AI-2.2+.05,-20);A(fade(sonic('ambi_dark_woosh',1.1)[:n_(2.4)],.03,1.2),AI,-10,name='todo se queda en silencio');aire(AI+.55,'in',.7,-8,0,'toma aire',sem=1,small=-12)
q=X['despega'];paso(q,-6,.05,.75,name='despega');A(sub(.5,120,40,.05,.14,2.,.4),q,-7);whoosh(q+.45,1.5,-9,160,900,300,.4,1.1,0,161,'esta en el aire')
for i,q in enumerate(np.arange(AI+.30,R0-.25,.58)):latido(q,-8+.5*i,1.05,'latidos' if i==0 else '')
r0,r1,r2,r3=X['recu'];cubre(r0,r1,[(r0,0),(r0+.02,1.2),(r1-.02,1.2),(r1,0)],LLU(r1-r0),.05,3,'la misma chilena: con lluvia');viento(r1,r2,[(r1,0),(r1+.02,1.4),(r2-.02,1.4),(r2,0)],5,380,3,1.,16,.05,'con nieve');cubre(r2,r3,[(r2,0),(r2+.02,1.3),(r3-.02,1.3),(r3,0)],GRI(r3-r2),.05,3,'de niño, en la calle')
for i,q in enumerate(X['recu']):whoosh(q,.24,-10,700,3200,1500,.7,.9,(-.2,.2)[i%2],163+i);campanita(q,(81,84,89,93)[i],-15,(-.2,.2)[i%2],1.4)
sube(R0-.75,R0-.015,-9,200,6000,167,'crece')
# ============ 17. EL GOL ============
q=R0;golpe(q,0,140,36,.55,1500,'LE PEGA',-2);patada(q,.5,0,.82,name='la chilena');A(sonic('drum_splash_hard',.9,300)[:n_(1.6)],q-.003,-13,big=-13);whoosh(q+.28,.62,-5,500,3000,1400,.45,.9,-.2,171,'el balon viaja');tela(q+.22,.3,-13,-.4,900,172,'el portero vuela')
q=X['entra'];red(q,0,-.25,173,.8,'¡LA RED!');golpe(q,-7,125,42,.3,900,'',-9);gente(GOLR,q+.10-1.95,10.,-2.2,((0,0),(1.2,0),(1.75,.5),(2.,1),(PS-q+1.8,.85),(PS-q+1.9,.34),(FE-q+1.8,.34),(FE-q+1.9,.7),(TU-q+1.8,.55),(TU-q+1.9,.26),(9.6,0),(10,0)),0,'¡GOOOL!: explota el estadio',big=-16);gente(HIN,q+.14,3.4,-11,((0,0),(.1,1),(PS-q-.2,.8),(PS-q-.1,.2),(3.4,0)));cubre(q,TU,[(q,0),(q+.25,1.2),(PS-.02,1.1),(PS,.35),(FE-.02,.35),(FE,1.2),(TU-.05,1.),(TU,0)],PAL(TU-q),.022,0);gente(APL,FE,4.5,-8,((0,0),(.1,1),(TU-FE-.02,.9),(TU-FE+.05,.3),(3.4,0)),0,'aplausos')
red(RD+.10,-6,-.2,175,.9)
# ============ 18. EN EL PASTO ============
q=X['suelo'];cuerpo(q,-2.5,.85,0,'cae de espaldas en el pasto');golpe(q,-7,105,38,.34,600,'',-8);aire(q+.10,'out',.7,-7.5,0,'respira',sem=0,small=-13);aire(q+.75,'in',.45,-10,0,sem=1);A(fade(norm(filt(esc('1-73123-A-26',0,.7,150),150)),.05,.25),q+1.0,-12,0,small=-13,name='se rie')
A(CONF,q+.1,-15,.2,big=-14,name='confeti')
# ============ 19. FESTEJO ============
q=FE;golpe(q,-6,122,42,.32,900,'lo cargan',-7);gente(RUGE,q,1.7,-8,((0,0),(.05,1),(1.45,.8),(1.7,0)),.62,'festejan todos');A(CONF,q,-11,-.2,big=-14)
for n in range(3):A(sub(.25,120,52,.025,.07,1.9,.4),G(6.5+n)+.0,-9,name='brincan' if n==0 else '');paso(G(6.5+n),-8,.3,.9);paso(G(6.5+n)+.03,-9,-.3,.95);paso(G(7+n)-.03,-12,.1,1.)
silbato(G(7.2),.30,-13,.3,5,'se acaba el partido');silbato(G(7.85),.70,-13,.3,6)
# ============ 20. EL TUNEL ============
for i in range(4):A(MADERA[i%len(MADERA)],TU+.10+.30*i,-10-1.5*i,-.35+.1*i,small=-9,big=-9,name='los demas se van por el tunel' if i==0 else '');A(MADERA[(i+1)%len(MADERA)],TU+.24+.30*i,-11-1.5*i,.35-.1*i,small=-9,big=-9)
q=X['dedos'];tela(q-.12,.32,-9,0,1100,201,'levanta la mano: cinco dedos');campanita(q+.12,81,-11,.1,2.2);campanita(q+.17,86,-14,-.05,2.0)
# ============ 21. SE VACIA ============
viento(VA-.2,FIN,[(VA-.2,0),(VA+.6,.9),(TO,.9),(NE,.8),(FIN,.8)],-3,210,.9,.45,21,.05,'el estadio vacio')
for i,q in enumerate(X['luces']):reflector(q,0,-5.5+.4*i,(-.6,.6,-.3,.3)[i],.9-.05*i,-3,'se apagan las luces del estadio (x4)' if i==0 else '')
n=np.ceil((VA-P(0))/B)
while P(n)<TO-.05:toque(P(n),-9,.0+.06*(-1)**int(n),1+.05*(int(n)%2),'el sigue: cinco minutos mas' if P(n)<VA+B else '');A(TOQ[int(n)%5],P(n),-19,0,big=0);n+=1
llaves(X['vete2']+.10,-13,-.4,5,4,'el velador otra vez');paso(X['vete2']-.25,-11,-.4,.85);paso(X['vete2']-.02,-12,-.4,.85)
# ============ 22. VUELVEN TODOS ============
q=TO;golpe(q,-8,115,40,.32,700,'',-8)
tela(X['cinco2']-.12,.32,-10,0,1100,221,'cinco dedos');campanita(X['cinco2']+.10,81,-12,0,2.)
for i,(q,p,m,k) in enumerate(zip(X['salen'],(.6,.3,-.3,-.6),(77,81,84,88),'MTXE')):
    for j in range(4):paso(q-.46+.135*j,-12+1.2*j,p,1.,name='llega uno por uno' if i+j==0 else '')
    reflector(q,1,-5+.3*i,p,.92+.05*i,-5,'y con cada uno se prende una luz (x4)' if i==0 else '');tela(q+.16,.3,-13,p,1100,222+i);campanita(q+.32,m,-13,p,1.8)
# ============ 23. ¿Y TU? ============
q=NE;reflector(q,0,0,0,.72,-3,'se apaga todo');golpe(q,-5,112,34,.5,700,'negro',-6);aire(q+.20,'in',.35,-14,0,sem=1);q=X['para'];golpe(q,-1.5,128,33,.7,1100,'golpe final',-3);reflector(q,1,-7,0,.8,-5);campanita(q,81,-13,0,1.8);campanita(q+.02,69,-14,0,1.8)
cubre(NE,FIN,[(NE,0),(NE+.7,.5),(FIN,.9)],GRI(FIN-NE),.045,-6)                     # vuelven los grillos del principio: el video se repite sin que se note
# ============ MEZCLA ============
if __name__=='__main__':
    MD,out=sys.argv[1:3];os.makedirs(out,exist_ok=True);N=M.N;tm=np.arange(N)/SR
    def lee(f):x,sr=sf.read(f,always_2d=True);assert sr==SR;return x[:N] if len(x)>=N else np.pad(x,((0,N-len(x)),(0,0)))
    CUR=lambda P_:db(np.interp(tm,*zip(*P_)))[:,None]
    MUS,GAN,EFX=(float(os.environ.get(k,d)) for k,d in(('MUS','10'),('GAN','-6.8'),('EFX','0')))
    mus=lee(MD+'/musica.wav')*db(MUS);rec=lee(MD+'/lento.wav')*db(MUS)*CUR([(0,0),(FIN,0)]);fx=filt(M.out(),38)*db(EFX)
    # con ritmo manda la cancion y los efectos van detras; sin ritmo, los efectos pasan al frente
    AUT=[(0,4),(SA-.03,4),(SA,0),(P(15)-.03,0),(P(15),4),(P(16)-.03,4),(P(16),0),(P(27)-.03,0),(P(27),4),(S0-.03,4),(S0,2),(S0+1.5,4),(CI,4),(CA,3),(DU,4),(V0-.03,4),(V0,0),(V(15)-.03,0),(V(15),5),(V(16)-.03,5),(V(16),0),(AI-.03,0),(AI,4),(R0-.03,4),(R0,1),(G(4),0),(G(15)-.03,0),(G(15),4),(G(16)-.03,4),(G(16),0),(G(21)-.03,0),(G(21),4),(G(22)-.03,4),(G(22),1),(FIN,3)]
    fx*=CUR(AUT);hu=np.ones(N)
    for q,b,h in((SA,.05,.15),(V0,.06,.10),(R0,.09,.06),(G(16),.04,.15),(G(22),.06,.10)):i,j=n_(q-b),n_(q)-n_(.004);hu[i-n_(.03):i]=np.linspace(1,h,n_(.03));hu[i:j]=h          # un parpadeo de silencio justo antes de cada golpe grande
    fx=fx*hu[:,None];fin=np.ones(N);a=n_(FIN-.04);fin[a:]=np.linspace(1,.0,N-a);fx*=fin[:,None]
    e=np.sqrt(media((fx**2).mean(1),.03));g=media(1-.12*np.clip((e-.12)/.18,0,1),.06)
    todo=(mus*g[:,None]+rec)*fin[:,None];mx=todo+fx;ga=db(GAN)
    if os.environ.get('PARTES'):
        for n,y in(('musica',todo*ga),('efectos',fx*ga)):sf.write(out+f'/parte_{n}.wav',y,SR,subtype='FLOAT')
    sf.write(out+'/mezcla.wav',limitar(mx*ga),SR,subtype='PCM_24');sf.write(out+'/solo_efectos.wav',limitar(fx*ga*db(float(os.environ.get('SOLO','4')))),SR,subtype='PCM_24')
    open(out+'/hoja_de_efectos.txt','w').write('\n'.join(f'{t:6.2f}s  {n}' for t,n,_ in sorted(M.log)));print(len(M.log),'sonidos con nombre')
