"""python sembro_suena.py voz.wav tiempos.json salida.wav [sin] : sonidos y musica propia de «Lo que sembro este señor»"""
import os,math;exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'corto_suena.py')).read())
e_=E
def quemador(t,d,g,s=0,nombre=''):A(norm(filt(R(s).standard_normal(n_(d)),90,1500)*env(d,[(0,0),(.05,1),(d*.7,.8),(d,0)])),t,g,.1,small=-12,name=nombre)   # la llama del globo
def bee(t,g,k=1.,s=0,nombre=''):   # oveja: voz nasal que tiembla
    d=.62;q=tt(d);f=(330-60*q)*k*(1+.035*np.sin(TAU*8.5*q));x=2*((np.cumsum(f)/SR)%1)-1;A(norm((filt(x,500,1100)+.6*filt(x,1700,2700))*(.55+.45*np.sin(TAU*8.5*q+.5))*env(d,[(0,0),(.05,1),(d*.7,.7),(d,0)])),t,g,.4*(-1)**s,small=-12,name=nombre)
def serie(a,b,w):
    t=a+math.pi/w;o=[]
    while t<b-.06:o.append(t);t+=math.pi/w
    return o
def motor(a,b,g,f=34,p=None,s=0,nombre=''):   # motor lejano o que pasa
    n=n_(b-a);q=np.arange(n)/SR;u=q/(b-a);h=f*(1.06-.12*(1/(1+np.exp(-(u-.5)*14)))) if p else f;ph=np.cumsum(np.broadcast_to(h,(n,)))/SR;y=sum(np.sin(TAU*ph*k)/k**.7 for k in(1,2,3,4,6));cubre(a,b,p or [(a,0),(a+.2,1),(b-.2,1),(b,0)],norm(filt(y+.6*R(s).standard_normal(n),40,900)),g,nombre)
# entre sus arboles
amb('chirping_birds',0,e_['winston'],-24,1500,8000,nombre='pajaros en el bosque',fa=.1,fb=.3);pasos(serie(0,e_['globo'],5.2),-15,92,2,'camina entre sus arboles');hojas(0,e_['globo'],5.2,-25,s=1,nombre='el pasto')
a,b=e_['globo'],e_['winston'];aire(a-.15,1.2,-15,200,1800,-.3,2,'pasa por encima',.6);quemador(a+.55,.9,-13,3,'la llama del globo');amb('wind',a,b,-27,120,1400,nombre='viento alto',fa=.2,fb=.2)
# la granja y ella
a,b=e_['winston'],e_['janet'];motor(a,b,-25,17,s=4,nombre='el tractor');bee(a+.35,-20,1.,0,'una oveja');bee(a+1.75,-23,1.25,1);amb('chirping_birds',a,b,-27,1500,8000,1,fa=.2,fb=.2);tela(a+.6,-21,3,'saluda')
a,b=e_['janet'],e_['boda'];Mu_=W_('murio')-.02
for i in range(6):
    if a+.1+i*.5<Mu_:tic(a+.1+i*.5,-16-(i%2)*2,.55)
