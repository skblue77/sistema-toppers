"""Video de la mascara: lo que sigue despues del segundo 13.7, con la voz de pipo (doom.wav) y todo de diseno nuestro: el muchacho, una mascara
de porcelana, corazones de luz, la mesa de tres sillas y la puerta. No sale ningun personaje ni lugar de la pelicula.
python mascara3d.py salida ancho muestras [gpu] segundos|a-b      segundos = "19.8,22" (la salida lleva %)   a-b = tramo de cuadros a 24 por segundo"""
import sys,os,time,math,random;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import muneco as m,bpy
from mathutils import Vector
A=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
S=m.S;lp=lambda a,b,k:a+(b-a)*k
HZ=2.60
def ros(x,z,k=1.):   # superficie de la mascara: y en (x,z)
    zz=(z-HZ)/(.80 if z<HZ else .68)/k;w=.60*(1-.40*S(0,1,-zz))*k;return -.56*k*math.sqrt(max(0,1-zz*zz-(x/w)**2))
def huevo(k=1.):
    def f(x,y,z):return (x*.60*(1-.40*S(0,1,-z))*k,y*.56*k,HZ+z*(.80 if z<0 else .68)*k)
    return f
def torno(n,P,ma,padre,nu=96,onda=lambda a,r,z:(r,z),a0=0,a1=2*math.pi,**k):   # superficie de giro: P=[(radio,altura)]
    cer=abs(a1-a0-2*math.pi)<1e-6;N=nu if cer else nu+1;V=[];q=len(P)
    for i in range(N):
        a=a0+(a1-a0)*i/nu
        for r,z in P:r2,z2=onda(a,r,z);V.append((r2*math.cos(a),r2*math.sin(a),z2))
    F=[(i*q+j,((i+1)%N)*q+j,((i+1)%N)*q+j+1,i*q+j+1) for i in range(N if cer else N-1) for j in range(q-1)];return m.malla(n,V,F,ma,padre,**k)
def vacio(n,padre=None,p=(0,0,0),r=(0,0,0)):
    o=bpy.data.objects.new(n,None);m.col(o,padre);o.location=p;o.rotation_euler=r;return o
def farol(padre,p,t):
    L=vacio('farol',padre,p,(.05*math.sin(t*2.1),.07*math.sin(t*2.8),0));me=m.mat('laton','#b5792c',.32,metal=1,bump=(18,.1,'rayones'))
    m.tubo('asa',[(-.13,0,-.10),(-.12,0,.02),(0,0,.09),(.12,0,.02),(.13,0,-.10)],.016,me,L)
    torno('tapa',[(0,-.05),(.06,-.06),(.10,-.10),(.19,-.15),(.19,-.18),(0,-.18)],me,L,40);torno('base',[(0,-.60),(.19,-.60),(.20,-.57),(.18,-.53),(0,-.53)],me,L,40)
    for i in range(5):a=2*math.pi*i/5+.3;m.tubo('poste',[(.155*math.cos(a),.155*math.sin(a),-.17),(.155*math.cos(a),.155*math.sin(a),-.54)],.011,me,L)
    k=1+.10*math.sin(t*17)+.06*math.sin(t*29+1);m.esfera('llama',lambda x,y,z:(x*.055*(1-.75*S(-.2,1,z)),y*.055*(1-.75*S(-.2,1,z)),-.43+(z+.6)*.105*k),m.mat('fuego','#ffb040',emi=34),L,24,18)
    m.bola('vela',(0,0,-.50),(.06,.06,.05),m.mat('cera','#fff0d0',.5,sss=.4),L)
    q=m.luz('POINT',(0,0,0),(0,0,-1),62*k,'#ffa24a',.05);q.parent=L;q.location=(0,0,-.40);q.rotation_euler=(0,0,0)
    for o in L.children:
        if o.name.startswith('llama'):o.visible_shadow=False
def cara(K,brillo=1.,grieta=1.,luzg=0,sonrie=0.):
    por=m.mat('porcelana','#f3eee6',.16,sss=.10,coat=.9);osc=m.mat('hueco','#0c0818',.5);oro=m.mat('oro','#e0a030',.22,metal=1,emi=luzg)
    # mascara lisa, con el canto grueso
    m.esfera('mascara',huevo(),por,K,128,96,quita=lambda x,y,z:y>-.03,sol=-.035)
    for e in(-1,1):   # ojos almendrados: hueco oscuro y una chispa adentro
        cx=e*.225;cz=2.575;V=[(cx,ros(cx,cz)-.004,cz)];n=40
        for i in range(n):
            a=2*math.pi*i/n;x=cx+e*.140*math.cos(a);z=cz+.062*math.sin(a)*(1-.35*math.cos(a)**2)-.035*math.cos(a);V.append((x,ros(x,z)-.007,z))
        m.malla('ojo%d'%e,V,[(0,1+i,1+(i+1)%n) for i in range(n)],osc,K)
        m.tubo('borde%d'%e,[V[1+(i%n)] for i in range(0,n+1,4)],.009,m.mat('sombra','#a99fb4',.4),K)
        if brillo>0:m.bola('chispa%d'%e,(cx,ros(cx,cz)-.012,cz),(.030,.010,.034),m.mat('mirada','#ff8a24',emi=2.3*brillo),K,nu=20,nv=14)
    m.tubo('boca',[(x*(1+.45*sonrie),ros(x*(1+.45*sonrie),2.17+z*(1-3.6*sonrie))-.004,2.17+z*(1-3.6*sonrie)) for x,z in((-.13,-.018),(-.065,.010),(0,.018),(.065,.010),(.13,-.018))],.010,m.mat('labio2','#8f859c',.5),K,R=[.4,1,1.1,1,.4])
    m.tubo('narizm',[(0,ros(0,2.50)-.004,2.52),(0,ros(0,2.42)-.030,2.40),(0,ros(0,2.35)-.008,2.345)],.030,por,K,R=[.4,1,.7])
    P=[(.24,3.10),(.17,2.93),(.29,2.79),(.215,2.665),(.335,2.545),(.285,2.40),(.36,2.29)];C2=lambda L:[(x,ros(x,z)-.003,z) for x,z in L]
    def quiebra(n,L,r):   # grieta de tramos rectos
        Q=[]
        for (a,b),(c,d) in zip(L,L[1:]):
            for i in range(4):Q.append((lp(a,c,i/4),lp(b,d,i/4)))
        Q.append(L[-1]);Q=Q[:max(2,round(len(Q)*min(1,grieta)))];V=C2(Q);o=m.tubo(n,V,r,oro,K,R=[lp(1.15,.35,i/(len(V)-1)) for i in range(len(V))])
        for b in o.data.splines[0].bezier_points:b.handle_left_type=b.handle_right_type='VECTOR'
    if grieta<=0:return
    quiebra('grieta',P,.015);quiebra('grieta2',[P[2],(.38,2.72),(.43,2.76)],.010);quiebra('grieta3',[P[3],(.10,2.72),(.05,2.70)],.009)
def suelta(padre,p,rot=(0,0,0),k=1.,**q):   # la mascara sola, con su centro en p
    V=vacio('ms',padre,p,rot);V.scale=(k,k,k);cara(vacio('ms_',V,(0,.25,-HZ)),**q);return V
