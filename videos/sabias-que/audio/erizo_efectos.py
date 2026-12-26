"""Efectos y mezcla de EL ERIZO.  python erizo_efectos.py carpeta_con_musica_y_voz salida"""
from tanda12 import *
def husmea(t,g=-18,p=0,n=''):[A(norm(filt(rng(int(t*31)+i).standard_normal(n_(.07)),900,4200))*env(.07,[(0,0),(.02,1),(.07,0)]),t+.13*i,g-.5*i,p,small=-13,name=n if i==0 else '') for i in range(4)]
# 1 las puas no siempre pinchan
q=pal('las púas');z=pal('no siempre');h=pal('pinchan?');golpe(0,-15,nombre='arranque');campo(0,cor('b'),-32,1);husmea(.3,-15,0,'olfatea');puas(q-.1,-13,0,'se le paran las púas');corte(z-.12,.2,3,-20);puas(z,-17,0,'se acuestan',0);roce(h-.1,.5,-18,400,2600,.2,5,'lo acarician');amores(h+.2,2,-22)
# 2 tiene miles; tranquilo las lleva acostadas
c_=pal('Cuando está')-.12;a=pal('acostadas.');corte(cor('b'),.2,8,-20);sube_num(cor('b')+.12,pal('miles.')+.35,12,-19,'5,000 púas');corte(c_,-.2,10,-21);campo(c_,cor('c'),-30,3);puas(a-.6,-18,0,'se acuestan',0);respi(a,-18,0,1.,'tranquilo');alegre(a+.1,-22)
# 3 se le paran cuando tiene miedo
m=pal('tiene miedo.');corte(cor('c'),.2,14,-19);golpe(cor('c')+.1,-13);puas(cor('c')+.12,-11,0,'se le paran de golpe');vacio(cor('c'),cor('d'),-30);rugido(m-.4,-15,.4,1.1,'algo se acerca');[lat(m+.1+.42*i,-12) for i in range(2)]
# 4 nace con las puas bajo la piel, para no lastimar a su mama
n=pal('cuando nace,');e=pal('escondidas');p_=pal('para no')-.12;w=pal('a su mamá.');corte(cor('d'),.2,20,-21);[A(modal(np.array([2100,3300])*(1+.12*i),[.08,.05],[1,.5],.14,.2,40+i),n+.05+.17*i,-16,.3*(i-1),small=-12,name='bebés' if i==0 else '') for i in range(3)];corte(e-.4,-.2,22,-21);toque(e,-16,.1,1.2,'la lupa');brilla(e+.2,-20,.2);corte(p_,.2,24,-21);acorde(w-.3,cor('e')-w+.2,-18,(60,64,67,71),25,2600,'con su mamá');lat(w+.3,-13)
# 5 alguien asi: contesta feo, se cierra, parece que nada le importa
t_=pal('Contesta')-.12;s=pal('Se cierra.');d=pal('Parece')-.12;j=pal('nada le importa.');corte(cor('e'),.2,30,-21);puas(cor('e')+.35,-15,.2,'púas');corte(t_,-.2,32,-20);pop(t_+.1,-16,1.1);golpe(t_+.45,-13,nombre='contesta feo');puas(t_+.42,-15,.3);corte(s-.12,.2,34,-20);puas(s-.05,-13,0,'se cierra');A(tomar('q_puerta',0,.5,.75),s+.15,-14,0,small=-10,name='portazo');corte(d,-.2,36,-21);pop(j-.15,-15,.75,'me da igual')
# 6 no es malo: tiene miedo
o=pal('sea malo…');b=pal('es que tiene')-.12;f=pal('tiene miedo.',1);corte(cor('f'),.2,42,-20);mal(o+.25,-15,'no es malo');corte(b,-.2,44,-21);[lat(f-.3+.4*i,-12-i) for i in range(2)];puas(f+.3,-17,0,'baja las púas',0);pasos(f+.3,f+.9,.15,-17,.5,.1,'se acerca un amigo');acorde(f+.5,cor('g')-f-.6,-17,(60,64,67,72),46,2800)
# 7 a esa persona
u=pal('esa persona…');k=pal('te quiere.');corte(cor('g'),0,50,-22);envia(cor('g')+.35,u+.4);notif(pal('que pincha')+.1,-15);amores(k,3,-21,76,'te quiere');lat(k+.5,-13)
redoble()
if __name__=='__main__':mezclar()
