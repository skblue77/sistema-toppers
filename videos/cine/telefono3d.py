"""«El telefono que no deja de buscar» (short de 50 s, 3D). Carguito es un personaje nuestro: un telefono con cara.
blender -b --python telefono3d.py -- salida ancho muestras [gpu] segundos|a-b"""
import sys,os,time,math,random;AQ=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,AQ)
_q=open(os.path.join(AQ,'pueblo3d.py'),encoding='utf-8').read();exec(_q[_q.index('import sys,os'):_q.index('# ---------- el pueblo')]);exec(_q[_q.index('def noche2'):_q.index('# ---------- escenas')])
VE,AM,RO='#3dff9a','#ffc23a','#ff4438'
def tono(b):return VE if b>50 else AM if b>21 else RO
def placa(n,w,h,d,r,ma,padre=None,p_=(0,0,0),rot=None,bis=.02,q=8):   # losa de esquinas redondas, de pie mirando a -y
    P=[]
    for cx,cz,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(q+1):a=math.radians(a0+90*i/q);P.append((cx+r*math.cos(a),cz+r*math.sin(a)))
    k=len(P);V=[(x,-d/2,z) for x,z in P]+[(x,d/2,z) for x,z in P];F=[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(i,k+i,k+(i+1)%k,(i+1)%k) for i in range(k)]
    o=m.malla(n,V,F,ma,padre,suave=False,bis=bis);o.location=p_
    if rot:o.rotation_euler=rot
    return o
def pila(padre,p_,b,k=1.,emi=6.,num=False):   # bateria: marco blanco y relleno
    V=vacio('pila',padre,p_);V.scale=(k,)*3;bl=m.mat('pmar','#eef3ff',.4,emi=.7);c=tono(b)
    for q,dd in(((0,0,.24),(1.0,.05,.045)),((0,0,-.24),(1.0,.05,.045)),((-.5,0,0),(.045,.05,.52)),((.5,0,0),(.045,.05,.52)),((.565,0,0),(.07,.05,.20))):caja('pm',q,dd,bl,V,bis=.012)
    w=max(.02,.90*b/100);caja('pr',(-.45+w/2,0,0),(w,.045,.39),m.mat('pr'+c+str(emi),c,.4,emi=emi),V,bis=.008)
    if num:p.texto('%d%%'%round(b),(0,-.02,-.62),.42,c,emi=3,padre=V)
    return V
def fono(pos=(0,0,0),rot=(0,0,0),k=1.,b=100,gesto='feliz',mira=(0,0),t=0,brazos=None,cierra=0,luz=1.,piernas=True,apagado=False,avion=False,ce=0.,hunde=0.):
    """Carguito: mide 2.3 de alto con sus piernitas; b = bateria"""
    R=vacio('fono',None,pos,rot);R.scale=(k,)*3;V=vacio('fcu',R,(0,0,1.42-hunde));cu=m.mat('fcuerpo','#e8622c',.28,coat=.7);ng=m.mat('fnegro','#0a0d18',.12,coat=.9);placa('fc',1.16,2.06,.22,.22,cu,V,bis=.05)
    placa('fp',1.04,1.92,.03,.17,ng,V,(0,-.115,0),bis=.008);m.bola('flente',(0,-.135,.86),.022,m.mat('flen','#24304a',.1,coat=1),V,nu=14,nv=10)
    caja('fbot',(.60,0,.35),(.05,.09,.34),cu,V,bis=.015);co='#8df0ff' if not avion else '#c9b8ff';E=m.mat('fojo%d'%round(luz*20),co,.3,emi=2.6*luz);y=-.14
    guante=m.mat('fguante','#fff6ea',.55,coat=.2);br=m.mat('fbrazo','#2a2233',.5)
    if not apagado:
        ab=(1-cierra)*(.62 if gesto=='cansado' else 1.);ex,ez=mira[0]*.13,mira[1]*.12
        for e in(-1,1):
            x=e*.25+ex;z=.22+ez
            if ab<.18 or gesto=='duerme':m.tubo('foj',[(x-.11,y,z+.01),(x,y-.004,z-.055),(x+.11,y,z+.01)],.022,E,V)
            else:placa('foj',.19,.34*ab,.03,min(.09,.16*ab),E,V,(x,y,z-.10*(1-ab)),bis=.006)
            an={'triste':.38,'cansado':.25,'preocupa':.46,'enojo':-.42,'decide':-.25}.get(gesto)
            if an is not None:dx=.11;m.tubo('fce',[(x-dx,y,z+.27-e*an*dx*-1),(x+dx,y,z+.27-e*an*dx)],.021,E,V)
        bz=-.20+ez*.8;s={'feliz':.11,'serio':0.,'triste':-.08,'cansado':-.035,'preocupa':-.05,'decide':.03,'duerme':.05,'enojo':-.06}.get(gesto,.0)
        if gesto=='susto':
            m.tubo('fbo',[(ex+.075*math.cos(a*math.pi/4),y,bz+.095*math.sin(a*math.pi/4)) for a in range(9)],.022,E,V)
        else:m.tubo('fbo',[(ex-.16,y,bz+s*.5),(ex-.08,y,bz-s*.35),(ex,y,bz-s*.7),(ex+.08,y,bz-s*.35),(ex+.16,y,bz+s*.5)],.024,E,V)
        pila(V,(0,-.13,-.60),b,.44,1.9*luz)
        if avion:avioncito(V,(0,-.14,.62),.30,co,(math.pi/2,0,0))
        elif ce>0:   # las rayitas de señal, buscando
            for i in range(4):on=(t*2.6)%4>i;caja('fse',(-.13+.085*i,-.135,.60+.03*i),(.055,.02,.08+.06*i),m.mat('fse%d'%on,co if on else '#26314a',.4,emi=3.2 if on else .2),V,bis=.005)
        q=m.luz('AREA',(0,-.30,.1),(0,-3,-.1),22*luz*k*k,tono(b) if b<22 else co,.8*k);q.parent=V;q.location=(0,-.25,.1);q.rotation_euler=(math.pi/2,0,0);q.visible_camera=False;q.visible_glossy=False
    for e in(-1,1):
        P=(brazos or {}).get(e) or [(e*.57,0,-.15),(e*.86,-.06,-.42),(e*.80,-.16,-.72)];m.tubo('fbr',P,.052,br,V);m.bola('fgu',P[-1],(.125,.11,.135),guante,V,nu=24,nv=16)
        if piernas:m.tubo('fpi',[(e*.26,0,.42-hunde),(e*.27,-.02,.24),(e*.28,0,.10)],.058,br,R);m.bola('fza',(e*.29,-.07,.085),(.15,.23,.09),guante,R,nu=24,nv=16)
    return R
