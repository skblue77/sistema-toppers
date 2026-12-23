"""Efectos y mezcla de LA PLANTA QUE CUENTA.  python planta_efectos.py carpeta_con_musica_y_voz salida"""
from efectos import *
def zumba(a,b,p,g,k=1.5,pan=0,vib=.10,s=0,nombre=''):   # vuelo de la mosca: moscas de verdad + tono que sube y baja
    d=b-a;n=n_(d+.02);q=np.arange(n)/SR;r=np.random.default_rng(s);w=np.interp(q,np.linspace(0,d,max(3,int(d*7))),r.uniform(-1,1,max(3,int(d*7))));f=205*k*(1+vib*w);y=sum(np.sin(TAU*h*np.cumsum(f)/SR)/h**.9 for h in range(1,16));y=filt(y,250,4200)*(1+.25*np.sin(TAU*23*q));m=ritmo(B('q_moscas',a=.5+s%5,b=.5+s%5+min(6,d*1.2+.1)),1.12);m=np.pad(m,(0,max(0,n-len(m))))[:n]
    cubre(a,b,p,rms(rms(y,.1)*.8+rms(m,.1)*.6,.1),g,nombre,pan=pan if callable(pan) else (lambda t:np.full_like(t,pan)))
def pantano(a,b,p,g,dia=1,nombre=''):   # selva de dia o ranas de noche
    x=B('q_selva',a=0,b=min(b-a+.05,12)) if dia else filt(B('q_charco',a=1,b=1+min(b-a+.05,12)),200,8000);cubre(a,b,p,rms(np.pad(x,(0,max(0,n_(b-a)-len(x)))),.08),g,nombre)
def cuenta(t,n,g=-11,nombre=''):   # el contador: clic + notita que sube con cada toque
    clon(t,g-4,1.7,0);camp(t+.01,(0,64,67,71,74,76)[n]+12,g-2,0,.6,nombre)
def pelo(t,g=-13,pan=0,nombre=''):q=tt(.4);A(norm(np.sin(TAU*np.cumsum(260*(1+.5*np.exp(-q/.05)))/SR)*np.exp(-q/.10)*(1+.6*np.sin(TAU*24*q))),t,g,pan,small=-14,name=nombre)   # pelito que vibra
def zas(t,g=-5,nombre='¡ZAS!'):   # mandibula de hojas
    A(tomar('q_mordida',0,.35,.62,60),t,g,small=-9,big=-14,name=nombre);A(sub(.5,170,42,.04,.16,2.4,.5),t,g+1,big=-12);A(tomar('q_tela',2.5,2.75,.7,200),t,g-4);clon(t+.01,g-3,.75);A(barrido(.12,[(0,500),(.11,2600),(.12,2600)],.9,[(0,0),(.11,1),(.12,0)],int(t)),t-.11,g-6)
    for i in range(6):A(toque(int(t*10)+i),t+.03+.022*i,g-8-i,(-1)**i*.4,small=-14)