def luna(p,r):
    ma=m.mat('luna_','#fff4d6',.9);T=ma.node_tree;N=T.nodes;L=T.links;co=N.new('ShaderNodeTexCoord');no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=.22;no.inputs['Detail'].default_value=4;ra=N.new('ShaderNodeValToRGB');ra.color_ramp.elements[0].position=.42;ra.color_ramp.elements[1].position=.60;ra.color_ramp.elements[0].color=m.C('#b9b2ac');ra.color_ramp.elements[1].color=m.C('#fff6de');b=N['Principled BSDF'];L.new(co.outputs['Object'],no.inputs['Vector']);L.new(no.outputs['Fac'],ra.inputs['Fac']);L.new(ra.outputs['Color'],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=2.1;b.inputs['Base Color'].default_value=(0,0,0,1);o=m.bola('luna',p,r,ma,None,nu=64,nv=48);o.visible_shadow=False;return o
def luzluna(e=2.6):
    q=m.luz('SUN',(-40,190,50),(0,0,0),e,'#bcd0ff',ang=.06);q.visible_glossy=False;return q
def estrellas(n=520,sem=3):
    ra=random.Random(sem);V=[];F=[]
    for i in range(n):
        x,y,z=ra.uniform(-190,190),300,ra.uniform(-6,240);h=.05+.26*ra.random()**4;k=len(V);V+=[(x-h,y,z),(x,y,z-h),(x+h,y,z),(x,y,z+h)];F.append((k,k+1,k+2,k+3))
    m.malla('estrellas',V,F,m.mat('estrella','#dfe8ff',emi=3.4),None,suave=False)
def disco():
    for q in bpy.data.lights:
        if q.type=='AREA':q.shape='DISK'
def noche(fz=.62):m.cielo([(-1,'#0a1230'),(-.03,'#27407f'),(.02,'#4a62a8'),(.10,'#2c4690'),(.32,'#14245c'),(.70,'#0a1338'),(1,'#060b24')],fz)
def caja(n,p,d,ma,padre=None,bis=.02,rot=None):
    x,y,z=[q/2 for q in d];V=[(a*x,b*y,c*z) for a in(-1,1) for b in(-1,1) for c in(-1,1)];o=m.malla(n,V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],ma,padre,suave=False,bis=bis);o.location=p
    if rot:o.rotation_euler=rot
    return o
def cam(p,a,foco,f=2.,lente=45,rueda=0):
    c=m.camara(p,a,lente,None);c.rotation_euler.rotate_axis('Z',rueda);c.data.dof.use_dof=True;c.data.dof.focus_distance=(Vector(p)-Vector(foco)).length;c.data.dof.aperture_fstop=f;return c
def cuarto(t,puerta=False):
    pa=m.mat('pared','#3a4a86',.85,bump=(14,.12,'ruido'));pi=m.mat('duela','#5a3a34',.45,coat=.25,bump=(5,.3,'ruido'));bl=m.mat('marcob','#c8cfe8',.5,coat=.2)
    for i in range(-9,10):caja('duela_',(i*.62,0,-.05),(.60,12,.10),pi,bis=.012)
    if puerta:
        for x in(-3.55,3.55):caja('pared_',(x,2.2,3),(5.2,.2,6.2),pa)
        caja('dintel',(0,2.2,5.35),(1.9,.2,1.5),pa);ma=m.mat('madera','#7a4634',.4,coat=.35,bump=(4,.35,'ruido'));caja('hoja',(0,2.16,2.42),(1.86,.12,4.36),ma,bis=.03)
        for z,h in((3.42,1.7),(1.36,1.6)):
            for x in(-.44,.44):caja('panel',(x,2.09,z),(.62,.05,h),ma,bis=.03)
        m.bola('perilla',(.74,1.98,2.30),.085,m.mat('oro','#e0a030',.22,metal=1))
        for x in(-1.0,1.0):caja('jamba',(x,2.08,2.4),(.16,.16,4.8),bl)
        caja('jamba2',(0,2.08,4.72),(2.16,.16,.16),bl);return
    for x,w_ in((-3.9,4.4),(3.3,2.6)):caja('pared_',(x,2.6,3),(w_,.2,6.4),pa)
    caja('pared_',(.15,2.6,.75),(3.8,.2,1.7),pa);caja('pared_',(.15,2.6,5.6),(3.8,.2,1.2),pa)
    for x in(-1.72,.15,2.02):caja('mv',(x,2.52,3.3),(.10,.12,3.5),bl)
    for z in(1.6,3.3,5.0):caja('mh',(.15,2.52,z),(3.8,.12,.10),bl)
    ca=m.mat('cobija','#8c2f3c',.9,sheen=.6,bump=(20,.3,'tejido'));caja('cama',(-2.9,1.2,.42),(2.4,2.4,.75),ca,bis=.14);caja('almohada',(-3.2,1.9,.92),(1.3,.8,.34),bl,bis=.15)
    es=m.mat('estante','#6a4034',.5);caja('repisa',(3.0,2.3,3.0),(1.5,.5,.08),es);ra=random.Random(2)
    for i in range(7):caja('libro',(2.42+i*.17,2.28,3.33+.02*(i%3)),(.13,.36,.50+.12*ra.random()),m.mat('lib%d'%(i%4),('#c9572f','#e0b04a','#4a86a8','#8a5aa0')[i%4],.7),bis=.012)
    for i in range(15):   # luces de guirnalda
        x=-3.4+i*.50;z=5.05-.38*math.sin((i%5)/4*math.pi);m.bola('foco',(x,2.34,z),.055,m.mat('focos','#ffb45a',emi=9+2*math.sin(t*2+i)*0),nu=16,nv=12)
def ventana_luz(t):
    m.luz('SUN',(-2.2,9,6.6),(0,0,1.4),3.0,'#a8c0ff',ang=.03).visible_glossy=False;m.luz('AREA',(.2,3.4,3.4),(0,0,1.8),260,'#9fb8ff',2.4)
def movil(padre,p,rot,enc=1.):
    V=vacio('movil',padre,p,rot);caja('mv1',(0,0,0),(.36,.05,.70),m.mat('mcarcasa','#14141f',.3,coat=.6),V,bis=.02);caja('mv2',(0,-.028,0),(.32,.012,.63),m.mat('mpant','#ffe2d2',.3,emi=2.6*enc),V,bis=.005);return V
AB=lambda y,z,x=.55,h=1.58:{-1:[(-.44,0,h),(-.70,-.20,(h+z)/2-.12),(-x,y,z)],1:[(.44,0,h),(.70,-.20,(h+z)/2-.12),(x,y,z)]}

def lluvia(t,n=170,caja_=((-3.2,3.4),(3.2,8.0),(0,7)),sem=4,c='#b9cdf5',cae=9.):
    ra=random.Random(sem);V=[];F=[]
    for i in range(n):
        x,y,z=[ra.uniform(*q) for q in caja_];a,b=caja_[2];z=a+(z-a-t*cae*(.8+.4*(i%5)/5))%(b-a);l=.22+.25*ra.random();k=len(V);V+=[(x-.004,y,z),(x+.004,y,z),(x+.026,y,z+l),(x+.018,y,z+l)];F.append((k,k+1,k+2,k+3))
    return m.malla('lluvia',V,F,m.mat('gota_ll',c,emi=1.1),suave=False)
