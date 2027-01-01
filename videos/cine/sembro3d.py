"""«Lo que sembro este señor» (short de 51 s, 3D): un bosque de robles con un claro en forma de corazon.
blender -b --python sembro3d.py -- salida ancho muestras [gpu] segundos|a-b"""
import os;_b=os.path.join(os.path.dirname(os.path.abspath(__file__)),'base_corto.py');exec(open(_b,encoding='utf-8').read())
import numpy as np
_q=open(os.path.join(AQ,'silla3d.py'),encoding='utf-8').read();exec(_q[_q.index('LADO=lambda'):_q.index('# ---------- la gente')]);exec(_q[_q.index('_MOL={}'):_q.index('POSES=dict')]);exec(_q[_q.index('def sentada'):_q.index('def confeti')])
TAU=2*math.pi
def boina(n,c='#5a5a4a'):
    K=OB(n+'_cab');ma=m.mat('boina'+c,c,.9,sheen=.5,bump=(22,.4,'tejido'));m.esfera(n+'_boi',lambda x,y,z:(x*.76,y*.74+.03,2.93+(z*.42 if z>0 else z*.06)),ma,K,44,28);m.esfera(n+'_vis',lambda x,y,z:(x*.44,-.64+y*.26,2.93+z*.035-.07*x*x-.03*S(-.2,-1,y)),ma,K,36,14);quita(n+'_mecha')
def winston(gesto='serio',n='wi',gafas=False,**q):   # granjero mayor: canas, bigote, boina y sueter verde (una caricatura general, no un retrato)
    c='#d8d8d4';R=m.muchacho(gesto,n=n,pelo=c,sueter=('#5f7d4a','#50693e'),bufanda=False,**q);K=OB(n+'_cab');ma=bpy.data.materials['pelo'+c]
    for e in(-1,1):m.tubo(n+'_bigo',[(e*.01,m.frente(0,2.27)-.03,2.275),(e*.11,m.frente(.1,2.255)-.050,2.262),(e*.24,m.frente(.2,2.19)-.035,2.205)],.052,ma,K,R=[.85,1.1,.35])
    boina(n);return R
def janet(gesto='feliz',n='ja',**q):return mujer(n,'#c8b8a0',gesto,.78,sueter=('#a88ac8','#9276b4'),**q)
def piloto(gesto='feliz',n='pi',**q):
    R=m.muchacho(gesto,n=n,pelo='#7a4a2a',sueter=('#d8863a','#c0742e'),bufanda=False,**q);K=OB(n+'_cab');
    for s in(-1,1):m.bola(n+'_len',(s*.24,-.66,3.06),(.20,.07,.15),m.mat('lentev','#2a3a4a',.08,coat=1),K);m.tubo(n+'_lar',[(s*.24+.20*math.cos(i*TAU/16),-.70,3.06+.15*math.sin(i*TAU/16)) for i in range(17)],.03,m.mat('oro','#e0a030',.22,metal=1),K,res=2)
    return R
# ---------- el campo visto de cerca y desde el aire
RH,CX,CY=26.,0.,0.
def corazon_(x,y,g=0.):   # dentro del claro (g: margen); la punta mira a +y, donde esta la casa de ella
    X=(x-CX)/(RH+g);Y=-(y-CY)/(RH+g);return (X*X+Y*Y-1)**3-X*X*Y**3<0
def arbol_molde(i):
    if ('ar',i) not in _MOL:
        R=vacio('mo');ra=random.Random(40+i);c=('#4f8a3c','#5b9a42','#447a3a','#6aa044')[i];co=m.mat('cop%d'%i,c,.9);m.tubo('tr',[(0,0,-.3),(.05,0,.9),(0,0,1.8)],.17,m.mat('cort','#6b4a30',.9),R,R=[1.4,1,.7],res=1)
        for j in range(7):a=j*.95+ra.random();r=.66*(j<6);h=ra.uniform(.62,.98);m.bola('ho',(r*math.cos(a),r*math.sin(a),2.25+.55*ra.random()+.6*(j==6)),(h,h,h*.86),co,R,nu=16,nv=11)
        bpy.context.view_layer.update();_MOL[('ar',i)]=funde(R)
        for o in [R]+list(R.children_recursive):bpy.data.objects.remove(o)
    V,LV,LS,MI,mats=_MOL[('ar',i)];me=bpy.data.meshes.new('arb');me.vertices.add(len(V));me.vertices.foreach_set('co',V.ravel());me.loops.add(len(LV));me.loops.foreach_set('vertex_index',LV);me.polygons.add(len(LS));me.polygons.foreach_set('loop_start',LS)
    for x in mats:me.materials.append(m.mat(x,{'cop0':'#4f8a3c','cop1':'#5b9a42','cop2':'#447a3a','cop3':'#6aa044'}.get(x,'#6b4a30'),.9,bump=(3,1.,'ruido') if x[:3]=='cop' else None))
    me.polygons.foreach_set('material_index',MI);me.polygons.foreach_set('use_smooth',np.ones(len(LS),bool));me.update(calc_edges=True);return me
def brote_molde():   # roblecito recien sembrado con su estaca
    R=vacio('mo');t_=m.mat('tallo','#6a7a3a',.7);h=m.mat('hojab','#6fb044',.6);m.tubo('t',[(0,0,0),(.03,0,.5),(0,0,.95)],.035,t_,R,res=1);m.tubo('e',[(.20,.05,-.1),(.20,.05,1.05)],.035,m.mat('estaca','#b08a5a',.8),R,res=1)
    for j in range(7):a=j*2.4;z=.42+.09*j;m.bola('h',(.17*math.cos(a),.17*math.sin(a),z),(.15,.15,.06),h,R,nu=10,nv=7)
    bpy.context.view_layer.update();D=funde(R)
    for o in [R]+list(R.children_recursive):bpy.data.objects.remove(o)
    V,LV,LS,MI,mats=D;me=bpy.data.meshes.new('bro');me.vertices.add(len(V));me.vertices.foreach_set('co',V.ravel());me.loops.add(len(LV));me.loops.foreach_set('vertex_index',LV);me.polygons.add(len(LS));me.polygons.foreach_set('loop_start',LS);[me.materials.append(bpy.data.materials[x]) for x in mats];me.polygons.foreach_set('material_index',MI);me.polygons.foreach_set('use_smooth',np.ones(len(LS),bool));me.update(calc_edges=True);return me
def bosque(esc=lambda x,y,q:1.,X=(-70,70),Y=(-60,64),paso=3.3,hueco=True,fuera=None,brotes=False,k=1.7,g=1.6,sem=7):   # miles de robles; esc: tamaño de cada uno
    M_=[brote_molde()] if brotes else [arbol_molde(i) for i in range(4)];co=bpy.context.scene.collection.objects;ra=np.random.default_rng(sem);nx=int((X[1]-X[0])/paso);ny=int((Y[1]-Y[0])/(paso*.9));n=0
    for j in range(ny):
        for i in range(nx):
            w=ra.random(4);x=X[0]+paso*(i+.5*(j%2))+(w[0]-.5)*paso*.5*(not brotes);y=Y[0]+paso*.9*j+(w[1]-.5)*paso*.5*(not brotes)
            if hueco and corazon_(x,y,g):continue
            if fuera and fuera(x,y):continue
            s=esc(x,y,w[3])*(.82+.36*w[2])*k
            if s<.02:continue
            o=bpy.data.objects.new('ar',M_[int(w[3]*len(M_))]);co.link(o);o.location=(x,y,0);o.rotation_euler=(0,0,w[0]*6.28);o.scale=(s,s,s*(.92+.16*w[1]));n+=1
    return n
