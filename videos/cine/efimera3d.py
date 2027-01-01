"""«Hoy te toco nacer siendo...» (short de 49 s, 3D): una efimera tiene cinco minutos de vida adulta.
blender -b --python efimera3d.py -- salida ancho muestras [gpu] segundos|a-b"""
import os;_b=os.path.join(os.path.dirname(os.path.abspath(__file__)),'base_corto.py');exec(open(_b,encoding='utf-8').read())
import numpy as np
_q=open(os.path.join(AQ,'silla3d.py'),encoding='utf-8').read();exec(_q[_q.index('LADO=lambda'):_q.index('def mama')]);exec(_q[_q.index('_MOL={}'):_q.index('POSES=dict')])
TAU=2*math.pi;PELO='#4a2a1c';SU=('#b8283c','#a02034')
def ala_mat():
    a=m.mat('alam','#bfe6ff',.16,coat=.6,emi=.22);a.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.34;return a
def alas(n,R,t,f=5.5,amp=.55,base=.62,k=1.,des=0.,c=None):   # alas de tul con nervaduras; base: cuanto se abren desde arriba
    ma=ala_mat();ve=m.mat('vena','#e8f6ff',.4,emi=.55)
    for s in(-1,1):
        for q,(L,W,dy,da) in enumerate(((2.55,1.15,.05,0),(1.25,.80,.30,.34))):
            a=base+da+amp*math.sin(TAU*f*t+des-.5*q);P=lambda u,v:(s*(.16+L*u*math.sin(a)),.22+dy+(v-.16)*W*math.sin(math.pi*min(1,(u*.86+.10))**.9)*1.05+.30*u*L*.35,1.52+L*u*math.cos(a)+.05*math.sin(u*5+v*4));nu,nv=14,8
            V=[P(i/nu,j/nv) for j in range(nv+1) for i in range(nu+1)];m.malla(n+'_ala',V,[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)],ma,R)
            for v in((0,.25,.5,.75,1.) if q==0 else (0,.5,1.)):m.tubo(n+'_vena',[P(u,v) for u in(0,.25,.5,.75,1.)],.013 if v else .024,ve,R,res=2)
            for u in((.3,.5,.7,.88) if q==0 else (.5,.8)):m.tubo(n+'_vena',[P(u,v) for v in(0,.5,1)],.007,ve,R,res=1)
def panza(n,R,c1,c2,t=0,sube=0.,colas=True):
    pts=[(0,.06,1.14),(0,.40,.88),(0,.92,.76+.10*sube),(0,1.45,.86+.35*sube),(0,1.95,1.10+.7*sube)];ma=m.mat('pan'+c1,c1,.45,coat=.35);mb=m.mat('pan'+c2,c2,.45,coat=.35);m.tubo(n+'_pan',pts,.30,ma,R,R=[1.05,.98,.80,.60,.32])
    for i in range(1,9):
        u=i/9*4;j=min(3,int(u));g=u-j;a=Vector(pts[j]);b=Vector(pts[j+1]);q=a.lerp(b,g);r=.30*np.interp(u,[0,1,2,3,4],[1.05,.98,.80,.60,.32])+.012;o=m.bola(n+'_ban',(0,0,0),(r,.045,r),mb,R,nu=28,nv=12);o.location=q;o.rotation_euler=((b-a).to_track_quat('Y','Z').to_euler().x,0,0)
    if colas:
        cm=m.mat('cola','#f4ecd8',.5,emi=.15);e=pts[-1]
        for s in(-1,0,1):m.tubo(n+'_col',[e,(s*.18,e[1]+.6,e[2]+.28+.05*math.sin(t*3+s)),(s*.42+.05*math.sin(t*2.3+s),e[1]+1.35,e[2]+.55+.10*math.sin(t*3+s)),(s*.72+.08*math.sin(t*2.3+s),e[1]+2.1,e[2]+.62+.16*math.sin(t*3+s+.5))],.022,cm,R,R=[1.3,1,.7,.3],res=3)
def efi(gesto='feliz',n='ef',ella=True,t=0,ale=(5.5,.55,.62),boca=True,alitas=True,sube=0.,pos=(0,0,0),giro=0,k=1.,cuelga=True,colas=True,inc=0.,**q):   # nuestra efimera: la misma cara, con alas, antenas y tres colas
    if ella:R=m.muchacho(gesto,n=n,pelo=PELO,sueter=SU,bufanda=False,pos=pos,giro=giro,t=t,**q);p.melena(n,PELO,.72,.10);quita(n+'_mecha')
    else:R=m.muchacho(gesto,n=n,pos=pos,giro=giro,t=t,**q)
    quita(n+'_pierna',n+'_zap',n+'_cuerpo');R.scale=(k,)*3;R.rotation_euler=(inc,0,giro);a,b=SU if ella else('#2f6fc0','#2459a4');m.esfera(n+'_tor',lambda x,y,z:(x*.43,y*.35,1.36+z*.44),m.mat('sueter'+a,a,.85,sheen=.5,bump=(26,.35,'tejido')),R,48,32);panza(n,R,'#c9a070' if ella else '#9a8a6a','#8a5a3a' if ella else '#5a4a3a',t,sube,colas);pa=m.mat('patita','#5a3a2a',.5);K=OB(n+'_cab')
    if cuelga:
        for s in(-1,1):
            for i,y in enumerate((.05,.30)):m.tubo(n+'_pat',[(s*.30,y,1.14),(s*.66,y+.12,.92+.05*math.sin(t*6+i+s)),(s*.60,y+.16,.42+.06*math.sin(t*6+i*2+s))],.036,pa,R,res=2)
    for s in(-1,1):w=.05*math.sin(t*4+s);m.tubo(n+'_ant',[(s*.20,-.28,3.20),(s*.34+w,-.52,3.62),(s*.52+w,-.80,3.80)],.024,pa,K,res=3);m.bola(n+'_anb',(s*.52+w,-.80,3.80),.062,m.mat('antb','#ffd23a',.4,emi=.8),K,nu=16,nv=12)
    if not boca:quita(n+'_boca')
    if alitas:alas(n,R,t,*ale)
    return R
