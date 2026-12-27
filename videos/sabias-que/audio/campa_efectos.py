"""Efectos y mezcla de LA 108 (las campanadas de fin de ano en Japon).  python campa_efectos.py carpeta_con_musica_y_voz salida
Los campanazos caen donde la viga (o el mazo) toca la campana en motor/campa.js: G1, GL, GE, G4 y GN son las mismas horas."""
from tanda22 import *
C=lambda k:cor(k)
S1b=pal('Y no es')-.14;S1c=pal('Cada golpe')-.14;S2b=pal('Una por una')-.14;S3b=pal('Y guardan')-.14;S4b=pal('que no pudiste')-.14;S5b=pal('Y la que')-.14
G1=[.5,S1b-.55];GL=[S1c+.55];GE=[pal('El enojo')+.12,pal('El orgullo')+.12,pal('La envidia')+.12];G4=[q for q in(C('d')+.25,C('d')+.8,C('d')+1.35,C('d')+1.9) if q<S3b];GN=[pal('para el nuevo')+.05]
def cuerda22(t,s=0,g=-22):roce(t-.45,.42,g,300,1500,.4,40+s,'la viga se columpia' if s==0 else '')
# 1 la campana va a sonar 108 veces; no es para dar la hora
viento10(0,S1b,-25,1,'noche de nieve');[(cuerda22(q,i),campana22(q,[-8,-11][i],-.3,'campanazo' if i==0 else '')) for i,q in enumerate(G1)];golpe(pal('108')-.08,-14,nombre='108')
w=pal('dar la hora')-.1;corte(S1b,.2,3,-22);tictac(S1b+.1,C('b')-.1,.5,-15,.1,'el reloj');pop(S1b+.27,-14,.9,'¿ya son las doce?');mal(w+.04,-13,'no es para eso')
# 2 la ultima noche, en Japon; cada golpe suelta algo
corte(C('b'),-.2,8,-21);viento10(C('b'),S1c,-26,2,'el patio del templo');publico(C('b')+.1,S1c,-27,3,'la gente espera');pasos(C('b')+.15,S1c-.2,.42,-18,-.5,.4,'pasos en la nieve',2);campana22(C('b')+.6,-17,.1,'la campana, lejos',1.12,3.2);pop(pal('en Japón')-.05,-15,1.1,'Japón')
corte(S1c,.2,10,-22);roce(GL[0]-.3,.28,-19,500,2600,-.4,12,'levanta el mazo');campana22(GL[0],-10,-.45,'cada golpe',1.05,3.4);sube(GL[0]+.12,1.,-18,300,1500,4,.3,'se le sale lo que duele');pop(pal('soltar algo')-.05,-15,.9,'soltar');lat(pal('que te hace')+.05,-13,'duele')
# 3 el enojo, el orgullo, la envidia; una por una
corte(C('c'),-.2,14,-21);[(campana22(q,-12,[-.4,0,.4][i],'una' if i==0 else '',[1.,1.06,1.12][i],1.9),pop(q+.06,-12,.7+.12*i,'revienta el globo' if i==0 else ''),roce(q+.08,.16,-16,1500,7000,[-.4,0,.4][i],20+i),camp(q+.42,76+3*i,-16,[-.4,0,.4][i],.5,'listo' if i==0 else '')) for i,q in enumerate(GE)]
corte(S2b,.2,16,-21);viento10(S2b,C('d'),-22,6,'se va para arriba');[pop(S2b+.15+.21*i,-17-.2*i,.8+.06*(i%6),'uno por uno' if i==0 else '') for i in range(int((C('d')-S2b-.4)/.21))];x=pal('quedar liviano')-.1;acorde(x,C('d')-x-.1,-15,(60,64,67,72,76),40,2700);brilla(x+.1,-17,.2,'liviano')
# 4 107 en el ano viejo; guardan una para el nuevo
corte(C('d'),.2,20,-21);viento10(C('d'),S3b,-26,8,'');[campana22(q,-12-1.2*(i%2),-.3,'cuatro campanazos' if i==0 else '',1.,2.2) for i,q in enumerate(G4)];sube_num(C('d')+.1,C('d')+.7*(S3b-C('d')),11,-19,'107');pop(pal('año viejo')-.05,-14,1.,'31 de diciembre')
corte(S3b,-.2,22,-22);vacio(S3b,GN[0],-26,(38,45,50),'la campana espera');cuerda22(GN[0],5,-18);campana22(GN[0],-7,-.1,'la 108',.94,4.2);n=GN[0];fiesta22(n+.1,C('e'),-20,'cohetes de Año Nuevo',3,2.2);gente22(n+.15,C('e')-.05,-21,'¡feliz año!',2);acorde(n+.1,C('e')-n-.2,-16,(57,60,64,69,72),42,2700)
# 5 siempre queda algo; no pudiste soltar
q=pal('siempre queda')-.1;w=pal('no pudiste')-.1;corte(C('e'),-.2,30,-22);viento10(C('e'),S4b,-25,9,'amanece');sube(q,.6,-19,400,1300,7,.3,'sube el globo');lat(q+.7,-14)
corte(S4b,.2,32,-22);roce(w,.35,-15,700,3200,.2,33,'aprieta el hilo');triste(w+.15,1.,-19,'no suelta');lat(w+.45,-12)
# 6 ya soltaste 107; la que falta tiene nombre
y=C('f');corte(y,.2,40,-22);k=S5b-.3-y-.1;[pip(y+.12+k*i/15,-18,.05,900+45*i,'una palomita por cada una' if i==0 else '',-.6+.08*i) for i in range(16)];camp(pal('107.')-.05,84,-14,0,.8,'107')
z=pal('tiene nombre')-.1;corte(S5b,-.2,42,-22);noche(S5b,C('g')-.1,-32,4,'su cuarto');teclas(S5b+.35,4,-19,.16,'está escribiendo…');notif(z-.02,-14,.3,2,'tiene nombre');lat(z+.35,-11);triste(z+.4,1.1,-20)
# 7 a tu amigo, el que se quedo en la 107
u=pal('a tu amigo…');e=pal('la 107.');corte(C('g'),0,56,-22);envia(C('g')+.35,u+.4);notif(pal('el que se')+.05,-15);campana22(e-.05,-15,.2,'la 107, bajito',1.12,1.6);lat(e+.15,-12);lat(e+.8,-13)
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2)
