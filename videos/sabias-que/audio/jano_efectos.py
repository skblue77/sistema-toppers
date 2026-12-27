"""Efectos y mezcla de ENERO TIENE DOS CARAS (Jano y las puertas de su templo).  python jano_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
C=lambda k:cor(k)
def bisagra(t,d=.7,g=-16,p=0,k=1.,n='rechina la puerta',s=0):
    """bisagra de madera vieja: golpecitos muy seguidos que suben de tono y resuenan en la hoja"""
    N=n_(d);y=np.zeros(N);x=0.;r=rng(1500+s)
    while x<d-.01:
        i=int(x*SR);y[i]=r.uniform(.6,1.);x+=1/((38+70*np.sin(np.pi*x/d)**1.3)*k*r.uniform(.9,1.1))
    y=filt(np.convolve(y,modal(np.array([410,870,1460,2350])*k,[.02,.014,.009,.006],[1,.8,.5,.3],.06,0,s))[:N],250,4200);A(norm(y)*env(d,[(0,0),(d*.2,.8),(d*.7,1),(d,0)]),t,g,p,small=-11,big=-15,name=n)
def portazo(t,g=-8,p=0,k=1.,n='se cierra',s=0):
    """puerta que se cierra: cuerpo grave, tabla y pestillo"""
    A(sub(.42,150*k,50*k,.03,.13,2.2,.5),t,g,p,small=-12,big=-13,name=n);madera(t,g-3,p,.55*k,'',s);madera(t+.012,g-6,p,.9*k,'',s+1);A(modal(np.array([1250,2100,3300]),[.03,.02,.012],[1,.6,.4],.12,.6,s),t+.075,g-7,p,small=-13)
S1b=pal('Y no es')-.1;S1c=pal('Una cara')-.14;S2b=pal('Y su templo')-.14;S3b=pal('Puertas cerradas')-.14;S4b=pal('Una sonríe')-.14;S4c=pal('y la otra revisa')-.12;S5b=pal('Y por eso')-.14;S6b=pal('que ya tiene')-.12
# 1 enero da la vuelta y ensena sus dos caras; no es un insulto
w=pal('dos caras')-.12;golpe(0,-13,nombre='arranque');[aletazo(.2+.28*i,-14,.3*(-1)**i,'da vueltas el calendario' if i==0 else '',i) for i in range(int((S1b-.25)/.28))];pop(.45,-15,.8,'cara buena');pop(1.,-15,.6,'cara mala');golpe(w,-9,nombre='DOS CARAS')
corte(S1b,.2,3,-21);pop(S1b+.15,-14,.8,'¡tiene dos caras!');mal(S1b+.5,-13,'no es insulto');camp(S1b+.95,79,-15,.2,.6,'es su nombre')
# 2 la estatua de Jano; una cara atras y otra adelante
a=pal('por Jano')+.55;d=pal('dios de Roma')-.1;f=pal('hacia adelante')-.16;corte(C('b'),-.2,8,-21);temblor13(C('b')+.05,C('b')+.7,-16,'sube la estatua');golpe(C('b')+.68,-9,nombre='se planta');tronpa(a,.8,-14,0,'Jano');publico(a,S1c,-23,2,'el pueblo');pop(d,-15,.8,'dios de Roma')
corte(S1c,-.3,10,-22);viento10(S1c,f,-23,3,'el año viejo');[hoja(S1c+.25+.24*i,-16,-.5,'hojas de 2026' if i==0 else '') for i in range(max(2,int((f-S1c-.3)/.24)))];corte(f,.3,12,-20);campo(f,C('c'),-26);acorde(f+.1,C('c')-f-.15,-14,(60,64,67,72,76),42,2900);brilla(f+.2,-16,.4,'2027')
# 3 dios de las puertas; el templo y su regla
g=pal('de las puertas')-.1;r=pal('una regla')-.18;corte(C('c'),.2,14,-21);cadena_b(C('c')+.1,C('c')+.55,9,-19,.3,'la llave');[(bisagra(C('c')+.3+.35*i,.4,-15,-.5+.5*i,1.2+.15*i,'se abren las puertas' if i==0 else '',i),camp(C('c')+.62+.35*i,(72,76,79)[i],-15,-.5+.5*i,.7)) for i in range(3)];golpe(g,-11,nombre='dios de las puertas')
corte(S2b,.2,16,-22);viento10(S2b,C('d'),-24,4,'el templo');campana22(S2b+.1,-14);roce(r,.45,-13,700,4200,0,3,'baja el pergamino');golpe(r+.45,-11,nombre='LA REGLA');pop(r+.7,-14,.8,'¿?');pop(r+.95,-14,1.,'')
# 4 abiertas: guerra; cerradas: paz
h=pal('había guerra')-.1;z=pal('Puertas cerradas')+.5;x=pal('había paz')-.1;corte(C('d'),.2,20,-21);bisagra(C('d')+.08,.65,-11,0,.7,'se abren las del templo',4);[A(sub(.2,105,58,.03,.07,2.,.5),t,-16,.1*(-1)**i,small=-13,name='tambores de guerra' if i==0 else '') for i,t in enumerate(np.arange(C('d')+.2,S3b-.1,.3))];corredores(C('d')+.55,S3b-.05,-16,'marchan los soldados',-.3,.3,.3);trompa(h-.05,-15,.2,.8,'cuerno');golpe(h,-9,nombre='GUERRA');metal19(h+.2,-14,-.2,'lanzas y escudos');metal19(h+.5,-15,.3,'')
corte(S3b,-.2,22,-21);bisagra(S3b+.02,z-S3b-.04,-13,0,.7,'se cierran',6);portazo(z,-9,0,.75,'PUERTAS CERRADAS',2);campo(z+.2,C('e'),-25);aletazo(z+.35,-14,-.2,'sale la paloma',1);aletazo(z+.6,-15,0,'',2);aletazo(z+.85,-16,.2,'',3);acorde(x,C('e')-x-.05,-13,(60,64,67,72,76),42,2900);camp(x,84,-14,.1,.9,'PAZ')
# 5 tu tambien; la foto; revisa el celular
q=pal('con dos caras')-.1;y=pal('si ya te')-.12;corte(C('e'),.2,30,-21);gente22(C('e'),S4c,-22,'la fiesta',3);fiesta22(C('e'),S4b,-22,'cohetes',4,1.4);P=np.pi/9
[pasito(i*P,-13,0,i,'entras a enero' if i==int((C('e')+.05)/P)+1 else '') for i in range(int((C('e')+.05)/P)+1,int((C('e')+1.4)/P)+1)];pop(q,-14,.7,'dos caras')
corte(S4b,.2,32,-22);e=S4b+.62;[pip(S4b+.02+.31*i,-15,.07,1250,'2, 1' if i==0 else '') for i in range(2)];foto(e,-10,0,'¡la foto!');jiji(e+.15,-19,.3,'risas')
corte(S4c,-.2,34,-22);publico(S4c,C('f'),-28,5,'la fiesta, lejos');let(S4c+.35,-15,'enciende el celular');mal(y+.1,-15,'nada nuevo');triste(y+.3,.9,-19)
# 6 dejaste la puerta abierta; sigues en guerra
k=pal('por si volvía')-.1;m=pal('sigues en guerra')-.1;corte(C('f'),.2,40,-22);viento10(C('f'),S5b,-16,8,'se mete el frío',300,1900);bisagra(C('f')+.35,.8,-15,-.4,1.1,'la puerta abierta',8);bisagra(C('f')+1.5,.5,-17,-.4,1.15,'',9);tono(C('f')+.9,.3,880,860,-24,.2,'tirita');pop(k,-14,.7,'abierta desde enero')
corte(S5b,-.2,42,-20);[A(sub(.2,105,58,.03,.07,2.,.5),t,-20,.1*(-1)**i,small=-17,name='tambores otra vez' if i==0 else '') for i,t in enumerate(np.arange(S5b+.1,C('g')-.15,.3))];golpes=sorted(S5b+(((.7-d_)%1)+j)/.72 for d_ in(0,.34,.67) for j in range(4))
[(metal19(t,-18,-.4,'mensajes contra la tapa' if i==0 else ''),toque(t,-19,-.4,.5,'',i)) for i,t in enumerate(golpes) if S5b+.1<t<C('g')-.1];golpe(m,-14,nombre='EN GUERRA')
# 7 a tu amigo, que cierre esa puerta
u=pal('a tu amigo…');c_=pal('cerrar esa')+.02;z7=c_+.42;corte(C('g'),0,56,-22);envia(C('g')+.35,u+.4);notif(S6b+.1,-15);viento10(S6b,z7,-19,9,'el frío');bisagra(c_-.1,.5,-12,-.2,1.,'la empuja',12);portazo(z7,-8,-.1,1.,'CERRADA',5);aletazo(z7+.12,-15,.4,'la paloma',5);brilla(z7+.15,-16,.3,'sale el sol')
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2,respiro=[(m,m+1.1,5)])