def bicho(P,k,giro=0,t=0,ale=(9.,.5,.5),inc=0.):   # una efimera de verdad, sin cara nuestra
    R=vacio('bi',None,P,(inc,0,giro));R.scale=(k,)*3;ma=m.mat('bich','#b08858',.45,coat=.4);m.esfera('bi_t',lambda x,y,z:(x*.34,y*.46,1.36+z*.36),ma,R,36,24);m.bola('bi_c',(0,-.56,1.46),(.26,.24,.24),m.mat('bichc','#8f6a48',.4,coat=.4),R)
    for s in(-1,1):
        m.bola('bi_o',(s*.20,-.64,1.56),(.15,.15,.16),m.mat('bicho_o','#2a1a14',.08,coat=1),R);m.tubo('bi_a',[(s*.10,-.74,1.62),(s*.22,-1.0,1.78)],.014,ma,R,res=1)
        for y0,y1 in((-.35,-.95),(-.05,-.1),(.15,.7)):m.tubo('bi_p',[(s*.26,y0,1.2),(s*.72,(y0+y1)/2,1.02),(s*.62,y1,.44)],.026,ma,R,res=2)
    panza('bi',R,'#c9b088','#7a5a3c',t,.15);alas('bi',R,t,*ale);return R
# ---------- lugares
def agua(t,c='#0b2c48',x=34,y0=-16,y1=70,z=0.,an=(),r=.07):
    nx,ny=90,110;V=[]
    for j in range(ny+1):
        for i in range(nx+1):
            X=(i/nx*2-1)*x;Y=y0+(y1-y0)*(j/ny)**1.5;h=.035*math.sin(X*1.3+t*1.6)+.03*math.sin(Y*1.1-t*1.3+X*.4)
            for(ax,ay,t0,am) in an:
                d=math.hypot(X-ax,Y-ay);s=t-t0
                if s>0:h+=am*math.exp(-s*.9)*math.sin(d*5.5-s*11)*math.exp(-((d-s*1.9)/.9)**2)
            V.append((X,Y,z+h))
    return m.malla('agua_',V,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],m.mat('aguan'+c,c,r,coat=.6,bump=(1.5,.22,'ruido')))
def juncos(x0,x1,y0,y1,n,t=0,sem=1,c='#2f5a3a',al=(1.6,3.6)):
    ra=random.Random(sem)
    for i in range(n):
        x,y,h=ra.uniform(x0,x1),ra.uniform(y0,y1),ra.uniform(*al);b=ra.uniform(-.5,.5)+.07*math.sin(t*1.4+x);m.tubo('jun',[(x,y,-.3),(x+b*.25,y,h*.5),(x+b,y+.1,h)],.045,m.mat('junco'+c,c,.6),None,R=[1.3,1,.25],res=3)
        if i%3==0:m.bola('espad',(x+b*.9,y+.08,h*.93),(.085,.085,.30),m.mat('espadana','#6a4028',.9),None,nu=18,nv=14)
def rionoche(t,lx=-10,lz=34,an=(),e=1.9,lejos=True):
    noche2(e,lx,lz,.95,ly=130);agua(t,an=an);co=m.mat('orillan','#14243a',.95)
    if lejos:
        ra=random.Random(8);m.esfera('ori',lambda x,y,z:(x*46,64+y*8,-.4+max(0,z)*2.2),co,None,40,16)
        for i in range(26):x=-34+i*2.7+ra.uniform(-.8,.8);arbolito(x,60+ra.uniform(-3,3),.4,ra.uniform(1.6,3.0),'#1d3a3a',i,'#1a2434')
def luzcara(p_,a,e=170,c='#ffd9b0',ta=1.3):l=m.luz('AREA',p_,a,e,c,ta);l.visible_glossy=False;return l
def num(n,t,P,k=1.,c='#ffd23a'):o=p.texto(str(n),P,2.9*k*(1+.45*math.exp(-t*8)),c,emi=1.9,ex=.10);return o
def gotas(t,P,n=46,sem=2,v=5.2):   # salpicadura
    ra=random.Random(sem);ma=m.mat('gotaa','#cfeaff',.05,coat=1,emi=.25)
    for i in range(n):
        a=ra.random()*TAU;s=ra.uniform(.5,1.)*v;e=ra.uniform(.9,1.35);z=P[2]+s*math.sin(e)*t-4.9*t*t
        if z>P[2]-.05 and t>0:r=ra.uniform(.03,.10);m.bola('go',(P[0]+s*math.cos(e)*math.cos(a)*t*1.3,P[1]+s*math.cos(e)*math.sin(a)*t*1.3,z),(r,r,r*1.3),ma,None,nu=10,nv=8)
def fondo_rio(t,c1='#0e4a5a',c2='#2f9aa0',luz_=1.,sem=2):   # bajo el agua, sobre la arena
    m.cielo([(-1,'#06222e'),(-.05,c1),(.15,c1),(.55,c2),(1,'#bff0e8')],.75*luz_);V=[];nx,ny=70,60;g=lambda X,Y:.10*math.sin(X*1.1+.5*math.sin(Y*.8))+.06*math.sin(Y*1.9)+.5*S(6,16,Y)
    for j in range(ny+1):
        for i in range(nx+1):X=-16+32*i/nx;Y=-8+26*j/ny;V.append((X,Y,g(X,Y)))
    m.malla('arena',V,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],m.mat('arenam','#c9a878',.95,bump=(7,.8,'ruido')))
    for i,(x,y,r) in enumerate(((-4.2,3.4,1.3),(4.6,4.2,1.7),(-2.6,7.5,1.0),(6.5,8.5,1.5),(1.8,9.5,.9))):m.roca('pi',(x,y,.1),r,i+3,'#5a6a6a',.75)
    ra=random.Random(sem);al=m.mat('alga','#3f8a4a',.7)
    for i in range(22):x=ra.choice((-1,1))*ra.uniform(2.2,7);y=ra.uniform(1.5,9);h=ra.uniform(1.2,3.6);w=.35*math.sin(t*1.2+x+y);m.tubo('alg',[(x,y,0),(x+w*.4,y,h*.35),(x-w*.5,y,h*.7),(x+w,y,h)],.09,al,None,R=[1.2,1,.8,.15],res=4)
    for i in range(7):   # rayos de luz
        x=-5+i*1.9+.5*math.sin(t*.5+i*2);a=m.mat('rayol%d'%(i%2),'#dffff4',1,emi=1.1);a.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=(.035,.055)[i%2];m.malla('rl',[(x,6,-.2),(x+.9,6,-.2),(x+3.0,6,12),(x+2.5,6,12)],[(0,1,2,3)],a,suave=False).visible_shadow=False
    b=m.mat('burb','#e8ffff',.05,coat=1);b.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.35
    for i in range(16):x,y=ra.uniform(-3.5,3.5),ra.uniform(-1,5);z=(ra.uniform(0,7)+t*ra.uniform(.5,1.1))%7;m.bola('bu',(x+.1*math.sin(t*3+i),y,z),ra.uniform(.04,.11),b,None,nu=14,nv=10)
