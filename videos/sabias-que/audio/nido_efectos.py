"""Efectos y mezcla de EL NIDO.  python nido_efectos.py carpeta_con_musica_y_voz salida"""
from efectos import *
rng=np.random.default_rng(41)
CARR=[(2.4,6.2),(11.0,14.5),(19.3,22.0)]           # el carricero de verdad cantando entre los juncos
def canto(a,b,p,g,i=0,k=1.,nombre='',pan=-.3):
    x=tomar('q_carricero',CARR[i][0],CARR[i][1],k,1400,10000,.08,.2);n=n_(b-a);x=np.tile(x,(int(np.ceil(n/len(x))),)+(1,)*(x.ndim-1))[:n];cubre(a,b,p,rms(x,.1),g,nombre,pan=lambda q:np.full_like(q,pan))
def trino(t,d,g,i=0,s=0.,k=1.,pan=-.4,nombre=''):A(tomar('q_carricero',CARR[i][0]+s,CARR[i][0]+s+d*k,k,1400,10000,.015,.06),t,g,pan,small=-14,name=nombre)
def pio(t,g=-14,k=1.,pan=.2,s=0,nombre=''):   # pio pio de la cria: pollito de verdad, corto
    A(tomar('q_polluelo',PI_[s%len(PI_)]-.02,PI_[s%len(PI_)]+.13,k,900,11000,.004,.03),t,g,pan,small=-15,name=nombre)
_x=banco('q_polluelo');_m=np.abs(_x if _x.ndim==1 else _x.mean(1));_e=media(_m,.02);PI_=[];_u=.35*_e.max();_i=0
while _i<len(_e)-n_(.3) and len(PI_)<12:
    if _e[_i]>_u:PI_.append(_i/SR);_i+=n_(.25)
    else:_i+=200
def alas_(t,d,g,k=1.,pan=0,nombre='',a=0.):A(tomar('q_alas',a,a+d*k,k,120,9000,.02,.10),t,g,pan,small=-14,name=nombre)
def aletazo(t,g=-16,k=1.,pan=0,s=0):A(barrido(.11,[(0,350*k),(.05,1300*k),(.11,400*k)],.9,[(0,0),(.04,1),(.11,0)],s+int(t*37)),t-.04,g,pan,small=-15)
def vuela(a,b,f,g=-17,k=1.,pan=0,nombre=''):
    for i,z in enumerate(np.arange(a,b,1/f)):aletazo(z,g-1.5*(i%2),k,pan if np.isscalar(pan) else pan((z-a)/(b-a)),i)
    if nombre:M.log.append((a,nombre,g))
def juncos(a,b,p,g=-25,s=0,nombre=''):   # viento entre los juncos y agua mansa
    n=n_(b-a);r=np.random.default_rng(90+s);w=norm(brisa(b-a+.02,s+3,900,1.6,1.))[:n];q=norm(filt(r.standard_normal(n),2500,8000)*(.5+.5*np.interp(np.arange(n)/SR,np.linspace(0,b-a,int((b-a)*1.5)+3),r.uniform(0,1,int((b-a)*1.5)+3))));cubre(a,b,p,rms(w*.8+q*.35,.08),g,nombre)
def paja(t,g=-16,s=0,pan=.1,nombre=''):A(pagina(s),t,g,pan,small=-14,name=nombre);A(tomar('q_tela',2.5,2.7,1.3,400),t+.03,g-3,pan)
def plop(t,g=-9,k=1.,pan=.4,nombre=''):A(tomar('q_chapuzon',0,.75/k*k,k,80),t,g,pan,small=-14,name=nombre);q=tt(.14);f=np.interp(q,[0,.14],[320*k,880*k]);A(fade(np.sin(TAU*np.cumsum(f)/SR)*np.exp(-q/.05),.004,.03),t+.05,g-4,pan)
def cucu(t,g=-13,pan=.3,k=1.,nombre=''):   # cu-cu: dos silbos en tercera, como el del cuco
    for i,(z,m,d) in enumerate(((0,76,.20),(.30,72,.30))):q=tt(d);f=nota(m)*k*(1+.004*np.sin(TAU*5*q));A(norm(np.sin(TAU*f*q)+.16*np.sin(TAU*2*f*q)+.05*np.sin(TAU*3*f*q))*env(d,[(0,0),(.03,1),(d*.7,.8),(d,0)]),t+z,g,pan,small=-12,big=-9,name=nombre if i==0 else '')
