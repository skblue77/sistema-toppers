"""Efectos y mezcla de EL PEZ DEL ABISMO.  python pez_efectos.py carpeta_con_musica_y_voz salida"""
from efectos import *
rng=np.random.default_rng(31)
AG=lambda a,d:rms(np.asarray(bucle(filt(banco('q_agua'),40,3500),d+.1))[:n_(d)],.1)
def agua(a,b,p,g=-24,nombre=''):cubre(a,b,p,AG(a,b-a),g,nombre)
def burbujas(t,d,g=-18,k=1.,pan=0,a=0.,nombre=''):A(tomar('q_burbujas',a,a+d*k,k,200,7000,.03,.12),t,g,pan,small=-14,name=nombre)
def aleta(t,g=-17,k=1.,pan=0,s=0,nombre=''):   # coletazo bajo el agua
    A(barrido(.20,[(0,220*k),(.09,760*k),(.20,260*k)],.7,[(0,0),(.08,1),(.20,0)],s+int(t*31)),t-.08,g,pan,small=-14,name=nombre)
def nada(a,b,f0,f1=None,g=-19,pan=0,nombre=''):
    z=a;f1=f1 or f0;i=0
    while z<b:aleta(z,g-1.5*(i%2),1+.12*(i%2),pan,i,nombre if i==0 else '');z+=.5/lp_(f0,f1,(z-a)/(b-a));i+=1
def lp_(a,b,k):return a+(b-a)*min(1,max(0,k))
def rugido(t,d,g,f=46,pan=0,s=0,nombre=''):   # el cuerpo enorme de ella
    q=tt(d);r=np.random.default_rng(s);w=np.cumsum(f*(1+.18*np.sin(TAU*.9*q)+.03*np.interp(q,np.linspace(0,d,int(d*30)),r.normal(0,1,int(d*30)))))/SR;y=sum(np.sin(TAU*h*w+h)/h**.8 for h in range(1,12))*(1+.5*np.sin(TAU*23*q))
    A(norm(np.tanh(1.4*filt(y,35,900)))*env(d,[(0,0),(d*.25,1),(d*.7,.7),(d,0)]),t,g,pan,small=-12,big=-10,name=nombre)
def sonar(t,g=-17,m=83,pan=0,nombre=''):q=tt(1.1);A(fade(np.sin(TAU*nota(m)*q)*np.exp(-q/.22)*(1+.2*np.sin(TAU*7*q)),.004,.05),t,g,pan,small=-12,big=-7,name=nombre)
def zumba(a,b,p,g,m=64,nombre=''):   # la luz de ella
    q=tt(b-a);x=np.stack([sum(np.sin(TAU*nota(m+i)*q*(1+.0015*j)+j)/(1+k) for k,i in enumerate((0,7,12,19))) for j in(-1,1)],1)*(1+.12*np.sin(TAU*2.6*q))[:,None];cubre(a,b,p,rms(filt(x,150,3000),.1),g,nombre)
