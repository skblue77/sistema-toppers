"""«La mascara»: las 16 escenas. python doom.py 1,5,7 carpeta ancho muestras [gpu]   (o blender -b --python doom.py -- ...)
Cada escena se saca aparte: cambiar una no toca las demas."""
import sys,os,time,math;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import muneco as m,personajes as p,bpy
from muneco import mat,S
A=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
G='gpu' in A;AC='AgX - High Contrast';PI=math.pi
NOCHE=[(-1,'#05060f'),(-.02,'#1b2648'),(.12,'#243056'),(.45,'#131a38'),(1,'#070917')]
def fin(b=.35,x=0,c=AC):FIN.update(brillo=b,expo=x,contraste=c)
FIN={}
CAP=dict(brazos={-1:[(-.44,0,1.58),(-.66,-.10,1.30),(-.52,-.40,1.12)],1:[(.44,0,1.58),(.66,-.10,1.30),(.52,-.40,1.12)]})
def tormenta(c='#243056',f=1):
    m.cielo([(-1,'#05060f'),(-.02,'#33456f'),(.12,c),(.45,'#161d3c'),(1,'#080a18')],.8);p.lluvia(300);p.piso('#262b3c',.18,(2.2,.5,'ruido'));m.neblina(.012*f,'#8fb0ff',50,.4,-.1,12)
def e1(t=1):    # Thor levanta el martillo; Doom en el suelo
    tormenta();p.thor(pos=(-.62,1.0,.42),giro=.50,inclina=.20,mira=(.5,-.7),t=t,brazos={-1:[(-.44,0,1.62),(-.82,-.05,2.05),(-.92,-.10,2.75)],1:[(.44,0,1.58),(.68,-.14,1.28),(.60,-.34,1.02)]})
    m.roca('alto',(-.62,1.1,-.02),1.35,5,'#2f3650',.9);h=(-.62-.92*math.cos(.50)+.1*math.sin(.50),1.0-.92*math.sin(.50)-.1,3.22);p.martillo((h[0],h[1],h[2]+.36),(0,.10,.55),1.0,brilla=9)
    p.relampago((-.2,2.2,9),(h[0],h[1],h[2]+1.2),3,hijos=7,r=.05);p.relampago((2.6,9,11),(3.0,9,1),8,hijos=5,r=.04,des=.6)
    p.doom(pos=(.74,-1.15,-.62),giro=-.80,inclina=-.26,ladea=.14,rodillas=True,mira=(-.5,.7),t=t,brazos={-1:[(-.44,0,1.58),(-.74,-.30,1.42),(-.66,-.62,1.66)],1:[(.44,0,1.58),(.76,.14,1.20),(.84,.10,.74)]})
    m.luz('POINT',(h[0]+.1,h[1]-.5,4.2),(0,0,0),700,'#a8d4ff',.4);m.luz('AREA',(3.4,-4,3.4),(.4,-.6,1.4),230,'#6f8cff',2);m.luz('AREA',(-3,4,4),(-.4,1,2),420,'#8fc4ff',2);m.luz('AREA',(-2.6,-4.6,1.2),(.3,-.6,1.5),90,'#ffb080',1.5)
    m.camara((.25,-8.7,.62),(.02,0,2.30),36,8.2,3);fin(.5)
def e2(t=1):    # la mascara gira en el aire; atras, Thor duda
    tormenta(f=.7);p.thor(gesto='susto',pos=(-.40,1.5,.55),giro=.22,inclina=.10,mira=(.3,-.7),t=t,brazos={-1:[(-.44,0,1.58),(-.70,-.20,1.40),(-.60,-.62,1.62)],1:[(.44,0,1.58),(.72,-.30,1.70),(.66,-.80,2.05)]})
    p.mascara_suelta((.34,-1.9,.98),(-.20,.40,.46),.62);m.luz('AREA',(-2.2,-3.6,3.2),(.3,-1.8,1.0),170,'#9cc6ff',1.2);m.luz('AREA',(2.6,-2.0,.9),(.3,-1.8,1.0),150,'#ff9a5a',.8);m.luz('AREA',(-2.6,1,4.2),(-.4,1.5,2.6),420,'#a8d4ff',2);m.luz('AREA',(2,-1.4,3.6),(-.4,1.5,3),190,'#ffd0a0',2)
    m.chispas('ch',((-1.6,1.6),(-2.4,.4),(.4,3)),60,'#ffd08a',.007,3,14);m.camara((-.10,-5.6,1.45),(.04,0,1.90),42,3.9,2.0);fin(.45)
