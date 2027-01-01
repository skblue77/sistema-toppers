"""«El mensaje que llego seis años tarde» (short de 46 s, 3D). Todo nuestro: el muchacho, ella, la terminal y la casa de el.
blender -b --python mensaje3d.py -- salida ancho muestras [gpu] segundos|a-b"""
import os,sys,json,math,random;import numpy as np;AQ=os.path.dirname(os.path.abspath(__file__));_q=open(os.path.join(AQ,'efimera3d.py'),encoding='utf-8').read();exec(_q[:_q.index('# ---------- escenas')]);_q=open(os.path.join(AQ,'sembro3d.py'),encoding='utf-8').read();exec(_q[_q.index('def banca'):_q.index('def sombrero')]);exec(_q[_q.index('def sentar'):_q.index('def nubes')])
LADO=lambda s,ab=1.,z=.72,y=-.22:[(s*.44,0,1.58),(s*(.44+.28*ab),-.04,1.28),(s*(.44+.16*ab),y,z+.28)]
GR=lambda n,c,**q:m.mat(n,c,.6,**q)
def bur(V,s,P,w,h,c,tx,ta,k=1.,nom='g1',ct='#1b2030'):   # una burbuja de la conversacion
    if k<.02:return
    U=vacio('bur',V,P);U.scale=(k,)*3;placa('bu',w,h,.02,min(.11,h*.45),panta(nom,c,1.),U,bis=.005);p.texto(tx,(0,-.018,0),ta,ct,emi=.1,padre=U)
def viejo(P,rot=(0,0,0),k=1.,t=0,modo='chat',on=1.,llega=1.,txt='',sent=0.,puntos=False,carga=0.,cabl=True,luz=0.):   # el telefono de hace años: marcos gordos, boton redondo y una esquina rota
    V=vacio('vie',None,P,rot);V.scale=(k,)*3;ne=m.mat('mcarv','#1a1b22',.28,coat=.7);placa('mc',1.24,2.56,.20,.20,m.mat('mcarg','#8d93a3',.3,metal=.8),V,bis=.05);placa('mn',1.16,2.48,.03,.17,ne,V,(0,-.10,0),bis=.01);m.tubo('boton',[(.12*math.cos(i*TAU/20),-.122,-1.08+.12*math.sin(i*TAU/20)) for i in range(21)],.012,m.mat('bot','#5a6074',.4,metal=.6),V,res=1);caja('boc',(0,-.118,1.10),(.26,.01,.035),m.mat('bot','#5a6074'),V,bis=0);z0=.06
    pa=panta('pan%d_%s'%(round(on*10),modo),'#10141f' if modo=='bateria' else '#e3ebf2',(.35 if modo=='bateria' else .62)*on) if on>.02 else m.mat('pneg','#05060a',.08,coat=1);caja('mp',(0,-.118,z0),(1.06,.012,1.92),pa,V,bis=0)
    if cabl:m.tubo('cab',[(0,0,-1.26),(0,-.02,-1.42),(.05,.1,-1.55),(.5,.5,-1.60),(1.6,.9,-1.58),(3.2,1.2,-1.58)],.035,m.mat('cabb','#eef0f4',.5),V,res=3);caja('pug',(0,0,-1.33),(.24,.09,.16),m.mat('cabb','#eef0f4'),V,bis=.02)
    gt=m.mat('griet','#eef4ff',.3,emi=.35)
    for q in([(.53,.98),(.34,.80),(.22,.82)],[(.34,.80),(.30,.58),(.16,.44)],[(.53,.72),(.42,.66),(.30,.58)]):m.tubo('gri',[(x,-.126,z) for x,z in q],.0045,gt,V,res=1)
    if on<.02:return V
    if modo=='bateria':
        for w,h,x in((.62,.32,0),):[caja('bt',(x+a,-.130,z0+b),(c,.01,d),panta('btb','#ffffff',1.),V,bis=0) for a,b,c,d in((0,h/2,w,.03),(0,-h/2,w,.03),(-w/2,0,.03,h),(w/2,0,.03,h),(w/2+.045,0,.05,.13))]
        f=.06+.50*carga;caja('btf',(-.28+f/2,-.130,z0),(f,.01,.24),panta('btr' if carga<.35 else 'btv','#ff4a3a' if carga<.35 else '#4ad06a',1.6),V,bis=0)
        return V
    if modo=='aviso':
        for i,(x,z) in enumerate(((-.33,-.1),(0,-.1),(.33,-.1),(-.33,-.45),(0,-.45),(.33,-.45))):placa('ic',.20,.20,.01,.05,panta('ico%d'%(i%4),('#e8943a','#4a9ae0','#5ab86a','#c05a9a')[i%4],.8),V,(x,-.128,z0+z),bis=.003)
        if llega>.02:U=vacio('av',V,(0,-.140,z0+lp(1.15,.52,S(0,1,llega))));placa('avf',1.0,.44,.02,.10,panta('avb','#ffffff',1.15),U,bis=.005);placa('avi',.20,.20,.015,.05,panta('avv','#38b860',1.),U,(-.33,-.016,0),bis=.003);p.texto('1 mensaje',(.12,-.018,.075),.120,'#1b2030',emi=.1,padre=U);p.texto('hace 6 años',(.12,-.018,-.08),.105,'#7a120c',emi=.05,padre=U)
        return V
    caja('hd',(0,-.128,z0+.83),(1.06,.01,.26),panta('hdv','#1f7a5a',.85),V,bis=0);m.bola('av0',(-.38,-.134,z0+.825),(.118,.010,.112),m.mat('pelo#4a2a1c','#4a2a1c'),V,nu=28,nv=16);m.bola('av',(-.38,-.14,z0+.815),(.088,.012,.090),m.mat('avc','#f0b48a',.5,emi=.3),V,nu=24,nv=14);m.bola('av2',(-.38,-.146,z0+.880),(.092,.012,.036),m.mat('pelo#4a2a1c','#4a2a1c'),V,nu=24,nv=14);p.texto('Ella',(-.10,-.136,z0+(.86 if puntos else .83)),.115,'#ffffff',emi=.6,padre=V)
    if puntos:p.texto('escribiendo…',(-.01,-.136,z0+.755),.074,'#c8ffe0',emi=.6,padre=V)
    su=.42*S(0,1,sent);bur(V,0,(.16,-.132,z0+.54+su),.66,.21,'#bff0c8','¿ya vienes?',.100,1. if su<.10 else 0.,'bv')
    bur(V,0,(0,-.130,z0+.27+su),.62,.16,'#b4c2d2','hace 6 años',.088,1-S(.2,.6,sent),'bf','#3a4456');bur(V,0,(-.055,-.134,z0-.03+su),.90,.30,'#ffffff','ya estoy afuera',.112,(llega if llega<1 else 1+.05*math.sin(min(1,(t-9))*0)),'b1')
    if sent>0:bur(V,0,(.13,-.134,z0-.34+su*.8),.76,.25,'#bff0c8','¿sigues ahí?',.108,min(1,sent),'bv')
    if puntos:
        bur(V,0,(-.28,-.134,z0-.35),.42,.22,'#ffffff','',.09,1.,'b1');[m.bola('pt',(-.38+.10*i,-.150,z0-.35+.030*max(0,math.sin(t*7-i*.9))),.026,m.mat('ptg','#5a6478',.6),V,nu=12,nv=8) for i in range(3)]
    placa('cj',.96,.18,.015,.08,panta('cjb','#ffffff',1.),V,(0,-.130,z0-.80),bis=.004);vis=(t*2.2)%1<.6
    if txt:p.texto(txt,(-.0,-.142,z0-.80),.100,'#1b2030',emi=.1,padre=V)
    if vis and sent<=0:caja('cur',(-.40 if not txt else .034*len(txt)+.03,-.142,z0-.80),(.014,.006,.11),panta('curs','#1f7a5a',1.2),V,bis=0)
    return V
