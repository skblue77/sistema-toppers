"""Nuestro muchacho en 3D (Blender 4.5), con la misma cara, sueter azul de dos tonos y bufanda roja de los videos.
Uso: import muneco as m; m.limpia(); h=m.muchacho(gesto='triste', disfraz='mascara'); ...  1 unidad = 1 metro de juguete; mira hacia -Y."""
import bpy,math,random,bmesh
from mathutils import Vector,Euler
C=lambda h,a=1:tuple(((int(h[i:i+2],16)/255)**2.2) for i in(1,3,5))+(a,)
S=lambda a,b,x:(lambda t:t*t*(3-2*t))(max(0,min(1,(x-a)/(b-a))))
def limpia():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def col(o,padre=None):
    bpy.context.scene.collection.objects.link(o)
    if padre:o.parent=padre
    return o
_M={}
def mat(n,c='#ffffff',r=.5,metal=0,sss=0,sheen=0,coat=0,emi=0,bump=None,**k):
    if n in bpy.data.materials:return bpy.data.materials[n]
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];i=b.inputs
    i['Base Color'].default_value=C(c);i['Roughness'].default_value=r;i['Metallic'].default_value=metal
    if sss:i['Subsurface Weight'].default_value=sss;i['Subsurface Radius'].default_value=(.12,.05,.03)
    if sheen:i['Sheen Weight'].default_value=sheen;i['Sheen Roughness'].default_value=.4
    if coat:i['Coat Weight'].default_value=coat;i['Coat Roughness'].default_value=.08
    if emi:i['Emission Color'].default_value=C(c);i['Emission Strength'].default_value=emi
    if bump:   # (escala, fuerza, tipo)
        co=t.nodes.new('ShaderNodeTexCoord');bu=t.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=bump[1];bu.inputs['Distance'].default_value=.02
        if bump[2]=='tejido':
            w=t.nodes.new('ShaderNodeTexWave');w.inputs['Scale'].default_value=bump[0];w.inputs['Distortion'].default_value=1.2;w.inputs['Detail'].default_value=2;w.bands_direction='Z';f=w.outputs['Fac']
        else:
            w=t.nodes.new('ShaderNodeTexNoise');w.inputs['Scale'].default_value=bump[0];w.inputs['Detail'].default_value=8;f=w.outputs['Fac']
        t.links.new(co.outputs['Object'],w.inputs['Vector']);t.links.new(f,bu.inputs['Height']);t.links.new(bu.outputs['Normal'],i['Normal'])
        if bump[2]=='rayones':   # brillo desigual del metal
            mr=t.nodes.new('ShaderNodeMapRange');mr.inputs['To Min'].default_value=max(.05,r-.12);mr.inputs['To Max'].default_value=r+.22;t.links.new(f,mr.inputs['Value']);t.links.new(mr.outputs['Result'],i['Roughness'])
    return m
def malla(n,V,F,m=None,padre=None,suave=True,sub=0,sol=0,bis=0):
    me=bpy.data.meshes.new(n);me.from_pydata(V,[],F);me.update();o=bpy.data.objects.new(n,me);col(o,padre)
    if m:me.materials.append(m)
    if suave:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if sol:q=o.modifiers.new('s','SOLIDIFY');q.thickness=sol;q.offset=1
    if bis:q=o.modifiers.new('b','BEVEL');q.width=bis;q.segments=3
    if sub:q=o.modifiers.new('u','SUBSURF');q.levels=q.render_levels=sub
    return o
def esfera(n,f,m,padre=None,nu=48,nv=32,quita=None,**k):
    """esfera deformada: f(x,y,z)->(x,y,z); quita(x,y,z)->True borra ese punto"""
    V=[];F=[]
    for j in range(nv+1):
        a=math.pi*j/nv
        for i in range(nu):
            b=2*math.pi*i/nu;V.append((math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),math.cos(a)))
    for j in range(nv):
        for i in range(nu):
            q=(j*nu+i,(j+1)*nu+i,(j+1)*nu+(i+1)%nu,j*nu+(i+1)%nu)
            if quita:
                p=[f(*V[z]) for z in q];
                if quita(*[sum(w[e] for w in p)/4 for e in(0,1,2)]):continue
            F.append(q)
    return malla(n,[f(*v) for v in V],F,m,padre,**k)
