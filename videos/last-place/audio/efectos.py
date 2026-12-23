"""Banda de efectos y mezcla de LAST PLACE. Lee tiempos.json y pista.json: cada sonido cae en el mismo instante que la animacion.
Todo esta escrito en el tiempo del guion; A, AR y cubre lo pasan al del video (tiempo.py), donde los golpes caen en el pulso de la cancion.
uso: python efectos.py carpeta_musica carpeta_motores carpeta_salida   -> mezcla.wav, solo_efectos.wav y hoja_de_efectos.txt
carpeta_musica: musica.wav y recuerdo.wav (montar_musica.py). carpeta_motores: yo.wav rivales.wav toolate.wav (carros.py)"""
import sys,os,json
from sonidos import *
from tiempo import Z,vid,gui,dv,ant,FIN,P as PA,V as PB
AQ=os.path.dirname(os.path.abspath(__file__));E,X,BEAT,BAR=Z['E'],Z['X'],Z['BEAT'],Z['BAR'];H=BEAT/2;T=E['fin']
Q=lambda n:Z['G1']+BAR*n
F=lambda n:Z['R0']+BAR*n
M=Mezcla(FIN);en=lambda mz:lambda x,t,*a,**k:mz.add(x,float(vid(t)),*a,**k);AR=en(M);rr=np.random.default_rng(11)
def A(x,t,g=0,pan=0,small=None,big=None,name=''):AR(x,t,g,pan,None if small is None else small-7,None if big is None else big-5,name)   # con mucha reverberacion los sonidos reales dejan de reconocerse
def nom(t,n):M.log.append((round(float(vid(t)),3),n,0))
def cubre(a,b,pts,x,r=.05,g=0,name='',**kw):   # ambiente estereo entre a y b con volumen dibujado
    d=dv(a,b);n=n_(d);x=rms(x,r);x=x[:n] if len(x)>=n-9 else np.stack([bucle(x[:,c],d+.1,.5)[:n] for c in(0,1)],1)
    A(x*env(d,[(dv(a,a+q),v) for q,v in pts])[:len(x),None],a,g,name=name,**kw)
# ============ HERRAMIENTAS ============
lluvia1=esc('5-193339-A-10',.05,4.95,160);lluvia2=esc('4-181286-A-10',.05,4.95,160)
P_calle=golpes(esc('1-155858-E-25',lo=60),.25,.3,.06,.55);P_monte=golpes(esc('4-218304-A-25',lo=60),.3,.3,.06,.55);P_madera=golpes(esc('4-198962-B-25',lo=60),.35,.3)
def paso(t,P,g,pan=0,k=1.,peso=-8,i=[0],**kw):   # paso real + cuerpo grave corto
    i[0]+=1;s=ritmo(P[(i[0]*5+3)%len(P)],k*(1+.05*rr.uniform(-1,1)));A(fade(s,.004,.12),ant(t,.06/k),g+rr.uniform(-1.2,.8),pan,**kw);A(sub(.14,150,72,.02,.045,1.6,.5),t,g+peso-7,pan)
def aire(t,kind,dur,g,pan=0,name='',casco=False,hp=500,sem=None,**kw):   # respiracion; sin casco se le quita el pecho para que sea solo aire
    x=respira(kind,dur,int(t*1000) if sem is None else sem);x=x if casco else filt(x,hp);x=norm(filt(filt(x,260),None,2600)+.5*filt(x,500,1300)) if casco else x;A(x,t,g,pan,name=name,**kw)
def trueno(t,clip,g,k=1.,pan=0,pre=.05,name='trueno'):
    x=pico(norm(esc(clip,0,5,35)),pre);x=ritmo(x,k);AR(fade(x,.004,1.2),ant(t,pre/k),g,pan,big=-12,name=name);A(sub(1.6,85,34,.09,.5,2.4,.5),t,g-13)
SOP=norm(filt(banco('soplo'),60));PKS=np.argmax(media(SOP**2,.06))/SR
def whoosh(t,dur,g,f0,f1,f2,pk=.5,bw=.8,pan=0,seed=0,name='',**kw):   # un soplo real; debajo, un barrido sintetizado que lo alarga
    k=float(np.clip(.8/dur,.42,1.7));A(norm(filt(ritmo(SOP,k),60,min(9000,f1*3.5))),ant(t,PKS/k),g-1,pan,name=name,**({'big':-9}|kw));A(barrido(dur,[(0,f0),(dur*pk,f1),(dur,f2)],bw,[(0,0),(dur*pk*.6,.28),(dur*pk,1),(dur*(pk+(1-pk)*.4),.35),(dur,0)],seed),ant(t,dur*pk),g-10,pan,**kw)
def golpe(t,g,f0=120,f1=40,dec=.32,ruido=900,name='golpe',boom=-7):
    A(sub(1.3,f0,f1,.06,dec,2.6,.45),t,g,name=name);x=filt(rr.standard_normal(n_(.5)),70,ruido)*np.exp(-tt(.5)/.09);A(norm(x),t,g-5,big=-10)
    if boom is not None:A(sonic('bd_boom',1.05),ant(t,.004),g+boom,big=-16)
def braam(t,notas,g,dur=1.9,name=''):   # metales graves reales, saturados
    y=orq([(0,notas,dur-.5,122)],57,dur)+.8*orq([(0,notas,dur-.5,122)],58,dur)+.5*orq([(0,[n+12 for n in notas],dur-.5,112)],60,dur);y=np.tanh(2.6*norm(y));y=filt(y,45,2600)*np.exp(-tt(dur)[:,None]/1.1);A(norm(fade(y,.02,.4)),t,g,-.1,big=-11,name=name)
def latido(t,g,k=1.,name=''):A(sub(.3,85*k,37*k,.017,.1,1.38,.41),t,g,name=name);A(sub(.2,96*k,42*k,.017,.03,1.38,.41),t+.16,g-1.5)
def tela(t,dur,g,pan=0,f=1000,seed=0,name='',**kw):A(filt(barrido(dur,[(0,f*.7),(dur*.45,f*1.6),(dur,f*.6)],.85,[(0,0),(dur*.3,1),(dur*.55,.45),(dur*.7,.7),(dur,0)],900+seed),120),t,g,pan,name=name,**kw)
CAMP={}
def campanita(t,m,g,pan=0,d=1.6,name='',**kw):   # glockenspiel + campana tubular, y un poco de tono puro que los sostiene
    if (m,d) not in CAMP:
        f=nota(m);a=norm(orq([(0,[m],d*.85,112)],9,d).mean(1))+.6*norm(orq([(0,[m-12],d*.85,112)],14,d).mean(1));b=modal([f,2*f,3*f,4.02*f,5.4*f],[d*.6,d*.42,d*.26,d*.18,d*.1],[1,.55,.3,.2,.1],d,.12,m,.0012);n=min(len(a),len(b));CAMP[(m,d)]=norm(fade(a[:n]+.3*norm(b[:n]),.001,.25))
    AR(CAMP[(m,d)],t,g,pan,name=name,**({'big':-8}|kw))
def cristales(t,g,pan,n,dur,seed,name=''):
    r=np.random.default_rng(seed);y=np.zeros(n_(dur+.5))
    for i in range(n):
        e=modal(r.uniform(1500,6500)*np.array([1,1.63,2.41]),np.array([.09,.06,.03])*r.uniform(.5,1.5),[1,.5,.3],.3,.5,i+seed)*r.uniform(.15,1);k=n_(min(dur,r.exponential(dur*.2)));y[k:k+len(e)]+=e
    A(norm(y),t,g,pan,small=-10,big=-12,name=name)