def boleto(P,rot,k=1.,padre=None,c='#f4e6c4'):
    V=vacio('bol',padre,P,rot);V.scale=(k,)*3;placa('bo',.86,.40,.02,.03,m.mat('bol'+c,c,.8),V,bis=.004);caja('bf',(-.26,-.014,0),(.10,.006,.38),m.mat('bolr','#d0453a',.7),V,bis=0);[caja('bl',(.10,-.014,.08-.08*i),(.44-.10*i,.006,.03),m.mat('bolt','#5a4a3a',.8),V,bis=0) for i in range(3)];return V
def maleta(P,g=0.,k=1.,c='#d09a3a',sube=0.):
    V=vacio('mal',None,P,(0,0,g));V.scale=(k,)*3;ma=m.mat('mal'+c,c,.45,coat=.4,bump=(6,.25,'ruido'));cu=m.mat('cuero','#6a4028',.55,coat=.2);placa('mac',1.30,.98,.46,.14,ma,V,(0,0,.58),bis=.06)
    for x in(-.38,.38):caja('ml',(x,0,.58),(.12,.50,1.01),cu,V,bis=.015);caja('mh',(x,-.262,.80),(.15,.03,.10),m.mat('oro','#e0a030',.22,metal=1),V,bis=.01)
    m.tubo('mas',[(-.18,0,1.07),(-.16,0,1.22),(.16,0,1.22),(.18,0,1.07)],.035,cu,V);[caja('mr',(x,0,.05),(.14,.30,.09),cu,V,bis=.02) for x in(-.5,.5)];return V
def reloj(P,R,h,rot=(0,0,0),k=1.):   # reloj de pared; h en horas
    V=vacio('rel',None,P,rot);V.scale=(k,)*3;q=torno('cer',[(.001,-.06),(R,-.06),(R*1.08,0),(R*1.08,.10),(R*.97,.12),(R*.97,.04),(.001,.04)],m.mat('negror','#22252f',.35,coat=.6),V,64);q.rotation_euler=(math.pi/2,0,0);q=torno('car',[(.001,.05),(R*.97,.05)],m.mat('carar','#fbf6e8',.5,emi=.75),V,64);q.rotation_euler=(math.pi/2,0,0);ne=m.mat('mane','#1c1e28',.5)
    for i in range(12):a=i*TAU/12;caja('mk',(R*.82*math.sin(a),-.065,R*.82*math.cos(a)),(.035*R,.02,(.20 if i%3==0 else .10)*R),ne,V,bis=0,rot=(0,a,0))
    for a,l,w in((h*TAU/12,.50,.075),(h*TAU,.74,.05)):caja('man',(R*l*.42*math.sin(a),-.085,R*l*.42*math.cos(a)),(R*w,.02,R*l),ne,V,bis=0,rot=(0,a,0))
    m.bola('ce',(0,-.09,0),R*.06,m.mat('rojor','#d0453a',.4),V,nu=16,nv=10);return V
def banco(P,g=0.,n=3):   # asientos de terminal
    V=vacio('bnc',None,P,(0,0,g));az=m.mat('asient','#2f6f9a',.4,coat=.5);me=m.mat('metalq','#8a92a4',.3,metal=.9)
    for i in range(n):
        x=(i-(n-1)/2)*1.45;placa('as',1.26,.95,.12,.16,az,V,(x,-.02,.95),(math.pi/2,0,0),bis=.03);placa('re',1.26,1.10,.10,.20,az,V,(x,.52,1.62),(-.16,0,0),bis=.03)
    m.tubo('bar',[(-n*.75,.1,.82),(n*.75,.1,.82)],.06,me,V,res=1);[m.tubo('pt',[(x,.1,.82),(x,.1,.05),(x,-.35,.04)],.05,me,V,res=1) for x in(-n*.62,n*.62)];return V
def terminal(t,h=9.,vacia=1.,calor=1.,mar=True):   # sala de la terminal, de noche
    m.cielo([(-1,'#161c34'),(0,'#2c3a66'),(.3,'#1a2450'),(1,'#0c1230')],.55);ps=m.mat('pisot','#9aa4b4',.16,coat=.5,bump=(1.,.05,'ruido'))
    for i in range(-5,6):
        for j in range(-3,5):caja('lz',(i*2.2,j*2.2-1,-.05),(2.17,2.17,.10),ps if (i+j)%2 else m.mat('pisot2','#7c889c',.16,coat=.5),bis=.01)
    pa=m.mat('parett','#5b7f9a',.8,bump=(10,.12,'ruido'));caja('pa',(0,5.2,1.1),(26,.2,2.4),pa);caja('pa2',(0,5.2,8.0),(26,.2,4.4),pa);fr=m.mat('marcot','#e8e4d8',.4,coat=.3)
    for x in np.arange(-10.5,11,3.5):caja('vv',(x,5.15,4.05),(.16,.24,3.6),fr,bis=.02)
    for z in(2.34,5.82):caja('vh',(0,5.12,z),(26,.30,.14),fr,bis=.02)
    caja('fz',(0,5.08,1.1),(26,.05,.34),m.mat('franj','#e0a23a',.5),bis=0);ra=random.Random(7)
    for i in range(26):m.bola('bk',(ra.uniform(-16,16),16+ra.random()*6,ra.uniform(1.5,8)),ra.uniform(.10,.28),m.mat('boc%d'%(i%3),('#ffb45a','#ff6a5a','#9ac8ff')[i%3],emi=2.6),None,nu=12,nv=8)
    reloj((-1.15,4.92,7.25),1.15,h);V=vacio('tab',None,(2.75,4.95,7.3),(0,0,0));placa('tb',3.9,1.9,.16,.10,m.mat('negror','#22252f',.35,coat=.6),V,bis=.02);p.texto('SALIDAS',(0,-.10,.66),.34,'#ffd26a',emi=1.6,padre=V)
    for i in range(3):caja('ren',(-.55,-.10,.20-.42*i),(2.3,.02,.14),m.mat('ren%d'%(i==1),'#ffd26a' if i==1 else '#6a5a34',.5,emi=1.1 if i==1 else .3),V,bis=0);caja('re2',(1.25,-.10,.20-.42*i),(.7,.02,.14),m.mat('ren%d'%(i==1),'#ffd26a'),V,bis=0)
    for x in(-5,0,5):caja('tl',(x,1.,9.4),(2.6,.5,.10),m.mat('tuboL','#eaf2ff',emi=2.4*calor),bis=.02)
    l=m.luz('AREA',(-2.5,-3.5,8.5),(0,0,1.5),560*calor,'#e4efff',4.);l.visible_glossy=False;l=m.luz('AREA',(4,-2,5),(0,.5,1.6),170*calor,'#ffdcb0',2.5);l.visible_glossy=False
