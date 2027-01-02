"""python nube_suena.py voz.wav tiempos.json salida.wav [sin] : sonidos de «este piloto se está cayendo. Y te jura que va derecho»"""
import os,math;D0=os.path.dirname(os.path.abspath(__file__));exec(open(D0+'/corto_suena.py').read());exec(open(D0+'/enero_suena.py').read())
e_=E
def S(w,esc_,k=0):
    q=[t for t,x in J['pal'] if x==w and t>=e_[esc_]-.15];return q[k] if len(q)>k else e_[esc_]+1
def motor(a,b,g,f0,f1=None,nombre=''):   # motor de avion de helice: pulsos graves parejos con aire
    f1=f1 or f0;d=b-a;q=tt(d);f=np.interp(q,[0,d],[f0,f1]);p=TAU*np.cumsum(f)/SR;x=(np.sin(p)+.6*np.sin(2*p+.4)+.45*np.sin(3*p+1)+.25*np.sin(4*p))*(1+.35*np.sin(p/4));r=filt(R(int(a*7)%90).standard_normal(len(q)),200,1400)*.35*(1+.6*np.sin(p/2));A(norm(filt(x+r*2,60,2600)*env(d,[(0,0),(.12,1),(d-.2,1),(d,0)])),a,g,small=-14,name=nombre)
def viento(a,b,g,nombre='',lo=150,hi=2600):amb('wind',a,b,g,lo,hi,0,nombre,.1,.2)
def alarma(a,b,g,nombre='',f=944,cada=.24):
    t=a;i=0
    while t<b-.1:q=tt(cada*.5);A(norm(np.sign(np.sin(TAU*f*(1 if i%2 else .8)*q))*.3+np.sin(TAU*f*(1 if i%2 else .8)*q))*env(cada*.5,[(0,0),(.006,1),(cada*.42,1),(cada*.5,0)]),t,g,small=-14,name=nombre if i==0 else '');t+=cada;i+=1
