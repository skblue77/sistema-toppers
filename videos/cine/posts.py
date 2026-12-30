"""Publicaciones de «proyeccion» (foto con texto, 4:5) con el muchacho en 3D.
python posts.py escena salida.png ancho muestras [gpu]    escenas: pared pinguino lagartija luna anio
El texto se pone despues con texto_posts.py, asi se cambia una frase sin volver a renderizar (menos en «pared», que va proyectada)."""
import sys,os,time,math,random;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import muneco as m,bpy
from mathutils import Vector,Euler
A=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
e,f,w,n=A[0],A[1],int(A[2]),int(A[3]);gpu='gpu' in A;t0=time.time();m.limpia()
pi=math.pi
def fin(**k):m.saca(f,w,n,gpu,alto=w*5//4,**k)
def caja(nn,c,t,ma,padre=None,bis=.03,rot=(0,0,0)):
    V=[(x*t[0]/2,y*t[1]/2,z*t[2]/2) for x in(-1,1) for y in(-1,1) for z in(-1,1)]
    o=m.malla(nn,V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],ma,padre,suave=False,bis=bis);o.location=c;o.rotation_euler=rot;return o
def plano(nn,P,ma):
    return m.malla(nn,P,[(0,1,2,3)],ma,suave=False)
def piso_madera():
    ra=random.Random(4)
    for i in range(-9,10):caja('t%d'%i,(i*.62,0,-.05+ra.uniform(-.004,.004)),(.61,16,.1),m.mat('madera%d'%(i%3),('#5a3a34','#66423a','#50332f')[i%3],.42,coat=.25,bump=(3,.15,'ruido')),bis=.012)
def pinguino(pos,giro=0,k=1,sube=-.25):
    R=bpy.data.objects.new('pin',None);m.col(R);R.location=pos;R.rotation_euler=(0,0,giro);R.scale=(k,)*3
    ne=m.mat('pn','#20263a',.45,sheen=.5,coat=.15);bl=m.mat('pb','#fbf6ea',.6,sheen=.4);na=m.mat('pna','#ff9a2e',.4,coat=.4);oj=m.mat('iris','#1b0f22',.08,coat=1);br=m.mat('brillo','#ffffff',.2,emi=1.6)
    m.esfera('pc',lambda x,y,z:(x*.52*(1-.22*m.S(0,1,z)),y*.46*(1-.18*m.S(0,1,z)),.72+z*.72),ne,R)
    m.esfera('pp',lambda x,y,z:(x*.41,-.13+y*.385,.66+z*.58),bl,R)
    K=bpy.data.objects.new('pk',None);m.col(K,R);K.location=(0,0,1.42);K.rotation_euler=(sube,0,0)
    m.bola('ph',(0,0,.14),(.45,.42,.42),ne,K)
    for s in(-1,1):
        m.bola('pcara',(s*.16,-.15,.12),(.205,.29,.24),bl,K);m.bola('po',(s*.17,-.415,.17),(.062,.03,.075),oj,K);m.bola('pbr',(s*.17-.02,-.445,.20),(.02,.01,.022),br,K)
        o=m.bola('pal',(0,0,-.34),(.09,.20,.40),ne,R);o.location=(s*.50,0,1.10);o.rotation_euler=(0,-s*.42,0)
        m.esfera('ppie',lambda x,y,z,s=s:(s*.20+x*.17,-.22+y*.26,max(0,.06+z*.07)),na,R)
        m.bola('pch',(s*.27,-.35,.02),(.07,.03,.05),m.mat('pche','#ff8f8a',.6),K)
    m.esfera('ppico',lambda x,y,z:(x*.105*(1-.5*m.S(0,1,-y)),-.47+y*.17,.05+z*.065),na,K)
