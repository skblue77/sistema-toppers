"""Efectos y mezcla de EL RECUERDO.  python recuerdo_efectos.py carpeta_con_musica_y_voz salida"""
from efectos import *
def papel(t,g=-16,s=0,pan=0,nombre=''):A(pagina(s),t,g,pan,small=-14,name=nombre)
def deslizar(t,d,g,pan=0,s=0,nombre=''):A(barrido(d,[(0,700),(d*.5,1600),(d,800)],.8,[(0,0),(d*.3,1),(d,0)],s),t,g,pan,small=-14,name=nombre)
def magia(t,g,nombre='',base=76,s=0):A(brillo(1.0,[(0,30),(.4,10),(1.0,2)],s,nota(base)),t,g,big=-10,name=nombre)
def sello(t,g=-10,nombre=''):A(sub(.18,190,80,.02,.05,2.,.5),t,g,small=-14,name=nombre);papel(t+.01,g-5,int(t*7))
def cuarto(a,b,p,g,s=0,nombre=''):cubre(a,b,p,rms(brisa(b-a+.02,s,180,.8,.6)[:n_(b-a)],.08),g,nombre)
# ----------- 1 tocas el recuerdo y cambia -----------
golpe(0,-12,nombre='arranque');deslizar(0,.42,-13,0,1,'sale la foto de la caja');papel(.36,-15,2);cuarto(0,3.5,[(0,.8),(3.4,.8),(3.5,0)],-31,1,'cuarto de noche')
for i,(z,m) in enumerate(((1.22,76),(1.95,79),(2.72,83))):
    aire(z-.02,.26,-21,500,2400,.3-.2*i,3+i);A(toque(i+3),z,-10,.1,small=-14,name='la tocas' if i==0 else '');A(sub(.3,240,90,.03,.09,1.6,.3),z,-12);camp(z+.02,m,-13,.1,1.1,'y cambia' if i==0 else '');A(barrido(.5,[(0,400),(.4,3200),(.5,3000)],.8,[(0,0),(.12,1),(.5,0)],8+i),z,-20,small=-13)
# ----------- 2 no es un video -----------
aire(3.5,.3,-17,400,2600,.2,12);x=B('q_proyector');cubre(3.5,4.46,[(3.5,.3),(3.6,1),(4.42,1),(4.46,0)],rms(x,.12),-14,'proyector de cine',pan=lambda t:np.full_like(t,-.3))
A(crepita:=norm(filt(np.random.default_rng(4).standard_normal(n_(.9))*(np.random.default_rng(5).random(n_(.9))>.996),1500,9000)),3.52,-27)
crac(4.42,-13,7,'se rompe la cinta')
for i in range(12):A(toque(30+i),4.45+.042*i,-15-.5*i,-.3+.05*i,small=-14,name='la cinta suelta aletea' if i==0 else '')
A(barrido(.45,[(0,2600),(.45,500)],.9,[(0,.2),(.08,1),(.45,0)],13),4.44,-14);t=tt(.5);A(norm(filt(np.sin(TAU*np.cumsum(np.interp(t,[0,.5],[330,70]))/SR),80,2500))*env(.5,[(0,1),(.3,.5),(.5,0)]),4.44,-19,small=-14,name='se frena la musica del cine');sello(4.50,-9,'NO ES UN VIDEO')
# telefono descompuesto: cada lata dice otra cosa
aire(5.0,.3,-17,400,2600,-.2,14)
def boca(t,f0,k,pan,nombre=''):   # blablabla dentro de una lata
    for j in range(k):
        d=.085;q=tt(d);f=f0*(1.12 if j%2 else 1.)*(1-.12*q/d);y=sum(np.sin(TAU*h*f*q)/h**.7 for h in range(1,14));y=filt(y,420,1900);A(norm(y)*env(d,[(0,0),(.012,1),(.05,.8),(d,0)]),t+j*.10,-15,pan,small=-13,name=nombre if j==0 else '')
