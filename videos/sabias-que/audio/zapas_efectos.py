"""Efectos y mezcla de ADIDAS Y PUMA.  python zapas_efectos.py carpeta_con_musica_y_voz salida"""
from tanda18 import *
C=lambda k:cor(k)
# 1 dos marcas, dos hermanos
a=pal('dos hermanos')-.12;q=pal('dejaron de hablarse?')-.15;golpe(0,-15,nombre='arranque');[tenis18(.2+.32*i,-15,.4*(-1)**i,i,'suelas' if i==0 else '') for i in range(max(3,int((a-.3)/.32)))];campana_b(.5,2,-17);corte(a,.2,3,-20);risas(a+.1,-17,'hermanos');corte(q,-.2,5,-21);crac13(q+.1,-9,0,'se rompe',2,9);triste(q+.45,.9,-19)
# 2 hacian zapatos juntos; se pelearon; nadie sabe por que
b=pal('se pelearon…')-.25;d=pal('nadie sabe bien')-.15;corte(C('b'),.2,8,-21);n=max(3,int((b-C('b')-.1)/.393));martilla([C('b')+.1+.393*i for i in range(n)],-13,-.1,'el taller');silbido(C('b')+.3,-20,.3);corte(b,-.2,10,-20);golpe(b+.12,-9,nombre='pelea');[pop(b+.15+.2*i,-11,.6+.15*i,'¡tú! ¡no, tú!' if i==0 else '') for i in range(2)];madera(b+.5,-10,.2,.6);corte(d,.2,12,-21);vacio(d,C('c'),-26);[pop(d+.05+.08*i,-17,.9+.1*i) for i in range(5)];cig(d+.6,C('c')-.05,-26,.8)
# 3 cada uno su fabrica, con un rio en medio
r=pal('un río en medio.')-.15;corte(C('c'),.2,14,-21);golpe(C('c')+.12,-10,nombre='su fábrica');golpe(C('c')+.52,-10);motor14(C('c')+.6,r,-24,0,'máquinas',2);corte(r,-.2,16,-20);olas(r,C('d'),-19,3,'el río');sube(r+.03,.7,-16,1600,220,17,0)
# 4 nunca se reconciliaron; hasta en el cementerio lejos
m=pal('Hasta en')-.12;l=pal('quedaron lejos.')-.05;corte(C('d'),.2,20,-21);sube_num(C('d')+.05,m-.1,14,-18,'los años');viento10(C('d'),m,-24,4);corte(m,-.2,22,-22);noche(m,C('e'),-29,5);camp(m+.2,55,-13,0,2.2,'campana');camp(m+1.3,55,-16,0,2.);triste(l,.9,-20)
# 5 y tu, con quien dejaste de hablar
g=pal('¿Te acuerdas…')-.12;h=pal('cómo empezó?')-.15;corte(C('e'),.2,34,-21);noche(C('e'),g,-31,6);teclas(C('e')+.4,4,-20,.16,'casi le escribe');lat(C('e')+1.2,-13);corte(g,-.2,36,-21);pop(g+.12,-15,.8,'recuerda');roce(g+.3,.4,-20,700,3000,0,8);mal(h+.15,-17,'ya ni se acuerda')
# 6 el orgullo da la razon, pero nunca un abrazo
k=pal('la razón…')-.15;x=pal('nunca un abrazo.')-.35;corte(C('f'),.2,44,-20);tronpa(C('f')+.15,.7,-15,0,'ganador');golpe(k+.05,-11,nombre='la razón');cig(k+.4,x-.05,-24,.9);corte(x,-.2,46,-20);w=C('g')-x;pasos(x+.05,x+w*.42,.16,-13,-.6,0,'corren');abrazo(x+w*.42,-12);acorde(x+w*.36,w*.6,-13,(60,64,67,72,76),47,3000);lat(x+w*.55,-11)
# 7 a tu hermano
u=pal('tu hermano…');z=pal('como tu hermano.');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(pal('ese amigo')+.05,-15);lat(z-.1,-12);lat(z+.5,-13)
redoble()
if __name__=='__main__':mezclar()