def latido(t,g,n=''):golpe(t,g,g+3,n,50);golpe(t+.14,g-3,g,'',46)
def burbuja(t,g,n='',k=1.):pop(t,g,k,n)
# 1 se cae
a,b=e_['piloto'],e_['jura'];motor(a,b,-15,118,176,'el avion cae');viento(a,b,-14,'aire fuerte',300,5200);q=tt(b-a);A(norm(np.sin(TAU*np.cumsum(np.interp(q,[0,b-a],[1260,520]))/SR)*env(b-a,[(0,0),(.1,1),(b-a-.1,.8),(b-a,0)])),a,-25,small=-8,name='silbido de caida')
# 2 derecho
a,b=e_['jura'],e_['nube'];D_=S('derecho','jura')-.3;motor(a,b,-20,140,150);viento(a,b,-19,'',300,4200);pop(a+.06,-13,.95,'pulgar arriba');burbuja(D_,-12,'voy derecho')
# 3 la nube
a,b=e_['nube'],e_['cuerpo'];motor(a,b,-25,96,96,'motor lejos');viento(a,b,-23,'dentro de la nube',90,1100)
for w,f in(('cielo',630),('suelo',420)):T=S(w,'nube')-.35;pop(T,-14,f/520);A(norm(np.sin(TAU*np.cumsum(np.interp(tt(.7),[0,.7],[f,f*.72]))/SR)*env(.7,[(0,0),(.05,1),(.7,0)])),T+.5,-21,small=-4,name='no hay '+w)
# 4 el cuerpo
a,b=e_['cuerpo'],e_['oido'];motor(a,b,-26,96,92);viento(a,b,-27,'',90,1100);T=S('siente','cuerpo')-.1;t=T;i=0
while t<b-.25:latido(t,-11,'lo que siente' if i==0 else '');t+=.78;i+=1
# 5 el oido
a,b=e_['oido'],e_['despacio'];T_=S('trampa','oido')-.3;aire(a,.45,-15,300,3000,0,21,'dentro del oido',.5);pop(a+.3,-13,.7)
for i in range(5):gota(a+.55+.29*i,-20,.3*(-1)**i,1+.1*i)
for i,f in enumerate((472,446,420)):A(modal([f,f*2],[.35,.12],[1,.3],.5,.02,i),T_+.13*i,-15,small=-6,name='una trampa' if i==0 else '')
# 6 muy despacio
a,b=e_['despacio'],e_['nada'];motor(a,b,-24,96,90);viento(a,b,-26,'',90,1100);q=tt(b-a);A(norm(np.sin(TAU*np.cumsum(np.interp(q,[0,b-a],[236,315]))/SR)*env(b-a,[(0,0),(.8,1),(b-a-.3,1),(b-a,0)])),a,-27,small=-4,name='se inclina muy lento');i=0;t=a+.3
while t<b-.15:tic(t,-21,.8);t+=.5;i+=1
pop(S('dos','despacio')-.3,-13,1.0,'menos de dos grados')
# 7 nada
a,b=e_['nada'],e_['tablero'];amb('snoring',a,b,-21,120,2200,0,'el oido duerme',.05,.1)
# 8 el tablero
a,b=e_['tablero'],e_['cree'];V_=S('vas','tablero')-.25;alarma(a+.05,V_,-22,'la alarma');alarma(V_,b+.45,-18,'',1060,.2);golpe(V_,-10,-8,'torcido',62);pop(V_+.04,-13,.8)
# 9 le cree a su cuerpo
a,b=e_['cree'],e_['tu'];alarma(b-.0 if b-a<.6 else a+.75,b,-34,'la alarma tapada',520,.24);aire(a+.25,.45,-14,500,2400,.4,31,'la gorra encima',.8);golpe(a+.74,-10,-8,'',82);tela(a+.72,-14,32);latido(S('cuerpo','cree')-.1,-12)
# 10-12 tu y los bordes
a,b=e_['tu'],e_['bordes'];motor(a,b,-26,92,92);viento(a,b,-27,'',90,1100)
a,b=e_['bordes'],e_['veinte'];B_=S('bordes','bordes')-.25;aire(a+.08,max(.4,B_-a+.2),-13,2600,300,0,41,'se aleja el cuadro',.5);golpe(B_+.3,-12,-10,'estaba torcido',70);pop(B_+.32,-13,1.1);A(modal(np.array([944,1260]),[.4,.3],[1,.6],.8,0,3),B_+.36,-17,small=-5)
a,b=e_['veinte'],e_['ella'];I_=S('inclinandose','veinte')-.8;N_=S('no','veinte')-.3;t=I_;i=0
while t<N_-.1:tic(t,-15+min(4,i*.3),1+.03*i);t+=.13;i+=1
q=tt(max(.5,N_-I_));A(norm(np.sin(TAU*np.cumsum(np.interp(q,[0,q[-1]],[236,472]))/SR)*env(q[-1]+1/SR,[(0,0),(.2,.5),(q[-1]-.05,1),(q[-1],0)])[:len(q)]),I_,-22,small=-6,name='veinte segundos inclinandose');golpe(N_,-9,-7,'no te diste cuenta',56)
# 13 ella
a,b=e_['ella'],e_['martes'];A(modal([315,472,630,944],[1.4,1.1,.9,.5],[1,.7,.5,.25],2.2,.02,5),a+.05,-15,small=-2,name='ella')
# 14 martes
a,b=e_['martes'],e_['grado'];M_=S('martes','martes')-.3;tela(a+.1,-15,51,'el calendario');aire(M_+.35,.16,-13,1200,5200,-.2,52,'no fue un martes',.5);aire(M_+.52,.16,-13,1200,5200,.2,53,'',.5)
# 15 un grado por semana
a,b=e_['grado'],e_['dejo'];G_=S('grado','grado')-.1
for i in range(12):t=G_+(b-.35-G_)*i/12;madera(t,-15-.2*i,1.2-.04*i,i,'un grado por semana' if i==0 else '');tic(t+.01,-20,.8)
# 16 los mensajes
a,b=e_['dejo'],e_['conto'];d=b-a
for i in range(4):aviso(a+.18+i*(d-.7)/5,-15-2*i,'mensajes cada vez mas cortos' if i==0 else '',1-.06*i)
# 17 conto
a,b=e_['conto'],e_['bien'];C_=S('contarte','conto')-.2;pop(a+.12,-14,1.0);q=tt(1.6);A(norm(np.sin(TAU*np.cumsum(np.interp(q,[0,1.6],[472,236]))/SR)*env(1.6,[(0,0),(.1,1),(1.6,0)])),C_+.1,-20,small=-4,name='se apaga la charla')
# 18 vamos bien
a,b=e_['bien'],e_['amigos'];pop(a+.18,-13,.95);aire(a+.3,b-a-.3,-17,250,1400,-.3,61,'todo se resbala',.9);V_=S('vamos','bien')-.2;burbuja(V_,-13,'vamos bien');copas(b-.35,-20,'')
# 19 los amigos
a,b=e_['amigos'],e_['exageraban'];T_=S('tablero','amigos')-.3
for i in range(3):golpe(a+.1+.14*i,-16,-14,'los amigos' if i==0 else '',90)
alarma(T_,b+.3,-20,'le avisan',944,.22)
# 20 exageraban
a,b=e_['exageraban'],e_['final'];E_=S('exageraban','exageraban')-.25;alarma(a+.3,E_,-29,'',700,.24);burbuja(E_,-12,'exageran')
for i in range(3):aire(E_+.1+.34*i,.22,-20,600,2600,.3*(-1)**i,71+i,'',.5)
# 21 final
a=e_['final'];V_=S('derecho','final')+.35;motor(a,min(FIN_,V_+.55),-21,110,128,'otra vez en la nube');viento(a,V_,-21,'',200,3200);pop(S('jura','final')-.2,-13,.95);aire(V_-.1,.9,-12,500,4600,0,81,'se abre la nube',.8);golpe(V_+.6,-8,-6,'el mundo de cabeza',56)
q=tt(1.1);A(norm(np.sin(TAU*np.cumsum(np.interp(q,[0,1.1],[420,1260]))/SR)*env(1.1,[(0,0),(.1,1),(.9,.7),(1.1,0)])),V_+.65,-19,small=-5,name='se le va la gorra');viento(V_+.3,FIN_,-16,'cae',300,5200);motor(V_+.55,FIN_,-18,128,210)
cierra(None,gan=float(os.environ.get('GAN','1.25')))
