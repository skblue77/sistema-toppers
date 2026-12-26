"""Sonidos de la tanda 16: aerosol, trompa que acaricia, sonidito de elefante, aplausos, hojas y orquesta."""
from tanda15 import *
def aerosol(t,d=.45,g=-17,p=.2,n='chorrito'):
    """lata que se agita y lanza su chorro"""
    [toque(t-.36+.09*i,g-3,p,.6,'',i) for i in range(3)];gas13(t,t+d,g,n,2,2200,9500)
def aro(t,g=-13,p=.3,n='rebota en el aro'):
    """el balon pega en el aro"""
    A(modal(np.array([420,780,1310,2050]),[.22,.15,.1,.06],[1,.7,.5,.3],.4,.7,int(t*13)),t,g,p,small=-11,name=n)
def red(t,g=-13,p=.3,n='¡entra!'):
    """la red cuando entra el balon"""
    roce(t,.26,g,900,7000,p,5,n);roce(t+.1,.2,g-4,500,4200,p,6)
def aplausos(a,b,g=-19,n='aplausos',s=0,den=60):
    """muchas palmadas sueltas, hechas con ruido"""
    r=rng(1600+s);d=b-a;N=n_(d)+n_(.1);y=np.zeros(N)
    for i in range(int(d*den)):
        k=int(r.random()*(N-n_(.05)));q=tt(.035);f=900+1500*r.random();z=filt(r.standard_normal(len(q)),f*.6,f*1.9)*np.exp(-q/.007);y[k:k+len(z)]+=z*(.35+.65*r.random())
    A(norm(y)*env(N/SR,[(0,0),(min(.35,d*.3),1),(d*.8,1),(d+.05,0)]),a,g,0,small=-13,name=n)
def tronpa(t,d=.8,g=-15,p=0,n='trompa'):
    """la trompa que se acerca y roza"""
    roce(t,d*.6,g-4,200,1600,p,4,n);roce(t+d*.6,.3,g,400,2600,p,5)
def chirrido(t,g=-16,p=0,k=1.,n='sonidito de elefante',m=4):
    """gorjeo corto y agudo, con un fondo grave"""
    for i in range(m):
        d=.11;q=tt(d);f=np.interp(q,[0,d*.5,d],[760,1180,820])*k*(1+.05*(i%2));voz14(f,env(d,[(0,0),(.02,1),(d*.6,.8),(d,0)]),g-.5*i,t+.14*i,p,n if i==0 else '',ar=(1,.35,.2))
    ronca(t-.05,g-5,p,'',1.5)
def hojas16(a,b,g=-22,n='hojas',s=0):
    """hojas secas que caen y se arrastran"""
    r=rng(1650+s);t=a+.05
    while t<b-.2:
        roce(t,.1+.12*r.random(),g-4*r.random(),1500,8000,.6*(r.random()-.5),int(r.random()*90),n if t<a+.1 else '');t+=.12+.2*r.random()
def orquesta(a,b,g=-17,n='orquesta'):
    """acordes de cuerdas que empujan (melodia propia)"""
    q=.42;i=0;M_=((62,66,69),(62,67,71),(61,64,69),(62,66,74))
    while a+i*q<b-.1:
        [violin(a+i*q,m,q*1.1,g-2*j,-.3+.3*j,n if i+j==0 else '') for j,m in enumerate(M_[(i//2)%4])];violin(a+i*q,M_[(i//2)%4][0]-24,q,g-3);i+=1
def lapiz(a,b,g=-18,n='carbón en la pared',s=0):
    """trazos en la pared"""
    t=a;i=0
    while t<b-.1:roce(t,.16,g-1.5*(i%2),900,5200,.2*(-1)**i,30+i+s,n if i==0 else '');t+=.2;i+=1
def corredores(a,b,g=-15,n='corren',p0=-.2,p1=.2,cada=.15):pasos(a,b,cada,g,p0,p1,n);pasos(a+.05,b,cada*1.1,g-4,p1,p0,'',7)
