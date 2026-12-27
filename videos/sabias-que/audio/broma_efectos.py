"""Efectos y mezcla de LA BROMA NO ERAS TU (corto de 30 s).  python broma_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
A1,A2,A3,A4=PARTES(.2,.43,.62,.87)     # las mismas partes que motor/broma.js
S1=cor('b');B1=pal('una broma')-.1;B2=pal('vas a caer')-.08;QG=B1+.27;QC=B2+.46;N1=pal('En los estudios')-.08;N2=pal('nota una')-.08;N3=pal('casi como')-.1;QS=S1+.42;QM=pal('tirando')-.2;Q54=pal('tirando')+.3;QT=A1+(A2-A1)*.27   # iguales que en el dibujo
def resorte(t,g=-10,p=.1,n='¡boing!',k=1.,d=.55):
    """resorte que sale disparado: tono que sube y se queda vibrando"""
    q=tt(d);f=(190+330*np.minimum(1,q/.07))*k*(1+.17*np.exp(-q/.3)*np.sin(TAU*17*q));x=sum(a*np.sin(m*TAU*np.cumsum(f)/SR) for m,a in ((1,1),(2,.45),(3,.25)));A(norm(x*np.minimum(1,q/.004)*np.exp(-q/.17)),t,g,p,small=-10,name=n)
def risita(t,g=-20,p=0,n='',s=0,k=1.,m=4):
    """risa aguantada: golpecitos de aire por la nariz"""
    for i in range(m):A(norm(filt(rng(2300+s*9+i).standard_normal(n_(.07)),500*k,2600*k))*env(.07,[(0,0),(.012,1),(.07,0)]),t+.105*i,g-1.2*i,p,small=-15,name=n if i==0 else '')
def bodega(t,g=-14,n='retumba la bodega vacía'):
    """el mismo golpe, cada vez mas lejos: cuarto grande y vacio"""
    for i in range(5):A(norm(filt(sub(.5,96-6*i,44,.02,.12,1.8,.6),60,900-130*i)),t+.17*i,g-4.2*i,.5*(-1)**i*(i>0),small=-9,name=n if i==0 else '')
# 1 camina confiado; los amigos aguantan la risa; la caja suelta el guante; resbala
golpe(0,-15,nombre='arranque');pasos(.03,B1-.05,.33,-13,-.5,-.1,'camina confiado',1);melodia(.06,(79,76,79,84),(.2,.2,.2,.3),-20,'silba tranquilo',-.3);clon(.34,-23,1.5,.4,'el balde');toque(.62,-21,.4,.5,'se bambolea',2);risita(.42,-17,.45,'pfff…',1);risita(.7,-19,.5,'',2,1.25,3)
corte(B1,.2,4,-20);[toque(B1+.05+.07*i,-19,.2,.6+.1*i,'tiembla la caja' if i==0 else '',10+i) for i in range(3)]
resorte(QG,-9,.2);guantazo(QG+.12,-8,-.2,'¡zas!');golpe(QG+.12,-11,f=125);madera(QG+.42,-19,.6,1.2,'vuela la tapa',4)
corte(B2,-.2,6,-21);tono(B2+.02,QC-B2-.04,1500,420,-15,.12,'silbato: se resbala');roce(B2,.2,-15,700,4200,-.2,7,'la cáscara')
golpe(QC,-7,nombre='cae sentado',f=135);madera(QC,-11,0,.6,'',8);jalea(QC+.02,-17,0,'',.8);risas(QC+.1,-14,'se ríen los amigos',.3);jiji(QC+.3,-22,-.4,'',1.1,5);pop(QC+.05,-14,1.1,'¡inocente!');sube(QC+.02,.35,-20,900,5200,9,.2,'confeti');brilla(QC+.14,-22,0)
# 2 no es por tonto; las ventanillas; las dos caras; la moneda
corte(S1,.2,8,-20);A(B('q_prende'),S1+.05,-17,0,small=-14,name='se prende el reflector');golpe(QS+.1,-8,nombre='el sello',f=112);madera(QS+.1,-12,0,.55,'',12);roce(QS+.34,.16,-23,900,4000,-.2,13,'cruza los brazos')
corte(N1,-.2,10,-20);zumbe(N1,N2,-33,120,'laboratorio');madera(N1+.06,-17,-.4,1.3,'ventanillas',14);madera(N1+.17,-17,.4,1.15,'',15);[lapiz(N1+.28+.16*i,N1+.38+.16*i,-20,'anota' if i==0 else '',i) for i in range(3)];pop(N1+.22,-19,1.3);pop(N1+.38,-19,1.1);pop(N1+.54,-19,1.3)
corte(N2,.2,12,-21);camp(N2+.1,79,-16,-.5,.5,'«es verdad»');camp(N2+.22,79,-16,.5,.5,'«es verdad»');[tono(N2+.35+.14*i,.12,300+60*i,380+70*i,-19,.3,'¿cuál miente?' if i==0 else '') for i in range(3)];[tictac(N2+.8,N3-.05,.25,-23,0,'duda')]
corte(N3,-.2,14,-20);monedita(QM-.02,-10,-.1,93,'lanza la moneda');aire(QM+.1,.4,-17,600,3200,.1,15,'sube')
for i in range(11):
    u=QM+.14+.105*i+.006*i*i
    if u<cor('c')-.1:A(norm(np.sin(TAU*(3150 if i%2 else 2750)*tt(.05))*np.exp(-tt(.05)/.014)),u,-23+.25*i,.3*np.sin(i),small=-18,name='gira en el aire' if i==0 else '')
golpe(Q54,-13,nombre='54 %',f=100);pop(Q54,-14,.9);camp(Q54+.02,76,-16,.2,.6)
# 3 en negro
arranque_negro()
# 4 sin voz: la cita perfecta; el atardecer era de carton; el papel en la espalda; el amigo; el monigote
w=A1-S4;corte(S4,.2,20,-22);olas(S4,QT,-24,2,'el mar');gaviota(S4+.25,-23,.4,'gaviotas',2);acorde(S4+.05,QT-S4,-16,(60,64,67,71),21,2400,'cita perfecta');pop(S4+.3,-14,1.05,'«siempre voy a estar»');amores(S4+.55,4,-20)
puas(QT-.32,-21,.2,'cruje el telón',0);roce(QT-.1,.5,-14,120,1300,0,22,'se viene abajo');aire(QT+.38,.42,-13,180,1500,0,23,'cae el cartón')
golpe(QT+.40,-7,nombre='el telón contra el suelo',f=118);madera(QT+.40,-10,0,.42,'',24);roce(QT+.42,.7,-19,150,1100,0,25,'polvo');bodega(QT+.46,-12);vacio(QT+.5,A2,-25,(38,45,50),'bodega vacía');zumbe(QT+.5,A2,-33,100,'los focos');pop(QT+.52,-16,.7,'era de cartón');triste(QT+.75,.75,-17);gotas(QT+1.05,2,-18,-.2,.26,'lágrima')
w=A3-A2;corte(A2,-.2,26,-21);amb('q_ciudad',A2,A3,-27,200,5000,0,'la calle');pasos(A2+.05,A3-.05,.42,-14,0,0,'camina con el papel puesto',7);hoja(A2+.2,-20,0,'aletea el papel');risas(A2+.24,-20,'se ríen de él',-.5);pop(A2+.25,-17,1.2);pop(A2+.5,-17,1.,'«¿ya viste?»');risita(A2+w*.55,-20,.5,'',5,1.2);triste(A2+w*.5,.7,-21)
w=A4-A3;corte(A3,.2,28,-22);campo(A3,A4,-27);roce(A3+w*.05,w*.2,-14,900,6500,0,29,'despega la cinta');hoja(A3+w*.24,-16,-.1,'lo toma');arruga(A3+w*.28,-12,-.1,'lo hace bolita',3,8);arruga(A3+w*.34,-14,-.1,'',4,6);aire(A3+w*.5,.34,-17,500,2400,.2,30,'lo tira');clon(A3+w*.62,-13,.7,.5,'¡al basurero!');toque(A3+w*.62+.07,-18,.5,.6,'',31)
abrazo(A3+w*.68,-15,'mano en el hombro');pop(A3+w*.63,-14,.85,'no eras tú');acorde(A3+w*.6,w*.4,-13,(60,64,67,72,76),32,2700);amores(A3+w*.7,3,-20)
corte(A4,.2,34,-20);arruga(A4+.02,-13,0,'el papel se desarruga',6,7);noche(A4,CORTE,-29,4,'calle de noche');lat(A4+.5,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar(sube=cor('c'))
