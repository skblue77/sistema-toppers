"""Efectos y mezcla de UN SEGUNDO TARDE (corto de 30 s).  python segun_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
A1,A2,A3,A4=PARTES(.21,.40,.65,.88)     # las mismas partes que motor/segun.js
# 1 la cuenta atras: 3, 2, 1... y el reloj pide un segundito
z=pal('que llegó')-.12;w=pal('un segundo')-.1;d3=(z-.05)/3
golpe(0,-14,nombre='arranque');gente22(0,z,-21,'la gente cuenta',1);tictac(.05,z,.5,-19,0,'el reloj de la plaza');[(golpe(.05+d3*i,-13,nombre='3, 2, 1' if i==0 else '',f=100+14*i),camp(.05+d3*i,76+2*i,-15,0,.5)) for i in range(3)]
frena(z,.38,-15,0,'¡alto!');pop(z+.14,-13,.8,'¡un segundito!');tic(z+.62,-17,.8);golpe(w,-11,nombre='+1 SEGUNDO');camp(w+.04,88,-14,.1,.8);[tic(w+.5+.5*i,-19,.8+.1*i,.2*(-1)**i) for i in range(max(0,int((cor('b')-w-.5)/.5)))]
# 2 el ultimo minuto: 58, 59, 60
x=pal('61')-.12;a=cor('b')+.48*(x-cor('b'));y=pal('Era para')-.14;corte(cor('b'),-.2,8,-21);zumbe(cor('b'),y,-26,92,'el cuarto de los relojes');contador(cor('b')+.1,y,-29,7,'las máquinas',2);pip(cor('b')+.12,-15,.11,980,'23:59:58');pip(a,-15,.11,980,'23:59:59');pip(x,-11,.34,1480,'23:59:60');golpe(x,-10,nombre='61 segundos');brilla(x+.05,-15,.2,'el segundo de más');pop(x+.22,-15,.9,'¿60?')
# la Tierra llega con la lengua de fuera
m=pal('que venía')-.14;corte(y,.2,12,-21);vacio(y,cor('c'),-26,nombre='el espacio');pasos(y+.05,m,.45,-13,-.6,-.1,'la Tierra trota',3);respi(y+.35,-16,-.4,.6,'viene jadeando');respi(y+1.15,-16,-.3,.6);pop(pal('esperar a la')-.04,-14,1.1,'tranquila, te espero')
corte(m,-.2,14,-22);pasos(m+.05,cor('c')-.1,.63,-12,-.1,.1,'cada vez más lenta',6);respi(m+.3,-14,0,.8,'uf');golpe(pal('más lenta')-.1,-13,nombre='MÁS LENTA');viaja14(m+.25,cor('c')-m-.35,-17,-.8,.7,4,'la rebasa un caracol');timbre(m+.75,-18,-.2,'con permiso')
# 3 en negro
arranque_negro()
# 4 sin voz: todos van adelante; corre; el reloj se detiene y le da la mano; llega
v=A1-S4;corte(S4,.2,20,-21);campo(S4,A1,-27);[camp(S4+.12+.2*i,(79,84,81,88)[i%4],-17,.2,.9,'campanas de boda' if i==0 else '') for i in range(4)];avion15(S4+.1,A1,-22,-.2,.8,'alguien viaja');pop(S4+.2,-14,.7,'voy tarde');triste(S4+v*.45,.8,-17)
v=A2-A1;corte(A1,-.2,22,-20);corredores(A1+.03,A2,-13,'corre',-.2,.2,.17);viento10(A1,A2,-21,5,'corre contra el tiempo');tictac(A1,A2,.17,-17,.1,'el tiempo encima');[aire(A1+v*q,.3,-16,500,2800,p,30+i,'pasan los letreros' if i==0 else '') for i,(q,p) in enumerate(((.12,-.4),(.45,.3),(.78,-.3)))]
v=A3-A2;frena(A2,.3,-15,.1,'todo se detiene');corte(A2,.2,24,-22);respi(A2+v*.06,-15,-.4,.6,'le falta el aire');pop(A2+v*.3,-14,1.1,'te espero');abrazo(A2+v*.46,-16,'le da la mano');acorde(A2+v*.46,v*.54,-15,(57,60,64,69),43,2300);brilla(A2+v*.6,-17,.1,'el segundo que esperó')
v=A4-A3;corte(A3,-.2,28,-20);pasos(A3,A3+v*.32,.17,-14,-.6,0,'llega corriendo',9);rompe(A3+v*.31,-13,0,'rompe la cinta');gente22(A3+v*.28,A4,-17,'¡llegaste!',4);aplausos(A3+v*.3,A4,-21,'lo reciben',3);abrazo(A3+v*.4,-13,'abrazo');acorde(A3+v*.3,v*.7,-13,(60,64,67,72,76),29,2900);amores(A3+v*.55,4,-19)
corte(A4,.2,34,-20);fiesta22(A4,CORTE,-21,'cohetes en la plaza',5,2.);tictac(A4+.05,CORTE,.25,-14,0,'el reloj ya no sonríe');lat(A4+.45,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar(sube=cor('c'))
