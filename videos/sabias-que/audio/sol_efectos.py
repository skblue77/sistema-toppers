"""Efectos y mezcla de EL SOL.  python sol_efectos.py carpeta_con_musica_y_voz salida"""
from tanda4 import *
def pajaritos(a,b,g=-34,nombre='',s0=0):cama('q_carricero',a,b,[(a,0),(a+.2,1),(b-.2,1),(b,0)],g,900,9000,s0,nombre)
clic=lambda t,g=-15,n='':A(B('q_apaga'),t,g,.1,small=-10,big=-22,name=n)
# 1 se apaga
a=pal('se apagara');n=pal('no te dar');golpe(0,-13,nombre='arranque');acorde(.1,a,-24,(60,64,67,72,76),1,2800,'el sol');pop(.95,-20,1.3);clic(a+.12,-13,'clic: se apaga');A(sub(.6,80,34,.05,.22,2.,.4),a+.16,-15);espacio(a+.3,n,[(a+.3,0),(a+.5,1),(n-.15,1),(n,0)],-30)
corte(n+.05,.2,2,-18);pajaritos(n,cor('b'),-33,'parque');pop(n+.38,-18,1.2,'¡que lindo dia!')
# 2 el viaje de la luz
m=pal('ocho min');s=pal('y veinte');corte(cor('b'),-.2,8);espacio(cor('b'),cor('c'),[(cor('b'),0),(cor('b')+.3,1),(cor('c')-.2,1),(cor('c'),0)],-31,nombre='espacio');viaja(ini('b')+.1,fin('b')-ini('b')-.1,-27,500,1500,-.6,.6,'la luz viaja')
for i in range(int((fin('b')-m)/.14)):tic(m-.2+.14*i,-26,1.2 if i%2 else 1.)
camp(fin('b')-.2,84,-18,.4,.9,'llega')
# 3 alla y aca
g=pal('todo seg');corte(cor('c'),.2,16);espacio(cor('c'),cor('d'),[(cor('c'),0),(cor('c')+.2,1),(g,.7),(cor('d'),0)],-33);pajaritos(g-.1,cor('d'),-34,s0=2.);let(cor('c')+.12,-20);pop(g+.03,-18,1.1,'aca')
# 4 ninos, pajaros, tu
p=pal('Los pájaros')-.12;q=pal('Tú, con')-.12;corte(cor('d'),-.2,22);pajaritos(cor('d'),p,-37,s0=1.)
for i in range(3):A(sub(.1,300,170,.01,.04,1.5,.5),ini('d')+.12+.5*i,-19,-.3+.3*i,name='pelota' if i==0 else '')
corte(p,.2,24,-20);cama('q_carricero',p,q,[(p,0),(p+.1,1),(q-.1,1),(q,0)],-27,900,9000,3.,'pajaros');corte(q,-.1,26,-20);acorde(q+.05,1.4,-24,(60,64,67,72,76),27,3000,'sol en la cara')
# 5 ya no habria nada
n=pal('ya no hab');corte(cor('e'),.2,32);espacio(cor('e'),cor('f'),[(cor('e'),0),(cor('e')+.3,1),(cor('f')-.2,1),(cor('f'),0)],-28,(36,43,48),'vacio');tono(n+.1,.8,330,150,-22,.4,'nada')
# 6 con ella
corte(cor('f'),-.2,38,-15,'barrido');acorde(ini('f')+.05,1.5,-22,(57,60,64,69,72),39,2600,'ella era tu sol')
# 7 buenas noches, la mano
b=pal('buenas noches');h=pal('Te daba la')-.12;corte(cor('g'),.2,44);notif(b,-18,.1,0,'buenas noches');corte(h,-.2,46,-20);acorde(h+.05,.7,-25,(60,64,67),47,2000);tono(h+.5,.7,300,170,-26,.3,'se va apagando')
# 8 hacia meses
a=pal('se había');m=pal('hacía');corte(cor('h'),.2,52);clic(a+.12,-14,'clic: ya estaba apagada');A(sub(.5,80,34,.05,.2,2.,.4),a+.16,-16)
for i in range(6):A(tomar('q_pagina',.02,.2,1.1,500,9000,.004,.05),m+.02+.17*i,-23,-.3,small=-15,name='pasan los meses' if i==0 else '')
# 9 no era amor
n=pal('no era');corte(cor('i'),-.2,58);acorde(ini('i')+.1,1.2,-26,(57,60,64),59,1600);pop(n+.02,-19,.8);roce(n+.12,.2,-20,900,4500,0,60,'tacha amor');crac(n+.2,-25,3)
# 10 la luz que faltaba
p=pal('por llegar');corte(cor('j'),.2,64,-19);espacio(cor('j'),33.2,[(cor('j'),0),(cor('j')+.3,1),(33.0,1),(33.2,0)],-34);viaja(ini('j')+.05,p+.2-ini('j'),-26,1500,700,.5,.1,'la ultima luz')
for i,m_ in enumerate((88,84,79)):camp(p+.05+.14*i,m_,-22-i,.1,.8,'llega' if i==0 else '')
redoble()
if __name__=='__main__':mezclar()
