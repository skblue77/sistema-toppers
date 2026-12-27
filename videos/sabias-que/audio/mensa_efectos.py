"""Efectos y mezcla de CIEN MIL MILLONES (corto de 30 s).  python mensa_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
A1,A2,A3,A4=PARTES(.2,.44,.66,.88)     # las mismas partes que motor/mensa.js
# 1 la Tierra manda mensajes por los dos telefonos; el numero crece de tres en tres ceros
z=pal('cien mil')-.12;m=pal('de mensajes.')-.1;S1=cor('b')
golpe(0,-14,nombre='arranque');vacio(0,z,-27,nombre='la noche del 31');pop(.03,-14,.7,'31 de diciembre')
for i in range(int((z-.3)/.24)):pop(.28+.24*i,-18-2*(i%3),.85+.12*((i*5)%7),'salen mensajes' if i==0 else '')
notif(.55,-18,-.5,0,'mensajito');notif(.55+(z-.55)*.55,-18,.5,1)
corte(z,.2,3,-20)
for i in range(4):golpe(z+.23*i,-17+1.4*i,nombre='más ceros' if i==0 else '',f=92+12*i);camp(z+.23*i,(72,76,79,84)[i],-19+i,.1*(-1)**i,.7)
for i in range(int((S1-z-1.)/.095)):pop(z+.95+.095*i,-22-2*((i*3)%4),.8+.1*((i*7)%9),'llueven mensajes' if i==0 else '')
madera(m,-13,0,.8,'DE MENSAJES',3);gente22(m,S1,-22,'¡uuuy!',2)
# 2 mama, el jefe... y el del gas
g=pal('hasta')-.14;b1=pal('mamá')-.05;b2=pal('jefe')-.05;b3=pal('Feliz año…')-.05
corte(S1,.2,8,-21);amb('q_ciudad',S1,g,-31,200,5000,0,'tarde en casa')
for i,b in enumerate((b1,b2,b3)):
    teclas(b-.42,4,-18,.09,'escribe' if i==0 else '');pop(b,-12,(1.15,.8,1.)[i],('mamá','jefe','¿quién sigue?')[i]);notif(b+.2,-17,.3,i%2)
alegre(b1+.32,-20);mal(b2+.34,-22,'el jefe, serio')
corte(g,-.2,10,-21);campo(g,cor('c'),-26);clon(g+.03,-15,.8,.4,'el tanque de gas');notif(g+.09,-13,-.4,1,'le llega el mensaje');gas13(g+.2,g+.62,-24,'gas');pop(g+.42,-12,.7,'¿y este quién es?');tono(g+.62,.34,300,430,-19,.3,'¿eh?')
# 3 en negro
arranque_negro()
# 4 sin voz: 3, 2, 1 mirando el telefono; escribiendo... nada; el mensaje de la abuela; el abrazo
w=A1-S4;corte(S4,.2,20,-21);gente22(S4,A1,-20,'la familia cuenta',4);[(golpe(S4+w/3*i,-12,nombre='3, 2, 1' if i==0 else '',f=100+14*i),camp(S4+w/3*i,76+2*i,-15,0,.5)) for i in range(3)];triste(S4+w*.55,.6,-20)
w=A2-A1;q1=A1+w*.2;q2=A1+w*.66;corte(A1,-.2,22,-22);noche(A1,A2,-26,4);pop(q1+.03,-12,.9,'escribiendo…');[pop(t,-19,1.1+.15*(i%3)) for i,t in enumerate(np.arange(q1+.16,q2-.05,.115))];lat(q1+.12,-11,'¿será?')
if q2-q1>.62:lat(q1+.62,-11)
mal(q2+.02,-13,'nada');triste(q2+.08,A2-q2-.05,-16)
w=A3-A2;corte(A2,.2,24,-21);fiesta22(A2,A3,-25,'cohetes afuera',3,1.5);notif(A2+.12,-10,0,1,'mensaje de la abuela');roce(A2+.12,.22,-18,180,900,-.3,3,'vibra');lat(A2+w*.38,-12);acorde(A2+w*.38,w*.62,-15,(57,60,64,69),43,2400);brilla(A2+w*.45,-18,.2,'ella estaba al lado')
w=A4-A3;corte(A3,-.2,28,-20);fiesta22(A3,A4,-19,'cohetes de medianoche',6,2.);gente22(A3,A4,-20,'¡feliz año!',7);pop(A3+.2,-12,.8,'el que sí llegó');abrazo(A3+w*.18,-13,'abrazo');acorde(A3+.05,w*.95,-13,(60,64,67,72,76),29,2800);amores(A3+w*.35,4,-19)
corte(A4,.2,34,-20);fiesta22(A4,CORTE,-23,'cohetes a lo lejos',8,1.6);pop(A4+.12,-13,1.1,'el mensaje con cara');lat(A4+.5,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar(sube=cor('c'))
