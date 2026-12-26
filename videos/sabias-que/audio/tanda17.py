"""Sonidos de la tanda 17: pico en la piedra, cañon, radio, camara de fotos, dinero, monedas, cajon y pista de baile."""
from tanda16 import *
def pico(t,g=-13,p=.2,n='martillo en la piedra',s=0):
    """golpe de martillo en la roca, con piedritas"""
    k=1+.05*(s%3);A(modal(np.array([610,1180,1930,3150])*k,[.09,.06,.04,.025],[1,.7,.5,.35],.5,.9,int(t*13)+s),t,g,p,small=-11,name=n);A(sub(.12,140,70,.01,.035,1.8,.5),t,g-3,p)
    r=rng(1700+s);[toque(t+.07+.05*i+.03*r.random(),g-11-i,p+.2*(r.random()-.5),.7+.3*r.random(),'',i) for i in range(3)]
def picos(a,b,cada=.45,g=-13,p=.2,n='martillo en la piedra'):
    """martillazos seguidos"""
    t=a;i=0
    while t<b-.08:pico(t,g-.6*(i%2),p,n if i==0 else '',i);t+=cada;i+=1
def canonazo(t,g=-8,p=0,n='cañón'):
    """disparo grave y su humo"""
    d=.9;A(norm(filt(rng(int(t*71)).standard_normal(n_(d)),40,900))*env(d,[(0,0),(.006,1),(.12,.45),(.5,.12),(d,0)]),t,g,p,name=n);A(sub(.4,95,34,.03,.12,2.2,.6),t,g,p)
def radio(a,b,g=-22,n='radio sin señal',s=0):
    """estatica de radio que va y viene"""
    d=b-a;y=norm(filt(rng(1710+s).standard_normal(n_(d)),900,3400));q=np.arange(len(y))/SR;y=y*(.45+.55*np.abs(np.sin(TAU*1.7*q)*np.sin(TAU*.63*q+1)))
    A(y*env(d,[(0,0),(.05,1),(d-.1,1),(d,0)]),a,g,.1,small=-13,name=n)
def foto(t,g=-13,p=-.3,n='foto'):
    """disparo de la camara"""
    madera(t,g,p,2.2,n);roce(t+.03,.05,g-3,1800,8000,p,3);madera(t+.09,g-3,p,1.8);tono(t+.15,.5,2600,5200,g-15,.1,'',p)
def monedita(t,g=-15,p=.2,m=91,n='moneda'):
    """moneda que suena al caer"""
    camp(t,m,g,p,.5,n);camp(t+.07,m+5,g-1,p,.8)
def dinero(t,g=-12,p=.1,n='¡dinero!'):
    """caja que se abre"""
    madera(t,g-2,p,1.3,n);[camp(t+.06+.05*i,m,g-1,p+.1*i,.9) for i,m in enumerate((88,93,100))];[monedita(t+.3+.13*i,g-6,-.4+.3*i,90+2*i,'') for i in range(4)]
def cajon(t,d=.4,g=-15,p=0,n='cajón',cierra=1):
    """cajon de madera que corre"""
    roce(t,d,g-3,180,1500,p,7,n)
    if cierra:golpe(t+d,g+2)
def rompe(t,g=-12,p=0,n='rompe el papel'):
    """hoja que se parte en dos"""
    [roce(t+.045*i,.07,g-.7*i,900+260*i,8200,p-.2+.07*i,40+i,n if i==0 else '') for i in range(7)]
def baile(a,b,bpm=124,g=-15,n='pista de baile'):
    """bombo, platillo y bajo sencillos (hechos con codigo)"""
    q=60/bpm;t=a;i=0
    while t<b-.1:
        A(sub(.2,130,46,.02,.07,2.,.6),t,g+1,0,name=n if i==0 else '')
        if t+q/2<b-.1:roce(t+q/2,.05,g-7,6000,12000,.2*(-1)**i,60+i%5);tono(t+q/2,q*.42,(110,110,131,98)[(i//2)%4],(110,110,131,98)[(i//2)%4],g-4,.5)
        if i%2:roce(t,.11,g-4,1200,6500,0,70+i%4)
        t+=q;i+=1
def tictac(a,b,cada=.5,g=-17,p=.2,n='reloj'):
    """reloj de pared"""
    t=a;i=0
    while t<b-.05:madera(t,g-1.5*(i%2),p,(2.6,2.1)[i%2],n if i==0 else '',i);t+=cada;i+=1
