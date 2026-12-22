"""Banda de efectos de WHY NOT NOW?, atada a los tiempos de la animacion.
uso: python efectos.py musica.wav carpeta_salida      (genera mezcla.wav, solo_efectos.wav y hoja_de_efectos.txt)"""
import sys,os
from sonidos import *
T=47.0;BEAT=.5853;B=lambda n:24.27+BEAT*n;H=BEAT/2
M=Mezcla(T);A=M.add;rr=np.random.default_rng(11)
esc_lluvia=esc('3-157149-A-10',.1,4.9,180);lluvia2=esc('4-164206-A-10',.1,4.9,120);viento=esc('3-117504-A-16',0,5,140,5000);rugido=esc('5-117773-A-16',0,5,90,3000)
P_piedra=golpes(esc('1-155858-E-25',lo=70),.25,.3);P_calle=golpes(esc('3-94343-A-25',lo=80),.3,.25)+golpes(esc('5-244310-A-25',lo=80),.3,.3);P_madera=golpes(esc('4-198962-B-25',lo=60),.35,.3)
def paso(t,P,g,pan=0,k=1.,peso=-8,i=[0],**kw):  # paso real + cuerpo grave corto
    i[0]+=1;s=ritmo(P[(i[0]*5+3)%len(P)],k*(1+.05*rr.uniform(-1,1)));A(s,t-.03/k,g+rr.uniform(-1.2,.8),pan,**kw);A(sub(.14,150,72,.02,.045,1.6,.5),t,g+peso,pan)
def aire(t,kind,dur,g,pan=0,nombre=None,**kw):
    A(filt(respira(kind,dur,int(t*1000)),260),t,g,pan,**kw)
def trueno(t,clip,g,k=1.,pan=0,pre=.05,name='trueno'):
    x=norm(esc(clip,0,5,35));e=np.abs(x);i=int(np.argmax(e>.45));x=x[max(0,i-n_(pre)):];x=ritmo(x,k);A(fade(x,.004,1.2),t-pre/k,g,pan,big=-12,name=name);A(sub(1.6,85,34,.09,.5,2.4,.5),t,g-5)
def whoosh(t,dur,g,f0,f1,f2,pk=.5,bw=.8,pan=0,seed=0,name='',**kw):A(barrido(dur,[(0,f0),(dur*pk,f1),(dur,f2)],bw,[(0,0),(dur*pk*.6,.28),(dur*pk,1),(dur*(pk+(1-pk)*.4),.35),(dur,0)],seed),t-dur*pk,g,pan,name=name,**kw)
def golpe(t,g,f0=120,f1=40,dec=.32,ruido=900,name='golpe'):
    A(sub(1.3,f0,f1,.06,dec,2.6,.45),t,g,name=name);x=filt(rr.standard_normal(n_(.5)),70,ruido)*np.exp(-tt(.5)/.09);A(norm(x),t,g-5,big=-10)
# ============ 1. LA ESCALERA, LA SOMBRA Y LA CADENA (0-5.85) ============
d=6.2;ll=np.stack([bucle(esc_lluvia,d),bucle(esc_lluvia[::-1],d)],1);A(rms(ll,.05)*env(d,[(0,1),(4.1,1),(4.6,.55),(5.85,.75),(5.95,0),(d,0)])[:,None],0,0,name='lluvia')
A(rms(np.stack([bucle(rugido,d),bucle(viento,d)],1),.05)*env(d,[(0,.7),(4,.8),(4.6,1.5),(5.8,2.6),(5.9,0),(d,0)])[:,None],0,-1,name='viento')
trueno(.12,'5-156999-A-19',-3,.92,-.2);trueno(1.75,'4-161519-A-19',-9,1,.3);trueno(2.95,'3-144891-B-19',-9,1,-.3);trueno(4.12,'5-156999-A-19',-5,1.08,.1)
t=tt(4.6);dr=np.tanh(3*(np.sin(TAU*55*t+1.5*np.sin(TAU*.7*t))+.6*np.sin(TAU*82.6*t)+.3*np.sin(TAU*110.7*t)))*(.6+.4*np.sin(TAU*1.7*t));A(norm(filt(dr,60,420))*env(4.6,[(0,.4),(4,1),(4.3,0),(4.6,0)]),0,-19,-.35,name='presencia de la sombra')
for i in range(8):
    q=i*BEAT
    if q>4.05:break
    paso(max(.04,q),P_piedra,-9.5,.25,.93,small=-12,big=-20);A(cadena(.42,9,i,.12),q+.04,-15,.08,small=-10,big=-22)
    if i%2==0:aire(q+.12,'out',.42,-15,.3,small=-14)
    else:aire(q+.05,'in',.36,-18,.3,small=-14)
