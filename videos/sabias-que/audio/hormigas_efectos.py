"""Efectos y mezcla de LAS HORMIGAS.  python hormigas_efectos.py carpeta_con_musica_y_voz salida"""
from efectos import *
rng=np.random.default_rng(21)
HOR=lambda a,b:tomar('q_hormigas',a,b,1.,300,9000)          # hormigas de verdad, grabadas de cerca
def bucle_(x,d,xf=.4):return bucle(x,d,xf)
def hormigueo(a,b,p,g,nombre='',s=0):   # miles de patitas: la grabacion mas un granulado fino
    d=b-a;r=np.random.default_rng(s+int(a*13));n=n_(d);x=bucle_(rms(HOR(14.6,19.8),.1),d)[:n];y=np.zeros((n,2))
    for z in np.sort(r.uniform(0,d-.02,int(d*110))):
        e=filt(r.standard_normal(n_(.012)),1800,9000)*np.exp(-tt(.012)/.0022)*r.uniform(.2,1);k=n_(z);q=r.uniform(-.8,.8);y[k:k+len(e),0]+=e*(1-q)/2;y[k:k+len(e),1]+=e*(1+q)/2
    x=np.repeat(x[:,None],2,1) if x.ndim==1 else x;cubre(a,b,p,rms(x*.6+rms(y,.1)*.75,.1),g,nombre)
def patitas(t,n,g,k=1.,pan=0,cada=.052,nombre=''):
    for i in range(n):A(modal(np.array([1900,3300,5600])*k*rng.uniform(.9,1.1),[.006,.004,.002],[1,.6,.4],.03,.8,int(t*50)+i),t+i*cada+rng.uniform(-.006,.006),g-rng.uniform(0,4),pan,small=-18,name=nombre if i==0 else '')
def selva_(a,b,p,g=-23,nombre=''):cubre(a,b,p,rms(filt(banco('q_selva',a=2+a%12,b=2+a%12+(b-a)+.05),250,9000),.08),g,nombre)
def paso(t,g=-15,pan=0,s=0):A(toque(60+s),t,g,pan,small=-14);A(sub(.13,150,80,.02,.04,1.7,.35),t,g-1,pan)
def pasos(a,b,cada,g=-16,pan=0,nombre=''):
    for i,z in enumerate(np.arange(a,b,cada)):paso(z,g,pan,i%6);(M.log.append((z,nombre,g)) if i==0 and nombre else None)
