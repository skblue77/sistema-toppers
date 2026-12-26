"""Efectos que comparten los videos de la tanda 13 (encima de tanda12.py)."""
from tanda12 import *
def pio(t,g=-17,p=0,n='',k=1.,m=5,s=0):   # canto de canario hecho con codigo: pios que suben y un trino
    u=t
    for i in range(m):
        d=.075 if i<m-1 else .34;q=tt(d);f=(np.interp(q,[0,d*.35,d],[3300+180*i,4500+160*i,3600])+(260*np.sin(TAU*27*q) if d>.2 else 0))*k;A(norm(np.sin(TAU*np.cumsum(f)/SR))*env(d,[(0,0),(.012,1),(d*.7,.8),(d,0)]),u,g-1.5*(i%2),p+.08*(-1)**i,small=-13,name=n if i==0 else '');u+=d+.045
def jalea(t,g=-14,p=0,n='',k=1.):   # suelo blandito que se bambolea
    d=.62;q=tt(d);f=(150+46*np.sin(TAU*7.5*q)*np.exp(-3*q))*k;A(norm(np.sin(TAU*np.cumsum(f)/SR)+.35*np.sin(TAU*2*np.cumsum(f)/SR))*env(d,[(0,0),(.02,1),(d*.5,.5),(d,0)]),t,g,p,small=-10,name=n)
def temblor13(a,b,g=-14,n='terremoto',s=0):   # la tierra que ruge
    d=b-a;y=filt(rng(700+s).standard_normal(n_(d)),28,190);q=tt(d);A(norm(y*(.7+.3*np.sin(TAU*8.3*q)))*env(d,[(0,0),(.12,1),(d-.25,.9),(d,0)]),a,g,0,small=-9,name=n)
    for i in range(int(d/.23)):A(norm(filt(rng(720+i+s).standard_normal(n_(.12)),300,2200))*env(.12,[(0,0),(.004,1),(.12,0)]),a+.1+.23*i,g-9,.6*np.sin(i*2.3),small=-15)
def bip(t,g=-18,p=.1,n=''):pip(t,g,.09,1480,n,p)   # caja del supermercado
def crac13(t,g=-13,p=0,n='',s=0,m=7):   # caparazon que se parte
    for i in range(m):A(modal(np.array([900,1700,3100,5200])*(1+.13*((i*7+s)%5)),[.03,.02,.014,.008],[1,.8,.6,.4],.08,.9,740+i+s),t+.028*i+.011*(i%3),g-.8*i,p+.2*(-1)**i,small=-12,name=n if i==0 else '')
def gas13(a,b,g=-22,n='gas',s=0,lo=2600,hi=9000):   # escape de gas u oxigeno
    d=b-a;A(norm(filt(rng(760+s).standard_normal(n_(d)),lo,hi))*env(d,[(0,0),(.15,1),(d*.75,.8),(d,0)]),a,g,-.1,small=-15,name=n)
def trueno13(t,g=-11,n='trueno'):d=1.2;A(norm(filt(rng(781).standard_normal(n_(d)),35,420))*env(d,[(0,0),(.015,1),(.3,.55),(d,0)]),t,g,.1,small=-9,name=n);A(norm(filt(rng(782).standard_normal(n_(.18)),900,6500))*env(.18,[(0,0),(.003,1),(.18,0)]),t,g-6,.1)
def risas(t,g=-17,n='risas',p=0):A(tomar('q_risa',0,1.2,1.05),t,g,p,small=-12,name=n)
def cristal13(t,k=5,g=-20,m0=84,n=''):   # subida de campanitas
    for i in range(k):camp(t+.075*i,m0+[0,3,5,7,12,15][i%6],g-.5*i,.3*(-1)**i,.5,n if i==0 else '')
