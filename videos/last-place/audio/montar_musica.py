"""Monta la cancion de LAST PLACE y compone la musica de los recuerdos.
uso: python montar_musica.py cancion.wav carpeta_de_pistas carpeta_salida      (todo a 44.1 kHz)
carpeta_de_pistas: drums.wav bass.wav other.wav vocals.wav (la misma cancion separada con demucs)
salida: musica.wav (el ritmo) y recuerdo.wav (piano, cajita y cuerdas con la MISMA melodia de la cancion, sin ritmo)
Todo sale de tiempos.json: la cancion se corta en el trompo, calla durante los recuerdos y vuelve en el primer cuadro de la remontada."""
import sys,os,json,numpy as np,soundfile as sf,soxr
from scipy.signal import stft,istft
from sonidos import *
Z=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tiempos.json')));B,BAR,E=Z['BEAT'],Z['BAR'],Z['E'];Q=lambda n:Z['G0']+BAR*n;R_=lambda n:Z['R0']+BAR*n;T=E['fin'];N=n_(T)
PS=1.550388;k=BAR/PS                 # compas real de la cancion (medido) -> compas de la animacion: 0.025 % mas rapida, no se nota
def carga(f):
    x,sr=sf.read(f,always_2d=True);assert sr==SR,f;return soxr.resample(x,sr,sr*k,'VHQ')
x=carga(sys.argv[1]);P={n:carga(os.path.join(sys.argv[2],n+'.wav')) for n in('drums','bass','other','vocals')};SAL=sys.argv[3];os.makedirs(SAL,exist_ok=True)
C=.012                               # cruce de 12 ms que termina justo antes del golpe
def trozo(src,a,b):return src[n_(a):n_(b)].copy()
def orilla(s,fi=C,fo=C):
    n,m=max(1,n_(fi)),max(1,n_(fo));s[:n]*=np.sin(np.linspace(0,np.pi/2,n))[:,None];s[-m:]*=np.cos(np.linspace(0,np.pi/2,m))[:,None];return s
out=np.zeros((N,2))
def pon(s,at):i=n_(at);s=s[:N-i];out[i:i+len(s)]+=s
def compases(c0,n,at,fi=C,fo=C,src=None,g=0):   # n compases de la cancion desde el compas c0; entra C antes del golpe para que el golpe quede entero
    s=trozo(x if src is None else src,max(0,BAR*c0-.004-fi),BAR*(c0+n)-.004);pon(orilla(s,fi,fo)*db(g),at-.004-fi if c0 else at)
def filtro(s,pts,o=2):
    """paso bajo que se mueve: pts [(segundo, Hz)]"""
    f,t,Y=stft(s.T,SR,nperseg=2048,noverlap=1536);a=np.array(pts,float);fc=np.exp(np.interp(t,a[:,0],np.log(a[:,1])));H=1/np.sqrt(1+(f[:,None]/fc[None])**(2*o));_,y=istft(Y*H[None],SR,nperseg=2048,noverlap=1536);y=y.T[:len(s)];return np.pad(y,((0,len(s)-len(y)),(0,0)))
def lento(s,pts):   # cinta: velocidad que cambia, pts [(segundo, velocidad)]
    a=np.array(pts,float);t=np.arange(n_(a[-1,0]))/SR;p=np.cumsum(np.interp(t,a[:,0],a[:,1]));p=p[p<len(s)-1];return np.stack([np.interp(p,np.arange(len(s)),s[:,c]) for c in(0,1)],1)