def bus(P,g=0.,k=1.,t=0,quien=None,rojo=False):   # camion de pasajeros con una fila de ventanas; el va en la segunda
    V=vacio('bus',None,(P[0],P[1],P[2]+.02*math.sin(t*9)),(0,0,g));V.scale=(k,)*3;ca=m.mat('chapb','#2f8a8a',.28,coat=.9);cr=m.mat('chapc','#f4ead2',.35,coat=.7);ne=m.mat('llanta','#22242c',.8);L_=17.;w=2.5;n=6;x0=-L_/2+1.1
    caja('b1',(0,1.5,1.65),(L_,3.2,1.9),ca,V,bis=.18);caja('b2',(0,1.5,5.5),(L_,3.2,1.1),cr,V,bis=.30);caja('fr',(0,-.12,2.35),(L_-.3,.06,.26),cr,V,bis=.01);caja('fo',(0,2.9,3.8),(L_-.2,.2,2.6),m.mat('dentro','#c98a4a',.9,emi=.28),V,bis=0)
    for i in range(n+1):caja('pi',(x0+i*w,0,3.78),(.32,.30,2.6),cr,V,bis=.03)
    for s in(-1,1):caja('pe',(s*(L_/2-.35),1.5,3.78),(.7,3.0,2.6),cr,V,bis=.10)
    for i in range(n):
        x=x0+(i+.5)*w;caja('rep',(x+.55,1.15,3.05),(.34,1.3,1.5),m.mat('asient','#2f6f9a',.4,coat=.5),V,bis=.10)
        if i%2==0:l=m.luz('POINT',(0,0,0),(0,0,-1),120*k*k,'#ffcf94',.5);l.parent=V;l.location=(x,1.0,5.0);l.visible_glossy=False
    for x in(-5.4,-4.0,5.2):
        o=torno('ll',[(.001,-.30),(.55,-.30),(.92,-.26),(1.0,-.1),(1.0,.2),(.001,.2)],ne,V,40);o.location=(x,-.02,1.0);o.rotation_euler=(math.pi/2,0,0);o=torno('ri',[(.001,-.02),(.42,0),(.46,.06),(.001,.06)],m.mat('metalq','#8a92a4',.3,metal=.9),V,30);o.location=(x,-.36,1.0);o.rotation_euler=(math.pi/2,0,0)
    for z in(1.4,2.0):caja('tra',(-L_/2-.02,.35,z),(.10,.5,.3),m.mat('stop','#ff3a2a',emi=5.),V,bis=.02);caja('tra',(-L_/2-.02,2.6,z),(.10,.5,.3),m.mat('stop','#ff3a2a'),V,bis=.02)
    caja('far',(L_/2+.02,.5,1.5),(.10,.6,.4),m.mat('farot','#fff4d0',emi=6.),V,bis=.02)
    if quien:quien(V,x0+(n-1.5)*w-.1)
    return V
def calle(t,luzp=0.,noche_=True,foco=True,ancho=14):   # la calle y la fachada de la casa de el; la puerta queda en x=0, y=2
    noche2(1.3,-12,34,.8);mu=m.mat('fach','#8a7f9c',.88,bump=(3,.35,'ruido'));bl=m.mat('marcob','#c8cfe8',.5,coat=.2);ma=m.mat('puertam','#7a3434',.4,coat=.4,bump=(4,.3,'ruido'));pi=m.mat('adoq','#5a6078',.85,bump=(3,.9,'ruido'))
    caja('suel',(0,-9,-.08),(60,20,.12),pi);caja('ace',(0,.55,.02),(60,2.9,.20),m.mat('acera','#7c839c',.85,bump=(4,.4,'ruido')),bis=.03)
    for a,b,c,d in((-5.1,3.4,8.0,6.8),(5.1,3.4,8.0,6.8)):caja('mu',(a,2.3,b),(c,.5,d),mu)
    caja('mu',(0,2.3,6.1),(2.3,.5,1.4),mu);caja('te',(0,1.7,7.0),(19,2.3,.30),m.mat('teja2','#4a3a5a',.75,bump=(7,.5,'tejido')),bis=.05,rot=(-.35,0,0));caja('hoja',(0,2.20,2.72),(2.06,.14,5.1),ma,bis=.03)
    for z,h in((3.95,1.9),(1.60,1.9)):
        for x in(-.48,.48):caja('pan',(x,2.10,z),(.70,.06,h),ma,bis=.05)
    m.bola('peri',(.82,2.0,2.55),.10,m.mat('oro','#e0a030',.22,metal=1));[caja('ja',(x,2.02,2.75),(.20,.24,5.4),bl,bis=.03) for x in(-1.16,1.16)];caja('ja',(0,2.02,5.45),(2.5,.24,.20),bl,bis=.03);caja('esc',(0,1.45,.20),(2.7,1.1,.22),m.mat('pie','#5a566a',.9),bis=.03);p.texto('24',(1.72,2.03,3.9),.42,'#e8dcc0',emi=.25)
    for X in(-4.3,4.3):
        v=m.mat('vof%d'%round(luzp*10),'#141b34' if luzp<.05 else CAL,.12,emi=3*luzp,coat=.6);caja('ve',(X,2.06,3.6),(2.3,.06,2.5),v,bis=0);[caja('vm',(X+x,2.0,3.6),(.12,.14,2.6),bl,bis=.02) for x in(-1.15,0,1.15)];[caja('vm',(X,2.0,3.6+z),(2.4,.14,.12),bl,bis=.02) for z in(-1.25,0,1.25)];caja('al',(X,1.92,2.22),(2.7,.34,.14),bl,bis=.02)
    if foco:
        q=m.luz('SPOT',(-2.6,-3.4,8.6),(-.2,.1,.2),3000,'#ffc27a',.5);q.data.spot_size=1.05 if hasattr(q,'data') else 1;q.visible_glossy=False;m.tubo('far',[(-4.6,-3.2,0),(-4.6,-3.2,8.2),(-4.2,-3.2,8.9),(-3.0,-3.3,9.0)],.11,m.mat('poste','#2a2e40',.5,metal=.5));m.bola('fbo',(-2.7,-3.3,8.8),(.34,.34,.24),m.mat('fbom','#ffdca0',emi=7.))
def ella(gesto='triste',n='el',**q):return chica(gesto,n=n,**q)
def anda(f,n,a=.30):pasos(f,a,n)
def fotito(V,k=1.):   # foto instantanea de los dos
    F=vacio('fot',V);F.scale=(k,)*3;placa('fo',.86,1.03,.02,.03,m.mat('fotob','#f6f0e2',.6),F,bis=.004);caja('fi',(0,-.014,.07),(.72,.006,.72),m.mat('fotoc','#f2b06a',.6),F,bis=0)
    for x,z,pe,su in((-.15,.05,'#2b1826','#2f6fc0'),(.16,.03,'#4a2a1c','#b8283c')):m.bola('fb',(x,-.018,z-.22),(.13,.006,.13),m.mat('sue'+su,su,.8),F,nu=20,nv=10);m.bola('fh',(x,-.021,z+.03),(.145,.006,.150),m.mat('pelo'+pe,pe),F,nu=22,nv=12);m.bola('fc',(x,-.026,z-.005),(.115,.006,.110),m.mat('piel','#f0b48a'),F,nu=22,nv=12);[m.bola('fj',(x+e*.042,-.032,z+.0),(.014,.004,.022),m.mat('iris','#1b0f22'),F,nu=10,nv=6) for e in(-1,1)];m.tubo('fs',[(x-.04,-.033,z-.050),(x,-.033,z-.066),(x+.04,-.033,z-.050)],.006,m.mat('iris','#1b0f22'),F,res=1)
    caja('fx',(0,-.019,-.33),(.72,.006,.10),m.mat('fotob','#f6f0e2'),F,bis=0)
