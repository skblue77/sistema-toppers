"""Efectos y mezcla de CARROLL (el crater que vieron los cuatro de Artemis II).  python carro_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
C=cor
# 1 el abrazo en silencio; el otro lado de la luna
a=pal('del otro lado')-.14;s=pal('en silencio')
vacio(0,a,-26,(43,50,55),'dentro de la nave');nave15(0,a,-30,'ventiladores');golpe(0,-15,nombre='arranque');roce(.15,.5,-19,300,2200,-.3,1,'se acercan');roce(.5,.5,-20,300,2200,.3,2);abrazo(pal('se abrazaron')-.05,-15);lat(s-.1,-14,'un corazón');camp(s+.2,83,-22,.3,1.2,'lágrimas que flotan');camp(s+.55,86,-24,-.3,1.2)
corte(a,.2,3,-22);vacio(a,C('b'),-23,(36,43,48),'el lado oculto');radio(a+.05,a+.8,-27,'la radio se pierde');viaja14(a+.2,C('b')-a-.3,-23,-.7,.7,3,'pasa la nave');pip(a+1.0,-26,.08,1200,'',.4)
# 2 el despegue; el crater sin nombre
b=pal('Y vieron')-.14;c_=pal('un cráter')-.05;d=pal('que no tenía nombre')-.05
corte(C('b'),-.2,8,-20);temblor13(C('b'),b+.05,-10,'despega el cohete');trueno13(C('b')+.02,-12,'encienden los motores');sube(C('b')+.2,b-C('b')-.2,-17,160,900,9,0);golpe(pal('Artemis')-.1,-12,nombre='ARTEMIS II')
corte(b,.2,10,-22);nave15(b,C('c'),-29,'ventiladores');vacio(b,C('c'),-29,(45,52,57));roce(c_-.05,.35,-18,300,2400,.3,4,'la mano señala');toque(c_+.3,-16,.1,.9,'ahí');brilla(c_+.45,-21,0,'el cráter');pop(d,-14,.8,'sin nombre');tono(d+.12,.5,392,440,-24,.2,'¿?')
# 3 el nombre; la foto; la luz que se va
w=pal('Carroll')-.10;e=pal('Como la esposa')+.12;f=pal('que había muerto')-.14
corte(C('c'),-.2,14,-22);vacio(C('c'),e,-27,(48,55,60));[camp(w-.6+.12*i,[67,71,74,76,79,83,86][i],-17,-.6+.2*i,.8,'se escribe con luz' if i==0 else '') for i in range(7)];roce(w-.6,.72,-22,2500,9000,0,7);acorde(w+.12,e-w+.2,-15,(55,62,67,71),16,2600,'CARROLL');brilla(w+.16,-17,.2)
corte(e,.2,16,-23);acorde(e,f-e,-23,(60,64,67),17,1800,'la foto');hoja(e+.12,-19,.3,'la foto flota');lat(e+.7,-15)
corte(f,-.2,18,-23);vacio(f,C('d'),-25,(41,48,53),'silencio');gz=(C('d')-f);[camp(f+.25*gz+.13*i,[91,88,86,83,86,81,79,83,79,76,74,71][i],-22+.4*i,-.4+.07*i,1.1,'se vuelve luz' if i==0 else '') for i in range(12)];acorde(f+.55*gz,.5*gz,-16,(55,59,62,67),19,2300,'el cráter se enciende')
# 4 el punto brillante; las nubes se abren
g=pal('un punto brillante')-.08;h=pal('Y que a veces')-.14;i_=pal('se puede ver')-.25
corte(C('d'),.2,20,-22);respi(C('d')+.1,-20,0,1.,'respira');lat(C('d')+.3,-15);brilla(g,-13,-.1,'el punto brillante');camp(g+.05,88,-15,-.1,1.3);[lat(g+.75*k+.35,-16) for k in range(1)];gotas(g+.5,1,-20,-.3,.2,'una lágrima')
corte(h,-.2,22,-22);noche(h,C('e'),-29,3,'noche en la Tierra');viento10(h,i_+.3,-22,4,'se van las nubes');brilla(i_+.15,-15,-.2,'ahí está');[camp(i_+.2+.7*k,86,-20,-.3,1.,'late' if k==0 else '') for k in range(3)]
# 5 las dos hijas
j=pal('ya saben')-.1;k=pal('para dónde mirar')-.16;corte(C('e'),.2,30,-22);noche(C('e'),k,-31,5,'el techo');roce(C('e')+.2,.3,-20,300,2200,-.2,8,'la cobija');toque(j+.1,-18,.2,1.1,'señala')
corte(k,-.2,32,-23);acorde(k+.05,C('f')-k,-15,(60,64,67,71,74),33,2700,'la luz en sus caras');brilla(k+.35,-17,-.3);brilla(k+.55,-18,.3)
# 6 la silla vacia; el techo
l=pal('no la pierdes')-.05;m=pal('Solo cambia')-.14;n=pal('el lugar donde')-.05;corte(C('f'),.2,40,-22);tictac(C('f')+.1,l,.55,-20,.3,'la casa callada');toque(C('f')+.35,-20,.2,.7,'la taza');acorde(l,m-l,-16,(57,60,64,69),41,2400,'la silla se llena de luz');[camp(l+.1+.14*q,[76,79,83,86][q],-19,-.4,.9) for q in range(4)]
corte(m,-.2,42,-22);[madera(m+.2+.17*q,-15,.4-.05*q,.8+.05*q,'sube la escalera' if q==0 else '',q) for q in range(max(3,int((n+.45-m-.2)/.17)))];noche(m+.5,C('g'),-31,6);golpe(n+.6,-15,nombre='llega al techo');brilla(n+.75,-15,-.4,'ahí la encuentra');acorde(n+.7,C('g')-n-.6,-15,(60,64,67,72,76),44,2800)
# 7 a esa persona
u=pal('a esa persona…');r=pal('que todavía')-.14;v=pal('le habla al cielo')-.08;corte(C('g'),0,56,-22);envia(u+.18,max(r,u+.6));corte(r,.2,58,-22);noche(r,CORTE-.5,-31,9,'la ventana de noche');pop(r+.36,-15,.9,'hoy pensé en ti');[camp(v+.05+.2*q,[79,83,86,88][q],-19,.3-.2*q,.8,'corazones al cielo' if q==0 else '') for q in range(4)];brilla(v+.6,-15,-.5,'le contesta');lat(v+.75,-12)
redoble()
if __name__=='__main__':mezclar(sube=C('f')-.2)
