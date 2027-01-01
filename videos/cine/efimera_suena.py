"""python efimera_suena.py voz.wav tiempos.json salida.wav [sin] : sonidos y musica propia de «Hoy te toco nacer siendo...»"""
import os,math;exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'corto_suena.py')).read())
TL=tt;e_=E
def aleteo(a,b,g,p,f=22,s=0,lo=260,hi=2600,nombre=''):n=n_(b-a)+1;q=np.arange(n)/SR;cubre(a,b,p,norm(filt(R(s).standard_normal(n),lo,hi)*(.25+.75*np.clip(np.sin(TAU*f*q+.6*np.sin(TAU*1.3*q)),0,1)**2)),g,nombre)
def cuenta(t,k,nombre):golpe(t,-8,-7,nombre,62+6*k);A(modal(np.array([392,588,784])*2**(-(5-k)*2/12),[.5,.3,.2],[1,.5,.3],1.4,.3,k),t,-15,small=-8)
# la ruleta: una ficha por cada pedazo que pasa
d=e_['soy']-e_['ruleta'];T=min(d-.35,2.95);ul=None;i=0
for q in np.arange(0,T,.002):
    th=3.1*8*(1-q/T)**2.6;c=int(th+.5)
    if ul is not None and c!=ul:A(modal(np.array([1500,2600,4100])*(1+.03*(i%3)),[.012,.008,.005],[1,.6,.4],.05,.6,i),q,-15,.15*(-1)**i,small=-15,name='gira la ruleta' if i==0 else '');i+=1
    ul=c
brillo(T+.03,-13,784,2,'se detiene');golpe(T+.02,-14,-12,'',90)
# de noche, en el rio
a,b=e_['soy'],e_['arena'];amb('crickets',a,b+.1,-25,2200,7000,0,'grillos en el rio',.2,.2);brillo(a+.02,-15,523,5,'una efimera');aleteo(a,e_['boca']+.3,-21,[(a,0),(a+.4,1),(e_['boca'],.5),(e_['boca']+.3,0)],nombre='sus alas')
glup(e_['boca']+1.05,-17,0,.9,'no puede comer');luz_no(e_['boca']+1.9,.7,-19)
a=e_['cinco'];tic(a+.02,-8,.8)
for i in range(3):
    z=a+.30+i*.99
    if z<e_['arena']-.1:A(norm(np.sin(TAU*1560*tt(.09))*env(.09,[(0,0),(.004,1),(.07,.8),(.09,0)])),z,-17,small=-14,name='el reloj' if i==0 else '')
# bajo la arena, un año
a,b=e_['arena'],e_['sale'];fondo(a,b+.5,-16,50,420,[(a,0),(a+.15,1),(b+.3,1),(b+.5,0)],3,'bajo el agua');burbujas(a+.3,9,3.2,-19,4,'burbujas');aire(a+.2,3.2,-22,160,900,0,6,'pasan las estaciones',.6)
# cinco, cuatro, tres, dos, uno
b=e_['real'];amb('crickets',e_['sale'],b,-26,2200,7000,1,'de noche',.2,1.2)
for k,n,nm in((5,'sale','cinco'),(4,'miles','cuatro'),(3,'tres','tres'),(2,'dos','dos'),(1,'uno','uno')):cuenta(e_[n]+.02,k,nm)
i=0;t=e_['sale']+.5
while t<e_['uno']+2.2:
    if not('tarde' in e_ and e_['tarde']<t<e_['tres']):tic(t,-25-(i%2)*2,.9)
    t+=.5;i+=1
