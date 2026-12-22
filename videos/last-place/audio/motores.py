"""Motores de carrera. Dos capas que siguen las mismas revoluciones:
  motor()   hecho desde cero: cada explosion de cada cilindro es un pulso que sale por un escape con resonancias
  Grabado   un V10 de verdad (CC0) tocado como instrumento: granos en fase con la explosion, a la altura que pidan las revoluciones
pasada() lleva el sonido por el espacio con la distancia y la velocidad reales de la escena (retardo variable = efecto Doppler)."""
import numpy as np
from scipy.signal import fftconvolve,resample_poly,butter,sosfilt
from sonidos import SR,TAU,filt,norm,n_,tt,rms,media,banco,ir
OS=4
def escape(seed=0,largo=.62,cola=.020,brillo=1.,cuerpo=1.):
    """respuesta del escape: tubo (ecos que se alternan), cola difusa y formantes"""
    r=np.random.default_rng(seed);fs=SR*OS;n=int(.09*fs);t=np.arange(n)/fs;h=np.zeros(n);h[0]=1
    for L,g in((largo,.62),(largo*.41,.45),(largo*1.73,.30)):
        d=2*L/420;k=1
        while k*d<.05:h[int(k*d*fs)]+=(-g)**k;k+=1
    q=r.standard_normal(n)*np.exp(-t/cola);q=sosfilt(butter(2,[260,7800],'bp',fs=fs,output='sos'),q);h+=cuerpo*q/np.sqrt((q**2).sum())*1.15
    return h
def motor(rps,carga,cil=10,seed=0,largo=.62,drive=2.6,aspero=.13,ruido=.28,turbo=0.,cola=.020,abre=.085,banco=.5,des=.10,vib=0.,cuerpo=1.):
    """rps: vueltas del ciguenal por segundo (una por muestra); carga: acelerador 0..1. mono, pico 1"""
    r=np.random.default_rng(seed);N=len(rps);t=np.arange(N)/SR;ph=np.cumsum(rps)/SR*cil/2;fs=SR*OS
    k=np.arange(int(np.ceil(ph[0])),int(ph[-1]));g=1+des*r.standard_normal(cil);g[1::2]*=banco;of=.35*des*r.standard_normal(cil)
    te=np.interp(k+of[k%cil],ph,t);le=np.convolve(r.standard_normal(len(k)+40),np.ones(9)/3,'same')[20:20+len(k)];a=g[k%cil]*np.maximum(.05,1+aspero*r.standard_normal(len(k))+vib*le);ca=np.interp(te,t,carga);a*=.22+.78*ca
    x=np.zeros(N*OS+8);i=te*fs;j=i.astype(int);f=i-j;np.add.at(x,j,a*(1-f));np.add.at(x,j+1,a*f);x=x[:N*OS]
    q=np.arange(int(.0016*fs))/fs;w=abre*1e-3;p=q/w*np.exp(1-q/w)-.55*(q/(w*3.1))*np.exp(1-q/(w*3.1));p-=p.mean()   # pulso de escape: abre de golpe y succiona
    y=fftconvolve(x,p)[:len(x)];h=escape(seed+5,largo,cola,cuerpo=cuerpo)
    e=fftconvolve(x,np.exp(-q/2.6e-4))[:len(x)];y=y/np.sqrt((y**2).mean()+1e-12);e=e/np.sqrt((e**2).mean()+1e-12)
    y=y+ruido*e*r.standard_normal(len(y));y=fftconvolve(y,h)[:len(x)];y/=np.sqrt((y**2).mean()+1e-12);y=np.tanh(drive*.5*y)
    y=resample_poly(y,1,OS)[:N]
    if turbo:
        ft=np.interp(t,t[::441],np.convolve(np.pad(rps[::441]*(.5+.5*carga[::441]),(30,30),'edge'),np.ones(61)/61,'valid'));y=y+turbo*np.sin(TAU*np.cumsum(ft*21.3)/SR)*(.35+.65*carga)
    y=filt(y,120);bri=filt(y,None,2600);c=np.clip(carga,0,1);y=bri*(1-c*.85)+y*(c*.85);return norm(y*(.30+.70*c))