def campina(hora='oro',sol=(-16,-34,16),fs=3.4,lejos=True,cs='#ffd8a0',claro='#8fc455'):   # parches de campo ingles hasta el horizonte
    c,f=CIELOS[hora];m.cielo(c,f,sol=((sol[0],sol[1],sol[2]),'#ffe2b0',.045,10) if hora in('oro','alba') else None);ra=random.Random(4);V=[];ve=('#7fa848','#a8b850','#6a9a44','#c9b45a','#8ab04e','#93a84a')
    m.malla('piso',[(-600,-600,-.12),(600,-600,-.12),(600,700,-.12),(-600,700,-.12)],[(0,1,2,3)],m.mat('pisog','#7a9a4c',.95),suave=False)
    if lejos:
        for j in range(-5,13):
            x=-330+ra.uniform(-20,20)
            while x<330:
                w=ra.uniform(34,70);h=40;y=j*h
                if not(-75<x+w/2<75 and -66<y+h/2<70):m.malla('parche',[(x,y,-.06),(x+w-2,y,-.06),(x+w-2,y+h-2,-.06),(x,y+h-2,-.06)],[(0,1,2,3)],m.mat('par%d'%ra.randrange(6),ve[0],.95) if 0 else (lambda q:m.mat('par%d'%q,ve[q],.95,bump=(.5,.6,'ruido')))(ra.randrange(6)),suave=False)
                x+=w
    m.malla('claro',[(-72,-62,0),(72,-62,0),(72,66,0),(-72,66,0)],[(0,1,2,3)],m.mat('claro_'+claro,claro,.95,sheen=.4,bump=(1.2,.8,'ruido')),suave=False);m.luz('SUN',(sol[0]*3,sol[1]*3,max(16,sol[2])*3),(0,0,0),fs,cs,ang=.03)
def casita_ella(P,k=3.,g=0.,on=True):p.casa(P,on,(0,0,g),k,False)
def flores(X,Y,n,sem=3,cs=('#ffffff','#ffd84a','#e8709a','#b48ae0'),k=1.,si=None):
    ra=random.Random(sem);tl=m.mat('tallof','#4f8a3c',.8)
    for i in range(n):
        x,y=ra.uniform(*X),ra.uniform(*Y)
        if si and not si(x,y):continue
        h=ra.uniform(.25,.60)*k;c=ra.choice(cs);m.tubo('tf',[(x,y,0),(x+.03,y,h)],.016*k,tl,None,res=1);m.bola('fl',(x+.03,y,h),(.085*k,.085*k,.05*k),m.mat('flo'+c,c,.6,emi=.1),None,nu=10,nv=7);m.bola('fc',(x+.03,y-.02,h+.03*k),.035*k,m.mat('flce','#f2b53a',.6),None,nu=8,nv=6)
def pasto(X,Y,n,sem=5,c='#7fb04a',h=(.18,.42)):   # matas de pasto en una sola malla
    ra=random.Random(sem);V=[];F=[]
    for i in range(n):x,y=ra.uniform(*X),ra.uniform(*Y);a=ra.random()*TAU;q=ra.uniform(*h);w=.035;k=len(V);V+=[(x-w*math.cos(a),y-w*math.sin(a),0),(x+w*math.cos(a),y+w*math.sin(a),0),(x+.10*math.sin(i),y+.10*math.cos(i*3),q)];F.append((k,k+1,k+2))
    return m.malla('pastoh',V,F,m.mat('pas'+c,c,.9),suave=False)
def globo(P,t=0,k=1.,g=0.,quien='feliz',mira=(0,0),giro=0.,canasta=True,inclina=0.,brazos=None):   # globo aerostatico a rayas
    V=vacio('glo',None,(P[0],P[1],P[2]+.10*math.sin(t*1.3)),(.02*math.sin(t*.9),.02*math.cos(t*.8),g));V.scale=(k,)*3;R0=3.9;cs=('#e0483a','#fff0d8','#f2a83a','#fff0d8');N=24;nv=26
    def perf(v):   # v de 0 (boca) a 1 (arriba)
        z=4.9+v*8.4;r=R0*math.sin(math.pi*min(1,.10+.90*v)**.80)**.86 if v<1 else 0;return max(.02,r),z
    for q in range(4):
        VV=[];FF=[]
        for i in range(N):
            if i%4!=q:continue
            b=len(VV)
            for a in(0,.5,1):
                for j in range(nv+1):r,z=perf(j/nv);an=(i+a)*TAU/N;rr=r*(1+.025*math.sin(a*math.pi));VV.append((rr*math.cos(an),rr*math.sin(an),z))
            FF+=[(b+c*(nv+1)+j,b+(c+1)*(nv+1)+j,b+(c+1)*(nv+1)+j+1,b+c*(nv+1)+j+1) for c in(0,1) for j in range(nv)]
        m.malla('tela',VV,FF,m.mat('tela%d'%(q if q%2==0 else 1),cs[q],.55,sheen=.3,emi=.05),V)
    ca=m.mat('mimbre','#a8743c',.85,bump=(9,1.,'tejido'));cu=m.mat('cuerda','#e8dcc0',.9);W,H=1.25,1.25
    for a,b,c,d in((0,-W,2*W,.12),(0,W,2*W,.12)):caja('can',(a,b,H/2),(c,d,H),ca,V,bis=.05)
    for a in(-W,W):caja('can',(a,0,H/2),(.12,2*W,H),ca,V,bis=.05)
    caja('can',(0,0,.05),(2*W,2*W,.1),ca,V,bis=.02)
    for a,b in((-W,-W),(W,-W),(W,W),(-W,W)):m.tubo('bor',[(a,b,H),(b if a*b>0 else -b,a if a*b>0 else -a,H)] if 0 else [(a,b,H+.02),(-b,a,H+.02)],.10,m.mat('cuero','#6a4028',.55),V,res=1);m.tubo('cu',[(a,b,H),(a*.9,b*.9,4.95)],.025,cu,V,res=1)
    m.tubo('que',[(0,0,4.1),(0,0,4.5)],.16,m.mat('metalq','#8a92a4',.3,metal=.9),V);fl=.6+.4*abs(math.sin(t*11));m.esfera('flam',lambda x,y,z:(x*.17*(1-.5*max(0,z)),y*.17*(1-.5*max(0,z)),4.9+z*.45*fl),m.mat('flamaq','#ffb04a',emi=9),V,20,16);l=m.luz('POINT',(0,0,0),(0,0,0),260*fl*k*k,'#ffb060',.4);l.parent=V;l.location=(0,0,6.2)
    if quien:R=piloto(quien,pos=(0,0,.02),giro=giro,t=t,mira=mira,inclina=inclina,**({'brazos':brazos} if brazos else {}));R.parent=V;R.scale=(.86,)*3
    return V
