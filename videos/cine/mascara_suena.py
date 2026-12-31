"""python mascara_suena.py voz67.wav inicio.wav musica.wav salida.wav [sin] : la voz de pipo, los sonidos ya hechos del inicio (13.7 s), pocos sonidos nuevos y la cancion
(entra suave en 48.4, cuando se habla de esa persona, y su mejor parte cae con el rayo)"""
import sys,os
A0='/home/user/sistema-toppers/videos/sabias-que/audio';sys.path.insert(0,A0);AR=sys.argv[:];sys.argv=['mascara_suena.py','x','x']
exec(open(A0+'/efectos.py').read().replace("__file__","'"+A0+"/efectos.py'").replace("FIN=30. if CORTO else 45.667","FIN=63.2083"))
RA=57.05   # la cancion llega a su mejor parte con la invitacion; su silencio cae en 56.45, con «y nadie te pregunto»
rng=np.random.default_rng(12);ru=lambda d:rng.standard_normal(n_(d))
def puerta(t,g=-17,k=1.,nombre=''):   # rechina bajito y cierra
    d=.9;q=tt(d);f=(210+60*np.sin(q*9)+40*q)*k;x=filt(np.sign(np.sin(TAU*np.cumsum(f)/SR))*(.6+.4*np.sin(TAU*31*q)),350,1900)*env(d,[(0,0),(.15,.7),(.6,.5),(d,0)]);A(x,t,g-7,.2,name=nombre)
