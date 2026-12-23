"""Banda de efectos y mezcla de MADE BY CLAUDE. Lee tiempos.json: cada sonido cae en el mismo instante que la animacion.
uso: python efectos.py cancion.wav carpeta_salida   -> mezcla.wav, solo_efectos.wav y hoja_de_efectos.txt
La caja de sonidos y el banco de grabaciones CC0 son los del video WHO REACHES THE TOP? (../../who-reaches-the-top/audio)."""
import sys,os,json
AQUI=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(AQUI,'../../who-reaches-the-top/audio'))
import sonidos as so
from sonidos import *
so.TUN=.17;so.TRAS=0            # la cancion pasa de Do mayor a Fa mayor, 17 centesimos arriba: todo lo que tiene nota usa Do re mi sol la
D=json.load(open(os.path.join(AQUI,'tiempos.json')));P=D['PULSO'];E=D['E'];X=D['X'];B=lambda n:n*P;FIN=E['sale']
M=Mezcla(FIN);A=M.add;rr=np.random.default_rng(5);C_=lambda f:f/30
su=lambda x:(lambda k:k*k*(3-2*k))(np.clip(x,0,1))
# ============ HERRAMIENTAS ============
G_=lambda n,lo=60:norm(filt(banco(n),lo))
SOP=G_('soplo');PKS=np.argmax(media(SOP**2,.06))/SR;ROC=G_('roce',150);GOLS=G_('golpe_sordo');PIE=G_('piedra_rota');T1=G_('trinquete',300);T2=G_('trinquete2',300);BAN=G_('bandera',150);MET=G_('metal1',200);PLA=G_('plastico',200)
NIEVE=[pico(G_(f'snowstep{i}',90),.03) for i in(1,2,3,4)]
TEC=[norm(filt(x,180)) for c in('3-155570-A-32','3-155568-A-32') for x in golpes(esc(c,lo=150),.28,.09,.012,.10)];CLIC=golpes(esc('3-155556-A-31',lo=150),.4,.2,.012,.12);print('teclas',len(TEC),'clics',len(CLIC))
def whoosh(t,dur,g,f0,f1,f2,pk=.5,bw=.8,pan=0,seed=0,name='',**kw):   # un soplo real; debajo, un barrido que lo alarga. pk = donde suena mas fuerte (cae en t)
    k=float(np.clip(.8/dur,.42,1.7));A(norm(filt(ritmo(SOP,k),60,min(9000,f1*3.5))),t-PKS/k,g+4,pan,name=name,**({'big':-15}|kw));A(barrido(dur,[(0,f0),(dur*pk,f1),(dur,f2)],bw,[(0,0),(dur*pk*.6,.28),(dur*pk,1),(dur*(pk+(1-pk)*.4),.35),(dur,0)],seed),t-dur*pk,g-4,pan,**kw)
def golpe(t,g,f0=120,f1=40,dec=.30,ruido=900,name='golpe',boom=-7):
    A(sub(1.2,f0,f1,.05,dec,2.6,.45),t,g-4,name=name);A(sub(.4,f0*3.4,f1*3.6,.03,.07,2.2,.6),t,g-7);A(norm(filt(rr.standard_normal(n_(.4)),160,ruido*2.6)*np.exp(-tt(.4)/.055)),t,g-5,big=-15)
    if boom is not None:A(sonic('bd_boom',1.05),t-.004,g+boom-4,big=-20)
def corte(t,g=-15,pan=0,s=0,name=''):   # el cambio de imagen en cada pulso: aire corto y un golpecito
    whoosh(t,.26,g,500,2600+300*(s%3),900,.62,.9,pan,s,name);A(sub(.25,150,60,.02,.06,1.8,.4),t,g+1)
def tecla(t,g,pan=0,k=1.,name=''):A(ritmo(TEC[int(rr.integers(len(TEC)))],k*rr.uniform(.94,1.07)),t-.012,g+rr.uniform(-2.5,1),pan,small=-19,name=name)
def clic(t,g,pan=0,name=''):A(ritmo(CLIC[0],rr.uniform(.92,1.1)),t-.012,g,pan,small=-20,name=name)
def pop(t,m,g,pan=0,d=.10,name=''):   # burbuja de la pantalla: tono que sube
    u=tt(d*2.2);f=nota(m)*(1+.35*np.exp(-u/.018)*-1);A(np.sin(TAU*np.cumsum(f)/SR)*np.exp(-u/(d*.45)),t,g,pan,small=-17,name=name)
