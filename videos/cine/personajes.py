"""Los demas personajes y objetos de «La mascara», hechos con el mismo cuerpo del muchacho (caricaturas nuestras)."""
import bpy,math,random
import muneco as m
from muneco import mat,malla,esfera,bola,tubo,cab,frente,S,C,col
from mathutils import Vector,Euler
def nudo(n,pos=(0,0,0),rot=(0,0,0),k=1,padre=None):
    o=bpy.data.objects.new(n,None);col(o,padre);o.location=pos;o.rotation_euler=rot;o.scale=(k,)*3;return o
def caja(n,d,ma,pos=(0,0,0),padre=None,bis=.03,rot=(0,0,0)):
    a,b,c=[q/2 for q in d];V=[(x*a,y*b,z*c) for x in(-1,1) for y in(-1,1) for z in(-1,1)];o=malla(n,V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],ma,padre,suave=False,bis=bis);o.location=pos;o.rotation_euler=rot;return o
def torno(n,P,ma,pos=(0,0,0),rot=(0,0,0),padre=None,nu=64,mats=None):
    """gira el perfil P=[(radio,altura)] alrededor de Z; mats=[material por tramo]"""
    V=[(r*math.cos(2*math.pi*i/nu),r*math.sin(2*math.pi*i/nu),h) for r,h in P for i in range(nu)];F=[(j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i) for j in range(len(P)-1) for i in range(nu)]
    o=malla(n,V,F,mats[0] if mats else ma,padre);o.location=pos;o.rotation_euler=rot
    if mats:
        U=[]
        for q in mats:
            if q not in U:U.append(q)
        for q in U[1:]:o.data.materials.append(q)
        for i,p in enumerate(o.data.polygons):p.material_index=U.index(mats[i//nu])
    q=o.modifiers.new('e','EDGE_SPLIT');q.split_angle=.6;return o
def texto(s,pos,tam=.3,c='#ffffff',emi=0,rot=(math.pi/2,0,0),padre=None,ex=.01):
    cu=bpy.data.curves.new('t','FONT');cu.body=s;cu.size=tam;cu.extrude=ex;cu.align_x='CENTER';cu.align_y='CENTER';cu.space_line=.9
    for f in('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','C:/Windows/Fonts/segoeuib.ttf'):
        try:cu.font=bpy.data.fonts.load(f);break
        except Exception:pass
    cu.materials.append(mat('tx'+c+str(emi),c,.5,emi=emi));o=bpy.data.objects.new('t',cu);col(o,padre);o.location=pos;o.rotation_euler=rot;return o
def cabeza(n):return bpy.data.objects[n+'_cab']
def oculta(n,*q):
    for o in bpy.data.objects:
        if any(o.name.startswith(n+'_'+x) for x in q):o.hide_render=True
def melena(n,c,largo=.95,onda=.05,ab=-38):
    K=cabeza(n);V=[];F=[];nu,nv=110,26
    for i in range(nu+1):
        u=math.radians(ab+(180-2*ab)*i/nu);la=largo*(1+.07*math.sin(u*7))
        for j in range(nv+1):
            v=j/nv;r=.735+.05*math.sin(v*3)-.10*S(.45,1,v)+.014*math.sin(u*30+v*3)+onda*math.sin(v*7+u*2)*v;V.append((r*math.cos(u),r*math.sin(u)*.92+.03,2.98-(largo*0+la)*v))
    F=[(i*(nv+1)+j,(i+1)*(nv+1)+j,(i+1)*(nv+1)+j+1,i*(nv+1)+j+1) for i in range(nu) for j in range(nv)]
    return malla(n+'_melena',V,F,mat('pelo'+c,c,.36,coat=.3,bump=(6,.12,'ruido')),K,sol=-.07)
def barba(n,c):
    K=cabeza(n);ma=mat('pelo'+c,c,.36,coat=.3,bump=(6,.12,'ruido'))
    esfera(n+'_barba',cab(1.07,-.03),ma,K,112,96,quita=lambda x,y,z:y>-.06 or z>2.26+.55*S(.36,.52,abs(x)) or (abs(x)<.17 and 2.125<z<2.215),sol=.035)
    for e in(-1,1):tubo(n+'_bigo',[(e*.01,frente(0,2.27)-.02,2.275),(e*.10,frente(.1,2.255)-.035,2.262),(e*.20,frente(.2,2.19)-.02,2.19)],.040,ma,K,R=[.8,1.1,.4])
def capa_sola(n,c,t=0,viento=.35):m.capa(bpy.data.objects[n],cabeza(n),n,c,viento,t,capucha=False)
def discos(n):   # la armadura de Thor
    me=mat('plata','#c9d0da',.22,metal=1);R=bpy.data.objects[n]
    for e in(-1,1):
        for z in(1.52,1.22):
            x=e*.19;o=torno(n+'_disc',[(0,.05),(.10,.045),(.115,0),(.115,-.05)],me,(x,-.335-.02*(z<1.4),z),(math.pi/2,0,0),R,32)
def martillo(pos=(0,0,0),rot=(0,0,0),k=1,padre=None,brilla=0,suf=''):
    N=nudo('mart',pos,rot,k,padre);me=mat('acero','#9aa3b0',.28,metal=1,bump=(9,.15,'rayones'));cu=mat('cuero','#5a3524',.6)
    tubo('mango',[(0,0,-.55),(0,0,.45)],.062,cu,N);
    for z in(-.40,-.22,-.04,.14):torno('aro',[(.066,-.02),(.078,0),(.066,.02)],mat('cuero2','#3a2016',.6),(0,0,z),padre=N,nu=24)
    bola('pomo',(0,0,-.58),.09,me,N,nu=24,nv=16);caja('cabezal',(.86,.46,.46),me,(0,0,.66),N,.07)
    for e in(-1,1):caja('borde',(.10,.50,.50),me,(e*.33,0,.66),N,.03)
    if brilla:
        for e in(-1,1):caja('runa',(.30,.012,.03),mat('runa','#8fd8ff',.4,emi=brilla),(0,e*.232,.66),N,0)
    return N
def rama(P,r,ma,n='rama',padre=None,R=None):   # varias lineas quebradas en un solo objeto
    cu=bpy.data.curves.new(n,'CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=2
    for q in P:
        sp=cu.splines.new('POLY');sp.points.add(len(q)-1)
        for i,p in enumerate(q):sp.points[i].co=(*p[:3],1);sp.points[i].radius=p[3] if len(p)>3 else 1
    cu.materials.append(ma);o=bpy.data.objects.new(n,cu);return col(o,padre)
def relampago(a,b,sem=1,c='#bfe4ff',r=.035,emi=30,hijos=5,des=.35):
    ra=random.Random(sem);a,b=Vector(a),Vector(b)
    def linea(a,b,n,d,g):
        L=[]
        for i in range(n+1):
            q=a.lerp(b,i/n);w=0 if i in(0,n) else d;L.append((q.x+ra.uniform(-w,w),q.y+ra.uniform(-w,w)*.4,q.z+ra.uniform(-w,w)*.4,g*(1-.5*i/n)))
        return L
    P=[linea(a,b,14,des,1)]
    for h in range(hijos):
        q=P[0][ra.randint(2,11)];v=Vector(q[:3]);P.append(linea(v,v+Vector((ra.uniform(-1.6,1.6),ra.uniform(-.4,.4),-ra.uniform(.5,1.8) if a.z>b.z else ra.uniform(.5,1.8))),6,des*.5,.45))
    o=rama(P,r,mat('rayoB'+c,c,emi=emi),'relamp');o.visible_shadow=False;return o
def lluvia(n=260,sem=2,caja3=((-4,4),(-5,5),(0,8)),c='#a9c4e6',incl=.12,t=0,vel=9):
    ra=random.Random(sem);P=[]
    for i in range(n):
        x,y,z=[ra.uniform(*q) for q in caja3];z=(z-t*vel*(.85+.3*(i%5)/5))%(caja3[2][1]-caja3[2][0])+caja3[2][0];l=ra.uniform(.15,.42);P.append([(x,y,z),(x+incl*l*2,y,z-l)])
    return rama(P,.0035,mat('gota',c,.1,emi=1.2),'lluvia')
def estrella(r,c,pos,rot=(math.pi/2,0,0),padre=None,gr=.03,emi=0):
    P=[(math.sin(i*math.pi/5)*(r if i%2==0 else r*.40),math.cos(i*math.pi/5)*(r if i%2==0 else r*.40)) for i in range(10)];V=[(x,y,0) for x,y in P]+[(0,0,gr)]+[(x,y,-gr) for x,y in P];F=[(i,(i+1)%10,10) if 0 else ((i+1)%10,i,10) for i in range(10)]+[(i,(i+1)%10,(i+1)%10+11,i+11) for i in range(10)]
    o=malla('estrella',V,F,mat('estr'+c,c,.35,coat=.4,emi=emi),padre,suave=False);o.location=pos;o.rotation_euler=rot;return o
def escudo(pos,rot,k=1,padre=None):
    ro,bl,az=mat('escR','#c01f2c',.22,metal=.7,coat=.6),mat('escB','#e8ebf0',.22,metal=.7,coat=.6),mat('escA','#1f4fa8',.22,metal=.7,coat=.6);N=nudo('esc',pos,rot,k,padre);P=[];M=[]
    for a,b,q in((0,.26,az),(.26,.44,ro),(.44,.62,bl),(.62,.82,ro)):
        for i in range(5):P.append((a+(b-a)*i/5,.22*(1-((a+(b-a)*i/5)/.82)**2)));M.append(q)
    P+= [(.82,0),(.80,-.03)];M+=[ro];torno('escudo',P,None,padre=N,mats=M);estrella(.25,'#f4f6fa',(0,0,.215),(0,0,0),N,.02);return N
def corazon(pos,k,c='#7dffb0',emi=6,rot=(0,0,0),padre=None):
    V=[];F=[];n1,n2=48,9
    for lado in(-1,1):
        for j in range(n2+1):
            s=j/n2;d=lado*.42*math.sqrt(max(0,1-s*s))
            for i in range(n1):
                a=2*math.pi*i/n1;V.append((s*math.sin(a)**3,d*.8,s*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))/16+.12))
    for q in(0,1):
        b=q*(n2+1)*n1
        for j in range(n2):
            for i in range(n1):f=(b+j*n1+i,b+j*n1+(i+1)%n1,b+(j+1)*n1+(i+1)%n1,b+(j+1)*n1+i);F.append(f if q else f[::-1])
    o=malla('cora',V,F,mat('cora'+c,c,.2,coat=1,emi=emi),padre);o.location=pos;o.rotation_euler=rot;o.scale=(k,)*3;return o
# ---------------- personajes
def thor(n='thor',gesto='enojo',**k):
    t=k.pop('t',0);R=m.muchacho(gesto,n=n,pelo='#c9954a',sueter=('#2b3340','#20262f'),bufanda=False,t=t,**k);melena(n,'#c9954a');barba(n,'#b07f3a');capa_sola(n,'#b3202a',t);discos(n);oculta(n,'mecha','broche');return R
def loki(n='loki',gesto='triste',cuernos=True,**k):
    t=k.pop('t',0);R=m.muchacho(gesto,n=n,pelo='#15131c',sueter=('#1f6b45','#174f34'),bufanda=False,t=t,**k);melena(n,'#15131c',.86,.03);capa_sola(n,'#1d5a3c',t);oculta(n,'mecha');K=cabeza(n);do=mat('dorado','#d9a13a',.25,metal=1)
    if cuernos:
        tubo(n+'_corona',[(x,frente(x*.96,2.90,1.10)-.02 if abs(x)<.6 else .02,2.93+.02*math.cos(x*4)) for x in(-.72,-.5,-.25,0,.25,.5,.72)],.045,do,K);tubo(n+'_pico',[(0,-.70,3.02),(0,-.68,2.80)],.05,do,K,R=[1,.2])
        for e in(-1,1):tubo(n+'_cuerno',[(e*.30,-.58,2.98),(e*.46,-.86,3.28),(e*.52,-.66,3.85),(e*.40,-.12,4.12)],.085,do,K,R=[1.1,1,.7,.12])
    tubo(n+'_banda',[(-.36,-.24,1.62),(0,-.40,1.40),(.36,-.24,1.62)],.035,do,R);return R
def hormiga(n='ant',casco=True,**k):
    k.setdefault('gesto','triste');R=m.muchacho(n=n,sueter=('#b0222a','#262630'),bufanda=False,**k);K=cabeza(n)
    if casco:
        oculta(n,'mecha','pelo','oreja');pl=mat('plata2','#b8bfca',.24,metal=1,bump=(12,.06,'rayones'));ne=mat('goma','#1b1b22',.5);esfera(n+'_casco',cab(1.12,.0),pl,K,96,64)
        for e in(-1,1):
            bola(n+'_lente',(e*.265,frente(.265,2.58,1.12)+.015,2.60),(.185,.085,.150),mat('lente','#ff3b30',.08,coat=1,emi=1.6),K);bola(n+'_marco',(e*.265,frente(.265,2.58,1.12)+.035,2.60),(.225,.075,.190),ne,K)
            tubo(n+'_antena',[(e*.50,.0,3.02),(e*.66,-.04,3.36),(e*.62,-.14,3.60)],.024,pl,K,R=[1.3,1,.7]);torno(n+'_oido',[(0,.06),(.13,.05),(.16,0)],pl,(e*.76,.02,2.55),(0,e*math.pi/2,0),K,32)
        for q in(-1,0,1):tubo(n+'_filtro',[(q*.09,frente(q*.09,2.28,1.12)-.02,2.27),(q*.07,frente(q*.07,2.08,1.12)-.02,2.05)],.030,ne,K)
    else:oculta(n,'mecha')
    for e in(-1,1):tubo(n+'_tira',[(e*.10,-.35,1.72),(e*.20,-.375,1.42),(e*.06,-.37,1.02)],.030,mat('plata','#c9d0da',.22,metal=1),R)
    return R
def capitan(n='cap',**k):
    k.setdefault('gesto','feliz');R=m.muchacho(n=n,pelo='#c49a5a',sueter=('#2f59ae','#264a94'),bufanda=False,**k);oculta(n,'mecha');o=bpy.data.objects[n+'_cuerpo'];o.data.materials.append(mat('franR','#c22a34',.8,sheen=.4));o.data.materials.append(mat('franB','#eceff4',.8,sheen=.4))
    for p in o.data.polygons:
        if p.center.z<1.16:p.material_index=2+int((math.atan2(p.center.y,p.center.x)+math.pi)/(2*math.pi)*18)%2
    estrella(.17,'#f4f6fa',(0,-.350,1.43),padre=R);torno(n+'_cinto',[(.43,-.05),(.475,-.04),(.475,.04),(.43,.05)],mat('cuero','#5a3524',.6),(0,0,1.13),padre=R).scale=(1,.76,1);return R
def ella(n='ella',**k):
    k.setdefault('gesto','feliz');R=m.muchacho(n=n,pelo='#4a2a1c',sueter=('#b8283c','#a02034'),bufanda=False,**k);oculta(n,'mecha');melena(n,'#4a2a1c',.72,.10);V=[];nu,nv=96,16;te=mat('falda','#b8283c',.7,sheen=.6,bump=(34,.25,'tejido'))
    for j in range(nv+1):
        v=j/nv
        for i in range(nu):a=2*math.pi*i/nu;r=.40+.46*v**.8+.05*v*math.sin(a*11);V.append((r*math.cos(a),r*.82*math.sin(a),1.18-.80*v+.03*v*math.sin(a*11+1)))
    malla(n+'_falda',V,[(j*nu+i,(j+1)*nu+i,(j+1)*nu+(i+1)%nu,j*nu+(i+1)%nu) for j in range(nv) for i in range(nu)],te,R,sol=.03,sub=1);K=cabeza(n)
    tubo(n+'_labio',[(-.085,frente(.085,2.17)-.014,2.18),(0,frente(0,2.155)-.018,2.150),(.085,frente(.085,2.17)-.014,2.18)],.024,mat('rojo','#c0202f',.3,coat=.5),K,R=[.4,1.2,.4]);return R
def doom(n='doom',gesto='serio',puesta=True,**k):return m.muchacho(gesto,'mascara',n=n,mascara_puesta=puesta,**k)
def mascara_suelta(pos,rot,k=1,mitad=0,n='sue'):
    N=nudo(n,pos,rot,k);K=nudo(n+'_c',(0,.30,-2.55),padre=N);m.mascara(K,n,mitad=mitad);return N
# ---------------- lugares
def piso(c='#2a2f42',r=.35,bump=(3,.5,'ruido'),z=0,tam=60):
    o=malla('piso',[(-tam,-tam,z),(tam,-tam,z),(tam,tam,z),(-tam,tam,z)],[(0,1,2,3)],mat('piso'+c,c,r,bump=bump));return o
def arbol(pos=(0,0,0),k=1,c='#49ff9a',emi=7,sem=3):
    ra=random.Random(sem);P=[]
    def crece(p,d,l,g,n):
        L=[(*p,g)];q=Vector(p)
        for i in range(5):d=(d+Vector((ra.uniform(-.22,.22),ra.uniform(-.22,.22),ra.uniform(-.05,.16)))).normalized();q=q+d*l/5;L.append((*q,g*(1-.09*i)))
        P.append(L)
        if n:
            for h in range(3 if n>1 else 4):crece(q if h else Vector(L[3][:3]),(d+Vector((ra.uniform(-1,1),ra.uniform(-.7,.7),ra.uniform(-.1,.6)))).normalized(),l*ra.uniform(.62,.85),g*.62,n-1)
    for e in range(4):crece(Vector((0,0,0)),Vector((ra.uniform(-.18,.18),ra.uniform(-.1,.1),1)),1.9,1,4)
    for e in range(9):a=e*.7;L=[(0,0,.1,1)];q=Vector((0,0,.1));[L.append((*(q:=q+Vector((math.cos(a)*.3+ra.uniform(-.1,.1),math.sin(a)*.3,-.05+ra.uniform(-.03,.05)))),1-.13*i)) for i in range(6)];P.append(L)
    o=rama(P,.075,mat('luzV'+c,c,emi=emi),'arbol');o.location=pos;o.scale=(k,)*3;return o
def casa(pos=(0,0,0),luz=True,rot=(0,0,0),k=1,sombras=True):
    N=nudo('casa',pos,rot,k);pa=mat('pared','#d8b48a',.8,bump=(4,.2,'ruido'));te=mat('teja','#7a3b34',.7,bump=(9,.5,'tejido'));ma=mat('marco','#6a4630',.6);caja('muro',(4.4,3,2.7),pa,(0,0,1.35),N,.03)
    malla('tejado',[(-2.6,-1.9,2.55),(2.6,-1.9,2.55),(2.6,0,4.3),(-2.6,0,4.3),(-2.6,1.9,2.55),(2.6,1.9,2.55)],[(0,1,2,3),(3,2,5,4)],te,N,suave=False,sol=.16);malla('pico',[(-2.2,-1.45,2.6),(-2.2,1.45,2.6),(-2.2,0,4.1),(2.2,-1.45,2.6),(2.2,1.45,2.6),(2.2,0,4.1)],[(0,2,1),(3,4,5)],pa,N,suave=False)
    caja('chim',(.5,.5,1.3),mat('ladrillo','#8a4a3c',.8),(1.3,.5,4.1),N,.03);v=mat('ventana'+str(luz),'#ffbe5c' if luz else '#0c1020',.2,emi=3.2 if luz else 0)
    caja('vent',(1.9,.04,1.25),v,(-.75,-1.51,1.45),N,0);caja('puerta',(.85,.08,1.75),mat('puerta','#4a2c22',.6),(1.35,-1.52,.88),N,.03);bola('perilla',(1.08,-1.60,.88),.05,mat('dorado','#d9a13a',.25,metal=1),N,nu=16,nv=12)
    for x,z,a,b in((-.75,2.12,2.1,.12),(-.75,.78,2.2,.14),(-1.74,1.45,.10,1.35),(.24,1.45,.10,1.35),(-.75,1.45,.05,1.25)):caja('m',(a,.12,b),ma,(x,-1.55,z),N,.015)
    if luz and sombras:
        so=mat('sombra','#2a1206',1)
        for x,h,w in((-1.36,.98,.21),(-.98,.86,.20),(-.40,.62,.15)):bola('s',(x,-1.545,.80+h-w*.62),(w*.60,.004,w*.66),so,N,nu=24,nv=16);bola('s',(x,-1.545,.76),(w,.004,h-w*1.22+.03),so,N,nu=24,nv=16)
    if luz:m.luz('AREA',(pos[0]-.75*k,pos[1]-2.2*k,1.5*k),(pos[0]-.75*k,pos[1]-6,0),60,'#ffb45a',1.2)
    return N
def nieve(n=300,caja3=((-5,5),(-5,8),(0,8)),sem=4,r=.018,c='#ffffff',emi=1.5):
    ra=random.Random(sem);V=[];F=[]
    for i in range(n):
        x,y,z=[ra.uniform(*q) for q in caja3];h=r*ra.uniform(.5,1.5);k=len(V);V+=[(x-h,y,z),(x,y-h,z),(x+h,y,z),(x,y+h,z),(x,y,z+h),(x,y,z-h)];F+=[(k,k+1,k+4),(k+1,k+2,k+4),(k+2,k+3,k+4),(k+3,k,k+4),(k+1,k,k+5),(k+2,k+1,k+5),(k+3,k+2,k+5),(k,k+3,k+5)]
    return malla('nieve',V,F,mat('nieve'+c,c,.6,emi=emi))
def telefono(pos,rot,k=1,padre=None,emi=3):
    N=nudo('tel',pos,rot,k,padre);caja('cuerpo',(.42,.045,.82),mat('negro','#0d0d14',.2,coat=1),(0,0,0),N,.04);caja('pant',(.37,.006,.74),mat('pant','#bfe0ff',.3,emi=emi),(0,-.024,0),N,.0);return N
def globo(s,pos,an,al,c='#ffffff',ct='#1b2030',tam=.2,emi=.6,lado=0,rot=(0,0,0)):
    N=nudo('globo',pos,rot);q=al*.42;P=[(sx*(an/2-q)+q*math.cos(a),sz*(al/2-q)+q*math.sin(a)) for sx,sz,a0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)) for a in[math.radians(a0+i*9) for i in range(11)]];malla('g',[(x,0,z) for x,z in P],[tuple(range(len(P)))],mat('globo'+c,c,.4,emi=emi),N,suave=False,sol=.05);texto(s,(0,-.075,0),tam,ct,1.6 if ct=='#ffffff' else 0,padre=N)
    if lado:malla('cola',[(lado*an*.30,-.02,-al*.4),(lado*an*.14,-.02,-al*.4),(lado*an*.36,-.02,-al*.78)],[(0,1,2)] if lado<0 else [(1,0,2)],mat('globo'+c,c),N,suave=False,sol=.03)
    return N
