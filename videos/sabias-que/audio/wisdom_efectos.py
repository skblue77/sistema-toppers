"""Efectos y mezcla de EL AVE MÁS VIEJA.  python wisdom_efectos.py carpeta_con_musica_y_voz salida"""
from tanda19 import *
C=lambda k:cor(k)
# 1 volvio a encontrar pareja
a=pal('volvió a encontrar')-.12;golpe(0,-15,nombre='arranque');olas(0,C('b'),-24,1,'la isla');gaviota(.25,-13,-.3,'gaviotas');aletazo(.5,-15,.2,'aletea');gaviota(1.6,-19,.4,'');corte(a,.2,3,-21);pasos(a+.05,a+.7,.16,-15,.7,.2,'llega otro');amores(a+.5,5,-15,76,'pareja');alegre(pal('pareja?')-.1,-16)
# 2 se llama Wisdom, mas de 70
b=pal('y tiene')-.12;corte(C('b'),-.2,8,-21);viento10(C('b'),b,-21,2,'vuela');[aletazo(C('b')+.2+.55*i,-14,.2*(-1)**i,'',i) for i in range(max(2,int((b-C('b')-.3)/.55)))];corte(b,.2,10,-21);olas(b,C('c'),-26,3);sube_num(b+.05,b+max(.8,(C('c')-b)*.7),23,-15,'más de 70 años');brilla(C('c')-.7,-15,.3)
# 3 volvia a su isla, con el mismo
d=pal('a encontrarse')-.12;corte(C('c'),.2,14,-21);olas(C('c'),d,-22,4,'el mar');viento10(C('c'),d,-23,3);[aletazo(C('c')+.15+.5*i,-14,-.4+.15*i,'vuelve' if i==0 else '',i) for i in range(max(2,int((d-C('c')-.2)/.5)))];corte(d,-.2,16,-21);amores(d+.2,5,-15,76,'con el mismo');acorde(d+.05,C('d')-d-.1,-15,(60,64,67,72,76),42,2700)
# 4 el ya no llego
e=pal('Y al otro,')-.12;corte(C('d'),.2,20,-22);olas(C('d'),e,-23,5);viento10(C('d')+.4,e,-22,6,'espera');golpe(pal('él ya no llegó.')-.05,-13,nombre='no llegó');triste(pal('él ya no llegó.')+.3,.8,-19);corte(e,-.2,22,-22);lluvia11(e,C('e'),-19,3);golpe(pal('tampoco.')-.05,-13);triste(pal('tampoco.')+.2,.8,-19)
# 5 siguio volviendo; conocio a otro; un huevo
f=pal('Y un día,')-.12;g=pal('y puso un huevo.')-.12;corte(C('e'),.2,34,-21);olas(C('e'),C('f'),-25,7);[aletazo(C('e')+.1+.35*i,-13,.6-.3*i,'vuelve otra vez' if i==0 else '',i) for i in range(3)];corte(f,-.2,36,-21);pasos(f+.1,f+.9,.15,-14,.7,.2,'llega otro');brilla(pal('conoció a otro…')+.1,-14,.1,'una flor');amores(pal('conoció a otro…')+.2,4,-16,76);corte(g,.2,38,-21);pop(pal('puso un huevo.')-.05,-10,.9,'¡un huevo!');alegre(pal('puso un huevo.')+.1,-14);acorde(g+.05,C('f')-g-.1,-16,(60,64,67,72,76),46,2700)
# 6 te falta el que sigue
h=pal('Te falta el que sigue.')-.15;corte(C('f'),.2,44,-22);noche(C('f'),h,-27,5);triste(C('f')+.3,.8,-19);mal(pal('el amor.')-.05,-14,'¡no!');corte(h,-.2,46,-21);pasos(h+.05,h+.75,.16,-13,.8,.2,'llega');acorde(h+.05,C('g')-h-.1,-14,(60,64,67,72,76),48,2900);amores(h+.6,5,-16,78)
# 7 a esa persona
u=pal('a esa persona…');z=pal('que ya no quiere a nadie.');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(pal('que jura')+.05,-15);lat(z-.1,-12);lat(z+.7,-13)
redoble()
if __name__=='__main__':mezclar()
