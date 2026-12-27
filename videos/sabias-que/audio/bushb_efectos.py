"""Efectos y mezcla de EL QUE VOLVIO CAMINANDO (Karl Bushby, 28 anos).  python bushb_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
C=lambda k:cor(k)
# 1 camina sobre el planeta; 28 anos
a=pal('Tardó')-.14;w=pal('¡28 años!')-.1;golpe(0,-13,nombre='arranque');pasos(.02,a-.05,.37,-12,-.2,.3,'pasos en el planeta');viento10(0,a,-25,2,'aire');[madera(.3+.74*i,-20,-.4,1.5,'cruje el carrito' if i==0 else '',i) for i in range(int((a-.3)/.74))];golpe(pal('caminando')-.08,-12,nombre='A PIE');corte(a,.2,3,-21);sube_num(a+.05,w+.3,14,-17,'los años suben');[hoja(a+.1+.2*i,-17,.3*(-1)**i,'hojas del calendario' if i==0 else '') for i in range(int((C('b')-a)/.2)-1)];golpe(w,-9,nombre='28 AÑOS')
# 2 Patagonia; el globo
b=pal('y su casa estaba')-.14;corte(C('b'),-.2,8,-21);viento10(C('b'),b,-15,5,'viento de la Patagonia',300,2100);pasos(C('b')+.15,b,.52,-15,-.2,.2,'botas',3);pop(C('b')+.1,-15,.8,'Karl Bushby');pop(pal('Salió de')-.08,-15,1.,'1998')
corte(b,.2,10,-21);espacio(b,C('c'),[(b,0),(b+.2,1),(C('c')-.2,1),(C('c'),0)],-25,nombre='el mundo');sube_num(b+.15,b+.75*(C('c')-b),18,-19,'kilómetros');pop(b+.06,-14,.8,'Chile');camp(b+.77*(C('c')-b),84,-13,.1,.9,'Inglaterra')
# 3 no se sube a nada; el mar
d=pal('Hasta cruzó')-.14;e=pal('nadando.')-.16;x=pal('no subirse')-.1;corte(C('c'),-.2,14,-21);auto20(C('c')+.02,.95,-14,.3,'camioneta');pop(C('c')+.3,-14,1.1,'¡súbete!');[mal(x+.09*i,-17-i,'no' if i==0 else '') for i in range(3)]
corte(d,.2,16,-21);olas(d,C('d'),-17,3,'el mar');gaviota(d+.25,-19,.4,'gaviotas');brazadas(d+.1,e,.45,-16,'nada');corte(e,-.2,18,-23);brazadas(e+.05,C('d')-.05,.45,-11,'brazadas');bur(e+.3,-18,-.2,.1,.8,'burbujas')
# 4 la celda; sin dinero; volvia; el mismo punto
f=pal('Se quedó sin')-.14;g=pal('Y siempre')-.14;h=pal('al punto')-.26;q=h+.28;clon(C('d'),-10,.7,0,'la reja');pio(C('d')+.4,-19,.4,'pajarito en la ventana')
corte(f,.2,20,-21);lluvia11(f,g,-22);roce(f+.02,.22,-12,500,3500,0,4,'bolsillos');mal(f+.15,-15,'cero');aleteo9(f+.3,g,24,-24,.2,2,'polillas')
corte(g,-.2,22,-21);nieve12(g,C('e'),-22,4,'ventisca');viaja(g+.05,max(.4,h-g-.1),-18,500,1500,-.6,.6,'va y vuelve');corte(h,.2,24,-24);golpe(q,-8,nombre='la bota en la X');hielo22(q+.02,-15,0,'cruje la nieve',2);p2=q+(C('e')-q)*.46;golpe(p2,-11);roce(p2,.3,-16,600,3500,.3,6,'otro paso')
# 5 la calle, toca la puerta, la mama
k=pal('Y su mamá')-.14;m=pal('¿dónde has')-.16;z=pal('tocó la')-.02;corte(C('e'),.2,30,-21);lluvia11(C('e'),m,-26);ladra(C('e')+.35,-17,.5,1.2,'el perro');martilla([z,z+.24,z+.48],-9,.2,'toc, toc, toc')
cajon(k+.02,.45,-14,.1,'se abre la puerta',0);acorde(k+.2,m-k,-18,(57,60,64,69),41,2200);pop(m+.08,-14,.9,'¿dónde has estado?');acorde(m,C('f')-m-.1,-15,(60,64,67,72),42,2600);lat(m+.7,-13)
# 6 tu en el camino; la puerta con luz; te esperan
n=pal('Hay una puerta')-.14;o=pal('que te sigue')-.14;corte(C('f'),.2,40,-22);viento10(C('f'),n,-23,7,'el camino');pasos(C('f')+.1,n,.48,-13,-.2,.3,'tus pasos',8);patin(C('f')+.05,n-.05,-23,-.4,.1,'la maleta')
corte(n,-.2,42,-22);noche(n,o,-24,3,'la noche');brilla(n+.15,-15,.1,'la luz de la puerta');acorde(n,C('g')-n-.1,-15,(57,60,64,69,72),44,2700);corte(o,.2,44,-24);tictac(o+.1,C('g')-.1,.5,-17,-.3,'el reloj espera');pasos(o+.35,o+1.1,.36,-17,.6,.4,'alguien llega',9);respi(o+1.15,-17,-.2,.9,'¡eres tú!')
# 7 a esa persona
u=pal('a esa persona…');y=pal('sin volver.');corte(C('g'),0,56,-22);envia(C('g')+.35,u+.4);notif(pal('que lleva')+.05,-15);lat(y-.1,-12);lat(y+.55,-13)
redoble()
if __name__=='__main__':mezclar(sube=C('f')-.2)
