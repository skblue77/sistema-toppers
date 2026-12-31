"""python nado_suena.py voz.wav guia.wav salida.wav [sin] : voz completa de pipo + pocos sonidos + (sin la palabra «sin») la musica guia. La musica solo sirve para sincronizar: pipo pone el audio original en TikTok."""
import sys,os
A0='/home/user/sistema-toppers/videos/sabias-que/audio';sys.path.insert(0,A0);AR=sys.argv[:];sys.argv=['nado_suena.py','x','x']
exec(open(A0+'/efectos.py').read().replace("__file__","'"+A0+"/efectos.py'").replace("FIN=30. if CORTO else 45.667","FIN=64.2"))
V=.12;v=lambda s:s+V;R=lambda s:np.random.default_rng(s)
def agua(t,d,g,f0=300,f1=2600,s=0,nombre='',pan=0):   # chapoteo: soplo de agua y gotas que caen
    y=filt(R(s).standard_normal(n_(d)),f0,f1)*env(d,[(0,0),(.03,1),(d*.3,.45),(d,0)]);A(norm(y),t,g,pan,small=-14,name=nombre)
    for i,z in enumerate(R(s+9).uniform(.08,d*.8,4)):A(norm(np.sin(TAU*np.cumsum(np.interp(tt(.07),[0,.07],[700+300*i,1500+200*i]))/SR)*np.exp(-tt(.07)/.018)),t+z,g-9,pan+.2*(-1)**i,small=-12)
def gota(t,g,k=1.,nombre=''):f=np.interp(tt(.12),[0,.03,.12],[900*k,1500*k,1750*k]);A(norm(np.sin(TAU*np.cumsum(f)/SR)*np.exp(-tt(.12)/.03)),t,g,.1,small=-10,big=-8,name=nombre)
def burbujas(t,n,d,g,s=0,nombre=''):
    for i,z in enumerate(np.sort(R(s).uniform(0,d,n))):f=R(s+i).uniform(260,620);q=tt(.10);A(norm(np.sin(TAU*np.cumsum(f*(1+1.2*q/.1))/SR)*np.exp(-q/.028)),t+z,g-R(s+i+50).uniform(0,6),R(s+i).uniform(-.5,.5),small=-14,name=nombre if i==0 else '')
def trueno(t,g,s=0,nombre=''):d=2.6;A(norm(filt(R(s).standard_normal(n_(d)),28,220)*env(d,[(0,0),(.05,1),(.3,.55),(.55,.8),(1.3,.3),(d,0)])),t,g,big=-9,name=nombre);A(norm(filt(R(s+1).standard_normal(n_(.5)),200,2400)*env(.5,[(0,0),(.02,1),(.5,0)])),t,g-9)
def reja(t,g,s=0,nombre=''):
    for i in range(6):A(modal(np.array([1150,1830,2710,3900])*(1+.05*i),[.05,.035,.02,.012],[1,.7,.5,.3],.18,.5,s+i),t+i*.045+.01*R(s+i).random(),g-i*1.6,.3,small=-13,name=nombre if i==0 else '')
