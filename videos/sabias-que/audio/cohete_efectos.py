"""Efectos y mezcla de EL GOLPE LLEGA DESPUES (corto de 30 s).  python cohete_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
A1,A2,A3,A4=PARTES(.2,.4,.66,.88)     # las mismas partes que motor/cohete.js
TL=pal('primero')+.25;TB=pal('y el ruido')+.55;T1=min(pal('los cohetes')+.05,TL-1);S1=cor('b')   # la luz, el golpe y el despegue: iguales que en el dibujo
# 1 el cohete despega; en TL se ve la luz SIN ruido; en TB llega el golpe
golpe(0,-16,nombre='arranque');noche(0,S1,-24,1,'la azotea');gas13(.05,T1,-27,'la mecha',3,3500,10000);pop(.12,-15,1.1,'el cohete sonríe');pop(.4,-16,.9);toque(T1-.28,-15,.2,.8,'tiembla',4);toque(T1-.14,-14,.2,.9,'',5)
sube_coh(TL,-13,.2,1,TL-T1);roce(T1,.35,-15,300,3500,.2,6,'despega')
brilla(TL,-22,.2,'la luz, sin ruido');lat(TL+(TB-TL)*.32,-19,'silencio')
if TB-TL>1.5:lat(TL+(TB-TL)*.64,-18)
pop(pal('y el ruido')-.04,-15,.8,'¿y el ruido?');aire(TB,.4,-20,200,1400,-.2,3,'viene el golpe')
revienta(TB,-8,.1,.9,'el golpe',2);golpe(TB,-10,nombre='¡BUM!',f=120);revienta(TB+.34,-19,-.5,.7,'rebota en los edificios',5,0);aire(TB+.18,.3,-17,500,2600,-.5,7,'le vuela el gorro')
# 2 a un kilometro: se ve; corren los tres segundos; llega
z=pal('el golpe')-.1;w=pal('alcanzarte.')+.2;rr=pal('Si revienta')+.38;k=pal('a un')-.08
corte(S1,.2,8,-21);viento10(S1,cor('c'),-25,4,'el campo');noche(S1,cor('c'),-27,3);sube_coh(rr,-26,.6,3,.5);brilla(rr,-23,.6,'revienta lejos');roce(k,.3,-17,600,2800,0,5,'la medida');golpe(k+.28,-14,nombre='1 kilómetro')
brilla(z,-21,.6,'otra luz');aire(z+(w-z)*.8,(w-z)*.95,-19,160,900,.2,9,'el sonido viaja')
for i in range(3):t=z+(w-z)*i/2.99;tictac(t,t+.08,.5,-12,-.2,'1, 2, 3' if i==0 else '');camp(t,(72,76,79)[i],-13,-.2,.6)
revienta(w,-11,.3,.8,'y te alcanza',7);golpe(w,-12,f=110)
# 3 en negro
arranque_negro()
# 4 sin voz: dia 1, se va; dia 7, ni me dolio; dia 30, su cereal: el golpe; alguien se sienta a su lado
v=A1-S4;corte(S4,.2,20,-21);campo(S4,A1,-25);A(B('q_puerta',a=0,b=.7),S4+.04,-16,.4,small=-12,name='la puerta');pasos(S4+.15,A1,.3,-14,.2,.6,'se va',3);roce(S4+.15,v-.2,-22,200,1100,.4,4,'la maleta');pop(S4+.08,-14,.9,'día 1');pop(S4+.28,-12,1.1,'«estoy bien»')
v=A2-A1;corte(A1,-.2,22,-21);baile(A1+.02,A2,128,-15,'la fiesta');gente22(A1,A2,-20,'¡eeeh!',5);pop(A1+.08,-14,1.,'día 7');pop(A1+.24,-11,1.2,'«ni me dolió»')
v=A3-A2;q=A2+v*.42;corte(A2,.2,24,-22);zumbe(A2,q,-30,118,'el súper');pop(A2+.08,-14,.8,'día 30');bip(A2+.24,-16,.4,'la caja');toque(A2+v*.26,-17,.3,.7,'agarra la caja de cereal',8)
revienta(q,-7,0,.75,'el golpe',9);golpe(q,-9,nombre='¡BUM!',f=120);lat(q+.42,-11);triste(q+.3,A3-q-.32,-16);gotas(q+.34,3,-17,.1,.2,'lágrimas')
v=A4-A3;corte(A3,-.2,28,-21);fiesta22(A3,A4,-24,'cohetes a lo lejos',6,1.6);pasos(A3+.02,A3+v*.38,.19,-15,.7,.2,'alguien llega',9);madera(A3+v*.42,-13,.2,.8,'se sienta a su lado',6);pop(A3+v*.42,-13,.8,'aquí estoy');abrazo(A3+v*.5,-14,'lo abraza');acorde(A3+v*.4,v*.6,-13,(60,64,67,72,76),29,2700)
corte(A4,.2,34,-20);fiesta22(A4,CORTE,-23,'cohetes',8,1.6);gas13(A4+.1,CORTE-.1,-25,'la mecha encendida',5,3500,10000);lat(A4+.45,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar(sube=cor('c'))