def lagartija(pos,giro):
    R=bpy.data.objects.new('lag',None);m.col(R);R.location=pos;R.rotation_euler=(0,0,giro);v=m.mat('lv','#58c04a',.38,coat=.5,sss=.1,bump=(40,.25,'ruido'));cr=m.mat('lc','#d8e88a',.5);oj=m.mat('iris','#1b0f22',.08,coat=1);br=m.mat('brillo','#ffffff',.2,emi=1.6)
    m.tubo('lcu',[(0,.50,.17),(.05,.18,.20),(-.03,-.18,.21),(0,-.46,.25)],.17,v,R,R=[.55,1.05,1.05,.8])
    m.esfera('lca',lambda x,y,z:(x*.21*(1-.25*m.S(0,1,-y)),-.68+y*.30,.32+z*.165),v,R)
    m.bola('lmu',(0,.53,.17),(.085,.035,.085),m.mat('lmun','#e8807a',.4),R)
    for s in(-1,1):
        m.bola('lo',(s*.155,-.70,.42),(.085,.09,.09),m.mat('blanco','#fbf8f4',.12,coat=.8),R);m.bola('li',(s*.20,-.745,.435),(.05,.055,.062),oj,R);m.bola('lb',(s*.225,-.79,.46),(.017,.014,.018),br,R)
        for y,d in((-.28,-.16),(.30,.14)):
            m.tubo('lp',[(s*.10,y,.18),(s*.34,y+d*.3,.20),(s*.43,y+d,.05)],.058,v,R);
            for q in(-1,0,1):m.tubo('ld',[(s*.43,y+d,.035),(s*(.52-.02*abs(q)),y+d-.05+q*.075,.022)],.022,v,R)
def cola(pos,giro):
    R=bpy.data.objects.new('col',None);m.col(R);R.location=pos;R.rotation_euler=(0,0,giro);v=m.mat('lv','#58c04a',.38)
    m.tubo('co',[(0,0,.09),(.22,-.10,.11),(.45,.06,.17),(.68,.16,.12),(.84,.0,.13),(.80,-.14,.22)],.095,v,R,R=[1,.95,.8,.6,.38,.1]);m.bola('cm',(-.02,0,.09),(.035,.085,.085),m.mat('lmun','#e8807a',.4),R)
def imagen_texto():
    from PIL import Image,ImageDraw,ImageFont
    W,H=1600,1120;im=Image.new('RGB',(W,H),(255,240,214));d=ImageDraw.Draw(im)
    def F(t,g):q=ImageFont.truetype(os.environ.get('FUENTE','/home/user/f/M.ttf'),t);q.set_variation_by_axes([g]);return q
    y=105
    for l in('En este mundo','todo se','proyecta.'):d.text((110,y),l,font=F(178,900),fill=(6,3,10));y+=200
    d.text((110,y+70),'Menos tú, claro.',font=F(118,800),fill=(165,0,16));p='/tmp/pared_texto_%d.png'%os.getpid();im.save(p);return p
