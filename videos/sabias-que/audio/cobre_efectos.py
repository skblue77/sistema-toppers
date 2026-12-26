"""Efectos y mezcla de LA ESTATUA DE LA LIBERTAD.  python cobre_efectos.py carpeta_con_musica_y_voz salida"""
from tanda17 import *
C=lambda k:cor(k)
# 1 no era verde
a=pal('no era verde?')-.12;golpe(0,-15,nombre='arranque');olas(0,a,-27,1,'el puerto');gaviota(.6,-20,.4);corte(a,.2,3,-20);viaja(a+.1,.7,-16,400,2400,-.4,.4,'cambia de color');brilla(a+.6,-14,.1);camp(a+.8,88,-15,.2,.9)
# 2 color cobre, como una moneda nueva
b=pal('Brillaba…')-.12;corte(C('b'),.2,8,-20);olas(C('b'),b,-29,2);acorde(C('b')+.2,max(.7,b-C('b')-.2),-18,(60,64,67,72),8,2700);corte(b,-.2,10,-20);brilla(b+.1,-14,0,'brilla');monedita(pal('una moneda')-.05,-10,.3);[brilla(b+.8+.4*i,-20,.3*(-1)**i,'',90+i) for i in range(2)]
# 3 la lluvia y el aire la fueron cambiando
d=pal('durante años.')-.12;corte(C('c'),.2,14,-20);lluvia11(C('c'),d+.2,-19,1.);viento10(C('c')+.4,d,-20,3,'aire');corte(d,-.2,16,-20);sube_num(d+.05,C('d')-.4,20,-17,'los años');triste(d+.4,.8,-22)
# 4 la querian pintar; ese verde la protege
e=pal('Pero ese verde…')-.12;p=pal('la protege.')-.1;corte(C('d'),.2,20,-20);[roce(C('d')+.2+.32*i,.2,-14,500,4200,-.5,90+i,'la brocha' if i==0 else '') for i in range(3)];pop(C('d')+.25,-14,1.);corte(e,-.2,22,-20);lluvia11(e,C('e'),-23,2.);sube(e+.1,max(.4,p-e),-19,300,1800,22,0,'escudo');golpe(p,-10);acorde(p+.05,max(.8,C('e')-p-.2),-15,(60,64,67,72,76),23,2800);[camp(p+.3+.25*i,91+2*i,-20,.4*(-1)**i) for i in range(4)]
# 5 a ti tambien te cambio lo que viviste
r=pal('Ya no ruegas.')-.12;s=pal('Ya no te quedas')-.12;corte(C('e'),.2,34,-21);lluvia11(C('e'),r,-22,3.);[golpe(C('e')+.2+.3*i,-14) for i in range(2)];triste(C('e')+.7,.9,-21);corte(r,-.2,36,-21);teclas(r+.15,3,-18);pop(r+.45,-12,.7,'borra');pop(r+.53,-12,.6);let(r+.85,-13);corte(s,.2,38,-21);w=C('f')-s;pasos(s+w*.35,C('f')-.05,.18,-14,.2,-.6,'se va');[mal(s+.15,-19)]
# 6 no te echaste a perder: aprendiste a cuidarte
q=pal('echaste a perder…')-.1;k=pal('aprendiste')-.12;corte(C('f'),.2,44,-21);noche(C('f'),k,-32,4);respi(C('f')+.2,-18);mal(q+.1,-17);corte(k,-.2,46,-20);w=C('g')-k;sube(k+.03,.3,-18,300,1800,46);acorde(k+.15,w*.8,-14,(60,64,67,72,76),47,3000);lat(k+.4,-11);lat(k+1.05,-12);brilla(k+.6,-16)
# 7 a esa persona
u=pal('esa persona…');z=pal('la de antes.');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(pal('que ya no es')+.1,-15);lat(z-.1,-12);lat(z+.5,-13)
redoble()
if __name__=='__main__':mezclar()