def e3(t=1):    # destello verde, el martillo cae solo
    m.cielo([(-1,'#04100b'),(-.02,'#2e8a5c'),(.10,'#1d6a48'),(.45,'#0c2a24'),(1,'#050d12')],.7,sol=((-.06,1,.10),'#7dffb0',.06,16));p.piso('#1b2a2a',.16,(2.2,.5,'ruido'));p.lluvia(160,c='#a8ffd0');m.neblina(.016,'#7dffb0',50,.5,-.1,12)
    p.martillo((.52,-1.5,.80),(.30,-.80,.5),.84,brilla=2);p.doom(pos=(-.95,3.6,0),giro=PI+.2,t=t);m.luz('SPOT',(-.3,9,3.2),(-.1,-2,1),2600,'#7dffb0',4.5);m.luz('AREA',(2.4,-4.2,2.6),(.1,-1.4,.9),110,'#9fc0ff',1.4);m.luz('AREA',(-2.4,-1.0,1.6),(.1,-1.4,1),150,'#58ffa0',1)
    for i,(x,y,r) in enumerate([(-1.5,-1.0,.30),(1.5,-.6,.38),(2.6,3,.9),(-2.8,4,1.1)]):m.roca('r%d'%i,(x,y,-.10),r,i+4,'#2a3a3a')
    m.chispas('ch',((-2.4,2.4),(-2.4,4),(.1,4.5)),240,'#9dffc4',.008,3,12);m.camara((.30,-6.0,.52),(-.02,0,1.46),38,4.5,2);fin(.5)
def e4(t=1):    # el arbol de luz se apaga; Doom sostiene el corazon de Loki
    m.cielo([(-1,'#020806'),(0,'#0b2a22'),(.3,'#081c22'),(1,'#03070f')],.8);p.piso('#0c1a1a',.12,(1.6,.3,'ruido'));p.arbol((.35,6.2,-.1),1.75,emi=2.2);m.neblina(.014,'#6dffb0',50,.3,-.1,14)
    p.loki(pos=(1.02,.7,-.52),giro=-.45,inclina=.30,ladea=-.10,rodillas=True,mira=(0,-.8),t=t)
    p.doom(pos=(-.62,-.3,0),giro=.42,inclina=.10,mira=(.35,-.4),t=t,brazos={-1:[(-.44,0,1.58),(-.66,-.04,1.28),(-.62,-.18,.98)],1:[(.44,0,1.58),(.70,-.38,1.36),(.50,-.80,1.52)]})
    c=(.19,-.90,1.90);p.corazon(c,.25,'#2fe07a',emi=1.7,rot=(0,.12,.2));m.luz('POINT',(c[0],c[1]-.25,c[2]),(0,0,0),55,'#7dffb0',.2);m.luz('AREA',(-3,-4,3.6),(-.4,-.5,2),170,'#8fb0ff',2);m.luz('AREA',(2.6,3.4,3.6),(.4,.6,1.8),330,'#58ffa0',1.5);m.luz('AREA',(2.6,-3.2,3),(.9,1.4,1.6),130,'#c9ffe0',1.4)
    m.chispas('ch',((-2.6,2.6),(-1.5,5),(.1,6)),200,'#8dffb8',.008,3,12);m.camara((.25,-7.8,1.15),(.10,0,2.15),37,7.2,2.8);fin(.5)