def avioncito(padre,p_,k,c,rot=(0,0,0),ma=None):   # avioncito de papel (nariz hacia +y)
    o=m.malla('avp',[(0,1,0),(-.72,-.8,.16),(-.14,-.66,.05),(0,-.72,-.30),(.14,-.66,.05),(.72,-.8,.16)],[(0,1,2),(0,2,3),(0,3,4),(0,4,5)],ma or m.mat('papel'+c,c,.5,emi=3.),padre,suave=False,sol=.025);o.location=p_;o.rotation_euler=rot;o.scale=(k,)*3;return o
def onda(c,r,a,co='#8df0ff',gr=.022,rot=(0,0,0),n=72):   # anillo de señal
    if a<.03:return
    m.tubo('onda',[(r*math.cos(i*math.tau/n),r*math.sin(i*math.tau/n),0) for i in range(n+1)],gr,m.mat('on%d%s'%(round(a*16),co),co,.5,emi=5*a**1.5),None,res=3);o=bpy.context.scene.objects[-1];o.location=c;o.rotation_euler=rot;o.visible_shadow=False
def cabana(t,calor=1.,nieve_=True):   # por dentro, a la altura de la mesa: todo es enorme para el
    ma=m.mat('mesa_','#8a5636',.38,coat=.45,bump=(1.6,.5,'tejido'));tr=m.mat('tronco','#6b4228',.7,bump=(2.2,.9,'ruido'));o=m.mat('junta','#2c1c14',.9)
    for i in range(-5,6):caja('tabla',(i*1.5,1.5,-.15),(1.47,9,.30),ma,bis=.03)
    for i in range(13):
        z=-2.2+i*1.02
        for x0,x1 in(((-14,-5.1),(-.9,14)) if 1.6<z<6.6 else ((-14,14),)):m.tubo('tro',[(x0,7.4+.05*math.sin(i*3),z),(x1,7.4,z)],.54,tr,res=5)
    caja('fo',(0,8.0,3),(28,.2,14),o) if not nieve_ else None
    for x in(-5.05,-3.0,-.95):caja('mve',(x,7.0,4.1),(.20,.3,5.0),m.mat('marcob','#a8764c',.5,coat=.2))
    for z in(1.65,4.1,6.55):caja('mho',(-3.0,7.0,z),(4.3,.3,.20),m.mat('marcob','#a8764c'))
    caja('alf',(-3.0,6.75,1.50),(4.8,.9,.16),m.mat('marcob','#a8764c'));caja('nal',(-3.0,6.75,1.66),(4.3,.7,.22),m.mat('nieveb','#e8f0ff',.9),bis=.10)
    noche(.7);luna((-26,120,54),7);estrellas(200,8);nevar(t,((-7,2),(9,16),(0,9)),110,.045)
    V=vacio('taza',None,(2.35,1.1,0),(0,0,-.5));es=m.mat('esmalte','#c23a34',.22,coat=.8);torno('tz',[(.02,.02),(.62,.02),(.70,.10),(.70,1.32),(.66,1.36),(.62,1.30),(.61,.16),(.02,.12)],es,V,64);m.tubo('asa',[(.68,0,1.10),(1.10,0,1.05),(1.12,0,.50),(.68,0,.34)],.075,es,V);m.bola('cho',(0,0,1.12),(.60,.60,.03),m.mat('choco','#3a1c12',.25,coat=.5),V)
    V=vacio('quinque',None,(-2.3,1.5,0));br=m.mat('bronce','#a8702c',.3,metal=1);torno('q1',[(.02,0),(.55,0),(.58,.12),(.40,.40),(.22,.52),(.20,.62),(.02,.62)],br,V,48);torno('q2',[(.20,.62),(.36,.95),(.30,1.35),(.17,1.75),(.15,1.75),(.28,1.35),(.34,.95),(.18,.64)],m.mat('vidrio','#fff2dc',.05,coat=1),V,48).visible_shadow=False
    f=1+.06*math.sin(t*11)+.04*math.sin(t*17);m.bola('llama',(0,0,1.0),(.085,.085,.24*f),m.mat('llama_','#ffb648',emi=16*calor+.02),V)
    if calor>.03:m.luz('POINT',(-2.3,1.1,1.1),(0,0,0),170*calor*f,'#ffae5a',.25).visible_glossy=False