def papel(t,g,s=0,nombre=''):A(pagina(s),t,g,0,small=-14,name=nombre)
def viento(a,b,p,g,s,nombre=''):cubre(a,b,p,norm(brisa(b-a,s,320,2,1.)),g,nombre)
selva_(0,S3:=10.08,[(0,.9),(3.5,.7),(3.6,1),(10.0,1),(10.08,0)],nombre='selva');selva_(10.08,15.06,[(10.08,0),(10.2,1),(15,1),(15.06,0)]);selva_(19.2,22.42,[(19.2,0),(19.3,1),(22.36,1),(22.42,0)])
# ----------- 1 gancho -----------
hormigueo(0,3.56,[(0,1),(1.6,.8),(2.72,.8),(3.0,.45),(3.56,.5)],-13,'miles de patitas');golpe(0,-12,nombre='arranque');A(barrido(1.2,[(0,2600),(1.2,300)],1.,[(0,1),(.4,.6),(1.2,0)],3),0,-13)
patitas(.30,34,-14,.8,0,.070,'camina en su sitio')
t=tt(.55);f=np.interp(t,[0,.55],[nota(76),nota(59)])*(1+.02*np.sin(TAU*7*t));A(norm(filt(sum(np.sin(TAU*h*np.cumsum(f)/SR)/h for h in range(1,5)),200,3000))*env(.55,[(0,0),(.03,1),(.4,.7),(.55,0)]),2.44,-20,0,small=-12,name='se le acaban las fuerzas')
golpe(2.90,-9,nombre='cae');A(filt(rng.standard_normal(n_(.2)),300,3000)*np.exp(-tt(.2)/.04),2.9,-17);A(coro(.75,(76,83),[(0,0),(.15,1),(.75,0)],3,3200),2.98,-25,big=-10,name='su almita sube')
# ----------- 2 casi no ven -----------
aire(3.58,.34,-14,400,3000,.2,4,'corte');cubre(3.56,4.66,[(3.56,0),(3.66,1),(4.56,1),(4.66,0)],norm(filt(np.random.default_rng(8).standard_normal(n_(1.1)),90,420)),-24,'todo borroso');pop(3.92,-13,1.2,'?');patitas(3.75,9,-17,.55,0,.1)
for z in(3.72,4.12,4.40):A(barrido(.16,[(0,900),(.08,1700),(.16,900)],.6,[(0,0),(.08,1),(.16,0)],int(z*9)),z,-21,small=-14,name='antenas que tantean' if z<4 else '')
# ----------- 3 el olor -----------
aire(4.68,.34,-15,400,3000,-.2,5);cubre(4.66,7.04,[(4.66,0),(4.8,1),(6.95,1),(7.04,0)],rms(bucle_(rms(HOR(7.6,10.4),.1),2.4)[:n_(2.38)],.1),-13,'hormigas en fila');patitas(4.75,40,-18,.75,0,.056)
A(brillo(1.7,[(0,8),(.6,18),(1.7,6)],5,nota(76)),5.25,-23,big=-12,name='rastro de olor');pop(5.62,-15,1.1);A(barrido(1.6,[(0,600),(.8,1500),(1.6,700)],.7,[(0,0),(.4,1),(1.2,.8),(1.6,0)],9),5.2,-22)
# ----------- 4 pierden el camino -----------
aire(7.04,.34,-13,400,3000,.2,6,'barrido');hormigueo(7.04,10.08,[(7.04,0),(7.15,.8),(7.55,.8),(7.62,.25),(8.3,.3),(8.7,1),(10.0,1.2),(10.08,0)],-16,'la fila de hormigas')
A(barrido(.40,[(0,2600),(.34,500),(.40,400)],.9,[(0,.2),(.34,1),(.40,0)],7),7.22,-14,.4,small=-14,name='cae una hoja');A(pagina(7),7.6,-9,.4,small=-14);golpe(7.62,-12);pop(7.76,-13,1.25,'?')
for i,z in enumerate((7.80,7.98,8.16)):patitas(z,2,-13,1.2,(-.2,.2,0)[i],.05,'busca' if i==0 else '')
A(barrido(1.55,[(0,350),(1.55,1700)],.9,[(0,0),(1.3,1),(1.55,0)],8),8.45,-17,pan=0,name='se cierra el circulo');[camp(9.42+.07*i,m,-15-i,0,.6) for i,m in enumerate((71,70))]
# ----------- 5 365 metros -----------
aire(10.08,.36,-12,400,3000,-.2,9,'barrido');golpe(10.24,-13)
for i in range(13):tic(10.28+.06*i,-23,1.3-.03*i)
M.log.append((10.28,'los anos corren hacia atras',-23));camp(11.06,76,-15,0,.8,'1921');camp(11.06,64,-19,0,.9);hormigueo(10.08,15.06,[(10.08,0),(10.3,.6),(14.9,.6),(15.06,0)],-23)
cin=rms(tomar('q_cinta',0,2.2,1.,200),.1);A(cin[:n_(1.75)]*env(len(cin[:n_(1.75)])/SR,[(0,1),(1.6,1),(1.75,0)]),12.46,-10,.2,small=-14,name='cinta metrica');A(barrido(1.8,[(0,300),(1.8,2200)],.8,[(0,0),(1.4,1),(1.8,0)],11),12.45,-17)
for i,k in enumerate(np.linspace(0,1,26)**.8):tic(12.47+1.72*k,-22,.9+.5*k)
golpe(14.24,-9,nombre='365 metros');clon(14.24,-14,1.6);[camp(14.25+.05*i,m,-13-i,.15*i,.9) for i,m in enumerate((71,76,83))]
# ----------- 6 dos horas y media por vuelta -----------
aire(15.06,.32,-14,400,3000,.2,12,'barrido');pop(15.32,-15,1.05);hormigueo(15.06,17.42,[(15.06,0),(15.2,.8),(17.3,.8),(17.42,0)],-19)
for i,z in enumerate(np.arange(15.24,17.2,.122)):tic(z,-15 if i%2 else -13,.55 if i%2 else .75,.1);(M.log.append((z,'reloj acelerado',-13)) if i==0 else None)
A(barrido(1.95,[(0,500),(1.95,1800)],.7,[(0,.2),(1.8,1),(1.95,0)],13),15.2,-19);camp(17.16,83,-14,0,1.,'una vuelta');camp(17.16,76,-17,0,1.)
# ----------- 7 toda la noche -----------
A(barrido(.7,[(0,1500),(.7,180)],.9,[(0,0),(.12,1),(.7,0)],14),17.40,-14,name='cae la noche')
g=np.zeros(n_(1.9));w=tt(1.9);g=np.sin(TAU*4300*w)*(np.sin(TAU*31*w)>.1)*(np.sin(TAU*2.1*w)>-.3);cubre(17.42,19.2,[(17.42,0),(17.7,1),(19.1,1),(19.2,0)],norm(filt(g,3000,6000)),-31,'grillos');hormigueo(17.42,19.2,[(17.42,0),(17.6,.9),(19.1,.9),(19.2,0)],-18)
A(coro(1.8,(52,59,64,71),[(0,0),(.5,1),(1.4,.9),(1.8,0)],7,1500),17.42,-20,big=-10,name='noche');A(brillo(1.4,[(0,6),(.5,10),(1.4,4)],15,nota(83)),17.6,-27,big=-12)
# ----------- 8 todas creen que van avanzando -----------
aire(19.2,.34,-13,400,3000,-.2,15,'barrido');patitas(19.32,42,-15,.72,0,.068,'camina contenta');cubre(19.2,22.42,[(19.2,0),(19.35,1),(22.3,1),(22.42,0)],rms(bucle_(rms(HOR(7.6,10.4),.1),3.3)[:n_(3.22)],.1),-20)
A(barrido(.85,[(0,500),(.85,1900)],.4,[(0,.4),(.8,1),(.85,0)],16),19.52,-23,name='la barra sube');pop(19.94,-14,.95,'piensa: ya casi');[camp(20.42+.08*i,m,-16-i,.1*i,.6) for i,m in enumerate((76,79,83))]
pop(21.14,-12,1.35);golpe(21.16,-13,nombre='el mapa de verdad')
t=tt(1.);f=np.interp(t,[0,.12,.5,1.],[nota(67),nota(67),nota(64),nota(59)])*(1+.012*np.sin(TAU*6*t));A(norm(filt(sum(np.sin(TAU*h*np.cumsum(f)/SR)/h for h in range(1,6)),160,2400))*env(1.,[(0,0),(.04,1),(.7,.7),(1.,0)]),21.24,-19,0,small=-12,name='solo da vueltas')
# ----------- 9 tu tambien -----------
aire(22.42,.5,-11,300,2800,0,21,'eres tu');golpe(22.9,-14);viento(22.42,33.0,[(22.42,0),(22.8,1),(31.5,.9),(33.0,.4)],-28,4,'viento lejano')
pasos(22.56,23.46,.33,-14,.1,'tus pasos');patitas(22.6,14,-20,.75,-.5,.06)
# ----------- 10 chat, fotos, pelea -----------
aire(23.52,.36,-15,400,2600,.2,22);pasos(23.66,24.34,.25,-15,0);aire(24.36,.5,-18,300,1500,.4,23)
pop(24.42,-12,1.25,'su chat');pop(24.60,-15,1.05);tic(24.76,-16,1.2,.3)
pasos(24.72,25.1,.17,-16,0);aire(25.12,.5,-17,300,1700,.4,24);A(B('q_camara'),25.26,-11,.3,small=-14,name='sus fotos');camp(25.36,79,-18,.2,.6)
pasos(25.62,26.3,.15,-16,0);aire(26.38,.6,-15,300,1900,.4,25);crac(26.50,-9,6,'la misma pelea');golpe(26.52,-11)
for z in(26.62,26.74):A(filt(rng.standard_normal(n_(.12)),1500,8000)*np.exp(-tt(.12)/.03)*(np.sin(TAU*70*tt(.12))>0),z,-17,.4)
# ----------- 11 esta vez si -----------
aire(27.1,.34,-14,400,2600,-.2,26,'otra vuelta');pasos(27.3,29.85,.224,-16,0,'corre')
for i,z in enumerate((27.72,28.55,29.30)):
    aire(z+.05,.55,-18,300,2100,(.5,.5,.5)[i],27+i)
    for q,m in enumerate(((76,80,83),(74,77,81),(70,73,76))[i]):camp(z-.06+.06*q,m,-15-q,.3,(.9,.7,.5)[i],('esta vez si','otra vez si...','...') [i] if q==0 else '')
    if i:clon(z-.02,-17-i,.8-.12*i,.4)