M.log+= [(0.0,'pasos pesados, cadena y respiracion en cada paso',-10)]
for i in(9.76,10.76,11.76):A(sub(.5,75,40,.05,.16,2.6,.5),(i-9)*2*BEAT,-10,-.4,big=-14,name='paso de la sombra')
A(barrido(.3,[(0,900),(.3,2600)],.7,[(0,0),(.04,1),(.3,0)],5),4.08,-9,.2,small=-10,name='resbalon');A(cadena(.55,26,99,.35),4.16,-8,0,small=-8,big=-16,name='tiron de cadena');aire(4.14,'in',.3,-9,.2,big=-14)
A(barrido(1.8,[(0,350),(1.75,2300),(1.8,2400)],.9,[(0,0),(.5,.22),(1.3,.6),(1.72,1),(1.8,0)],6),4.08,-7,0,name='caida: viento que crece')
# ============ 2. EL CUARTO (5.85-10.8) ============
golpe(6.05,-6,140,48,.16,700,'cae en la cama');A(filt(barrido(.5,[(0,500),(.5,220)],.9,[(0,1),(.1,.5),(.5,0)],8),90),6.05,-9,small=-8)
for i,f in enumerate((182,243,331)):A(modal([f,f*2.4,f*3.9],[.09,.05,.03],[1,.4,.2],.3,0,i),6.09+.045*i,-23,small=-8)
aire(6.22,'in',.36,-9,small=-10,name='jadeo');aire(6.75,'out',.75,-15,small=-10)
A(rms(np.stack([filt(R.standard_normal(n_(5.2)),70,420),filt(R.standard_normal(n_(5.2)),70,420)],1),.0065)*env(5.2,[(0,0),(.4,1),(4.8,1),(5.2,0)])[:,None],5.9,0,name='tono de cuarto')
q=6.95;k=0
while q<9.0:A(toque(k),q,-14+rr.uniform(-2,1),-.12,small=-12);A(barrido(.12,[(0,2600),(.12,4200)],.5,[(0,0),(.03,1),(.12,0)],k),q+.03,-27,-.12);k+=1;q+=1/2.2
M.log+=[(6.95,'toques en la pantalla del celular',-14)]
for i,q in enumerate((7.15,8.05,8.95,9.75)):A(pagina(i),q-.02,-9.5,.35,small=-10,name='hoja del calendario');whoosh(q-.05,.7,-20,300,900,350,.5,1,.1,30+i)
for q,s,g in((8.3,'2-117615-C-48',-17),(9.55,'2-117615-D-48',-19)):
    x=norm(esc(s,0,5,60));i=int(np.argmax(np.abs(x)));A(fade(filt(x[max(0,i-n_(.1)):i+n_(1.7)],70,700),.03,.8),q,g,.45,big=-14,name='fuegos artificiales lejos')
whoosh(10.74,.8,-8,180,1100,500,.8,.9,0,40,name='la camara entra por la puerta',big=-16)
# ============ 3. LA MAMA (10.8-14) ============
hall=norm(esc('4-188033-A-38',0,5,300));TIC=[]
for i in range(5):
    j=n_(.19+i*1.0025);TIC.append(fade(hall[j-n_(.02):j+n_(.12)],.003,.06))