def oveja(P,g=0.,k=1.,t=0):
    V=vacio('ove',None,P,(0,0,g));V.scale=(k,)*3;la=m.mat('lana','#f4efe4',.95,sheen=.6,bump=(5,1.,'ruido'));ne=m.mat('ovn','#3a3038',.6);ra=random.Random(int(P[0]*7)+9)
    for i in range(12):a=i*TAU/12;m.bola('la',(.42*math.cos(a),.62*math.sin(a),.95+.18*math.sin(i*2.3)),.36,la,V,nu=18,nv=12)
    m.bola('la',(0,0,1.15),(.5,.68,.42),la,V,nu=20,nv=14);b=.10*max(0,math.sin(t*1.3+P[0]));m.bola('oc',(0,-.92,1.20-b),(.21,.30,.24),ne,V,nu=20,nv=14);m.bola('la',(0,-.76,1.42-b),(.24,.20,.16),la,V,nu=16,nv=10)
    for s in(-1,1):m.bola('or',(s*.26,-.82,1.28-b),(.13,.06,.06),ne,V,nu=12,nv=8);m.bola('ooj',(s*.10,-1.16,1.28-b),.05,m.mat('blanco','#fbf8f4',.12,coat=.8),V,nu=12,nv=8);m.bola('ooj',(s*.10,-1.20,1.28-b),.026,m.mat('iris','#1b0f22',.08,coat=1),V,nu=10,nv=6)
    for x in(-.24,.24):
        for y in(-.36,.40):m.tubo('pa',[(x,y,.7),(x,y,0)],.07,ne,V,res=1)
def tractor(P,g=0.,k=1.,t=0):
    V=vacio('tra',None,P,(0,0,g));V.scale=(k,)*3;ro=m.mat('tracr','#c8382c',.3,coat=.7);ne=m.mat('llanta','#22242c',.8,bump=(6,.8,'ruido'));am=m.mat('rin','#f2c230',.4,coat=.5);gr=m.mat('metalq','#8a92a4',.3,metal=.9);caja('cofre',(0,-1.1,1.55),(1.1,2.2,1.0),ro,V,bis=.14);caja('ba',(0,.6,1.15),(1.3,1.5,.7),ro,V,bis=.08);caja('as',(0,.9,1.75),(.9,.7,.16),ne,V,bis=.06);caja('re',(0,1.25,2.1),(.9,.14,.7),ne,V,bis=.06);m.tubo('esc',[(.32,-1.5,2.0),(.32,-1.5,3.0)],.07,gr,V,res=1);m.tubo('vol',[(0,-.05,1.9),(0,.15,2.35)],.04,gr,V,res=1);m.tubo('vol2',[(.30*math.cos(i*TAU/20),.15+.12*math.sin(i*TAU/20),2.35+.26*math.sin(i*TAU/20)) for i in range(21)],.035,ne,V,res=1)
    for s in(-1,1):
        for y,r,w in((.75,1.05,.42),(-1.7,.62,.28)):
            o=torno('ll',[(r*.45,-w/2),(r*.9,-w/2),(r,-w/3),(r,w/3),(r*.9,w/2),(r*.45,w/2)],ne,V,40);o.location=(s*.86,y,r);o.rotation_euler=(0,math.pi/2,0);o=torno('ri',[(.001,-w*.3),(r*.46,-w*.35),(r*.46,w*.35),(.001,w*.3)],am,V,32);o.location=(s*.86,y,r);o.rotation_euler=(0,math.pi/2,0)
        m.bola('fa',(s*.36,-2.2,1.7),(.14,.08,.14),m.mat('farot','#fff4d0',emi=2.),V,nu=16,nv=12)
def banca(P,g=0.,k=1.):
    V=vacio('ban',None,P,(0,0,g));V.scale=(k,)*3;ma=m.mat('maderac','#8a5236',.5,coat=.3,bump=(4,.35,'ruido'))
    for y in(-.26,0,.26):caja('tb',(0,y,.86),(3.3,.23,.09),ma,V,bis=.03)
    for z in(1.25,1.58):caja('tb',(0,.42,z),(3.3,.08,.25),ma,V,bis=.03)
    for x in(-1.4,1.4):
        for y in(-.3,.38):m.tubo('pt',[(x,y,.84),(x,y*1.1,0)],.06,ma,V,res=1)
        m.tubo('pt',[(x,.38,.84),(x,.46,1.75)],.06,ma,V,res=1)
    return V
def sombrero(P,k=1.,rot=(0,0,0),padre=None):   # el sombrero de ella, con cinta lila
    V=vacio('som',padre,P,rot);V.scale=(k,)*3;pa=m.mat('paja','#e8c882',.85,bump=(16,.8,'tejido'));torno('ala',[(.001,.0),(.50,.0),(.95,-.05),(.97,-.02),(.52,.04),(.46,.36),(.30,.46),(.001,.48)],pa,V,56);torno('cin',[(.505,.05),(.515,.05),(.490,.18),(.480,.18)],m.mat('cinta','#a88ac8',.6),V,48);return V
def sentar(n,R):
    quita(n+'_pierna',n+'_zap');pa_=m.mat('pantalon','#232a55');za=m.mat('zapato','#f2f4f8')
    for e in(-1,1):m.tubo(n+'_pi',[(e*.19,0,.84),(e*.21,-.34,.86),(e*.21,-.50,.74),(e*.21,-.52,.34)],.135,pa_,R);m.esfera(n+'_za',lambda x,y,z,e=e:(e*.21+x*.165,-.60+y*.27,.20+max(-.10,z*.115)),za,R)
def nubes(t,n=9,z=(26,44),y=(60,190),sem=2,k=1.):
    ra=random.Random(sem);ma=m.mat('nube','#ffffff',1.,emi=.35)
    for i in range(n):
        x0=ra.uniform(-90,90)+t*.6;yy=ra.uniform(*y);zz=ra.uniform(*z);s=ra.uniform(3,6.5)*k
        for j in range(6):m.bola('nu',(x0+(j-2.5)*s*.75,yy+ra.uniform(-1,1)*s*.3,zz+s*.35*math.sin(j*math.pi/5)),(s*ra.uniform(.6,.95),s*.6,s*ra.uniform(.42,.62)),ma,None,nu=20,nv=14)