def corazon(p,r=.3,c='#ff5a4a',on=1.,luz_=60,padre=None):
    n='cora'+c;ma=m.mat('%s_%d'%(n,round(on*50)),c,.25,emi=.06+3.0*on,coat=.5);V=vacio('cv',padre,p);o=m.esfera('cora',lambda x,y,z:(x*r,y*.52*r,(.88*z+.66*abs(x)**.72-.34)*r),ma,V,96,64)
    if on>.02:q=m.luz('POINT',(0,0,0),(0,0,-1),luz_*on*r/.3,c,.12);q.parent=V;q.location=(0,-.45*r/.3,0);q.rotation_euler=(0,0,0)
    return V
def osito(p,giro=0,k=1.,ladea=0):
    R=vacio('osito',None,p,(0,ladea,giro));R.scale=(k,k,k);pe=m.mat('felpa','#b9793f',.95,sheen=.9,bump=(38,.6,'ruido'));cl=m.mat('felpa2','#e8c493',.95,sheen=.8,bump=(38,.5,'ruido'));ne=m.mat('oscuro','#1a1020',.25,coat=.8);ro=m.mat('bufroja','#d3202f',.8,sheen=.6,bump=(30,.4,'tejido'));cr=m.mat('bufcrema','#ffe9cc',.8,sheen=.6,bump=(30,.4,'tejido'))
    m.bola('ob',(0,0,.36),(.33,.28,.37),pe,R);m.bola('op',(0,-.17,.36),(.21,.15,.25),cl,R);m.bola('oc',(0,-.02,.93),(.33,.29,.29),pe,R);m.bola('oh',(0,-.25,.86),(.15,.11,.11),cl,R);m.bola('on',(0,-.355,.90),(.045,.03,.035),ne,R)
    for e in(-1,1):
        m.bola('oo',(e*.25,.0,1.17),(.12,.07,.12),pe,R);m.bola('oo2',(e*.25,-.05,1.17),(.07,.04,.07),cl,R);m.bola('oj',(e*.12,-.275,.98),(.035,.025,.042),ne,R);m.bola('obr',(e*.34,-.10,.45),(.11,.11,.22),pe,R);m.bola('opi',(e*.22,-.36,.12),(.13,.24,.13),pe,R);m.bola('opl',(e*.22,-.58,.13),(.085,.03,.09),cl,R)
    N=36
    for i in range(N):
        a=2*math.pi*i/N;b=2*math.pi*(i+1.15)/N;m.tubo('obf',[(.24*math.cos(a),-.01+.22*math.sin(a),.66),(.24*math.cos(b),-.01+.22*math.sin(b),.66)],.065,cr if i%6>=4 else ro,R,res=4)
    return R
def silla(p,giro=0,k=1.,ma=None,rot=(0,0)):
    R=vacio('silla',None,p,(rot[0],rot[1],giro));R.scale=(k,k,k);ma=ma or m.mat('madera','#8a5236',.42,coat=.35,bump=(4,.35,'ruido'))   # el respaldo queda en +y
    caja('as',(0,0,.92),(.86,.82,.10),ma,R,bis=.04)
    for x in(-.36,.36):
        for y in(-.34,.34):m.tubo('pt',[(x,y,.90),(x*1.08,y*1.08,0)],.045,ma,R)
        m.tubo('rs',[(x,.37,.92),(x*1.02,.46,2.02)],.048,ma,R)
    for z in(1.38,1.86):caja('tb',(0,.42+.05*(z-1.3),z),(.76,.05,.22),ma,R,bis=.03)
    return R
def mesa(t,flota=0.,platos=True):
    ma=m.mat('mesa_','#9a5e3c',.34,coat=.5,bump=(3,.35,'ruido'));torno('tablero',[(.001,1.22),(1.10,1.22),(1.18,1.25),(1.18,1.31),(1.12,1.34),(.001,1.34)],ma,None,96);torno('pata',[(.001,1.22),(.20,1.22),(.13,.9),(.16,.4),(.62,.06),(.66,0),(.001,0)],ma,None,64)
    if not platos:return
    bl=m.mat('loza','#f2eee8',.14,coat=.9);az=m.mat('loza2','#4a78b8',.2,coat=.8);ta=m.mat('sopa','#e2873a',.25,coat=.6)
    for i,(a,c) in enumerate(((-90,bl),(150,bl),(30,az))):
        a=math.radians(a);x,y=.72*math.cos(a),.72*math.sin(a);h=flota*(.55+.5*((i*7)%5)/5);R=vacio('plato',None,(x*(1+.25*flota),y*(1+.25*flota),1.35+h),(flota*(.9-.6*i),flota*(.5*i-.4),t*flota*.6));R.scale=(.8,)*3 if c is az else (1,)*3
        torno('pl',[(.001,.015),(.20,.015),(.33,.06),(.35,.075),(.33,.05),(.20,0),(.001,0)],c,R,48,sol=.012);torno('ho',[(.001,.03),(.13,.03),(.22,.13),(.235,.17),(.215,.16),(.12,.05),(.001,.05)],c,R,48);torno('sp',[(.001,.12),(.205,.12)],ta,R,32)
        R2=vacio('vaso',None,(x*.62+.16,y*.62+.1*i,1.35+h*1.5),(flota*(i-1)*.9,flota*.7,0));torno('vs',[(.001,0),(.075,0),(.09,.24),(.078,.24),(.066,.02),(.001,.02)],az if c is bl else bl,R2,32)
def colgante(e=260,c='#ffb565',mece=0.,on=1.,z=4.35):
    R=vacio('colg',None,(0,0,6.6),(0,mece,0));me=m.mat('pantalla','#c4562a',.4,coat=.4);torno('pan',[(.10,z+.42-6.6),(.16,z+.40-6.6),(.62,z-6.6),(.60,z-.01-6.6),(.13,z+.36-6.6)],me,R,64,sol=.012);m.tubo('cable',[(0,0,0),(0,0,z+.4-6.6)],.018,m.mat('oscuro','#1a1020',.35),R)
    m.bola('bombilla',(0,0,z+.06-6.6),.13,m.mat('bomb_%d'%round(on*20),'#ffcf8a',emi=.05+16*on),R)
    if on>.02:q=m.luz('POINT',(0,0,0),(0,0,-1),e*on,c,.16);q.parent=R;q.location=(0,0,z-.14-6.6);q.rotation_euler=(0,0,0)
def pasos(fase,amp=.42,n='m'):   # mueve las piernas
    for w in('_pierna','_zap'):
        L=[o for o in bpy.data.objects if o.name.split('.')[0]==n+w]
        for e,o in zip((-1,1),L):
            a=amp*math.sin(fase)*e;pv=Vector((0,0,.90));o.rotation_euler=(a,0,0);o.location=pv-m.Euler((a,0,0)).to_matrix()@pv
MB=lambda:bpy.data.objects['m_cab']
def puesta(k=1.17,**q):return suelta(MB(),(0,-.27,2.60),(0,0,0),k,brillo=0,grieta=q.pop('grieta',0),**q)
def noche_fuera(t,ll=True,x=14,z=34):
    noche(.8);luna((x,120,z),6);estrellas(260,8)
    if ll:lluvia(t)