def fondo(a,b,g,f0,f1,p,s=0,nombre=''):cubre(v(a),v(b),p,norm(filt(R(s).standard_normal(n_(b-a)),f0,f1)),g,nombre)
# la clase
agua(.05,.9,-17,s=1,nombre='patalea');agua(1.15,.8,-19,s=2);fondo(0,2.3,-31,150,900,[(0,1),(2.2,1),(2.42,0)],3,'piscina')
# el reflejo
A(sub(2.0,66,41,.25,.9,1.8,.3),v(2.5),-13,name='algo no cuadra');aire(v(3.0),.7,-22,200,1100,0,4,'da la vuelta',.7)
# la cabina
lluvia(v(4.42),v(8.45),[(v(4.42),.35),(v(6.88),.35),(v(6.96),1),(v(8.3),1),(v(8.45),0)],-25);trueno(v(7.22),-13,5,'trueno');trueno(v(8.05),-19,8)
# la reja
reja(v(8.75),-19,1,'suben la reja');reja(v(9.95),-21,7)
# desde arriba
fondo(10.78,13.8,-31,150,900,[(v(10.78),0),(v(11.0),1),(v(13.7),1),(v(13.8),0)],6);agua(v(11.0),.8,-20,s=4,nombre='flota')
# la piscina vacia
for t,k in((14.25,1.),(15.05,.94),(15.85,1.05)):gota(v(t),-17,k,'gota en la piscina vacia' if k==1. else '')
golpe(v(16.4),-15,-11,'nunca sintio nada',80)
# el recuerdo
aire(v(22.0),.6,-19,180,900,0,7,'el recuerdo');burbujas(v(22.05),6,1.1,-20,11,'burbujas')
# la cafeteria
A(modal([1650,2740,4120],[.05,.03,.015],[1,.6,.3],.2,.4,3),v(23.55),-20,-.3,small=-12,name='taza')
for i,t in enumerate((24.7,25.15,25.55,25.9)):tic(v(t),-16-i*.5,.8)
clon(v(26.42),-21,.8,0,'apagan');A(modal([420,760,1210],[.05,.03,.02],[1,.6,.4],.15,.6,5),v(26.72),-17,small=-14,name='letrero')
# la lluvia
lluvia(v(25.6),v(32.15),[(v(25.6),0),(v(26.8),.4),(v(27.25),.45),(v(27.32),1),(v(32.0),1),(v(32.15),0)],-24)
for i,t in enumerate((29.86,30.30,30.73,31.17,31.60)):agua(v(t),.22,-17-i*.4,250,2200,20+i,'corre' if i==0 else '')
# el telefono
for i in range(2):A(norm(np.sign(np.sin(TAU*148*tt(.13)))*env(.13,[(0,0),(.01,1),(.11,1),(.13,0)])),v(32.55)+i*.2,-25,small=-16,name='vibra el telefono' if i==0 else '')
# la cancion
tic(v(36.5),-14,.55);pop(v(36.56),-20,.6,'le da play')
# la familia
for t,k in((39.15,1.),(39.95,1.12)):A(modal(np.array([2100,3480,5200])*k,[.06,.035,.02],[1,.55,.3],.2,.35,int(t)),v(t),-22,.2,small=-12,name='platos' if k==1. else '')
# la mano
for t in(41.75,42.6,43.4):golpe(v(t),-16,-15,'latido' if t<42 else '',70)
# amanece
aire(v(44.1),1.4,-25,300,1500,0,5,'viento',.6)
for i,t in enumerate((48.45,48.72,48.98)):gota(v(t),-17-i,.75+.12*i,'caen las flores' if i==0 else '')
# al agua
D0=51.28;aire(v(D0),.55,-15,200,2200,0,12,'se dejan caer',.95);A(sub(1.6,110,34,.05,.6,2.,.4),v(D0),-8,name='al agua');agua(v(D0),1.6,-13,180,1900,31)
fondo(51.3,64.0,-29,40,320,[(v(51.3),0),(v(51.7),1),(v(62.4),1),(v(63.9),0)],14,'bajo el agua');burbujas(v(51.5),12,2.6,-19,41,'burbujas');burbujas(v(56.4),6,1.6,-21,60);A(sub(1.0,70,44,.1,.4,1.8,.3),v(57.7),-14,name='se sueltan');burbujas(v(59.2),7,3.4,-23,77)
N=M.N;t=np.arange(N)/SR
def lee(f,des=0.):
    x,sr=sf.read(f,always_2d=True);from math import gcd;g=gcd(sr,SR);x=resample_poly(x,SR//g,sr//g,axis=0) if sr!=SR else x;x=np.repeat(x,2,1) if x.shape[1]==1 else x;k=n_(abs(des));x=np.vstack([np.zeros((k,2)),x]) if des>0 else x[k:] if des<0 else x;return np.pad(x,((0,max(0,N-len(x))),(0,0)))[:N]
voz=filt(lee(AR[1],V),70);voz=voz/np.abs(voz).max()*.86;fx=filt(M.out(),35)
from scipy.ndimage import maximum_filter1d,uniform_filter1d
e=np.sqrt(media((voz**2).mean(1),.05));h=np.clip(e/.03,0,1);q=uniform_filter1d(maximum_filter1d(h[::441],31),21);h=np.interp(np.arange(N),np.arange(len(q))*441,q)
fx*=db(-4.5*h)[:,None];fx-=filt(fx,900,5500)*(.5*h)[:,None]*.6;y=voz+fx
if len(AR)<5:   # guia: el golpe de la musica (24.13 de la referencia) cae con la zambullida; antes suena lejos, como en un audifono, desde «su cancion favorita»
    ALZA=v(51.28)-24.13;m=lee(AR[2],ALZA);m/=np.sqrt((m[n_(52):n_(62)]**2).mean())/.13;m*=db(np.interp(t,[0,49.85,50.5,51.2,51.4,62.6,63.9],[-90,-90,-14,-5,0,0,-60]))[:,None]
    l=lee(AR[2],v(36.65)-24.2);l/=np.sqrt((l[n_(38):n_(47)]**2).mean())/.15;l=filt(l,160,1100)*db(np.interp(t,[0,36.6,37.6,46.6,48.2,48.21],[-90,-60,-13,-13,-60,-90]))[:,None]*db(-3*h)[:,None];y=y+m+l
y*=float(os.environ.get('GAN','1'));k=n_(.35);y[-k:]*=np.linspace(1,0,k)[:,None];sf.write(AR[3],limitar(y),SR,subtype='PCM_24');print(len(M.log),'sonidos con nombre');[print(f'{a:6.2f} {n}') for a,n,_ in sorted(M.log)]