def pasada(x,d,pan,exag=1.,dmin=4.,aire=1.):
    """lleva un motor (mono) por el espacio: d = distancia a la camara por muestra, pan -1..1. Retardo variable = Doppler; 1/d = volumen; lejos = opaco"""
    N=len(x);t=np.arange(N)/SR;q=np.interp(t-exag*(d-d.min())/343.,t,x);g=dmin/np.maximum(d,dmin)
    if aire:
        lo=filt(q,None,1500,1);k=np.clip(aire*(d-15)/160,0,.92);q=q*(1-k)+lo*k
    a=(np.clip(pan,-1,1)*.8+1)*np.pi/4;return (q*g)[:,None]*np.stack([np.cos(a),np.sin(a)],1)*1.3
MARCHAS=np.array([0,95,140,182,222,258,292,322,352])/3.6
def vueltas(v,sr=SR,top=.3,lo=205.,hi=300.,sube=.055,baja=.035,seed=0):
    """de velocidad (m/s) a revoluciones con caja de 8 marchas: devuelve rps, carga y los instantes de cambio"""
    g=np.ones(len(v),int);m=1;ult=-1e9;C=[]
    for i in range(0,len(v),64):
        while m<8 and v[i]>MARCHAS[m]*.985 and i-ult>.14*sr:m+=1;ult=i;C.append((i/sr,1))
        while m>1 and v[i]<MARCHAS[m-1]*.80 and i-ult>.09*sr:m-=1;ult=i;C.append((i/sr,-1))
        g[i:i+64]=m
    r=hi*v/(MARCHAS[g]*.985);r=np.clip(r,lo*.5,hi*1.03);k=int(.014*sr);r=np.convolve(np.pad(r,(k,k),'edge'),np.ones(2*k+1)/(2*k+1),'valid');c=np.ones(len(v))
    for q,s in C:
        i=int(q*sr)
        if s>0:n=int(.030*sr);c[i:i+n]*=.06
    c=np.convolve(np.pad(c,(110,110),'edge'),np.ones(221)/221,'valid');return r,c,C
V6=dict(cil=6,largo=1.3026562373999093,drive=7.690881310504431,aspero=.7470738860985825,ruido=.4823374862031154,cola=.034806734293441756,abre=.13802858895248177,banco=.18320378757447225,des=.04600594306318954,vib=.070160823028343,cuerpo=.8519298998270736)   # el que mejor se reconoce como auto de carreras a las revoluciones de un V6 hibrido (hasta 504 explosiones/s)
def rm(x):return x/(np.sqrt((x**2).mean())+1e-9)
class Grabado:
    """bucles del mismo motor a distintas revoluciones; se funden segun la frecuencia de explosion que se pida"""
    def __init__(s,L):
        s.B=[]
        for f,f0 in L:
            x=banco(f);n=len(x);X=np.abs(np.fft.rfft(x*np.hanning(n),n*8));fr=np.fft.rfftfreq(n*8,1/SR);m=(fr>f0*.93)&(fr<f0*1.07);s.B.append((rm(x),fr[m][X[m].argmax()]))
        s.c=np.log(np.array([b[1] for b in s.B]))
    def toca(s,fe,carga,seed=0,jit=.004,grano=.32):
        r=np.random.default_rng(seed);N=len(fe);q=np.arange(0,N/SR+.1,.03);f=fe*np.interp(np.arange(N)/SR,q,1+jit*np.convolve(r.standard_normal(len(q)+2),np.ones(3)/1.7,'valid')[:len(q)]);lf=np.log(np.maximum(f,20));c=s.c;y=np.zeros(N)
        for i,(x,f0) in enumerate(s.B):
            w=np.ones(N)
            if i>0:w=np.minimum(w,np.clip((lf-c[i-1])/(c[i]-c[i-1]),0,1))
            if i<len(c)-1:w=np.minimum(w,np.clip((c[i+1]-lf)/(c[i+1]-c[i]),0,1))
            w=np.sin(np.pi/2*w)
            if w.max()<=0:continue
            L=len(x);n=int(grano*SR);h=n//2;win=np.sin(np.pi*(np.arange(n)+.5)/n);z=np.zeros(N);P=np.cumsum(f/f0);T0=SR/f0
            for a in range(-h,N,h):
                j=np.arange(max(a,0),min(a+n,N))
                if not len(j) or w[j].max()<=0:continue
                k=r.integers(0,max(1,int((L-n*1.7)/T0)))*T0 if L>n*1.8 else 0;z[j]+=x[((P[j]+k)%(L-1)).astype(int)]*win[j-a]
            y+=z*w
        k=np.clip(carga,0,1);return (y*k+filt(y,None,1400)*(1-k)*.8)*(.35+.65*k)