VID=[pico(esc('2-173559-A-39',.05,1.6,350),.002),pico(esc('4-204777-A-39',1.93,3.0,350),.002)]
def romper(t,g,pan=0,k=.9,s=0,name=''):   # un nombre se hace pedazos
    A(fade(norm(filt(ritmo(VID[0],k),300,9500)),.001,.4),t,g,pan,big=-11,name=name);A(fade(norm(filt(ritmo(VID[1],k*.86),300,9500)),.001,.3),t+.07,g-6,-pan*.5);cristales(t,g-3,pan,34,.8,500+s*31);A(sub(.5,150,52,.04,.14,2.4,.5),t,g-3);whoosh(t+.05,.5,g-5,400,2200,900,.25,1,pan,40+s)
FUE=[pico(esc(c,a,b,45),.004) for c,a,b in(('2-117615-B-48',1.24,2.42),('5-160614-D-48',.73,1.70),('2-117615-B-48',2.47,4.05),('1-160563-B-48',.39,2.2),('2-117615-B-48',.31,1.22),('1-160563-A-48',2.44,4.2),('2-117615-A-48',2.10,2.86),('2-117615-B-48',4.10,5))]
def fuego(t,g,pan=0,s=0,k=1.,lp=9000,chispa=True):   # fuego artificial real y su chisporroteo
    r=np.random.default_rng(700+s);x=ritmo(FUE[s%len(FUE)],k*r.uniform(.9,1.05));x=fade(norm(filt(x,50,lp)+.7*filt(x,45,170)),.001,min(.5,len(x)/SR*.6));AR(x,ant(t,.004),g,pan,big=-12)
    if chispa:
        y=np.zeros(n_(1.5))
        for q in np.sort(r.exponential(.42,70)):
            if q<1.4:i=n_(q);e=filt(r.standard_normal(260),2200,9000)*np.exp(-np.arange(260)/r.uniform(18,60))*r.uniform(.2,1);y[i:i+260]+=e
        A(filt(norm(y),None,lp),t+.12,g-13,pan,big=-12)
GRI=[('2-25292-A-22',3.3,4.95),('2-25292-A-22',2.4,3.9)];TRI=filt(banco('tribuna'),150)
def capas(d,seed,n,clips,k,lp,hp=230,cada=.72):
    r=np.random.default_rng(seed);y=np.zeros((n_(d+4),2))
    for i in range(n):
        x=rms(ritmo(esc(*clips[i%len(clips)],hp,lp),r.uniform(*k)),1);q=r.uniform(-1.4,.1)
        while q<d:
            w=r.uniform(0,np.pi/2);s=fade(x,.15,.3)*r.uniform(.5,1);o=n_(max(0,q));s=s[n_(max(0,-q)):] if q<0 else s;s=s[:len(y)-o];y[o:o+len(s)]+=s[:,None]*np.array([np.cos(w),np.sin(w)]);q+=len(x)/SR*cada
    return rms(y[:n_(d)],1)
APL=[('5-221567-A-22',.05,2.3),('5-221568-A-22',.05,2.3)]
def gente(d,seed=0,fondo=.4,aplauso=.1,lp=9000):
    """miles de personas con grabaciones reales (CC0): tres grupos al frente que se entienden, catorce capas detras y aplausos"""
    y=capas(d,seed+5,3,GRI,(.9,1.1),lp)+fondo*capas(d,seed+1,14,GRI,(.80,1.22),lp)
    if np.ndim(aplauso) or aplauso>0:z=capas(d,seed+2,6,APL,(.9,1.12),lp)+.4*np.stack([rms(filt(bucle(ritmo(TRI,k),d+.1,.9)[:n_(d)],None,lp),1) for k in(.94,1.05)],1);y=y+(aplauso if np.ndim(aplauso)==0 else np.interp(tt(d),*zip(*aplauso))[:len(y),None])*z
    return y
PI=json.load(open(AQ+'/pista.json'))
# ============ 1. LA PARRILLA: LAS CINCO LUCES ============
SA,LI,ES,RI,CAE,TR,UL=(E[k] for k in('salida','lider','espejo','rival','caida','trompo','ultimo'))
def lluvia(a,b,pts,g=0,lp=None,name='',raf=.6,hp=None):
    d=b-a;x=np.stack([bucle(lluvia1,d+.1)[:n_(d)],bucle(lluvia2,d+.1)[:n_(d)]],1);x=filt(x,hp,lp) if lp else x;y=np.stack([brisa(d,int(a)+3,190,1.8),brisa(d,int(a)+4,190,1.8)],1)[:len(x)];cubre(a,a+len(x)/SR,pts,rms(x,1)+raf*rms(y,1),.05,g,name)
lluvia(0,TR+.3,[(0,.7),(SA,.6),(SA+.6,.35),(TR,.3),(TR+.3,0)],-3,name='lluvia fina en la pista')
cubre(0,3.2,[(0,.5),(.3,1),(1.7,1.15),(2.2,1.6),(3.2,0)],gente(dv(0,3.2),1,.5,.1,3200),.05,-5.5,name='el publico espera')
MET=norm(banco('metal_cierra'));F0=nota(74)
for i,q in enumerate(X['luces']):   # cada luz roja: un rele pesado y un pitido
    A(filt(ritmo(MET,1.5),160,6000)[:n_(.3)],ant(q,.055),-13,0,big=-9,name='luz roja' if i==0 else '');u=tt(.24);A(norm(np.tanh(1.8*(np.sin(TAU*F0*u)+.35*np.sin(TAU*2*F0*u)+.18*np.sin(TAU*3*F0*u)))*np.interp(u,[0,.004,.13,.24],[0,1,.7,0])),q,-15.5+.5*i,0,big=-7);A(sub(.4,95,45,.03,.12,2,.5),q,-12+.6*i)
