"""Efectos y mezcla de EL PATITO.  python patito_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
def pio(t,n=2,g=-19,p=0,k=1.,nm='',s=0):   # pio pio de patito (hecho con codigo)
    for i in range(n):
        d=.085;q=tt(d);f=k*(1+.03*((i+s)%3))*np.interp(q,[0,d*.35,d],[2900,3900,2500]);A(norm(np.sin(TAU*np.cumsum(f)/SR)+.3*np.sin(TAU*2*np.cumsum(f)/SR))*env(d,[(0,0),(.008,1),(d*.6,.8),(d,0)]),t+.15*i,g-1.2*(i%2),p+.06*(-1)**i,small=-13,name=nm if i==0 else '')
def cuac(t,g=-18,p=0,k=1.,nm=''):   # la mamá
    d=.2;q=tt(d);f=k*np.interp(q,[0,.05,d],[250,290,205]);y=np.sign(np.sin(TAU*np.cumsum(f)/SR))*.6+.4*np.sin(TAU*np.cumsum(f*3)/SR);A(norm(filt(y,500,3600))*env(d,[(0,0),(.015,1),(d*.6,.8),(d,0)]),t,g,p,small=-12,name=nm)
def patas(a,b,g=-22,p0=-.4,p1=.4,s=0,nm=''):
    n=int((b-a)/.12)
    for i in range(n):patita(a+.12*i,g-(i%2),p0+(p1-p0)*i/max(1,n-1),s+i%7,nm if i==0 else '')
camp_=lambda a,b,g=-34,s0=0.,n='':amb('q_pajaros',a,b,g,300,8000,s0%2,n)
# 1 se encariña con lo primero que ve moverse
n=pal('un patito');q=pal('con lo primero');m=pal('moverse');camp_(0,cor('b'),n='el campo');golpe(0,-15,nombre='arranque');A(B('q_huevo',a=0,b=.9),n-.35,-13,0,small=-11,name='se rompe el huevo');pio(n+.25,3,-17,0,1.,'nace');pop(pal('se encariña'),-19,1.1);viaja(q-.2,m-q+.5,-20,300,700,.7,.2,'rueda la pelota');lat(m+.3,-14);amores(m+.35,3,-22,79);pio(m+.45,3,-19,0,1.1)
# 2 mama, persona, pelota
u=pal('Pero puede')-.12;v=pal('una persona');w=pal('O una pelota')-.12;corte(cor('b'),.2,8);camp_(cor('b'),cor('c'),-34,1.);cuac(cor('b')+.15,-17,.2,1.,'la mamá');cuac(cor('b')+.42,-19,.2,1.05);patas(cor('b')+.1,u,-22,-.4,.2,8,'la siguen');pio(cor('b')+.7,2,-20,-.3);corte(u,-.2,10,-20);pasos(u+.05,w,.33,-20,-.2,.3,'una persona',10);pop(v-.03,-19,.9);pio(u+.3,2,-20,-.4,1.05,'',1);corte(w,.2,12,-20)
for i in range(4):pop(w+.1+.24*i,-20-i*.6,.6+.05*i,'rebota' if i==0 else '')
pio(w+.35,3,-19,-.3,1.1,'',2)
# 3 un cientifico hizo la prueba
h=pal('Nacieron');l=pal('lo vieron')-.12;k=pal('y lo siguieron')-.12;corte(cor('c'),.2,18);camp_(cor('c'),cor('d'),-35,.5);teclas(cor('c')+.3,5,-24,.13,'anota')
for i in range(3):A(B('q_huevo',a=0,b=.7),h-.25+.13*i,-16,-.3+.2*i,small=-12,name='nacen' if i==0 else '');pio(h+.4+.2*i,2,-19,-.4+.2*i,1+.06*i,'',i)
corte(l,-.2,20,-22);pop(l+.15,-18,1.1,'lo ven');amores(l+.3,4,-22,76);corte(k,.2,22,-20);pasos(k,cor('d'),.3,-20,-.1,.5,'camina',22);patas(k+.05,cor('d'),-21,-.6,.2,3,'todos detrás');pio(k+.2,4,-20,-.3,1.05,'',1)
# 4 hasta el agua; creian que era su mama
c=pal('Creían')-.12;j=pal('su mamá',1);corte(cor('d'),.2,28);A(B('q_chapuzon'),cor('d')+.05,-15,.1,small=-11,name='al agua');amb('q_agua',cor('d'),c,-27,100,5000,0,'el lago');pio(cor('d')+.35,3,-20,-.3,1.,'',0);corte(c,0,30,-23);amb('q_grillos',c,cor('e'),-37,2000,8000,0,'tarde');acorde(c+.1,cor('e')-c-.1,-21,(60,64,67,72),30,2500,'su mamá');cuac(j,-22,-.2);lat(j+.2,-14);amores(j+.2,3,-23,79)
# 5 llego cuando mas solo estabas; lo seguiste
a=pal('Llegó');s=pal('más solo');z=pal('y lo seguiste')-.12;corte(cor('e'),-.2,38,-22);A(filt(B('q_tormenta',a=0,b=max(3.,cor('f')-cor('e'))),200,6000),cor('e'),-25,0,small=-16,name='llueve');triste(cor('e')+.2,.8,-24,'solo');pasos(a,s+.4,.3,-19,.7,.2,'llega',38);A(B('q_tela',a=0,b=.5),s+.3,-19,.1,small=-13,name='abre el paraguas');acorde(s+.4,z-s-.3,-22,(57,60,64,69),39,2200,'');corte(z,.2,40,-21);pasos(z,cor('f'),.28,-19,-.3,.4,'lo sigues',41);pio(z+.35,2,-20,-.5);amores(z+.3,3,-24)
# 6 no era amor; era el primero que paso
x=pal('no era amor');e=pal('Era el primero')-.12;r=pal('que pasó');corte(cor('f'),0,48,-23);vacio(cor('f'),e,-32,(41,48,53),'');lat(cor('f')+.2,-15);lat(cor('f')+.9,-17);tono(x+.1,.8,420,200,-20,.4,'no era amor');pop(x+.3,-18,.8);corte(e,.2,50,-21);amb('q_ciudad',e,cor('g'),-34,100,5000,2.,'gente que pasa');pasos(e,cor('g'),.24,-21,-.6,.6,'',50);pop(e+.25,-17,1.,'el primero');golpe(r,-15)
# 7 ya creciste; tu escoges a quien seguir
y=pal('Ahora');t7=pal('tú escoges')-.12;o=pal('a quién');corte(cor('g'),-.2,56);camp_(cor('g'),33.2,-32,.3);sube(cor('g')+.1,.7,-20,260,1500,57,0,'ya creciste');cuac(cor('g')+.75,-20,.3,1.15,'ya es grande');camp(y,76,-20,0,.9);corte(t7,.2,58);acorde(t7+.1,33.2-t7,-17,(60,64,67,72,76),59,3600,'tú escoges');pasos(o-.05,33.1,.26,-19,-.2,.4,'tu camino',59);alegre(o,-20);lat(o+.2,-13)
redoble()
if __name__=='__main__':mezclar()
