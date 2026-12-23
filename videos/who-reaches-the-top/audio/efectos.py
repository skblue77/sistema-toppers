"""Banda de efectos y mezcla de WHO REACHES THE TOP? Lee tiempos.json: cada sonido cae en el mismo instante que la animacion.
uso: python efectos.py carpeta_musica carpeta_salida   -> mezcla.wav, solo_efectos.wav y hoja_de_efectos.txt
carpeta_musica: musica.wav y oracion.wav (montar_musica.py)"""
import sys,os
from sonidos import *
from tiempo import E,X,FIN,PULSO as B,P,V
M=Mezcla(FIN);AR=M.add;rr=np.random.default_rng(11)
def A(x,t,g=0,pan=0,small=None,big=None,name=''):AR(x,t,g,pan,None if small is None else small-7,None if big is None else big-5,name)   # con mucha reverberacion los sonidos reales dejan de reconocerse
su=lambda a,b,x:(lambda k:k*k*(3-2*k))(np.clip((np.asarray(x)-a)/(b-a),0,1))
def cubre(a,b,pts,x,r=.05,g=0,name='',**kw):   # ambiente estereo entre a y b; pts = [(segundo del video, volumen)]
    n=n_(b-a);x=rms(x,r)[:n];A(x*np.interp(a+np.arange(len(x))/SR,*zip(*pts))[:,None],a,g,name=name,**kw)
# ============ HERRAMIENTAS ============
G_=lambda n,lo=60:norm(filt(banco(n),lo))
SOP=G_('soplo');PKS=np.argmax(media(SOP**2,.06))/SR;ROC=G_('roce',150);GOLS=G_('golpe_sordo');PIE=G_('piedra_rota');TRI1=G_('trinquete',300);TRI2=G_('trinquete2',300);BAN=G_('bandera',150);MET=G_('metal1',200);MON=G_('coin3',300);PLA=G_('plastico',200);CAS=G_('casco',90)
NIEVE=[pico(G_(f'snowstep{i}',90),.03) for i in(1,2,3,4)];P_monte=golpes(esc('4-218304-A-25',lo=60),.3,.3,.06,.55);P_madera=golpes(esc('4-198962-B-25',lo=60),.35,.3)
CRU=norm(esc('2-91912-A-33',0,5,120,5200))      # madera vieja que cruje: suena igual que una cuerda tensa
def whoosh(t,dur,g,f0,f1,f2,pk=.5,bw=.8,pan=0,seed=0,name='',**kw):   # un soplo real; debajo, un barrido sintetizado que lo alarga
    k=float(np.clip(.8/dur,.42,1.7));A(norm(filt(ritmo(SOP,k),60,min(9000,f1*3.5))),t-PKS/k,g-1,pan,name=name,**({'big':-9}|kw));A(barrido(dur,[(0,f0),(dur*pk,f1),(dur,f2)],bw,[(0,0),(dur*pk*.6,.28),(dur*pk,1),(dur*(pk+(1-pk)*.4),.35),(dur,0)],seed),t-dur*pk,g-10,pan,**kw)
def golpe(t,g,f0=120,f1=40,dec=.32,ruido=900,name='golpe',boom=-7):
    A(sub(1.3,f0,f1,.06,dec,2.6,.45),t,g,name=name);x=filt(rr.standard_normal(n_(.5)),70,ruido)*np.exp(-tt(.5)/.09);A(norm(x),t,g-5,big=-10)
    if boom is not None:A(sonic('bd_boom',1.05),t-.004,g+boom,big=-16)
def latido(t,g,k=1.,name=''):A(sub(.3,85*k,37*k,.017,.1,1.38,.41),t,g,name=name);A(sub(.2,96*k,42*k,.017,.03,1.38,.41),t+.16,g-1.5)
def tela(t,dur,g,pan=0,f=1000,seed=0,name='',**kw):A(filt(barrido(dur,[(0,f*.7),(dur*.45,f*1.6),(dur,f*.6)],.85,[(0,0),(dur*.3,1),(dur*.55,.45),(dur*.7,.7),(dur,0)],900+seed),120),t,g,pan,name=name,**kw)
def aire(t,kind,dur,g,pan=0,name='',hp=420,sem=0,**kw):A(filt(respira(kind,dur,sem),hp),t,g,pan,name=name,**kw)   # respiracion real, sin el pecho para que sea solo aire
CAMP={}
def campanita(t,m,g,pan=0,d=1.6,name='',**kw):   # glockenspiel + campana tubular, y un poco de tono puro que los sostiene
    if (m,d) not in CAMP:
        f=nota(m);a=norm(orq([(0,[m],d*.85,112)],9,d).mean(1))+.6*norm(orq([(0,[m-12],d*.85,112)],14,d).mean(1));b=modal([f,2*f,3*f,4.02*f,5.4*f],[d*.6,d*.42,d*.26,d*.18,d*.1],[1,.55,.3,.2,.1],d,.12,m,.0012);n=min(len(a),len(b));CAMP[(m,d)]=norm(fade(a[:n]+.3*norm(b[:n]),.001,.25))
    AR(CAMP[(m,d)],t,g,pan,name=name,**({'big':-8}|kw))
