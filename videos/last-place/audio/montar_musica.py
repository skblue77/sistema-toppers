"""Monta la cancion de LAST PLACE y compone la musica de los recuerdos.
uso: python montar_musica.py cancion.wav carpeta_de_pistas carpeta_salida      (todo a 44.1 kHz)
carpeta_de_pistas: drums.wav bass.wav other.wav vocals.wav (la misma cancion separada con demucs)
salida: musica.wav (la cancion) y recuerdo.wav (cajita, piano y cuerdas con la MISMA melodia de la cancion, sin ritmo)
Es la cancion del primer video (WHY NOT NOW?). Se corta en el trompo, calla durante los recuerdos y vuelve en el primer cuadro de la remontada."""
import sys,os,numpy as np,soundfile as sf,soxr
from sonidos import *
from tiempo import Z,vid,FIN,PULSO as B,P as Q,V
from scipy.signal import stft,istft
E={k:float(vid(v)) for k,v in Z['E'].items()};N=n_(FIN)
PS=.585135;GS=21.321;k=B/PS          # pulso real de la cancion y golpe donde vuelve su ritmo (medidos). 0.3 % mas rapida: dos pulsos = 35 cuadros exactos
def carga(f):
    x,sr=sf.read(f,always_2d=True);assert sr==SR,f;return soxr.resample(x,sr,sr*k,'VHQ')
x=carga(sys.argv[1]);PI={n:carga(os.path.join(sys.argv[2],n+'.wav')) for n in('drums','bass','other','vocals')};SAL=sys.argv[3];os.makedirs(SAL,exist_ok=True)
G=lambda n:GS*k+B*n                  # pulso n de la cancion. -36..-20 primera parte (bombo cada medio pulso) | -20..-4 tono suspendido que cae | 0..64 el golpe, con un micro-silencio en 15, 31, 47 y 63
C=.010                               # cruce que termina justo antes del golpe
def corta(src,a,b,fi=C,fo=C):        # del pulso a al b; entra un pelo antes para que el golpe quede entero
    i=n_(G(a)-.004-fi);s=src[max(0,i):n_(G(b)-.004)].copy();s=np.pad(s,((max(0,-i),0),(0,0)));n,m=max(1,n_(fi)),max(1,n_(fo));s[:n]*=np.sin(np.linspace(0,np.pi/2,n))[:,None];s[-m:]*=np.cos(np.linspace(0,np.pi/2,m))[:,None];return s
out=np.zeros((N,2))
def pon(s,t,g=0,fi=C):               # t = segundo del video donde cae el golpe
    i=n_(t-.004-fi);s=s[max(0,-i):];i=max(0,i);s=s[:N-i];out[i:i+len(s)]+=s*db(g)
def filtro(s,pts,o=2):               # paso bajo que se mueve: pts [(segundo, Hz)]
    f,t,Y=stft(s.T,SR,nperseg=2048,noverlap=1536);a=np.array(pts,float);fc=np.exp(np.interp(t,a[:,0],np.log(a[:,1])));H=1/np.sqrt(1+(f[:,None]/fc[None])**(2*o));_,y=istft(Y*H[None],SR,nperseg=2048,noverlap=1536);y=y.T[:len(s)];return np.pad(y,((0,len(s)-len(y)),(0,0)))
