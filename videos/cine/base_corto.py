"""Cosas que comparten los cortos en 3D de 1 minuto: campo, arboles, papa, nene y la parte que filma. Uso en <tema>3d.py: exec(open('base_corto.py')...) y al final exec(FILMA)."""
import sys,os,time,math,random,json;AQ=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,AQ)
_q=open(os.path.join(AQ,'pueblo3d.py'),encoding='utf-8').read();exec(_q[_q.index('import sys,os'):_q.index('# ---------- escenas')])
_q=open(os.path.join(AQ,'telefono3d.py'),encoding='utf-8').read();exec(_q[_q.index("VE,AM,RO="):_q.index('def cabana')]);exec(_q[_q.index('def nevar'):_q.index('def fuera')])
FILMA=_q[_q.index('def cuadro'):] if 'def cuadro' in _q else ''
OB=lambda n:bpy.data.objects[n]
def quita(*n):
    for o in list(bpy.data.objects):
        if o.name.split('.')[0] in n:bpy.data.objects.remove(o)
def pon(n,pos=None,k=None,rot=None):
    o=OB(n)
    if pos is not None:o.location=pos
    if k is not None:o.scale=(k,)*3
    if rot is not None:o.rotation_euler=rot
    return o
CIELOS=dict(oro=([(-1,'#c98a5a'),(-.02,'#ff9a5a'),(.04,'#ffc07a'),(.13,'#ffd9a8'),(.36,'#8fb4dc'),(1,'#3a6cb4')],1.05),gris=([(-1,'#8a96a8'),(0,'#c9d2dc'),(.10,'#b4c2d2'),(.4,'#8a9cb8'),(1,'#5a6e92')],.9),dia=([(-1,'#a8c890'),(0,'#dff0fa'),(.10,'#b8dcf4'),(.4,'#6fb0e6'),(1,'#2f74c4')],1.1),
 alba=([(-1,'#3a3a5a'),(-.01,'#ff9a78'),(.05,'#ffbf98'),(.16,'#c9a8c8'),(.4,'#5a74b4'),(1,'#24387a')],.9))
def arbolito(x,y,z=0,k=1.,c='#4f8a3c',sem=0,tr='#6b4a30'):   # copa de bolas sobre un tronco
    ra=random.Random(sem);co=m.mat('copa'+c,c,.9,bump=(3,1.,'ruido'));m.tubo('tron',[(x,y,z-.2),(x+.06*k,y,z+.9*k),(x,y,z+1.9*k)],.16*k,m.mat('corteza'+tr,tr,.9,bump=(6,1,'ruido')),R=[1.3,1,.7],res=3)
    for i in range(6):a=i*1.05+ra.random();r=.62*k*(i<5);h=ra.uniform(.62,.95)*k;m.bola('hoj',(x+r*math.cos(a),y+r*math.sin(a),z+(2.25+.55*ra.random()+.6*(i==5))*k),(h,h,h*.86),co,nu=20,nv=14)
def campo(hora='oro',t=0,camino=True,verde='#6f9a4a',arb='#4f8a3c',sol=(20,60,14),fs=3.4,sem=3,n=26,cs='#ffc890',casas=True):   # lomas, camino que se va, arboles y pueblito al fondo
    c,f=CIELOS[hora];m.cielo(c,f,sol=((sol[0],sol[1],sol[2]),'#ffe2b0',.045,16) if hora in('oro','alba') else None);V=[];F=[];nx,ny=70,60;ZZ=lambda x,y:.9*math.sin(x*.11+.6)*math.cos(y*.09)*S(3,12,abs(x))+2.6*S(26,70,y)*(1+.5*math.sin(x*.07+1))+.10*math.sin(x*.9)*math.cos(y*.8)*S(2.2,4,abs(x))
    for j in range(ny+1):
        for i in range(nx+1):x=-70+2*i;y=-14+1.9*j;V.append((x,y,ZZ(x,y)-.02))
    for j in range(ny):
        for i in range(nx):a=j*(nx+1)+i;F.append((a,a+1,a+nx+2,a+nx+1))
    m.malla('suelo',V,F,m.mat('pastoc'+verde,verde,.95,sheen=.3,bump=(2.2,1.,'ruido')))
    if camino:
        V=[];F=[]
        for j in range(61):y=-14+1.5*j;x=1.6*math.sin(y*.05)*S(4,40,y);w=1.25;V+=[(x-w,y,ZZ(x,y)+.03),(x+w,y,ZZ(x,y)+.03)]
        m.malla('camino',V,[(2*j,2*j+1,2*j+3,2*j+2) for j in range(60)],m.mat('tierrac','#c9a478',.95,bump=(3,.8,'ruido')))
    ra=random.Random(sem)
    for i in range(n):
        s=-1 if i%2 else 1;x=s*ra.uniform(3.2,17)+1.6*math.sin(0);y=ra.uniform(1,46);arbolito(x,y,ZZ(x,y),ra.uniform(.9,1.7),arb if ra.random()<.7 else {'#4f8a3c':'#6aa044','#c9772f':'#d99a3a'}.get(arb,arb),i)
    if casas:
        L=Lote(1.,(0,0,0))
        for i,(x,y) in enumerate(((-9,58),(-3,63),(4,60),(10,64),(-15,66),(16,58))):casita(L,(x,y,ZZ(x,y)+.3),ra.uniform(-.3,.3),1.3,.6 if hora=='oro' and i%2 else 0.,30+i)
        L.fin()
    q=m.luz('SUN',(sol[0]*3,sol[1]*(1 if hora!='dia' else -.6),max(sol[2],9)*3),(0,0,0),fs,cs,ang=.03);m.luz('AREA',(-7,-9,7),(0,0,1.5),420,'#cfe0ff' if hora!='oro' else '#ffe8d0',6.);return ZZ
def papa(gesto='serio',viejo=False,n='pa',**k):   # el papa: bigote, camisa de cuadros; viejo = canas
    c='#b9bcc4' if viejo else '#3a2a20';k.setdefault('bufanda',False);R=m.muchacho(gesto,n=n,pelo=c,sueter=('#8a5a34','#7a4c2a'),**k);K=OB(n+'_cab');ma=bpy.data.materials['pelo'+c]
    for e in(-1,1):m.tubo(n+'_bigo',[(e*.01,m.frente(0,2.27)-.03,2.275),(e*.11,m.frente(.1,2.255)-.050,2.262),(e*.24,m.frente(.2,2.19)-.035,2.205)],.052,ma,K,R=[.85,1.1,.35])
    if viejo:
        for e in(-1,1):m.tubo(n+'_gaf',[(e*.235+.175*math.cos(a*math.pi/8),m.frente(.235,2.56)-.085,2.56+.170*math.sin(a*math.pi/8)) for a in range(17)],.014,m.mat('gafas','#3a2a20',.3,metal=.6),K)
        m.tubo(n+'_gaf',[(-.065,m.frente(0,2.56)-.085,2.58),(0,m.frente(0,2.56)-.10,2.60),(.065,m.frente(0,2.56)-.085,2.58)],.014,bpy.data.materials['gafas'],K)
    return R
def nene(gesto='feliz',k=.56,n='ni',**q):R=m.muchacho(gesto,n=n,**q);R.scale=(k,)*3;return R
