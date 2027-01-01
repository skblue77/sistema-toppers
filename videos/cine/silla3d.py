"""«La silla vacia» (short de 42 s, 3D): un estadio lleno con una sola silla vacia.
blender -b --python silla3d.py -- salida ancho muestras [gpu] segundos|a-b"""
import os;_b=os.path.join(os.path.dirname(os.path.abspath(__file__)),'base_corto.py');exec(open(_b,encoding='utf-8').read())
import numpy as np
from mathutils import Matrix
LADO=lambda s,z,x=.62,y=-.10:[(s*.44,0,1.58),(s*.62,y*.5,(1.58+z)/2),(s*x,y,z)]
ARR=lambda s,z=2.75,x=.82:[(s*.44,0,1.58),(s*.86,-.10,2.05),(s*x,-.16,z)]
def mujer(n,c,gesto='feliz',largo=.95,**q):R=m.muchacho(gesto,n=n,pelo=c,bufanda=False,**q);p.melena(n,c,largo);return R
def mama(gesto='feliz',n='ma',**q):   # la mama: pelo castaño y sueter rosado
    R=mujer(n,'#6a3a24',gesto,1.02,sueter=('#d86a8a','#bf5676'),**q)
    for e in(-1,1):m.bola(n+'_are',(e*.69,-.06,2.34),(.04,.04,.05),m.mat('oro','#e0a030',.22,metal=1),OB(n+'_cab'),nu=14,nv=10)
    return R
# ---------- la gente: plantillas completas que se repiten (misma malla, miles de veces)
_MOL={}
PIELES=('#f0b48a','#d89468','#a86a44','#f6c8a4','#8a5636')
def funde(R):   # junta todas las piezas de un personaje en arreglos
    dg=bpy.context.evaluated_depsgraph_get();V=[];LV=[];LS=[];MI=[];mats=[];nv=nl=0
    L=[R]+list(R.children_recursive);inv=R.matrix_world.inverted()
    for o in L:
        if o.type not in('MESH','CURVE'):continue
        e=o.evaluated_get(dg);me=e.to_mesh();a=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',a);M=np.array(inv@o.matrix_world);a=a.reshape(-1,3)@M[:3,:3].T+M[:3,3]
        l=np.empty(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',l);s=np.empty(len(me.polygons),np.int32);me.polygons.foreach_get('loop_start',s);i=np.empty(len(me.polygons),np.int32);me.polygons.foreach_get('material_index',i);mp=[]
        for x in o.data.materials:
            if x.name not in mats:mats.append(x.name)
            mp.append(mats.index(x.name))
        V.append(a);LV.append(l+nv);LS.append(s+nl);MI.append(np.array(mp,np.int32)[np.clip(i,0,len(mp)-1)]);nv+=len(a);nl+=len(l);e.to_mesh_clear()
    return np.concatenate(V).astype(np.float32),np.concatenate(LV),np.concatenate(LS),np.concatenate(MI),mats
POSES=dict(arriba=dict(brazos={-1:ARR(-1),1:ARR(1)}),uno=dict(brazos={-1:LADO(-1,.98),1:ARR(1,2.9,.70)}),palmas=dict(brazos={-1:[(-.44,0,1.58),(-.66,-.35,1.55),(-.10,-.62,1.85)],1:[(.44,0,1.58),(.66,-.35,1.55),(.10,-.62,1.85)]}),quieto=dict(brazos={-1:LADO(-1,1.0),1:LADO(1,1.0)}))
GENTE=[('#3a2418',('#e0a030','#c88c24'),0,0),('#7a4a2c',('#d84a3a','#bf3c2e'),1,1),('#1f1a22',('#3a9a6a','#2f8258'),2,0),('#c58a3a',('#8a5ac0','#744aa6'),3,1),('#4a2a1c',('#f2f0ea','#dcd8cc'),4,0),('#2b1826',('#3a7ad0','#2f66b4'),0,1),('#a8a8b0',('#d87a3a','#bf682c'),3,0)]
def moldes(poses):   # devuelve {(pose,i): malla}; se calculan una vez y se vuelven a cargar en cada cuadro
    O={}
    for po in poses:
        for i,(pe,su,pi,muj) in enumerate(GENTE):
            if (po,i) not in _MOL:
                R=m.muchacho('feliz',n='mol',pelo=pe,sueter=su,bufanda=False,**POSES[po])
                if muj:p.melena('mol',pe,.9)
                bpy.context.view_layer.update();_MOL[(po,i)]=funde(R)
                for o in [R]+list(R.children_recursive):bpy.data.objects.remove(o)
            V,LV,LS,MI,mats=_MOL[(po,i)];me=bpy.data.meshes.new('gente');me.vertices.add(len(V));me.vertices.foreach_set('co',V.ravel());me.loops.add(len(LV));me.loops.foreach_set('vertex_index',LV);me.polygons.add(len(LS));me.polygons.foreach_set('loop_start',LS)
            for x in mats:
                q=PIELES[pi];c=next((w for w in(pe,)+su if x.endswith(w)),None)
                if x=='piel':me.materials.append(m.mat('piel'+q,q,.45,coat=.1))
                elif c:me.materials.append(m.mat(x,c,.7))
                else:me.materials.append(m.mat(x,{'pantalon':'#232a55','zapato':'#f2f4f8','oscuro':'#1a1020','blanco':'#fbf8f4','iris':'#1b0f22','brillo':'#ffffff','nariz':'#d88f66','labio':'#8c3a36'}.get(x,'#888888'),.4))
            me.polygons.foreach_set('material_index',MI);me.polygons.foreach_set('use_smooth',np.ones(len(LS),bool));me.update(calc_edges=True);O[(po,i)]=me
    return O
AX,AY=17.,25.   # media cancha
def anillo(o,paso=1.72):   # puntos parejos del borde de un ovalo, con su normal
    a,b=AX+o,AY+o;u=np.linspace(0,2*np.pi,1441);e=.78;x=a*np.sign(np.cos(u))*np.abs(np.cos(u))**e;y=b*np.sign(np.sin(u))*np.abs(np.sin(u))**e;s=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(y)))];n=int(s[-1]/paso);q=np.linspace(0,s[-1],n,endpoint=False);X=np.interp(q,s,x);Y=np.interp(q,s,y);nx=X/a**2;ny=Y/b**2;r=np.hypot(nx,ny);return X,Y,nx/r,ny/r