def montoncito(x,y,r,h):m.esfera('mon',lambda a,b,c:(x+a*r,y+b*r*.9,-.15+max(0,c)*h*(1+.06*math.sin(a*9+b*7))),m.mat('arenam','#c9a878'),None,48,24)
def panta(n,c,e):   # superficie que solo brilla (no refleja la luz de al lado)
    a=m.mat(n,c,.5,emi=e);i=a.node_tree.nodes['Principled BSDF'].inputs;i['Base Color'].default_value=(0,0,0,1);i['Specular IOR Level'].default_value=.15;return a
def chat(P,rot,k,t,sale=0.,escribe=False,on=1.):   # telefono con la conversacion
    V=vacio('chg',None,P,rot);V.scale=(k,)*3;placa('mc',1.16,2.20,.14,.16,m.mat('mcarc','#1c1e2c',.25,coat=.8),V,bis=.03);placa('mp',1.06,2.10,.02,.12,panta('mpch','#dfe7f0',.62*on),V,(0,-.075,0),bis=.005);placa('ba',1.06,.28,.02,.06,panta('barra','#2f6fc0',.9),V,(0,-.088,.90),bis=.005);T=lambda s,P_,ta,c,e=0:p.texto(s,P_,ta,c,emi=e,padre=V)
    m.bola('av',(-.38,-.11,.90),(.095,.012,.095),m.mat('avc','#f0b48a',.5,emi=.3),V,nu=24,nv=14);m.bola('av2',(-.38,-.118,.945),(.100,.012,.062),m.mat('pelo#2b1826','#2b1826'),V,nu=24,nv=14);T('Él',(-.18,-.105,.90),.12,'#ffffff',.6)
    placa('b1',.74,.46,.02,.10,panta('burbuja1','#ffffff',1.0),V,(-.12,-.092,.42),bis=.005);T('hola, ¿cómo\nhas estado?',(-.12,-.108,.43),.098,'#1b2030');T('hace 3 semanas',(-.16,-.100,.12),.062,'#6a7488')
    if sale>0:
        z=lp(-.75,-.20,S(0,1,sale));q=placa('b2',.72,.34,.02,.10,panta('burbuja2','#2fb860',.9),V,(.12,-.094,z),bis=.005);T('¿nos vemos? :)',(.12,-.110,z),.086,'#ffffff',.5)
    else:
        placa('b3',.94,.22,.02,.10,panta('caja3','#ffffff',1.0),V,(0,-.092,-.84),bis=.005)
        if escribe and math.sin(t*9)>-.2:caja('cur',(-.38,-.108,-.84),(.014,.006,.12),m.mat('cursor','#2f6fc0',.5,emi=.6),V,bis=0)
    l=m.luz('AREA',(0,0,0),(0,-1,0),24*on*k*k,'#dbe8ff',.9*k);l.parent=V;l.location=(0,-.2,0);l.rotation_euler=(math.pi/2,0,0);l.visible_camera=False;l.visible_glossy=False;return V
def chica(gesto='serio',n='el',**q):R=m.muchacho(gesto,n=n,pelo=PELO,sueter=SU,bufanda=False,**q);p.melena(n,PELO,.72,.10);quita(n+'_mecha');return R
def luzf(*a):l=m.luz('AREA',*a);l.visible_glossy=False;return l
# ---------- escenas
NOM=('GATO','PULPO','NUBE','ÁGUILA','ROCA','EFÍMERA','REY','SAPO')
def e_ruleta(t,d):   # gira la ruleta
    k=t/d;e=S(0,1,k);m.cielo([(-1,'#1a0f2e'),(0,'#4a2466'),(.2,'#2c1a52'),(.6,'#160f34'),(1,'#0a0820')],.9);ra=random.Random(5)
    for i in range(44):x,z=ra.uniform(-9,9),ra.uniform(-1,11);m.bola('bk',(x,11+ra.random()*4,z),ra.uniform(.10,.26),m.mat('bok%d'%(i%4),('#ffb45a','#ff6a8a','#7ab8ff','#ffe28a')[i%4],emi=3.4),None,nu=12,nv=8)
    pi=m.mat('tarima','#5a2f6a',.3,coat=.5);m.bola('tar',(0,1,-.3),(7,6,.30),pi,None,nu=80,nv=20);N=len(NOM);T=min(d-.35,2.95);u=min(1,t/T);fin=-(NOM.index('EFÍMERA'))*TAU/N;th=fin-TAU*3.1*(1-u)**2.6;V=vacio('rue',None,(.15,1.6,3.55),(0,0,0));W=vacio('rug',V,(0,0,0),(0,0,0));W.rotation_euler=(0,th,0);RR=2.55
    for i,nm in enumerate(NOM):   # el pedazo i queda arriba cuando th=-i*paso
        a=i*TAU/N;c=('#e04a4a','#f2b53a','#3a9ad0','#46b06a','#8a5ac0','#ff7a3a','#d85a9a','#4a6ad0')[i];P=[(0,0,0)]+[(RR*math.sin(a+TAU/N*(j/10-.5)),0,RR*math.cos(a+TAU/N*(j/10-.5))) for j in range(11)];m.malla('gajo',P+[(x,.22,z) for x,y,z in P],[(0,j,j+1) for j in range(1,11)]+[(j,j+12,j+13,j+1) for j in range(1,11)],m.mat('gaj'+c,c,.35,coat=.6,emi=.30*(nm=='EFÍMERA')*S(T,T+.25,t)*(1+.6*math.sin(t*14))),W,suave=False);p.texto(nm,(1.92*math.sin(a),-.03,1.92*math.cos(a)),.30 if len(nm)<7 else .28,'#ffffff',emi=.6,rot=(math.pi/2,a,0),padre=W)
    m.tubo('aroo',[(RR*1.03*math.cos(i*TAU/48),.05,RR*1.03*math.sin(i*TAU/48)) for i in range(49)],.13,m.mat('oro','#e0a030',.22,metal=1),V,res=3);m.bola('eje',(0,-.10,0),(.34,.20,.34),m.mat('oro','#e0a030'),V)
    for i in range(20):a=i*TAU/20;on=(i+int(t*9))%2;m.bola('foq',(RR*1.03*math.cos(a),-.11,RR*1.03*math.sin(a)),.075,m.mat('foqq%d'%on,'#fff0c0',emi=(.6,9)[on]),V,nu=14,nv=10)
    m.malla('flecha',[(-.26,-.16,RR+.50),(.26,-.16,RR+.50),(0,-.16,RR-.22),(-.26,.05,RR+.50),(.26,.05,RR+.50),(0,.05,RR-.22)],[(0,1,2),(3,5,4),(0,3,4,1),(1,4,5,2),(2,5,3,0)],m.mat('flech','#f4f0e8',.3,coat=.6),V,suave=False)
    for s in(-1,1):m.tubo('pata',[(s*.4,2.0,3.4),(s*1.5,2.3,0)],.12,m.mat('oro','#e0a030'),None)
    h=S(0,.45,t);chica('susto' if t>T else 'feliz',pos=(-1.15,-.75,0),giro=math.pi-.75,t=t,inclina=-.10,mira=(.3,.7),brazos={-1:LADO(-1,1.0),1:[(.44,0,1.58),(.80,-.30,lp(2.2,1.7,h)),(.85,-.85,lp(2.9,1.35,h))]});luzf((-4,-6,8),(0,1,3),900,'#ffe6c8',2.6);luzf((4.5,-3,3),(0,0,2),220,'#9a8aff',2.4)
    cam((lp(-2.6,.5,e),lp(-10.2,-7.6,e),lp(1.5,3.3,e)),(lp(-.2,.1,e),1.2,lp(2.9,3.6,e)),(0,1.3,3.4),4.5,lp(33,40,e),lp(-.05,.015,k));return .55,.3