# ---- escenas
def e_tunel(t,d):   # se va solo por el pasillo hacia la luz
    k=t/d;pa=m.mat('pared_v','#2f6a63',.8,bump=(10,.2,'ruido'));pi=m.mat('piso_v','#1c3b40',.18,coat=.6,bump=(5,.15,'ruido'));y=lerp=lp(-.6,2.6,k)
    for e in(-1,1):caja('pv',(e*2.1,8,2.6),(.2,26,5.4),pa)
    caja('pt_',(0,8,5.3),(4.4,26,.2),pa);caja('ps',(0,8,-.1),(4.4,26,.2),pi)
    for i in range(7):
        ab=m.mat('arco','#19343a',.5,coat=.3);Y=-2+i*3.0
        for e in(-1,1):caja('ar',(e*1.93,Y,2.6),(.22,.34,5.2),ab)
        caja('ar2',(0,Y,5.12),(3.9,.34,.24),ab)
    m.bola('luzf',(0,20.5,2.4),(2.6,.2,2.6),m.mat('final','#d8ffe6',emi=9));m.luz('AREA',(0,18.5,2.6),(0,0,1.6),2600,'#b8ffd8',3.4);m.muchacho('triste',pos=(0,y,.03*abs(math.sin(t*6))),giro=math.pi,inclina=.05,t=t,brazos={-1:[(-.44,0,1.58),(-.62,.10*math.sin(t*6),1.28),(-.62,.26*math.sin(t*6)-.02,1.0)],1:[(.44,0,1.58),(.62,-.10*math.sin(t*6),1.28),(.62,-.26*math.sin(t*6)-.02,1.0)]});pasos(t*6)
    m.cielo([(-1,'#04100e'),(1,'#0a2a26')],.3);m.luz('AREA',(0,-6,4.6),(0,y,1.6),60,'#5fc0a0',2.).visible_glossy=False;[o.__setattr__('hide_render',True) for o in bpy.data.objects if o.name.startswith(('m_bri','m_iris'))];m.neblina(.0016,'#a8ffd8',44,.55,-.2,6)
    cam((lp(.55,.12,k),lp(-7.6,-5.4,k),lp(1.25,1.9,k)),(0,8,lp(2.35,2.3,k)),(0,y,2),2.4,42,lp(.02,-.01,k));return .5,.35
def e_osito(t,d):   # la puerta se cierra y el osito queda en el pasillo
    k=t/d;c=S(.35,.95,k);pa=m.mat('pared','#3a5a80',.85,bump=(14,.12,'ruido'));pi=m.mat('duela','#5a3a34',.35,coat=.4,bump=(5,.3,'ruido'))
    for i in range(-9,10):caja('duela_',(i*.62,0,-.05),(.60,14,.10),pi,bis=.012)
    for x in(-3.55,3.55):caja('pared_',(x,2.2,3),(5.2,.2,6.2),pa)
    caja('dintel',(0,2.2,5.35),(1.9,.2,1.5),pa);bl=m.mat('marcob','#c8cfe8',.5,coat=.2)
    for x in(-1.0,1.0):caja('jamba',(x,2.08,2.4),(.16,.16,4.8),bl)
    caja('jamba2',(0,2.08,4.72),(2.16,.16,.16),bl);B=vacio('bis',None,(-.92,2.2,0),(0,0,lp(1.15,.16,c)));ma=m.mat('madera','#7a4634',.4,coat=.35,bump=(4,.35,'ruido'));caja('hoja',(.92,0,2.42),(1.84,.12,4.36),ma,B,bis=.03);m.bola('perilla',(1.66,-.13,2.30),.085,m.mat('oro','#e0a030',.22,metal=1),B)
    for z,h in((3.42,1.7),(1.36,1.6)):
        for x in(-.44,.44):caja('panel',(.92+x,-.07,z),(.62,.05,h),ma,B,bis=.03)
    w=.24*math.sin(t*7);m.muchacho('triste',pos=(.34,3.3,0),mira=(-.3,-.75),t=t,brazos={-1:[(-.44,0,1.58),(-.62,-.04,1.28),(-.60,-.16,.98)],1:[(.44,0,1.58),(.80,-.2,1.62),(.86+w*.5,-.34,2.12)]});osito((-.64,-1.55,0),.20,.90,.03)
    caja('fondo_l',(0,7.5,2.6),(8,.1,7),m.mat('luzfondo','#ffcf8f',emi=2.2));m.luz('AREA',(.2,6.4,3.4),(.0,-1.5,.4),lp(1500,520,c),'#ffbf78',1.3);m.luz('AREA',(1.6,3.0,3.9),(.34,3.3,2.2),70,'#ffd9a8',.8);m.luz('AREA',(-3.2,-5.2,4.2),(0,-1.5,.6),130,'#7fa0ff',2.6);m.cielo([(-1,'#0a0f28'),(1,'#141c44')],.4)
    cam((lp(-.85,.25,k),lp(-6.6,-5.4,k),lp(.62,.95,k)),(lp(.10,.02,k),0,lp(1.80,1.50,k)),(-.3,-1.7,.7),3.6,42,lp(-.02,.01,k));return .4,.4
def e_corazones(t,d,apaga=False):   # tres corazones de luz; en la siguiente se apagan
    k=t/d;e=S(0,1,k);cs=('#4fd08a','#4a9cff','#ffab3a');P=((-1.02,-.25,3.62),(0,-.55,4.10),(1.02,-.25,3.62));m.muchacho('susto' if not apaga else 'triste',mira=(.5*math.sin(t*1.6) if not apaga else 0,.85 if not apaga else lp(.8,-.6,S(.55,.9,k))),inclina=-.10 if not apaga else lp(-.10,.12,S(.5,.95,k)),t=t,brazos=AB(-.52,1.36,.34) if apaga else None)
    for i,(p,c) in enumerate(zip(P,cs)):
        on=S(.10+i*.28,.42+i*.28,t) if not apaga else 1-S(.15+i*.42,.50+i*.42,t)
        if apaga and i==1:on=1-.82*S(1.5,2.3,t);p=(0,lp(-.55,-.72,S(.3,1.3,t)),lp(4.10,1.62,S(.3,1.3,t)))
        corazon((p[0],p[1],p[2]+.05*math.sin(t*2+i*2)),.36*(1+.05*math.sin(t*6+i)),c,on,95).rotation_euler=(0,.10*math.sin(t*1.5+i),.3*math.sin(t*1.2+i))
    pi=m.mat('piso_n','#0c1230',.12,coat=.7);caja('pn',(0,6,-.05),(40,40,.1),pi);m.cielo([(-1,'#05070f'),(.0,'#101a3c'),(.35,'#0a1028'),(1,'#05070f')],.5);m.luz('AREA',(-3.4,2.6,4.4),(0,0,2.2),210,'#6f8cff',1.6);m.luz('AREA',(3.4,2.6,3.6),(0,0,2.),120,'#4fd0b0',1.6);m.luz('AREA',(-2.4,-4.8,3.4),(0,0,2.),lp(55,40,k),'#93a8ff',2.4);m.chispas('pl_',((-3,3),(-1.5,5),(.2,5.2)),50,'#cfdcff',.004,4,1.4,t=t,vel=.12)
    if not apaga:cam((lp(-.9,.7,e),lp(-8.6,-7.6,k),lp(1.35,1.75,e)),(0,0,2.55),(0,-.5,2.7),2.4,45,lp(.02,-.012,k))
    else:cam((lp(.7,-.15,e),lp(-7.6,-5.1,k),lp(1.75,2.3,e)),(0,-.1,lp(2.55,2.08,e)),(0,-.6,2.2),2.2,45,lp(-.012,.01,k))
    return .6,.45