aire(.32,'in',.55,-13,.1,'respira dentro del casco',True,small=-13);aire(1.02,'out',.55,-13,.1,'',True,small=-13);aire(1.66,'in',.44,-10,.1,'',True,small=-13)
A(barrido(.62,[(0,350),(.55,3200),(.62,4200)],.9,[(0,0),(.35,.3),(.6,1),(.62,0)],3),ant(SA,.62),-13)
# ============ 2. LA SALIDA ============
golpe(SA,-5,130,40,.34,1500,'SE APAGAN LAS LUCES: sale',-5);DER=norm(filt(banco('derrape'),180));A(fade(DER[n_(.4):n_(1.4)],.01,.45),SA+.02,-9,.15,name='patinan las llantas');whoosh(SA+.12,.7,-9,300,2600,900,.3,1,0,8)
u=1.7;A(rms(np.stack([barrido(u,[(0,500),(u,2600)],1.1,[(0,0),(.4,.3),(u-.25,1),(u,0)],20+c) for c in(0,1)],1),.09),SA+.15,-2,name='el viento crece')
whoosh(3.86,.75,-7,280,2400,600,.45,.95,-.2,9,'la camara sale por el halo y se da vuelta');whoosh(4.35,.5,-11,300,1500,700,.5,.9,.3,10)
# ============ 3. PRIMERO: P1 ============
cubre(LI-.35,ES+.12,[(0,0),(.35,.75),(.7,1),(1.6,.9),(ES+.12-LI+.35,0)],gente(dv(LI-.35,ES+.12),2,.3,.1),.09,0,name='la tribuna salta')
campanita(LI+.25,77,-7,.3,1.2,'P1');campanita(LI+.32,81,-7,.4,1.3);A(sub(.35,120,58,.03,.12,2.2,.5),LI+.25,-10)
# ============ 4. LA LUZ AZUL EN EL ESPEJO ============
SER=norm(filt(banco('servo'),140));u=1.45
x=sonic('ambi_haunted_hum',.927*.75*.895,45,900);x=np.stack([bucle(x[n_(3):n_(12),c],1.8,.8)[:n_(1.8)] for c in(0,1)],1);cubre(ES+.15,ES+.15+1.8,[(0,0),(.9,.45),(1.36,1),(1.42,.5),(1.8,0)],x,.10,1.5,name='algo se acerca: luz azul en el espejo')
whoosh(ES+.95,1.0,-12,900,320,160,.6,.8,.35,12);tictac=golpes(esc('1-48413-A-38',lo=300),.35,.2,.01,.16)
# ============ 5. TOO LATE LO MIRA ============
whoosh(RI+.35,.9,-9,200,1400,420,.5,1,-.35,13,'TOO LATE se le pone al lado')
for i,(q,d,k) in enumerate(((Q(5)+.10,.55,1.25),(Q(5)+.74,.30,1.4))):A(fade(ritmo(SER,k)[n_(.3):n_(.3+d)],.03,.08),q,.5,-.2 if i==0 else .1,small=-12,name='la cabeza-reloj gira y lo mira' if i==0 else '')
for i in range(4):A(ritmo(tictac[i%len(tictac)],.8),Q(5)+i*.2425-.008,-4+i,(-.15,.15)[i%2],small=-12,big=-14,name='tic tac: 0:00' if i==0 else '')
aire(Q(5)+1.08,'in',.40,-8,0,'el se asusta',True,small=-13)
# ============ 6. LO PASA. TODO SE VIENE ABAJO ============
golpe(CAE,-5.5,140,34,.5,2000,'BOOM: TOO LATE lo pasa como si nada',-4);x=norm(filt(banco('chorro_enciende'),90));A(fade(x[n_(.09):],.002,.5),CAE-.01,-3.5,.25,big=-10,name='turbina');whoosh(CAE+.10,1.3,-8,2600,900,180,.12,1.1,.4,14);braam(CAE-.02,[34,41,46],-12,1.9)
def baja(t,i,g=-15,pan=0):   # pierde un puesto: dos golpecitos que caen
    m=69-1.0*i;A(modal([nota(m),nota(m)*2.01,nota(m)*3.03],[.05,.03,.02],[1,.5,.25],.16,.5,i),t,g,pan,small=-12);A(modal([nota(m-5),nota(m-5)*2.01],[.08,.04],[1,.4],.2,.2,i+40),t+.055,g-1,pan,small=-12);A(sub(.18,110,60,.02,.05,1.8,.5),t,g-3)
PU=[(CAE+.44,0),(Q(7)+.87,1),(Q(7)+1.15,2),(Q(8)+.475,3)]+[(Q(8)+.675+.15*k,4+k) for k in range(6)]+[(TR+.3056*(k+.5),10+k) for k in range(9)]
for q,i in PU:baja(q,i,np.interp(q,[CAE,Q(8),Q(8)+.6,TR,TR+2.7],[-9.5,-9.5,-9,-10.5,-11]))
nom(PU[0][0],'pierde puestos: P2, P3, P4... P20')
RIV=json.load(open(sys.argv[2]+'/rivales.json')) if len(sys.argv)>2 else []
for p in RIV:p['t']=float(gui(p['t']))
for i,p in enumerate(RIV):   # el golpe de aire de cada carro que pasa cerca, en el instante exacto
    if p['lento']==1 and p['d']<6:whoosh(p['t']+.02,.55,-4.5,240,2800,500,.42,1.05,.75*np.sign(p['pan']),60+i,f"pasa {p['k']}");A(sub(.4,130,50,.05,.10,2,.5),p['t'],-9,.5*np.sign(p['pan']))
    if p['lento']<1:whoosh(p['t']+.05,1.1,-9-p['d']*.25,140,900,260,.45,1.1,.7*np.sign(p['pan']),60+i,f"pasa {p['k']} en camara lenta")
for q in gui(PA(21+.5*np.arange(6))+.02):   # cada medio pulso el volante en rojo: alarma
    u=tt(.09);A(norm(np.sin(TAU*nota(86)*u)+.4*np.sin(TAU*nota(86)*2*u))*np.interp(u,[0,.003,.07,.09],[0,1,.8,0]),q,-19,.05,small=-12)
nom(Q(8)+.05,'alarma en el volante')
# ============ 7. EL TROMPO, CAMARA LENTA ============
x=DER;A(fade(x[n_(.1):n_(.95)],.01,.35),TR-.02,-6.5,-.1,big=-14,name='pierde el control: trompo');x=ritmo(DER,.5);A(filt(fade(x[n_(.8):n_(3.4)],.3,1.6),None,3800),TR+.35,-13,.15,big=-9)
golpe(TR,-7,110,36,.4,1200,'se frena el tiempo',-6);CHA=norm(filt(banco('charco'),120));A(filt(ritmo(CHA,.55),None,5000),TR+.30,-2,-.3,big=-12,name='agua');A(filt(ritmo(CHA,.45),None,4000),TR+1.35,-9,.35,big=-12)
for i,q in enumerate((17.05,17.95,18.8)):latido(q,-10+.8*i,1,'su corazon' if i==0 else '')
# ============ 8. ULTIMO LUGAR ============
lluvia(TR+.4,E['cabina']+.05,[(0,0),(1.9,.7),(2.9,1),(E['cabina']-TR-.4,1),(E['cabina']+.05-TR-.4,.3)],3.5,name='solo queda la lluvia');trueno(UL+.27,'4-161519-A-19',-7,.92,-.2,name='P20: trueno');golpe(UL+.25,-7,95,34,.5,600,'P20',-6)
for i,q in enumerate((20.55,21.45)):latido(q,-14-i)
VAP=norm(filt(banco('vapor'),900,7000));A(VAP[n_(1):n_(4.2)]*env(3.2,[(0,0),(.4,1),(2.2,.6),(3.2,0)]),UL+.05,-19,-.3,big=-12,name='el motor caliente echa vapor')
for i,q in enumerate((19.62,19.94,20.31,20.86,21.38,22.05)):A(modal(np.array([2300,3870,5210])*(1+.09*np.sin(i*2.3)),[.05,.03,.02],[1,.6,.4],.16,.4,i+80),q,-20-(i%3),(-.3,.2,.05)[i%3],small=-12,big=-14,name='metal que se enfria' if i==0 else '')
# ============ 9. LA CABINA, A OSCURAS: IT'S OVER ============
CA=E['cabina'];lluvia(CA-.02,E['carton']+.75,[(0,.3),(.1,1),(1.9,.95),(3.3,.55),(3.65,.4),(4.4,0)],-1,3000,'la lluvia golpea el casco',.2,250)
GOT=golpes(esc('2-139748-A-15',lo=400),.3,.2,.01,.12)
for i in range(13):
    if GOT:A(ritmo(GOT[i%len(GOT)],rr.uniform(.8,1.3)),CA+.15+i*.25+rr.uniform(-.08,.08),-20+rr.uniform(-3,2),rr.uniform(-.6,.6),small=-10)
