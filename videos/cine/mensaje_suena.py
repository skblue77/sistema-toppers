"""python mensaje_suena.py voz.wav tiempos.json salida.wav [sin] : sonidos y musica propia de «El mensaje que llego seis años tarde»"""
import os,math;exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'corto_suena.py')).read())
e_=E
def motorb(a,b,g,p,f=27,s=0,nombre=''):   # motor del camion
    n=n_(b-a);q=np.arange(n)/SR;u=q/(b-a);ph=np.cumsum(f*(1+.55*np.clip(u*1.3-.35,0,1)*(1+.12*np.sin(TAU*.9*q))))/SR;y=sum(np.sin(TAU*ph*k)/k**.6 for k in(1,2,3,4,5,7));cubre(a,b,p,norm(filt(y+.7*R(s).standard_normal(n),35,1000)),g,nombre)
def piedra(t,g,k=1.,s=0,nombre=''):golpe(t,g,g+1,nombre,62*k);A(norm(filt(R(s).standard_normal(n_(.35)),90,1500)*env(.35,[(0,0),(.006,1),(.07,.35),(.35,0)])),t,g-5,.15*(-1)**s,small=-13)
def teclas(t,n,paso,g,nombre=''):
    for i in range(n):tic(t+i*paso,g-(i%3),.9+.08*(i%2));
def campana(t,g,nombre=''):   # entra un mensaje: dos notas
    for i,(z,f) in enumerate(((0,1175),(.13,1568))):A(modal(np.array([f,f*2.01,f*3.02]),[.22,.10,.05],[1,.35,.15],.7,.2,i),t+z,g,.1,small=-8,name=nombre if i==0 else '')