def fila(r):return (3.2+r*1.75,1.5+r*1.0) if r<15 else (3.2+r*1.75+3.0,1.5+r*1.0+4.6)   # (distancia, altura): dos bandejas
NF=30
def la_silla():   # puesto vacio: fila 5, al fondo (+y)
    o,z=fila(5);X,Y,nx,ny=anillo(o);i=int(np.argmin(np.abs(X)+1e3*(Y<0)));return 5,i,float(X[i]),float(Y[i]),z
FV,IV,SX,SY,SZ=la_silla()
def asiento(P,g,c,luz_=0,k=1.):
    R=vacio('silla',None,P,(0,0,g));R.scale=(k,)*3;ma=m.mat('plast'+c,c,.32,coat=.6,emi=luz_);me=m.mat('tubog','#8a92a4',.35,metal=.7);placa('res',1.15,1.05,.10,.20,ma,R,(0,.42,1.42),(-.12,0,0),bis=.03);placa('ase',1.15,.95,.12,.20,ma,R,(0,-.02,.86),(-math.pi/2+.06,0,0),bis=.03)
    for x in(-.42,.42):m.tubo('pat',[(x,.05,.84),(x,.12,0)],.05,me,R)
    return R
def estadio(t,anim=1.,poses=('arriba','uno','palmas'),vacia=True,corte=None,letra=None,luz_=1.,silla_on=1.,rmax=NF,quietos=False,silla=True):
    """corte(x,y,r)->bool quita gente que no se ve; letra(ang,r)->color de la tarjeta"""
    noche(.5);O=moldes(poses);P=list(O);ra=np.random.default_rng(5);con=m.mat('concreto','#4a5068',.85,bump=(1.5,.3,'ruido'));V=[];F=[];N=180;u=np.linspace(0,2*np.pi,N,endpoint=False);e=.78
    def aro(o,z):a,b=AX+o,AY+o;return np.c_[a*np.sign(np.cos(u))*np.abs(np.cos(u))**e,b*np.sign(np.sin(u))*np.abs(np.sin(u))**e,np.full(N,z)]
    pf=[(2.2,0),(2.2,1.5)]
    for r in range(NF):
        o,z=fila(r)
        if r==15:pf+=[(o-.95-2.,pf[-1][1]),(o-.95-2.,z)]
        pf+=[(o-.9,z),(o+.85,z)]
    pf+=[(pf[-1][0],pf[-1][1]+3),(pf[-1][0]+1,-1)];A_=np.concatenate([aro(o,z) for o,z in pf]);J_=len(pf);F=[(j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i) for j in range(J_-1) for i in range(N)];m.malla('gradas',A_.tolist(),F,con,suave=False)
    for r,c,al in((0,'#4fb4ff',.55),(15,'#ffffff',.8)):   # franja de luz en cada bandeja
        o,z=fila(r);o=o-.95-(2.05 if r else .1);B=np.concatenate([aro(o-.03,z-al),aro(o-.03,z-.12)]);m.malla('led',B.tolist(),[(i,(i+1)%N,N+(i+1)%N,N+i) for i in range(N)],m.mat('ledm%d'%r,c,emi=(2.2,1.5)[r>0]*luz_),suave=False)
    co=bpy.context.scene.collection.objects
    for r in range(rmax):
        o,z=fila(r);X,Y,nx,ny=anillo(o);g=np.arctan2(-nx,ny);w=ra.random((len(X),4));ul=None
        for i in range(len(X)):
            if vacia and r==FV and i==IV:continue
            x,y=float(X[i]),float(Y[i])
            if corte and corte(x,y,r):continue
            k=int(w[i,0]*len(P));k=(k+1)%len(P) if i and P[k][1]==ul else k;ul=P[k][1];f=w[i,1]*6.28;sp=7.5+3*w[i,2];ju=.30*max(0,math.sin(t*sp+f))*anim*(w[i,3]>.35);q=bpy.data.objects.new('g',O[P[k]]);co.link(q);s=.60+.06*w[i,2];q.scale=(s,)*3;q.location=(x-float(nx[i])*.15,y-float(ny[i])*.15,z+ju);q.rotation_euler=(0,.07*math.sin(t*sp*.5+f)*anim,float(g[i])+.3*(w[i,1]-.5))
            if letra:
                c=letra(x,y,r,f)
                if c:h=bpy.data.objects.new('tj',placa_(c));co.link(h);h.location=(x-float(nx[i])*.75,y-float(ny[i])*.75,z+1.9+ju*.4);h.rotation_euler=(.25,0,float(g[i]))
    if silla:asiento((SX,SY,SZ),0,'#e02c3a',0,.92)
    # cancha
    q=[];
    for i in range(14):
        y0=-AY-3+(2*AY+6)*i/14;y1=y0+(2*AY+6)/14;m.malla('pasto',[(-AX-3,y0,0),(AX+3,y0,0),(AX+3,y1,0),(-AX-3,y1,0)],[(0,1,2,3)],m.mat('verde%d'%(i%2),('#2f8a3c','#3ca048')[i%2],.9,sheen=.3,bump=(18,.6,'ruido')),suave=False)
    bl=m.mat('raya','#f4f8f4',.7,emi=.15);ln=lambda a,b,z=.02:m.tubo('ln',[a+(z,),b+(z,)],.07,bl,None,res=1);X_,Y_=AX-1.5,AY-1.5
    for a,b in(((-X_,-Y_),(X_,-Y_)),((X_,-Y_),(X_,Y_)),((X_,Y_),(-X_,Y_)),((-X_,Y_),(-X_,-Y_)),((-X_,0),(X_,0))):ln(a,b)
    m.tubo('ln',[(4.6*math.cos(i*math.pi/24),4.6*math.sin(i*math.pi/24),.02) for i in range(49)],.07,bl,None,res=1)
    for s in(-1,1):
        for a,b in(((-7,s*Y_),(-7,s*(Y_-7))),((-7,s*(Y_-7)),(7,s*(Y_-7))),((7,s*(Y_-7)),(7,s*Y_))):ln(a,b)
        po=m.mat('poste','#ffffff',.3,coat=.5);m.tubo('arco',[(-3.2,s*Y_,0),(-3.2,s*Y_,3.4),(3.2,s*Y_,3.4),(3.2,s*Y_,0)],.11,po,None,res=2);re=m.mat('red','#dfe6f0',.8)
        for i in range(13):x=-3.2+6.4*i/12;m.tubo('re',[(x,s*Y_,3.4),(x,s*(Y_+1.1),2.6),(x,s*(Y_+1.5),0)],.018,re,None,res=1)
        for j in range(7):f=j/6;m.tubo('re',[(-3.2,s*(Y_+1.5-1.5*f**3),3.4*f),(3.2,s*(Y_+1.5-1.5*f**3),3.4*f)],.018,re,None,res=1)
    # reflectores
    o,z=fila(NF-1);to=m.mat('torre','#2a3040',.5,metal=.6);fo=m.mat('foco','#f4f8ff',emi=26*luz_)
    for sx in(-1,1):
        for sy in(-1,1):
            x,y=sx*(AX+o)*.80,sy*(AY+o)*.80;T=vacio('tor',None,(x,y,z),(0,0,math.atan2(sx*-1.,sy*1.)));m.tubo('mt',[(0,1.5,-6),(0,1.5,9)],.5,to,T,res=1);caja('pan',(0,1.2,11),(9,.6,5.4),to,T,bis=.1)
            for i in range(5):
                for j in range(3):m.bola('fc',(-3.4+1.7*i,.75,9.4+1.6*j),(.62,.16,.62),fo,T,nu=14,nv=8)
            l=m.luz('AREA',(x*.97,y*.97,z+11),(0,0,3),17000*luz_,'#eaf2ff',9);l.visible_camera=False;l.visible_glossy=False
    if silla_on>0 and silla:m.luz('SPOT',(SX*.6,SY-11,SZ+13),(SX,SY+.1,SZ+1.1),2600*silla_on,'#fff2d8',1.5)
