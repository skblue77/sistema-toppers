"""Monta la cancion de WHO REACHES THE TOP? y compone la musica de la oracion.
uso: python montar_musica.py cancion.wav carpeta_de_pistas carpeta_salida      (todo a 44.1 kHz)
carpeta_de_pistas: drums.wav bass.wav other.wav vocals.wav (la misma cancion separada con demucs)
salida: musica.wav (la cancion) y oracion.wav (piano, chelo y cuerdas con la MISMA melodia de la cancion, sin ritmo)
Es la cancion del primer video. Se cae cuando cortan la cuerda, calla durante la oracion y vuelve en el primer cuadro del agarre."""
import sys,os,numpy as np,soundfile as sf,soxr
from sonidos import *
from tiempo import E,X,FIN,PULSO as B,P as Q,V
from scipy.signal import stft,istft
N=n_(FIN);PS=.585135;GS=21.321;k=B/PS          # pulso real de la cancion y golpe donde vuelve su ritmo (medidos). 0.3 % mas rapida: dos pulsos = 35 cuadros exactos
def carga(f):
    x,sr=sf.read(f,always_2d=True);assert sr==SR,f;return soxr.resample(x,sr,sr*k,'VHQ')
x=carga(sys.argv[1]);PI={n:carga(os.path.join(sys.argv[2],n+'.wav')) for n in('drums','bass','other','vocals')};SAL=sys.argv[3];os.makedirs(SAL,exist_ok=True)
G=lambda n:GS*k+B*n                  # pulso n de la cancion. -36..-20 primera parte (bombo cada medio pulso) | -20..-4 tono suspendido que cae | 0..64 el golpe, con un micro-silencio en 15, 31, 47 y 63
C=.010
def corta(src,a,b,fi=C,fo=C):        # del pulso a al b; entra un pelo antes para que el golpe quede entero
    i=n_(G(a)-.004-fi);s=src[max(0,i):n_(G(b)-.004)].copy();s=np.pad(s,((max(0,-i),0),(0,0)));n,m=max(1,n_(fi)),max(1,n_(fo));s[:n]*=np.sin(np.linspace(0,np.pi/2,n))[:,None];s[-m:]*=np.cos(np.linspace(0,np.pi/2,m))[:,None];return s
out=np.zeros((N,2))
def pon(s,t,g=0,fi=C):               # t = segundo del video donde cae el golpe
    i=n_(t-.004-fi);s=s[max(0,-i):];i=max(0,i);s=s[:N-i];out[i:i+len(s)]+=s*db(g)
def filtro(s,pts,o=2):               # paso bajo que se mueve: pts [(segundo, Hz)]
    f,t,Y=stft(s.T,SR,nperseg=2048,noverlap=1536);a=np.array(pts,float);fc=np.exp(np.interp(t,a[:,0],np.log(a[:,1])));H=1/np.sqrt(1+(f[:,None]/fc[None])**(2*o));_,y=istft(Y*H[None],SR,nperseg=2048,noverlap=1536);y=y.T[:len(s)];return np.pad(y,((0,len(s)-len(y)),(0,0)))