# el cajon
a,b=e_['cajon'],e_['carga'];A(norm(filt(R(1).standard_normal(n_(.62)),120,1600)*env(.62,[(0,.5),(.06,1),(.42,1),(.62,0)])),a,-14,0,small=-13,name='se abre el cajon');madera(a+.58,-13,.7,1);tela(a+1.05,-22,2);tic(a+2.0,-16,.6)
a,b=e_['carga'],e_['lee'];amb('crickets',a,e_['juntos'],-30,2200,7000,1,'de noche, su cuarto',.2,.2);tic(a+.06,-10,.7);A(modal(np.array([660,990]),[.10,.05],[1,.4],.35,.2,2),a+.12,-17,small=-10,name='lo conecta');luz_si(a+1.0,-16,1.3,'prende');vibra(a+1.34,-13,'vibra');campana(a+1.36,-11,'entra un mensaje')
a=e_['lee'];pop(a+.10,-11,1.0,'ya estoy afuera');golpe(a+.12,-15,-10,'',58)
a=e_['ella'];fondo(a,e_['juntos'],-24,55,240,[(a,0),(a+.3,1),(e_['juntos']-.15,1),(e_['juntos'],0)],3,'se queda frio')
# aquella noche
a,b=e_['juntos'],e_['terminal'];aire(a-.20,.5,-17,400,3200,0,4,'se acuerda',.6);amb('chirping_birds',a,b,-22,1500,8000,nombre='la tarde del plan',fa=.15,fb=.2);tela(a+.35,-18,5,'los dos boletos')
a,b=e_['terminal'],e_['bus'];fondo(a,b,-25,120,700,[(a,0),(a+.2,1),(b-.1,1),(b,0)],6,'la terminal');t=a+.05;i=0
while t<b-.1:tic(t,-15-(i%2)*2,.55+.02*i);t+=.25-.11*min(1,(t-a)/1.6)*(t-a<1.9);i+=1
aire(a+.3,1.7,-22,500,3600,.2,7,'pasan tres horas',.6)
a,b=e_['bus'],e_['no'];d=b-a;motorb(a,b,-14,[(a,.35),(a+d*.3,.45),(a+d*.55,1),(b-.5,.55),(b,.12)],27,8,'arranca el camion');A(norm(filt(R(9).standard_normal(n_(.6)),900,6500)*env(.6,[(0,0),(.02,1),(.15,.5),(.6,0)])),a+d*.26,-19,-.3,small=-12,name='suelta el freno');aire(a+d*.5,1.6,-18,160,1300,.5,10,'se va',.6)
a,b=e_['no'],e_['afuera'];fondo(a,b,-27,100,500,[(a,0),(a+.2,1),(b-.2,1),(b,0)],11,'no hay nadie')
for i in range(3):tic(a+.20+.6*i,-17,.5)
# ella
a,b=e_['afuera'],e_['cuadras'];amb('crickets',a,b,-25,2200,7000,nombre='la calle de el',fa=.15,fb=.2);amb('wind',a,b,-29,120,1400,1,fa=.3,fb=.3);pasos((a+.10,a+.48),-19,110,12,'llega',.3);golpe(e_['maleta']+.10,-13,-13,'la maleta en el piso',95);madera(e_['maleta']+.11,-19,.6,3)
a=e_['puerta'];tela(a+.35,-19,13,'levanta la mano');A(sub(.26,78,46,.02,.10,1.4,.3),a+.85,-14,small=-18,name='no toca');A(sub(.26,62,42,.02,.10,1.4,.3),a+1.09,-17,small=-18)
# diez cuadras
a,b=e_['cuadras'],e_.get('manda',e_['creyo']);aire(a-.15,1.3,-15,180,2200,0,14,'desde arriba',.7);amb('wind',a,b,-28,120,1400,fa=.3,fb=.3)
for i in range(4):A(modal(np.array([587,1175])*(1 if i%2==0 else 1.335),[.35,.15],[1,.3],.9,.1,i),a+.25+i*.95,-19,-.4*(-1)**i,small=-7,name='dos luces que no se ven' if i==0 else '')
for i in range(22):tic(a+.62+i*.105,-27,1.2)
# lo que paso con el mensaje (version de mas de un minuto)
if 'manda' in e_:
    a,b=e_['manda'],e_['apaga'];amb('crickets',a,b,-26,2200,7000,1,'ella le escribe',.15,.15);teclas(a+.06,4,.11,-16,'escribe');pop(a+.55,-12,1.05,'ya estoy afuera');aire(a+.92,1.1,-15,500,4200,.5,50,'sale volando',.7)
    a,b=e_['apaga'],e_['otro'];fondo(a,b,-25,120,700,[(a,0),(a+.2,1),(b-.1,1),(b,0)],51,'el, en la terminal')
    for i,(z,f) in enumerate(((.12,740),(.30,587),(.55,740),(.73,587))):A(modal(np.array([f,f*2.01]),[.09,.04],[1,.3],.3,.2,i),a+z,-17,small=-9,name='uno por ciento' if i==0 else '')
    luz_no(a+.92,.26,-12,'se apaga');aire(a+1.16,.5,-16,500,4200,-.5,52,'llega el mensaje',.7);golpe(a+1.66,-12,-14,'choca con el vidrio',130);A(modal(np.array([1480,2350,3900]),[.12,.07,.04],[1,.5,.3],.4,.3,53),a+1.66,-16,small=-9);pop(a+1.90,-18,.8,'en espera')
    for i in range(3):tic(a+2.05+.30*i,-19,.5)
    a,b=e_['otro'],e_['guarda'];amb('chirping_birds',a,b,-29,1500,8000,nombre='al otro dia',fa=.1,fb=.2);fondo(a,b,-27,160,900,[(a,0),(a+.15,1),(b-.15,1),(b,0)],54,'la tienda');golpe(a+.05,-16,-15,'deja el viejo en el mostrador',110);tela(a+1.0,-18,55);brillo(a+1.18,-12,880,56)
    a,b=e_['guarda'],e_['creyo'];d=b-a;tela(a+.35,-19,57,'lo deja caer');tic(a+d*.50,-13,.6);A(norm(filt(R(58).standard_normal(n_(.48)),120,1600)*env(.48,[(0,.3),(.10,.8),(.40,1),(.48,0)])),a+d*.97-.52,-13,0,small=-12,name='se cierra el cajon');madera(a+d*.97-.02,-9,.62,59,'');golpe(a+d*.97,-12,-11,'',70)
