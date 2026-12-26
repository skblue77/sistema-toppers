"""Efectos de la cuarta tanda: las horas salen de la voz (motor/voz_<video>.js), igual que en los dibujos."""
import re,json,os,sys
from tanda3 import *
VID=os.path.basename(sys.argv[0]).replace('_efectos.py','')
_t=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','motor',f'voz_{VID}.js')).read()
SUBS=[(a,b,c.replace('*','')) for a,b,c in json.loads(re.search(r'const SUB=(\[.*?\])\.map',_t,re.S)[1])];FR=json.loads(re.search(r'const FR=(\{.*?\});',_t,re.S)[1])
def pal(q,n=0):
    r=[a for a,_,c in SUBS if q in c]
    if len(r)<=n:raise SystemExit('no esta en los subtitulos: '+q)
    return r[n]
ini=lambda k:FR[k][0]
fin=lambda k:FR[k][1]
cor=lambda k:FR[k][0]-.16
rng=np.random.default_rng
def corte(t,p=.2,s=0,g=-17,nombre=''):aire(t,.28,g,400,2500,p,s,nombre)
def let(t,g=-16,n='',pan=0):A(modal([420,830,1500],[.06,.03,.02],[1,.5,.3],.2,.8,2),t,g,pan,name=n)
def roce(t,d=.18,g=-22,lo=1200,hi=6500,pan=0,s=0,nombre=''):A(norm(filt(rng(300+s).standard_normal(n_(d)),lo,hi))*env(d,[(0,0),(d*.3,1),(d,0)]),t,g,pan,small=-15,name=nombre)
def patita(t,g=-24,pan=0,s=0,nombre=''):A(toque(400+s),t,g,pan,small=-15,name=nombre);A(sub(.05,320,190,.006,.018,1.4,.5),t,g+1,pan)
def acorde(t,d,g=-25,m=(60,64,67,72),s=0,hi=2400,nombre='',big=-8):A(coro(d,m,[(0,0),(min(.4,d*.3),1),(d*.8,.8),(d,0)],s,hi),t,g,big=big,name=nombre)
def sube(t,d,g=-24,a=500,b=2400,s=0,pan=0,nombre=''):A(barrido(d,[(0,a),(d*.9,b),(d,b)],.7,[(0,0),(d*.35,1),(d,0)],s),t,g,pan,small=-14,name=nombre)
def lat(t,g=-11,nombre=''):A(sub(.26,92,46,.02,.08,2.,.5),t,g,0,name=nombre);A(sub(.22,78,42,.02,.07,2.,.5),t+.17,g-4)
def pip(t,g=-20,d=.10,f=980,nombre='',pan=.15):q=tt(d);A(norm(np.sin(TAU*f*q)+.15*np.sin(TAU*2*f*q))*env(d,[(0,0),(.006,1),(d-.02,.9),(d,0)]),t,g,pan,small=-14,name=nombre)
def redoble():   # final de la serie: crece, se apaga la luz y entra el clip
    A(barrido(.55,[(0,180),(.55,1600)],1.1,[(0,0),(.5,1),(.55,0)],55),CORTE-.55,-20,name='crece con el redoble');A(B('q_apaga'),CORTE-.045,-6,-.2,small=-10,big=-16,name='se apaga');A(sub(.7,95,34,.08,.26,2.,.4),CORTE,-9,big=-14);clip_final()
