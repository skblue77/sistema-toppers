"""«El que se quedo» (short 3D). La primera parte lleva pegado el clip original (no se recrea): aqui solo esta la segunda, con los nuestros: el que ayuda a irse, sostiene el mundo y por fin suelta.
blender -b --python quedo3d.py -- salida ancho muestras [gpu] segundos|a-b"""
import os,sys,json,math,random;import numpy as np;AQ=os.path.dirname(os.path.abspath(__file__));_q=open(os.path.join(AQ,'efimera3d.py'),encoding='utf-8').read();exec(_q[:_q.index('# ---------- escenas')]);_q=open(os.path.join(AQ,'mensaje3d.py'),encoding='utf-8').read();exec(_q[_q.index('LADO=lambda'):_q.index('GR=lambda')]);exec(_q[_q.index('def maleta'):_q.index('def reloj')]);exec(_q[_q.index('def ella'):_q.index('def anda')])
def caja_c(P,g=0.,k=1.,abierta=0.,et='',c='#b88a56'):   # caja de carton; abierta: que tanto se levantan las tapas
    V=vacio('cjc',None,P,(0,0,g));V.scale=(k,)*3;ca=m.mat('carton'+c,c,.9,bump=(5,.3,'ruido'));ci=m.mat('cinta2','#d9c08a',.5,coat=.3);W,D_,H=1.5,1.1,1.0
    for x,y,a,b in((0,-D_/2,W,.05),(0,D_/2,W,.05)):caja('cc',(x,y,H/2),(a,b,H),ca,V,bis=.01)
    for x in(-W/2,W/2):caja('cc',(x,0,H/2),(.05,D_,H),ca,V,bis=.01)
    caja('cc',(0,0,.03),(W,D_,.05),ca,V,bis=.01)
    for s in(-1,1):X=vacio('tp',V,(0,s*D_/2,H),(-s*abierta*2.0,0,0));caja('ct',(0,-s*D_/4,.02),(W,D_/2-.01,.035),ca,X,bis=.008)
    if abierta<.1:caja('ci',(0,0,H+.045),(.20,D_+.02,.012),ci,V,bis=0);caja('ci',(0,-D_/2-.03,H-.16),(.20,.012,.34),ci,V,bis=0)
    if et:p.texto(et,(0,-D_/2-.035,.48),.22,'#4a3320',padre=V)
    return V
def cuarto_v(t,puerta=.0,luz_=1.,ex='#ffe2b0',dia=False):   # la sala que se queda vacia: puerta al fondo (puerta = que tan abierta), marcas de los cuadros que ya no estan
    m.cielo([(-1,'#2a2a44'),(0,'#4a4a72'),(1,'#22284a')],.42 if not dia else .8);pa=m.mat('pareds#8a86a8' if not dia else 'paredsd','#8a86a8' if not dia else '#c8b49a',.9,bump=(14,.12,'ruido'));pi=m.mat('duela','#6a4a40',.42,coat=.3,bump=(5,.3,'ruido'));bl=m.mat('zocalo','#efe2cc',.5,coat=.2)
    for i in range(-11,12):caja('duela_',(i*.62,-1,-.05),(.60,13,.10),pi,bis=.012)
    for x,w in((-4.75,7.2),(5.25,6.2)):caja('pw',(x,3.,7.),(w,.25,14.2),pa);caja('zo',(x,2.84,.22),(w,.10,.44),bl)
    caja('pw',(.5,3.,9.75),(3.4,.25,8.7),pa);[caja('ja',(x,2.84,2.7),(.22,.30,5.5),bl,bis=.03) for x in(-1.05,2.05)];caja('ja',(.5,2.84,5.4),(3.3,.30,.24),bl,bis=.03)
    for x,z,w,h in((-3.4,4.2,1.5,1.9),(-5.0,3.6,1.0,1.3),(3.9,4.3,1.9,1.4)):caja('mk',(x,2.865,z),(w,.012,h),m.mat('marcav','#a39fc0' if not dia else '#ddcab0',.95),bis=0);m.tubo('cl',[(x,2.84,z+h/2+.10),(x,2.78,z+h/2+.10)],.025,m.mat('metalq','#8a92a4',.3,metal=.9),None,res=1)
    X=vacio('hoj',None,(-.94,2.95,0),(0,0,-puerta*1.45));ma=m.mat('maderac','#8a5236',.4,coat=.35,bump=(4,.35,'ruido'));caja('hoja',(1.44,0,2.66),(2.86,.14,5.26),ma,X,bis=.03)
    for z,h in((3.95,1.9),(1.55,1.9)):
        for x in(.76,2.12):caja('pan',(x,-.09,z),(1.05,.05,h),ma,X,bis=.04)
    m.bola('per',(2.62,-.16,2.5),.11,m.mat('oro','#e0a030',.22,metal=1),X)
    caja('fue',(.5,9.,3.),(14,.1,12),m.mat('afuera'+ex,ex,1,emi=1.6*luz_),bis=0);caja('pas',(.5,6.,-.06),(8,6.1,.1),m.mat('pasill','#b0a090',.5));l=m.luz('AREA',(.5,6.5,4.2),(.5,-2,1.),900*luz_*max(.02,puerta),ex,2.4);l.visible_camera=False;l.visible_glossy=False
