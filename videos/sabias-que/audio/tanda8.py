"""Efectos que comparten los videos de la octava tanda (encima de tanda5.py)."""
from tanda5 import *
def cig(a,b,g=-26,k=1.,p=0,nombre='',s=0):   # canto de cigarra hecho con ruido agudo que vibra
    d=b-a;q=tt(d);r=filt(rng(800+s).standard_normal(n_(d)),4300*k,7200*k);v=(.55+.45*np.sign(np.sin(TAU*86*k*q)))*(.7+.3*np.sin(TAU*2.3*q+s))
    A(norm(r*v)*env(d,[(0,0),(min(.25,d*.3),1),(d*.85,1),(d,0)]),a,g,p,small=-13,name=nombre)
def brilla(t,g=-20,p=0,nombre='',m0=88):   # destello
    for i,k in enumerate((0,4,7,12)):camp(t+.05*i,m0+k,g-1.2*i,p+.08*i,.8,nombre if i==0 else '')
def loza(t,g=-13,p=0,nombre='',s=0):   # taza que se rompe
    r=rng(820+s);A(modal(np.array([1500,2350,3600,5200]),[.09,.07,.05,.03],[1,.8,.6,.4],.4,.6,s),t,g,p,small=-10,name=nombre)
    for i in range(7):A(modal(r.uniform(1800,6200,3),[.05,.03,.02],[1,.6,.4],.2,.3,s+i+1),t+.04+.05*i+r.uniform(0,.03),g-5-1.1*i,p+.2*(-1)**i,small=-13)
def toque(t,g=-18,p=0,k=1.,nombre='',s=0):A(modal(np.array([1400,2300,3500])*k,[.12,.08,.05],[1,.6,.3],.35,.3,s),t,g,p,small=-12,name=nombre)   # toque de loza
def envia(t,llega,g=-17,nombre='enviado'):   # sale el avion de papel y llega
    tic(t,-15,1.1);viaja(t+.05,max(.35,llega-t-.05),g-2,600,2400,-.4,.5,nombre);camp(llega,86,g,.35,.8);camp(llega+.09,91,g-1,.4,.8)
def respi(t,g=-19,p=0,d=1.,nombre=''):A(B('q_respira',a=0,b=d),t,g,p,small=-14,name=nombre)
def late(t,g=-11,pan=0,k=1.):A(sub(.18,92*k,54*k,.03,.06,1.9,.5),t,g,pan);A(sub(.16,78*k,48*k,.03,.05,1.9,.5),t+.13,g-3.5,pan)   # latido corto con lado y altura