# ---------- escenas
def e_cajon(t,d):   # desde adentro del cajon: se abre, entra la luz y aparece su cara
    k=t/d;e=S(0,1,k);u=S(-.62,.55,t);m.cielo([(-1,'#3a2a34'),(0,'#a8745a'),(.3,'#6a4a5a'),(1,'#33283c')],lp(.45,.85,u));ma=m.mat('maderac','#8a5236',.5,coat=.25,bump=(4,.35,'ruido'));md=m.mat('maderad','#6a3d28',.7,bump=(4,.35,'ruido'));caja('fon',(0,0,-.05),(4.4,4.6,.1),md);[caja('lad',(x,0,.55),(.14,4.6,1.2),ma,bis=.02) for x in(-2.2,2.2)];caja('fre',(0,-2.25,.36),(4.5,.16,.90),ma,bis=.03);caja('tap',(0,lp(-.4,4.6,u),1.34),(5.4,5.0,.14),ma,bis=.03);caja('paf',(0,-9,3),(24,.2,12),m.mat('paredw2','#7a5f7c',.9));[caja('cua',(x,-8.8,z),(w,.1,h),m.mat('cua%d'%i,c,.7),bis=.03) for i,(x,z,w,h,c) in enumerate(((-3.,5.2,1.7,2.2,'#e0b04a'),(2.6,5.8,2.1,1.5,'#4a8ab0')))]
    viejo((.35,.10,.26),(-math.pi/2+.12,0,.35),.58,t,on=0.,cabl=False);fotito(vacio('fo0',None,(-1.15,-.55,.09),(-math.pi/2+.03,0,math.pi-.35)),1.15)
    for i in range(3):m.tubo('cb',[(1.0+.12*math.cos(a*.5)*(1+.1*i)+.4,-.7+.34*math.sin(a*.5)+.05*i,.06+.05*i) for a in range(14)],.032,m.mat('cabb','#eef0f4',.5),None,res=1)
    me=m.mat('oro','#e0a030',.22,metal=1);m.tubo('ll',[(1.25+.16*math.cos(i*TAU/16),.75+.16*math.sin(i*TAU/16),.07) for i in range(17)],.03,me,None,res=1);m.tubo('ll',[(1.1,.70,.07),(.72,.55,.07)],.035,me,None,res=1);caja('li',(-1.35,.85,.14),(.9,1.1,.22),m.mat('lib2','#3a7a8a',.7),bis=.02,rot=(0,0,.2))
    q=S(d*.45,d*.95,t);m.muchacho('serio' if t<d*.66 else 'susto',pos=(-.10,-3.45,-.62),giro=math.pi,t=t,inclina=.34,mira=(.05,-.9),ladea=.05,cierra=max(0,1-abs(t-1.35)/.10),brazos={-1:LADO(-1,1.1),1:[(.44,0,1.58),(.66,-.75,1.55),(lp(.55,.18,q),lp(-1.35,-2.55,q),lp(2.3,1.55,q))]});LUZq=m.luz('AREA',(-2.2,-.2,5.6),(0,-2.6,1.4),lp(260,540,u),'#ffdcb0',1.8);m.luz('AREA',(2.6,1.6,4.6),(0,0,0),lp(120,200,u),'#ffd0a0',1.4)
    cam((lp(.55,.15,e),lp(2.15,2.05,e),lp(.95,1.75,e)),(lp(-.0,-.1,e),-2.4,lp(.98,1.02,e)),(0,-2.9,1.5) if t>d*.5 else (.1,.1,.4),4.5,25,lp(.05,-.02,k));return .45,.35
def e_carga(t,d):   # conectado en la mesa: la pila, prende, y entra un mensaje
    k=t/d;e=S(0,1,k);cuarto(t);noche_fuera(t,False);quita('cama','almohada');caja('esc',(0,-.55,1.08),(5.4,2.2,.10),m.mat('maderac','#8a5236',.4,coat=.35,bump=(4,.35,'ruido')),bis=.03);on=S(1.0,1.15,t);ll=S(1.30,1.62,t);g=S(1.35,1.7,t)
    m.muchacho('serio' if t<1.45 else 'susto',pos=(-.62,.85,-.30),giro=.12,t=t,mira=(.55,-.55),inclina=.10+.05*g,ladea=-.05,cierra=max(0,1-abs(t-.55)/.10),brazos={-1:[(-.44,0,1.58),(-.86,-.45,1.58),(-.50,-.90,1.52)],1:[(.44,0,1.58),(.84,-.42,1.58),(.38,-.86,1.52)]});caja('lbr',(.66,-.45,1.55),(1.2,.5,.9),m.mat('lib1','#e0b04a',.7),bis=.03)
    vb=.02*math.sin(t*75)*(1.3<t<1.75);viejo((.62+vb,-.98,2.03),(-.20,0,-.10+vb),.70,t,'aviso' if t>1.0 else 'bateria',1.,ll,carga=S(.0,1.0,t)*.5+.06);luzf((-2.6,-3.6,4.2),(0,0,2),200,'#ffc98a',2.);luzf((3.2,-3.,3.),(0,0,2),70,AZ,2.);luzf((.5,-1.25,2.2),(-.5,.7,2.3),lp(4,34,ll),'#cfe6ff',.6);colgante(190,mece=.02*math.sin(t*2));cam((lp(-.5,.62,e),lp(-6.3,-4.0,e),lp(2.7,2.35,e)),(lp(.1,.42,e),0,lp(2.15,2.10,e)),(.6,-1.,2.05),3.4,37,lp(-.015,.01,k));return .55,.3
def e_lee(t,d):   # «ya estoy afuera»
    k=t/d;e=S(0,1,k);m.cielo([(-1,'#141a30'),(0,'#3a3a66'),(.3,'#1c2450'),(1,'#0c1230')],.5);ra=random.Random(3)
    for i in range(30):m.bola('bk',(ra.uniform(-5,5),7+ra.random()*4,ra.uniform(-4,6)),ra.uniform(.08,.22),m.mat('bok%d'%(i%3),('#ffb45a','#ff8a6a','#8ab4ff')[i%3],emi=2.4),None,nu=12,nv=8)
    b=S(-.05,.26,t);viejo((0,0,.15),(-.04+.02*math.sin(t*1.6),0,lp(.20,-.10,e)),1.3,t,'chat',1.,llega=max(.03,b*(1+.16*math.sin(min(1,b)*math.pi))),cabl=False);h=m.mat('piel','#f0b48a',.42,sss=.25,coat=.12)
    for s,z in((-1,-.55),(1,-.62)):m.bola('ded',(s*.86,-.10,z),(.20,.22,.30),h,None,nu=28,nv=18);m.tubo('man',[(s*.95,.05,z-.15),(s*1.5,.2,z-1.4)],.26,m.mat('sueter','#2f6fc0',.85,bump=(16,.4,'tejido')),None,res=4)
    luzf((-3,-4,3),(0,0,0),140,'#ffc98a',2.);luzf((3,-3,1),(0,0,0),50,AZ,2.);cam((lp(.5,-.15,e),lp(-5.0,-3.7,e),lp(.1,.25,e)),(0,0,lp(.2,.18,e)),(0,-.1,.1),3.2,40,lp(.04,-.02,k));return .4,.3
def e_ella(t,d):   # era de ella
    k=t/d;e=S(0,1,k);cuarto(t);noche_fuera(t,False);quita('cama','almohada');m.muchacho('susto' if t<.5 else 'triste',pos=(0,.4,0),giro=.06,t=t,mira=(.05,-.75),inclina=.08,cierra=max(0,1-abs(t-.55)/.10),brazos={-1:[(-.44,0,1.58),(-.80,-.40,1.55),(-.26,-.80,1.66)],1:[(.44,0,1.58),(.80,-.40,1.55),(.26,-.80,1.66)]});viejo((0,-.90,1.66),(.50,0,math.pi),.32,t,on=0.,cabl=False);luzf((0,-.74,1.86),(0,.1,2.7),40,'#cfe6ff',.4);luzf((-2.8,-3.,4.),(0,0,2),120,'#ffb878',2.);luzf((3.,1.,4.),(0,0,2.4),130,AZ,1.6);cam((lp(1.0,.3,e),lp(-4.8,-3.7,e),lp(2.3,2.45,e)),(0,.2,lp(2.38,2.45,e)),(0,-.2,2.5),2.6,40,lp(.03,-.01,k));return .45,.3
