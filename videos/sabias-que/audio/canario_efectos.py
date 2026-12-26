"""Efectos y mezcla de EL CANARIO.  python canario_efectos.py carpeta_con_musica_y_voz salida"""
from tanda13 import *
# 1 en las minas tambien lo salvaban
n=pal('también salvaban')-.12;q=pal('al canario?');golpe(0,-15,nombre='arranque');vacio(0,n,-31,(33,40,45),'la mina');pio(.35,-17,.3,'canario');corte(n,.2,3,-20);pio(q,-15,0,'canta',1.05,6);lat(q+.25,-13)
# 2 sentia el gas antes; si se caia, a salir
g=pal('sentía el gas');z=pal('antes que todos.');s=pal('Si se caía…')-.12;f=pal('Si se caía…');x=pal('había que salir.');corte(cor('b'),.2,8,-20);gas13(g-.1,s,-21,'gas',1);pio(z-.1,-18,0,'avisa',.8,3);[lat(z+.3+.5*i,-13) for i in range(int((s-z-.2)/.5))];corte(s,-.2,10,-20);tono(f+.05,.5,900,260,-18,.2,'se cae');golpe(f+.5,-13);corte(x-.1,.2,12,-19);pasos(x,cor('c')-.1,.11,-14,-.7,.8,'salen corriendo')
# 3 la jaula con oxigeno
j=pal('una jaula especial.');p=pal('Cerraban la')-.12;o=pal('le abrían el oxígeno…');d=pal('y despertaba.')-.12;corte(cor('c'),.2,14,-20);clon(j+.1,-14,1.1,0,'la jaula');corte(p,-.2,16,-20);A(tomar('q_puerta',0,.5,1.5),p+.35,-14,.2,small=-11,name='cierra la puerta');[toque(o-.05+.13*i,-17,-.3,.8,'la llave' if i==0 else '') for i in range(4)];gas13(o+.1,d+.3,-19,'oxígeno',3,1800,7000);corte(d,.2,18,-20);acorde(d+.1,cor('d')-d-.1,-18,(60,64,67,72),19,2800);pio(d+.4,-14,0,'despierta',1.05,7);aleteo9(d+.5,d+1.1,24,-20,0,3)
# 4 le tenian carino
c_=pal('le tenían cariño.');corte(cor('d'),.2,24,-20);pio(cor('d')+.25,-18,.1,'silba con ellos',1.,4);amores(c_,5,-19);acorde(c_-.1,cor('e')-c_,-20,(57,64,69,73),25,2600)
# 5 sientes todo primero
t0=pal('sientes todo primero.');a=pal('El ambiente')-.12;b=pal('El silencio')-.12;r=pal('El pleito')-.12;corte(cor('e'),.2,34,-21);[pip(t0-.1+.3*i,-19,.12,700+120*i,'lo siente' if i==0 else '') for i in range(3)];corte(a,-.2,36,-21);tono(a+.2,b-a-.2,98,82,-15,.5,'ambiente pesado');corte(b,.2,38,-21);[tic(b+.15+.4*i,-16,.8,.1*(-1)**i) for i in range(int((r-b-.1)/.4))];corte(r,-.2,40,-20);trueno13(r+.12,-11,'el pleito');lat(r+.7,-11)
# 6 cuidas a todos; necesitas aire
k=pal('pero tú también')-.12;y=pal('necesitas aire.');corte(cor('f'),.2,44,-20);madera(cor('f')+.2,-15,0,.5,'los carga');gotas(cor('f')+.6,3,-19);corte(k,-.2,46,-20);A(tomar('q_puerta',0,.5,1.1),y-.15,-14,.2,small=-11,name='abre la ventana');viento10(y-.05,cor('g'),-21,9,'aire');respi(y+.25,-13,0,1.2,'respira');acorde(y,cor('g')-y,-18,(60,64,67,71,76),47,3000);pio(y+.7,-19,.4,'',1.05,5)
# 7 a esa persona
u=pal('esa persona…');l=pal('a los demás.');corte(cor('g'),0,52,-22);envia(cor('g')+.35,u+.4);notif(pal('que siempre cuida')+.1,-15);lat(l,-12);lat(l+.6,-13)
redoble()
if __name__=='__main__':mezclar()