def nevar(t,cj,n,r,vel=1.1,sem=4):
    ra=random.Random(sem);V=[];F=[];H=cj[2][1]-cj[2][0]
    for i in range(n):
        x,y,z=[ra.uniform(*q) for q in cj];v=vel*(.6+.8*ra.random());x+=.5*math.sin(t*.9+i);z=cj[2][0]+(z-cj[2][0]-t*v)%H;h=r*ra.uniform(.5,1.4);q=len(V);V+=[(x+h,y,z),(x-h,y,z),(x,y+h,z),(x,y-h,z),(x,y,z+h),(x,y,z-h)];F+=[(q+a,q+b,q+c) for a,b,c in((0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5))]
    return m.malla('nieve',V,F,m.mat('copo','#eef4ff',.8,emi=.9))
def sierra(n,y,al,c,sem,an=90,nx=46,base=-3.):   # una fila de montañas nevadas
    ra=random.Random(sem);H=[0]*(nx+1);P=[(ra.randrange(nx),ra.uniform(.55,1),ra.uniform(3.5,7)) for _ in range(9)];V=[];F=[]
    for i in range(nx+1):H[i]=max(h*max(0,1-abs(i-q)/w) for q,h,w in P)*al+ra.uniform(0,.05)*al
    for j,(dy,f) in enumerate(((-9,0),(-5,.34),(-2,.72),(0,1),(4,.3))):
        for i in range(nx+1):x=-an/2+an*i/nx;V.append((x+ra.uniform(-.5,.5),y+dy+ra.uniform(-.8,.8)*(f<1),base+(H[i]+2.)*f*(1+ra.uniform(-.12,.12)*(f<1))))
    for j in range(4):
        for i in range(nx):a=j*(nx+1)+i;F.append((a,a+1,a+nx+2,a+nx+1))
    o=m.malla(n,V,F,m.mat(n+'_r',c,.95),suave=False);o.data.materials.append(m.mat('cumbre','#dfe8fb',.85))
    for q in o.data.polygons:q.material_index=1 if q.center.z>base+al*.50+1 else 0
    return o
def fuera(t,luz_=1.,torre=True,pulso=None):   # la cabaña en la nieve, entre montañas
    noche(.9);luna((-34,150,58),8);estrellas(420,8);ni=m.mat('nieve_','#d5e0f8',.85,bump=(1.2,.6,'ruido'));V=[];F=[];n=44
    for j in range(n+1):
        for i in range(n+1):x=-44+2*i;y=-24+2.1*j;V.append((x,y,.9*math.sin(x*.19+1)*math.cos(y*.15)+.06*max(0,y-6)+1.3*math.exp(-((x+4)/5)**2-((y-2)/5)**2)-.9))
    for j in range(n):
        for i in range(n):a=j*(n+1)+i;F.append((a,a+1,a+n+2,a+n+1))
    m.malla('suelo',V,F,ni);sierra('s1',44,12,'#3c4a78',3,110);sierra('s2',66,20,'#33406e',7,150);ra=random.Random(6);pi=m.mat('pino','#173634',.9,bump=(4,1,'ruido'));nv=m.mat('nieveb','#e8f0ff',.9)
    for i in range(30):
        x,y=ra.uniform(-22,22),ra.uniform(4,32);h=ra.uniform(2.6,4.6)
        if abs(x+4)<4.2 and y<9:continue
        z=.9*math.sin(x*.19+1)*math.cos(y*.15)+.06*max(0,y-6)-1.0
        for q in range(3):r=h*(.30-.07*q);b=z+h*(.16+.24*q);torno('pin',[(r,b),(r*.45,b+h*.22),(.01,b+h*.40)],pi,None,10).location=(x,y,0);torno('pinn',[(r*.52,b+h*.205),(.01,b+h*.43)],nv,None,10).location=(x,y,0)
    C=vacio('cab_',None,(-4,2,.35),(0,0,.28));tr=m.mat('tronco','#6b4228',.7,bump=(3,.9,'ruido'))
    for i in range(7):
        z=.2+i*.36
        m.tubo('ct',[(-2.1,-1.6,z),(2.1,-1.6,z)],.2,tr,C,res=3);m.tubo('ct',[(-2.1,1.6,z),(2.1,1.6,z)],.2,tr,C,res=3);m.tubo('ct',[(-1.9,-1.8,z+.1),(-1.9,1.8,z+.1)],.2,tr,C,res=3);m.tubo('ct',[(1.9,-1.8,z+.1),(1.9,1.8,z+.1)],.2,tr,C,res=3)
    m.malla('tej',[(-2.6,-2.1,2.45),(2.6,-2.1,2.45),(2.6,0,4.15),(-2.6,0,4.15),(-2.6,2.1,2.45),(2.6,2.1,2.45)],[(0,1,2,3),(3,2,5,4)],nv,C,suave=False,sol=.24);m.malla('fron',[(-1.95,-1.7,2.5),(-1.95,1.7,2.5),(-1.95,0,4.1),(1.95,-1.7,2.5),(1.95,1.7,2.5),(1.95,0,4.1)],[(0,1,2),(3,4,5)],tr,C,suave=False)
    vl=m.mat('vlz%d'%round(luz_*20),'#ffb45a',.3,emi=7*luz_+.02);caja('cv',(.75,-1.82,1.45),(1.0,.08,.95),vl,C);caja('cvm',(.75,-1.87,1.45),(.07,.08,1.),tr,C);caja('cvm',(.75,-1.87,1.45),(1.05,.08,.07),tr,C);caja('cp',(-.75,-1.84,1.05),(.9,.1,1.9),m.mat('puertac','#8c2f3c',.6),C);caja('chim',(1.2,.6,4.1),(.6,.6,1.5),m.mat('ladr','#7a4a44',.9),C)
    if luz_>.03:m.luz('AREA',(-3.0,-.1,2.0),(-2.2,-7,-.5),240*luz_,CAL,1.2).visible_glossy=False
    if torre:
        x,y,z=17,58,13.5;ro=m.mat('fierro','#9aa4c4',.5,metal=.6)
        for s in(-1,1):m.tubo('to',[(x+s*1.5,y,z-6),(x,y,z+8)],.16,ro,res=3)
        for i in range(6):w=1.5*(1-i/6.6);a=z-6+i*2.2;m.tubo('to',[(x-w,y,a),(x+w*.84,y,a+2.1)],.10,ro,res=3);m.tubo('to',[(x+w,y,a),(x-w*.84,y,a+2.1)],.10,ro,res=3)
        u=.25+.75*max(0,math.sin(t*3.2))**2;m.bola('tl',(x,y,z+8.4),.45,m.mat('tl%d'%round(u*10),RO,emi=14*u),None,nu=16,nv=12)
    nevar(t,((-16,16),(-12,20),(-1,13)),330,.05,1.3)