def e_soy(t,d):   # una efimera
    k=t/d;e=S(0,1,k);rionoche(t,-7,26);juncos(-7,-3,5,11,14,t);juncos(3.4,7,6,12,12,t,2);z=1.0+.10*math.sin(t*5);w=S(0,.45,t);efi('susto',t=t,pos=(0,0,z),giro=-.55,ale=(5.5,.20+.3*w,lp(1.5,.60,w)),mira=(lp(-.8,.3,S(.5,.8,t)),lp(-.3,.1,S(.5,.8,t))),brazos={-1:LADO(-1,1.55,.95,-.3),1:LADO(1,1.55,.95,-.3)});luzcara((-3.2,-5,5),(0,0,3),330);luzf((3,4,5),(0,0,2.6),420,'#8fc0ff',2.)
    cam((lp(-1.9,1.1,e),lp(-8.2,-7.0,e),lp(2.1,2.9,e)),(.15,.3,lp(2.9,3.1,e)),(0,-.2,3),3.,36,lp(-.05,.02,k));return .7,.45
def fresa(P,k=1.):
    V=vacio('fre',None,P,(.1,.15,0));V.scale=(k,)*3;r=m.mat('fresa','#e0243a',.25,coat=.8,sss=.1);f=lambda z:.95*math.sqrt(max(0,1-z*z))*(1+.38*z);m.esfera('fr',lambda x,y,z:(x*(.72+.24*z),y*(.72+.24*z),z*.92),r,V,56,40);se=m.mat('semilla','#ffe08a',.5)
    for i in range(70):
        z=1-2*(i+.5)/70;a=i*2.39996;q=math.sqrt(1-z*z);w=.72+.24*z;m.bola('se',(q*math.cos(a)*w*1.01,q*math.sin(a)*w*1.01,z*.93),(.022,.022,.034),se,V,nu=8,nv=6)
    for i in range(7):a=i*TAU/7;m.tubo('hoj',[(0,0,.92),(.30*math.cos(a),.30*math.sin(a),1.02),(.62*math.cos(a),.62*math.sin(a),.84)],.10,m.mat('hojaf','#3f9a44',.6),V,R=[1,1.3,.2],res=3)
    m.tubo('hoj',[(0,0,.95),(.05,0,1.25),(.16,0,1.5)],.05,m.mat('hojaf','#3f9a44'),V,res=3);return V
def e_boca(t,d):   # no tiene boca: no puede comer
    k=t/d;e=S(0,1,k);rionoche(t,9,30);juncos(-8,-2.6,4,10,18,t,3);q=m.mat('hojag','#3f7a4a',.5,coat=.4,bump=(5,.3,'ruido'));m.esfera('hojap',lambda x,y,z:(x*4.2+.4,y*1.9+.3,.12*z+.55-.10*x*x),q,None,64,20);m.tubo('ner',[(-3.6,.3,.60),(0,.3,.70),(4.4,.3,.58)],.05,m.mat('nerv','#6aa86a',.5),None)
    h=S(.3,.9,t)*(1-S(1.9,2.4,t));s=S(1.7,2.2,t);efi('serio' if t<1.7 else 'triste',t=t,boca=False,pos=(-.55,.2,.05),giro=lp(.35,-.05,s),ale=(1.2,.06,.42),cuelga=False,mira=(lp(.8,-.1,s),lp(-.4,.1,s)),inclina=.06*h,cierra=max(0,1-abs(t-2.0)/.11),brazos={-1:[(-.44,0,1.58),(-.66,-.35,1.55),(lp(-.5,-.16,S(.2,.6,t)*(1-h)),-.62,lp(1.3,2.02,S(.2,.6,t)*(1-h)))],1:[(.44,0,1.58),(.80,-.30,1.45),(lp(.62,1.02,h),lp(-.3,-.52,h),lp(1.0,1.45,h))]})
    fresa((1.35,-.05,1.55),.92);luzcara((-3.0,-5.5,4.6),(0,0,2.2),300);luzf((3.5,3.5,5),(0,0,2.2),420,'#8fc0ff',2.)
    cam((lp(1.5,-.45,e),lp(-6.6,-4.5,e),lp(1.9,2.5,e)),(lp(.35,-.28,e),0,lp(1.95,2.42,e)),(-.5,-.3,2.4),2.4,40,lp(.03,-.015,k));return .6,.35