LUZ=lambda p_,a,e=300,c='#ffe2b8',ta=1.8:m.luz('AREA',p_,a,e,c,ta)
# ---------- escenas
def e_abre(t,d):   # un señor camina entre los arboles que sembro
    k=t/d;e=S(0,1,k);campina('oro',(14,60,9),3.4,False);bosque(X=(-30,30),Y=(5,78),hueco=False,fuera=lambda x,y:abs(x-1.4*math.sin(y*.07))<4.6,k=1.75);pasto((-7,7),(-6,16),2600);flores((-6,6),(-4,14),60);y=6.5-1.05*t;f=t*5.2;winston('serio',pos=(.25,y,.03*abs(math.sin(f))),giro=.05,t=t,mira=(lp(-.6,.5,e),.7),inclina=-.05,cierra=max(0,1-abs(t-2.4)/.11),brazos={-1:LADO(-1,1.0,.64,.16*math.sin(f)),1:[(.44,0,1.58),(.72,-.15,1.25),(.66,-.35,1.0)]});pasos(f,.34,'wi');pa=m.mat('mangop','#a8743c',.7);V=vacio('pala',OB('wi'),(.68,-.38,1.0),(.10,0,0));m.tubo('mp',[(0,0,-.35),(0,0,1.9)],.045,pa,V,res=1);placa('hp',.42,.55,.05,.12,m.mat('metalq','#8a92a4',.3,metal=.9),V,(0,0,-.60),bis=.01)
    LUZ((-3.4,y-5.5,5),(0,y,2.2),900);LUZ((3.6,y-4.5,3),(0,y,2),260,'#fff0d8');cam((lp(-1.9,.9,e),lp(-5.6,-6.8,e)+.35*(y-6),lp(.9,1.9,e)),(lp(.1,.0,e),8,lp(3.4,3.0,e)),(.2,y-.4,2.2),3.2,34,lp(-.04,.02,k));return .6,.3
def e_globo(t,d):   # alguien paso volando por encima
    k=t/d;e=S(0,1,k);campina('dia',(-20,-30,26),3.6,True,'#fff2d8');nubes(t);bosque(hueco=False,Y=(-10,60),X=(-46,46),fuera=lambda x,y:y<6);globo((lp(-4.5,2.2,k),16,lp(11.0,13.5,e)),t,1.15,.3,'feliz',mira=(-.2,-.9),giro=.0,inclina=.12);cam((lp(-2.5,1.5,e),lp(-14,-12,e),lp(2.2,4.2,e)),(lp(-2.2,1.2,e),16,lp(12.8,17.2,e)),(0,16,14),6.,lp(30,32,e),lp(.05,-.03,k));return .45,.25
def e_winston(t,d):   # granjero en Inglaterra
    k=t/d;e=S(0,1,k);campina('dia',(-22,-30,26),3.3,True,'#fff0d0');nubes(t,7,(20,34),(70,150));tractor((3.0,4.6,0),-.75,1.05,t);ma=m.mat('cerca','#9a7650',.85,bump=(4,.5,'ruido'))
    for i in range(-6,7):caja('pc',(i*1.9,8.5,.75),(.20,.16,1.6),ma,bis=.03)
    for z in(.6,1.15):caja('tc',(0,8.4,z),(24,.08,.20),ma,bis=.02)
    for x,y,g,kk in((-2.7,3.2,.7,.9),(-4.3,5.4,-.4,.85),(-1.9,6.4,2.2,.8),(-5.6,2.6,1.2,.9)):oveja((x,y,0),g,kk,t)
    pasto((-8,8),(-5,8),3000);[arbolito(x,y,0,kk,'#4f8a3c',i) for i,(x,y,kk) in enumerate(((-9,16,2.2),(-4,19,1.9),(8,17,2.3),(13,14,2.),(2,24,2.4)))];winston('feliz',pos=(-.15,0,0),giro=.06,t=t,mira=(0,0),cierra=max(0,1-abs(t-1.7)/.11),ladea=.04*math.sin(t*1.6),brazos={-1:[(-.44,0,1.58),(-.86,-.14,1.45),(-.52,-.34,1.22)],1:[(.44,0,1.58),(.82,-.20,1.9),(.72+.0,-.35,lp(2.0,2.70,S(.5,.9,t)*(1-S(2.1,2.5,t))))]})
    LUZ((-3.4,-6,5.5),(0,0,2.2),520,'#fff0d8');cam((lp(1.9,-.3,e),lp(-8.4,-6.6,e),lp(1.3,2.2,e)),(lp(.3,.0,e),0,lp(1.95,2.15,e)),(0,-.3,2.2),3.2,36,lp(.03,-.015,k));return .5,.2
def e_janet(t,d):   # la silla de ella se queda vacia
    k=t/d;e=S(0,1,k);off=S(d*.42,d*.80,t);m.cielo([(-1,'#4a3a34'),(0,'#b0886a'),(1,'#7a6a78')],lp(.9,.42,off));pi=m.mat('duela','#6a4434',.45,coat=.25,bump=(5,.3,'ruido'))
    for i in range(-9,10):caja('duela_',(i*.62,-1,-.05),(.60,12,.10),pi,bis=.012)
    caja('paredS',(0,2.6,3.6),(16,.2,7.4),m.mat('paredw','#a88a72',.9,bump=(14,.12,'ruido')));vt=m.mat('ventw','#ffe2b0',.3,emi=lp(2.2,.25,off));caja('ven',(-1.9,2.5,3.7),(1.9,.08,2.3),vt,bis=.0);bl=m.mat('zocalo','#efe2cc',.5,coat=.2);[caja('vm',(x,2.42,3.7),(.10,.10,2.4),bl,bis=.01) for x in(-2.85,-1.9,-.95)];[caja('vm',(-1.9,2.42,z),(2.0,.10,.10),bl,bis=.01) for z in(2.5,3.7,4.9)]
    torno('mesar',[(.001,1.52),(1.25,1.52),(1.28,1.60),(.001,1.60)],m.mat('maderac','#8a5236',.4,coat=.35,bump=(4,.35,'ruido')),None,64).location=(0,0,0);m.tubo('pm',[(0,0,1.5),(0,0,.1)],.14,m.mat('maderac','#8a5236'),None,res=1);silla((1.95,.15,0),-math.pi/2+.25,1.25);silla((-1.95,.15,0),math.pi/2-.25,1.25);sombrero((1.95,.12,1.24),.72,(0,.05,.4));lo=m.mat('loza','#f2eee8',.14,coat=.9)
    for s in(-1,1):torno('taz',[(.001,0),(.14,0),(.20,.24),(.18,.24),(.12,.03),(.001,.03)],lo,None,36).location=(s*.62,-.15,1.60);torno('plt',[(.001,0),(.28,.02),(.30,.05),(.001,.03)],lo,None,36).location=(s*.62,-.15,1.60)
    l=m.luz('AREA',(-1.9,2.0,4.4),(1.2,-1.5,.8),lp(1100,90,off),'#ffd49a',2.);l.visible_glossy=False;m.luz('AREA',(-3,-4,4.5),(0,0,1.6),lp(620,230,off),'#ffe2c0' if off<.5 else AZ,2.2);m.luz('SPOT',(2.6,-2.2,5.6),(1.95,.1,1.3),lp(0,1100,off),'#cfe0ff',2.4);cam((lp(-1.0,1.1,e),lp(-6.2,-4.6,e),lp(3.3,2.9,e)),(lp(.0,1.35,e),.1,lp(1.75,1.55,e)),(1.5,0,1.5),2.8,38,lp(-.025,.015,k));return .5,lp(.35,.15,off)
