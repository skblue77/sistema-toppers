"""Efectos y mezcla de EL CALENDARIO QUE SE REPITE (2027 es igual a 2021).  python repi_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
C=lambda k:cor(k)
def sello23(t,g=-9,p=0,n='sello'):
    """sello de goma: golpe seco en la mesa y el papel que se aplasta"""
    A(sub(.2,190,72,.02,.06,2.2,.5),t,g,p,small=-13,name=n);madera(t,g-5,p,.7,'',int(t*7));roce(t+.01,.1,g-8,500,3800,p,int(t*11));roce(t+.17,.09,g-12,1500,7000,p,int(t*13))
def polvo23(t,g=-14,p=0,n='se sacude el polvo',s=0):
    """soplido de polvo: aire ancho que se abre y granitos que caen"""
    A(barrido(.7,[(0,900),(.12,3400),(.7,1100)],1.6,[(0,0),(.05,1),(.25,.5),(.7,0)],60+s),t,g,p,small=-13,name=n);r=rng(2300+s)
    for i in range(14):A(filt(r.standard_normal(n_(.01)),2500,9000)*np.exp(-tt(.01)/.003),t+.1+.7*r.random(),g-9-5*r.random(),p+.8*(r.random()-.5))
def hojas23(a,b,k,g=-15,p0=-.4,p1=.4,n='pasan las hojas',s=0):
    """k hojas de calendario que caen una tras otra, cada una distinta"""
    for i in range(k):t=a+(b-a)*i/max(1,k-1);p=p0+(p1-p0)*i/max(1,k-1);aletazo(t-.03,g-3,p,n if i==0 else '',s+i);A(barrido(.09,[(0,1500+90*i),(.03,4200),(.09,1300)],1.1,[(0,0),(.012,1),(.09,0)],s*20+i),t,g,p,small=-14)
S1=pal('El de')-.12;S2b=pal('Tu cumpleaños')-.12;S3b=pal('Y eso')-.12;S4b=pal('Jurabas')-.12;S4c=pal('no ibas')-.12;S6b=pal('Pero tú')-.12;S7b=min(pal('a quien lloró')+.4,pal('en 2021',1)-.35)
# 1 la tienda: el viejo sale de la caja y para la mano que iba a pagar; se sacude el polvo y se pega el 7
w=pal('te sirve')-.12;golpe(0,-14,nombre='sale de la caja');arruga(.02,-15,-.3,'el cartón',1,5);toque(.16,-13,.2,.6,'¡le para la mano!');golpe(.17,-11,nombre='¡NO!');dinero(.62,-14,.4,'la caja registradora');arruga(1.25,-19,.4,'el billete se arruga',2,5);publico(0,S1,-31,1,'la tienda')
corte(S1,.2,2,-21);[aletazo(S1+.09+.11*i,-15,.3*(-1)**i,'se sacude' if i==0 else '',i) for i in range(6)];polvo23(S1+.14,-12,0,'soplido de polvo',1);viento10(S1,C('b'),-29,2,'el desván');roce(w-.05,.17,-15,900,5200,.2,4,'saca un papelito');sello23(w+.32,-12,.2,'pega el 7');camp(w+.42,84,-14,.2,.9,'¡2027!');pop(w+.8,-17,1.2,'guiño')
# 2 los dos juntos: 1 viernes, 25 sabado, tu cumpleanos
v=pal('cae en')-.08;na=pal('Navidad')-.1;sa=na+.52;corte(C('b'),-.2,6,-21);lapiz(C('b')+.18,C('b')+.44,-14,'encierra el 1',3);pellizco(v+.05,-15,-.3,1.,'el hilo');pellizco(v+.18,-15,.3,1.12);camp(v+.24,76,-15,0,.8,'viernes')
corte(na,.2,7,-23);hojas23(na,na+.4,6,-15,-.3,.3,'pasan los meses',1);nieve12(na+.1,S2b,-31,2,'nieva');cascabel21(na+.4,S2b-.15,.29,-18,.1,'cascabeles');lapiz(sa,sa+.22,-15,'encierra el 25',4);pellizco(sa+.16,-16,-.3,1.,'');pellizco(sa+.28,-16,.3,1.12,'');camp(sa+.36,79,-15,0,.8,'sábado')
x=pal('el mismo día')-.1;q=pal('que aquella vez')-.1;corte(S2b,.2,8,-22);pop(S2b+.12,-14,.8,'el pastel');[camp(S2b+.34+.17*i,m,-15,.15,.6,'campanita de cumpleaños' if i==0 else '') for i,m in enumerate((79,79,81,79))];[hoja(x+.12*i,-15,.35*(2*i-1),'tu mes y tu mes' if i==0 else '') for i in (0,1)];pellizco(x+.3,-16,0,1.06,'');camp(q+.05,84,-16,.1,.8,'el mismo día');brilla(q+.35,-17,.2,'guiño')
# 3 los doce meses caen iguales; sello; el tunel de los anos hasta 2038
s=pal('son iguales')-.08;d=(s-.12-C('c'))/12;corte(C('c'),-.2,12,-22);[(hojas23(C('c')-.12+d*i+.4,C('c')-.12+d*i+.4,1,-14.5,-.45+.08*i,0,'caen los doce meses' if i==0 else '',30+i),toque(C('c')-.12+d*i+.42,-19,.45-.08*i,.8+.035*i,'',i)) for i in range(12)]
sello23(s,-9,0,'IGUALES');golpe(s+.01,-13);acorde(s+.12,max(.5,S3b-s-.15),-19,(60,67,72,76),21,2600)
h=pal('hasta')-.02;corte(S3b,.2,14,-21);viento10(S3b,h,-19,5,'viento de años',300,2100)
for i in range(10):
    r=(1.5*i+.9)/(15-1.42+.9);u=S3b+(h+.12-S3b)*(1-(1-r)**(1/2.1))
    if u<h-.05:aire(u,.2,-17+.3*i,350,1500+70*i,.5*(-1)**i,i,'2028, 2029, 2030…' if i==0 else '')
let(h,-15,'se enciende');golpe(h+.02,-10,nombre='2038');cristal13(h+.08,5,-18,79,'las luces');acorde(h+.1,C('d')-h-.15,-16,(60,64,67,72,76),22,2700)
# 4 entra a la celda de 2021: el cuarto frio, el visto, las lagrimas
z=S4b-.72;t0=pal('sin esa persona')-.05;corte(C('d'),-.2,20,-23);viento10(C('d'),S4b,-30,7,'todo se apaga');tono(C('d')+.2,.9,392,330,-23,.2,'te acuerdas');hoja(C('d')+.45,-17,-.2,'su hoja');sube(z,.68,-15,260,2300,3,0,'entra al día');golpe(S4b,-13,nombre='adentro')
lluvia11(S4b,C('e'),-26,3.);vacio(S4b,C('e'),-29,(38,45,50),'el cuarto');teclas(S4b+.12,max(3,int((t0-S4b-.2)/.12)),-17,.12,'escribe');pop(t0,-14,.7,'sin ti no puedo');toque(t0+.38,-17,.2,1.3,'visto');triste(t0+.45,.9,-19)
corte(S4c,.2,22,-24);respi(S4c+.12,-16,0,.7,'llora bajito');gotas(S4c+.32,3,-14,.1,.27,'lágrimas');lat(S4c+.15,-14,'su corazón');lat(S4c+.92,-15)
# 5 la hoja se da la vuelta: pudiste
y=pal('pudiste')-.08;roce(C('e'),.42,-16,400,5200,0,31,'la hoja se da la vuelta');aletazo(C('e')+.2,-18,0,'',32);golpe(y+.02,-17,nombre='PUDISTE');campo(C('e')+.35,C('f'),-27,1.);pio(y+.85,-18,-.5,'pájaros',1.);pio(y+1.15,-20,.5,'',1.15,4,2);acorde(y+.78,1.,-14,(60,64,67,72,76),23,3000);brilla(y+.8,-17,.2,'entra el sol')
# 6 el calendario se repite; las fechas tambien; pero tu ya no eres la misma persona
j=pal('Las fechas')-.1;a=pal('ya no eres')-.1;b=pal('la misma persona')-.05;corte(C('f'),.2,40,-22);campo(C('f'),S6b,-25,4.);pop(C('f')+.25,-14,.9,'2021');pop(C('f')+.37,-14,1.05,'2027');roce(j,.45,-16,500,3600,0,41,'se juntan');toque(j+.47,-13,0,1.,'encajan');brilla(j+.52,-16,.1,'iguales')
corte(S6b,-.2,42,-23);lluvia11(S6b,b,-31,6.);gotas(S6b+.25,2,-17,-.4,.4,'él sigue en 2021');roce(a-.22,.4,-16,500,2900,.2,43,'estira el brazo');abrazo(a+.3,-14,'la mano en el hombro');lat(a+.42,-13,'su corazón');roce(b-.05,.7,-18,700,3300,0,44,'la bufanda los une');acorde(b,C('g')-b-.1,-14,(60,64,67,71,76),42,2700);camp(b+.68,84,-17,-.2,.9,'ya no llora')
# 7 envialo; la foto de los dos
e=pal('Envíaselo')+.32;f=max(S7b,e+.6);k=pal('en 2021',1)-.05;corte(C('g'),0,56,-22);toque(e,-13,.1,1.2,'lo toca');envia(e+.05,f-.08)
corte(S7b,.2,58,-23);hoja(S7b+.05,-14,0,'la foto de 2021');gotas(S7b+.12,2,-17,-.1,.16,'lloraban');aire(S7b+.62,.5,-17,400,1900,0,59,'se abre');risas(k-.02,-13,'y ahora se ríen',.2);amores(k+.1,4,-18,76,'corazones',.16);acorde(k,max(.5,34-k-.3),-14,(60,64,67,72,76),43,2900)
redoble()
if __name__=='__main__':mezclar(sube=C('d')-.2,respiro=[(y-.35,y+.75,6),(e-.45,k+.15,6)])
