"""Efectos y mezcla de LA FLOR DE UN SOLO DIA (la vainilla).  python vaini_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
from pocos import *
C=lambda k:cor(k)
S1b=pal('Y si nadie')-.14;S1c=pal('Y casi')-.14;S2b=pal('Hasta que')-.14;S3b=pal('Tocó')-.14;S3c=pal('y así')-.14;S4b=pal('Y tú dijiste')-.14;S5b=pal('Si todavía')-.14;S6b=pal('el que siempre')-.12
def gri(a,b,g,s=0,n=''):grillos(a,b,[(a,0),(a+.2,1),(b-.2,1),(b,0)],g,s,n)
def zumb(a,b,g=-20,p0=.6,p1=-.1,n='la abeja'):
    """abeja: aleteo de 210 Hz que se acerca"""
    d=b-a;N=n_(d);x=np.arange(N)/SR;y=sum(np.sin(2*np.pi*210*k*x+3*np.sin(2*np.pi*5*x))/k for k in(1,2,3,4));A(norm(filt(y,180,3000))*env(d,[(0,0),(d*.4,1),(d*.8,.9),(d,0)]),a,g,(p0+p1)/2,small=-11,big=None,name=n)
# 1 se abre la flor; nadie llega y se cae
w=pal('un solo día')-.1;golpe(0,-15,nombre='arranque');gri(0,S1b,-28,2,'la selva');[pio(.2+.8*i,-20,.5*(-1)**i,'pajaritos' if i==0 else '',1.1,4,i) for i in range(3)];crece(.1,1.1,-15,0,'se abre la flor',2);acorde(.7,S1b-.8,-16,(60,64,67,72,76),42,2800);brilla(1.1,-16,.2,'');pop(w,-13,.9,'UN SOLO DÍA')
w=pal('se cae')-.1;corte(S1b,.2,3,-22);viento10(S1b,C('b'),-24,3,'cae la tarde');pop(S1b+.25,-14,.7,'¿nadie?');tono(w,.7,760,240,-17,.2,'se cae');aplasta21(w+.75,-14,.2,'llega al suelo',1.1)
# 2 manana y tarde; la abeja llega tarde
a=pal('Abre')+.2;z=pal('En la tarde')-.1;w=pal('ya se cerró')-.1;corte(C('b'),-.2,8,-21);[pio(C('b')+.15+.35*i,-18,.3*(-1)**i,'amanece' if i==0 else '',1.2,4,i+5) for i in range(3)];pop(a,-14,.9,'MAÑANA');tictac(C('b')+.2,w,.25,-18,.3,'pasan las horas');roce(z,max(.3,w-z),-15,300,1700,0,4,'se cierra');golpe(w,-12,nombre='CERRADA')
w=pal('llegan a tiempo')-.1;corte(S1c,.2,10,-21);gri(S1c,C('c'),-25,5,'ya es de noche');zumb(S1c+.05,min(w+.3,C('c')-.1),-18);mal(w,-14,'llegó tarde');triste(w+.15,.7,-19)
# 3 la isla; el nino del palito
z=pal('nunca daba')-.05;corte(C('c'),.2,14,-21);olas(C('c'),S2b,-22,3,'el mar');gaviota(C('c')+.4,-19,.4,'gaviotas',2);[mal(pal('y ahí')-.1+.14*i,-17,'nada' if i==0 else '') for i in range(2)];golpe(z,-11,nombre='CERO VAINILLA')
a=pal('de doce')-.1;w=pal('llevó un palito')-.1;corte(S2b,-.2,18,-21);gri(S2b,C('d'),-28,8,'la selva');pasos(S2b+.1,a,.3,-18,-.3,0,'viene un niño',2);pop(a,-13,.9,'12 AÑOS');madera(w,-14,.2,1.5,'el palito',3);brilla(w+.05,-14,.3,'')
# 4 Edmond; toca la flor; asi se hace hoy
n=pal('Edmond')-.1;m=pal('y nació')-.12;corte(C('d'),.2,22,-21);roce(n,.2,-15,900,4200,0,3,'su nombre');golpe(n+.05,-11,nombre='EDMOND, 1841');cuerda(n+.15,60,-16,-.2,1.2,'');cuerda(m,57,-16,.1,1.4,'nació esclavo');cuerda(m+.3,52,-17,0,1.4,'')
u=S3c-S3b;corte(S3b,-.2,24,-22);roce(S3b+.15*u,.35,-17,500,2600,.3,6,'con cuidado');toque(S3b+.7*u,-15,0,1.4,'toca la flor',5);brilla(S3b+.72*u,-13,.1,'¡funciona!');acorde(S3b+.7*u,max(.5,u*.3),-16,(60,64,67,72),42,2600)
corte(S3c,.2,28,-21);campo(S3c,C('e'),-31,4);[toque(S3c+.2+.3*i,-17,.3*(-1)**i,1.1,'las vainas' if i==0 else '',i) for i in range(4)];acorde(S3c+.2,C('e')-S3c-.3,-15,(60,64,67,72,76),29,2700);brilla(pal('hoy')-.1,-16,.2,'hoy')
# 5 se abrio contigo; manana le digo
w=pal('se abrió')-.05;z=pal('Un día')-.08;corte(C('e'),.2,30,-21);crece(w,.7,-15,.3,'se abrió contigo',9);lat(w+.4,-11);lat(w+1.,-12);acorde(w+.2,max(.6,S4b-w-.3),-15,(60,64,67,72,76),42,2600);pop(z,-13,.9,'UN DÍA')
w=pal('mañana le')-.12;corte(S4b,-.2,32,-22);let(w,-14,'mañana le digo');roce(S4b+.2,max(.5,C('f')-S4b-.3),-19,250,1300,.3,8,'se va cerrando');triste(w+.4,.9,-18)
# 6 no esperan; ve hoy
q=pal('que no esperan')-.1;corte(C('f'),.2,40,-22);viento10(C('f'),S5b,-21,8,'se marchitan');[tono(C('f')+.2+.4*i,.35,620-60*i,300,-22,.2,'caen los pétalos' if i==0 else '',.4*(-1)**i) for i in range(3)];golpe(q,-11,nombre='NO ESPERAN')
w=pal('ve hoy')-.12;corte(S5b,-.2,42,-21);sube(S5b+.1,max(.4,w-S5b-.1),-18,400,2600,6,0,'');golpe(w,-8,nombre='VE HOY');corredores(w+.05,C('g')-.1,-15,'corre',-.4,.3,.24);acorde(w+.05,C('g')-w-.1,-13,(60,64,67,72,76),29,2900);brilla(w+.3,-15,.4,'')
# 7 a tu amigo
q=pal('mañana.',1);corte(C('g'),0,56,-22);envia(C('g')+.3,pal('a tu amigo…')+.5);notif(S6b+.1,-14);pop(q-.05,-14,.7,'MAÑANA');roce(q+.25,.25,-13,900,4200,.3,9,'lo tacha')
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2)