def mundo(P,r=1.,rot=(0,0,0),nub=True,t=0,luces=False):   # un planeta de juguete
    V=vacio('mun',None,P,rot);V.scale=(r,)*3;m.esfera('mar',lambda x,y,z:(x,y,z),m.mat('marm','#3a86c8',.25,coat=.6,bump=(5,.25,'ruido')),V,72,48);ra=random.Random(12);ti=m.mat('tierram','#6fae4a',.85,bump=(7,.8,'ruido'));ti2=m.mat('tierram2','#c9a85a',.85,bump=(7,.8,'ruido'));nv_=m.mat('nievem','#f4f8ff',.7)
    def pega(th,fi,a,b,h,ma,n_='ti'):
        d=Vector((math.cos(fi)*math.cos(th),math.cos(fi)*math.sin(th),math.sin(fi)));fu=lambda x,y,z:tuple(q*(1+max(-.3,z)*h) for q in (x*a,y*b,math.sqrt(max(0,1-(x*a)**2-(y*b)**2))));o=m.esfera(n_,fu,ma,V,28,16);o.rotation_euler=d.to_track_quat('Z','Y').to_euler();return o
    for c,(th,fi,n) in enumerate(((-1.7,.35,7),(-.6,-.25,6),(.7,.3,8),(2.0,-.2,7),(2.9,.5,6),(-2.5,-.5,6),(-1.35,-.45,5))):
        for i in range(n):pega(th+ra.uniform(-.34,.34),fi+ra.uniform(-.24,.24),ra.uniform(.14,.27),ra.uniform(.12,.24),.045,ti if c%3 else ti2)
    pega(0,1.57,.42,.42,.05,nv_);pega(0,-1.57,.38,.38,.05,nv_)
    if nub:
        bn=m.mat('nubm','#ffffff',.9,emi=.12)
        for i in range(9):
            th,fi=ra.uniform(0,TAU)+t*.05,ra.uniform(-.8,.9)
            for j in range(3):d=Vector((math.cos(fi)*math.cos(th+.11*j),math.cos(fi)*math.sin(th+.11*j),math.sin(fi)+.02*j));m.bola('nu',d*1.09,(.10,.10,.065),bn,V,nu=16,nv=10)
    return V
CARGA=lambda e=0.:{-1:[(-.44,0,1.58),(-1.02,-.06,1.95+e),(-.96,-.02,2.72+e)],1:[(.44,0,1.58),(1.02,-.06,1.95+e),(.96,-.02,2.72+e)]}
def polvo(t,c,r,n=14,sem=2):
    if not 0<t<1.2:return
    ra=random.Random(sem);ma=m.mat('polvo%d'%round(8*(1-t/1.2)),'#b8b0c4',1,emi=.12*(1-t/1.2))
    for i in range(n):a=i*TAU/n+ra.random();d=r*(1-math.exp(-t*4))*ra.uniform(.7,1.2);m.bola('po',(c[0]+d*math.cos(a),c[1]+d*math.sin(a)*.8,c[2]+.15+.35*t*ra.random()),(.12+.22*t)*ra.uniform(.6,1.1)*(1-t/1.3),ma,None,nu=12,nv=8)