def pared():
    piso_madera();plano('muro',[(-9,2.6,-.1),(9,2.6,-.1),(9,2.6,9),(-9,2.6,9)],m.mat('muro','#3b3560',.9,bump=(2.5,.12,'ruido')))
    X,Z,a,b=.05,5.05,5.5,3.85
    P=[(X-a/2,2.56,Z-b/2),(X+a/2,2.56,Z-b/2),(X+a/2,2.56,Z+b/2),(X-a/2,2.56,Z+b/2)]
    ma=m.mat('luzp','#ffffff');o=plano('proy',P,ma);u=o.data.uv_layers.new();[setattr(u.data[i],'uv',c) for i,c in enumerate([(0,0),(1,0),(1,1),(0,1)])]
    t=ma.node_tree;im=t.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(imagen_texto());b_=t.nodes['Principled BSDF'];b_.inputs['Base Color'].default_value=(0,0,0,1);t.links.new(im.outputs[0],b_.inputs['Emission Color']);b_.inputs['Emission Strength'].default_value=1.3
    m.muchacho('feliz',pos=(-1.15,.2,0),giro=.62,inclina=-.10,mira=(.5,.55))
    # banquito y proyector, apuntando a la pared
    ma2=m.mat('mbanco','#8a5a3c',.5,coat=.2);caja('ban',(1.55,-.5,.92),(1.15,.95,.10),ma2)
    for x in(-1,1):
        for y in(-1,1):caja('pt',(1.55+x*.46,-.5+y*.36,.45),(.10,.10,.9),ma2)
    G=bpy.data.objects.new('pry',None);m.col(G);G.location=(1.55,-.5,1.30);G.rotation_euler=(.42,0,.30)
    ro=m.mat('pro','#c9303c',.32,coat=.6);cr=m.mat('prc','#ffe9cc',.4,coat=.4);me=m.mat('pme','#c8ccd4',.22,metal=1)
    caja('pc1',(0,0,0),(.62,.80,.46),ro,G,bis=.07);caja('pc2',(0,-.41,0),(.44,.03,.28),cr,G,bis=.01)
    m.tubo('len',[(0,.40,.02),(0,.62,.02)],.15,me,G);m.bola('lz',(0,.63,.02),(.12,.03,.12),m.mat('lzz','#fff0c8',emi=25),G)
    for y,r in((-.28,.33),(.34,.27)):
        o=m.tubo('rol',[(-.05,0,0),(.05,0,0)],r,m.mat('prol','#2a2638',.35,coat=.4),G);o.location=(.0,y,.23+r+.02);m.tubo('ro2',[(-.07,y,.25+r),(.07,y,.25+r)],r*.30,cr,G)
        for q in range(5):m.tubo('ro3',[(-.056,y+math.cos(q*1.2566)*r*.64,.25+r+math.sin(q*1.2566)*r*.64),(.056,y+math.cos(q*1.2566)*r*.64,.25+r+math.sin(q*1.2566)*r*.64)],r*.17,me,G)
    # haz de luz
    L=G.matrix_basis@Vector((0,.62,.02));V=[tuple(L)]+[(p[0],2.5,p[2]) for p in P];ha=bpy.data.materials.new('haz');ha.use_nodes=True;t=ha.node_tree;N=t.nodes;N.remove(N['Principled BSDF']);em=N.new('ShaderNodeEmission');em.inputs[0].default_value=m.C('#ffe2b0');em.inputs[1].default_value=1;tr=N.new('ShaderNodeBsdfTransparent');mx=N.new('ShaderNodeMixShader');mx.inputs[0].default_value=.012;t.links.new(tr.outputs[0],mx.inputs[1]);t.links.new(em.outputs[0],mx.inputs[2]);t.links.new(mx.outputs[0],N['Material Output'].inputs['Surface'])
    o=m.malla('haz',V,[(0,1,2),(0,2,3),(0,3,4),(0,4,1)],ha,suave=False);o.visible_shadow=False
    m.chispas('polvo',((-2.2,2.4),(1.0,2.3),(1.4,3.4)),50,'#ffe2b0',.007,4,5)
    m.cielo([(-1,'#141026'),(1,'#1d1838')],.5);m.luz('AREA',(-4,-5,4.5),(-1,0,1.8),330,'#ffd9c0',2);m.luz('AREA',(4,-4,3),(1.4,0,1.4),130,'#8f9bff',2);m.luz('AREA',(0,2.2,4.2),(-.6,-1,1.5),120,'#ffe2b0',3)
    m.camara((.1,-10.2,2.55),(.05,0,3.12),46,10.3,3.2);fin(brillo=.10)
def pinguino_():
    m.muchacho('susto',pos=(-1.02,-.1,.15),giro=.42,inclina=.05,mira=(.75,-.5),ladea=.05);pinguino((1.0,-.35,.17),-.52,1.12,-.36)
    hi='#dcebf5'
    for i,(x,y,r) in enumerate([(0,.35,2.75),(-5.4,6,2.2),(5.6,9,3),(3.6,-3.2,.55),(-3.1,-2.4,.5)]):m.roca('h%d'%i,(x,y,-.30 if r>1 else -.25),r,i+3,hi,.55)
    for i,(x,y,r) in enumerate([(-11,34,7),(1,44,6),(13,38,9)]):m.roca('ice%d'%i,(x,y,-2),1,i+30,'#cfe2f2',1).scale=(r,r,r*1.0)
    for a in bpy.data.objects:
        if a.name.startswith('ice'):a.location=(0,0,0)
    m.mar(4,'#1a6a8c',.35,-.22,rep=5,res=10,tam=26)
    m.cielo([(-1,'#2a4a7a'),(-.02,'#ffd9c8'),(.07,'#ffc4bd'),(.22,'#b59ad6'),(.5,'#5a6fc0'),(1,'#24356f')],.8,sol=((-.5,1,.10),'#ffe2b8',.05,18))
    m.luz('SUN',(-7,12,4),(0,0,1),2.6,'#ffc59a',ang=.04);m.luz('AREA',(4,-6,5),(0,0,1.6),420,'#dfe6ff',3);m.luz('AREA',(-4,-4,2),(-.5,0,1.8),150,'#ffc9a8',2)
    m.chispas('nieve',((-5,5),(1.2,10),(0,9)),190,'#ffffff',.013,9,2.5)
    m.camara((.0,-10.0,1.7),(.0,0,2.45),50,9.9,2.8);fin(brillo=.2)
