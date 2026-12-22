"""Caja de sonidos: grabaciones CC0 (ESC-50 / Freesound) + sintesis. Todo mono 44.1 kHz salvo que se diga."""
import os,glob,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,find_peaks,resample_poly,fftconvolve,stft,istft
SR=44100;TAU=2*np.pi
ESC=os.environ.get('ESC50','/home/user/karolpiczak/esc-50/audio/');BANCO=os.environ.get('BANCO',os.path.join(os.path.dirname(os.path.abspath(__file__)),'banco'))
R=np.random.default_rng(2027)
n_=lambda s:int(round(s*SR))
tt=lambda s:np.arange(n_(s))/SR
db=lambda d:10**(d/20)
def filt(x,lo=None,hi=None,o=2):
    if lo:x=sosfilt(butter(o,lo,'hp',fs=SR,output='sos'),x,axis=0)
    if hi:x=sosfilt(butter(o,min(hi,SR*.49),'lp',fs=SR,output='sos'),x,axis=0)
    return x
def norm(x,p=1.):return x*(p/(np.abs(x).max()+1e-9))
def rms(x,r=.1):return x*(r/(np.sqrt((x**2).mean())+1e-9))
def fade(x,a=.004,b=.02):
    x=x.copy();i,j=max(1,n_(a)),max(1,n_(b));i=min(i,len(x)//2);j=min(j,len(x)//2);s=(slice(None),None) if x.ndim>1 else slice(None)
    x[:i]*=np.sin(np.linspace(0,np.pi/2,i))[s];x[-j:]*=np.cos(np.linspace(0,np.pi/2,j))[s];return x
def env(dur,pts):
    a=np.array(pts,float);return np.interp(tt(dur),a[:,0],a[:,1])
def ritmo(x,k):  # cambia tono y duracion juntos (k>1 = mas agudo)
    m=int(len(x)/k);return np.interp(np.arange(m)*k,np.arange(len(x)),x)
def esc(name,a=0,b=5,lo=None,hi=None):
    y,f=sf.read(ESC+name+'.wav');assert f==SR;y=y if y.ndim==1 else y.mean(1);return filt(y[n_(a):n_(b)],lo,hi)
def banco(name,a=0,b=None):  # grabacion opcional bajada de Freesound; None si no esta
    g=glob.glob(os.path.join(BANCO,name+'.*'))
    if not g:return None
    r=subprocess.run(['ffmpeg','-v','error','-i',g[0],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    y=np.frombuffer(r,np.float32).astype(float);return y[n_(a):n_(b) if b else None]
def media(x,s):
    from scipy.ndimage import uniform_filter1d
    return np.maximum(uniform_filter1d(x,n_(s)),0)
def golpes(x,th=.3,dist=.2,pre=.03,dur=.3):  # separa los pasos/golpes de una grabacion
    e=np.sqrt(media(x**2,.008));p,_=find_peaks(e,height=e.max()*th,distance=n_(dist))
    o=[]
    for i in p:
        s=x[max(0,i-n_(pre)):i+n_(dur)]
        if len(s)>n_(dur*.7):o.append(norm(fade(s,.006,dur*.5)))
    return o
def bucle(x,dur,xf=.8):  # ambiente continuo a partir de un clip corto
    k=n_(xf);x=x.copy();L=len(x);out=np.zeros(n_(dur)+L);w=np.sqrt(np.linspace(0,1,k));s=x.copy();s[:k]*=w;s[-k:]*=w[::-1];i=0;f=False
    while i<n_(dur):
        q=s[::-1] if f else s;out[i:i+L]+=q;i+=L-k;f=not f
    return out[k:n_(dur)+k] if len(out)>=n_(dur)+k else out[:n_(dur)]
def barrido(dur,fpts,bw,apts,seed=0,tilt=0):
    """ruido con banda que se mueve: fpts [(t,Hz)], bw en octavas, apts [(t,amp)] -> whoosh, viento, tela, papel"""
    r=np.random.default_rng(seed);x=r.standard_normal(n_(dur)+4096);f,t,Z=stft(x,SR,nperseg=1024,noverlap=768)
    a=np.array(fpts,float);fc=np.exp(np.interp(t,a[:,0],np.log(a[:,1])));b=np.interp(t,a[:,0],a[:,2]) if a.shape[1]>2 else np.full(len(t),bw)
    lf=np.log2(np.maximum(f,20))[:,None];H=np.exp(-.5*((lf-np.log2(fc)[None])/b[None])**2)*(np.maximum(f,20)[:,None]/fc[None])**tilt
    _,y=istft(Z*H,SR,nperseg=1024,noverlap=768);y=y[:n_(dur)];return norm(fade(y*env(dur,apts),.004,.01))
def modal(fs,ds,amps,dur,click=.0,seed=0,sp=0):  # metal, loza, campana
    r=np.random.default_rng(seed);t=tt(dur);y=np.zeros(len(t))
    for f,d,a in zip(fs,ds,amps):
        for s in((-sp,sp) if sp else (0,)):y+=a*np.sin(TAU*f*(1+s)*t+r.uniform(0,TAU))*np.exp(-t/d)
    if click:y+=click*filt(r.standard_normal(len(t)),1500)*np.exp(-t/.003)*.5
    return norm(fade(y,.0008,.03))
def sub(dur,f0,f1,k=.05,dec=.25,sat=2.,h=.35):  # golpe grave con armonicos para que se oiga en el celular
    t=tt(dur);f=f1+(f0-f1)*np.exp(-t/k);p=TAU*np.cumsum(f)/SR;y=np.sin(p)+h*np.sin(2*p)+h*.6*np.sin(3*p);return norm(fade(np.tanh(sat*y*np.exp(-t/dec)),.001,.05))
def eslabon(seed):
    r=np.random.default_rng(seed);b=r.uniform(1900,3400);return modal(b*np.array([1,1.51,2.13,2.9,3.7])*r.uniform(.97,1.03,5),np.array([.05,.04,.03,.022,.015])*r.uniform(.7,1.6),[1,.8,.6,.45,.3],.22,.5,seed)
def cadena(dur,n,seed=0,peak=.2):
    r=np.random.default_rng(seed);y=np.zeros(n_(dur+.3));ts=np.sort(np.clip(r.gamma(2,peak*dur/1.2,n),0,dur))
    for i,q in enumerate(ts):
        e=eslabon(seed*97+i)*r.uniform(.25,1)*np.exp(-q/dur*1.3);k=n_(q);y[k:k+len(e)]+=e[:len(y)-k]
    return norm(y)
def pagina(seed=0):
    d=.3;y=barrido(d,[(0,1800),(.12,4200),(.3,2600)],.75,[(0,0),(.03,.7),(.09,.35),(.13,1),(.2,.3),(.3,0)],seed)
    t=tt(d);r=np.random.default_rng(seed);fl=.6+.4*np.sign(np.sin(TAU*(38+r.uniform(-6,6))*t+2*np.sin(TAU*9*t)));fl=media(fl,.00136);return norm(y*fl)
def toque(seed=0):
    r=np.random.default_rng(seed);t=tt(.07);return norm(np.sin(TAU*210*t)*np.exp(-t/.011)*.8+filt(r.standard_normal(len(t)),1800,6500)*np.exp(-t/.0035)*.5+np.sin(TAU*1250*t)*np.exp(-t/.006)*.25)
_AIRE={}
def respira(kind,dur,seed=0,tono=.88):  # respiracion real grabada (CC0), recortada a la duracion pedida
    if not _AIRE:
        y=esc('2-95567-A-23',0,5,220)
        for k,L in(('out',((.08,.6),(1.28,1.82),(2.46,3.0))),('in',((.66,1.25),(1.88,2.45),(3.07,3.6)))):_AIRE[k]=[norm(y[n_(p):n_(q)]) for p,q in L]
    L=_AIRE[kind];x=L[seed%len(L)];k=max(tono,len(x)/SR/dur*.8) if len(x)/SR/dur<1.5 else tono*1.12;x=ritmo(x,k);m=n_(dur);x=x[:m] if len(x)>=m else np.pad(x,(0,m-len(x)))
    return norm(fade(x,.012 if kind=='out' else .03,dur*.45))
def brillo(dur,dens,seed=0,base=830.6,esc_=(0,2,4,7,9,12,14,16,19,21,24),d=.22):
    """destellos: granos de campanita en escala; dens [(t,granos/s)]"""
    r=np.random.default_rng(seed);y=np.zeros((n_(dur+.8),2));q=0.;a=np.array(dens,float)
    while q<dur:
        q+=r.exponential(1/max(.5,np.interp(q,a[:,0],a[:,1])))
        if q>=dur:break
        f=base*2**(esc_[r.integers(len(esc_))]/12)*(1+r.normal(0,.002));dd=d*r.uniform(.4,1.3);t=tt(min(.75,dd*4));g=(np.sin(TAU*f*t)+.35*np.sin(TAU*f*2.01*t)*np.exp(-t/.05))*np.exp(-t/dd)*r.uniform(.2,1)
        g[:40]*=np.linspace(0,1,40);p=r.uniform(.1,.9);k=n_(q);m=min(len(g),len(y)-k);y[k:k+m]+=g[:m,None]*np.array([np.cos(p*np.pi/2),np.sin(p*np.pi/2)])
    return norm(y)
def coro(dur,notes,apts,seed=0,bright=2400):
    """acorde de luz: voces suaves tipo coro, estereo"""
    r=np.random.default_rng(seed);t=tt(dur);y=np.zeros((len(t),2))
    for m in notes:
        f=440*2**((m-69)/12)
        for v in range(5):
            dt=r.normal(0,.0035);vb=1+.0028*np.sin(TAU*r.uniform(4.4,5.6)*t+r.uniform(0,TAU))*np.clip(t/.6,0,1);p=TAU*np.cumsum(f*(1+dt)*vb)/SR+r.uniform(0,TAU);s=sum(np.sin(h*p)/h**1.25*np.exp(-((h*f-0)/bright)**1.4) for h in range(1,9));w=r.uniform(.15,.85);y+=s[:,None]*np.array([np.cos(w*np.pi/2),np.sin(w*np.pi/2)])
    air=np.stack([barrido(dur,[(0,5200),(dur,7600)],.5,[(0,1),(dur,1)],seed+i) for i in(1,2)],1);y=norm(y)+.10*air
    return norm(fade(y*env(dur,apts)[:,None],.02,.02))
def ir(dur,seed,lo=180,hi=6500,pre=.012):
    r=np.random.default_rng(seed);t=tt(dur);o=[]
    for c in range(2):
        x=r.standard_normal(len(t))*np.exp(-t*6.9/dur);x=filt(x,lo,hi);x2=filt(r.standard_normal(len(t)),lo,hi*.4)*np.exp(-t*4.5/dur)*.5;o.append(np.concatenate([np.zeros(n_(pre)),x+x2]))
    y=np.stack(o,1);return y/np.sqrt((y**2).sum()/2)
class Mezcla:
    def __init__(s,T):s.N=n_(T);s.dry=np.zeros((s.N,2));s.sm=np.zeros((s.N,2));s.bg=np.zeros((s.N,2));s.log=[]
    def add(s,x,t,g=0,pan=0,small=None,big=None,name=''):
        """pone x en t (s) con pico a g dB. pan -1..1. small/big = envio de reverberacion en dB"""
        x=np.asarray(x,float)*db(g)
        if x.ndim==1:a=(pan+1)*np.pi/4;x=x[:,None]*np.array([np.cos(a),np.sin(a)])*1.2
        elif pan:x=x*np.array([min(1,1-pan),min(1,1+pan)])
        i=n_(t)
        if i<0:x=x[-i:];i=0
        x=x[:s.N-i];s.dry[i:i+len(x)]+=x
        if small is not None:s.sm[i:i+len(x)]+=x*db(small)
        if big is not None:s.bg[i:i+len(x)]+=x*db(big)
        if name:s.log.append((round(t,3),name,g))
    def out(s):
        return s.dry+fftconvolve(s.sm,ir(.55,1),axes=0)[:s.N]+fftconvolve(s.bg,ir(2.6,2,220,5200,.02),axes=0)[:s.N]
def limitar(y,techo=-1.5):
    """limitador con anticipacion, midiendo pico real a 4x"""
    from scipy.ndimage import minimum_filter1d,uniform_filter1d
    c=db(techo);p=np.zeros(len(y))
    for ch in range(2):u=np.abs(resample_poly(y[:,ch],4,1));p=np.maximum(p,u[:len(y)*4].reshape(-1,4).max(1))
    K=32;m=-(-len(p)//K);q=np.pad(p,(0,m*K-len(p))).reshape(m,K).max(1);g=minimum_filter1d(np.minimum(1,c/np.maximum(q,1e-9)),15);rel=np.exp(-K/(SR*.08));o=np.empty(m);e=1.
    for i in range(m):e=min(g[i],1-(1-e)*rel);o[i]=e   # ataque anticipado por el minimo movil, soltada suave
    o=uniform_filter1d(o,7);return y*np.interp(np.arange(len(y)),np.arange(m)*K+K/2,o)[:,None]