def cruje(t,dur,g,pan=0,k=.8,s=0,name=''):   # la cuerda tensa cruje: madera real, mas grave y corta
    a=(3.40,2.90,3.52,2.42)[s%4];k=float(np.interp(k,[.6,1.3],[.80,1.12]));x=ritmo(CRU[n_(a):n_(a+dur*k+.05)],k);A(fade(norm(filt(x,140,4200)),dur*.12,dur*.45),t,g+3.5,pan,small=-14,name=name)
_c=[0]
def mano(t,g,pan=0,k=1.,cr=True,name=''):   # un guante que agarra la cuerda: roce corto, golpe seco y la cuerda que cede
    _c[0]+=1;i=_c[0];r=ritmo(ROC,(1.35+.12*(i%3))*k);A(fade(r[:n_(.16)],.012,.10),t-.035,g,pan,small=-16,name=name);A(filt(ritmo(GOLS,1.7*k),110,1500)[:n_(.16)],t-.006,g-3,pan);A(sub(.10,190,95,.015,.03,1.4,.5),t,g-9,pan)
    if cr and i%2:cruje(t+.02,.20,g-9,pan,1.0,i)
def pie(t,g,pan=0,k=1.,name=''):   # la bota en la roca, con un poco de nieve
    _c[0]+=1;i=_c[0];A(fade(ritmo(P_monte[(i*5+3)%len(P_monte)],k*(1.02+.05*(i%3))),.004,.12),t-.06/k,g,pan,small=-15,name=name)
    if i%3==0:A(filt(NIEVE[i%4],250),t-.02,g-8,pan)
def trepa(a,b,u,g,pan=0,k=1.,pies=-3,cr=True,name=''):   # escucha la animacion: la mano agarra en u=.44 y el pie en u=.84
    q=np.arange(a,b,.001);v=np.array([u(z) for z in q])
    for d,f in((.44,'m'),(.84,'p')):
        for i in np.flatnonzero(np.diff(np.floor(v-d))>0):
            z=float(q[i]);gg=(g(z) if callable(g) else g)+rr.uniform(-1.2,.6);p=pan(z) if callable(pan) else pan
            if gg<-34:continue
            if f=='m':mano(z,gg,p,k,cr,name);name=''
            else:pie(z,gg+pies,p,k)
def viento(a,b,pts,g,f0=260,raf=1.6,alto=.8,s=0,r=.05,name=''):   # viento de montana, distinto en cada oido
    d=b-a+.05;cubre(a,b,pts,np.stack([brisa(d,60+s,f0,raf,alto),brisa(d,61+s,f0,raf,alto)],1),r,g,name)
def silba(t,dur,f0,f1,g,pan=0,s=0,name=''):   # el viento que chifla en las rocas
    A(barrido(dur,[(0,f0),(dur*.45,f1),(dur,f0*.8)],.16,[(0,0),(dur*.4,1),(dur*.7,.5),(dur,0)],70+s),t,g,pan,big=-12,name=name)
def faro(t,g,pan=0,k=1.,name=''):   # clic de la linterna y el foco que se enciende
    A(TRI1[:n_(.14)],t-.012,g,pan,small=-13,name=name);A(ritmo(TRI2,1.3*k)[:n_(.10)],t+.004,g-4,pan);u=tt(.5);A(np.sin(TAU*(118*k)*u)*(1+.5*np.sin(TAU*236*u))*np.exp(-u/.10),t,g-10,pan)
def chispea(t,dur,g,pan=0,s=0,name=''):   # la linterna que falla: zumbido y chispas electricas
    r=np.random.default_rng(s);u=tt(dur);on=np.repeat(r.random(int(dur*30)+2)>.55,n_(1/30))[:len(u)];y=np.sign(np.sin(TAU*100*u))*.25+filt(r.standard_normal(len(u)),2500,8000)*.8*(r.random(len(u))<.02).astype(float)*6;A(norm(filt(y*media(on.astype(float),.003),300,7000)),t,g,pan,small=-14,name=name)
def bip(t,m,g,d=.075,pan=0,name=''):   # el despertador digital: tono casi cuadrado
    u=tt(d);f=nota(m);y=np.sin(TAU*f*u)+.33*np.sin(TAU*3*f*u)+.16*np.sin(TAU*5*f*u);A(filt(y*np.interp(u,[0,.002,d-.006,d],[0,1,.92,0]),500,9000),t,g,pan,small=-13,name=name)
def cae(t,k,g,n,dur,s,pan=0,name=''):   # piedras que caen y se alejan
    r=np.random.default_rng(s)
    for i in range(n):z=dur*(i/n)**1.2+r.uniform(0,.04);A(filt(ritmo(P_monte[int(r.integers(len(P_monte)))],k*r.uniform(1.3,2.2)),200),t+z,g-14*z/dur+r.uniform(-3,1),pan+r.uniform(-.3,.3),big=-12,name=name if i==0 else '')
