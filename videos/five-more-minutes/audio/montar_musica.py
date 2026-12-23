"""Monta la cancion de FIVE MORE MINUTES y compone la musica de la parte lenta.
uso: python montar_musica.py cancion.wav carpeta_de_pistas carpeta_salida      (todo a 44.1 kHz)
carpeta_de_pistas: drums.wav bass.wav other.wav vocals.wav (la misma cancion separada con demucs)
salida: musica.wav (la cancion) y lento.wav (piano, chelo y cuerdas con la MISMA melodia de la cancion, sin ritmo)
La cancion se cae cuando se va el ultimo, calla mientras DISCIPLINE entrena solo, vuelve cuando se prende la luz y vuelve otra vez en el instante en que le pega al balon."""
import sys,os,numpy as np,soundfile as sf,soxr
from sonidos import *
from tiempo import E,X,FIN,PULSO as B,P as Q,V,R as GO,S0,V0,R0
from scipy.signal import stft,istft
N=n_(FIN);PS=.585135;GS=21.321;k=B/PS          # pulso real de la cancion y golpe donde vuelve su ritmo (medidos). 0.3 % mas rapida: dos pulsos = 35 cuadros exactos
def carga(f):
    x,sr=sf.read(f,always_2d=True);assert sr==SR,f;return soxr.resample(x,sr,sr*k,'VHQ')
x=carga(sys.argv[1]);PI={n:carga(os.path.join(sys.argv[2],n+'.wav')) for n in('drums','bass','other','vocals')};SAL=sys.argv[3];os.makedirs(SAL,exist_ok=True)
G=lambda n:GS*k+B*n                  # pulso n de la cancion. -36..-20 primera parte | -20..-4 tono suspendido que cae | 0..64 el golpe, con un micro-silencio en 15, 31, 47 y 63
C=.010
def corta(src,a,b,fi=C,fo=C):
    i=n_(G(a)-.004-fi);s=src[max(0,i):n_(G(b)-.004)].copy();s=np.pad(s,((max(0,-i),0),(0,0)));n,m=max(1,n_(fi)),max(1,n_(fo));s[:n]*=np.sin(np.linspace(0,np.pi/2,n))[:,None];s[-m:]*=np.cos(np.linspace(0,np.pi/2,m))[:,None];return s
out=np.zeros((N,2))
def pon(s,t,g=0,fi=C):
    i=n_(t-.004-fi);s=s[max(0,-i):];i=max(0,i);s=s[:N-i];out[i:i+len(s)]+=s*db(g)
def filtro(s,pts,o=2):
    f,t,Y=stft(s.T,SR,nperseg=2048,noverlap=1536);a=np.array(pts,float);fc=np.exp(np.interp(t,a[:,0],np.log(a[:,1])));H=1/np.sqrt(1+(f[:,None]/fc[None])**(2*o));_,y=istft(Y*H[None],SR,nperseg=2048,noverlap=1536);y=y.T[:len(s)];return np.pad(y,((0,len(s)-len(y)),(0,0)))
