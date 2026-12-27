"""Efectos y mezcla de LA VUELTA A LA CUADRA (la maleta vacia de medianoche).  python maleta_efectos.py carpeta_con_musica_y_voz salida
Los pasos caen cuando el pie toca el suelo en motor/maleta.js: corre22 da un paso cada pi/v segundos."""
from tanda22 import *
C=lambda k:cor(k)
def ruedas22(a,b,g=-20,p=-.2,n='',s=0,hz=13):
    """ruedas de maleta en la banqueta: ruido grave que traquetea en cada junta"""
    d=b-a;q=tt(d);r=filt(rng(1300+s).standard_normal(n_(d)),160,1500);A(norm(r*(.35+.65*np.abs(np.sin(np.pi*hz*.5*q))**6+.25*np.sin(TAU*1.7*q+s)**2))*env(d,[(0,0),(min(.12,d*.2),1),(d-min(.2,d*.3),1),(d,0)]),a,g,p,small=-14,name=n)
def corre22(a,b,v=11,g=-15,p0=0,p1=0,n='',s=0,rued=-20,ns=''):
    """alguien que corre con su maleta, con los pasos a la hora del dibujo"""
    P=np.pi/v;k0=int(np.ceil((a+.02)/P));k1=int((b-.05)/P);k=max(1,k1-k0)
    for i in range(k0,k1+1):pasito(i*P,g,p0+(p1-p0)*(i-k0)/k,i+s,n if i==k0 else '')
    ruedas22(a+.02,b,rued,(p0+p1)/2-.2,ns,s)
S1b=pal('déjalo.')-.12;S1c=pal('y dicen')-.14;S2b=pal('Y hay quien')-.14;S3b=pal('Siempre termina')-.14;S4b=pal('y siempre')-.14;S5b=pal('Este año…')-.14
# 1 alguien corre a medianoche con una maleta vacia; dejalo, esta viajando
w=pal('maleta')-.1;golpe(0,-12,nombre='arranque');cohete22(.12,-14,-.4,'medianoche',3);fiesta22(.5,S1b,-22,'cohetes',1,1.7);gente22(.2,S1b-.2,-26,'',1);camp(.12,67,-14,.4,1.4,'las doce');corre22(0,S1b,11,-14,0,.1,'corre',1,-18,'ruedas de la maleta');pop(w,-13,.8,'0 kg');madera(w+.1,-14,-.3,.6,'suena a hueco')
v=pal('Está viajando')-.1;corte(S1b,.2,3,-22);fiesta22(S1b,C('b'),-23,'',2,1.4);corre22(S1b,C('b')-.05,12,-15,-.7,.7,'pasa de largo',3,-19);viaja14(v,.85,-14,-.6,.5,5,'avión de papel');pop(v+.03,-14,1.05,'está viajando')
# 2 la vuelta a la cuadra; ese ano viajas
corte(C('b'),-.2,8,-21);[camp(C('b')+.12+.42*i,67 if i%2==0 else 64,-15,.1,1.1,'las campanadas' if i==0 else '') for i in range(int((S1c-C('b')-.2)/.42))];corre22(C('b')+.05,S1c-.05,12,-18,-.4,-.4,'le da la vuelta',5,-22)
corte(S1c,.2,10,-22);avion15(S1c,C('c'),-19,-.5,.4,'el avión');acorde(S1c+.1,C('c')-S1c-.2,-18,(60,64,67,71,74),20,2600);[pop(S1c+.2+.3*i,-14,.8+.12*i,'a dónde' if i==0 else '') for i in range(3)];brilla(S1c+1.1,-18,.3)
# 3 una vuelta, tres por si acaso, el pasaporte
w=pal('Hay quien da tres')-.12;x=pal('por si acaso')-.1;corte(C('c'),.2,14,-21);fiesta22(C('c'),S2b,-26,'',4,1.2);corre22(C('c'),w,9,-15,0,.1,'una vuelta',7,-20);camp(C('c')+.1,79,-14,.1,.7,'1');corte(w,-.2,15,-20);corre22(w,S2b,19,-15,0,.1,'la abuela va en serio',9,-17);[camp(w+.06+.1*i,79+4*i,-14,.1*i,.6,'3' if i==0 else '') for i in range(3)];pop(x,-14,1.1,'por si acaso')
z=pal('el pasaporte')-.12;corte(S2b,.2,16,-22);[pop(S2b+.2+.24*i,-19,.7+.08*(i%3)) for i in range(int((z-S2b-.2)/.24))];roce(z+.02,.38,-17,700,3400,.1,14,'cae el pasaporte');golpe(z+.42,-12,nombre='adentro');hoja(z+.44,-17,0);acorde(z+.5,C('d')-z-.6,-19,(60,64,67,72),22,2400);brilla(z+.52,-17,.2,'por las dudas')
# 4 el problema: termina en la misma puerta
y=pal('un problema')-.1;m=pal('en la misma')-.12;corte(C('d'),.2,20,-21);tictac(C('d')+.05,S3b,.4,-18,.3,'el reloj sigue');corre22(C('d')+.05,S3b-.05,12,-17,.3,.3,'otra vuelta',11,-21);mal(y+.06,-13,'un problema')
corte(S3b,-.2,22,-22);corre22(S3b,m,10,-14,-.7,-.3,'llega corriendo',13,-18);frena(m-.1,.28,-19,-.3,'se frena');golpe(m+.02,-10,nombre='la misma puerta');triste(m+.25,.9,-19)
# 5 asi anduviste tu; siempre volviendo con la misma persona
corte(C('e'),-.2,30,-22);corre22(C('e'),S4b,12,-15,0,.1,'tú, corriendo',15,-19);[aire(C('e')+.25+.31*i,.24,-21,500,2600,.5*(-1)**i,60+i,'pasan los meses' if i==0 else '') for i in range(int((S4b-C('e')-.4)/.31))];pop(pal('tú')-.05,-14,.9,'tú');jadea21(C('e')+.4,S4b-.1,-23,.1,'cansado')
q=pal('con la misma')-.12;corte(S4b,.2,32,-22);pasos(S4b+.1,q-.35,.34,-16,-.5,-.3,'llega otra vez',3);A(B('q_puerta',a=0,b=.7),q-.25,-13,.3,small=-10,name='se abre la puerta');golpe(q+.2,-12,nombre='otra vez');lat(q+.5,-12);triste(q+.45,.9,-20)
# 6 no des la vuelta; cruza la calle
r=pal('no des')-.1;u=pal('cruza la calle')-.12;corte(C('f'),.2,40,-22);viento10(C('f'),S5b,-24,6,'la ciudad');roce(r,.2,-13,900,5200,.1,41,'la raya');golpe(r+.18,-11,nombre='no des la vuelta')
corte(S5b,-.2,42,-21);campo(S5b,C('g'),-24);pasos(S5b+.1,C('g')-.1,np.pi/9,-16,0,.1,'cruza',4);ruedas22(S5b+.05,C('g'),-22,-.2,'',17);acorde(S5b+.15,C('g')-S5b-.25,-15,(57,60,64,69,72,76),44,2900);golpe(u,-11,nombre='CRUZA');brilla(u+.1,-15,.3,'el otro lado')
# 7 a tu amigo, el que siempre regresa
o=pal('a tu amigo…');e=pal('regresa.');corte(C('g'),0,56,-22);envia(C('g')+.35,o+.4);notif(pal('el que siempre')+.05,-15);lat(e+.35,-12);lat(e+1.05,-13)
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2)
