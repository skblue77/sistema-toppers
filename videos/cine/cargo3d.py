"""«La ultima vez que te cargo» (short de 50 s, 3D). El papa, el nene y el mismo nene ya grande (el muchacho).
blender -b --python cargo3d.py -- salida ancho muestras [gpu] segundos|a-b"""
import os;_b=os.path.join(os.path.dirname(os.path.abspath(__file__)),'base_corto.py');exec(open(_b,encoding='utf-8').read())
def cama(P=(0,0,0),g=0.,t=0,c='#3d6f8c',duerme=True,k=.56):   # cama con el nene dormido; la cabecera queda en +y
    B=vacio('camaB',None,P,(0,0,g));B.scale=(.66,)*3;X=vacio('acost',B,(0,-.55,1.05),(-math.pi/2+.10,0,0));re=.02*math.sin(t*1.9)
    if duerme:R=m.muchacho('feliz',n='ni',mira=(0,0),cierra=1,t=t,ladea=.12,brazos={-1:[(-.44,0,1.58),(-.66,-.16,1.2),(-.34,-.40,1.02)],1:[(.44,0,1.58),(.66,-.16,1.2),(.34,-.40,1.10)]});R.parent=X;R.scale=(.80,)*3
    bl=m.mat('sabana','#dfe4f4',.9,sheen=.5,bump=(10,.15,'tejido'));ma=m.mat('maderac','#8a5236',.4,coat=.35,bump=(4,.35,'ruido'));caja('colchon',(0,0,.48),(2.3,3.9,.62),bl,B,bis=.14);caja('base',(0,0,.16),(2.5,4.1,.3),ma,B,bis=.04);caja('cabec',(0,2.02,1.05),(2.6,.16,2.1),ma,B,bis=.08)
    m.esfera('almo',lambda x,y,z:(x*.90,1.35+y*.5,.94+z*.22*(1-.25*x*x)),bl,B);f=lambda x,y:.84+.66*max(0,1-(x/.85)**2)**.55*(1-.10*S(.0,-1.9,y))+re+.03*math.sin(x*9+y*4);nx,ny=44,44
    V=[((i/nx-.5)*2.46,-1.9+2.1*j/ny,f((i/nx-.5)*2.46,-1.9+2.1*j/ny)-.60*S(1.04,1.23,abs((i/nx-.5)*2.46))) for j in range(ny+1) for i in range(nx+1)];m.malla('cobi',V,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],m.mat('cobijan'+c,c,.95,sheen=.7,bump=(14,.4,'tejido')),B,sol=.05);return B
def sala(calor=1.,c='#b98a62'):   # pared calida con zocalo y piso de madera
    pi=m.mat('duela','#6a4434',.45,coat=.25,bump=(5,.3,'ruido'))
    for i in range(-9,10):caja('duela_',(i*.62,-1,-.05),(.60,12,.10),pi,bis=.012)
    caja('paredS',(0,2.6,3.6),(16,.2,7.4),m.mat('pareds'+c,c,.9,bump=(14,.12,'ruido')));caja('zoc',(0,2.46,.22),(16,.10,.44),m.mat('zocalo','#efe2cc',.5,coat=.2))
def retrato(x,z,w,h,i,vacia=False):   # cuadro en la pared, con una foto de los dos
    V=vacio('ret',None,(x,2.42,z),(0,.02*(-1)**i,0));ma=m.mat('marcof%d'%(i%2),('#7a4a2c','#c9963f')[i%2],.4,coat=.5);caja('mf',(0,0,0),(w,.10,h),ma,V,bis=.03);caja('pf',(0,-.055,0),(w*.86,.02,h*.86),m.mat('paspa','#f4ecdc' if not vacia else '#d8ccb4',.9),V,bis=0)
    if vacia:return V
    caja('fo',(0,-.068,0),(w*.70,.01,h*.70),m.mat('foto%d'%(i%3),('#8fc0e0','#f0b878','#a8cf98')[i%3],.5),V,bis=0);s=h*.30
    for dx,k,pe in((-.16*w,1.,'#3a2a20'),(.15*w,.62,'#2b1826')):
        z0=-.20*h;m.bola('fc',(dx,-.085,z0+s*1.05*k),(s*.40*k,.012,s*.44*k),m.mat('pielf','#f0b48a',.6),V,nu=20,nv=14);m.bola('fp',(dx,-.083,z0+s*1.28*k),(s*.44*k,.011,s*.30*k),m.mat('pelof'+pe,pe,.6),V,nu=20,nv=14);m.bola('fb',(dx,-.080,z0+s*.35*k),(s*.44*k,.010,s*.46*k),m.mat('ropaf%d'%(k<1),'#2f6fc0' if k<1 else '#8a5a34',.7),V,nu=20,nv=14)
    return V
