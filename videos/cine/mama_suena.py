"""python mama_suena.py voz.wav tiempos.json salida.wav [sin] : sonidos de «Tu mama supo que terminaste»"""
import os,math;D0=os.path.dirname(os.path.abspath(__file__));exec(open(D0+'/corto_suena.py').read());exec(open(D0+'/enero_suena.py').read())
e_=E
def S(w,esc_,k=0):
    q=[t for t,x in J['pal'] if x==w and t>=e_[esc_]-.15];return q[k] if len(q)>k else e_[esc_]+1
def casa(a,b,g,nombre='',f=.1):fondo(a,b,g,70,320,[(a,0),(a+f,1),(b-.1,1),(b,0)],5,nombre)
def toc(t,g,nombre=''):madera(t,g,.55,3,nombre);golpe(t,g-3,g-2,'',95)
# 1 la cocina
a,b=e_['supo'],e_['puerta'];P=S('no','supo')-.2;amb('water_drops',a,b,-26,300,7000,0,'el fregadero',.1,.2) if 'water_drops' in CC0 else None;casa(a,b,-29,'la cocina');pasos(tuple(np.arange(a+.1,b-.15,.52)),-19,s=3,nombre='pasas sin hablar');A(modal(np.array([1480,2960,4200]),[.25,.15,.08],[1,.5,.3],.5,.3,1),P,-19,.1,small=-9,name='deja el plato')
# 2 la puerta despacio y los portazos
a,b=e_['puerta'],e_['toco'];N=S('nunca','puerta')-.12;amb('door',a+.05,min(N,a+1.3),-17,150,4000,0,'cierra despacio',.05,.2);tic(a+(N-a)*.72,-14,.35)
for i in range(4):
    t=N+.34*i+.11
    if t<b:golpe(t,-7,-5,'¡pam!' if i==0 else '',70+5*i);madera(t,-9,.6,i);A(norm(filt(R(80+i).standard_normal(n_(.25)),120,2600)*env(.25,[(0,0),(.003,1),(.06,.3),(.25,0)])),t,-10,small=-9)
# 3 toca dos veces
a,b=e_['toco'],e_['plato'];K=S('dos','toco')-.16;casa(a,b,-29);toc(K,-8,'toca dos veces');toc(K+.34,-9)
# 4 el plato al piso
a,b=e_['plato'],e_['sento'];A(modal(np.array([1320,2640,3900]),[.3,.2,.1],[1,.5,.3],.6,.3,2),a+.44,-13,0,small=-9,name='el plato en el piso');madera(a+.45,-17,.7,4);tela(a+.1,-20,5);tela(a+.6,-20,6)
# 5 se sienta
a,b=e_['sento'],e_['nodijo'];tela(a+.15,-15,7,'se sienta',.45);golpe(a+.45,-18,-16,'',80);casa(a,b,-29);amb('crickets',a,b,-34,2200,7000,0,'',.1,.1)
# 6 lo que no dijo
a,b=e_['nodijo'],e_['frio'];AA=S('te','nodijo')-.15;BB=S('ya','nodijo')-.15;SS=S('solo','nodijo')-.1;casa(a,b,-29)
for t in(AA,BB):pop(t,-15,.9,'');aire(t+.5,.26,-17,1500,5200,.3,8,'lo tacha',.5)
aire(SS,.5,-22,2400,500,0,9,'se va',.5)
# 7 se te va a enfriar
a,b=e_['frio'],e_['sombra'];casa(a,b,-30)
# 8 la sombra
a,b=e_['sombra'],e_['horas'];amb('crickets',a,e_['manana'],-31,2200,7000,0,'noche',.2,.3);tela(S('debajo','sombra')-.3,-18,11,'te asomas')
# 9 las horas
a,b=e_['horas'],e_['manana'];H=[a+.02,S('doce','horas')-.3,S('dos','horas')-.3];amb('clock_tick',a,b,-22,500,7000,0,'reloj',.1,.1)
for i,t in enumerate(H):A(modal(np.array([392,784,1180])*(1,.944,.891)[i],[.9,.5,.2],[1,.4,.2],1.4,.1,i),t,-15,0,small=-6,name='las diez' if i==0 else '')
if 'snoring' in CC0:amb('snoring',H[2]+.1,b,-30,120,1800,0,'se duerme',.2,.2)
# 10 la mañana
a,b=e_['manana'],e_['dormida'];AB=S('abriste','manana')-.35;amb('chirping_birds',a,e_['rogaste'],-27,1200,8000,0,'amanece',.3,.2);amb('door',AB,AB+1.1,-17,150,4500,0,'abres',.03,.3);brillo(AB+.35,-19,630,12)
# 11 dormida
a,b=e_['dormida'],e_['rogaste'];MM=S('mano','dormida')-.2;brillo(MM+.2,-16,944,13,'la mano en la puerta')
# 12 le rogaste
a,b=e_['rogaste'],e_['quedo'];d=b-a
for i in range(4):t=a+.05+i*(d-.9)/4;aire(t-.03,.15,-20,900,4200,.3,20+i,'',.6);pop(t+.06,-14,1.25+.05*i,'mensajes' if i==0 else '')
fondo(a,b,-29,45,180,[(a,0),(a+.1,1),(b-.1,1),(b,0)],14,'')
# 13 la que se quedo
a,b=e_['quedo'],e_['final'];amb('chirping_birds',a,FIN_,-28,1200,8000,0,'',.3,.6);tela(a+.25,-14,15,'la tapas con la cobija',.7);brillo(S('quedo','quedo')-.1,-16,630,16)
# 14 comen juntos
a=e_['final'];EE=S('ella','final')-.15
for i in range(int((FIN_-a-.5)/.75)):A(modal(np.array([2200,3900,5600])*(1+.04*(i%3)),[.10,.06,.04],[1,.5,.3],.2,.2,i),a+.25+.75*i,-22,.3*(-1)**i,small=-10,name='cucharas' if i==0 else '')
brillo(EE+.1,-17,944,17,'se miran')
cierra(None,gan=float(os.environ.get('GAN','1.25')))