def roca(t,g,k=1.,pan=0,name=''):A(ritmo(PIE,k),t-.02,g,pan,big=-12,name=name)
# ============ 1. LOS CINCO AL PIE DE LA PARED ============
S0,S1,S2,S3,S4,S5=(E[k] for k in('salida','orden','motiv','talent','ego','caida'));RIT=dict(M=2.9,E=2.0,T=1.6,D=1,F=.72);PH=dict(M=0,E=.35,T=.2,D=0,F=.5);PAN=dict(M=-.45,T=-.2,E=0,F=.25,D=.45)
viento(0,S5+.2,[(0,.75),(S0-.1,.95),(S0+.1,.6),(S2+.6,.6),(S2+.9,1.5),(S2+2.0,1.2),(S3-.1,1.0),(S3+.2,.5),(S4,.6),(X['corta'],.7),(S5+.2,.6)],0,250,1.5,.75,0,.05,'viento de montaña')
silba(.2,1.7,620,880,-17,.3,1,'el viento chifla en las rocas')
for i,(q,k) in enumerate(zip(X['lamp'],'MTEFD')):faro(q,-9.5-.4*i,PAN[k],1+.07*i,'se enciende un faro (x5)' if i==0 else '')
bip(X['cinco'],98,-13,.09,0,'el reloj marca las 5:00');bip(X['cinco']+1/7,98,-14.5,.09);A(ritmo(TRI2,.8)[:n_(.12)],X['cinco'],-15)
for i,k in enumerate('MTEFD'):tela(S0-.52+.02*i,.34,-19,PAN[k],700+90*i,i,'se agachan' if i==0 else '')
aire(S0-.50,'in',.42,-17,0,'toman aire',sem=2,small=-12)
golpe(S0,-9,130,45,.3,900,'arrancan',-8);whoosh(S0+.10,.6,-9,240,1300,500,.35,.9,0,3,'saltan a la cuerda')
for i,k in enumerate('MTEFD'):A(NIEVE[i%4],S0+.01+.018*i,-10,PAN[k],small=-14);mano(S0+.30+.025*i,-10,PAN[k],.92+.05*i)
for k in 'MTEDF':trepa(S0+.45,S1,lambda t,k=k:RIT[k]*(t-P(0))/B+PH[k],lambda t:-12-1*su(S0+1,S1,t),PAN[k]*.8,.94+.05*'MTEFD'.index(k),name='trepan los cinco' if k=='M' else '')
whoosh(S0+1.25,1.3,-14,180,700,300,.5,1.,0,4,'la camara gira y aparece el vacio')
# ============ 2. LA TABLA DE POSICIONES ============
VE=dict(M=(S1-.1,S1+.55),E=(S1+.3,S1+1.0),T=(S1+.7,S1+1.25),D=(S1+.95,S1+1.5),F=(S1+1.2,S2))
for k in 'METDF':
    a,b=VE[k];trepa(a,b,lambda t,k=k:RIT[k]*((t-P(4))/B)+PH[k]+6 if k!='F' else RIT[k]*min((t-P(4))/B,2.75)+PH[k]+6,(lambda t,a=a,b=b:-7-7*abs(2*(t-a)/(b-a)-1)**2) if k!='F' else -7.5,PAN[k]*.5)