def fotito(V,k=1.):   # foto instantanea de los dos
    F=vacio('fot',V);F.scale=(k,)*3;placa('fo',.86,1.03,.02,.03,m.mat('fotob','#f6f0e2',.6),F,bis=.004);caja('fi',(0,-.014,.07),(.72,.006,.72),m.mat('fotoc','#f2b06a',.6),F,bis=0)
    for x,z,pe,su in((-.15,.05,'#2b1826','#2f6fc0'),(.16,.03,'#4a2a1c','#b8283c')):m.bola('fb',(x,-.018,z-.22),(.13,.006,.13),m.mat('sue'+su,su,.8),F,nu=20,nv=10);m.bola('fh',(x,-.021,z+.03),(.145,.006,.150),m.mat('pelo'+pe,pe),F,nu=22,nv=12);m.bola('fc',(x,-.026,z-.005),(.115,.006,.110),m.mat('piel','#f0b48a'),F,nu=22,nv=12);[m.bola('fj',(x+e*.042,-.032,z+.0),(.014,.004,.022),m.mat('iris','#1b0f22'),F,nu=10,nv=6) for e in(-1,1)];m.tubo('fs',[(x-.04,-.033,z-.050),(x,-.033,z-.066),(x+.04,-.033,z-.050)],.006,m.mat('iris','#1b0f22'),F,res=1)
    caja('fx',(0,-.019,-.33),(.72,.006,.10),m.mat('fotob','#f6f0e2'),F,bis=0)
# ---------- escenas
def e_ya(t,d):   # la sala a medio vaciar: se da vuelta y te mira
    k=t/d;e=S(0,1,k);cuarto_v(t,.0,.6);caja_c((-2.5,1.3,0),.2,1.05,et='COCINA');caja_c((-2.3,1.35,1.08),-.15,.85,et='LIBROS');caja_c((2.9,1.5,0),-.25,1.1,et='ROPA');u=S(.25,.85,t);m.muchacho('serio',pos=(0,.3,0),giro=lp(math.pi*.80,.06,u),t=t,mira=(lp(.3,0,u),0),cierra=max(0,1-abs(t-.55)/.13),brazos=BR());luzf((-3.4,-4,5.),(0,0,2),320,'#ffd0a0',2.);luzf((3.5,-3,3.5),(0,0,2),110,AZ,2.);luzf((0,2.4,6.4),(0,0,2.),160,'#ffc890',1.5);cam((lp(1.7,.25,e),lp(-7.6,-5.2,e),lp(1.9,2.4,e)),(0,.5,lp(2.2,2.4,e)),(0,.1,2.4),2.8,37,lp(.03,-.01,k));return .5,.3