for i,z in enumerate((27.32,28.14,28.93)):pop(z,-15,1.1-.08*i)
A(tomar('q_tela',2.5,2.72,.9,120),29.34,-16,.4)
# ----------- 12 no estas avanzando -----------
aire(29.92,.7,-12,250,1900,0,30,'se aleja la camara');pasos(30.1,31.7,.21,-18,-.5,'corre sin avanzar');A(coro(1.7,(64,67,71),[(0,0),(.4,1),(1.4,.8),(1.7,0)],9,1800),30.05,-23,.4,big=-10,name='ella, en otro mundo');mal(30.46,-15,'distancia: igual');pop(30.46,-15,.9)
# ----------- 13 otra vuelta -----------
aire(31.74,.5,-11,300,2600,0,33,'corte');hormigueo(31.74,33.3,[(31.74,.5),(32.4,1),(33.2,1.5),(33.3,0)],-11,'las hormigas y tu');pasos(31.84,33.2,.21,-16,0)
for i,k in enumerate(np.linspace(0,1,24)**.55):tic(32.05+1.08*k,-20+3*k,.9+.5*k)
A(barrido(1.5,[(0,180),(1.5,2600)],1.1,[(0,.1),(1.,.5),(1.46,1),(1.5,0)],34),31.8,-16,name='crece con el redoble')
A(barrido(.34,[(0,2600),(.33,160)],1.,[(0,0),(.05,.7),(.31,1),(.34,0)],35),32.97,-13,name='se cierra');golpe(33.28,-7,nombre='cerrado');A(sub(.7,95,34,.08,.26,2.,.4),33.3,-9,big=-14)
clip_final()
if __name__=='__main__':mezclar()
