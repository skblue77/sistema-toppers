"""Efectos y mezcla de LA VOYAGER.  python voyager_efectos.py carpeta_con_musica_y_voz salida"""
from tanda3 import *
def bip(t,g=-14,f=1000,d=.12,pan=0,nombre=''):A(np.sin(TAU*f*tt(d))*env(d,[(0,0),(.006,1),(d-.012,1),(d,0)]),t,g,pan,small=-14,name=nombre)
# 1 gancho
golpe(0,-12,nombre='arranque');grillos(0,2.6,[(0,1),(1.6,1),(2.6,0)],-37,nombre='noche');espacio(1.6,4.86,[(1.6,0),(2.7,1),(4.7,1),(4.86,0)],-25,nombre='el espacio')
for i,z in enumerate((.35,1.25,2.0)):tono(z-.12,.14,300,900,-20);viaja(z,.9-.15*i,-19,600,1900,-.3,.3,'mandas un mensaje' if i==0 else '');camp(z,(83,86,88)[i],-15,-.2,.7)
aire(2.3,.8,-15,300,2200,0,4,'sube la camara');A(coro(1.0,(52,59,64),[(0,0),(.4,1),(1.0,0)],20,1300),2.45,-18,big=-8,name='¿quien es?');pop(2.55,-15,.7)
A(brillo(.8,[(0,24),(.8,4)],5,nota(83)),3.38,-16,name='aparece la sonda');camp(3.4,88,-13,0,.8);A(barrido(1.2,[(0,1600),(1.2,300)],1.,[(0,0),(.2,1),(1.2,0)],6),3.6,-19,.4,name='se aleja');A(sub(.2,170,80,.02,.05,2.,.5),3.95,-12,name='NO REGRESA');mal(3.97,-20)
# 2 Voyager
aire(4.86,.32,-14,400,3000,-.2,8);espacio(4.86,6.42,[(4.86,0),(5.0,1),(6.3,1),(6.42,0)],-25,(45,52,57));A(brillo(1.0,[(0,18),(1.0,4)],7,nota(81)),4.95,-18);bip(5.3,-20,1200,.07,.4,'saluda');bip(5.42,-20,1600,.07,.4);A(modal([420,830,1500],[.06,.03,.02],[1,.5,.3],.2,.8,2),5.5,-13,name='VOYAGER 1')
# 3 1977
golpe(6.44,-12,nombre='1977');camp(6.46,76,-14,0,.8);cama('q_ciudad',6.42,9.25,[(6.42,0),(6.6,1),(7.6,.8),(8.4,0),(9.25,0)],-32)
for i in range(3):bip(6.5+.13*i,-22,880)
A(filt(B('q_cohete'),40,9000),6.88,-6,big=-12,name='despega el cohete');A(norm(filt(np.random.default_rng(3).standard_normal(n_(2.3)),40,500))*env(2.3,[(0,0),(.2,1),(1.3,.7),(2.3,0)]),6.9,-11);A(B('q_cohete2'),7.3,-16,.1)
ap=esc('1-115920-A-22',0,3,300,8000) if os.path.exists(ESC+'1-115920-A-22.wav') else None
if ap is not None:cubre(7.05,9.0,[(7.05,0),(7.3,1),(8.0,.7),(8.8,0),(9.,0)],rms(ap,.1),-27,'aplauden')
espacio(8.2,9.25,[(8.2,0),(8.7,1),(9.1,1),(9.25,0)],-25);clon(8.22,-15,1.6,0,'se suelta la sonda');A(brillo(.7,[(0,20),(.7,4)],8,nota(83)),8.3,-19)
# 4 un dia entero para llegar
aire(9.25,.32,-13,400,3200,.2,12,'barrido');espacio(9.25,13.7,[(9.25,0),(9.6,1),(13.4,1),(13.7,0)],-25,(38,45,52))
for i in range(26):pasito(9.5+.143*i,-19-.02*i,-.2,i,'pasitos' if i==0 else '')
for z,n,k in((9.95,'pasa Marte',1.2),(10.42,'Jupiter',.6),(10.85,'Saturno',.8),(11.22,'Neptuno',1.)):A(barrido(.6,[(0,260*k),(.3,1300*k),(.6,300*k)],.9,[(0,0),(.3,1),(.6,0)],int(z*10)),z-.3,-15,.4,small=-13,name=n);A(sub(.3,90*k,50,.1,.15,1.6,.3),z-.05,-16)
def smo(k):return k*k*(3-2*k)
Z=np.linspace(9.55,13.1,900);H=np.array([4.2*(z-9.55)/1.65 if z<11.2 else 4.2+19.8*smo((z-11.2)/1.9) for z in Z])
for i in range(1,25):z=Z[np.searchsorted(H,i-1e-6)] if i<24 else 13.1;tic(z,-15,.9+.015*i,.1)
A(B('q_quindar',a=0,b=.32),13.05,-19,.3);camp(13.1,83,-11,.2,1.0,'llego: 24 horas');camp(13.18,88,-14,.3,.9)
# 5 y otro dia para volver
aire(13.7,.28,-15,400,2600,-.2,16);espacio(13.7,16.27,[(13.7,0),(13.9,1),(15.4,1),(16.0,.4),(16.27,0)],-28)
for i,z in enumerate((13.95,14.75)):q=tt(.55);A(norm(filt(np.sign(np.sin(TAU*np.cumsum(np.interp(q,[0,.55],[62,48]))/SR))*(.6+.4*np.random.default_rng(i).standard_normal(len(q))),90,1400))*env(.55,[(0,0),(.2,1),(.45,.7),(.55,0)]),z,-21,-.4,small=-12,name='se quedo dormido' if i==0 else '')
for i in range(8):tic(13.8+.21*i,-19,1.0 if i%2 else .85,.1)
viaja(13.8,1.6,-25,1500,500,.6,-.4,'la respuesta vuelve');A(barrido(.35,[(0,500),(.18,1700),(.35,500)],.8,[(0,0),(.18,1),(.35,0)],18),15.5,-15);clon(15.80,-13,1.3,.3,'cae en el buzon');notif(15.86,-12,.2,nombre='¡respuesta! 48 horas')
# 6 menos energia
aire(16.27,.3,-16,300,2200,0,20);espacio(16.27,20.77,[(16.27,0),(16.6,1),(18.6,.9),(20.4,.5),(20.77,0)],-24,(40,47,52),'silencio')
for i in range(12):tic(16.6+.14*i,-19,1.25-.03*i)
tono(16.6,1.7,330,120,-18,.3,'baja la bateria');bip(18.32,-17,440,.10,0,'bateria baja');bip(18.46,-17,370,.14)
for z,k,p in((18.62,1.,.5),(19.05,.85,-.5)):A(ritmo(B('q_apaga'),k),z-.03,-7,p,small=-10,name='le apagan un aparato' if k==1. else '');tono(z,.45,500*k,90,-15,.4,pan=p)
q=tt(1.1);A(norm(filt(np.sin(TAU*46*q)*(.5+.5*np.sign(np.sin(TAU*10*q)))+.2*np.random.default_rng(4).standard_normal(len(q)),80,1800))*env(1.1,[(0,0),(.2,1),(.8,.7),(1.1,0)]),18.95,-20,name='tiembla de frio');cubre(18.8,20.77,[(18.8,0),(19.6,1),(20.5,1),(20.77,0)],norm(brisa(2.0,8,320,2,1.)),-25,'frio');camp(19.75,76,-16,0,1.1,'aguanta')
# 7 alguien la escucha
aire(20.77,.34,-14,400,2600,-.2,24,'barrido');cama('q_control',20.77,23.85,[(20.77,0),(21.,1),(23.6,1),(23.85,0)],-25,60,3000,nombre='sala de control de madrugada')
for i in range(5):tic(20.9+.5*i,-24,.8 if i%2 else 1.,-.4)
cubre(20.9,23.8,[(20.9,0),(21.1,1),(22.5,1),(22.62,.25),(23.8,.25)],rms(filt(np.random.default_rng(9).standard_normal(n_(2.95)),900,4200),.05),-31,'pura estatica')
for i,z in enumerate((22.62,23.12,23.55)):bip(z,-9-2*i,1250,.16,.3,'¡pip! ahi sigue' if i==0 else '');A(np.sin(TAU*1250*tt(.16))*env(.16,[(0,0),(.01,1),(.16,0)]),z+.2,-22-2*i,.4,big=-8)
A(modal([420,830,1500],[.06,.03,.02],[1,.5,.3],.2,.8,2),22.70,-15);A(coro(1.1,(64,71,76),[(0,0),(.3,1),(1.1,0)],21,2400),22.7,-20,big=-8)
# 8 tu tambien le escribes
aire(23.85,.32,-14,400,3000,.2,28,'barrido');grillos(23.85,30.0,[(23.85,0),(24.1,1),(29.2,1),(29.4,0),(30.,0)],-38,1)
for i,z in enumerate((24.35,25.45,26.31)):envia(z,-13,.1,30+i,'mandas mensaje' if i==0 else '');viaja(z+.45,.85,-24,700,1700,0,.4);camp(z+1.33,(83,86,88)[i],-15,.4,.8,'se va igual que a ella' if i==0 else '')
# 9 un dia por un ok
q=np.linspace(0,1,33)[1:]
for i,k in enumerate(q):tic(27.42+1.9*k,-16,.85 if i%2 else 1.05,-.4)
M.log.append((27.42,'corre el reloj',-16));A(barrido(1.0,[(0,500),(.5,1500),(1.0,500)],1.,[(0,0),(.5,1),(1.0,0)],34),27.75,-21,name='pasa el dia')
aire(29.36,.24,-16,500,2600,0,36);pop(29.6,-19,1.3)
for i in range(3):tic(29.68+.11*i,-21,1.3)
A(modal([nota(64),nota(64)*2.],[.12,.05],[1,.3],.3,.3,5),30.02,-11,-.2,name='«ok.»');golpe(30.03,-15);crac(30.42,-15,4,'se te parte')
# 10 ya va muy lejos
aire(30.78,.4,-16,300,2000,0,40);espacio(30.78,33.3,[(30.78,0),(31.4,1),(32.9,1),(33.3,0)],-24,(40,47,52),'lejisimos');viaja(30.95,1.5,-22,500,1500,-.1,.3,'tu ultimo mensaje')
for i in range(7):pasito(32.05+.17*i,-16-1.4*i,.3+.05*i,60+i,'ella se va' if i==0 else '')
final_nota(31.1)
clip_final()
if __name__=='__main__':mezclar()