def paredes(t,ll=True,calor=0.):
    cuarto(t);noche_fuera(t,ll)
    for o in list(bpy.data.objects):
        if o.name.split('.')[0] in('cama','almohada'):bpy.data.objects.remove(o)
def e_doom(t,d):   # la mascara sobre la mesa; se enciende la lampara
    k=t/d;on=1 if t>.42 else (.7 if .16<t<.24 else 0);paredes(t);mesa(t,0,False);colgante(300,on=on,mece=.03*math.sin(t*2));suelta(None,(0,-.28,1.86),(-.30,0,.10),.80,brillo=0,grieta=0);silla((-1.35,.95,0),.9);silla((1.35,.95,0),-.9,.86);m.luz('AREA',(-3,-3.4,3.6),(0,0,1.6),46,'#7f98ff',2.2);m.luz('AREA',(.2,2.3,3.6),(0,0,1.8),90,'#9fb8ff',1.6)
    cam((lp(-.75,.35,k),lp(-4.6,-3.9,k),lp(2.25,2.05,k)),(0,-.1,1.86),(0,-.7,1.9),1.9,45,lp(.02,-.01,k));return .45,.45
def e_familia(t,d):   # la mesa servida para tres
    k=t/d;e=S(0,1,k);paredes(t);mesa(t);colgante(420,mece=.02*math.sin(t*2));m.muchacho('feliz',pos=(0,1.75,.0),mira=(-.7+1.5*S(1.2,1.6,t),-.25),t=t,ladea=.05-.10*S(1.2,1.7,t),cierra=max(0,1-abs(t-.9)/.10));s1=silla((-1.42,1.15,0),.75);silla((1.42,1.15,.0),-.75,.94)
    ch=m.mat('chal','#e0a52e',.9,sheen=.8,bump=(24,.5,'tejido'));m.esfera('chal_',lambda x,y,z:(x*.52,.48+y*.13,1.72+z*.40-.10*math.cos(x*3)),ch,s1,48,32);osito((1.40,1.08,.91),-.45,.84)
    corazon((-1.36,1.0,3.05+.05*math.sin(t*2)),.27,'#ff6a4a',S(.15,.55,t),70);corazon((1.36,1.0,2.75+.05*math.sin(t*2+1)),.21,'#ffb13a',S(1.35,1.75,t),70)
    m.luz('AREA',(0,-5.4,3.8),(0,0,1.8),150,'#ffc48a',2.6);m.luz('AREA',(-3.4,2.0,4.),(0,1,2),70,'#8fa6ff',1.4)
    cam((lp(-.75,.45,e),lp(-8.6,-7.7,k),lp(2.5,2.9,e)),(0,.6,lp(2.05,2.08,e)),(0,1.0,2),3.2,45,lp(.012,-.01,k));return .45,.35
def e_cometas(t,d):   # dos luces cruzan juntas el cielo
    k=t/d;e=S(0,1,k);cuarto(t);noche(.85);estrellas(520,8)
    for o in list(bpy.data.objects):
        if o.name.split('.')[0] in('cama','almohada'):bpy.data.objects.remove(o)
    m.muchacho('serio',pos=(-.62,.60,0),giro=math.pi+lp(.25,-.45,e),inclina=-.10,t=t)
    for i,c in enumerate(('#ffd27a','#ff8fb0')):
        P=[]
        for q in range(26):
            u=lp(-.02,1.12,k)-q*.014;a=u*12+i*math.pi;P.append((lp(-16,18,u),60,lp(15,22,u)+3.5*math.sin(u*math.pi)+1.35*math.cos(a)))
        m.tubo('cola',P,.34,m.mat('cola'+c,c,emi=9),None,R=[max(.04,(1-q/25)**1.4) for q in range(26)]);m.bola('cab_',P[0],.72,m.mat('nucleo'+c,'#fff3dc',emi=26),nu=20,nv=14)
    ventana_luz(t);x=lp(-3,3.4,k);m.luz('AREA',(x,3.6,4.2),(-.2,.4,2.),170,'#ffc88a',1.);m.luz('AREA',(-3,-3.6,3.4),(0,0,1.8),60,'#7f98ff',2.4);m.luz('AREA',(3.2,-1.5,3.),(0,.4,2.),70,'#ffb070',1.2)
    cam((lp(.75,-.35,e),lp(-5.2,-4.3,k),lp(1.95,2.35,e)),(.10,1.4,lp(2.75,3.02,e)),(-.2,.3,2.6),3.4,38,lp(-.014,.012,k));return .55,.4
def e_golpe(t,d):   # un golpe de luz y todo flota
    k=t/d;g=S(.10,.34,t);f=S(.16,1.5,t)*1.05;paredes(t);mesa(t,f);colgante(420*(1-g),mece=.5*math.sin(t*5)*g,on=max(.0,1-g*.96));silla((-1.42-.12*f,1.15,.75*f),.75+f*.5,rot=(.4*f,-.35*f));silla((1.42+.12*f,1.15,.95*f),-.75-f*.4,.94,rot=(-.3*f,.45*f));osito((1.30-.25*f,.6,.95+1.35*f),-.45+f,.84,.6*f)
    m.muchacho('susto',pos=(0,1.75,0),mira=(0,.2),inclina=-.12*g,t=t,brazos={-1:[(-.44,0,1.58),(-.78,-.12,1.75),(-.86,-.34,2.18)],1:[(.44,0,1.58),(.78,-.12,1.75),(.86,-.34,2.18)]})
    fl=max(0,1-abs(t-.30)/.22);m.luz('AREA',(.15,3.4,3.4),(0,-1,1.6),200+5200*fl+900*g,'#d4e4ff',3.0);m.luz('AREA',(0,-5.4,3.8),(0,0,1.8),lp(130,150,g),'#a8bcff',2.6);m.chispas('vid',((-2.4,2.4),(-1.8,2.2),(.6,4.6)),int(170*g)+1,'#dfeaff',.018,9,5,t=t,vel=.5)
    cam((lp(.45,-.25,k)+.05*math.sin(t*41)*(1-k),lp(-7.9,-7.3,k),lp(2.7,2.35,k)+.05*math.sin(t*37)*(1-k)),(0,.3,2.05),(0,.4,2),3.2,42,.05*math.sin(t*9)*(1-k)+.02);return .6,.35+.9*fl
def e_solo(t,d):   # la misma mesa, a oscuras y vacia
    k=t/d;e=S(0,1,k);paredes(t);mesa(t,0,False);colgante(0,on=0,mece=.05*math.sin(t*1.8));silla((-1.35,-.95,.44),.5,rot=(1.5,0));silla((1.45,1.0,0),-1.2,.94);osito((1.05,-1.35,0),-.35,.84,.0);m.muchacho('triste',pos=(0,1.6,0),mira=(.2,-.9),inclina=.20,t=t);ventana_luz(t);m.luz('AREA',(-3,-4.6,4.4),(0,0,1.4),90,'#7f98ff',2.6)
    cam((lp(-.5,.4,e),lp(-6.6,-8.0,k),lp(3.6,4.3,e)),(0,.2,1.55),(0,1,2),3.,45,lp(-.012,.012,k));return .4,.5
