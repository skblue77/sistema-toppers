"""Efectos y mezcla de LA ARDILLA QUE NO VINO A PROYECTAR (noche de nieve, cohetes a lo lejos, patitas, semillas que crecen).  python ardi_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
import math
C=lambda k:cor(k)
def az_(i,s):x=math.sin(i*127.1+s*311.7)*43758.5453;return x-math.floor(x)
# los mismos cohetes que se ven en el cielo (COHA en ardi.js), apagados por la distancia y la nieve
def lejos_(a,b,g=-26,n='cohetes muy lejos'):
    for i in range(74):
        t=-1.1+i*.66+.34*az_(i,301)
        if a+.05<t<b-.15:revienta(t,g-3*az_(i,303),1.3*(az_(i,302)-.5),.62+.2*az_(i,304),n,40+i,chis=0);n=''
def colita(t,g=-20,p=.3,n='',s=0):roce(t,.34,g,500,3200,p,s,n)          # la cola que se sacude
def patitas(a,b,cada=.13,g=-19,p0=-.3,p1=.3,n='patitas'):
    N=max(1,int((b-a)/cada));[patita(a+cada*i,g-(i%2),p0+(p1-p0)*i/N,i,n if i==0 else '') for i in range(N)]
def semilla(t,g=-15,p=0,n='',m=88):camp(t,m,g,p,.8,n);brilla(t+.05,g-6,p)     # la semilla de luz que cae
def nieve(a,b,g=-29,s=0,n='nieve suave'):viento10(a,b,g,s,n,220,900)
S=lambda q,n=0:pal(q,n)
# 1 a: el visor encendido que chisporrotea y se apaga; se lo quita y lo guarda en el hueco
e=S('Espera');T1=e+.16;l=S('guardo los lentes')-.14;q=lambda f:l+(C('b')-l)*f
A(B('q_prende',a=0,b=.5),0.,-13,small=-12,name='el visor encendido');zumbe(0,T1+.1,-19,150,'zumba el visor');nieve(0,l,-28,1);lejos_(0,l,-27)
roce(max(.02,T1-.16),.2,-15,700,4200,-.1,3,'¡espera! la mano');[toque(T1+x,-16-i,.1*(-1)**i,1.7+.2*i,'chispas que fallan' if i==0 else '',i) for i,x in enumerate((.09,.2,.29,.38))];tono(T1+.1,.55,190,55,-14,.3,'se apaga');A(B('q_apaga'),T1+.34,-13,small=-12)
corte(l,-.2,2,-22);nieve(l,C('b'),-29,2,'');lejos_(l,C('b'),-28,'')
roce(q(.05),.22,-15,900,5200,0,5,'se quita el visor');toque(q(.15),-15,0,1.3,'',2);brilla(q(.27),-14,0,'sus ojotes');pop(q(.27),-15,1.15);colita(q(.4),-19,.3,'la colita',4);madera(q(.555),-12,.35,.9,'lo guarda en el hueco');[bolita(q(.575)+.07*i,-20,.8,.4) for i in range(3)];madera(q(.63),-14,.4,1.5,'HOY NO',3);madera(q(.63)+.13,-19,.4,1.6,'',4)
# 2 b: yo soy una ardilla; entierra miles; se le olvidan
w=S('una ardilla')-.06;b1=S('Cada año entierro')-.14;b2=S('miles de semillas')-.05;b3=S('se me olvidan')-.14
corte(C('b'),.2,8,-21);nieve(C('b'),b1,-29,3,'');lejos_(C('b'),b1,-28,'');patitas(C('b')+.08,C('b')+.42,.11,-18,-.4,-.1,'se sube a la banca');colita(w-.04,-16,.25,'¡una ardilla!',6);pop(w,-13,1.1);alegre(w+.04,-18);roce(w+.36,.14,-18,300,1800,0,8)
corte(b1,-.2,10,-21);campo(b1,C('c'),-27);N=max(5,round((b3-b1)/.36));d=(b3-b1)/N
for j in range(N):x=b1+j*d;P=(-.4,.35,0,.45,-.5,.1,-.35,.4,0)[j%9];roce(x+d*.04,.12,-19,600,3600,P,j+9);patita(x+d*.40,-15,P,j,'brinca y entierra' if j==0 else '');roce(x+d*.5,.13,-15,350,2300,P,j+20,'escarba' if j==0 else '');roce(x+d*.7,.11,-17,350,2300,-P,j+30);toque(x+d*.86,-16,P,.7+.03*j,'la bellota' if j==0 else '',j)
sube_num(b1+.1,b2+.45,16,-19,'cuenta semillas');golpe(b2+.45,-12,nombre='MILES');brilla(b2+.5,-17,.1)
corte(b3,.2,12,-21);viento10(b3,C('c'),-26,5,'viento de otoño');[roce(b3+.22+.16*i,.09,-17,1600,6000,.1,i+40,'se rasca la cabeza' if i==0 else '') for i in range(4)];[pop(b3+.18+.13*i,-15-.5*i,.7+.09*i,'¿? ¿? ¿?' if i==0 else '') for i in range(5)];triste(b3+(C('c')-b3)*.62,.6,-20,'ay…')
# 3 c: bajo la nieve late una bellota olvidada; se vuelve arbol
c1=S('las que olvido')-.1;c2=S('Algunas')-.1;c3=S('se vuelven')-.12;D=C('d')-c3
corte(C('c'),-.2,14,-20);nieve(C('c'),c1+.25,-28,6,'');tono(C('c')+.15,max(.5,c2-C('c')-.2),150,62,-20,.4,'baja bajo la tierra');[roce(C('c')+.3+.21*i,.16,-21,180,1100,.3*(-1)**i,i+50,'tierra' if i==0 else '') for i in range(max(1,int((c2-C('c')-.3)/.21)))]
[lat(c1+.12+.8*i,-11,'late la semilla' if i==0 else '') for i in range(max(1,int((c3-c1)/.8)))];hielo22(c2+.05,-19,-.1,'cruje la cáscara',2);brilla(c2+.12,-15,0,'despierta')
crece(c3+D*.12,D*.52,-14,0,'el brote que cruje y sube',3);[crac13(c3+D*(.16+.09*i),-18,.3*(-1)**i,'madera que se estira' if i==0 else '',i) for i in range(5)];golpe(c3+D*.13,-12,nombre='rompe la nieve');campo(c3+D*.3,C('d')+.1,-25,3.);hojas16(c3+D*.45,C('d'),-21,'la copa se abre',4);acorde(c3+D*.62,D*.42,-12,(48,55,60,64,67,72,76),44,3000,'¡un árbol enorme!');patitas(c3+D*.54,c3+D*.74,.1,-18,.6,.3,'')
# 4 d: tu tambien sembraste (sube la cancion): de cada cosa que hizo cae una semilla
s=S('sembraste')-.1;d1=S('Ayudaste')-.12;d2=S('aguantaste')-.12;d3=S('quisiste')-.12;d4=S('te dio las gracias')-.14;E=C('e')-d4
corte(C('d'),.2,20,-20);nieve(C('d'),d1,-28,7,'');pasos(C('d')+.05,d1,.373,-20,.1,.4,'camina en la nieve',3);[semilla(C('d')+.38+.36*i,-18,.1+.08*i,'semillitas de luz' if i==0 else '',84+(0,3,7,12)[i%4]) for i in range(max(1,int((d1-C('d')-.4)/.36)))];colita(s-.05,-20,-.4,'lo señala',9)
corte(d1,-.2,22,-22);pasos(d1+.03,d2-.05,.2,-18,-.1,.1,'sube la caja',4);madera(d1+.08,-16,.1,.8,'');semilla(d1+.43,-14,.4,'una semilla',88)
corte(d2,.2,24,-22);lluvia11(d2,d3,-20,2.);gotas(d2+.1,3,-18,.2,.16);trueno13(d2+.02,-19,'trueno lejano');semilla(d2+.47,-14,.3,'otra',91)
corte(d3,-.2,26,-22);brilla(d3+.04,-16,0,'un regalo');roce(d3+.05,.16,-18,1500,6500,0,12,'el moño');pop(d3+.12,-15,1.1);semilla(d3+.41,-14,.25,'otra más',95)
corte(d4,.2,28,-22);nieve(d4,C('e'),-30,8,'');pasos(d4+.05,d4+E*.62,.21,-19,.2,.7,'todos se van',5);tono(d4+E*.45,.16,240,130,-20,.1,'',.6);madera(d4+E*.66,-15,.6,.6,'se cierra la puerta',6);roce(d4+E*.57,.2,-21,900,4000,0,14,'se apaga la vela');semilla(d4+E*.60+.5,-15,.35,'y cae otra semilla',83)
# 5 e: camina con la cabeza baja; abajo todo esta creciendo
k=S('no esté creciendo')-.2;F_=C('f')-C('e')
corte(C('e'),-.2,30,-21);nieve(C('e'),C('f'),-28,9);pasos(C('e')+.1,C('e')+F_*.5,.56,-18,-.2,.1,'pasos en la nieve',6);tono(C('e')+F_*.2,F_*.4,140,72,-22,.45,'bajo sus huellas')
[camp(C('e')+F_*(.22+.055*i),(60,64,67,71,72,76,79,83)[i%8],-19,.5*(-1)**i,1.1,'raíces de luz' if i==0 else '') for i in range(8)];crece(C('e')+F_*.3,F_*.45,-20,0,'las raíces crujen',5);lat(k-.25,-14,'late');lat(k+.55,-15);acorde(k,max(.8,C('f')-k-.05),-19,(55,60,64,67,71,76),45,2800,'todo está creciendo');brota(k+.45,6,-19,'sale un brotecito');brilla(k+.95,-19,-.4)
# 6 f: yo si te vi; el abrazo
f1=S('Llegaste')-.1;f2=S('dame un abrazo')-.12
nieve(C('f'),C('g'),-30,10,'');lejos_(C('f'),C('g'),-25,'cohetes cálidos a lo lejos');brilla(C('f')+.08,-22,0,'yo sí te vi');colita(C('f')+.5,-20,.4,'la cola',16);colita(f1+.1,-18,.2,'te saluda',17)
roce(f2,.26,-14,350,2600,0,18,'abre los brazos');pop(f2+.02,-15,.9);roce(f2+.62,.42,-12,200,1500,0,19,'abrazo de peluche');acorde(f2+.5,max(.9,C('g')-f2-.55),-15,(48,55,60,64,69,72),46,2300,'calor');[lat(f2+.85+.82*i,-9,'su corazón' if i==0 else '') for i in range(max(1,int((C('g')-f2-.85)/.82)))]
# 7 g: envíaselo; los dos en la banca
g1=S('a esa persona…')-.08;g2=S('que hoy también')-.14;g3=S('necesita uno')-.1
corte(C('g'),.2,40,-21);nieve(C('g'),CORTE,-29,11,'');lejos_(C('g'),CORTE,-24,'');patitas(C('g')+.04,C('g')+.3,.1,-19,-.2,.2,'');toque(g1+.28,-12,.1,1.1,'enviar');envia(g1+.32,min(g2,g1+.75));notif(g1+.42,-15,.3,2,'enviado');amores(g1+.5,3,-20)
corte(g2,-.2,42,-22);cohete22(g2+.49,-19,0,'cohete dorado',3,.8);colita(g2+.12,-17,-.1,'lo tapa con la cola',21);brota(g2+.4,6,-15,'el brote se asoma');cohete22(g3+.12,-17,.1,'corazón en el cielo',5,.8);lat(g3+.3,-11,'juntos');lat(g3+1.05,-12)
redoble()
if __name__=='__main__':mezclar(sube=C('d')-.2,respiro=[(C('f')-.05,C('f')+1.0,5)])