luz_no(Mu_+.05,1.15,-13,'se va la luz');fondo(Mu_,b,-27,60,260,[(Mu_,0),(Mu_+.5,1),(b-.1,1),(b,0)],9,'la casa callada')
a,b=e_['boda'],e_['publico'];amb('chirping_birds',a,b,-23,1500,8000,nombre='los dos en la banca',fa=.2,fb=.15);madera(a+.35,-20,.7,2,'la banca')
# ni publicacion ni estatua
a,b=e_['publico'],e_['estatua'];golpe(a+.42,-12,-12,'telefono boca abajo',120);tic(a+.43,-15,.6);pasos([a+.55+i*math.pi/6 for i in range(2)],-17,98,5,'sale al campo',.3)
a,b=e_['estatua'],e_['siembra'];amb('chirping_birds',a,b,-27,1500,8000,1,nombre='la plaza',fa=.1,fb=.1)
for i in range(3):A(norm(filt(R(30+i).standard_normal(n_(.09)),500,3800)*env(.09,[(0,0),(.02,1),(.09,0)])),a+.22+.10*i,-21,.3,small=-13,name='la paloma' if i==0 else '')
# siembra
a,b=e_['siembra'],e_['seismil'];amb('wind',a,b,-29,120,1400,1,nombre='el campo',fa=.2,fb=.2);crunch(a+.22,-16,1,'abre la tierra');crunch(a+.62,-17,4);golpe(a+.98,-14,-13,'el primer roble',105)
for i in range(4):golpe(a+1.14+i*.26,-20,-17,'aprieta la tierra' if i==0 else '',130);crunch(a+1.15+i*.26,-25,7+i)
a,b=e_['seismil'],e_['camino'];r_=R(5)
for i in range(46):z=(i/46)**.8*.95;pop(a+.02+z,-17-.10*i-r_.uniform(0,3),.8+.9*r_.random(),'seis mil robles' if i==0 else '')
aire(a,1.0,-17,240,2400,0,6,'',.6)
# desde el camino, desde abajo
a,b=e_['camino'],e_['abajo'];m_=a+(b-a)*.5;motor(a,b,-16,30,[(a,.05),(m_-.6,.4),(m_,1),(m_+.6,.45),(b,.05)],7,'pasa un carro');aire(m_-.5,1.1,-17,200,2000,.2,8,'',.5);hojas(a,b,1.3,-23,s=3,nombre='crecen los arboles')
a,b=e_['abajo'],e_['espacio'];amb('wind',a,b+.2,-23,160,2400,1,nombre='viento en las copas',fa=.15,fb=.3);hojas(a,b,1.1,-24,s=4)
a,b=e_['espacio'],e_['mira'];amb('chirping_birds',a,b,-23,1500,8000,nombre='el claro',fa=.2,fb=.2);hojas(a,b,1.6,-26,s=5)
# el globo y el corazon
a,b=e_['mira'],e_['corazon'];amb('wind',a,b,-23,120,1600,nombre='alla arriba',fa=.15,fb=.1);quemador(a+.35,.8,-14,11,'la llama');madera(a+1.5,-21,.6,5,'cruje la canasta');quemador(a+2.35,.45,-18,12)
a,b=e_['corazon'],e_['punta'];aire(a,1.0,-12,180,2400,0,13,'sube y se ve',.75);golpe(J['cor']+.02,-10,-8,'un corazon',60);brillo(J['cor']+.02,-12,659,3);amb('wind',a,b,-25,120,1400,1,fa=.2,fb=.2)
a,b=e_['punta'],e_.get('arriba',e_['asiento']);amb('wind',a,b,-27,120,1400,fa=.2,fb=.3);n=13
for i in range(n):A(modal(np.array([784,1568])*2**(i*1.0/12),[.14,.06],[1,.3],.4,.2,i),a+.42+i*((b-a)*.75-.35)/n,-20,.2*(-1)**i,small=-10,name='el camino a la casa de ella' if i==0 else '')
luz_si(a+(b-a)*.78,-15,1.1,'su casa')
# el ya lo habia visto, no lo presumio, y las flores (version de mas de un minuto)
if 'arriba' in e_:
    Wd=lambda w,a:next(x for x,y in J['pal'] if y.startswith(w) and x>=e_[a]-.1)
    a,b=e_['arriba'],e_['presumio'];motor(a-.1,b+.1,-15,46,[(a-.1,.15),(a+.7,1),(b-.5,.9),(b+.1,.1)],21,'su avioneta');amb('wind',a,b,-25,160,2200,2,nombre='viento alto',fa=.1,fb=.15);aire(a-.1,1.0,-16,220,2000,-.4,22,'pasa volando',.5);brillo(Wd('desde','arriba')+.02,-15,659,23,'lo ve desde arriba')
    a,b=e_['presumio'],e_['flores'];amb('chirping_birds',a,b,-24,1500,8000,2,nombre='de vuelta en tierra',fa=.15,fb=.15);tela(a+.40,-17,24,'dedo en la boca');aire(a+.62,.55,-21,2200,6500,.1,25,'shh',.3);bee(a+1.30,-21,1.,2)
    a,b=e_['flores'],e_['asiento'];m_=Wd('salen','flores')-.08;amb('wind',a,a+1.5,-25,160,1800,3,nombre='se va el invierno',fa=.1,fb=.8);amb('chirping_birds',a+.5,b,-22,1500,8000,nombre='primavera',fa=.8,fb=.2);r_=R(26)
    for i in range(30):z=(i/30)**.85*1.25;pop(a+.22+z,-19-r_.uniform(0,5),1.0+.9*r_.random(),'salen las flores' if i==0 else '')
    aire(m_-.25,1.1,-13,240,2800,0,27,'desde arriba otra vez',.6)
    for i,q in enumerate((60,64,67,72,76)):A(modal(np.array([1,2.0])*440*2**((q-69+12)/12),[.30,.12],[1,.25],.6,.3,i),m_+.12+.20*i,-17-.5*i,.25*(-1)**i,small=-8,name='el corazon amarillo' if i==0 else '')
a,b=e_['asiento'],e_['asi'];amb('chirping_birds',a,b,-23,1500,8000,nombre='se sienta a pensar',fa=.3,fb=.3);madera(a+.15,-17,.65,9,'el asiento');hojas(a,b,1.0,-27,s=8)
# a ti
a,b=e_['asi'],e_['desde'];amb('crickets',a,b,-28,2200,7000,1,nombre='tu cuarto, de noche',fa=.3,fb=.2);tela(a+.55,-13,11,'te tapa',.7);tela(a+1.15,-17,12,'',.5);tic(a+2.95,-11,.7);luz_no(a+2.98,.5,-20,'apaga la luz')
a,b=e_['desde'],e_['final'];aire(a+.45,1.7,-14,180,2200,0,15,'sube la camara',.7);amb('chirping_birds',a,b,-27,1500,8000,1,fa=.1,fb=.2)
a=b;amb('crickets',a,FIN_,-24,2200,7000,nombre='de noche, en el corazon',fa=.3,fb=.5);r_=R(8)
for i in range(26):A(modal(np.array([1318,1568,1760,2093,2637])[[r_.integers(0,5)]],[.10],[1],.35,.2,i),a+.15+2.5*(i/26)**.9,-27-r_.uniform(0,4),r_.uniform(-.6,.6),small=-8,name='se encienden las luciernagas' if i==0 else '')
AC=[(36,(60,64,67,71)),(33,(57,60,64,67)),(29,(57,60,65,69)),(31,(59,62,67,71)),(36,(60,64,67,76))];ME=[(76,79),(76,72),(77,81),(79,83),(84,88)]
M0,L2=e_['asi']+.1,e_['desde']-.02;mu=musica(M0,L2,AC,ME,2);f=J['subs'][-1][1];cierra(mu,[(0,-90),(M0-.1,-12),(M0+1.6,-11),(L2-.5,-9),(L2+.2,-6),(e_['final'],-6.5),(f-.3,-6),(f+.3,-3),(FIN_,-3)],duck=3.5,gan=float(os.environ.get('GAN','1.3')))
