"""python muneca_suena.py voz.wav tiempos.json salida.wav [sin] : sonidos de «En este mundo naces con un nombre en la muñeca»"""
import os,math;D0=os.path.dirname(os.path.abspath(__file__));exec(open(D0+'/corto_suena.py').read());exec(open(D0+'/enero_suena.py').read())
e_=E
def S(w,esc_,k=0):
    q=[t for t,x in J['pal'] if x==w and t>=e_[esc_]-.15];return q[k] if len(q)>k else e_[esc_]+1
def nombre_s(t,g,n='',k=1.):   # el nombre se enciende: dos notas y un brillo
    for i,f in enumerate((630,944,1260)):A(modal([f*k,f*2*k],[1.0,.4],[1,.3],1.5,0,i),t+.05*i,g-2*i,.25*(i-1),small=-6,name=n if i==0 else '')
def latido(t,g,n=''):golpe(t,g,g+3,n,50);golpe(t+.14,g-3,g,'',46)
def caja(a,b,g,nombre=''):   # cajita de musica de la cuna
    i=0;t=a+.08
    while t<b-.1:A(modal([944*(1,1.335,1.19,1.5,1.335,1.19,1,1.122)[i%8]*1.0,1888*(1,1.335,1.19,1.5,1.335,1.19,1,1.122)[i%8]],[.5,.2],[1,.3],.8,.05,i),t,g,.3*(-1)**i,small=-6,name=nombre if i==0 else '');t+=.34;i+=1