def lagartija_():
    piso_madera();mu=m.mat('muro','#46507e',.9,bump=(2.5,.12,'ruido'));plano('muro',[(-9,2.4,-.1),(9,2.4,-.1),(9,2.4,9),(-9,2.4,9)],mu);caja('zoc',(0,2.36,.17),(18,.08,.36),m.mat('zoc','#2f3560',.5,coat=.2))
    m.muchacho('triste',pos=(-.75,.5,0),giro=.18,inclina=.10,mira=(.1,-.85),brazos={-1:[(-.44,0,1.58),(-.60,-.24,1.20),(-.15,-.60,1.27)],1:[(.44,0,1.58),(.60,-.24,1.20),(.15,-.60,1.27)]})
    G=bpy.data.objects.new('tel',None);m.col(G);G.location=(-.75,.5,0);G.rotation_euler=(0,0,.18);T=bpy.data.objects.new('tel2',None);m.col(T,G);T.location=(0,-.72,1.42);T.rotation_euler=(-.55,0,0)
    caja('fon',(0,0,0),(.34,.05,.64),m.mat('fon','#23263a',.25,coat=.8),T,bis=.02);caja('pan',(0,.028,0),(.30,.006,.58),m.mat('pant','#9fd0ff',emi=7),T,bis=0)
    m.bola('cam',(-.09,-.03,.22),(.045,.02,.045),m.mat('cama','#0c0d14',.1,coat=1),T)
    l=m.luz('AREA',(-.68,-.42,1.62),(-.72,.45,2.5),13,'#8fc4ff',.35)
    lagartija((1.42,-1.45,0),1.0);cola((-.75,-1.85,0),.12)
    # luz de la ventana sobre la pared
    s=Vector((5.2,-6.2,5.4));d=Vector((.9,2.4,2.5));m.luz('SPOT',s,d,11000,'#ffb06a',.02);sp=bpy.data.objects[-1] if 0 else [o for o in bpy.data.objects if o.name.startswith('SPOT')][0];sp.data.spot_size=.75;sp.data.shadow_soft_size=.02
    q=(d-s).normalized();E=bpy.data.objects.new('mar',None);m.col(E);E.location=s+q*1.0;E.rotation_euler=q.to_track_quat('-Z','Y').to_euler();ng=m.mat('ng','#000000',1)
    A1,B1,g,G1=.17,.21,.011,1.2
    for c,t in([((-(A1+G1)/2,0,0),(G1-A1,3,.01)),(((A1+G1)/2,0,0),(G1-A1,3,.01)),((0,(B1+G1)/2,0),(3,G1-B1,.01)),((0,-(B1+G1)/2,0),(3,G1-B1,.01)),((0,0,0),(g,1,.01)),((0,.04,0),(1,g,.01))]):caja('mv',c,t,ng,E,bis=0)
    m.cielo([(-1,'#1a2044'),(1,'#2a3468')],.55);m.luz('AREA',(-4,-6,5),(0,0,1.4),210,'#93a5ff',3);m.luz('AREA',(3.6,-4.5,2.2),(1.2,-1,.3),170,'#ffd0a0',1.5)
    m.camara((.15,-10.2,2.6),(.15,0,2.42),50,10.2,3.2);fin(brillo=.3)