def tic(t,g,pan=.4):A(norm(TIC[int(t)%5]),t,g,pan,small=-10,big=-22)
A(rms(np.stack([filt(R.standard_normal(n_(5.9)),90,300)]*2,1),.005)*env(5.9,[(0,0),(.2,1),(5.6,1),(5.9,0)])[:,None],10.75,0)
kn=norm(esc('1-103999-A-30',0,.24,60))
for i,q in enumerate((11.083,11.25,11.417)):A(ritmo(fade(kn,.002,.08),1+.03*i),q-.03,-7-1.2*(i==1),-.25,small=-7,big=-20,name='toca la puerta')
for q in(11.05,12.05,13.05,14.05):tic(q,-24)
A(barrido(.6,[(0,700),(.3,1500),(.6,600)],.8,[(0,0),(.2,1),(.6,0)],50),11.85,-22,.1,small=-12,name='tela del vestido')
A(modal([1480,2310,3420,4890,6100],[.10,.08,.05,.04,.03],[1,.7,.5,.3,.2],.4,.5,3),12.46,-13,.1,small=-8,name='deja el plato');A(sub(.12,190,110,.02,.03),12.46,-15,.1);A(modal([2650,4210,5900],[.05,.04,.02],[1,.6,.3],.2,.2,4),12.56,-21,.12,small=-8)
A(filt(barrido(1.5,[(0,3600),(1.5,4200)],.5,[(0,0),(.5,1),(1.5,0)],51),2000),12.5,-33)
aire(13.3,'out',.65,-17,.25,small=-9,name='suspiro de la mama')
q=13.1
for k in range(2):A(toque(80+k),q+k*.45,-25,-.45,small=-10)
# ============ 4. EL PAPA, 4:50 AM (14-16.5) ============
g_=esc('4-187769-B-14',.8,4.95,1200);A(rms(filt(g_,1500,7000),.006)*env(len(g_)/SR,[(0,0),(.5,1),(2,1),(2.5,0),(5,0)]),14.0,0,.5,big=-6,name='primeros pajaros, muy lejos')
for q,g in((14.13,-15),(14.33,-11.5)):A(filt(barrido(.12,[(0,420),(.12,250)],.9,[(0,1),(.03,.5),(.12,0)],int(q*100)),100),q,g,-.1,small=-8);A(sub(.16,170,85,.02,.05),q,g-1,-.1)
M.log+=[(14.33,'apoya las zapatillas',-9)]
A(barrido(.55,[(0,500),(.3,1500),(.55,700)],.8,[(0,0),(.25,1),(.55,0)],52),14.72,-19,.1,small=-12);aire(14.95,'out',.5,-18,.15,small=-9,name='se levanta, cansado')
A(modal([720,1190,1830,2950],[.07,.06,.04,.03],[1,.8,.5,.3],.3,.6,9),15.66,-15,.3,small=-8,name='levanta la caja de herramientas');A(cadena(.25,5,77,.3)[:n_(.4)],15.7,-24,.3,small=-8)
for i,q in enumerate((15.82,16.255)):paso(q,P_madera,-8.5-2*i,.3+.2*i,.86,-6,small=-8,big=-20)
M.log+=[(15.82,'botas sobre la madera',-9)]
x=esc('4-107120-A-33',0,5,120);i=int(np.argmax(media(x**2,.5)));A(fade(norm(x[max(0,i-n_(.25)):i+n_(.25)]),.08,.12),16.1,-23,.6,small=-6,big=-14)
A(sub(.35,120,58,.03,.09,2,.6),16.5,-15,.5,small=-6,big=-9,name='se cierra la puerta de calle');A(filt(barrido(.15,[(0,900),(.15,400)],.9,[(0,1),(.15,0)],53),90),16.5,-16,.5,big=-8)
# ============ 5. ESPALDA CON ESPALDA: SIN MUSICA (16.5-18.7) ============
for q in(16.9,17.4,17.9,18.4):tic(q,-19)
M.log+=[(16.9,'reloj del pasillo',-19)]
A(rms(np.stack([filt(R.standard_normal(n_(7)),60,260) for _ in range(2)],1),.0045)*env(7,[(0,0),(.4,1),(6.6,1),(7,0)])[:,None],16.5,0)
sb=banco('llanto')
if sb is None:
    for i,q in enumerate((16.85,17.2,17.5,17.95,18.3)):   # sollozo sintetico: aire + voz que se quiebra
        d=.3;t=tt(d);f0=(430-60*(t/d)+26*np.sin(TAU*9*t))*(1-.05*i/4);p=TAU*np.cumsum(f0)/SR;v=sum(np.sin(h*p)/h**1.1 for h in range(1,14));v=sosfilt(butter(2,[480,1250],'bp',fs=SR,output='sos'),v)+.4*sosfilt(butter(2,[2300,3300],'bp',fs=SR,output='sos'),v)
        A(norm(filt(norm(v)+.9*respira('in',d,i+60),300,4200))*env(d,[(0,0),(.05,.7),(.16,1),(.3,0)]),q,-15-1.2*(i%2),.4,small=-7,big=-20,name='sollozo de la mama (sintetico)')