def movilote(P,rot,k,nom='Papá',on=1.,sub='llamando…'):   # telefono grande con la llamada en pantalla
    V=vacio('mvg',None,P,rot);V.scale=(k,)*3;placa('mc',1.06,2.10,.14,.16,m.mat('mcarc','#1c1e2c',.25,coat=.8),V,bis=.03);q=round(on*20)
    placa('mp',.96,2.0,.02,.12,m.mat('mpan%d'%q,'#16324a',.25,coat=.8,emi=.55*on),V,(0,-.075,0),bis=.005)
    if on>.03:
        m.bola('mfo',(0,-.09,.45),(.24,.012,.24),m.mat('mfoc%d'%q,'#e8b070',.5,emi=.9*on),V,nu=28,nv=16);m.bola('mfh',(0,-.10,.50),(.10,.012,.11),m.mat('mfi%d'%q,'#7a4c2a',.5,emi=.3*on),V,nu=20,nv=12);m.bola('mfh2',(0,-.10,.32),(.16,.012,.10),m.mat('mfi%d'%q,'#7a4c2a'),V,nu=20,nv=12)
        p.texto(nom,(0,-.10,.02),.24,'#ffffff',emi=round(.9*on,1),padre=V)
        if sub:p.texto(sub,(0,-.10,-.20),.095,'#cfe4f4',emi=round(.7*on,1),padre=V)
        for x,c in((-.24,RO),(.24,'#30c860')):m.bola('mbo',(x,-.09,-.62),(.13,.015,.13),m.mat('mbt%d'%q+c,c,.4,emi=1.5*on),V,nu=24,nv=14)
        l=m.luz('AREA',(0,0,0),(0,-1,0),26*on*k*k,'#bfe0ff',.9*k);l.parent=V;l.location=(0,-.2,0);l.rotation_euler=(math.pi/2,0,0);l.visible_camera=False;l.visible_glossy=False
    return V
LADO=lambda s,z,x=.62,y=-.10:[(s*.44,0,1.58),(s*.62,y*.5,(1.58+z)/2),(s*x,y,z)]
# ---------- escenas
def e_baja(t,d):   # lo baja de sus brazos
    k=t/d;e=S(0,1,k);u=S(.7,d*.86,t);campo('oro',t,sol=(-16,-30,14),fs=3.2);h=lp(1.02,0,u);papa('feliz',giro=-.40,inclina=.05+.16*u,ladea=.05,mira=(-.4,-.3-.4*u),t=t,pos=(.25,0,0),brazos={-1:[(-.44,0,1.58),(-.86,-.36,lp(1.75,1.2,u)),(-.66,-.80,lp(1.86,1.02,u))],1:[(.44,0,1.58),(.40,-.55,lp(1.55,1.15,u)),(.02,-.92,lp(1.72,.98,u))]})
    nene('feliz',pos=(-.52,-.62,h),giro=.35,mira=(.5,.5*(1-u)),t=t,ladea=-.06,brazos={-1:LADO(-1,lp(2.1,1.0,u),.80),1:LADO(1,lp(2.2,1.0,u),.80)});cam((lp(-2.6,-.6,e),lp(-7.4,-6.4,e),lp(1.5,2.0,e)),(-.05,0,lp(2.05,1.75,e)),(0,-.3,1.9),3.,40,lp(-.03,.01,k));return .5,.1
def e_nunca(t,d):   # se van caminando de la mano, hacia el atardecer
    k=t/d;e=S(0,1,k);campo('oro',t,sol=(3,60,9),fs=3.6);y=1.0*t;f=t*6.2;papa('feliz',giro=math.pi,pos=(-.35,y,.035*abs(math.sin(f))),t=t,mira=(0,0),inclina=-.02,brazos={-1:LADO(-1,.98,.70,-.05),1:LADO(1,1.0,.62,.25*math.sin(f))});pasos(f,.40,'pa')
    nene('feliz',giro=math.pi-.10,pos=(.72,y,.05*abs(math.sin(f*1.4))),t=t,brazos={1:[(.44,0,1.58),(.56,-.05,1.66),(.58,-.05,1.74)],-1:LADO(-1,1.1,.70,.3*math.sin(f*1.4))});pasos(f*1.4,.5,'ni');cam((lp(.9,.1,e),lp(-5.6,-6.6,e)+y*.5,lp(1.2,2.9,e)),(.05,6,lp(2.0,2.7,e)),(0,y,1.8),3.4,38,lp(.02,-.01,k));return .6,.1