def canon(pos,rot,k=1):
    N=p.nudo('canon',pos,rot,k);me=mat('hierro','#3a4150',.32,metal=1,bump=(5,.12,'rayones'));ve=mat('verdeM','#2c6b4a',.35,metal=.8);p.torno('tubo',[(.9,-4.2),(1.35,-4.0),(1.35,-2.6),(1.15,-2.5),(1.15,-.6),(1.32,-.5),(1.32,0),(1.20,.06),(1.02,.02),(.98,-1.6),(0,-1.7)],me,padre=N,mats=[me,me,me,me,ve,ve,ve,me,me,mat('fuego','#ff8a3a',.5,emi=7)])
    for i in range(12):a=i*PI/6;m.bola('perno',(1.26*math.cos(a),1.26*math.sin(a),.04),.05,me,N,nu=14,nv=10)
    for z in(-1.0,-1.6,-2.2):p.torno('aro',[(1.16,z-.10),(1.24,z-.08),(1.24,z+.08),(1.16,z+.10)],ve,padre=N)
    return N
def e5(t=1):    # Ant-Man, chiquito, se despide por telefono frente al canon
    m.cielo([(-1,'#0a0508'),(0,'#4a2530'),(.2,'#2a1a34'),(1,'#0a0818')],.7);p.piso('#241c26',.22,(2.4,.3,'ruido'));canon((.55,3.6,3.05),(PI/2+.10,0,-.10),1.55);p.caja('base',(2.6,3.4,1.3),mat('hierro2','#2a303c',.5,metal=.8),(.6,5.4,.6),bis=.1);m.neblina(.020,'#ff9a5a',40,.5,-.1,12)
    R=p.hormiga(pos=(-.55,-.6,0),giro=.35,inclina=.12,ladea=.06,brazos={-1:[(-.44,0,1.58),(-.66,-.04,1.28),(-.62,-.16,.98)],1:[(.44,0,1.58),(.86,-.18,1.62),(.90,-.42,2.12)]});R.scale=(.62,)*3
    p.telefono((.90,-.50,2.36),(.1,.35,.5),.9,R,4);m.luz('POINT',(.30,-1.1,1.5),(0,0,0),14,'#bfe0ff',.15);m.luz('SPOT',(.5,3.2,3.0),(-.6,-2.4,.6),2600,'#ff8a3a',7);m.luz('AREA',(-2.6,-4,3),(-.5,-.6,1.2),150,'#8fb0ff',1.6);m.luz('AREA',(-2.2,1.6,2.4),(-.5,-.6,1.2),200,'#ff9a5a',1);m.luz('AREA',(-.2,-4.4,2.4),(-.5,-.6,1.2),120,'#ffe0d0',1.2)
    m.chispas('ch',((-2.6,2.6),(-2.4,3),(.1,5)),170,'#ffb060',.008,3,14);m.camara((-.35,-6.6,.62),(.05,0,2.02),36,6.1,2.2);fin(.5)
def ocaso(T=0,z=-.15):
    m.mar(3.2+T,'#0d3550',.55,z,rep=6 if G else 5,res=14 if G else 9,tam=26);m.cielo([(-1,'#241a44'),(-.02,'#ff8a5a'),(.06,'#ff9f6a'),(.22,'#c95a8a'),(.55,'#4a3a8a'),(1,'#17143a')],.75,sol=((.05,1,.075),'#ffd9a0',.055,30));m.neblina(.0035,'#ffa880',70,.7,-.1,12);m.chispas('polvo',((-3,3),(-2.5,4),(.2,5)),70,'#ffd9a0',.006,4,6)
def e6(t=1):    # los tres de espaldas frente al mar
    ocaso();m.roca('r',(0,.3,-.24),2.5,3,'#3c3550');p.thor(pos=(-1.02,.45,.16),giro=PI-.10,t=t);p.loki(pos=(.0,.0,.18),giro=PI+.04,t=t);p.hormiga(pos=(1.02,.45,.16),giro=PI+.12)
    m.luz('SUN',(1,16,2.4),(0,0,1.4),3.4,'#ffb070',ang=.03);m.luz('AREA',(-3,-5,4.6),(0,0,1.8),300,'#9fb0ff',3);m.luz('AREA',(3.4,-3.6,1.8),(0,0,1.8),90,'#ff9a90',2);m.camara((0,-8.6,1.7),(0,0,2.15),37,8.6,3.2);fin()