for i,(z,f,p) in enumerate(((5.16,150,-.6),(5.62,235,-.2),(6.02,170,.2),(6.40,260,.6))):
    if i:                                      # viaja por el hilo
        q=tt(.3);A(norm(filt(np.sin(TAU*np.cumsum(np.interp(q,[0,.3],[700,1250]))/SR)*(1+.6*np.sin(TAU*38*q)),400,5000))*env(.3,[(0,0),(.05,1),(.3,0)]),z-.3,-21,p-.2,small=-14,name='viaja por el hilo' if i==1 else '')
    pop(z,-12,(1.2,1.05,.92,.8)[i],('HOLA','OLA','COLA','BOLA')[i]);boca(z+.02,f,2,p,'habla en la lata' if i==0 else '')
mal(6.62,-19,'llego otra cosa')
# ----------- 3 los cientificos -----------
aire(6.92,.36,-13,400,3000,.2,20,'barrido');cubre(6.92,15.9,[(6.92,0),(7.2,1),(15.7,1),(15.9,0)],rms(filt(np.random.default_rng(8).standard_normal(n_(8.98)),90,420),.08),-36,'laboratorio')
for i,z in enumerate((7.14,7.44,7.74,8.04,8.34)):A(toque(50+i),z,-11,(-.5,.5,-.5,.5,-.2)[i],small=-14,name='pone los dibujos' if i==0 else '');pop(z+.01,-19,.9+.08*i);A(sub(.1,260,150,.02,.03,1.5,.3),z,-16)
A(tomar('q_lapiz',.1,.62,1.5,900),8.50,-15,-.2,small=-14,name='encierra la taza')
[papel(9.62+.05*i,-17-i,60+i,-.4+.2*i,'se los quitan' if i==0 else '') for i in range(4)];[pop(9.79+.05*i,-18,1.2+.07*i,'?' if i==0 else '') for i in range(5)]
# ----------- 4 no volvia a su lugar -----------
aire(10.6,.3,-17,400,2600,-.2,22);pop(10.70,-17,.8);A(modal([1180,2350,3900],[.09,.05,.02],[1,.5,.3],.3,.5,3),11.28,-15,-.2,small=-13,name='agarra la taza');pop(11.12,-14,1.1,'AQUI IBA')
for i in range(4):bolita(11.8+.16*i,-23,.6+.04*i,-.1+.1*i)
deslizar(11.76,.8,-18,.1,23,'duda y se mueve');A(modal([1180,2350,3900],[.12,.06,.03],[1,.5,.3],.35,.6,4),12.95,-11,.3,small=-13,name='la pone en otro lado');golpe(12.96,-14);mal(13.08,-13,'mal')
# ----------- 5 su ultimo error -----------
aire(13.74,.3,-17,400,2600,.2,24)
q=tt(1.15);f=np.interp(q,[0,.5,1.15],[58,64,116]);A(norm(filt(np.sign(np.sin(TAU*np.cumsum(f)/SR))*(.6+.4*np.sin(TAU*np.cumsum(np.interp(q,[0,1.15],[7,24]))/SR)),60,900))*env(1.15,[(0,0),(.15,.5),(1.05,1),(1.15,0)]),13.82,-16,.3,small=-15,name='el iman la llama')
[A(modal([1180,2350],[.03,.02],[1,.5],.08,.6,i),13.95+.055*i,-24,-.2) for i in range(6)];deslizar(14.3,.66,-13,.1,25,'se va resbalando')
clon(14.95,-7,1.3,.3,'se pega al error');A(modal([1180,2350,3900],[.12,.06,.03],[1,.5,.3],.35,.6,6),14.97,-13,.3);sello(14.80,-15,'SU ERROR')
# ----------- 6 copia de la copia -----------
aire(15.9,.34,-14,400,3000,-.2,26,'barrido');cubre(15.95,19.42,[(15.95,0),(16.05,1),(19.35,1),(19.42,0)],rms(B('q_copiadora'),.10),-15,'fotocopiadora de verdad')
q=tt(.6);A(norm(filt(np.random.default_rng(6).standard_normal(len(q)),900,3800)*.5+np.sin(TAU*np.cumsum(np.interp(q,[0,.6],[420,560]))/SR)*.25)*env(.6,[(0,0),(.08,1),(.5,.9),(.6,0)]),15.98,-18,small=-15,name='la luz pasa');papel(16.40,-12,70,0,'copia 1')
T_=lambda n:16.7+(n-1)/3*.7 if n<=4 else 17.4+1.95*((n-4)/43)**(1/3)
ult=0
for i in range(2,48):
    z=T_(i)
    if z-ult<.028:continue
    ult=z;papel(z-.02,(-13 if i<8 else -16),71+i%14,.12*np.sin(i),'copia de la copia' if i==2 else '');tic(z,-22,.8+.012*i)
