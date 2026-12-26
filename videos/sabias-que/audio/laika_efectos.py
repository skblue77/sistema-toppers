"""Efectos y mezcla de LAIKA.  python laika_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
def lad(t,g=-17,p=0,n='',q='q_ladra2'):A(B(q,a=0,b=.45),t,g,p,small=-12,name=n)
def jade(t,g=-22,p=0,n='',d=1.):A(B('q_jadeo',a=0,b=d),t,g,p,small=-14,name=n)
def llora(t,g=-20,p=0,n=''):   # quejidito (hecho con codigo)
    d=.5;q=tt(d);f=np.interp(q,[0,.12,.3,d],[620,980,900,560])*(1+.015*np.sin(TAU*7*q));A((np.sin(TAU*np.cumsum(f)/SR)+.25*np.sin(2*TAU*np.cumsum(f)/SR))*env(d,[(0,0),(.06,1),(.35,.7),(d,0)]),t,g,p,small=-12,name=n)
frio=lambda a,b,g=-29,s0=0.,n='':amb('q_viento',a,b,g,80,3200,s0,n)
# 1 al espacio, sabiendo que no iba a volver
e=pal('al espacio');s=pal('sabiendo');v=pal('no iba');amb('q_pajaros',0,e-.5,-36,300,8000,0,'día de lanzamiento');golpe(0,-15,nombre='arranque');jade(.2,-19,.1,'contenta');lad(pal('a una perrita')-.05,-16,.05,'ladra')
for i in range(3):pip(e-1.1+.3*i,-20,.08,900+60*i,'cuenta' if i==0 else '')
cubre(e-.6,s+.35,[(e-.6,0),(e-.2,1),(s-.1,.8),(s+.35,0)],norm(filt(np.tile(B('q_cohete'),2)[:n_(s+.35-e+.65)],40,7000)),-10,'despega el cohete');golpe(e-.35,-11);vacio(s,cor('b'),-27,(38,45,50),'el espacio');pip(s+.3,-22,.07,1400,'bip');pip(s+.95,-24,.07,1400);triste(v,1.3,-20,'no iba a volver')
# 2 Laika, vivia en la calle; porque aguantaba
c=pal('en la calle');k=pal('La escogieron')-.12;q=pal('porque aguantaba');corte(cor('b'),.2,8);frio(cor('b'),k,-27,0,'nieva en la calle');lad(pal('Laika')+.05,-16,0,'Laika','q_ladra');amb('q_ciudad',cor('b'),k,-37,100,3000,1.);llora(c+.2,-21,0,'tiene frío');corte(k,-.2,10);amb('q_control',k,cor('c'),-35,150,5000,0,'laboratorio');pop(k+.25,-18,1.,'la escogen');hoja(k+.4,-20,-.2);clon(q+.1,-18,1.5,0,'el arnés');lat(q+.35,-16)
# 3 a su casa a jugar con sus hijos
h=pal('a su casa');j=pal('a jugar')-.12;corte(cor('c'),.2,18);frio(cor('c'),j,-30,2.,'nieve');pasos(cor('c')+.1,h+.4,.33,-20,-.6,.1,'la lleva',18)
for i in range(8):patita(cor('c')+.2+.17*i,-21,-.5+.09*i,18+i,'' if i else 'camina a su lado')
A(B('q_puerta'),h+.35,-17,.4,small=-12,name='la casa');corte(j,-.2,20,-20);amb('q_hornilla',j,cor('d'),-37,100,3000,0,'chimenea');A(B('q_risa',a=0,b=1.4),j+.25,-20,-.3,small=-12,name='los niños ríen');lad(j+.2,-17,.1,'juega');lad(j+.85,-18,-.1,'','q_ladra')
for i in range(5):pop(j+.15+.45*i,-20,.6+.08*(i%2),'la pelota' if i==0 else '')
vals=(72,76,79,84,79,76)
for i in range(int((cor('d')-j-.2)/.18)):camp(j+.1+.18*i,vals[i%6],-24,.25*(-1)**i,.5,'alegría' if i==0 else '')
# 4 quiza penso que por fin tenia familia
p=pal('que por fin');f=pal('tenía familia');corte(cor('d'),0,28,-24);amb('q_hornilla',cor('d'),cor('e'),-36,100,3000,2.,'');A(B('q_respira',a=0,b=1.2),cor('d')+.2,-22,0,small=-14,name='se duerme');pop(p-.05,-20,1.1,'sueña');acorde(p,cor('e')-p,-20,(57,60,64,69,72),29,2300,'familia');lat(f+.2,-14);amores(f+.15,4,-24,79)
# 5 no debimos hacerlo
u=pal('uno de ellos');n=pal('no debimos')-.12;corte(cor('e'),-.2,38,-22);reloj_=cor('e')+.1
for i in range(int((n-reloj_)/.5)):tic(reloj_+.5*i,-22,.8,.3)
roce(u,.3,-21,300,2400,.2,39,'su foto');acorde(cor('e')+.2,n-cor('e')-.2,-24,(45,52,57,60),40,1500,'');corte(n,0,42,-24);noche(n,cor('f'),-35,2,'mira al cielo');camp(n+.15,88,-19,.3,1.4,'una estrella');triste(n+.45,1.4,-19,'perdón');A(B('q_goteo',a=0,b=.5),n+1.1,-22,-.1,small=-15,name='lágrima')
# 6 te escogieron porque aguantabas todo
x=pal('te escogieron');y=pal('aguantabas todo')-.2;corte(cor('f'),.2,48);acorde(cor('f')+.1,y-cor('f'),-24,(60,64,67,71),49,2300,'');pop(x+.1,-17,1.1,'te escogen');camp(x+.15,79,-19,-.1,.9)
for i in range(4):golpe(y+.1+.27*i,-13+i*.8,nombre='te echan cosas encima' if i==0 else '');roce(y+.1+.27*i,.14,-19,200,1800,.2*(-1)**i,50+i)
# 7 aguantar no es lo mismo que ser querido
z=pal('no es lo mismo')-.12;w=pal('que ser querido');corte(cor('g'),0,56,-24);vacio(cor('g'),z,-31,(38,43,50),'el peso');A(B('q_respira',a=0,b=1.),cor('g')+.15,-20,0,small=-14,name='te cansas')
corte(z,.2,58,-20)
for i in range(4):golpe(z+.15+.12*i,-15+i,nombre='sueltas todo' if i==0 else '')
for i in range(6):patita(w-.5+.1*i,-18,.7-.1*i,60+i,'viene corriendo' if i==0 else '')
acorde(w-.1,33.2-w,-16,(60,64,67,72,76),61,3600,'ser querido');lad(w+.35,-17,.15,'¡guau!','q_ladra');lat(w+.2,-13);amores(w+.3,4,-22,79)
redoble()
if __name__=='__main__':mezclar()