for q,k in((S1+.28,0),(S1+.66,1),(S1+.98,2),(S1+1.28,3)):whoosh(q,.36,-14.5-.5*k,300,1500,500,.5,.9,-.3+.2*k,20+k,'la camara baja puesto por puesto' if k==0 else '')
q=P(4)+2.75*B;A(fade(ritmo(ROC,.85)[:n_(.34)],.01,.2),q-.03,-7.5,.1,small=-14,name='a FAITH se le va un pie');A(ritmo(P_monte[2%len(P_monte)],.8),q-.05,-2.5,.1,small=-14);cae(q+.03,1.1,-7,6,.6,5,.1);aire(q-.02,'in',.28,-13,.1,sem=1);cruje(q+.05,.4,-13,.1,.8,1)
# ============ 3. MOTIVATION ============
uM=lambda t:(lambda n:8+(2.9*n if n<1.6 else 2.9*1.6+.9*(1-(1-min(1,(n-1.6)/1.4))**2)))((t-P(8))/B)
trepa(S2,S2+1.75,uM,-6.5,-.1,.96);uD=lambda c,t0:(lambda t:(t-t0)/B+c);PD=lambda t:float(np.interp(t,[S2+1.0,S2+2.6,S2+4.2],[.75,.45,.6]))
trepa(S2+1.1,X['suelta'],uD(12,P(8)),lambda t:-8.5-5*abs(t-(S2+2.5))/2,PD,1.05,name='DISCIPLINE pasa: un paso por pulso')
whoosh(S2+.95,1.5,-8.5,220,900,380,.42,1.1,-.2,31,'le pega el viento');silba(S2+.7,2.2,700,1050,-16,-.3,2);A(ritmo(BAN,1.1)[:n_(.4)],S2+.95,-15,-.1);A(ritmo(BAN,1.25)[:n_(.35)],S2+1.35,-17,-.1)
for i in range(3):aire(S2+1.45+.55*i,'out' if i%2==0 else 'in',.42,-14.5,-.05,'se queda sin aire' if i==0 else '',sem=i)
cruje(S2+2.3,.6,-11,0,.7,1,'la cuerda cruje');aire(P(11)-.02,'out',.8,-10.5,0,'suspira',sem=0,small=-13)
A(PLA[:n_(.1)],X['suelta']-.02,-14);d=.78;x=barrido(d,[(0,900),(d*.6,2300),(d,1500)],.6,[(0,0),(.05,.8),(.45,1),(d,0)],33);A(filt(x,300),X['suelta'],-9.5,0,small=-13,name='se deja resbalar por la cuerda');x=np.concatenate([ROC,ROC[::-1],ROC]);A(fade(ritmo(x,1.2)[:n_(.6)],.03,.3),X['suelta'],-9);chispea(X['apaga']-.30,.28,-13,0,3);A(TRI1[:n_(.12)],X['apaga'],-7,name='se apaga su faro')
# ============ 4. TALENT ============
A(BAN[:n_(.3)],S3+.10,-14,.1);whoosh(S3+.32,.5,-13,260,1200,500,.5,.9,.1,41,'TALENT salta a la repisa con una mano');A(NIEVE[2],S3+.55,-5.5,-.1,small=-13,name='cae parado en la nieve');A(NIEVE[0],S3+.60,-9,0);A(sub(.3,130,60,.03,.08,1.8,.4),S3+.555,-10)
A(NIEVE[1],S3+.80,-9,-.2);tela(S3+.70,.4,-14,-.2,800,42);A(NIEVE[3],S3+.95,-10,-.3,name='se acuesta');aire(S3+1.05,'out',.7,-13.5,-.25,sem=1,small=-13)
trepa(S3+.1,S4,uD(20,P(16)),lambda t:-9-5*abs(t-(S3+1.3))/1.6,.45,1.05)
RON=norm(esc('3-151557-A-28',0,5,70,3500));RO2=norm(esc('2-52001-A-28',0,5,80,4000));ron=lambda t,g,pan,c=0,name='':A(fade(norm((RON[n_(1.45):n_(3.05)],RO2[n_(.0):n_(1.3)])[c]),.15,.3),t,g,pan,small=-14,name=name)
ron(S3+1.55,-10,-.25,0,'ronca');u=1.5;A(filt(barrido(u,[(0,2600),(u,1800)],.9,[(0,0),(.4,.7),(1.1,1),(u,0)],43),700)[:,None]*np.array([[.7,1.]]),X['nieve']-.25,-15,name='la nieve lo tapa')
chispea(X['apagaT']-.24,.24,-11,-.25,4);A(TRI1[:n_(.12)],X['apagaT'],-7,-.25,name='se apaga su faro')
# ============ 5. EGO CORTA LA CUERDA ============
trepa(S4,P(25),lambda t:.72*(t-P(21))/B+10,-8,.25,1.06,name='FAITH sube despacio')
RISA=esc('1-73123-A-26',0,5,150);A(fade(norm(ritmo(RISA[n_(0):n_(1.0)],.86)),.05,.3),S4+.35,-7,0,small=-13,name='EGO se burla');A(ritmo(BAN,.8)[:n_(.5)],S4+.3,-17,0);A(ritmo(BAN,.9)[:n_(.5)],S4+1.2,-18,0)
def navaja(t,g,name=''):A(ritmo(TRI1,1.1),t-.10,g-2,0,small=-13);A(modal([3150,4720,6340,8230],[.5,.38,.26,.16],[1,.7,.5,.3],.9,.35,7,.0016),t,g-5,.05,big=-10,name=name);A(barrido(.22,[(0,2600),(.16,7000),(.22,6000)],.6,[(0,0),(.12,1),(.22,0)],8),t-.12,g-6)
navaja(X['navaja'],-7,'saca la navaja');campanita(P(21)+3.62*B,98,-23,.1,.9);whoosh(P(21)+4.0*B,.4,-16,300,900,400,.5,.9,0,51)
for i in range(4):          # corta: ida y vuelta, cada vez mas fibras
    q=P(21)+(4.3+i/1.18/2)*B+.0;d=B/1.18/2
    x=barrido(d*.95,[(0,1500),(d*.5,2700),(d*.95,1700)],.7,[(0,0),(d*.4,1),(d*.95,0)],52+i)*(.72+.28*np.sign(np.sin(TAU*64*tt(d*.95))));A(filt(x,500),q,-9+.6*i,.1,small=-14,name='corta la cuerda' if i==0 else '');A(fade(ritmo(ROC,1.5)[:n_(d*.9)],.02,.1),q,-10+.5*i,.1);cruje(q+.03,.22,-13+i,.15,1.15,i)