q=tt(2.0);A(norm(np.sin(TAU*np.cumsum(np.interp(q,[0,1.95,2],[180,740,740]))/SR)+.3*np.sin(TAU*2*np.cumsum(np.interp(q,[0,1.95,2],[180,740,740]))/SR))*env(2.0,[(0,0),(1.0,.3),(1.93,1),(2,0)]),17.38,-24,small=-14,name='se acelera')
[camp(19.36+.05*i,m,-13-i,0,1.2,'COPIA 47' if i==0 else '') for i,m in enumerate((71,76,79,83))];golpe(19.36,-9);magia(19.4,-19,'ya es otra cosa',76,3);sello(19.40,-13,'ORIGINAL')
# ----------- 7 todas las noches -----------
aire(20.1,.34,-18,300,1800,0,28);cuarto(20.1,25.4,[(20.1,0),(20.3,1),(22.5,1),(25.3,.4),(25.4,0)],-27,5,'la noche');A(respira('in',.8,3),20.2,-24,0) if False else None
tictac=[20.42,20.92,21.36,21.62,21.86,22.08,22.28,22.46]
for i,z in enumerate(tictac):tic(z,-13 if i<2 else -15,.62 if i%2 else .85,.2)
M.log.append((20.42,'reloj de noche',-13))
A(brillo(.9,[(0,14),(.9,3)],7,nota(71)),20.38,-22,name='aparece su foto')
[(A(sub(.16,92,52,.03,.07,1.9,.5),z,-13,name='una noche, y otra, y otra' if i==0 else ''),A(barrido(.18,[(0,600),(.09,1900),(.18,700)],.8,[(0,0),(.09,1),(.18,0)],80+i),z-.08,-18,small=-14)) for i,z in enumerate(tictac[2:])]
# ----------- 8 cada vez mas bonita, mas buena -----------
aire(22.66,.3,-17,400,2600,.2,30)
[camp(23.36+.06*i,m,-16-i*.6,-.2+.1*i,1.1,'mas bonita: flores' if i==0 else '') for i,m in enumerate((76,79,83))];[pop(23.36+.06*i,-20,1.1+.08*i) for i in range(7)];magia(23.4,-19,'brilla',76,9);golpe(23.36,-17)
A(coro(1.1,(64,71,76,80),[(0,0),(.12,1),(.7,.8),(1.1,0)],14,2600),24.6,-18,big=-9,name='mas buena: aureola y alas');A(tomar('q_alas',0,.5,.8,120,9000,.02,.10),24.62,-13,.2,small=-14);[camp(24.62+.05*i,m,-17-i*.5,.2-.1*i,1.3) for i,m in enumerate((76,80,83,88))];golpe(24.62,-16)
# ----------- 9 le borraste los gritos y las mentiras -----------
aire(25.4,.3,-17,400,2600,-.2,32)
cubre(25.44,26.75,[(25.44,.8),(26.0,1),(26.7,0),(26.75,0)],norm(filt(np.random.default_rng(12).standard_normal(n_(1.31)),70,420)),-23,'se oyen los gritos')
for j,z in enumerate((25.47,25.60,25.72,25.86)):
    d=.12;q=tt(d);y=sum(np.sin(TAU*h*(330-30*j)*(1+.05*np.sin(TAU*30*q))*q)/h**.4 for h in range(1,12));A(norm(np.tanh(2*filt(y,500,3200)))*env(d,[(0,0),(.015,1),(.09,.8),(d,0)]),z,-19,-.4,small=-12)
