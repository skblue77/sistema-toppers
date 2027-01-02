"""python olvido_suena.py voz.wav tiempos.json salida.wav [sin] : sonidos de «En este pueblo, cada 1 de enero, olvidas a una persona»"""
import os,math;D0=os.path.dirname(os.path.abspath(__file__));exec(open(D0+'/corto_suena.py').read());exec(open(D0+'/enero_suena.py').read())
e_=E
def S(w,esc_,k=0):
    q=[t for t,x in J['pal'] if x==w and t>=e_[esc_]-.15];return q[k] if len(q)>k else e_[esc_]+1
def sello_s(t,g,nombre=''):golpe(t,g,g+1,nombre,78);madera(t,g-2,.8,1);tic(t+.005,g-2,.45)
def hoja_s(t,g,s=0,nombre=''):A(norm(filt(R(60+s).standard_normal(n_(.42)),900,7000)*env(.42,[(0,0),(.05,.5),(.16,1),(.22,.3),(.30,.9),(.42,0)])),t,g,.2,small=-14,name=nombre)
# 1 sellos
a,b=e_['sello'],e_['plaza'];sello_s(a+.50,-7,'sello: olvidado');sello_s(a+1.84,-8,'otro sello');aire(a+.22,.26,-20,300,1800,0,1,'',.7);hoja_s(a+1.12,-17,0,'papel');aire(a+1.58,.25,-21,300,1800,0,2,'',.7)
for i in range(3):brillo(a+.62+.0*i,-24-i,472,3+i)
# 2 plaza
a,b=e_['plaza'],e_['quieras'];amb('wind',a,b,-25,150,2200,0,'madrugada',.1,.2);amb('crickets',a,b,-30,2200,7000,0,fa=.1,fb=.2);pasos((a+.3,a+.9,a+1.4),-21,s=5)
# 3 ruleta de caras
a,b=e_['quieras'],e_['nombre1'];n=10;prev=-1
for i in range(200):
    t=i/199*(b-a);x=min(1,t/((b-a)*.8));T=int((x*x*(3-2*x))*9.99)
    if T!=prev:tic(a+t,-12,.8+.04*T);A(modal(np.array([472,944])*(1+.06*T),[.07,.03],[1,.3],.3,.2,T),a+t,-17,small=-10,name='la que tu quieras' if prev<0 else '');prev=T
# 4 dices su nombre
a,b=e_['nombre1'],e_['puerta'];fondo(a,b,-28,80,500,[(a,0),(a+.1,1),(b-.1,1),(b,0)],6,'la oficina');brillo(a+.60,-13,944,7,'sale su nombre');aire(a+1.0,1.0,-20,700,3800,.5,8,'vuela al libro',.5)
# 5 la otra puerta
a,b=e_['puerta'],e_['fila'];amb('door',a,a+1.2,-16,150,5000,0,'la puerta',.02,.3);amb('chirping_birds',a,b,-27,1200,8000,0,'mañana',.2,.2);pasos(tuple(np.arange(a+.25,b-.1,.35)),-16,s=20,nombre='pasa de largo');aire(a+(b-a)*.45,.7,-20,2500,500,.2,9,'ya no la conoce',.5)
# 6 la fila
a,b=e_['fila'],e_['cuarenta'];amb('wind',a,b,-25,150,2200,1,'frio',.1,.2);z=a+.16;golpe(z,-13,-11,'las seis',90)
for i in range(3):A(norm(fade(esc(CC0['church_bells'][1],lo=150,hi=5000)[:n_(1.5)],.01,.9)),z+.02+.55*i,-19-2*i,0,small=-8) if i==0 else tic(z+.5*i,-14,.6)
tela(a+1.1,-22,3);tela(a+1.6,-23,4)
# 7 el 47
a,b=e_['cuarenta'],e_['pase'];TA=S('tres','cuarenta');pop(a+.02,-12,.9,'numero 47')
for i in range(3):
    t=TA+i*(b-TA-.3)/3
    if t<b-.1:golpe(t,-15,-13,'pasa un año' if i==0 else '',70+12*i);brillo(t+.02,-20,472*(1,1.335,1.5)[i],i);aire(t-.12,.3,-18,300,3000,.3*(-1)**i,30+i,'',.5)