t=e_['sale']+.62;agua(t-.05,.9,-9,300,3200,2,'sale del agua');agua(t+.55,.7,-17,500,4000,5)
aleteo(t+.3,e_['miles'],-20,[(t+.3,0),(t+.9,1),(e_['miles'],.8)],s=2,nombre='estrena las alas')
a,b=e_['miles'],e_.get('hora',e_['tres']);[aleteo(a,b+.3,-19-i,[(a,.3),(a+.5,1),(b-.1,.9),(b+.3,0)],f,7+i,lo,hi,'miles de alas' if i==0 else '') for i,(f,lo,hi) in enumerate(((19,240,1500),(24,500,3000),(31,900,5000)))]
a,b=e_['tres'],e_['dos'];aleteo(a,b,-27,[(a,.6),(a+.6,1),(b,1)],s=11);gota(a+1.3,-20,.8,'nadie habla');gota(a+2.9,-21,.9);pop(b-.9,-17,1.2,'se miran')
a,b=e_['dos'],e_['uno'];aire(a+.1,1.5,-15,300,2600,.2,4,'suben juntos',.5);brillo(a+.25,-17,659,6);aleteo(a,b,-21,[(a,.5),(a+.5,1),(b-.1,.8),(b,0)],s=12)
a=e_['uno']
for i in range(11):gota(a+.62+.145*i,-19-.3*(i%4),.85+.07*(i%5),'los huevos en el agua' if i==0 else '')
luz_no(W_('acabo',0)-.1,1.3,-15,'se acabo')
# todos a la misma hora, el que llega tarde y lo que no te dio tiempo (version de mas de un minuto)
if 'hora' in e_:
    a,b=e_['hora'],e_['tarde'];[tic(a+.155*i,-13+i,1.1) for i in range(4)];A(modal(np.array([392,784,1176,1570]),[.7,.5,.3,.2],[1,.6,.35,.2],.5,.3,3),a+.62,-13,small=-6,name='dan las cinco')
    agua(a+.58,.9,-10,300,3200,21,'salen todos juntos');agua(a+.68,.7,-14,400,3600,22);agua(a+.80,.7,-16,500,4000,23)
    for i,(f,lo,hi) in enumerate(((19,240,1500),(24,500,3000),(31,900,5000))):aleteo(a+.7,b+.1,-18-i,[(a+.7,0),(a+1.3,1),(b-.2,.9),(b+.1,0)],f,24+i,lo,hi,'miles de alas' if i==0 else '')
    a,b=e_['tarde'],e_['tres'];Tn=next(x for x,y in J['pal'] if y=='no' and x>=a+.5);amb('chirping_birds',a,b,-26,1500,8000,2,nombre='ya amanecio',fa=.3,fb=.2);agua(a+.50,.8,-13,300,3000,27,'sale uno solo');aleteo(a+.9,b,-23,[(a+.9,0),(a+1.4,1),(Tn,.6),(b,0)],s=28);pop(a+1.55,-13,.95,'hola');gota(Tn+.35,-15,.7,'nadie');gota(Tn+1.05,-18,.62)
    a,b=e_['selfie'],e_['pensar'];[A(norm(np.sin(TAU*(1180 if i<2 else 1480)*tt(.10))*env(.10,[(0,0),(.004,1),(.07,.8),(.10,0)])),a+.02+.62*i,-15,small=-12,name='la cuenta de la foto' if i==0 else '') for i in range(3)];r_=R(29)
    for i in range(18):A(modal(np.array([1318,1568,1760,2093,2637])[[r_.integers(0,5)]],[.09],[1],.35,.2,i),a+1.45+.7*i/18,-24-r_.uniform(0,4),r_.uniform(-.5,.5),small=-8,name='se vuelven luz' if i==0 else '')
    aire(a+1.45,.8,-20,500,3200,.2,30,'',.5);aleteo(a,a+1.6,-26,[(a,.5),(a+.3,1),(a+1.4,.8),(a+1.6,0)],s=31)
    a,b=e_['pensar'],e_['ganas'];pop(a+.10,-14,.8,'una duda');pop(a+.78,-15,1.0,'otra duda');golpe(a+1.28,-13,-13,'las revienta',170);pop(a+1.31,-11,1.6);pop(a+1.37,-13,1.9);aire(a+1.42,.8,-13,350,3000,.3,32,'y se lanza',.45);aleteo(a+1.3,b,-20,[(a+1.3,0),(a+1.6,1),(b,.5)],s=33)
    a,b=e_['ganas'],e_['real'];brillo(a+.35,-15,659,34,'frente a la luna');aleteo(a,b,-23,[(a,.5),(a+.5,1),(b-.2,.8),(b,0)],s=35)
    for i,q in enumerate((67,71,74,79,83)):A(modal(np.array([1,2.0])*440*2**((q-69)/12),[.30,.12],[1,.25],.6,.3,i),a+.55+.26*i,-19-.4*i,.25*(-1)**i,small=-8)
# es real
a,b=e_['real'],e_['alcanza'];amb('chirping_birds',a,b+.1,-22,1500,8000,nombre='amanece en el rio',fa=.3,fb=.2);aleteo(a+.2,b,-29,[(a+.2,0),(a+.8,1),(b,0)],s=14)
a,b=e_['alcanza'],e_['tu'];fondo(a,b,-20,50,420,[(a,0),(a+.15,1),(b-.1,1),(b,0)],5,'otra vez abajo');burbujas(a+.3,7,2.4,-21,8)
for i in range(5):pop(b-2.45+.30*i+.15,-15,1.1+.12*i,'despiertan las siguientes' if i==0 else '')
# y tu
a,b=e_['tu'],e_['muchos'];amb('crickets',a,b,-29,2200,7000,1,'tu cuarto',.2,.2)
for i in range(6):
    if a+.2+.5*i<b-.1:tic(a+.2+.5*i,-23,.6)
a=b;amb('chirping_birds',a,FIN_,-23,1500,8000,nombre='amanece para ti',fa=.3,fb=.5);aleteo(a+.3,a+2.3,-22,[(a+.3,0),(a+1,1),(a+2,.7),(a+2.3,0)],s=15,nombre='se le posa en la mano')
a=e_['escribe'];tic(a+.36,-11,.9);aire(a+.42,.38,-15,500,3600,.2,9,'enviado',.6);brillo(a+.66,-15,1046,7)
AC=[(40,(59,62,64,67)),(36,(60,64,67,71)),(31,(59,62,67,71)),(38,(62,66,69,74)),(43,(62,67,71,74))];ME=[(71,67),(72,76),(79,74),(78,81),(83,86)]
M0,L2=e_['alcanza']+.1,e_['muchos']+.02;mu=musica(M0,L2,AC,ME,2);f=J['subs'][-1][1];cierra(mu,[(0,-90),(M0-.1,-12),(M0+2,-11),(L2-.6,-9),(L2+.2,-6),(e_['escribe'],-6.5),(f-.3,-6),(f+.3,-3),(FIN_,-3)],duck=3.5,gan=float(os.environ.get('GAN','1.3')))
