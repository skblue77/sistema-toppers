"""Efectos y mezcla de PELÉ.  python pele_efectos.py carpeta_con_musica_y_voz salida"""
from tanda18 import *
C=lambda k:cor(k)
# 1 le prometio un mundial a su papa
a=pal('le prometió')-.12;golpe(0,-15,nombre='arranque');publico(0,a,-18,1,'el estadio');[pelota(.2+.49*i,-12,.4,'bota' if i==0 else '') for i in range(max(1,int((a-.2)/.49)))];corte(a,.2,3,-20);campo(a,C('b'),-29,.2);alegre(a+.4,-15);brilla(a+.45,-15,.3,'un mundial')
# 2 nueve años; Brasil perdio; vio llorar a su papa
b=pal('Brasil perdió…')-.12;d=pal('vio llorar')-.15;corte(C('b'),.2,8,-20);[pelota(C('b')+.1+.39*i,-13,.2,'juega' if i==0 else '') for i in range(max(2,int((b-C('b')-.1)/.39)))];risas(C('b')+.5,-19);corte(b,-.2,10,-20);radio(b,d,-19,'la radio');publico(b,b+.5,-22,2);mal(b+.3,-12,'perdió');golpe(b+.3,-11);corte(d,.2,12,-22);vacio(d,C('c')-.05,-25,(33,40,45));gemido(d+.3,-17,-.1,.8,'papá llora',2);gotas(d+.5,4,-16,-.1,.35);triste(d+.9,1.,-20)
# 3 no llores, papa
e=pal('Yo voy a ganar')-.12;corte(C('c'),.2,14,-22);patita(C('c')+.2,-15,.2,2,'le toma la mano');pop(C('c')+.3,-15,1.1,'no llores');acorde(C('c')+.4,max(.8,e-C('c')-.4),-20,(57,60,64),14,1800);corte(e,-.2,16,-22);latidos(e+.05,C('d'),.7,-11,'su promesa');brilla(e+.3,-15,.2,'la copa');acorde(e+.1,C('d')-e-.15,-17,(60,64,67,72),17,2500)
# 4 ocho años despues lo gano; su papa volvio a llorar, de alegria
f=pal('lo ganó.')-.12;g=pal('volvió a llorar.')-.3;h=pal('de alegría.')-.15;corte(C('d'),.2,20,-20);corredores(C('d'),f-.05,-16,'corre y crece',-.4,.4,.17);sube_num(C('d')+.05,f-.05,8,-17,'ocho años');sube(C('d')+.1,f-C('d')-.12,-18,260,2000,20,0);corte(f,-.2,22,-18);golpe(f+.04,-8,nombre='¡campeón!');publico(f,g,-12,3,'¡goool!');alegre(f+.15,-13);corte(g,.2,24,-21);radio(g,h,-25,'');gotas(g+.3,3,-17,-.1,.3,'llora');publico(h,C('e'),-20,4);acorde(h,max(.8,C('e')-h-.05),-14,(60,64,67,72,76),25,3000);risas(h+.2,-14,'de alegría')
# 5 tu tambien viste llorar a alguien en tu casa
k=pal('te prometiste algo…')-.15;corte(C('e'),.2,34,-22);noche(C('e'),k,-31,6);madera(C('e')+.25,-17,-.2,.7,'la puerta');gemido(C('e')+.7,-20,.3,1.2,'llora bajito',2);triste(C('e')+1.2,.9,-22);corte(k,-.2,36,-22);latidos(k+.1,C('f'),.72,-11,'tu promesa');pop(k+.25,-17,.9)
# 6 todavia no lo logras, pero por eso te levantas
m=pal('por eso')-.2;corte(C('f'),.2,44,-22);lluvia11(C('f'),m,-19,4);mal(pal('no lo logras…')-.05,-16,'todavía no');corte(m,-.2,46,-20);w=C('g')-m;sube(m+.05,w*.5,-15,220,1900,47,0,'se levanta');golpe(m+w*.52,-11);acorde(m+w*.35,w*.62,-13,(55,60,64,67,72,76),48,3000);brilla(m+w*.65,-15)
# 7 a esa persona
u=pal('esa persona…');z=pal('no te rindes.');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(pal('por la que')+.05,-15);lat(z-.1,-12);lat(z+.5,-13)
redoble()
if __name__=='__main__':mezclar()
