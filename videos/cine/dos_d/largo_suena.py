"""python largo_suena.py voz.wav salida.wav : voz de pipo (las dos partes ya unidas) + efectos, SIN musica. Video largo «7 animales que explican por que no lo superas»."""
import sys,os
A0='/home/user/sistema-toppers/videos/sabias-que/audio';sys.path.insert(0,A0);AR=sys.argv[:];sys.argv=['largo_suena.py','x','x']
exec(open(A0+'/efectos.py').read().replace("__file__","'"+A0+"/efectos.py'").replace("FIN=30. if CORTO else 45.667","FIN=321.0"))
V=0.;v=lambda s:s;R=lambda s:np.random.default_rng(s)
def agua(t,d,g,f0=300,f1=2600,s=0,nombre='',pan=0):   # chapoteo: soplo de agua y gotas que caen
    y=filt(R(s).standard_normal(n_(d)),f0,f1)*env(d,[(0,0),(.03,1),(d*.3,.45),(d,0)]);A(norm(y),t,g,pan,small=-14,name=nombre)
    for i,z in enumerate(R(s+9).uniform(.08,d*.8,4)):A(norm(np.sin(TAU*np.cumsum(np.interp(tt(.07),[0,.07],[700+300*i,1500+200*i]))/SR)*np.exp(-tt(.07)/.018)),t+z,g-9,pan+.2*(-1)**i,small=-12)
def gota(t,g,k=1.,nombre=''):f=np.interp(tt(.12),[0,.03,.12],[900*k,1500*k,1750*k]);A(norm(np.sin(TAU*np.cumsum(f)/SR)*np.exp(-tt(.12)/.03)),t,g,.1,small=-10,big=-8,name=nombre)
def burbujas(t,n,d,g,s=0,nombre=''):
    for i,z in enumerate(np.sort(R(s).uniform(0,d,n))):f=R(s+i).uniform(260,620);q=tt(.10);A(norm(np.sin(TAU*np.cumsum(f*(1+1.2*q/.1))/SR)*np.exp(-q/.028)),t+z,g-R(s+i+50).uniform(0,6),R(s+i).uniform(-.5,.5),small=-14,name=nombre if i==0 else '')
def trueno(t,g,s=0,nombre=''):d=2.6;A(norm(filt(R(s).standard_normal(n_(d)),28,220)*env(d,[(0,0),(.05,1),(.3,.55),(.55,.8),(1.3,.3),(d,0)])),t,g,big=-9,name=nombre);A(norm(filt(R(s+1).standard_normal(n_(.5)),200,2400)*env(.5,[(0,0),(.02,1),(.5,0)])),t,g-9)
def reja(t,g,s=0,nombre=''):
    for i in range(6):A(modal(np.array([1150,1830,2710,3900])*(1+.05*i),[.05,.035,.02,.012],[1,.7,.5,.3],.18,.5,s+i),t+i*.045+.01*R(s+i).random(),g-i*1.6,.3,small=-13,name=nombre if i==0 else '')
def fondo(a,b,g,f0,f1,p,s=0,nombre=''):cubre(v(a),v(b),p,norm(filt(R(s).standard_normal(n_(b-a)),f0,f1)),g,nombre)

def hojas(a,b,vel,g,p=None,s=0,nombre=''):   # la cola roza el pasto
    n=n_(b-a);q=np.arange(n)/SR;m=np.clip(np.sin(q*vel*2)*.5+.5,0,1)**2*(.6+.4*np.sin(q*3.1));cubre(a,b,p or [(a,0),(a+.1,1),(b-.2,1),(b,0)],norm(filt(R(s).standard_normal(n),1400,6500)*(.15+m)),g,nombre)
def pasos(ts,g,f=95,s=0,nombre='',duro=0):
    for i,x in enumerate(ts):A(norm(filt(R(s+i).standard_normal(n_(.12)),60+duro*200,420+duro*900)*np.exp(-tt(.12)/.028)),x,g-R(s+i+7).uniform(0,2.5),.12*(-1)**i,small=-15,name=nombre if i==0 else '')
def patitas(a,b,h,g,s=0,nombre=''):
    for i,x in enumerate(np.arange(a,b,1/h)):A(modal([2400+500*R(s+i).random(),3900],[.006,.004],[1,.5],.03,.7,s+i),x+.01*R(s+i+3).random(),g-R(s+i+9).uniform(0,5),.3*(-1)**i,small=-16,name=nombre if i==0 else '')