def e_cuenta(t,d):   # de frente, tan tranquilos; una hoja cae
    k=t/d;e=S(0,1,k);campo('oro',t,sol=(-14,-34,13),fs=3.2);y=-.9*t;f=t*6.2;papa('serio',giro=0,pos=(.42,y+1.4,.035*abs(math.sin(f))),t=t,mira=(.6,-.3),brazos={-1:LADO(-1,.98,.70,-.05),1:[(.44,0,1.58),(.74,-.25,1.35),(.50,-.52,1.66)]});pasos(f,.40,'pa')
    nene('feliz',giro=.05,pos=(-.66,y+1.4,.05*abs(math.sin(f*1.4))),t=t,mira=(-.7,.5),brazos={1:[(.44,0,1.58),(.56,-.05,1.66),(.60,-.05,1.74)],-1:LADO(-1,1.1,.70,.3*math.sin(f*1.4))});pasos(f*1.4,.5,'ni');h=m.mat('hojaseca','#e08a2a',.7)
    a=t*3.;o=m.malla('hs',[(-.10,0,0),(0,.05,.16),(.10,0,0),(0,-.05,-.16)],[(0,1,2,3)],h,suave=False,sol=.008);o.location=(-1.15+.25*math.sin(a),y+.7,lp(2.9,1.3,k));o.rotation_euler=(a*.7,a*.4,a);cam((lp(-1.0,.6,e),lp(-6.0,-5.4,e)+y,lp(1.1,1.5,e)),(-.05,0+y,lp(1.75,1.85,e)),(0,y+1.1,1.8),3.,40,lp(.02,-.02,k));return .5,.1
def e_foto(t,d):   # la pared de las fotos; una se quedo sin foto
    k=t/d;e=S(0,1,k);sala()
    for i,(x,z,w,h) in enumerate(((-2.15,3.3,1.0,1.25),(-.85,3.75,1.15,.90),(-.95,2.55,.90,1.10),(-2.3,1.85,1.05,.85),(2.55,3.5,.95,1.2))):retrato(x,z,w,h,i)
    retrato(.72,3.05,1.35,1.65,5,True);m.luz('AREA',(-2.,-3.6,5.0),(-.6,2.4,2.9),300,'#ffd2a0',1.6);m.luz('SPOT',(.9,-1.2,6.2),(.72,2.4,3.0),700,'#ffe6c0',2.6)
    cam((lp(-2.1,.50,S(0,.75,k)),lp(-2.3,-1.0,e),lp(3.0,3.05,e)),(lp(-1.7,.72,S(0,.75,k)),2.4,lp(3.0,3.05,e)),(.72,2.3,3.0),2.8,40,lp(-.02,.01,k));return .5,.25
def e_carro(t,d):   # dormido en el asiento de atras; pasan los faroles
    k=t/d;e=S(0,1,k);noche(.6);estrellas(160,8);as_=m.mat('asiento','#6a4a58',.8,sheen=.4,bump=(9,.3,'tejido'));oz=m.mat('carro','#20222e',.5,coat=.3);caja('as1',(0,.55,.35),(4.6,1.5,.70),as_,bis=.18);caja('as2',(0,1.25,1.5),(4.6,.42,2.1),as_,bis=.18)
    for x in(-1.1,1.1):caja('as3',(x,1.10,2.72),(.95,.34,.48),as_,bis=.14)
    caja('te',(0,1.2,4.05),(6,3.4,.30),oz,bis=.1);caja('pi1',(-2.25,1.9,3.0),(.22,.3,2.4),oz,bis=.05,rot=(0,.25,0));caja('pi2',(2.25,1.9,3.0),(.22,.3,2.4),oz,bis=.05,rot=(0,-.25,0));caja('ba',(0,1.9,2.30),(4.6,.3,.20),oz,bis=.05);v=(t*.85)%1
    for i in range(3):
        x=-9+((i*6.4+t*7.5+4.6)%19.2);m.bola('far',(x,9,4.4),.26,m.mat('farc','#ffcf8a',emi=12),None,nu=16,nv=12);m.tubo('pos',[(x,9,-1),(x,9,4.2)],.06,oz)
    R=nene('feliz',k=.72,pos=(-.15,.30,.28),giro=-.10,cierra=1,ladea=.30,inclina=.10,t=t,brazos={-1:LADO(-1,1.05,.50,-.35),1:LADO(1,1.05,.50,-.35)},rodillas=True);m.tubo('cin',[(-.50,.20,1.40),(-.40,.06,1.27),(-.24,-.03,1.10),(-.05,-.05,.94),(.12,.0,.80),(.22,.12,.70)],.034,m.mat('cinto','#3a3c48',.5))
    w=math.exp(-((v-.5)/.16)**2);q=m.luz('AREA',(lp(4.5,-4.5,v),-1.5,4.4),(0,.4,1.5),150+560*w,'#ffcf8a',1.2);m.luz('AREA',(-2.5,-3.6,3.2),(0,.4,1.5),190,AZ,2.);cam((lp(.7,-.35,e),lp(-3.9,-3.1,e),lp(2.1,1.8,e)),(0,.4,lp(1.70,1.62,e)),(0,.2,1.5),2.6,38,lp(.03+.006*math.sin(t*7),-.02,k));return .6,.35
