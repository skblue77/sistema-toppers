"""Efectos y mezcla de FRIDA KAHLO.  python frida_efectos.py carpeta_con_musica_y_voz salida"""
from tanda20 import *
C=lambda k:cor(k)
# 1 empezo a pintar porque no podia levantarse
a=pal('porque no podía')-.14;golpe(0,-15,nombre='arranque');campo(0,a,-28,.2);[roce(.2+.5*i,.34,-15,900,4200,.2*(-1)**i,i,'pinta' if i==0 else '') for i in range(max(2,int((a-.4)/.5)))];brilla(pal('Frida')+.1,-16,.2);corte(a,.2,3,-21);vacio(a,C('b'),-23,(38,45,50),'acostada');triste(a+.3,.9,-20)
# 2 18 anos, queria ser doctora; el accidente; meses
b=pal('Pero un accidente')-.14;d=pal('la dejó')-.12;corte(C('b'),-.2,8,-21);campo(C('b'),b,-27,.5);hoja(C('b')+.3,-15,-.2,'estudia');brilla(pal('quería ser')+.1,-15,.2,'su sueño');corte(b,.2,10,-21);timbre(b+.1,-13,.3,'campana del tranvía');auto20(b+.05,(d-b)*.6,-14,.2,'tranvía',44);frena(b+(d-b)*.32,(d-b)*.3,-15,.1);tranv20(b+(d-b)*.6,-6);corte(d,-.2,12,-22);tictac(d+.1,C('c'),.4,-17);[hoja(d+.2+(C('c')-d)/6*i,-14,.2*(-1)**i,'pasan los meses' if i==0 else '') for i in range(6)]
# 3 el caballete y el espejo
e=pal('Y arriba')-.14;corte(C('c'),.2,16,-21);madera(C('c')+.4,-12,.3,.8,'el caballete',1);madera(C('c')+.7,-13,.35,1.,'',2);corte(e,-.2,18,-22);brilla(pal('un espejo.')-.05,-11,0,'el espejo');cristal13(pal('un espejo.')+.05,4,-18,84);acorde(e+.1,C('d')-e-.2,-18,(57,60,64,69),41,2000)
# 4 no podia ver el mundo; se pinto
f=pal('Así que')-.14;corte(C('d'),.2,24,-22);viento10(C('d'),f,-23,3,'la ventana');pio(C('d')+.4,-19,.5);triste(C('d')+.4,.8,-20);corte(f,-.2,26,-21);[roce(f+.15+.42*i,.3,-14,900,4200,.2*(-1)**i,i+7,'se pinta' if i==0 else '') for i in range(max(2,int((C('e')-f-.3)/.42)))];acorde(f+.05,C('e')-f-.1,-16,(57,62,65,69,74),42,2500)
# 5 el mundo entero la conoce
g=pal('conoce su cara.')-.14;corte(C('e'),.2,34,-21);publico(C('e'),g,-25,4,'el museo');foto(C('e')+.4,-13,-.3,'fotos');foto(C('e')+.9,-14,.4,'');corte(g,-.2,36,-20);golpe(g+.05,-11);acorde(g+.05,C('f')-g-.1,-13,(53,60,65,69,72,77),43,3000);aplausos(g,C('f'),-19,'',5)
# 6 a ti te toco parar; no es el final; tu espejo
h=pal('no es el final.')-.45;i=pal('es tu espejo.')-.5;corte(C('f'),.2,42,-21);noche(C('f'),h,-26,6);mal(pal('te tocó parar.')-.05,-15,'pausa');corte(h,-.2,44,-21);golpe(h+.1,-13,nombre='fin');roce(pal('no es el final.'),.22,-11,600,4200,.1,8,'tachado');corte(i,.2,46,-21);brilla(pal('es tu espejo.')-.05,-11,.2,'tu espejo');acorde(i+.15,C('g')-i-.25,-14,(60,64,67,72,76),46,2900)
# 7 a esa persona en pausa
u=pal('a esa persona…');z=pal('puso en pausa.');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(pal('a la que la vida')+.05,-15);lat(z-.1,-12);lat(z+.6,-13)
redoble()
if __name__=='__main__':mezclar()