def campana(t,m,g,pan=0,d=1.6,name=''):
    f=nota(m);A(norm(orq([(0,[m],d*.8,104)],9,d).mean(1))+.35*modal([f,2*f,3*f,4.02*f],[d*.5,d*.35,d*.2,d*.12],[1,.5,.25,.12],d,.06,m),t,g,pan,big=-12,name=name)
KAL={}
def madera(t,m,g,pan=0,d=.35,name=''):   # marimba real: las "burbujas" de pensar y exportar (con tonos puros parecian un telefono ocupado)
    if m not in KAL:KAL[m]=norm(orq([(0,[m],.3,108)],12,.6).mean(1))
    A(fade(KAL[m][:n_(d)],.001,d*.5),t,g,pan,small=-16,name=name)
def motor(t,dur,m0,m1,g,pan=0,s=0,name=''):   # servo de robot: zumbido de motor electrico, engranes y aire
    r=np.random.default_rng(s);u=tt(dur);f=np.interp(u,[0,dur*.25,dur*.75,dur],[nota(m0)*.55,nota(m1),nota(m1)*1.02,nota(m0)*.6])*(1+.012*filt(r.standard_normal(len(u)),None,60)*8);p=TAU*np.cumsum(f)/SR
    y=sum(np.sin(p*h+h)/h**.7 for h in(1,2,3,5,7,11,13));di=.55+.45*np.sign(np.sin(p*.25));n=filt(r.standard_normal(len(u)),900,7000)*di;A(fade(filt(norm(y)*.45*di+norm(n)*.75,380,7000),.02,.05),t,g,pan,small=-15,name=name)
def camara(t,g,pan=0,name=''):   # obturador: dos laminas y el resorte
    for q,k,d in((0,1.25,0),(.055,.95,-3)):A(ritmo(T1,k)[:n_(.07)],t+q-.006,g+d,pan,small=-15,name=name if q==0 else '');A(ritmo(PLA,1.5*k)[:n_(.05)],t+q-.004,g+d-5,pan)
def amb(x,a,b,g,r=.05,pts=None,name='',**kw):   # ambiente entre a y b (segundos)
    x=x if x.ndim>1 else x[:,None]*np.array([.7,.7]);m=n_(b-a);x=rms(x,r)[:m];q=pts or [(0,0),(.05,1),(b-a-.04,1),(b-a,0)];A(x*np.interp(np.arange(len(x))/SR,*zip(*q))[:,None],a,g,name=name,**kw)
def dos(d,f):return np.stack([f(1),f(2)],1)[:n_(d)]
def hojas(t,dur,g,n,s=0,name=''):   # muchas paginas que pasan volando
    r=np.random.default_rng(s)
    for i in range(n):q=dur*(i/n)**.8;A(pagina(s*50+i),t+q,g+4-5*q/dur+r.uniform(-4,1),r.uniform(-.7,.7),big=-18,name=name if i==0 else '')
def sube(a,b,g,f0,f1,name='',tono=None):   # crece hasta b y se corta
    d=b-a;A(barrido(d,[(0,f0),(d,f1)],.9,[(0,0),(d*.6,.35),(d*.97,1),(d,0)],int(a*7)),a,g,name=name)
    if tono:u=tt(d);f=nota(tono[0])*(nota(tono[1])/nota(tono[0]))**((u/d)**1.6);p=TAU*np.cumsum(f)/SR;A(filt(sum(np.sin(p*h)/h for h in(1,2,3,4)),200,5000)*(u/d)**2.2,a,g-6,big=-14)
