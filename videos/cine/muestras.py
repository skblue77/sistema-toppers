"""python muestras.py escena salida ancho muestras [gpu]   (o blender -b --python muestras.py -- ...)"""
import sys,os,time,math;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import muneco as m,bpy
A=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]
e,f,w,n=A[0],A[1],int(A[2]),int(A[3]);gpu='gpu' in A;t0=time.time();m.limpia()
def trono_mar():      # el muchacho con la mascara, en una roca frente al mar, al atardecer
    R=m.muchacho('serio','mascara',pos=(0,0,.17),giro=.30,inclina=.05,mira=(-.15,.1));m.roca('r',(0,.1,-.20),1.5,3,'#3c3550')
    for i,(x,y,r) in enumerate([(-3.4,3,.9),(3.6,5,1.3),(2.6,-1.6,.42),(-2.3,-1.2,.34)]):m.roca('r%d'%i,(x,y,-.25),r,i+7,'#3c3550')
    m.mar(3.2,'#0d3550',.55,-.15,rep=6 if gpu else 5,res=14 if gpu else 9,tam=26)
    m.cielo([(-1,'#241a44'),(-.02,'#ff8a5a'),(.06,'#ff9f6a'),(.22,'#c95a8a'),(.55,'#4a3a8a'),(1,'#17143a')],.75,sol=((.38,1,.085),'#ffd9a0',.05,30))
    m.luz('SUN',(6,16,1.9),(0,0,1.4),3.2,'#ffb070',ang=.03);m.luz('AREA',(-3.2,-5,4.2),(0,0,2),330,'#9fb0ff',3);m.luz('AREA',(-3,3.5,3.6),(0,0,2.4),420,'#ff9a70',1.2);m.luz('AREA',(2.4,-3.4,1.2),(0,0,2.4),70,'#ffcf9f',1.5)
    m.neblina(.0035,'#ffa880',70,.7,-.1,12);m.chispas('polvo',((-3,3),(-2.5,4),(.2,5)),70,'#ffd9a0',.006,4,6)
    m.camara((-.75,-6.6,1.05),(.02,0,1.80),45,6.6,2.2);m.saca(f,w,n,gpu,brillo=.35,contraste='AgX - High Contrast')
def rayo():           # de rodillas, sin visor, el rayo rojo parte el cielo
    R=m.muchacho('enojo',pos=(-.75,0,-.40),giro=.98,inclina=-.30,rodillas=True,brazos={-1:[(-.44,0,1.58),(-.80,.16,1.34),(-.98,-.06,1.10)],1:[(.44,0,1.58),(.80,.16,1.34),(.98,-.06,1.10)]})
    m.rayo(bpy.data.objects['m_cab']);m.roca('piso',(0,1,-.42),3.2,2,'#5a2030')
    for i,(x,y,r) in enumerate([(-4.2,6,2.4),(5.2,9,3.4),(-7,14,5),(9,18,6),(-2.9,-1.6,.5),(2.7,-1.1,.36)]):m.roca('r%d'%i,(x,y,-.6),r,i+20,'#4a1626',1.25)
    m.cielo([(-1,'#1a0410'),(-.05,'#ff5a3a'),(.10,'#ff3a35'),(.35,'#a8152e'),(.7,'#3a0a24'),(1,'#12040f')],.5,sol=((.30,1,.06),'#ffd0b0',.05,9))
    m.luz('SUN',(-2,14,4),(0,0,1),3.5,'#ff8a60',ang=.05);m.luz('AREA',(4,-4,4.5),(-.6,0,1.6),620,'#ff3a3a',1.6);m.luz('AREA',(-4,-5,3),(-.6,0,1.4),260,'#7a8cff',3)
    m.neblina(.006,'#ff7a70',60,.5,-.6,14);m.chispas('ch',((-4,4),(-3,6),(-.3,6)),380,'#ff9a4a',.0075,5,18)
    m.camara((.25,-6.6,1.0),(.22,0,1.62),42,6.6,2.8);m.saca(f,w,n,gpu,brillo=.55,contraste='AgX - High Contrast')
globals()[e]();print('SEG',e,round(time.time()-t0,1))