# ambiente
juncos(0,25.5,[(0,1),(25.4,1),(25.5,.5)],nombre='juncal');juncos(25.5,33.3,[(25.5,.6),(32.5,.9),(33.25,.8),(33.3,0)],-28,5)
canto(0,3.6,[(0,.5),(3.6,.5)],-27,0,nombre='carricero de verdad');canto(6.02,11.0,[(6.02,.3),(6.4,.6),(10.7,.6),(11.0,0)],-28,1);canto(13.85,17.1,[(13.85,0),(14.2,.6),(17.1,.2)],-27,2)
# ----------- 1 gancho -----------
golpe(0,-12,nombre='arranque');vuela(.02,.54,11,-12,1.2,lambda k:-.8+.6*k,'llega volando');[pio(.02+.115*i,-12,.8,.3,i,'pide comida' if i==0 else '') for i in range(5)];glup(.80,-11,.2,.8,'se lo traga')
for i in range(9):pio(1.28+.15*i,-20,.8,.35,i)
t=tt(.6);f=np.interp(t,[0,.6],[nota(74),nota(64)]);A(norm(filt(sum(np.sin(TAU*h*np.cumsum(f)/SR)/h for h in range(1,4)),300,4000))*env(.6,[(0,0),(.05,1),(.6,0)]),1.32,-21,-.4,small=-12,name='agotado');pop(2.78,-13,1.2,'?');paja(.60,-18,2,-.2)
# ----------- 2 el cuco -----------
aire(3.6,.3,-17,400,2600,.2,4);cucu(3.62,-13,.6,1.,'cu-cu');[tic(z,-20,.8,.5) for z in(3.98,4.12)]
alas_(4.26,.5,-9,1.1,.3,'baja al nido');paja(4.62,-11,3,.1,'se mete al nido');[paja(4.78+.13*i,-19,4+i,.1) for i in range(2)];pop(5.04,-9,.8,'pone su huevo');[bolita(5.24+.07*i,-15+-3*i,.55,.0) for i in range(3)];alas_(5.36,.65,-8,1.15,.5,'y se escapa',.5)
# ----------- 3 cual es -----------
aire(6.02,.34,-17,400,2600,-.2,5,'de cerca')
for i,z in enumerate((6.22,6.58,6.88)):A(barrido(.14,[(0,500),(.08,1400),(.14,600)],.7,[(0,0),(.07,1),(.14,0)],int(z*9)),z-.05,-20,small=-14);pop(z+.06,-17,(1.0,1.1,1.2)[i],'cual es el suyo' if i==0 else '');bolita(z+.10,-20,.5,(-.4,-.1,.4)[i])
camp(7.32,76,-15,.1,.7,'es este');golpe(7.32,-13);mal(7.36,-20)
# ----------- 4 nace y los tira -----------
aire(8.2,.3,-17,400,2600,.2,6);A(tomar('q_huevo',.38,.72,1.1,300),8.38,-9,.1,small=-14,name='se rompe el cascaron');A(tomar('q_huevo',1.03,1.45,1.1,300),8.60,-8,.1,small=-14);pio(8.84,-15,1.25,.1,2,'nace')
for i,(a,b) in enumerate(((8.98,9.42),(9.52,9.86),(9.96,10.28))):
    [A(toque(int(a*50)+j),a+(b-a)*j/4,-19,.1+.08*j,small=-14,name='empuja' if i+j==0 else '') for j in range(4)];paja(b-.08,-17,10+i,.4)
    q=tt(.55);f=np.interp(q,[0,.08,.55],[900,1050,380]);A(fade(np.sin(TAU*np.cumsum(f)/SR)*env(.55,[(0,0),(.05,1),(.45,.8),(.55,0)]),.01,.03),b,-22,.4,small=-14,name='cae un huevo' if i==0 else '');plop(b+.62,-10,1-.06*i,.45,'al agua' if i==0 else '')