curva=lambda n,pts:db(np.interp(np.arange(n)/SR,*zip(*pts)))[:,None]
# ======== 1. LA CARRERA: semaforo -> ultimo lugar ========
s=trozo(x,BAR*7,BAR*8-.004);s=filtro(s,[(0,260),(.75,420),(1.35,1900),(1.53,7000)]);pon(orilla(s*curva(len(s),[(0,-15),(.8,-9),(1.5,-4)]),.25,C),Q(-1))           # el semaforo: la subida suena apagada, como dentro del casco
compases(8,2,Q(0));compases(4,4,Q(2));compases(8,3,Q(6))                               # verde = GOLPE; la subida (compas 7) cae en el careo con TOO LATE y el golpe cuando la pasa
s=trozo(x,BAR*11-.004-C,BAR*13);s=lento(s,[(0,1),(.10,1),(.55,.62),(1.0,.27),(1.45,.05),(1.5,.04)]);s=filtro(s,[(0,15000),(.2,9000),(.8,1500),(1.4,300)]);pon(orilla(s*curva(len(s),[(0,0),(.7,0),(1.2,-9),(1.45,-40)]),C,.05),Q(9)-.004-C)     # trompo: la cinta se frena y todo queda en silencio
# ======== 2. LA REMONTADA ========
a0=E['enciende'];s=trozo(x,BAR*7,BAR*8-.004);s=filtro(s,[(0,240),(.55,300),(.96,520),(1.25,2600),(1.5,11000)]);gol=len(s)/SR;s*=curva(len(s),[(0,-22),(.35,-13),(.95,-9),(1.25,-3.5),(gol-.085,-1.5),(gol-.075,-60),(gol,-60)]);pon(orilla(s,.2,.002),a0)                         # subida con el motor que arranca; un respiro de 75 ms antes del golpe
compases(8,5,R_(0))
mu=P['other']+P['vocals']+.35*filtro(P['bass'],[(0,190),(30,190)]);s=trozo(mu,BAR*13-.004-C,BAR*14-.004);s=filtro(s,[(0,5000),(1.1,2200),(1.5,9000)]);pon(orilla(s*curva(len(s),[(0,3),(1.5,5)])),R_(5)-.004-C)                    # el muro: se va la bateria, se oye a los papas
s=trozo(P['drums'],BAR*13+3*B-.004-C,BAR*14-.004);pon(orilla(s)*db(3),R_(5)+3*B-.004-C)                      # la bateria avisa en el ultimo tiempo
compases(14,2,R_(6));compases(6,1,R_(8))
s=trozo(x,BAR*7-.004-C,BAR*7+3*B);pon(orilla(s,C,.045),R_(9)-.004-C)                                # ultimo tiempo antes de la meta: SILENCIO
compases(8,1,R_(10))
s=trozo(x,BAR*9-.004-C,BAR*10-.004);s=filtro(s,[(0,850),(1.1,900),(1.5,7000)]);pon(orilla(s*curva(len(s),[(0,-1),(1.1,-1),(1.5,0)])),R_(11)-.004-C)     # dentro del casco: la musica llega de lejos
s=trozo(x,BAR*12-.004-C,BAR*15-.004);pon(orilla(s*curva(len(s),[(0,-1.5),(3.0,-3),(4.65,-4.5)]),C,C),R_(12)-.004-C)            # trofeo
s=trozo(P['bass']+P['other']+P['vocals'],BAR*15-.004-C,BAR*16);s=filtro(s,[(0,1400),(1.5,260)]);pon(orilla(s*curva(len(s),[(0,-5),(1.5,-26)]),C,.3),R_(15)-.004-C)   # el dibujo: el ritmo se disuelve
sf.write(SAL+'/musica.wav',out,SR,subtype='FLOAT')
# ======== 3. LOS RECUERDOS: la melodia de la cancion (La-Re-Do-Sib-La) contada despacito ========
ARM={n:trozo(P['other']+P['vocals']+.6*P['bass'],BAR*a,BAR*b) for n,a,b in(('Dm',4,5),('C',1,2),('F',2,3),('Am',3,4),('Bb',15,16))}
def colchon(n,dur,seed=5,win=.34):   # la armonia de la propia cancion estirada: una nube, sin golpes
    import librosa
    s=ARM[n];h=np.stack([librosa.effects.harmonic(s[:,c],margin=4.) for c in(0,1)],1);m=int(win*SR)//2*2;w=(1-np.linspace(-1,1,m)**2)**1.25;r=np.random.default_rng(seed);y=np.zeros((n_(dur)+2*m,2));hop=m//2;q=(len(y)-m)//hop;stp=(len(h)-m)/max(1,q)
    for i in range(q):
        j=int(i*stp);f=np.fft.rfft(h[j:j+m]*w[:,None],axis=0);y[i*hop:i*hop+m]+=np.fft.irfft(np.abs(f)*np.exp(1j*r.uniform(0,TAU,f.shape)),axis=0)*w[:,None]
    y=y[m//2:m//2+n_(dur)];y=filt(filt(y,130),None,2100);return y/(np.sqrt((y**2).mean())+1e-9)*.1
M=Mezcla(T);U=M.add
def nube(n,a,b,g,fi=.8,fo=.8,seed=0):d=b-a;y=colchon(n,d,seed+int(a*10));t=tt(d)[:len(y)];U(y*(np.sin(np.pi/2*np.clip(t/fi,0,1))*np.sin(np.pi/2*np.clip((d-t)/fo,0,1)))[:,None],a,g,big=-10)
def inst(prog,notas,a,dur,g,e=None,big=-9,small=None,name=''):   # notas [(segundo desde a, midi o acorde, duracion, fuerza)]
    y=orq(notas,prog,dur);U(y*env(dur,e)[:,None] if e else y,a,g,small=small,big=big,name=name)
TEMA=[(0,81,2),(2,74,3),(5,72,1),(6,70,2),(8,69,2.6)]      # el gancho de la cancion, medido en su pista de melodia
def tema(prog,a,u,g,oct=0,vel=64,deja=1.2,**kw):inst(prog,[(q*u,m+12*oct,d*u*deja,vel+(6 if i in(0,1) else 0)-2*i) for i,(q,m,d) in enumerate(TEMA)],a,11*u+2.2,g,**kw)
def arpegio(prog,a,u,acordes,g,vel=46,pasos=(0,1,2,3,2,1),**kw):   # acordes [(u inicio, u fin, [notas])], una nota cada media u
    L=[]
    for q0,q1,ac in acordes:
        q=q0;i=0
        while q<q1-.01:L.append((q*u,ac[pasos[i%len(pasos)]%len(ac)],u*1.4,vel+(7 if i==0 else 0)-(i%2)*4));q+=.5;i+=1
    fin=acordes[-1][1]*u+2.4;inst(prog,L,a,fin,g,**kw)
CA,CR,LL,CO,NO,RA,EN,CI=(E[n] for n in('cabina','carton','llaves','costura','nota','radio','enciende','cierre'))
# la cabina, a oscuras: dos notas y el silencio
inst(0,[(0,[38,45],3.2,44),(.95,81,2.2,50),(2.25,74,2.0,46),(3.05,72,1.0,40)],CA+.10,4.6,-13,name='piano: las primeras notas de la cancion, solas');nube('Dm',CA+.5,CR+.6,-21,1.6,1.0)
# el carro de carton: cajita de musica, Fa mayor
u=.42;AC=[(0,2,[53,60,65,69]),(2,5,[46,58,62,65]),(5,6,[45,57,60,65]),(6,8,[48,55,58,64]),(8,10,[53,60,65,69])]
tema(10,CR+.06,u,-10.5,name='cajita de musica: la misma melodia',vel=78);arpegio(46,CR+.06,u,AC,-15,54);nube('F',CR-.3,CR+2.2,-21,.9,.6);nube('Bb',CR+.8,CR+2.6,-22,.5,.6);nube('C',CR+2.3,CR+3.5,-22,.5,.5);nube('F',CR+3.2,LL+.3,-21,.5,.6)
inst(48,[(0,[53,57,60,65],1.0,46),(2*u,[50,58,62,65],1.5,48),(6*u,[52,58,60,67],.95,48),(8*u,[53,60,65,69],1.2,46)],CR,5.0,-19,[(0,0),(.7,1),(3.9,1),(4.6,0),(5,0)])
# las llaves: piano y chelo, Re menor
u=.55;DS=[(0,2,[38,50,57,65]),(2,5,[46,53,58,65]),(5,6,[41,53,60,65]),(6,8,[43,55,58,62]),(8,10,[45,52,57,64])]
tema(0,LL+.02,u,-9.5,vel=66,name='piano: papa vende su carro');inst(0,[(q0*u,ac[0],(q1-q0)*u,50) for q0,q1,ac in DS]+[((q0+.5+.5*i)*u,ac[1+i%3],u*1.5,38+2*(i%3)) for q0,q1,ac in DS for i in range(int((q1-q0)*2)-1)],LL+.02,7.6,-14)
inst(42,[(0,57,2*u,58),(2*u,62,1.5*u,64),(3.5*u,65,1.5*u,66),(5*u,64,u,62),(6*u,62,2*u,62),(8*u,64,1.6*u,58)],LL+.02,6.6,-15,[(0,0),(.5,.7),(1.4,1),(4.6,1),(5.4,.35),(6.2,0),(6.6,0)],name='chelo')
inst(49,[(0,[50,57,65],1.2,52),(2*u,[53,58,62],1.75,54),(5*u,[53,60,65],.6,52),(6*u,[55,58,62],1.15,54),(8*u,[52,57,64],1.3,50)],LL,6.6,-19,[(0,0),(1.2,.8),(4.4,1),(5.5,.5),(6.3,0),(6.6,0)]);nube('Dm',LL-.2,LL+1.5,-22,.6,.6);nube('Bb',LL+1.0,LL+3.1,-22,.5,.5);nube('Am',LL+4.2,CO+.3,-22,.6,.6)
# mama cose de madrugada: cajita mas suave, cancion de cuna
u=.57;CN=[(0,2,[50,57,62,65]),(2,5,[46,58,62,65]),(5,6,[48,57,60,65]),(6,8,[48,55,58,64]),(8,10,[53,60,65,69])]
tema(10,CO+.05,u,-12.5,vel=66,name='cajita: mama cose de madrugada');arpegio(8,CO+.05,u,CN,-19.5,42);inst(49,[(0,[50,57,65],1.3,50),(2*u,[46,58,62,65],1.8,54),(5*u,[48,57,60,65],.65,52),(6*u,[48,55,58,64],1.2,54),(8*u,[53,57,60,65],1.5,54)],CO,7.0,-16.5,[(0,0),(.9,.8),(4.6,1),(5.6,.6),(6.3,0),(7,0)],name='cuerdas');nube('Dm',CO-.2,CO+1.4,-22,.6,.6);nube('Bb',CO+1.0,CO+3.2,-22,.5,.6);nube('F',CO+4.2,NO+.5,-21,.6,.7)
# la notita: la luz. cuerdas y coro, y la melodia esta vez SUBE
LUZ=NO+.55;inst(48,[(0,[53,60,65,69],1.15,74),(1.05,[46,58,62,65,70],1.0,78),(1.95,[48,55,60,64,67],1.0,82)],LUZ,3.6,-10.5,[(0,0),(.25,.8),(1.0,1),(2.3,1.1),(2.72,.25),(3.1,0),(3.6,0)],name='cuerdas: la nota se ilumina')
inst(52,[(0,[65,69,72],1.15,64),(1.05,[65,70,74],1.0,68),(1.95,[64,67,72],1.0,70)],LUZ,3.6,-14,[(0,0),(.5,.8),(2.3,1.1),(2.8,.2),(3.2,0),(3.6,0)],big=-7,name='coro');inst(0,[(0,[41,53],2.2,62),(.02,81,1.2,74),(1.05,86,.95,76),(1.72,84,.4,66),(1.95,[48,84],1.0,72),(2.35,88,.7,70)],LUZ,4.2,-10.5,big=-8)
inst(46,[(0,53,2,60),(.06,60,2,62),(.12,65,2,64),(.18,69,2,66),(.24,72,2,68),(.30,77,2,70)],LUZ,2.8,-15,big=-8);nube('F',NO,LUZ+1.2,-20,.5,.5)
# la radio: nota sostenida que aprieta hasta que arranca
d=EN-RA+.1;inst(44,[(0,[45,52],d-.2,62),(1.0,[57,64],d-1.2,58),(2.0,[69,76],d-2.2,56)],RA-.05,d+.6,-15,[(0,0),(.5,.4),(1.8,.7),(d-.35,1.25),(d-.1,.5),(d+.05,0),(d+.6,0)],name='cuerdas en tremolo: aprieta');nube('Am',RA-.1,EN+.1,-22,.8,.4)
# ======== 4. EL TROFEO Y EL CIERRE ========
c0=R_(12);inst(48,[(0,[50,57,62,65],1.5,74),(BAR,[48,55,60,64],1.5,76),(2*BAR,[53,60,65,69],1.5,80),(3*BAR,[46,58,62,65],1.5,70)],c0,7.2,-15,[(0,0),(.4,.8),(4.5,1),(6.0,.9),(6.6,0),(7.2,0)],name='cuerdas: el trofeo');inst(52,[(0,[62,65,69],1.5,66),(BAR,[60,64,67],1.5,68),(2*BAR,[60,65,69],1.5,72)],c0,5.6,-18,[(0,0),(.6,.8),(4.3,1),(5.1,0),(5.6,0)],big=-7)
F1=R_(17);P2=.5*BAR;inst(0,[(0,[46,53],BAR,54),(.02,74,P2,66),(P2,77,P2*1.1,66),(BAR,[48,55],BAR,56),(BAR+.02,76,P2,68),(BAR+P2,79,P2*1.1,68),(2*BAR,[41,53,60],3,64),(2*BAR+.02,[69,81],2.8,76),(3*BAR,[29,41],2.,50),(3*BAR+.02,77,2,60)],R_(15),7.6,-10,big=-8,name='piano: la melodia por fin se resuelve en Fa mayor')
arpegio(10,R_(15),B,[(0,4,[58,65,70,74]),(4,8,[60,64,67,76]),(8,12,[65,69,72,77]),(12,13,[77,81,84,89])],-18,56,name='cajita');inst(49,[(0,[46,58,62,65],BAR,62),(BAR,[48,55,60,64],BAR,66),(2*BAR,[41,53,60,65,69],2.9,72)],R_(15)-.1,6.6,-14,[(0,0),(.5,.8),(3.0,1.1),(4.4,1),(5.9,0),(6.6,0)]);inst(52,[(0,[65,69,72,77],2.6,60)],F1,3.4,-18,[(0,0),(.5,.8),(1.7,.9),(2.8,0),(3.4,0)],big=-7)
rec=M.out();sf.write(SAL+'/recuerdo.wav',rec,SR,subtype='FLOAT');open(SAL+'/hoja_musica.txt','w').write('\n'.join(f'{t:6.2f}s  {n}' for t,n,_ in sorted(M.log)))
for n,y in(('ritmo',out),('recuerdo',rec)):print(n,' '.join(f'{int(a)}:{20*np.log10(np.sqrt((y[n_(a):n_(a+2)]**2).mean())+1e-6):.0f}' for a in range(0,int(T)-1,2)))
