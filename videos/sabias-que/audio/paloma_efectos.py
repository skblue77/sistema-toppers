"""Efectos y mezcla de LA PALOMA.  python paloma_efectos.py carpeta_con_musica_y_voz salida"""
from efectos import *
rng=np.random.default_rng(11)
# ----------- la caja: grano que baja por el tubo, sale y se lo come -----------
def cae(t,g=-14,nombre='',come=True):
    for i in range(6):bolita(t+.02+.17*(i/5)**1.4,g-3+i*.4,1.15-.05*i,.45)
    for i,z in enumerate((.20,.25,.285)):bolita(t+z,g-1-3*i,.75+.05*i,.35)
    if nombre:M.log.append((t,nombre,g))
    if come:glup(t+.57,g-1,.15,1.15)
def cuu(t,g=-16,k=1.,pan=-.05,a=1.55,b=2.95,nombre=''):A(tomar('q_paloma',a,b,k,380,2600,.05,.2),t,g,pan,small=-14,name=nombre)
def sala(a,b,p,g=-30):
    n=n_(b-a);r=np.random.default_rng(int(a*7));x=filt(r.standard_normal(n),60,420)+.5*np.sin(TAU*100*np.arange(n)/SR)+.2*np.sin(TAU*200*np.arange(n)/SR);cubre(a,b,p,norm(x),g)
sala(0,9.96,[(0,1),(9.9,1),(9.96,0)]);sala(12.68,19.86,[(12.68,1),(14.2,1),(14.35,.4),(19.86,.4)]);sala(25.05,26.3,[(25.05,1),(26.3,1)]);sala(29.08,33.3,[(29.08,1),(33.3,1)])
# ----------- 1 gancho -----------
P1=[.34,.66,.96,1.28,1.5,1.7,1.88,2.05,2.22];golpe(0,-13,nombre='arranque')
for i,z in enumerate(P1):pico_(z,-10 if i<2 else -7.5,1+.02*i,.25,'pica el boton' if i==0 else '')
cae(2.42,-11,'cae un grano');[camp(2.5+.07*i,m,-17-i,.1*i,.4,'le dan comida' if i==0 else '') for i,m in enumerate((76,79,83))];cuu(2.98,-15,1.25,nombre='arrullo feliz',a=1.55,b=2.3)
# ----------- 2 boton -----------
aire(3.55,.42,-12,400,3000,.3,4,'barrido')
for i in range(5):A(toque(i),3.72+.23*i,-20,-.6+.14*i,small=-14,name='pasos en la rejilla' if i==0 else '');bolita(3.73+.23*i,-27,.6,-.6+.14*i)
pop(4.88,-13,1.2,'?');cuu(4.86,-17,1.5,-.1,1.0,1.42,'cuu?');aire(5.02,.55,-12,300,3400,0,5,'acercamiento al boton',.85);camp(5.44,71,-17,.1,.6,'el boton');camp(5.44,78,-20,.1,.6)
# ----------- 3 siempre -----------
aire(5.74,.32,-16,400,3000,-.2,6,'barrido')
for i,(z,m) in enumerate(zip([6.10,6.56,7.02,7.48],(71,74,76,79))):pico_(z,-9,1,.25);camp(z+.12,m,-15,-.1,.5,'siempre: visto' if i==0 else '');cae(z,-14)
pop(7.02,-15,1.1)
# ----------- 4 a veces -----------
aire(7.98,.30,-17,400,3000,.2,7,'barrido')
for i,(z,o) in enumerate([(8.24,0),(8.56,0),(8.88,1),(9.24,0),(9.54,0)]):
    pico_(z,-9,1,.25)
    if o:[camp(z+.10+.05*q,m,-13-q,0,.5,'a veces: visto' if q==0 else '') for q,m in enumerate((79,83))];cae(z,-13)
    else:mal(z+.10,-17,'nada' if i==0 else '')