def borra(a,b,s,pan,nombre):    # goma sobre papel: cinco pasadas
    n=5
    for i in range(n):
        d=(b-a)/n;q=norm(filt(np.random.default_rng(s+i).standard_normal(n_(d)),500,3000)*(1+.7*np.sin(TAU*95*tt(d))));l=tomar('q_lapiz',.3+.5*i,.3+.5*i+d,1.,300,4200,.01,.02);l=np.pad(l,(0,max(0,n_(d)-len(l))))[:n_(d)]
        A(norm(q*.55+l*.8)*env(d,[(0,.1),(d*.45,1),(d,.1)]),a+i*d,-8,pan+(.25 if i%2 else -.25),small=-14,name=nombre if i==0 else '')
borra(26.0,26.78,100,-.3,'borras los gritos');pop(26.80,-17,1.3);papel(27.30,-18,90,.4)
borra(27.36,28.2,110,.3,'borras las mentiras');pop(28.20,-17,1.4);[camp(28.24+.06*i,m,-15-i,0,1.2,'quedo perfecta' if i==0 else '') for i,m in enumerate((71,76,83))];A(coro(.7,(64,71,76),[(0,0),(.15,1),(.7,0)],15,2400),28.2,-19,big=-8)
# ----------- 10 no la extrañas a ella -----------
aire(28.9,.36,-13,400,3000,.2,34,'barrido')
L=np.stack([bucle(esc(q,0,5,250,7500),5.0)[:n_(2.14)] for q in('5-193339-A-10','4-181286-A-10')],1);cubre(28.9,31.04,[(28.9,.2),(29.1,1),(30.9,1),(31.04,0)],rms(L,.08),-22,'llueve de su lado',pan=lambda t:np.full_like(t,-.6))
A(coro(2.0,(64,71,76),[(0,0),(.2,1),(1.6,.8),(2.0,0)],16,2400),29.05,-22,.6,big=-8,name='del otro, puro brillo');sello(29.20,-13,'LA DE VERDAD');camp(29.44,83,-15,.5,.9,'LA QUE RECUERDAS')
[A(sub(.09,170,80,.01,.03,1.7,.4),29.2+.35*i,-20,-.5,name='ella camina' if i==0 else '') for i in range(6)];mal(30.12,-14,'no es ella')
# ----------- 11 la inventaste tu -----------
aire(31.02,.45,-17,250,1700,0,36);cuarto(31.02,33.3,[(31.02,0),(31.3,1),(33.2,1),(33.3,0)],-27,9)
y=tomar('q_lapiz',3.0,5.05,1.05,250);A(y,31.10,-9,.2,small=-14,name='tu lapiz la dibuja');A(barrido(2.2,[(0,180),(2.2,2400)],1.1,[(0,.1),(1.4,.5),(2.16,1),(2.2,0)],37),31.1,-18,name='crece con el redoble')
A(respira('in',.9,4),31.9,-23)
[vidrio(z,-18,1.2,i,0,'el foco parpadea' if i==0 else '') for i,z in enumerate((32.92,33.08))]
A(B('q_apaga'),33.255,-5,small=-9,big=-16,name='se apaga la lampara');A(sub(.7,95,34,.08,.26,2.,.4),33.3,-9,big=-14)
clip_final()
if __name__=='__main__':mezclar()
