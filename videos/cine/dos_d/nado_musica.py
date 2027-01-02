"""python nado_musica.py sin.wav voz.wav musica_sin_voces.wav guia.wav salida.wav [ritmo] : «Ella le enseño a nadar» con la musica DESDE EL INICIO (pedido de pipo, 1 ene 9:55 p. m.).
sin.wav = mezcla sin musica (nado_suena.py ... sin). musica_sin_voces.wav = la guia sin los dialogos (demucs --two-stems vocals).
La guia trae el mismo golpe dos veces: 24.13 y 77.13 (52.999 s exactos). El de 77.13 cae con la zambullida (51.40) y asi la musica ya suena en el segundo 0; despues del golpe sigue el tramo largo del primero.
ritmo = 1.0826 para la version de YouTube (59.3 s): se acelera la voz, NO la musica."""
import sys,os,subprocess,numpy as np,soundfile as sf
from math import gcd
from scipy.signal import resample_poly,butter,sosfiltfilt
from scipy.ndimage import maximum_filter1d,uniform_filter1d
B,V,MU,G,S=sys.argv[1:6];K=float(sys.argv[6]) if len(sys.argv)>6 else 1.;SR=44100;db=lambda x:10**(np.asarray(x)/20)
def lee(f,k=1.):
    if k!=1.:o='/tmp/_rit_%d.wav'%os.getpid();subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-af',f'atempo={k}','-c:a','pcm_s24le',o],check=True);f=o
    x,sr=sf.read(f,always_2d=True);g=gcd(sr,SR);x=resample_poly(x,SR//g,sr//g,axis=0) if sr!=SR else x;return np.repeat(x[:,:1],2,1) if x.shape[1]==1 else x
b=lee(B,K);N=int(round(64.2/K*SR));b=np.pad(b,((0,max(0,N-len(b))),(0,0)))[:N];t=np.arange(N)/SR;D=N/SR
v=lee(V,K);d=int(.12/K*SR);v=np.pad(v,((d,0),(0,0)));v=np.pad(v,((0,max(0,N-len(v))),(0,0)))[:N]
e=np.sqrt(np.maximum(0,uniform_filter1d((v/np.abs(v).max()*.86)[:,0]**2,int(.05*SR))));h=np.clip(e/.03,0,1);q=uniform_filter1d(maximum_filter1d(h[::441],31),21);h=np.interp(np.arange(N),np.arange(len(q))*441,q)
H=51.40/K;P2=int(round(77.1290*SR));P1=P2-2337256;iH=int(round(H*SR));mu=lee(MU);g=lee(G)
def pon(x,p):   # el segundo p (muestra) de la musica cae en iH
    i=iH-p;y=np.zeros((N,2));a=max(0,i);s=x[max(0,-i):];n=min(N-a,len(s));y[a:a+n]=s[:n];return y
m=pon(mu,P2);m2=pon(g,P1)
# volumen parejo antes del golpe: los tramos suaves de la cancion se oyen igual que los fuertes
VO=np.sqrt((v[h>.5,0]**2).mean())*(np.sqrt((b[h>.5]**2).mean())/np.sqrt((v[h>.5]**2).mean()))
lento=np.sqrt(uniform_filter1d((m**2).mean(1),int(3.*SR))+1e-9);obj=VO*db(-float(os.environ.get('BAJO','6')))
n=np.clip(obj/lento,db(-16),db(9));fu=np.sqrt((m2[iH:iH+int(9*SR)]**2).mean());n2=.13*float(os.environ.get('FUERTE','1'))/fu
x=np.interp(t,[H-2.1,H-.9],[0,1]);n=np.exp(np.log(n)*(1-x)+np.log(n2)*x)   # se abre hacia el golpe
c=np.interp(t,[H+.10,H+.30],[0,1])[:,None];m=m*n[:,None]*(1-c)+m2*n2*c
p=lambda s:s/K;CU=[(0,-60),(.02,-3),(.35,2),(1.2,0),(p(36.5),0),(p(37.3),2.5),(p(47.5),2.5),(p(49.0),0),(H-1.0,-1),(H-.05,-1),(H,0),(p(62.6),0),(p(63.9),-60)]
m*=db(np.interp(t,*zip(*CU)))[:,None]*db(-float(os.environ.get('APARTA','3'))*h)[:,None]
f=lambda y,a,z:sosfiltfilt(butter(2,[a,z],'band',fs=SR,output='sos'),y,axis=0);m-=f(m,900,5500)*(.5*h)[:,None]
y=b+m;lim=db(-1.5);pk=np.abs(y).max(1);w=int(.006*SR);r=np.minimum(1,lim/np.maximum(maximum_filter1d(pk,2*w+1),1e-9));r=uniform_filter1d(r,w);y=np.clip(y*r[:,None],-lim,lim)
k=int(.35*SR);y[-k:]*=np.linspace(1,0,k)[:,None];sf.write(S,y,SR,subtype='PCM_24');R=lambda z,a,o:20*np.log10(np.sqrt((z[int(a*SR):int(o*SR)]**2).mean())+1e-9)
print(S,f'{D:.2f} s | golpe {H:.2f} | voz {20*np.log10(VO):.1f} dB | limitador max {-20*np.log10(r.min()):.1f} dB');print(' seg: sin musica/musica',' '.join(f'{s}:{R(b,s,min(s+3,D)):.0f}/{R(m,s,min(s+3,D)):.0f}' for s in range(0,int(D)-2,3)))