def cua(t,g,k=1.,nombre=''):
    d=.17;q=tt(d);f=(330-520*(q-.05)**2*8)*k;x=2*((np.cumsum(f)/SR)%1)-1;A(norm((filt(x,700,1500)+.7*filt(x,1900,2900))*env(d,[(0,0),(.015,1),(.09,.8),(d,0)])),t,g,.1,small=-13,name=nombre)
def pio(t,g,k=1.,nombre=''):
    d=.11;q=tt(d);f=np.interp(q,[0,.03,.11],[3100*k,4300*k,3300*k]);A(norm(np.sin(TAU*np.cumsum(f)/SR)*env(d,[(0,0),(.02,1),(d,0)])),t,g,.15,small=-12,name=nombre)
def crunch(t,g,s=0,nombre=''):
    for i in range(3):A(norm(filt(R(s+i).standard_normal(n_(.05)),900,5200)*np.exp(-tt(.05)/.011)),t+i*.045,g-i*2,.05,small=-15,name=nombre if i==0 else '')
def tela(t,g,s=0,nombre='',d=.34):A(norm(filt(R(s).standard_normal(n_(d)),260,2400)*env(d,[(0,0),(d*.35,1),(d*.5,.4),(d*.62,.8),(d,0)])),t,g,.25*(-1)**s,small=-14,name=nombre)
def vibra(t,g,nombre=''):
    for i in range(2):A(norm(np.sign(np.sin(TAU*148*tt(.13)))*env(.13,[(0,0),(.01,1),(.11,1),(.13,0)])),t+i*.2,g,small=-16,name=nombre if i==0 else '')
def brillo(t,g,b=880,s=0,nombre=''):
    for i,r in enumerate((1,1.26,1.5,2,2.52)):A(modal([b*r,b*r*2.01],[.5,.2],[1,.25],1.1,0,s+i),t+i*.055,g-i*1.2,.3*np.sin(i*2),small=-8,name=nombre if i==0 else '')