def e_cama(t,d):   # lo sube cargado, dormido en su hombro
    k=t/d;e=S(0,1,k);ma=m.mat('maderac','#8a5236',.4,coat=.35,bump=(4,.35,'ruido'));pa=m.mat('pareds#8a6a5a','#8a6a5a',.9,bump=(14,.12,'ruido'))
    for i in range(14):caja('esc',(0,i*.62,i*.34-.17),(3.6,.66,.34),ma,bis=.03)
    for x in(-2.0,2.0):caja('pl',(x,4,3.6),(.2,12,11),pa)
    caja('pfon',(0,8.8,6),(4.4,.2,9),pa);y=.62*(.6+t*1.15);z=y*.34/.62;f=t*1.15*math.pi*1.0;papa('serio',giro=math.pi,pos=(-.18,y,z+.03*abs(math.sin(f))),t=t,inclina=.02,ladea=-.06,brazos={-1:[(-.44,0,1.58),(-.80,-.40,1.45),(-.66,-.72,1.52)],1:[(.44,0,1.58),(.62,-.42,1.45),(.05,-.72,1.40)]});pasos(f,.45,'pa')
    nene('feliz',k=.60,pos=(.62,y+.42,z+1.05),giro=.18,cierra=1,ladea=-.34,inclina=.10,t=t,brazos={-1:[(-.44,0,1.58),(-.80,-.40,1.75),(-.98,-.66,1.60)],1:LADO(1,1.0,.60,-.1)});m.luz('POINT',(.9,7.4,7.6),(0,0,0),420,'#ffb870',.3);m.luz('AREA',(0,-2.2,4.2),(0,1,2.2),130,AZ,1.6)
    cam((lp(1.75,1.25,e),lp(-4.0,-3.0,e)+y*.55,lp(2.2,2.9,e)+z*.5),(.12,2.2+y*.4,lp(2.3,2.5,e)+z*.75),(.3,y,z+2.2),3.,38,lp(-.03,.01,k));return .6,.35
def e_ultima(t,d):   # apaga y cierra: esa fue la ultima
    k=t/d;e=S(0,1,k);u=S(.35,d*.92,t);pa=m.mat('pareds#3a4a86','#3a4a86',.9,bump=(14,.12,'ruido'));pi=m.mat('duela','#4a3438',.45,coat=.25,bump=(5,.3,'ruido'));noche(.35)
    for i in range(-9,10):caja('duela_',(i*.62,-1,-.05),(.60,12,.10),pi,bis=.012)
    for x in(-3.6,4.55):caja('pw',(x,2.6,3.2),(5.5,.2,6.6),pa)
    caja('pw2',(.48,2.6,5.45),(2.7,.2,2.2),pa);cl=m.mat('pasillo','#ffd9a0',.8,emi=1.1);caja('pas',(.48,6.2,2.4),(3.6,.1,6),cl);caja('pasp',(.48,4.4,-.05),(2.6,3.6,.1),pi);X=vacio('bis',None,(1.78,2.55,0),(0,0,lp(1.05,.05,u)));ma=m.mat('maderac','#8a5236',.4,coat=.35,bump=(4,.35,'ruido'));caja('hoja',(-.93,0,2.18),(1.86,.10,4.34),ma,X,bis=.03);m.bola('per',(-1.70,-.12,2.1),.08,m.mat('oro','#e0a030',.22,metal=1),X)
    papa('feliz',giro=-.30,pos=(lp(.28,.50,u),lp(2.95,3.45,u),0),t=t,mira=(-.7,-.5),ladea=.05,brazos={-1:LADO(-1,1.0,.62,-.1),1:[(.44,0,1.58),(.72,-.45,1.72),(lp(.75,.60,u),lp(-1.05,-.72,u),2.0)]});m.luz('AREA',(.48,5.4,4.6),(.3,-1,.3),1100*(1-.90*u),'#ffc27a',1.6);m.luz('AREA',(-3.,-3.,4.4),(-.9,-.6,.8),130,AZ,2.);m.luz('AREA',(1.6,.2,3.4),(.4,3,2.4),60*(1-.6*u),'#ffc27a',1.);cama((-1.35,-.35,0),.62,t)
    cam((lp(-2.9,-2.35,e),lp(-4.6,-3.9,e),lp(3.3,3.1,e)),(lp(-.35,-.55,e),1.2,lp(1.55,1.25,e)),(-1.2,-.2,1.0),3.2,36,lp(.02,-.01,k));return .65,.45