else:A(sb,16.72,-9,.35,small=-8,big=-20,name='llanto de la mama')
for i in range(4):A(toque(90+i),16.95+i*.5,-26,-.5,small=-10)
# ============ 6. 11:59 - SE APAGA (18.7-21) ============
t=tt(.42);v=np.tanh(3*np.sin(TAU*158*t))*(.75+.25*np.sin(TAU*31*t));A(norm(filt(v,120,2600))*env(.42,[(0,0),(.02,1),(.38,1),(.42,0)]),18.76,-15,small=-14,name='vibra: mensaje de Mom')
for q in(19.3,19.345,19.38):A(norm(filt(rr.standard_normal(n_(.018)),1200,7000)),q,-22,name='')
t=tt(.75);f=70+900*np.exp(-t/.16);p=TAU*np.cumsum(f)/SR;A(norm((np.sin(p)+.25*np.sin(2*p))*np.exp(-t/.26)),19.42,-13,small=-10,big=-14,name='el celular se muere');A(toque(5),19.42,-12)
for q in(19.62,20.32,20.98):  # corazon
    A(sub(.22,88,52,.03,.07,2.6,.6),q,-9);A(sub(.2,78,48,.03,.055,2.6,.6),q+.19,-12.5)
M.log+=[(19.62,'latidos',-9)]
for i,(q,k,d,g) in enumerate(((19.8,'in',.42,-17),(20.12,'out',.5,-15.5),(20.62,'in',.16,-16),(20.8,'in',.2,-15))):
    y=respira(k,d,i+20)
    if k=='out':y=y*(.65+.35*np.sin(TAU*11*tt(d)))
    A(filt(y,260),q,g,-.05,small=-9,name='respiracion temblorosa' if i==1 else '')
# ============ 7. LA MANO DE LUZ (21-23.25) ============
bell=ritmo(esc('5-219044-A-46',1.60,4.95,120),.791);A(fade(norm(bell),.003,1.4),21.0,-13,.25,big=-6,name='campana de medianoche a lo lejos')
for q,s,g,pan in((21.25,'2-117615-C-48',-18,.5),(22.35,'2-117615-D-48',-19,-.4)):
    x=norm(esc(s,0,5,60));i=int(np.argmax(np.abs(x)));A(fade(filt(x[max(0,i-n_(.1)):i+n_(1.2)],70,900),.03,.7),q,g,pan,big=-12,name='fuegos artificiales: es 2027')
