"""Efectos y mezcla de EL PAJARO QUE NO PARA.  python aguja_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
mar_=lambda a,b,g=-30,s0=0.,n='':amb('q_olas',a,b,g,60,6000,s0,n)
def vuela(a,b,g=-24,cada=.42,n=''):   # aleteo parejo, uno por golpe de ala
    i=0
    while a+i*cada<b-.1:aire(a+i*cada,.24,g-(i%2)*2,900,380,.15*(-1)**i,60+i,n if i==0 else '');i+=1
# 1 once dias sin parar
o=pal('once días');q=pal('sin parar');mar_(0,cor('b'),n='el mar');golpe(0,-15,nombre='arranque');A(B('q_alas',a=0,b=.8),.05,-19,0,small=-13,name='alas');vuela(.8,cor('b'),-24,.42,'vuela');sube_num(o,q+.15,11,-20,'11 dias');golpe(q+.15,-15);acorde(q+.15,cor('b')-q-.3,-22,(52,59,64,68),6,2600,'sin parar')
# 2 de Alaska a Australia
a=pal('a Australia');h=pal('Sin comer')-.12;l=pal('Sin tocar');corte(cor('b'),.2,8);A(B('q_viento',a=0,b=max(1,h-cor('b'))),cor('b'),-27,0,small=-17,name='viento');pop(pal('Alaska'),-18,.8,'Alaska')
for i in range(12):tic(cor('b')+.2+(a+.5-cor('b')-.2)*i/12,-22,1+.04*i,.5-.08*i)
pop(a+.05,-18,1.1,'Australia');corte(h,-.2,12,-22);mar_(h,cor('c'),-31,2.);vuela(h+.1,cor('c'),-25);pop(h+.05,-20,.9);mal(h+.3,-19,'sin comer');corte(l-.1,.2,14,-24);pop(l,-20,.8);mal(l+.2,-19,'sin tocar tierra')
# 3 cinco meses
m=pal('cinco meses');corte(cor('c'),.2,18);amb('q_pajaros',cor('c'),cor('e'),-34,400,8000,0,'la orilla');tono(cor('c')+.15,.12,2300,2900,-21,.2,'pajarito');tono(cor('c')+.32,.12,2500,3100,-22,.2);A(B('q_pagina',a=0,b=.5),m-.05,-20,.3,small=-14,name='calendario');alegre(m+.1,-20,'cinco meses')
# 4 encogen su panza
s=pal('Antes de salir')-.12;e=pal('encogen');p=pal('su propia panza');w=pal('para no cargar')-.12;d=pal('de más');corte(cor('d'),0,26,-21);pop(cor('d')+.05,-18,.7,'como le hacen');corte(s,.2,28,-23);glup(s+.15,-20,0,.8,'la panza');tono(e,p+.5-e,520,170,-16,.4,'se encoge')
for i in range(6):patita(e+.1+.16*i,-21,0,70+i)
pop(p+.5,-17,1.5,'chiquita');corte(w,-.2,32,-20);A(B('q_viento',a=1,b=1+max(1,cor('e')-w)),w,-28,0,small=-18);vuela(w+.05,cor('e'),-22,.36,'despega')
for i in range(3):tono(w+.25+.12*i,.5,700-90*i,250,-22,-.3);A(B('q_chapuzon',a=0,b=.7),w+.75+.13*i,-19-i,-.4,small=-12,name='deja las maletas' if i==0 else '')
# 5 cargando con todo
z=pal('cargando');corte(cor('e'),.2,40);mar_(cor('e'),cor('g'),-28,4.,'el mar');bur(cor('e')+.3,-22,0);golpe(z,-15,nombre='pesa');triste(z+.05,1.1,-22);A(B('q_charco',a=0,b=.7),z+.35,-19,0,small=-12,name='se hunde')
# 6 no ves tierra
v=pal('no ves');corte(cor('f'),-.2,46,-24);acorde(cor('f')+.1,cor('g')-cor('f')-.1,-25,(45,52,57,60),47,1500,'cansado');A(B('q_respira',a=0,b=1.2),cor('f')+.2,-24,0,small=-15,name='suspira');triste(v,1.,-22)
# 7 suelta; falta menos
n=pal('Falta menos')-.12;x=pal('de lo que crees');corte(cor('g'),.2,54);mar_(cor('g'),33.25,-29,6.)
for i,t0 in enumerate((.25,.6)):aire(cor('g')+t0,.5,-18,500,1500,-.5+i,80+i);A(B('q_chapuzon'),cor('g')+t0+.78,-12-i,-.6+1.2*i,small=-9,name='la suelta' if i==0 else 'y la otra')
acorde(cor('g')+1.1,n-cor('g')-1.1,-23,(57,60,64,69),57,2200,'mas ligero');corte(n,.2,58);vuela(n+.05,33.2,-25,.36);A(B('q_gaviota',a=0,b=1.2),n+.3,-22,.5,small=-15,name='gaviota');acorde(x-.1,33.2-x,-16,(60,64,67,72,76),59,3700,'tierra');alegre(x,-18);lat(x+.1,-14)
redoble()
if __name__=='__main__':mezclar()