def e_boda(t,d):   # treinta y tres años juntos: los dos de espaldas, mirando el campo
    k=t/d;e=S(0,1,k);campina('oro',(3,60,8),3.2,True);[arbolito(x,y,0,kk,'#4f8a3c',i) for i,(x,y,kk) in enumerate(((-9,16,2.4),(-5,26,2.2),(8,20,2.5),(13,15,2.),(5,34,2.4)))];banca((0,0,0),math.pi,1.1);pasto((-7,7),(-5,10),2600);flores((-6,6),(-3,9),90,4);z=.28;r=.012*math.sin(t*2)
    R=winston('feliz',pos=(-.62,0,z),giro=math.pi-.10,t=t,ladea=.13+r,brazos={-1:LADO(-1,1.15,.55,-.35),1:[(.44,0,1.58),(.70,-.30,1.30),(.46,-.55,1.05)]});R.scale=(.86,)*3;sentar('wi',R);R=janet(pos=(.62,0,z),giro=math.pi+.10,t=t,ladea=-.15-r,brazos={-1:[(-.44,0,1.58),(-.70,-.30,1.30),(-.46,-.55,1.05)],1:LADO(1,1.15,.55,-.35)});R.scale=(.84,)*3;sentar('ja',R);sombrero((0,.02,3.13),1.06,(.06,0,0),OB('ja_cab'));LUZ((-4,-6,4.5),(0,0,2),300,'#ffd8b0')
    cam((lp(.75,-.3,e),lp(-5.9,-6.8,e),lp(1.9,2.6,e)),(lp(.15,0,e),6,lp(2.3,2.5,e)),(0,-.2,2.1),3.2,38,lp(.03,-.015,k));return .65,.15
def e_publico(t,d):   # no lo publico: deja el telefono boca abajo y sale al campo
    k=t/d;e=S(0,1,k);m.cielo([(-1,'#3a2a24'),(0,'#b88a68'),(.3,'#8a6a58'),(1,'#5a4a48')],.75);ma=m.mat('maderac','#8a5236',.4,coat=.35,bump=(4,.35,'ruido'));caja('mes',(0,-.2,1.0),(7,3.6,.2),ma,bis=.05);pw=m.mat('paredw','#b8987c',.9,bump=(14,.12,'ruido'))
    for x,w in((-4.9,6.4),(5.3,6.4)):caja('pa',(x,7,3),(w,.25,8),pw)
    caja('pa',(0,7,6.3),(4,.25,2.6),pw);bl=m.mat('zocalo','#efe2cc',.5,coat=.2);[caja('mar',(x,6.9,2.5),(.22,.3,5.2),bl,bis=.03) for x in(-1.72,2.12)];caja('mar',(.2,6.9,5.05),(4.05,.3,.22),bl,bis=.03);caja('pi',(0,3,-.06),(14,14,.1),m.mat('duela','#7a5240',.45,coat=.25,bump=(5,.3,'ruido')));caja('cam',(0,34,-.2),(90,54,.1),m.mat('claro_#8fc455','#8fc455',.95,sheen=.4,bump=(1.2,.8,'ruido')));caja('cie',(0,70,20),(160,.2,70),m.mat('ciel','#ffdca8',1,emi=1.25));[arbolito(x,y,0,kk,'#4f8a3c',i) for i,(x,y,kk) in enumerate(((-3.2,24,1.7),(3.6,28,1.9),(.6,40,1.8)))]
    f=S(.05,.42,t);V=vacio('tel',None,(-.1,-.55,1.19+.50*math.sin(f*math.pi)),(-math.pi/2+math.pi*f,0,.18));placa('mc',.80,1.58,.11,.13,m.mat('mcarc','#1c1e2c',.25,coat=.8),V,bis=.03);placa('mp',.72,1.50,.02,.10,m.mat('mpand','#dfe8f4',.4,emi=.7*(1-f)),V,(0,-.058,0),bis=.005);torno('taz',[(.001,0),(.22,0),(.31,.40),(.28,.40),(.19,.04),(.001,.04)],m.mat('loza','#f2eee8',.14,coat=.9),None,48).location=(-1.25,.2,1.1);sombrero((1.25,.45,1.14),.62,(0,0,.6))
    q=t*6;winston('serio',pos=(.35,3.6+1.3*t,.03*abs(math.sin(q))),giro=math.pi+.10,t=t,inclina=.03,brazos=BR(.10*math.sin(q)) if 0 else None or {-1:LADO(-1,1.0,.64,.16*math.sin(q)),1:LADO(1,1.0,.64,-.16*math.sin(q))});pasos(q,.34,'wi')
    LUZ((-3,-3,5),(0,0,1),520,'#ffdcb0',1.6);LUZ((-3.5,1.5,5.5),(.3,4.5,2),420,'#ffdcb0',1.6);m.luz('AREA',(3,2,3.4),(0,0,1),120,AZ,2.);m.luz('SUN',(4,40,16),(0,0,0),2.4,'#ffd8a0',ang=.03);cam((lp(.7,-.25,e),lp(-4.6,-4.1,e),lp(3.1,2.75,e)),(.1,2,lp(1.55,1.75,e)),(0,-.4,1.2) if t<.55 else (.3,4,2),3.6,36,lp(.04,-.015,k));return .5,.25
def e_estatua(t,d):   # ni una estatua: el pedestal vacio
    k=t/d;e=S(0,1,k);campina('dia',(-22,-30,26),3.2,False,'#fff0d0','#b4a890');nubes(t,7,(14,26),(60,130));L=Lote(2.1,(0,15,0));[casita(L,(x,y,0),g,1.,0,s) for x,y,g,s in((-5.2,0,.1,3),(-1.8,.6,0,12),(1.7,.5,0,13),(5.2,0,-.1,14))];L.fin();pi=m.mat('piedra','#b8b4ac',.85,bump=(5,.6,'ruido'))
    for w,z,h in((3.0,.15,.3),(2.4,.45,.3),(1.7,1.5,1.8),(2.1,2.5,.24)):caja('pe',(0,0,z),(w,w,h),pi,bis=.05)
    V=vacio('pal',None,(.25,-.1,2.62),(0,0,.5+.3*math.sin(t*2)));gr=m.mat('paloma','#8f98a8',.6,sheen=.3);m.esfera('cu',lambda x,y,z:(x*.20,y*.36,.32+z*.20),gr,V,28,18);m.bola('ca',(0,-.32,.60),(.13,.14,.13),gr,V,nu=20,nv=14);m.tubo('pi',[(0,-.44,.60),(0,-.54,.57)],.035,m.mat('pico','#e0a040',.5),V,res=1);m.tubo('co',[(0,.28,.34),(0,.62,.26)],.09,gr,V,res=2)
    for s in(-1,1):m.bola('oj',(s*.10,-.40,.63),.028,m.mat('iris','#1b0f22',.08,coat=1),V,nu=10,nv=8);m.tubo('pt',[(s*.07,0,.16),(s*.07,0,0)],.018,m.mat('pico','#e0a040'),V,res=1)
    LUZ((-3.4,-6,5.5),(0,0,2.2),420,'#fff0d8');cam((lp(-1.6,.9,e),lp(-7.0,-5.8,e),lp(1.3,2.0,e)),(0,0,lp(2.3,2.6,e)),(0,-.6,2.4),3.2,36,lp(-.03,.02,k));return .5,.2