cur=lambda n,pts:db(np.interp(np.arange(n)/SR,*zip(*pts)))[:,None]
# ======== 1. LA COMPETENCIA ========
A=1.6                                # la primera parte de la cancion viene 3 dB mas baja que el golpe
s=corta(x,-23.75,-20.75,.05,.03);d=len(s)/SR;s=filtro(s,[(0,420),(d*.5,560),(d,1500)]);pon(s*cur(len(s),[(0,3),(d,5.5)]),Q(-3.75),0,.05)      # los faros: el bombo suena apagado, detras de la montaña. cada faro cae en un bombo; 5:00, silencio
s=corta(PI['other'],-36,-35.5)+corta(PI['drums'],-32,-31.5)[:len(corta(PI['other'],-36,-35.5))];pon(s,Q(0),A)                               # GOLPE: arrancan
pon(corta(x,-35.5,-20.75,C,.02),Q(.5),A)
s=corta(PI['other'],-20.75,-20,.02,.02);pon(filtro(s,[(0,2600),(1,1500)]),Q(15.25),A-1,.02)                                                  # micro-silencio: MOTIVATION suelta la cuerda
pon(corta(x,-32,-20.75,C,.02),Q(16),A)                                                                                                    # TALENT y EGO
s=corta(PI['other'],-20.75,-20,.02,.02);pon(filtro(s,[(0,2600),(1,1500)]),Q(27.25),A-1,.02)                                                  # micro-silencio: EGO corta la cuerda
s=corta(x,-20,-6,C,1.6);d=len(s)/SR;s=filtro(s,[(0,12000),(1.0,7000),(2.7,1700),(4.5,1000),(d,700)]);pon(s*cur(len(s),[(0,A),(.6,A),(1.4,4.5),(2.6,3),(3.6,-2),(5.2,-9),(d,-16)]),Q(28))   # la caida: la propia cancion se cae y deja un tono que baja y se apaga en la repisa
# ======== 2. LA VUELTA ========
s=corta(x,-1,0,.02,.002);d=len(s)/SR;pon(s*cur(len(s),[(0,5),(d,3)]),V(-1),0,.02)                                                            # la subida de la cancion, mientras FAITH esta en el aire
pon(corta(x,0,32),V(0))                                                                                                                  # VUELVE en el agarre. micro-silencios: DISCIPLINE se suelta (15) y suena la alarma (31)
pon(corta(x,48,52),V(32));pon(corta(x,56,60),V(36))                                                                                         # abre los ojos
s=x[n_(G(60)-.004-C):].copy();s[:n_(C)]*=np.sin(np.linspace(0,np.pi/2,n_(C)))[:,None];j=4*B+C;s=filtro(s,[(0,16000),(j+.05,16000),(j+.30,900),(9,300)])*cur(len(s),[(0,0),(j-.03,0),(j-.004,2),(j+.5,0),(j+1.3,-12),(9,-40)]);pon(s,V(40))   # WHICH ONE GETS YOU UP?: ultimo compas, micro-silencio y golpe final
e=np.ones(N);e[n_(FIN-.25):]=np.cos(np.linspace(0,np.pi/2,N-n_(FIN-.25)));out*=e[:,None]
# que se oiga en el celular: el bajo de esta cancion vive por debajo de 60 Hz y ahi un telefono no llega. se le suman sus propios armonicos, y un poco de brillo
out[n_(V(0)-.012):n_(V(44))]*=db(.8)
b=filt(out,32,150,2);e=np.sqrt(media((b**2).mean(1),.03))[:,None]+1e-4;arm=filt(np.tanh(2.6*b/(e*1.41+.012))*e,170,1100,2)
out=out+arm*db(1.0)+.42*filt(out,1400,7500,1)
sf.write(SAL+'/musica.wav',out,SR,subtype='FLOAT')
# ======== 3. LA ORACION: la melodia de la cancion contada despacito ========
# medida en la pista de melodia y escrita un tono arriba (Re menor, Fa, Sib, La). TRAS y TUN la devuelven al tono de la cancion
OT=PI['other'];ARM={'F':OT[n_(G(-32)):n_(G(-28))],'Bb':OT[n_(G(-28)):n_(G(-24))],'A':OT[n_(G(-24)):n_(G(-20))],'D':OT[n_(G(-35.5)):n_(G(-32))]}
def colchon(n,dur,seed=5,win=.34):   # la armonia de la propia cancion estirada: una nube, sin golpes
    import librosa
    s=ARM[n];h=np.stack([librosa.effects.harmonic(s[:,c],margin=4.) for c in(0,1)],1);m=int(win*SR)//2*2;w=(1-np.linspace(-1,1,m)**2)**1.25;r=np.random.default_rng(seed);y=np.zeros((n_(dur)+2*m,2));hop=m//2;q=(len(y)-m)//hop;stp=(len(h)-m)/max(1,q)
    for i in range(q):
        j=int(i*stp);f=np.fft.rfft(h[j:j+m]*w[:,None],axis=0);y[i*hop:i*hop+m]+=np.fft.irfft(np.abs(f)*np.exp(1j*r.uniform(0,TAU,f.shape)),axis=0)*w[:,None]
    y=y[m//2:m//2+n_(dur)];y=filt(filt(y,130),None,2600);return y/(np.sqrt((y**2).mean())+1e-9)*.1
M=Mezcla(FIN);U=M.add
def nube(n,a,b,g,fi=.8,fo=.8,seed=0):d=b-a;y=colchon(n,d,seed+int(a*10));t=tt(d)[:len(y)];U(y*(np.sin(np.pi/2*np.clip(t/fi,0,1))*np.sin(np.pi/2*np.clip((d-t)/fo,0,1)))[:,None],a,g,big=-10)
def inst(prog,notas,a,dur,g,e=None,big=-9,small=None,name=''):   # notas [(segundo desde a, midi o acorde, duracion, fuerza)]
    y=orq(notas,prog,dur);U(y*env(dur,e)[:,None] if e else y,a,g,small=small,big=big,name=name)
CA,RE,OR,LU,SA=(E[n] for n in('caida','repisa','oracion','luz','salto'))
# debajo del tono que queda solo cuando se cae la cancion: cuerdas graves y chelo, Re menor
inst(49,[(.25,[38,50,57,62],2.5,58)],CA,3.6,-15,[(0,0),(.5,.3),(1.6,1),(2.6,.7),(3.2,0),(3.6,0)],name='cuerdas graves: la caida')
# en la repisa, casi nada: un bajo de piano y el chelo
inst(0,[(0,[26,38],4.2,58),(1.65,[57],2.0,40),(2.1,[62],1.8,38)],RE+.55,5.2,-12.5,name='piano solo, a oscuras')
inst(42,[(0,50,2.2,56),(2.15,48,1.25,54)],RE+.5,4.2,-17,[(0,0),(.8,.8),(2.4,1),(3.1,.4),(3.6,0),(4.2,0)],name='chelo');nube('D',RE+.4,OR+.6,-20,1.1,.8)
# GOD... I CAN'T SEE THE TOP. : las primeras notas de la melodia, lentas, y quedan preguntando (La)
inst(0,[(0,[34,46,53],1.75,50),(.02,77,.95,62),(.95,76,1.0,54),(1.75,[33,45,52],1.9,50),(1.77,77,.85,60),(2.60,76,1.2,50)],OR+.15,4.4,-9.5,name='piano: la melodia de la cancion, despacito')
inst(42,[(0,[58],1.75,58),(1.75,57,1.8,60)],OR+.1,4.0,-14.5,[(0,0),(.6,.8),(2.6,1),(3.3,.35),(3.7,0),(4,0)],name='chelo');inst(49,[(0,[53,58,62],1.8,48),(1.75,[52,57,61],1.7,50)],OR+.1,3.9,-18.5,[(0,0),(.9,.8),(2.6,1),(3.3,.3),(3.7,0),(3.9,0)])
nube('Bb',OR,OR+2.2,-20,.6,.5);nube('A',OR+1.7,LU+.2,-20,.5,.5)
# I CAN. : la luz. Sib, Do y Re MAYOR; la melodia esta vez SUBE
u=LU+.15;inst(48,[(0,[46,58,62,65,70],1.02,72),(.98,[48,55,60,64,67],1.0,76),(1.92,[50,57,62,66,69,74],2.2,84)],u,5.0,-8.5,[(0,0),(.35,.8),(1.2,1),(2.4,1.1),(3.2,1.05),(3.75,.75),(4.0,0),(5,0)],name='cuerdas: baja la cuerda de luz')
inst(52,[(0,[65,70,74],1.02,62),(.98,[67,72,76],1.0,66),(1.92,[66,69,74,78],2.1,74)],u,5.0,-12,[(0,0),(.5,.7),(2.4,1.1),(3.6,.9),(4.0,0),(5,0)],big=-7,name='coro')
inst(0,[(0,[34,46],1.0,62),(.02,77,.95,72),(.98,[36,48],.95,64),(1.0,79,.9,74),(1.92,[38,50,81],1.2,80),(2.50,86,.7,72),(3.0,85,.5,66),(3.35,86,.9,70)],u,5.2,-9,big=-8,name='piano: la melodia sube')
inst(46,[(.0,46,2,58),(.06,58,2,60),(.12,62,2,62),(.18,65,2,64),(.24,70,2,66),(.30,74,2,68),(1.92,50,2,62),(1.98,62,2,64),(2.04,66,2,66),(2.10,69,2,68),(2.16,74,2,70),(2.22,78,2,72)],u,4.4,-14,big=-8,name='arpa');nube('Bb',LU,LU+1.3,-19,.4,.4);nube('D',LU+1.9,X['brinca']+.1,-18,.4,.25)
# el salto: aprieta y se calla con FAITH en el aire
d=X['brinca']-SA;inst(44,[(0,[57,64],d,62),(.55,[69,76],d-.55,64)],SA+.05,d+.5,-15,[(0,0),(.4,.5),(d-.35,1.1),(d-.05,1.25),(d+.03,0),(d+.5,0)],name='cuerdas en tremolo: toma impulso')
# ======== 4. LA CIMA Y EL CUARTO: cuerdas encima de la cancion ========
u=B;c0=V(24);inst(48,[(0,[46,58,62,65,70],4.05*u,82),(4*u,[45,57,61,64,69],3*u,78),(8*u,[38,57,62,65],4.05*u,66),(12*u,[46,58,62,65],4.05*u,70),(16*u,[45,57,61,64,69],3*u,76),(20*u,[38,50,57,62,66,69,74],1.6,88)],c0,13.4,-10,[(0,0),(.12,1),(3.6,.95),(4.0,.5),(4.6,.55),(7,.8),(9.6,1),(11.0,1),(11.2,.1),(11.6,.1),(11.68,1.2),(12.6,.7),(13.2,0),(13.4,0)],name='cuerdas: la cima')
inst(52,[(0,[65,70,74,77],4*u,74),(4*u,[64,69,73,76],3*u,70)],c0,5.0,-13,[(0,0),(.2,1),(3.2,.9),(4.05,0),(5,0)],big=-7,name='coro: juntos')
inst(10,[(8*u,77,.8*u,66),(8.8*u,76,1.2*u,60),(10*u,77,.8*u,66),(10.8*u,76,1.2*u,60),(12*u,81,u,70),(13*u,81,.5*u,66),(13.4*u,79,.7*u,66),(14*u,76,2*u,64)],c0,10.6,-17,name='cajita de musica: la melodia, en el cuarto')
rec=M.out();sf.write(SAL+'/oracion.wav',rec,SR,subtype='FLOAT');open(SAL+'/hoja_musica.txt','w').write('\n'.join(f'{t:6.2f}s  {n}' for t,n,_ in sorted(M.log)))
for n,y in(('cancion',out),('oracion',rec)):print(n,'pico',round(float(np.abs(y).max()),2),' '.join(f'{int(a)}:{20*np.log10(np.sqrt((y[n_(a):n_(a+2)]**2).mean())+1e-6):.0f}' for a in range(0,int(FIN)-1,2)))