aire(CA+.12,'out',.85,-7.5,.05,'suelta el aire: se rindio',True,small=-12);aire(CA+1.55,'in',.6,-12,.05,'',True,small=-12);aire(CA+2.45,'out',.8,-11,.05,'',True,small=-12)
tela(CA+.52,.75,-15,-.35,900,3,'suelta el volante',small=-12);tela(CA+.72,.75,-15,.35,850,4,small=-12);A(filt(norm(banco('golpe_sordo')),40,900)[:n_(.4)],CA+1.24,-19,-.3);A(filt(norm(banco('golpe_sordo')),40,900)[:n_(.4)],CA+1.45,-20,.3)
u=tt(.30);z=np.sin(TAU*np.cumsum(np.interp(u,[0,.22,.30],[1250,980,140]))/SR)*(.5+.5*np.sign(np.sin(TAU*24*u)))*np.interp(u,[0,.01,.22,.30],[0,.8,1,0]);A(norm(filt(z,300,5000)+.25*filt(rr.standard_normal(len(u)),1500,7000)*(np.sin(TAU*24*u)>0)),CA+1.49,-19,name='la pantalla parpadea y se apaga',small=-12);A(filt(sonic('elec_blip2',.45),200,4000)[:n_(.4)],CA+1.72,-19);A(sub(.4,150,48,.09,.12,1.6,.5),CA+1.72,-14)
HOJ=norm(filt(banco('hoja'),200))
def aleteo(P,k=1.):   # una hoja de papel que se sacude: varias sacudidas cortas de papel real
    x=np.zeros(n_(P[-1][0]+.4))
    for q,v,g in P:y=fade(ritmo(HOJ,v*k)[:n_(.3)],.02,.12)*g;x[n_(q):n_(q)+len(y)]+=y
    return norm(x)
SAC=((0,1.,.6),(.13,1.25,.4),(.29,.9,1.),(.47,1.15,.5))
for i,(q,g,k) in enumerate(((24.18,-17,.95),(24.72,-15,1.08),(25.3,-13.5,.92),(25.72,-14,1.12))):A(aleteo(SAC[i%2:3+i%2],k),q,g+1,.05,small=-14,name='el dibujo pegado se mueve con el viento' if i==0 else '')
# ============ 10. RECUERDO: LA PRIMERA CARRERA ============
CR,LL,CO,NO,RA,EN=(E[k] for k in('carton','llaves','costura','nota','radio','enciende'))
AR(brillo(1.6,[(0,14),(.7,70),(1.6,8)],5),CR-.15,-19,big=-8,name='el dibujo cobra vida');whoosh(CR+.55,1.7,-13,260,1300,2600,.5,1,0,20);x=sonic('drum_cymbal_soft',.7)[::-1];A(x[-n_(1.2):]*env(1.2,[(0,0),(1.1,1),(1.2,0)])[:len(x[-n_(1.2):]),None],CR-.75,-18)
def pajaros(a,b,pts,g,name=''):d=b-a;x=np.stack([bucle(esc('4-223127-A-14',0,5,1400),d+.1)[:n_(d)],bucle(esc('4-187769-B-14',.7,5,1400),d+.1)[:n_(d)]],1);cubre(a,a+len(x)/SR,pts,x,.02,g,name,big=-14)
def tibia(a,b,pts,g):d=b-a;x=np.stack([brisa(d,41,300,1.3,.6),brisa(d,42,300,1.3,.6)],1);cubre(a,a+len(x)/SR,pts,x,.02,g)
pajaros(CR+.25,LL+.35,[(0,0),(1.1,1),(LL-CR-.45,1),(LL-CR+.1,0)],2.5,'pajaros');tibia(CR+.2,LL+.3,[(0,0),(1,1),(LL-CR-.4,1),(LL-CR+.1,0)],2)
CAR=norm(filt(banco('carton'),90));RU1,RU2=(rms(filt(banco(f'rueda{i}'),60),1) for i in(1,2))
def rueda(d,vel,k0=.9,lp=7000):   # dos grabaciones reales de ruedas pequenas; giran mas agudo cuanto mas rapido van
    u=tt(d);v=np.clip(vel(u),0,1.3);y=0
    for x,o in((RU1,0),(RU2,.7)):x=bucle(x[n_(.15):-n_(.15)],d*1.4+2,.5);y=y+np.interp(np.cumsum(k0*(.55+.45*v))+n_(o),np.arange(len(x)),x)
    return filt(rms(y,1),60,lp)[:len(u)]*np.clip(v,0,1)**.8
def carrito(a,b,golpes_,vel,g,seed=0,pan=lambda t:0,name='',madera=-3):
    """carrito de carton: ruedas reales que ruedan, un toque de madera y carton en cada vuelta, y un rechinido leve"""
    d=dv(a,b);A(rueda(d,lambda u:vel(gui(vid(a)+u)))*.11,a,g+8,pan(a+d/2),small=-14,name=name)
    for i,q in enumerate(golpes_):
        if a<q<b-.05:
            v0=float(np.clip(vel(q),0,1.2));A(filt(ritmo(P_madera[i%len(P_madera)],1.4),180,3000)[:n_(.14)],q-.021,g-7+madera+6*(v0-1)+rr.uniform(-2,1),pan(q),small=-14);A(ritmo(CAR,rr.uniform(.8,1.05)),q,g-9+madera+6*(v0-1),pan(q))
            if i%3==1:w=tt(.13);A(norm(np.sin(TAU*np.cumsum(np.interp(w,[0,.06,.13],[1480,1720,1390]))/SR)*np.sin(np.pi*w/.13)**2),q+.09,g-13,pan(q),small=-12)
