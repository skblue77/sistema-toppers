"""Sonidos de la tanda 19: pato, brazadas, bicicleta, cadena, fuego que barre, brotes que salen y ballena que baja."""
from tanda18 import *
def cuac(t,g=-12,p=0,k=1.,n='cuac'):
    """cuac hecho con codigo: silaba nasal que cae"""
    f=lambda q:(330*k)*(1.18-.42*q);am=lambda q:np.minimum(1,q*14)*np.minimum(1,(1-q)*5)
    d=.26;q=tt(d)/d;F0=f(q);ph=TAU*np.cumsum(F0)/SR
    x=sum(a*np.sin((i+1)*ph) for i,a in enumerate((.5,.9,1,.85,.6,.5,.35,.25,.15)));A(norm(filt(x*am(q),380,5200)),t,g,p,small=-12,name=n)
def brazadas(a,b,cada=.42,g=-15,n='nada'):
    """brazos que entran al agua"""
    t=a;i=0
    while t<b-.1:roce(t,.24,g,500,4200,.3*(-1)**i,i,n if i==0 else '');bur(t+.08,g-5,.2*(-1)**i,.1,.4);t+=cada;i+=1
def pedalea(a,b,g=-20,p=0,n='bicicleta'):
    """cadena de bicicleta que gira"""
    cadena_b(a,b,11,g,p,n)
def barre(t,g=-9,n='el estallido'):
    """golpe grave y viento que barre; sin exagerar"""
    golpe(t,g,nombre=n);temblor13(t+.05,t+1.0,g-6,'',3);viento10(t+.1,t+1.5,g-8,4,'')
def brota(t,k=6,g=-15,n='brotan hojitas',m0=76,paso=.12):
    """hojitas que salen una por una"""
    for i in range(k):pop(t+paso*i,g-2,1.1+.06*i,n if i==0 else '');camp(t+paso*i+.02,m0+[0,2,4,7,9,12,14,16][i%8],g,.25*(-1)**i,.5)
def metal19(t,g=-14,p=0,n='la pulsera'):
    """cadenita de plata que suena"""
    for i in range(5):toque(t+.05*i,g-i,p+.08*(i-2),1.5+.12*i,n if i==0 else '',i)