def e_crece(t,d):   # las rayitas de la puerta suben; detras, el papa va y viene del trabajo
    k=t/d;e=S(0,1,k);sala(c='#a9b48c');bl=m.mat('zocalo','#efe2cc',.5,coat=.2);caja('ja',(-1.02,.35,2.4),(.34,.34,4.9),bl,bis=.02);ed=min(3,int(k*4.0));A_=(.56,.68,.82,.96);la=m.mat('lapiz','#c0392b',.6)
    for i in range(ed+1):z=A_[i]*3.42;caja('ray',(-.98,.165,z),(.26,.012,.030),la,bis=0);p.texto(str((4,8,12,17)[i]),(-1.02,.16,z+.13),.17,'#8a3a2a',padre=None)
    q=k*4.0-ed;h=A_[ed]*(1+.06*math.exp(-q*7)*math.cos(q*22));R=m.muchacho('feliz',n='ni',pos=(.0,.05,0),giro=.12,t=t,mira=(-.3,.5),cierra=max(0,1-abs(q-.5)/.12),brazos=BR());R.scale=(h,)*3;x=3.6*(1 if ed%2==0 else -1)*(1-2*min(1,q*1.05));f=t*9;papa('serio',pos=(x,1.55,.03*abs(math.sin(f))),giro=(-1 if ed%2==0 else 1)*math.pi/2,t=t,mira=(0,-.2),brazos={-1:LADO(-1,1.0,.60,.25*math.sin(f)),1:LADO(1,.95,.62,-.05)},viejo=False);pasos(f,.5,'pa')
    Y=OB('pa');g=Y.rotation_euler[2];caja('lonch',(x+(.62*math.cos(g)),1.55+.62*math.sin(g)-.05,.72),(.20 if abs(math.sin(g))<.5 else .46,.30,.34),m.mat('lonchera','#c0392b',.3,metal=.4,coat=.5),bis=.05);m.luz('AREA',(3.2,-4.4,4.8),(0,.3,2),420,'#ffe0b4',2.2);m.luz('AREA',(-3.4,-4,3.4),(0,.3,2),130,'#cfe0ff',2.2)
    cam((lp(.9,.15,e),lp(-6.6,-5.6,e),lp(1.5,2.3,e)),(lp(-.15,-.2,e),.5,lp(1.55,2.15,e)),(-.2,.1,2.),3.,40,lp(-.02,.01,k));return .5,.15
def senda(t,hora,**q):return campo(hora,t,sol=(-14,-34,13) if hora!='oro' else (-14,-34,13),**q)
def e_corrias(t,d):   # antes: el papa adelante y el nene corriendo para alcanzarlo
    k=t/d;e=S(0,1,k);senda(t,'dia',fs=3.6,cs='#fff0d0');y=-1.3*t;f=t*6.4;papa('feliz',pos=(.55,y,.035*abs(math.sin(f))),giro=.05,t=t,mira=(-.5,0),brazos={-1:LADO(-1,1.0,.66,.3*math.sin(f)),1:LADO(1,1.0,.66,-.3*math.sin(f))});pasos(f,.45,'pa');r=lp(7.5,1.3,S(0,1,k));g=t*14
    nene('feliz',pos=(-.62,y+r,.13*abs(math.sin(g))),giro=.12,t=t,inclina=.12,mira=(.5,.3),brazos={-1:LADO(-1,1.75,.98,-.2+.3*math.sin(g)),1:LADO(1,1.75,.98,-.2-.3*math.sin(g))});pasos(g,.75,'ni');cam((lp(-1.7,-.5,e),lp(-6.8,-6.2,e)+y,lp(1.2,1.5,e)),(0,y+1,lp(1.8,1.8,e)),(0,y+.4,1.8),3.4,38,lp(-.02,.02,k));return .5,.1
