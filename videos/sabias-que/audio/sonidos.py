"""Caja de sonidos: grabaciones CC0 (ESC-50, muestras de Sonic Pi), instrumentos reales (FluidR3) y sintesis. Mono 44.1 kHz salvo que se diga."""
import os,glob,subprocess,tempfile,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,find_peaks,resample_poly,fftconvolve,stft,istft
SR=44100;TAU=2*np.pi
ESC=os.environ.get('ESC50','/home/user/karolpiczak/esc-50/audio/');BANCO=os.environ.get('BANCO',os.path.join(os.path.dirname(os.path.abspath(__file__)),'banco'))
R=np.random.default_rng(2027)
SONIC=os.environ.get('SONIC','/usr/share/sonic-pi/samples/');SF2=os.environ.get('SF2','/usr/share/sounds/sf2/FluidR3_GM.sf2')
TUN=.22    # la cancion esta 22 centesimos por encima de La 440: todo lo que tiene nota se afina con ella
TRAS=-2    # las partituras estan escritas en Re menor / Fa mayor; la cancion esta en Do menor / Mi bemol mayor: todo suena un tono mas abajo
nota=lambda m:440*2**((m+TRAS+TUN-69)/12)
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
def sonic(name,k=1.,lo=None,hi=None,a=0,b=None):  # muestra CC0 de Sonic Pi, estereo; k>1 mas aguda y corta
    y,f=sf.read(SONIC+name+'.flac',always_2d=True);y=y[:,:2] if y.shape[1]>1 else np.repeat(y,2,1);y=y[int(a*f):int(b*f) if b else None];k=k*f/SR
    return norm(filt(np.stack([ritmo(y[:,c],k) for c in(0,1)],1),lo,hi))
def orq(notas,prog,dur,bateria=False,seed=0):   # con la variable CACHE (carpeta) guarda lo ya tocado y no lo repite
    c=os.environ.get('CACHE')
    if not c:return orq_(notas,prog,dur,bateria,seed)
    import hashlib;f=os.path.join(c,hashlib.md5(repr((notas,prog,dur,bateria,seed,TUN,TRAS,SF2)).encode()).hexdigest()+'.npy')
    if os.path.exists(f):return np.load(f)
    os.makedirs(c,exist_ok=True);y=orq_(notas,prog,dur,bateria,seed);np.save(f,y);return y
