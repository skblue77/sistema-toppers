"""Efectos y mezcla de EL BOSQUE QUE ES UN SOLO ARBOL.  python pando_efectos.py carpeta_con_musica_y_voz salida"""
from tanda17 import *
C=lambda k:cor(k)
# 1 un bosque que es un solo arbol
a=pal('que es')-.12;golpe(0,-15,nombre='arranque');campo(0,a,-27,.3);hojas16(.1,a,-22,'el bosque');corte(a,.2,3,-20);golpe(a+.4,-11,nombre='¡un solo árbol!');acorde(a+.35,max(.8,C('b')-a-.45),-17,(60,64,67,72),4,2700);hojas16(a,C('b'),-25,'',2)
# 2 47 000 troncos; todos son el mismo
b=pal('Y todos…')-.12;m=pal('son el mismo.')-.1;corte(C('b'),.2,8,-20);sube_num(C('b')+.05,b-.3,26,-17,'los troncos');[pop(C('b')+.12+.13*i,-19,.8+.06*i) for i in range(max(3,int((b-C('b')-.4)/.13)))];corte(b,-.2,10,-20);fila([b+.2,b+.45,b+.7],(67,67,67),-15,'los tres iguales');camp(m+.05,84,-13,0,.9)
# 3 por arriba, cada uno por su lado
d=pal('anda por')-.12;corte(C('c'),.2,14,-21);viento10(C('c'),d+.3,-25,3,'viento');hojas16(C('c'),C('d'),-25,'',3);corte(d,-.2,16,-21);roce(d+.12,.3,-15,300,2600,-.7,31,'cada uno por su lado');roce(d+.18,.3,-15,300,2600,.7,32);triste(d+.4,.7,-23)
# 4 pero abajo comparten la misma raiz
r=pal('la misma raíz.')-.12;corte(C('d'),.2,20,-20);sube(C('d')+.05,.6,-19,1300,160,20,0,'baja');[crece(C('d')+.3+.16*i,.5,-17-i,-.6+.3*i,'crecen las raíces' if i==0 else '',i) for i in range(4)];corte(r,-.2,22,-20);golpe(r+.05,-11);acorde(r+.05,max(.9,C('e')-r-.2),-14,(60,64,67,72,76),23,2900);lat(r+.3,-11);lat(r+1.,-12)
# 5 asi es tu familia
l=pal('Uno vive lejos.')-.12;c_=pal('Otro casi no llama.')-.12;p=pal('Con otro te peleaste.')-.12;corte(C('e'),.2,34,-21);foto(C('e')+.12,-14,0,'la foto');risas(C('e')+.4,-20,'',.1);corte(l,-.2,36,-21);avion15(l+.03,c_-.05,-17,-.6,.6,'se va lejos');corte(c_,.2,38,-21);noche(c_,p,-31,5);tictac(c_+.1,p-.05,.45,-16);respi(c_+.4,-19);corte(p,-.2,40,-20);zap14(p+.12,-13,0,'pelea',2);mal(p+.45,-17)
# 6 por fuera separados; por dentro, la misma raiz
k=pal('por dentro,')-.12;corte(C('f'),.2,44,-21);viento10(C('f'),k,-25,6);triste(C('f')+.3,.9,-21);corte(k,-.2,46,-20);w=C('g')-k;[crece(k+.05+.1*i,w*.35,-16-i,-.5+.33*i,'las raíces' if i==0 else '',10+i) for i in range(4)];acorde(k+w*.42,w*.54,-14,(60,64,67,72,76),47,3000);lat(k+w*.55,-11);alegre(k+w*.6,-18)
# 7 a esa persona de tu familia
u=pal('esa persona');z=pal('que tienes lejos.');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(z+.1,-15);lat(z+.55,-12);lat(z+1.15,-13)
redoble()
if __name__=='__main__':mezclar()