def e7(t=1):    # los ojos de Doom, de cerca
    m.cielo([(-1,'#04080a'),(0,'#12302a'),(.4,'#0a1a20'),(1,'#03060a')],.6);p.doom(gesto='triste',giro=.22,inclina=.04,mira=(-.3,.1),t=t);m.luz('AREA',(-2.0,-2.8,3.6),(0,0,2.5),62,'#a8d0ff',.7);m.luz('AREA',(2.2,-1.2,2.3),(0,0,2.5),85,'#58ffa0',.5);m.luz('AREA',(0,-3.4,1.2),(0,0,2.5),16,'#ffc9a0',1)
    m.chispas('p',((-1,1),(-1.6,1),(1.6,3.6)),40,'#cfe8ff',.003,3,4);m.camara((-.10,-3.3,2.42),(.05,0,2.50),62,2.75,2);fin(.4)
def e8(t=1):    # la casa con luz y tres sombras en la ventana
    m.cielo(NOCHE,1.1);p.piso('#c9d6ee',.7,(1.4,.7,'ruido'));p.casa((.1,2.2,0),rot=(0,0,.16));p.nieve(420);m.neblina(.008,'#9fb6ff',50,.3,-.1,10)
    pi=mat('pino','#1f3d3a',.8,bump=(8,.6,'ruido'))
    for x,y,k in((-3.0,3.2,1.5),(3.4,4.2,1.8),(-2.2,-.4,.75),(4.4,1.8,1.2),(-4.6,5.5,1.9)):
        for q in range(3):p.torno('pino',[(.95-.24*q,.5+q*.75),(.02,1.7+q*.75)],pi,(x,y,0),nu=20).scale=(k,)*3
    m.luz('AREA',(-4,-5,7),(0,2,1.5),420,'#8fa8ff',4);m.luz('AREA',(5,6,6),(0,2,2),500,'#a0b8ff',3);m.camara((-1.3,-7.2,1.15),(-.32,1.0,2.05),40,7.9,4);fin(.5)
def e9(t=1):    # el Capitan baila con ella; detras, la casa ya sin luz
    m.cielo([(-1,'#04050d'),(0,'#18203e'),(.3,'#121936'),(1,'#060814')],.8);p.piso('#3a3346',.20,(1.6,.15,'ruido'));p.casa((.05,6.2,0),luz=False,rot=(0,0,.12),k=1.35);m.luz('AREA',(-4,0,8),(0,6,2.5),520,'#7f98ff',3);p.escudo((-1.16,-1.0,.44),(PI/2-.25,0,-.25),.54);m.neblina(.010,'#8fa0e0',50,.3,-.1,10)
    b=lambda e:{-1:[(-.44,0,1.58),(-.62,-.44,1.50),(-.36,-.86,1.56)],1:[(.44,0,1.58),(.66,-.40,1.34),(.40,-.80,1.26)]}
    p.capitan(pos=(-.66,-.2,0),giro=1.12,inclina=.10,ladea=.05,mira=(.2,-.2),brazos=b(0));p.ella(pos=(.66,-.2,0),giro=-1.12,inclina=-.02,ladea=-.06,mira=(-.2,.2),brazos=b(1))
    m.luz('SPOT',(.2,-1.2,7.4),(0,-.2,.6),2100,'#ffc98a',3.6);m.luz('AREA',(-3,-4.4,2.8),(0,-.2,1.9),190,'#ffd9b0',1.6);m.luz('AREA',(3,2.6,3.4),(0,-.2,2),300,'#ff9a6a',1.4);m.chispas('p',((-1.8,1.8),(-1.6,2),(.2,4.6)),110,'#ffdca0',.007,3,10);m.camara((.30,-8.2,1.25),(-.04,0,2.25),37,7.9,3);fin(.5)
