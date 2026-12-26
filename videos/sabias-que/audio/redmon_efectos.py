"""Efectos y mezcla de DEREK REDMOND.  python redmon_efectos.py carpeta_con_musica_y_voz salida"""
from tanda16 import *
C=lambda k:cor(k)
# 1 un papa se metio a la pista
a=pal('un papá')-.12;b=pal('para ayudar')-.12;w=b-a;golpe(0,-13,nombre='arranque');publico(0,a,-20,1,'estadio');corredores(.05,a-.05,-14,'la carrera');corte(a,.2,3,-20);publico(a,C('b'),-21,2);aire(a+w*.4,.5,-15,300,2000,0,4,'brinca la valla');golpe(a+w*.62,-11,nombre='su papá');silbato(a+w*.7,.3,-22,.4,'');corte(b,-.2,5,-20);roce(b+.1,.3,-15,300,2200,0,8,'lo sostiene');lat(b+.4,-12)
# 2 era Derek Redmond; se lastimo y se cayo
q=pal('Se lastimó la pierna,')-.12;d=pal('se cayó.')-.12;corte(C('b'),.2,8,-20);publico(C('b'),q,-20,3);corredores(C('b')+.05,q-.05,-13,'corre');corte(q,-.2,10,-20);crac13(q+.06,-12,0,'se lastima',3,3);golpe(q+.08,-10);tono(q+.15,.5,520,240,-16,.3);corte(d,.2,12,-20);golpe(d+.12,-8,nombre='se cae');roce(d+.12,.35,-14,200,2400,0,6);publico(d,C('c'),-19,4,'¡oh!')
# 3 los demas siguieron; el siguio en un pie
s=pal('se levantó,')-.12;corte(C('c'),.2,14,-20);corredores(C('c')+.05,s-.05,-16,'se alejan',.1,.7);vacio(C('c'),s,-26);corte(s,-.2,16,-20);[guantazo(s+.12+.52*i,-12,-.2+.1*i,'en un pie' if i==0 else '') for i in range(max(2,int((C('d')-s-.2)/.52)))];publico(s,C('d'),-22,5);respi(s+.4,-17,0,.7)
# 4 su papa bajo, lo abrazo y llegaron juntos
b1=pal('lo abrazó.')-.12;b2=pal('llegaron juntos.')-.12;corte(C('d'),.2,20,-20);publico(C('d'),b1,-22,6);pasos(C('d')+.05,b1-.05,.13,-13,.1,.1,'baja las gradas');corte(b1,-.2,22,-20);abrazo(b1+.15,-13);lat(b1+.5,-10);corte(b2,.2,24,-20);aplausos(b2,C('e')-.02,-13,'todo el estadio de pie',3,95);publico(b2,C('e')-.02,-17,7);acorde(b2+.1,C('e')-b2-.15,-15,(60,64,67,72,76),29,2900)
# 5 tu tambien te has caido
j1=pal('En la escuela.')-.12;j2=pal('En el trabajo.')-.12;j3=pal('En la vida.')-.12;w=j1-C('e');corte(C('e'),.2,34,-21);pasos(C('e')+.05,C('e')+w*.5,.2,-16,-.3,.1);golpe(C('e')+w*.52,-10,nombre='se cae');roce(C('e')+w*.52,.3,-15,200,2400,0,6);corte(j1,-.2,36,-21);hoja(j1+.12,-13,0,'la nota');mal(j1+.35,-18);corte(j2,.2,38,-21);clon(j2+.12,-14,.7,.4,'la puerta');pasos(j2+.3,j3-.05,.27,-18,.2,-.2);corte(j3,-.2,40,-21);lluvia11(j3,C('f'),-21,1.);triste(j3+.15,.9,-20)
# 6 importa quien camina contigo
k=pal('importa',1)-.12;corte(C('f'),.2,44,-20);publico(C('f'),k,-24,8,'el podio');fila([C('f')+.2+.18*i for i in range(3)],(67,72,76),-17);corte(k,-.2,46,-20);campo(k,C('g'),-30,.7);pasos(k+.05,C('g')-.1,.36,-16,-.1,.1,'caminan juntos');acorde(k+.1,C('g')-k-.15,-16,(57,60,64,69,72),45,2700);lat(k+.35*(C('g')-k),-11)
# 7 a esa persona
u=pal('esa persona…');j=pal('por ti.');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(pal('que bajó')+.1,-15);lat(j-.6,-12);lat(j+.0,-13)
redoble()
if __name__=='__main__':mezclar()
