"""python pon_cancion.py base.wav voz.wav cancion.wav K salida.wav [inicio_voz] : pone la cancion de pipo debajo de un corto ya mezclado SIN musica.
Reglas de pipo (1 ene): suena desde el principio al 10 % y completa; su mejor parte (segundo 37 de la cancion) cae en el segundo K del video, cuando se habla de esa persona, y ahi sube.
APARTA (dB, 3.5) = cuanto se esconde la cancion debajo de la voz en la parte fuerte. K entre 37 y 40 deja entrar la cancion completa en los primeros 3 segundos."""
import sys,os,numpy as np,soundfile as sf
from math import gcd
from scipy.signal import resample_poly,butter,sosfiltfilt
from scipy.ndimage import maximum_filter1d,uniform_filter1d
B,V,C,K,S=sys.argv[1:6];K=float(K);DV=float(sys.argv[6]) if len(sys.argv)>6 else 0.;MEJOR=37.0
def lee(f,SR=44100):
    x,sr=sf.read(f,always_2d=True);g=gcd(sr,SR);x=resample_poly(x,SR//g,sr//g,axis=0) if sr!=SR else x;return np.repeat(x[:,:1],2,1) if x.shape[1]==1 else x
SR=44100;b=lee(B);N=len(b);t=np.arange(N)/SR;D=N/SR;v=lee(V)
v=np.pad(v,((int(DV*SR),0),(0,0)));v=np.pad(v,((0,max(0,N-len(v))),(0,0)))[:N];c=lee(C);db=lambda x:10**(np.asarray(x)/20)
i=int(round((K-MEJOR)*SR));m=np.zeros((N,2));src=c[max(0,-i):];d=max(0,i);n=min(N-d,len(src));m[d:d+n]=src[:n]
fin=min(D,(d+n)/SR);e=np.sqrt(np.maximum(0,uniform_filter1d((v/np.abs(v).max()*.86)[:,0]**2,int(.05*SR))));h=np.clip(e/.03,0,1);q=uniform_filter1d(maximum_filter1d(h[::441],31),21);h=np.interp(np.arange(N),np.arange(len(q))*441,q)
z=float(np.flatnonzero(e>.008)[-1]/SR);ini=d/SR
CU=[(0,-20),(K-.9,-20),(K+.6,-4),(z+.1,-4),(z+.7,-1.5),(D+9,-1.5)]
DU=np.interp(t,[K-.9,K+.6],[0,float(os.environ.get('APARTA','3.5'))]);g=db(np.interp(t,*zip(*CU)))*db(-DU*h)
fa=np.interp(t,[ini,ini+(.5 if i<0 else .15)],[0,1])*(np.interp(t,[fin-1.6,fin],[1,0]) if fin<D-.05 else np.interp(t,[D-.9,D-.02],[1,0]))
CA=os.environ.get('CALLA');FU=os.environ.get('FUERTE')   # "a,b" segundos: silencio de la cancion (un chiste) o tramo sin voz donde sube (el rayo)
if FU:a_,b_=map(float,FU.split(','));g*=db(np.interp(t,[a_-.1,a_+.15,b_-.1,b_+.15],[0,2.6,2.6,0]))
if CA:a_,b_=map(float,CA.split(','));g*=np.interp(t,[a_,a_+.07,b_,b_+.9],[1,0,0,1])
m*=(g*fa)[:,None];f=lambda x,a,z_:sosfiltfilt(butter(2,[a,z_],'band',fs=SR,output='sos'),x,axis=0)
m-=f(m,900,5500)*(.5*h*np.interp(t,[K-.9,K+.6],[.4,1]))[:,None]
y=b+m;lim=db(-1.5);p=np.abs(y).max(1);w=int(.006*SR);r=np.minimum(1,lim/np.maximum(maximum_filter1d(p,2*w+1),1e-9));r=uniform_filter1d(r,w);y*=r[:,None];y=np.clip(y,-lim,lim)
sf.write(S,y,SR,subtype='PCM_24');R=lambda x,a,z_:20*np.log10(np.sqrt((x[int(a*SR):int(z_*SR)]**2).mean())+1e-9)
print(S.split('/')[-1],f'dura {D:.2f} | cancion de {ini:.2f} a {fin:.2f} (empieza en su segundo {max(0,-i)/SR:.2f}) | sube en {K:.2f}');print('  base/cancion dB cada 6 s:',' '.join(f'{int(s)}:{R(b,s,min(s+6,D)):.0f}/{R(m,s,min(s+6,D)):.0f}' for s in range(0,int(D)-2,6)),'| limitador max',round(-20*np.log10(r.min()),1))
