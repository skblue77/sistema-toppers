"""Efectos y mezcla de LA POLILLA.  python polilla_efectos.py carpeta_con_musica_y_voz salida"""
import sys,os,numpy as np,soundfile as sf
import sonidos as so
so.TUN=-.05;so.TRAS=0        # la cancion esta en Mi menor, 5 centesimos por debajo de La 440
from sonidos import *
from scipy.signal import resample_poly
FIN=45.667;CORTE=33.3;AMOR=34.93;BX,BY,RO=540,790,286
M=Mezcla(FIN);A=M.add;B=lambda n,**k:norm(banco(n,**k));rg=np.random.default_rng(5)
def curva(t,p):p=np.array(p,float);return np.interp(t,p[:,0],p[:,1])
def cubre(a,b,p,x,g,nombre='',pan=None):   # ambiente con curva de volumen (y paneo opcional)
    n=min(n_(b-a),len(x));t=a+np.arange(n)/SR;x=x[:n] if x.ndim>1 else np.repeat(x[:n,None],2,1);y=x*curva(t,p)[:,None]
    if pan is not None:q=np.clip(pan(t),-1,1);y=y*np.stack([np.minimum(1,1-q*.75),np.minimum(1,1+q*.75)],1)
    A(y,a,g,name=nombre)
def aire(t,d,g,f0=500,f1=2600,pan=0,s=0,nombre='',pk=.6,bw=.9):A(barrido(d,[(0,f0),(d*pk,f1),(d,f0*1.2)],bw,[(0,0),(d*pk,1),(d,0)],s),t-d*pk,g,pan,small=-14,name=nombre)
def pop(t,g=-15,k=1.,nombre=''):d=.09;q=tt(d);f=(420+520*np.minimum(1,q/.035))*k;A(fade(np.sin(TAU*np.cumsum(f)/SR)*np.exp(-q/.026),.002,.02),t,g,small=-16,name=nombre)
def camp(t,m,g,pan=0,d=.7,nombre=''):   # campanita afinada con la cancion
    f=nota(m);A(modal([f,f*2.0,f*3.01,f*5.4],[d,d*.5,d*.25,d*.08],[1,.35,.18,.12],d*3,.10,int(m)),t,g,pan,small=-12,big=-14,name=nombre)
def vidrio(t,g,k=1.,s=0,pan=0,nombre=''):   # toque en la bombilla: vidrio fino + cuerpo
    A(modal(np.array([2140,3380,4870,6450,8100])*k,[.075,.05,.032,.02,.012],[1,.75,.5,.35,.2],.45,.6,s),t,g,pan,small=-13,name=nombre);A(sub(.16,210,120,.02,.05,1.6,.3),t,g-3,pan)
def crac(t,g,s=0,nombre=''):   # el corazon que se parte
    q=np.random.default_rng(s);y=np.zeros(n_(.5))
    for i,z in enumerate(np.r_[0,np.sort(q.uniform(.012,.20,9))]):
        e=filt(q.standard_normal(n_(.05)),900,7000)*np.exp(-tt(.05)/q.uniform(.002,.009))*(1 if i==0 else q.uniform(.15,.6));k=n_(z);y[k:k+len(e)]+=e
    A(norm(y),t,g,small=-12,name=nombre);A(sub(.5,150,52,.05,.16,2.2,.4),t,g+1);A(modal([1310,1975,2790],[.12,.08,.05],[1,.6,.4],.4,.3,s),t+.02,g-8,big=-10)