PB=nota(84);CH=lambda d,ns,ap,s=0:so.coro(d,ns,ap,s)
# ============ 2023 ============
golpe(.0,-9,105,42,.28,700,'aparece el papel',-9);A(pagina(3),.0,-13,-.2,small=-14);whoosh(.10,.9,-13,900,420,160,.2,1.1,.1,1,'la camara se aleja');A(pagina(8),.42,-20,.3)
whoosh(E['dos']-.03,.42,-9,400,2600,700,.78,1.1,.3,2,'latigazo');golpe(E['dos'],-8,115,40,.30,700,'papel negro');A(pagina(4),E['dos']+.02,-15,.1,small=-13)
def contexto(ini,t,k):
    whoosh(t-.02,.40,-10,300,2300,800,.85,1.1,-.1,int(t),'se mete en el papel');golpe(t,-8.5+k,110,38,.34,700,'100K' if k==0 else '200K',-6);pop(t,72,-12,0,.13);A(sonic('drum_cymbal_soft',1.1,900)[:n_(1.1)],t,-22,big=-14)
    hojas(t+.03,1.15,-15+k,34+int(k*8),int(t),'las paginas');amb(dos(1.33,lambda s:barrido(1.33,[(0,700),(1.33,260)],1.1,[(0,.3),(.3,1),(1.33,.3)],s+int(t))),t,t+1.33,-13,.05)