for i in range(9):q=P(21)+(4.4+1.6*i/9)*B;u=tt(.05);A(norm(filt(np.random.default_rng(i).standard_normal(len(u))*np.exp(-u/.0035),900,8000)+.5*filt(np.random.default_rng(i+50).standard_normal(len(u))*np.exp(-u/.009),300,1200)),q,-8+.5*i,.12,small=-13,name='revientan las hebras' if i==0 else '')
q=X['corta'];x=filt(rr.standard_normal(n_(.05)),900,9000)*np.exp(-tt(.05)/.006);A(norm(x),q,-1,.1,big=-10,name='la cuerda se rompe');A(modal([240,410,690,1130],[.10,.07,.05,.03],[1,.8,.5,.3],.4,.6,9),q,-3,.1,small=-12);golpe(q,-10,150,50,.2,1400,'',None);whoosh(q+.16,.45,-8,2400,900,300,.25,.8,.1,56,'el latigazo de la cuerda');aire(q+.14,'in',.38,-10,.2,'FAITH se da cuenta',sem=1)
# ============ 6. LA CAIDA ============
R=E['repisa'];viento(S5,R+.05,[(S5,.9),(S5+.5,1.1),(S5+.7,.35),(S5+1.4,.4),(S5+1.8,1.5),(R-.35,1.9),(R-.02,.9),(R+.05,0)],3.5,420,2.4,1.,5,.05,'cae: el aire le pasa por la cara')
whoosh(S5+.30,.75,-7,300,1500,260,.45,1.,-.1,61,'pasa junto a DISCIPLINE');A(ritmo(BAN,1.2),S5+.25,-13,-.2);cruje(S5+.12,.4,-12,.2,.75,1,'DISCIPLINE se cuelga de una mano');tela(S5+.34,.5,-13,.15,900,62,'estira la mano')
for i,q in enumerate((S5+.62,S5+1.22)):latido(q,-7.5+i,1.05,'latido' if i==0 else '')
tela(X['falla']-.08,.3,-11,-.1,1500,63,'los dedos no llegan');whoosh(X['falla']+.55,1.2,-8,800,420,120,.3,1.1,-.1,64,'se lo traga la oscuridad');aire(X['falla']+.10,'in',.45,-10.5,.2,'no llega',sem=2,small=-12)
for i in range(6):A(ritmo(BAN,1.3+.08*i)[:n_(.25)],S5+1.55+.16*i,-13-1.6*i,-.15,big=-10)
# ============ 7. LA REPISA ============
golpe(R,-3.5,105,36,.42,500,'cae en la repisa',-6);A(NIEVE[2],R-.005,-3,0,big=-10,name='golpe en la nieve');A(ritmo(NIEVE[1],.7),R+.02,-6,-.1);A(ritmo(GOLS,.7),R,-6);A(CAS[:n_(.4)],R+.03,-13);x=barrido(1.6,[(0,2400),(1.6,900)],1.1,[(0,0),(.4,1),(.8,.6),(1.6,0)],71);A(x,R+.10,-16,0,name='la nieve vuelve a caer');A(ritmo(NIEVE[3],.9),R+.42,-15,-.3)
OR,LU,SA,AG=E['oracion'],E['luz'],E['salto'],E['agarra']
viento(R+.1,AG,[(R+.1,0),(R+1.0,.8),(OR,.7),(LU-.2,.55),(LU+1,.35),(SA,.35),(X['brinca'],.4),(AG-.3,.8),(AG,.5)],-3.5,190,.9,.35,9,.05,'viento lejano');silba(R+.5,2.4,430,560,-24,.4,3);silba(OR+1.2,2.4,390,520,-26,-.4,4)
chispea(R+.05,X['muere']-R-.05,-14,-.05,5,'su faro parpadea');A(TRI1[:n_(.12)],X['muere'],-8,-.05,name='se le apaga el faro');u=tt(.6);A(np.sin(TAU*np.cumsum(118*np.exp(-u/.3))/SR)*np.exp(-u/.16),X['muere'],-19)
aire(R+.75,'out',.8,-11,-.1,'respira con dolor',sem=0,small=-12);A(NIEVE[0],R+1.22,-11,-.25,small=-14,name='se apoya en las manos');A(NIEVE[1],R+1.50,-12,.1,small=-14);tela(R+1.3,.5,-15,0,700,72);aire(R+1.62,'in',.6,-13,-.1,sem=1);A(NIEVE[3],R+2.05,-10,-.05,small=-14,name='queda de rodillas');tela(R+1.95,.45,-16,0,600,73)
# ============ 8. GOD... I CAN'T SEE THE TOP. ============
tela(OR+.18,.4,-17,0,800,81,'junta las manos');A(GOLS[:n_(.15)],OR+.42,-22)
aire(OR+.40,'out',1.1,-12.5,-.12,'tiembla al respirar',sem=0,small=-12);aire(X['nover']-.32,'in',.55,-13.5,-.12,sem=1);aire(OR+2.0,'out',1.2,-13,-.12,sem=1,small=-12);aire(OR+3.45,'in',.5,-16,-.12,sem=2)
latido(OR+1.15,-14);latido(OR+2.35,-14.5)
# ============ 9. I CAN. ============
AR(brillo(3.9,[(0,10),(.8,46),(1.6,34),(3.9,12)],12),LU+.10,-20,big=-7,name='la cuerda de luz');AR(coro(4.2,[58,65,70,77],[(0,0),(.6,.7),(1.6,1),(3.4,.6),(4.2,0)],31),LU+.05,-22,big=-8)
x=barrido(1.35,[(0,3800),(1.35,900)],.8,[(0,0),(.4,.6),(1.2,1),(1.35,0)],91);A(x,LU+.05,-19,-.35,big=-8,name='baja desde el cielo');campanita(LU+1.35,77,-13,-.35,2.2,'la cuerda llega');campanita(LU+1.40,89,-18,-.3,2.);cruje(LU+1.40,.4,-19,-.35,.9,2)
aire(LU+.75,'in',.6,-12.5,.3,'la ve',sem=1,small=-12);tela(LU+1.10,.5,-16,.3,700,92,'se pone de pie');A(NIEVE[1],LU+1.42,-13,.3,small=-14);A(NIEVE[3],LU+2.0,-15,.3,small=-14)
# ============ 10. EL SALTO ============
for i,(q,g) in enumerate(((SA+.30,-10),(SA+.68,-9))):A(NIEVE[i*2],q,g,.1-.1*i,small=-14,name='camina hasta el borde' if i==0 else '')
cae(X['paso']+.68,1.2,-5,5,.7,6,-.1,'caen piedras al vacio');aire(SA+1.0,'in',.55,-11,0,'respira hondo',sem=1,small=-12);latido(SA+1.02,-11);latido(SA+1.38,-9.5)
tela(X['brinca']-.45,.35,-15,0,700,101,'se agacha');A(NIEVE[2],X['brinca'],-6,-.05,small=-13,name='salta');A(sub(.25,140,60,.03,.07,1.8,.4),X['brinca'],-9);whoosh(X['brinca']+.42,1.05,-8,200,1100,500,.6,1.,-.2,102,'en el aire');A(ritmo(BAN,1.),X['brinca']+.25,-15,-.2)
# ============ 11. EL AGARRE: VUELVE EL RITMO ============
S,EG,DI,MA,JU,CI,DE,PI_,NE=(E[k] for k in('sube','egocae','disc','manos','juntos','cima','despierta','pies','negro'))
golpe(AG,-4,125,40,.36,1100,'agarra la cuerda de luz',-6);mano(AG,-3,0,.85);mano(AG+.07,-5,0,.95);cruje(AG+.03,.6,-7,0,.62,1,'la cuerda aguanta');campanita(AG,86,-11,0,1.8,'las chispas de luz');campanita(AG+.03,93,-15,.1,1.6);AR(brillo(1.6,[(0,90),(.4,40),(1.6,4)],14),AG,-16,big=-9)
whoosh(AG+.55,1.2,-11,200,800,300,.45,1.,-.4,111,'se balancea');whoosh(AG+1.3,.9,-15,200,700,300,.5,1.,.3,112)
viento(AG,CI,[(AG,.5),(S-.1,.7),(S+.1,1.0),(S+.6,.8),(S+1.6,.8),(EG-.05,1.7),(EG+.02,.7),(EG+1.1,.8),(EG+1.4,1.3),(DI,1.2),(MA-.1,1.3),(MA+.1,.6),(JU,.7),(X['nubes'],1.1),(CI-.05,.9),(CI,.3)],-.5,300,1.7,.8,13,.05,'viento: sube rapido')
trepa(AG+1.2,S,lambda t:max(0,(t-V(0))/B-2)*2+2,-4,-.05,.95,name='trepa por la luz');trepa(S,EG,lambda t:((t-V(4))/B)*2+8,-4,-.15,.95)
whoosh(S+.05,.5,-11,300,1400,500,.4,1,0,113);ron(S+.62,-12,.3,0,'pasa a TALENT, que sigue dormido');whoosh(EG-.25,.8,-9.5,260,1700,700,.75,1.,0,114,'sube a toda velocidad')
AR(brillo(EG-S,[(0,14),(EG-S,20)],15),S,-25,big=-9)
# ============ 12. EGO SE CAE SOLO ============
A(fade(norm(ritmo(RISA[n_(0):n_(1.0)],.86)),.05,.3),EG+.10,-8,.1,small=-13,name='EGO celebra solo');A(ritmo(BAN,.8)[:n_(.5)],EG+.2,-15,.2);A(NIEVE[1],EG+.04,-13,0)
for i,q in enumerate((0,.10,.17,.23,.27)):A(ritmo(PIE,1.7+.15*i)[:n_(.12)],X['grieta']+q-.02,-9.5+.8*i,.1-.05*i,small=-13,name='se agrieta la cornisa' if i==0 else '')
q=X['rompe'];roca(q,-3.5,1.2,0,'se rompe la cornisa');roca(q+.09,-6.5,1.5,.2);A(filt(ritmo(PIE,.9),None,700),q,-9);golpe(q,-7,110,38,.35,900,'',-7);cae(q+.05,.8,-8,10,.6,7,0);A(fade(sonic('ambi_dark_woosh',1.6)[:n_(1.2)],.02,.7),q+.02,-14);whoosh(q+.32,.8,-9,900,500,160,.35,1.,0,121,'cae');A(ritmo(MON,1.),q+.26,-12,.1,big=-9,name='la corona queda en el aire');aire(q-.24,'in',.26,-11,0,'se asusta',sem=2)
# ============ 13. DISCIPLINE YA NO PUEDE ============
aire(DI+.12,'out',.5,-11.5,.1,'jadea',sem=0);aire(DI+.62,'in',.35,-13,.1,sem=1);aire(DI+1.15,'out',.5,-11.5,.1,sem=1);aire(DI+1.75,'in',.32,-13,.1,sem=2);cruje(DI+.3,.6,-12,.2,.7,0)
for q,g in((V(12.5),-9),(V(13.75),-7)):A(fade(ritmo(ROC,.95)[:n_(.30)],.01,.15),q-.02,g,.15,small=-14,name='se le resbalan las manos' if g<-8 else '');cruje(q+.05,.35,g-3,.2,.8,3);cae(q+.05,1.2,g-6,4,.4,int(q*10),.2)
silba(DI+.3,2.2,760,1150,-19,-.3,5)
q=X['resbalaD'];A(fade(ritmo(ROC,.8)[:n_(.36)],.008,.2),q-.02,-6,.1,small=-13,name='se suelta');aire(q+.04,'in',.34,-10,.1,sem=2);whoosh(q+.42,.55,-12,500,900,300,.7,1.,0,131);latido(q+.20,-9)
# ============ 14. I'VE GOT YOU. ============
q=X['atrapa'];A(ritmo(GOLS,1.25),q-.004,-4,0,small=-13,name='FAITH le agarra la mano');A(filt(rr.standard_normal(n_(.06)),500,5000)*np.exp(-tt(.06)/.010),q,-11,0,small=-12);golpe(q,-6,120,42,.34,900,'',-7);cruje(q+.04,.55,-9,-.1,.65,0);tela(q+.02,.4,-12,.1,900,141);campanita(q,86,-12,0,1.8,'chispas de luz');campanita(q+.03,81,-15,-.1,1.8);AR(brillo(1.8,[(0,70),(.5,30),(1.8,4)],16),q,-18,big=-9)
aire(X['yotengo']+.35,'out',.8,-13,.15,'respira aliviado',sem=0,small=-12);cruje(MA+1.4,.5,-16,-.1,.8,2)
# ============ 15. SUBEN JUNTOS ============
uj=lambda t:((t-V(20))/B)*1.5
trepa(JU,CI,lambda t:uj(t)+9,-7,-.2,1.05,name='suben los dos al mismo paso');trepa(JU,CI,lambda t:uj(t)+10,-7.5,.3,.95)
whoosh(X['nubes']+.1,1.5,-10,200,900,1600,.5,1.2,0,151,'cruzan las nubes');AR(brillo(CI-JU,[(0,8),(CI-JU,45)],17),JU,-22,big=-9);x=barrido(1.1,[(0,500),(1.05,3600),(1.1,3600)],1.2,[(0,0),(.7,.4),(1.06,1),(1.1,0)],152);A(x,CI-1.1,-15,name='la luz crece')
# ============ 16. LA CIMA... ============
golpe(CI,-6,120,40,.4,900,'la cima',-7);campanita(CI,89,-13,.1,2.4);campanita(CI+.02,81,-14,-.1,2.4);A(NIEVE[0],CI+.02,-13,-.3);A(NIEVE[2],CI+.10,-13,.3);A(sonic('drum_cymbal_soft',.95,300)[:n_(2.6)],CI-.004,-15,big=-12,name='platillo')
PAJ=lambda d:np.stack([bucle(esc('4-187769-B-14',.7,5,1400),d+.1)[:n_(d)],bucle(esc('4-223127-A-14',0,5,1400),d+.1)[:n_(d)]],1)
viento(CI,V(29),[(CI,.9),(CI+1.2,.7),(V(27),.5),(V(29),0)],-5,320,1.2,.7,17,.05,'aire limpio de la cima');cubre(CI+.6,NE,[(CI+.6,0),(CI+1.8,.8),(V(28),1),(DE,.8),(PI_,.9),(NE-.1,1),(NE,0)],PAJ(NE-CI-.6),.02,5,'pajaros del amanecer')
aire(CI+.45,'out',.8,-13,.1,'lo lograron',sem=0,small=-12)
# ...ERA LA COBIJA
q=V(26.7);whoosh(q+1.0,2.3,-8.5,1500,700,220,.45,1.2,0,161,'la camara se aleja: la montaña era la cobija');tela(q+.7,.9,-14,-.1,600,162,'la cobija');tela(q+1.5,.8,-17,.2,500,163)
for i in range(4):bip(X['alarma']+i/7,98,-9.5,.078,-.25,'suena el despertador: 5:00' if i==0 else '')
A(PLA[:n_(.12)],X['alarma']-.01,-20,-.25)
# ============ 17. ABRE LOS OJOS ============
golpe(DE,-10,110,42,.3,700,'abre los ojos',-9);aire(DE+.03,'in',.6,-10.5,0,sem=1,small=-12);tela(DE+.45,.8,-9,-.1,700,171,'se sienta: las sabanas',small=-13);tela(DE+.75,.6,-12,.2,1000,172);A(ritmo(BAN,.7)[:n_(.6)],DE+.55,-16,.1);cruje(DE+.70,.5,-18,-.1,1.1,1,'cruje la cama')
for i,(q,m,p) in enumerate(zip(X['saltan'],(74,77,81,86,89),(-.05,-.2,.25,.05,.35))):
    A(modal([nota(m+12),nota(m+12)*2.01],[.05,.03],[1,.3],.18,.3,i),q,-11,p,small=-12,name='aparecen los cinco en la cobija' if i==0 else '');campanita(q,m,-11.5,p,1.1);A(TRI1[:n_(.08)],q,-19,p);tela(q-.05,.16,-20,p,1300,180+i)
