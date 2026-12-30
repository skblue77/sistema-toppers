"""Inicio de «La mascara» en movimiento, 24 cuadros por segundo.
python doom_anim.py carpeta ancho muestras [gpu] 0-311 [paso]   (o blender -b --python doom_anim.py -- ...)
Si se corta, sigue donde iba. Las tomas y sus segundos estan en TOMAS (salen de la voz)."""
import sys,os,time,math,random;AQ=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,AQ)
import muneco as m,personajes as p,bpy
from muneco import mat,S
A=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
G='gpu' in A;PI=math.pi;FIN={};lp=lambda a,b,k:a+(b-a)*k;V=lambda a,b,k:tuple(lp(x,y,k) for x,y in zip(a,b));P=lambda t,a,b:S(a,b,t)
def fin(b=.35,x=0,c='AgX - High Contrast'):FIN.update(brillo=b,expo=x,contraste=c)
def cam(a,b,la,lb,k,t,lente,foco,f=2.8,tem=.012):   # camara que siempre se mueve: va de a hasta b y ademas respira
    h=(tem*math.sin(t*2.1),0,tem*math.sin(t*2.9+1));q=V(a,b,k);l=V(la,lb,k);m.camara(tuple(x+y for x,y in zip(q,h)),tuple(x-y*.6 for x,y in zip(l,h)),lente,foco,f)
def gesto(n,a,b,k):
    m.GESTO[n]={q:lp(m.GESTO[a][q],m.GESTO[b][q],k) for q in('ce','bo','pa')};return n
PARP=lambda t,*q:max([0]+[1-abs(t-x)/.10 for x in q])
def tormenta(t,c='#243056',f=1,vel=9,cerca=-5):
    m.cielo([(-1,'#05060f'),(-.02,'#33456f'),(.12,c),(.45,'#161d3c'),(1,'#080a18')],.8);p.lluvia(300,t=t,vel=vel,caja3=((-4,4),(cerca,5),(0,8)));p.piso('#262b3c',.18,(2.2,.5,'ruido'));m.neblina(.012*f,'#8fb0ff',50,.4,-.1,12)