A(coro(2.75,[56,63,68,72,75,82],[(0,0),(.9,.35),(1.1,.6),(1.9,.8),(2.5,1),(2.62,.25),(2.75,0)],3),20.75,-10,big=-9,name='luz (coro suave)')
A(brillo(2.2,[(0,4),(.9,16),(1.05,90),(1.5,45),(2.2,30)],5),21.0,-15,big=-10,name='destellos')
whoosh(21.75,1.1,-17,500,1600,2600,.75,.8,-.3,60)
A(barrido(.6,[(0,2200),(.25,5200),(.6,7500)],.6,[(0,0),(.05,1),(.25,.5),(.6,0)],61),21.98,-11,big=-10,name='la venda se deshace');A(modal([830.6,1661,2489,3322,4983],[.9,.6,.4,.3,.2],[1,.5,.35,.3,.15],1.6,.1,8,.0012),22.0,-13,big=-8,name='toque de luz')
aire(22.32,'in',.5,-10,.05,small=-10,name='abre los ojos: respira')
A(filt(barrido(.1,[(0,900),(.1,1800)],1,[(0,1),(.02,.6),(.1,0)],62),120),22.87,-10,small=-9,name='toma la mano')
A(barrido(.62,[(0,350),(.55,3200),(.62,4200)],.9,[(0,0),(.3,.3),(.55,1),(.62,0)],63),22.66,-8,big=-18,name='se levanta')
# ============ 8. LOS CORDONES (23.25-24): SILENCIO ANTES DEL GOLPE ============
A(barrido(.2,[(0,1700),(.12,3800),(.2,2600)],.6,[(0,0),(.05,.7),(.13,1),(.2,0)],64),23.32,-9,.1,small=-12,name='ajusta los cordones');A(barrido(.12,[(0,2400),(.12,4600)],.5,[(0,0),(.08,1),(.12,0)],65),23.47,-8,-.1,small=-12)
A(filt(barrido(.09,[(0,1200),(.09,700)],1,[(0,1),(.09,0)],66),100),23.58,-13,small=-12)
aire(23.6,'in',.36,-9,small=-14,name='toma aire');A(barrido(.18,[(0,700),(.18,1900)],.8,[(0,0),(.05,1),(.18,0)],67),23.8,-13,name='')
# ============ 9. LA CARRERA: VUELVE EL RITMO (24-28.7) ============
golpe(24.0,-5,130,38,.42,1400,'GOLPE: sale corriendo');whoosh(24.02,.8,-8,400,2600,700,.35,1,0,70)
d=4.85;w=np.stack([bucle(filt(viento,250),d),bucle(filt(viento[::-1],250),d)],1);A(rms(w,.045)*env(d,[(0,1.4),(.5,1),(4.3,1),(4.7,1.6),(4.85,0)])[:,None],23.98,0,name='viento de la carrera')
j=0
while True:
    q=24.27-H+j*H
    if q>28.68:break
    paso(max(24.0,q),P_calle,-8,.12*(-1)**j,1.06,-9,small=-20)
    j+=1
M.log+=[(24.0,'zancadas: una por medio pulso',-8)]
rb=banco('respira_corre')
for i in range(8):
    q=24.27+i*BEAT
    if q>28.5:break
    if rb is None:aire(q-.02,'out',.27,-13,.15,small=-20);aire(q+H,'in',.24,-17,.15,small=-20)
if rb is not None:A(rb[:n_(4.6)],24.05,-12,.12,small=-20,name='respiracion corriendo')
for j,q in enumerate((24.85,26.0,27.15,28.1)):whoosh(q,.5,-14,700,1500,500,.5,.7,(-1)**j*.6,71+j,name='poste que pasa')
u=-.2*1.75;k_=0
while B(0)+u*BEAT<27.7:
    q=B(0)+u*BEAT
    if q>24.1:A(sub(.4,85,42,.05,.13,2.6,.5),q,-13-(1.5 if q>26.6 else 0),-.45,big=-16)
    u+=1.75/2