cur=lambda n,pts:db(np.interp(np.arange(n)/SR,*zip(*pts)))[:,None]
# ======== 1. LA CARRERA ========
A=1.6                                # la primera parte de la cancion viene 3 dB mas baja que el golpe
s=corta(x,-23.7,-20.75,.05,.03);d=len(s)/SR;s=filtro(s,[(0,420),(d*.5,560),(d,1500)]);pon(s*cur(len(s),[(0,3),(d,5.5)]),Q(-3.7),0,.05)       # el semaforo: el bombo suena apagado, como dentro del casco. cada luz cae en un bombo; despues, silencio
s=corta(PI['other'],-36,-35.5)+corta(PI['drums'],-32,-31.5)[:len(corta(PI['other'],-36,-35.5))];pon(s,Q(0),A)                                 # se apagan las luces: GOLPE (el primer bombo de la grabacion entra debil; aqui, uno entero)
pon(corta(x,-35.5,-20.75,C,.02),Q(.5),A)
s=corta(PI['other'],-20.75,-20,.02,.02);pon(filtro(s,[(0,2600),(1,1500)]),Q(15.25),A-1,.02)                                                    # el micro-silencio de la cancion: se va el ritmo y queda el tono. el lo mira
pon(corta(x,-28,-20),Q(16),A)                                                                                                              # GOLPE: TOO LATE lo pasa
s=corta(x,-20,-3.6,C,.8);d=len(s)/SR;s=filtro(s,[(0,12000),(1.0,7000),(3.2,2600),(6.3,1500),(d,900)]);pon(s*cur(len(s),[(0,A),(.6,A),(1.8,4.5),(4.5,3.5),(6.3,2),(d,1)]),Q(24))                                            # el trompo: la propia cancion se cae y deja un tono que baja y se apaga solo, hasta la cabina a oscuras
# ======== 2. LA REMONTADA ========
s=corta(PI['drums'],-24,-22,.02,.03);d=len(s)/SR;s=filtro(s,[(0,300),(d*.6,600),(d,2400)]);pon(s*cur(len(s),[(0,-9),(d,3)]),V(-3),A,.02)            # el motor arranca y el bombo vuelve de lejos
s=corta(x,-1,0,.02,.002);d=len(s)/SR;pon(s*cur(len(s),[(0,6),(d,3)]),V(-1),0,.02)                                                              # la subida de la cancion
pon(corta(x,0,20),V(0));pon(corta(x,24,32),V(20))                                                                                          # VUELVE. micro-silencios: con mama y papa (15) y justo antes de la meta (27)
pon(corta(x,32,35),V(28))
s=corta(x,35,38);y=filtro(s,[(0,1300),(1.2,1500),(1.75,8000)]);pon(.42*s+.60*y,V(31),.5)                                                        # dentro del casco: un poco mas lejos, sin perderse
pon(corta(x,38,44),V(34))
s=corta(x,44,47.2,C,.5);m=corta(PI['other']+PI['vocals'],44,47.2,C,.5);d=len(s)/SR;w=np.interp(np.arange(len(s))/SR,[0,.45,1.1],[1,.35,0])[:,None];pon(s*w+filtro(m,[(0,4000),(d,900)])*(1-w)*cur(len(s),[(0,3),(d,-4)]),V(40))   # la foto se vuelve dibujo: el ritmo se disuelve y queda la melodia
s=corta(x,-1,0,.02,.002);pon(s,V(48),-1,.02)
s=x[n_(G(60)-.004-C):].copy();s[:n_(C)]*=np.sin(np.linspace(0,np.pi/2,n_(C)))[:,None];s[-n_(.5):]*=np.cos(np.linspace(0,np.pi/2,n_(.5)))[:,None];j=4*B+C;s=filtro(s,[(0,16000),(j+.05,16000),(j+.16,240),(9,240)])*cur(len(s),[(0,0),(j-.03,0),(j-.004,5),(9,5)]);pon(s,V(49))   # del golpe final queda solo el grave: el acorde lo pone la orquesta, en mayor. SO YOU WOULD NEVER GIVE UP: ultimo compas, micro-silencio y golpe final de la cancion
# que se oiga en el celular: el bajo de esta cancion vive por debajo de 60 Hz y ahi un telefono no llega. se le suman sus propios armonicos, y un poco de brillo
out[n_(V(0)-.012):n_(V(40))]*=db(.8)      # la vuelta pega mas que la salida
b=filt(out,32,150,2);e=np.sqrt(media((b**2).mean(1),.03))[:,None]+1e-4;arm=filt(np.tanh(2.6*b/(e*1.41+.012))*e,170,1100,2)
out=out+arm*db(1.0)+.42*filt(out,1400,7500,1)
sf.write(SAL+'/musica.wav',out,SR,subtype='FLOAT')
# ======== 3. LOS RECUERDOS: la melodia de la cancion contada despacito ========
# medida en la pista de melodia: Mib-Re, Mib-Re, Sol-Sol-Fa, Re sobre Do menor, Mi bemol, La bemol y Sol. (escrita un tono arriba: Re menor, Fa, Sib, La)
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
TEMA=[(0,77,.8),(.8,76,1.7),(2.5,77,.8),(3.3,76,1.7),(5,81,1.),(6,81,.6),(6.6,79,.9),(7.5,76,2.4)]
RESU=TEMA[:-1]+[(7.5,76,1.5),(9,77,1.6)]      # la misma, resuelta
def tema(prog,a,u,g,oct=0,vel=64,deja=1.25,L=TEMA,**kw):inst(prog,[(q*u,np.add(m,12*oct),d*u*deja,vel+(7 if i in(0,4) else 0)-(i%2)*3) for i,(q,m,d) in enumerate(L)],a,10.4*u+2.2,g,**kw)
def arpegio(prog,a,u,acordes,g,vel=46,pasos=(0,1,2,3,2,1),**kw):   # acordes [(u inicio, u fin, [notas])], una nota cada media u
    L=[]
    for q0,q1,ac in acordes:
        q=q0;i=0
        while q<q1-.01:L.append((q*u,ac[pasos[i%len(pasos)]%len(ac)],u*1.4,vel+(7 if i==0 else 0)-(i%2)*4));q+=.5;i+=1
    fin=acordes[-1][1]*u+2.4;inst(prog,L,a,fin,g,**kw)