# ---------- escenas
def e_cien(t,d):   # lleno, feliz, en una mesa de madera
    k=t/d;e=S(0,1,k);cabana(t);sa=abs(math.sin(t*5.2))*.10*(1-S(1.6,2.2,t));al=.15+.1*math.sin(t*6)
    fono((0,-.3,sa),(0,.05*math.sin(t*5.2),.12),1.,100,'feliz',(0,.15),t,{-1:[(-.57,0,-.05),(-.95,-.1,.15),(-.92,-.2,.62+al)],1:[(.57,0,-.05),(.95,-.1,.15),(.92,-.2,.62-al)]},cierra=max(0,1-abs(t-1.9)/.1));pila(None,(0,-.3,3.05+.05*math.sin(t*3)),100,.95,2.4)
    m.luz('AREA',(3.2,-4.,4.4),(0,0,1.4),620,'#ffd2a0',2.2);m.luz('AREA',(-3.6,-3,3.4),(0,0,1.4),160,AZ,2.)
    cam((lp(1.9,-.5,e),lp(-8.0,-6.3,e),lp(2.9,2.0,e)),(0,0,lp(1.9,1.85,e)),(0,-.4,1.6),2.6,40,lp(.03,-.01,k));return .6,.3
def e_morir(t,d):   # se baja la luz; se asusta
    k=t/d;e=S(0,1,k);o=1-.75*S(.35,1.1,t);cabana(t,calor=o);b=100-3*S(.9,1.8,t);fono((0,-.3,0),(0,0,.05),1.,b,'susto' if t>.8 else 'serio',(.5*math.sin(t*3)*(t>1),.25),t,AB_(.30,.62) if t>.9 else None,luz=1.)
    m.luz('AREA',(3.2,-4.,4.4),(0,0,1.4),480*o+40,'#ffd2a0',2.2);m.luz('AREA',(-3.6,-3,3.4),(0,0,1.4),240,AZ,2.)
    cam((lp(-.9,.15,e),lp(-5.6,-3.9,e),lp(1.5,1.75,e)),(0,0,lp(1.65,1.62,e)),(0,-.4,1.6),2.,42,lp(-.03,.02,k));return .6,.35