su=lambda a,b,x:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
vc=lambda t:1.0*su(.9,1.7,np.asarray(t)-CR)
carrito(CR+.85,LL+.12,[CR+k*np.pi/9 for k in range(3,13)],vc,-14,3,lambda t:np.interp(t,[27,30],[-.1,.15]),'carrito de carton: ruedas de madera')
uu=np.arange(0,LL-CR,.002);xx=.72*np.maximum(0,uu-.95)*su(.8,1.7,uu);fa=(xx/1.02+.15)*2
for i,k in enumerate(np.flatnonzero(np.diff(np.floor(fa))>0)):paso(CR+uu[k],P_monte,-13,-.35,1.0,-8,small=-16,name='papa empuja' if i==0 else '')
for i,k in enumerate(range(5,11)):q=CR+k*np.pi/7.5;paso(q,P_monte,-14.5,.4,1.25,-9,small=-16,name='mama brinca en la meta' if i==0 else '')
BAN=norm(filt(banco('bandera'),150))
for i,k in enumerate(range(1,11)):q=CR+(k+.5)*np.pi/7.5;A(ritmo(BAN,1.15+.1*(k%2))[:n_(.3)],q-.04,np.interp(q,[CR+.8,CR+2],[-22,-14.5]),.4,name='bandera a cuadros' if i==0 else '')
RISA=esc('4-164243-A-26',0,4.3,240)
def risa(t,a,b,g,pan,k=1.,name=''):A(fade(norm(ritmo(RISA[n_(a):n_(b)],k)),.05,.25),t,g,pan,small=-14,big=-16,name=name)
risa(CR+2.05,.98,2.25,-8.5,.02,1.02,'el nino se rie');risa(CR+3.3,.10,1.0,-11.5,.02,1.0)
# ============ 11. HE SOLD HIS CAR ============
PAL=lambda k:filt(ritmo(norm(banco('metal_cierra')),k),70,2600)[:n_(.35)]
for i,q in enumerate((LL+np.pi/9,LL+np.pi/3)):A(PAL(1.25),q-.13/1.25,-13.5-i,-.2,small=-13,name='le da dos palmadas a su carro' if i==0 else '');A(sub(.14,170,80,.02,.04,1.5,.5),q,-15,-.2);A(P_calle[2][:n_(.12)] if len(P_calle)>2 else CAR,q-.03,-22,-.2)
IDL=esc('3-154758-A-44',0,5,40);d=1.75;x=bucle(IDL,d+.1,.5)[:n_(d)];A(rms(x,.07)*env(d,[(0,0),(.25,.8),(1.1,1),(d,0)]),LL-.15,-3,.15,name='el carro viejo en marcha');
ACE=esc('3-141240-A-44',3.62,5,45);ROD=esc('4-186940-A-44',.2,3.7,45);d=2.5;x=np.zeros(n_(d));y=fade(rms(ACE,.10),.06,.35);x[:len(y)]+=y;y=fade(rms(ritmo(ROD,1.06),.10)[:n_(d-1.0)],.4,.05);x[n_(1.0):n_(1.0)+len(y)]+=y[:len(x)-n_(1.0)]   # acelera y se va
kk=np.interp(tt(d),[0,.5,1.4,d],[0,.1,.75,1]);x=x*(1-kk)+filt(x,140,1500)*kk;an=(np.interp(tt(d),[0,.8,1.5,d],[.15,.55,.4,.3])+1)*np.pi/4
A(x[:,None]*np.stack([np.cos(an),np.sin(an)],1)*env(d,[(0,0),(.08,.8),(.5,1),(1.3,.75),(1.5,.35),(d,0)])[:,None],LL+1.08,4,big=-16,name='se llevan el carro de papa');tibia(LL-.2,CO+.1,[(0,0),(.6,1),(CO-LL-.3,1),(CO-LL+.3,0)],-4)
KA=LL+2.45;d=CO-KA+.1;A(rueda(d,lambda u:.8+.12*np.sin(TAU*1.27*u),.72,4200)*.11*env(d,[(0,.8),(d-.15,1),(d,0)]),KA,-5.5,-.25,small=-14,name='el kart rueda: papa lo jala con una cuerda')
for i in range(6):q=KA+.56*i;paso(q if i else q+.03,P_calle,-10.5,.2,.96,-7,small=-14,big=-22,name='papa camina' if i==0 else '');A(filt(ritmo(norm(banco('roce')),1.5),500,3500)[:n_(.3)],q+.16,-23,0)
risa(KA+1.0,.98,2.0,-19,-.25,1.03)
# ============ 12. SHE GAVE UP HER SLEEP ============
COS=filt(banco('maquina_coser'),70);PER=.0905;KC=PER*7   # la grabacion da una puntada cada 90 ms; la dibujada, 7 por segundo
def coser(a,b,vel,g,desde=.95,name=''):
    d=b-a;u=tt(d);v=np.clip(vel(u+a),0,1);y=ritmo(COS[n_(desde):n_(desde+d*KC+.05)],KC)[:len(u)];y=np.pad(y,(0,len(u)-len(y)))
    w=np.clip((v-.80)/.15,0,1);y=y*np.sqrt(w);q=0.;i=0   # a toda marcha, la grabacion seguida; por debajo, puntada por puntada
    while q<d-.05:
        z=float(v[min(n_(q),len(v)-1)])
        if z<.08:q+=.01;continue
        if z<.95:
            c=.95+(i%22)*PER;e=ritmo(COS[n_(c-.012):n_(c+PER*1.35)],.60+.034*z);e=fade(e,.012,.05)*(.4+.6*z)*np.sqrt(1-float(w[min(n_(q),len(w)-1)]));o=n_(q);y[o:o+len(e)]+=e[:len(y)-o]
        q+=1/(7*z);i+=1
    A(y*(.08/np.sqrt((COS**2).mean())),a,g,.1,small=-13,name=name)
vq=lambda t:1-su(1.5,1.85,np.asarray(t)-CO)*(1-su(2.72,2.95,np.asarray(t)-CO))
coser(CO,CO+2.0,vq,0,.95,'mama cose de madrugada');coser(CO+2.7,NO+.02,vq,-2,.82);x=esc('4-195707-A-13',0,5,1800,9500);d=NO-CO;cubre(CO,NO,[(0,0),(.25,1),(d-.2,1),(d,0)],np.stack([bucle(x,d+.1)[:n_(d)],bucle(x[::-1],d+.1)[:n_(d)]],1),.012,-5,name='grillos')
aire(CO+1.36,'out',.70,-18,.1,'se le cierran los ojos',sem=2,small=-12);A(filt(norm(banco('golpe_sordo')),60,1200)[:n_(.3)],CO+2.40,-15,.1);tela(CO+2.36,.3,-17,.1,900,31,'se despierta y sigue')
aire(CO+3.05,'in',1.15,-25,-.35,'el nino duerme',hp=900,sem=1);aire(CO+4.1,'out',1.2,-20,-.35,hp=900,sem=1);tela(CO+3.6,.5,-25,-.3,700,32)
# ============ 13. LA NOTA: GOD IS WITH YOU ============
lluvia(NO-.02,RA+.02,[(0,.2),(.08,.9),(.55,.9),(1.4,.35),(RA-NO-.1,.30),(RA-NO,.3)],-3,3000,'',.2,250);u=1.7;A(rms(np.stack([brisa(u,51,700,2.5,.6),brisa(u,52,700,2.5,.6)],1),.10)*env(u,[(0,0),(.35,1),(.65,.9),(1.1,.3),(1.7,0)])[:,None],NO-.02,1,name='una rafaga voltea el papel')
A(aleteo(SAC,.95),NO+.06,-10,.05,small=-14);A(ritmo(HOJ,.85),NO+.26,-8,.1,small=-14,name='el papel da la vuelta');A(CAR,NO+.60,-13);A(ritmo(HOJ,1.15),NO+.64,-14,-.05,small=-14);A(aleteo(SAC[2:],1.1),NO+.95,-16)
AR(brillo(2.4,[(0,8),(.5,60),(1.4,26),(2.4,5)],12),NO+.5,-19.5,big=-7,name='la luz');AR(coro(2.1,[58,65,70,77],[(0,0),(.5,.8),(1.1,1),(1.6,.5),(2.1,0)],31),NO+.5,-20,big=-8);campanita(NO+.60,77,-17,-.1,2);campanita(NO+.98,82,-19,.15,2);aire(NO+1.75,'in',.95,-14,.05,'respira hondo',True,small=-12)
# ============ 14. LA RADIO: WE'RE STILL HERE, SON ============
lluvia(RA,EN+.9,[(0,.5),(.2,1),(2.9,1),(3.2,.9),(4.1,.3)],-6.5,name='lluvia en las gradas vacias')
def bip(t,ms,g,pan=0,d=.085,name=''):
    for i,m in enumerate(ms):u=tt(d);A(filt(np.tanh(2*(np.sin(TAU*nota(m)*u)+.3*np.sin(TAU*nota(m)*2*u)))*np.interp(u,[0,.003,d-.012,d],[0,1,.9,0]),400,3800),t+i*(d+.02),g,pan,small=-14,name=name if i==0 else '')