CC0=dict(crickets=('3-129678-A-13','4-195707-A-13'),clapping=('3-138114-A-22',),wind=('3-117504-B-16','5-117773-A-16'),rain=('3-157149-A-10','1-26222-A-10'),chirping_birds=('4-187769-A-14','4-223125-A-14'),cow=('2-117795-A-3',),door=('4-107117-A-33',))   # ESC-50, solo grabaciones CC0
def amb(n,a,b,g,lo=None,hi=None,s=0,nombre='',fa=.6,fb=.6):cubre(a,b,[(a,0),(a+fa,1),(b-fb,1),(b,0)],norm(bucle(rms(esc(CC0[n][s%len(CC0[n])],lo=lo,hi=hi)),b-a)),g,nombre)
def tarjeta(t,k,nombre):golpe(t+.10,-10,-7,nombre,88*k);aire(t,.42,-17,300,2600*k,0,int(t),'',.8)
# 0 la cola
amb('crickets',0,16.4,-33,2200,7000,nombre='grillos');hojas(0,3.8,9.5,-17,s=1,nombre='la cola en el pasto');hojas(5.2,7.1,10,-20,s=2)
aire(3.72,.35,-17,400,2600,-.2,3,'cambio',.7);patitas(3.8,5.2,15,-18,5,'la lagartija corre');aire(7.05,.36,-19,300,2000,.3,4)
for i,x in enumerate((7.4,7.9,8.4,8.9)):tic(x,-15,.55+.1*(i%2))
brillo(9.5,-24,520,1,'aparece el gato');A(norm(fade(esc(CC0['cow'][0],lo=90,hi=2200)[:n_(1.5)],.02,.5)),28.75,-17,.2,small=-13,name='muge el toro')
golpe(12.6,-19,-17,'patita',120);golpe(13.5,-20,-18,'',120);vibra(14.75,-25,'el telefono')
# la sala
aire(16.6,.45,-17,200,1800,0,6,'entra a la sala',.8)
for i,x in enumerate((16.95,17.5,18.05,18.6)):clon(x,-20-i*.6,.9+.12*i,-.3+.2*i,'se prenden las luces' if i==0 else '')
aire(21.0,.5,-19,150,1200,0,9);A(sub(1.6,60,40,.3,.8,1.8,.3),21.3,-14,name='las sombras');tela(26.05,-19,1,'toca la tela')
# 7 el toro
tarjeta(28.12,1.,'7');amb('clapping',30.7,42.3,-36,200,2400,nombre='la plaza');aire(32.6,.7,-20,2400,500,0,10,'el rojo se apaga',.5)
pasos((35.2,35.8,36.4,36.95),-18,s=40,nombre='el toro camina');pasos(np.arange(37.95,39.8,.145),-14,s=60,nombre='el toro corre')
tela(39.9,-15,2,'la tela',.6)
for i,x in enumerate((41.2,41.55,41.9,42.2)):tela(x,-17-i*.5,3+i)
amb('crickets',42.6,46.9,-36,2200,7000,s=3);vibra(46.95,-22,'vibra');pop(47.9,-15,1.,'like');pop(48.72,-15,1.18);brillo(49.55,-19,740,2,'el mensaje')
tela(51.5,-17,8,'cambio');pop(51.9,-18,.7,'sale la mano')
for i,x in enumerate((52.6,53.4,54.2)):tela(x,-19,10+i)
pasos(np.arange(55.05,56.5,.17),-15,s=80,nombre='corre como el toro',duro=.4);amb('wind',56.7,60.4,-34,120,900,nombre='viento');A(sub(1.0,72,50,.2,.5,1.6,.3),58.7,-14,name='aparece el boton')
# 6 la paloma
tarjeta(60.36,1.08,'6');pico_(64.42,-13,1.,.25,'pica el boton');bolita(64.95,-17,1.)
for i,x in enumerate((65.65,66.3,66.94)):pico_(x,-16,.96+.05*i);bolita(x+.55,-20,.95+.06*i)
aire(67.5,.35,-20,300,2000,.3,14);pico_(67.85,-16,1.05);pico_(68.5,-16,.97);brillo(68.6,-22,990,3,'esta vez si')
mal(69.95,-17,'ya no hay comida');pop(72.05,-17,.8,'¿?');A(sub(.8,90,48,.1,.4,1.6,.3),74.3,-15,name='se rinde')
for i,x in enumerate((76.1,76.6,77.1,77.6,78.0,78.35,78.7,79.0,79.28,79.55)):pico_(x,-17-R(i).uniform(0,2),1+.04*(i%3-1),.2,'sigue picando' if i==0 else '')
pop(80.1,-17,1.25,'la nube')
for i in range(8):A(norm(filt(R(90+i).standard_normal(n_(.07)),1500,5200)*env(.07,[(0,0),(.02,1),(.07,0)])),82.95+i*.22,-23,.2*(-1)**i,small=-15,name='tacha los dias' if i==0 else '')
A(modal([310,470,820],[.10,.07,.03],[1,.6,.3],.3,.4,9),84.75,-18,small=-11,name='abre la puerta');pasos((85.15,85.5,85.85),-18,s=100)
amb('rain',86.35,87.95,-27,300,5000,nombre='lluvia',fa=.2,fb=.1);brillo(87.92,-15,660,4,'todo se ilumina');pop(89.05,-17,.95,'el mensaje bonito');A(sub(1.4,120,38,.05,.6,1.8,.4),91.35,-11,name='vuelve a la caja')
for i,x in enumerate((92.2,92.95,93.7)):pico_(x,-15-i,.72,.2,'ahora pica el' if i==0 else '')
# 5 las hormigas
tarjeta(95.56,.94,'5');patitas(96.4,99.4,11,-24,120,'hormigas');patitas(99.6,104.3,9,-21,140);aire(104.4,.5,-19,200,1500,0,17,'pierden el camino',.7);patitas(104.6,106.2,16,-22,160)
A(norm(filt(R(12).standard_normal(n_(1.9)),900,3800)*(.5+.5*np.sign(np.sin(TAU*22*tt(1.9))))*env(1.9,[(0,0),(.1,1),(1.7,1),(1.9,0)])),108.5,-26,.2,small=-14,name='la cinta de medir');golpe(110.75,-12,-10,'365 metros',92)
for i,x in enumerate(np.arange(113.1,115.0,.24)):tic(x,-18,.6+.12*(i%2))
golpe(114.1,-16,-14,'dos horas y media',80);amb('crickets',115.1,117.2,-31,2200,7000,s=5,nombre='de noche');patitas(117.3,121.8,8,-20,200,'marcha')
pasos(np.arange(122.0,127.0,.349),-20,s=220,nombre='camina');A(sub(2.6,84,34,.2,1.0,1.8,.3),127.2,-12,name='desde arriba')
# pedestales y 4 el mono
clon(134.75,-17,.7,0,'se apagan');clon(135.55,-13,.95,0,'se prende el cuatro');tarjeta(138.02,1.12,'4')
amb('chirping_birds',138.4,156.6,-37,1500,8000,nombre='selva')
for i,x in enumerate((140.6,141.3,142.0,142.7)):crunch(x,-17-i*.6,240+4*i,'comen pepino' if i==0 else '')
brillo(146.65,-17,880,6,'las uvas');A(sub(1.3,54,74,.4,.4,2.,.3),149.9,-13,name='se enoja');aire(151.32,.42,-11,500,3400,.4,21,'lo avienta',.6);A(norm(filt(R(33).standard_normal(n_(.22)),160,2400)*np.exp(-tt(.22)/.05)),152.80,-12,0,small=-12,big=-10,name='plaf');golpe(155.45,-16,-14,'lo entendio solo',76)
amb('rain',156.8,166.4,-29,300,5000,s=6,nombre='llueve afuera',fa=.3);pop(161.55,-18,1.1,'risas adentro');pop(162.7,-18,1.22);pop(164.65,-14,.72,'luego te llamo');aire(167.2,.4,-20,300,1500,.2,23,'casi lo avienta');crunch(168.9,-20,260,'')
amb('chirping_birds',170.1,174.3,-37,1500,8000,s=7);pasos(np.arange(172.0,173.8,.16),-22,s=300,nombre='pasa el patito',duro=.6);cua(172.55,-19,1.35,'cua')
# 3 el patito
tarjeta(174.32,1.2,'3');cua(175.35,-17,1.4);amb('chirping_birds',177.3,193.0,-35,1500,8000,s=8,nombre='campo')
crunch(177.55,-19,280,'se quiebra el huevo');crunch(177.95,-15,284);pop(178.12,-14,1.3,'sale');pio(179.0,-19,1.,'pio');pio(179.3,-20,1.1)
cua(181.5,-18,.86,'la mama');aire(182.7,.3,-19,300,2200,.3,24);pasos((183.0,183.4,183.8),-16,s=310,nombre='la persona',duro=.4);aire(184.25,.3,-20,300,2400,.3,25);golpe(184.75,-17,-16,'la pelota',150);golpe(185.3,-18,-17,'',150)
cua(188.8,-19,.74,'los gansos');cua(190.6,-20,.8);cua(191.5,-21,.7)
amb('crickets',193.1,207.4,-34,2200,7000,s=9,nombre='solo de noche');gota(196.3,-19,.8,'');pasos(np.arange(198.7,200.9,.42),-20,s=330,nombre='alguien pasa');brillo(199.0,-24,520,7,'una luz')
pasos(np.arange(201.1,207.2,.286),-20,s=350,nombre='la sigue',duro=.5);pio(202.4,-23,.95);pio(204.6,-24,1.05)
agua(207.5,1.0,-16,200,2200,51,'el agua');pop(209.6,-16,.8,'la pregunta');aire(210.65,.45,-18,900,3600,.3,27,'la tacha',.5);golpe(211.95,-12,-10,'la otra pregunta',84)
# 2 la babosa
tarjeta(215.3,1.02,'2');fondo(218.9,243.6,-30,40,340,[(218.9,0),(219.4,1),(243.2,1),(243.6,0)],52,'bajo el mar');burbujas(219.0,8,1.6,-20,53,'burbujas');glup(220.35,-12,.1,.85,'se quita la cabeza');burbujas(220.4,7,1.0,-19,54)
burbujas(224.0,6,3.,-23,55);golpe(227.9,-16,-15,'su corazon',62);golpe(228.25,-19,-18,'',58);
for i,x in enumerate((231.5,232.0,232.5,233.0)):tic(x,-14,.7+.07*i)
burbujas(233.8,6,1.5,-22,56);crunch(236.0,-20,290,'come');brillo(240.1,-20,590,8,'le crece otro cuerpo');golpe(241.95,-14,-13,'corazon nuevo',66);golpe(242.3,-17,-16,'',60)
amb('wind',243.6,250.6,-33,120,900,s=2,nombre='se quedo atras');golpe(244.3,-16,-15,'latido',60);golpe(246.6,-17,-16,'',60);golpe(249.35,-13,-11,'no regreses',72);brillo(250.75,-16,660,9,'le crece otro')
# 1
tarjeta(253.12,.86,'1');A(sub(1.8,50,38,.2,1.,2.,.3),255.0,-13,name='el que mas tarda')
for i,x in enumerate((257.35,258.15,259.45)):mal(x,-21,'no' if i==0 else '')
A(sub(3.0,46,60,2.4,.3,1.9,.3),262.2,-13,name='sube la duda');tela(267.1,-11,20,'cae la tela',.8);brillo(267.3,-13,440,10,'el espejo');A(sub(1.8,90,36,.05,.8,1.9,.4),267.35,-10)
for i,x in enumerate((269.8,270.6,271.4)):tela(x,-19,21+i)
pico_(272.4,-17,1.);pico_(273.2,-18,.96);patitas(274.4,276.6,12,-22,370);golpe(276.95,-11,-9,'tu si',74)
amb('crickets',280.6,287.5,-36,2200,7000,s=11,nombre='esperando');A(norm(filt(R(44).standard_normal(n_(2.4)),50,520)*env(2.4,[(0,0),(1.2,1),(2.4,0)])),283.7,-20,.1,small=-12,name='pasa un carro');vibra(281.6,-27)
aire(288.3,1.3,-20,400,2400,.1,31,'abre la cortina',.5);amb('chirping_birds',287.9,293.9,-31,1500,8000,s=12,nombre='amanece')
vidrio(293.35,-14,.9,3,0,'tapa el boton');tela(294.1,-15,30,'pasa de largo',.6);pasos((294.7,295.05,295.4,295.75),-18,s=400);pasos((297.05,297.5),-13,s=410,nombre='un paso afuera',duro=.3);brillo(298.2,-17,780,12,'uno')
amb('crickets',299.1,301.7,-33,2200,7000,s=13);hojas(299.1,301.7,9,-19,s=60,nombre='la cola otra vez');vibra(301.82,-20,'te llega un mensaje');brillo(303.1,-22,590,13,'suenas');pop(304.95,-17,.7,'dudas')
amb('crickets',306.2,312.0,-33,2200,7000,s=14);patitas(306.5,307.8,13,-20,430,'vuelve la lagartija');hojas(306.2,310.9,9,-18,[(306.2,0),(306.4,1),(308.8,.9),(310.6,.12),(310.9,0)],61,'la cola se detiene')
amb('chirping_birds',312.1,320.6,-34,1500,8000,s=15,nombre='todos juntos',fb=1.5)
for i in range(6):pop(312.85+i*.3,-19,.75+.11*i,'los animales' if i==0 else '')
brillo(318.9,-20,523,16,'cierre')
N=M.N;t=np.arange(N)/SR
def lee(f):
    x,sr=sf.read(f,always_2d=True);from math import gcd;q=gcd(sr,SR);x=resample_poly(x,SR//q,sr//q,axis=0) if sr!=SR else x;x=np.repeat(x,2,1) if x.shape[1]==1 else x;return np.pad(x,((0,max(0,N-len(x))),(0,0)))[:N]
voz=filt(lee(AR[1]),70);voz=voz/np.abs(voz).max()*.86;fx=filt(M.out(),35)
from scipy.ndimage import maximum_filter1d,uniform_filter1d
e=np.sqrt(media((voz**2).mean(1),.05));h=np.clip(e/.03,0,1);q=uniform_filter1d(maximum_filter1d(h[::441],31),21);h=np.interp(np.arange(N),np.arange(len(q))*441,q)
fx*=db(-4.5*h)[:,None];fx-=filt(fx,900,5500)*(.5*h)[:,None]*.6;y=(voz+fx)*float(os.environ.get('GAN','1'));k=n_(.8);y[-k:]*=np.linspace(1,0,k)[:,None];sf.write(AR[2],limitar(y),SR,subtype='PCM_24')
print(len(M.log),'sonidos con nombre');[print(f'{a:6.2f} {n}') for a,n,_ in sorted(M.log)]