def baston(P,ro=0):m.tubo('bas',[(P[0]-.10,P[1],P[2]+.10),(P[0]+.02,P[1],P[2]+.14),(P[0]+.06,P[1],P[2]),(P[0]+.05+ro,P[1]-.12,.02)],.035,m.mat('bastonm','#5a3420',.4,coat=.4))
def e_espera(t,d):   # ahora: tu adelante con el telefono; el, mas despacio, se va quedando
    k=t/d;e=S(0,1,k);senda(t,'gris',verde='#8a8a54',arb='#c9772f',fs=1.9,cs='#e8ecff',sem=3);y=-1.45*t;f=t*7.4;m.muchacho('serio',pos=(-.50,y,.035*abs(math.sin(f))),giro=.05,t=t,mira=(.3,-.8),inclina=.12,brazos={-1:LADO(-1,1.0,.66,.3*math.sin(f)),1:[(.44,0,1.58),(.78,-.30,1.40),(.36,-.62,1.78)]});pasos(f,.5,'m');movil(None,(-.50+.36,y-.68,1.98),(-.5,0,.1),.5);m.luz('AREA',(-.2,y-.9,2.05),(-.45,y,2.5),10,'#bfe0ff',.4)
    r=lp(2.2,6.0,k);g=t*4.2;papa('triste',True,pos=(.95,y+r,.02*abs(math.sin(g))),giro=.02,t=t,inclina=.16,mira=(-.5,.2),brazos={-1:LADO(-1,1.0,.64,.15*math.sin(g)),1:[(.44,0,1.58),(.72,-.18,1.25),(.66,-.42,1.02)]});pasos(g,.26,'pa');baston((.95+.66,y+r-.42,1.02),.03*math.sin(g));cam((lp(.9,.2,e),lp(-6.2,-6.0,e)+y,lp(1.4,1.8,e)),(.1,y+2,lp(1.9,1.85,e)),(-.2,y+.4+1.6*k,1.8),3.,38,lp(.02,-.02,k));return .45,.1
def e_comer(t,d):   # antes el te llamaba a comer
    k=t/d;e=S(0,1,k);campo('oro',t,sol=(-20,-14,8),fs=2.2,casas=False,n=18,camino=False);p.casa((.4,5.2,0),True,(0,0,0),1.75,False);caja('esq',(2.75,1.9,.10),(2.0,1.3,.20),m.mat('pie','#8a8494',.9),bis=.04);papa('feliz',pos=(2.55,1.85,.2),giro=-.35,t=t,mira=(-.5,-.2),brazos={-1:[(-.44,0,1.58),(-.80,-.2,1.95),(-.78,-.35,2.45+.14*math.sin(t*8))],1:[(.44,0,1.58),(.74,-.36,1.30),(.40,-.72,1.34)]})
    g=-.35;ox,oy=2.55+.40*math.cos(g)+.86*math.sin(g),1.85+.40*math.sin(g)-.86*math.cos(g);torno('plat',[(.001,.0),(.30,.0),(.46,.10),(.44,.12),(.28,.03),(.001,.03)],m.mat('loza','#f2eee8',.14,coat=.9),None,40).location=(ox,oy,1.58);m.bola('comi',(ox,oy,1.64),(.30,.30,.13),m.mat('guiso','#d8762c',.5,coat=.4),None,nu=24,nv=14)
    for i in range(3):a=(t*.6+i/3)%1;m.bola('vap',(ox+.10*math.sin(t*3+i*2),oy,1.8+.8*a),(.07+.05*a,)*3,m.mat('vapor%d'%round(6*(1-a)),'#ffffff',1,emi=.5*(1-a)),None,nu=12,nv=8)
    nene('feliz',pos=(-.95,-1.6,.10*abs(math.sin(t*7))),giro=math.pi-.85,t=t,brazos={-1:LADO(-1,1.9,.90),1:LADO(1,1.9,.90)});m.bola('pelota',(-1.75,-1.9,.24),.24,m.mat('pelo_t','#d3402f',.35,coat=.6));cam((lp(-2.4,-1.5,e),lp(-7.0,-6.0,e),lp(1.5,2.1,e)),(lp(.3,.9,e),1.2,lp(1.9,2.0,e)),(2.2,1.6,2.),4.,36,lp(.02,-.01,k));return .55,.15
def e_marco(t,d):   # ahora te llama: «despues te marco»
    k=t/d;e=S(0,1,k);T=d*.62;on=1-S(T,T+.15,t);cuarto(t);noche_fuera(t,False);quita('cama','almohada');caja('esc',(0,-.55,1.08),(4.6,1.6,.10),m.mat('maderac','#8a5236',.4,coat=.35,bump=(4,.35,'ruido')),bis=.03);v=.03*math.sin(t*70)*(on>.5)*(math.sin(t*5)>-.2)
    m.muchacho('serio',pos=(-.35,.55,-.30),giro=-.05,t=t,mira=(lp(.7,.1,S(T+.2,T+.5,t)),-.6),inclina=.08,cierra=max(0,1-abs(t-T-.25)/.12),brazos={-1:[(-.44,0,1.58),(-.85,-.45,1.60),(-.42,-.85,1.56)],1:[(.44,0,1.58),(.92,-.40,1.55),(lp(.70,1.02,S(T-.5,T-.05,t)*(1-S(T+.3,T+.7,t))),lp(-.85,-1.05,S(T-.5,T-.05,t)),lp(1.56,1.90,S(T-.5,T-.05,t)*(1-S(T+.3,T+.7,t))))]})
    movilote((1.02+v,-1.02,1.72),(-.22,0,-.18),.55,'Papá',on);caja('cuad',(-.55,-.92,1.16),(.9,.62,.05),m.mat('cuaderno','#f4ecdc',.8),bis=.01,rot=(0,0,.1));m.luz('AREA',(-2.6,-3.6,4.2),(0,0,2),170,'#ffc98a',2.);m.luz('AREA',(3.2,-3.,3.),(0,0,2),70,AZ,2.);colgante(300,mece=.02*math.sin(t*2))
    cam((lp(-.7,.55,e),lp(-5.9,-5.0,e),lp(2.7,2.45,e)),(.36,0,lp(2.15,2.05,e)),(.5,-.6,2.),2.8,37,lp(-.015,.01,k));return .55,.3
