"""Efectos y mezcla de LA MONARCA.  python monarca_efectos.py carpeta_con_musica_y_voz salida"""
from tanda9 import *
def alas(a,b,g=-24,p=0,s=0,n=''):   # aleteo de papel, suave y lento
    t=a;i=0
    while t<b:roce(t,.10,g,900,5200,p+.1*(-1)**i,s+i,n if i==0 else '');t+=.17;i+=1
bosque=lambda a,b,g=-34,s=0.,n='':(amb('q_selva',a,b,g-2,900,9000,s,''),olas(a,b,g+1,int(s)+3,n))
# 1 vuela miles de kilometros a un lugar que no conoce
k=pal('miles de kilómetros');q=pal('que no conoce');amb('q_selva',0,k,-35,900,9000,0,'el campo');golpe(0,-15,nombre='arranque');alas(.2,k-.1,-22,0,1,'aletea');corte(k-.15,.2,3,-19);A(B('q_pagina'),k-.05,-18,0,small=-13,name='el mapa');viaja(k+.1,max(.8,q-k),-20,500,1800,.4,-.2,'viaja');alas(k+.2,q,-25,.1,30);pop(q,-16,.9,'¿a dónde?');tono(q+.1,.35,300,420,-22,.4)
# 2 de ahi salieron sus bisabuelos; ella nunca ha ido
b=pal('sus bisabuelos');e=pal('Ella…')-.12;n=pal('nunca ha ido');corte(cor('b'),.2,8,-21);bosque(cor('b'),e,-33,2.,'la montaña');alas(cor('b')+.2,b+.5,-23,-.1,60);acorde(b-.2,1.4,-22,(57,60,64,69),9,2200,'los bisabuelos');corte(e,.2,10,-22);pop(e+.1,-19,1.);mal(n+.15,-20,'nunca')
# 3 sus papas vivieron unas semanas; ella hasta ocho meses
u=pal('unas semanas');v=pal('Ella…',1);h=pal('hasta ocho');corte(cor('c'),.2,18,-21);sube_num(u-.2,u+.25,3,-21,'unas semanas');tono(u+.3,.4,300,220,-22,.4);pop(v,-18,1.1);sube_num(h-.2,h+.95,15,-20,'ocho meses');camp(h+1.,84,-18,.3,1.)
# 4 y llega: a las mismas montanas de Mexico
l=pal('Y llega');m=pal('mismas montañas');x=pal('México');corte(cor('d'),-.2,28,-19);bosque(cor('d'),cor('e'),-32,5.);alas(cor('d')+.05,cor('e')-.1,-22,.2,90,'miles de alas');alas(cor('d')+.12,cor('e')-.1,-25,-.4,130);acorde(l+.1,cor('e')-l-.2,-18,(60,64,67,72,76),29,3600,'¡llegó!');brilla(m,-19);camp(x,84,-17,0,1.1);golpe(l+.1,-15)
# 5 tu tambien traes un camino que no escogiste; quieres como te ensenaron a querer
c=pal('un camino');z=pal('que no escogiste');w=pal('Quieres…')-.12;t_=pal('te enseñaron');corte(cor('e'),0,38,-22);roce(c-.1,.6,-18,250,1800,0,39,'un camino');pop(c+.15,-17,.9,'el letrero');pop(c+.35,-19,.8);triste(z+.1,.8,-22);corte(w,.2,40,-23);vacio(w,cor('f'),-35);lat(w+.25,-15,'el corazón');lat(w+1.15,-17);acorde(t_-.1,1.6,-23,(57,60,64),41,1900)
# 6 la mariposa no puede cambiar de ruta; tu si
p=pal('no puede');s=pal('Tú…')-.12;y=pal('sí',0);corte(cor('f'),.2,48,-21);alas(cor('f')+.1,s-.1,-23,-.1,170);aire(cor('f')+.4,1.2,-22,300,1200,0,49);mal(p+.15,-18,'no puede');corte(s,-.2,50,-19);camp(s+.3,72,-18,-.2);pop(s+.5,-15,1.3,'¡sí!');acorde(s+.35,cor('g')-s-.35,-18,(60,64,67,72,76),51,3500);brilla(s+.6,-19)
# 7 a esa persona que quiere hacerlo diferente
a=pal('a esa persona');d=pal('que quiere')-.12;f=pal('diferente');corte(cor('g'),0,56,-22);envia(cor('g')+.35,a+.4);corte(d,.2,58,-22);alegre(f-.05,-19,'diferente');alas(f-.1,33.1,-21,.1,200);amores(f+.1,3,-23,79)
redoble()
if __name__=='__main__':mezclar()