AB_=lambda z,x=.62,y=-.34:{-1:[(-.57,0,-.10),(-.92,-.14,.05),(-x,y,z)],1:[(.57,0,-.10),(.92,-.14,.05),(x,y,z)]}
def e_cabana(t,d):   # afuera: una cabaña perdida entre montañas
    k=t/d;e=S(0,1,k);fuera(t);m.luz('SUN',(-30,-20,50),(0,0,0),1.9,'#a9c0ff',ang=.03);V=vacio('sen',None,(-3.4,.2,7.2+.1*math.sin(t*2)));V.scale=(1.25*S(.5,.8,t)+.001,)*3
    for i in range(4):caja('bar',(-.75+.5*i,0,-.5+.18*i),(.34,.16,.36+.36*i),m.mat('barra','#7f8db4',.5,emi=.35),V,bis=.05)
    q=S(.9,1.15,t)
    if q>.02:m.tubo('tacha',[(-1.15,-.2,.95),(-1.15+2.3*q,-.2,.95-1.75*q)],.10,m.mat('tachar',RO,emi=6),V)
    cam((lp(5.5,-.5,e),lp(-21,-15.5,e),lp(7.0,4.0,e)),(lp(-2.0,-3.0,e),4,lp(4.6,4.0,e)),(-4,0,2),8,lp(34,38,e),lp(.02,-.01,k));return .7,.6
def e_cierra(t,d):   # ni juegos ni videos: las dos cosas se apagan
    k=t/d;e=S(0,1,k);cabana(t,.55);a=d*.46;fono((0,-.3,0),(0,0,.0),1.,92,'serio',(lp(-.9,.9,S(a-.15,a+.15,t)),.35),t,None,cierra=max(0,1-abs(t-a)/.1));m.luz('AREA',(3.2,-4.,4.4),(0,0,1.4),400,'#ffd2a0',2.2);m.luz('AREA',(-3.6,-3,3.4),(0,0,1.4),210,AZ,2.)
    for i,(x,c,t0) in enumerate(((-1.30,'#8a5cff',.45),(1.30,'#ff4f6a',a+.45))):
        on=1-S(t0,t0+.15,t);V=vacio('app',None,(x,-.35,2.75+.07*math.sin(t*2.6+i)),(0,0,-.16*(1 if x>0 else -1)));placa('ap',.86,.86,.20,.22,m.mat('ap%d%d'%(i,round(on*8)),c if on>.5 else '#3a3f54',.35,coat=.6,emi=.9*on),V,bis=.04);w=m.mat('apb%d'%round(on*8),'#ffffff' if on>.5 else '#7a8098',.4,emi=2.2*on+.05)
        if i:m.malla('pl',[(-.13,-.14,-.19),(-.13,-.14,.19),(.20,-.14,0)],[(0,2,1)],w,V,suave=False,sol=.05)
        else:
            placa('ct',.52,.28,.07,.13,w,V,(0,-.13,0));n_=m.mat('apn','#2a2048',.5);caja('c1',(-.13,-.18,0),(.14,.03,.045),n_,V,bis=0);caja('c2',(-.13,-.18,0),(.045,.03,.14),n_,V,bis=0);m.bola('c3',(.11,-.18,.03),.028,n_,V,nu=12,nv=8);m.bola('c4',(.17,-.18,-.03),.028,n_,V,nu=12,nv=8)
    cam((lp(-1.0,1.0,e),lp(-7.6,-6.6,e),lp(2.2,2.5,e)),(0,0,lp(2.0,2.1,e)),(0,-.4,1.8),2.8,40,lp(.02,-.02,k));return .6,.35
def e_busca(t,d):   # solo busca: ondas de señal alrededor
    k=t/d;e=S(0,1,k);cabana(t,.5);fono((0,-.3,0),(0,0,.35*math.sin(t*2.2)),1.,86,'preocupa',(.9*math.sin(t*2.2),.3),t,{-1:None,1:[(.57,0,-.05),(.98,-.1,.25),(.72,-.25,.86)]},ce=1)
    for i in range(3):q=((t*.75+i/3)%1);onda((0,-.3,1.7+q*1.3),.9+2.6*q,(1-q)*S(0,.3,t),rot=(.18,0,0))
    m.luz('AREA',(3.2,-4.,4.4),(0,0,1.4),330,'#ffd2a0',2.2);m.luz('AREA',(-3.6,-3,3.4),(0,0,1.4),240,AZ,2.);cam((lp(1.6,-1.2,e),lp(-7.4,-5.8,e),lp(3.7,2.6,e)),(0,0,lp(1.9,2.0,e)),(0,-.4,1.8),2.8,40,lp(-.03,.015,k));return .6,.35
def e_antena(t,d):   # la señal sale de la cabaña y no llega a la torre
    k=t/d;e=S(0,1,k);fuera(t,.9);m.luz('SUN',(-30,-20,50),(0,0,0),1.7,'#a9c0ff',ang=.03)
    for i in range(4):q=((t*.36+i/4)%1);onda((-4,2,4.6+q*6),2.0+15*q,(1-q)**1.3,gr=.05+.03*q,rot=(-.42,.30,0))
    cam((lp(-7.5,2.5,e),lp(-13.5,-16,e),lp(4.6,7.6,e)),(lp(-3.0,5.0,e),lp(10,40,e),lp(4.6,11.5,e)),(-4,2,3),9,lp(36,32,e),lp(-.02,.01,k));return .75,.6