def e_juntos(t,d):   # la noche en que se iban a ir juntos: dos boletos
    k=t/d;e=S(0,1,k);campo('oro',t,verde='#8a9a4a',sol=(14,60,12));r=.015*math.sin(t*3);u=S(.2,.8,t)
    m.muchacho('feliz',pos=(-.74,-.05,0),giro=.24,t=t,ladea=.10+r,mira=(lp(.6,0,S(1.0,1.2,t)),-.1),cierra=max(0,1-abs(t-1.1)/.11),brazos={-1:[(-.44,0,1.58),(-.92,-.25,1.62),(-.82,-.55,lp(1.5,2.15,u))],1:[(.44,0,1.58),(.85,.20,1.70),(1.25,.30,1.62)]});ella('feliz',pos=(.74,.05,0),giro=-.24,t=t,ladea=-.10-r,mira=(lp(-.6,0,S(1.2,1.4,t)),-.1),cierra=max(0,1-abs(t-1.5)/.11),brazos={1:[(.44,0,1.58),(.92,-.25,1.62),(.82,-.55,lp(1.5,2.15,u))],-1:[(-.44,0,1.58),(-.85,.20,1.70),(-1.25,.30,1.62)]})
    boleto((-1.66,-.60,lp(1.75,2.44,u)),(-.1,.18,.10),1.05);boleto((1.66,-.52,lp(1.75,2.44,u)),(-.1,-.18,-.10),1.05);maleta((0,-.95,0),.10,.92);luzf((-3.4,-6,5),(0,0,2),620,'#ffe0b8',1.8);cam((lp(-1.3,.5,e),lp(-8.0,-6.6,e),lp(1.5,2.2,e)),(0,.2,lp(1.95,2.02,e)),(0,-.3,2.2),3.2,38,lp(-.03,.015,k));return .65,.15
def e_terminal(t,d):   # la espero tres horas
    k=t/d;e=S(0,1,k);h=9+3*S(.15,d-.25,t);terminal(t,h);banco((0,1.,0));l=S(.3,.5,(t*.9)%1)*(1-S(.8,1.,(t*.9)%1));R=m.muchacho('serio' if k<.45 else 'triste',pos=(-.72,.95,.12),giro=.05,t=t,mira=(lp(.9,-.8,S(.7,.9,t))+lp(0,.8,S(1.5,1.7,t)),.35 if t<1.5 else -.5),inclina=lp(-.03,.14,S(d*.45,d*.8,t)),cierra=max(0,1-abs(t-.8)/.09,1-abs(t-1.6)/.09),brazos={-1:[(-.44,0,1.58),(-.66,-.32,1.25),(-.28,-.62,1.12)],1:[(.44,0,1.58),(.66,-.32,1.25),(.22,-.66,1.14)]});sentar('m',R);boleto((-.72-.20,.22,1.44),(-.5,.15,.1),.62);boleto((-.72+.16,.20,1.45),(-.5,-.2,-.1),.62);maleta((-2.2,.55,0),.15,.95,'#3a6aa0')
    cam((lp(2.0,-.9,e),lp(-7.0,-7.6,e),lp(1.5,2.3,e)),(lp(-.2,-.1,e),2.,lp(3.1,4.1,e)),(-.7,.6,2.3),3.4,lp(34,31,e),lp(.04,-.015,k));return .5,.25
def e_bus(t,d):   # y se subio solo
    k=t/d;e=S(0,1,k);a=S(d*.34,d*1.15,t);x=17*a**1.7;noche2(1.2,-16,30,.8);caja('suel',(0,-4,-.08),(120,40,.12),m.mat('asfm','#3a4054',.35,coat=.3,bump=(2,.5,'ruido')));pa=m.mat('parett','#5b7f9a',.8);caja('pa',(0,7.,5.6),(60,.3,11.4),pa);p.texto('TERMINAL',(-1.5,6.8,9.3),1.7,'#ffcf7a',emi=2.2);[caja('vt',(i*4.4,6.82,3.2),(3.2,.06,2.8),m.mat('ventt','#ffd9a0',.3,emi=1.3),bis=0) for i in range(-6,7)]
    for i in range(3):m.bola('hu',(x-9.2-.9*i-a*2,2.6,.7+.5*i+.2*math.sin(t*3+i)),(.35+.25*i,)*3,m.mat('humo%d'%i,'#9aa4c0',1,emi=.06),None,nu=16,nv=10)
    def el(V,X):R=m.muchacho('triste',t=t,giro=-.18,ladea=.20,inclina=.10,mira=(lp(-.5,-.9,S(.5,1.2,t)),-.3),cierra=max(0,1-abs(t-1.05)/.12,S(2.1,2.4,t)),brazos={-1:LADO(-1),1:LADO(1)});R.parent=V;R.location=(X,.72,1.20)
    bus((x,1.2,0),0,1.,t,el);X=x-7.4+4.5*2.5-.1;luzf((X-.6,-3.4,5.2),(X,1.,3.6),170,'#bcd0ff',1.4);luzf((-6,-6,8),(0,0,2),500,'#8fb0ff',5.);b=S(.28,1,k);cam((X*lp(1,.25,b)+lp(.7,-2.2,b),lp(-3.6,-17,b),lp(3.7,2.6,b)),(X*lp(1,.55,b)+lp(0,-.6,b),1.5,lp(3.70,3.6,b)),(X,1.2,3.7),3.6,lp(40,34,b),lp(.02,-.01,k));return .55,.35
def e_no(t,d):   # la terminal vacia: queda un boleto en el asiento
    k=t/d;e=S(0,1,k);terminal(t,12.05,calor=.55);banco((0,1.,0));boleto((.72,.62,1.05),(-math.pi/2+.02,0,.35),1.0);q=m.luz('SPOT',(.6,-.6,7.5),(.7,.8,1.),900,'#ffe2b8',.4);q.visible_glossy=False;cam((lp(2.6,1.3,e),lp(-7.6,-3.6,e),lp(3.3,2.9,e)),(lp(.2,.65,e),1.,lp(2.6,1.25,e)),(.7,.7,1.1),3.,34,lp(-.04,.015,k));return .5,.35
def e_afuera(t,d):   # estaba afuera de la casa de el
    k=t/d;e=S(0,1,k);calle(t);ella('serio',pos=(0,-.55,0),giro=math.pi-.10,t=t,ladea=.03*math.sin(t*1.5),mira=(0,.4),brazos={-1:LADO(-1,1.0),1:LADO(1,1.0)});maleta((1.35,-.60,0),math.pi/2+.35,.95);luzf((-3.4,-7.,4.6),(0,0,2),170,AZ,2.5);cam((lp(3.4,.5,e),lp(-12.5,-8.4,e),lp(1.2,2.7,e)),(lp(.5,0,e),2.,lp(4.2,3.0,e)),(0,-.5,2.2),4.,lp(31,35,e),lp(.05,-.015,k));return .6,.35
def e_maleta(t,d):   # con una maleta
    k=t/d;e=S(0,1,k);calle(t);ella('serio',pos=(-.55,-.2,0),giro=.25,t=t,brazos={-1:LADO(-1,1.0),1:[(.44,0,1.58),(.68,-.10,1.28),(.66,-.16,1.02)]});V=maleta((.55,-.55,0),-.18,1.05);luzf((-3.,-5.,3.6),(0,0,1),240,'#ffdcb0',2.);luzf((3.,-4,2),(0,0,1),80,AZ,2.);cam((lp(2.0,.9,e),lp(-3.9,-4.6,e),lp(.45,1.1,e)),(lp(.45,.1,e),0,lp(.60,1.45,e)),(.5,-.8,.7),2.8,35,lp(.05,-.01,k));return .55,.35