def late(t,g=-11,pan=0,k=1.):A(sub(.18,92*k,54*k,.03,.06,1.9,.5),t,g,pan);A(sub(.16,78*k,48*k,.03,.05,1.9,.5),t+.13,g-3.5,pan)
# ambiente de todo el video
agua(0,2.9,[(0,1),(2.9,1)],nombre='bajo el mar');agua(2.9,15.62,[(2.9,1),(3.1,1.5),(5.0,1),(6.1,.6),(7.5,.6),(8.0,1),(15.62,1)]);agua(15.62,25.4,[(15.62,.6),(18.3,.6),(18.5,1),(25.4,1)]);agua(25.4,33.3,[(25.4,1),(32.6,.8),(33.25,.8),(33.3,0)],-27)
# ----------- 1 gancho -----------
golpe(0,-10,nombre='arranque');rugido(0,.9,-13,52,.2,1,'ella');zumba(0,2.9,[(0,0),(.3,1),(2.9,.6)],-29,64,'la luz');nada(.10,.86,5,6,-14,-.4,'el machito llega nadando')
A(tomar('q_mordida',.0,.32,1.15,150),.90,-8,0,small=-14,name='muerde');golpe(.92,-12);camp(1.0,83,-18,.1,.5);[aleta(z,-20,1.2,.1,i) for i,z in enumerate((1.2,1.45,1.75))]
A(barrido(1.4,[(0,1800),(1.4,240)],.8,[(0,0),(.5,1),(1.4,0)],3),1.25,-18,name='se va borrando');A(coro(1.2,(71,70,64),[(0,0),(.4,1),(1.2,0)],4,1600),1.6,-25,big=-10);burbujas(.3,1.6,-22,1.,-.3,1.)
# ----------- 2 lo mas oscuro -----------
A(norm(tomar('q_chapuzon',0,1.3,1.,60)),2.93,-9,0,small=-14,name='se sumerge');A(barrido(2.1,[(0,2400),(2.1,110)],1.1,[(0,.2),(.4,1),(1.7,.7),(2.1,0)],5),3.0,-15,name='baja y baja');burbujas(3.15,1.9,-15,.85,-.1,2.,'burbujas')
for i,k in enumerate(np.linspace(0,1,22)):tic(3.1+1.8*k**.9,-25,1.3-.7*k)
nada(3.3,4.8,6.4,6.4,-20);golpe(4.92,-10,nombre='+1000 metros');t=tt(1.2);A(fade(np.tanh(1.6*np.sin(TAU*np.cumsum(70-24*t)/SR))*np.exp(-t/.45),.005,.2),4.92,-14,big=-10);sonar(5.10,-20,76,.2,'un eco');nada(5.1,6.0,2.8,2.8,-23)
# ----------- 3 no hay sol, pero ella brilla -----------
A(barrido(.5,[(0,1500),(.5,120)],.9,[(0,0),(.1,1),(.5,0)],6),6.06,-14,name='se apaga todo');pop(6.32,-17,.6);mal(6.42,-20)
for z in(6.22,6.66,7.16):A(toque(int(z*10)),z,-20,-.5,small=-14,name='parpadea' if z<6.3 else '')
A(B('q_prende'),7.52,-13,.3,small=-10,name='se prende su luz');[camp(7.60+.09*i,m,-15-i,.3-.1*i,1.1) for i,m in enumerate((76,83,88))];zumba(7.55,8.72,[(7.55,0),(7.8,1),(8.72,1)],-24,64);A(coro(1.2,(64,71,76),[(0,0),(.4,1),(1.2,0)],7,2600),7.6,-23,big=-10)
rugido(7.98,.74,-10,48,.4,2,'esos dientes...');late(8.18,-13,-.4);late(8.52,-13,-.4)
# ----------- 4 sesenta veces -----------
aire(8.72,.3,-17,300,2000,0,8);pop(8.98,-14,1.25,'el');nada(8.95,9.3,3.2,3.2,-22);A(barrido(.95,[(0,2200),(.95,150)],1.,[(0,.1),(.5,1),(.95,0)],9),9.24,-13,name='se aleja y se aleja')
for i,k in enumerate(np.linspace(0,1,30)):bolita(9.70+.85*k,-22+4*k,.6+.5*k,-.7+1.4*k)
M.log.append((9.70,'sesenta en fila',-20));rugido(9.85,1.2,-14,44,.2,3,'ella es enorme');golpe(10.56,-9,nombre='x60');[camp(10.57+.05*i,m,-14-i,.1*i,.8) for i,m in enumerate((71,76,83))];pop(10.06,-17,1.1)
# ----------- 5 va por ella -----------
aire(11.20,.30,-19,300,2600,-.2,10,'barrido');zumba(11.22,12.78,[(11.22,0),(11.35,1),(12.78,1)],-26,64);rugido(11.3,1.2,-24,50,.4,4);nada(11.3,11.95,2.4,2.4,-25,-.4);late(11.93,-15,-.3);nada(12.0,12.8,9,10,-19,-.2,'va por ella');late(12.42,-13,-.2)
A(barrido(.8,[(0,300),(.8,2300)],.9,[(0,0),(.7,1),(.8,0)],11),12.0,-20)
# ----------- 6 la muerde -----------
aire(12.78,.34,-14,300,2600,.2,12,'barrido');nada(12.85,13.75,8,7,-17,-.3);A(tomar('q_mordida',.0,.42,.92,120),13.96,-3.5,0,small=-14,name='NAM');golpe(13.98,-7);A(tomar('q_mordida',.45,.8,.9,120),14.12,-10,.1);rugido(14.0,.8,-10,66,.1,5,'ella se sacude')
burbujas(14.0,1.3,-14,1.2,0,3.5);[aleta(14.5+.17*i,-16,1.3-.03*i,-.1+.05*i,i,'se agarra fuerte' if i==0 else '') for i in range(6)]
clon(15.07,-8,2.1,.3,'candado');tic(15.05,-12,.7,.3);A(eslabon(4),15.09,-14,.3,small=-12)
# ----------- 7 piel y sangre -----------
A(barrido(.5,[(0,200),(.4,1500),(.5,900)],.8,[(0,0),(.4,1),(.5,0)],13),15.35,-16,name='de cerca')
r=np.random.default_rng(9)
for i in range(16):z=15.9+1.25*i/16+r.uniform(0,.04);q=tt(.12);f=np.interp(q,[0,.12],[r.uniform(180,320),r.uniform(420,760)]);A(fade(np.sin(TAU*np.cumsum(f)/SR)*np.exp(-q/.045),.004,.03),z,-22,r.uniform(-.3,.4),small=-14,name='la piel se une' if i==0 else '')
A(barrido(1.2,[(0,260),(1.2,700)],.7,[(0,0),(.6,1),(1.2,0)],14),15.95,-19)
per=1/1.5
for i,z in enumerate(np.arange(17.2+per*.25-.07,18.42,per)):late(z,-8-0*i,-.35 if i<1 else 0);(late(z+.17,-10,.35,1.2) if i<1 else None);(M.log.append((z,'dos corazones que se vuelven uno',-8)) if i==0 else None)
A(barrido(1.1,[(0,300),(1.1,1100)],.6,[(0,0),(.5,1),(1.1,0)],15),17.2,-20,name='la sangre')
# ----------- 8 pierde las aletas, pierde los ojos -----------
aire(18.42,.4,-17,250,1600,0,16);nada(18.6,19.35,3.6,1.6,-20)
for i in range(4):A(tomar('q_mordida',.5+.1*i,.62+.1*i,.8,200),19.40+.09*i,-15,(-.4,0,-.2,.2)[i],small=-14,name='se le caen las aletas' if i==0 else '')
t=tt(.9);f=np.interp(t,[0,.9],[nota(71),nota(59)]);A(fade(np.sin(TAU*np.cumsum(f)/SR)*np.exp(-t/.4),.02,.1),19.45,-20,-.2,big=-8);A(barrido(.24,[(0,900),(.2,3200),(.24,2000)],.7,[(0,0),(.18,1),(.24,0)],17),19.5,-15,small=-14,name='tachado');burbujas(19.5,1.1,-20,.8,-.2,5)
pop(20.2,-17,.8);t=tt(.8);f=np.interp(t,[0,.8],[nota(64),nota(52)]);A(fade(np.sin(TAU*np.cumsum(f)/SR)*np.exp(-t/.4),.02,.1),20.55,-17,.1,big=-8,name='se le cierran los ojos');A(barrido(.24,[(0,900),(.2,3200),(.24,2000)],.7,[(0,0),(.18,1),(.24,0)],18),20.6,-15,small=-14);late(20.95,-15)
# ----------- 9 casi no queda nada -----------
aire(21.6,.7,-14,200,1500,.1,19,'se aleja');rugido(21.6,1.5,-18,44,.2,6);A(barrido(1.2,[(0,2600),(1.2,300)],.7,[(0,.2),(.4,1),(1.2,0)],20),22.05,-18,name='se vacia la barra')
for i,k in enumerate(np.linspace(0,1,18)):tic(22.0+1.1*k,-22,1.5-.9*k)
for i in range(12):bolita(22.45+.06*i+rng.uniform(0,.03),-26,1.6+rng.uniform(-.2,.3),rng.uniform(-.5,.2))
mal(23.12,-18,'3 %')
# ----------- 10 lo que a ella le sirve -----------
A(pagina(4),23.42,-10,0,small=-14,name='la lista')
for i,z in enumerate((23.62,23.80,23.98)):mal(z+.02,-19,'perdido' if i==0 else '');A(barrido(.18,[(0,900),(.15,3000),(.18,2000)],.7,[(0,0),(.13,1),(.18,0)],22+i),z+.08,-18,small=-14)
[camp(24.37+.06*i,m,-13-i,.1*i,.8,'lo que a ella le sirve' if i==0 else '') for i,m in enumerate((76,83))];pop(24.36,-14,1.1)
# ----------- 11 igual que tu -----------
aire(25.4,.6,-10,250,2600,0,25,'igual que tu');golpe(25.75,-12);zumba(25.4,33.28,[(25.4,0),(25.8,1),(31.5,1),(32.7,1),(32.76,.2),(32.81,1),(32.9,1),(32.92,.15),(32.96,1),(33.12,1),(33.14,.2),(33.18,1),(33.28,1)],-28,64,'su luz, otra vez');late(26.0,-13,-.4);late(26.6,-13,-.4);burbujas(25.6,1.2,-22,1.,-.4,7)
# ----------- 12 amigos -----------
aire(27.02,.32,-14,350,2600,.2,26,'barrido')
for i,z in enumerate((27.16,27.30,27.45)):pop(z,-18,(1.0,1.25,.85)[i],'tus amigos te llaman' if i==0 else '')
for i,z in enumerate(np.arange(27.15,28.55,.45)):A(toque(70+i),z,-17,.4);A(sub(.13,140,80,.02,.04,1.7,.35),z,-18,.4)
A(barrido(1.,[(0,1800),(1.,260)],.8,[(0,0),(.3,1),(1.,0)],27),27.5,-17,pan=-.5,name='se van borrando');A(barrido(.24,[(0,900),(.2,3200),(.24,2000)],.7,[(0,0),(.18,1),(.24,0)],28),27.95,-15,small=-14)
# ----------- 13 suenos -----------
aire(28.6,.32,-14,350,2600,-.2,29,'barrido')
for i,z in enumerate((29.12,29.38,29.62)):pop(z,-12,(1.1,1.25,1.4)[i],'revienta un sueno' if i==0 else '');A(filt(rng.standard_normal(n_(.10)),1500,9000)*np.exp(-tt(.10)/.018),z,-18,(-.5,0,.5)[i],small=-12);camp(z+.03,(79,76,71)[i],-19,(-.5,0,.5)[i],.7)
# ----------- 14 dejaste de ser tu -----------
aire(30.02,.34,-17,300,1800,0,31);A(brillo(1.0,[(0,10),(.5,34),(1.,20)],33,nota(76)),30.42,-20,big=-12,name='tu cara se va en pedacitos');A(barrido(1.1,[(0,400),(1.1,2600)],.8,[(0,0),(.8,1),(1.1,0)],32),30.4,-16,.3);A(barrido(.2,[(0,900),(.17,3200),(.2,2000)],.7,[(0,0),(.15,1),(.2,0)],34),30.86,-15,small=-14);late(30.5,-13);late(31.1,-14)
# ----------- 15 y a eso le llamaste amor -----------
aire(31.55,.5,-13,250,2000,0,35)
for i,z in enumerate((31.75,32.35,32.95)):late(z,-12-2*i,-.1)
for z in(32.75,32.90,33.12):tic(z,-12,1.4,-.2);A(barrido(.05,[(0,4000),(.05,1500)],1.,[(0,1),(.05,0)],int(z*20)),z,-20,small=-14)
M.log.append((32.75,'la luz parpadea',-12));A(barrido(1.6,[(0,180),(1.6,2600)],1.1,[(0,.1),(1.,.5),(1.56,1),(1.6,0)],36),31.7,-16,name='crece con el redoble')
A(B('q_apaga'),33.255,-2.5,small=-9,big=-16,name='se apaga su luz');A(sub(.7,95,34,.08,.26,2.,.4),33.3,-9,big=-14)
clip_final()
if __name__=='__main__':mezclar()
