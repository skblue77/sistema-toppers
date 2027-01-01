"""python silla_suena.py voz.wav tiempos.json salida.wav [sin] : sonidos y musica propia de «La silla vacia»"""
import os,math;exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'corto_suena.py')).read())
def coro(T,s=0,nv=70,animo=.5):   # miles de gargantas: muchas voces abiertas, cada una en su nota y a su tiempo, y un soplo encima
    n=n_(T)+1;q=np.arange(n)/SR;r=R(s);y=np.zeros(n)
    for i in range(nv):
        f0=r.uniform(125,360);va=f0*(1+.05*np.sin(TAU*r.uniform(.12,.5)*q+r.uniform(0,6))+.012*np.sin(TAU*r.uniform(4,6.5)*q+r.uniform(0,6)));fa=np.cumsum(va)/SR+r.uniform(0,1);z=2*(fa%1)-1;am=np.clip(np.sin(TAU*r.uniform(.10,.45)*q+r.uniform(0,6))+animo,0,None);y+=z*am*r.uniform(.4,1)
    y=norm(filt(y,480,1150))+.55*norm(filt(y,1150,2600))+.5*norm(filt(r.standard_normal(n),500,3800))*(.8+.2*np.sin(TAU*.3*q));return norm(y)
def grada(a,b,g,p,lo=None,hi=None,s=0,nombre=''):cubre(a,b,p,norm(filt(CO[s][:n_(b-a)+1],lo,hi)),g,nombre)
CO=[coro(14.,1),coro(9.,2,animo=.9),coro(9.,5,animo=.8)]
def late(t,g,nombre=''):   # latido
    for z,k in((0,1.),(.24,.8)):A(sub(.26,78*k,46,.02,.10,1.4,.3),t+z,g-3*(z>0),small=-18,name=nombre if z==0 else '')
e_=E
# el estadio lleno
grada(0,e_['una']+.3,-15,[(0,.7),(1,.9),(2.2,1),(e_['una'],.8),(e_['una']+.3,0)],s=0,nombre='el estadio lleno');cc=bucle(rms(esc(CC0['clapping'][0],lo=500,hi=8000)),e_['una']+.2);cubre(0,e_['una']+.2,[(0,.6),(e_['una'],1),(e_['una']+.2,0)],norm(cc),-27,'aplausos')
aire(e_['una']-.1,1.0,-13,240,2600,0,3,'baja hasta la silla',.7);golpe(e_['una']+1.0,-12,-9,'la silla vacia',58)
grada(e_['una']+.1,e_['todos'],-25,[(e_['una']+.1,0),(e_['una']+.5,1),(e_['todos']-.2,.7),(e_['todos'],1)],None,700,1,'lejos')
a,b=e_['todos'],e_['letras'];grada(a,b,-14.5,[(a,.3),(a+.25,1),(e_['mama'],.7),(e_['amigo'],.75),(b-.2,.6),(b,0)],s=1,nombre='todos por ti');cc=bucle(rms(esc(CC0['clapping'][0],lo=500,hi=8000)),b-a);cubre(a,b,[(a,1),(e_['mama'],.5),(b-.2,.5),(b,0)],norm(cc),-25)
for i in range(3):golpe(e_['amigo']+.48+i*.483,-15,-14,'salta' if i==0 else '',110)
# tarjetas
a,b=e_['letras'],e_['cancha'];grada(a,b,-21,[(a,.6),(a+.4,1),(b-.1,1),(b,1)],s=2,nombre='se voltean las tarjetas');r_=R(4)
for i in range(70):A(norm(filt(R(i).standard_normal(n_(.05)),1200,7500)*env(.05,[(0,0),(.006,1),(.05,0)])),a+.42+.95*i/70+r_.uniform(-.03,.03),-24-r_.uniform(0,5),.6-1.2*i/70,small=-15)
golpe(a+1.55,-12,-10,'TU',70)
# no oye nada
a,b=e_['cancha'],e_['cuenta'];grada(a,a+2.4,-15,[(a,1),(a+.35,.35),(a+1.2,.10),(a+2.4,0)],None,420,0,'se apaga el ruido');q=tt(3.6);A(norm(np.sin(TAU*3150*q)*env(3.6,[(0,0),(.5,1),(2.2,.6),(3.6,0)])),a+.3,-33,name='zumbido')
t=a+.9;i=0
while t<b-.5:late(t,-13-.5*i*(i<4),'su corazon' if i==0 else '');t+=1.12;i+=1
tela(e_['dijo']+.35,-22,5,'el boleto',.4)
# la cuenta
a=e_['cuenta'];T=J['llegaron'];U=J['una'];i=0;t=a+.28
while t<T-.02:
    f=(t-a)/(T-a);A(modal([900+900*f,1900+1500*f],[.018,.010],[1,.5],.05,.4,i),t,-22+3*f,.25*(-1)**i,small=-15,name='la cuenta sube' if i==0 else '');t+=.085-.040*f;i+=1
brillo(T,-16,659,3,'39 999');A(sub(.9,70,38,.02,.3,1.5,.4),U,-7,small=-8,big=-10,name='falto uno');mal(U+.05,-17)
# para quien
a,b=e_['quien'],e_['sienta'];fondo(a,b,-26,90,500,[(a,0),(a+.5,1),(b-.3,1),(b,0)],7,'el campo de noche');late(a+.5,-17);late(a+1.7,-18);tela(e_['mires']+1.15,-16,6,'deja de mirarla',.5)
a=e_['sienta'];pasos([a+.12+.36*i for i in range(3)],-15,120,8,'alguien llega',.2);madera(a+1.45,-13,1.4,3,'se sienta');A(modal([310,620],[.05,.03],[1,.4],.2,.5,2),a+1.47,-15)
for i in range(5):pop(a+1.9+.17*i+.05*(i%2),-25,1.5+.2*i)
# vuelve el ruido
a=e_['busca'];grada(a-.5,FIN_,-15.5,[(a-.5,0),(a+.3,.5),(a+1.1,1),(e_['final'],.75),(FIN_-.9,.8),(FIN_,0)],s=1,nombre='vuelve el ruido');cc=bucle(rms(esc(CC0['clapping'][0],lo=500,hi=8000)),FIN_-a);cubre(a,FIN_,[(a,0),(a+1,1),(FIN_-.8,.8),(FIN_,0)],norm(cc),-25,'aplausos')
pasos([a+.05+math.pi/12*i for i in range(4)],-14,110,9,'corre hacia ella',.2);tela(a+1.3,-12,7,'el abrazo',.6);pop(e_['final']+.05,-14,.8,'papelitos');pop(e_['final']+.22,-17,1.1)
AC=[(35,(59,62,66,71)),(31,(59,62,67,71)),(33,(61,64,69,73)),(38,(62,66,69,74)),(31,(62,67,71,74)),(38,(62,66,69,78))];ME=[(78,74),(79,74),(76,81),(81,78),(83,79),(86,81)]
M0,L2=e_['quien']+.05,e_['busca']+.05;mu=musica(M0,L2,AC,ME,3);cierra(mu,[(0,-90),(M0-.1,-12),(M0+2,-11),(L2-.6,-8.5),(L2+.2,-5.5),(W_('llama',-1)+.45,-5.5),(W_('llama',-1)+1.0,-3),(FIN_,-3)],duck=3.5,gan=float(os.environ.get('GAN','1.5')))