def lagrima(K,x=-.24,z=2.29):
    y=m.frente(x,z,1.075)-.052;g=mat('lagrima','#9fdcff',.05,coat=1,emi=1.4);m.bola('gota',(x,y,z),(.030,.020,.046),g,K,nu=20,nv=14);m.tubo('rastro',[(x+.012,m.frente(x,2.42,1.075)-.046,2.425),(x+.004,m.frente(x,2.36,1.075)-.048,2.36),(x,y+.004,z+.02)],.012,g,K,R=[.5,.8,1.2])
def e10(t=1):   # frente al mar, una lagrima corre por el metal
    ocaso();m.roca('r',(0,.1,-.20),1.5,3,'#3c3550');p.doom(gesto='triste',pos=(0,0,.115),giro=.30,inclina=.08,mira=(-.1,-.4),t=t);lagrima(bpy.data.objects['doom_cab'])
    m.luz('SUN',(6,16,1.9),(0,0,1.4),3.2,'#ffb070',ang=.03);m.luz('AREA',(-3.2,-5,4.2),(0,0,2),300,'#9fb0ff',3);m.luz('AREA',(-3,3.5,3.6),(0,0,2.4),420,'#ff9a70',1.2);m.luz('AREA',(2.4,-3.4,1.2),(0,0,2.4),70,'#ffcf9f',1.5);m.camara((-.62,-5.0,2.0),(.06,0,2.42),50,4.6,2);fin()
def e11(t=1):   # se quita la mascara: es el muchacho
    m.cielo([(-1,'#2a2440'),(-.02,'#ffc9a0'),(.10,'#ffb4a0'),(.35,'#a88ad0'),(1,'#3a3a80')],.8,sol=((-.32,1,.16),'#ffe6c0',.06,16));p.piso('#5a4a66',.4);m.neblina(.006,'#ffd0b0',50,.6,-.1,12)
    p.doom(gesto='triste',puesta=False,giro=.16,inclina=.04,mira=(-.1,.25),t=t,brazos={-1:[(-.44,0,1.58),(-.74,-.26,1.24),(-.50,-.66,1.16)],1:[(.44,0,1.58),(.74,-.26,1.24),(.50,-.66,1.16)]})
    p.mascara_suelta((.10,-.82,1.18),(-.42,0,.16),.66);m.luz('SUN',(-5,14,4),(0,0,1.6),3,'#ffc890',ang=.04);m.luz('AREA',(-3,-4.6,3.8),(0,0,2.2),260,'#ffe0c8',2.4);m.luz('AREA',(3,-2.6,2.2),(0,0,2.2),130,'#a8b0ff',1.6);m.chispas('p',((-2,2),(-2,3),(.4,4.4)),70,'#ffe0b0',.006,3,7);m.camara((-.12,-5.8,1.78),(.05,0,2.12),47,5.3,2.2);fin(.4)
def e12(t=1):   # le preguntan como esta; se pone la mascara y contesta
    m.cielo([(-1,'#05060f'),(0,'#141a38'),(1,'#0a0d20')],.6);p.piso('#1a1e34',.4);p.caja('muro',(9,.2,8),mat('muroN','#28305a',.8,bump=(3,.2,'ruido')),(0,2.6,4),bis=0);p.caja('luna',(1.7,.05,2.1),mat('vidrioN','#5f86d8',.3,emi=1.2),(-1.05,2.46,3.3),bis=0)
    for x,z,a,b in((-1.05,3.3,.07,2.1),(-1.05,3.3,1.7,.07),(-1.05,4.38,1.95,.12),(-1.05,2.22,1.95,.14),(-1.95,3.3,.12,2.2),(-.15,3.3,.12,2.2)):p.caja('mm',(a,.12,b),mat('marcoN','#3a3560',.6),(x,2.42,z),bis=.01)
    p.doom(gesto='triste',giro=-.10,inclina=.16,mira=(.1,-.9),t=t,brazos={-1:[(-.44,0,1.58),(-.72,-.30,1.26),(-.26,-.74,1.28)],1:[(.44,0,1.58),(.72,-.30,1.26),(.26,-.74,1.28)]});p.telefono((0,-.86,1.46),(.55,0,0),.95,emi=2.2);m.luz('AREA',(0,-1.15,1.45),(0,-.2,2.5),16,'#bfe0ff',.4);m.luz('AREA',(-2.8,-3.6,3.4),(0,0,2),85,'#7f94ff',1.6);m.luz('AREA',(2.6,1.4,3.4),(0,0,2.2),210,'#6f8cff',1.2)
    p.globo('¿Cómo estás?',(-.34,-1.25,3.72),1.62,.42,'#e9eefc','#1b2030',.20,.7);p.globo('Bien',(.72,-1.30,.92),.80,.40,'#2f7dff','#ffffff',.22,1.0);m.camara((.05,-7.0,1.95),(0,0,2.22),45,6.4,3);fin(.4)