def guante(t,g=-8,i=0,pan=.1,nombre=''):A(tomar('q_golpebox2' if i%2 else 'q_golpebox',0,.22,1.05+.08*(i%3)),t-.01,g,pan,small=-13,name=nombre);A(sub(.14,190,75,.015,.04,2.,.4),t,g-1,pan)
def baba(t,d,g,s=0,k=1.,nombre=''):A(tomar('q_burbujas',.5+s,.5+s+d,.8*k,120,3000,.05,.15),t,g,small=-14,name=nombre)
def hojas(t,g,s=0,pan=0,nombre=''):A(tomar('q_tela',2.5,2.72,1.1,400),t,g,pan,small=-14,name=nombre);A(pagina(s),t+.02,g-6,pan)
# ----------- 1 gancho -----------
golpe(0,-12,nombre='arranque');pantano(0,3.3,[(0,.8),(3.2,.8),(3.3,0)],-28,1,'pantano de dia');hojas(.02,-10,1,0,'se abre la planta');q=tt(.42);A(norm(np.sin(TAU*np.cumsum(np.interp(q,[0,.42],[130,420]))/SR)+.3*np.sin(TAU*2*np.cumsum(np.interp(q,[0,.42],[130,420]))/SR))*env(.42,[(0,0),(.1,1),(.42,0)]),.02,-18,small=-13);pop(.62,-15,1.,'contador')
aire(1.45,.3,-20,400,1800,.4,2);pelo(1.62,-12,.1,'el dedo toca un pelito');cuenta(1.62,1,-12);[bolita(2.0+.12*i,-25,.7) for i in range(4)];pelo(2.60,-15,.1);cuenta(2.62,2,-14);zas(2.70,-6);aire(2.95,.35,-18,300,1800,.5,3)
# ----------- 2 huele dulce -----------
aire(3.3,.3,-17,400,2600,.2,4);pantano(3.3,6.2,[(3.3,0),(3.5,.8),(6.1,.8),(6.2,0)],-29)
zumba(3.3,5.95,[(3.3,.3),(3.6,.8),(5.5,1),(5.85,.7),(5.95,0)],-16,1.5,lambda t:-.8+1.0*(t-3.3)/2.6,.14,1,'mosca de verdad')
A(brillo(2.4,[(0,8),(2.4,8)],4,nota(76)),3.5,-22,name='olor dulce');[camp(3.80+.10*i,m,-15-i,-.4+.2*i,.8,'dulce' if i==0 else '') for i,m in enumerate((76,79,83))];pop(3.75,-17,1.3);A(toque(5),5.95,-15,.1,small=-14,name='se posa')
# ----------- 3 al primer toque no pasa nada -----------
aire(6.2,.34,-13,400,3000,-.2,6,'barrido');pop(6.24,-19,1.);pantano(6.2,6.97,[(6.2,0),(6.4,.8),(6.9,.8),(6.97,0)],-29)
[tic(6.32+.085*i,-19,1.7+.2*(i%2),-.2) for i in range(7)];M.log.append((6.32,'patitas',-19));pelo(6.98,-9,-.2,'toca el pelito');cuenta(6.98,1,-11,'uno')
for i,(z,m,d) in enumerate(((7.52,83,.16),(7.72,86,.16),(7.92,83,.12),(8.06,79,.26))):   # la planta silba, disimulando
    q=tt(d);f=nota(m)*(1+.012*np.sin(TAU*6*q));A(norm(np.sin(TAU*np.cumsum(f)/SR))*env(d,[(0,0),(.02,1),(d*.8,.8),(d,0)])+.05*filt(np.random.default_rng(i).standard_normal(len(q)),2000,6000)*env(d,[(0,0),(.02,1),(d,0)]),z,-19,.2,small=-13,name='la planta silba, disimulando' if i==0 else '')
