"""Base de sonido de los cortos sin clip (31 dic). Cada <tema>_suena.py: exec de este archivo, coloca sus efectos con las escenas de tiempos.json y llama a cierra().
python <tema>_suena.py voz.wav tiempos.json salida.wav [sin]   (sin = sin musica). La musica es nuestra (instrumentos FluidR3, licencia MIT): no da reclamos."""
import sys,os,json
AR_=sys.argv[:];AR=AR_;D=os.path.dirname(os.path.abspath(__file__));J=json.load(open(AR[2]));E=dict(zip(J['nom'],J['esc']));FIN_=J['fin'];E['fin']=FIN_
T_=open(D+'/dos_d/largo_suena.py').read();sys.argv=['largo_suena.py','x','x']
exec(T_[:T_.index('# 0 la cola')].replace('FIN=321.0','FIN=%r'%FIN_));AR=AR_
def W_(frase,k=0,n=0):   # segundo en que se dice una palabra (k: cual de sus apariciones)
    q=[t for t,w in J['pal'] if w==frase];return q[k]
def madera(t,g,k=1.,s=0,nombre=''):A(modal(np.array([240,520,980,1720])*k,[.05,.035,.02,.01],[1,.7,.4,.25],.16,.5,s),t,g,.2*np.sin(s*2),small=-14,name=nombre)
def luz_si(t,g=-12,k=1.,nombre=''):   # se prende una luz: clic, golpe suave y calor que sube
    tic(t,g-1,.7*k);A(sub(.5,95*k,60,.03,.16,1.6,.3),t,g+1,small=-12);x=sum(a*np.sin(TAU*f*k*tt(1.5)) for f,a in((220,1),(330,.6),(440,.45),(660,.2)));A(norm(x*env(1.5,[(0,0),(.10,1),(.5,.45),(1.5,0)])),t,g-7,small=-10,name=nombre)
def luz_no(t,d,g,nombre=''):q=tt(d);f=np.interp(q,[0,d],[330,110]);A(norm(np.sin(TAU*np.cumsum(f)/SR)*env(d,[(0,0),(.1,.6),(d*.6,1),(d,0)])),t,g,small=-10,name=nombre)
def voz_nota(ev,prog,T,g,pan=0.,hi=None,lo=None):   # instrumento real ya puesto en su sitio, estereo
    y=orq(ev,prog,T);y=y if y.ndim>1 else np.repeat(y[:,None],2,1);y=filt(y,lo,hi);N=n_(FIN_)+1;y=np.pad(y,((0,max(0,N-len(y))),(0,0)))[:N];return norm(y)*db(g)
def cierra(mus=None,curva=(),pegue=2.2,duck=4.,gan=1.,fxg=0.):
    N=M.N;t=np.arange(N)/SR;from math import gcd
    x,sr=sf.read(AR[1],always_2d=True);g=gcd(sr,SR);x=resample_poly(x,SR//g,sr//g,axis=0) if sr!=SR else x;x=np.repeat(x[:,:1],2,1);voz=np.pad(x,((0,max(0,N-len(x))),(0,0)))[:N]
    from scipy.ndimage import maximum_filter1d,uniform_filter1d
    voz=filt(voz,70);voz=voz/np.abs(voz).max()*.86;fx=filt(M.out(),35)*db(fxg);e=np.sqrt(media((voz**2).mean(1),.05));h=np.clip(e/.03,0,1);q=uniform_filter1d(maximum_filter1d(h[::441],31),21);h=np.interp(np.arange(N),np.arange(len(q))*441,q)
    vr=np.sqrt((voz[e>.03]**2).mean());fx*=db(-4.*h)[:,None];hu=(.5*h)[:,None];fx-=filt(fx,900,5500)*hu*.6
    if mus is None or len(AR)>4:mus=np.zeros((N,2))
    else:
        mus=np.pad(mus,((0,max(0,N-len(mus))),(0,0)))[:N];z=np.abs(mus).max(1)>.01*np.abs(mus).max();mus=mus/np.sqrt((mus[z]**2).mean())*vr;mus*=db(np.interp(t,*zip(*curva)))[:,None]*db(-duck*h)[:,None];mus-=filt(mus,900,5500)*hu*.7
    y=(voz+fx+mus)*gan;k=n_(.35);y[-k:]*=np.linspace(1,0,k)[:,None];sf.write(AR[3],limitar(y),SR,subtype='PCM_24')
    r=lambda z,a,b:round(20*np.log10(np.sqrt((z[n_(a):n_(b)]**2).mean())+1e-9),1);print(len(M.log),'sonidos con nombre; voz',round(20*np.log10(vr),1));[print(f'{a:6.2f} {n}') for a,n,_ in sorted(M.log)]
    for s in range(0,int(FIN_)-1,4):print(s,'voz',r(voz,s,s+4),'fx',r(fx,s,s+4),'mus',r(mus,s,s+4))