def e_bien(t,d):   # de frente sonrie; por detras aprieta la foto
    k=t/d;e=S(.30,.86,k);cuarto_v(t,.35,.8);caja_c((-3.6,1.5,0),.3,1.1,et='ROPA');caja_c((3.4,1.6,0),-.2,1.05,et='COCINA');h=.012*math.sin(t*31)*S(.5,.9,k)
    m.muchacho('feliz',pos=(-1.0,0,0),giro=math.pi/2-.42,t=t,mira=(.4,0),cierra=max(0,1-abs(t-1.2)/.11,1-abs(t-3.)/.11),ladea=.03,brazos={-1:[(-.44,0,1.58),(-.72,.34,1.28),(-.28,.60+h,1.14)],1:[(.44,0,1.58),(.74,-.28,1.50),(.62,-.62,lp(1.5,2.0,S(.1,.4,k)))]});F=vacio('foa',OB('m'),(-.24,.74+h,1.06),(.15,.25,math.pi));fotito(F,.72)
    for q in([(-.25,.1),(-.05,.16),(.1,.02),(.26,.10)],[(-.02,.30),(.03,.1),(-.06,-.12)]):m.tubo('ar',[(x,-.022,z) for x,z in q],.006,m.mat('arru','#c9bfa8',.8),F,res=1)
    ella('triste',pos=(1.35,.15,0),giro=-math.pi/2+.42,t=t,mira=(-.4,-.2+.3*S(.5,.7,k)),inclina=.04,cierra=max(0,1-abs(t-2.)/.12),brazos={-1:LADO(-1,1.0),1:LADO(1,1.0)});maleta((2.5,.5,0),.4,.95);luzf((-3.4,-4,5.),(0,0,2),330,'#ffd0a0',2.);luzf((-3.8,2.,3.6),(-1.,.2,1.4),170,'#ffe0c0',1.4);luzf((3.5,-3,3.5),(0,0,2),120,AZ,2.)
    a=lp(-1.50,-2.95,e);R_=lp(7.4,4.1,e);C=(lp(.15,-1.05,e),.1);cam((C[0]+R_*math.cos(a),C[1]+R_*math.sin(a),lp(2.3,2.0,e)),(C[0]+lp(0,.25,e),C[1],lp(2.25,1.55,e)),(-1.,-.2,2.2) if k<.55 else (-1.35,.2,1.2),3.0,37,lp(.02,-.015,k));return .5,.3
def e_empacar(t,d):   # le cierra la caja: adentro va la taza de los dos
    k=t/d;e=S(0,1,k);cuarto_v(t,.2,.7);u=S(d*.45,d*.95,t);q=S(.02,d*.42,t);caja_c((0,-.2,0),.0,1.25,abierta=lp(1.,.0,u)+.001 if u<.98 else 0.,et='SUS COSAS');m.muchacho('triste' if k<.5 else 'feliz',pos=(-.05,1.05,0),t=t,giro=.0,inclina=.20,mira=(0,-.9),brazos={-1:[(-.44,0,1.58),(-.86,-.45,1.52),(lp(-.22,-.45,u),-1.05,lp(lp(2.0,1.55,q),1.50,u))],1:[(.44,0,1.58),(.86,-.45,1.52),(lp(.22,.45,u),-1.05,lp(lp(2.0,1.55,q),1.50,u))]})
    if q<1 or u<.4:lo=m.mat('tazar','#d0453a',.2,coat=.9);z=lp(1.95,.55,q);torno('taz',[(.001,0),(.22,0),(.25,.05),(.25,.46),(.22,.46),(.21,.06),(.001,.05)],lo,None,40).location=(0,-.12,z);m.tubo('asa',[(.24,-.12,z+.38),(.40,-.12,z+.34),(.40,-.12,z+.14),(.24,-.12,z+.10)],.035,lo,None);p.texto('2',(0,-.385,z+.24),.24,'#fff4e0')
    luzf((-3.,-4,5.),(0,0,1.5),380,'#ffd0a0',2.);luzf((3.5,-3,3.5),(0,0,2),120,AZ,2.);cam((lp(1.1,-.3,e),lp(-5.2,-4.7,e),lp(4.0,3.2,e)),(0,.2,lp(1.75,1.85,e)),(0,-.3,1.7),2.8,37,lp(-.03,.01,k));return .5,.25
