"""«En este pueblo se te enciende la casa» (short de 50 s, 3D). Todo de diseno nuestro: el muchacho, ella y el pueblo de los dos lados del rio.
blender -b --python pueblo3d.py -- salida ancho muestras [gpu] segundos|a-b     (igual que mascara3d.py; la salida lleva % si van segundos)"""
import sys,os,time,math,random;AQ=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,AQ)
_s=open(os.path.join(AQ,'mascara3d.py'),encoding='utf-8').read();exec(_s[_s.index('import sys,os'):_s.index('# ---- escenas')])
import personajes as p
AZ='#9fb8ff';CAL='#ffb45a'
# ---------- el pueblo: todo en pocas mallas para que arme rapido
class Lote:
    def __init__(s,k=1.,o=(0,0,0)):s.d={};s.k=k;s.o=o
    def pon(s,ma,V,F,c=(0,0,0),g=0.,k=1.):
        a=s.d.setdefault(ma,([],[]));n=len(a[0]);co,si=math.cos(g),math.sin(g)
        for x,y,z in V:x,y,z=x*k,y*k,z*k;a[0].append(((c[0]+x*co-y*si)*s.k+s.o[0],(c[1]+x*si+y*co)*s.k+s.o[1],(c[2]+z)*s.k+s.o[2]))
        a[1].extend(tuple(n+i for i in f) for f in F)
    def caja(s,ma,q,d,c,g,k):
        a,b,h=[e/2 for e in d];s.pon(ma,[(q[0]+x*a,q[1]+y*b,q[2]+z*h) for x in(-1,1) for y in(-1,1) for z in(-1,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],c,g,k)
    def fin(s):
        for i,(ma,(V,F)) in enumerate(s.d.items()):m.malla('lote%d'%i,V,F,bpy.data.materials[ma],suave=False)
MUR=('#d9c3a4','#cfa98a','#b9c4cf','#d6b56f','#c98f7c','#a9bda6','#e4dccd');TEJ=('#8a4234','#7a3b3c','#9a5238')
def vent(on):n='v_%d'%round(on*24);m.mat(n,CAL if on>.02 else '#0b1124',.12,emi=7*on**1.4,coat=.5);return n
def casita(L,c,g,k,on=0.,sem=0,alta=None,col=None):
    ra=random.Random(sem);w=ra.uniform(3.9,4.9);h=ra.choice((2.7,2.7,4.5));h=h if alta is None else (2.7,4.5)[alta];mu='mu%d'%ra.randrange(7);te='te%d'%ra.randrange(3);v=vent(on)
    if col:mu,te='muE','teE'
    m.mat(mu,col[0] if col else MUR[int(mu[2])],.85,bump=(3,.2,'ruido'));m.mat(te,col[1] if col else TEJ[int(te[2])],.75,bump=(7,.5,'tejido'));m.mat('mad','#5b3a2a',.6);m.mat('pie','#5a566a',.9,bump=(3,.6,'ruido'))
    Q=lambda ma,q,d:L.caja(ma,q,d,c,g,k)
    Q(mu,(0,0,h/2),(w,3.2,h));Q('pie',(0,0,-1.9),(w+.3,3.5,4.0));a=w/2+.35;b=1.6+.38;z=h-.1;t=h+1.75
    L.pon(te,[(-a,-b,z),(a,-b,z),(a,0,t),(-a,0,t),(-a,b,z),(a,b,z),(-a,-b,z-.16),(a,-b,z-.16),(a,0,t-.16),(-a,0,t-.16),(-a,b,z-.16),(a,b,z-.16)],[(0,1,2,3),(3,2,5,4),(6,9,8,7),(9,10,11,8),(0,6,7,1),(4,5,11,10),(0,3,9,6),(3,4,10,9),(1,7,8,2),(2,8,11,5)],c,g,k)
    L.pon(mu,[(-w/2,-1.6,h),(-w/2,1.6,h),(-w/2,0,t-.25),(w/2,-1.6,h),(w/2,1.6,h),(w/2,0,t-.25)],[(0,2,1),(3,4,5)],c,g,k)
    Q(mu,(ra.choice((-1,1))*w*.28,.6,h+1.2),(.5,.5,1.7));e=ra.choice((-1,1));Q('mad',(e*w*.28,-1.62,.9),(.9,.1,1.8))
    for zz in((1.5,) if h<3 else (1.5,3.3)):
        for x in((-e*w*.22,) if zz<2 else (-w*.24,w*.24)):
            Q(v,(x,-1.61,zz),(1.15,.06,1.05))
            for q,d in(((x,-1.66,zz),(.07,.08,1.1)),((x,-1.66,zz),(1.2,.08,.07)),((x,-1.67,zz-.57),(1.45,.2,.1)),((x-.62,-1.66,zz),(.09,.1,1.2)),((x+.62,-1.66,zz),(.09,.1,1.2)),((x,-1.66,zz+.58),(1.35,.12,.1))):Q('mad',q,d)
def alt(y):return .55 if y<8 else .6+max(0,y-10)*.43
ELLA=(3.2,13.4)   # la casa de ella
def sitios():
    ra=random.Random(5);R=[]
    for f in range(7):
        y=13.4+f*6.3
        for i in range(-7,8):
            x=i*6.1+(f%2)*3.0+ra.uniform(-.6,.6)
            if f==0 and abs(x-ELLA[0])<4.6:continue
            if ra.random()<.12:continue
            R.append((x,y+ra.uniform(-.8,.8),ra.uniform(-.20,.20),ra.uniform(.92,1.12),100+f*20+i))
    return R
def pueblo(t=0,on=lambda i,s:0.,ella=0.,esc=1.,of=(0,0,0),orilla=True,suya=True):   # suya: la casa junto al rio es la de ella (rosada, techo morado); si no, es la de el
    L=Lote(esc,of);R=sitios()
    for i,(x,y,g,k,s) in enumerate(R):casita(L,(x,y,alt(y)),g,k,on(i,(x,y)),s)
    casita(L,(ELLA[0],ELLA[1],alt(ELLA[1])),0,1.16,ella,7,None,('#c9737f','#5b4680') if suya else None);L.caja('pie',(ELLA[0],ELLA[1]-2.9,alt(ELLA[1])-1.06),(5.6,2.3,2.1),(0,0,0),0,1)
    ti=m.mat('tierra','#3c4a52',.95,bump=(.8,.8,'ruido'));m.mat('pasto2','#2f4a45',.95,bump=(1.2,.9,'ruido'));V=[];F=[];nx,ny=40,30
    for j in range(ny+1):
        y=8+j*1.9
        for i in range(nx+1):x=-62+i*3.1;V.append((x,y,alt(y)-.12+.12*math.sin(x*.7+j)*math.cos(j*1.3)))
    for j in range(ny):
        for i in range(nx):a=j*(nx+1)+i;F.append((a,a+1,a+nx+2,a+nx+1))
    L.pon('pasto2',V,F);m.mat('muelle','#6a6678',.85,bump=(2,.8,'ruido'));L.caja('muelle',(0,8.1,-.2),(124,.6,1.9),(0,0,0),0,1)
    for i in range(16):L.caja('muelle',(-30+i*4,8.0,.95),(.28,.28,.55),(0,0,0),0,1)
    ra=random.Random(9);m.mat('cipres','#16302f',.9,bump=(5,1,'ruido'))
    for i in range(34):   # cipreses entre las casas
        x,y=ra.uniform(-34,34),8+ra.uniform(3.5,44);h=ra.uniform(3.2,6.2)
        if abs(x-ELLA[0])<4.5 and y<19:continue
        r=.62;q=10;P=[(.3*r,.0),(r,.22*h),(.72*r,.55*h),(.02,h)];VV=[(a*math.cos(b*math.tau/q),a*math.sin(b*math.tau/q),z) for a,z in P for b in range(q)];L.pon('cipres',VV,[(u*q+b,u*q+(b+1)%q,(u+1)*q+(b+1)%q,(u+1)*q+b) for u in range(3) for b in range(q)],(x,y,alt(y)-.1))
    L.fin();ag=m.mat('agua_r','#0a1a33',.05,bump=(1.1/esc,.20,'ruido'));ag.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.9
    a=m.malla('rio',[(-90*esc,-9*esc,0),(90*esc,-9*esc,0),(90*esc,8.2*esc,0),(-90*esc,8.2*esc,0)],[(0,1,2,3)],ag,suave=False);a.location=(of[0]+t*.35,of[1],of[2])
    if orilla:
        b=Lote(esc,of);b.caja('muelle',(0,-9.0,-.3),(124,2.4,1.7),(0,0,0),0,1);b.caja('pasto2',(0,-30,-.35),(124,40,1.7),(0,0,0),0,1);b.fin()
    if ella>.02:
        x,y=ELLA;z=alt(y);q=m.luz('AREA',((x)*esc+of[0],(y-2.6)*esc+of[1],(z+2.2)*esc+of[2]),(x*esc+of[0],(y-14)*esc+of[1],of[2]),900*ella*esc*esc,CAL,2.2*esc);q.visible_glossy=False
        m.luz('POINT',((x)*esc+of[0],(y-2.9)*esc+of[1],(z+3.2)*esc+of[2]),(0,0,0),260*ella*esc*esc,CAL,.3*esc).visible_glossy=False
def noche2(e=1.9,lx=-14,lz=40,fz=.75,lu=True,ly=150,r=7):
    noche(fz);estrellas(420,5);q=m.luz('SUN',(-30,-40,60),(0,0,0),e,'#a9c0ff',ang=.03);q.visible_glossy=False
    if lu:luna((lx,ly,lz),r)
def mini(R,p_,k=.46):o=bpy.data.objects[R];o.location=p_;o.scale=(k,k,k)
BR=lambda s=0.,y=-.10:{-1:[(-.44,0,1.58),(-.62,-.04+s*.2,1.28),(-.60,y+s*.35,.98)],1:[(.44,0,1.58),(.62,-.04-s*.2,1.28),(.60,y-s*.35,.98)]}
# ---------- escenas
def e_pueblo(t,d):   # un pueblo dormido y una sola casa que se enciende
    k=t/d;e=S(0,1,k);L=J.get('luz',1.9);f=S(L,L+.35,t)*(1-.35*math.exp(-max(0,t-L-.35)*7)*math.cos((t-L-.35)*40) if t>L+.35 else 1)
    pueblo(t,ella=f,suya=False);noche2(lx=-26,lz=62);m.neblina(.0016,'#8fa8ff',150,.5,0,26)
    cam((lp(-9,1.5,e),lp(-25,-9.5,e),lp(21,8.5,e)),(lp(1.5,3.2,e),lp(22,13.4,e),lp(7.5,3.4,e)),(3.2,13,3),11,lp(30,36,e),lp(-.03,.0,e));return .7,.95
def e_apaga(t,d):   # sube y baja el interruptor; la lampara ni caso
    k=t/d;e=S(0,1,k);c=max(math.exp(-((t-q)/.10)**2) for q in(.45,.95,1.35,1.7));cuarto(t);noche_fuera(t,False)
    for o in list(bpy.data.objects):
        if o.name.split('.')[0] in('cama','almohada'):bpy.data.objects.remove(o)
    colgante(520,mece=.03*math.sin(t*3));m.muchacho('enojo' if t>1. else 'serio',pos=(-.35,.3,0),giro=.45,mira=(.5,.35 if (t*2)%1<.5 else .1),t=t,brazos={-1:[(-.44,0,1.58),(-.62,-.04,1.28),(-.60,-.10,.98)],1:[(.44,0,1.58),(.86,-.22,1.66),(1.06,-.46,1.98-.10*c)]})
    V=vacio('inter',None,(.98,-.60,2.10),(0,0,-.25));caja('pla',(0,.06,0),(.44,.05,.66),m.mat('placa','#efe9dd',.3,coat=.6),V,bis=.03);B=vacio('pal',V,(0,0,0),(lp(-.5,.5,c),0,0));caja('pal_',(0,-.03,0),(.13,.17,.26),m.mat('palanca','#d9d2c4',.25,coat=.7),B,bis=.03)
    m.luz('AREA',(-2.6,-4.,3.4),(0,0,2),60,AZ,2.2);m.luz('AREA',(2.4,-3.6,3.),(.4,0,2.),70,'#ffc98a',1.6)
    cam((lp(.95,.45,e),lp(-5.6,-4.7,k),lp(1.9,2.35,e)),(.22,0,lp(2.55,2.50,e)),(.3,-.3,2.3),2.4,38,lp(.02,-.01,k));return .55,.35
def reloj(V,h=2,mi=0):
    bl=m.mat('esfera_r','#f4e7c6',.5,emi=.55);ne=m.mat('aguja','#1d1a2a',.35);me=m.mat('laton','#b5792c',.32,metal=1,bump=(18,.1,'rayones'))
    torno('car',[(.001,0),(1.5,0),(1.5,.12),(.001,.12)],bl,V,96).rotation_euler=(math.pi/2,0,0);torno('aro',[(1.45,-.05),(1.72,-.05),(1.76,.12),(1.62,.26),(1.46,.20),(1.45,-.05)],me,V,96).rotation_euler=(math.pi/2,0,0)
    for i in range(12):a=i*math.tau/12;g=i%3==0;caja('mar',(1.25*math.sin(a),-.14,1.25*math.cos(a)),(.13 if g else .06,.03,.30 if g else .18),ne,V,bis=.01,rot=(0,a,0))
    for a,l,w in((h*math.tau/12+mi*math.tau/720,.78,.15),(mi*math.tau/60,1.12,.10)):
        H=vacio('ag',V,(0,-.20,0),(0,a,0));caja('agu',(0,0,l*.42),(w,.04,l),ne,H,bis=.02);torno('pun',[(.001,l*.42+l/2+.22),(w*1.1,l*.92-.04)],ne,H,4)
    m.bola('eje',(0,-.24,0),.13,me,V)
def e_reloj(t,d):   # las dos de la manana
    k=t/d;e=S(0,1,k);V=vacio('rel',None,(-1.05,0,11.2),(0,0,.32));mi=-1+S(.5,.62,t);reloj(V,2,mi);pi=m.mat('torre','#7c7690',.9,bump=(2.2,.9,'ruido'))
    caja('to',(-1.05,1.6,8),(4.4,2.8,20),pi,rot=(0,0,.32));caja('cor',(-1.0,1.3,13.7),(5.0,3.4,.5),pi,rot=(0,0,.32));pueblo(t,ella=1.,suya=False,of=(3.2,20,-3));noche2(1.5,18,64);m.luz('AREA',(2.5,-5,13.5),(-1,0,11.2),420,'#ffd9a0',2.);m.neblina(.0016,'#8fa8ff',150,.5,-3,26)
    cam((lp(1.9,1.0,e),lp(-9.2,-7.6,k),lp(12.6,11.6,e)),(lp(.5,.35,e),0,lp(10.6,10.4,e)),(-.8,-.2,11.2),4.5,38,lp(.03,.0,k));return .65,.6
def e_vecinos(t,d):   # los vecinos miran la casa encendida
    k=t/d;e=S(0,1,k);L=Lote(2.3,(0,9.5,0));m.mat('calle','#565a72',.55,coat=.25,bump=(1.1,1.,'ruido'));casita(L,(.2,1.6,0),0,1.,1.,7,1)
    for i,(x,y,g,s) in enumerate(((-5.9,1.2,.15,3),(6.2,1.3,-.18,11),(-3.5,8.5,0,12),(3.6,8.8,0,13),(-9.5,7.4,.2,14),(9.8,7.9,-.2,15))):casita(L,(x,y,.0 if i<2 else 1.7),g,1.,0,s)
    L.caja('calle',(0,0,-.55),(60,60,1.1),(0,0,0),0,1);L.fin();m.luz('AREA',(0,6.2,6.2),(0,-3,1.5),1500,CAL,3.2).visible_glossy=False;noche2(1.3,10,60,ly=120)
    for i,(x,y,pe,su,g) in enumerate(((-1.55,.1,'#7a7a86',('#8a5aa0','#744a8a'),.12),(1.25,.45,'#3a2418',('#4a9a6a','#3c8258'),-.10),(-.10,1.7,'#c58a3a',('#d0803a','#b86c2c'),.05))):
        n='w%d'%i;m.muchacho('serio',n=n,pelo=pe,sueter=su,bufanda=False,pos=(x,y,0),giro=math.pi+g+.25*S(.5,1.2,t-.25*i)*(-1)**i*(i<2),t=t,brazos=BR())
    cam((lp(-1.1,.6,e),lp(-9.4,-8.2,k),lp(3.0,3.9,e)),(.1,6,lp(5.2,5.6,e)),(0,.8,2.4),4.,36,lp(-.015,.01,k));return .6,.45
def hojas(t,d):   # pasan los meses: hojas, nieve y petalos
    for j,(c,a,b) in enumerate((('#e2772a',-.3,1.25),('#f4f8ff',.85,2.25),('#ff9fc0',1.9,9))):
        g=S(a,a+.3,t)*(1-S(b-.3,b,t))
        if g<.02:continue
        ra=random.Random(j);V=[];F=[]
        for i in range(int(150*g)):
            x=(ra.uniform(-7,7)+t*2.6*(.7+.6*ra.random())+7)%14-7;y=ra.uniform(-3.5,6);z=(ra.uniform(0,10)-t*(2.2+1.2*ra.random()))%10;s=(.10,.05,.08)[j]*ra.uniform(.7,1.3);r=t*3+i;u=(math.cos(r)*s,math.sin(r)*s*.5,math.sin(r)*s);v=(0,s*.8*math.cos(r*.7),s*.8*math.sin(r*.7+1));q=len(V)
            V+=[(x-u[0]-v[0],y-u[1]-v[1],z-u[2]-v[2]),(x+u[0]-v[0],y+u[1]-v[1],z+u[2]-v[2]),(x+u[0]+v[0],y+u[1]+v[1],z+u[2]+v[2]),(x-u[0]+v[0],y-u[1]+v[1],z-u[2]+v[2])];F.append((q,q+1,q+2,q+3))
        m.malla('hoj%d'%j,V,F,m.mat('hoj'+c,c,.7,emi=.25),suave=False)
def frente_casa(on=1.,cob=0.,t=0):   # la casa de el, grande y de cerca
    N=p.casa((0,2.6,0),False,(0,0,0),1.9,False);L=m.mat('luzv',CAL,.3,emi=5*on);ho=bpy.data.materials['ventana'+str(False)]
    for o in bpy.data.objects:
        if o.name.startswith('vent'):o.data.materials.clear();o.data.materials.append(L)
    for z in(.06,1.80):caja('raya',(1.35,-1.50,z),(.84,.10,.05),L,N,0)     # la luz se sale por las rendijas
    for x in(.90,1.80):caja('raya',(x,-1.50,.9),(.05,.10,1.75),L,N,0)
    for i in range(5):caja('raya',(-1.9+i*.95,-1.47,2.66),(.5,.06,.05),L,N,0)
    m.mat('calle','#565a72',.55,coat=.25,bump=(1.1,1.,'ruido'));caja('ca',(0,0,-.3),(60,60,.6),bpy.data.materials['calle'],bis=0);m.luz('AREA',(-1.42,-1.0,2.7),(-1.42,-7,.5),520*on,CAL,2.).visible_glossy=False;m.luz('POINT',(2.5,-.75,1.0),(0,0,0),120*on,CAL,.2);return N
def e_meses(t,d):   # siete meses encendida
    k=t/d;e=S(0,1,k);frente_casa(1.,t=t);hojas(t,d);noche2(1.3,9,44,ly=120);L=Lote(1.9,(0,0,0));casita(L,(-6.6,6.8,0),.1,1.,0,3);casita(L,(6.4,7.2,0),-.1,1.,0,12);L.fin();ra=random.Random(3)
    for i in range(9):   # polillas
        a=t*(2+ra.random())*(-1)**i+i;r=.5+.7*ra.random();m.bola('pol',(-1.42+r*math.cos(a),-.75-.3*ra.random(),2.8+r*.8*math.sin(a*1.3)),(.05,.03,.035),m.mat('polilla','#fff0cf',.6,emi=1.2),nu=10,nv=8)
    cam((lp(-4.6,1.6,e),lp(-19.5,-16.5,k),lp(1.6,4.2,e)),(-.1,2,lp(4.9,4.4,e)),(-.6,-.3,2.6),4,36,lp(.02,-.012,k));return .75,.3
def e_cobija(t,d):   # tapa la ventana y la luz se cuela igual
    k=t/d;e=S(0,1,k);frente_casa(1.,t=t);noche2(1.2,9,44,lu=False);b=S(.15,.55,t)+.06*math.exp(-max(0,t-.55)*5)*math.sin((t-.55)*22)*(t>.55);nx,ny=40,36;V=[];F=[];H=2.9*min(1.02,max(.02,b));ca=m.mat('manta','#8c2f3c',.95,sheen=.7,bump=(16,.5,'tejido'));cr=m.mat('manta2','#e8b25a',.95,sheen=.7,bump=(16,.5,'tejido'))
    for j in range(ny+1):
        for i in range(nx+1):u=i/nx;v=j/ny;V.append((-1.42+(u-.5)*2.72,-.62-.05*math.sin(u*19+1)*(.4+v)-.05*v*math.sin(t*2.5+u*5),4.28-H*v-.10*abs(math.sin(u*math.pi*3))*(1-v)))
    for j in range(ny):
        for i in range(nx):a=j*(nx+1)+i;F.append((a,a+1,a+nx+2,a+nx+1))
    o=m.malla('manta_',V,F,ca,sol=.03);o.data.materials.append(cr)
    for i,q in enumerate(o.data.polygons):q.material_index=1 if (i//nx)%9 in(3,4) else 0
    if b>.9:   # agujeritos por donde sale la luz
        ra=random.Random(4);g=S(.6,1.1,t)
        for i in range(26):x=-1.42+ra.uniform(-1.15,1.15);z=1.75+ra.uniform(0,2.2);h=.035*g*ra.uniform(.6,1.6);m.malla('ag',[(x-h,-.76,z),(x,-.76,z-h),(x+h,-.76,z),(x,-.76,z+h)],[(0,1,2,3)],m.mat('agu',CAL,emi=30),suave=False)
    for x in(-2.6,-.25):m.bola('clavo',(x,-.70,4.2),.06,m.mat('clavo_','#c9c9d2',.3,metal=1),nu=14,nv=10)
    m.luz('AREA',(-4.6,-5.2,4.4),(-1.4,0,2.8),160,AZ,2.);cam((lp(-3.1,-1.9,e),lp(-7.0,-5.7,k),lp(2.4,2.9,e)),(lp(-1.1,-1.35,e),-.6,lp(3.0,2.95,e)),(-1.4,-.7,2.8),2.6,38,lp(-.02,.01,k));return .8,.25
def bombillo(pd,q,rot=(0,0,0),on=1.,k=1.):
    V=vacio('bo',pd,q,rot);V.scale=(k,k,k);torno('vid',[(.001,.30),(.10,.285),(.17,.22),(.19,.13),(.15,.02),(.08,-.08),(.07,-.14)],m.mat('vidrio_f','#ffc46a',.1,emi=4.2*on,coat=.8),V,28);torno('cas',[(.075,-.13),(.08,-.15),(.07,-.17),(.08,-.19),(.07,-.21),(.08,-.23),(.05,-.28),(.001,-.29)],m.mat('casq','#b9bcc6',.25,metal=1),V,24)
def e_focos(t,d):   # se los quita todos y le siguen brillando en la caja
    k=t/d;e=S(0,1,k);cuarto(t);noche_fuera(t,False);b=.05*math.sin(t*2.2)
    for o in list(bpy.data.objects):
        if o.name.split('.')[0] in('cama','almohada') or o.name.startswith('foco'):bpy.data.objects.remove(o)
    m.muchacho('triste' if t>1.3 else 'susto',pos=(0,.1,0),mira=(0,lp(-.75,.05,S(1.3,1.6,t))),t=t,inclina=lp(.14,.0,S(1.3,1.7,t)),brazos=AB(-.62,1.30+b*.5,.66),cierra=max(0,1-abs(t-1.75)/.12))
    X=vacio('cj',None,(0,-.95,1.28+b*.5),(-.10,0,.03));ct=m.mat('carton','#b98a58',.85,bump=(9,.2,'ruido'))
    for q,dd in(((0,0,-.28),(1.25,.86,.05)),((0,-.42,0),(1.25,.05,.58)),((0,.42,0),(1.25,.05,.58)),((-.61,0,0),(.05,.86,.58)),((.61,0,0),(.05,.86,.58))):caja('cj_',q,dd,ct,X,bis=.01)
    ra=random.Random(8)
    for i in range(11):bombillo(X,(-.42+(i%4)*.28+ra.uniform(-.03,.03),-.24+(i//4)*.24,.10+.10*ra.random()+.02*math.sin(t*4+i)),(ra.uniform(-.7,.7),ra.uniform(-.7,.7),0))
    m.luz('POINT',(0,-.98,1.95),(0,0,0),62,CAL,.35);so=m.mat('oscuro','#1a1020',.35);m.tubo('cable',[(0,.9,6.6),(0,.9,4.8)],.02,so);torno('soq',[(.001,4.85),(.10,4.85),(.12,4.62),(.001,4.62)],so,None,24).location=(0,.9,0);m.luz('POINT',(0,.9,4.45),(0,0,0),330,CAL,.2);m.bola('nada',(0,.9,4.52),.07,m.mat('nada_',CAL,emi=40),nu=14,nv=10)
    m.luz('AREA',(-2.8,-4.2,3.4),(0,0,2),70,AZ,2.2);cam((lp(.75,-.2,e),lp(-6.2,-5.0,k),lp(3.1,2.75,e)),(0,-.2,lp(2.25,2.3,e)),(0,-.6,2.1),2.2,40,lp(.02,-.01,k));return .6,.35
def e_ventana(t,d):   # desde su cuarto, la casa de ella, apagada
    k=t/d;e=S(0,1,k);cuarto(t);n0=next((a for a,w in J.get('pal',[]) if w=='todas'),J['esc'][7]+5.2)-J['esc'][7] if J else d*.7;u=max(0,(t-n0)/max(.1,d-n0))*3;lx,lz=(-8+5*k,50) if u<=0 else (lp(-46,58,(u+.35)%1),42+9*math.sin(((u+.35)%1)*math.pi))   # las noches pasan
    for o in list(bpy.data.objects):
        if o.name.split('.')[0] in('cama','almohada'):bpy.data.objects.remove(o)
    m.muchacho('triste',pos=(lp(-.22,-.60,S(.2,.7,k)),.95,-.35),giro=math.pi+.12,t=t,inclina=-.02+.02*math.sin(t*1.4),brazos=BR());pueblo(t,esc=1.25,of=(-3.6,15,-4.6),orilla=False);noche2(2.1 if u<=0 else .5+3.0*math.sin(((u+.35)%1)*math.pi)**2,lx,lz);colgante(430,mece=.02*math.sin(t*2));m.luz('AREA',(2.6,-3.4,3.4),(0,1,2),130,'#ffc07a',1.8)
    z=S(.05,.72,k);cam((lp(.9,.98,z),lp(-3.6,2.0,z),lp(3.0,2.62,z)),(lp(.3,.55,z),31,lp(3.2,2.2,z)),(.4,31,2),lp(7,10,k),lp(36,lp(42,47,S(.7,1,k)),z),lp(.015,0,k));return .5,.55
def e_gira(t,d):   # deja de mirar para alla
    k=t/d;e=S(0,1,k);g=S(.25,1.15,t);a=S(1.1,d,t);cuarto(t);noche_fuera(t,False)
    for o in list(bpy.data.objects):
        if o.name.split('.')[0] in('cama','almohada'):bpy.data.objects.remove(o)
    m.muchacho('serio' if g<.8 else 'feliz',pos=(-.1,1.1-1.5*a,.03*abs(math.sin(t*7))*a),giro=math.pi*(1-g),t=t,inclina=.03,mira=(0,.1),cierra=S(.45,.6,t)*(1-S(.8,.95,t)),brazos=BR(.6*a*math.sin(t*7)));pasos(t*7,.34*a)
    if 'cort' :
        ct=m.mat('cortina','#3f6f8f',.9,sheen=.5,bump=(22,.2,'tejido'))
        for s in(-1,1):
            x0=.15+s*2.3;w=lp(.55,2.2,g);V=[];nx=60
            for j in(0,1):
                for i in range(nx+1):u=i/nx;V.append((x0-s*w*u,2.34+.07*math.sin(u*46),5.35-j*3.9))
            m.malla('cor',V,[(i,i+1,nx+2+i,nx+1+i) for i in range(nx)],ct,sol=.02)
        m.tubo('riel',[(-2.5,2.32,5.38),(2.8,2.32,5.38)],.04,m.mat('laton','#b5792c',.32,metal=1))
    colgante(430,mece=.02*math.sin(t*2));m.luz('AREA',(-2.4,-4.2,3.6),(0,0,2),150,'#ffc07a',2.);m.luz('AREA',(3.2,-2.,3.),(0,0,2),60,AZ,2.)
    cam((lp(-.8,.25,e),lp(-5.4,-5.0,k),lp(2.1,2.45,e)),(0,.6,lp(2.4,2.35,e)),(0,.4,2.4),2.4,40,lp(-.015,.01,k));return .5,.4
def e_fogata(t,d):   # con los amigos otra vez
    k=t/d;e=S(0,1,k);m.mat('calle','#565a72',.55,coat=.25,bump=(1.1,1.,'ruido'));caja('ca',(0,0,-.3),(60,60,.6),bpy.data.materials['calle'],bis=0);L=Lote(2.0,(0,11,0))
    for i,(x,y,g,s) in enumerate(((-3.0,2.0,.1,3),(3.0,2.2,-.1,11),(-8,3,.15,12),(8,3,-.15,13),(0,9,0,14),(-5.5,10,0,15),(5.5,10,0,16))):casita(L,(x,y,0 if i<4 else 2.2),g,1.,0,s)
    L.fin();noche2(1.2,-10,62,ly=120);ri=lambda q:.10*abs(math.sin(t*9+q));ma=m.mat('tronco','#6a4630',.8,bump=(5,.6,'ruido'))
    for i in range(6):a=i*math.pi/3;m.tubo('lena',[(.62*math.cos(a),-.3+.62*math.sin(a),.08),(.05*math.cos(a),-.3+.05*math.sin(a),.75)],.10,ma)
    for i in range(5):s=1+.16*math.sin(t*13+i*2);a=i*1.25;m.esfera('fue',lambda x,y,z,a=a,s=s,i=i:(.17*math.cos(a)+x*.25*(1-.8*S(-.3,1,z))+.05*math.sin(t*8+z*3+i),-.3+.17*math.sin(a)+y*.25*(1-.8*S(-.3,1,z)),(.50+(z+.5)*(.46+.08*i)*s*.8)),m.mat('fuego%d'%(i%2),('#ff8a2a','#ffc04a')[i%2],emi=(4.5,7.5)[i%2]),None,24,20)
    m.luz('POINT',(0,-.3,1.5),(0,0,0),430*(1+.10*math.sin(t*17)),'#ff9a3c',.4);m.chispas('ch',((-.9,.9),(-1.,.5),(.6,5)),70,'#ffb04a',.018,4,24,t=t,vel=1.4)
    for i,(n,x,y,g,pe,su) in enumerate((('m',-.15,1.75,0,'#2b1826',('#2f6fc0','#2459a4')),('am1',-1.72,.75,.95,'#c58a3a',('#d0803a','#b86c2c')),('am2',1.55,.85,-.95,'#3a2418',('#4a9a6a','#3c8258')))):
        m.muchacho('feliz',n=n,pelo=pe,sueter=su,bufanda=(n=='m'),pos=(x,y,ri(i*1.3)),giro=g,ladea=.10*math.sin(t*4.5+i*2),inclina=-.06-.05*math.sin(t*5+i),mira=(.5*math.sin(t*1.5+i),.1),cierra=.0 if i else S(.9,1.1,t)*(1-S(1.9,2.1,t)),t=t,brazos=AB(-.42,1.22+.10*math.sin(t*9+i),.62) if i!=1 else {-1:[(-.44,0,1.58),(-.80,-.1,1.9),(-.95,-.25,2.4+.1*math.sin(t*9))],1:[(.44,0,1.58),(.62,-.04,1.28),(.60,-.10,.98)]})
    cam((lp(-1.6,1.1,e),lp(-8.4,-7.4,k),lp(2.3,2.9,e)),(-.02,.8,lp(2.25,2.3,e)),(0,1.,2.3),3.,38,lp(.018,-.012,k));return .6,.3
def e_duerme(t,d):   # la luz se va apagando sola y el ya esta dormido
    k=t/d;e=S(0,1,k);on=1-S(.55,2.3,t);re=.02*math.sin(t*1.9);cuarto(t);noche_fuera(t,False,x=7,z=40)
    for o in list(bpy.data.objects):
        if o.name.split('.')[0] in('cama','almohada'):bpy.data.objects.remove(o)
    X=vacio('acost',None,(0,-1.0,1.20),(-math.pi/2+.10,0,0));R=m.muchacho('feliz',mira=(0,0),cierra=1,t=t,brazos={-1:[(-.44,0,1.58),(-.66,-.16,1.2),(-.34,-.40,1.02)],1:[(.44,0,1.58),(.66,-.16,1.2),(.34,-.40,1.10)]});R.parent=X
    bl=m.mat('sabana','#dfe4f4',.9,sheen=.5,bump=(10,.15,'tejido'));ma=m.mat('madera','#7a4634',.4,coat=.35,bump=(4,.35,'ruido'));caja('colchon',(0,.15,.48),(2.5,4.4,.62),bl,bis=.14);caja('base',(0,.15,.16),(2.7,4.6,.3),ma,bis=.04);caja('cabec',(0,2.42,1.05),(2.8,.16,2.1),ma,bis=.08)
    m.esfera('almo',lambda x,y,z:(x*.98,1.62+y*.55,.96+z*.24*(1-.25*x*x)),bl)
    def ma_(x,y):r=max(0,1-(x/.95)**2);return .84+.94*r**.55*(1-.10*S(.0,-1.9,y))+re*r+.03*math.sin(x*9+y*4)
    nx,ny=50,50;V=[((i/nx-.5)*2.66,-2.1+2.55*j/ny,ma_((i/nx-.5)*2.66,-2.1+2.55*j/ny)-.60*S(1.14,1.33,abs((i/nx-.5)*2.66))) for j in range(ny+1) for i in range(nx+1)];m.malla('cobi',V,[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)],m.mat('cobija','#3d6f8c',.95,sheen=.7,bump=(14,.4,'tejido')),sol=.05)
    colgante(520*on,on=on,z=4.9,mece=0);m.luz('SUN',(-2.2,9,6.6),(0,0,1.4),3.2,'#a8c0ff',ang=.03).visible_glossy=False;m.luz('AREA',(.2,2.4,4.2),(0,.6,1.2),lp(40,190,1-on),AZ,1.8);m.luz('AREA',(-2.6,-3.4,4.2),(0,.5,1.2),lp(90,40,1-on),'#ffb97a' if on>.5 else AZ,2.)
    cam((lp(1.25,.35,e),lp(-3.6,-2.6,k),lp(4.6,5.4,e)),(0,lp(.9,1.15,e),1.2),(0,1.0,1.4),2.6,lp(38,42,e),lp(.05,-.02,k));return .5,.45
def e_rio(t,d):   # se cruza el rio y se le enciende a ella
    k=t/d;e=S(0,1,k);q=J['luz2']-J['esc'][11] if J else d*.60;f=S(q,q+.10,t)*(1-.5*math.exp(-max(0,t-q-.1)*9)*abs(math.cos((t-q)*34)));pueblo(t,ella=f);noche2(2.0,16,46);m.neblina(.0012,'#8fa8ff',150,.5,0,20)
    if f>.3:
        x,y=ELLA;so=m.mat('silu','#1a0c08',1);w=m.malla;zz=alt(y);R=p.ella(gesto='triste',pos=(0,0,0),t=t,brazos=BR());mini('ella',(x+.12,y-3.1,zz+.0),.50);R.rotation_euler=(0,0,-.10)
    cam((lp(-3.2,2.6,e),lp(-8.4,1.6,S(0,1,k)),lp(1.5,2.1,e)),(lp(2.2,3.7,e),13,lp(3.6,3.3,e)),(3.2,12,3),5.6,lp(34,40,e),lp(-.02,.008,k));return .75,.65
def bote(q,g,t):
    V=vacio('bote',None,(q[0],q[1],q[2]+.03*math.sin(t*1.7)),(.03*math.sin(t*1.3),.05*math.sin(t*1.5),g));ma=m.mat('bote_','#a34a34',.5,coat=.3,bump=(4,.3,'ruido'));P=[];nu,nv=40,10
    for j in range(nv+1):
        v=j/nv*math.pi
        for i in range(nu+1):u=i/nu*2-1;w=.62*(1-abs(u)**2.6)+.02;P.append((-w*math.cos(v),u*1.75,.42-.50*math.sin(v)*(1-.5*abs(u)**3)+.24*abs(u)**3))
    m.malla('casco',P,[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)],ma,V,sol=.05)
    for y in(-.6,.5):caja('ban',(0,y,.32),(1.1,.26,.06),m.mat('madera','#8a5236',.42,coat=.35,bump=(4,.35,'ruido')),V)
def e_orilla(t,d):   # el en la orilla, el bote y la casa de ella encendida
    k=t/d;e=S(0,1,k);pueblo(t,ella=1.);noche2(1.9,-15,50);m.muchacho('serio',pos=(0,0,0),giro=math.pi-.12+.5*S(2.3,3.2,t)*(1-S(3.9,4.6,t)),t=t,inclina=-.02,brazos=BR());mini('m',(-.55,-8.3,.55),.50);bote((1.05,-6.9,.05),.42,t)
    m.luz('AREA',(-2.6,-13,4.6),(-.5,-8.3,1.6),60,AZ,2.);m.luz('AREA',(1.6,-4.2,2.4),(-.5,-8.3,1.4),60,CAL,1.);x,y=ELLA;R=p.ella(gesto='triste',t=t,brazos=BR());mini('ella',(x+.12,y-3.1,alt(y)),.50);R.rotation_euler=(0,0,-.25);m.neblina(.0012,'#8fa8ff',150,.5,0,20)
    cam((lp(.75,.95,e),lp(-15.0,-14.0,k),lp(1.5,2.3,e)),(lp(-.2,-.25,e),4,lp(2.1,2.5,e)),(-.5,-8.3,1.6),4.2,lp(38,41,e),lp(.016,-.008,k));return .7,.6
def e_final(t,d):   # se van encendiendo casas... y la tuya?
    k=t/d;e=S(0,1,k);R=sitios();ra=random.Random(6);T=[.35+2.9*ra.random()**.8 if ra.random()<.72 else 99 for _ in R];pueblo(t,on=lambda i,s:round(S(T[i],T[i]+.12,t)*(.55+.45*((i*7)%5)/5),1),ella=1.);noche2(1.8,-20,66);m.neblina(.0016,'#8fa8ff',150,.5,0,26)
    for i,(x,y,g,kk,s) in enumerate(R):
        if t>T[i] and y<34 and abs(x)<20:m.luz('POINT',(x,y-3.0,alt(y)+2.4),(0,0,0),110*S(T[i],T[i]+.12,t),CAL,.3).visible_glossy=False
    cam((lp(3.4,-1.5,e),lp(-7,-27,e),lp(6.2,20,e)),(lp(3.2,.5,e),lp(14,21,e),lp(4.2,8.5,e)),(2,16,4),11,lp(38,30,e),lp(.0,.025,e));return .75,.7
FPS=24;J={}
ESC=[(e_pueblo,0),(e_apaga,4.3),(e_reloj,6.3),(e_vecinos,8.6),(e_meses,10.9),(e_cobija,13.9),(e_focos,16.2),(e_ventana,18.9),(e_gira,25.1),(e_fogata,27.3),(e_duerme,30.0),(e_rio,34.0),(e_orilla,38.6),(e_final,43.6)];FINV=50.0
if os.path.exists(os.path.join(AQ,'pueblo_tiempos.json')):
    import json;_t=json.load(open(os.path.join(AQ,'pueblo_tiempos.json')));ESC=[(f,a) for (f,_),a in zip(ESC,_t['esc'])];FINV=_t['fin'];J=_t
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