def brote(P,k=1.,t=0):o=bpy.data.objects.new('br',brote_molde() if 'bro_' not in _MOL else _MOL['bro_']);bpy.context.scene.collection.objects.link(o);o.location=P;o.scale=(k,)*3;return o
def e_siembra(t,d):   # de rodillas, siembra un roble
    k=t/d;e=S(0,1,k);campina('oro',(-14,-34,10),3.4,True);pasto((-7,7),(-5,9),3000,c='#8ab04e');[arbolito(x,y,0,kk,'#4f8a3c',i) for i,(x,y,kk) in enumerate(((-9,20,2.4),(-4,26,2.2),(8,22,2.5),(13,17,2.)))];u=S(.9,1.9,t);q=S(1.5,2.1,t);tr=m.mat('tierran','#6a4a30',.95,bump=(6,1.2,'ruido'));m.esfera('mont',lambda x,y,z:(.55+x*.55,-.95+y*.45,-.08+max(0,z)*.30),tr,None,36,18);pr=S(.2,1.,t)
    R=winston('serio' if t<2.1 else 'feliz',pos=(-.55,0,-.42),giro=.62,t=t,inclina=.20*(1-.5*q),mira=(.3,-.7*(1-q)+.1),rodillas=True,cierra=max(0,1-abs(t-2.3)/.11),brazos={-1:[(-.44,0,1.58),(-.50,-.48,1.25),(lp(-.05,-.10,pr),-.95,lp(1.30,.92,pr)-.06*abs(math.sin(t*6))*S(1,1.2,t)*(1-q))],1:[(.44,0,1.58),(.62,-.45,1.25),(lp(.25,.30,pr),-.95,lp(1.30,.92,pr)-.06*abs(math.cos(t*6))*S(1,1.2,t)*(1-q))]});brote((.55,-.95,lp(.60,.14,S(.2,1.,t))),1.15)
    V=vacio('pala',None,(1.9,.6,0),(0,.12,0));m.tubo('mp',[(0,0,0),(0,0,2.5)],.05,m.mat('mangop','#a8743c',.7),V,res=1);LUZ((-3.4,-6,4.5),(0,0,1.4),460,'#ffe0b8');cam((lp(2.1,.6,e),lp(-5.8,-4.9,e),lp(.8,1.5,e)),(lp(.2,.1,e),0,lp(1.15,1.45,e)),(.1,-.6,1.3),2.8,38,lp(.03,-.015,k));return .55,.2
def e_seismil(t,d):   # seis mil
    k=t/d;e=S(0,1,k);campina('oro',(-14,-34,12),3.6,True);bosque(lambda x,y,q:S(0,.22,t-.0-.012*math.hypot(x,y+4))*(1+.25*math.exp(-max(0,t-.22-.012*math.hypot(x,y+4))*9)),X=(-34,34),Y=(-5,92),paso=1.75,hueco=False,brotes=True,k=1.25,fuera=lambda x,y:abs(x)>6+.42*(y+6) or math.hypot(x+.2,y-.6)<1.3);winston('feliz',pos=(-.2,.6,0),giro=math.pi,t=t,brazos={-1:[(-.44,0,1.58),(-.86,.05,1.45),(-.50,-.25,1.20)],1:[(.44,0,1.58),(.86,.05,1.45),(.50,-.25,1.20)]});LUZ((-3.4,-7,5),(0,0,2),360,'#ffe0b8');cam((lp(.5,-.3,e),lp(-5.6,-9.0,e),lp(2.4,6.2,e)),(0,lp(9,14,e),lp(1.9,1.0,e)),(0,2,1.5),5.,lp(34,31,e),lp(.02,-.01,k));return .5,.15
def carro(P,g,c='#3a7ad0',k=1.):
    V=vacio('car',None,P,(0,0,g));V.scale=(k,)*3;ca=m.mat('chapa'+c,c,.25,coat=.9);ne=m.mat('llanta','#22242c',.8);vi=m.mat('vidrio','#9ac8e0',.08,coat=1);m.esfera('ch',lambda x,y,z:(math.copysign(abs(x)**.5,x)*1.0,math.copysign(abs(y)**.55,y)*2.1,.78+math.copysign(abs(z)**.6,z)*.42),ca,V,44,26);m.esfera('cb',lambda x,y,z:(math.copysign(abs(x)**.55,x)*.84,.15+math.copysign(abs(y)**.6,y)*1.10,1.25+max(0,z)**.6*.62),vi,V,40,22);m.esfera('te',lambda x,y,z:(math.copysign(abs(x)**.55,x)*.80,.18+math.copysign(abs(y)**.6,y)*.95,1.80+z*.09),ca,V,36,12)
    for s in(-1,1):
        for y in(-1.25,1.25):o=torno('ll',[(.001,-.13),(.34,-.13),(.40,-.08),(.40,.08),(.34,.13),(.001,.13)],ne,V,30);o.location=(s*.88,y,.40);o.rotation_euler=(0,math.pi/2,0)
        m.bola('fa',(s*.62,-2.02,.85),(.16,.08,.12),m.mat('farot','#fff4d0',emi=2.),V,nu=14,nv=10)
def e_camino(t,d):   # desde el camino parecia un bosque
    k=t/d;e=S(0,1,k);g=S(-.25,d*.86,t);campina('dia',(-22,-30,24),3.4,False,'#fff0d0');nubes(t,8,(24,40),(70,170));bosque(lambda x,y,q:lp(.10,1,S(.30*q,.30*q+.75,g)),X=(-34,34),Y=(7,44),hueco=False,paso=3.0,k=1.8);m.malla('carr',[(-60,-.6,.02),(60,-.6,.02),(60,3.4,.02),(-60,3.4,.02)],[(0,1,2,3)],m.mat('asfalto','#5a5c66',.9,bump=(4,.5,'ruido')),suave=False)
    for i in range(-14,15):caja('ray',(i*2.6,1.4,.04),(1.3,.10,.02),m.mat('rayac','#f0ead8',.8),bis=0)
    pasto((-12,12),(-4,-.7),1600);pasto((-16,16),(3.5,7.5),2200);ma=m.mat('cerca','#9a7650',.85,bump=(4,.5,'ruido'))
    for i in range(-9,10):caja('pc',(i*2.,4.9,.6),(.16,.14,1.3),ma,bis=.03)
    for z in(.5,.95):caja('tc',(0,4.85,z),(40,.07,.15),ma,bis=.02)
    carro((lp(-11,9,S(-.1,1.1,k)),.5,.03+.03*abs(math.sin(t*9))),math.pi/2);cam((lp(-2.4,1.2,e),lp(-9.6,-8.6,e),lp(1.6,2.5,e)),(lp(-1.0,.6,e),6,lp(2.6,4.0,e)),(0,2,1.5),5.,34,lp(.02,-.02,k));return .5,.2
def e_abajo(t,d):   # desde abajo no se nota
    k=t/d;e=S(0,1,k);campina('dia',(-10,20,30),3.6,False,'#fff0d0');nubes(t,8,(40,60),(20,90));bosque(X=(-22,22),Y=(-14,34),hueco=False,paso=4.1,k=2.4,fuera=lambda x,y:math.hypot(x,y+.2)<2.9);pasto((-7,7),(-5,9),2200);R=nene('feliz',pos=(0,0,0),giro=math.pi-.35,t=t,k=.62,mira=(0,.9),inclina=-.20,brazos=BR());LUZ((-3.,-5,3.5),(0,0,1.6),240,'#fff0d8');m.luz('AREA',(3,4,2.5),(0,0,4),300,'#e8ffd0',3.);a=-.5+.45*e;cam((4.9*math.sin(a),-4.9*math.cos(a),lp(.55,.75,e)),(0,2.4,lp(3.6,5.0,e)),(0,-.2,1.6),4.,27,lp(-.05,.05,k));return .5,.3