def e_pone(t,d):   # se pone la mascara
    k=t/d;e=S(0,1,k);p=S(.25,1.25,t);y=lp(-.98,-.27,p)-.18*math.sin(p*math.pi);z=lp(1.42,2.60,p);m.muchacho('triste',mira=(0,lp(-.7,0,p)),brazos=AB(lp(-.92,-.52,p),lp(1.42,2.36,p),lp(.60,.76,p)),inclina=lp(.15,.03,p),t=t,cierra=S(.6,1.1,t)*(1-S(1.35,1.5,t)));suelta(MB(),(0,y,z),(lp(-.5,0,p),0,0),lp(1.02,1.17,p),brillo=0,grieta=0)
    cuarto(t);noche_fuera(t);ventana_luz(t);m.luz('AREA',(-2.8,-3.8,3.6),(0,0,1.9),120,'#8fa6ff',2.);m.luz('AREA',(3.0,-3.0,1.6),(0,0,1.9),46,'#ffb27a',1.6)
    cam((lp(1.15,.25,e),lp(-6.2,-5.0,k),lp(1.55,2.2,e)),(0,-.1,lp(1.95,2.2,e)),(0,-.6,2.4),1.9,45,lp(-.02,.01,k));return .4,.45
def e_sombra(t,d):   # su sombra es enorme; el, pequeno
    k=t/d;e=S(0,1,k);pa=m.mat('pared','#5a6ab0',.9,bump=(14,.10,'ruido'));pi=m.mat('duela','#5a3a34',.45,coat=.25,bump=(5,.3,'ruido'))
    for i in range(-13,14):caja('duela_',(i*.62,0,-.05),(.60,14,.10),pi,bis=.012)
    caja('pared_',(0,3.2,5),(18,.2,12),pa);m.muchacho('triste',pos=(-.35,.2,0),mira=(0,-.2),t=t);puesta();q=m.luz('POINT',(lp(-1.15,-.70,e),-2.5,.26),(0,0,0),620,'#ffb060',.05);m.bola('foquito',(lp(-1.15,-.70,e),-2.5,.20),.06,m.mat('fq','#ffc070',emi=30));m.luz('AREA',(-3.4,-5,4.6),(0,0,1.8),40,'#7f98ff',3.);m.cielo([(-1,'#0a0f28'),(1,'#101838')],.25)
    cam((lp(-.7,.5,e),lp(-9.6,-8.6,k),lp(1.1,1.5,e)),(.25,1,lp(3.15,3.0,e)),(0,.2,2),3.4,42,lp(.014,-.01,k));return .4,.4
def e_lagrima(t,d):   # de cerca: una lagrima baja por la porcelana
    k=t/d;e=S(0,1,k);m.muchacho('triste',mira=(.1,-.45),inclina=.08+.02*math.sin(t*2),t=t,cierra=max(0,1-abs(t-.45)/.12));V=puesta();ll=S(.45,2.2,t);W=V.children[0]
    if ll>0:
        ag=m.mat('lagrima','#cfeaff',.02,coat=1,emi=.9);x=-.235;z0=2.505;z=z0-.42*ll;m.bola('gota',(x,ros(x,z)-.028,z),(.030,.026,.046),ag,W,nu=24,nv=18);m.tubo('rastro',[(x+.004*math.sin(i*2),ros(x,lp(z0,z,i/6))-.006,lp(z0,z,i/6)) for i in range(7)],.010,ag,W)
    cuarto(t);noche_fuera(t);ventana_luz(t);m.luz('AREA',(-2.2,-3.4,3.2),(0,-.4,2.5),70,'#8fb0ff',1.4);m.luz('AREA',(2.6,-2.4,2.2),(0,-.4,2.5),44,'#ffb27a',1.)
    cam((lp(-.95,-.45,e),lp(-3.7,-3.05,k),lp(2.45,2.55,e)),(lp(-.05,-.10,e),-.4,lp(2.50,2.45,e)),(-.15,-.85,2.45),1.9,45,lp(.03,.0,k));return .4,.4
def e_tuya(t,d):   # se la quita y te la ofrece
    k=t/d;e=S(0,1,k);p=S(.15,1.15,t);y=lp(-.60,-1.42,p);z=lp(2.10,1.66,p);m.muchacho('serio',mira=(0,.10),brazos=AB(y+.16,z-.10,lp(.66,.56,p)),t=t,inclina=.03);suelta(None,(0,y-.02,z),(-.10,0,.05*math.sin(t*1.8)),1.0,brillo=0,grieta=0);cuarto(t);noche_fuera(t);ventana_luz(t);m.luz('AREA',(-2.8,-4.8,3.6),(0,-.6,2.),150,'#ffb27a',1.8);m.luz('AREA',(3.2,-4.0,2.2),(0,-.4,2.),52,'#8fa6ff',2.)
    cam((lp(.65,.10,e),lp(-6.6,-5.6,k),lp(2.75,2.55,e)),(0,-.3,lp(2.12,2.18,e)),(0,-1.4,2.),1.9,45,lp(-.014,.01,k));return .4,.45
def e_bien(t,d):   # le preguntan como esta, se la pone y la mascara sonrie
    k=t/d;e=S(0,1,k);p=S(.9,2.2,t);b=S(2.5,3.1,t);so=S(2.75,3.35,t);y=lp(-.86,-.27,p)-.42*math.sin(p*math.pi)*.5;z=lp(1.30,2.60,p);hz=lp(lp(1.30,2.36,p),.98,b);hy=lp(lp(-.80,-.52,p),-.16,b);hx=lp(lp(.60,.76,p),.60,b)
    m.muchacho('triste',mira=(.75*(1-S(.5,1.1,t)),-.2),brazos=AB(hy,hz,hx,1.58),inclina=.03+.02*math.sin(t*1.7),ladea=lp(0,.07,S(2.7,3.4,t)),t=t,cierra=S(1.6,2.0,t)*(1-S(2.2,2.45,t)));suelta(MB(),(0,y,z),(lp(-.42,0,p),0,0),lp(1.02,1.17,p),brillo=0,grieta=0,sonrie=so)
    cuarto(t);noche_fuera(t);V=movil(None,(1.30,-.85,1.80+.03*math.sin(t*1.6)),(-.15,0,-.42),1);az=m.mat('globo','#3a7bff',.4,emi=.8);caja('gl',(-.02,-.040,.12),(.22,.008,.09),m.mat('globo2','#c8ccd8',.4,emi=.6),V,bis=.01)
    if so>.02:caja('gl2',(.05,-.040,-.02),(.16,.008,.09),az,V,bis=.01)
    m.luz('AREA',(1.35,-1.25,1.85),(0,-.3,2.3),lp(60,26,p),'#ffd0b4',.5);ventana_luz(t);m.luz('AREA',(-2.8,-3.8,3.6),(0,0,1.9),90,'#8fa6ff',2.)
    cam((lp(-.95,.25,e),lp(-6.5,-5.2,k),lp(1.75,2.35,e)),(lp(.28,.02,e),-.1,lp(1.98,2.16,e)),(0,-.6,2.4),1.9,rueda=lp(.02,-.01,k));return .4,.45