def e_cinco(t,d):   # cinco minutos en el reloj
    k=t/d;e=S(0,1,k);rionoche(t,-12,34);juncos(-7,-3.2,4,10,12,t,4);juncos(3.,7,4,10,14,t,5);V=vacio('rel',None,(.55,2.4,2.7+.05*math.sin(t*2)),(0,0,-.12));placa('rc',3.7,1.9,.5,.30,m.mat('relc','#20222e',.3,coat=.8),V,bis=.05);placa('rp',3.3,1.5,.05,.16,m.mat('relp','#1a0508',.3,coat=.6),V,(0,-.28,0),bis=.01);s=max(0,300-int(max(0,t-.30)*1.01+.001));on=1 if t<.30 else .55+.45*(1-((t-.30)%1))
    p.texto(f'{s//60}:{s%60:02d}',(0,-.33,0),1.28,'#ff3a3a',emi=round(2.6*on,1),padre=V);m.tubo('ant',[(-1.1,0,.9),(-1.5,0,1.7)],.05,m.mat('relc','#20222e'),V);m.tubo('ant',[(1.1,0,.9),(1.5,0,1.7)],.05,m.mat('relc','#20222e'),V)
    efi('susto',t=t,boca=False,pos=(-.98,-.1,.25+.10*math.sin(t*5)),giro=math.pi-.95,mira=(.4,.3),k=.76,brazos={-1:LADO(-1,1.9,.95,-.3),1:LADO(1,1.9,.95,-.3)});l=luzf((.4,1.6,2.7),(-1,-1,2.6),120*on,'#ff4a3a',1.6);l.visible_camera=False;l.visible_glossy=False;luzcara((-3.4,-5,5),(0,0,2.6),260);cam((lp(-.9,.4,e),lp(-8.0,-6.6,e),lp(1.9,2.5,e)),(-.22,.5,lp(2.55,2.6,e)),(.2,1.4,2.7),3.4,35,lp(-.03,.015,k));return .65,.4
def e_arena(t,d):   # un año enterrada en la arena del rio
    k=t/d;e=S(0,1,k);C4=(('#0e4a5a','#3fa8a4'),('#1a5a3a','#8fd06a'),('#4a3a2a','#e0a050'),('#1a3a6a','#9ac0e8'),('#0e4a5a','#3fa8a4'));g=min(3.999,max(0,(t-.35)/(d-1.0))*4);i=int(g);h=g-i;w=S(.55,1,h);mz=lambda a,b:'#'+''.join('%02x'%int(lp(int(a[j:j+2],16),int(b[j:j+2],16),w)) for j in(1,3,5));c1,c2=mz(C4[i][0],C4[i+1][0]),mz(C4[i][1],C4[i+1][1]);fondo_rio(t,c1,c2)
    ra=random.Random(9);ho=m.mat('hojaseca2','#e07a2a',.7)   # hojas y copos que pasan por arriba segun la estacion
    for q in range(14):
        x=((ra.uniform(-6,6)+t*2.2)%12)-6;z=ra.uniform(4.3,5.6);y=ra.uniform(2,6)
        if i==2:o=m.malla('hh',[(-.16,0,0),(0,.05,.22),(.16,0,0),(0,-.05,-.22)],[(0,1,2,3)],ho,suave=False,sol=.01);o.location=(x,y,z);o.rotation_euler=(t+q,t*.7+q,q)
        if i==3:m.bola('hi',(x,y,z+.4),(.30,.24,.07),m.mat('hielo','#eaf6ff',.1,coat=1),None,nu=12,nv=8)
    de=S(d-.75,d-.35,t);mo=.12*S(d-.6,d,t);R=chica('feliz' if de<.5 else 'susto',n='ef',pos=(0,0,-1.25+mo),giro=.10*math.sin(t*.9),t=t,ladea=.06*math.sin(t*1.1),cierra=1-de,brazos={-1:LADO(-1,1.45,.80,-.35),1:LADO(1,1.45,.80,-.35)});pa=m.mat('patita','#5a3a2a',.5)
    for s in(-1,1):m.tubo('ef_ant',[(s*.20,-.28,3.20),(s*.34,-.52,3.55),(s*.50+.06*math.sin(t*2+s),-.75,3.72)],.024,pa,OB('ef_cab'),res=3);m.bola('ef_anb',(s*.50+.06*math.sin(t*2+s),-.75,3.72),.062,m.mat('antb','#ffd23a',.4,emi=.8),OB('ef_cab'),nu=16,nv=12)
    montoncito(0,0,1.45,.62);montoncito(-1.1,.5,.9,.45);montoncito(1.2,.4,1.0,.5);m.luz('SUN',(3,-6,14),(0,0,0),2.2,c2,ang=.2);luzcara((-3,-5,4),(0,0,1.4),230,'#eafff4');luzf((2.5,4,4),(0,0,1.5),260,c2,2.);b=S(d-.7,d,t)
    cam((lp(1.7,-.3,e),lp(-7.6,-5.2,e),lp(2.9,1.7,e)),(0,.2,lp(1.9,1.38,e)),(0,-.3,1.4),2.8,38,lp(.04,-.02,k));return .6,.35
def e_sale(t,d):   # cinco: sale del agua, todavia de noche
    k=t/d;e=S(0,1,k);T=.62;s=t-T;rionoche(t,1.5,27,an=((0,0,T,.34),(0,0,T+.35,.22)),e=2.2);juncos(-7.5,-3.4,3,9,15,t,6);juncos(3.6,7.5,3,9,13,t,7);num(5,t,(-1.55,7.5,6.6),1.05);z=lp(-3.6,1.25,1-(1-min(1,max(0,s+.15)/.75))**2.4)+.08*math.sin(t*5)*S(1.2,1.8,t)
    w=S(.45,1.25,s);efi('susto' if s<1.1 else 'feliz',t=t,boca=False,pos=(0,0,z),giro=-.25,ale=(5.5,.45*w,lp(.12,.62,w)),mira=(lp(0,.3,S(1.3,1.6,s)),.5),brazos={-1:LADO(-1,lp(1.0,2.2,w),.95,-.2),1:LADO(1,lp(1.0,2.2,w),.95,-.2)});gotas(s,(0,0,.0));luzcara((-3.2,-6,4.5),(0,0,2.6),330);luzf((3,4,5),(0,0,2.6),460,'#8fc0ff',2.)
    cam((lp(-1.3,.7,e),lp(-8.6,-7.4,e),lp(.7,1.9,e)),(0,.4,lp(1.9,3.3,S(.1,.6,k))),(0,0,2.6),3.2,34,lp(.04,-.02,k));return .7,.45