def e_suerte(t,d):   # desde el pasillo: ella se va y el, en la puerta, le desea suerte
    k=t/d;e=S(0,1,k);cuarto_v(t,1.05,.0);quita('fue','pas');pi=m.mat('pasill','#a8988c',.35,coat=.3);caja('pas',(.5,10.,-.06),(10,14,.1),pi);al=m.mat('alfo','#8a3a44',.95,sheen=.6,bump=(9,.4,'tejido'));caja('alf',(.5,10,.0),(2.4,14,.03),al);[caja('mur',(x,10,4.),(.2,14,8.),m.mat('murp','#a894a0',.9,bump=(12,.12,'ruido'))) for x in(-3.2,4.2)];[caja('zq',(x,10,.24),(.08,14,.44),m.mat('zocalo','#efe2cc'),bis=.02) for x in(-3.06,4.06)]
    for x in(-3.,4.):m.bola('apl',(x,6.2,4.6),(.16,.22,.30),m.mat('aplq','#ffdca0',emi=6.),None,nu=18,nv=12);luzf((x*.8,6.4,4.8),(.5,5.,1.5),150,'#ffca8a',.8)
    f=t*6.4;y=5.2+1.15*t;ella('triste',pos=(1.25,y,.03*abs(math.sin(f))),giro=math.pi-.10,t=t,mira=(.15,-.45),inclina=.05,cierra=max(0,1-abs(t-.9)/.12),brazos={-1:LADO(-1,1.05,.66,-.1),1:LADO(1,1.0,.64,.14*math.sin(f))});pasos(f,.30,'el');maleta((1.98,y-.05,.20),math.pi/2+.1,.85);w=.22*math.sin(t*10);m.muchacho('feliz',pos=(-.05,2.75,0),giro=math.pi-.10,t=t,mira=(-.3,0),ladea=.05,cierra=max(0,1-abs(t-.7)/.1),brazos={-1:LADO(-1,1.0),1:[(.44,0,1.58),(.98,-.10,1.95),(.94+w,-.22,2.75)]})
    luzf((-.5,-.5,5.),(0,2.8,2),200,'#ffc890',1.6);luzf((.2,11.5,6.),(.4,5,2.),620,'#ffe2c0',2.6);cam((lp(-.9,-.3,e),lp(13.4,12.4,e),lp(2.0,2.4,e)),(lp(.7,.55,e),3.,lp(2.45,2.4,e)),(-.05,2.8,2.4) if t>.6 else (1.2,y,2.4),3.6,lp(37,35,e),lp(-.03,.015,k));return .5,.3
TC=.95   # cuando cae el mundo (se ajusta con la voz)
def e_mundo(t,d):   # se cierra la puerta y se le cae el mundo encima
    k=t/d;e=S(0,1,k);tc=J.get('cae',None);tc=(tc-J['esc'][J['nom'].index('mundo')]) if tc else d*.55;pu=1-S(.05,.62,t);cuarto_v(t,.95*pu,1.);r=2.15;cae=min(1,max(0,(t-tc+.34)/.34));q=t-tc;hun=.38*math.exp(-max(0,q)*2.2)*math.cos(max(0,q)*7)*(q>0)+.10*(q>0);zc=2.98+r-hun;z=lp(13,zc,cae**2)
    m.muchacho('feliz' if t<.55 else 'triste' if q<-.1 else 'susto' if q<.35 else 'triste',pos=(.35,.4,-hun*.5),giro=math.pi*lp(.90,.02,S(.55,1.15,t)),t=t,mira=(0,-.6 if q<-.3 else .5),inclina=.10*(q<0)+.16*(q>0),cierra=max(0,1-abs(t-1.)/.12,1-abs(q-.1)/.2),brazos=BR() if q<-.12 else CARGA(-.12),rodillas=False)
    if t>tc-.4:mundo((.35,.5,z),r,(.3,.2,.4+.1*t),t=t)
    polvo(q,(.35,.3,0),3.2);g=.10*math.exp(-max(0,q)*6)*math.sin(q*60)*(q>0);luzf((-3.6,-5,5.5),(0,0,2.4),420,'#ffd0a0',2.2);luzf((4.,-4,4),(0,0,3),240,AZ,2.2);cam((lp(1.5,-.4,e)+g,lp(-6.4,-9.6,S(0,.75,k)),lp(2.2,2.2,e)+g),(.3,.6,lp(2.4,3.5,S(.2,.7,k))),(.3,.2,2.4),3.4,lp(37,34,e),lp(-.02,.015,k)+g*.1);return .5,.35
