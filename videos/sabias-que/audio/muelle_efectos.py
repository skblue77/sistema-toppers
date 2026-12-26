"""Efectos y mezcla de EL MUELLE (Rebeca, San Blas).  python muelle_efectos.py carpeta_con_musica_y_voz salida"""
from tanda14 import *
# 1 la mujer del muelle si existio
n=pal('sí existió?')-.12;golpe(0,-15,nombre='arranque');olas(0,n,-26,1,'olas');gaviota(.35,-20,-.4);corte(n,.2,3,-20);hoja(n+.05,-13,0,'periódico');golpe(n+.2,-14,nombre='sí existió')
# 2 Rebeca; el novio se fue al mar; no volvio
r=pal('Rebeca.')+.1;u=pal('Cuentan que')-.12;m=pal('al mar…');x=pal('y ya no volvió.')-.12;corte(cor('b'),.2,8,-20);olas(cor('b'),x,-28,2);brilla(r,-17,0,'Rebeca');corte(u,-.2,10,-20);[madera(u+.35+.4*i,-18,.3,.7,'el bote' if i==0 else '',i) for i in range(int((x-u-.3)/.4))];gaviota(m-.1,-21,.5,'',2);corte(x,.2,12,-21);olas(x,cor('c')-.05,-24,3);triste(x+.3,1.1,-19,'un sombrero en el agua')
# 3 iba vestida de novia a esperarlo
e=pal('a esperarlo.')-.12;corte(cor('c'),.2,14,-20);olas(cor('c'),cor('d')-.05,-28,4);[madera(cor('c')+.2+.36*i,-15,-.4+.12*i,.62+.05*(i%2),'pasos en el muelle' if i==0 else '',i) for i in range(int((e-cor('c')-.5)/.36))];corte(e,-.2,16,-20)
for i in range(int((cor('d')-e-.2)/.2)):tic(e+.12+.2*i,-19-.1*i,1+.12*(i%2),.3*(-1)**i)
# 4 un misterio que me llevare a la tumba
q=pal('le preguntaban');k=pal('es un misterio')-.12;corte(cor('d'),.2,20,-20);olas(cor('d'),cor('e')-.05,-29,5);pop(q-.05,-15,1.1,'¿y él?');corte(k,-.2,22,-20);cristal13(k+.15,6,-19,76,'misterio');acorde(k+.2,cor('e')-k-.25,-19,(57,60,64,69),23,2400)
# 5 tu muelle: su chat, la foto, la cancion
c1=pal('Su chat.')-.12;c2=pal('La foto')-.12;c3=pal('La canción')-.12;corte(cor('e'),.2,34,-21);olas(cor('e'),c1,-27,6);madera(cor('e')+.5,-14,.3,.8,'letrero');corte(c1,-.2,36,-21);[notif(c1+.2+.3*i,-18,.2) for i in range(2)];corte(c2,.2,38,-21);hoja(c2+.12,-14,0,'la foto');lat(c2+.7,-13);corte(c3,-.2,40,-21);piano([c3+.1+.24*i for i in range(6)],[72,76,79,76,74,71],-16,'la canción')
# 6 querer mucho; irte del muelle
i_=pal('irte del muelle.')-.12;corte(cor('f'),.2,44,-20);olas(cor('f'),i_,-28,7);lat(cor('f')+.4,-12);lat(cor('f')+1.0,-13);corte(i_,-.2,46,-20);acorde(i_+.1,cor('g')-i_-.1,-18,(60,64,67,71,76),47,3000);[madera(i_+.12+.17*i,-14,-.5+.12*i,.7+.05*(i%2),'se va del muelle' if i==0 else '',i) for i in range(5)];alegre(i_+.9,-17)
# 7 a esa persona
w=pal('esa persona…');z=pal('que no va a volver.');corte(cor('g'),0,52,-22);envia(cor('g')+.35,w+.4);notif(pal('que sigue')+.1,-15);lat(z+.1,-12);lat(z+.7,-13)
redoble()
if __name__=='__main__':mezclar()
