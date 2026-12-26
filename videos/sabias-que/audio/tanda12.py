"""Efectos que comparten los videos de la tanda 12 (encima de tanda11.py)."""
from tanda11 import *
def violin(t,m,d=.8,g=-18,p=0,n=''):   # violin hecho con codigo: diente de sierra suave con vibrato
    f0=440*2**((m-69)/12);q=tt(d);vib=1+.006*np.sin(TAU*5.6*q)*np.clip((q-.12)/.2,0,1);ph=TAU*np.cumsum(f0*vib)/SR;y=sum(np.sin(ph*h)/h**1.15 for h in range(1,13))+.05*filt(rng(int(t*53)+m).standard_normal(n_(d)),1500,5200)
    A(norm(filt(y,170,5200))*env(d,[(0,0),(min(.09,d*.25),1),(d*.75,.85),(d,0)]),t,g,p,small=-9,big=-15,name=n)
def melodia(t,ms,ds,g=-18,n='',p=0):   # varias notas de violin seguidas
    for i,(m,d) in enumerate(zip(ms,ds)):violin(t,m,d*1.12,g,p,n if i==0 else '');violin(t,m-12,d*1.1,g-7,-p);t+=d
    return t
def ronca(t,g=-18,p=0,n='',k=1.):   # ronquido: soplo grave que vibra
    d=1.05/k;q=tt(d);v=(.5+.5*np.sign(np.sin(TAU*(27+6*np.sin(np.pi*q/d))*q*k)))*.7+.3;A(norm(filt(rng(int(t*19)).standard_normal(n_(d)),110*k,900*k)*v)*env(d,[(0,0),(.3*d,1),(.8*d,.8),(d,0)]),t,g,p,small=-14,name=n)
def cebra_v(t,g=-15,p=0,k=1.,n=''):   # el grito de la cebra: cua-ja, cua-ja
    for i in range(3):
        d=.15;q=tt(d);f=np.interp(q,[0,.05,d],[620,1050,480])*k*(1+.03*i);y=np.sin(TAU*np.cumsum(f)/SR)+.6*np.sin(TAU*2*np.cumsum(f)/SR)+.35*np.sin(TAU*3*np.cumsum(f)/SR)+.35*filt(rng(60+i+int(t*9)).standard_normal(n_(d)),500,3500);A(norm(filt(y,350,4200))*env(d,[(0,0),(.015,1),(.1,.8),(d,0)]),t+.21*i,g-.6*i,p,small=-12,name=n if i==0 else '')
def rugido(t,g=-15,p=0,d=.9,n='',s=0):   # gruñido de leon
    q=tt(d);f=np.interp(q,[0,d*.3,d],[70,118,58]);A(norm(filt(np.sign(np.sin(TAU*np.cumsum(f)/SR))*.8+.9*rng(80+s).standard_normal(n_(d)),60,900))*env(d,[(0,0),(.12,1),(d*.7,.8),(d,0)]),t,g,p,small=-11,name=n)
def campana_b(t,k=3,g=-14,p=.1,n='campana de boxeo'):   # campana de asalto
    for i in range(k):A(modal(np.array([1180,1790,2660,3900]),[.55,.4,.25,.12],[1,.8,.5,.3],1.1,.5,900+i),t+.19*i,g-.4*i,p,small=-12,name=n if i==0 else '')
def timbre(t,g=-16,p=0,n='timbre de bicicleta'):   # rin rin
    for j in range(2):
        for i in range(6):A(modal(np.array([2350,3560,5100]),[.09,.07,.04],[1,.7,.4],.22,.3,930+i),t+.34*j+.035*i,g-.3*i,p,small=-13,name=n if i==0 and j==0 else '')
def cadena_b(a,b,hz=11,g=-23,p=0,n=''):   # trinquete de la rueda
    [tic(a+i/hz,g,1.6,p) for i in range(int((b-a)*hz))]
def guantazo(t,g=-13,p=0,n=''):A(sub(.13,150,70,.015,.04,1.8,.5),t,g,p,small=-12,name=n);A(norm(filt(rng(int(t*91)).standard_normal(n_(.07)),350,2600))*env(.07,[(0,0),(.002,1),(.07,0)]),t,g-4,p,small=-12)
def puas(t,g=-16,p=0,n='',sube=1):   # puas que se paran: rasguido rapido de palitos
    for i in range(14):madera(t+.014*i+.004*(i%3),g-8+.4*i*(1 if sube else -1),.3*(-1)**i,2.2+.09*(i if sube else 13-i),n if i==0 else '',i)
def nieve12(a,b,g=-27,s=0,n='ventisca'):viento10(a,b,g,s,n,300,1700)
