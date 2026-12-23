"""Efectos y mezcla de EL CORAZON ROTO.  python corazon_efectos.py carpeta_con_musica_y_voz salida"""
from efectos import *
# mismos ritmos que motor/corazon.js: [segundo, latidos por minuto]
R2=[(2.4,84),(3.2,90),(5.2,140)];R9=[(26.4,45),(28.0,50),(29.3,78)];R11=[(31.85,80),(32.4,84),(33.3,125)]
def fas(t,p):
    s=0
    for (a,x),(b,y) in zip(p,p[1:]):
        if t<=a:break
        q=min(t,b);s+=(q-a)*(2*x+(y-x)*(q-a)/(b-a))/120
    return s+max(0,t-p[-1][0])*p[-1][1]/60
def golpes_de(p,a,b,f):   # segundos en los que la fase del latido pasa por f
    T=np.arange(a,b,.002);F=np.array([fas(t,p) if isinstance(p,list) else t*p/60 for t in T])-f;i=np.flatnonzero(np.floor(F[1:])>np.floor(F[:-1]));return T[i]
LUB=lambda k:tomar('q_latido',.155,.40,k,None,2400,.006,.08)
DUB=lambda k:tomar('q_latido',.435,.62,k,None,2400,.006,.08)
def latidos(p,a,b,g,k=1.,nombre=''):   # g: volumen fijo o curva [(t,db),...]
    for j,(f,x,d) in enumerate(((.05,LUB(k),0),(.275,DUB(k),-4))):
        for i,t in enumerate(golpes_de(p,a,b,f)):
            v=(g if isinstance(g,(int,float)) else float(np.interp(t,*zip(*g))))+d;A(x,t,v,name=nombre if i+j==0 else '');A(sub(.16,(110,140)[j],52,.02,.06,2.2,.5),t,v-5)
def bip(t,g=-25,f=980,d=.085,pan=.35,nombre=''):q=tt(d);A(fade(np.sin(TAU*f*q)+.25*np.sin(TAU*2*f*q),.004,.015),t,g,pan,small=-16,name=nombre)
def cuarto(a,b,g=-37):cubre(a,b,[(a,0),(a+.15,1),(b-.1,1),(b,0)],rms(filt(np.random.default_rng(int(a*10)).standard_normal(n_(b-a)),90,480),.08),g)
def vasija(t,g=-13,k=1.,pan=0,nombre=''):A(modal(np.array([310,742,1290,1980])*k,[.10,.06,.035,.02],[1,.7,.4,.25],.35,.5,int(t*83)),t,g,pan,small=-13,name=nombre)
def koto(t,m,g,pan=0,nombre=''):   # cuerda pulsada (Karplus-Strong)
    n=n_(1.0);N=int(SR/nota(m));z=filt(np.random.default_rng(m).uniform(-1,1,N),None,6500);y=np.zeros(n);y[:N]=z
    for i in range(N,n,N):
        z=.498*(z+np.roll(z,1));y[i:i+N]=z[:len(y[i:i+N])]
    A(fade(norm(y),.001,.2),t,g,pan,small=-12,name=nombre)