# 1 naces con un nombre
a,b=e_['nombre'],e_['gemela'];NN=S('nombre','nombre')-.25;caja(a,b,-22,'movil de cuna');nombre_s(NN,-11,'el nombre')
# 2 no es tu alma gemela
a,b=e_['gemela'],e_['romper'];G_=S('gemela','gemela')-.1;tela(a+.15,-19,3);golpe(G_,-10,-8,'no',66);A(modal(np.array([353,333]),[.35,.35],[1,.9],.6,.1,2),G_+.02,-15,small=-8)
# 3 romper
a,b=e_['romper'],e_['tapabas'];RR=S('romper','romper')-.1;t=a+.1;i=0
while t<RR-.35:latido(t,-13,'latido' if i==0 else '');t+=.67;i+=1
golpe(RR,-7,-5,'se rompe',58);A(norm(filt(R(4).standard_normal(n_(.5)),1500,9000)*env(.5,[(0,0),(.003,1),(.07,.4),(.5,0)])),RR,-12,small=-8,name='');copas(RR+.03,-20,'')
# 4 el reloj
a,b=e_['tapabas'],e_['pregunta'];T4=S('reloj','tapabas')-.2;aire(T4-.3,.28,-19,500,2600,0,6,'',.8);tic(T4,-8,.6);madera(T4+.01,-14,1.4,1,'se pone el reloj');amb('clock_tick',T4+.1,b,-22,500,7000,0,'',.05,.1)
# 5 los nombres
a,b=e_['pregunta'],e_['fila'];D_=(b-a-.15)/4
for i in range(4):t=a+.1+i*D_;aire(max(0,t-.02),.18,-17,800,3600,.4,10+i,'',.5);pop(t+.14,-15,.9+.05*i,'hola, soy' if i==0 else '');A(modal(np.array([944,1260])*(1+.06*i),[.14,.12],[1,.8],.3,0,i),t+.36,-17,-.3,small=-9,name='no es' if i==0 else '')
# 6 la fila
a,b=e_['fila'],e_['correr'];amb('laughing',a,b,-34,300,2500,1,'el cafe',.1,.1);ME=S('mano','fila')-.45;tela(ME+.15,-16,12,'te da la mano');A(norm(np.sin(TAU*np.cumsum(np.linspace(315,630,n_(.9)))/SR)*env(.9,[(0,0),(.7,1),(.9,0)])),e_['fila']+max(0,ME-e_['fila'])+.35,-25,small=-8,name='late la muñeca')
# 7 soy Vera
VV=S('vera','gusto')-.1;nombre_s(VV,-12,'Vera',1.122)
# 8 era el nombre
a,b=e_['correr'],e_['helada'];CC=S('correr','correr')-.3;golpe(a+.02,-8,-6,'era el nombre',56);A(norm(filt(R(8).standard_normal(n_(.3)),2500,9000)*env(.3,[(0,0),(.002,1),(.05,.3),(.3,0)])),a+.06,-15,-.3,small=-10,name='se raja el vidrio')
t=a+.35;i=0
while t<b-.25:latido(t,-14,'corazon' if i==0 else '');t+=.42;i+=1
aire(CC,.4,-18,600,3200,.5,15,'la salida',.6)
# 9 helada
a,b=e_['helada'],e_['tuyo'];H=S('helada','helada')-.15;MI=S('mirando','helada')-.15;A(modal(np.array([2360,3540,4720]),[.8,.6,.4],[1,.6,.4],1.2,.3,9),H,-17,small=-6,name='helada');fondo(H,b,-28,60,240,[(H,0),(H+.3,1),(b-.1,1),(b,0)],16,'');tela(MI,-19,17)
# 10 el tuyo
a,b=e_['tuyo'],e_['cafe'];golpe(a+.1,-11,-8,'el tuyo',52);nombre_s(a+.12,-10,'',1.0)
# 11 el cafe
a,b=e_['cafe'],e_['anos'];AS=S('asi','cafe')-.2;TC=S('tomaron','cafe')+.25;amb('laughing',a,b,-34,300,2500,1,'',.1,.3);brillo(AS,-16,944,18,'y aun asi');A(modal(np.array([1480,2960,4200]),[.25,.15,.08],[1,.5,.3],.5,.3,1),TC,-12,0,small=-8,name='chocan las tazas')
# 12 cincuenta años
a,b=e_['anos'],e_['regla'];CE=S('cerro','anos')-.2;amb('wind',a,e_['completo'],-26,150,1800,0,'atardecer',.4,.3);amb('crickets',a,e_['completo'],-32,2200,7000,0,'',.5,.3);q=tt(1.2);A(norm(np.sin(TAU*np.cumsum(np.interp(q,[0,1.2],[630,315]))/SR)*env(1.2,[(0,0),(.3,1),(1.2,0)])),CE+.1,-21,small=-5,name='cierra los ojos')
# 13 la regla
a,b=e_['regla'],e_['completo'];RG=S('regla','regla')-.2;gota(RG,-10,.8,'una lagrima');nombre_s(RG+.06,-15,'')
# 14 completo
a,b=e_['completo'],e_['final'];CO=S('completo','completo')-.55
for i in range(4):madera(a+.25+(CO-a-.3)*i/4,-17,1.3+.1*i,i,'los pedazos' if i==0 else '')
for i in range(5):A(modal([630*(1,1.26,1.5,2,2.52)[i],1260*(1,1.26,1.5,2,2.52)[i]],[1.0,.4],[1,.25],1.6,0,i),CO+.07*i,-13,.3*np.sin(i*2),small=-5,name='completo' if i==0 else '')
latido(CO+.5,-13);latido(CO+1.25,-13)
# 15 y tu
a=e_['final'];F_=S('nombre','final')-.2;
for i_,n_m in enumerate(('Ana','Luis','Sofía','José','Camila')):
    for q_ in range(len(n_m)):tic(F_+.30+.37*i_+.126*q_/len(n_m),-25,1.2+.05*(q_%3),.15)
caja(a+.3,FIN_-.3,-25,'');aire(a+.1,.5,-18,500,2600,.3,22,'tu muñeca',.6)
for i in range(int((FIN_-a-.8)/.83)):tic(a+.7+.83*i,-22,1.2)
nombre_s(F_,-15,'que nombre')
cierra(None,gan=float(os.environ.get('GAN','1.25')))
