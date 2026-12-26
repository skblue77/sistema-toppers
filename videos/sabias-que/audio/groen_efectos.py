"""Efectos y mezcla de EL TIBURÓN DE GROENLANDIA.  python groen_efectos.py carpeta_con_musica_y_voz salida"""
from tanda18 import *
C=lambda k:cor(k)
# 1 puede vivir cuatrocientos años
a=pal('que puede vivir')-.12;golpe(0,-15,nombre='arranque');fondo_mar(0,C('b'),-25,1,'bajo el hielo');ballena(.4,-19,-.3,.7,'el fondo');bur(.3,-17,.3,.1,.8);corte(a,.2,3,-20);sube_num(a+.05,a+.05+max(.8,(C('b')-a)*.75),22,-16,'400 años');alegre(C('b')-.75,-16);[camp(C('b')-.7+.09*i,88+i,-19,.2*(-1)**i,.5) for i in range(3)]
# 2 de Groenlandia, despacio, en lo mas frio
b=pal('Nada despacio…')-.12;d=pal('en lo más frío')-.05;corte(C('b'),.2,8,-21);viento10(C('b'),b,-21,2,'hielo y viento');olas(C('b'),b,-26,2);crac13(C('b')+.5,-14,.3,'el hielo',1);corte(b,-.2,10,-21);fondo_mar(b,C('c'),-26,3);viaja(b+.05,max(.8,C('c')-b-.2),-18,180,320,-.4,.4,'nada despacio');[aire(b+.2+.8*i,.3,-19,900,3200,.3,i,'peces con prisa' if i==0 else '') for i in range(2)];congela(d,-16,.4,'frío')
# 3 un centimetro al año; hijos a los 150
e=pal('Y tiene hijos…')-.12;f=pal('como')-.1;corte(C('c'),.2,14,-21);fondo_mar(C('c'),C('d'),-27,4);crece(C('c')+.4,max(.6,e-C('c')-.6),-15,0,'crece un centímetro');[tic(C('c')+.4+.14*i,-15,1.2,.2) for i in range(max(3,int((e-C('c')-.6)/.14)))];corte(e,-.2,16,-20);amores(e+.2,4,-18,76,'familia');bur(f,-15,.4,.1,.8,'');jiji(f+.15,-17,.4,'tiburoncitos',1.2);jiji(f+.5,-19,.5,'',1.35)
# 4 nadie le dice que va tarde
g=pal('que va tarde.')-.1;corte(C('d'),.2,20,-21);fondo_mar(C('d'),C('e'),-26,5);tictac(C('d')+.2,g,.3,-14);mal(g+.05,-14,'¡no!');bur(g+.4,-17)
# 5 a ti si
k1=pal('te casaste?')-.35;k2=pal('terminaste?')-.35;k3=pal('tienes casa?')-.35;corte(C('e'),.2,34,-21);loza(C('e')+.15,-14,-.2,'la mesa familiar',1);loza(C('e')+.4,-16,.3,'',3)
for i,t in enumerate((k1,k2,k3)):corte(t,.2*(-1)**i,36+i,-20);pop(t+.08,-12,1.-.12*i,'preguntas' if i==0 else '');golpe(t+.08,-13);camp(t+.25,(91,88,84)[i],-17,.3,.6)
triste(k3+.6,.8,-20)
# 6 no vas tarde, vas a tu paso
h=pal('vas a tu paso.')-.15;corte(C('f'),.2,44,-21);corredores(C('f'),h-.05,-18,'los demás corren',0,.8,.15);respi(C('f')+.4,-17,-.2,.6);corte(h,-.2,46,-21);campo(h,C('g'),-26,.6);pasos(h+.1,C('g')-.1,.42,-12,-.2,.1,'a tu paso');acorde(h+.05,C('g')-h-.1,-14,(60,64,67,72,76),47,2900);pio(h+.5,-18,.4);brilla(h+.7,-16,.3)
# 7 a esa persona
u=pal('esa persona…');z=pal('quedando atrás.');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(pal('que siente que')+.05,-15);lat(z-.1,-12);lat(z+.5,-13)
redoble()
if __name__=='__main__':mezclar()