def enjambre(t,n=430,sem=4,cj=((-13,13),(7,28),(1.2,14)),k=.34):   # miles de ellas: mallas repetidas con alas en cuatro posturas
    co=bpy.context.scene.collection.objects;M_=[]
    for i in range(4):
        if ('enj',i) not in _MOL:
            R=vacio('mo');ma=m.mat('enjc','#c9a878');m.esfera('a',lambda x,y,z:(x*.34,y*.40,1.36+z*.40),ma,R,14,10);m.bola('b',(0,-.1,2.05),(.42,.40,.42),m.mat('enjh','#e8c098'),R,nu=16,nv=12);panza('c',R,'#c9a070','#8a5a3a',i,.1);alas('d',R,i/4/5.5,5.5,.55,.62);bpy.context.view_layer.update();_MOL[('enj',i)]=funde(R)
            for o in [R]+list(R.children_recursive):bpy.data.objects.remove(o)
        V,LV,LS,MI,mats=_MOL[('enj',i)];me=bpy.data.meshes.new('enj');me.vertices.add(len(V));me.vertices.foreach_set('co',V.ravel());me.loops.add(len(LV));me.loops.foreach_set('vertex_index',LV);me.polygons.add(len(LS));me.polygons.foreach_set('loop_start',LS)
        CO={'alam':None,'vena':'#e8f6ff','enjc':'#c9a878','enjh':'#e8c098','pan#c9a070':'#c9a070','pan#8a5a3a':'#8a5a3a','cola':'#f4ecd8'}
        for x in mats:me.materials.append(ala_mat() if x=='alam' else m.mat('e_'+x,CO.get(x) or '#c9a878',.5,emi=.5 if x=='vena' else .1))
        me.polygons.foreach_set('material_index',MI);me.update(calc_edges=True);M_.append(me)
    ra=random.Random(sem)
    for i in range(n):
        x,y,z=[ra.uniform(*c) for c in cj];a=ra.random()*TAU;r=ra.uniform(.4,1.3);w=ra.uniform(1.2,2.6);o=bpy.data.objects.new('en',M_[int(t*22+i)%4]);co.link(o);o.location=(x+r*math.cos(a+w*t),y+r*.6*math.sin(a+w*t),z+.5*math.sin(a*2+w*1.4*t));o.rotation_euler=(.1,0,a+w*t+math.pi);o.scale=(k*ra.uniform(.7,1.2),)*3
def e_miles(t,d):   # cuatro: miles volando
    k=t/d;e=S(0,1,k);rionoche(t,6,30,e=2.3);num(4,t,(-1.75,3.0,5.9),.62);enjambre(t,330);juncos(-8,-4,3,9,10,t,8);g=.5*math.sin(t*1.7);efi('susto' if t<2.2 else 'serio',t=t,boca=False,pos=(.15*math.sin(t*2),0,1.1+.14*math.sin(t*4.5)),giro=g*.8,mira=(1.0*math.sin(t*2.6),.4*math.sin(t*1.7)),cierra=max(0,1-abs(t-1.9)/.11),brazos={-1:LADO(-1,1.6,.92,-.35),1:LADO(1,1.6,.92,-.35)})
    enjambre(t,26,9,((-4.5,4.5),(-4.5,-.8),(.4,6.4)),.15);luzcara((-3.2,-6,5),(0,0,3),330);luzf((0,7,8),(0,0,3),900,'#ffd9a0',3.);cam((lp(1.8,-1.2,e),lp(-7.0,-9.6,e),lp(2.2,3.3,e)),(0,1,lp(3.0,3.9,e)),(0,-.1,3),3.6,lp(37,33,e),lp(-.03,.03,k));return .7,.5
def e_tres(t,d):   # tres: los dos, callados, a ver quien habla primero
    k=t/d;e=S(0,1,k);rionoche(t,0,30,e=2.2);num(3,t,(0,8.5,8.4),1.0);juncos(-8,-4.4,3,9,12,t,10);juncos(4.4,8,3,9,12,t,11);T=d-.95;u=S(T,T+.25,t);z=lambda f:1.05+.10*math.sin(t*4.2+f);a=math.sin(t*2.2)
    ma=lp(-.9 if (t%1.9)<1.25 else .7,1.0,u);mb=lp(.9 if (t+.9)%2.1<1.4 else -.7,-1.0,u)
    efi('serio' if u<.5 else 'susto',n='ef',t=t,boca=False,pos=(-1.30,0,z(0)),giro=.62,mira=(ma,-.3*(1-u)),k=.92,cierra=max(0,1-abs(t-1.5)/.11),brazos={-1:[(-.44,0,1.58),(-.62,-.34,1.32),(-.12,-.58,1.36)],1:[(.44,0,1.58),(.62,-.34,1.32),(.12,-.58,1.36+.05*a)]})
    efi('serio' if u<.5 else 'susto',n='mo',ella=False,t=t+.3,boca=False,pos=(1.30,0,z(1.5)),giro=-.62,mira=(mb,-.3*(1-u)),k=.92,cierra=max(0,1-abs(t-2.7)/.11),brazos={-1:LADO(-1,1.05+.05*a,.60,-.15),1:LADO(1,1.05-.05*a,.60,-.15)})
    luzcara((-3.2,-6.5,5),(-.5,0,3),330);luzcara((3.4,-6,4),(1,0,3),150);luzf((0,5,7),(0,0,3),700,'#8fc0ff',3.);cam((lp(-1.5,.9,e),lp(-10.2,-7.9,e),lp(2.0,2.9,e)),(0,.3,lp(3.3,3.1,e)),(0,-.2,3),3.2,lp(36,38,e),lp(-.025,.02,k));return .65,.45
def e_dos(t,d):   # dos: se encuentran
    k=t/d;e=S(0,1,k);rionoche(t,0,24+6*k,e=2.5);num(2,t,(-2.2,10,4.6+2.8*e),1.05);enjambre(t,160,6,((-12,12),(8,26),(2,16)),.30);a=-.6+2.6*k;z=.6+2.4*e;r=.92
    for n,el,s in(('ef',True,0),('mo',False,math.pi)):x,y=r*math.cos(a+s)*-1,r*math.sin(a+s)*-.55;g=math.atan2(-x,y+1.4)*.75;efi('feliz',n=n,ella=el,t=t+(.3 if s else 0),boca=False,pos=(x,y,z+.12*math.sin(t*6+s)),giro=g,k=.80,cierra=S(.5,.8,t) if el else 0,mira=(.5 if x<0 else -.5,0),inclina=.05,brazos={-1:LADO(-1,1.5,.98,-.35),1:LADO(1,1.5,.98,-.35)})
    m.chispas('ch',((-2.4,2.4),(-1,2),(.5,7)),110,'#ffe2a0',.014,5,14,t=t,vel=1.6);luzcara((-3.2,-6,4+z),(0,0,2+z),360);luzf((0,5,5+z),(0,0,2+z),800,'#8fc0ff',3.);cam((lp(1.3,-.9,e),-7.6,lp(1.2,3.6,e)),(0,.4,lp(2.3,4.7,e)),(0,-.3,2+z),3.,36,lp(.05,-.04,k));return .7,.45