pop(8.62,-16,1.)
# ----------- 5 maquina de la suerte -----------
aire(9.96,.42,-12,400,3000,-.2,8,'barrido');pico_(10.42,-7,.9,-.05);A(cadena(.22,5,3,.1),10.40,-17,.5,small=-12,name='palanca');clon(10.46,-17,1.3,.5)
ALTO=[11.2,11.72,12.38];META=[24,28,33]
for i,(al,p) in enumerate(zip(ALTO,(-.5,0,.5))):
    u=None
    for z in np.arange(10.44,al,1/240):
        q=al-z;pos=META[i]-(q*13 if i<2 else ((.42*4+(q-.42)*13) if q>.42 else (q/.42)**1.6*1.68));k=int(np.floor(pos*2))
        if k!=u and u is not None:tic(z,-23+(3 if q<.5 else 0),.9+.12*i,p)
        u=k
    clon(al,-14,1.5-.12*i,p,'para un rodillo' if i==0 else '')
for i,al in enumerate(ALTO[:2]):camp(al+.02,(76,79)[i],-16,(-.4,0)[i],.5)
t=tt(.6);f=np.interp(t,[0,.25,.6],[nota(64),nota(63),nota(59)])*(1+.012*np.sin(TAU*6*t));A(norm(filt(sum(np.sin(TAU*h*np.cumsum(f)/SR)/h for h in range(1,7)),150,2200))*env(.6,[(0,0),(.03,1),(.2,.7),(.26,1),(.6,0)]),12.42,-19,.1,small=-12,name='casi...')
# ----------- 6 dejaron de darles -----------
aire(12.68,.38,-12,400,3000,.2,9,'barrido')
for z in np.sort(rng.uniform(13.05,13.8,46)):bolita(z,-25+rng.uniform(-3,2),rng.uniform(.7,1.1),rng.choice([-.6,.5]))
M.log.append((13.05,'se vacian los tanques',-25))
for z in(13.2,13.62,14.05,14.46):pico_(z,-17,1,-.5)
for z in(13.05,13.4,13.72,14.0,14.3,14.62):pico_(z,-17,1.05,.55)
clon(14.30,-9,.9,-.4,'se cierran las compuertas');clon(14.33,-10,.8,.4)
t=tt(.9);f=60+330*np.exp(-t/.28);A(fade(np.tanh(1.5*np.sin(TAU*np.cumsum(f)/SR))*np.exp(-t/.35),.004,.2),14.18,-18,big=-14,name='se va la luz');golpe(14.34,-12)
# ----------- 7 se rindieron -----------
aire(14.86,.32,-16,400,2400,-.2,10);pico_(15.08,-10,.85);pico_(15.36,-12,.8);A(tomar('q_tela',1.32,1.72,1.1,150),15.66,-9,-.4,small=-14,name='bandera blanca');pop(15.68,-17,.9);A(tomar('q_tela',3.90,4.2,1.2,150),15.98,-15,-.4)
cuu(15.86,-15,.82,-.1,1.55,2.75,'arrullo de rendida');A(sub(.3,110,60,.04,.09,1.8,.4),15.94,-17,-.1)
# ----------- 8 siguieron picando -----------
aire(16.68,.32,-15,400,2400,.2,12);P8=[];z=16.98
while z<19.86:P8.append(round(z,3));z+=.40+(.105-.40)*np.clip((z-17)/2,0,1)
for i,z in enumerate(P8):pico_(z,-9+1.5*i/len(P8),1+.22*i/len(P8),.25,'y picando, y picando...' if i==0 else '')
A(barrido(2.7,[(0,260),(2.7,2800)],.9,[(0,0),(1.6,.35),(2.62,1),(2.7,0)],13),17.16,-19,name='pasan los dias')
golpe(19.86,-13,nombre='corte');pop(20.16,-16,1.1,'piensa en el grano');camp(20.2,76,-18,.1,.7);camp(20.32,83,-20,.1,.7)
A(barrido(.62,[(0,400),(.62,3000)],.8,[(0,0),(.5,1),(.62,0)],14),20.7,-18,name='toma impulso');cuu(20.72,-19,1.35,0,1.0,1.42)
pico_(21.36,-4,.72,.4,'un ultimo picotazo');A(sub(.5,120,48,.05,.16,2.2,.4),21.36,-9,big=-8);A(brisa(.7,15,420,2,1.)*env(.7,[(0,0),(.2,1),(.7,0)]),21.4,-19,name='nada')
# ----------- 9 tu tambien -----------
aire(21.72,.3,-17,400,2200,0,16)
for i,z in enumerate((22.02,22.44,22.86)):A(barrido(.26,[(0,900),(.1,3600),(.26,1400)],.8,[(0,0),(.08,1),(.26,0)],20+i),z,-13,.1,small=-16,name='deslizas' if i==0 else '')
A(sub(.18,190,80,.03,.05,2.,.4),22.30,-15,-.05,name='pelota')
for i,z in enumerate((23.72,24.02,24.3,24.56,24.8)):pico_(z,-11,1.05,.2,'la paloma y tu dedo, a la vez' if i==0 else '');A(toque(40+i),z,-16,.2)
# ----------- 10 con ella -----------
aire(25.05,.5,-11,300,2800,0,21,'eres tu');golpe(25.2,-15)
for z in(25.32,25.62,25.9,26.14):pico_(z,-11,.8,.3);mal(z+.09,-22)
# ----------- 11 te amaba / en visto -----------
aire(26.3,.35,-14,400,2600,.2,22);[camp(26.86+.09*i,m,-13-i,.15*i,.8,'te amo' if i==0 else '') for i,m in enumerate((79,83,88))];A(coro(1.1,(64,71,76),[(0,0),(.2,1),(.75,.8),(1.1,0)],5,2200),26.5,-24,big=-12)
A(pagina(3),27.42,-9,0,small=-14,name='pasa la hoja');A(pagina(5),27.56,-14);golpe(27.62,-13);lluvia(27.45,29.08,[(27.45,0),(27.8,1),(28.95,1),(29.08,0)],-9)
pop(27.74,-14,1.25,'hola?');pop(28.10,-14,1.15,'estas ahi?');tic(28.48,-15,1.2,.2);tic(28.56,-15,1.3,.2);t=tt(.7);A(fade(np.sin(TAU*np.cumsum(nota(71)*(1-.055*t))/SR)*np.exp(-t/.3),.02,.2),28.5,-21,big=-10,name='visto')
# ----------- 12 la que maneja la caja -----------
aire(29.02,.3,-15,400,2200,0,23)
for z in(29.3,29.62,29.92,30.2,30.5,30.8):pico_(z,-13,.8,.15)
A(barrido(1.0,[(0,220),(1.,1100)],1.,[(0,0),(.6,1),(1,0)],24),29.25,-15,name='sube la camara: es ella');vidrio(30.02,-17,.8,5,-.5,'frasco de corazones')
# ----------- 13 a veces te contestaba -----------
for z in(31.1,31.38,31.66):pico_(z,-11,.8,.25);mal(z+.09,-23)
A(tomar('q_tela',2.5,2.72,1.3,300),31.5,-19,.4);cae(32.1,-11,'suelta uno solo',come=False);[camp(32.58+.08*i,m,-12-i,.12*i,.9,'te contestaba' if i==0 else '') for i,m in enumerate((76,79,83,88))]
for i in range(2):A(sub(.18,90,55,.03,.06,1.8,.5),32.75+.3*i,-15);A(sub(.16,78,48,.03,.05,1.8,.5),32.86+.3*i,-18)
A(barrido(2.2,[(0,180),(2.2,2600)],1.1,[(0,.1),(1.5,.5),(2.16,1),(2.2,0)],32),31.1,-17,name='crece con el redoble')
A(B('q_apaga'),33.255,-2.5,small=-9,big=-16,name='clic: se apaga');A(sub(.7,95,34,.08,.26,2.,.4),33.3,-9,big=-14)
clip_final()
if __name__=='__main__':mezclar()
