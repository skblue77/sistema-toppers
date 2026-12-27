"""Sonidos de la tanda de Ano Nuevo: cohetes, tronadores lejanos, gente que celebra, campana de templo, hielo."""
from tanda21 import *
def revienta(t,g=-10,p=0,k=1.,n='cohete',s=0,chis=1):
    """el estallido: golpe grave con cuerpo de ruido y chispas que crujen"""
    r=rng(1100+s);d=1.1/k**.5;q=tt(d);x=filt(r.standard_normal(len(q)),45*k,900*k)*np.exp(-q/.16)+.7*filt(r.standard_normal(len(q)),700,5200)*np.exp(-q/.05);A(norm(x*np.minimum(1,q/.003)),t,g,p,small=-9,name=n);A(sub(.6,78*k,34,.10,.22,2.,.4),t,g-3,p)
    if chis:
        for i in range(16):
            u=t+.22+.75*r.random()**1.2;A(filt(r.standard_normal(n_(.012)),2500,11000)*np.exp(-tt(.012)/.003),u,g-13-7*r.random(),p+.5*(r.random()-.5))
def sube_coh(t0,g=-18,p=0,s=0,d=.6):
    """el silbido del cohete que sube; termina en t0"""
    q=tt(d);f=np.interp(q,[0,d*.7,d],[900,2300,2050])*(1+.012*np.sin(TAU*23*q));x=np.sin(TAU*np.cumsum(f)/SR)*.6+filt(rng(1140+s).standard_normal(len(q)),1800,6000)*.6;A(norm(x*np.minimum(1,q/.05)*np.interp(q,[0,d*.8,d],[.3,1,.15])),t0-d,g,p,small=-14)
def cohete22(t,g=-10,p=0,n='cohete',s=0,k=1.):sube_coh(t,g-8,p,s);revienta(t,g,p,k,n,s)
def fiesta22(a,b,g=-20,n='cohetes a lo lejos',s=0,den=1.7):
    """noche de cohetes: varios estallidos lejanos, cada uno por su lado"""
    r=rng(1180+s);t=a+.1;i=0
    while t<b-.25:revienta(t,g-5*r.random(),1.5*r.random()-.75,.8+.5*r.random(),n if i==0 else '',s*20+i,chis=i%2);t+=r.exponential(1/den)*.7+.2;i+=1
def gente22(a,b,g=-20,n='la gente celebra',s=0):
    """gritos de alegria hechos con codigo: muchas voces cortas que suben"""
    r=rng(1200+s);t=a
    for i in range(int((b-a)*7)):
        u=a+(b-a-.45)*r.random();d=.3+.25*r.random();q=tt(d)/d;f0=(190+230*r.random())*(1+.22*np.sin(np.pi*q));voz14(f0,np.sin(np.pi*q)**.6,g-6*r.random(),u,1.4*r.random()-.7,n if i==0 else '',s=1200+s*50+i)
def campana22(t,g=-10,p=0,n='campana del templo',k=1.,d=4.2):
    """campana grande de bronce, golpeada con tronco: parciales que laten"""
    q=tt(d);f=112*k;x=sum(a*np.sin(TAU*f*m*q+i)*np.exp(-q/e)*(1+.25*np.sin(TAU*(1.1+.5*i)*q)) for i,(m,a,e) in enumerate(((1,1,1.9),(2.02,.7,1.5),(2.74,.5,.9),(3.76,.34,.6),(5.4,.2,.32),(7.1,.12,.18))));A(norm(x*np.minimum(1,q/.004)*np.minimum(1,(d-q)/.4)),t,g,p,small=-8,name=n);A(sub(.2,95,60,.02,.08,1.6,.4),t,g-5,p)
def hielo22(t,g=-14,p=0,n='cruje el hielo',s=0):
    r=rng(1240+s)
    for i in range(6):crac13(t+.09*i+.05*r.random(),g-3*r.random(),p+.4*(r.random()-.5),n if i==0 else '',s*7+i,4)
def suena_reloj(t,m=12,cada=.42,g=-15,n='las doce'):
    for i in range(m):camp(t+cada*i,67 if i%2==0 else 64,g,.1,1.1,n if i==0 else '')