M.log+=[(24.6,'pisadas de la sombra detras',-10)]
t=tt(4);A(norm(filt(np.tanh(3*np.sin(TAU*62*t+2*np.sin(TAU*3.1*t)))*(.5+.5*np.sin(TAU*2.2*t)),70,500))*env(4,[(0,0),(.4,1),(2.4,1),(3.6,0),(4,0)]),24.1,-19,-.4,name='presencia de la sombra')
# ============ 10. LOS DIAS (28.7-32.2) ============
for i,q in enumerate((28.72,29.86,31.02,32.2)):whoosh(q,.42,-7,500,2600,800,.5,.9,(.4,-.4,.4,-.2)[i],80+i,name='barrido de camara')
for i in(8,9):
    aire(B(i)-.2,'out',.3,-10,small=-12);A(filt(barrido(.3,[(0,600),(.3,1200)],.9,[(0,0),(.1,1),(.3,0)],90+i),150),B(i)-.25,-16,small=-12)
    if B(i)+H<29.8:A(sub(.15,140,80,.02,.05,2),B(i)+H,-13,small=-10);A(norm(P_madera[i%len(P_madera)]),B(i)+H-.03,-18,small=-10);aire(B(i)+H-.1,'in',.22,-15,small=-12)
M.log+=[(28.95,'flexiones: exhala al subir',-10)]
for i in(10,11):
    A(modal([610,1130,1770,2620,3900],[.12,.09,.07,.05,.03],[1,.9,.6,.4,.25],.45,.7,i),B(i),-12,.05,small=-10,name='mancuernas');aire(B(i)-.2,'out',.28,-12,small=-12)
    if B(i)+H<31:A(modal([540,980,1520],[.06,.05,.03],[1,.7,.4],.25,.6,i+5),B(i)+H,-18,.05,small=-10)
for i,(q,f,g,pan) in enumerate(((31.12,3100,-14,-.4),(31.27,4200,-19,.35),(31.45,2750,-15,.4),(31.62,3600,-18,-.3),(31.74,5100,-21,.1),(31.93,3300,-15,-.2),(32.06,2900,-20,.3))):A(modal([f,f*1.47,f*2.1,f*2.9],[.09,.06,.04,.03],[1,.6,.35,.2],.35,.4,i+30),q,g,pan,small=-7,name='cubiertos y platos' if i==0 else '')
x=esc('4-223127-A-14',0,5,1500);A(rms(x,.02)*env(5,[(0,0),(.3,1),(3.1,1),(3.5,0),(5,0)]),28.75,0,-.4,big=-10,name='pajaros de la manana')
# ============ 11. DIA 364: OTRA VEZ LA TORMENTA (32.2-33.63) ============
d=6.3;ll=np.stack([bucle(esc_lluvia,d),bucle(esc_lluvia[::-1],d)],1);A(rms(ll,.05)*env(d,[(0,0),(.12,1),(.9,1),(1.0,1.15),(1.4,1.1),(1.5,.9),(4.9,.9),(5.1,.4),(5.9,0),(d,0)])[:,None],32.14,0,name='lluvia')
A(rms(np.stack([bucle(rugido,5.4),bucle(viento,5.4)],1),.045)*env(5.4,[(0,0),(.1,1),(4.9,1),(5.4,0)])[:,None],32.14,0)
trueno(32.24,'4-161519-A-19',-7,1.05,.2);trueno(35.4,'5-156999-A-19',-7,.95,-.3)
for i in(3,2,1):paso(33.06-i*H,P_piedra,-7,.15*(-1)**i,1.08,-5,small=-12,big=-20)
A(barrido(.24,[(0,900),(.24,2800)],.7,[(0,0),(.03,1),(.24,0)],100),33.05,-5,.1,small=-8,big=-16,name='resbala');aire(33.08,'in',.2,-7,.1,big=-14,name='jadeo');whoosh(33.26,.3,-9,300,1500,900,.6,.9,0,101)
A(filt(barrido(.13,[(0,1500),(.13,500)],1.1,[(0,1),(.03,.5),(.13,0)],102),110),33.27,-4,small=-9,big=-12,name='LA MANO LO AGARRA');A(sub(.5,170,62,.03,.12,2.4,.5),33.27,-6)
A(modal([830.6,1244.5,1661,2489,3322],[.8,.7,.5,.4,.25],[1,.6,.5,.3,.2],1.3,.1,12,.0015),33.28,-11,big=-8);A(brillo(.8,[(0,110),(.3,40),(.8,8)],13),33.28,-14,big=-10);A(coro(.62,[56,63,68,72,75],[(0,0),(.12,.5),(.5,1),(.56,.3),(.62,0)],14),33.2,-13,big=-12)
# ============ 12. LA SUBIDA (33.63-42.42) ============
golpe(33.63,-6,130,40,.36,1300,'GOLPE: vuelve a subir');whoosh(33.75,.9,-9,500,2400,900,.3,1,0,103)
TS=33.63+26*H;pies=[33.63+k*H for k in range(3,27)]
u=17.5
for m in range(1,8):
    r=np.roots([-.42,1/BEAT,-m*.5]);r=r[np.isreal(r)].real;r=r[r>0]
    if len(r) and TS+r.min()<42.35:pies.append(TS+r.min())
