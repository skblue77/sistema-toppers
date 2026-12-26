"""Efectos que comparten los videos de la decima tanda (encima de tanda9.py)."""
from tanda9 import *
def negro(k,g=-12):   # frase en pantalla negra (los cortos): un golpe sordo por cada linea
    for i,z in enumerate(q for q in SUBS if FR[k][0]-.02<=q[0]<=FR[k][1]):golpe(z[0]-.12,g-4-1.5*i,nombre='frase en negro' if i==0 else '')
def balido(t,g=-14,p=0,k=1.,n='',s=0):   # beee de cabra hecho con codigo
    d=.62*k;q=tt(d);f=(430+40*np.sin(TAU*9*q))*(1-.12*q/d);y=np.sign(np.sin(TAU*np.cumsum(f)/SR))*.5+np.sin(TAU*np.cumsum(f)/SR);A(norm(filt(y*(.6+.4*np.sin(TAU*13*q+s)),380,3200))*env(d,[(0,0),(.05,1),(d*.7,.8),(d,0)]),t,g,p,small=-12,name=n)
def muu(t,g=-13,p=0,k=1.,n=''):   # mugido hecho con codigo
    d=1.05*k;q=tt(d);f=np.interp(q,[0,.25*d,.7*d,d],[118,158,150,112])/k**.5;y=sum(np.sin(TAU*h*np.cumsum(f)/SR)*w for h,w in((1,1),(2,.8),(3,.55),(4,.35),(5,.2)));A(norm(filt(y,110,1500))*env(d,[(0,0),(.12,1),(d*.75,.9),(d,0)]),t,g,p,small=-11,name=n)
def pellizco(t,g=-17,p=0,k=1.,n=''):camp(t,int(79+5*k),g,p,.35,n)
def viento10(a,b,g=-26,s=0,n='',lo=250,hi=1500):   # rafagas de viento
    d=b-a;q=tt(d);r=filt(rng(990+s).standard_normal(n_(d)),lo,hi);A(norm(r*(.35+.65*np.sin(np.pi*(q/1.9+.2*s))**2))*env(d,[(0,0),(min(.3,d*.3),1),(d*.8,1),(d,0)]),a,g,0,small=-14,name=n)
def martilla(ts,g=-12,p=.1,n=''):   # martillazos en madera
    for i,t in enumerate(ts):A(modal(np.array([210,430,900,1700]),[.06,.04,.02,.01],[1,.7,.4,.2],.2,.8,40+i),t,g,p,small=-10,big=-16,name=n if i==0 else '');A(sub(.12,170,80,.02,.04,1.7,.4),t,g-2,p)
def madera(t,g=-14,p=0,k=1.,n='',s=0):A(modal(np.array([260,540,1100,1900])*k,[.07,.045,.025,.012],[1,.6,.4,.2],.2,.7,s+7),t,g,p,small=-12,name=n)