def tic(t,g,k=1.,pan=0):A(modal([1850*k,3100*k,5200*k],[.012,.008,.004],[1,.5,.3],.05,.5,int(t*97)),t,g,pan)
# ----------- ambientes -----------
GRI=lambda d,s=0:np.stack([bucle(esc('4-195707-A-13',(0,1.5)[c],5,900),d+.1)[:n_(d)] for c in(0,1)],1);GRI_=rms(GRI(27),.06)
cubre(0,27,[(0,.8),(2.2,.8),(2.35,1.35),(4.0,1.35),(4.1,.12),(6.9,.12),(7.1,.7),(10.8,.7),(11.2,.8),(16.6,.8),(17.2,.45),(21.2,.45),(21.3,.7),(23.7,.6),(23.9,.25),(26.9,.2),(27,0)],GRI_,-9,'grillos de la noche')
ZUM=lambda d:sum(a*np.sin(TAU*f*tt(d)+f) for f,a in((nota(40),.5),(nota(52),1),(nota(59),.35),(nota(64),.5),(nota(76),.18)))*(1+.12*np.sin(TAU*7*tt(d)))
cubre(0,2.32,[(0,.8),(2.32,.8)],norm(ZUM(2.32)),-27,'zumbido del foco');cubre(16.72,21.2,[(16.72,0),(16.78,1.5),(17.3,.8),(21.2,1)],norm(ZUM(4.48)),-25,'el foco queda prendido');cubre(23.75,26.95,[(23.75,.7),(26.9,.7),(26.95,0)],norm(ZUM(3.2)),-28)
# ----------- la polilla: aleteo real (grabacion) + golpe de ala grave a la velocidad del dibujo -----------
PO=norm(bucle(banco('q_polilla'),24));
def alas(a,b,f,g,p,pan=None,nombre=''):
    n=n_(b-a);t=np.arange(n)/SR;fr=f(a+t) if callable(f) else np.full(n,f);ph=np.cumsum(fr)/SR;w=np.maximum(0,np.sin(TAU*ph))**2
    r=filt(np.random.default_rng(int(a*10)).standard_normal(n),140,900);x=norm(r*w)*.75+norm(PO[n_(a*.5):n_(a*.5)+n])*(.35+.65*w)*.8;cubre(a,b,p,norm(x),g,nombre,pan)
alas(0,2.32,7.4,-17,[(0,1),(1.5,1),(1.7,.6),(2.32,.6)],lambda t:-.35+0*t,'aleteo de la polilla');alas(2.32,4.05,7.6,-19,[(2.32,.4),(3.4,1),(4.05,1)],lambda t:-1+1.2*(t-2.3)/1.2)
alas(7.0,10.85,6.6,-19,[(7,.8),(10.85,.8)],lambda t:-.25+0*t);alas(10.85,16.9,lambda t:6.8+2.2*((t>13.3)&(t<15)),-18,[(10.85,.8),(13.3,.8),(13.7,1.2),(15,.8),(16.9,.9)],lambda t:.2*np.sin(t*1.3))
OA=lambda t:np.interp(t,[17,18.55,19.4,20.3,21.2],[0,np.pi,2*np.pi,3.6*np.pi,5.6*np.pi])
alas(16.9,21.2,8.6,-15,[(16.9,1),(19.3,1.1),(21.15,1.4),(21.2,0)],lambda t:.9*np.sin(OA(t)),'la polilla da vueltas de un oido al otro')
for i,(z,k) in enumerate(((19.35,.62),(19.7,1.3),(20.05,1.5),(20.3,.7))):alas(z,21.2,9+i,-21,[(z,0),(z+.25,1),(21.2,1)],lambda t,k=k,i=i:k*.8*np.sin(t*(3+i)+i))
alas(21.2,23.75,5.2,-20,[(21.2,.8),(23.75,.6)],lambda t:-.1+0*t)
# ----------- 1 gancho -----------
A(sub(.5,120,46,.06,.18,2.,.4),0,-12,name='arranque');vidrio(.36,-8,1,1,-.1,'toc contra el foco');vidrio(.98,-9,1.06,2,-.1,'toc otra vez');aire(.36,.3,-20,500,1700,-.2,1);aire(.98,.3,-20,500,1900,-.2,2);crac(1.52,-9,3,'se rompe el corazon')
# ----------- 2 cientificos -----------
aire(2.32,.42,-11,400,3000,.3,4,'barrido');pop(2.42,-17,1.1,'cartel COSTA RICA');aire(4.02,.62,-13,300,3600,0,5,'la camara se mete en el lente',.85)
C=banco('q_camara');A(norm(C[n_(.42):n_(.9)]),4.05,-9,small=-14,name='clic de camara');A(norm(C[n_(.13):n_(.33)]),4.30,-21,name='pip REC')
t=tt(1.1);f=520*np.exp(-t/.33)+58;A(fade(np.tanh(1.6*np.sin(TAU*np.cumsum(f)/SR))*np.exp(-t/.42),.004,.2),4.05,-14,big=-12,name='el tiempo se frena')
for z in(4.7,5.55,6.35):A(barrido(.8,[(0,90),(.3,260),(.8,80)],.8,[(0,0),(.3,1),(.8,0)],int(z*9)),z-.3,-15,0,big=-12,name='ala en camara lenta' if z==4.7 else '')
aire(6.5,.45,-19,300,1200,0,8);camp(6.66,83,-19,.2,.5,'lagrima');camp(6.86,79,-20,.2,.7)
# ----------- 4 millones de años -----------
aire(6.98,.42,-12,400,3000,-.2,9,'barrido')
A(barrido(3.0,[(0,240),(1.2,900),(3,300)],1.1,[(0,.2),(1.1,1),(2.4,.5),(3,0)],10),7.3,-19,name='pasan los años')
def ANO(t):return np.interp(t,[7.35,8.3,8.85,9.6,9.8],[150,72,5,1,0])
u=None;q=0
for z in np.arange(7.35,9.82,1/30):
    v=round(float(ANO(z)))
    if v!=u and z-q>.055:tic(z,-23,1+.35*(150-v)/150,.1);q=z
    u=v