def e_uno(t,d):   # uno: deja los huevos en el agua y se acabo
    k=t/d;e=S(0,1,k);F=S(d*.60,d*.95,t);rionoche(t,-5,lp(24,17,e),an=((-.1,-.4,.45,.16),(-.1,-.4,1.2,.10),(.2,-.6,1.9,.08)),e=2.1*(1-.45*F));num(1,t,(1.9,8.5,lp(6.2,5.8,e)),1.0*(1-.0*F),'#ffd23a' if F<.2 else '#c9a24a');juncos(-8,-3.6,3,9,14,t,12);juncos(4.,8,4,9,10,t,13);ra=random.Random(2);w=S(d*.50,d*.85,t)
    z=lp(.55,-.72,S(0,.42,k))+.03*math.sin(t*2);efi('feliz',t=t,boca=False,pos=(-.35,.3,z),giro=.22,ale=(5.5*(1-w)+.3,.5*(1-w)+.02,lp(.62,1.42,w)),sube=.3,cierra=S(d*.58,d*.80,t),ladea=.16*w,inclina=.12*w,mira=(.3,-.8),brazos={-1:LADO(-1,lp(1.25,1.05,w),.72,-.45),1:LADO(1,lp(1.25,1.05,w),.72,-.45)})
    for i in range(26):
        t0=.55+.05*i;s=max(0,t-t0)
        if s<=0:continue
        a=ra.random()*TAU;r=(.25+.9*ra.random())*(1-math.exp(-s*1.1));m.bola('hu',(.15+r*math.cos(a)*1.4,-1.05+r*math.sin(a)*.8,.05+.03*math.sin(t*3+i)),.085*min(1,s*6),m.mat('huevo','#ffdf98',.3,emi=1.1),None,nu=16,nv=12)
    l=m.luz('POINT',(.15,-1.1,.6),(0,0,0),34*S(.6,1.8,t),'#ffdf9a',.3);l.visible_glossy=False;luzcara((-3.2,-6,4.6),(0,0,1.8),lp(300,70,F));luzf((2,4,5),(0,0,2),lp(420,160,F),'#8fc0ff',2.);cam((lp(1.5,-.2,e),lp(-7.6,-6.0,e),lp(2.6,2.1,e)),(-.05,0,lp(1.75,1.25,e)),(-.2,-.3,1.6),2.8,38,lp(.03,-.015,k));return .65,lp(.45,.25,F)
def alba(t,sol=(-10,60,7),z=0,fs=2.8):c,f=CIELOS['alba'];m.cielo(c,f,sol=(sol,'#ffd0a0',.05,14));agua(t,'#2a4a6a');m.luz('SUN',(sol[0]*3,sol[1]*3,26),(0,0,0),fs,'#ffc08a',ang=.03);ra=random.Random(8);m.esfera('ori',lambda x,y,z:(x*46,64+y*8,-.4+max(0,z)*2.4),m.mat('orillal','#4a5a5a',.95),None,40,16);[arbolito(-34+i*2.7+ra.uniform(-.8,.8),60+ra.uniform(-3,3),.4,ra.uniform(1.6,3.0),'#3f6a4a',i,'#4a3a34') for i in range(26)]
def e_real(t,d):   # es real: una de verdad, sobre una caña
    k=t/d;e=S(0,1,k);alba(t,(9,60,8));juncos(-6,-2.2,2,8,14,t,14,'#5a7a44');juncos(2.6,7,2,9,14,t,15,'#5a7a44');m.tubo('can',[(-2.6,.4,-.3),(-.9,.25,1.35),(.9,.05,2.05),(2.9,-.1,2.25)],.11,m.mat('canam','#8a9a54',.5,coat=.3),None,res=6);bicho((.28,.10,1.50),.62,-.95,t,(.5,.06,.34),-.05)
    V=vacio('let',None,(-.35,-.5,.78),(0,-.05,.06));caja('tb',(0,0,0),(2.25,.08,.62),m.mat('maderac','#8a5236',.5,coat=.3,bump=(4,.35,'ruido')),V,bis=.03);p.texto('Dolania americana',(0,-.055,0),.205,'#fff0d0',emi=.25,padre=V);caja('ps',(0,.06,-.7),(.12,.10,1.2),m.mat('maderac','#8a5236'),V,bis=.02)
    luzcara((-3,-5,5),(0,0,2),760,'#ffe6c8',1.8);cam((lp(-1.9,.9,e),lp(-5.8,-4.9,e),lp(1.5,2.0,e)),(lp(.0,-.05,e),0,lp(1.75,1.72,e)),(.2,-.1,1.9),2.6,40,lp(-.03,.015,k));return .6,.25
def e_alcanza(t,d):   # y le alcanza: abajo despiertan las siguientes
    k=t/d;e=S(0,1,k);fondo_rio(t,'#1a5a5a','#ffcf9a',1.1);ra=random.Random(6);T=d-2.45
    for i in range(34):
        a=ra.random()*TAU;r=1.9*ra.random()**.6;x,y=r*math.cos(a)*1.1,r*math.sin(a)*.8+.3;g=.5+.5*math.sin(t*2.4+i);m.bola('hu',(x,y,.14+.06*ra.random()),.10+.02*g,m.mat('huev%d'%round(g*6),'#ffe2a0',.25,emi=.45+.75*g,coat=.8),None,nu=18,nv=14)
    for i,(x,y,el,g) in enumerate(((-.95,.0,True,.25),(.05,.5,False,-.05),(1.0,.05,True,-.28),(-1.75,.9,False,.3),(1.85,1.0,True,-.3))):
        u=S(T+.30*i,T+.30*i+.40,t);n='b%d'%i;k_=.46
        if u<=0:continue
        q=dict(pos=(x,y,lp(-1.75,-.62,u)+.03*math.sin(t*6+i)),giro=g,t=t,mira=(.4*math.sin(t*3+i),.5),cierra=max(0,1-abs(t-T-1.2-.1*i)/.09));R=chica('feliz',n=n,**q) if el else m.muchacho('feliz',n=n,**q);R.scale=(k_,)*3;pa=m.mat('patita','#5a3a2a',.5)
        for s in(-1,1):m.tubo(n+'_ant',[(s*.20,-.28,3.20),(s*.34,-.52,3.55),(s*.50,-.75,3.72)],.030,pa,OB(n+'_cab'),res=3);m.bola(n+'_anb',(s*.50,-.75,3.72),.075,m.mat('antb','#ffd23a',.4,emi=.8),OB(n+'_cab'),nu=14,nv=10)
        montoncito(x,y,.50,.30)
    m.luz('SUN',(3,-6,14),(0,0,0),2.6,'#ffe2b8',ang=.2);luzcara((-3,-5,4),(0,0,.6),260,'#fff0dc');luzf((2.5,4,4),(0,0,.5),260,'#9ae0d8',2.);cam((lp(1.9,-.2,e),lp(-6.6,-4.9,e),lp(3.6,2.1,e)),(0,.2,lp(.55,.66,e)),(0,-.1,.6),2.8,38,lp(.03,-.015,k));return .6,.3