CA,CR,LL,CO,NO,RA,EN=(E[n] for n in('cabina','carton','llaves','costura','nota','radio','enciende'))
# la cabina, a oscuras: las dos primeras notas de la melodia, sin terminar. el tono de la cancion va bajando y pasa por esas mismas notas
inst(0,[(0,[38,45],3.2,46),(.95,77,1.6,54),(2.1,76,2.2,48)],CA+.10,4.6,-11,name='piano: las dos primeras notas de la cancion, solas');nube('F',CA+1.6,CR+.6,-20,1.2,1.0)
# debajo del tono que queda solo cuando se cae la cancion: cuerdas graves y chelo, Re menor. sin ellas parece una sirena
TR,UL=E['trompo'],E['ultimo'];d=CA+.5-TR;inst(49,[(.35,[38,50,57,62],2.9,58),(3.15,[34,46,53,58,62],3.2,64),(6.2,[33,45,52,57],1.2,50)],TR,d+1.2,-14,[(0,0),(.4,0),(2.0,.7),(3.3,1.),(5.2,.8),(6.4,.35),(d,.1),(d+.8,0),(d+1.2,0)],name='cuerdas graves: se le cae la carrera');nube('F',TR+.3,UL+.5,-18,1.4,.8);nube('Bb',UL-.2,CA+.4,-18,.8,.9)
inst(42,[(0,50,1.6,62),(1.55,53,1.5,60),(3.0,50,1.4,54)],UL+.25,4.6,-16,[(0,0),(.4,.9),(2.8,1),(3.6,.3),(4.2,0),(4.6,0)],name='chelo')
# el carro de carton: cajita de musica, Fa mayor
u=.42;AC=[(0,2.5,[53,60,65,69]),(2.5,5,[50,57,65,69]),(5,7.5,[46,58,62,65]),(7.5,10,[48,55,60,64])]
tema(10,CR+.06,u,-9.5,name='cajita de musica: la misma melodia',vel=80);tema(10,CR+.06,u,-15.5,1,vel=70);arpegio(46,CR+.06,u,AC,-14,56);nube('F',CR-.95,CR+2.4,-19,1.0,.6);nube('Bb',CR+1.9,CR+3.4,-21,.5,.5);nube('F',CR+3.1,LL+.3,-21,.5,.6)
inst(48,[(0,[53,57,60,65],2.4*u,48),(2.5*u,[50,57,62,65],2.4*u,48),(5*u,[50,58,62,65],2.4*u,52),(7.5*u,[48,55,60,64],2.4*u,48)],CR,5.0,-18,[(0,0),(.7,1),(3.9,1),(4.6,0),(5,0)])
# las llaves: piano y chelo, Re menor
u=.55;DS=[(0,2.5,[38,50,57,65]),(2.5,5,[41,53,60,65]),(5,7.5,[46,53,58,65]),(7.5,10,[45,52,57,61])]
tema(0,LL+.02,u,-8.5,vel=68,name='piano: papa vende su carro');inst(0,[(q0*u,ac[0],(q1-q0)*u,52) for q0,q1,ac in DS]+[((q0+.5+.5*i)*u,ac[1+i%3],u*1.5,40+2*(i%3)) for q0,q1,ac in DS for i in range(4)],LL+.02,7.6,-13)
inst(42,[(0,57,2.5*u,58),(2.5*u,60,2.5*u,62),(5*u,62,1.6*u,66),(6.6*u,65,.9*u,66),(7.5*u,64,2.1*u,60)],LL+.02,6.6,-14,[(0,0),(.5,.7),(1.4,1),(4.6,1),(5.4,.35),(6.2,0),(6.6,0)],name='chelo')
inst(49,[(0,[50,57,65],2.4*u,52),(2.5*u,[53,57,60],2.4*u,54),(5*u,[53,58,62],2.4*u,56),(7.5*u,[52,57,61],2.2*u,50)],LL,6.6,-18,[(0,0),(1.2,.8),(4.4,1),(5.5,.5),(6.3,0),(6.6,0)]);nube('F',LL+1.0,LL+3.0,-21,.6,.6);nube('Bb',LL+2.6,LL+4.3,-21,.5,.5);nube('A',LL+3.9,CO+.3,-21,.6,.6)
# mama cose de madrugada: cajita mas suave, cancion de cuna, y al final descansa
u=.57;CN=[(0,2.5,[50,57,62,65]),(2.5,5,[48,55,60,64]),(5,7.5,[46,58,62,65]),(7.5,9,[48,55,58,64]),(9,10,[53,60,65,69])]
tema(10,CO+.05,u,-11.5,vel=68,L=RESU,name='cajita: mama cose de madrugada');tema(10,CO+.05,u,-17.5,1,vel=60,L=RESU);arpegio(8,CO+.05,u,CN,-18.5,42);inst(49,[(0,[50,57,65],2.4*u,50),(2.5*u,[48,55,60,64],2.4*u,52),(5*u,[46,58,62,65],2.4*u,56),(7.5*u,[48,55,58,64],1.4*u,54),(9*u,[53,57,60,65],1.2*u,54)],CO,7.0,-15.5,[(0,0),(.9,.8),(4.6,1),(5.6,.6),(6.3,0),(7,0)],name='cuerdas');nube('F',CO-.2,CO+1.6,-21,.6,.6);nube('Bb',CO+2.7,CO+4.4,-21,.5,.6);nube('F',CO+4.9,NO+.5,-20,.5,.7)
# la notita: la luz. Sib, Do y Re MAYOR (el acorde luminoso con que empieza la cancion); la melodia esta vez SUBE
LUZ=NO+.55;inst(48,[(0,[46,58,62,65,70],1.15,74),(1.05,[48,55,60,64,67],1.0,78),(1.95,[50,57,62,66,69,74],1.0,84)],LUZ,3.6,-9.5,[(0,0),(.25,.8),(1.0,1),(2.3,1.1),(2.72,.25),(3.1,0),(3.6,0)],name='cuerdas: la nota se ilumina')
inst(52,[(0,[65,70,74],1.15,64),(1.05,[67,72,76],1.0,68),(1.95,[66,69,74],1.0,72)],LUZ,3.6,-13,[(0,0),(.5,.8),(2.3,1.1),(2.8,.2),(3.2,0),(3.6,0)],big=-7,name='coro');inst(0,[(0,[34,46],2.2,62),(.02,77,1.1,74),(1.05,79,.95,76),(1.95,[38,50,81],1.0,76),(2.35,86,.7,72)],LUZ,4.2,-9.5,big=-8)
inst(46,[(0,46,2,60),(.06,58,2,62),(.12,62,2,64),(.18,65,2,66),(.24,70,2,68),(.30,74,2,70)],LUZ,2.8,-14,big=-8);nube('Bb',NO,LUZ+1.1,-20,.5,.4);nube('D',LUZ+1.8,RA+.2,-20,.4,.5)
# la radio: nota sostenida que aprieta hasta que arranca
d=V(-1)-RA+.45;inst(44,[(0,[45,52],d-.2,62),(1.0,[57,64],d-1.2,58),(2.0,[69,76],d-2.2,58),(3.25,[73],d-3.4,62)],RA-.05,d+.5,-13,[(0,0),(.5,.4),(1.8,.7),(3.2,1.),(d-.1,1.5),(d+.02,0),(d+.5,0)],name='cuerdas en tremolo: aprieta');nube('A',RA-.1,EN+.4,-20,.8,.5)
# ======== 4. EL TROFEO Y EL CIERRE ========
c0=V(34);inst(48,[(0,[53,60,65,69],2.1*B,76),(2*B,[46,58,62,65],4.1*B,76),(6*B,[45,57,61,64],3*B,72)],c0,6.2,-12,[(0,0),(.4,.8),(4.0,1),(5.0,.9),(5.6,0),(6.2,0)],name='cuerdas: el trofeo');inst(52,[(0,[65,69,72],2.1*B,66),(2*B,[62,65,70],4*B,70),(6*B,[61,64,69],3*B,66)],c0,6.2,-15,[(0,0),(.6,.8),(4.3,1),(5.2,.6),(5.7,0),(6.2,0)],big=-7)
u=B;C0=V(43);CF=[(0,2,[41,53,57,60]),(2,4,[36,52,55,60]),(4,6,[34,53,58,62]),(6,10,[33,52,57,61])]
FN=[(0,77,.8),(.8,76,1.2),(2,77,.8),(2.8,76,1.2),(4,81,1.),(5,81,.5),(5.4,79,.7),(6,76,3.6),(10,[74,78,86],2.6)]
tema(0,C0,u,-7.5,vel=74,L=FN,name='piano: la melodia por fin termina, en mayor');tema(10,C0,u,-14,1,vel=62,L=FN[:-1]);inst(0,[(q0*u,ac[0],(q1-q0)*u,56) for q0,q1,ac in CF]+[((q0+.5+.5*i)*u,ac[1+i%3],u*1.4,46) for q0,q1,ac in CF[:3] for i in range(3)]+[(10*u,[26,38,50],2.4,66)],C0,8.4,-10,big=-8)
inst(49,[(0,[53,57,60,65],2.05*u,62),(2*u,[52,55,60,64],2.05*u,64),(4*u,[53,58,62,65],2.05*u,70),(6*u,[52,57,61,64,69],4.05*u,78),(10*u,[50,57,62,66,69,74],2.2,84)],C0-.05,8.4,-10.5,[(0,0),(.4,.8),(3.0,1.1),(3.6,1.),(5.8,1.),(5.95,1.3),(6.7,1.1),(7.3,0),(8.4,0)],name='cuerdas');inst(52,[(4*u,[65,70,74],2.05*u,60),(6*u,[64,69,73],4*u,62),(10*u,[66,69,74,78],2.,70)],C0,8.4,-16,[(0,0),(2.4,.7),(5.8,1),(6.7,1),(7.3,0),(8.4,0)],big=-7)
rec=M.out();sf.write(SAL+'/recuerdo.wav',rec,SR,subtype='FLOAT');open(SAL+'/hoja_musica.txt','w').write('\n'.join(f'{t:6.2f}s  {n}' for t,n,_ in sorted(M.log)))
for n,y in(('cancion',out),('recuerdo',rec)):print(n,'pico',round(float(np.abs(y).max()),2),' '.join(f'{int(a)}:{20*np.log10(np.sqrt((y[n_(a):n_(a+2)]**2).mean())+1e-6):.0f}' for a in range(0,int(FIN)-1,2)))