def madera(t,g,k=1.,nombre=''):A(modal(np.array([180,410,760])*k,[.06,.035,.02],[1,.6,.35],.3,.7,int(t*31)),t,g,0,small=-13,name=nombre);A(sub(.2,140*k,80,.02,.05,1.6,.3),t,g-3)
def loza(t,g,k=1.,nombre=''):A(modal(np.array([1240,2310,3720])*k,[.05,.03,.02],[1,.5,.3],.35,.4,int(t*53)),t,g,.1,small=-14,name=nombre)
# 1 el pasillo
A(filt(ru(3.6),70,420)*env(3.6,[(0,0),(.5,.7),(3.0,1),(3.6,0)]),13.1,-25,name='aire del pasillo')
for i in range(4):A(sub(.16,120,70,.02,.05,1.6,.3),13.95+i*.525,-20-(.6*i),(-1)**i*.15,name='paso' if i==0 else '')
# 2 la puerta y el osito
puerta(17.0,-14,1.,'rechina la puerta')
# 3 y 4 corazones
for i,(t,n) in enumerate(((18.95,69),(19.23,72),(19.51,76))):camp(t,n,-17,(-1)**i*.3,1.1,'corazon %d'%(i+1))
aire(21.45,.4,-21,1600,300,-.4,2,'se apaga uno',.3)
for t in(22.55,23.35):golpe(t,-17,-15,'latido',70)
# 5 lampara
tic(24.21,-15,.8);tic(24.47,-12,.8);A(sub(1.1,60,50,.1,.5,1.6,.3),24.47,-21,name='lampara')
lluvia(24.05,42.35,[(24.05,0),(24.6,.75),(28.2,.7),(28.5,.15),(32.2,.15),(32.5,.9),(36,.8),(42,.7),(42.35,0)],-31)
# 6 la mesa
camp(25.85,76,-20,-.35,1.,'silla de ella');camp(27.05,81,-20,.35,1.,'silla del hijo')
# 7 los cometas
A(brillo(3.4,[(0,3),(1.6,9),(3.4,2)],5),28.4,-23,name='dos cometas')
# 8 el golpe de luz
A(barrido(.5,[(0,300),(.48,3800),(.5,3800)],1.2,[(0,0),(.46,1),(.5,0)],7),32.1,-17,name='se acerca el golpe');A(sub(1.5,95,34,.09,.5,2.2,.4),32.60,-8,name='golpe de luz')
for i,(t,k) in enumerate(((32.72,1.),(32.95,1.3),(33.4,.85))):loza(t,-17-i,k,'loza')
# 9 y 10 solo, y se pone la mascara
A(sub(2.2,52,40,.4,1.,1.6,.3),34.3,-19,name='se queda solo');loza(37.45,-16,.62,'mascara puesta')
# 11 sombra y 12 lagrima
glup(42.0,-19,-.1,1.5,'lagrima')
# 13 y 14
d=.42;q=tt(d);vb=filt(np.sign(np.sin(TAU*152*q))*(np.sin(TAU*12*q)>-.3),110,900)*env(d,[(0,0),(.02,1),(.38,1),(d,0)]);A(vb,44.35,-22,.45,name='vibra el telefono');A(vb,44.95,-23,.45)
loza(46.4,-17,.62,'se la vuelve a poner');pop(47.55,-15,1.2,'bien')
# 15 tocan la puerta
for i,t in enumerate((49.0,49.3,49.6)):madera(t,-13-i*.6,1.,'tocan' if i==0 else '')
for i in range(3):A(sub(.14,110,70,.02,.04,1.5,.3),51.0+i*.42,-22-2*i,.3+.2*i,name='se va' if i==0 else '')
# 16 la mascara se rompe y se llena de oro
A(sub(.6,130,48,.05,.18,2.,.4),52.90,-10,name='cae la mascara');crac(52.92,-14,3,'se quiebra');A(brillo(1.9,[(0,14),(1.9,3)],9),53.05,-22,name='oro')
# 18 el rayo
# 19 abre la puerta y llegan los comentarios
puerta(57.2,-17,1.12,'abre la puerta')
for t,k in((58.95,1.),(59.5,1.15),(60.05,1.3),(60.55,1.45)):pop(t,-17,k,'comentario')
N=M.N;t=np.arange(N)/SR
def lee(f,des=0.):
    x,sr=sf.read(f,always_2d=True);from math import gcd;g=gcd(sr,SR);x=resample_poly(x,SR//g,sr//g,axis=0) if sr!=SR else x;x=np.repeat(x,2,1) if x.shape[1]==1 else x;k=n_(abs(des));x=np.vstack([np.zeros((k,2)),x]) if des>0 else x[k:] if des<0 else x;return np.pad(x,((0,max(0,N-len(x))),(0,0)))[:N]
voz=filt(lee(AR[1]),70);voz=voz/np.abs(voz).max()*.86;ini=lee(AR[2]);RA,ANC=float(os.environ.get('RA',RA)),float(os.environ.get('ANC',33.9));mus=lee(AR[3],RA-ANC);mus/=np.sqrt((mus[n_(RA+.3):n_(RA+4.5)]**2).mean())/.13;fx=filt(M.out(),35)+ini
from scipy.ndimage import maximum_filter1d,uniform_filter1d
e=np.sqrt(media((voz**2).mean(1),.05));h=np.clip(e/.03,0,1);q=uniform_filter1d(maximum_filter1d(h[::441],31),21);h=np.interp(np.arange(N),np.arange(len(q))*441,q)
CUR=[(0,-90),(48.2,-60),(49.6,-11),(55.4,-9),(57.0,-5),(60.6,-4),(61.0,0),(62.3,-1),(63.15,-60)]
if os.environ.get('CUR'):CUR=eval(os.environ['CUR'])   # otra cancion: curva propia de volumen (segundo, dB)
mus*=db(np.interp(t,*zip(*CUR)))[:,None]*db(-float(os.environ.get('DUCK',3.5))*h)[:,None];fx*=db(-4.0*h-float(os.environ.get('FXG',0)))[:,None]
hu=(.5*h)[:,None];mus-=filt(mus,900,5500)*hu;fx-=filt(fx,900,5500)*hu*.6
y=voz+fx+(0 if len(AR)>5 else mus);y*=float(os.environ.get('GAN','1'));k=n_(.3);y[-k:]*=np.linspace(1,0,k)[:,None];sf.write(AR[4],limitar(y),SR,subtype='PCM_24');print(len(M.log),'sonidos con nombre');[print(f'{a:6.2f} {n}') for a,n,_ in sorted(M.log)]