def e_baja(t,d):   # ochenta, cincuenta, veinte
    k=t/d;e=S(0,1,k);T=J.get('baja') or [.1,d*.36,d*.68];b=100-20*S(T[0]-.05,T[0]+.3,t)-30*S(T[1]-.05,T[1]+.3,t)-30*S(T[2]-.05,T[2]+.3,t);f=(100-b)/80;cabana(t,.5-.3*f);fono((0,-.3,0),(.0,.10*f*math.sin(t*1.5),.10),1.,b,'preocupa' if b>55 else 'cansado',(.3*math.sin(t*1.3),-.1-.5*f),t,None,ce=1,luz=1-.35*f,hunde=.10*f)
    V=pila(None,(0,-.1,3.55),b,1.75,2.6);c=tono(b);p.texto('%d'%round(b),(0,-.1,4.42),.82,'#ffffff',emi=2.2);m.luz('AREA',(0,-1.2,3.9),(0,-.4,1.2),90,c,1.6).visible_glossy=False
    m.luz('AREA',(3.2,-4.,4.4),(0,0,1.4),260,'#ffd2a0',2.2);m.luz('AREA',(-3.6,-3,3.4),(0,0,1.4),210,AZ,2.);cam((lp(-1.6,1.1,e),lp(-8.2,-7.0,e),lp(2.0,2.6,e)),(0,0,lp(2.35,2.45,e)),(0,-.4,2.),3.,40,lp(-.02,.02,k));return .65,.35
def e_solo(t,d):   # sentado en la mesa oscura: nadie lo usa
    k=t/d;e=S(0,1,k);cabana(t,.12);fono((0,-.2,-.38),(-.10,0,.28),1.,11,'triste',(-.2,-.6),t,{-1:[(-.57,0,-.25),(-.80,-.35,-.50),(-.52,-.62,-.62)],1:[(.57,0,-.25),(.80,-.35,-.50),(.52,-.62,-.62)]},piernas=False,luz=.55,cierra=S(1.6,1.75,t)*(1-S(1.9,2.05,t)))
    gu=m.mat('fguante','#fff6ea',.55);br=m.mat('fbrazo','#2a2233',.5)
    for s in(-1,1):m.tubo('pie',[(s*.26,-.3,.12),(s*.34,-.80,.16),(s*.36,-1.15,.10)],.058,br);m.bola('zap',(s*.37,-1.28,.14),(.13,.10,.20),gu,nu=24,nv=16)
    m.luz('AREA',(-4.2,4.5,5.6),(0,-.4,.8),260,AZ,1.6);m.luz('AREA',(2.6,-4.,3.4),(0,0,1.),110,AZ,2.2);cam((lp(1.2,2.5,e),lp(-5.2,-8.4,e),lp(1.5,3.9,e)),(0,lp(0,1.2,e),lp(1.25,1.7,e)),(0,-.4,1.),2.8,40,lp(.01,-.01,k));return .7,.45
def e_avion(t,d):   # modo avion: por fin descansa
    k=t/d;e=S(0,1,k);T=J.get('avion',d*.62);q=S(T-.1,T+.25,t);cabana(t,.12+.6*q);fono((0,-.3,0),(0,.04*math.sin(t*2)*q,.05),1.,11,'duerme' if q>.9 else ('preocupa' if t<d*.3 else 'serio'),(.35*math.sin(t*1.8)*(1-q),.2*(1-q)),t,{-1:None,1:[(.57,0,-.05),(.92,-.15,.20),(lp(.90,.34,S(T-.5,T-.05,t)*(1-S(T+.3,T+.7,t))),-.36,lp(.0,.55,S(T-.5,T-.05,t)*(1-S(T+.3,T+.7,t))))]},luz=.7,avion=q>.5,ce=1-q)
    if q>.3:
        a=(t-T)*2.3-1.0;r=1.45;avioncito(None,(r*math.cos(a),-.3+1.2*math.sin(a),2.1+.55*(t-T)),.42,'#ffffff',(.25,-.5,a),m.mat('papelb','#f4f7ff',.6,emi=.35))
    m.luz('AREA',(3.2,-4.,4.4),(0,0,1.4),170+330*q,'#ffd2a0',2.2);m.luz('AREA',(-3.6,-3,3.4),(0,0,1.4),240,AZ,2.);cam((lp(1.1,-.7,e),lp(-6.6,-5.6,e),lp(1.7,2.3,e)),(0,0,lp(1.65,1.95,e)),(0,-.4,1.6),2.6,40,lp(.02,-.015,k));return .65,.35
def e_manana(t,d):   # amaneces al cien
    k=t/d;e=S(0,1,k);cuarto(t);caja('pared_',(0,2.6,7.4),(14,.2,2.6),bpy.data.materials['pared']);m.cielo([(-1,'#ffb27a'),(0,'#ffc98f'),(.10,'#ffe0b0'),(.35,'#8fc4ee'),(1,'#4a8fd0')],1.1)
    for o in list(bpy.data.objects):
        if o.name.split('.')[0] in('foco',):bpy.data.objects.remove(o)
    u=S(.1,.6,t);m.muchacho('feliz',pos=(0,.5,0),giro=.05,mira=(.1,.3),t=t,cierra=1-S(.15,.35,t),inclina=-.05*u,brazos={-1:[(-.44,0,1.58),(-.95,-.1,lp(1.5,2.1,u)),(-.98,-.1,lp(1.2,2.85+.05*math.sin(t*4),u))],1:[(.44,0,1.58),(.95,-.1,lp(1.5,2.1,u)),(.98,-.1,lp(1.2,2.85-.05*math.sin(t*4),u))]});pila(None,(0,.3,4.25+.05*math.sin(t*3)),100,1.15,2.6)
    m.luz('AREA',(.4,4.2,4.6),(0,-1.5,1.4),900,'#ffcf96',2.6);m.luz('AREA',(-2.4,-4.2,3.6),(0,0,2),220,'#ffdcb0',2.4);cam((lp(-1.0,.6,e),lp(-7.6,-6.5,e),lp(2.0,2.6,e)),(0,.4,lp(2.55,2.7,e)),(0,.3,2.4),3.,40,lp(-.02,.01,k));return .55,.15
