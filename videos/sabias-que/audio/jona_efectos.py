"""Efectos y mezcla de LA TORTUGA DE 194 ANOS (Jonathan, isla de Santa Elena).  python jona_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
C=lambda k:cor(k)
lp_=lambda a,b,u:a+(b-a)*u
def pata(t,g=-13,p=0,n='',s=0):
    """paso de tortuga gigante sobre el pasto: un golpe grave y blando, y la hierba que se aplasta"""
    A(sub(.34,104,44,.03,.11,2.,.5),t,g,p,small=-12,name=n);roce(t-.03,.24,g-9,500,3400,p,s);roce(t+.12,.16,g-14,1500,6500,p,s+1)
def patas(a,b,cada=.6,g=-14,n='pasos pesados sobre el pasto',s=0):
    t=a;i=0
    while t<b-.1:pata(t,g-(i%2)*2,.22*(-1)**i,n if i==0 else '',s+3*i);t+=cada;i+=1
def rin(t,f=1250,d=.42,g=-17,p=0,n='',vel=21,s=0):
    """timbre de telefono viejo: un martillo que pega entre dos campanas"""
    for i in range(max(2,int(d*vel))):
        k=f*(1 if i%2 else 1.13);A(modal(np.array([k,k*2.73,k*5.1]),[.22,.10,.04],[1,.45,.2],.28,.3,s+i),t+i/vel,g,p,small=-13,name=n if i==0 else '')
def rin75(t,g=-19,p=0,n=''):
    """el de botones: un gorjeo de dos tonos"""
    for i in range(6):pip(t+.065*i,g,.06,880 if i%2 else 1175,n if i==0 else '',p)
def rin90(t,g=-19,p=0,n=''):
    """el celular grandote: pi pi pi, cuadrado y chillon"""
    for j in range(2):
        for i in range(3):A(np.sign(np.sin(TAU*2090*tt(.045)))*.5*env(.045,[(0,0),(.004,1),(.038,1),(.045,0)])+.5*np.sin(TAU*2090*tt(.045))*env(.045,[(0,0),(.004,1),(.038,1),(.045,0)]),t+.26*j+.07*i,g,p,small=-14,name=n if i+j==0 else '')
# los mismos cortes de motor/jona.js
S1a=pal('y te quiero')-.14;S1=C('b');S1b=pal('Dicen que nací')-.14;S1c=pal('cuando no había')-.14;S2=C('c');S2b=pal('llorar frente')-.14;S3=C('d');S3b=pal('sin esa persona')-.14;S3c=pal('se acabó todo')-.1
S4=C('e');S4b=pal('las doce')-.14;S4c=pal('amanece igual')-.14;S5=C('f');S5b=pal('Así')-.14;S5c=pal('despacito')-.12;S6=C('g');S6b=pal('que la está')-.12
# 1 el ojo que se abre con los cohetes adentro; es enorme; frente al mar
w=pal('190 Años')-.06
olas(0,S1b,-31,1,'el mar');noche(0,S1,-35,2);viento10(0,S1a,-33,1,'')
cohete22(.12,-12,-.2,'cohetes en su ojo',1);revienta(.55,-16,.35,1.15,'',2);revienta(.98,-19,-.3,.9,'',3);sube(.5,max(.4,w-.45),-20,260,1500,1,0,'la cámara se aleja')
pata(w+.02,-11,0,'es enorme');pop(w,-14,.8,'190+');acorde(w,S1a-w+.3,-20,(55,62,67,71),1,2000);fiesta22(w+.4,S1,-25,'cohetes sobre el mar',4,1.1)
corte(S1a,.2,2,-24);roce(S1a+.12,.3,-19,500,2600,.3,4,'alza la patita');olas(S1a,S1+.3,-26,3,'');[revienta(S1a+.55+.85*i,-21-i%2*2,(.5,-.5,.2)[i%3],.8,'cohetes lejanos' if i==0 else '',20+i,chis=0) for i in range(max(1,int((S1-S1a-.6)/.85)))];brilla(S1a+.3,-23,.3,'')
# 2 soy Jonathan; 1832; no habia ni focos
corte(S1,-.2,4,-21);campo(S1,S1b,-31);roce(S1+.18,.36,-19,500,2600,-.4,6,'saluda');gaviota(S1+.7,-25,.4,'gaviotas',2);x=pal('la tortuga')-.05;madera(x,-14,.3,.8,'su letrero: JONATHAN');madera(x+.12,-19,.3,1.1)
corte(S1b,.2,6,-21);amb_=S1c-S1b;olas(S1b,S1c,-29,7,'1832: el mar y un velero');[crac13(S1b+.10+.16*i,-14-i,(-.1,.15,0)[i],'se rompe el huevo' if i==0 else '',i,4) for i in range(3)];pop(S1b+.5,-15,1.25,'¡hola!');camp(pal('por 1832'),62,-16,0,1.1,'1832');camp(pal('por 1832')+.02,74,-20,.1,.9);[madera(S1b+.5+.8*i,-25,.5,.5,'cruje el velero' if i==0 else '',i) for i in range(max(1,int((amb_-.6)/.8)))]
sop=lp_(pal('ni focos'),S2,.52)+.1;D=sop-S1c
corte(S1c,-.2,8,-22);grillos(S1c,S2,[(S1c,0),(S1c+.3,1),(S2-.2,1),(S2,0)],-34,5);[(roce(S1c+(i+.02)/3*D,.2,-22,700,3200,.2,9+i,'busca el apagador' if i==0 else ''),[toque(S1c+(i+.42)/3*D+.13*j,-17-j,.3,.55,'',i*3+j) for j in range(3)],pop(S1c+(i+.3)/3*D,-20,.8)) for i in range(3)]
respi(sop-.18,-17,-.2,.45,'se apaga la vela');roce(sop-.02,.22,-18,300,2400,-.3,14);tono(sop+.1,.35,300,150,-23,.2,'a oscuras');[toque(sop+.34+.18*i,-19,(-.2,.4)[i],2.,'parpadean' if i==0 else '',i) for i in range(2)]
# 3 el telefono de cada epoca suena con su timbre; luego, uno que no contesta
A_=S2b-S2;Tq=lambda i:S2+A_*(.05+.215*(i-.35))
corte(S2,.2,10,-20);campo(S2,S2b,-33);rin(S2+.05,1500,min(.42,A_*.15),-18,-.1,'1900: de manivela',17,1)
corte(Tq(1),.3,11,-23);rin(Tq(1)+A_*.075,1080,min(.44,A_*.16),-17,.1,'1950: de disco',22,2)
corte(Tq(2),.3,12,-23);rin75(Tq(2)+A_*.075,-18,.1,'1975: de botones')
corte(Tq(3),.3,13,-23);rin90(Tq(3)+A_*.075,-21,.1,'1990: el celular')
corte(Tq(4),.3,14,-23);notif(Tq(4)+A_*.07,-15,.1,0,'hoy')
corte(S2b,-.2,16,-21);olas(S2b,S4b,-31,17,'el mar de noche');noche(S2b,S3,-33,6);pop(S2b+.32,-16,.6,'visto');triste(S2b+.42,1.1,-21,'y no contesta');gotas(S2b+.75,3,-18,-.2,.3,'llora');fiesta22(S2b+.3,S3,-30,'los demás celebran',8,1.)
# 4 cada año alguien jura que es el final: 1890, 1950, 1990, 2026
T1=lp_(S3,S3b,.32);T2=lp_(S3,S3b,.66)
corte(S3,.2,18,-21);hoja(S3+.12,-18,-.2,'1890: la carta');gotas(S3+.4,2,-19,-.2,.3,'la misma lágrima')
for t,n,p in ((T1,'1950: el telegrama',-.05),(T2,'1990',.15),(S3b,'2026',.3)):corte(t-.03,p,int(t*7)%50,-20);golpe(t+.14,-15,nombre=n);gotas(t+.36,2,-20,p,.26)
hoja(T1+.1,-19,0);rin90(T2+.2,-25,.2);fiesta22(S3,S4,-29,'cohetes lejanos',9,1.2)
sube(S3c-.1,.55,-19,1800,300,19,0,'todo se va: queda él');vz=S4-S3c;respi(S3c+.35,-19,.1,.8,'suspira');[lat(S3c+.15+.85*i,-13-i,'su corazón' if i==0 else '') for i in range(max(1,int((vz-.2)/.85)))];gotas(S3c+.55,3,-18,0,.36)
# 5 y sabes que he visto siempre: las doce, y amanece igual
corte(S4,-.2,20,-22);noche(S4,S4b,-34,8);pata(S4+.12,-15,-.2,'se acerca a él');fiesta22(S4+.3,S4b,-27,'',10,1.2)
h=S4b+(S4c-S4b)*.34
corte(S4b,.2,22,-22);[toque(S4b+.05+i*(h-S4b-.05)/3,-17,.1,.9,'los últimos segundos' if i==0 else '',i) for i in range(3)];campana22(h,-11,0,'la campana: las doce',1.45,3.6);campana22(h+.85,-15,.1,'',1.45,2.6);fiesta22(h+.05,S4c+.1,-19,'¡las doce!',11,3.);[roce(h+.05+.07*i,.07,-20,700,4200,.6*(-1)**i,30+i,'palomas' if i==0 else '') for i in range(7)]
E=S5-S4c
olas(S4c-.1,S5+.2,-25,23,'el mar al amanecer');campo(S4c,S5+.1,-26);acorde(S4c+.02,E+.25,-21,(48,55,60,64,67,72,76),44,2800,'sale el sol');acorde(S4c+E*.4,E*.6+.2,-24,(72,76,79,84),45,4200);[pio(S4c+.35+.62*i,-20-i,(-.5,.45,-.2,.6)[i%4],'pájaros' if i==0 else '',1+.08*i,4,i) for i in range(max(1,int((E-.4)/.62)))];gaviota(S4c+E*.55,-26,.4,'',2);brota(S4c+E*.35,6,-19,'florece su caparazón');brilla(S4c+E*.3,-19,.2,'')
# 6 yo voy lento: el caballo, el tren, el avion, el carro y el cohete la pasan... y ahi se quedaron
w=pal('Pero llegué')+.12;D=w-S5
corte(S5,.2,24,-22);patas(S5+.05,S5b,.58,-18,s=40);campo(S5,S5b,-32);galope(S5,S5+D*.6,-20,-.5,.7,'el caballo',2);avion15(S5,S5+D*.9,-23,-.6,.7,'el avión');tren21(S5+D*.2,S5+D*.95,-22,'el tren',1);auto20(S5+D*.62,D*.45,-20,.2,'el carro');sube_coh(S5+D*.98,-20,.3,5,max(.45,D*.42))
U=S5b-w;tono(w-.05,.45,420,120,-22,.3,'se quedaron');[metal19(w+U*(.12+.24*i),-20-i,(.4,.1,-.2)[i],'fierros viejos' if i==0 else '') for i in range(3)];viento10(w,S5b,-29,9,'pasan los años',300,1200);grillos(w+U*.2,w+U*.75,[(w+U*.2,0),(w+U*.35,1),(w+U*.6,1),(w+U*.75,0)],-34,12);brota(w+U*.15,5,-19,'le crecen flores');acorde(w+.05,U,-19,(55,60,64,67,72),46,2400)
pz=S5b+(S5c-S5b)*.62
corte(S5b,-.2,26,-22);pata(S5b+.08,-13,.5,'ella pisa',60);pata(pz-.01,-11,-.1,'y él pisa donde ella pisó',64);pasito(pz,-13,-.1,3);campo(S5b,S6,-30);camp(pz+.02,72,-19,0,.9)
g=S6-S5c
acorde(S5c+.02,g,-17,(48,55,60,64,67),47,2300,'despacito');viento10(S5c,S6,-31,12,'');pata(S5c+.1,-15,.2,'',70);pio(S5c+.5,-22,-.5,'',1.1,3,7);brilla(S5c+g*.53,-16,.2,'le guiña un ojo');toque(S5c+g*.53,-19,.2,1.6)
# 7 enviaselo a ese amigo
ta=pal('a ese amigo')+.12
corte(S6,.2,50,-21);pop(S6+.12,-15,.9,'compartir');roce(S6+.2,.3,-22,600,3000,.3,51);toque(ta,-12,.1,1.1,'enviar');envia(ta+.12,S6b-.02);pop(ta+.3,-15,1.2,'enviado')
D=CORTE-S6b;lg=S6b+D*.24
corte(S6b,-.2,52,-23);noche(S6b,S6b+D*.5,-33,9);fiesta22(S6b,S6b+D*.45,-32,'',13,1.);notif(lg-.12,-13,-.1,0,'le llega');acorde(lg+.02,D*.74,-13,(48,55,60,64,67,72,76),48,2800,'se ilumina su cuarto');brilla(lg+D*.1,-18,.2,'la tortuga de luz');respi(lg+D*.12,-20,0,.8,'respira');lat(lg+D*.35,-14,'su corazón');amores(lg+D*.3,3,-21)
redoble()
if __name__=='__main__':mezclar(sube=C('d')-.2,respiro=[(S4c-.05,S4c+1.1,5),(S5-.05,S5b+.1,5),(S6-.05,S6+1.35,5)])