# ============ 18. LOS PIES EN EL PISO ============
q=X['pisa'];tela(PI_-.02,.32,-14,0,700,191,'saca los pies de la cama')
for i,z in enumerate((0,.035)):A(P_madera[(2*i+1)%len(P_madera)],q+z-.03,-4-2*i,-.1+.2*i,small=-13,name='los dos pies en el piso' if i==0 else '')
golpe(q,-7,115,40,.34,600,'',-7);cruje(q+.05,.4,-17,0,1.3,2)
aire(V(39),'in',.5,-13,0,sem=1);tela(V(39),.7,-12,0,650,192,'se pone de pie');cruje(V(39.1),.45,-17,0,1.2,3);A(P_madera[3%len(P_madera)],V(40.1)-.03,-13,.1,small=-14)
aire(V(40.4),'in',.85,-11.5,0,'se estira',sem=0,small=-12);tela(V(40.4),.6,-15,0,900,193);aire(V(42.2),'out',.9,-12,0,sem=1,small=-12);tela(V(42.1),.5,-15,0,800,194)
for i,(q,m,p) in enumerate(zip(X['nombres'],(74,77,81,86,89),(-.4,-.2,0,.2,.4))):campanita(q,m,-12,p,1.3,'las cinco voces' if i==0 else '');A(TRI1[:n_(.08)],q,-18,p)
# ============ 19. MANANA OTRA VEZ ============
golpe(NE,-7,110,34,.5,600,'negro: TOMORROW 4:59',-7);A(ritmo(TRI2,.8)[:n_(.12)],NE,-12);A(TRI1[:n_(.1)],NE+.02,-14)
viento(NE,FIN,[(NE,0),(NE+.6,.4),(FIN-.1,.75),(FIN,.75)],0,250,1.5,.75,19,.05)                     # vuelve el viento del principio: el video se repite sin que se note
# ============ MEZCLA ============
if __name__=='__main__':
    MD,out=sys.argv[1:3];os.makedirs(out,exist_ok=True);N=M.N;tm=np.arange(N)/SR
    def lee(f):x,sr=sf.read(f,always_2d=True);assert sr==SR;return x[:N] if len(x)>=N else np.pad(x,((0,N-len(x)),(0,0)))
    CUR=lambda P_:db(np.interp(tm,*zip(*P_)))[:,None]
    MUS,GAN=float(os.environ.get('MUS','10')),float(os.environ.get('GAN','-6.0'))
    mus=lee(MD+'/musica.wav')*db(MUS);rec=lee(MD+'/oracion.wav')*CUR([(0,4),(S5,4),(R,4.5),(LU,4.5),(LU+.3,4),(SA,4),(AG,4),(CI-.1,0),(CI,4),(V(27),4),(V(32),4),(FIN,4)]);fx=filt(M.out(),38)
    # con ritmo manda la cancion y los efectos van detras; sin ritmo, los efectos pasan al frente
    AUT=[(0,2.5),(S0-.02,2.5),(S0,3),(S1,5),(S2,4.5),(X['suelta']-.02,4),(X['suelta'],3.5),(X['apaga']+.05,3.5),(S3,4),(S4,4.5),(P(25),4),(X['corta']-.02,4),(X['corta'],4),(S5,2.5),(R-.5,2),(R,1.5),(R+.6,3),(OR,5),(LU,5),(SA,4),(AG-.02,3.5),(AG,2),(AG+.6,4),(S,5.5),(EG,3.5),(X['rompe'],2),(DI,5),(X['resbalaD']-.02,4),(X['resbalaD'],3),(MA-.02,3),(MA,2),(MA+.6,4),(JU,6),(CI-.05,5),(CI,2.5),(V(27),5),(X['alarma']-.05,4),(X['alarma'],1),(DE-.02,1),(DE,3),(DE+.5,4.5),(PI_,4),(X['pisa'],2.5),(V(39),4.5),(V(43),4),(NE-.02,3),(NE,0),(FIN,2)]
    fx*=CUR(AUT);hu=np.ones(N)
    for q,b,h in((S0,.06,.12),(AG,.075,.10),(MA,.05,.12),(CI,.05,.15),(DE,.035,.15),(NE,.05,.12)):i,j=n_(q-b),n_(q)-n_(.004);hu[i-n_(.03):i]=np.linspace(1,h,n_(.03));hu[i:j]=h          # un parpadeo de silencio justo antes de cada golpe grande
    fx=fx*hu[:,None];fin=np.ones(N);a=n_(FIN-.04);fin[a:]=np.linspace(1,.0,N-a);fx*=fin[:,None]
    e=np.sqrt(media((fx**2).mean(1),.03));g=media(1-.12*np.clip((e-.12)/.18,0,1),.06)   # la musica cede un poco cuando suena un efecto importante
    todo=(mus*g[:,None]+rec)*fin[:,None];mx=todo+fx;ga=db(GAN)
    if os.environ.get('PARTES'):
        for n,y in(('musica',todo*ga),('efectos',fx*ga)):sf.write(out+f'/parte_{n}.wav',y,SR,subtype='FLOAT')
    sf.write(out+'/mezcla.wav',limitar(mx*ga),SR,subtype='PCM_24');sf.write(out+'/solo_efectos.wav',limitar(fx*ga),SR,subtype='PCM_24')
    open(out+'/hoja_de_efectos.txt','w').write('\n'.join(f'{t:6.2f}s  {n}' for t,n,_ in sorted(M.log)))