# ----------- 4 al segundo se cierra -----------
aire(8.42,.24,-18,400,2600,.2,8);[tic(8.48+.08*i,-19,1.7+.2*(i%2)) for i in range(6)];pelo(9.02,-9,0);cuenta(9.02,2,-10,'dos');A(barrido(.36,[(0,2600),(.36,300)],.7,[(0,.1),(.32,1),(.36,0)],9),9.06,-17,name='un segundo de susto');zas(9.46,-7);A(sub(1.0,95,34,.08,.3,2.2,.4),9.47,-13,big=-10)
zumba(9.62,10.15,[(9.62,0),(9.7,1),(10.1,1),(10.15,0)],-21,1.7,0,.2,2)
# ----------- 5 quedan huecos -----------
aire(10.15,.3,-18,250,1500,0,10);cubre(10.15,14.0,[(10.15,0),(10.4,1),(13.8,1),(14,0)],rms(filt(np.random.default_rng(21).standard_normal(n_(3.86)),60,260),.08),-27,'adentro de la trampa');baba(10.3,1.6,-24,0,.8)
zumba(10.2,11.2,[(10.2,0),(10.4,.8),(11.0,.6),(11.2,0)],-22,1.55,.4,.12,3);[camp(11.45+.12*i,m,-15,(-.0,-.5,.4)[i],.6,'huecos de luz' if i==0 else '') for i,m in enumerate((79,83,86))]
[tic(11.62+.075*i,-20,2.0+.2*(i%2),-.5+.04*i) for i in range(11)];M.log.append((11.62,'la hormiguita camina',-20));A(barrido(.5,[(0,500),(.5,1500)],.5,[(0,0),(.25,1),(.5,0)],12),12.8,-20,-.1,name='se cuela');pop(13.34,-12,1.5,'¡libre!');camp(13.36,88,-15,-.2,.6);mal(13.62,-15,'la mosca no cabe');zumba(13.62,14.0,[(13.62,.8),(13.9,.6),(14.0,0)],-21,1.4,.5,.2,4)
# ----------- 6 pelear -----------
aire(14.0,.26,-18,400,2600,.2,14);cubre(14.0,16.95,[(14.0,0),(14.2,1),(16.8,1),(16.95,0)],rms(filt(np.random.default_rng(22).standard_normal(n_(2.96)),60,260),.08),-27)
A(modal([1180,1790,2620,3900],[.35,.25,.15,.08],[1,.7,.5,.3],.8,.6,3),14.34,-13,name='campana de box');A(modal([1180,1790,2620,3900],[.35,.25,.15,.08],[1,.7,.5,.3],.8,.6,4),14.50,-15);pop(14.33,-16,.8,'se pone los guantes')
for i,z in enumerate((14.98,15.16,15.42,15.70,15.90,16.16)):guante(z,-9 if z not in(15.42,16.16) else -7,i,.2,'golpes de box de verdad' if i==0 else '')
pelo(15.44,-13,.2);cuenta(15.44,3,-12,'tres');pelo(16.18,-13,.2);cuenta(16.18,4,-11,'cuatro');zumba(14.3,16.6,[(14.3,0),(14.6,.6),(16.4,.8),(16.6,0)],-24,1.6,-.2,.16,5)
# ----------- 7 empieza a comersela -----------
aire(16.95,.34,-13,400,3000,-.2,16,'barrido');pantano(16.95,19.45,[(16.95,0),(17.1,.8),(19.3,.8),(19.45,0)],-28,0,'ranas del pantano de verdad');guante(17.30,-13,1);cuenta(17.32,5,-9,'cinco')
A(tomar('q_campana',0,1.6,1.),17.36,-8,.4,small=-14,big=-14,name='campana de comedor de verdad');pop(17.56,-16,.7,'servilleta');[A(modal([3100,4700,6900],[.10,.06,.03],[1,.6,.3],.25,.4,i),17.62+.16*i,-17,-.4+.8*i,name='cubiertos' if i==0 else '') for i in range(2)]
baba(17.95,1.5,-14,2,1.,'baja el jugo');[glup(18.12+.29*i,-14,.1,.62+.03*i,'mastica' if i==0 else '') for i in range(5)];[A(tomar('q_mordida',0,.2,.8,100),18.2+.29*i,-20,small=-14) for i in range(4)];zumba(18.0,19.3,[(18.0,0),(18.1,.9),(19.0,.5),(19.3,0)],-23,1.75,-.5,.22,6)
# ----------- 8 repeticion -----------
q=tt(.40);A(tomar('q_casete',.02,.42,1.0,200),19.42,-13,small=-14,name='rebobina de verdad');A(norm(filt(np.sin(TAU*np.cumsum(np.interp(q,[0,.4],[2400,500]))/SR),300,6000))*env(.4,[(0,0),(.05,1),(.4,0)]),19.40,-22)
for i,z in enumerate((19.88,20.30,20.76,21.20)):
    guante(z,-9,i,-.1);pelo(z+.01,-17,0);q=tt(.24);A(norm(np.sin(TAU*np.cumsum(np.interp(q,[0,.24],[500+120*i,1300+200*i]))/SR)*(1+.6*np.sin(TAU*60*q)))*env(.24,[(0,0),(.03,1),(.24,.2)]),z+.02,-22,.4,small=-14,name='corre por el cable' if i==0 else '');cuenta(z+.24,i+2,-12,'prende otro boton' if i==0 else '')
