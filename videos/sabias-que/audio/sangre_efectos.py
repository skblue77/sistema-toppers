"""Efectos y mezcla de EL BRAZO DE ORO.  python sangre_efectos.py carpeta_con_musica_y_voz salida"""
from tanda21 import *
C=lambda k:cor(k)
# 1 el brazo de un senor; dos millones de bebes
a=pal('ayudó a salvar')-.14;golpe(0,-15,nombre='arranque');acorde(.05,a-.1,-17,(48,55,60,64,67),40,2600);cristal13(pal('el brazo')-.02,6,-13,84,'brazo de oro');corte(a,.2,3,-20);sube_num(a+.05,a+(C('b')-a)*.6,12,-16,'dos millones');[bebe21(a+.4+.55*i,-14,.4*(-1)**i,1+.12*i,'bebés' if i==0 else '') for i in range(max(2,int((C('b')-a-.5)/.55)))]
# 2 lo operaron; vivio con sangre de desconocidos
b=pal('Y vivió…')-.14;corte(C('b'),-.2,8,-22);maquina(C('b')+.1,b,.8,-16,.3,'el hospital');triste(C('b')+.5,.8,-21);corte(b,.2,10,-21);latidos(b+.15,C('c')-.2,.72,-9,'su corazón');gotas(b+.7,4,-16,.1,.3,'gota a gota');acorde(b+.1,C('c')-b-.2,-17,(57,60,64,69,72),41,2300)
# 3 lo prometio; le daban miedo las agujas
d=pal('Pero le daban')-.14;e=pal('las agujas.')-.08;corte(C('c'),.2,18,-20);golpe(C('c')+.15,-11,nombre='lo promete');brilla(C('c')+.4,-15,.2);corte(d,-.2,20,-22);latidos(d+.1,e,.4,-11,'miedo');puas(e,-11,.2,'¡agujas!');golpe(e,-8);teclas(e+.15,5,-20,.09,'le tiemblan los dientes')
# 4 volteaba para otro lado; mas de 1100 veces
f=pal('Y donó…')-.14;corte(C('d'),-.2,26,-21);maquina(C('d')+.1,f,.95,-20,.3,'');aire(pal('volteaba')-.05,.3,-15,700,2600,-.3,2,'voltea');silbido(pal('volteaba')+.55,-16,-.3,'como si nada');corte(f,.2,28,-21);h=C('e');sube_num(f+.1,f+(h-f)*.75,18,-15,'más de mil cien veces');[gotas(f+(h-f)*(.15+.25*i),2,-17,.2,.18) for i in range(3)];golpe(f+(h-f)*.76,-9);acorde(f+.1,h-f-.2,-17,(55,60,64,67),42,2500)
# 5 algo especial; la medicina para bebes
g=pal('Con ella')-.14;corte(C('e'),-.2,36,-21);burbuja21(C('e')+.05,g,-20,7,'dentro de la sangre',3);cristal13(pal('tenía algo')-.02,6,-13,84,'algo especial');corte(g,.2,38,-21);vidrio(g+.4,-15,1.4,3,.2,'el frasquito');[bebe21(pal('una medicina')+.3+.5*i,-14,.3*(-1)**i,1+.1*i,'bebés sanos' if i==0 else '') for i in range(2)];acorde(g+.1,C('f')-g-.2,-15,(60,64,67,72,76),43,2800)
# 6 voltea para otro lado y hazlo
i=pal('Voltea para')-.14;j=pal('y hazlo.')-.1;corte(C('f'),-.2,44,-22);rugido(C('f')+.3,-15,.3,1.,'el miedo');latidos(C('f')+.9,i,.5,-13,'');corte(i,.2,46,-21);aire(i+.15,.35,-15,700,2600,-.3,5,'voltea');golpe(j,-7,nombre='¡hazlo!');acorde(j,C('g')-j-.05,-12,(60,64,67,72,76),46,3100);publico(j,C('g'),-17,7)
# 7 a tu amigo, que lo hace aunque le de miedo
u=pal('a tu amigo…');z=pal('aunque le dé');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(pal('que lo hace,')+.05,-15);lat(z-.1,-12);lat(z+.6,-13)
redoble()
if __name__=='__main__':mezclar()