# ----------- 5 grita como un nido entero -----------
aire(10.95,.32,-14,400,3000,.2,7,'barrido')
for i,z in enumerate(np.arange(11.06,13.8,.075)):pio(z,(-24 if z<11.55 else -15) if z<12.2 else -16.5,.92+.10*rng.uniform(-1,1),.2*np.sin(i),i,'pi pi pi pi pi' if i==0 else '')
r=np.random.default_rng(3)
for j in range(5):
    for i,z in enumerate(np.arange(12.24+.07*j,13.75,.16)):pio(z+r.uniform(0,.05),-22,.85+.10*j,(-.8,.8,-.5,.6,0)[j],i+j*2,'un nido entero' if i+j==0 else '')
pop(12.97,-15,.9)
# ----------- 6 vuela todo el dia -----------
aire(13.85,.3,-17,400,2600,-.2,8);from bisect import bisect
Z=np.arange(13.9,17.06,1/240);V=np.interp(Z,[13.9,14.2,14.5,14.8,17.05],[0,.32,1.18,1.5,8.5])
for m in range(1,17):
    k=np.searchsorted(V,m*.5)
    if k<len(Z):
        z=Z[k]
        if m%2:pio(z-.03,-14,.85,.4,m,'come' if m==1 else '');glup(z+.02,-18,.4,1.2)
        A(barrido(.24,[(0,500),(.12,2300),(.24,600)],.9,[(0,0),(.12,1),(.24,0)],m),z-.14 if m%2 else z,-15,.2 if m%2 else -.6,small=-14,name='ida y vuelta' if m==1 else '')