def e_ultllam(t,d):   # una ultima llamada, en un cuarto vacio
    k=t/d;e=S(0,1,k);T=d*.60;on=1-S(T,T+.5,t);cuarto(t);noche_fuera(t,False,x=10,z=44);quita('cama','almohada','foco');caja('esc',(0,-.2,1.08),(4.6,2.2,.10),m.mat('maderac','#8a5236',.4,coat=.35,bump=(4,.35,'ruido')),bis=.03);v=.018*math.sin(t*70)*(on>.5)*(math.sin(t*5)>-.2);movilote((v,-.45,1.80),(-.20,0,.12),.66,'Papá',max(on,.0));silla((-1.3,.9,0),2.6,1.25)
    m.luz('SUN',(4,9,7),(0,0,1.4),2.2,'#a8c0ff',ang=.03).visible_glossy=False;m.luz('AREA',(-2.8,-3.6,3.6),(0,0,1.6),26,AZ,2.2);cam((lp(1.5,.25,e),lp(-5.6,-3.6,e),lp(2.9,2.05,e)),(0,lp(.4,-.3,e),lp(2.0,1.86,e)),(0,-.5,1.8),2.6,40,lp(.03,-.01,k));return .65,.45
def e_ve(t,d):   # corre a buscarlo
    k=t/d;e=S(0,1,k);campo('oro',t,sol=(-16,-30,12),fs=3.0,casas=False);p.casa((.9,9.2,0),True,(0,0,0),1.75,False);y=-3.0+3.1*t;f=t*12;m.muchacho('feliz',pos=(-.30,y,.10*abs(math.sin(f))),giro=math.pi-.16,t=t,inclina=.10,brazos={-1:LADO(-1,1.5,.95,.45*math.sin(f)),1:LADO(1,1.5,.95,-.45*math.sin(f))});pasos(f,.85,'m')
    papa('susto' if t<d*.35 else 'feliz',True,pos=(1.45,5.4,0),giro=.12,t=t,mira=(-.3,0),brazos={-1:LADO(-1,lp(1.0,1.9,S(d*.4,d*.8,t)),lp(.64,1.05,S(d*.4,d*.8,t)),-.25),1:LADO(1,lp(1.0,1.9,S(d*.4,d*.8,t)),lp(.64,1.05,S(d*.4,d*.8,t)),-.25)});cam((lp(.9,1.3,e),lp(-8.0,-4.6,e)+.55*(y+3),lp(1.7,2.3,e)),(lp(.15,.38,e),4,lp(2.0,2.1,e)),(-.1,y+.4,2.),3.6,38,lp(-.03,.02,k));return .5,.1
def e_abraza(t,d):   # el abrazo: cabeza con cabeza, los dos hacia la camara
    k=t/d;e=S(0,1,k);campo('oro',t,sol=(12,-34,12),fs=3.0,casas=False);p.casa((-2.2,8.6,0),True,(0,0,0),1.75,False);b=S(0,.40,t);a=.76+.26*(1-b);r=.012*math.sin(t*2.2);m.muchacho('feliz',pos=(-a,-.10,0),giro=.36,t=t,cierra=S(.30,.55,t),ladea=(.09+r)*b,inclina=.05,brazos={-1:[(-.44,0,1.58),(-.42,-.56,1.50),(.42,-.98,1.52)],1:[(.44,0,1.58),(.95,.10,1.75),(1.45,.25,1.62)]})
    papa('feliz',True,pos=(a,.10,0),giro=-.36,t=t,cierra=S(.50,.75,t),ladea=-(.09+r)*b,inclina=.05,brazos={1:[(.44,0,1.58),(.44,-.58,1.36),(-.40,-.98,1.32)],-1:[(-.44,0,1.58),(-.95,.12,1.80),(-1.40,.20,1.72)]});cam((lp(-1.1,.7,e),lp(-6.3,-5.0,e),lp(1.8,2.2,e)),(0,0,lp(2.1,2.25,e)),(0,-.3,2.2),2.8,40,lp(.02,-.02,k));return .55,.1