def e13(t=1):   # alguien toca la puerta; el esta del otro lado con la mascara
    m.cielo([(-1,'#0a0a14'),(0,'#2a2438'),(1,'#141428')],.5);p.piso('#4a3f55',.45);p.caja('fondo',(12,.2,9),mat('fondo','#54507a',.8,bump=(3,.2,'ruido')),(0,4.6,4),bis=0);ma=mat('puertaM','#a5583a',.5,coat=.2,bump=(3,.15,'tejido'));pa=mat('paredM','#6a5f7c',.8);p.caja('hoja',(.16,2.2,3.7),ma,(0,.4,1.85),bis=.03);p.caja('pared',(.30,6,5),pa,(0,4.55,2.5),bis=.02);p.caja('dintel',(.34,2.6,1.6),pa,(0,.4,4.55),bis=.03);m.bola('perilla',(-.16,-.45,1.75),.09,mat('dorado','#d9a13a',.25,metal=1));m.bola('perilla2',(.16,-.45,1.75),.09,mat('dorado','#d9a13a',.25,metal=1))
    p.ella(pos=(-1.0,-.1,0),gesto='triste',giro=.98,inclina=.03,mira=(.3,0),brazos={-1:[(-.44,0,1.58),(-.62,-.04,1.28),(-.58,-.16,.98)],1:[(.44,0,1.58),(.64,-.42,1.56),(.30,-.74,1.86)]})
    p.doom(pos=(.98,-.1,-.50),gesto='triste',giro=.55,inclina=.26,ladea=-.08,rodillas=True,mira=(0,-.8),t=t)
    m.luz('AREA',(-2.4,-4,3.6),(-1,0,1.8),260,'#ffc48a',1.4);m.luz('AREA',(-2.6,2,3.6),(-1,0,2),260,'#ffb070',1);m.luz('AREA',(2.8,-3.6,3.2),(1,0,1.3),120,'#6f8cff',1.6);m.luz('AREA',(2.6,2.2,3.4),(1,0,1.4),260,'#5f7cff',1);m.camara((0,-7.8,1.75),(0,0,2.05),37,7.6,3.2);fin(.35)
def e14(t=1):   # la mascara cae y se parte
    m.cielo([(-1,'#2a2440'),(-.02,'#ffb48a'),(.12,'#e88a9a'),(.4,'#7a62b0'),(1,'#2a2a66')],.8,sol=((.1,1,.10),'#ffe0b0',.06,22));p.piso('#4a4058',.22,(2.4,.35,'ruido'));m.neblina(.006,'#ffc0a0',50,.6,-.1,12)
    p.mascara_suelta((-.42,-1.3,.52),(-1.05,-.28,.30),.92,-1,'s1');p.mascara_suelta((.44,-1.1,.52),(-1.05,.34,-.22),.92,1,'s2')
    R=m.muchacho('triste',pos=(.05,3.0,0),giro=.05,inclina=.20,mira=(0,-.8),t=t);m.luz('SUN',(2,14,3.2),(0,0,.6),3.6,'#ffb880',ang=.03);m.luz('AREA',(-2.6,-4.2,3.4),(0,-1,.6),170,'#a8b8ff',1.8);m.luz('AREA',(2.4,-2.6,1.2),(0,-1.2,.5),70,'#ffd0a0',.8);m.chispas('ch',((-1.4,1.4),(-2,0),(.1,1.7)),70,'#ffe0a0',.009,3,10);m.camara((.10,-5.2,.95),(.02,0,1.32),38,4.0,1.8);fin(.45)
