"""Efectos y mezcla de LA MONTANA.  python monta_efectos.py carpeta_con_musica_y_voz salida"""
from tanda17 import *
C=lambda k:cor(k)
# 1 partio una montana con un martillo
a=pal('partió una montaña…')-.12;golpe(0,-15,nombre='arranque');viento10(0,a,-26,1,'viento');monedita(.6,-24,.3,70,'');pico(.35,-15,.3);corte(a,.2,3,-20);temblor13(a+.1,a+1.2,-13,'¡se parte!',1);pico(a+.25,-9,0,'',2);golpe(a+.35,-9);brilla(a+1.1,-17)
# 2 en la India; su esposa se lastimo; el doctor lejisimos
b=pal('Su esposa se lastimó…')-.12;d=pal('y el doctor')-.12;corte(C('b'),.2,8,-21);campo(C('b'),b,-28,.4);lat(C('b')+.5,-12);corte(b,-.2,10,-20);loza(b+.55,-13,.3,'el jarrón');golpe(b+.6,-12);triste(b+.8,.8,-20);corte(d,.2,12,-21);viento10(d,C('c'),-25,2);[pasito(d+.25+.2*i,-17,-.7+.17*i,i,'lejísimos' if i==0 else '') for i in range(8)]
# 3 ella murio; el empezo a picar la piedra, solo
e=pal('Y él empezó')-.12;s=pal('solo.')-.1;corte(C('c'),.2,14,-21);noche(C('c'),e,-30,3,'noche');acorde(C('c')+.2,max(.8,e-C('c')-.3),-21,(57,60,64,69),15,1900);gotas(C('c')+.6,3,-18,-.2,.3);corte(e,-.2,16,-20);picos(e+.2,s,.45,-11,.2);corte(s,.2,17,-21);viento10(s,C('d'),-25,4);picos(s+.1,C('d')-.05,.45,-19,-.3,'')
# 4 se burlaban; 22 anos despues habia un camino
f=pal('Pero 22 años después…')-.12;h=pal('había un camino.')-.12;corte(C('d'),.2,20,-20);risas(C('d')+.15,-13,'se burlan',.4);risas(C('d')+.8,-16,'',-.1);picos(C('d')+.2,f,.45,-19,-.5,'');corte(f,-.2,22,-20);picos(f+.05,h-.05,.2,-14,.1,'año tras año');sube_num(f+.05,h-.1,22,-19);corte(h,.2,24,-19);golpe(h+.05,-10,nombre='¡el camino!');acorde(h+.1,max(1.,C('e')-h-.2),-14,(60,64,67,72,76),24,3000);pasos(h+.4,C('e')-.1,.2,-18,.3,-.1,'pasa la gente')
# 5 tu tambien tienes una montana
i1=pal('Lo que perdiste.')-.12;j=pal('Lo que nadie entiende.')-.12;corte(C('e'),.2,34,-21);viento10(C('e'),i1,-25,5,'tu montaña');golpe(C('e')+.5,-12);corte(i1,-.2,36,-21);triste(i1+.2,.9,-20);gotas(i1+.6,2,-18,-.3,.3);corte(j,.2,38,-21);publico(j,C('f'),-29,6);pop(j+.2,-15,.9);pop(j+.4,-15,.8)
# 6 el dolor te puede aplastar, o te puede abrir camino
k=pal('o te puede')-.12;w=k-C('f');corte(C('f'),.2,44,-20);sube(C('f')+.05,w*.55,-18,1400,120,44,0,'cae el dolor');golpe(C('f')+w*.6,-7,nombre='¡pum!');temblor13(C('f')+w*.6,k-.03,-19,'',6);corte(k,-.2,46,-20);w=C('g')-k;picos(k+.05,k+w*.55,.25,-11,.2,'abre camino');temblor13(k+w*.2,k+w*.6,-20,'',7);acorde(k+w*.4,w*.55,-14,(60,64,67,72,76),45,3000);brilla(k+w*.62,-16)
# 7 a esa persona
u=pal('esa persona…');q=pal('en algo bueno.');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(pal('que convirtió')+.1,-15);lat(q-.1,-12);lat(q+.5,-13)
redoble()
if __name__=='__main__':mezclar()