bip(RA+.06,(86,93),-13,0,name='radio del equipo');EST=norm(filt(banco('radio_estatica'),350,3600));d=2.34;u=tt(d);e=np.zeros(len(u))
for q,l in((.12,.24),(.42,.32),(.80,.55),(1.55,.62)):m=(u>=q)&(u<q+l);e[m]+=np.sin(np.pi*(u[m]-q)/l)
A(rms(EST[n_(.2):n_(.2)+len(u)]*(.65+.35*e),.078)*env(d,[(0,0),(.03,1),(d-.05,1),(d,0)]),RA+.28,0,0,small=-14,name='la radio crepita: siguen ahi')
r=np.random.default_rng(5);SOB=lambda d:norm(filt(r.standard_normal(n_(d)),500,4500));A(SOB(.12)*env(.12,[(0,1),(.08,.7),(.12,0)]),RA+.22,-15);A(SOB(.24)*env(.24,[(0,.5),(.03,1),(.17,.7),(.24,0)]),RA+3.05,-13.5);bip(RA+3.08,(81,),-17,0,.07)
for i,q in enumerate((RA+1.2,RA+2.1,RA+2.7,float(gui(PB(-3))),float(gui(PB(-2))))):latido(q,-15+1.6*i,1.02,'el corazon vuelve' if i==0 else '')
# ============ 15. ABRE LOS OJOS ============
CAS=norm(filt(banco('casco'),90));CIE=norm(filt(banco('casco_suelta'),90));TRI2=norm(filt(banco('trinquete'),700))
A(sub(.7,70,46,.1,.3,2,.5),EN+.18,-13,name='abre los ojos');aire(EN+.12,'in',.42,-8,.05,'',True,small=-13);A(TRI2[:n_(.12)],EN+.52,-12,.1,small=-13);A(CIE,EN+.62-.06,-7,.05,small=-12,name='CLACK: baja la visera');A(sub(.35,150,55,.03,.12,2.4,.5),EN+.62,-10);A(ritmo(PAL(1.),1.3),EN+.62-.1,-12,0)
G2=E['enciende']+.86
for q,p in((G2+.15,-.35),(G2+.22,.35)):A(filt(norm(banco('golpe_sordo')),60,1600)[:n_(.25)],q-.045,-9,p,name='agarra el volante' if p<0 else '');tela(q-.12,.2,-15,p,1200,41)
A(TRI2[:n_(.06)],G2+.09,-14);bip(G2+.10,(74,81),-15,0,.06,'la pantalla enciende: GO!');d=dv(G2+.02,F(0))-.006;A(barrido(d,[(0,280),(d-.06,3400),(d,4600)],1,[(0,0),(.25,.3),(d-.05,1),(d,0)],44),G2+.02,-14)
# ============ 16. VUELVE EL RITMO ============
R0=F(0);golpe(R0,-5,140,38,.4,1800,'GOLPE: arranca, vuelve la musica',-4);x=ritmo(DER,1.0);A(fade(x[:n_(1.1)],.004,.5),R0,-7.5,.1,big=-16,name='patina y levanta una cortina de agua');A(CHA[n_(.12):],R0+.02,-7,-.25,big=-14);A(ritmo(CHA,.8)[n_(.15):],R0+.24,-9,.35,big=-14);A(rms(np.stack([barrido(1.0,[(0,2600),(1.0,1300)],1.3,[(0,0),(.05,1),(.55,.6),(1.0,0)],46+c) for c in(0,1)],1),.10),R0+.02,-7)
whoosh(F(1)-.02,.7,-4,260,2700,600,.75,1,.2,47,'pasa rozando la camara');golpe(F(1),-9,115,42,.25,900,'FINAL LAP',-9);campanita(F(1)+.14,86,-16,0,1.1);campanita(F(1)+.14,81,-17,0,1.1)
def sube(t,i,g=-15):   # gana un puesto: sube por la escala de Re menor
    m=[62,65,67,69,72,74,77,79,81,84,86,89,91,93,96,98][min(i,15)];A(modal([nota(m),nota(m)*2.01,nota(m)*3.02],[.08,.05,.03],[1,.45,.2],.22,.35,i),t,g,0,small=-12)
SB=[(F(1)+.3875+.1938*k,k*.66) for k in range(6)]+[(F(2)+.116+.0581*k,4+k*.5) for k in range(9)]
for q,i in SB:sube(q,int(i),-10.5)
nom(SB[0][0],'gana puestos: P20... P5')
# ============ 17. PRESSURE, DOUBT Y FEAR SE ROMPEN ============
for i,(q,n,pn,qp) in enumerate(((F(2)+.93,'PRESSURE',.25,F(2)+1.025),(F(3)+.70,'DOUBT',.4,F(3)+1.02),(F(4)+.88,'FEAR',-.2,F(4)+.98))):
    romper(q,1.5+.5*i,pn,.86+.05*i,i,f'{n} se rompe');campanita(qp,(77,77,81)[i],-7.5,0,1.3,f'P{4-i}');campanita(qp,(81,82,88)[i],-9.5,0,1.2)
whoosh(F(2)+.92,.6,-6,260,2500,700,.5,1,-.3,48);whoosh(F(4)+.86,.7,-6,260,2500,700,.5,1,.3,49)
cubre(F(4)-.2,F(5)+.05,[(0,0),(.5,.45),(1.2,.8),(1.75,.5)],gente(dv(F(4)-.2,F(5)+.05),6,.3,.1,6000),.07,-1,name='la gente despierta')
# ============ 18. LOS DOS EN EL MURO ============
MU=F(5);TZ,TA=MU+.36,MU+.74;whoosh(TZ+.02,.5,-6,300,3200,700,.42,1,.2,50,'pasa TOO LATE');whoosh(TA+.02,.7,-2.5,220,2600,500,.40,1.1,.2,51,'y detras pasa el: el viento les vuela la ropa');A(sub(.5,125,46,.05,.14,2.2,.5),TA,-11)
d=F(6)-MU+.1;cubre(MU-.02,MU-.02+d,[(0,.7),(.6,.8),(.95,1.75),(d-.12,1.5),(d,0)],gente(dv(MU-.02,MU-.02+d),7,.3,.12),.15,0,name='mama y papa gritan, la tribuna estalla')
for i,q in enumerate(np.arange(MU+.05,F(6)-.1,.17)):A(ritmo(BAN,rr.uniform(.95,1.3))[:n_(.25)],q,-21 if q<TA else -14.5,-.45)
# ============ 19. EL DUELO ============
DU=F(6);golpe(DU,-6,125,40,.3,1300,'ultima recta',-6);r=np.random.default_rng(12);y=np.zeros(n_(1.6))
for q in np.sort(r.uniform(0,1.5,46)):i=n_(q);e=filt(r.standard_normal(n_(.05)),2600,9800)*np.exp(-np.arange(n_(.05))/r.uniform(200,700))*r.uniform(.2,1);y[i:i+len(e)]+=e[:len(y)-i]
A(norm(y),DU,-10,.1,big=-14,name='chispas');A(filt(ritmo(DER,1.35),2600)[:n_(.5)]*env(.5,[(0,0),(.1,1),(.5,0)]),DU+.35,-15,.2)
OJ=F(7)
for i in range(4):q=OJ+i*H*1.0;latido(q,-8+i*.6) if i%2==0 else None
nom(OJ,'solo se oye su corazon')
for i in range(2):A(ritmo(tictac[i%len(tictac)],.82),OJ+2*BEAT+i*H-.008,-6.5,(-.12,.12)[i%2],small=-11,name='el reloj clavado en 0:00' if i==0 else '')
VI=OJ+3*BEAT;campanita(VI,86,-6.5,0,2.2,'DING: el reloj vuelve a correr');campanita(VI,89,-10,.15,2);campanita(VI+.01,94,-14,-.15,1.6);A(sub(.6,110,55,.04,.2,2,.5),VI,-7);AR(brillo(.6,[(0,60),(.6,5)],33),VI,-19,big=-9)
FR=F(8);POP=[norm(filt(FUE[i],70)) for i in(4,7,4,0)]
def explota(t,g,pan=0,s=0):k=1.02+.04*np.sin(s*2.1);A(fade(ritmo(POP[s%4],k)[:n_(.30)],.0005,.2),ant(t,.004/k),g+1.5,pan,small=-14,big=-18);A(sub(.16,190,80,.015,.045,2.2,.6),t,g-9,pan)
for k in range(4):
    q=FR+.45+k/3.2;explota(q,-6.5-k*.4,.05,k)
    if k%2==0:explota(q+.085,-11,.1,k+7)