def e_puerta(t,d):   # esperando a que abriera: se acerca a tocar y se queda con la mano en el aire
    k=t/d;e=S(0,1,k);calle(t);u=S(.2,.8,t)*(1-S(1.25,1.7,t));ella('serio' if t<1.2 else 'triste',pos=(.05,.55,.22),giro=math.pi*.60,t=t,mira=(-.5,.1 if t<1.2 else -.5),inclina=lp(0,.12,S(1.2,1.7,t)),cierra=max(0,1-abs(t-1.25)/.11),brazos={-1:LADO(-1,1.0),1:[(.44,0,1.58),(lp(.66,.62,u),lp(-.15,-.45,u),lp(1.28,1.9,u)),(lp(.60,.44,u),lp(-.2,-.86,u),lp(1.0,2.45,u)+.03*math.sin(t*22)*u)]});maleta((1.5,.3,.12),.6,.95);luzf((3.2,-3.6,4.4),(0,1,2.4),300,'#ffd0a0',2.);luzf((-3.,-4,3),(0,1,2),110,AZ,2.);cam((lp(3.6,2.5,e),lp(-5.6,-4.4,e),lp(2.9,2.7,e)),(lp(.1,.0,e),1.2,lp(2.6,2.7,e)),(.05,.3,2.7),2.8,36,lp(-.03,.015,k));return .6,.35
AA,BB=(-9.,2.),(9.,74.)
def e_cuadras(t,d):   # dos personas esperandose, a diez cuadras
    k=t/d;e=S(0,1,k);noche2(1.7,-30,60,.8,ly=300,r=12);caja('suel',(0,40,-.2),(220,260,.2),m.mat('asfn','#2c3350',.8,bump=(.6,.5,'ruido')));L=Lote(1.,(0,0,0));m.mat('manz','#3d4f5c',.95,bump=(1.2,.7,'ruido'));ra=random.Random(5)
    for j in range(-2,14):
        for i in range(-3,4):
            x,y=i*9.,j*7.2+2;L.caja('manz',(x,y,.02),(7.4,5.4,.30),(0,0,0),0,1)
            if (abs(x-AA[0])<1 and abs(y-AA[1])<1) or (abs(x-BB[0])<1 and abs(y-BB[1])<1):continue
            casita(L,(x-.3+ra.uniform(-.3,.3),y+.2,.15),0,ra.uniform(.95,1.2),.55 if ra.random()<.20 else 0.,300+i*20+j)
    casita(L,(AA[0],AA[1]+.3,.15),0,1.25,0.,7,1,('#9a7fc0','#4a3a5a'));L.caja('manz',(BB[0],BB[1],.9),(8.2,5.6,1.9),(0,0,0),0,1);L.fin();caja('ter',(BB[0],BB[1],3.9),(8.6,5.,5.6),m.mat('parett','#5b7f9a',.8),bis=.1);caja('tev',(BB[0],BB[1]-2.55,4.6),(7.4,.1,2.6),m.mat('ventt2','#ffd9a0',.3,emi=2.6),bis=0);caja('tet',(BB[0],BB[1],6.9),(9.2,5.8,.4),m.mat('chapb','#2f8a8a',.28,coat=.9),bis=.1)
    for (x,y),c,z,g in((AA,'#ff5a6a',8.4,0.),(BB,'#5ab4ff',10.2,.5)):
        m.bola('pin',(x,y-1.,z+.35*math.sin(t*3+g*6)),1.7,m.mat('pin'+c,c,emi=4.),None,nu=28,nv=18);m.tubo('pit',[(x,y-1.,z-1.+.35*math.sin(t*3+g*6)),(x,y-1.,z-2.6+.35*math.sin(t*3+g*6))],.24,m.mat('pin'+c,c),None,R=[1.6,.1],res=3)
        for i in range(2):q=(t*.6+g+i/2)%1;onda((x,y-1.,.9),1.+8*q,(1-q)*.9,c,gr=.16)
        m.luz('POINT',(x,y-4,z),(0,0,0),2600,c,1.).visible_glossy=False
    n=int(S(.7,2.9,t)*40);P=[(AA[0]+4.5,AA[1]-3.5+i*1.8) for i in range(41)];C=[(-4.5,-1.6+1.98*i) for i in range(19)]+[(-4.5+1.8*i,34.2) for i in range(1,5)]+[(4.5,34.2+1.9*i) for i in range(18)]
    for i,(x,y) in enumerate(C[:int(S(.6,2.9,t)*len(C))]):m.bola('pu',(x,y,1.2),.34,m.mat('punto','#fff0b0',emi=4.),None,nu=12,nv=8)
    cam((lp(-34,-12,e),lp(-34,-36,e),lp(32,92,e)),(lp(-5,0,e),lp(18,37,e),0),(AA[0],AA[1],3) if t<.9 else (0,35,0),9.,lp(34,32,e),lp(.05,-.02,k));return .6,.4
def mitades(t,ga=0.,gb=0.):   # la misma noche partida en dos: a la izquierda la puerta cerrada; a la derecha la terminal
    noche2(.9,-20,44,.7);m1=m.mat('fach','#8a7f9c',.88,bump=(3,.35,'ruido'));bl=m.mat('marcob','#c8cfe8',.5,coat=.2);ma=m.mat('puertam','#7a3434',.4,coat=.4,bump=(4,.3,'ruido'));caja('s1',(-6.1,0,-.06),(12,12,.12),m.mat('adoq','#5a6078',.85,bump=(3,.9,'ruido')));caja('s2',(6.1,0,-.06),(12,12,.12),m.mat('pisot','#9aa4b4',.16,coat=.5));caja('w1',(-6.1,2.9,3.6),(12,.3,7.4),m1);caja('w2',(6.1,2.9,3.6),(12,.3,7.4),m.mat('parett','#5b7f9a',.8,bump=(10,.12,'ruido')));caja('di',(0,1.6,3.6),(.14,2.6,7.4),m.mat('divo','#2a2f4a',.8),bis=.02);caja('di2',(0,.28,3.6),(.10,.05,7.4),m.mat('divi','#ffe2a8',.4,emi=3.),bis=0);caja('di3',(0,-2.9,.012),(.10,6.3,.02),m.mat('divi','#ffe2a8'),bis=0)
    caja('hoja',(-3.4,2.70,2.72),(2.06,.14,5.1),ma,bis=.03)
    for z,h in((3.95,1.9),(1.60,1.9)):
        for x in(-.48,.48):caja('pan',(-3.4+x,2.60,z),(.70,.06,h),ma,bis=.05)
    m.bola('peri',(-2.58,2.5,2.55),.10,m.mat('oro','#e0a030',.22,metal=1));[caja('ja',(-3.4+x,2.52,2.75),(.20,.24,5.4),bl,bis=.03) for x in(-1.16,1.16)];caja('ja',(-3.4,2.52,5.45),(2.5,.24,.20),bl,bis=.03);p.texto('24',(-1.55,2.72,3.9),.42,'#e8dcc0',emi=.25);reloj((3.3,2.66,5.5),.95,12.02);banco((4.4,1.9,0),0,2);caja('fz',(6.1,2.72,1.1),(12,.05,.30),m.mat('franj','#e0a23a',.5),bis=0);maleta((-2.75,.35,0),.3,.92);maleta((2.75,.35,0),-.3,.92,'#3a6aa0')
    q=m.luz('SPOT',(-3.2,-3.,8.),(-1.7,.3,1.),1300,'#ffc27a',.5);q.visible_glossy=False;luzf((3.2,-3.4,7),(1.8,.3,1.5),420,'#e4efff',2.6);luzf((-5,-5,3.5),(-1.6,0,2),120,AZ,2.)