for i in range(2):q=tt(.14);A(norm(filt(np.sign(np.sin(TAU*nota(64)*q))+np.sign(np.sin(TAU*nota(70)*q)),200,3000))*env(.14,[(0,0),(.01,1),(.12,.9),(.14,0)]),21.47+.20*i,-18,small=-14,name='COMER' if i==0 else '')
golpe(21.46,-11)
# ----------- 9 solo la cascara -----------
aire(21.95,.3,-17,400,2600,.2,18);A(barrido(.95,[(0,400),(.95,1700)],.8,[(0,0),(.2,1),(.8,.8),(.95,0)],19),22.0,-19,name='pasan los dias')
for i in range(9):tic(22.02+.95*(i/9)**.8,-16,.85+.05*i)
q=tt(.62);r=np.random.default_rng(5);y=np.zeros(len(q));ph=np.cumsum(np.interp(q,[0,.62],[34,62])+3*np.interp(q,np.linspace(0,.62,9),r.uniform(-1,1,9)))/SR;y[np.where(np.diff(np.floor(ph))>0)[0]]=1;A(norm(filt(np.convolve(y,modal([520,980,1720],[.012,.008,.005],[1,.6,.4],.05,.2,1))[:len(q)],200,4000))*env(.62,[(0,.4),(.3,1),(.62,0)]),22.94,-13,small=-12,name='se abre rechinando');hojas(23.1,-15,8)
pantano(22.95,25.1,[(22.95,0),(23.4,.6),(25.0,.6),(25.1,0)],-32);A(respira('out',.6,3),23.45,-26,0)
q=tt(.72);A(norm(np.sin(TAU*np.cumsum(np.interp(q,[0,.72],[880,300]))/SR))*env(.72,[(0,0),(.05,1),(.72,.2)]),24.0,-23,.2,small=-13,name='cae la cascara');[A(modal([2300,3900,6100],[.02,.012,.008],[1,.6,.4],.06,.7,i),24.74+(0,.11,.19)[i],-13-4*i,.3,small=-13,name='vacia, no pesa nada' if i==0 else '') for i in range(3)]
# ----------- 10 tu tambien luchaste -----------
aire(25.1,.5,-14,300,2800,0,21,'tu tambien');pantano(25.1,33.3,[(25.1,0),(25.4,.6),(30.5,.5),(32.5,.5),(33.25,.4),(33.3,0)],-31,0);camp(25.4,71,-16,-.2,1.2);camp(25.46,78,-18,.2,1.2,'ella')
for i,z in enumerate((25.86,26.10,26.34,26.58,26.80)):guante(z,-15,i,.1,'luchas por ella' if i==0 else '')
# ----------- 11 y otra mas -----------
aire(27.0,.26,-18,400,2600,.2,23)
for i,(z,n) in enumerate(((27.30,3),(28.62,4),(29.98,5))):
    pop(z-.28,-15,(1.3,1.1,.9)[i],('un mensaje','otra oportunidad','y otra mas')[i]);guante(z,-13,i,.1);cuenta(z+.02,n,-11);A(barrido(.42,[(0,500),(.3,1900),(.42,1900)],.7,[(0,0),(.25,1),(.42,0)],30+i),z,-19,small=-14);glup(z+.50,-12,0,.6-.06*i,'ella se lo traga' if i==0 else '')
    q=tt(.6);A(norm(np.sin(TAU*np.cumsum(np.interp(q,[0,.6],[nota(71-2*i),nota(64-2*i)]))/SR))*env(.6,[(0,0),(.1,1),(.6,0)]),z+.12,-24,-.1,big=-8,name='pierdes color' if i==0 else '')
A(pagina(5),28.36,-19,.1);corr=A(sub(.2,92,52,.03,.07,1.9,.5),29.75,-17)
# ----------- 12 quedaba menos de ti -----------
aire(30.85,.4,-18,250,1700,0,36);A(brillo(1.8,[(0,16),(1.2,12),(1.8,2)],9,nota(71)),31.1,-23,big=-8,name='te vas deshaciendo');A(barrido(1.6,[(0,1500),(1.6,300)],1.0,[(0,0),(.6,1),(1.6,0)],37),31.1,-23)
hojas(32.34,-14,12,0,'se abre otra vez');clon(32.55,-13,1.6,0,'contador en 0');camp(32.56,64,-15,0,.8);[A(sub(.09,170,80,.01,.03,1.7,.4),32.3+.22*i,-18,-.6,name='ya viene el siguiente' if i==0 else '') for i in range(4)]
A(barrido(1.5,[(0,180),(1.5,2600)],1.1,[(0,.1),(.9,.5),(1.46,1),(1.5,0)],38),31.8,-17,name='crece con el redoble')
A(B('q_apaga'),33.255,-5,small=-9,big=-16,name='se apaga');A(sub(.7,95,34,.08,.26,2.,.4),33.3,-9,big=-14)
clip_final()
if __name__=='__main__':mezclar()
