"""Efectos que comparten los videos de la tanda 11 (encima de tanda10.py)."""
from tanda10 import *
PARTES=lambda *k:[S4+LA*x for x in k]
S4=FR['d'][1]+.4 if CORTO else 0;LA=CORTE-S4
def arranque_negro():A(B('q_apaga'),cor('c')-.03,-10,small=-12,name='se apaga la luz');negro('c');negro('d',-11);lat(FR['d'][1]+.02,-13)
def se_enoja(a4,s=35):A(barrido(CORTE-a4-.1,[(0,140),(CORTE-a4-.1,1300)],1.1,[(0,.1),(CORTE-a4-.2,1),(CORTE-a4-.1,0)],s),a4+.1,-20,name='se enoja')
def tecla_p(t,m,g=-17,p=0,d=1.5,n=''):   # nota de piano hecha con codigo
    f=440*2**((m-69)/12);q=tt(d);y=sum(np.sin(TAU*f*h*(1+.0004*h*h)*q)*np.exp(-q*(1.6+.9*h))*w for h,w in((1,1),(2,.5),(3,.26),(4,.13),(5,.07)));A(norm(y)*env(d,[(0,0),(.006,1),(d*.8,.8),(d,0)]),t,g,p,small=-12,name=n)
def piano(ts,ms,g=-17,n=''):
    for i,(t,m) in enumerate(zip(ts,ms)):tecla_p(t,m,g,.1*(-1)**i,1.5,n if i==0 else '')
def cuerda(t,m,g=-17,p=0,d=1.1,n=''):   # cuerda de guitarra (Karplus-Strong)
    f=440*2**((m-69)/12);N=int(SR/f);b=rng(m*7+int(t*31)).uniform(-1,1,N);L=n_(d);y=np.empty(L);y[:N]=b
    for i in range(N,L,N):
        a=y[i-N:i];s=(.5*(a+np.roll(a,1)))*.994;y[i:i+N]=s[:L-i]
    A(norm(filt(y,70,5200))*env(d,[(0,1),(d*.7,.7),(d,0)]),t,g,p,small=-12,name=n)
def rasga(t,ms=(48,55,60,64,67),g=-19,p=0,n='',paso=.028):
    for i,m in enumerate(ms):cuerda(t+paso*i,m,g-.4*i,p,1.1,n if i==0 else '')
def campo(a,b,g=-35,s=0.):amb('q_pajaros',a,b,g,500,8000,s)
def lluvia11(a,b,g=-27,s=0.):amb('q_tormenta',a,b,g,400,9000,s,'lluvia')
def publico(a,b,g=-26,s=0,n=''):   # gente en el estadio: ruido de voces que sube y baja
    d=b-a;q=tt(d);r=filt(rng(1200+s).standard_normal(n_(d)),320,2300);A(norm(r*(.7+.3*np.sin(TAU*.45*q+s)))*env(d,[(0,0),(min(.4,d*.3),1),(d*.8,1),(d,0)]),a,g,0,small=-14,name=n)
def silbido(t,g=-16,p=0,n=''):   # pito de arbitro
    q=tt(.42);A(norm(np.sin(TAU*np.cumsum(2350+90*np.sign(np.sin(TAU*26*q)))/SR))*env(.42,[(0,0),(.02,1),(.34,.8),(.42,0)]),t,g,p,small=-13,name=n)
def pelota(t,g=-13,p=0,n=''):A(sub(.16,190,85,.02,.05,1.7,.4),t,g,p,small=-11,name=n);A(norm(filt(rng(int(t*77)).standard_normal(n_(.05)),500,3500))*env(.05,[(0,0),(.003,1),(.05,0)]),t,g-6,p)
def ballena(t,g=-16,p=0,k=1.,n=''):   # canto de orca hecho con codigo
    d=.95*k;q=tt(d);f=np.interp(q,[0,.2*d,.55*d,d],[620,1180,900,1420])/k;y=np.sin(TAU*np.cumsum(f)/SR)+.4*np.sin(TAU*2*np.cumsum(f)/SR+.5)+.2*np.sin(TAU*3*np.cumsum(f)/SR);A(norm(y*(1+.25*np.sin(TAU*22*q)))*env(d,[(0,0),(.09,1),(d*.7,.75),(d,0)]),t,g,p,small=-10,big=-14,name=n)
def jiji(t,g=-16,p=0,n='',k=1.,m=6):   # risita de hiena hecha con codigo: grititos cortos que suben y bajan
    for i in range(m):
        d=.085;q=tt(d);f=(720+260*np.sin(np.pi*i/(m-1)))*k*(1+.35*q/d);y=np.sign(np.sin(TAU*np.cumsum(f)/SR))*.35+np.sin(TAU*np.cumsum(f)/SR)+.4*np.sin(TAU*2*np.cumsum(f)/SR);A(norm(filt(y,450,5200))*env(d,[(0,0),(.012,1),(.06,.7),(d,0)]),t+.125*i*(1-.02*i),g-.3*abs(i-2),p,small=-12,name=n if i==0 else '')
def chillido(t,g=-15,p=0,n='',k=1.):   # grito de aguila hecho con codigo
    for i,(d,a,b) in enumerate(((.16,2300,2900),(.14,2700,2300),(.42,3000,1900))):
        q=tt(d);f=np.linspace(a,b,len(q))*k;A(norm(np.sin(TAU*np.cumsum(f)/SR)+.3*np.sin(TAU*2*np.cumsum(f)/SR))*env(d,[(0,0),(.015,1),(d*.7,.7),(d,0)]),t+[0,.19,.36][i],g-1.2*(i==1),p,small=-14,name=n if i==0 else '')
def aletazo(t,g=-17,p=0,n='',s=0):A(barrido(.3,[(0,260),(.12,900),(.3,240)],1.2,[(0,0),(.1,1),(.3,0)],s+int(t*41)),t,g,p,small=-12,name=n)
