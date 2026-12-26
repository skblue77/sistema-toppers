"""Sonidos de la tanda 20: diamantes, contador de radiacion, maullido, gorila, tranvia, patin, bate y maquina de hospital."""
from tanda19 import *
def diamantes(a,b,g=-19,n='llueven diamantes',den=7,s=0):
    """gotitas de vidrio que caen y suenan afinadas"""
    r=rng(900+s);t=a;i=0
    while t<b-.05:camp(t,[76,79,83,84,88,91,95][int(r.integers(7))],g-4*r.random(),1.2*r.random()-.6,.35,n if i==0 else '');t+=(.5+r.random())/den;i+=1
def contador(a,b,g=-22,den=16,n='contador de radiación',s=0):
    """chasquidos sueltos, como los del aparato que mide radiacion"""
    r=rng(940+s);t=a;i=0
    while t<b-.02:A(modal([1300,2600,4200],[.006,.004,.003],[1,.6,.3],.02,.6,i),t,g-5*r.random(),.3*r.random()-.15,name=n if i==0 else '');t+=r.exponential(1/den)+.012;i+=1
def maulla(t,g=-15,p=0,k=1.,n='miau',d=.5,triste=0):
    """miau hecho con codigo: sube, abre y cae"""
    f=lambda q:(560*k)*(1+(.34-.1*triste)*np.sin(np.pi*np.minimum(1,q*1.15))-(.18+.22*triste)*q);am=lambda q:np.minimum(1,q*9)*np.minimum(1,(1-q)*3.2)
    q=tt(d)/d;ph=TAU*np.cumsum(f(q)*(1+.012*np.sin(TAU*6*tt(d))))/SR
    x=sum(a*np.sin((i+1)*ph) for i,a in enumerate((1,.75,.55,.32,.2,.12,.07)));A(norm(filt(x*am(q),420,4800)),t,g,p,small=-13,name=n)
def gorila(t,g=-15,p=0,n='gorila',m=2,k=1.,caida=0):
    """uh uh grave y tranquilo; caida = triste"""
    for i in range(m):
        d=.24+.1*caida;q=tt(d)/d;F0=(150*k)*(1+.2*np.sin(np.pi*q)-(.12+.25*caida)*q);ph=TAU*np.cumsum(F0)/SR
        x=np.sin(ph)+.5*np.sin(2*ph)+.22*np.sin(3*ph)+.1*np.sin(4*ph)+.12*filt(rng(960+i).standard_normal(len(q)),200,900);am=np.minimum(1,q*8)*np.minimum(1,(1-q)*3)
        A(norm(filt(x*am,90,1500)),t+i*(d+.09),g-1.5*(i==0),p,small=-14,name=n if i==0 else '')
def patin(a,b,g=-19,p0=-.4,p1=.4,n='monopatín'):
    """ruedas chicas sobre el piso"""
    d=b-a;x=filt(rng(970).standard_normal(n_(d)),500,2600)*(.7+.3*np.sin(TAU*13*tt(d)));A(norm(x)*env(d,[(0,0),(.08,1),(d-.15,1),(d,0)]),a,g,(p0+p1)/2,small=-16,name=n);[toque(a+.12+.31*i,g-1,p0+(p1-p0)*i/max(1,int(d/.31)),.7,'',i) for i in range(int((d-.1)/.31))]
def auto20(t,d=1.0,g=-15,p=0,n='carro',f=52):
    """motor que se acerca y para"""
    q=tt(d)/d;F0=f*(1+.5*np.sin(np.pi*q));ph=TAU*np.cumsum(F0)/SR;x=sum(np.sin((i+1)*ph+i)/(i+1)**.8 for i in range(9))+.5*filt(rng(981).standard_normal(len(q)),100,700)
    A(norm(filt(x*np.sin(np.pi*q)**.7,40,1200)),t,g,p,small=-16,name=n)
def frena(t,d=.4,g=-14,p=0,n='frenazo'):
    """llantas o ruedas de tranvia que chillan"""
    q=tt(d)/d;ph=TAU*np.cumsum(1750*(1-.12*q)*(1+.006*np.sin(TAU*31*tt(d))))/SR;x=np.sin(ph)+.5*np.sin(1.51*ph)+.6*filt(rng(985).standard_normal(len(q)),1200,4200);A(norm(filt(x*np.minimum(1,q*12)*np.minimum(1,(1-q)*6),700,5200)),t,g,p,small=-13,name=n)
def maquina(a,b,cada=.95,g=-23,p=.3,n='máquina del hospital'):
    """bip suave que se repite"""
    t=a;i=0
    while t<b-.1:pip(t,g,.09,880,n if i==0 else '',p);t+=cada;i+=1
def bateo(t,g=-8,p=0,n='¡la batea!'):
    """bate de madera contra la pelota"""
    madera(t,g,p,1.5,n,3);madera(t+.004,g-4,p,.8,'',5);golpe(t,g-6)
def tranv20(t,g=-8,n='choque'):
    """golpe seco con vidrios; corto, sin gritos"""
    golpe(t,g,nombre=n);vidrio(t+.02,g-4,1.,2,-.2);crac13(t+.05,g-6,.2)
def zumbe(a,b,g=-24,f=110,n='brilla en lo oscuro',p=0):
    """zumbido electrico bajito"""
    d=b-a;w=tt(d);x=np.sin(TAU*f*w)+.5*np.sin(TAU*2.01*f*w)+.3*np.sin(TAU*3.02*f*w);A(norm(x*(.8+.2*np.sin(TAU*3*w)))*env(d,[(0,0),(.2,1),(d-.25,1),(d,0)]),a,g,p,small=-14,name=n)