r=np.random.default_rng(3);t=tt(1.2);f=74+22*np.sin(np.pi*np.minimum(1,t/.9))-20*t;gr=np.sin(TAU*np.cumsum(f)/SR)+.7*np.sin(TAU*np.cumsum(f*2.02)/SR)+.5*np.sin(TAU*np.cumsum(f*3.03)/SR);gr=np.tanh(2.5*gr*(1+.5*filt(r.standard_normal(len(t)),18,45)*6));gr=filt(gr,70,1100)*np.interp(t,[0,.15,.7,1.2],[0,1,.7,0]);A(norm(gr),7.45,-17,-.5,big=-8,name='dinosaurio')
for z in(7.3,7.92,8.54):A(sub(.35,85,38,.05,.12,2.,.5),z,-17,-.5)
A(sub(.6,110,44,.06,.2,2.,.4),9.8,-14);[camp(9.8+.05*i,m,-15-i,.1*i,.9,'HOY' if i==0 else '') for i,m in enumerate((64,71,76))];A(brillo(1.0,[(0,14),(.6,8),(1,0)],4,nota(88),(0,3,5,7,10,12)),9.85,-23,big=-14)
# ----------- 5 de espaldas a la luz -----------
A(coro(3.0,(52,59,64),[(0,0),(.9,1),(2.2,.8),(3,0)],3,1600),10.8,-25,big=-12,name='luz del cielo');aire(12.1,.55,-17,350,1500,-.1,11,'se da vuelta')
A(brisa(1.9,12,420,3,1.2)*env(1.9,[(0,0),(.35,1),(1.1,.9),(1.9,0)]),13.2,-12,name='rafaga de viento');aire(13.5,.6,-15,300,1900,.4,13);aire(14.55,.4,-18,500,2300,0,14)
pop(14.74,-14,1.2);camp(14.76,76,-14,0,.6,'ARRIBA');camp(14.86,83,-15,0,.8)
# ----------- aparece el foco -----------
t=tt(.36);f=1500-2100*t;A(fade(np.sin(TAU*np.cumsum(f)/SR),.02,.03)*np.linspace(.3,1,len(t)),16.12,-24,name='cae el foco');aire(16.42,.42,-14,1800,500,0,15,'',.9);A(cadena(.25,5,4,.1),16.44,-18,small=-14);A(sub(.25,140,70,.03,.08,2.,.4),16.45,-12)
A(B('q_prende'),16.66,-7,small=-12,name='clic: se prende');A(modal([nota(88),nota(95),nota(100)],[.5,.35,.2],[1,.5,.3],1.4,0,7),16.74,-19,big=-10);aire(16.85,.5,-17,400,1900,0,16)
# ----------- vueltas -----------
for z,p in((17.45,.6),(18.25,.4),(18.95,-.6),(19.55,.6),(19.95,-.6),(20.3,.6),(20.6,-.6),(20.85,.6),(21.08,-.6)):aire(z,.42 if z<19.5 else .3,-16+min(3,(z-17.4)*.9),350,1100+260*(z-17),p,int(z*7),'vuelta' if z==17.45 else '')
pop(17.26,-18,1.2);pop(17.92,-17,.9,'¿EL CIELO?');camp(17.95,71,-20);camp(18.07,70,-20)
pop(19.24,-17,1.)
q=0;u=None
for z in np.arange(19.42,20.72,1/30):
    v=int(1+98*min(1,(z-19.42)/1.28)**1.6)
    if v!=u and z-q>.06:tic(z,-20,1.1+.5*(z-19.42),0);q=z
    u=v
