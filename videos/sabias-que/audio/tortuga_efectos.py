"""Efectos y mezcla de LA TORTUGA.  python tortuga_efectos.py carpeta_con_musica_y_voz salida"""
from tanda9 import *
def arr(a,b,c=.34,g=-17,p0=.5,p1=0,s=0,n=''):   # se arrastra en la arena
    t=a;i=0
    while t<b:roce(t,.24,g,350,2600,p0+(p1-p0)*(t-a)/max(.1,b-a),s+i,n if i==0 else '');t+=c;i+=1
# 1 vuelve a la playa donde nacio
v=pal('vuelve…');d=pal('donde nació');fondo_mar(0,v,-31,0,'bajo el agua');golpe(0,-15,nombre='arranque');bur(.4,-19,.3,.1,.8,'burbujas');bur(1.2,-21,-.2,.2,.7);corte(v-.15,.2,3);olas(v-.1,cor('b'),-28,1,'la playa');arr(v+.05,d+.2,.34,-17,.5,.1,5,'llega');pop(d-.05,-15,1.1,'aquí nació');camp(d,84,-19,-.3,.9)
# 2 se va chiquita, cruza el mar y regresa mas de treinta anos despues
c=pal('Cruza el mar')-.12;r=pal('Y regresa…')-.12;m=pal('más de treinta');corte(cor('b'),.2,8);olas(cor('b'),c,-29,2);arr(cor('b')+.15,c-.05,.13,-20,.4,0,20,'chiquita');corte(c,.2,10,-20);fondo_mar(c,r,-31,3)
for i in range(5):camp(c+.15+.2*i,67+[0,2,4,7,9][i],-20,-.4+.2*i,.7,'cruza el mar' if i==0 else '')
corte(r,-.2,12,-21);olas(r,cor('c'),-29,4);noche(r,cor('c'),-37);arr(r+.1,m+.1,.34,-18,.5,.1,40);sube_num(m-.15,m+1.1,16,-20,'treinta años');camp(m+1.15,84,-18,0,1.)
# 3 no tiene mapa; se guia por el campo magnetico
n=pal('No tiene mapa');g=pal('Se guía por')-.12;k=pal('el campo magnético');corte(cor('c'),.2,18,-21);fondo_mar(cor('c'),g,-32,5);A(B('q_pagina'),cor('c')+.15,-17,.2,small=-12,name='el mapa');mal(n+.65,-18,'no');corte(g,.2,20,-22);vacio(g,cor('d'),-31,(38,45,50),'la Tierra');tono(k-.1,1.2,110,165,-19,.6,'campo magnético');tono(k-.1,1.2,220,331,-25,.3);brilla(k+.5,-21,0,'',84)
# 4 ese lugar se le quedo grabado
q=pal('grabado');corte(cor('d'),0,28,-22);fondo_mar(cor('d'),cor('e'),-32,7);pop(cor('d')+.1,-18,1.,'ese lugar');bur(cor('d')+.3,-21,.3,.1,.6);lat(q-.05,-14,'grabado');acorde(q-.3,1.6,-21,(60,64,67,71),29,2500)
# 5 tu tambien tienes un lugar asi: una calle, una banca, y terminas ahi
l=pal('un lugar');a=pal('Una calle')-.12;b=pal('Una banca');y=pal('Y sin querer…')-.12;t_=pal('terminas ahí');corte(cor('e'),0,38,-22);pop(l,-16,1.1,'un lugar');corte(a,.2,40,-22);amb('q_ciudad',a,cor('f'),-37,120,4000,0,'la calle');noche(a,cor('f'),-37,3);amores(b,3,-21,76,'la banca');corte(y,-.2,42,-23);pasos(y+.15,t_+.05,.36,-18,-.5,-.1,'caminas',43);golpe(t_+.1,-15);triste(t_+.35,1.,-21,'¿qué hago aquí?')
# 6 no vuelve a llorar: vuelve a empezar algo nuevo
z=pal('no vuelve a llorar');w=pal('Vuelve…')-.12;x=pal('algo nuevo');corte(cor('f'),.2,48,-21);olas(cor('f'),cor('g'),-29,8);gotas(z-.1,2,-19,-.3);mal(z+.4,-19,'no llora');corte(w,.2,50,-20)
for i in range(5):A(B('q_huevo',a=0,b=.3),w+.2+.12*i,-20,-.3+.05*i,small=-13,name='los huevos' if i==0 else '')
crac(x-.05,-21,2);pop(x,-16,1.4,'nace');pop(x+.18,-16,1.55);alegre(x+.1,-18);acorde(x,cor('g')-x,-19,(60,64,67,72,76),51,3300)
# 7 a esa persona que todavia pasa por esa calle
u=pal('a esa persona');e=pal('que todavía')-.12;j=pal('por esa calle');corte(cor('g'),0,56,-22);envia(cor('g')+.35,u+.4);corte(e,.2,58,-22);amb('q_ciudad',e,33.2,-37,120,4000,4.);pasos(e+.1,j,.34,-18,-.5,-.1,'pasa otra vez',59);pop(j+.05,-17,1.2);lat(j+.3,-16)
redoble()
if __name__=='__main__':mezclar()
