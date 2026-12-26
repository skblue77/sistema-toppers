"""Efectos y mezcla de LOS CANDADOS.  python candados_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
rio=lambda a,b,g=-32,s0=0.,n='':amb('q_agua',a,b,g,90,4500,s0,n)
def candado(t,g=-16,k=1.,p=0,n='',s=0):A(modal(np.array([1450,2650,4100,6200])*k,[.05,.035,.02,.012],[1,.7,.5,.3],.2,.7,s),t,g,p,small=-12,name=n);A(sub(.09,340,160,.006,.03,1.6,.4),t,g+1,p)
def cadena(t,d=.8,g=-20,n='',s=0):
    q=rng(s)
    for i in range(int(d/.055)):A(modal(np.array([2100,3400,5200])*q.uniform(.8,1.25),[.02,.013,.008],[1,.6,.4],.08,.6,s+i),t+i*.055+q.uniform(0,.02),g-q.uniform(0,5),q.uniform(-.3,.3),small=-14,name=n if i==0 else '')
def cruje(t,d=.7,g=-15,n='',s=0):   # fierro que se dobla
    q=tt(d);f=np.interp(q,[0,d*.4,d],[190,150,240])*(1+.03*np.sin(TAU*17*q));y=filt(np.sign(np.sin(TAU*np.cumsum(f)/SR))*(.6+.4*rng(s).standard_normal(len(q))),250,2600);A(norm(y)*env(d,[(0,0),(d*.3,1),(d*.8,.7),(d,0)]),t,g,0,small=-9,big=-13,name=n)
# 1 el amor casi tumba un puente
a=pal('el amor');q=pal('casi tumba');u=pal('un puente');rio(0,cor('b'),n='el río');golpe(0,-15,nombre='arranque');acorde(.1,q-.1,-22,(60,64,67,71),4,2700,'París');amores(a,4,-21,76);cruje(q-.1,.9,-13,'cruje el puente',5);golpe(q+.05,-11);golpe(u+.1,-13);cadena(q+.1,.9,-19,'candados que tiemblan',6);roce(u+.2,.5,-20,200,1800,0,7,'polvo')
# 2 ponian un candado con sus nombres; la llave al rio
p=pal('ponían');n=pal('con sus nombres');y=pal('y tiraban')-.12;r=pal('al río');corte(cor('b'),.2,8);rio(cor('b'),cor('c'),-33,3.);pasos(cor('b')+.1,p,.3,-21,-.5,0,'llegan',9);candado(p+.25,-14,1.,.1,'cierran el candado');A(B('q_lapiz',a=0,b=.6),n-.02,-20,.1,small=-15,name='sus nombres');lat(n+.35,-15);corte(y,.2,10)
for i in range(5):camp(y+.12+.1*i,88+(-1)**i*2,-25,-.3+.14*i,.25,'la llave gira' if i==0 else '')
A(B('q_chapuzon'),r+.1,-13,.4,small=-10,name='cae al río')
# 3 para que nadie los separara
s=pal('los separara');corte(cor('c'),-.2,18,-21);acorde(cor('c')+.1,cor('d')-cor('c')-.1,-22,(53,57,60,65),19,2100,'juntos');cadena(cor('c')+.1,.6,-20,'cadena',20);candado(s+.05,-13,.85,0,'¡clac!',21);golpe(s+.05,-15);lat(s+.4,-14)
# 4 un millon, 45 toneladas; un pedazo se cayo
m=pal('un millón');w=pal('45 toneladas');h=pal('Hasta que')-.12;z=pal('se cayó');corte(cor('d'),.2,28);rio(cor('d'),h,-34,6.)
for i in range(18):candado(cor('d')+.1+(m+.4-cor('d'))*(i/18)**.8,-20+.25*i,.85+.4*((i*7)%5)/5,-.5+((i*3)%7)/6,'más y más candados' if i==0 else '',30+i)
camp(m+.45,79,-19,0,.8,'un millón');golpe(w,-10,nombre='45 toneladas');cruje(w+.1,.8,-17,'pesa',48);corte(h,0,30,-22);cruje(h+.1,max(.6,z-h-.2),-13,'se dobla',49);sube(z-.6,.55,-20,200,1600,31);A(B('q_trueno',a=0,b=1.2),z-.08,-12,0,small=-8,name='se rompe');golpe(z-.05,-8);cadena(z+.05,1.,-15,'caen los candados',50);A(B('q_chapuzon'),z+.75,-9,.1,small=-8,big=-11,name='al agua')
# 5 los quitaron; muchos ya ni se hablaban
j=pal('Y muchos')-.12;k=pal('ya ni se');corte(cor('e'),.2,38);A(B('q_copiadora',a=1.,b=1.+max(.9,j-cor('e'))),cor('e'),-25,0,small=-15,name='la grúa');cadena(cor('e')+.1,.7,-19,'cadena',52);candado(cor('e')+.75,-17,.8,.1);corte(j,0,40,-23);vacio(j,cor('f'),-32,(43,50,55),'ya ni se hablan');pop(j+.15,-21,.8);triste(k,1.3,-20,'ni se hablan')
for i in range(3):tic(k+.5+.22*i,-22,.7)
# 6 tu tambien quisiste ponerle candado
c=pal('ponerle');corte(cor('f'),-.2,48,-22);noche(cor('f'),cor('g'),-36,0,'cuarto');cadena(c-.15,.7,-18,'le pone la cadena',54);candado(c+.45,-12,.9,.2,'¡clac!',55);golpe(c+.45,-14);q1=pal('¿Con quién');q2=pal('¿A qué hora');pop(q1-.03,-17,.9,'¿con quién andas?');cadena(q1+.2,.4,-20,'aprieta',56);pop(q2-.03,-17,.8,'¿a qué hora vuelves?');cadena(q2+.2,.5,-19,'',57);triste(q2+.6,1.1,-21)
# 7 el que se quiere quedar se queda con la puerta abierta
x=pal('se queda');o=pal('con la puerta');corte(cor('g'),-.2,56);A(filt(B('q_puerta'),80,5000),cor('g')+.05,-14,.4,small=-11,name='abre la puerta');sube(cor('g')+.1,.8,-24,300,2200,57,.3,'entra la luz');corte(x-.12,.2,58,-20);pasos(x-.05,x+.6,.22,-19,.5,.1,'viene',59);acorde(o-.1,33.2-o,-16,(60,64,67,72,76),59,3600,'puerta abierta');lat(o+.3,-13);amores(o+.2,5,-22,79)
redoble()
if __name__=='__main__':mezclar()
