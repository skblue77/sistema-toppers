"""Efectos y mezcla de LA PROYECCION.  python proyeccion_efectos.py carpeta_con_musica_y_voz salida"""
from tanda8 import *
def desliza(t,g=-17,p=.1,s=0,n=''):roce(t-.05,.14,g-2,1200,6500,p,s,n);aire(t+.12,.22,g,500,2600,p,s)
# 1 yo se por que ves estos videos
q=pal('por qué ves');golpe(0,-15,nombre='arranque');noche(0,cor('b'),-34);pop(.2,-20,.8);sube(q-.35,.4,-22,300,1600,2);golpe(q+.12,-14);pop(q+.15,-15,.9,'te caché')
# 2 una ballena, un lobo, un patito, la misma persona
b=pal('Sale un lobo')-.12;c=pal('Sale un patito')-.12;d=pal('Y en todos')-.12;m=pal('la misma');corte(cor('b'),.2,8);bur(cor('b')+.2,-19);tono(cor('b')+.45,.8,170,120,-19,.4,'la ballena');desliza(b,-17,.1,9,'desliza')
q_=B('q_ladra',a=0,b=.6);A(q_,b+.45,-19,0,small=-12,name='el lobo');desliza(c,-17,.1,10);A(B('q_polluelo',a=0,b=.8),c+.35,-17,0,small=-12,name='el patito')
for i in range(int((m-d)/.38)):desliza(d+.1+.38*i,-19,.15*(-1)**i,11+i)
golpe(m,-14);lat(m+.15,-13,'la misma persona');amores(m+.3,5,-20,79)
# 3 proyeccion: pones afuera lo que traes adentro
p=pal('proyección');a=pal('Pones afuera')-.12;l=pal('lo que traes');corte(cor('c'),.2,18,-22);amb('q_proyector',cor('c')+.1,cor('d'),-30,150,7000,0,'el proyector');clon(p-.12,-15,1.2,.1,'se prende');brilla(p,-18,0,'proyección');corte(a,.2,20,-22);pop(a+.35,-17,1.1,'afuera');lat(l,-13,'adentro');pop(l+.15,-18,.8);lat(l+.85,-14)
# 4 lo guardas, lo mandas, lo borras
g_=pal('lo guardas');n=pal('Por eso lo mandas')-.12;r=pal('lo borras');corte(cor('d'),-.2,28);tic(g_+.1,-15,1.1);camp(g_+.14,84,-17,.1,.9,'guardado');corte(n,.2,30);viaja(n+.2,.3,-19,600,2200,0,.4,'lo mandas');pop(n+.22,-17,1.);A(B('q_pagina'),r+.08,-16,.1,small=-12,name='lo borras');tono(r+.12,.4,420,190,-20,.3)
# 5 aunque veas otros cien, no va a regresar
o=pal('otros cien');e=pal('esa persona')-.12;v=pal('ya no va');corte(cor('e'),0,38,-20);t=cor('e')+.15;w=.3;i=0
while t<o+.65:desliza(t,-20,.2*(-1)**i,39+i,'cien videos' if i==0 else '');t+=w;w=max(.075,w*.86);i+=1
sube_num(cor('e')+.3,o+.7,22,-23);corte(e,.2,41,-22);amb('q_viento',e,cor('f'),-33,120,2600,1.);pasos(e+.2,cor('f')-.2,.4,-20,0,.1,'se aleja',42);triste(v,1.2,-21)
# 6 la ballena siguio, el lobo siguio, faltas tu
s=pal('El lobo')-.12;f=pal('Faltas tú')-.12;corte(cor('f'),.2,48,-20);amb('q_agua',cor('f'),s,-29,60,2400,1.,'el mar');tono(cor('f')+.5,1.,170,130,-20,.4,'la ballena');bur(cor('f')+.3,-20,.2);corte(s,.2,50,-20);amb('q_viento',s,f,-34,200,3000,3.);pasos(s+.2,f-.05,.24,-18,-.3,.3,'el lobo camina',51);corte(f,-.2,52,-18);golpe(f+.35,-12);pop(f+.35,-14,1.,'¡tú!');acorde(f+.2,cor('g')-f-.25,-17,(60,64,67,72,76),53,3600)
# 7 a tu amigo, el proyectado
u=pal('a tu amigo');x=pal('el proyectado')-.12;corte(cor('g'),0,56,-22);envia(cor('g')+.35,u+.45);corte(x,.2,58,-22);amb('q_proyector',x,33.2,-32,150,7000,1.);pop(x+.12,-15,1.1,'el proyectado');lat(x+.45,-14);amores(x+.4,4,-21,79)
redoble()
if __name__=='__main__':mezclar()