def orq_(notas,prog,dur,bateria=False,seed=0):
    """instrumento real: notas [(t,midi,duracion,fuerza)], prog = programa General MIDI. Sale estereo y afinado con la cancion"""
    k=2**(TUN/12) if not bateria else 1.;ch=9 if bateria else 0;ev=[(0,bytes([0xC0|ch,prog]))]
    for t,m,d,v in notas:
        for q in np.atleast_1d(m)+(0 if bateria else TRAS):ev+=[(t*k,bytes([0x90|ch,int(q),int(v)])),((t+d)*k,bytes([0x80|ch,int(q),0]))]
    ev.sort(key=lambda e:e[0]);tr=b'';u=0
    def vl(n):
        o=[n&127];n>>=7
        while n:o.append(n&127|128);n>>=7
        return bytes(o[::-1])
    for t,b in ev:q=int(round(t*960));tr+=vl(q-u)+b;u=q
    tr+=vl(int(960*2.5))+b'\xff\x2f\x00';mid=b'MThd\0\0\0\6\0\0\0\1\x01\xe0MTrk'+len(tr).to_bytes(4,'big')+tr
    with tempfile.TemporaryDirectory() as d_:
        open(d_+'/a.mid','wb').write(mid);subprocess.run(['fluidsynth','-ni','-q','-g','.6','-R','0','-C','0','-r',str(SR),'-T','wav','-F',d_+'/a.wav',SF2,d_+'/a.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);y,_=sf.read(d_+'/a.wav',always_2d=True)
    y=np.stack([ritmo(y[:,c],k) for c in(0,1)],1)[:n_(dur)];return norm(fade(np.pad(y,((0,max(0,n_(dur)-len(y))),(0,0))),.002,.05))
def esc(name,a=0,b=5,lo=None,hi=None):
    y,f=sf.read(ESC+name+'.wav');assert f==SR;y=y if y.ndim==1 else y.mean(1);return filt(y[n_(a):n_(b)],lo,hi)
def banco(name,a=0,b=None):  # grabacion opcional bajada de Freesound; None si no esta
    g=glob.glob(os.path.join(BANCO,name+'.*'))
    if not g:return None
    r=subprocess.run(['ffmpeg','-v','error','-i',g[0],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    y=np.frombuffer(r,np.float32).astype(float);return y[n_(a):n_(b) if b else None]
def pico(x,pre=.02):  # recorta para que el golpe quede a `pre` segundos del comienzo
    e=np.abs(x if x.ndim==1 else x.mean(1));i=int(np.argmax(e>.45*e.max()));return x[max(0,i-n_(pre)):]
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
# respiraciones reales (CC0) elegidas una por una: las que se reconocen como suspiro/respiracion y no como tos. (clip, inicio, fin)
_RESP={'out':(('1-30709-B-23',4.12,4.75),('1-30709-B-23',2.47,3.16)),'in':(('3-112557-A-23',2.55,2.94),)}
def respira(kind,dur,seed=0,tono=1.):
    if not _AIRE:
        for k,L in _RESP.items():_AIRE[k]=[norm(fade(esc(c,0,5,220)[n_(a):n_(b)],.015,.04)) for c,a,b in L]
    L=_AIRE[kind];x=L[seed%len(L)];d=len(x)/SR;x=ritmo(x,np.clip(d/dur,.72 if kind=='in' else .86,1.12)*tono*(1+.03*np.sin(seed*2.4)));m=n_(dur);x=x[:m];return norm(fade(x,.02 if kind=='out' else .06,len(x)/SR*(.5 if kind=='out' else .3)))
def brisa(d,seed=0,f0=240,raf=2.,alto=1.):
    """viento sintetizado: aire grave con rafagas. (las grabaciones libres de viento sonaban a tren)"""
    r=np.random.default_rng(seed)
    def cam(k,lo,hi):q=np.random.default_rng(seed*7+k);m=int(d*raf*(1+.3*k))+3;return np.interp(tt(d),np.linspace(0,d,m),q.uniform(lo,hi,m))
    x=r.standard_normal(n_(d));return norm((filt(x,40,f0)*2.2+alto*filt(x,f0,f0*3)*cam(1,.1,.8))*cam(0,.25,1.)**1.6)
def brillo(dur,dens,seed=0,base=nota(77),esc_=(0,2,4,7,9,12,14,16,19,21,24),d=.22):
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
        f=nota(m)
        for v in range(5):
            dt=r.normal(0,.0035);vb=1+.0028*np.sin(TAU*r.uniform(4.4,5.6)*t+r.uniform(0,TAU))*np.clip(t/.6,0,1);p=TAU*np.cumsum(f*(1+dt)*vb)/SR+r.uniform(0,TAU);s=sum(np.sin(h*p)/h**1.25*np.exp(-((h*f-0)/bright)**1.4) for h in range(1,9));w=r.uniform(.15,.85);y+=s[:,None]*np.array([np.cos(w*np.pi/2),np.sin(w*np.pi/2)])
    air=np.stack([barrido(dur,[(0,5200),(dur,7600)],.5,[(0,1),(dur,1)],seed+i) for i in(1,2)],1);y=norm(y)+.10*air
    return norm(fade(y*env(dur,apts)[:,None],.02,.02))
def ir(dur,seed,lo=180,hi=6500,pre=.012):
    r=np.random.default_rng(seed);t=tt(dur);o=[]
    for c in range(2):
        x=r.standard_normal(len(t))*np.exp(-t*6.9/dur);x=filt(x,lo,hi);x2=filt(r.standard_normal(len(t)),lo,hi*.4)*np.exp(-t*4.5/dur)*.5;o.append(np.concatenate([np.zeros(n_(pre)),x+x2]))
    y=np.stack(o,1);return y/np.sqrt((y**2).sum()/2)
def estira(x,t,G,H=.04,W=.09,B=.012):
    """cambia el tiempo de un sonido largo que empezaba en t segun G (hora vieja -> hora nueva) sin cambiarle el tono (WSOLA)"""
    a,b=float(G(t)),float(G(t+len(x)/SR));q=np.linspace(t,t+len(x)/SR,400);gq=G(q)
    if np.abs(gq-gq[0]-(q-q[0])).max()<.012:return x,a
    n=n_(b-a);h,w,r=n_(H),n_(W),n_(B);w=2*h if w<2*h else w;w=2*h;v=np.hanning(w+1)[:w][:,None];X=np.pad(x,((w+r,w+r+h),(0,0)));y=np.zeros((n+2*w,x.shape[1]));s=np.zeros(n+2*w);m=X.mean(1);ant=None
    for k in range(-1,n//h+1):
        c=int((np.interp(a+max(0,k*h)/SR,gq,q)-t)*SR)+(k*h if k<0 else 0)+w+r;c=min(max(c,r),len(X)-w-r-1)
        if ant is not None:
            p=m[ant+h:ant+h+w]
            if len(p)==w:d=np.correlate(m[c-r:c+r+w],p,'valid');e=np.sqrt(np.convolve(m[c-r:c+r+w]**2,np.ones(w),'valid')+1e-9);c+=int(np.argmax(d/e))-r if (p**2).sum()>1e-9 else 0
        i=k*h+w;z=X[c:c+w];y[i:i+len(z)]+=z*v[:len(z)];s[i:i+len(z)]+=v[:len(z),0];ant=c
    return (y/np.maximum(s,.2)[:,None])[w:w+n],a
class Mezcla:
    def __init__(s,T):s.N=n_(T);s.dry=np.zeros((s.N,2));s.sm=np.zeros((s.N,2));s.bg=np.zeros((s.N,2));s.log=[];s.reloj=None
    def add(s,x,t,g=0,pan=0,small=None,big=None,name=''):
        """pone x en t (s) con pico a g dB. pan -1..1. small/big = envio de reverberacion en dB"""
        x=np.asarray(x,float)*db(g)
        if x.ndim==1:a=(pan+1)*np.pi/4;x=x[:,None]*np.array([np.cos(a),np.sin(a)])*1.2
        elif pan:x=x*np.array([min(1,1-pan),min(1,1+pan)])
        if s.reloj is not None:
            if len(x)>n_(1.2):x,t=estira(x,t,s.reloj)
            else:k=int(np.argmax(np.abs(x).max(1)))/SR;t=float(s.reloj(t+k))-k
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
