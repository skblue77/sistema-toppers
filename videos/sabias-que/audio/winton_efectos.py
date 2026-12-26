"""Efectos y mezcla de EL CUADERNO (Nicholas Winton).  python winton_efectos.py carpeta_con_musica_y_voz salida"""
from tanda21 import *
C=lambda k:cor(k)
# 1 salvo a 669 ninos y casi no lo conto
a=pal('y casi no')-.14;s=pal('salvó')-.14;golpe(0,-15,nombre='arranque');acorde(.05,a-.1,-17,(48,55,60,64,67),40,2500);[pop(s+.1*i,-15,.9+.06*i,'niños' if i==0 else '') for i in range(6)];sube_num(s+.3,a-.25,12,-17,'669');corte(a,.2,3,-22);roce(a+.35,.5,-14,2500,9000,0,3,'shhh');vacio(a,C('b'),-26)
# 2 antes de la guerra; en trenes; una casa
w=pal('Los sacó')-.12;b=pal('y les buscó')-.14;corte(C('b'),-.2,8,-21);trueno13(C('b')+.25,-15,'viene la guerra');viento10(C('b'),w,-23,2);corte(w,.2,10,-20);tren21(w+.05,b-.02,-13);corte(b,-.2,12,-21);pasos(b+.1,b+.8,.24,-14,-.5,-.1,'corre a la casa',3);abrazo(pal('una casa.')-.05,-14,'su nueva casa');acorde(b+.3,C('c')-b-.35,-15,(57,60,64,69,72),41,2600)
# 3 pasaron 50 anos; el cuaderno en el atico
d=pal('Hasta que')-.14;e=pal('un cuaderno')-.08;corte(C('c'),.2,20,-21);tictac(C('c')+.05,d,.25,-15,.1,'pasan los años');sube_num(C('c')+.2,d-.3,10,-20,'');corte(d,-.2,22,-22);madera(d+.25,-14,-.3,1.6,'el ático',4);hoja(e,-12,0,'el cuaderno');[hoja(e+.35+.3*i,-14,.15*(-1)**i) for i in range(3)];brilla(e+.9,-15,.2,'los nombres');acorde(e,C('d')-e-.1,-17,(57,60,64,69),42,2200)
# 4 en la tele; ¿alguien le debe la vida?
f=pal('Y preguntaron')-.14;corte(C('d'),.2,30,-21);publico(C('d'),f,-20,3,'el estudio');aplausos(C('d')+.2,f,-20,'',4);corte(f,-.2,32,-21);camp(f+.1,84,-15,0,.8,'atención');vacio(f+.3,C('e'),-23);lat(pal('le debía')-.05,-10);lat(pal('le debía')+.7,-10)
# 5 todos se ponen de pie
g=pal('se puso de pie.')-.14;corte(C('e'),-.2,40,-22);latidos(C('e')+.2,g-.1,.8,-11,'silencio');[madera(g+.05+.07*i,-13,.5*(-1)**i,1.3,'se levantan' if i==0 else '',i) for i in range(6)];golpe(g+.1,-8,nombre='¡todos!');aplausos(g+.3,C('f'),-12,'aplausos',5,110);acorde(g+.1,C('f')-g-.15,-12,(55,60,64,67,72,76),43,3100);orquesta(g+.2,C('f'),-18,'')
# 6 a cuantos has ayudado
h=pal('a cuántos')-.14;corte(C('f'),-.2,50,-22);pop(pal('tampoco')-.05,-14,.8,'¿yo?');corte(h,.2,52,-21);[pop(h+.1+.13*i,-14,.85+.07*i,'ellos' if i==0 else '') for i in range(6)];acorde(h+.1,C('g')-h-.2,-14,(60,64,67,72,76),46,2900);amores(h+.6,4,-19)
# 7 a esa persona a la que nunca le diste las gracias
u=pal('a esa persona…');z=pal('las gracias.');corte(C('g'),0,56,-22);envia(C('g')+.35,u+.4);notif(pal('a la que')+.05,-15);lat(z-.1,-12);lat(z+.6,-13)
redoble()
if __name__=='__main__':mezclar()