def e_creyo(t,d,lado=-1):   # ella mira la puerta / el mira el reloj: cada uno en su mitad
    k=t/d;e=S(0,1,k);mitades(t);u=S(.5,1.3,t)
    if lado<0:g1=lp(math.pi*.72,.30,u);ella('serio' if u<.3 else 'triste',pos=(-1.35,.2,0),giro=g1,t=t,mira=(lp(.4,0,u),lp(.3,-.8,u)),inclina=.13*u,cierra=max(0,1-abs(t-.9)/.13,1-abs(t-1.7)/.1),brazos=BR());m.muchacho('triste',pos=(1.35,.2,0),giro=-.3,t=t,inclina=.1,mira=(0,-.7),brazos=BR());cam((lp(-2.9,-1.5,e),lp(-6.6,-5.6,e),lp(1.9,2.3,e)),(lp(-1.9,-1.45,e),.8,lp(2.5,2.4,e)),(-1.35,0,2.4),3.,37,lp(-.03,.01,k))
    else:g1=lp(math.pi*1.25,2*math.pi-.30,u);ella('triste',pos=(-1.35,.2,0),giro=.3,t=t,inclina=.13,mira=(0,-.8),brazos=BR());m.muchacho('serio' if u<.3 else 'triste',pos=(1.35,.2,0),giro=g1,t=t,mira=(lp(-.4,0,u),lp(.5,-.8,u)),inclina=.13*u,cierra=max(0,1-abs(t-.9)/.13,1-abs(t-1.7)/.1),brazos=BR());cam((lp(-1.5,1.9,S(0,.38,k)),lp(-5.6,-5.9,e),lp(2.3,2.2,e)),(lp(-1.45,1.5,S(0,.38,k)),.8,lp(2.4,2.45,e)),(1.35,0,2.4),3.,37,lp(.02,-.015,k))
    return .55,.3
def e_elcreyo(t,d):return e_creyo(t,d,1)
def e_ninguno(t,d):   # los dos tienen la pregunta; ninguno la manda
    k=t/d;e=S(0,1,k);mitades(t);b=S(.05,.35,t)*(1-S(.85,1.12,t));AR=lambda s:{-1:[(-.44,0,1.58),(-.80,-.40,1.50),(-.26,-.74,1.50)],1:[(.44,0,1.58),(.80,-.40,1.50),(.26,-.74,1.50)]}
    ella('triste',pos=(-1.35,.2,0),giro=.16,t=t,inclina=.10,mira=(0,-.75),cierra=S(1.0,1.2,t),brazos=AR(1));m.muchacho('triste',pos=(1.35,.2,0),giro=-.16,t=t,inclina=.10,mira=(0,-.75),cierra=S(1.05,1.25,t),brazos=AR(1))
    for s in(-1,1):
        viejo((s*1.35-s*.12,-.62,1.66),(.35,0,math.pi+s*.16),.30,t,on=0.,cabl=False)
        if b>.02:U=vacio('pg',None,(s*1.38,-.5,4.10+.05*math.sin(t*3+s)),(0,0,0));U.scale=(b,)*3;placa('pb',1.9,.74,.06,.28,panta('pgb','#ffffff',1.1),U,bis=.01);p.texto('¿por qué?',(0,-.06,0),.34,'#1b2030',emi=.1,padre=U);m.bola('pc',(-s*.25,0,-.52),(.12,.04,.12),panta('pgb','#ffffff',1.1),U,nu=14,nv=10)
    cam((lp(.5,0,S(0,.6,k)),lp(-7.6,-9.8,e),lp(2.3,2.7,e)),(lp(.3,0,S(0,.6,k)),.8,lp(2.6,2.95,e)),(0,0,2.4),4.,37,lp(-.015,0,k));return .55,.3
def muro(t,cae=lambda i:1.,rompe=0.,brilla=0.):   # seis años: seis bloques de piedra entre los dos
    pi=m.mat('bloq','#8c93ac',.85,bump=(3,.9,'ruido'));pi2=m.mat('bloq2','#767d98',.85,bump=(3,.9,'ruido'));ra=random.Random(4)
    for i in range(6):
        u=cae(i)
        if u<=0:continue
        fila,c=divmod(i,2) if 0 else (i,0);z=.52+1.0*i;dr=rompe;vx,vy,w=ra.uniform(-2.4,2.4),ra.uniform(-3.2,-.8),ra.uniform(-2,2);P=(vx*dr,vy*dr*.6,max(.5,z+lp(7,0,min(1,u))**1 *(u<1)+(1.5*dr-5.5*dr*dr)*(i>0)));V=vacio('blq',None,P,(w*dr,w*.6*dr,.05*(-1)**i+w*.5*dr));placa('bl',1.7,.96,1.5,.06,pi if i%2 else pi2,V,(0,0,0),bis=.06);p.texto('AÑO %d'%(i+1),(0,-.79,0),.34,'#ffe2a8',emi=.5,padre=V)
def base_muro(t,f=1.):
    m.cielo([(-1,'#1a2140'),(0,'#5a5a92'),(.15,'#3e4880'),(1,'#141c44')],.75*f);estrellas(300,5);caja('sue',(0,2,-.06),(60,40,.12),m.mat('sueln','#4a5480',.8,bump=(1.2,.6,'ruido')));luzf((-4,-6,7),(-1,0,2),620,'#ffd6a8',2.6);luzf((5,-5,6),(1,0,2),420,'#a8c0ff',2.6);luzf((0,5,6),(0,0,3),300,'#c0a8ff',2.)
def e_seis(t,d):   # cae un año tras otro; el mensaje choca y no pasa
    k=t/d;e=S(0,1,k);base_muro(t);T=lambda i:.10+i*.235;muro(t,lambda i:max(0,min(1,(t-T(i)+.16)/.16)));g=sum(math.exp(-max(0,t-T(i))*9)*(t>=T(i)) for i in range(6))*.05;ella('triste',pos=(-2.0,0,g),giro=lp(.5,-.35,S(.2,1.2,t)),t=t,inclina=.08,mira=(0,-.5),cierra=max(0,1-abs(t-1.0)/.12),brazos=BR());m.muchacho('triste',pos=(2.0,0,g),giro=lp(-.5,.35,S(.2,1.2,t)),t=t,inclina=.08,mira=(0,-.5),cierra=max(0,1-abs(t-1.3)/.12),brazos=BR())
    q=S(1.75,2.25,t);r=S(2.25,3.1,t)
    if t>1.6:
        x=lp(-2.3,-1.35,q) if t<2.25 else lp(-1.35,-1.7,r);z=lp(4.9,4.3,q) if t<2.25 else lp(4.3,.45,r**2);U=vacio('ms',None,(x,-.95,z),(0,.5*r*2,0));U.scale=(S(1.6,1.78,t)*1.28,)*3;placa('mb',1.7,.52,.06,.22,panta('msb','#ffffff',1.3*(1-.6*r)),U,bis=.01);p.texto('ya estoy afuera',(0,-.06,0),.200,'#1b2030',emi=.1,padre=U);l=luzf((x,-1.6,z),(0,0,2),60*(1-.8*r),'#eaf4ff',.5)
    cam((lp(-1.6,.3,e),lp(-9.8,-11.4,e)+.3*g,lp(1.5,2.6,e)+.6*g),(lp(-.3,0,e),0,lp(2.3,3.0,e)),(0,-.6,2.5),4.,36,lp(-.035,.015,k));return .55,.25