def e_puerta(t,d):   # alguien toca y el no abre
    k=t/d;e=S(0,1,k);m.muchacho('triste',pos=(0,.25,-.40),rodillas=True,brazos=AB(-.42,1.10,.34),inclina=.20+.03*math.sin(t*1.5),mira=(0,-.3),t=t);puesta();cuarto(t,True)
    toc=sum(max(0,1-abs(t-q)/.12) for q in(.55,.85,1.15));an=lp(0,.9,S(2.4,3.6,t));bo=m.mat('zap2','#1a1018',.6)
    for x in(-.30,.12):m.bola('pie',(x+an,2.75+.04*toc,.10),(.13,.26,.13),bo);m.tubo('pierna_',[(x+an,2.85,.1),(x+an,2.85,1.4)],.12,bo)
    m.luz('AREA',(0,5.4,.9),(0,0,-.35),620,'#ffb060',1.6);caja('pasi',(0,5.8,2.6),(7,.1,6),m.mat('pasillo','#ffb565',emi=1.7));m.luz('AREA',(-3.2,-3.8,4.2),(0,0,1.6),210,'#8098ff',2.4);m.luz('AREA',(2.6,.9,3.8),(0,.2,1.8),150,'#9fb0ff',1.);m.luz('AREA',(.4,-2.8,.4),(0,.1,1.7),34,'#ffb070',.8);m.cielo([(-1,'#0a0f28'),(1,'#141c44')],.45)
    cam((lp(.95,-.35,e),lp(-7.2,-5.7,k),lp(1.15,1.55,e)),(0,.4,lp(1.98,1.78,e)),(0,-.3,1.9),2.2,rueda=lp(-.014,.012,k));return .4,.6
def e_rompe(t,d):   # la mascara cae, se quiebra y se llena de oro
    c=.50;u=min(1,t/c);h=max(0,(1-u*u)*3.0);re=.16*math.sin(min(1,max(0,(t-c)/.30))*math.pi);k=t/d;e=S(0,1,k);g=S(c+.02,c+1.0,t);suelta(None,(0,0,.44+h+re),(-1.02+.9*(1-u)-.10*math.sin(min(1,max(0,(t-c)/.5))*math.pi),lp(.7,.10,u),.18),1.15,brillo=0,grieta=g,luzg=1.0+2.4*S(c+.5,d,t))
    pi=m.mat('duela','#5a3a34',.32,coat=.45,bump=(5,.3,'ruido'))
    for i in range(-12,13):caja('duela_',(i*.62,3,-.05),(.60,16,.10),pi,bis=.012)
    za=m.mat('zapato','#f2f4f8',.35,coat=.4);pan=m.mat('pantalon','#232a55',.8,sheen=.3)
    for x in(-.24,.24):m.esfera('zz',lambda a,b,w,x=x:(x+a*.19,2.0+b*.31,max(0,.12+w*.13)),za);m.tubo('zp',[(x,2.08,.15),(x,2.1,2.2),(x*.9,2.1,5.4)],.16,pan)
    m.cielo([(-1,'#0a0f28'),(1,'#1a2450')],.5);m.luz('AREA',(-2.6,-2.2,3.6),(0,0,.4),170,'#8fa6ff',1.8);m.luz('AREA',(.4,5.6,3.2),(0,0,.2),420,'#ffb565',1.8);m.luz('AREA',(1.6,-2.2,1.6),(0,0,.4),lp(16,70,g),'#ffb45a',1.)
    if t>c:m.chispas('oro_',((-1.1,1.1),(-1.0,.8),(.1,2.4)),60,'#ffc04a',.009,7,9*(1-.5*k),t=t-c,vel=.55)
    cam((lp(-.9,.35,e),lp(-4.6,-3.4,k),lp(1.9,1.55,e)),(lp(.10,.02,e),.2,lp(.78,.56,e)),(0,-.3,.55),2.,45,lp(.03,-.01,k));return .5,.4
def e_cara(t,d):   # sin mascara, mirandote
    k=t/d;e=S(0,1,k);m.muchacho('triste',mira=(0,.12),inclina=lp(.10,.0,S(.0,.5,k)),ladea=.05,t=t,cierra=max(0,1-abs(t-.55)/.12));K=MB();ag=m.mat('lagrima','#cfeaff',.02,coat=1,emi=.9);ll=S(.3,1.4,t);x=.225;z=2.39-.13*ll;m.bola('gota',(x,m.frente(x,z)-.020,z),(.028,.022,.042),ag,K,nu=24,nv=18)
    cuarto(t);noche_fuera(t,False);ventana_luz(t);m.luz('AREA',(-2.4,-3.4,3.2),(0,-.3,2.4),lp(70,120,k),'#ffbe86',1.4);m.luz('AREA',(2.8,-2.6,2.4),(0,-.3,2.4),44,'#8fa6ff',1.4)
    cam((lp(.55,.12,e),lp(-4.6,-3.9,k),lp(2.35,2.5,e)),(0,-.2,lp(2.36,2.44,e)),(0,-.6,2.5),1.9,45,lp(.014,-.006,k));return .4,.4