def butacas(n=(13,5)):   # teatro vacio, visto desde atras
    ro=m.mat('terci','#8a1f34',.9,sheen=.7);ma=m.mat('mader3','#4a2a20',.5,coat=.3);me=None
    for j in range(n[1]):
        for i in range(n[0]):
            x=(i-(n[0]-1)/2)*1.42+(j%2)*.3;y=-4.2-1.75*j;z=-1.5+.42*j;placa('bu',1.22,1.45,.26,.30,ro,None,(x,y,z+1.55),(.10,0,0),bis=.07);caja('as',(x,y+.55,z+.95),(1.14,.95,.24),ro,bis=.08)
            for s in(-1,1):caja('br',(x+s*.68,y+.42,z+1.22),(.12,1.0,.10),ma,bis=.03)
def e_sostiene(t,d):   # un teatro vacio: nadie aplaude
    k=t/d;e=S(0,1,k);m.cielo([(-1,'#0c0a16'),(0,'#1a1428'),(1,'#0c0a16')],.5);butacas();ta=m.mat('tabl','#7a4a2c',.35,coat=.4,bump=(4,.3,'ruido'));[caja('tb',(i*.9,2.2,-.06),(.88,9.4,.12),ta,bis=.01) for i in range(-10,11)];caja('fr',(0,-2.5,-.9),(19,.2,1.7),m.mat('mader3','#4a2a20',.5,coat=.3));te=m.mat('telon','#a8243c',.85,sheen=.8);n=150;V=[];F=[]
    for i in range(n+1):x=-11+22*i/n;y=5.2+.34*math.sin(i*1.05)+.12*math.sin(i*.37);V+=[(x,y,0),(x,y,11)]
    m.malla('tel',V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)],te);r=2.15;tem=.02*math.sin(t*23);h=.06*math.sin(t*2.2);m.muchacho('triste',pos=(0,1.2,-h*.4),t=t,giro=.06,mira=(.0,-.2),inclina=.14,ladea=.03*math.sin(t*1.7),cierra=max(.25,1-abs(t-1.3)/.25),brazos=CARGA(-.10+tem));mundo((0,1.3,2.9+r-h+tem*.3),r,(.3,.2,.5+.06*t),t=t)
    for i in range(3):q=(t*.9+i/3)%1;m.bola('su',(.62*(-1)**i+.25*q*(-1)**i,.55,2.75-q*q*1.3+.2*q),(.05,.05,.075),m.mat('sudor','#9adcff',.1,emi=.5),None,nu=12,nv=8)
    q=m.luz('SPOT',(-1.5,-9,13),(0,1.2,3.),15000,'#ffe6bc',.5);q.visible_glossy=False;luzf((5,-1,8),(0,1.5,3.5),240,AZ,2.5);luzf((-1.5,-2.2,1.4),(0,1.2,2.2),170,'#ffdcb0',1.2);luzf((-6,4,6),(0,1.5,4),160,'#ff9a8a',2.);luzf((0,-12,5),(0,-6,0),420,'#a890d0',4.);cam((lp(3.2,.4,e),lp(-17.5,-13.6,e),lp(5.6,4.6,e)),(0,1,lp(2.7,3.3,e)),(0,1,3.),5.,lp(31,33,e),lp(.03,-.01,k));return .55,.45