for i,q in enumerate(pies):
    sl=q>37.4;paso(q,P_piedra,-8.5 if not sl else -9.5,.12*(-1)**i,1.04,-9,small=-14,big=-22)
    if q<37.2 or q>40.8:
        if i%2==0:aire(q-.02,'out',.25,-14,.1,small=-16)
        else:aire(q,'in',.22,-18,.1,small=-16)
M.log+=[(34.51,'pasos en cada escalon',-8.5)]
for i in range(int((37.0-33.9)/(.8*BEAT))):A(sub(.4,82,42,.05,.13,2.6,.5),33.95+i*.8*BEAT,-13,-.4,big=-16)
t=tt(3.4);A(norm(filt(np.tanh(3*np.sin(TAU*58*t+2*np.sin(TAU*3.4*t)))*(.5+.5*np.sin(TAU*2.6*t)),70,520))*env(3.4,[(0,0),(.4,.6),(2.6,1.2),(3.2,1.6),(3.4,0)]),33.75,-18,-.4,name='la sombra lo alcanza')
A(barrido(.75,[(0,280),(.68,2600),(.75,3600)],.9,[(0,0),(.4,.3),(.68,1),(.75,0)],104),36.42,-8,name='')
golpe(37.14,-5,150,42,.4,2200,'LA SOMBRA SE ROMPE');r=np.random.default_rng(3);y=np.zeros(n_(1.2))
for i in range(46):
    e=modal(r.uniform(1500,6500)*np.array([1,1.63,2.41]),np.array([.09,.06,.03])*r.uniform(.5,1.5),[1,.5,.3],.3,.5,i+300)*r.uniform(.15,1);k=n_(min(.8,r.exponential(.17)));m=min(len(e),len(y)-k);y[k:k+m]+=e[:m]
