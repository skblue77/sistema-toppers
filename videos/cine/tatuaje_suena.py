"""python tatuaje_suena.py voz.wav tiempos.json salida.wav [sin] : sonidos de «Un tatuaje duele dos horas»"""
import os,math;D0=os.path.dirname(os.path.abspath(__file__));exec(open(D0+'/corto_suena.py').read());exec(open(D0+'/enero_suena.py').read())
e_=E
def S(w,esc_,k=0):
    q=[t for t,x in J['pal'] if x==w and t>=e_[esc_]-.15];return q[k] if len(q)>k else e_[esc_]+1
def maquina(a,b,g,nombre='',f0=92,hi=3200,F=None):   # zumbido de la maquina de tatuar
    d=b-a;n=n_(d);q=np.arange(n)/SR;y=sum(np.sin(TAU*f0*k*q+.5*np.sin(TAU*6.3*q*k*.2))*h for k,h in ((1,1),(2,.8),(3,.55),(5,.35),(8,.2)));cubre(a,b,F or [(a,0),(a+.08,1),(b-.1,1),(b,0)],norm(filt(y+.25*filt(R(41).standard_normal(n),800,4000),120,hi)),g,nombre)
def tecla(t,g,s=0):A(modal(np.array([900,1900,3300])*(1+.05*(s%4)),[.018,.012,.008],[1,.6,.4],.08,.6,s),t,g,.15*(-1)**s,small=-16)
def teclas(a,b,g,n,nombre=''):
    for i in range(n):tecla(a+(b-a)*(i+.3*rn_(i))/n,g,i)
    A(norm(filt(R(5).standard_normal(n_(.05)),1500,5000)),a,g-8,name=nombre)
rn_=lambda i:(math.sin(i*12.9898)*43758.5453)%1
def manda(t,g,nombre=''):aire(t-.02,.16,g-4,900,4200,.3,7,'',.6);pop(t+.10,g,1.3,nombre)
# 1 el estudio
a,b=e_['tatu'],e_['meses'];maquina(a,b,-20,'maquina de tatuar');fondo(a,b,-31,100,300,[(a,0),(a+.1,1),(b-.1,1),(b,0)],3,'neon')
# 2 pasan los meses
a,b=e_['meses'],e_['aguja'];MM=S('meses','meses');maquina(a,b,-31,'',88,900)
for i in range(8):t=a+.2+(MM+.35-a-.2)*i/8;A(norm(filt(R(60+i).standard_normal(n_(.16)),900,7000)*env(.16,[(0,0),(.03,1),(.16,0)])),t,-16,.3*(-1)**i,small=-14,name='hojas del calendario' if i==0 else '');tic(t+.03,-20,.7)
gota(MM+.45,-18,.8,'una lagrima')
# 3 la aguja
a,b=e_['aguja'],e_['piel'];maquina(a,b,-17,'la aguja',92,4200,[(a,0),(a+.3,.35),(a+.55,1),(b-.06,1),(b,0)]);aire(a+.05,.5,-18,300,2400,.1,9,'baja',.9)
# 4 la tinta se abre
a,b=e_['piel'],e_['tres'];N=S('noche','piel')-.4;maquina(a,a+.5,-26,'',90,1200,[(a,1),(a+.5,0)]);fondo(a,b,-27,50,200,[(a,0),(a+.4,1),(b-.1,1),(b,0)],11,'debajo de la piel');gota(a+.15,-14,.6,'tinta');aire(N,max(.4,b-N),-15,140,1600,0,12,'te traga',.95)
# 5 las tres
a,b=e_['tres'],e_['chat'];amb('crickets',a,b,-31,2200,7000,0,'madrugada',.1,.2);amb('clock_tick',a,b,-25,500,7000,0,'reloj',.1,.1);A(modal(np.array([988,1976]),[.12,.05],[1,.3],.3,.1,3),a+.12,-20,.4,small=-10,name='3:00')
# 6 el chat
a,b=e_['chat'],e_['borra'];Q=S('querer','chat')+.28;V=S('vayas','chat')+.30;manda(a+.05,-17,'mensaje');teclas(Q-1.2,Q-.12,-19,14,'teclea');manda(Q,-13,'enviado');teclas(Q+.15,V-.12,-19,11);manda(V,-13,'enviado')
# 7 borra y vuelve
a,b=e_['borra'],e_['visto'];B=S('borraste','borra')-.1;C=S('volviste','borra')-.1;teclas(a,B-.1,-18,9,'escribe')
for i in range(9):tic(B+(C-B-.12)*i/9,-17,.5+.03*i)
teclas(C,b-.15,-18,10);fondo(a,b,-31,60,260,[(a,0),(a+.2,1),(b-.1,1),(b,0)],14,'')
# 8 visto
a,b=e_['visto'],e_['apaga'];T1=S('visto','visto')-.12;golpe(T1,-12,-10,'visto',62);A(modal(np.array([740,555,1480]),[.5,.5,.15],[1,.7,.2],.9,.1,4),T1+.02,-16,small=-7,name='')
# 9 se apaga
a,b=e_['apaga'],e_['ojos'];P=S('pantalla','apaga')-.2;tic(P+.10,-9,.4);A(norm(filt(R(33).standard_normal(n_(.3)),200,2400)*env(.3,[(0,1),(.05,.4),(.3,0)])),P+.10,-20,small=-12,name='se apaga la pantalla');fondo(P+.1,b,-28,45,160,[(P+.1,0),(P+.5,1),(b,1)],17,'silencio')
# 10 el rayo dentro del telefono
a,r,f=e_['ojos'],e_['rayo'],e_['sano'];fondo(a,r,-27,45,200,[(a,0),(a+.1,1),(r-.05,1),(r,0)],18,'');carga_s(a+.45,r,-19);rayo_s(r,f-.08,-12)
# el telefono vibra con el rayo
n=n_(f-r-.3);q=np.arange(n)/SR;cubre(r+.1,f-.2,[(r+.1,0),(r+.3,1),(f-.5,.7),(f-.2,0)],norm(np.sin(TAU*155*q)*(np.sin(TAU*24*q)>-.2)),-24,'el telefono vibra')
# 11 ya sano
a,b=e_['sano'],e_['final'];amb('chirping_birds',a,b+.4,-25,1200,8000,0,'mañana',.2,.5);tela(a+.25,-15,20,'se quita el plastico',.4);brillo(a+.9,-15,944,21,'sano');brillo(S('ahora','sano'),-19,630,22)
# 12 los que escriben
a=e_['final'];F2=S('escribiendo','final')+.4;amb('crickets',a,FIN_,-31,2200,7000,0,'noche',.3,.6)
for i in range(9):pop(a+.15+.09*i,-20,1.2+.06*i,'escribiendo' if i==0 else '')
for i in range(int((FIN_-a-.6)/.16)):tecla(a+.6+i*.16+.05*rn_(i),-25,i)
luz_si(F2,-11,1.,'uno enciende la luz');brillo(F2+.1,-16,944,24)
cierra(None,gan=float(os.environ.get('GAN','1.25')))