_V=[]
def v10(fe,carga,seed=0,**k):
    if not _V:_V.append(Grabado([('v10_bajo',184),('v10_medio',451),('v10_alto',708)]))
    return _V[0].toca(fe,carga,seed,**k)
def aire(n,seed=0):
    """el aire y la goma que acompanan a cualquier motor real: (grave, agudo), nivel 1"""
    r=np.random.default_rng(seed);return rm(filt(r.standard_normal(n),60,900,1)),rm(filt(r.standard_normal(n),600,6500,1))
def mio(rps,carga,seed=2,viento=None,rod=.26,vi=.10):
    """el carro de YOU: V6 sintetico + V10 real + aire. mono, nivel ~1 a fondo"""
    y=rm(motor(rps,carga,seed=seed,**V6))+rm(v10(rps*3,carga,seed+1));y=rm(y);a,b=aire(len(y),seed);w=1 if viento is None else viento;return y*(.25+.75*np.clip(carga,0,1))+(a*rod+b*vi)*w
def otro(fe,d,pan,seed=0,exag=1.45,dm=4.,eco=.2,carga=None,lento=1.,va=1.):
    """un rival que pasa: V10 real, aire que crece al acercarse, un poco de eco del muro. d, pan por muestra. estereo; ~1 a dm metros"""
    from scipy.signal import fftconvolve
    c=np.ones(len(d)) if carga is None else carga;x=filt(rm(v10(fe,c,seed)),240*lento,11000*lento,1);y=pasada(x,d,pan,exag,dm);a,b=aire(len(d),seed+9);w=(a*.69+b*.25)*(dm/np.maximum(d,dm))**1.4*.75*va;p=(np.clip(pan,-1,1)*.7+1)*np.pi/4
    y=y+w[:,None]*np.stack([np.cos(p),np.sin(p)],1)*1.2
    if eco:y=y+eco*fftconvolve(y,ir(.9,4,250,4500),axes=0)[:len(y)]
    return np.tanh(y*.62)/.62
_CH=[]
def electrico(v,d,pan,seed=0,exag=1.6,dm=4.,raiz=73.9,lento=1.,w=.30,j=.95,g=.5,rug=.8):
    """TOO LATE: turbina real (CC0) + engranaje electrico + una nota grave (Re) que se siente antes de verlo. w engranaje, j turbina, g grave"""
    if not _CH:_CH.append(rm(filt(banco('chorro'),120)))
    CH=_CH[0];N=len(v);t=np.arange(N)/SR;r=np.random.default_rng(seed);q=np.arange(0,t[-1]+.2,.012);n1=np.interp(t,q,r.standard_normal(len(q)));f=np.maximum(v,1)*5.2*lento;ph=TAU*np.cumsum(f*(1+.012*n1))/SR
    y=sum(a*np.sin(ph*k+rug*n1*k**.5+r.uniform(0,6)) for k,a in((1,.6),(2.71,.45),(5.13,.35),(8.9,.25),(13.7,.12)));y=rm(y*(.6+.4*np.sin(TAU*np.cumsum(f*.16)/SR)))
    c=np.interp((np.cumsum(np.clip(v/80,.12,1.3)*lento*1.25)+r.integers(len(CH)))%(len(CH)-1),np.arange(len(CH)),CH)
    s=pasada(y*w+c*j,d,pan,exag,dm,.6);b=sum(a*np.sin(TAU*raiz*k*t+1.2*np.sin(TAU*.9*t)) for k,a in((.5,.7),(1,1.),(1.5,.35),(2,.4)));return s+pasada(np.tanh(1.6*b)*g,d,pan*.3,1.,dm*1.6,0)
if __name__=='__main__':
    import soundfile as sf,sys
    T=5;t=tt(T);v=np.full(len(t),84.);rps=np.full(len(t),292.)*(1+.004*np.sin(TAU*3*t));y=motor(rps,np.ones(len(t)),seed=1);sf.write(sys.argv[1]+'/fijo.wav',y*.7,SR)
    s=(t-2.5)*78;d=np.sqrt(s**2+7**2);sf.write(sys.argv[1]+'/pasa.wav',norm(pasada(y,d,s/d))*.7,SR)
    v=np.interp(t,[0,.4,4.6,5],[0,12,95,97]);r,c,C=vueltas(v);sf.write(sys.argv[1]+'/sale.wav',motor(r,c,seed=2)*.7,SR);print(C)
