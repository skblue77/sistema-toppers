"""python mono_suena.py voz.wav tiempos.json salida.wav [sin] : sonidos de «una trampa sin puerta, sin cuerda, sin nada» (mono, coco y arroz)"""
import os,math;D0=os.path.dirname(os.path.abspath(__file__));exec(open(D0+'/corto_suena.py').read());exec(open(D0+'/enero_suena.py').read())
e_=E
def S(w,esc_,k=0):
    q=[t for t,x in J['pal'] if x==w and t>=e_[esc_]-.15];return q[k] if len(q)>k else e_[esc_]+1
def selva(a,b,g=-27,dia=0):
    amb('crickets',a,b,g-2,2000,7000,0,'selva de noche' if not dia else '',.15,.2)
    if dia:amb('chirping_birds',a,b,g,1500,8000,0,'amanece en la selva',.3,.3)
    else:amb('wind',a,b,g-4,120,1200,0,'',.2,.2)
def coco(t,g,n='',k=.8):madera(t,g,k,int(t*5)%7,n);A(modal([330*k,505*k,820*k],[.07,.05,.03],[1,.7,.4],.2,.3,int(t*9)),t,g-3,small=-12)
def granos(a,b,g,n='',k=16):
    for i in range(k):
        t=a+(b-a)*((i+.5)/k)+.02*np.sin(i*7);A(norm(filt(R(i+int(a*3)).standard_normal(n_(.03)),2600+300*(i%5),9500)*env(.03,[(0,0),(.001,1),(.03,0)])),t,g-3*(i%3),.25*np.sin(i*3),small=-16,name=n if i==0 else '')
def mono_g(t,g,n='',k=1.,d=.28):   # chillido de mono de dibujos: silbido que sube y baja
    q=tt(d);f=np.interp(q,[0,d*.3,d*.7,d],[620*k,1180*k,980*k,560*k])*(1+.05*np.sin(TAU*24*q));A(norm((np.sin(TAU*np.cumsum(f)/SR)+.45*np.sin(TAU*np.cumsum(2*f)/SR)+.2*np.sin(TAU*np.cumsum(3*f)/SR))*env(d,[(0,0),(.03,1),(d*.7,.8),(d,0)])),t,g,-.1,small=-9,name=n)
def latido(t,g,n=''):golpe(t,g,g+3,n,50);golpe(t+.14,g-3,g,'',46)
def jalon(t,g,n=''):coco(t,g,n,.7);aire(t-.12 if t>.12 else t,.16,g-6,500,1600,0,int(t*10)%80,'',.8)
# 1 la trampa
a,b=e_['sin'],e_['falla'];selva(a,e_['coco'],-25);fondo(a,b,-25,45,190,[(a,0),(a+1.2,.8),(b-.1,1),(b,0)],3,'algo no esta bien')
for w,n in(('puerta','sin puerta'),('cuerda','sin cuerda')):
    T=S(w,'sin')-.3;pop(T,-14,.9);aire(T+.3,.18,-16,900,4200,.3*(1 if w=='cuerda' else -1),9,n,.5)
