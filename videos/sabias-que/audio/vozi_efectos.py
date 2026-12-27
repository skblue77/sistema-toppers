"""Efectos y mezcla de VOZINHA.  python vozi_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
C=lambda k:cor(k)
def ataja(t,g=-9,p=0,n='ataja',s=0):guantazo(t,g,p,n);pelota(t+.01,g-3,p);aire(t-.02,.2,g-7,600,2800,p,s)
# 1 la estirada; 50 mil; 15 millones
a=pal('tenía')-.14;b=pal('Después')-.14;w=pal('15 millones')-.12;publico(0,a,-16,1,'el estadio');aire(.42,.5,-13,400,2600,.3,1,'vuela');ataja(.62,-6,.4,'¡la sacó!',2);gente22(.68,a,-17,'¡la sacó!',1);corte(a,.2,3,-21);toque(a+.12,-14,0,.8,'el teléfono');bip(a+.7,-19,.2,'un corazón')
corte(b,-.2,5,-20);sube_num(b+.1,w+.5,26,-15,'suben los seguidores');[notif(b+.25+.17*i,-19-(i%3),.5*(-1)**i,i%5) for i in range(int((w+.6-b)/.17))];golpe(w,-7,nombre='15 MILLONES');fiesta22(w+.1,C('b'),-20,'estalla',2,2.6);acorde(w,C('b')-w-.05,-14,(60,64,67,72,76),42,3000)
# 2 Vozinha; sus abuelos; la isla
c=pal('Lo criaron')-.14;d=pal('en una isla')-.14;x=pal('sus abuelos')-.1;corte(C('b'),.2,8,-20);aire(C('b')+.25,.45,-14,400,2400,.3,3,'el guante');golpe(pal('Vozinha')-.1,-9,nombre='VOZINHA');corte(c,-.2,10,-22);acorde(c+.05,max(.6,d-c-.1),-16,(53,57,60,65,69),40,2400,'casa de los abuelos');abrazo(x+.2,-16);risas(x+.35,-21,'ríe el niño');lat(x+.7,-14)
corte(d,.2,12,-21);olas(d,C('c'),-17,2,'el mar de la isla');gaviota(d+.3,-20,.4);[ataja(d+.62+1.05*i,-11,.2,'ataja en la arena' if i==0 else '',i) for i in range(max(1,int((C('c')-d-.6)/1.05)))]
# 3 a los 25; tarde
e=pal('Tarde')-.14;f=pal('a los veinticinco')+.1;corte(C('c'),.2,20,-21);pasos(C('c')+.05,f,.21,-14,-.2,.2,'entrena y entrena',3);sube_num(C('c')+.1,f,8,-15,'pasan los años');[pelota(C('c')+.2+.35*i,-16,.4) for i in range(int((f-C('c')-.2)/.35))];golpe(f,-8,nombre='25');acorde(f,max(.6,e-f-.05),-13,(60,64,67,72,76),42,3000);aplausos(f+.05,e+.1,-19)
corte(e,-.2,22,-21);tictac(e,C('d'),.35,-11,.1,'el reloj');metal19(e+.42,-10,.3,'detiene la aguja');golpe(e+.42,-11);roce(e+.6,.6,-20,300,1500,.3,4,'aguanta');pop(pal('para casi todos')-.05,-14,.7,'¿tarde para qué?')
# 4 a los 40; España; ni uno
g=pal('Contra España')-.14;h=pal('no le metieron')-.14;fin=max(h+1.35,C('e')-.75);corte(C('d'),.2,30,-21);pasos(C('d')+.05,g,.42,-13,-.1,.1,'camina por el túnel',6);publico(C('d'),g,-19,4,'la gente al fondo');golpe(pal('a los cuarenta')-.08,-10,nombre='40 años');corte(g,.2,32,-20);publico(g,C('e'),-15,5,'el estadio');silbato(g+.05,.3,-19,.2);pelota(g+.34,-7,.2,'patada');aire(g+.75,.6,-13,500,3000,-.1,6,'viene el balón')
[ataja(h+.05+i*(fin-h-.2)/7,-8,.5*(-1)**i,'parada' if i==0 else '',10+i) for i in range(7)];golpe(fin+.02,-7,nombre='0 a 0');silbato(fin+.05,.5,-17);gente22(fin+.1,C('e'),-15,'¡empate!',3)
# 5 lloro; sus abuelos; no estaban
i_=pal('Por sus abuelos')-.14;j=pal('que ya no estaban')-.14;k=pal('para verlo')-.1;corte(C('e'),-.2,40,-24);publico(C('e'),i_,-25,7,'se aleja el ruido');respi(pal('lloró')-.05,-17,0,.9,'llora');triste(pal('lloró')+.1,1.,-18);corte(i_,.2,42,-24);hoja(i_+.1,-16,0,'la foto');piano([i_+.2,i_+.55,i_+.9],[69,65,60],-15,'sus abuelos');corte(j,.2,44,-24);vacio(j,C('f'),-23);piano([j+.2,j+.7],[64,57],-17);cristal13(k-.1,6,-17,84,'dos luces');acorde(k,C('f')-k-.05,-14,(57,60,64,69,72),40,2600);lat(k+.5,-13)
# 6 no vas tarde; todavia; tu partido
l=pal('Es que todavía')-.14;m=pal('tu partido')-.14;n=pal('No vas tarde')+.3;corte(C('f'),.2,50,-21);pasos(C('f'),n,.2,-14,-.2,.2,'corre',8);tictac(C('f'),n,.18,-13,.2,'el reloj lo persigue');golpe(n,-10,nombre='no vas tarde');brilla(n+.15,-16,.2);corte(l,-.2,52,-22);lluvia11(l,m,-22);tictac(l+.1,m,.6,-15,.4,'espera en la banca')
corte(m,.2,54,-19);[clon(m+.05+.13*i,-11-i,.8+.1*i,.6*(-1)**i,'se prenden las luces' if i==0 else '') for i in range(3)];publico(m,C('g')+.1,-12,9,'tu partido');gente22(m+.25,C('g'),-16,'',6);acorde(m+.1,C('g')-m-.1,-11,(55,60,64,67,72,76),44,3100);golpe(m+.05,-8,nombre='TU PARTIDO')
# 7 a tu amigo
u=pal('a tu amigo…');q=pal('se le pasó el tiempo')+.25;corte(C('g'),0,56,-22);envia(C('g')+.35,u+.4);notif(pal('que cree')+.05,-15);tictac(q,min(q+1.3,33.2),.2,-15,.2,'los relojes vuelven a andar');lat(q-.1,-12);lat(q+.5,-13)
redoble()
if __name__=='__main__':mezclar(sube=C('f')-.2)
