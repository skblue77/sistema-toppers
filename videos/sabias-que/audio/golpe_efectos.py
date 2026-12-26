"""Efectos y mezcla de LA QUEMADA (golpe).  python golpe_efectos.py carpeta_con_musica_y_voz salida"""
from tanda9 import *
def fuego(a,b,g=-24,s=0,n=''):   # llamas: soplo y chasquidos
    d=b-a;q=tt(d);r=rng(1000+s);A(norm(filt(r.standard_normal(n_(d)),150,1800)*(.7+.3*np.sin(TAU*5*q)*np.sin(TAU*1.3*q)))*env(d,[(0,0),(min(.2,d*.3),1),(d*.85,1),(d,0)]),a,g,0,small=-13,name=n)
    for i in range(int(d*9)):tic(a+.05+r.uniform(0,d-.1),g+r.uniform(-1,5),r.uniform(.6,1.3),r.uniform(-.4,.4))
def maquina(a,b,g=-27,s=0,n=''):   # resonancia: golpeteo electrico
    amb('q_escaner',a,b,g-4,120,6000,0,n);t=a+.1;i=0
    while t<b-.1:A(modal(np.array([310,620,930]),[.03,.02,.01],[1,.6,.4],.02,.1,i),t,g,0,small=-13);t+=.115;i+=1
# 1 una ruptura le duele a tu cerebro casi como una quemada
r=pal('una ruptura');c=pal('a tu cerebro');q=pal('una quemada');golpe(0,-15,nombre='arranque');vacio(0,q-.2,-34);crac(r+.05,-14,1,'se rompe');golpe(c,-13);tono(c,.4,500,260,-18,.4,'¡ay!');roce(q-.25,.5,-14,300,3200,0,2,'se quema');fuego(q-.1,cor('b'),-23,1,'fuego')
# 2 metieron a un escaner a cuarenta personas; les ensenaron la foto de su ex
n=pal('cuarenta');d=pal('recién dejadas');e=pal('Y les enseñaron')-.12;f=pal('la foto');corte(cor('b'),.2,8,-20);maquina(cor('b')+.1,n-.1,-25,1,'el escáner');sube_num(n-.1,n+.7,14,-21,'cuarenta personas')
for i in range(3):crac(d+.12*i,-20-i,3+i)
corte(e,.2,10,-22);maquina(e,cor('c'),-29,2);A(B('q_pagina'),f-.1,-16,.3,small=-12,name='la foto');golpe(f+.15,-14);triste(f+.3,.9,-20,'su ex');gotas(f+.6,2,-21,-.2)
# 3 se encendieron varias zonas, igual que con calor en el brazo
z=pal('se encendieron');i_=pal('igual que')-.12;k=pal('calor en');corte(cor('c'),0,18,-22);vacio(cor('c'),cor('d'),-33)
for i in range(4):A(B('q_prende'),z+.02+.17*i,-19,-.3+.2*i,small=-13,name='se encienden' if i==0 else '');camp(z+.04+.17*i,72+3*i,-18,-.3+.2*i,.8)
corte(i_,.2,20,-21);roce(k-.15,.35,-15,300,3000,.3,21);fuego(k-.05,cor('d')-.05,-25,3,'calor');fila([k+.1+.1*i for i in range(4)],(60,63,67,70),-19,'las mismas zonas');pop(k+.6,-17,1.)
# 4 no exageras: duele de verdad
x=pal('No exageras');v=pal('Duele de verdad')-.12;corte(cor('d'),.2,28,-21);pop(x+.1,-18,.8);roce(x+.45,.25,-14,900,6000,0,29,'tachado');corte(v,-.2,30,-19);golpe(v+.15,-12);lat(v+.3,-12,'duele');lat(v+.95,-13)
# 5 el yeso si; el corazon no
y=pal('te firman');b=pal('Si te quiebran')-.12;t_=pal('te dicen')-.12;j=pal('ya supéralo');h=pal('el corazón…');corte(cor('e'),0,38,-21);A(B('q_firma',a=0,b=.9),y-.05,-16,.1,small=-12,name='firman el yeso');alegre(y+.3,-20);amores(y+.4,3,-23,79);corte(b,-.2,40,-22);crac(h-.05,-13,6,'se rompe');vacio(b,cor('f'),-34);corte(t_,.2,42,-23);pop(j,-17,.7,'ya supéralo');pop(j+.5,-18,.8);triste(j+.6,.8,-22)
# 6 nadie corre con la pierna rota: ve despacio
p=pal('la pierna rota');w=pal('Ve despacio')-.12;corte(cor('f'),.2,48,-20);pasos(cor('f')+.2,p-.05,.24,-17,-.4,0,'corre',49);golpe(p+.02,-13);clon(p+.05,-17,.8,.2,'¡auch!');corte(w,.2,50,-21);pasos(w+.3,cor('g')-.1,.55,-20,-.2,.1,'a tu paso',55);acorde(w+.15,cor('g')-w-.15,-19,(60,64,67,72),51,2900);brilla(w+.5,-21)
# 7 a esa persona que dice que ya no le duele
u=pal('a esa persona');m=pal('que dice que')-.12;o=pal('ya no le duele');corte(cor('g'),0,56,-22);envia(cor('g')+.35,u+.4);corte(m,.2,58,-22);pop(o,-17,1.,'ya nada');lat(o+.4,-15);gotas(o+.55,2,-20,-.1)
redoble()
if __name__=='__main__':mezclar()