def e_tarde(t,d):   # a media tarde ya no puede; el telefono en la mano
    k=t/d;e=S(0,1,k);cuarto(t);caja('pared_',(0,2.6,7.4),(14,.2,2.6),bpy.data.materials['pared']);m.cielo([(-1,'#6a3a5a'),(0,'#e0764a'),(.12,'#f2a060'),(.4,'#6a5a98'),(1,'#2c3468')],.9);b=lp(20,6,S(0,d,t));g=S(.3,1.,t)
    for o in list(bpy.data.objects):
        if o.name.split('.')[0] in('cama','almohada'):bpy.data.objects.remove(o)
    caja('esc',(0,-.55,1.08),(3.6,1.5,.10),m.mat('madera','#7a4634',.4,coat=.35,bump=(4,.35,'ruido')),bis=.03);m.muchacho('triste',pos=(0,.45,-.32),inclina=.10+.10*g,ladea=.10*g,mira=(.25,-.8),t=t,cierra=.35+.15*math.sin(t*1.2)+max(0,.5-abs(t-d*.55)/.12),brazos={-1:[(-.44,0,1.58),(-.85,-.45,1.62),(-.42,-.72,1.95)],1:[(.44,0,1.58),(.80,-.45,1.55),(.42,-.95,1.72)]});movil(None,(.42,-.72,1.48),(-.75,0,-.10),.45+.3*math.sin(t*6)**2)
    for i in range(2):q=((t*.8+i/2)%1);onda((.42,-.70,1.62+q*.5),.25+1.0*q,(1-q)*.8,gr=.014,rot=(.3,0,0))
    pila(None,(0,.3,3.95+.03*math.sin(t*2)),b,1.15,3 if (t*2.2)%1<.65 else 1.2);m.luz('AREA',(.4,4.2,3.6),(0,-1.5,1.4),420,'#ff9a5a',2.6);m.luz('AREA',(-2.8,-4.2,3.4),(0,0,2),120,AZ,2.2);m.luz('AREA',(.4,-1.6,2.2),(0,.2,2.3),16,'#bfe4ff',.5)
    cam((lp(1.3,-.5,e),lp(-6.8,-5.4,e),lp(2.9,2.5,e)),(0,.2,lp(2.55,2.5,e)),(0,-.2,2.3),2.6,40,lp(.02,-.015,k));return .6,.3
def e_donde(t,d):   # buscando señal donde ya no hay
    k=t/d;e=S(0,1,k);fuera(t,0.,True);m.luz('SUN',(-30,-20,50),(0,0,0),1.8,'#a9c0ff',ang=.03);P=(3.0,-7.6,.22);m.roca('pe',(P[0],P[1]+.1,-.35),2.4,5,'#4c5578',.75);u=S(.15,.7,t);h=lp(1.7,3.3,u)+.05*math.sin(t*3)
    m.muchacho('triste',pos=(0,0,0),giro=math.pi-.30,t=t,mira=(0,.6),inclina=-.06,brazos={-1:BR()[-1],1:[(.44,0,1.58),(.86,-.16,2.05),(.98,-.30,h)]});mini('m',P,.80);g=math.pi-.30;x,y=.98,-.38;movil(None,(P[0]+.80*(x*math.cos(g)-y*math.sin(g)),P[1]+.80*(x*math.sin(g)+y*math.cos(g)),P[2]+.80*(h+.28)),(.15,0,-.30),1.1).scale=(1.15,)*3
    c=(P[0]+.80*(x*math.cos(g)-y*math.sin(g)),P[1],P[2]+.80*(h+.5))
    for i in range(2):q=((t*.55+i/2)%1);onda((c[0],c[1]+.3*q,c[2]+q*.7),.25+2.0*q,(1-q)*u,gr=.018,rot=(-.15,.1,0))
    m.luz('AREA',(6.2,-12.5,4.2),(3,-7.6,1.6),190,'#bcd0ff',1.6);cam((lp(5.4,1.9,e),lp(-14.6,-13.4,e),lp(2.0,2.9,e)),(lp(2.6,4.0,e),4,lp(3.2,4.4,e)),(3,-7.6,2.0),4,lp(36,34,e),lp(.02,-.01,k));return .7,.55