def e_espacio(t,d):   # un espacio sin sembrar
    k=t/d;e=S(0,1,k);campina('oro',(-16,30,10),3.5,False);bosque(X=(-44,44),Y=(-30,44),hueco=False,fuera=lambda x,y:math.hypot(x,(y-4)*1.0)<14.5 or (y<-6 and abs(x)<9),k=1.9);pasto((-11,11),(-8,16),5200,c='#9cc455',h=(.2,.5));flores((-10,10),(-6,15),190,6);winston('serio',pos=(-.3,1.,0),giro=math.pi-.35+.5*S(.5,1.8,t),t=t,brazos={-1:LADO(-1,1.0),1:[(.44,0,1.58),(.72,-.25,1.25),(.50,-.45,1.02)]});sombrero((.50,-.50,.86),.62,(1.2,0,.2),OB('wi'));LUZ((-4,-6,5),(0,0,2),340,'#ffe0b8');cam((lp(-2.8,1.6,e),lp(-7.4,-10.6,e),lp(1.9,6.4,e)),(0,5,lp(2.4,1.6,e)),(0,1,2),4.,lp(36,31,e),lp(-.03,.02,k));return .6,.25
def e_mira(t,d):   # el del globo mira hacia abajo
    k=t/d;e=S(0,1,k);campina('dia',(-22,-30,26),3.4,True,'#fff2d8');nubes(t,10,(20,46),(40,170));u=S(d*.45,d*.72,t);z=30.
    globo((0,0,z),t,1.,.0,'feliz' if u<.5 else 'susto',mira=(lp(.7*math.sin(t*1.3),.1,u),lp(.2,-1.,u)),giro=lp(-.35,.05,u),inclina=lp(-.03,.24,u),brazos={-1:[(-.44,0,1.58),(-.82,-.45,1.55),(-.62,-1.18,1.52)],1:[(.44,0,1.58),(.82,-.45,1.55),(.62,-1.18,1.52)]});LUZ((-3.4,-6,z+4.5),(0,0,z+2),460,'#fff0d8');cam((lp(1.9,-.2,e),lp(-7.6,-5.2,e),z+lp(.9,1.5,e)),(0,0,z+lp(2.4,2.15,e)),(0,-.6,z+2.1),3.,lp(33,37,e),lp(.05,-.025,k));return .5,.2
def e_corazon(t,d):   # el claro tiene forma de corazon
    k=t/d;e=S(0,1,k);campina('dia',(-26,-20,34),3.9,True,'#fff0d0','#b4dc62');bosque(k=1.9,paso=3.0,Y=(-92,92));flores((-22,22),(-24,24),420,8,k=3.4,si=lambda x,y:corazon_(x,y,-3));q=S(0,.62,k);c=cam((lp(3,0,q),lp(-6,-1.0,q),lp(36,142,q)),(0,lp(2,0,q),0),(0,0,0),11.,lp(30,34,q),0);c.rotation_euler=(lp(.18,.0,q),0,lp(math.pi-.5,math.pi,q));[m.malla('pj',[(x-.9-.3*abs(math.sin(t*9+i)),y+.3,46),(x,y,46),(x+.9+.3*abs(math.sin(t*9+i)),y+.3,46),(x,y+.35,46)],[(0,1,3),(1,2,3)],m.mat('pajaro','#ffffff',.8,emi=.3),suave=False) for i,(x,y) in enumerate(((-14+9*t,9),(-16+9*t,11),(-16.5+9*t,7.5),(-19+9*t,12.5)))];return .4,.25
def e_punta(t,d):   # la punta señala la casa donde ella crecio
    k=t/d;e=S(0,1,k);campina('oro',(-22,-18,36),3.8,True,'#ffdca8','#b8dc60');bosque(k=1.9,paso=3.1);flores((-22,22),(-24,24),300,8,k=3.2,si=lambda x,y:corazon_(x,y,-3));casita_ella((0,104,0),5.2,0.);l=m.luz('POINT',(0,92,9),(0,0,0),9000,'#ffb45a',3.);[arbolito(x,y,0,kk,'#4f8a3c',i) for i,(x,y,kk) in enumerate(((-20,112,4.2),(19,110,4.6),(-28,98,3.6),(27,96,3.8),(-10,126,4.4),(13,128,4.)))];n=int(S(.35,d*.75,t)*13)
    for i in range(n):y=35+i*4.3;m.bola('pu',(0,y,lp(6.5,1.2,min(1,i/3))),1.05,m.mat('punto','#fff0b0',emi=3.2),None,nu=14,nv=10)
    nubes(t,7,(44,60),(210,330),3,1.6);cam((lp(7,0,e),lp(-12,-30,e),lp(128,146,e)),(0,lp(2,33,e),0),(0,20,0),9.,lp(33,31,e),lp(-.05,.01,k));return .5,.3
def e_asiento(t,d):   # ahi se sienta a pensar
    k=t/d;e=S(0,1,k);campina('oro',(6,50,9),3.3,False);bosque(X=(-44,44),Y=(-12,52),hueco=False,fuera=lambda x,y:math.hypot(x,(y-3)*.95)<15 or y<2,k=1.9);pasto((-10,10),(-6,15),4600,c='#9cc455',h=(.2,.5));flores((-9,9),(-5,14),230,9);banca((0,.2,0),0,1.15);sombrero((.95,.10,1.10),.72,(0,.0,.5));R=winston('serio' if t<d*.62 else 'feliz',pos=(-.70,.12,.34),giro=lp(.05,.42,S(d*.45,d*.62,t)),t=t,mira=(lp(0,.7,S(d*.45,d*.62,t)),lp(.3,-.4,S(d*.45,d*.62,t))),cierra=S(.5,.8,t)*(1-S(1.35,1.6,t)),brazos={-1:LADO(-1,1.12,.42,-.48),1:LADO(1,1.12,.42,-.48)});R.scale=(.88,)*3;sentar('wi',R);m.chispas('ch',((-4,4),(-2,6),(.2,4)),70,'#fff0b0',.014,5,6,t=t,vel=.35);LUZ((-3.6,-6,4.6),(0,0,1.8),460,'#ffe0b8');cam((lp(-2.0,.9,e),lp(-7.4,-6.2,e),lp(1.5,2.3,e)),(lp(-.1,.05,e),0,lp(1.85,1.75,e)),(0,-.2,1.8),3.,37,lp(-.025,.015,k));return .65,.2
