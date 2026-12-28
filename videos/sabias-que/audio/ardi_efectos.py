"""Efectos y mezcla de LA ARDILLA QUE NO VINO A PROYECTAR.  python ardi_efectos.py carpeta_con_musica_y_voz salida
Version 2 (28 dic, a pipo le sobraban efectos): un sonido por escena, ninguno se repite en serie. Fuera los brillitos y campanitas de cada semilla,
los roces de cada movimiento, las patitas, los cohetes de fondo y el contador."""
from tanda22 import *
C=lambda k:cor(k)
def nieve(a,b,g=-31,s=0,n='nieve suave'):viento10(a,b,g,s,n,220,900)
S=lambda q,n=0:pal(q,n)
# 1 a: el visor encendido se apaga; lo guarda en el hueco y cuelga el letrero
e=S('Espera');T1=e+.16;l=S('guardo los lentes')-.14;q=lambda f:l+(C('b')-l)*f
A(B('q_prende',a=0,b=.5),0.,-17,small=-12,name='el visor encendido');zumbe(0,T1+.1,-23,150,'zumba el visor');A(B('q_apaga'),T1+.34,-16,small=-12,name='se apaga');nieve(0,C('b'),-31,1)
madera(q(.555),-17,.35,.9,'lo guarda en el hueco');madera(q(.63),-17,.4,1.5,'HOY NO',3)
# 2 b: yo soy una ardilla; entierra miles; se le olvidan
w=S('una ardilla')-.06;b1=S('Cada año entierro')-.14;b2=S('miles de semillas')-.05;b3=S('se me olvidan')-.14
corte(C('b'),.2,8,-23);pop(w,-16,1.1,'¡una ardilla!');roce(b1+.45,.14,-19,350,2300,-.2,20,'escarba');golpe(b2+.45,-13,nombre='MILES')
viento10(b3,C('c'),-28,5,'viento de otoño');pop(b3+.3,-17,.8,'¿?')
# 3 c: bajo la nieve late una bellota olvidada; se vuelve arbol
c1=S('las que olvido')-.1;c3=S('se vuelven')-.12;D=C('d')-c3
corte(C('c'),-.2,14,-25);tono(C('c')+.15,.9,150,62,-23,.4,'baja bajo la tierra');[lat(c1+.12+.8*i,-15,'late la semilla' if i==0 else '') for i in range(2)]
crece(c3+D*.12,D*.52,-20,0,'el brote sube',3);golpe(c3+D*.13,-16,nombre='rompe la nieve');acorde(c3+D*.62,D*.42,-14,(48,55,60,64,67,72,76),44,3000,'¡un árbol enorme!')
# 4 d: tu tambien sembraste (sube la cancion): una sola semilla suena, la que cae cuando nadie da las gracias
d2=S('aguantaste')-.12;d3=S('quisiste')-.12;d4=S('te dio las gracias')-.14;E_=C('e')-d4
corte(C('d'),.2,20,-25);nieve(C('d'),d2,-31,7,'');lluvia11(d2,d3,-21,2.);nieve(d4,C('e'),-32,8,'');madera(d4+E_*.66,-19,.6,.6,'se cierra la puerta',6);camp(d4+E_*.60+.5,83,-18,.35,1.,'cae una semilla')
# 5 e: camina con la cabeza baja; abajo todo esta creciendo
k=S('no esté creciendo')-.2;F_=C('f')-C('e')
nieve(C('e'),C('f'),-30,9,'');pasos(C('e')+.1,C('e')+F_*.42,.56,-23,-.2,.1,'pasos en la nieve',6);acorde(k,max(.8,C('f')-k-.05),-20,(55,60,64,67,71,76),45,2800,'todo está creciendo')
# 6 f: yo si te vi; el abrazo
f2=S('dame un abrazo')-.12
nieve(C('f'),C('g'),-32,10,'');roce(f2+.62,.42,-15,200,1500,0,19,'abrazo de peluche');acorde(f2+.5,max(.9,C('g')-f2-.55),-16,(48,55,60,64,69,72),46,2300,'calor');lat(f2+.95,-11,'su corazón')
# 7 g: envíaselo; los dos en la banca
g1=S('a esa persona…')-.08;g3=S('necesita uno')-.1
corte(C('g'),.2,40,-25);nieve(C('g'),CORTE,-31,11,'');toque(g1+.28,-17,.1,1.1,'enviar');notif(g1+.42,-19,.3,2,'enviado');cohete22(g3+.12,-19,.1,'corazón en el cielo',5,.8)
redoble()
if __name__=='__main__':mezclar(sube=C('d')-.2,respiro=[(C('f')-.05,C('f')+1.0,5)])