def e_vuela(t,d):   # se sube a un avioncito de papel y sale el sol
    k=t/d;e=S(0,1,k);m.cielo([(-1,'#5a6ab0'),(-.05,'#ff9a6a'),(.03,'#ffc98a'),(.14,'#ffd9b0'),(.4,'#6fa4dc'),(1,'#2a5aa8')],1.1,sol=((.25,1,.10),'#ffdca0',.05,16))
    ra=random.Random(5);nu=m.mat('nube','#fff0e6',1.,sss=.2)
    for i in range(46):
        x,y=ra.uniform(-30,30),ra.uniform(-6,70);y=-6+(y+6-t*3.2)%76;r=ra.uniform(1.2,3.2);m.bola('nub',(x,y,-3.6-.35*r+ra.uniform(-.6,.4)),(r*1.5,r*1.2,r*.75),nu,nu=24,nv=16)
    V=vacio('vuelo',None,(0,0,.18*math.sin(t*1.9)),(.06+.04*math.sin(t*1.9),.10*math.sin(t*1.3),.0));avioncito(V,(0,0,0),2.6,'#ffffff',(0,0,0),m.mat('papelb','#f4f7ff',.6))
    R=m.muchacho('feliz',pos=(0,-.55,.10),giro=math.pi-(math.pi-.25)*S(d*.52,d*.74,t),t=t,inclina=-.02,mira=(.2,.2),brazos={-1:[(-.44,0,1.58),(-.95,-.05,1.75+.1*math.sin(t*3)),(-1.35,-.05,1.95+.15*math.sin(t*3))],1:[(.44,0,1.58),(.95,-.05,1.75-.1*math.sin(t*3)),(1.35,-.05,1.95-.15*math.sin(t*3))]});R.parent=V;R.scale=(.72,)*3
    b=lp(8,100,S(d*.42,d*.92,t));pila(None,(0,-.5,2.95+.18*math.sin(t*1.9)),b,.95,2.6);m.luz('SUN',(8,40,9),(0,0,0),4.2,'#ffc890',ang=.03);m.luz('AREA',(-3,-6,4),(0,0,1.2),260,'#cfe0ff',3.)
    cam((lp(-4.6,2.4,e),lp(-7.2,-6.6,e),lp(1.5,3.0,e)),(0,lp(.4,.8,e),lp(1.5,1.55,e)),(0,-.5,1.4),4.,38,lp(-.05,.04,k));return .6,.1
def e_envia(t,d):   # Carguito, descansado, saluda; a su lado uno en 1 %
    k=t/d;e=S(0,1,k);cabana(t,1.);u=S(.5,.9,t);fono((-.62,-.3,0),(0,0,.16),1.,100,'feliz',(.5*(1-u),.1),t,{-1:None,1:[(.57,0,-.05),(.98,-.15,.10),(1.02,-.30,lp(-.3,.72+.10*math.sin(t*9),u))]},cierra=max(0,1-abs(t-1.7)/.1))
    fono((1.05,.15,0),(0,0,-.22),.74,1,'cansado',(-.5,.2),t+1,None,luz=.7,hunde=.06);m.luz('AREA',(3.2,-4.,4.4),(0,0,1.4),620,'#ffd2a0',2.2);m.luz('AREA',(-3.6,-3,3.4),(0,0,1.4),210,AZ,2.)
    cam((lp(.9,-.3,e),lp(-7.0,-6.2,e),lp(2.4,1.9,e)),(.12,0,lp(1.65,1.6,e)),(0,-.4,1.6),2.8,40,lp(-.02,.01,k));return .6,.3
FPS=24;J={}
ESC=[(e_cien,0),(e_morir,3.2),(e_cabana,5.6),(e_cierra,8.3),(e_busca,11.),(e_antena,13.),(e_baja,17.3),(e_solo,20.8),(e_avion,24.6),(e_manana,30.2),(e_tarde,32.2),(e_donde,37.4),(e_vuela,40.2),(e_envia,46.3)];FINV=49.5
if os.path.exists(os.path.join(AQ,'telefono_tiempos.json')):
    import json;J=json.load(open(os.path.join(AQ,'telefono_tiempos.json')));ESC=[(f,a) for (f,_),a in zip(ESC,J['esc'])];FINV=J['fin']
def cuadro(q,f,w,n,gpu):
    s=q/FPS;i=max(j for j,(_,a) in enumerate(ESC) if s>=a-1e-6);fn,a=ESC[i];b=ESC[i+1][1] if i+1<len(ESC) else FINV;m.limpia();br,ex=fn(s-a,b-a);disco();m.saca(f,w,n,gpu,brillo=br,contraste='AgX - Medium High Contrast',expo=ex)
f,w,n=A[0],int(A[1]),int(A[2]);gpu='gpu' in A;t0=time.time();u=A[-1]
if '-' in u and u.replace('-','').isdigit():
    a,b=map(int,u.split('-'));os.makedirs(f,exist_ok=True)
    for q in range(a,b+1,int(os.environ.get('PASO','1'))):
        g=os.path.join(f,'%04d.png'%q)
        if os.path.exists(g):continue
        cuadro(q,g+'.tmp.png',w,n,gpu);os.replace(g+'.tmp.png',g);print('CUADRO',q,round(time.time()-t0,1),flush=True)
else:
    for x in u.split(','):cuadro(round(float(x)*FPS),f.replace('%',x),w,n,gpu);print('SEG',x,round(time.time()-t0,1),flush=True)