vuela(14.0,17.0,9,-20,1.1,-.2,'vuela, vuela, vuela');A(barrido(3.1,[(0,300),(3.1,1300)],.8,[(0,0),(2.6,1),(3.1,0)],9),13.9,-20,name='pasa el dia')
for i,k in enumerate(np.linspace(0,1,34)**.6):tic(14.05+2.6*k,-23,.8+.5*k)
# ----------- 7 mas grande que el -----------
for i,z in enumerate((17.1,17.62,18.12)):pop(z,-13+1*i,(1.3,.9,.6)[i],('dia 1','dia 7','dia 17')[i]);paja(z+.03,-17+2*i,20+i,.2);pio(z+.14,-16,(1.3,.95,.72)[i],.3,i)
t=tt(.45);f=np.interp(t,[0,.45],[80,190]);A(fade(np.tanh(1.5*np.sin(TAU*np.cumsum(f)/SR)),.02,.1),18.12,-15,.2,name='crece');golpe(18.14,-9);A(eslabon(3),18.3,-24,.2);[pio(18.4+.13*i,-21,.72,.3,i) for i in range(4)]
# ----------- 8 en su espalda -----------
aire(19.08,.32,-14,400,2600,-.2,10,'barrido');vuela(19.12,19.72,10,-14,1.15,lambda k:-.8+.6*k,'vuela a su espalda');paja(19.74,-16,30,-.2);[pio(19.85+.16*i,-20,.72,.4,i) for i in range(8)]
A(barrido(1.2,[(0,500),(1.2,1500)],.35,[(0,.1),(1.,1),(1.2,0)],11),20.3,-20,name='se estira');[A(toque(80+i),20.45+.16*i,-23,-.1) for i in range(5)]
glup(21.72,-9,.2,.75,'por fin alcanza');A(modal([420,700,1200],[.03,.02,.01],[1,.6,.3],.1,.6,5),21.80,-11,.2);camp(21.84,79,-17,-.1,.6)
# ----------- 9 se va volando -----------
aire(22.2,.4,-19,300,1800,0,12);[A(barrido(.2,[(0,250),(.1,900),(.2,300)],.9,[(0,0),(.09,1),(.2,0)],50+i),22.78+.09*i,-17,.1,small=-14) for i in range(3)]
alas_(22.98,1.7,-5.5,.95,.4,'se va volando');A(barrido(1.4,[(0,300),(.5,1700),(1.4,500)],.9,[(0,0),(.4,1),(1.4,0)],13),23.0,-15,.5)
trino(23.42,.42,-13,0,.2,1.05,-.5,'la llama');trino(24.12,.36,-16,0,.9,1.,-.5);A(coro(1.6,(64,67,71),[(0,0),(.6,1),(1.6,0)],14,1500),23.7,-24,big=-9,name='sin mirar atras');bolita(25.05,-18,.7,-.3)
# ----------- 10 tu tambien -----------
aire(25.5,.55,-14,300,2800,0,21,'tu tambien');golpe(25.62,-18);[camp(26.22+.08*i,m,-16-i,-.2+.1*i,.9,'le diste todo' if i==0 else '') for i,m in enumerate((71,76,79))]
# ----------- 11 tiempo, paz, corazon -----------
aire(27.18,.3,-16,350,2600,.2,22,'barrido')
def dar(a,s):A(barrido(.36,[(0,500),(.2,2100),(.36,900)],.8,[(0,0),(.2,1),(.36,0)],s),a+.14,-16,.1,small=-14)
for i in range(4):tic(27.28+.12*i,-12,.7 if i%2 else .95,-.2)
M.log.append((27.28,'tu tiempo',-12));dar(27.27,23);paja(27.78,-18,40,.2);alas_(27.86,.42,-13,1.5,0,'tu paz',1.);dar(27.84,24);trino(27.90,.25,-22,1,.4,1.3,0);paja(28.35,-19,41,.2)
A(sub(.2,92,52,.03,.07,1.9,.5),28.44,-9,-.3,name='tu corazon');A(sub(.17,78,46,.03,.05,1.9,.5),28.58,-12,-.3);dar(28.46,25);A(sub(.2,92,52,.03,.07,1.9,.5),29.0,-12,.2);A(sub(.17,78,46,.03,.05,1.9,.5),29.13,-15,.2);viento=lambda a,b,p,g,s:cubre(a,b,p,norm(brisa(b-a,s,320,2,1.)),g);viento(28.6,33.3,[(28.6,0),(29.6,1),(32.6,1),(33.3,.5)],-25,7);M.log.append((28.6,'el hueco: solo viento',-25))
# ----------- 12 se fue -----------
aire(29.5,.32,-18,350,2200,0,26);[A(tomar('q_tela',2.5,2.66,1.4,500),29.74+.16*i,-17,.3,small=-14,name='se sacude las manos' if i==0 else '') for i in range(3)];alas_(30.02,.5,-13,.9,.3,'le salen alas');alas_(30.46,1.4,-7,.95,.5,'y se va');A(barrido(1.3,[(0,300),(.5,1700),(1.3,500)],.9,[(0,0),(.4,1),(1.3,0)],27),30.5,-15,.5)
t=tt(1.3);f=np.interp(t,[0,1.3],[nota(71),nota(64)]);A(fade(np.sin(TAU*np.cumsum(f)/SR)*np.exp(-t/.6),.05,.2),30.7,-23,-.3,big=-8)
# ----------- 13 nunca fue tuya -----------
aire(31.95,.5,-16,250,1700,0,28);trino(32.0,.5,-22,0,.2,.8,-.5,'un canto a lo lejos');A(barrido(1.3,[(0,180),(1.3,2600)],1.1,[(0,.1),(.8,.5),(1.26,1),(1.3,0)],29),32.0,-16,name='crece con el redoble');bolita(33.12,-22,1.2,-.3)
A(B('q_apaga'),33.255,-5,small=-9,big=-16,name='se apaga el dia');A(sub(.7,95,34,.08,.26,2.,.4),33.3,-9,big=-14)
clip_final()
if __name__=='__main__':print('pios',len(PI_));mezclar()