def e_tuyo(t,d):   # te mira a ti
    k=t/d;e=S(0,1,k);cuarto(t);noche_fuera(t,False);quita('cama','almohada');caja('esc',(0,-.55,1.08),(5.4,2.0,.10),m.mat('maderac','#8a5236',.4,coat=.35,bump=(4,.35,'ruido')),bis=.03);u=S(.35,.65,t);m.muchacho('triste' if t<1.3 else 'serio',pos=(0,.62,-.30),giro=.04,t=t,mira=(0,lp(-.85,.05,u)),inclina=lp(.14,.03,u),ladea=.05*math.sin(t*.9),cierra=max(0,1-abs(t-.5)/.12,1-abs(t-2.0)/.10),brazos={-1:[(-.44,0,1.58),(-.84,-.50,1.55),(-.34,-.98,1.55)],1:[(.44,0,1.58),(.84,-.50,1.55),(.34,-.98,1.55)]});viejo((0,-1.12,1.50),(.42,0,math.pi),.36,t,on=0.,cabl=False);luzf((0,-.94,1.66),(0,.3,2.4),26,'#cfe6ff',.4);luzf((-2.6,-3.6,4.2),(0,0,2),170,'#ffc98a',2.);luzf((3.2,-3.,3.),(0,0,2),60,AZ,2.);colgante(170,mece=.02*math.sin(t*2));cam((lp(.9,-.15,e),lp(-5.6,-4.1,e),lp(2.5,2.35,e)),(0,.2,lp(2.15,2.22,e)),(0,.1,2.3),2.8,37,lp(.025,-.01,k));return .5,.3
def e_pregunta(t,d):   # una pregunta que pega en el muro y lo tumba
    k=t/d;e=S(0,1,k);base_muro(t);im=.62;ro=max(0,t-im);muro(t,rompe=min(1.15,ro*1.25));ella('triste' if ro<.35 else 'susto',pos=(-2.0,0,0),giro=.5,t=t,mira=(.6,.3),brazos=BR());m.muchacho('serio',pos=(2.0,0,0),giro=-.5,t=t,mira=(-.6,.3),brazos={-1:[(-.44,0,1.58),(-.82,-.30,1.75),(-.95,-.55,2.15)],1:LADO(1)});q=S(.05,im,t);x=lp(1.5,0,q);z=lp(3.2,3.6,q);s=lp(.5,2.5,S(.05,im+.25,t));U=vacio('pr',None,(x*(1-S(im,im+.2,t)),-1.35,z),(0,0,.0));U.scale=(s,)*3;p.texto('?',(0,0,0),1.25,'#ffd26a',emi=4.5,padre=U,ex=.10);luzf((x,-2.4,z),(0,1,z-1),420*q,'#ffd28a',1.2)
    cam((lp(1.2,-.5,e),lp(-10.8,-9.6,e),lp(2.2,2.7,e)),(0,0,lp(2.9,3.1,e)),(0,-1,3.2),4.,36,lp(.02,-.01,k)+.01*math.sin(t*60)*math.exp(-ro*8)*(ro>0));return .6,.3
def e_contesta(t,d):   # ¿tu le contestarias? el dedo escribe
    k=t/d;e=S(0,1,k);m.cielo([(-1,'#141a30'),(0,'#3a3a66'),(.3,'#1c2450'),(1,'#0c1230')],.5);ra=random.Random(3)
    for i in range(30):m.bola('bk',(ra.uniform(-5,5),7+ra.random()*4,ra.uniform(-4,6)),ra.uniform(.08,.22),m.mat('bok%d'%(i%3),('#ffb45a','#ff8a6a','#8ab4ff')[i%3],emi=2.4),None,nu=12,nv=8)
    tx='¿sigues ahí?';n=int(max(0,min(len(tx),(t-.75)/.115)));viejo((0,0,.15),(-.04,0,lp(-.14,.10,e)),1.3,t,'chat',1.,1.,txt=tx[:n],cabl=False);h=m.mat('piel','#f0b48a',.42,sss=.25,coat=.12);m.bola('ded',(-.88,-.10,-.55),(.20,.22,.30),h,None,nu=28,nv=18);m.tubo('man',[(-.95,.05,-.7),(-1.5,.2,-1.95)],.26,m.mat('sueter','#2f6fc0',.85,bump=(16,.4,'tejido')),None,res=4)
    to=max(0,math.sin((t-.75)*TAU/.23)) if .75<t<.75+.115*len(tx) else 0;X=lp(.55,.30,S(.3,.7,t))+.12*math.sin(t*5)*(.75<t<2.1);m.tubo('dd',[(X,-.42-.10*(1-to),-1.02),(X+.25,-.55,-1.35),(X+.75,-.5,-2.2)],.17,h,None,R=[.9,1,1.25],res=5);m.bola('dp',(X,-.42-.10*(1-to),-1.02),.155,h,None,nu=24,nv=16);luzf((-3,-4,3),(0,0,0),140,'#ffc98a',2.);luzf((3,-3,1),(0,0,0),50,AZ,2.);cam((lp(-.45,.2,e),lp(-4.5,-3.8,e),lp(.5,.05,e)),(0,0,lp(.20,-.06,e)),(0,-.1,.0),3.4,39,lp(-.03,.02,k));return .4,.3
def e_final(t,d):   # lo manda; y alla, despues de seis años, alguien escribe
    k=t/d;e=S(0,1,k);m.cielo([(-1,'#141a30'),(0,'#3a3a66'),(.3,'#1c2450'),(1,'#0c1230')],.5);ra=random.Random(3)
    for i in range(30):m.bola('bk',(ra.uniform(-5,5),7+ra.random()*4,ra.uniform(-4,6)),ra.uniform(.08,.22),m.mat('bok%d'%(i%3),('#ffb45a','#ff8a6a','#8ab4ff')[i%3],emi=2.4),None,nu=12,nv=8)
    viejo((0,0,.15),(-.04,0,lp(.10,-.06,e)),1.3,t,'chat',1.,1.,sent=S(.02,.25,t) or .01,puntos=t>.80,cabl=False);h=m.mat('piel','#f0b48a',.42,sss=.25,coat=.12)
    for s,z in((-1,-.55),(1,-.62)):m.bola('ded',(s*.86,-.10,z),(.20,.22,.30),h,None,nu=28,nv=18);m.tubo('man',[(s*.95,.05,z-.15),(s*1.5,.2,z-1.4)],.26,m.mat('sueter','#2f6fc0',.85,bump=(16,.4,'tejido')),None,res=4)
    luzf((-3,-4,3),(0,0,0),140,'#ffc98a',2.);luzf((3,-3,1),(0,0,0),50,AZ,2.);cam((lp(.2,-.1,e),lp(-3.9,-3.5,e),lp(.15,.3,e)),(0,0,lp(.02,.16,e)),(0,-.1,.0),3.4,39,lp(.02,-.01,k));return .4,.3
FPS=24;J={}
ESC=[(e_cajon,0),(e_carga,2.28),(e_lee,5.56),(e_ella,7.16),(e_juntos,8.28),(e_terminal,10.68),(e_bus,13.08),(e_no,16.68),(e_afuera,18.52),(e_maleta,20.6),(e_puerta,21.88),(e_cuadras,23.72),(e_creyo,27.88),(e_elcreyo,30.04),(e_ninguno,32.2),(e_seis,33.72),(e_tuyo,37.32),(e_pregunta,39.96),(e_contesta,41.48),(e_final,44.2)];FINV=46.25
if os.path.exists(os.path.join(AQ,'mensaje_tiempos.json')):J=json.load(open(os.path.join(AQ,'mensaje_tiempos.json')));ESC=[(f,a) for (f,_),a in zip(ESC,J['esc'])];FINV=J['fin']
exec(FILMA)