def e_abre(t,d):   # abre la puerta: entra la luz y llegan los comentarios
    k=t/d;e=S(0,1,k);a=S(.15,1.3,t);pa=m.mat('pared','#4a5c9c',.85,bump=(14,.12,'ruido'));pi=m.mat('duela','#6a453a',.35,coat=.4,bump=(5,.3,'ruido'));bl=m.mat('marcob','#d8dcf0',.5,coat=.2);ma=m.mat('madera','#8a5038',.4,coat=.35,bump=(4,.35,'ruido'))
    for i in range(-9,10):caja('duela_',(i*.62,1,-.05),(.60,16,.10),pi,bis=.012)
    for x in(-3.65,3.65):caja('pared_',(x,2.2,3),(5.2,.2,6.2),pa)
    caja('dintel',(0,2.2,5.35),(2.1,.2,1.5),pa)
    for x in(-1.1,1.1):caja('jamba',(x,2.08,2.4),(.16,.16,4.8),bl)
    caja('jamba2',(0,2.08,4.72),(2.36,.16,.16),bl);B=vacio('bis',None,(-1.02,2.2,0),(0,0,lp(.10,1.75,a)));caja('hoja',(1.0,0,2.42),(2.0,.12,4.36),ma,B,bis=.03);m.bola('perilla',(1.84,-.13,2.30),.085,m.mat('oro','#e0a030',.22,metal=1),B)
    m.muchacho('feliz',pos=(.30,.35,0),giro=.0,mira=(0,.05),ladea=.05*math.sin(t*1.6),t=t,cierra=max(0,1-abs(t-1.5)/.10),brazos={-1:[(-.44,0,1.58),(-.62,-.04,1.28),(-.60,-.16,.98)],1:[(.44,0,1.58),(.76,-.2,1.36),(.62,-.52,1.62)]})
    m.cielo([(-1,'#ffb070'),(.0,'#ffd9a0'),(.2,'#ff9f7a'),(1,'#7a7ad0')],.8);caja('pasto',(0,14,-.2),(40,22,.1),m.mat('pasto_','#7a9a5a',.9));m.bola('sol_',(.2,60,9),6,m.mat('sol__','#fff0c8',emi=6));m.luz('SUN',(.6,14,4.2),(0,0,1.4),lp(1.,5.,a),'#ffc880',ang=.05);m.luz('AREA',(-2.8,-5.2,3.8),(0,0,2.),170,'#ffd0a0',2.4);m.luz('AREA',(3.4,-3.2,3.),(0,0,2.),80,'#a8b8ff',2.)
    cs=(('#ffffff',-.86,3.78,.9),('#ff5a4a',1.02,3.98,1.4),('#ffffff',1.16,1.02,1.9),('#ffd15a',-1.0,1.05,2.3))
    for i,(c,x,z,q) in enumerate(cs):
        g=S(q,q+.35,t)
        if g>0:
            V=vacio('com',None,(x,-.35-.1*i,z+.06*math.sin(t*2+i)),(0,.06*math.sin(t*1.5+i),0));V.scale=(g*.62,)*3;mb=m.mat('com'+c,c,.35,coat=.5,emi=.25);caja('cb',(0,0,0),(1.05,.16,.62),mb,V,bis=.075);m.malla('ct',[(-.25,-.07,-.28),(.0,-.07,-.28),(-.30,-.07,-.52),(-.25,.07,-.28),(.0,.07,-.28),(-.30,.07,-.52)],[(0,2,1),(3,4,5),(0,3,5,2),(1,2,5,4)],mb,V,suave=False)
            if i==1:m.esfera('cz',lambda a,b,w:(a*.17,-.09+b*.05,(.88*w+.66*abs(a)**.72-.34)*.17),m.mat('blancoc','#ffffff',.3,emi=.6),V,64,40)
            else:
                for w in(-.26,0,.26):m.bola('cp',(w,-.09,0),(.075,.03,.075),m.mat('puntos','#3a4a86',.4),V,nu=20,nv=14)
    cam((lp(-.65,.35,e),lp(-7.4,-6.4,k),lp(1.65,2.05,e)),(.06,0,lp(2.15,2.25,e)),(.3,0,2.4),2.8,45,lp(.014,-.01,k));return .45,.25
def e_rayo(t,d):   # el rayo final de siempre
    k=t/d;on=S(.55,.75,t);tq=.03*math.sin(t*43)*on;R=m.muchacho('enojo',pos=(-.75,0,-.40),giro=.98,inclina=lp(.22,-.30,S(.1,.6,t)),rodillas=True,cierra=1-S(.35,.55,t),t=t,brazos={-1:[(-.44,0,1.58),(-.80,.16,1.34),(-.98,-.06,1.10)],1:[(.44,0,1.58),(.80,.16,1.34),(.98,-.06,1.10)]})
    if on>0:m.rayo(MB(),g=on*(1+.10*math.sin(t*31)))
    m.roca('piso',(0,1,-.42),3.2,2,'#5a2030')
    for i,(x,y,r) in enumerate([(-4.2,6,2.4),(5.2,9,3.4),(-7,14,5),(9,18,6),(-2.9,-1.6,.5),(2.7,-1.1,.36)]):m.roca('r%d'%i,(x,y,-.6),r,i+20,'#4a1626',1.25)
    m.cielo([(-1,'#1a0410'),(-.05,'#ff5a3a'),(.10,'#ff3a35'),(.35,'#a8152e'),(.7,'#3a0a24'),(1,'#12040f')],.5,sol=((.30,1,.06),'#ffd0b0',.05,9));m.luz('SUN',(-2,14,4),(0,0,1),3.5,'#ff8a60',ang=.05);m.luz('AREA',(4,-4,4.5),(-.6,0,1.6),lp(120,620,on),'#ff3a3a',1.6);m.luz('AREA',(-4,-5,3),(-.6,0,1.4),260,'#7a8cff',3);m.neblina(.006,'#ff7a70',60,.5,-.6,14);m.chispas('ch',((-4,4),(-3,6),(-.3,6)),380,'#ff9a4a',.0075,5,18,t=t,vel=1.4)
    if t<2.15:cam((lp(.70,.35,t/2.15)+tq,lp(-5.2,-6.6,S(.4,1.5,t)),lp(1.35,1.0,t/2.15)+tq),(lp(-.15,.05,S(.4,1.5,t)),0,lp(1.85,1.75,t/2.15)),(-.5,-.3,2),2.8,42,lp(-.02,.02,t/2.15)+tq*.4)
    elif t<3.75:u=(t-2.15)/1.6;cam((lp(1.55,1.05,u)+tq,lp(-3.3,-2.75,u),lp(1.55,1.85,u)+tq),(lp(-.30,-.38,u),-.25,lp(2.12,2.16,u)),(-.35,-.4,2.1),2.2,45,lp(.05,-.02,u)+tq*.5)
    else:u=(t-3.75)/(d-3.75);cam((lp(1.9,1.2,u)+tq,lp(-9.0,-11.0,u),lp(.55,.9,u)+tq),(lp(.75,.95,u),0,lp(2.35,2.75,u)),(-.5,-.3,2),3.2,42,lp(-.03,.02,u)+tq*.3)
    return .55,.0
A0=13.7083;FPS=24
ESC=[(e_tunel,13.7083),(e_osito,16.45),(e_corazones,18.85),(lambda t,d:e_corazones(t,d,True),21.12),(e_doom,24.05),(e_familia,25.55),(e_cometas,28.25),(e_golpe,32.35),(e_solo,34.25),(e_pone,36.2),(e_sombra,38.1),(e_lagrima,39.8),(e_tuya,42.35),(e_bien,44.2),(e_puerta,48.45),(e_rompe,52.4),(e_cara,55.45),(e_rayo,57.05),(e_abre,63.05)];FINV=67.0   # el rayo entra en la pausa de 57.05; la invitacion de la voz se corre 6 segundos
def cuadro(q,f,w,n,gpu):
    s=A0+q/FPS;i=max(j for j,(_,a) in enumerate(ESC) if s>=a-1e-6);fn,a=ESC[i];b=ESC[i+1][1] if i+1<len(ESC) else FINV;m.limpia();br,ex=fn(s-a,b-a);disco();m.saca(f,w,n,gpu,brillo=br,contraste='AgX - Medium High Contrast',expo=ex)
f,w,n=A[0],int(A[1]),int(A[2]);gpu='gpu' in A;t0=time.time();u=A[-1]
if '-' in u and u.replace('-','').isdigit():
    a,b=map(int,u.split('-'));os.makedirs(f,exist_ok=True)
    for q in range(a,b+1,int(os.environ.get('PASO','1'))):
        g=os.path.join(f,'%04d.png'%q)
        if os.path.exists(g):continue
        cuadro(q,g+'.tmp.png',w,n,gpu);os.replace(g+'.tmp.png',g);print('CUADRO',q,round(time.time()-t0,1),flush=True)
else:
    for x in u.split(','):q=round((float(x)-A0)*FPS);cuadro(q,f.replace('%',x),w,n,gpu);print('SEG',x,round(time.time()-t0,1),flush=True)