def placa_(c):   # tarjeta que levanta la gente
    n='tarj'+c
    if n in bpy.data.meshes:return bpy.data.meshes[n]
    me=bpy.data.meshes.new(n);a,b,h=.84,.03,.60;V=[(x*a,y*b,z*h) for x in(-1,1) for y in(-1,1) for z in(-1,1)];me.from_pydata(V,[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);me.materials.append(m.mat(n,c,.6,emi=.25));return me
def sentada(n,R):   # piernas dobladas, sentada en la silla
    quita(n+'_pierna',n+'_zap');pa_=m.mat('pantalon','#232a55');za=m.mat('zapato','#f2f4f8')
    for e in(-1,1):m.tubo(n+'_pi',[(e*.19,0,.84),(e*.21,-.34,.86),(e*.21,-.50,.74),(e*.21,-.52,.34)],.135,pa_,R);m.esfera(n+'_za',lambda x,y,z,e=e:(e*.21+x*.165,-.60+y*.27,.20+max(-.10,z*.115)),za,R)
def confeti(t,cj,n=160,sem=2):
    ra=random.Random(sem);(x0,x1),(y0,y1),(z0,z1)=cj
    for i in range(n):
        a=ra.random()*6.28;z=z1-((z1-z0)*ra.random()+t*ra.uniform(1.1,2.))%(z1-z0);o=m.malla('cf',[(-.07,0,-.05),(.07,0,-.05),(.07,0,.05),(-.07,0,.05)],[(0,1,2,3)],m.mat('cf%d'%(i%4),('#e02c3a','#ffd23a','#4fb4ff','#f4f4f4')[i%4],.6,emi=.15),suave=False);o.location=(ra.uniform(x0,x1)+.2*math.sin(t*2+a),ra.uniform(y0,y1),z);o.rotation_euler=(a+t*4,a*2+t*3,a)
def letrero(tx,P,g,an,al,c='#f4f0e6',ct='#d3202f',tam=.34,rx=0.):
    V=vacio('let',None,P,(rx,0,g));caja('ca',(0,0,0),(an,.05,al),m.mat('carton'+c,c,.8),V,bis=.02);p.texto(tx,(0,-.04,0),tam,ct,padre=V);return V
def solo(q=0.,t=0,pos=(0,0,0),giro=math.pi,gesto='serio',**k):return m.muchacho(gesto,pos=pos,giro=giro,t=t,**k)
def cerca(x0,y0,rad):return lambda x,y,r:math.hypot(x-x0,y-y0)>rad
# ---------- escenas
def e_estadio(t,d):   # de noche, lleno hasta arriba
    k=t/d;e=S(0,1,k);estadio(t,poses=('arriba','uno'));solo(t=t,brazos=BR());ra=random.Random(int(t*12))
    for i in range(46):   # flashes
        r=ra.randrange(4,NF);o,z=fila(r);a=ra.random()*6.28;m.bola('fl',((AX+o)*.9*math.cos(a),(AY+o)*.9*math.sin(a),z+2),.22,m.mat('flash','#ffffff',emi=16),None,nu=8,nv=6)
    cam((lp(34,9,e),lp(-88,-52,e),lp(74,40,e)),(lp(2,0,e),lp(-2,6,e),lp(0,4,e)),(0,10,6),8.,lp(30,34,e),lp(-.06,.01,k));return .55,.75
def e_una(t,d):   # y una sola silla sin nadie
    k=t/d;e=S(0,.92,k);estadio(t,poses=('arriba','uno','palmas'),corte=lambda x,y,r:y<12 or abs(x)>24);cam((lp(5.5,.9,e),lp(SY-20,SY-5.6,e),lp(SZ+8,SZ+2.5,e)),(SX,SY,lp(SZ+1.4,SZ+1.25,e)),(SX,SY,SZ+1),2.4,lp(40,46,e),lp(.05,0,e));return .5,.3
def e_cual(t,d):   # el, mirandola desde la cancha
    k=t/d;e=S(0,1,k);estadio(t,.5,poses=('arriba','uno'),corte=lambda x,y,r:y>-6,silla=False,silla_on=0);solo(t=t,giro=math.pi+.05,mira=(.1+.3*S(.5,1.2,t),.75-1.0*S(d*.62,d*.80,t)),inclina=-.07+.10*S(d*.6,d*.85,t),cierra=max(0,1-abs(t-d*.66)/.11),brazos=BR());m.luz('AREA',(2.6,5.2,4.6),(0,0,2.4),330,'#fff0d8',1.6);cam((lp(-1.5,.5,e),lp(5.6,4.5,e),lp(1.7,2.3,e)),(0,0,lp(2.3,2.45,e)),(0,.6,2.4),2.0,42,lp(.03,-.02,k));return .6,.25
def e_todos(t,d):   # toda la tribuna salta por el
    k=t/d;e=S(0,1,k);o,z=fila(3);estadio(t,1.5,poses=('arriba','uno','palmas'),corte=lambda x,y,r:x<10 or abs(y)>19 or r>16,silla=False,silla_on=0);confeti(t,((AX-2,AX+9),(-6,7),(1,12)),190);m.luz('AREA',(AX-9,-3,12),(AX+5,0,5),5200,'#ffe8c8',5);cam((AX-6.2,lp(-5.2,2.2,e),lp(4.6,6.0,e)),(AX+6,lp(-1.6,3.4,e),lp(5.2,6.2,e)),(AX+5,lp(-2,3,e),5),2.6,34,lp(-.05,.04,k));return .5,.2
def e_mama(t,d):   # la mama en la primera fila
    k=t/d;e=S(0,1,k);o,z=fila(0);X=AX+o;q=lambda x,y,r:x<10 or abs(y)>15 or r>11 or (r==0 and abs(y)<2.4);estadio(t,.9,poses=('arriba','uno','palmas'),corte=q,silla=False,silla_on=0);g=S(d*.52,d*.66,t);gr=-math.pi/2;ju=.20*abs(math.sin(t*8))*(1-g)
    R=mama('feliz' if g<.5 else 'serio',pos=(X-.5,-.55,z+ju),giro=gr,t=t,inclina=-.12*(1-g)+.10*g,cierra=max(.9*(1-g)*(math.sin(t*3.2)>.2),0),brazos={-1:[(-.44,0,1.58),(-.80,-.40,1.72),(lp(-.30,-.14,g),lp(-.78,-.50,g),lp(2.10,1.72,g))],1:[(.44,0,1.58),(.80,-.40,1.72),(lp(.30,.55,g),lp(-.78,-.30,g),lp(2.10,1.25,g))]});R.scale=(.80,)*3
    if g<.9:   # boca abierta al gritar
        for o_ in list(bpy.data.objects):
            if o_.name.startswith('ma_boca'):bpy.data.objects.remove(o_)
        m.bola('grito',(0,m.frente(0,2.14)+.012,2.14),(.10,.03,.085+.035*math.sin(t*21)),m.mat('bocaa','#5a1a20',.5),OB('ma_cab'),nu=24,nv=14)
    R=m.muchacho('feliz',n='ve',pelo='#a8a8b0',sueter=('#4a7ac0','#3c66a4'),bufanda=False,pos=(X-.35,1.15,z+.16*abs(math.sin(t*7+1))),giro=gr-.1,t=t,brazos={-1:ARR(-1,2.7),1:ARR(1,2.7)});R.scale=(.78,)*3;V=letrero('¡ESE ES\nMI HIJO!',(X-1.35,-.55,z+.55),gr,2.3,1.05,tam=.36,rx=0);m.luz('AREA',(X-6,-2.6,7),(X,0,z+2),900,'#ffe6c8',2.2)
    cam((lp(X-7.2,X-5.0,e),lp(-3.4,-.9,e),lp(z+.9,z+1.7,e)),(X,lp(.1,-.35,e),lp(z+1.55,z+1.65,e)),(X-.9,-.5,z+1.8),2.4,40,lp(.03,-.015,k));return .5,.2
def e_amigo(t,d):   # el amigo, con el uniforme del trabajo
    k=t/d;e=S(0,1,k);o,z=fila(2);X=-(AX+o);q=lambda x,y,r:x>-10 or abs(y-4)>15 or r>12 or (r==2 and abs(y-4)<1.5) or (r<2 and abs(y-4)<2.6);estadio(t,1.,poses=('arriba','uno','palmas'),corte=q,silla=False,silla_on=0);gr=math.pi/2;ju=.34*abs(math.sin(t*6.5));w=.22*math.sin(t*9)
    R=m.muchacho('feliz',n='am',pelo='#c58a3a',sueter=('#e8e4da','#d4cfc2'),bufanda=False,pos=(X+.3,4,z+ju),giro=gr,t=t,ladea=.06*math.sin(t*6.5),brazos={-1:[(-.44,0,1.58),(-.80,-.35,1.42),(-.52,-.62,1.95)],1:[(.44,0,1.58),(.84,-.12,2.05),(.80+w,-.20,2.80)]});R.scale=(.80,)*3;K=OB('am_cab');ro=m.mat('uniforme','#2f9a5a',.7,sheen=.3);m.esfera('gorra',lambda x,y,z:(x*.735,y*.70+.02,2.86+max(-.02,z)*.72),ro,K,40,28);m.esfera('vis',lambda x,y,z:(x*.50,-.66+y*.36,2.90+z*.035-.10*x*x-.06*S(-.2,-1,y)),ro,K,36,14)
    m.esfera('delan',lambda x,y,z:(x*.36,-.20-.19*math.sqrt(max(0,1-x*x*.8))+y*.02,1.16+z*.44),ro,R,32,24);p.texto('EQUIPO',(0,-.415,1.28),.13,'#ffffff',padre=R)
    G=vacio('dedo',R,(.80+w,-.20,2.86),(0,.25*w,0));am=m.mat('espuma','#e02c3a',.9,sheen=.5);placa('pal',.62,.62,.20,.20,am,G,(0,0,.22),bis=.05);placa('ded',.24,.80,.20,.11,am,G,(-.10,0,.78),bis=.05);p.texto('1',(0,-.12,.20),.40,'#ffffff',padre=G)
    m.luz('AREA',(X+6,2,8),(X,4,z+2),900,'#ffe6c8',2.2);cam((lp(X+6.0,X+4.9,e),lp(6.4,4.2,e),lp(z+.7,z+1.6,e)),(X,lp(3.9,4.0,e),lp(z+1.75,z+1.80,e)),(X+.5,4,z+2),2.6,40,lp(-.03,.02,k));return .5,.2
def e_letras(t,d):   # la tribuna entera levanta tarjetas: TU
    k=t/d;e=S(0,1,k);B={'T':['11111','00100','00100','00100','00100','00100','00100'],'U':['10001','10001','10001','10001','10001','10001','01110'],"'":['00011','00110']}
    def letra(X,Y,r,f):
        if Y>-20 or abs(X)>27 or r>14:return None
        q=S(0,.30,t-.40-.9*(.5-X/54));x=5.5-X/(2.45*(1+.043*r));y=(14.4-r)/1.75-1.2;on=False
        if 0<=x<5 and 0<=y<7:on=B['T'][int(y)][int(x)]=='1'
        elif 6<=x<11 and 0<=y<7:on=B['U'][int(y)][int(x-6)]=='1'
        elif y<-.25:on=8.3<=x<9.6
        return ('#e02c3a' if on else '#f0f4fa') if q>.5 else '#3a7ad0'
    solo(t=t,pos=(.1,-4.5,0),giro=0,mira=(0,.6),inclina=-.08,brazos=BR());estadio(t,.35,poses=('quieto',),corte=lambda x,y,r:y>-14 or r>21,letra=letra,silla=False,silla_on=0);m.luz('AREA',(0,-4,16),(0,-AY-14,8),9000,'#eef4ff',9);cam((lp(-4.0,1.2,e),lp(4,15,e),lp(4.5,9.5,e)),(0,-AY-10,lp(8.6,9.2,e)),(0,-AY-10,8),6.,lp(27,26,e),lp(-.03,.01,k));return .45,.2
def e_cancha(t,d):   # solo, en medio; todo en silencio
    k=t/d;e=S(0,1,k);estadio(t*.18,.5,poses=('arriba','uno'),corte=lambda x,y,r:y<-4 and abs(x)<9,luz_=lp(1,.55,S(0,.8,t)));m.luz('SPOT',(-4,-9,17),(0,0,1.6),5200,'#fff2d8',2.2);solo(t=t,brazos=BR(),mira=(0,.5));m.bola('balon',(.95,.2,.36),.36,m.mat('balonm','#f4f4f4',.35,coat=.5),None);a=lp(-.55,.10,e);r=lp(9.5,8.2,e);cam((r*math.sin(a),-r*math.cos(a),lp(1.2,2.0,e)),(0,3,lp(2.9,3.1,e)),(0,0,2),3.,36,lp(.03,0,k));return .6,.3
def boleto(P,g,k=1.):
    V=vacio('bol',None,P,(-.18,0,g));V.scale=(k,)*3;caja('bo',(0,0,0),(1.02,.03,.62),m.mat('papel','#fff4dc',.8),V,bis=.01);p.texto('RESERVADO',(0,-.03,.11),.150,'#d3202f',padre=V);p.texto('para ti',(0,-.03,-.13),.135,'#3a3040',padre=V);return V
def e_dijo(t,d):   # el lugar apartado
    k=t/d;e=S(0,1,k);estadio(t*.25,.5,poses=('palmas','quieto','uno'),corte=lambda x,y,r:y<12 or abs(x)>15 or r>14 or (r in(3,4) and abs(x-SX)<2.2));boleto((SX,SY-.02,SZ+1.14),0,.9);m.luz('AREA',(SX-2,SY-4,SZ+4),(SX,SY,SZ+1),110,'#fff0d8',1.2);cam((lp(SX+1.5,SX-.35,e),SY-lp(4.6,3.4,e),SZ+lp(2.6,2.1,e)),(SX,SY+.1,SZ+lp(1.15,1.12,e)),(SX,SY,SZ+1.1),2.0,40,lp(.03,-.01,k));return .5,.3
def e_cuenta(t,d):   # la pantalla gigante lleva la cuenta
    k=t/d;e=S(0,1,k);estadio(t,.5,poses=('arriba','uno'),corte=lambda x,y,r:y<4);solo(t=t,brazos=BR(),mira=(0,.8),inclina=-.08);T1=J.get('llegaron',27.1)-ESC[9][1];T2=J.get('una',27.76)-ESC[9][1];n=int(round(39999*S(.25,T1,t)**.8));V=vacio('pant',None,(0,AY-4,13.2),(.16,0,0));caja('ma',(0,.3,0),(13.6,.6,10.2),m.mat('marcop','#141824',.4,metal=.5),V,bis=.1);caja('pa',(0,-.03,0),(12.8,.1,9.4),m.mat('pantn','#0e2450',.4,emi=.9),V,bis=0)
    p.texto('LLEGARON',(0,-.12,3.2),1.45,'#8fd0ff',emi=1.3,padre=V);p.texto(f'{n:,}'.replace(',',' '),(0,-.12,.85),2.9,'#ffffff',emi=1.5,padre=V)
    if t>T2:z=1+.25*math.exp(-(t-T2)*9);p.texto('FALTÓ',(-1.5,-.12,-2.8),1.35*z,'#ff4a4a',emi=1.6,padre=V);p.texto('1',(3.0,-.12,-2.75),2.5*z,'#ff4a4a',emi=2.,padre=V)
    for x in(-5,5):m.tubo('cab',[(x,AY-4,18),(x*1.3,AY+2,38)],.10,m.mat('cable','#1a2030',.5),None,res=1)
    cam((lp(2.0,-.6,e),lp(-8.6,-7.4,e),lp(1.1,1.5,e)),(lp(.4,0,e),AY-6,lp(8.0,11.6,S(0,.5,k))),(0,9,8),7.,lp(28,36,e),lp(.03,-.01,k));return .55,.3
def e_quien(t,d):   # el balon a sus pies y el mirando para alla
    k=t/d;e=S(0,1,k);estadio(t,.8,poses=('arriba','uno'),corte=lambda x,y,r:y<2,silla_on=1.6);solo(t=t,pos=(-.35,2.6,0),brazos=BR(),mira=(0,.6),inclina=-.06);B=m.bola('balon',(.95,-1.4,.42),.42,m.mat('balonm','#f4f4f4',.35,coat=.5),None)
    for i,(a,b) in enumerate(((0,1.2),(1.25,.3),(2.5,.5),(3.8,.25),(5.0,.45),(1.9,1.35),(4.4,1.3))):q=(math.cos(a)*math.cos(b),math.sin(a)*math.cos(b)*-1,math.sin(b)) if i else (.1,-.55,.83);m.bola('par',(.95+.36*q[0],-1.4+.36*q[1],.42+.36*q[2]),.135,m.mat('negrob','#1c1e2a',.35,coat=.5),None,nu=18,nv=12)
    cam((lp(1.9,.9,e),lp(-5.4,-4.7,e),lp(.55,.85,e)),(.1,6,lp(3.0,3.6,e)),(.9,-1.4,.5),lp(2.4,2.4,e),30,lp(.02,-.02,k));return .55,.3
def e_mires(t,d):   # deja de mirarla
    k=t/d;e=S(0,1,k);g=S(d*.42,d*.80,t);estadio(t,.5,poses=('arriba','uno'),corte=lambda x,y,r:y>-6,silla=False,silla_on=0);solo('serio',t=t,gesto='triste' if t<d*.45 else 'serio',giro=math.pi-1.05*g,mira=(lp(0,-.2,g),lp(.7,.1,g)),inclina=lp(-.07,0,g),cierra=S(d*.34,d*.44,t)*(1-S(d*.72,d*.84,t)),brazos=BR());m.luz('AREA',(-3.0,5.4,4.6),(0,0,2.4),330,'#fff0d8',1.6);cam((lp(.9,-.5,e),lp(5.0,4.2,e),lp(2.6,2.45,e)),(0,0,2.45),(0,.5,2.45),2.0,44,lp(-.03,.015,k));return .6,.25
def e_sienta(t,d):   # alguien que si queria verlo
    k=t/d;e=S(0,1,k);u=S(.1,d*.36,t);v=S(d*.38,d*.58,t);estadio(t,.7,poses=('palmas','quieto','uno'),corte=lambda x,y,r:y<12 or abs(x)>15 or r>14 or (r in(3,4) and abs(x-SX)<2.3) or (r==5 and 0<x-SX<4.2 and u<.98));x=lp(SX+3.0,SX,u);f=t*8
    R=mujer('al','#8a3f22','feliz',.80,sueter=('#f2c230','#dcae24'),pos=(x,SY-.10-.28*v,SZ+lp(.06*abs(math.sin(f))*(1-u),.26,v)),giro=lp(-1.25,0,S(.7,1,u)),t=t,inclina=.03,mira=(0,-.35),cierra=max(0,1-abs(t-d*.80)/.11),rodillas=False,brazos={-1:[(-.44,0,1.58),(-.66,-.32,1.35),(-.22,-.62,1.42)],1:[(.44,0,1.58),(.66,-.32,1.35),(lp(.22,.80,S(d*.66,d*.80,t)),lp(-.62,-.30,S(d*.66,d*.80,t)),lp(1.42,2.55+.12*math.sin(t*9),S(d*.66,d*.80,t)))]});R.scale=(.80,)*3
    if v>.25:sentada('al',R)
    B=vacio('vas',R,(-.02,-.66,1.40));torno('balde',[(.001,-.26),(.20,-.26),(.28,.20),(.25,.20),(.001,.10)],m.mat('cartonr','#e02c3a',.6),B,36);ra=random.Random(3)
    for i in range(26):a=ra.random()*6.28;r=.22*ra.random()**.5;m.bola('pal',(r*math.cos(a),r*math.sin(a),.20+.07*ra.random()),.055,m.mat('palomita','#fff4cc',.8),B,nu=10,nv=8)
    m.luz('AREA',(SX-2.4,SY-4.4,SZ+4.4),(SX,SY,SZ+1.4),lp(90,330,S(.4,1,k)),'#ffcf90',1.6);cam((lp(SX-1.9,SX+.35,e),SY-lp(6.4,4.9,e),SZ+lp(2.5,2.2,e)),(lp(SX+.35,SX,e),SY,SZ+1.55),(SX,SY-.3,SZ+1.7),2.2,40,lp(-.02,.015,k));return .5,.25
def juntos(t,x=0,y=0,z=0,b=1.):   # el y su mama, abrazados de lado
    a=.72;r=.012*math.sin(t*2.2);m.muchacho('feliz',pos=(x-a,y-.10,z),giro=.30,t=t,ladea=(.09+r)*b,mira=(0,0),cierra=S(.9,1.1,t)*(1-S(1.9,2.1,t)),brazos={-1:[(-.44,0,1.58),(-.42,-.56,1.50),(.42,-.98,1.52)],1:[(.44,0,1.58),(.95,.10,1.75),(1.45,.25,1.62)]});mama('feliz',pos=(x+a,y+.10,z),giro=-.30,t=t,ladea=-(.09+r)*b,cierra=S(.5,.75,t),brazos={1:[(.44,0,1.58),(.44,-.58,1.36),(-.40,-.98,1.32)],-1:[(-.44,0,1.58),(-.95,.12,1.80),(-1.40,.20,1.72)]})
def e_busca(t,d):   # le da la espalda a la silla y corre a la primera fila
    k=t/d;e=S(0,1,k);u=S(.0,d*.46,t);o,z=fila(0);X=AX-2.2;estadio(t,1.1,poses=('arriba','uno','palmas'),corte=lambda x,y,r:x<9 or abs(y)>17 or r>13,silla=False,silla_on=0);f=t*12;on=S(d*.44,d*.56,t)
    if on<.5:m.muchacho('feliz',pos=(lp(X-7.5,X-1.9,u),-.2,.10*abs(math.sin(f))),giro=math.pi/2+.0,t=t,inclina=.08,brazos={-1:LADO(-1,1.6,1.0,-.2+.35*math.sin(f)),1:LADO(1,1.6,1.0,-.2-.35*math.sin(f))});pasos(f,.85,'m');mama('feliz',pos=(X+.2,-.1,0),giro=-math.pi/2,t=t,brazos={-1:LADO(-1,1.9,1.05,-.3),1:LADO(1,1.9,1.05,-.3)})
    else:
        R=vacio('gir',None,(X-.6,-.15,0),(0,0,-1.05));juntos(t-d*.5)
        for n in('m','ma'):OB(n).parent=R
    confeti(t,((X-6,X+5),(-5,5),(.3,8)),110,4);m.luz('AREA',(X-7,-6,7),(X,0,2),900,'#ffe6c8',2.4);cam((lp(X-7.4,X-6.0,e),lp(-5.8,-3.6,e),lp(1.5,2.2,e)),(lp(X-2.2,X-.5,e),0,lp(2.0,2.1,e)),(X-.9,-.3,2.),3.,lp(36,42,e),lp(.03,-.015,k));return .5,.2
def e_final(t,d):   # y el estadio entero detras
    k=t/d;e=S(0,1,k);estadio(t,1.,poses=('arriba','uno','palmas'),corte=lambda x,y,r:y<-2 and abs(x)<16,silla=False,silla_on=0);juntos(t,0,-1.);confeti(t,((-5,5),(-3,7),(.3,10)),170,6);m.luz('AREA',(-3.5,-7,6),(0,-1,2),620,'#ffe6c8',2.4);cam((lp(-1.0,.9,e),lp(-6.4,-10.4,e),lp(1.9,3.0,e)),(0,lp(0,4,e),lp(2.25,4.2,e)),(0,-1.2,2.2),3.4,lp(36,32,e),lp(-.02,.015,k));return .55,.25
FPS=24;J={}
ESC=[(e_estadio,0),(e_una,3.9),(e_cual,5.1),(e_todos,6.96),(e_mama,8.6),(e_amigo,11.84),(e_letras,14.48),(e_cancha,17.76),(e_dijo,21.04),(e_cuenta,23.36),(e_quien,28.48),(e_mires,30.72),(e_sienta,33.12),(e_busca,36.16),(e_final,38.88)];FINV=42.15
if os.path.exists(os.path.join(AQ,'silla_tiempos.json')):J=json.load(open(os.path.join(AQ,'silla_tiempos.json')));ESC=[(f,a) for (f,_),a in zip(ESC,J['esc'])];FINV=J['fin']
exec(FILMA)
