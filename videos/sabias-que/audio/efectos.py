"""Caja de efectos y mezcla que comparten los videos de la serie. Cada <video>_efectos.py coloca sus sonidos y llama a clip_final() y mezclar()."""
import sys,os,numpy as np,soundfile as sf
import sonidos as so
so.TUN=-.05;so.TRAS=0        # la cancion esta en Mi menor, 5 centesimos por debajo de La 440
from sonidos import *
from scipy.signal import resample_poly
from guiones import CORTOS
V_=os.path.basename(sys.argv[0]).split('_')[0];CORTO=V_ in CORTOS;DES=10.781 if CORTO else 0     # los cortos (30 s) llevan el final 10.781 s antes
FIN=30. if CORTO else 45.667;CORTE=33.3-DES;AMOR=34.93-DES
M=Mezcla(FIN);A=M.add;B=lambda n,**k:norm(banco(n,**k));rg=np.random.default_rng(5)
_f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../motor/voz_'+V_+'.js')      # reloj: hora vieja -> hora nueva
if os.path.exists(_f) and 'MAPA=' in open(_f).read():
    import json;_m=np.array(json.loads(open(_f).read().split('MAPA=')[1].split(';')[0]));M.reloj=lambda t:np.interp(t,_m[:,1],_m[:,0])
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
def clip_final():   # solo un refuerzo: en el clip manda la cancion
    A(barrido(.75,[(0,250),(.72,3200),(.75,3200)],1.2,[(0,0),(.70,1),(.75,0)],41),AMOR-.75,-15,name='sale el rayo');A(sub(1.3,120,34,.09,.45,2.2,.4),AMOR,-7,name='AMOR');A(barrido(2.0,[(0,900),(2,200)],1.4,[(0,1),(.4,.5),(2,0)],42),AMOR,-17)
def mezclar(sube=None,respiro=()):   # respiro=[(desde,hasta,dB)]: la cancion se aparta un momento para una frase clave. Uso: python <video>_efectos.py carpeta_con_musica_y_voz salida; sube = segundo en que la cancion deja de ir suave de fondo y llega a su volumen normal (tanda de Ano Nuevo)
    D,out=sys.argv[1:3];os.makedirs(out,exist_ok=True);N=M.N;t=np.arange(N)/SR;E=lambda k,d:float(os.environ.get(k,d))
    def lee(f):
        x,sr=sf.read(D+'/'+f,always_2d=True);x=resample_poly(x,147,160,axis=0) if sr==48000 else x;x=np.repeat(x,2,1) if x.shape[1]==1 else x;return np.pad(x,((0,max(0,N-len(x))),(0,0)))[:N]
    voz=lee('voz.wav')*db(E('VOZ',1.0));mus=lee('musica.wav')*db(E('MUS',-8.5));fx=filt(M.out(),35)*db(E('EFX',.8))
    e=np.sqrt(media((voz**2).mean(1),.05));h=np.clip(e/.03,0,1);from scipy.ndimage import maximum_filter1d,uniform_filter1d
    q=h[::441];q=maximum_filter1d(q,31);q=uniform_filter1d(q,21);h=np.interp(np.arange(N),np.arange(len(q))*441,q)     # la musica baja cuando habla y vuelve sola en las pausas
    SUBE=E('SUBE',6);CB=[(0,SUBE),(.1,SUBE),(CORTE,SUBE),(CORTE+.6,SUBE+2)]
    if CORTO:z=float(np.flatnonzero(e>.008)[-1]/SR);CB=[(0,SUBE),(z+.1,SUBE),(z+.8,SUBE+4),(CORTE,SUBE+4),(CORTE+.6,SUBE+4)]     # en los cortos la escena sin voz va llevada por la cancion
    DU=np.full(N,float(SUBE))
    if sube is not None:   # suave desde el principio y, cuando empieza a hablar de la persona, sube en segundo y medio y ya no se esconde tanto
        S0,S1=E('SUAVE',-.5),sube+E('RAMPA',1.5);CB=[(0,S0),(sube,S0),(S1,SUBE)]+[q for q in CB if q[0]>S1];DU=np.interp(t,[0,sube,S1],[E('BAJO0',2.),E('BAJO0',2.),E('BAJO1',3.5)])
    ta,va=zip(*CB);mus*=db(np.interp(t,[*ta,CORTE+1.5,CORTE+1.62]+([29.5,29.95,30.] if CORTO else [45.0,45.62,45.667]),[*va,SUBE+5,E('CLIP',12.5),E('CLIP',12.5),E('CLIP',12.5)-26,-60]))[:,None]*db(-DU*h)[:,None]
    for a,b,d in respiro:mus*=db(-d*np.interp(t,[a-.25,a,b,b+.4],[0,1,1,0]))[:,None]
    fx*=db(-E('BAJA',4.5)*h)[:,None]
    hu=(h*E('HUECO',.55))[:,None];mus-=filt(mus,900,5500)*hu;fx-=filt(fx,900,5500)*hu*.6      # en vez de forzar la voz, se le abre sitio donde se entienden las palabras
    sf.write(out+'/p_voz.wav',voz,SR,subtype='FLOAT');sf.write(out+'/p_mus.wav',mus,SR,subtype='FLOAT');sf.write(out+'/p_fx.wav',fx,SR,subtype='FLOAT')
    g=db(E('GAN',.1));sf.write(out+'/mezcla.wav',limitar((voz+mus+fx)*g),SR,subtype='PCM_24')
    y=(voz+fx)*g*db(2);y[n_(FIN-.05):]*=np.linspace(1,0,N-n_(FIN-.05))[:,None];sf.write(out+'/sin_cancion.wav',limitar(y),SR,subtype='PCM_24')
    open(out+'/hoja_de_efectos.txt','w').write('\n'.join(f'{a:6.2f}s  {n}' for a,n,_ in sorted(M.log)));print(len(M.log),'efectos con nombre')