def e_lejos(t,d):   # sube la camara: arriba, del otro lado, ella ya llego
    k=t/d;e=S(.10,.72,k);m.cielo([(-1,'#1a1c3c'),(0,'#5a4a86'),(.2,'#3a3a7a'),(1,'#10163a')],.9);estrellas(420,5);r=2.15;zc=2.8+r;cy=.3;tem=.018*math.sin(t*23);m.muchacho('triste',pos=(0,.1,0),t=t,inclina=.14,giro=.05,cierra=.3,mira=(0,-.3),brazos=CARGA(-.10+tem));mundo((0,cy,zc),r,(.30,.10,.9),t=t);SZ=lambda x,y:zc+math.sqrt(max(.01,r*r*1.01-x*x-(y-cy)**2))
    L=Lote(.145,(0,0,0));[casita(L,(x/.145,y/.145,SZ(x,y)/.145-.25),g,1.,1.,s) for x,y,g,s in((.62,.42,-.35,3),(1.12,.30,-.45,5),(.95,.86,-.1,8),(.25,.95,.1,14))];L.fin();luzf((.75,-.1,SZ(.75,.3)+.75),(.6,.3,zc+r-.2),14,'#ffc070',.5);[arbolito(x,y,SZ(x,y)-.03,.15,'#5b9a42',i) for i,(x,y) in enumerate(((-.75,.75),(-1.05,.45),(-.35,1.0),(1.45,.55)))]
    f=t*8;u=S(.30,1.02,k);x=lp(-.95,.16,u);y=.02;q=-math.atan2(x,r);R=ella('feliz',pos=(x,y,SZ(x,y)-.01+.012*abs(math.sin(f))),giro=lp(1.15,.55,S(.8,1.,k)),t=t,mira=(.3,.2),brazos={-1:LADO(-1,1.0,.64,.16*math.sin(f)),1:LADO(1,1.0,.64,-.16*math.sin(f))});R.scale=(.235,)*3;pasos(f,.34*(k<.97),'el');maleta((x-.24,y+.02,SZ(x-.24,y)-.01),.9,.19)
    luzf((-4,-5,5),(0,0,2.8),520,'#ffd8b0',2.2);luzf((-3,-4,zc+r+3.),(0,0,zc+r-.3),380,'#ffe0c0',1.6);luzf((5,-4,zc),(0,0,zc),340,AZ,2.4);to=zc+r;cam((lp(.9,-.25,e),lp(-5.6,-4.5,e),lp(2.0,to+.75,e)),(lp(0,.10,e),0,lp(2.65,to+.22,e)),(0,-.3,2.5) if e<.5 else (x,y,to+.3),3.2,lp(37,38,e),lp(-.02,.01,k));return .55,.25
def e_toca(t,d):   # ahora tu
    k=t/d;e=S(0,1,k);m.cielo([(-1,'#1a1c3c'),(0,'#4a4480'),(.2,'#34387a'),(1,'#10163a')],.8);estrellas(300,5);r=2.15;m.muchacho('triste' if t<.55 else 'serio',pos=(0,0,0),t=t,giro=.03,mira=(0,lp(-.7,.05,S(.4,.62,t))),inclina=lp(.16,.06,S(.3,.8,t)),cierra=1-S(.34,.55,t),brazos=CARGA(-.10+.018*math.sin(t*23)));mundo((0,.1,2.9+r),r,(.3,.2,.9+.05*t),t=t);luzf((-3.4,-5,4.),(0,0,2.4),420,'#ffd8b0',2.);luzf((4,-3,3.5),(0,0,2.6),200,AZ,2.);cam((lp(.9,.1,e),lp(-4.9,-3.9,e),lp(1.9,2.25,e)),(0,0,lp(2.55,2.5,e)),(0,-.5,2.5),2.8,37,lp(.03,-.01,k));return .45,.3
def e_suelta(t,d):   # baja los brazos... y el mundo no se cae: flota
    k=t/d;e=S(0,1,k);m.cielo([(-1,'#2a2c5c'),(0,'#8a6aa0'),(.2,'#4a4a92'),(1,'#141c48')],lp(.8,1.05,k));estrellas(300,5);caja('sue',(0,2,-.06),(60,40,.12),m.mat('sueln','#4a5480',.8,bump=(1.2,.6,'ruido')));u=S(.18,.75,t);b=S(.55,2.2,t);r=2.15;L_=LADO;B={}
    for s in(-1,1):A_=CARGA(-.1)[s];Z_=L_(s,1.25,.70,-.1);B[s]=[tuple(lp(a,c,u) for a,c in zip(q,w)) for q,w in zip(A_,Z_)]
    m.muchacho('serio' if t<.9 else 'feliz',pos=(0,0,0),t=t,giro=.04,mira=(0,lp(0,1.,S(.6,1.,t))),inclina=lp(.06,-.20,S(.5,1.1,t)),cierra=max(0,1-abs(t-.55)/.12),brazos=B);mundo((.25*b,.1+.5*b,2.9+r+2.0*b+.06*math.sin(t*2)),r*lp(1,.94,b),(.3,.2,.95+.25*t),t=t);m.chispas('ch',((-3.5,3.5),(-2,4),(.5,7)),70,'#fff0b0',.016,5,6,t=t,vel=.5);luzf((-3.6,-6,5.),(0,0,2.8),560,'#ffd8b0',2.);luzf((4,-3,3.5),(0,0,3.),240,AZ,2.);cam((lp(.2,-.9,e),lp(-5.6,-10.4,e),lp(2.0,2.0,e)),(0,.2,lp(2.9,4.6,e)),(0,-.2,2.5),3.4,lp(36,33,e),lp(-.02,.01,k));return .55,.25
