"""Efectos y mezcla de LA CIGÜEÑA.  python ciguena_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
def crota(t,n=11,g=-19,p=0,nm=''):   # la cigüeña no canta: castañetea el pico (hecho con codigo)
    for i in range(n):A(modal(np.array([1250,2300,3700])*(1+.03*(i%3)),[.018,.011,.006],[1,.6,.35],.06,.6,40+i),t+.062*i*(1-.02*i),g-3*abs(i/n-.4),p+.08*(-1)**i,small=-13,name=nm if i==0 else '')
def aletea(t,n=3,g=-19,p0=-.3,p1=.3,nm=''):
    for i in range(n):A(B('q_alas',a=.1,b=.55),t+.34*i,g,p0+(p1-p0)*i/max(1,n-1),small=-14,name=nm if i==0 else '')
dia=lambda a,b,g=-34,s0=0.,n='':amb('q_pajaros',a,b,g,300,8000,s0,n)
frio=lambda a,b,g=-29,s0=0.,n='':amb('q_viento',a,b,g,80,3500,s0,n)
# 1 cruzaba el mundo cada año por su pareja
c_=pal('cruzaba');y=pal('cada año');p=pal('por su pareja');amb('q_viento',0,cor('b'),-31,120,5000,0,'en el aire');golpe(0,-15,nombre='arranque');aletea(.25,3,-18,-.5,.1,'aletea');viaja(c_-.1,1.2,-20,400,900,-.7,.6,'cruza el mundo');sube_num(y,y+.5,6,-23,'cada año');crota(p-.05,10,-19,.1,'castañetea');lat(p+.3,-14);amores(p+.2,4,-22,79)
# 2 le dispararon; un señor la recogio
d=pal('le dispararon');q=pal('y ya no pudo');h=pal('Un señor')-.12;r=pal('la recogió');corte(cor('b'),.2,8);dia(cor('b'),d,-34);A(B('q_trueno',a=0,b=.9),d-.02,-9,.5,small=-9,big=-10,name='disparo');golpe(d,-9);tono(d+.2,.8,620,150,-17,.4,'cae');roce(d+.35,.5,-22,300,2400,.1,9,'plumas');triste(q+.1,.9,-20,'no puede volar');corte(h,-.2,10);dia(h,cor('c'),-35,2.);pasos(h+.05,r,.3,-19,-.5,0,'llega el señor',12);acorde(r-.05,cor('c')-r,-21,(57,60,64,69),13,2300,'la recoge');crota(r+.45,6,-22,.2);amores(r+.3,3,-24)
# 3 llega el frio; hasta Africa; 13 mil km
f=pal('el frío');i_=pal('él se tenía')-.05;a=pal('Hasta África')-.12;k=pal('13 mil');corte(cor('c'),.2,18);frio(cor('c'),a,-26,0,'el frío');sube(f-.4,.7,-24,300,1800,19);aletea(i_+.1,4,-17,.2,.8,'se va');triste(i_+.6,.9,-23);corte(a,.2,20);amb('q_olas',a,cor('d'),-34,120,5000,1.,'pasa el mar');pop(a+.1,-18,.9,'Africa');sube_num(a+.2,k+.7,13,-22,'kilometros');viaja(a+.1,1.6,-22,350,800,-.6,.6,'')
# 4 ella en el techo esperando
e=pal('esperando');corte(cor('d'),0,28,-22);A(filt(B('q_ventisca',a=0,b=max(2.5,cor('e')-cor('d'))),90,3200),cor('d'),-25,0,small=-16,name='nieva');acorde(cor('d')+.1,e-cor('d'),-25,(45,52,57,60),29,1500,'sola')
for j in range(3):tic(cor('d')+.5+.5*j,-24,.8,-.2)
crota(e,5,-23,0,'llama bajito');triste(e+.4,1.1,-22)
# 5 cada primavera el volvia
v=pal('él volvía');u=pal('Unos 20')-.12;w=pal('volvió');corte(cor('e'),-.2,38);dia(cor('e'),cor('f'),-31,.5,'primavera');viaja(v-.5,.7,-19,900,420,.8,.1,'llega');aletea(v-.45,3,-18,.7,.1);crota(v+.3,9,-18,.15,'se saludan');crota(v+.42,8,-20,-.2);acorde(v+.1,u-v-.1,-19,(60,64,67,72),40,3000,'juntos');amores(v+.3,5,-22,76);corte(u,.2,42);sube_num(u+.05,pal('20 años')+.55,20,-22,'los años');acorde(w,cor('f')-w-.05,-19,(60,64,67,72,76),43,3300,'volvio');lat(w+.1,-14);camp(w+.05,84,-18,0,1.)
# 6 que anda ocupado; que no tiene tiempo
o=pal('que anda');n=pal('Que no tiene')-.12;t_=pal('no tiene tiempo');corte(cor('f'),-.2,48,-22);noche(cor('f'),cor('g'),-36,1.,'cuarto');notif(cor('f')+.15,-20,.3,0,'vienes?');pop(o-.05,-17,.8,'ocupado');mal(o+.35,-20);corte(n,.2,50)
for j in range(int((cor('g')-n)/.24)):tic(n+.1+.24*j,-20 if j%2 else -18,1.1 if j%2 else .9,.3)
pip(t_+.4,-20,.09,1200,'en linea')
# 7 cruza el mundo; ni la calle
x=pal('cruza el mundo');z=pal('El que no')-.12;c2=pal('ni la calle');corte(cor('g'),-.2,56);amb('q_viento',cor('g'),z,-28,120,6000,1.5,'vuela');aletea(cor('g')+.2,4,-18,-.6,.5,'aletea');acorde(x-.1,z-x+.1,-18,(60,64,67,72,76),57,3600,'cruza el mundo');corte(z,.2,58,-20);amb('q_ciudad',z,33.25,-32,100,6000,3.,'la calle');pop(z+.1,-20,.8);mal(c2+.05,-17,'ni la calle');triste(c2+.45,1.1,-21)
redoble()
if __name__=='__main__':mezclar()