nom(FR+.45,'reduce marchas: el escape truena');A(DER[n_(.5):n_(1.55)]*env(1.05,[(0,0),(.12,1),(.7,.6),(1.05,0)]),FR+.45,-8,-.1,name='frena al limite');whoosh(FR+.62,.7,-7,2200,900,260,.35,1,.55,52)
NE=F(9);ST=NE+BEAT;SI=E['meta']-BEAT
d=dv(NE,SI);A(np.stack([barrido(d,[(0,220),(d-.02,5200),(d,6000)],1.1,[(0,0),(d*.5,.3),(d-.01,1),(d,0)],53+c) for c in(0,1)],1),NE,-9,name='los dos juntos: todo aprieta');x=sonic('drum_cymbal_soft',.62)[::-1];L=min(len(x),n_(d));A(fade(x[-L:],.05,.004),ant(SI,L/SR),-10)
golpe(ST,-5,150,42,.42,2400,'NEVER',-4);braam(ST-.02,[33,45,52],-12,1.0);A(fade(ritmo(norm(banco('metal1')),.8),.001,.3),ST,-10,0,big=-10)
MS=Mezcla(FIN);AR=en(MS)   # lo unico que suena en ese silencio: un latido y el aire que toma
latido(SI+.07,-5,1.05,'SILENCIO: un latido');aire(SI+.05,'in',.32,-15,0,'',True,small=-12);AR=en(M)
# ============ 20. LA META ============
ME=E['meta'];golpe(ME,-4,160,36,.5,3000,'META: GANA',-4);braam(ME-.02,[38,45,50,57],-12,2.0);x=norm(sonic('drum_splash_hard',.72,220));A(x,ME,-12,big=-11);romper(ME+.02,.5,-.15,.78,9,'TOO LATE se hace pedazos')
CON=norm(filt(banco('confeti'),60))
for i,(q,p,k) in enumerate(((ME+.01,-.6,.92),(ME+.03,.6,.98),(ME+.07,-.5,1.06),(ME+.08,.5,.88))):A(ritmo(CON,k),ant(q,.045/k),-8-i,p,big=-13,name='canones de confeti' if i==0 else '');A(barrido(.9,[(0,5200),(.9,2600)],.9,[(0,0),(.06,1),(.9,0)],70+i),q+.05,-19,p)
for i,q in enumerate((.12,.40,.75,.95)):fuego(ME+q,(-7,-8,-9,-9)[i],(-.4,.45,-.15,.2)[i],i,.8)
nom(ME+.12,'fuegos artificiales');dG=dv(ME,E['cierre']+.5);d=E['cierre']+.5-ME;G=gente(dG,8,.35,[(dv(ME,ME+q),v) for q,v in((0,.1),(2.9,.15),(3.3,.55),(4.6,.5),(5.0,.2),(6.5,.35),(d,.35))]);pts=[(0,0),(.05,1.1),(.45,1.9),(1.5,1.7),(1.56,1.2),(3.05,1.15),(3.12,1.0),(3.6,.75),(4.6,.8),(4.95,1.3),(5.45,1.25),(6.6,.8),(7.2,.55),(d-.55,.4),(d,0)]
kk=np.interp(gui(vid(ME)+np.arange(len(G))/SR)-ME,[0,1.54,1.56,3.09,3.11,d],[0,0,.88,.80,.05,.25])[:,None];G=G*(1-kk)+filt(G,None,750,2)*1.35*kk;cubre(ME,ME+d,pts,G,.15,0,name='la tribuna ruge')
A(sub(.3,140,60,.03,.1,2,.5),ME+.30,-8);campanita(ME+.30,81,-7.5,.1,1.7,'P1');campanita(ME+.35,86,-7.5,-.1,1.8);campanita(ME+.40,89,-9,0,1.8)
for i,q in enumerate(np.arange(ME+.20,ME+1.5,.388)):A(ritmo(BAN,.82),q,-3,.3,name='la bandera a cuadros' if i==0 else '');tela(q+.12,.28,-9,.3,900,60+i)
IN=F(11);aire(IN+.10,'out',.75,-6,.05,'dentro del casco: lo logro',True,small=-12);aire(IN+.88,'in',.45,-9,.05,'',True,small=-12);aire(IN+1.22,'out',.5,-8,.05,'',True,small=-12)
for i,q in enumerate((.02,.30,.62,.85)):fuego(IN+q,-9.5-.5*i,(-.3,.35,.1,-.4)[i],i+4,.85,1100,False)
latido(IN+.35,-13);latido(IN+1.05,-14)
# ============ 21. EL TROFEO ES DE ELLOS ============
TRO=E['trofeo'];d=.9;u=nota(74);tin=lambda k:modal(np.array([1,2.32,3.86,5.71,7.9])*nota(86)*k,[.42,.30,.2,.12,.08],[1,.7,.45,.3,.2],1.2,.35,int(k*50))
ME1,ME2=(norm(filt(banco(f'trofeo{i}'),300)) for i in(1,2));A(ritmo(ME2,.72),TRO+1.14,-9.5,-.1,big=-11,name='papa toma el trofeo');A(tin(1.),TRO+1.14,-19,-.1,big=-12);tela(TRO+.25,.6,-17,0,900,61);A(ritmo(ME1,.80),TRO+1.62,-11,-.2,big=-11);whoosh(TRO+1.95,.8,-11,240,1500,700,.6,1,-.1,62,'lo levanta');golpe(TRO+2.18,-10,110,48,.3,900,'',-9)
FO=TRO+6*BEAT;A(TRI2[:n_(.05)],FO-.004,-1.5,0,small=-14,name='foto de familia');A(filt(ritmo(norm(banco('trinquete2')),1.3),900)[:n_(.12)],FO+.055,-1.5,0,small=-14);A(norm(banco('plastico')),FO-.05,-14)
campanita(FO+.68,94,-15,-.15,1.8);campanita(FO+.75,98,-17,-.1,1.6)
q0=FO+1.02;A(ritmo(norm(filt(banco('crayon1'),140)),1.18),q0-.05,-3.5,-.2,name='se vuelve dibujo de crayon');A(fade(norm(filt(banco('crayon5'),140))[n_(.05):n_(.6)],.01,.1),q0+.04,-9,.25)
A(barrido(.56,[(0,1500),(.28,2600),(.56,1300)],.7,[(0,.6),(.09,1),(.16,.4),(.24,1),(.32,.4),(.40,1),(.48,.4),(.56,0)],63),q0-.01,-14)
# ============ 22. EL SUENO EMPEZO CON ELLOS ============
CI=E['cierre'];AR(brillo(1.7,[(0,50),(.6,70),(1.7,6)],9),CI+.1,-19,big=-8,name='el dibujo vuelve a ser real');whoosh(CI+.55,1.6,-21,260,1300,2400,.5,1,0,64)
pajaros(CI+.3,T,[(0,0),(1.0,1),(T-CI-1.0,1),(T-CI-.3,0)],2,'pajaros');tibia(CI+.2,T,[(0,0),(1,1),(T-CI-1,1),(T-CI-.2,0)],2.5)
carrito(CI+.35,T-.1,[CI+k*np.pi/9 for k in range(1,19)],lambda t:.95*su(0,.9,np.asarray(t)-CI)*(1-.55*su(3.2,5.6,np.asarray(t)-CI)),-13,13,lambda t:0,'el carrito sigue hacia la meta',-60)
xd=-75.08+.98*np.arange(0,T-CI-.5,.002)
for i,k in enumerate(np.flatnonzero(np.diff(np.floor((xd/1.02+.15)*2))>0)):q=CI+k*.002;paso(q,P_monte,-16-1.3*max(0,q-CI-3.2),.1,1.0,-10,small=-16)
for i,q in enumerate(np.arange(CI+.75,T-.9,.585)):paso(q,P_monte,-23-1.2*max(0,q-CI-3.2),-.25,1.1,-12,small=-16)
for i,k in enumerate(range(1,11)):q=CI+k*np.pi/6.2;A(ritmo(BAN,1.1+.1*(k%2))[:n_(.3)],q,-19-1.2*max(0,q-CI-3.2),-.2)
risa(CI+1.35,.98,2.0,-11,0,1.02,'se rie otra vez')
golpe(float(gui(PB(53))),-7,110,33,.6,700,'ultimo golpe de la cancion',-7);FI=F(17);golpe(FI,-12,100,48,.45,500,'SO YOU WOULD NEVER GIVE UP',-12);AR(coro(2.2,[57,64,69,76],[(0,.2),(.5,1),(1.4,.7),(2.2,0)],37),FI,-21,big=-8);campanita(FI+.12,81,-16,.1,2.0);campanita(FI+.12,88,-19,-.1,2.2)
# ============ MEZCLA ============
if __name__=='__main__':
    MD,CD,out=sys.argv[1:4];os.makedirs(out,exist_ok=True);N=M.N;tm=np.arange(N)/SR
    def lee(f):x,sr=sf.read(f,always_2d=True);assert sr==SR;return x[:N] if len(x)>=N else np.pad(x,((0,N-len(x)),(0,0)))
    tg=gui(tm);CUR=lambda P:db(np.interp(tg,*zip(*P)))[:,None]
    mus=lee(MD+'/musica.wav');rec=lee(MD+'/recuerdo.wav')*CUR([(0,3),(UL,3.5),(CA,4),(CR-.2,4),(CR+.4,4),(CO-.4,4),(CO+.6,5),(NO-.1,5),(NO+.4,4),(E['radio'],6),(E['enciende'],5),(F(12)-.1,5),(F(12),4),(CI,4),(T,3)]);fx=filt(M.out(),38)
    ga=float(os.environ.get('MOT','0'));yo=lee(CD+'/yo.wav')*CUR([(0,-5),(1.2,-5.5),(1.7,-8),(SA-.02,-12.5),(SA,-11),(3.7,-10.5),(4.6,-12),(LI,-11.5),(ES,-10.5),(RI,-11.5),(CAE-.02,-13.5),(CAE,-10),(Q(8),-10.5),(TR-.02,-11),(TR,-9),(UL,-9),(G2,-13.5),(F(0)-.02,-12),(F(0),-10),(F(2),-11),(F(5),-11),(TA-.1,-11),(TA+.35,-14),(F(6)-.02,-15),(F(6),-11),(F(7)-.02,-11),(F(7),-10),(F(8),-10),(F(9),-9.5),(SI,-8.5),(ME,-11),(ME+1.5,-14),(F(12)+.5,-16)])
    ri=lee(CD+'/rivales.wav')*CUR([(0,-6),(1.4,-6.5),(SA-.02,-11),(SA,-10),(LI,-9),(CAE,-8.5),(Q(8),-9),(Q(8)+.3,-11),(TR-.02,-11),(TR,-10),(UL,-10),(F(1),-10.5),(F(5),-10.5)]);zl=lee(CD+'/toolate.wav')*CUR([(0,-9),(ES,-8),(RI,-10.5),(Q(5)-.02,-11),(Q(5),-13),(CAE-.02,-12),(CAE,-10.5),(CAE+1.5,-9.5),(F(5),-11),(F(6),-15),(F(7),-16),(F(8),-14),(F(9),-15),(SI,-14),(ME,-13),(ME+1.5,-18)])
    # con ritmo manda la cancion: los motores van detras y se apartan en cada golpe (se siente el pulso tambien en ellos). sin ritmo, los efectos pasan al frente
    MO=[(0,-3),(SA-.02,-4),(SA,-5),(CAE-.02,-5),(CAE,-3.5),(Q(7),-5),(TR-.02,-5),(TR,-1),(UL,-1),(G2,-2),(F(0)-.02,-3),(F(0),-4),(F(1)-.02,-5),(F(1),-6),(F(2),-5),(F(3),-6),(F(4),-5),(OJ-.02,-5),(OJ,-6),(FR,-6),(NE,-5),(ME,-5),(T,-5)]
    pul=np.zeros(N)
    for a,b,paso_,h in((0,15.2,1,.50),(16,23.9,1,.50)):
        for q in np.arange(a,b,paso_/2):x=tm-PA(q);pul=np.maximum(pul,np.where(x>=0,h*np.exp(-x/.11),np.where(x>-.012,h*(1+x/.012),0)))
    for a,b,h in((0,15.2,.62),(16,27.2,.62),(28,39.9,.5)):
        for q in np.arange(a,b,1):x=tm-PB(q);pul=np.maximum(pul,np.where(x>=0,h*np.exp(-x/.15),np.where(x>-.012,h*(1+x/.012),0)))
    calla=lambda a,b,h:1-(1-h)*np.clip(np.minimum((tm-a)/.03,(b-tm)/.02),0,1)      # el micro-silencio de la cancion tambien es de los motores
    mot=(yo+ri+zl)*db(ga)*CUR(MO)*(1-pul)[:,None]*(calla(PA(15.25),PA(16),.35)*calla(PB(15.25),PB(16),.5))[:,None];fx=fx+mot
    AUT=[(0,-3),(SA-.02,-3),(SA,-2.5),(LI-.02,-2),(LI,1.5),(ES,2.5),(RI,2.5),(CAE-.05,2),(CAE,-.5),(Q(7),-1.5),(TR-.02,-2),(TR,-1.5),(TR+1.5,1),(UL,2),(CA,2.5),(CR,2.5),(NO,2.5),(RA,2.5),(EN,1.5),(F(0)-.02,0),(F(0),-2.5),(F(1),-3),(F(2)-.02,-2.5),(F(3),-3),(F(4),-2),(F(5)-.02,-3),(F(5),-3),(F(6)-.02,-3),(F(6),0),(OJ-.02,0),(OJ,.5),(FR,.5),(FR+.05,-.5),(NE,-2),(SI-.02,-2),(SI,3),(ME-.02,3),(ME,-4),(ME+.5,-4.5),(IN-.02,-4),(IN,1),(TRO-.02,1),(TRO,.5),(FO,.5),(q0,1),(CI,2),(CI+1,2.5),(T,2.5)]
    fx*=CUR(AUT);fin=np.ones(N);a,b=n_(FIN-.78),n_(FIN-.03);fin[a:b]=np.cos(np.linspace(0,np.pi/2,b-a));fin[b:]=0;fx*=fin[:,None]
    hu=np.ones(N)
    for q,b,h in((F(0),.075,.12),(SA,.05,.12),(CAE,.05,.12),(ME,dv(SI,ME)-.03,.05)):q=float(vid(q));i,j=n_(q-b),n_(q)-n_(.004);hu[i-n_(.03):i]=np.linspace(1,h,n_(.03));hu[i:j]=h
    fx=fx*hu[:,None]+filt(MS.out(),38)*fin[:,None]
    e=np.sqrt(media((fx**2).mean(1),.03));g=media(1-.12*np.clip((e-.12)/.18,0,1),.06)   # la musica cede un poco cuando suena un efecto importante
    mx=(mus*g[:,None]*db(float(os.environ.get('MUS','10')))+rec)*fin[:,None]+fx;ga=db(float(os.environ.get('GAN','-5.3')))
    mus=mus*db(float(os.environ.get('MUS','10')))
    if os.environ.get('PARTES'):
        for n,y in(('musica',(mus*g[:,None]+rec)*fin[:,None]*ga),('efectos',fx*ga),('motores',mot*ga)):sf.write(out+f'/parte_{n}.wav',y,SR,subtype='FLOAT')
    sf.write(out+'/mezcla.wav',limitar(mx*ga),SR,subtype='PCM_24');sf.write(out+'/solo_efectos.wav',limitar(fx*ga),SR,subtype='PCM_24')
    open(out+'/hoja_de_efectos.txt','w').write('\n'.join(f'{t:6.2f}s  {n}' for t,n,_ in sorted(M.log+MS.log)))