# cada uno en su mitad
amb('crickets',e_['creyo'],e_['elcreyo'],-28,2200,7000,1,fa=.1,fb=.1);tela(e_['creyo']+.7,-18,15,'se da la vuelta');a,b=e_['elcreyo'],e_['ninguno'];aire(a-.08,.4,-18,300,2400,.3,16,'',.6);tela(a+.7,-18,17,'el tambien')
for i in range(4):tic(a+.15+.5*i,-19,.5)
a=e_['ninguno'];pop(a+.12,-15,1.,'por que');pop(a+.20,-17,1.15);luz_no(a+.88,.35,-18,'y lo borran')
# y lo que paso despues
if 'calla' in e_:
    a,b=e_['calla'],e_['calle'];fondo(a,b,-25,150,900,[(a,0),(a+.15,1),(b-.15,1),(b,0)],60,'un cafe con su amigo');pop(a+.06,-13,.95,'y ella');A(modal(np.array([2100,3350,5200]),[.06,.04,.02],[1,.5,.3],.25,.4,61),a+.30,-21,-.3,small=-12,name='la taza');tela(a+.62,-18,62,'voltea a otro lado');aire(a+1.15,.35,-19,300,2200,.2,63,'se borra',.3)
    a,b=e_['calle'],e_['cuentan'];amb('rain',a,b,-20,250,7500,nombre='la lluvia',fa=.25,fb=.3)
    for i in range(16):gota(a+.1+i*(b-a)/17+.03*(i%3),-22-(i%4),1.1+.2*(i%3))
    pasos((a+.12,a+.44),-19,110,66,'llega',.3);pasos((a+1.05,a+1.40,a+1.75,a+2.1),-18,110,67,'y da la vuelta',-.3)
    a,b=e_['cuentan'],e_['seis'];tq=W_('me',-1);amb('crickets',a,b,-29,2200,7000,1,'dos ventanas',.2,.2);fondo(a,b,-27,180,800,[(a,0),(a+.2,1),(b-.2,1),(b,0)],68,'platican');aire(a+.98,.5,-17,300,2600,.3,69,'de una ventana a la otra',.5);aire(tq-.42,.62,-17,200,2400,0,70,'las dos juntas',.5);pop(tq-.01,-12,1.0,'me dejo esperando');pop(tq+.03,-13,1.2)
# seis años
a,b=e_['seis'],e_['tuyo']
for i in range(6):piedra(a+.10+i*.235,-10-.4*(i%2),1+.04*i,20+i,'seis años' if i==0 else '')
aire(a+1.62,.6,-17,500,3600,-.4,27,'el mensaje',.7);golpe(a+2.25,-13,-14,'choca',120);A(modal(np.array([520,790,1240]),[.10,.06,.03],[1,.6,.3],.35,.3,28),a+2.25,-15,small=-10);tela(a+3.0,-20,29,'cae al piso')
# y lo tuyo
a,b=e_['tuyo'],e_['pregunta'];amb('crickets',a,b,-29,2200,7000,1,'te mira a ti',.3,.2)
a,b=e_['pregunta'],e_['contesta'];aire(a+.02,.62,-14,300,3200,.3,31,'una pregunta',.8);brillo(a+.60,-11,659,8);[piedra(a+.62+z,-9-2*i,1.1+.1*i,40+i,'se cae el muro' if i==0 else '') for i,z in enumerate((0,.13,.24,.38,.50,.66))]
a,b=e_['contesta'],e_['final'];amb('crickets',a,FIN_,-30,2200,7000,nombre='y tu',fa=.3,fb=.4);teclas(a+.78,12,.115,-15,'escribe')
a=e_['final'];tic(a+.02,-10,.9);aire(a+.03,.32,-15,600,4200,.2,33,'enviado',.6)
for i in range(3):pop(a+.84+.17*i,-16,1.05+.12*i,'escribiendo...' if i==0 else '')
AC=[(33,(57,60,64,69)),(29,(57,60,65,69)),(36,(60,64,67,72)),(31,(59,62,67,74)),(33,(60,64,69,72)),(29,(60,65,69,76))];ME=[(76,72),(69,72),(79,76),(74,79),(81,76),(84,88)]
M0,L2=e_['seis']+2.9,e_['pregunta']+.60;mu=musica(M0,L2,AC,ME,2);f=J['subs'][-1][1];cierra(mu,[(0,-90),(M0-.1,-12),(M0+1.6,-11),(L2-.5,-9),(L2+.15,-6),(e_['contesta']+.3,-7.5),(e_['final'],-6.5),(f-.2,-5),(f+.3,-3),(FIN_,-3)],duck=3.5,gan=float(os.environ.get('GAN','1.3')))
