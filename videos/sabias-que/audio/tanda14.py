"""Efectos que comparten los videos de la tanda 14 (encima de tanda13.py). Todo hecho con codigo."""
from tanda13 import *
def voz14(f,am,g,t,p=0,n='',ar=(1,.6,.45,.3,.2,.12),ruido=0.,lo=200,hi=6000,s=0,small=-10):   # voz de animal: armonicos sobre una curva de tono
    ph=TAU*np.cumsum(f)/SR;y=sum(a*np.sin((i+1)*ph) for i,a in enumerate(ar))
    if ruido:y=y+ruido*filt(rng(900+s).standard_normal(len(f)),lo,hi)
    A(norm(filt(y,lo,hi)*am),t,g,p,small=small,name=n)
def rebuzno(t,g=-14,p=0,k=1.,n='rebuzno',m=2):   # hi-ho, hi-ho
    u=t
    for i in range(m):
        for d,a,b,r in((.26,560,690,.9),(.36,300,235,.25)):
            q=tt(d);f=np.interp(q,[0,d*.3,d],[a,b,b*.94])*k*(1+.03*np.sin(TAU*31*q));voz14(f,env(d,[(0,0),(.03,1),(d*.7,.8),(d,0)])*(.75+.25*np.sin(TAU*31*q)),g-1.5*i,u,p,n if u==t else '',ruido=r,s=i);u+=d+.02
def galope(a,b,g=-15,p0=-.2,p1=-.8,n='galope',s=0):
    t=a;i=0
    while t<b:
        w=(t-a)/max(.01,b-a);d=.09;A(norm(filt(rng(930+i%7+s).standard_normal(n_(d)),70,900))*env(d,[(0,0),(.004,1),(d,0)]),t,g-6*w,p0+(p1-p0)*w,small=-12,name=n if i==0 else '');t+=(.085,.085,.19)[i%3];i+=1
def relincho(t,g=-14,p=0,k=1.,n='relincho'):
    d=.85;q=tt(d);f=np.interp(q,[0,.12,.4,d],[700,1500,1150,520])*k*(1+.07*np.sin(TAU*14*q));voz14(f,env(d,[(0,0),(.05,1),(.55,.8),(d,0)])*(.7+.3*np.sin(TAU*14*q)),g,t,p,n,ruido=.5,s=3,hi=7000)
def trompa(t,g=-13,p=0,k=1.,n='elefante'):   # trompetazo de elefante
    d=.8;q=tt(d);f=np.interp(q,[0,.1,.35,.6,d],[330,520,640,600,380])*k*(1+.02*np.sin(TAU*24*q));voz14(f,env(d,[(0,0),(.05,1),(.6,.9),(d,0)]),g,t,p,n,ar=(1,.9,.8,.7,.55,.45,.35,.25),ruido=.5,lo=280,hi=5200,s=5)
def gaviota(t,g=-20,p=0,n='gaviotas',m=3,k=1.):
    for i in range(m):
        d=.26 if i else .4;q=tt(d);f=np.interp(q,[0,d*.25,d],[1050,1650,1080])*k*(1+.02*np.sin(TAU*36*q));voz14(f,env(d,[(0,0),(.02,1),(d*.6,.7),(d,0)]),g-2*i,t+.34*i+(.1 if i else 0),p+.1*(-1)**i,n if i==0 else '',ruido=.18,lo=700,hi=8000,s=7,small=-14)
def gemido(t,g=-17,p=0,k=1.,n='gemido',m=2):   # perrito que llora bajito
    for i in range(m):
        d=.34;q=tt(d);f=np.interp(q,[0,.1,d],[820,1080,700])*k*(1+.012*np.sin(TAU*8*q));voz14(f,env(d,[(0,0),(.05,1),(d*.6,.7),(d,0)]),g-1.5*i,t+.42*i,p,n if i==0 else '',ar=(1,.25,.08),lo=400,hi=5000,s=9,small=-13)
def ladra(t,g=-13,p=0,k=1.,n='ladrido',m=1):
    for i in range(m):
        d=.15;q=tt(d);f=np.interp(q,[0,.03,d],[380,620,260])*k;voz14(f,env(d,[(0,0),(.008,1),(.07,.7),(d,0)]),g,t+.24*i,p,n if i==0 else '',ruido=.7,lo=250,hi=4200,s=11+i)
def silbato(t,d=.5,g=-19,p=0,n='silbato'):   # arbitro
    q=tt(d);y=np.sin(TAU*2850*q+2.2*np.sin(TAU*34*q))+.6*np.sin(TAU*3120*q)+.12*filt(rng(941).standard_normal(len(q)),2000,8000);A(norm(y*(.65+.35*np.sin(TAU*34*q)))*env(d,[(0,0),(.012,1),(d-.05,.9),(d,0)]),t,g,p,small=-14,name=n)
def zap14(t,g=-12,p=0,n='rayo',s=0,tr=1):   # descarga y trueno
    d=.32;y=filt(rng(950+s).standard_normal(n_(d)),1200,11000);r=rng(960+s);am=np.repeat((r.random(32)>.35)*(.4+.6*r.random(32)),int(np.ceil(n_(d)/32)))[:n_(d)];A(norm(y*am)*env(d,[(0,0),(.002,1),(.12,.6),(d,0)]),t,g,p,small=-12,name=n)
    if tr:trueno13(t+.03,g+1,'')
def motor14(a,b,g=-22,p=.3,n='excavadora',s=0,f=27):
    d=b-a;q=tt(d);y=np.sin(TAU*f*q)+.7*np.sin(TAU*2*f*q)+.5*np.sin(TAU*3.02*f*q)+.9*filt(rng(970+s).standard_normal(len(q)),60,700)*(.55+.45*np.sign(np.sin(TAU*f*q)));A(norm(filt(y,45,1600))*env(d,[(0,0),(.12,1),(d-.18,.9),(d,0)]),a,g,p,small=-11,name=n)
def pita(t,k=3,g=-23,p=.35,n=''):   # maquina que retrocede
    for i in range(k):pip(t+.42*i,g,.2,1150,n if i==0 else '',p)
def arruga(t,g=-15,p=0,n='arruga el papel',s=0,m=7):
    for i in range(m):roce(t+.045*i,.07+.02*(i%3),g-1.2*(i%3),1500,9000,p+.08*(-1)**i,s+i,n if i==0 else '')
def crece(t,d,g=-18,p=0,n='crece',s=0):   # tallo que sube: madera chiquita y campanitas
    sube(t,d,g,260,900,s,p,n);[madera(t+d*(i+.5)/6,g-4,p,1.5+.12*i,'',i+s) for i in range(6)]
def viaja14(t,d,g=-18,p0=-.6,p1=.6,s=0,n=''):A(norm(filt(rng(985+s).standard_normal(n_(d)),300,3800))*env(d,[(0,0),(d*.5,1),(d,0)]),t,g,(p0+p1)/2,small=-14,name=n)