A(sub(.35,170,70,.04,.1,2.,.4),20.72,-13,name='+99');pop(20.72,-15,1.3)
A(barrido(1.9,[(0,300),(1.9,3400)],.8,[(0,0),(1.5,.6),(1.88,1),(1.9,0)],20,.3),19.3,-20,name='se acelera')
# ----------- 8 no es amor -----------
A(sub(.6,100,40,.07,.22,2.,.4),21.2,-13,name='corte');pop(21.44,-17,.9);crac(21.98,-7,6,'no es amor')
pop(22.52,-16,1.1)
for i in range(16):tic(22.56+.05*i+.0035*i*i,-21+rg.uniform(-2,1),.8+.1*(i%2),.3)
A(modal([610,1530],[.05,.03],[1,.4],.2,.2,3),22.5,-22,.3,name='brujula sin norte');t=tt(1.0);A(fade(np.sin(TAU*np.cumsum(nota(71)*(1-.05*t+.02*np.sin(TAU*5.5*t)))/SR)*np.exp(-t/.5),.05,.3),23.0,-25,big=-10)
# ----------- 9 igual que tu -----------
aire(23.75,.5,-12,300,2600,0,21,'tu, dando vueltas')
OB=lambda t:(t-23.75)*4.0
for i in range(11):
    z=23.84+.14*i;p=.6*np.sin(OB(z));A(toque(i),z,-15,p,small=-14,name='corriendo' if i==0 else '');A(sub(.12,130,70,.02,.035,1.5,.3),z,-18,p)