def e15(t=1):   # la escena del rayo
    R=m.muchacho('enojo',pos=(-.52,0,-.40),giro=.98,inclina=-.34,rodillas=True,brazos={-1:[(-.44,0,1.58),(-.80,.16,1.34),(-.98,-.06,1.10)],1:[(.44,0,1.58),(.80,.16,1.34),(.98,-.06,1.10)]});m.rayo(bpy.data.objects['m_cab']);m.roca('piso',(0,1,-.42),3.2,2,'#5a2030')
    for i,(x,y,r) in enumerate([(-4.2,6,2.4),(5.2,9,3.4),(-7,14,5),(9,18,6),(-2.9,-1.6,.5),(2.7,-1.1,.36)]):m.roca('r%d'%i,(x,y,-.6),r,i+20,'#4a1626',1.25)
    m.cielo([(-1,'#1a0410'),(-.05,'#ff5a3a'),(.10,'#ff3a35'),(.35,'#a8152e'),(.7,'#3a0a24'),(1,'#12040f')],.5,sol=((.30,1,.06),'#ffd0b0',.05,9));m.luz('SUN',(-2,14,4),(0,0,1),3.5,'#ff8a60',ang=.05);m.luz('AREA',(4,-4,4.5),(-.6,0,1.6),620,'#ff3a3a',1.6);m.luz('AREA',(-4,-5,3),(-.6,0,1.4),260,'#7a8cff',3);m.neblina(.006,'#ff7a70',60,.5,-.6,14);m.chispas('ch',((-4,4),(-3,6),(-.3,6)),380,'#ff9a4a',.0075,5,18)
    m.camara((.25,-7.4,.85),(.16,0,1.85),40,7.4,2.8);fin(.55)
def e16(t=1):   # senala los comentarios
    m.cielo([(-1,'#3a3a70'),(-.02,'#ffd9b0'),(.12,'#ffc0b0'),(.4,'#8fa8e8'),(1,'#4a6ac8')],.85,sol=((-.3,1,.2),'#fff0d0',.06,12));p.piso('#6a6a90',.35);m.muchacho('feliz',giro=.10,inclina=.02,ladea=.07,mira=(0,-.1),t=t,brazos={-1:[(-.44,0,1.58),(-.80,-.10,1.42),(-.66,-.34,1.80)],1:[(.44,0,1.58),(.66,-.34,1.22),(.52,-.82,.80)]})
    p.globo('¿Quién sigue?',(0,-1.5,.42),1.75,.46,'#ffffff','#1b2030',.21,.5);m.luz('SUN',(-5,12,6),(0,0,1.6),2.6,'#ffd0a0',ang=.05);m.luz('AREA',(-3,-4.6,3.8),(0,0,2),300,'#fff0e0',2.4);m.luz('AREA',(3,-2.6,2.6),(0,0,2),140,'#a8c0ff',1.6);m.chispas('p',((-2,2),(-2,3),(.4,4.4)),60,'#ffffff',.006,3,5);m.camara((0,-6.8,1.7),(0,0,1.86),43,6.4,3);fin(.35)
if __name__=='__main__':
    D,w,n=A[1],int(A[2]),int(A[3]);os.makedirs(D,exist_ok=True)
    for q in A[0].split(','):
        t0=time.time();m._M.clear();m.limpia();globals()['e'+q]();a=time.time()-t0;m.saca(os.path.join(D,'%02d.png'%int(q)),w,n,G,**FIN);print('ESCENA',q,'armar',round(a,1),'total',round(time.time()-t0,1),flush=True)
