"""Efectos y mezcla de PLUTON.  python pluton_efectos.py carpeta_con_musica_y_voz salida"""
from tanda15 import *
# 1 le quitaron lo de planeta y tenia un corazon
a=pal('le quitaron')-.12;b=pal('y resulta que')-.12;q=pal('tenía un corazón?')-.1;golpe(0,-15,nombre='arranque');vacio(0,a,-27,(40,47,52),'espacio');brilla(.4,-20);corte(a,.2,3,-20);roce(a+.35*(b-a),.2,-13,900,5200,.3,4,'le quitan la placa');mal(a+.5*(b-a),-16);corte(b,-.2,5,-20);acorde(q,cor('b')-q-.05,-17,(60,64,67,72,76),7,2800);lat(q+.15,-9,'corazón');lat(q+.75,-11)
# 2 en 2006 ya no contaba como los demas
n=pal('ya no contaba')-.12;z=pal('como los demás.')-.1;corte(cor('b'),.2,8,-20);clon(cor('b')+.1,-13,1.,0,'calendario');corte(n,-.2,10,-20);[tecla_p(n+.1*i,m,-17,.3*(-1)**i,.8,'cuentan' if i==0 else '') for i,m in enumerate((60,62,64,65,67,69,71,72))];golpe(z+.35,-10,nombre='no cuenta');triste(z+.5,.9,-20)
# 3 nueve anos despues, una nave paso cerca
v=pal('una nave')-.12;h=pal('Y ahí estaba.')-.12;corte(cor('c'),.2,14,-20);viaja14(cor('c')+.1,v-cor('c')-.15,-16,-.6,.6,3,'viaja la nave');[tic(cor('c')+.15+(v-cor('c')-.3)*i/8,-16,1+.05*i) for i in range(9)];corte(v,-.2,16,-20);nave15(v,h,-17);motor14(v,h,-26,0,'',3,50);corte(h,.2,18,-20);clon(h+.5,-10,1.2,0,'foto');lat(h+.7,-10);brilla(h+.6,-17)
# 4 un corazon enorme de hielo; ya lo tenia
i_=pal('de hielo.')-.1;y=pal('Ya lo tenía.')-.12;l=pal('Nadie lo había visto.')-.1;corte(cor('d'),.2,20,-20);lat(cor('d')+.15,-8,'corazón enorme');lat(cor('d')+.85,-10);crac13(i_+.05,-14,0,'hielo',3,6);cristal13(i_+.15,7,-17,84);corte(y,-.2,22,-20);acorde(y+.1,cor('e')-y-.15,-18,(57,64,69,73),23,2600);[pop(l+.08*j,-16,.9+.15*j,'lo miran' if j==0 else '') for j in range(3)]
# 5 te sacaron de un grupo, de una casa, de una vida
g_=pal('te sacaron')-.05;c1=pal('De una casa.')-.12;v1=pal('De una vida.')-.12;corte(cor('e'),.2,34,-21);vacio(cor('e'),cor('f')-.05,-27);notif(g_+.1,-12);mal(g_+.25,-17);corte(c1,-.2,36,-21);madera(c1+.1,-14,.3,.7,'puerta',2);pasos(c1+.15,v1-.05,.24,-17,.1,-.3,'se va');corte(v1,.2,38,-20);roce(v1+.2*(cor('f')-v1),.35,-12,2000,9000,.2,5,'recortan la foto');hoja(v1+.6*(cor('f')-v1),-15,.4,'cae')
# 6 nadie se acerco lo suficiente
k=pal('es que nadie')-.12;L=cor('g')-k;corte(cor('f'),-.2,44,-20);triste(cor('f')+.3,1.2,-20);corte(k,.2,46,-20);pasos(k+.05,k+L*.4,.2,-16,.7,.2,'se acerca');acorde(k+L*.35,L*.62,-17,(60,64,67,72,76),45,2900);lat(k+L*.45,-9,'su corazón');lat(k+L*.65,-10);brilla(k+L*.55,-17)
# 7 a esa persona
u=pal('esa persona…');j=pal('de lo que le dijeron.');corte(cor('g'),0,52,-22);envia(cor('g')+.35,u+.4);notif(pal('que vale más')+.1,-15);lat(j+.1,-12);lat(j+.8,-13)
redoble()
if __name__=='__main__':mezclar()