def a1(t,d):      # la camara baja del relampago a los dos
    k=S(0,1,t/d);tormenta(t);te=.03*math.sin(t*31)*(1-k);sube=.10*P(t,0,.35)
    p.thor(pos=(-.62,1.0,.42),giro=.50,inclina=.20-.04*k,mira=(.5,-.7),t=t,brazos={-1:[(-.44,0,1.62),(-.82+te,-.05,2.05),(-.92+te,-.10,2.65+sube)],1:[(.44,0,1.58),(.68,-.14,1.28),(.60,-.34,1.02)]})
    m.roca('alto',(-.62,1.1,-.02),1.35,5,'#2f3650',.9);h=(-.62-.92*math.cos(.50)+.1*math.sin(.50)+te,1.0-.92*math.sin(.50)-.1,3.12+sube);p.martillo((h[0],h[1],h[2]+.36),(0,.10,.55),1.0,brilla=9)
    fl=max(math.exp(-t*2.2),.85*math.exp(-abs(t-1.15)*7) if t>1.1 else 0);se=int(t*12);p.relampago((-.2,2.2,9),(h[0],h[1],h[2]+1.2),3+se,hijos=7,r=.022+.034*fl,emi=12+26*fl)
    if t<.5 or 1.1<t<1.6:p.relampago((2.6,9,11),(3.0,9,1),8+se//3,hijos=5,r=.04,des=.6)
    p.doom(pos=(.74,-1.15,-.62-.03*math.sin(t*3)),giro=-.80,inclina=-.26,ladea=.14+.02*math.sin(t*2),rodillas=True,mira=(-.5,.7),t=t,cierra=PARP(t,1.0),brazos={-1:[(-.44,0,1.58),(-.74,-.30,1.42),(-.66,-.62,1.60+.06*math.sin(t*2.4))],1:[(.44,0,1.58),(.76,.14,1.20),(.84,.10,.74)]})
    m.luz('POINT',(h[0]+.1,h[1]-.5,4.2),(0,0,0),260+900*fl,'#a8d4ff',.4);m.luz('AREA',(3.4,-4,3.4),(.4,-.6,1.4),200+160*fl,'#6f8cff',2);m.luz('AREA',(-3,4,4),(-.4,1,2),300+300*fl,'#8fc4ff',2);m.luz('AREA',(-2.6,-4.6,1.2),(.3,-.6,1.5),95,'#ffb080',1.5)
    cam((-.9,-5.6,2.7),(.30,-8.3,.62),(-.95,.6,3.55),(.02,0,2.28),k,t,36,lp(6,8.0,k),3);fin(.42+.2*fl,.35*fl)
def pthor(g,t,br=None,**k):
    m.roca('alto',(-.40,1.6,.235),1.35,5,'#2f3650',.9)
    p.thor(gesto=g,pos=(-.40,1.5,.55),giro=.22,t=t,brazos=br or {-1:[(-.44,0,1.58),(-.70,-.20,1.40),(-.60,-.62,1.62)],1:[(.44,0,1.58),(.72,-.30,1.70),(.66,-.80,2.05)]},**k)
def luces2(x=1):
    m.luz('AREA',(-2.2,-3.6,3.2),(.3,-1.8,1.0),170*x,'#9cc6ff',1.2);m.luz('AREA',(2.6,-2.0,.9),(.3,-1.8,1.0),150*x,'#ff9a5a',.8);m.luz('AREA',(-2.6,1,4.2),(-.4,1.5,2.6),420,'#a8d4ff',2);m.luz('AREA',(2,-1.4,3.6),(-.4,1.5,3),190,'#ffd0a0',2)
def a2(t,d):      # la mascara sale volando; al decir «dudo», Thor cambia de cara y todo va lento
    du=DUDA;s=t if t<du else du+(t-du)*.35;tormenta(s,f=.7,vel=9);q=P(t,du-.12,du+.22);z=s/2.2;g=gesto('g2','enojo','susto',q)
    pthor(g,s,inclina=.10+.05*q,mira=(lp(.6,.3,q),lp(-.2,-.75,q)),cierra=PARP(t,du+.02),br={-1:[(-.44,0,1.58),(-.70,-.20,1.40),(-.60,-.62,1.62)],1:[(.44,0,1.58),(lp(.80,.72,z),-.50,1.62),(lp(.40,.66,S(0,.5,z)),lp(-1.05,-.80,z),lp(1.55,2.05,S(0,.4,z)))]})
    x=lp(-.30,.40,S(0,1.1,z));p.mascara_suelta((x,lp(-.2,-2.1,S(0,.8,z)),1.55+1.15*math.sin(min(1,z)*PI*.62)-.95*z*z),(-.20-6.28*(1-S(0,.82,z)),.45-.25*z,.42-3.6*(1-S(0,.86,z))),.56)
    luces2();m.chispas('ch',((-1.6,1.6),(-2.4,.4),(.4,3)),60,'#ffd08a',.007,3,14,t=s,vel=-1.4);k=S(0,1,t/d);cam((.75,-6.1,1.05),(-.35,-5.1,1.75),(.10,0,1.95),(-.12,0,2.25),k,t,42,lp(4.4,5.2,k),2.2);fin(.45)
def a3(t,d):      # la cara de Thor, de cerca: reconoce a su amigo
    s=t*.35+3;tormenta(s,f=.7,cerca=.2);k=S(0,1,t/d);pthor(gesto('g3','susto','triste',P(t,.2,1.2)),s,inclina=.13,ladea=-.05*k,mira=(.25,-.7+.1*math.sin(t*2)),cierra=PARP(t,1.35))
    luces2(.2);m.luz('AREA',(.8,-2.2,2.2),(-.35,1.2,3.1),lp(8,34,k),'#7dffb0',.7);cam((.45,-3.6,2.55),(-.30,-2.35,2.95),(-.18,1.2,3.02),(-.27,1.2,3.13),k,t,46,lp(4.6,3.2,k),1.8);fin(.4)
def a4(t,d):      # destello verde: el martillo cae solo
    fl=math.exp(-t*3.2);s=t*.8;m.cielo([(-1,'#04100b'),(-.02,'#2e8a5c'),(.10,'#1d6a48'),(.45,'#0c2a24'),(1,'#050d12')],.7+1.6*fl,sol=((-.06,1,.10),'#7dffb0',.06,16+30*fl));p.piso('#1b2a2a',.16,(2.2,.5,'ruido'));p.lluvia(170,c='#a8ffd0',t=s,vel=4);m.neblina(.016,'#7dffb0',50,.5,-.1,12)
    cae=min(1,t/CAE);z=.60+2.5*(1-cae**2);re=max(0,t-CAE);z+=.16*abs(math.sin(re*7))*math.exp(-re*4) if re else 0;a=cae;p.martillo((lp(.10,.45,a),-1.5,z-.37*a),(lp(2.6,.12,a),lp(-3.4,-1.42,a),.5),.84,brilla=lp(6,1.2,a))
    p.doom(pos=(-.95,3.6,0),giro=PI+.2,t=s*2);m.luz('SPOT',(-.3,9,3.2),(-.1,-2,1),2600+4200*fl,'#7dffb0',4.5);m.luz('AREA',(2.4,-4.2,2.6),(.1,-1.4,.9),120,'#9fc0ff',1.4);m.luz('AREA',(-2.4,-1.0,1.6),(.1,-1.4,1),150,'#58ffa0',1)
    for i,(x,y,r) in enumerate([(-1.5,-1.0,.30),(1.5,-.6,.38),(2.6,3,.9),(-2.8,4,1.1)]):m.roca('r%d'%i,(x,y,-.10),r,i+4,'#2a3a3a')
    m.chispas('ch',((-2.4,2.4),(-2.4,4),(.1,4.5)),240,'#9dffc4',.008,3,12,t=s,vel=.9);k=S(0,1,t/d);cam((.95,-6.6,1.5),(-.10,-5.4,.42),(.10,0,2.0),(.10,0,1.05),k,t,38,lp(5.1,4.0,k),2);fin(.5,.5*fl)
def a5(t,d):      # el corazon de Loki se apaga y con el, el arbol
    la=.5+.5*max(0,math.sin(t*7.2))**4;ap=1-.72*P(t,d*.45,d*.95);m.cielo([(-1,'#020806'),(0,'#0b2a22'),(.3,'#081c22'),(1,'#03070f')],.8);p.piso('#0c1a1a',.12,(1.6,.3,'ruido'));p.arbol((.35,6.2,-.1),1.75,emi=1.35*ap);m.neblina(.014,'#6dffb0',50,.3,-.1,14)
    p.loki(pos=(1.16,.7,-.52-.05*P(t,.6,1.8)),giro=-.16,inclina=.24+.14*P(t,.4,1.8),ladea=-.10,rodillas=True,mira=(-.4,-.7),t=t,cierra=.75*P(t,1.0,2.0))
    al=.12*P(t,0,1.2);p.doom(pos=(-.66,-.3,0),giro=.42,inclina=.10-.05*P(t,0,1),mira=(.35,-.4+.3*P(t,0,1)),t=t,cierra=PARP(t,.9),brazos={-1:[(-.44,0,1.58),(-.66,-.04,1.28),(-.62,-.18,.98)],1:[(.44,0,1.58),(.70,-.38,1.36),(.50,-.80,1.52+al)]})
    c=(.19,-.90,1.90+al);p.corazon(c,.24*(1+.10*la),'#2fe07a',emi=(1.0+1.3*la)*ap,rot=(0,.12,.15+.22*math.sin(t*1.6)));m.luz('POINT',(c[0],c[1]-.25,c[2]),(0,0,0),(26+44*la)*ap,'#7dffb0',.2);m.luz('AREA',(-3,-4,3.6),(-.4,-.5,2),170,'#8fb0ff',2);m.luz('AREA',(2.6,3.4,3.6),(.4,.6,1.8),330*ap,'#58ffa0',1.5);m.luz('AREA',(2.6,-3.2,3),(.9,1.4,1.6),130,'#c9ffe0',1.4)
    m.chispas('ch',((-2.6,2.6),(-1.5,5),(.1,6)),200,'#8dffb8',.008,3,12,t=t,vel=.7);k=S(0,1,t/d);cam((-1.5,-7.2,1.7),(.75,-6.3,1.15),(.05,0,2.2),(.12,0,2.0),k,t,37,lp(6.9,5.6,k),2.6);fin(.5)
DUDA,CAE=1.7,1.35;TOMAS=[(a1,0,2.3),(a2,2.3,5.2),(a3,5.2,7.7),(a4,7.7,10.6),(a5,10.6,13.4)]
try:exec(open(os.path.join(AQ,'doom_tiempos.py')).read())
except FileNotFoundError:pass
if __name__=='__main__':
    D,w,n=A[0],int(A[1]),int(A[2]);os.makedirs(D,exist_ok=True);R=next(q for q in A[3:] if '-' in q);i=A.index(R);a,b=map(int,R.split('-'));paso=int(A[i+1]) if len(A)>i+1 else 1;t0=time.time()
    for q in range(a,b+1,paso):
        f=os.path.join(D,'%04d.png'%q);T=q/24
        if os.path.exists(f) or T>=TOMAS[-1][2]:continue
        fn,x,y=next(z for z in TOMAS if z[1]<=T+1e-6<z[2]);m._M.clear();m.limpia();fn(T-x,y-x);m.saca(f+'.tmp.png',w,n,G,**FIN);os.replace(f+'.tmp.png',f);print('CUADRO',q,round(time.time()-t0,1),flush=True)