contexto(E['dos'],X['pill1'],0);whoosh(E['dosuno'],.36,-11,600,2400,900,.7,1,-.3,5);golpe(E['dosuno'],-9,115,40,.28,700,'Claude 2.1');A(pagina(6),E['dosuno']+.02,-15,-.1,small=-13);contexto(E['dosuno'],X['pill2'],1.5)
# ============ 2024 ============
t=E['tres'];golpe(t,-7,125,42,.34,1200,'las franjas de color',-6);whoosh(t+.02,.8,-12,600,3000,500,.3,1.2,.2,12);A(brillo(1.8,[(0,30),(1.8,8)],3,PB),t,-25,big=-12)
for i in range(18):A(modal([nota(84+(0,2,4,7)[i%4])],[.03],[1],.1,.2,i),t+i/9,-25,(-.4,.4)[i%2],name='gira la estrella' if i==0 else '')
t=E['tresmedio'];whoosh(t,.36,-10,500,2600,700,.75,1,.2,15);golpe(t,-9,112,40,.28,700,'Claude 3.5');A(pagina(9),t+.02,-15,.1,small=-13);whoosh(t+.75,.7,-20,1500,5200,2500,.5,.7,0,16,'luz que cruza')
t=E['tressiete'];whoosh(t-.02,.34,-10,400,2400,900,.75,1,-.4,18,'se corre a un lado');golpe(t,-10,120,46,.22,800,'Claude 3.7',-10);pop(t+.02,64,-10,0,.16)
for i in range(12):madera(t+.12+i*.099,(76,79,81)[i%3],-15,(-.25,0,.25)[i%3],.2,'pensando' if i==0 else '')
# ============ 2025 - 2026 ============
t=E['cuatro'];golpe(t,-7,120,36,.42,900,'la galaxia',-5);A(brillo(1.9,[(0,60),(.5,25),(1.9,14)],7,PB),t,-21,big=-9);whoosh(t+.04,1.0,-13,1800,700,200,.12,1.2,0,20)
t=E['opus45'];golpe(t,-8,120,40,.34,900,'la luz azul',-7);campana(t,88,-15,-.2,1.5);campana(t+.02,79,-17,.2,1.5);whoosh(t+.45,1.1,-15,700,3400,1500,.4,.8,.3,22,'cruza el destello')
t=E['cinco'];golpe(t,-7.5,120,36,.40,900,'Claude 5',-6);campana(t,91,-16,.2,1.4);A(brillo(1.4,[(0,50),(1.4,20)],9,PB),t,-22,big=-10);whoosh(t+.5,1.2,-15,900,3000,1200,.45,.8,.2,24)
t=E['opus55'];golpe(t,-10,110,40,.20,700,'',-12);sube(t,E['opus56'],-8.5,300,6500,'el salto',(48,84));A(sonic('drum_cymbal_soft',1.,400)[:n_(.66)][::-1],t,-15,name='platillo al reves')
t=E['opus56'];golpe(t,-2.5,135,34,.60,1500,'EL GOLPE: Opus 5.6',-3);A(sonic('drum_splash_hard',.92,300)[:n_(1.9)],t-.003,-11,big=-12,name='platillo');A(barrido(1.2,[(0,3000),(1.2,300)],1.3,[(0,1),(.25,.6),(1.2,0)],27),t,-12,big=-10);campana(t,84,-13,0,1.6)
# ============ LA PREGUNTA ============
t=E['chat'];whoosh(t-.02,.34,-12,700,2600,900,.7,1,.2,29);A(sub(.25,140,60,.02,.07,1.8,.4),t,-12);a,b=X['escribe'];N=26
for i in range(N):tecla(a+(b-a)*i/N,-11,-.15+.3*((i*7)%5)/5,1.,'escribe: Make an edit about yourself' if i==0 else '')
clic(X['clic'],-5,.35,'clic en enviar');pop(X['clic']+.03,79,-13,.2,.09);whoosh(X['clic']+.12,.3,-16,600,2200,1200,.5,.8,.1,30)
for i in range(7):madera(X['piensa']+i*.083,(72,76,79,81,84,79,88)[i],-10,(-.3,.3)[i%2],.3,'piensa' if i==0 else '')
sube(B(31.35),E['marte'],-11,250,4200,'la estrella crece',(48,72))
# ============ MARTE ============
t=E['marte'];golpe(t,-5,115,32,.6,900,'Marte',-4);amb(dos(5.4,lambda s:brisa(5.4,s,300,1.1,.6)),t,E['robots'],-7,.05,[(0,.3),(.6,.8),(4.5,.8),(4.7,1.6),(5.3,1.4),(5.333,0)],'viento de Marte');A(CH(1.5,[48,55,60],[(0,0),(.3,1),(1.2,.6),(1.5,0)],4),t,-19)
whoosh(B(34),.42,-9,300,2600,500,.8,1.1,0,34,'entra al planeta');golpe(B(34),-9,115,42,.25,900,'',-9)
for i in range(5):A(ritmo(NIEVE[i%4],.85),B(34)+.03+i*.13,-14-(i%2)*2,(-.3,.3)[i%2],name='ruedas en la grava' if i==0 else '')
corte(B(35),-13,.2,35);motor(B(35)+.05,1.2,50,57,-19,-.1,35,'motores del rover')
for i in range(8):A(ritmo(NIEVE[i%4],.8),B(35)+.05+i*.155,-17-(i%3),(-.3,.3)[i%2])
for i,m in enumerate((84,88,91)):pop(B(35)+.12+i*.13,m,-19,.3,.06,'traza la ruta' if i==0 else '')
for n in(37,38,39):corte(B(n),-14,(-.2,.2)[n%2],n);camara(B(n),-8,0,'foto real')
# ============ ROBOTS ============
t=E['robots'];whoosh(t,.36,-10,400,2600,800,.75,1,-.2,40);golpe(t,-8,118,42,.28,900,'robots',-8)
for q,g,k in((3,-10,1.),(6,-12,1.15),(9,-12,.95),(12,-15,1.2)):A(ritmo(PLA,k),C_(800+q)-.01,g,-.1+.03*q,small=-13,name='el cubo rueda' if q==3 else '')
corte(B(41),-15,.1,41);motor(B(41)+.04,.58,45,55,-15,-.35,41,'brazo robot');A(MET[:n_(.15)],B(41)+.6,-21,-.2,small=-13)
corte(B(42),-14,-.1,42)
for q,d in((841,7),(852,5),(861,7),(872,6)):
    motor(C_(q),d/30+.05,52,59,-18,.1,q,'desenrosca la tapa' if q==841 else '')
    for i in range(d):A(ritmo(T2,1.2+.05*(i%2))[:n_(.05)],C_(q+i),-16-(i%2)*2,.1,small=-15)
corte(B(44),-14,.2,44)
for i in range(8):A(ritmo(T1,.8)[:n_(.06)],B(44)+.03+i*.072,-15-(i%2)*3,-.1,small=-14,name='engrane' if i==0 else '')
A(MET[:n_(.25)],C_(897),-15,0,small=-12);corte(B(45),-14,-.2,45)
for i,(q,d) in enumerate(((901,5),(909,3),(915,5),(921,4),(926,4),(931,4),(934,4))):
    A(barrido(d/30+.05,[(0,1500+180*(i%3)),(d/60,2500+240*(i%4)),(d/30+.05,1800)],.22,[(0,0),(.03,1),(d/30,.8),(d/30+.05,0)],450+i),C_(q),-15,.1,small=-13,name='el marcador dibuja' if i==0 else '');motor(C_(q),d/30+.03,55,60+i%3,-23,-.2,450+i)