def papel(t,s,g):A(pagina(s),t,g,small=-14)
# ----------- 1 el corazon en la camilla -----------
golpe(0,-12,nombre='arranque');cuarto(0,6.42);latidos(96,0,1.72,[(0,-11),(1.7,-8)],1.,'latido de verdad');[bip(t,-26,nombre='monitor' if i==0 else '') for i,t in enumerate(golpes_de(96,0,1.72,.06))]
tic(.30,-22,.7,-.4);A(barrido(.22,[(0,900),(.22,1500)],.8,[(0,0),(.1,1),(.22,0)],2),1.10,-23,small=-14,name='se asusta')
crac(1.755,-7,3,'¡CRAC!');golpe(1.76,-7,-9,f=130);vidrio(1.77,-15,.8,5);[bolita(1.84+.08*i,-18-i,.7+.07*i,.4*(-1)**i) for i in range(6)];bip(1.80,-29,980,.60,.35,'biiiip')
# ----------- 2 parece un infarto -----------
aire(2.40,.32,-15,400,2600,.2,5);latidos(R2,2.45,6.36,[(2.45,-15),(3.4,-11),(5.4,-9),(6.36,-9)],1.03,'cada vez mas rapido');[bip(t,-27) for t in golpes_de(R2,2.45,5.42,.06)]
A(tomar('q_tela',2.5,2.75,.9,200),3.05,-15,small=-14,name='mano al pecho');A(sub(.28,130,55,.03,.09,2.2,.4),3.36,-9,big=-14,name='PECHO');pop(3.36,-17,.8)
pop(4.46,-14,1.3,'AIRE');[A(respira(('in','out')[i%2],.26,i,1.1),4.62+.30*i,-19,-.1,name='le falta el aire' if i==0 else '') for i in range(6)]
for i,z in enumerate(np.arange(5.47,6.36,.2415)):bip(z,-22,(1180,880)[i%2],.13,.3,'alarma' if i==0 else '')
A(sub(.5,115,42,.05,.18,2.3,.4),5.50,-7,big=-11,name='¿INFARTO?');pop(5.5,-14,1.)
# ----------- 3 las arterias no estan tapadas -----------
aire(6.42,.34,-13,400,3000,-.2,8,'barrido');cuarto(6.42,10.14);clon(6.55,-14,2.2,0,'prende la radiografia');A(barrido(.5,[(0,120),(.5,120)],.3,[(0,0),(.05,1),(.5,0)],3),6.56,-24)
x=B('q_agua',a=3.,b=6.8);cubre(6.6,10.12,[(6.6,0),(7.0,1),(9.9,1),(10.12,0)],rms(filt(x,250,7000),.08)[:n_(3.6)],-24,'agua que corre: nada tapado')
for i in range(1,6):bip(6.42+.0+(1.818*i-(6.42%1.818)),-32,1500,.04,(-.4,.4)[i%2])
for i,(z,p) in enumerate(((7.62,-.2),(8.18,.1),(8.68,.3),(9.18,0))):aire(z,.34,-21,500,2100,p,i+30,'la lupa' if i==0 else '')
for i,m in enumerate((76,79,83)):camp(9.0+.13*i,m,-13-i*.5,(-.4,.4,0)[i],.8,'todo bien' if i==0 else '');pop(9.0+.13*i,-19,1.2)
pop(9.42,-14,.9,'NADA TAPADO');[A(tomar('q_tela',2.5,2.58,1.6,600),9.40+.14*i,-20,-.5,small=-14,name='se rasca la cabeza' if i==0 else '') for i in range(4)]
# ----------- 4 sin fuerza y se inflo -----------
aire(10.12,.3,-17,400,2600,.2,10);latidos(72,10.2,12.75,[(10.2,-9),(11.4,-10),(12.75,-24)],.95,'late sin fuerza');pop(10.60,-16,1.2);[A(sub(.10,210,120,.012,.03,1.7,.4),z,-17,(-.4,.4)[i%2],name='aprieta' if i==0 else '') for i,z in enumerate(golpes_de(72,10.7,12.7,.05))]
pop(11.88,-15,1.1,'la pila');[bip(11.96+.11*i,-23,900-120*i,.07,.4) for i in range(6)];q=tt(.55);A(fade(np.sin(TAU*np.cumsum(np.interp(q,[0,.55],[300,110]))/SR)*.8+.3*np.sin(TAU*2*np.cumsum(np.interp(q,[0,.55],[300,110]))/SR),.02,.2),12.02,-18,name='SIN FUERZA')
g=tomar('q_globo',.05,.80,1.,200,9000,.03,.05)[::-1];A(g,12.74,-14,small=-12,name='se infla: globo al reves');A(barrido(.72,[(0,240),(.72,1500)],.8,[(0,.1),(.62,1),(.72,0)],12),12.74,-17);A(tomar('q_boing',.42,.8,.7,90),13.42,-16);pop(13.13,-12,.7,'SE INFLÓ')
# ----------- 5 la trampa de pulpos -----------
A(tomar('q_chapuzon',0,.75,.9,80),13.80,-11,small=-13,name='al mar')
n=n_(4.46);y=np.zeros(n);B0=B('q_burbujas')
for k,v,s in ((.62,1.,0),(.85,.6,.4)):z=np.tile(ritmo(B0,k),2);y+=v*z[n_(3+s):][:n]
cubre(13.8,18.24,[(13.8,0),(14.0,1),(18.0,1),(18.24,0)],rms(filt(y,120,2600),.08),-27,'bajo el mar');cubre(13.8,18.24,[(13.8,0),(14.1,1),(18.0,1),(18.24,0)],rms(filt(np.random.default_rng(5).standard_normal(n),50,260),.08),-31)
[koto(z,m,-16,p,'cuerdas de Japon' if i==0 else '') for i,(z,m,p) in enumerate(((14.10,76,-.2),(14.22,71,.1),(14.34,72,.2),(14.52,64,0)))]
for i,z in enumerate((14.0,14.45,14.9)):A(barrido(.30,[(0,260),(.12,900),(.30,300)],.9,[(0,0),(.1,1),(.30,0)],i+50),z,-19,.4-.2*i,name='nada el pulpo' if i==0 else '')
vasija(15.36,-13,1.,0,'vasija de barro');A(sub(.4,105,42,.05,.16,2.2,.4),15.38,-9,big=-12,name='TAKOTSUBO');koto(15.40,64,-15);koto(15.44,71,-17,.2);glup(15.52,-14,0,.9,'se mete');glup(15.70,-16,0,.7);pop(15.97,-13,1.4,'se asoma')
aire(16.55,.45,-17,400,2200,.3,14);vasija(16.62,-17,1.15,-.4);A(LUB(1.),17.0,-12,.4);[camp(17.46+.10*i,m,-13,(-.4,.4)[i],.9,'la misma forma' if i==0 else '') for i,m in enumerate((83,83))];pop(17.52,-13,1.)
# ----------- 6 cuando pierdes a alguien -----------
aire(18.24,.4,-19,300,1800,-.2,16);lluvia(18.24,20.76,[(18.24,0),(18.6,1),(20.5,1),(20.76,0)],-28);[tic(z,-21,.62 if i%2 else .78,-.3) for i,z in enumerate((18.5,19.0,19.5,20.0,20.5))];vidrio(18.62,-20,.6,2,.4,'las tazas')
A(brillo(.9,[(0,8),(.3,18),(.9,3)],7),19.45,-21,.4,small=-10,name='se desvanece');A(barrido(.8,[(0,1900),(.8,350)],1.1,[(0,0),(.15,1),(.8,0)],18),19.45,-20,.4,big=-10);A(coro(1.5,(52,59,64,67),[(0,0),(.4,1),(1.1,.8),(1.5,0)],19,1500),19.3,-21,big=-9)
# ----------- 7 no exagerabas -----------
aire(20.76,.34,-13,400,3000,.2,20,'barrido');cuarto(20.76,23.94)
for i,(z,p,k) in enumerate(((20.84,-.5,.75),(20.95,.5,1.25))):
    pop(z,-14,k,'¡que exagerado!' if i==0 else '')
    for j in range(4):q=tt(.085);A(fade(filt(np.sign(np.sin(TAU*np.cumsum(np.interp(q,[0,.085],[(150,235)[i],(125,200)[i]]))/SR)),500*k,1500*k)*np.exp(-q/.04),.004,.02),z+.10+.115*j,-25,p,small=-15)