cur=lambda n,pts:db(np.interp(np.arange(n)/SR,*zip(*pts)))[:,None]
# ======== 1. LA PRACTICA: uno por uno se van ========
A=1.6
s=corta(x,-23.75,-20.75,.05,.03);d=len(s)/SR;s=filtro(s,[(0,420),(d*.5,560),(d,1500)]);pon(s*cur(len(s),[(0,3),(d,5.5)]),Q(-3.75),0,.05)      # suena la practica: el ritmo todavia apagado
s=corta(PI['other'],-36,-35.5)+corta(PI['drums'],-32,-31.5)[:len(corta(PI['other'],-36,-35.5))];pon(s,Q(0),A)                               # GOLPE
pon(corta(x,-35.5,-20.75,C,.02),Q(.5),A)
s=corta(PI['other'],-20.75,-20,.02,.02);pon(filtro(s,[(0,2600),(1,1500)]),Q(15.25),A-1,.02)                                                  # micro-silencio: se apaga el reflector de TALENT
pon(corta(x,-32,-20.75,C,.02),Q(16),A)                                                                                                    # EXCUSES y EGO
s=corta(PI['other'],-20.75,-20,.02,.02);pon(filtro(s,[(0,2600),(1,1500)]),Q(27.25),A-1,.02)                                                  # micro-silencio: se apaga el de EGO
s=corta(x,-20,-7,C,1.4);d=len(s)/SR;s=filtro(s,[(0,9000),(.8,4200),(2.2,1500),(4,900),(d,600)]);pon(s*cur(len(s),[(0,A-1),(.6,A-1),(1.4,2.5),(2.4,0),(3.2,-6),(4.6,-13),(d,-20)]),S0)   # se queda solo: la cancion se cae y se apaga
# ======== 2. SE PRENDE LA LUZ: vuelve el ritmo ========
s=corta(x,-1,0,.02,.002);d=len(s)/SR;pon(s*cur(len(s),[(0,5),(d,3)]),V(-1),0,.02)
pon(corta(x,0,31,C,.012),V(0))                                                                                                            # las noches y la final. micro-silencio en 15: EGO la manda a la tribuna
s=corta(PI['other'],31,31.9,.004,.5);pon(filtro(s,[(0,3000),(.6,500)]),V(31),-3,.004)                                                        # salta: la cancion se queda sin aire
# ======== 3. EL GOL ========
s=corta(x,-1,0,.02,.002);d=len(s)/SR;pon(s*cur(len(s),[(0,3),(d,3)]),GO(-1),0,.02)
pon(corta(x,32,48),GO(0));pon(corta(x,48,50),GO(16))                                                                                       # le pega. micro-silencio en 15: el estadio queda a oscuras
s=x[n_(G(60)-.004-C):].copy();s[:n_(C)]*=np.sin(np.linspace(0,np.pi/2,n_(C)))[:,None];j=4*B+C;s=filtro(s,[(0,16000),(j+.05,16000),(j+.30,1100),(9,300)])*cur(len(s),[(0,0),(j-.03,0),(j-.004,2),(j+.5,0),(j+1.3,-14),(9,-44)]);pon(s,GO(18))   # ultimo compas, micro-silencio (se apaga todo) y golpe final
e=np.ones(N);e[n_(FIN-.25):]=np.cos(np.linspace(0,np.pi/2,N-n_(FIN-.25)));out*=e[:,None]
# que se oiga en el celular: se le suman al bajo sus propios armonicos, y un poco de brillo
out[n_(V(0)-.012):]*=db(.8)
b=filt(out,32,150,2);e=np.sqrt(media((b**2).mean(1),.03))[:,None]+1e-4;arm=filt(np.tanh(2.6*b/(e*1.41+.012))*e,170,1100,2)
out=out+arm*db(1.0)+.42*filt(out,1400,7500,1)
sf.write(SAL+'/musica.wav',out,SR,subtype='FLOAT')
# ======== 4. LA PARTE LENTA: la melodia de la cancion contada despacito ========
OT=PI['other'];ARM={'F':OT[n_(G(-32)):n_(G(-28))],'Bb':OT[n_(G(-28)):n_(G(-24))],'A':OT[n_(G(-24)):n_(G(-20))],'D':OT[n_(G(-35.5)):n_(G(-32))]}
def colchon(n,dur,seed=5,win=.34):
    import librosa
    s=ARM[n];h=np.stack([librosa.effects.harmonic(s[:,c],margin=4.) for c in(0,1)],1);m=int(win*SR)//2*2;w=(1-np.linspace(-1,1,m)**2)**1.25;r=np.random.default_rng(seed);y=np.zeros((n_(dur)+2*m,2));hop=m//2;q=(len(y)-m)//hop;stp=(len(h)-m)/max(1,q)
    for i in range(q):
        j=int(i*stp);f=np.fft.rfft(h[j:j+m]*w[:,None],axis=0);y[i*hop:i*hop+m]+=np.fft.irfft(np.abs(f)*np.exp(1j*r.uniform(0,TAU,f.shape)),axis=0)*w[:,None]
    y=y[m//2:m//2+n_(dur)];y=filt(filt(y,130),None,2600);return y/(np.sqrt((y**2).mean())+1e-9)*.1
M=Mezcla(FIN);U=M.add
def nube(n,a,b,g,fi=.8,fo=.8,seed=0):d=b-a;y=colchon(n,d,seed+int(a*10));t=tt(d)[:len(y)];U(y*(np.sin(np.pi/2*np.clip(t/fi,0,1))*np.sin(np.pi/2*np.clip((d-t)/fo,0,1)))[:,None],a,g,big=-10)
def inst(prog,notas,a,dur,g,e=None,big=-9,small=None,name=''):
    y=orq(notas,prog,dur);U(y*env(dur,e)[:,None] if e else y,a,g,small=small,big=big,name=name)
VE,CI,CA,DU=(E[n] for n in('velador','cinco','calle','duda'))
# entrena solo, a oscuras: bajo de piano y chelo, Re menor
inst(49,[(.25,[38,50,57,62],2.7,54)],S0,3.8,-15.5,[(0,0),(.6,.3),(1.5,1),(2.8,.7),(3.4,0),(3.8,0)],name='cuerdas graves: se quedo solo')
inst(0,[(0,[26,38],3.0,56),(.62,62,1.0,44),(1.2,65,1.6,46)],X['cae'],3.4,-12,name='piano: la chilena no sale')
# GO HOME, KID. FIVE MORE MINUTES. : primeras notas de la melodia, lentas
inst(0,[(0,[34,46,53],1.2,50),(.02,77,.70,60),(.70,76,1.0,54),(1.25,[33,45,52],1.3,50),(1.27,77,.62,58),(1.86,76,.9,50)],VE+.15,3.0,-9.8,name='piano: la melodia de la cancion, despacito')
inst(42,[(0,[58],1.25,56),(1.25,57,1.3,58)],VE+.1,3.0,-15,[(0,0),(.5,.8),(2.0,1),(2.6,.3),(3,0)],name='chelo')
inst(0,[(0,[38,50,57],2.2,52),(.10,69,.55,54),(.62,72,.5,56),(1.12,74,1.0,62)],CI+.15,2.6,-10.5,name='piano: los cinco dedos');nube('D',VE+.3,CA+.3,-20.5,.9,.5)
# el recuerdo: la misma melodia en mayor, con cajita de musica y guitarra; SUBE cuando la mama prende la luz
g_=[(i*.292,n,.9,52+4*(i%2)) for i,n in enumerate([46,58,62,65,70,65,62,58, 48,60,64,67,72,67,64])]
inst(24,g_,CA+.05,5.0,-13,[(0,1),(4.0,1),(4.45,.0),(5,0)],big=-10,name='guitarra: la calle')
inst(10,[(0,77,.55,72),(.58,76,.55,66),(1.17,77,.55,72),(1.75,81,.9,74),(2.34,79,.55,72),(2.92,79,.55,70),(3.50,84,.8,78)],CA+.05,5.0,-13,[(0,1),(4.3,1),(4.6,0),(5,0)],name='cajita de musica: la melodia, de niño')
inst(48,[(0,[46,58,62,65],2.3,60),(2.34,[48,60,64,67],2.2,72)],CA,5.0,-13.5,[(0,0),(.4,.7),(2.2,.8),(2.6,1.1),(4.3,1.0),(4.6,.1),(5,0)],name='cuerdas: el recuerdo');nube('Bb',CA,CA+2.5,-21,.4,.4)
# la duda: la mano en la palanca. cuerdas en tremolo que aprietan hasta que se prende la luz
d=V0-DU;inst(0,[(0,[33,45],1.9,58),(.05,69,.7,50),(.62,73,.7,54),(1.17,76,.8,62)],DU+.05,2.2,-11,name='piano: duda');inst(44,[(0,[57,64],d,60),(.7,[69,73,76],d-.7,64)],DU+.05,d+.5,-14.5,[(0,0),(.5,.5),(d-.35,1.1),(d-.06,1.25),(d+.01,0),(d+.5,0)],name='cuerdas en tremolo: la palanca')
# la chilena en camara lenta: una nota larguisima que crece, coro muy lejos
a=E['aire'];d=R0-a;inst(48,[(0,[57,69,76],d,64),(1.3,[61,73,81],d-1.3,66)],a+.05,d+.5,-14,[(0,0),(.7,.35),(1.4,.5),(d-.6,1.0),(d-.1,1.3),(d-.02,0),(d+.5,0)],name='cuerdas: esta en el aire')
inst(52,[(1.3,[69,73,76],d-1.3,60)],a+.05,d+.5,-16,[(0,0),(1.3,0),(2.4,.7),(d-.1,1.2),(d-.02,0),(d+.5,0)],big=-6,name='coro');inst(0,[(1.35,[33,45],2.4,64),(2.0,81,.6,56),(2.62,85,.6,58),(3.2,88,.7,64)],a,d,-12.5,name='piano: sube')
# el gol y el final: cuerdas encima de la cancion
u=B;c0=GO(0);inst(48,[(0,[46,58,62,65,70],4.05*u,84),(4*u,[45,57,61,64,69],4*u,78),(8*u,[53,57,60,65,69],4.05*u,76),(12*u,[50,57,62,65],3*u,66),(16*u,[46,58,62,65,70],2.05*u,78),(18*u,[45,57,61,64,69],3*u,82),(22*u,[38,50,57,62,66,69,74],1.4,88)],c0,14.4,-11,[(0,1),(12*u-.3,.9),(12*u,.6),(15*u,.6),(15*u+.1,.05),(16*u-.05,.05),(16*u,.9),(21*u,1.1),(21*u+.08,0),(22*u-.02,0),(22*u,1.2),(14.2,0),(14.4,0)],name='cuerdas: el gol')
inst(52,[(0,[65,70,74,77],4*u,74),(4*u,[64,69,73,76],3*u,70)],c0,5.0,-14,[(0,1),(3.2,.8),(4.3,0),(5,0)],big=-7,name='coro: el gol')
rec=M.out();sf.write(SAL+'/lento.wav',rec,SR,subtype='FLOAT');open(SAL+'/hoja_musica.txt','w').write('\n'.join(f'{t:6.2f}s  {n}' for t,n,_ in sorted(M.log)))
for n,y in(('cancion',out),('lento',rec)):print(n,'pico',round(float(np.abs(y).max()),2),' '.join(f'{int(a)}:{20*np.log10(np.sqrt((y[n_(a):n_(a+2)]**2).mean())+1e-6):.0f}' for a in range(0,int(FIN)-1,2)))
