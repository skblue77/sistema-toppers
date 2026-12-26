"""Efectos y mezcla de LA CASITA (Edith Macefield).  python casita_efectos.py carpeta_con_musica_y_voz salida"""
from tanda14 import *
# 1 rechazo un millon por su casita
a=pal('rechazó un millón')-.12;b=pal('por su casita?')-.12;golpe(0,-15,nombre='arranque');campo(0,b,-31,0.25);pio(.5,-24,.4,'pajaritos');corte(a,.2,3,-20);clon(a+.15,-14,.8,.3,'maletín');cristal13(a+.3,6,-18,84,'un millón');roce(a+.8,.25,-15,500,3000,0,4,'no, gracias');corte(b,-.2,5,-20);acorde(b+.05,cor('b')-b-.05,-18,(60,64,67,72),7,2800);amores(b+.2,4,-20)
# 2 querian hacer un centro comercial; dijo que no
q=pal('para hacer')-.1;n=pal('Y dijo que no.')-.12;x=pal('dijo que no.');corte(cor('b'),.2,8,-20);motor14(cor('b')+.05,n,-18);pita(cor('b')+.3,3);toque(q,-13,.4,.8,'letrero',2);corte(n,-.2,10,-20);golpe(x,-9,nombre='NO');mal(x+.05,-18)
# 3 lo construyeron alrededor
l=pal('alrededor de ella.')-.12;corte(cor('c'),.2,14,-20);motor14(cor('c')+.05,l,-21,-.3,'obra',2,24);L=l-cor('c')-.1;martilla([cor('c')+.15+L*i/9 for i in range(9)],-14,.2,'construyen');sube(cor('c')+.1,L,-18,140,900,15,0,'suben los edificios');corte(l,-.2,16,-20);acorde(l+.15,cor('d')-l-.2,-18,(57,64,69,73),17,2700);lat(l+.4,-13)
# 4 el encargado le llevaba la comida; le dejo la casa
t_=pal('terminó')-.12;e=pal('Y ella le dejó')-.12;z=pal('la casa a él.')-.05;corte(cor('d'),.2,20,-20);martilla([cor('d')+.2+.28*i for i in range(int((t_-cor('d')-.3)/.28))],-18,.4);pop(cor('d')+.2,-15,1.,'el encargado');corte(t_,-.2,22,-20);pasos(t_+.05,t_+(e-t_)*.35,.2,-15,-.7,-.2,'llega con comida');brilla(t_+(e-t_)*.42,-17,0,'comida');amores(t_+(e-t_)*.5,5,-20);corte(e,.2,24,-20);cristal13(z-.35,4,-16,88,'la llave');acorde(e+.2,cor('e')-e-.25,-18,(57,60,64,69,72),25,2600);triste(z+.2,.9,-21)
# 5 te han ofrecido algo para que dejes de ser tu
k=pal('para que')-.12;corte(cor('e'),.2,34,-21);clon(cor('e')+.15,-15,.8,.3,'maletín');[pop(cor('e')+.45+.35*i,-15,1+.12*i,'te ofrecen' if i==0 else '') for i in range(3)];corte(k,-.2,36,-21);vacio(k,cor('f')-.05,-26);tono(k+.25,.5,700,260,-17,.3,'la máscara');clon(k+.75,-14,.7,0,'puesta')
# 6 no todo esta en venta
v=pal('está en venta.')-.12;corte(cor('f'),.2,44,-20);aire(cor('f')+.1,.5,-14,500,2800,.4,5,'vuela la máscara');acorde(cor('f')+.3,v-cor('f')-.3,-18,(60,64,67,71),45,2900);lat(cor('f')+.6,-12);corte(v,-.2,46,-20);golpe(v+.05,-11,nombre='no se vende');alegre(v+.2,-16);campo(v,cor('g')-.05,-31,1.25)
# 7 a tu amigo
u=pal('tu amigo…');j=pal('por nadie.');corte(cor('g'),0,52,-22);envia(cor('g')+.35,u+.4);notif(pal('el que')+.1,-15);lat(j-.1,-12);lat(j+.5,-13)
redoble()
if __name__=='__main__':mezclar()