[pop(z,-17,.6,'se callan' if i==0 else '') for i,z in enumerate((21.56,21.64))];aire(22.0,.42,-17,400,1800,.4,22)
A(sub(.38,150,48,.04,.11,2.5,.5),22.625,-3,big=-13,name='sello: SÍ DUELE');A(toque(9),22.625,-8);papel(22.64,6,-13);pop(22.86,-17,.8);aire(22.88,.3,-20,500,1700,.4,23)
# ----------- 8 casi nadie te cuenta -----------
aire(23.92,.4,-18,250,1500,0,24);A(sub(.6,80,36,.08,.22,2.,.3),23.95,-11,big=-9,name='se apaga todo');latidos(48,24.0,26.38,-15,.86,'latido lento');A(coro(2.5,(52,59,64),[(0,0),(.6,1),(2.,.9),(2.5,0)],25,1300),23.95,-23,big=-8);cubre(24.1,26.4,[(24.1,0),(24.6,1),(26.1,1),(26.4,0)],brillo(2.3,[(0,5),(1.2,9),(2.3,4)],11),-27,'la luciernaga')
# ----------- 9 vuelve a latir con fuerza -----------
aire(26.40,.34,-17,400,2600,-.2,26)
for i,(z,m) in enumerate(zip((26.74,27.04,27.42,27.86),(71,74,76,79))):papel(z-.02,i+30,-17);camp(z+.03,m,-19,-.45+.3*i,.7,('semana 1','semana 2','semana 3','semana 4')[i])
A(tomar('q_globo',.05,1.75,1.,200,8000,.03,.2),27.02,-20,.1,small=-13,name='se desinfla el globo');pop(27.62,-16,.9)
latidos(R9,26.5,30.08,[(26.5,-19),(27.9,-17),(28.5,-12),(29.45,-12),(29.65,-7),(30.08,-7)],1.,'vuelve a latir');A(coro(2.2,(64,71,76,79),[(0,0),(.9,1),(1.7,.9),(2.2,0)],29,2600),27.95,-22,big=-9,name='amanece');[camp(29.56+.07*i,m,-14-i,.2*(-1)**i,1.1,'¡brazos arriba!' if i==0 else '') for i,m in enumerate((76,79,83,88))]
# ----------- 10 ella te lo rompio -----------
aire(30.10,.36,-13,400,3000,.2,30,'barrido');x=filt(B('q_ciudad',a=1.,b=4.4),90,1500);cubre(30.1,33.3,[(30.1,0),(30.4,1),(32.2,.8),(33.2,0),(33.3,0)],rms(x,.08)[:n_(3.2)],-31,'la calle')
[A(sub(.10,180,85,.012,.035,1.7,.45),z,-13-.8*i,.05+.1*i,name='se va caminando' if i==0 else '') for i,z in enumerate(np.arange(30.25,31.85,np.pi/9))];crac(31.07,-15,7,'lo rompió');vasija(30.5,-22,1.3,.3)
# ----------- 11 pero no se lo quedo -----------
aire(31.85,.34,-17,400,2400,.3,32);glup(31.88,-13,.1,1.1,'la vasija esta vacia');glup(32.02,-16,.1,.9);vasija(31.95,-17,1.2,.2);[A(tomar('q_boing',.42,.62,1.9+.1*i,300),z,-19,.1,small=-13,name='se va el pulpo' if i==0 else '') for i,z in enumerate((31.90,32.30))]
latidos(R11,31.9,33.24,[(31.9,-10),(32.5,-7),(33.24,-5)],1.,'tu corazon');A(coro(1.15,(64,71,76,83),[(0,0),(.6,.8),(1.1,1),(1.15,0)],33,2900),32.15,-18,big=-8,name='amanece otra vez');A(barrido(2.2,[(0,180),(2.2,2600)],1.1,[(0,.1),(1.4,.5),(2.16,1),(2.2,0)],30),31.1,-17,name='crece con el redoble')
A(LUB(.9),33.3,-3,big=-14,name='un latido en lo negro');A(sub(.7,95,34,.08,.26,2.,.4),33.3,-7,big=-13)
clip_final()
if __name__=='__main__':mezclar()