A(norm(y),37.14,-9,-.15,small=-10,big=-12,name='cristales');A(cadena(.5,20,500,.15),37.18,-12,.1,big=-14,name='la cadena cae');A(brillo(1.7,[(0,100),(.6,60),(1.7,6)],15),37.18,-13,big=-9,name='polvo de oro')
whoosh(37.9,1.6,-13,300,1300,3200,.45,1,0,105,name='amanece')
d=9.6;A(rms(np.stack([bucle(filt(viento,200,2600),d),bucle(filt(viento[::-1],200,2600),d)],1),.022)*env(d,[(0,0),(.8,.8),(5,1),(8.8,1),(9.35,0),(d,0)])[:,None],37.5,0,name='brisa en la cima')
x=np.stack([bucle(esc('4-223127-A-14',0,5,1400),8.6),bucle(esc('4-187769-B-14',.7,5,1400),8.6)],1);A(rms(x,.016)*env(8.6,[(0,0),(1,1),(3.9,1),(4.1,1.5),(7.8,1.2),(8.55,0),(8.6,0)])[:,None],38.2,0,big=-14,name='pajaros')
# ============ 13. EL ABRAZO Y 2027 (42.42-47) ============
A(sub(.2,120,70,.03,.06,1.8,.5),42.42,-13,small=-10);A(barrido(.55,[(0,900),(.15,1500),(.55,500)],.9,[(0,0),(.05,1),(.2,.4),(.55,0)],106),42.38,-10,small=-10,name='abrazo');aire(42.52,'out',.42,-10,.1,small=-10,name='exhala, al fin')
golpe(42.98,-9,110,42,.4,900,'la camara se abre');whoosh(43.05,1.1,-10,250,1500,600,.4,1,0,107)
for i,(q,m) in enumerate(((44.17,68),(44.46,73),(44.75,76),(45.05,80))):  # 2-0-2-7 en Do# menor, el tono de la cancion
    f=440*2**((m-69)/12);A(modal([f,2*f,3*f,4.02*f,5.4*f],[1.1,.8,.5,.35,.2],[1,.55,.3,.2,.1],1.9,.12,i+60,.0012),q,-10,(-.4,-.15,.15,.4)[i],big=-8,name='se enciende '+'2027'[i]);A(brillo(.5,[(0,60),(.5,6)],70+i),q,-19,big=-10);A(sub(.3,140,60,.03,.09,2,.5),q,-14)
# ============ MEZCLA ============
if __name__=='__main__':
    mus,sr=sf.read(sys.argv[1]);assert sr==SR;out=sys.argv[2];os.makedirs(out,exist_ok=True);N=M.N;mus=mus[:N] if len(mus)>=N else np.pad(mus,((0,N-len(mus)),(0,0)))
    fx=M.out();fx=filt(fx,38)
    # nivel del bus por tramo: con musica los efectos acompanan; sin musica quedan al frente
    AUT=[(0,-3.5),(5.8,-3.5),(5.95,-1),(10.6,0),(16.4,1),(16.7,2.5),(18.6,2.5),(18.8,-1.5),(21.8,-1.5),(22.1,-3),(23.2,-3),(23.3,-2),(23.93,-2),(23.99,-3.5),(24.4,-4),(28.55,-4),(28.7,-2),(28.9,1.5),(32.0,1.5),(32.15,-3.5),(33.02,-3.5),(33.05,-1),(33.58,-1),(33.63,-4),(34.1,-5),(36.9,-4.5),(37.1,-3.5),(37.9,-3),(38.6,-.5),(42.3,0),(42.42,2),(42.95,2),(42.98,-3),(44.0,-3),(44.12,-8),(45.6,-6.5),(46.2,-2),(47,-2)]
    fx*=db(np.interp(np.arange(M.N)/SR,*zip(*AUT)))[:,None];fin=np.ones(N);a,b=n_(46.55),n_(46.98);fin[a:b]=np.cos(np.linspace(0,np.pi/2,b-a));fin[b:]=0;fx*=fin[:,None]
    # la musica cede un poco cuando un efecto importante suena
    e=np.sqrt(media((fx**2).mean(1),.03));g=1-.25*np.clip((e-.10)/.18,0,1);g=media(g,.06)
    mx=mus*g[:,None]*fin[:,None]+fx
    import json;ga=db(float(os.environ.get('GAN','0')))
    sf.write(out+'/mezcla.wav',limitar(mx*ga),SR,subtype='PCM_24');sf.write(out+'/solo_efectos.wav',limitar(fx*ga),SR,subtype='PCM_24')
    open(out+'/hoja_de_efectos.txt','w').write('\n'.join(f'{t:6.2f}s  {n}' for t,n,_ in sorted(M.log)))
