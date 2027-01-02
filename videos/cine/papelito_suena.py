"""python papelito_suena.py voz.wav tiempos.json salida.wav [sin] : sonidos de «Toda la clase supo que te gustaba, menos ella»"""
import os,math;D0=os.path.dirname(os.path.abspath(__file__));exec(open(D0+'/corto_suena.py').read());exec(open(D0+'/enero_suena.py').read())
e_=E
def S(w,esc_,k=0):
    q=[t for t,x in J['pal'] if x==w and t>=e_[esc_]-.15];return q[k] if len(q)>k else e_[esc_]+1
def hoja_s(t,g,s=0,nombre=''):A(norm(filt(R(60+s).standard_normal(n_(.42)),900,7000)*env(.42,[(0,0),(.05,.5),(.16,1),(.22,.3),(.30,.9),(.42,0)])),t,g,.2,small=-14,name=nombre)
def lapiz(a,b,g,s=0,nombre=''):   # lapiz sobre papel
    n=n_(b-a);q=np.arange(n)/SR;cubre(a,b,[(a,0),(a+.03,1),(b-.05,1),(b,0)],norm(filt(R(70+s).standard_normal(n),1800,6500)*(.35+.65*np.abs(np.sin(TAU*(3.3+.4*s)*q+np.sin(TAU*1.3*q))))),g,nombre)
def risas(a,b,g,v=0,nombre='risas'):amb('laughing',a,b,g,300,4200,v,nombre,.05,.15)
def cuchi(a,b,g,nombre='cuchicheos'):
    n=n_(b-a);q=np.arange(n)/SR;cubre(a,b,[(a,0),(a+.1,1),(b-.12,1),(b,0)],norm(sum(filt(R(80+i).standard_normal(n),900+500*i,2600+900*i)*np.clip(np.sin(TAU*(3.1+.7*i)*q+i*2)+.3*np.sin(TAU*7*q+i),0,1) for i in range(3))),g,nombre)
# 1 toda la clase
a,b=e_['menos'],e_['doblaste'];MM=S('menos','menos')-.15;cuchi(a,MM+.2,-22);risas(a+.3,MM+.1,-29,0,'')
for i in range(4):pop(a+.3+.45*i,-23,1.2+.08*i)
brillo(MM+.1,-17,944,2,'ella ni cuenta')
# 2 el papel
a,b=e_['doblaste'],e_['manos'];P=S('pusiste','doblaste')-.15;hoja_s(a+.15,-12,1,'dobla el papel');hoja_s(a+.15+(P-a)*.5,-12,2);lapiz(P+.05,P+.55,-17,0,'escribe su nombre');pop(P+.6,-15,1.3)
# 3 seis manos
a,b=e_['manos'],e_['cuenta'];d=b-a
for i in range(7):
    t=a+.3+(i+.95)/7*(d-1.0)
    if t<b-.05:tic(t,-15,.7+.06*i);A(modal([472*2**(i*2/12)],[.16],[1],.25,0,i),t,-18,.3*(-1)**i,small=-9,name='de mano en mano' if i==0 else '')
# 4 una dos tres cuatro
a,b=e_['cuenta'],e_['quinta']
for i,w in enumerate(('una','dos','tres','cuatro')):
    t=max(a,S(w,'cuenta')-.08);aire(max(0,t-.06),.24,-17,700,3600,.4*(-1)**i,20+i,'',.5);hoja_s(t+.06,-19,3+i);golpe(t+.1,-17,-15,w if i==0 else '',90+8*i)
# 5 la quinta
a,b=e_['quinta'],e_['alta'];AL=S('alguien','quinta')-.1;fondo(a,b,-25,60,240,[(a,0),(a+.1,1),(b-.1,1),(b,0)],7,'');golpe(a+.05,-13,-11,'la quinta',60);hoja_s(AL,-9,8,'lo abre');hoja_s(AL+.22,-12,9)
# 6 en voz alta
a,b=e_['alta'],e_['voltearon'];madera(a+.02,-13,.7,1,'se sube a la silla');aire(a+.2,.25,-16,400,2600,0,10,'',.5);pop(a+.35,-11,.7,'me gustas, Vera');risas(a+.5,b+.2,-19,1)
# 7 voltean
a,b=e_['voltearon'],e_['cuaderno'];VV=S('voltearon','voltearon')-.15;aire(VV-.05,.35,-12,250,2200,0,11,'todos voltean',.5);golpe(VV+.22,-10,-8,'',50);fondo(VV+.2,b,-25,45,160,[(VV+.2,0),(VV+.5,1),(b-.05,1),(b,0)],12,'')
for i in range(3):
    t=VV+.5+.55*i
    if t<b-.25:golpe(t,-15,-12,'latido' if i==0 else '',48);golpe(t+.14,-18,-15,'',44)
# 8 su cuaderno
a,b=e_['cuaderno'],e_['broma'];C=S('cuaderno','cuaderno')-.2;lapiz(max(a+.1,C-.9),b-.1,-23,1,'escribe');amb('clock_tick',a,b,-29,500,7000,0,'',.1,.1)
# 9 broma
a,b=e_['broma'],e_['anos'];B=S('broma','broma')-.2;pop(B,-13,.9,'era broma');risas(B+.1,b,-23,0,'');gota(a+.3,-22,1.,'sudor')
# 10 en años
a,b=e_['anos'],e_['diez'];AN=S('anos','anos')-.2;aire(a+.1,b-a-.2,-22,1400,200,0,13,'pasan los años',.5)
n=10
for i in range(n):tic(a+.35+(AN+.35-a-.35)*i/n,-16-.3*i,1.-.04*i)
amb('wind',a,b,-28,150,1500,0,'polvo',.3,.2)
# 11 diez años despues
a,b=e_['diez'],e_['enseno'];EN=S('encontraste','diez')-.25;amb('laughing',a,b,-34,300,2500,1,'el cafe',.2,.2);A(modal(np.array([1888,2832]),[.5,.3],[1,.5],.8,.1,3),a+.1,-19,.3,small=-7,name='la puerta del cafe');brillo(EN+.05,-13,944,6,'la encuentras')
# 12 el cuaderno
a,b=e_['enseno'],e_['tambien'];U=S('ultima','enseno')-.2;P=S('pegado','enseno')-.35;hoja_s(U-.5,-12,14,'abre el cuaderno')
for i in range(7):hoja_s(U+(P-U-.05)*i/7,-16,15+i)
brillo(P,-12,944,8,'tu papel');tela(P,-20,9)
# 13 yo tambien
a,b=e_['tambien'],e_['final'];Y=S('yo','tambien')-.15;PE=S('pero','tambien')-.1;lapiz(Y,Y+.75,-16,2,'yo tambien');lapiz(PE,b-.5,-20,3);gota(b-.75,-17,.9,'una lagrima')
# 14 de mano a mano
a=e_['final'];V_=S('vez','final')-.2;NO=S('no','final')-.15;amb('laughing',a,FIN_,-35,300,2500,1,'',.3,.5);tela(V_+.1,-18,24,'se lo da en la mano');hoja_s(NO+.4,-12,25,'ella lo abre');brillo(NO+.65,-12,944,26)
cierra(None,gan=float(os.environ.get('GAN','1.25')))