corte(B(47),-16,.1,47);motor(B(47)+.10,.36,60,52,-13,-.2,47,'el brazo se va');campana(B(47)+.42,88,-17,.1,.9,'el dibujo del robot')
# ============ CAMARA LENTA ============
SPL=lambda n:norm(pico(esc(n,lo=60),.02))
t=E['lento'];golpe(t,-8,118,42,.26,900,'',-8);whoosh(t,.34,-11,400,2600,800,.75,1,.2,48)
q=C_(963);A(norm(filt(rr.standard_normal(n_(.12)),300,9000)*np.exp(-tt(.12)/.020)),q,-4,0,small=-10,big=-14,name='revienta el globo');A(ritmo(SPL('3-164594-A-15'),.62)[:n_(.55)],q+.03,-9,0,small=-13)
corte(B(49),-15,-.2,49);A(ritmo(SPL('3-156907-A-15'),.6)[:n_(.6)],C_(985),-7,0,big=-12,name='gota de leche');A(ritmo(SPL('3-164593-A-15'),.8)[:n_(.4)],C_(988),-14,.1)
corte(B(50),-15,.2,50);d=.66;A(barrido(d,[(0,2500),(.12,5200),(d,900)],1.1,[(0,0),(.06,1),(.2,.5),(d,.1)],51),B(50)+.05,-10,0,small=-14,name='enciende el fosforo');amb(esc('4-181563-A-12',.4,3,120),B(50)+.12,B(51),-3,.05,None,'fuego')
corte(B(51),-15,-.1,51)
for q,g,k in((1022,-13,1.1),(1027,-6,.9),(1034,-10,1.05),(1038,-13,1.2)):A(norm(filt(rr.standard_normal(n_(.09)),250,5000)*np.exp(-tt(.09)/.010)),C_(q),g,0,small=-10,name='salta la palomita' if q==1027 else '');A(sub(.12,420*k,170*k,.012,.025,1.5,.4),C_(q),g)
# ============ BOSQUE: DE 100 METROS A UN ATOMO ============
t=E['bosque'];golpe(t,-8.5,118,40,.28,900,'el bosque',-8);PAJ=lambda d:np.stack([bucle(esc('4-187769-B-14',.7,5,1200),d+.1)[:n_(d)],bucle(esc('4-223127-A-14',0,5,1200),d+.1)[:n_(d)]],1)
amb(PAJ(2.0),t,B(55),0,.04,[(0,0),(.1,1),(.7,1),(1.3,.35),(1.95,0)],'pajaros del bosque');amb(PAJ(2.0),B(56),E['puente'],0,.04,[(0,0),(.5,.3),(1.2,1),(1.33,0)])
for n,f in((52,1600),(53,2300),(54,3200)):whoosh(B(n)+.38,.62,-12-(n-52),f*.3,f,f*1.6,.6,.8,(-.2,.2)[n%2],n+100,'se acerca mas y mas' if n==52 else '')
corte(B(53),-17,.1,53);corte(B(54),-17,-.1,54);u=tt(P);A(np.stack([sum(np.sin(TAU*nota(m)*(1+z)*u)/(1+.3*i) for i,m in enumerate((36,48,55,60,67))) for z in(-.0015,.0015)],1)*np.interp(u,[0,.05,.5,P],[0,1,.8,0])[:,None]/4,B(55),-9,big=-9,name='dentro del atomo');A(brillo(.6,[(0,40),(.6,20)],55,PB*2,d=.1),B(55),-22,big=-9);pop(B(55),96,-16,0,.1)
whoosh(B(56)+.02,.5,-10,3000,1500,400,.35,1,0,56,'y de regreso');corte(B(57),-15,.2,57);whoosh(B(57)+.35,.8,-13,1500,700,240,.4,1,0,57)
# ============ EL PUENTE ============
t=E['puente'];golpe(t,-8.5,118,42,.26,900,'',-9);whoosh(t,.34,-12,400,2400,900,.75,1,.1,58)
for i in range(9):clic(t+.05+i*.146+rr.uniform(-.02,.02),-10-(i%3),(-.3,.3)[i%2],'clics del mouse: lo construye' if i==0 else '')
for i in range(12):tecla(t+.10+i*.10,-17,(-.2,.3)[i%2],1.05)
MAR=np.stack([bucle(esc('5-208810-A-11',0,5,120,5000),2.2)[:n_(2.1)],bucle(esc('5-208810-B-11',0,5,120,5000),2.2)[:n_(2.1)]],1);corte(B(60),-13,-.2,60);amb(MAR,B(60),B(63),-3,.05,None,'el mar bajo el puente');corte(B(61),-14,.2,61);corte(B(62),-14,-.2,62)
u=tt(1.0);A(norm(filt(sum(np.sin(TAU*f*u+.6*np.sin(TAU*f*.5*u)) for f in(nota(36),nota(36)*1.004,nota(43))),60,900)*np.interp(u,[0,.15,.8,1],[0,1,.7,0])),B(62)+.02,-17,.2,big=-7,name='bocina de barco')
corte(B(63),-17,0,63);GR=np.stack([bucle(esc('4-195707-A-13',0,5,900),1)[:n_(.8)],bucle(esc('4-195707-A-13',1.5,5,900),1)[:n_(.8)]],1);amb(GR,B(63),E['codigo'],-2,.05,[(0,0),(.05,1),(.62,1),(.666,0)],'noche: grillos');campana(B(63),84,-16,.1,1.0)
# ============ EL CODIGO ============
t=E['codigo'];whoosh(t,.34,-11,500,2400,900,.75,1,-.1,64);A(sub(.3,140,55,.02,.08,1.8,.4),t,-10);a,b=X['teclas'];z=a;i=0
while z<b:tecla(z,-10,(-.35,.35)[i%2]*rr.uniform(.3,1),1.03,'escribe el codigo de la galaxia' if i==0 else '');z+=rr.uniform(.036,.062);i+=1
t=E['galaxia'];sube(t-.30,t,-13,500,5200);golpe(t,-5.5,125,34,.5,1000,'nace la galaxia',-5);A(brillo(2.2,[(0,70),(.6,30),(2.2,20)],67,PB),t,-19,big=-8);whoosh(t+.1,1.4,-12,2200,800,220,.14,1.2,0,67)
a,b=X['junta'],X['apaga'];d=b-a;A(barrido(d,[(0,400),(d,4600)],1.0,[(0,0),(d*.55,.5),(d*.93,1),(d,0)],69),a,-11,name='las estrellas se juntan');A(brillo(d,[(0,15),(d*.8,90),(d,30)],70,PB,d=.12),a,-20,big=-10);A(sonic('drum_cymbal_soft',1.,400)[:n_(.8)][::-1],b-.82,-18)
golpe(b-.02,-12,110,44,.2,600,'',-14);campana(b-.02,84,-12,-.1,1.6,'la estrella');campana(b+.0,91,-15,.15,1.6)
# ============ EL EDITOR ============
t=E['editor'];whoosh(t,.36,-11,500,2500,900,.75,1,.2,72);golpe(t,-10,115,44,.22,800,'el editor',-10);clic(t+.02,-11)
for i in range(20):A(modal([nota(72+(0,4,7,12,16)[i%5])*2],[.02],[1],.06,.35,i),t+.06+i*.046,-23,-.5+i*.05,small=-16,name='recorre el video' if i==0 else '')
for q in(P*.5,P,P*1.5-.02):clic(t+q,-12,.2)
t=E['tramo'];whoosh(t,.34,-11,400,2600,1000,.8,1,-.2,73);A(sub(.25,140,58,.02,.07,1.8,.4),t,-10);clic(t+.56,-7,.1,'agarra el borde del clip');A(ritmo(ROC,1.5)[:n_(.12)],t+.60,-17,.1);pop(t+.88,84,-12,.1,.08,'recorta y encaja');clic(t+.88,-9,.1)
t=E['exporta'];pop(t,72,-12,0,.1);a,b=X['exp']
for i in range(15):madera(a+(b-a)*(i/15)**1.1,60+[0,2,4,7,9,12,14,16,19,21,24,26,28,31,33][i],-14,-.4+.055*i,.2,'exportando' if i==0 else '')
campana(b,91,-11,.1,1.2,'100%');campana(b+.05,96,-14,.2,1.2)
# ============ EL CIERRE ============
t=E['logo'];golpe(t,-6.5,122,36,.45,900,'la estrella',-6);whoosh(t+.15,1.1,-12,500,1900,300,.3,1.1,0,76,'da la vuelta');A(CH(2.1,[60,64,67,72],[(0,0),(.4,.8),(1.7,.8),(2.0,0),(2.1,0)],76),t,-20);campana(X['nombre'],84,-13,-.1,1.4,'Claude');campana(X['nombre']+.02,79,-16,.15,1.4)
A(sonic('drum_cymbal_soft',.9,300)[:n_(.60)][::-1],E['fin']-.60,-18,name='toma aire')
t=E['fin'];golpe(t,-2.5,135,34,.60,1400,'golpe final',-3);A(sonic('drum_splash_hard',.92,300)[:n_(.98)],t-.003,-12,big=-14);campana(t,84,-12,0,.9);campana(X['firma'],91,-14,.15,.8,'made by Claude')
# ============ MEZCLA ============
if __name__=='__main__':
    CAN,out=sys.argv[1:3];os.makedirs(out,exist_ok=True);N=M.N;tm=np.arange(N)/SR
    x,sr=sf.read(CAN,always_2d=True);x=resample_poly(x,SR,sr,axis=0) if sr!=SR else x;x=x[:N] if len(x)>=N else np.pad(x,((0,N-len(x)),(0,0)));x=x if x.shape[1]>1 else np.repeat(x,2,1)
    MUS,GAN,EFX=float(os.environ.get('MUS','3')),float(os.environ.get('GAN','-3.6')),float(os.environ.get('EFX','-6'))
    fx=filt(M.out(),38)*db(EFX)
    cm=lambda pts:db(np.interp(tm,*zip(*pts)))[:,None]
    mus=x*db(MUS)          # la cancion no se toca: su propia subida es la que hace fuerte el golpe
    # sin ritmo la cancion calla (pulsos 31, 39, 47, 55, 63, 71): ahi los efectos pasan al frente
    fx*=cm([(0,6),(B(6)-.03,6),(B(6),0),(B(8)-.4,0),(B(8)-.3,6),(B(10)-.03,6),(B(10),-1),(B(12)-.4,-1),(B(12)-.3,5.5),(B(20)-.03,5.5),(B(20),4.5),(B(24),4.5),(B(26),2),(B(27)-.02,1),(B(27),0),(B(28),2),(B(29),6),(B(31)-.03,6),(B(31),2),(B(32)-.03,2),(B(32),1),(B(33),4),(B(34),1.5),(B(37),6),(B(39)-.03,6),(B(39),4),(B(40)-.03,4),(B(40),1.5),(B(42),4),(B(45),3),(B(47)-.03,3),(B(47),2),(B(48)-.03,2),(B(48),4),(B(49),6),(B(50),3),(B(51)-.03,3),(B(51),1),(B(52)-.03,2),(B(52),5),(B(55)-.03,5),(B(55),3),(B(56)-.03,3),(B(56),6),(B(58),7),(B(63)-.03,6),(B(63),3),(B(64)-.03,3),(B(64),6),(B(67),6),(B(67.25),2),(B(69),4),(B(71)-.03,4),(B(71),3),(B(72),5),(B(75),6),(B(76)-.03,5),(B(76),2),(B(79),1),(B(80),-2.5),(FIN,-2.5)])
    fin=np.ones(N);a=n_(FIN-.10);fin[a:]=np.linspace(1,0,N-a)**1.5;fx*=fin[:,None];mus*=fin[:,None]
    e=np.sqrt(media((fx**2).mean(1),.03));g=media(1-.10*np.clip((e-.12)/.18,0,1),.06);mus=mus*g[:,None];ga=db(GAN)
    if os.environ.get('PARTES'):
        for n,y in(('musica',mus*ga),('efectos',fx*ga)):sf.write(out+f'/parte_{n}.wav',y,SR,subtype='FLOAT')
    sf.write(out+'/mezcla.wav',limitar((mus+fx)*ga),SR,subtype='PCM_24');sf.write(out+'/solo_efectos.wav',limitar(fx*ga*db(7)),SR,subtype='PCM_24')
    open(out+'/hoja_de_efectos.txt','w').write('\n'.join(f'{t:6.2f}s  {n}' for t,n,_ in sorted(M.log)))