def e_tu(t,d):   # y tu, tres semanas viendo si le contestas
    k=t/d;e=S(0,1,k);cuarto(t);noche_fuera(t,False);quita('cama','almohada');caja('esc',(0,-.55,1.08),(4.6,1.6,.10),m.mat('maderac','#8a5236',.4,coat=.35,bump=(4,.35,'ruido')),bis=.03);mu=lp(.7,-.5,S(1.1,1.35,t)*(1-S(2.0,2.2,t)));chica('serio',pos=(-.50,.55,-.30),giro=.05,t=t,mira=(mu,-.35),inclina=.07,ladea=.16,cierra=max(0,1-abs(t-1.1)/.11),brazos={-1:[(-.44,0,1.58),(-.85,-.45,1.60),(-.42,-.85,1.56)],1:[(.44,0,1.58),(.82,-.62,1.62),(.50,-.66,2.16)]})
    chat((1.02,-1.02,1.84),(-.20,0,-.20),.62,t,escribe=True);luzf((-2.6,-3.6,4.2),(0,0,2),170,'#ffc98a',2.);luzf((3.2,-3.,3.),(0,0,2),60,AZ,2.);colgante(190,mece=.02*math.sin(t*2));caja('lib',(-1.55,-.75,1.20),(.9,.62,.14),m.mat('lib1','#e0b04a',.7),bis=.02,rot=(0,0,.25));cam((lp(-.6,.6,e),lp(-5.9,-4.9,e),lp(2.7,2.4,e)),(.34,0,lp(2.12,2.05,e)),(.4,-.6,2.),2.8,37,lp(-.015,.01,k));return .55,.3
def e_muchos(t,d):   # al amanecer: una se le posa en la mano
    k=t/d;e=S(0,1,k);alba(t,(-8,60,8));mu=m.mat('muelle','#7a5a44',.8,bump=(4,.5,'ruido'))
    for i in range(16):caja('tab',(0,-5+i*.62,.02),(3.6,.56,.12),mu,bis=.02)
    for x in(-1.7,1.7):
        for y in(-3,0,3,4.6):m.tubo('pil',[(x,y,-1),(x,y,1.0)],.13,mu)
    juncos(-8,-3.,2,9,18,t,16,'#5a7a44');juncos(3.2,8,2,9,14,t,17,'#5a7a44');u=S(.4,2.1,t);a=(1-u)*5.5;P=(lp(-2.6,.66,u)+.9*math.sin(a)*(1-u),lp(1.0,-.80,u),lp(4.6,1.90,u)+.35*math.sin(a*1.7)*(1-u));q=S(1.9,2.3,t)
    chica('feliz' if t>1.7 else 'serio',pos=(0,0,.08),giro=lp(-.3,.10,S(.3,1.4,t)),t=t,mira=(lp(-.6,.7,S(.2,1.9,t)) if t<3.4 else lp(.7,0,S(3.4,3.7,t)),lp(.9,-.3,S(.2,1.9,t)) if t<3.4 else lp(-.3,0,S(3.4,3.7,t))),inclina=.05*u,cierra=max(0,1-abs(t-3.45)/.11),brazos={-1:LADO(-1,1.0),1:[(.44,0,1.58),(.84,-.35,1.40),(.66,-.84,lp(1.45,1.86,S(.9,1.8,t)))]})
    bicho((P[0],P[1],P[2]+.10-.16),.20,-.5,t,(9*(1-q)+.5,.5*(1-q)+.05,lp(.6,.30,q)));luzcara((-3.4,-6,5),(0,0,2.2),420,'#ffe2c0',1.8);cam((lp(1.9,.2,e),lp(-7.2,-5.0,e),lp(1.8,2.3,e)),(.15,0,lp(2.15,2.15,e)),(.2,-.4,2.1),2.8,40,lp(.025,-.015,k));return .6,.25
def e_escribe(t,d):   # escribele
    k=t/d;e=S(0,1,k);alba(t,(6,60,8));juncos(-8,-3.,2,9,14,t,18,'#5a7a44');chica('feliz',pos=(-.62,.55,0),giro=.12,t=t,mira=(lp(.8,0,S(1.1,1.35,t)),lp(-.3,.1,S(1.1,1.35,t))),inclina=.04,ladea=.05,cierra=max(0,1-abs(t-1.1)/.10),brazos={-1:LADO(-1,1.0),1:[(.44,0,1.58),(.86,-.55,1.50),(1.16,-1.12,1.34)]})
    chat((.72,-1.05,1.98),(-.10,0,-.12),.66,t,sale=max(0.,(t-.42)/.28),escribe=t<.42);m.bola('dedo',(.72,-1.20,lp(1.20,1.30,S(.25,.40,t)*(1-S(.5,.7,t)))),(.10,.10,.13),m.mat('piel','#f0b48a'),None) if t<.9 else None;luzcara((-3.4,-6,5),(0,0,2.2),400,'#ffe2c0',1.8);cam((lp(.5,-.1,e),lp(-5.2,-4.7,e),lp(2.1,2.2,e)),(.24,0,lp(2.02,2.05,e)),(.5,-.9,2.0),3.2,37,lp(.02,-.01,k));return .55,.25
FPS=24;J={}
ESC=[(e_ruleta,0),(e_soy,3.36),(e_boca,4.64),(e_cinco,7.84),(e_arena,9.84),(e_sale,13.84),(e_miles,16.96),(e_tres,21.28),(e_dos,26.4),(e_uno,28.16),(e_real,32.16),(e_alcanza,35.2),(e_tu,39.04),(e_muchos,42.08),(e_escribe,46.56)];FINV=48.65
if os.path.exists(os.path.join(AQ,'efimera_tiempos.json')):J=json.load(open(os.path.join(AQ,'efimera_tiempos.json')));ESC=[(f,a) for (f,_),a in zip(ESC,J['esc'])];FINV=J['fin']
exec(FILMA)