# ----------- piezas que se repiten en la serie -----------
def golpe(t,g=-13,big=-12,nombre='',f=100):A(sub(.55,f,42,.06,.18,2.,.4),t,g,big=big,name=nombre)
def pico_(t,g=-9,k=1.,pan=.25,nombre=''):   # picotazo en un boton de plastico
    A(modal(np.array([1420,2350,3700,5200])*k,[.022,.014,.009,.005],[1,.7,.45,.25],.12,.7,int(t*91)),t,g,pan,small=-15,name=nombre);A(sub(.13,240*k,120,.02,.035,1.6,.3),t,g-3,pan)
def mal(t,g=-17,nombre=''):   # zumbido de "no"
    d=.20;q=tt(d);y=sum(np.sign(np.sin(TAU*f*q)) for f in(nota(47),nota(47)*1.007));A(norm(filt(y,120,1500))*env(d,[(0,0),(.01,1),(.15,.9),(d,0)]),t,g,small=-16,name=nombre)
def glup(t,g=-15,pan=.1,k=1.,nombre=''):d=.16;q=tt(d);f=np.interp(q,[0,.05,.1,.16],[210,150,330,520])*k;A(fade(np.sin(TAU*np.cumsum(f)/SR)*env(d,[(0,0),(.03,1),(.06,.4),(.11,.9),(d,0)]),.004,.02),t,g,pan,small=-14,name=nombre)
def bolita(t,g=-20,k=1.,pan=.4):A(modal(np.array([2600,4100,6900])*k,[.014,.009,.005],[1,.6,.4],.07,.5,int(t*131)),t,g,pan,small=-14)
def clon(t,g=-12,k=1.,pan=0,nombre=''):   # chapa que cierra de golpe
    A(modal(np.array([310,585,930,1490,2280])*k,[.12,.09,.07,.04,.03],[1,.8,.6,.45,.3],.6,.9,int(t*17)),t,g,pan,small=-10,big=-16,name=nombre);A(sub(.25,150,60,.03,.08,2.,.4),t,g-1,pan)
def tomar(n,a,b,k=1.,lo=None,hi=None,fa=.01,fb=.05):return norm(fade(filt(ritmo(banco(n,a=a,b=b),k),lo,hi),fa,fb))
def lluvia(a,b,p,g):
    L=np.stack([bucle(esc(q,0,5,250,7500),5.0)[:n_(b-a)] for q in('5-193339-A-10','4-181286-A-10')],1);cubre(a,b,p,rms(L,.08),g,'lluvia')