for i,m in enumerate((76,79,83,86)):camp(24.38+.09*i,m,-21-i,.5-.2*i,.3)
# ----------- 10 no la amabas tanto -----------
A(sub(.5,95,42,.06,.18,2.,.4),25.35,-13);pop(25.52,-15,.85)
for z in(25.75,26.02):A(sub(.18,90,55,.03,.06,1.8,.5),z,-12,name='latido' if z<26 else '');A(sub(.16,78,48,.03,.05,1.8,.5),z+.11,-15)
t=tt(.55);f=np.interp(t,[0,.12,.5,.55],[880,820,190,150])*(1+.05*np.sin(TAU*17*t));y=np.sin(TAU*np.cumsum(f)/SR)+.4*np.sin(TAU*2*np.cumsum(f)/SR);A(fade(y*np.interp(t,[0,.05,.45,.55],[0,1,.6,0]),.01,.05)+.25*barrido(.55,[(0,3800),(.55,1200)],.7,[(0,.8),(.4,.6),(.55,0)],22),26.24,-20,small=-14,name='el corazon se desinfla');pop(26.76,-20,.6)
# ----------- 11 a oscuras -----------
LLU=np.stack([bucle(esc(c,0,5,250,7500),5.0)[:n_(4.6)] for c in('5-193339-A-10','4-181286-A-10')],1);cubre(26.95,31.55,[(26.95,0),(27.05,1),(28.9,1),(29.2,.7),(31,.6),(31.3,0)],rms(LLU,.08),-7,'lluvia en la ventana')
A(sub(.9,82,36,.1,.35,1.8,.5),26.95,-13,big=-12,name='a oscuras')
vb=lambda d:filt(np.sign(np.sin(TAU*158*tt(d))),90,900)*env(d,[(0,0),(.02,1),(d-.04,1),(d,0)]);A(norm(vb(.17)),28.98,-20);A(norm(vb(.14)),29.19,-21)
camp(29.02,88,-12,0,.35,'mensaje de ella');camp(29.13,83,-13,0,.7)
for i in range(11):A(toque(30+i),29.16+.055*i,-27+rg.uniform(-2,2),.1)
A(coro(2.0,(64,71,76),[(0,0),(.35,1),(1.4,.7),(2,0)],8,2200),29.0,-24,big=-12,name='ella brilla')
# ----------- 13 el cielo que era un foco -----------
aire(31.0,.5,-13,300,2300,0,31,'dentro del ojo');A(barrido(2.3,[(0,180),(2.3,2600)],1.1,[(0,.1),(1.6,.5),(2.26,1),(2.3,0)],32),31.0,-16,name='crece con el redoble')
aire(31.92,.5,-15,400,1800,0,33)
PAT=(1,0,0,1,1,0,1,0,0,1);t=tt(.94);on=np.array([PAT[min(9,int(z*30))] if z<.32 else 1 for z in t],float);on=media(on,.004);z=(np.sign(np.sin(TAU*100*t))*.5+filt(np.random.default_rng(4).standard_normal(len(t)),1500,8000)*.5)*on*np.interp(t,[0,.34,.5,.92,.94],[1,1,.22,.22,0]);A(norm(filt(z,90,9000)),32.4,-17,name='la luna parpadea: era un foco')
for k in(32.4,32.5,32.6,32.7):A(modal([3900,6200],[.02,.012],[1,.5],.1,.6,int(k*10)),k,-17)
A(B('q_apaga'),33.255,-2.5,small=-9,big=-16,name='clic: se apaga');A(sub(.7,95,34,.08,.26,2.,.4),33.3,-9,big=-14)
for z in(33.52,33.68,33.79):A(modal([5200*rg.uniform(.9,1.1),7400],[.02,.012],[1,.5],.1,.3,int(z*50)),z,-27,rg.uniform(-.3,.3))
# ----------- clip: solo un refuerzo, manda la cancion -----------
A(barrido(.75,[(0,250),(.72,3200),(.75,3200)],1.2,[(0,0),(.70,1),(.75,0)],41),AMOR-.75,-15,name='sale el rayo');A(sub(1.3,120,34,.09,.45,2.2,.4),AMOR,-7,name='AMOR');A(barrido(2.0,[(0,900),(2,200)],1.4,[(0,1),(.4,.5),(2,0)],42),AMOR,-17)
# ----------- mezcla -----------
if __name__=='__main__':
    D,out=sys.argv[1:3];os.makedirs(out,exist_ok=True);N=M.N;t=np.arange(N)/SR;E=lambda k,d:float(os.environ.get(k,d))
    def lee(f):
        x,sr=sf.read(D+'/'+f,always_2d=True);x=resample_poly(x,147,160,axis=0) if sr==48000 else x;x=np.repeat(x,2,1) if x.shape[1]==1 else x;return np.pad(x,((0,max(0,N-len(x))),(0,0)))[:N]
    voz=lee('voz.wav')*db(E('VOZ',-2.5));mus=lee('musica.wav')*db(E('MUS',-6.3));fx=filt(M.out(),35)*db(E('EFX',.8))
    e=np.sqrt(media((voz**2).mean(1),.05));h=np.clip(e/.03,0,1);from scipy.ndimage import maximum_filter1d,uniform_filter1d
    q=h[::441];q=maximum_filter1d(q,31);q=uniform_filter1d(q,21);h=np.interp(np.arange(N),np.arange(len(q))*441,q)     # la musica baja cuando habla y vuelve sola en las pausas
    SUBE=E('SUBE',3.5);mus*=db(np.interp(t,[0,.1,33.3,33.9,34.8,34.92,45.0,45.62,45.667],[SUBE,SUBE,SUBE,SUBE+2,SUBE+5,E('CLIP',11),E('CLIP',11),E('CLIP',11)-26,-60]))[:,None]*db(-SUBE*h)[:,None]
    fx*=db(-E('BAJA',3)*h)[:,None]
    sf.write(out+'/p_voz.wav',voz,SR,subtype='FLOAT');sf.write(out+'/p_mus.wav',mus,SR,subtype='FLOAT');sf.write(out+'/p_fx.wav',fx,SR,subtype='FLOAT')
    g=db(E('GAN',.1));sf.write(out+'/mezcla.wav',limitar((voz+mus+fx)*g),SR,subtype='PCM_24')
    y=(voz+fx)*g*db(2);y[n_(FIN-.05):]*=np.linspace(1,0,N-n_(FIN-.05))[:,None];sf.write(out+'/sin_cancion.wav',limitar(y),SR,subtype='PCM_24')
    open(out+'/hoja_de_efectos.txt','w').write('\n'.join(f'{a:6.2f}s  {n}' for a,n,_ in sorted(M.log)));print(len(M.log),'efectos con nombre')
