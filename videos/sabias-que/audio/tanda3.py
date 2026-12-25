"""Efectos que comparten los videos de la tercera tanda (encima de efectos.py)."""
from efectos import *
def pasito(t,g=-12,pan=0,s=0,nombre=''):A(sub(.10,230,110,.012,.035,1.6,.4),t,g,pan,small=-14,name=nombre);A(toque(200+s),t,g-5,pan)
def grillos(a,b,p,g,s=0,nombre=''):   # noche: grillos hechos con codigo
    n=n_(b-a);t=np.arange(n)/SR;y=np.zeros(n)
    for f,r,h in((4300+60*s,2.9,.0),(4750,2.3,.21),(3900,1.7,.4)):y+=np.sin(TAU*f*t)*np.clip(np.sin(TAU*28*t),0,1)*(((t*r+h)%1)<.34)
    cubre(a,b,p,rms(y,.05),g,nombre)
def cama(n,a,b,p,g,lo=80,hi=9000,s0=0,nombre='',r=.09,pan=None):   # ambiente de una grabacion del banco (se repite si es corta)
    x=filt(B(n)[n_(s0):],lo,hi);x=x if len(x)>=n_(b-a+.05) else bucle(x,b-a+.05,min(.8,len(x)/SR/3));cubre(a,b,p,rms(x[:n_(b-a+.05)],r),g,nombre,pan)
def espacio(a,b,p,g,m=(40,47,52),nombre=''):   # vacio: notas largas y graves
    n=n_(b-a);t=np.arange(n)/SR;y=sum(np.sin(TAU*nota(k)*t*(1+.0008*i)+i)*(.7+.3*np.sin(TAU*.31*t+i)) for i,k in enumerate(m));cubre(a,b,p,rms(y+filt(np.random.default_rng(7).standard_normal(n),200,900)*.5,.08),g,nombre)
def viaja(t,d,g,f0,f1,p0,p1,nombre=''):   # algo de luz que cruza la pantalla
    q=tt(d);y=norm(filt(np.sin(TAU*np.cumsum(np.interp(q,[0,d],[f0,f1]))/SR)*(1+.5*np.sin(TAU*52*q)),200,7000))*env(d,[(0,0),(.05,1),(d*.9,.8),(d,0)]);w=np.linspace(p0,p1,len(y));A(np.stack([y*np.minimum(1,1-w*.75),y*np.minimum(1,1+w*.75)],1),t,g,small=-12,name=nombre)
def tono(t,d,f0,f1,g,arm=.2,nombre='',pan=0,big=None):   # nota que sube o baja
    q=tt(d);p=TAU*np.cumsum(np.interp(q,[0,d],[f0,f1]))/SR;A(norm(np.sin(p)+arm*np.sin(2*p)+arm*.5*np.sin(3*p))*env(d,[(0,0),(d*.12,1),(d*.8,.8),(d,0)]),t,g,pan,small=-14,big=big,name=nombre)
def notif(t,g=-12,pan=-.2,alto=0,nombre=''):   # aviso de mensaje
    for i,m in enumerate((83,88)):camp(t+.09*i,m-alto,g-i,pan,.35,nombre if i==0 else '')
def envia(t,g=-14,pan=.1,s=0,nombre=''):pop(t,g-2,1.1);A(barrido(.38,[(0,500),(.33,2600),(.38,2600)],.7,[(0,0),(.08,1),(.38,0)],s),t+.06,g,pan,small=-13,name=nombre)
def final_nota(t=31.1,m0=76,m1=64,s=55):   # crece con el redoble y se apaga
    d=33.3-t;A(barrido(d,[(0,180),(d,2600)],1.1,[(0,.1),(d*.63,.5),(d-.04,1),(d,0)],s),t,-17,name='crece con el redoble');q=tt(1.9);f=np.interp(q,[0,1.9],[nota(m0),nota(m1)]);A(norm(np.sin(TAU*np.cumsum(f)/SR)+.2*np.sin(TAU*2*np.cumsum(f)/SR))*env(1.9,[(0,0),(.3,1),(1.6,.5),(1.9,0)]),31.0,-23,.3,big=-7)
    A(B('q_apaga'),33.255,-5,small=-9,big=-16,name='se apaga');A(sub(.7,95,34,.08,.26,2.,.4),33.3,-9,big=-14)