def e_asi(t,d):   # alguien te tapa cuando te quedas dormido
    k=t/d;e=S(0,1,k);u=S(.3,1.5,t);off=S(2.7,3.3,t);cuarto(t);noche_fuera(t,False,x=10,z=40);quita('cama','almohada');caja('esc',(0,-.45,1.08),(4.6,1.7,.10),m.mat('maderac','#8a5236',.4,coat=.35,bump=(4,.35,'ruido')),bis=.03);re=.012*math.sin(t*2);m.muchacho('serio',pos=(-.35,.55,-.52),giro=.10,t=t,inclina=.42,ladea=.22,cierra=1,brazos={-1:[(-.44,0,1.58),(-.86,-.60,1.72),(-.20,-1.05,1.72)],1:[(.44,0,1.58),(.84,-.60,1.72),(.22,-1.10,1.74)]});caja('cuad',(.75,-.85,1.16),(.9,.62,.05),m.mat('cuaderno','#f4ecdc',.8),bis=.01,rot=(0,0,-.2));caja('lib',(-1.55,-.55,1.22),(.9,.62,.18),m.mat('lib1','#e0b04a',.7),bis=.02,rot=(0,0,.25))
    zz=lp(.75,0,u);fm=lambda x,y,z:(-.35+x*(.80+.14*S(.2,-1,z))+.02*math.sin(z*9),.62+y*(.56+.10*S(.2,-1,z)),1.02+re+zz+z*(.66 if z<0 else .42));m.esfera('cob',fm,m.mat('cobijaq','#d8863a',.95,sheen=.7,bump=(14,.4,'tejido')),None,48,32,quita=lambda a,b,c:b<-.45 and c<.55)
    mama('feliz',pos=(lp(1.75,1.10,S(0,1.2,t)),1.35,0),giro=-.55,t=t,ladea=.10,inclina=.12,mira=(-.5,-.7),cierra=max(0,1-abs(t-2.1)/.12),brazos={-1:[(-.44,0,1.58),(-.80,-.40,lp(2.0,1.60,u)),(-.98,-.72,lp(2.25,1.62,u))],1:[(.44,0,1.58),(.62,-.45,lp(1.9,1.55,u)),(.20,-.90,lp(2.1,1.52,u))]});colgante(330*(1-off)+8,on=max(.05,1-off),mece=.015*math.sin(t*2));m.luz('AREA',(-2.8,-3.6,4.2),(0,0,1.8),lp(200,60,off),'#ffc98a' if off<.5 else AZ,2.);m.luz('SUN',(-2.2,9,6.6),(0,0,1.4),lp(.6,2.6,off),'#a8c0ff',ang=.03).visible_glossy=False;m.luz('AREA',(3.2,-3.,3.),(0,0,2),70,AZ,2.)
    cam((lp(-1.5,.5,e),lp(-6.4,-5.3,e),lp(2.9,2.5,e)),(lp(.15,.25,e),.2,lp(1.95,1.95,e)),(.1,0,1.9),2.8,37,lp(-.02,.015,k));return .55,.3
def e_desde(t,d):   # tu, abajo; la camara sube y aparece el corazon
    k=t/d;e=S(0,1,k);q=S(.18,1,k)**1.25;campina('oro',(-26,-24,26),3.8,True,'#ffe0b0','#b4dc62');bosque(k=1.9,paso=3.1,Y=(-88,88));pasto((-5,5),(-5,6),1500,c='#9cc455',h=(.2,.5));flores((-22,22),(-24,24),330,8,k=lp(1.4,3.2,q),si=lambda x,y:corazon_(x,y,-3) and math.hypot(x,y)>2);m.muchacho('feliz' if k>.12 else 'serio',pos=(0,0,0),giro=.25,t=t,mira=(.4*math.sin(t*2.2),1.),inclina=-.16,brazos=BR());LUZ((-3.4,-6,5),(0,0,2),320*(1-q)+40,'#ffe0b8');P=(lp(1.2,0,q),lp(-6.6,-3,q),lp(2.2,138,q));c=cam(P,(0,0,2),(0,0,1.5),lp(3.,11.,q),lp(36,32,q),0);c.rotation_euler=(Vector((0,0,lp(2.2,0,q)))-Vector(P)).to_track_quat('-Z','Y').to_euler();c.rotation_euler.rotate_axis('Z',lp(0,math.pi-.0,S(.25,.95,q)));return .5,.25
def e_final(t,d):   # de noche, el corazon encendido de luciernagas
    k=t/d;e=S(0,1,k);m.cielo([(-1,'#1a2040'),(0,'#4a5a9a'),(.15,'#3a4a8a'),(1,'#101a40')],.8);ra=random.Random(4);m.malla('piso',[(-600,-600,-.12),(600,-600,-.12),(600,700,-.12),(-600,700,-.12)],[(0,1,2,3)],m.mat('pisog','#4a6a4a',.95),suave=False);m.malla('claro',[(-72,-62,0),(72,-62,0),(72,66,0),(-72,66,0)],[(0,1,2,3)],m.mat('claron','#7fae5a',.95,bump=(1.2,.8,'ruido')),suave=False);bosque(k=1.9,paso=3.1);m.luz('SUN',(-60,-40,90),(0,0,0),1.5,'#a8bcff',ang=.03);ma=[m.mat('luc%d'%i,'#ffe08a',emi=e_) for i,e_ in enumerate((2.,5.,9.))]
    for i in range(330):
        x,y=ra.uniform(-27,27),ra.uniform(-30,30)
        if corazon_(x,y,-1.5) and i/330<S(-.05,.75,k)*1.0:z=ra.uniform(.6,4)+.5*math.sin(t*1.5+i);m.bola('lu',(x+.5*math.sin(t+i),y+.5*math.cos(t*.8+i),z),.30,ma[int(1.5+1.49*math.sin(t*3+i*1.7))],None,nu=8,nv=6)
    l=m.luz('AREA',(0,0,26),(0,0,0),lp(0,26000,S(0,.8,k)),'#ffd890',34);l.visible_camera=False;l.visible_glossy=False;casita_ella((0,104,0),5.2,0.);m.luz('POINT',(0,92,9),(0,0,0),7000,'#ffb45a',3.);banca((0,2,0),math.pi,1.9);R=winston('feliz',pos=(1.3,2.2,.6),giro=math.pi,t=t);R.scale=(1.5,)*3;sentar('wi',R);sombrero((-1.6,2.1,1.85),1.25)
    cam((lp(5,0,e),lp(44,26,e),lp(66,128,e)),(0,lp(4,-1,e),0),(0,0,0),9.,lp(34,32,e),lp(.05,-.01,k));return .6,.45
FPS=24;J={}
ESC=[(e_abre,0),(e_globo,4.2),(e_winston,6.52),(e_janet,9.64),(e_boda,12.12),(e_publico,14.6),(e_estatua,15.96),(e_siembra,17.64),(e_seismil,20.68),(e_camino,21.72),(e_abajo,25.0),(e_espacio,27.16),(e_mira,29.56),(e_corazon,32.84),(e_punta,35.0),(e_asiento,37.64),(e_asi,41.16),(e_desde,45.4),(e_final,47.64)];FINV=51.04
if os.path.exists(os.path.join(AQ,'sembro_tiempos.json')):J=json.load(open(os.path.join(AQ,'sembro_tiempos.json')));ESC=[(f,a) for (f,_),a in zip(ESC,J['esc'])];FINV=J['fin']
exec(FILMA)
