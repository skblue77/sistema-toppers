"""Efectos y mezcla de LA VOZ DEL METRO.  python metro_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
andn=lambda a,b,g=-32,s0=0.,n='':amb('q_ciudad',a,b,g,70,1300,s0,n)   # anden: rumor lejano
def aviso(t,g=-19,p=.2,n='',alto=0):   # campanas de anden
    for i,m in enumerate((79,76,72)):camp(t+.24*i,m+alto,g,p,1.1,n if i==0 else '')
def bocina(t,d,g=-24,p=.2,k=1.,n='',s=0):   # voz de altavoz sin palabras (hecha con codigo)
    q=tt(d);f=k*(118+16*np.sin(TAU*1.3*q)+9*np.sin(TAU*3.1*q));x=np.zeros(len(q))
    for h in range(1,16):x+=np.sin(h*TAU*np.cumsum(f)/SR)/h
    e=np.clip(np.sin(TAU*3.6*q-.6)*.7+.5,0,1);y=filt(x*e+.05*filt(rng(s).standard_normal(len(q)),800,3000),420,2600);A(norm(np.tanh(1.8*norm(y)))*env(d,[(0,0),(.05,1),(d-.08,1),(d,0)]),t,g,p,small=-9,big=-14,name=n)
tren_=lambda t,g=-15,d=2.2,p0=-.8,p1=.6,n='',s0=0.:cubre(t,t+d,[(t,0),(t+.5,1),(t+d-.4,.8),(t+d,0)],norm(B('q_tren')[n_(s0):]),g,n,lambda q:np.interp(q,[t,t+d],[p0,p1]))
# 1 iba al metro solo para oir a su esposo
m=pal('iba al metro');o=pal('solo para');e=pal('a su esposo');andn(0,cor('b'),n='el andén');golpe(0,-15,nombre='arranque');aviso(.3,-19,.25,'campanas del andén');pop(m,-19,.8);bocina(o-.05,max(.9,e-o),-24,.25,1.,'la bocina');pop(e-.05,-17,1.,'su esposo');acorde(e,cor('b')-e-.05,-21,(60,64,67,72),4,2600,'lo oye');lat(e+.3,-14);amores(e+.4,3,-23,79)
# 2 el habia grabado el aviso; ya habia muerto
g=pal('el aviso');c=pal('cuidado con');y=pal('Y ya había')-.12;corte(cor('b'),.2,8);clon(cor('b')+.1,-19,1.2,.3,'prende el micrófono');amb('q_casete',cor('b'),y,-36,200,6000,0,'cinta');aviso(g-.2,-21,.2,'aviso',2);bocina(c-.05,max(.9,y-c-.1),-23,.1,1.,'cuidado con el hueco',3);corte(y,0,12,-24);vacio(y,cor('c'),-31,(43,50,55),'su foto');camp(y+.2,60,-20,0,2.2,'ya no está');triste(y+.4,1.1,-21)
# 3 se sentaba y esperaba el tren para oirlo
s=pal('y esperaba');n_a=pal('nada más')-.12;q=pal('para oírlo');corte(cor('c'),.2,18);andn(cor('c'),cor('d'),-31,3.,'andén');roce(cor('c')+.3,.25,-21,300,2200,-.2,19,'se sienta');tren_(s-.1,-14,max(2.,n_a-s+.7),-.8,.7,'pasa el tren');corte(n_a,-.2,20,-24);aviso(n_a+.05,-20,.25,'');bocina(q-.05,max(.9,cor('d')-q-.1),-24,.2,1.,'su voz',5);acorde(q,cor('d')-q,-21,(57,60,64,69,72),21,2500,'lo oye');amores(q+.3,4,-23,76)
# 4 cambiaron la voz; lo perdio de nuevo
v=pal('cambiaron');p=pal('Y lo perdió')-.12;corte(cor('d'),.2,28);andn(cor('d'),p,-32,6.);A(B('q_golpebox2'),v-.05,-13,.3,small=-10,name='quitan la bocina');tono(v,.6,520,140,-20,.4);pip(v+.45,-18,.12,1250,'voz nueva');pip(v+.62,-18,.16,1600);corte(p,0,30,-23);vacio(p,cor('e'),-30,(38,45,50),'silencio');golpe(p+.12,-14);triste(p+.35,1.4,-19,'lo perdió de nuevo');A(B('q_goteo',a=0,b=.5),p+1.1,-22,-.1,small=-15,name='lágrima')
# 5 escribio; buscaron la cinta; la volvieron a poner
b=pal('Buscaron')-.12;k=pal('la cinta');w=pal('y lo volvieron')-.12;z=pal('Solo en esa');corte(cor('e'),.2,38);A(B('q_lapiz',a=0,b=max(.8,b-cor('e')-.1)),cor('e')+.08,-19,.1,small=-14,name='escribe la carta');corte(b,-.2,40);pasos(b,k,.26,-20,-.5,.1,'buscan',40);roce(b+.35,.25,-20,300,2600,.2,41,'cajas');pop(k-.05,-17,1.,'la cinta');A(B('q_casete'),k+.15,-19,0,small=-14,name='rebobina');corte(w,.2,42);aviso(w+.05,-17,.2,'suena otra vez');bocina(w+.5,max(1.,z-w-.5),-23,.2,1.,'su voz de vuelta',7);acorde(w+.3,cor('f')-w-.35,-18,(60,64,67,72,76),43,3300,'volvió');lat(w+.4,-14);amores(w+.5,5,-22,79);pop(z,-18,.9,'la única')
# 6 un audio que no has podido borrar
a=pal('tienes un audio');n=pal('que no has')-.12;r=pal('borrar');corte(cor('f'),-.2,48,-21);noche(cor('f'),cor('g'),-35,0,'cuarto');notif(a-.1,-18,.3,0,'su audio');bocina(a+.15,max(.7,n-a-.15),-27,.3,1.35,'el audio',9);corte(n,.2,50);pop(n+.1,-19,.7,'borrar?');sube(r-.6,.65,-22,200,1500,51);lat(r-.35,-16);lat(r+.25,-15);roce(r+.1,.22,-20,400,3000,.3,52,'quita el dedo')
# 7 no lo borres; hay voces que son casa
h=pal('Hay voces');t7=pal('que también')-.12;x=pal('son casa');corte(cor('g'),-.2,56);camp(cor('g')+.15,76,-20,0,1.,'no lo borres');acorde(h-.1,t7-h+.1,-23,(53,57,60,64),57,2200,'voces');bocina(h,max(.6,t7-h),-28,.3,1.2,'',11);corte(t7,.2,58);A(B('q_prende'),x-.08,-17,.2,small=-13,name='se prende la casa');acorde(x-.1,33.2-x,-16,(60,64,67,72,76),59,3500,'son casa');lat(x+.2,-13);amores(x+.25,4,-22,79)
redoble()
if __name__=='__main__':mezclar()
