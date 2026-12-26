"""Efectos que comparten los videos de la novena tanda (encima de tanda8.py)."""
from tanda8 import *
def fila(ts,m=(60,64,67,72),g=-18,n=''):   # una nota por cada tiempo de la lista
    for i,t in enumerate(ts):camp(t,m[i%len(m)]+12,g,-.3+.2*i,.8,n if i==0 else '')
def mord(t,g=-13,p=0,k=1.,n=''):A(tomar('q_mordida',0,.35,k),t,g,p,small=-11,name=n)
def gotas(t,k=3,g=-19,p=0,paso=.22,n=''):   # lagrimas que caen
    for i in range(k):bolita(t+paso*i,g-i*.7,.42+.05*(i%2),p+.12*(-1)**i);A(modal(np.array([620,980])*(1+.08*(i%2)),[.05,.03],[1,.4],.05,.2,int(t*37)+i),t+paso*i+.02,g-2,p,small=-14,name=n if i==0 else '')
def olas(a,b,g=-30,s=0,n=''):   # mar suave hecho con ruido
    d=b-a;q=tt(d);r=filt(rng(900+s).standard_normal(n_(d)),180,2600);A(norm(r*(.35+.65*np.sin(np.pi*(q/3.4+.15*s))**2))*env(d,[(0,0),(min(.4,d*.3),1),(d*.85,1),(d,0)]),a,g,0,small=-14,name=n)
def fondo_mar(a,b,g=-33,s=0,n=''):   # bajo el agua
    d=b-a;q=tt(d);r=filt(rng(930+s).standard_normal(n_(d)),70,520);A(norm(r*(.7+.3*np.sin(TAU*.4*q+s)))*env(d,[(0,0),(min(.3,d*.3),1),(d*.85,1),(d,0)]),a,g,0,small=-15,name=n)
def ronron(a,b,g=-19,p=0,s=0,n=''):   # ronroneo: soplo grave que vibra al entrar y salir el aire
    d=b-a;q=tt(d);r=filt(rng(950+s).standard_normal(n_(d)),70,900);f=25+2*np.sin(TAU*.5*q);v=np.clip(np.sin(TAU*np.cumsum(f)/SR),0,1)**1.6;h=.55+.45*np.sin(TAU*.62*q+s)
    z=sum(np.sin(TAU*k*np.cumsum(f)/SR)*w for k,w in((3,.6),(4,.8),(5,.7),(7,.4)));A(norm(r*v+.9*z*v*norm(r)*.5)*h*env(d,[(0,0),(min(.2,d*.3),1),(d*.9,1),(d,0)]),a,g,p,small=-11,name=n)
def aleteo9(a,b,hz=46,g=-22,p=0,s=0,n=''):   # zumbido de alas
    d=b-a;q=tt(d);r=filt(rng(970+s).standard_normal(n_(d)),120,2400);A(norm(r*(.3+.7*np.abs(np.sin(np.pi*hz*q)))+.5*np.sin(TAU*hz*2*q))*env(d,[(0,0),(min(.12,d*.3),1),(d*.85,1),(d,0)]),a,g,p,small=-14,name=n)
