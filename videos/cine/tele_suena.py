"""python tele_suena.py voz.wav tiempos.json salida.wav [sin] : sonidos de «Tu papa decia que estaba viendo la tele»"""
import os,math;D0=os.path.dirname(os.path.abspath(__file__));exec(open(D0+'/corto_suena.py').read());exec(open(D0+'/enero_suena.py').read())
e_=E
def S(w,esc_,k=0):
    q=[t for t,x in J['pal'] if x==w and t>=e_[esc_]-.15];return q[k] if len(q)>k else e_[esc_]+1
def carro_s(t,d,g,izq=-1,nombre=''):   # pasa un carro: ruido que sube y baja, con tono que cae
    n=n_(d);q=np.arange(n)/SR;x=filt(R(int(t*7)).standard_normal(n),90,1400);f=np.interp(q,[0,d*.45,d*.6,d],[98,98,84,82]);x=norm(x)+.5*np.sin(TAU*np.cumsum(f)/SR)+.25*np.sin(TAU*np.cumsum(2*f)/SR);A(norm(x*np.exp(-((q-d*.5)/(d*.22))**2)),t,g,.5*izq,small=-12,name=nombre)
def noche(a,b,g=-31):amb('crickets',a,b,g,2200,7000,0,'',.1,.1)
# 1 la sala
a,b=e_['viendo'],e_['apagada'];noche(a,e_['llave'],-32);amb('clock_tick',a,b,-26,500,7000,0,'reloj',.1,.1);tela(a+.1,-22,1)
# 2 apagada
a,b=e_['apagada'],e_['reloj'];H=S('horas','apagada')-.25;fondo(a,b,-30,60,240,[(a,0),(a+.2,1),(b-.1,1),(b,0)],3,'silencio');tic(a+.1,-15,.6);tic(a+.16,-17,.5);pop(H,-14,.85,'2 h apagada')
# 3 el reloj
a,b=e_['reloj'],e_['carro'];amb('clock_tick',a,b,-18,400,7000,0,'tic tac',.05,.05)
# 4 cada carro
a,b=e_['carro'],e_['llave'];AA=S('asomaba','carro')-.2
for i,p in enumerate((AA-1.0,AA+.15)):carro_s(max(0,p-.3),1.5,-14,-1 if i==0 else 1,'pasa un carro' if i==0 else '')
tela(AA-.1,-16,6,'la cortina',.3)
# 5 tu llave
a,b=e_['llave'],e_['corrio'];Q=S('llave','llave')-.2;A(modal(np.array([740,555]),[.3,.3],[1,.6],.6,.05,1),a+.05,-16,small=-7,name='la una')
for i in range(5):A(modal(np.array([2600,3900,5300])*(1+.07*(i%3)),[.06,.04,.03],[1,.6,.4],.14,.2,i),Q-.28+.07*i,-17,.2,small=-11,name='las llaves' if i==0 else '')
tic(Q+.10,-9,.5);madera(Q+.33,-8,.55,2,'gira la cerradura')
# 6 corre
a,b=e_['corrio'],e_['puntitas'];AG=S('agarro','corrio')-.1;Z=S('dormido','corrio')-.25;t=a+.05;i=0
while t<AG-.3:madera(t,-13,.45,i,'corre' if i==0 else '');t+=.155;i+=1
aire(AG-.25,.2,-17,500,2600,.2,9,'',.5);golpe(AG-.08,-9,-7,'cae en el sillon',70);tela(AG-.06,-12,8);tic(AG+.12,-15,.8)
if 'snoring' in CC0:amb('snoring',Z,b,-22,120,2200,0,'ronquido de mentira',.1,.1)
# 7 de puntitas
a,b=e_['puntitas'],e_['cerrados'];noche(a,e_['lejos'],-32)
for i in range(int((b-a-.2)/.46)):madera(a+.15+.46*i,-23,1.3,i,'de puntitas' if i==0 else '');A(modal([472*(1,1.19,1.335,1.19)[i%4]],[.10],[1],.16,0,i),a+.15+.46*i,-22,.3*(-1)**i,small=-9)
pop(S('bueno','puntitas')-.35,-15,1.1,'uf')
# 8 los ojos cerrados
a,b=e_['cerrados'],e_['plato'];amb('clock_tick',a,b,-26,500,7000,0,'',.1,.1)
# 9 el plato
a,b=e_['plato'],e_['lejos'];A(modal(np.array([1320,2640,3900]),[.35,.2,.1],[1,.5,.3],.6,.2,2),a+.38,-15,-.1,small=-9,name='levanta la tapa');brillo(a+.75,-15,944,3,'calientito')
# 10 vives lejos
a,b=e_['lejos'],e_['segundo'];Y=S('ya','lejos')-.15;amb('wind',a,b,-28,150,1500,0,'la ciudad',.3,.1)
for i in range(7):tic(Y-.75+.09*i,-20,1.3+.1*(i%2))
aire(Y-.02,.16,-18,900,4200,.3,7,'',.6);pop(Y+.06,-13,1.3,'ya llegue, papa')
# 11 en un segundo
a,b=e_['segundo'],e_['bueno'];CC=S('contesto','segundo')-.1;SS=S('segundo','segundo')-.15;noche(a,FIN_,-32)
t=CC
while t<SS-.08:tic(t,-18,1.2);t+=.09
aviso(SS,-11,'contesta');pop(SS+.02,-16,1.,'')
# 12 estaba viendo la tele
a,b=e_['bueno'],e_['final'];amb('clock_tick',a,b,-27,500,7000,0,'',.1,.1)
# 13 apaga la lampara
a=e_['final'];EE=S('viendo','final');AP=min(FIN_-1.0,EE+1.0);aviso(a+.5,-14,'llegue bien');tela(AP-.4,-19,12);tic(AP,-7,.5);madera(AP+.01,-13,.8,3,'apaga la lampara');fondo(AP,FIN_,-29,50,200,[(AP,0),(AP+.3,1),(FIN_-.3,1),(FIN_,0)],15,'')
cierra(None,gan=float(os.environ.get('GAN','1.25')))