def bola(n,c,r,m,padre=None,**k):
    r=(r,)*3 if not hasattr(r,'__len__') else r
    return esfera(n,lambda x,y,z:(c[0]+x*r[0],c[1]+y*r[1],c[2]+z*r[2]),m,padre,**k)
def tubo(n,P,r,m,padre=None,R=None,res=6):
    cu=bpy.data.curves.new(n,'CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=res;cu.use_fill_caps=True;sp=cu.splines.new('BEZIER');sp.bezier_points.add(len(P)-1)
    for i,p in enumerate(P):
        b=sp.bezier_points[i];b.co=p;b.handle_left_type=b.handle_right_type='AUTO'
        if R:b.radius=R[i]
    cu.materials.append(m);o=bpy.data.objects.new(n,cu);return col(o,padre)
# ---- la cabeza: mas ancha arriba y menton fino, como en el dibujo
HC=(0,0,2.62)
def cab(k=1,e=0):
    def f(x,y,z):
        a=1-.34*S(0,1,-z)**1.0;w=.66*a*(1+.04*S(-.2,.5,z));return (HC[0]+x*w*k,HC[1]+y*.60*(1-.16*S(0,1,-z))*k,HC[2]+z*(.80 if z<0 else .70)*k+e)
    return f
def frente(x,z,k=1.0):   # y de la cara en (x,z)
    zz=(z-HC[2])/(.80 if z<HC[2] else .70)/k;a=1-.34*S(0,1,-zz);w=.66*a*(1+.04*S(-.2,.5,zz))*k;q=1-zz*zz-(x/w)**2
    return -.60*(1-.16*S(0,1,-zz))*k*math.sqrt(max(0,q))
GESTO={'triste':dict(ce=.34,bo=-.05,pa=.18),'serio':dict(ce=-.12,bo=0,pa=.08),'feliz':dict(ce=.08,bo=.09,pa=0),'enojo':dict(ce=-.42,bo=-.03,pa=.16),'susto':dict(ce=.22,bo=-.02,pa=-.05)}
def muchacho(gesto='serio',disfraz=None,mira=(0,0),brazos=None,pos=(0,0,0),giro=0,n='m',mascara_puesta=True,pelo='#2b1826',sueter=('#2f6fc0','#2459a4'),inclina=0,bufanda=True,rodillas=False,ladea=0,t=0,cierra=0,baja=None):
    g=dict(GESTO[gesto]);g['pa']=max(g['pa'],cierra*.98);R=bpy.data.objects.new(n,None);col(R);R.location=pos;R.rotation_euler=(0,0,giro)
    K=bpy.data.objects.new(n+'_cab',None);col(K,R);K.location=(0,0,0);piv=Vector((0,0,1.86));K.rotation_euler=(inclina,ladea,0);K.location=piv-Euler((inclina,ladea,0)).to_matrix()@piv
    piel=mat('piel','#f0b48a',.42,sss=.25,coat=.12);pe=mat('pelo'+pelo,pelo,.36,coat=.3,bump=(6,.12,'ruido'));osc=mat('oscuro','#1a1020',.35);bl=mat('blanco','#fbf8f4',.12,coat=.8)
    esfera(n+'_cara',cab(),piel,K,64,48)
    for e in(-1,1):bola(n+'_oreja',(e*.665,.02,2.53),(.085,.075,.135),piel,K)
    # pelo: casco con linea de frente en curva y mechoncito
    fk=cab(1.075,.015);V=[];F=[];nu,nv=120,40
    def borde(b):   # altura del borde del pelo segun el angulo (frente = -90 grados)
        d=abs((b+math.pi/2+math.pi)%(2*math.pi)-math.pi)   # 0 al frente, pi atras
        fr=2.62+.36-.055*math.cos(math.sin(d)*4.4)+.05*math.sin(b+math.pi/2)*(-1)
        return fr*(1-S(.98,1.14,d))+(2.60*(1-S(1.50,1.85,d))+2.22*S(1.50,1.85,d))*S(.98,1.14,d)
    for i in range(nu):
        b=2*math.pi*i/nu;zz=(borde(b)-HC[2]-.015);zz=zz/(.80 if zz<0 else .70)/1.075;am=math.acos(max(-1,min(1,zz)))
        for j in range(nv+1):
            a=am*(j/nv);p=fk(math.sin(a)*math.cos(b),math.sin(a)*math.sin(b),math.cos(a));w=1+.012*math.sin(b*17+j*.12)*S(.05,.5,j/nv);V.append((p[0]*w,p[1]*w,p[2]))
    F=[(i*(nv+1)+j,i*(nv+1)+j+1,((i+1)%nu)*(nv+1)+j+1,((i+1)%nu)*(nv+1)+j) for i in range(nu) for j in range(nv)]
    malla(n+'_pelo',V,F,pe,K,sol=.04,bis=0,sub=1)
    tubo(n+'_mecha',[(-.06,-.10,3.33),(.0,-.16,3.46),(.10,-.20,3.50),(.17,-.20,3.44)],.075,pe,K,R=[1.2,1,.6,.08])
    # ojos
    for e in(-1,1):
        x=e*.235;z=2.56;y=frente(x,z)
        cr=S(.45,.95,g['pa']);hu=.040*cr;bola(n+'_ojo',(x,y+.012,z),(.158,.062-.022*cr,.168),bl,K,nu=40,nv=28)   # ojo cerrado: el iris se mete detras del parpado y la pestana baja
        px=x+mira[0]*.055-e*.012;pz=z+mira[1]*.06;bola(n+'_iris',(px,y-.044+hu,pz),(.094,.022,.104),mat('iris','#1b0f22',.08,coat=1),K)
        bola(n+'_bri',(px-.034,y-.069+hu*1.5,pz+.040),(.028,.01,.030),mat('brillo','#ffffff',.2,emi=1.6),K,nu=16,nv=10);bola(n+'_bri2',(px+.034,y-.066+hu*1.5,pz-.040),(.013,.008,.014),mat('brillo','#ffffff',.2,emi=1.6),K,nu=12,nv=8)
        if g['pa']>0:   # parpado de arriba
            esfera(n+'_par',lambda a,b,c,x=x,y=y,z=z:(x+a*.166,y+.012+b*(.074-.016*cr),z+c*.176),piel,K,40,28,quita=lambda a,b,c,z=z:c<z+.168*(1-2*g['pa'])+.0)
        tubo(n+'_pest',[(x-.150,y-.014*cr,z+.075-.125*cr),(x-.08,y-.052+.012*cr,z+.150-.272*cr),(x+.08,y-.052+.012*cr,z+.150-.272*cr),(x+.150,y-.014*cr,z+.075-.125*cr)],.014+.003*cr,osc,K)
        ce=g['ce'];a=(x-.13,z+.27+(-e*ce*-.13 if 0 else 0));P=[]
        for q in(-1,0,1):
            xx=x+q*.135;zz=z+.255+(-q*e)*ce*.13+(.018 if q==0 else 0);P.append((xx,frente(xx,zz)-.022,zz))
        tubo(n+'_ceja',P,.030,osc,K,R=[.8,1.05,.8])
    tubo(n+'_nariz',[(.0,frente(0,2.44)-.004,2.46),(.032,frente(.03,2.37)-.028,2.375),(-.008,frente(0,2.335)-.006,2.335)],.017,mat('nariz','#d88f66',.5,sss=.2),K)
    b=g['bo'];z=2.165;tubo(n+'_boca',[(q*.105,frente(q*.105,z)-.008,z+(q*q)*b) for q in(-1,-.5,0,.5,1)],.016,mat('labio','#8c3a36',.45),K)
    # cuerpo
    s1=mat('sueter'+sueter[0],sueter[0],.85,sheen=.5,bump=(26,.35,'tejido'));s2=mat('sueter'+sueter[1],sueter[1],.85,sheen=.5,bump=(26,.35,'tejido'))
    def cu(x,y,z):
        k=1+.10*S(.2,-1,z);sq=lambda v:math.copysign(abs(v)**.72,v);return (sq(x)*.46*k*(1-.18*S(.35,1,z)),sq(y)*.33*k,1.25+sq(z)*.56)
    o=esfera(n+'_cuerpo',cu,s1,R,64,40);o.data.materials.append(s2)
    for p in o.data.polygons:p.material_index=1 if p.center.x<0 else 0
    pan=mat('pantalon','#232a55',.8,sheen=.3,bump=(40,.2,'ruido'));za=mat('zapato','#f2f4f8',.35,coat=.4)
    for e in(-1,1):
        if rodillas:
            tubo(n+'_pierna',[(e*.19,0,.90),(e*.25,-.36,.70),(e*.25,-.20,.62),(e*.24,.40,.62)],.135,pan,R);bola(n+'_zap',(e*.24,.55,.64),(.15,.15,.20),za,R);continue
        tubo(n+'_pierna',[(e*.19,0,.86),(e*.20,0,.45),(e*.20,.01,.13)],.135,pan,R)
        esfera(n+'_zap',lambda x,y,z,e=e:(e*.21+x*.165,-.07+y*.27,max(.0,.10+z*.115)),za,R)
    br=brazos or {-1:[(-.44,0,1.58),(-.62,-.04,1.28),(-.60,-.16,.98)],1:[(.44,0,1.58),(.62,-.04,1.28),(.60,-.16,.98)]}
    for e in(-1,1):
        P=br[e];tubo(n+'_brazo',P,.125,s2 if e<0 else s1,R,R=[1.1]+[1]*(len(P)-2)+[.9]);bola(n+'_mano',P[-1],.135,piel,R);bola(n+'_hombro',P[0],.137,s2 if e<0 else s1,R)
    if bufanda:
        ro=mat('bufroja','#d3202f',.8,sheen=.6,bump=(30,.4,'tejido'));cr=mat('bufcrema','#ffe9cc',.8,sheen=.6,bump=(30,.4,'tejido'))
        V=[];F=[];Nu,Nv=72,18
        for i in range(Nu):
            a=2*math.pi*i/Nu
            for j in range(Nv):
                b=2*math.pi*j/Nv;r=.36+.125*math.cos(b);V.append((r*math.cos(a)*1.02,r*math.sin(a)*.92-.01,1.86+.115*math.sin(b)+.03*math.sin(a*3+1)))
        F=[(i*Nv+j,((i+1)%Nu)*Nv+j,((i+1)%Nu)*Nv+(j+1)%Nv,i*Nv+(j+1)%Nv) for i in range(Nu) for j in range(Nv)]
        o=malla(n+'_buf',V,F,ro,R,sub=1);o.data.materials.append(cr)
        for q,p in enumerate(o.data.polygons):p.material_index=1 if (q//Nv)%8>=5 else 0
        V=[];F=[];n1,n2=30,20
        for i in range(n1+1):
            t=i/n1
            for j in range(n2):
                b=2*math.pi*j/n2;V.append((.17+.115*math.copysign(abs(math.cos(b))**.6,math.cos(b)),-.40-.05*S(0,.4,t)+.045*math.sin(b),1.83-.62*t))
        F=[(i*n2+j,(i+1)*n2+j,(i+1)*n2+(j+1)%n2,i*n2+(j+1)%n2) for i in range(n1) for j in range(n2)]+[tuple(n1*n2+j for j in range(n2))]
        o=malla(n+'_buf2',V,F,ro,R);o.data.materials.append(cr)
        for q,p in enumerate(o.data.polygons):p.material_index=1 if (q//n2)%8 in(5,6,7) else 0
    if disfraz=='mascara':capa(R,K,n,t=t);
    if disfraz=='mascara' and mascara_puesta:mascara(K,n)
    return R
def mascara(padre,n='m',k=1.075,mitad=0):
    """mascara de metal hecha a la medida de su cara: se le siguen viendo los ojos"""
    me=mat('metal','#b9bec6',.30,metal=1,bump=(14,.10,'rayones'));f=cab(k)
    o=esfera(n+'_masc',f,me,padre,128,96,quita=lambda x,y,z:y>-.05 or z>2.98 or (mitad and (x-.05*math.sin(z*21)-.03*math.sin(z*47))*mitad<0),sol=.035)
    def corta(nn,V,F):
        c=malla(nn,V,F,None,padre,suave=False);bm=bmesh.new();bm.from_mesh(c.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(c.data);bm.free();c.hide_render=True;c.display_type='WIRE';b=o.modifiers.new('c','BOOLEAN');b.object=c;b.operation='DIFFERENCE';b.solver='EXACT'
    def prisma(P):
        m=len(P);V=[(x,-1.2,z) for x,z in P]+[(x,-.2,z) for x,z in P];return V,[tuple(range(m-1,-1,-1)),tuple(range(m,2*m))]+[(i,(i+1)%m,(i+1)%m+m,i+m) for i in range(m)]
    for e in(-1,1):
        P=[(.075,2.500),(.105,2.445),(.36,2.415),(.415,2.47),(.405,2.66),(.36,2.695),(.10,2.625),(.075,2.59)];P=[(e*x,z) for x,z in P]
        if e<0:P=P[::-1]
        corta(n+'_c%d'%e,*prisma(P))
    for q in range(-2,3):
        x=q*.075;h=.085-.012*abs(q);corta(n+'_r%d'%q,*prisma([(x-.018,2.165-h),(x+.018,2.165-h),(x+.018,2.165+h),(x-.018,2.165+h)]))
    b=o.modifiers.new('bi','BEVEL');b.width=.010;b.segments=2;b.limit_method='ANGLE';b.angle_limit=.6
    dor=mat('remache','#8d939c',.25,metal=1)
    for x,z in[(-.50,2.78),(.50,2.78),(-.52,2.42),(.52,2.42),(-.36,2.10),(.36,2.10),(-.2,1.93),(.2,1.93),(-.25,2.86),(.25,2.86)]:
        if mitad and x*mitad<0:continue
        bola(n+'_rem',(x,frente(x,z,k)-.040,z),(.026,.018,.026),dor,padre,nu=16,nv=10)
    # nariz y pliegue de la frente en relieve
    if mitad<=0:tubo(n+'_mn',[(0,frente(0,2.62,k)-.045,2.62),(0,frente(0,2.46,k)-.085,2.44),(0,frente(0,2.33,k)-.05,2.33)],.045,me,padre,R=[.6,1.1,.7])
    for e in((-1,1) if not mitad else (mitad,)):tubo(n+'_mc',[(e*.05,frente(.05,2.66,k)-.05,2.655),(e*.24,frente(.24,2.73,k)-.055,2.725),(e*.45,frente(.45,2.72,k)-.045,2.72)],.030,me,padre,R=[.9,1,.6])
    return o
def capa(R,K,n='m',c='#1f8f4d',viento=.35,t=0,capucha=True):
    T0=t
    te=mat('capa'+c,c,.78,sheen=.7,bump=(34,.35,'tejido'))
    V=[];F=[];nu,nv=96,36
    for i in range(nu+1):
        u=math.radians(-62+304*i/nu);cx,cz=math.cos(u),math.sin(u)
        for j in range(nv+1):
            v=j/nv;fi=v*math.pi/2;kk=math.cos(fi)**.62 if v<1 else 0;gr=1+.13*math.sin(fi*2)
            x=.735*cx*kk*gr*(1+.05*S(-.2,.6,cz));z=.80*cz*kk*gr+.10*S(.5,1,cz)*(1-v);y=-.44-.05*S(.4,1,cz)+1.18*math.sin(fi)+.012*math.sin(v*22+cx*3)
            V.append((x,y,2.60+z+.05*v))
    F=[(i*(nv+1)+j,(i+1)*(nv+1)+j,(i+1)*(nv+1)+j+1,i*(nv+1)+j+1) for i in range(nu) for j in range(nv)]
    if capucha:malla(n+'_capucha',V,F,te,K,sol=.05,sub=1)
    V=[];F=[];nu,nv=72,40
    for j in range(nv+1):
        t=j/nv
        for i in range(nu+1):
            ab=-.16+.25*S(.04,.26,t);a=math.pi*(ab+(1-2*ab)*i/nu);r=.50+.34*t+.07*math.sin(a*9+t*2-T0*2.6)*S(.05,.7,t);V.append((r*math.cos(a)*(1.05-.10*S(.0,.2,1-abs(2*i/nu-1))*0),r*math.sin(a)*.86+viento*t*t*(1+.28*math.sin(a*4+t*5-T0*3.4)),1.93-1.80*t+.05*math.sin(a*5+t*6-T0*3)*t))
    F=[(j*(nu+1)+i,(j+1)*(nu+1)+i,(j+1)*(nu+1)+i+1,j*(nu+1)+i+1) for j in range(nv) for i in range(nu)]
    malla(n+'_capa',V,F,te,R,sol=.03,sub=1)
    dor=mat('dorado','#d9a13a',.25,metal=1)
    for e in(-1,1):bola(n+'_broche',(e*.36,-.36,1.80),(.10,.05,.10),dor,R)
    tubo(n+'_cadena',[(-.34,-.40,1.78),(0,-.50,1.70),(.34,-.40,1.78)],.022,dor,R)
# ---- escenario
def camara(p,a,lente=50,foco=None,f=2.8,n='cam'):
    c=bpy.data.cameras.new(n);c.lens=lente;c.sensor_fit='VERTICAL';c.sensor_height=36;o=bpy.data.objects.new(n,c);col(o);o.location=p;o.rotation_euler=(Vector(a)-Vector(p)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.camera=o
    if foco:c.dof.use_dof=True;c.dof.focus_distance=foco;c.dof.aperture_fstop=f
    return o
def luz(t,p,a,e,c='#ffffff',tam=1,ang=.02):
    l=bpy.data.lights.new(t,t);l.energy=e;l.color=C(c)[:3]
    if t=='AREA':l.size=tam
    elif t=='SUN':l.angle=ang
    else:l.shadow_soft_size=tam
    if t=='SPOT':l.spot_size=math.radians(tam*10);l.spot_blend=.5
    o=bpy.data.objects.new(t,l);col(o);o.location=p;o.rotation_euler=(Vector(a)-Vector(p)).to_track_quat('-Z','Y').to_euler();return o
def cielo(cols,fz=1.,sol=None):
    """cielo en degradado: cols=[(altura -1..1, color)], sol=(direccion, color, tamano, fuerza)"""
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;t=w.node_tree;N=t.nodes;L=t.links;bg=N['Background'];g=N.new('ShaderNodeTexCoord');sx=N.new('ShaderNodeSeparateXYZ');mr=N.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=-1;r=N.new('ShaderNodeValToRGB');e=r.color_ramp
    L.new(g.outputs['Generated'],sx.inputs[0]);L.new(sx.outputs['Z'],mr.inputs['Value']);L.new(mr.outputs['Result'],r.inputs['Fac'])
    while len(e.elements)<len(cols):e.elements.new(.5)
    for q,(h,c) in zip(e.elements,cols):q.position=(h+1)/2;q.color=C(c)
    s=r.outputs['Color']
    if sol:
        d,c,ta,fu=sol;v=N.new('ShaderNodeVectorMath');v.operation='DOT_PRODUCT';v.inputs[1].default_value=Vector(d).normalized();no=N.new('ShaderNodeVectorMath');no.operation='NORMALIZE';L.new(g.outputs['Generated'],no.inputs[0]);L.new(no.outputs[0],v.inputs[0])
        for pot,fz2 in((1/ta**2*2,fu),(60,fu*.05),(9,fu*.014)):
            p=N.new('ShaderNodeMath');p.operation='POWER';p.use_clamp=False;mx=N.new('ShaderNodeMath');mx.operation='MAXIMUM';mx.inputs[1].default_value=0;L.new(v.outputs['Value'],mx.inputs[0]);L.new(mx.outputs[0],p.inputs[0]);p.inputs[1].default_value=pot
            mu=N.new('ShaderNodeVectorMath');mu.operation='SCALE';mu.inputs[0].default_value=C(c)[:3];q=N.new('ShaderNodeMath');q.operation='MULTIPLY';q.inputs[1].default_value=fz2;L.new(p.outputs[0],q.inputs[0]);L.new(q.outputs[0],mu.inputs['Scale']);ad=N.new('ShaderNodeVectorMath');ad.operation='ADD';L.new(s,ad.inputs[0]);L.new(mu.outputs[0],ad.inputs[1]);s=ad.outputs[0]
    L.new(s,bg.inputs['Color']);bg.inputs['Strength'].default_value=fz;return w
def mar(t=0,c='#0b3a4a',alto=.5,z=0,rep=5,res=12,tam=30,r=.06,viento=9):
    me=bpy.data.meshes.new('mar');me.from_pydata([(0,0,0),(1,0,0),(1,1,0),(0,1,0)],[],[(0,1,2,3)]);o=bpy.data.objects.new('mar',me);col(o);q=o.modifiers.new('o','OCEAN');q.geometry_mode='GENERATE';q.repeat_x=q.repeat_y=rep;q.resolution=q.viewport_resolution=res;q.spatial_size=tam;q.wave_scale=alto;q.choppiness=1.1;q.wind_velocity=viento;q.time=t;q.use_normals=False;q.wave_alignment=.3
    q.use_foam=True;q.foam_layer_name='foam';q.foam_coverage=.05
    o.location=(-tam*rep/2+0,-tam*1.0,z);m=mat('agua',c,r,coat=.4);m.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.33
    N=m.node_tree.nodes;L=m.node_tree.links;at=N.new('ShaderNodeVertexColor');at.layer_name='foam';mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs['A'].default_value=C(c);mx.inputs['B'].default_value=C('#d8eef2');L.new(at.outputs['Color'],mx.inputs['Factor']);L.new(mx.outputs['Result'],N['Principled BSDF'].inputs['Base Color'])
    for pp in o.data.polygons:pp.use_smooth=True
    o.data.materials.append(m);sm=o.modifiers.new('sm','SMOOTH');sm.iterations=0;return o
def roca(n,p,r,sem=0,c='#4a4458',al=.6):
    from mathutils import noise
    m=mat('roca'+c,c,.8,bump=(5,.7,'ruido'));ra=random.Random(sem);of=Vector((ra.random()*50,ra.random()*50,0))
    def f(x,y,z):
        v=Vector((x,y,z));k=1+.28*noise.noise(v*1.6+of)+.12*noise.noise(v*4+of);zz=z*al*k;return (p[0]+x*r*k,p[1]+y*r*k,p[2]+(min(zz,.18+.03*noise.noise(v*3)) if r>1 else zz)*r)
    return esfera(n,f,m,None,64,48)
def neblina(d=.02,c='#ffc9a0',tam=60,g=.6,z=0,alto=16):
    b=bpy.data.meshes.new('neb');h=tam/2;V=[(x*h,y*h,z+q*alto) for x in(-1,1) for y in(-1,1) for q in(0,1)];b.from_pydata(V,[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);o=bpy.data.objects.new('neb',b);col(o);m=bpy.data.materials.new('neb');m.use_nodes=True;t=m.node_tree;t.nodes.remove(t.nodes['Principled BSDF']);v=t.nodes.new('ShaderNodeVolumeScatter');v.inputs['Density'].default_value=d;v.inputs['Color'].default_value=C(c);v.inputs['Anisotropy'].default_value=g;t.links.new(v.outputs[0],t.nodes['Material Output'].inputs['Volume']);b.materials.append(m);return o
def saca(f,ancho=1080,muestras=128,gpu=True,motor='CYCLES',brillo=.35,contraste='AgX - Medium High Contrast',expo=0):
    s=bpy.context.scene;s.render.engine=motor;s.render.resolution_x=ancho;s.render.resolution_y=ancho*16//9;s.render.resolution_percentage=100;s.render.filepath=f;s.view_settings.view_transform='AgX';s.view_settings.look=contraste;s.view_settings.exposure=expo;s.render.image_settings.file_format='PNG'
    if motor=='CYCLES':
        s.cycles.samples=muestras;s.cycles.use_denoising=True;s.cycles.max_bounces=6;s.cycles.volume_bounces=0;s.cycles.use_adaptive_sampling=True;s.cycles.device='CPU'
        if gpu:
            p=bpy.context.preferences.addons['cycles'].preferences
            for k in('OPTIX','CUDA'):
                try:
                    p.compute_device_type=k;p.get_devices()
                    if any(d.type==k for d in p.devices):
                        for d in p.devices:d.use=d.type==k
                        s.cycles.device='GPU';s.cycles.denoising_use_gpu=True;break
                except Exception:pass
    s.use_nodes=True;t=s.node_tree;t.nodes.clear();a=t.nodes.new('CompositorNodeRLayers');b=t.nodes.new('CompositorNodeComposite');g=t.nodes.new('CompositorNodeGlare')
    g.glare_type='BLOOM'
    for q,v in(('Threshold',1.0),('Strength',brillo),('Size',.55)):
        if q in g.inputs:g.inputs[q].default_value=v
    t.links.new(a.outputs['Image'],g.inputs['Image']);t.links.new(g.outputs['Image'],b.inputs['Image']);bpy.ops.render.render(write_still=True)

def rayo(K,c='#ff1a24',largo=60,g=1.):
    """los dos rayos que salen de sus ojos (se pega a la cabeza)"""
    nu=mat('rayoN'+c,'#fff0ea',emi=9);m=mat('rayoR'+c,c,emi=0)
    if 'listo' not in m:
        m['listo']=1;t=m.node_tree;N=t.nodes;L=t.links;N.remove(N['Principled BSDF']);e=N.new('ShaderNodeEmission');e.inputs['Color'].default_value=C(c);e.inputs['Strength'].default_value=5*g;tr=N.new('ShaderNodeBsdfTransparent');mx=N.new('ShaderNodeMixShader');lw=N.new('ShaderNodeLayerWeight');lw.inputs['Blend'].default_value=.5;iv=N.new('ShaderNodeMath');iv.operation='SUBTRACT';iv.inputs[0].default_value=1;po=N.new('ShaderNodeMath');po.operation='POWER';po.inputs[1].default_value=2.4
        L.new(lw.outputs['Facing'],iv.inputs[1]);L.new(iv.outputs[0],po.inputs[0]);L.new(po.outputs[0],mx.inputs[0]);L.new(tr.outputs[0],mx.inputs[1]);L.new(e.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],N['Material Output'].inputs['Surface'])
    for e in(-1,1):
        p=(e*.235,-.60,2.56);q=(e*.10,-largo,2.56)
        tubo('ryN',[p,((p[0]*2+q[0])/3,-largo/3,2.56),q],.032*g,nu,K,R=[.8,2.2,5]);tubo('ryR',[p,((p[0]*2+q[0])/3,-largo/3,2.56),q],.15*g,m,K,R=[.8,2.6,6])
        for o in bpy.data.objects:
            if o.name.startswith('ry'):o.visible_shadow=False
        bola('ryO',(e*.235,-.60,2.56),(.17,.05,.18),nu,K)
def chispas(n,caja,cuantas=250,c='#ff8a3a',tam=.02,sem=1,emi=20,t=0,vel=.5):
    ra=random.Random(sem);V=[];F=[]
    for i in range(cuantas):
        p=[ra.uniform(*caja[q]) for q in(0,1,2)];p[0]+=.25*math.sin(t*1.3+i);p[2]=caja[2][0]+(p[2]-caja[2][0]+t*vel*(.5+(i%7)/7))%(caja[2][1]-caja[2][0]);h=tam*ra.uniform(.4,1.6);l=h*ra.uniform(1,4);k=len(V);d=ra.uniform(-1,1)
        V+=[(p[0]-h,p[1],p[2]),(p[0]+h,p[1],p[2]),(p[0]+d*l,p[1],p[2]+l),(p[0],p[1]-h,p[2]+h*.3)];F+=[(k,k+1,k+2),(k,k+3,k+2),(k+1,k+3,k+2)]
    return malla(n,V,F,mat('chispa'+c,c,emi=emi),suave=False)