def hombros(t,gi=0.,pos=(0,0,0),ci=0.,ab=0.):   # el nene sentado en los hombros del papa
    papa('feliz',pos=pos,giro=gi,t=t,mira=(0,.5),brazos={-1:[(-.44,0,1.58),(-.92,-.05,1.85),(-.56,-.22,2.05)],1:[(.44,0,1.58),(.92,-.05,1.85),(.56,-.22,2.05)]});c,s=math.cos(gi),math.sin(gi);o=(.0,.34);nene('feliz',k=.60,pos=(pos[0]+o[0]*c-o[1]*s,pos[1]+o[0]*s+o[1]*c,pos[2]+2.28),giro=gi,t=t,mira=(0,.4),cierra=ci,brazos={-1:LADO(-1,lp(1.1,2.1+.1*math.sin(t*3),ab),lp(.6,1.15,ab)),1:LADO(1,lp(1.1,2.1-.1*math.sin(t*3),ab),lp(.6,1.15,ab))})
    for sg in(-1,1):
        x,y=sg*.34,-.30;m.tubo('piern',[(pos[0]+sg*.20*c-o[1]*s*.6,pos[1]+sg*.20*s+o[1]*c*.6,pos[2]+2.72),(pos[0]+sg*.66*c,pos[1]+sg*.66*s,pos[2]+2.45),(pos[0]+sg*.60*c+.25*s,pos[1]+sg*.60*s-.25*c,pos[2]+2.12)],.105,m.mat('pantn','#22304e',.8),None);m.bola('zapn',(pos[0]+sg*.60*c+.33*s,pos[1]+sg*.60*s-.33*c,pos[2]+2.05),(.12,.17,.10),m.mat('zap_n','#f4f1ec',.5),None,nu=20,nv=12).rotation_euler=(0,0,gi)
    for o_ in list(bpy.data.objects):
        if o_.name.split('.')[0] in('ni_pierna','ni_zap'):bpy.data.objects.remove(o_)
def e_cierra(t,d):   # cierra los ojos
    k=t/d;e=S(0,1,k);c,f=CIELOS['oro'];campo('oro',t,sol=(-12,-34,11),fs=3.0,casas=False);m.muchacho('triste' if t<d*.45 else 'feliz',pos=(0,0,0),giro=.05,t=t,cierra=S(.5,.95,t),inclina=-.05*S(.9,1.6,t),brazos=BR());cam((lp(1.1,.1,e),lp(-5.0,-3.3,e),lp(2.3,2.6,e)),(0,0,lp(2.45,2.58,e)),(0,-.5,2.5),2.2,44,lp(.02,-.01,k));return .6,.1
def e_alto(t,d):   # lo alto que se veia todo
    k=t/d;e=S(0,1,k);campo('oro',t,sol=(4,60,10),fs=3.4,n=34);hombros(t,math.pi,(0,0,0),0,S(.2,1.1,t));cam((lp(.95,.35,e),lp(-5.0,-7.0,e),lp(1.5,4.6,e)),(lp(-.25,0,e),8,lp(3.3,3.4,e)),(0,0,3),3.6,38,lp(.03,-.02,k));return .65,.1
def e_envia(t,d):   # de frente, los dos felices
    k=t/d;e=S(0,1,k);campo('oro',t,sol=(-14,-34,12),fs=3.1);f=t*4.6;y=-.5*t;hombros(t,0.,(0,y,.03*abs(math.sin(f))),max(0,1-abs(t-1.1)/.11),1.);pasos(f,.34,'pa');cam((lp(-1.0,.5,e),lp(-7.2,-6.4,e)+y,lp(1.9,2.6,e)),(0,y,lp(2.45,2.55,e)),(0,y-.3,2.8),3.,38,lp(-.02,.01,k));return .55,.1
FPS=24;J={}
ESC=[(e_baja,0),(e_nunca,2.9),(e_cuenta,4.7),(e_foto,6.8),(e_carro,9.3),(e_cama,10.9),(e_ultima,12.7),(e_crece,15.2),(e_corrias,18.6),(e_espera,22.4),(e_comer,26.6),(e_marco,28.6),(e_ultllam,32.2),(e_ve,36.6),(e_abraza,39.),(e_cierra,42.5),(e_alto,44.2),(e_envia,48.)];FINV=51.
if os.path.exists(os.path.join(AQ,'cargo_tiempos.json')):J=json.load(open(os.path.join(AQ,'cargo_tiempos.json')));ESC=[(f,a) for (f,_),a in zip(ESC,J['esc'])];FINV=J['fin']
exec(FILMA)