mez=lambda A,B,u:[tuple(lp(a,c,u) for a,c in zip(q,w)) for q,w in zip(A,B)]
def e_quien(t,d):   # la misma puerta, ahora la abre el: sale al sol, con el mundo flotando en el cielo
    k=t/d;e=S(0,1,k);u=S(.10,.85,t);cuarto_v(t,-u,1.,dia=True,ex='#cfeaff');quita('fue','pas');c,f=CIELOS['dia'];m.cielo(c,f);caja('pasto',(.5,24,-.10),(80,42,.1),m.mat('claro_#8fc455','#8fc455',.95,sheen=.4,bump=(1.2,.8,'ruido')));caja('ace',(.5,6.,-.04),(2.6,7,.1),m.mat('tierrac','#c9a478',.95,bump=(3,.8,'ruido')));[arbolito(x,y,0,kk,'#4f8a3c',i) for i,(x,y,kk) in enumerate(((-4.,14,1.9),(4.8,16,2.1),(-7.5,20,2.4),(8.6,22,2.5),(2.6,30,2.6)))];mundo((-.5+.15*t,30,10.5+.5*t),2.9,(.3,.2,.6+.12*t),t=t);l=m.luz('SUN',(6,30,26),(0,0,0),3.6*u+.2,'#ffe8c4',ang=.03)
    f=t*6.2;y=lp(1.5,5.6,S(.55,d+.3,t));m.muchacho('feliz',pos=(.52,y,.03*abs(math.sin(f))*(t>.7)),giro=math.pi-.02,t=t,brazos={1:LADO(1,1.05,.66,-.18*math.sin(f)*(t>.7)),-1:mez([(-.44,0,1.58),(-.84,-.38,1.72),(-.78,-1.0,1.95)],LADO(-1,1.05,.66,.18*math.sin(f)*(t>.7)),S(.55,.95,t))})
    if t>.7:pasos(f,.34,'m')
    caja_c((-2.9,1.5,0),.25,1.05,et='LO MÍO');luzf((-3.4,-4,5.),(0,0,2),lp(300,160,u),'#ffd8b0',2.2);luzf((.5,2.2,4.5),(.5,-3,0),500*u,'#fff0d8',2.);cam((lp(-.9,.35,e),lp(-7.2,-4.6,e),lp(2.5,2.9,e)),(lp(.3,.45,e),4,lp(2.75,3.3,e)),(.45,y,2.2),3.6,lp(35,34,e),lp(.02,-.01,k));return .6,.2
FPS=24;J={}
ESC=[(e_ya,0),(e_bien,1.8),(e_empacar,5.8),(e_suerte,7.2),(e_mundo,8.9),(e_sostiene,12.9),(e_lejos,16.),(e_toca,19.),(e_suelta,20.3),(e_quien,22.3)];FINV=26.
if os.path.exists(os.path.join(AQ,'quedo_tiempos.json')):J=json.load(open(os.path.join(AQ,'quedo_tiempos.json')));ESC=[(f,a) for (f,_),a in zip(ESC,J['esc'])];FINV=J['fin']
exec(FILMA)