for i in range(int((b-TA)/.17)):pasos((TA+i*.17,),-21,s=40+i)
# 8 pase usted
a,b=e_['pase'],e_['aguanto'];amb('chirping_birds',a,b,-30,1200,8000,1,fa=.1,fb=.1);pasos(tuple(np.arange(a+.1,b,.31)),-17,s=70,nombre='pasan');tela(a+.15,-18,12);tela(S('pase','pase',1)-.1,-18,13)
# 9 ya no aguanto
a,b=e_['aguanto'],e_['quien'];T1=a+(b-a)*.52;fondo(a,b,-29,120,700,[(a,0),(a+.1,1),(b-.1,1),(b,0)],14,'');golpe(T1,-8,-6,'ya no aguanto',82);madera(T1,-9,.7,3);madera(T1+.06,-12,.9,4);copas(T1+.03,-24,'')
# 10 a quien vienes a olvidar
a,b=e_['quien'],e_['bajito'];fondo(a,e_['bajito'],-29,80,400,[(a,0),(a+.3,1),(b-.2,1),(b,0)],15,'silencio');amb('clock_tick',a,b,-27,500,7000,0,'reloj',.1,.1)
# 11 bajito
a,b=e_['bajito'],e_['libro'];t=S('nombre','bajito')-.1;brillo(t+.05,-16,630,16,'el nombre');amb('wind',a,b,-29,150,1600,0,fa=.2,fb=.2)
# 12 el libro
a,b=e_['libro'],e_['vino'];golpe(a+.12,-14,-12,'el libro',80);hoja_s(a+.05,-15,1);hoja_s(S('hoja','libro')-.25,-11,2,'una hoja');hoja_s(S('otra','libro')-.30,-11,3,'otra hoja');t=S('quedo','libro');fondo(t,b,-30,40,160,[(t,0),(t+.3,1),(b,1)],17,'se queda callada')
# 13 ella ya vino
a,b=e_['vino'],e_['primera'];T2=S('olvidarte','vino')-.15;hoja_s(a+.02,-17,4);aire(T2-.1,.3,-16,300,2600,0,18,'su foto',.5);pop(T2-.05,-13,.8);sello_s(T2+.70,-5,'sello: olvidado');fondo(T2+.7,b+1.5,-25,38,110,[(T2+.7,1),(b+.5,.6),(b+1.5,0)],19,'')
# 14 la primera de la fila
a,b=e_['primera'],e_['doblo'];amb('wind',a,b,-23,150,2200,0,'sola, de madrugada',.2,.3);gota(a+1.0,-20,.8,'una lagrima')
# 15 dobla el papelito
a,b=e_['doblo'],e_['acordarse'];T3=S('guardo','doblo')-.15;hoja_s(a+.25,-14,5,'dobla el papelito');hoja_s(a+.75,-16,6);tela(T3+.05,-15,20,'al pecho');brillo(T3+.25,-16,630,21)
# 16 alguien tiene que acordarse
a,b=e_['acordarse'],e_['final'];T4=S('alguien','acordarse')
for i in range(4):hoja_s(T4-.12+.18*i,-19,7+i);A(modal([630*(1,1.26,1.5,2)[i],1260*(1,1.26,1.5,2)[i]],[.6,.2],[1,.25],1.1,0,i),T4-.06+.18*i,-15,.35*(-1)**i,small=-7,name='los recuerdos' if i==0 else '')
# 17 y tu
a=e_['final'];T5=S('quien','final')-.1;A(modal(np.array([1888,3776]),[.9,.35],[1,.3],1.2,0,22),a+.06,-13,small=-6,name='siguiente');hoja_s(T5,-14,12,'te da la tarjeta');madera(T5+.45,-15,.9,23);fondo(a,FIN_,-29,80,400,[(a,0),(a+.3,1),(FIN_-.5,1),(FIN_,0)],24,'');amb('clock_tick',a,FIN_,-26,500,7000,0,'reloj',.3,.5)
cierra(None,gan=float(os.environ.get('GAN','1.25')))