def luna():
    m.muchacho('triste',pos=(-.75,0,.27),giro=pi-.62,inclina=-.12,mira=(.2,.5));m.roca('r',(-.75,.1,.0),1.5,3,'#4a4a6e')
    for i,(x,y,r) in enumerate([(-4.2,4,1.1),(4.3,8,1.2),(2.7,-1.8,.4)]):m.roca('r%d'%i,(x,y,-.25),r,i+7,'#3a3a5c')
    m.mar(4,'#0c2a50',.4,-.15,rep=6,res=10,tam=26)
    lu=m.mat('luna','#f4ead2',.9,emi=0,bump=(1.2,.6,'ruido'));t=lu.node_tree;b=t.nodes['Principled BSDF'];no=t.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=2.2;no.inputs['Detail'].default_value=6;co=t.nodes.new('ShaderNodeTexCoord');r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.40;r.color_ramp.elements[1].position=.60;r.color_ramp.elements[0].color=m.C('#b9a88f');r.color_ramp.elements[1].color=m.C('#fff3d8');t.links.new(co.outputs['Object'],no.inputs['Vector']);t.links.new(no.outputs['Fac'],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=1.15;b.inputs['Base Color'].default_value=(0,0,0,1)
    o=m.bola('luna',(0,0,0),1,lu,nu=96,nv=64);o.location=(11.5,70,14.8);o.scale=(8.2,)*3
    m.chispas('est',((-45,45),(80,90),(4,70)),320,'#dfe6ff',.10,12,5)
    m.cielo([(-1,'#070b20'),(-.02,'#3f5a9a'),(.10,'#2b3f80'),(.35,'#141d4c'),(1,'#080b22')],.7,sol=((.155,1,.32),'#9fb4ff',.4,.25))
    m.luz('SUN',(11,70,23),(0,0,1),2.2,'#dfe4ff',ang=.05);m.luz('AREA',(-5,-5,4),(-.6,0,1.6),240,'#7f8fff',3);m.luz('AREA',(3,-4,2.5),(-.6,0,1.9),110,'#ffc79a',1.5);m.luz('AREA',(2.6,3,4),(-.7,0,2.4),260,'#fff0d0',1.2)
    m.camara((.1,-10.2,1.5),(.1,0,2.55),50,10.2,3.2);fin(brillo=.35)
def cohete(c,r,co,sem,k=1):
    ra=random.Random(sem);ma=m.mat('co'+co,co,emi=10*k);bl=m.mat('cob','#fff4e0',emi=16)
    for i in range(46):
        z=1-2*(i+.5)/46;a=i*2.39996;q=math.sqrt(1-z*z);d=Vector((q*math.cos(a),q*math.sin(a),z));l=r*ra.uniform(.82,1.05);g=Vector((0,0,-1))*r*.16
        P=[Vector(c)+d*l*.25,Vector(c)+d*l*.65+g*.3,Vector(c)+d*l+g];m.tubo('cz',[tuple(p) for p in P],.030*r/2.4,ma,R=[.25,.7,1.25],res=2);m.bola('cp',tuple(P[2]),.055*r/2.4,bl,nu=10,nv=6)
def anio():
    m.muchacho('enojo',pos=(-.95,0,-.42),giro=.98,inclina=-.27,rodillas=True,brazos={-1:[(-.44,0,1.58),(-.80,.16,1.34),(-.98,-.06,1.10)],1:[(.44,0,1.58),(.80,.16,1.34),(.98,-.06,1.10)]});m.rayo(bpy.data.objects['m_cab'],g=.8)
    m.roca('piso',(-.5,.8,-.45),2.7,2,'#3a3260');m.mar(5,'#101a48',.35,-.55,rep=6,res=10,tam=26)
    for i,(x,y,r) in enumerate([(-5.6,9,2.2),(6.2,12,3),(2.9,-1.5,.4)]):m.roca('r%d'%i,(x,y,-.6),r,i+20,'#2c2650',1.1)
    cohete((2.6,16,6.1),2.5,'#ff3a4a',1);cohete((-4.6,20,6.6),2.3,'#ffb43a',2);cohete((6.9,26,9.6),2.2,'#4ab4ff',3);cohete((-1.2,30,4.7),1.7,'#c46aff',4)
    m.cielo([(-1,'#080a20'),(-.02,'#5a3a86'),(.12,'#36296e'),(.4,'#171a48'),(1,'#090a20')],.75);m.chispas('est',((-30,30),(60,70),(4,45)),160,'#dfe6ff',.07,12,4)
    m.luz('AREA',(4,-4,4.5),(-.6,0,1.6),420,'#ff5a5a',1.6);m.luz('AREA',(-4,-5,3),(-.8,0,1.4),330,'#8f9cff',3);m.luz('AREA',(-3.5,4,4.5),(-.9,0,1.9),420,'#ffb060',1.4)
    m.chispas('ch',((-4,4),(.8,6),(-.3,5)),130,'#ffb46a',.008,5,14)
    m.camara((.2,-10.0,1.5),(.2,0,2.75),50,10,3.2);fin(brillo=.5)
{'pared':pared,'pinguino':pinguino_,'lagartija':lagartija_,'luna':luna,'anio':anio}[e]();print('SEG',e,round(time.time()-t0,1))