pop(S('nada','sin')-.15,-15,1.1,'sin nada')
# 2 nunca falla
a,b=e_['falla'],e_['coco'];F_=S('falla','falla')-.3;golpe(a+.02,-9,-7,'atrapado',58);mono_g(F_,-15,'el mono grita');mono_g(F_+.34,-17,'',1.1,.24)
for i in range(3):jalon(F_+.1+.26*i,-14-i)
# 3 el coco
a,b=e_['coco'],e_['arroz'];A_=S('agujero','coco')-.35;coco(a+.1,-13,'el coco');coco(a+.62,-16,'',.9);A(norm(filt(R(5).standard_normal(n_(.32)),300,2600)*env(.32,[(0,0),(.04,1),(.28,.8),(.32,0)])*(1+.6*np.sign(np.sin(TAU*46*tt(.32))))),A_,-17,small=-12,name='le abren un agujero');pop(A_+.34,-10,.75,'')
# 4 el arroz
a,b=e_['arroz'],e_['entra'];A_=S('punado','arroz')-.45;granos(A_+.35,min(b-.1,A_+1.5),-14,'cae el arroz',26)
# 5 entra
a,b=e_['entra'],e_['puno'];E_=S('entra','entra')-.5;tela(a+.3,-18,11);aire(a+.25,max(.3,E_+.2-a),-17,350,1500,0,12,'entra la mano',.7);granos(E_+.45,E_+.8,-17,'',6)
# 6 el puño
a,b=e_['puno'],e_['jala'];C_=S('cerrado','puno')-.35;S_=S('no','puno')-.35;granos(C_-.05,C_+.3,-14,'aprieta el arroz',9);golpe(C_+.2,-14,-11,'',90);tela(C_+.5,-19,14);t=S_+.1;i=0
while t<b-.1:jalon(t,-9-i,'no sale' if i==0 else '');t+=.84/2;i+=1
# 7 jala, se enoja, se cansa
a,b=e_['jala'],e_['selva'];EN=S('enoja','jala')-.3;CA=S('cansa','jala')-.3;t=a+.15;i=0
while t<EN-.1:jalon(t,-12,'jala' if i==0 else '');t+=.35;i+=1
mono_g(EN+.05,-13,'se enoja',.85,.34);t=EN+.1
while t<CA-.1:golpe(t,-13,-10,'',80);t+=.225
aire(CA+.05,.9,-15,900,250,0,21,'se cansa',.25)
# 8 la selva entera
a,b=e_['selva'],e_['amanece'];selva(a,b,-29);amb('wind',a,b,-24,400,5200,0,'la cascada lejos',.6,.3)
for i,f in enumerate((472,630,708,944,1260)):A(modal([f,f*2],[1.1,.4],[1,.25],1.6,.03,i),a+.3+.16*i,-20,.3*np.sin(i*2),small=-3,name='toda la selva' if i==0 else '')
# 9 amanece, pasos
a,b=e_['amanece'],e_['abrir'];selva(a,e_['rias'],-27,1);P_=S('pasos','amanece')-.7;t=P_+.28;i=0
while t<b-.05:golpe(t,-8+i,-6+i,'los pasos del cazador' if i==0 else '',64);granos(t,t+.12,-17,'',4);t+=.55;i+=1
# 10 abrir la mano
a,b=e_['abrir'],e_['rias'];AB=S('abrir','abrir')-.25;t=a+.3;i=0
while t<AB-.2:latido(t,-14,'corazon' if i==0 else '');t+=.72;i+=1
brillo(AB,-14,630,22,'abrir la mano')
# 11 no te rias
a,b=e_['rias'],e_['chat'];Q_=S('que','rias')-.2;amb('crickets',a,e_['quedan'],-33,2200,7000,0,'tu cuarto',.3,.3);golpe(a+.05,-13,-11,'no te rias',60);coco(Q_+.65,-12,'tu coco');coco(Q_+1.5,-15)
# 12-14 chat, foto, clave
a=e_['chat'];aire(a,.3,-18,400,2000,0,31,'',.6);pop(S('fijado','chat')-.2,-13,1.0,'chat fijado');coco(a+1.2,-18)
a=e_['foto'];aire(a,.3,-18,400,2000,-.3,32,'',.6);F_=S('favoritos','foto')-.25;A(modal([944,1888],[.5,.2],[1,.3],.8,0,2),F_,-15,small=-6,name='favoritos');latido(F_+.1,-13)
a=e_['clave'];aire(a,.3,-18,400,2000,.3,33,'',.6);SU=S('su','clave')-.2;p=max(.2,(SU-a-.4)/4)
for i in range(4):tic(a+.25+p*(i+1),-11,1.1);A(modal([630*(1,1.12,1.26,1.5)[i]],[.12],[1],.2,0,i),a+.25+p*(i+1),-19,small=-10,name='la clave' if i==0 else '')
golpe(SU,-12,-9,'su fecha',56)
# 15 nadie te tiene amarrado
a,b=e_['nadie'],e_['fue'];tela(a+.4,-16,41);A(norm(filt(R(42).standard_normal(n_(.5)),250,1800)*env(.5,[(0,0),(.2,1),(.5,0)])),a+.45,-20,-.3,small=-12,name='la cuerda suelta')
# 16 se fue
a,b=e_['fue'],e_['quedan'];d=b-a
for i in range(5):tela(a+.2+(i+1)*(d-.5)/5,-15,44+i);aire(a+.2+(i+1)*(d-.5)/5,.3,-20,700,3000,-.4,45+i,'pasan los meses' if i==0 else '',.4)
# 17 solo quedan
a,b=e_['quedan'],e_['abrio'];A(modal([118,236,354],[1.2,.6,.3],[1,.5,.2],2.0,.05,3),a+.05,-13,small=-3,name='una luz sola');granos(S('arroz','quedan')-.2,S('arroz','quedan')+.3,-16,'y el arroz',6)
# 18 si la abrio
a,b=e_['abrio'],e_['toca'];SI=S('si','abrio')-.35;selva(a,b,-27,1);granos(SI+.1,SI+.6,-11,'suelta el arroz',16);aire(SI+.28,.5,-12,400,3400,0,51,'sale la mano',.7);pop(SI+.72,-9,.8);aire(SI+.78,.9,-14,300,2200,.3,52,'libre',.5);mono_g(SI+.95,-17,'',1.15,.3)
# 19 te toca
a,b=e_['toca'],e_['final'];latido(a+.1,-11,'te toca');latido(a+.72,-11)
# 20 final
a=e_['final'];P_=S('puno','final')+.55;t=a+.3;i=0
while t<P_-.3:latido(t,-14);t+=.8
granos(P_+.05,P_+.5,-12,'abres la mano',14);aire(P_+.5,1.0,-13,350,4200,0,61,'sale',.8)
for i in range(7):tela(P_+.3+.13*i,-19-i,62+i)
for i,f in enumerate((315,397,472,630,794,944,1260)):A(modal([f,f*2],[1.3,.4],[1,.25],1.9,.02,i),P_+.12+.11*i,-15,.35*np.sin(i*2),small=-3,name='libre' if i==0 else '')
aire(P_+1.95,.7,-14,500,5200,0,67,'sale al cielo',.5);amb('chirping_birds',P_+2.1,FIN_,-22,1200,8000,0,'cielo abierto',.3,.4)
for i in range(9):tela(P_+2.15+.15*i,-21-.5*i,71+i)
cierra(None,gan=float(os.environ.get('GAN','1.25')))
