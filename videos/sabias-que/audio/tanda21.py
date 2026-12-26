"""Sonidos de la tanda 21: burbujas, masa que se aplasta, tren de vapor, cascabeles de trineo, jadeo de perro y aplauso que crece."""
from tanda20 import *
def burbuja21(a,b,g=-20,den=5,n='burbujas',s=0):
    """globitos de aire que suben: tono corto que se va para arriba"""
    r=rng(1000+s);t=a;i=0
    while t<b-.08:
        d=.05+.05*r.random();q=tt(d)/d;f0=320+520*r.random();ph=TAU*np.cumsum(f0*(1+.9*q))/SR;A(norm(np.sin(ph)*np.minimum(1,q*8)*(1-q)**1.4),t,g-6*r.random(),1.2*r.random()-.6,small=-15,name=n if i==0 else '');t+=r.exponential(1/den)+.02;i+=1
def aplasta21(t,g=-13,p=0,n='la masa',k=1.,s=0):
    """masa blanda entre las manos: ruido humedo y grave"""
    d=.26/k;q=tt(d)/d;x=filt(rng(1020+s).standard_normal(len(q)),180*k,1500*k)*(.55+.45*np.sin(TAU*(9+14*q)*tt(d)))*np.sin(np.pi*q)**.6;A(norm(x),t,g,p,small=-13,name=n)
def tren21(a,b,g=-15,n='el tren',silba=1):
    """chuf chuf de vapor y silbato"""
    t=a;i=0
    while t<b-.08:
        d=.17;q=tt(d)/d;A(norm(filt(rng(1040+i).standard_normal(len(q)),140,2300)*np.minimum(1,q*14)*(1-q)**1.8),t,g-(0 if i%4==0 else 3.5),.15*(-1)**i,small=-15,name=n if i==0 else '');t+=.19;i+=1
    if silba:
        for o,d in((0,.32),(.4,.6)):
            q=tt(d)/d;x=sum(np.sin(TAU*f*tt(d)*(1+.004*np.sin(TAU*6*tt(d)))) for f in(587,740,880))+.3*filt(rng(1060).standard_normal(len(q)),700,3500);A(norm(x*np.minimum(1,q*12)*np.minimum(1,(1-q)*5)),a+.12+o,g-1,.2,small=-10,name='silbato del tren' if o==0 else '')
def cascabel21(a,b,cada=.29,g=-18,p=0,n='cascabeles del trineo'):
    """campanitas que suenan al trote"""
    t=a;i=0
    while t<b-.05:A(modal([3100,4300,5600,7200],[.09,.07,.05,.03],[1,.8,.6,.4],.16,.2,i),t,g-(0 if i%2==0 else 4),p+.12*(-1)**i,small=-14,name=n if i==0 else '');t+=cada/2;i+=1
def jadea21(a,b,g=-20,p=0,n='jadea',cada=.24):
    """perro que respira con la lengua afuera"""
    t=a;i=0
    while t<b-.1:
        d=.13;q=tt(d)/d;A(norm(filt(rng(1080+i).standard_normal(len(q)),500+350*(i%2),2600+700*(i%2))*np.sin(np.pi*q)),t,g-2*(i%2),p,small=-17,name=n if i==0 else '');t+=cada/2+.03;i+=1
def bebe21(t,g=-16,p=0,k=1.,n='bebé'):
    """gorjeo corto y contento, hecho con codigo"""
    for i in range(2):
        d=.2;q=tt(d)/d;f0=(430+90*i)*k*(1+.35*np.sin(np.pi*q));voz14(f0,np.sin(np.pi*q)**.7,g-1.5*(i==0),t+i*.24,p,n if i==0 else '',s=i)
