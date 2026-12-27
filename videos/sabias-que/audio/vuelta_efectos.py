"""Efectos y mezcla de LA VUELTA AL SOL (940 millones de km y ni cuenta te diste).  python vuelta_efectos.py carpeta_con_musica_y_voz salida
Los pasos caen cuando el pie toca el suelo en motor/vuelta.js: la fase t*9 da un paso cada pi/9 segundos."""
from tanda22 import *
C=lambda k:cor(k)
def pies(a,b,v,g=-15,p0=0,p1=0,n='',s=0):
    """pasos a la hora del dibujo: uno cada pi/v segundos"""
    P=np.pi/v;k0=int(np.ceil((a+.03)/P));k1=int((b-.05)/P)
    for i in range(k0,k1+1):pasito(i*P,g,p0+(p1-p0)*(i-k0)/max(1,k1-k0),i+s,n if i==k0 else '')
def rafaga(a,b,g=-22,n='',s=0,lo=240,hi=1900):
    """el planeta a toda velocidad: viento que empuja parejo"""
    d=b-a;q=tt(d);A(norm(filt(rng(1700+s).standard_normal(n_(d)),lo,hi)*(.7+.3*np.sin(TAU*.9*q+s)))*env(d,[(0,0),(min(.25,d*.2),1),(d-min(.25,d*.2),.9),(d,0)]),a,g,0,small=-13,name=n)
S1b=pal('ni cuenta')-.14;S1c=pal('para darle')-.14;S2b=pal('ya estás')-.14;S3b=pal('nunca pasas')-.14;S4b=pal('el mismo chat')-.16;S5b=pal('tú tampoco')-.14;S6b=pal('que este año')-.12
# 1 dormido encima de la Tierra; 940 millones; en el sofa ni cuenta te diste
w=pal('940')-.12;f=pal('de kilómetros')-.05;golpe(0,-13,nombre='arranque');rafaga(0,S1b,-20,'la Tierra vuela',1);ronca(.25,-17,-.2,'dormido encima');sube_num(w,f+.05,16,-16,'cuenta kilómetros');golpe(f+.1,-9,nombre='940 000 000');camp(f+.14,79,-15,.2,.8)
corte(S1b,.2,3,-20);viaja14(S1b+.5,.7,-15,-.7,.7,2,'pasa un planeta');[mord(S1b+.35+.7*i,-16,0,1.2+.1*i,'palomitas' if i==0 else '') for i in range(max(1,int((C('b')-S1b-.2)/.7)))];pop(S1b+.25,-15,.9,'30 km cada segundo')
# 2 la Tierra corre; la orbita se cierra
z=pal('al sol')+.28;corte(C('b'),-.2,8,-20);rafaga(C('b'),S1c,-23,'',4,300,2400);pies(C('b'),S1c,11,-13,-.15,.15,'la Tierra corre',3);jadea21(C('b')+.3,S1c-.1,-19,.1,'va cansada');pop(C('b')+.3,-15,.8,'carrera de 365 días')
corte(S1c,.2,10,-22);sube(S1c+.05,z-S1c-.05,-16,320,2600,3,.1,'da la vuelta');[camp(S1c+.05+(z-S1c-.05)*u,m,-15,p,.5,'los meses' if u==0 else '') for u,m,p in[(0,72,0),(.25,76,-.4),(.5,79,0),(.75,81,.4)]];acorde(z,C('c')-z-.05,-14,(60,64,67,72,76),42,2900);brilla(z+.08,-16,.1,'1 vuelta')
# 3 el brindis con cronometro; 60 km atras
h=pal('feliz año')-.08;v=pal('60 kilómetros')+.15;q=pal('de donde')-.1;corte(C('c'),.2,14,-21);fiesta22(C('c'),S2b,-21,'cohetes a medianoche',1,1.8);gente22(C('c')+.1,S2b,-24,'la fiesta',1);tictac(C('c')+.2,S2b,.25,-15,.35,'cronómetro');[teclas(h,8,-18,.06,'¡feliz año!')];vidrio(h+.55,-13,1.1,3,.1,'chocan las copas')
corte(S2b,-.3,16,-17);rafaga(S2b,v+.6,-17,'te aleja la Tierra',7,300,3000);sube_num(S2b+.1,v+.5,14,-17,'los kilómetros');golpe(v+.55,-9,nombre='60 KM');viento10(v+.7,C('d'),-25,5,'');pop(q+.05,-14,.7,'aquí empezaste')
# 4 el sol tambien corre; nunca el mismo lugar
m=pal('también se mueve')-.1;k=pal('el mismo lugar')-.05;corte(C('d'),.2,20,-20);rafaga(C('d'),S3b,-18,'el sol a toda velocidad',9,120,1100);aletazo(C('d')+.5,-16,.2,'su bufanda',1);aletazo(C('d')+1.,-17,.2,'',2);golpe(m,-11,nombre='el sol también')
corte(S3b,.2,22,-22);vacio(S3b,C('e'),-24,nombre='el camino en el espacio');[toque(S3b+.2+.12*i,-15,-.5+.09*i,.8+.05*i,'el camino' if i==0 else '',i) for i in range(max(4,int((k-S3b-.2)/.12)))];pop(pal('nunca pasas')+.1,-14,.8,'1 ene 2025');pop(k,-13,1.1,'1 ene 2027');camp(k+.06,81,-14,.2,.8,'otro lugar')
# 5 la cama aterriza; el mismo chat
a=pal('amaneciste')-.1;corte(C('e'),.2,30,-20);sube(C('e'),.2,-18,2400,500,5,0,'cae la cama');golpe(C('e')+.25,-8,nombre='aterriza la cama');madera(C('e')+.27,-11,.2,.7,'',4);madera(C('e')+.42,-15,-.2,.8,'',5);campo(a,S4b,-27);pio(a+.15,-17,.4,'amanece');hoja(a,-15,-.1,'1 de enero')
corte(S4b,.2,32,-22);pies(S4b,C('f'),9,-17,-.3,.3,'da vueltas al chat',9);teclas(S4b+.55,8,-17,.09,'te ext…');mal(S4b+1.45,-16,'otra vez lo mismo')
# 6 la Tierra con su maleta; tu tampoco
b=pal('donde estuvo')-.1;r=pal('regresar.')-.1;corte(C('f'),.2,40,-22);viento10(C('f'),S5b,-24,6,'');pies(C('f'),S5b,8,-13,-.3,.3,'la Tierra se va con su maleta',12);roce(C('f')+.1,S5b-C('f')-.2,-22,200,1300,-.2,3,'ruedas de la maleta');pop(b+.05,-14,.75,'aquí estuvo')
corte(S5b,-.2,42,-20);pies(S5b,C('g'),8,-12,-.2,.3,'sigues caminando',20);campo(S5b,C('g'),-27);notif(S5b+.35,-16);golpe(r,-9,nombre='NO REGRESES');acorde(r,C('g')-r-.05,-14,(57,60,64,69,72,76),44,2900)
# 7 a esa persona, que si va a avanzar
u=pal('a esa persona…');y=pal('sí va')-.1;corte(C('g'),0,56,-22);envia(C('g')+.35,u+.4);notif(S6b+.1,-15);pies(S6b,CORTE-.6,8,-14,0,0,'viene caminando',30);brilla(y,-15,.2,'sale el sol');lat(y+.5,-12)
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2)
