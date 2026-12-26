"""Efectos y mezcla de LA CEBRA.  python cebra_efectos.py carpeta_con_musica_y_voz salida"""
from tanda12 import *
def trote(a,b,g=-16,p0=0,p1=0,n=''):
    i=0;t=a
    while t<b:madera(t,g-1.5*(i%2),lp_(p0,p1,(t-a)/(b-a)),.55+.08*(i%2),n if i==0 else '',i);t+=.13 if i%2==0 else .2;i+=1
lp_=lambda x,y,k:x+(y-x)*k
# 1 nunca la pudieron domesticar
n=pal('nunca la')-.12;q=pal('domesticar?');golpe(0,-15,nombre='arranque');noche(0,n,-35,1);cebra_v(.35,-14,0,1.,'grito de cebra');corte(n,.2,3,-20);[A(barrido(.3,[(0,300),(.15,900),(.3,300)],1.2,[(0,0),(.15,1),(.3,0)],5+i),n+.1+.32*i,-17,.3,small=-12,name='el lazo' if i==0 else '') for i in range(3)];golpe(q+.1,-13,nombre='¡no!');cebra_v(q+.2,-17,-.1,1.1)
# 2 silla, carreta, mordia y pateaba
c_=pal('Le pusieron',1)-.12;m=pal('Y mordía,')-.12;h=pal('hasta que')-.12;s=pal('silla.');corte(cor('b'),.2,8,-20);clon(s+.05,-13,.8,.1,'la silla');corte(c_,-.2,10,-20);[madera(pal('carreta.')-.1+.16*i,-14,.2,.7+.1*i,'carreta' if i==0 else '') for i in range(3)];corte(m,.2,12,-19);k=m+(h-m)*.5;[mord(m+.14+.286*i,-13,.1,.9,'muerde' if i==0 else '') for i in range(int((k-m-.1)/.286))];golpe(k+.06,-10,nombre='patada');A(barrido(.7,[(0,900),(.7,250)],1.1,[(0,.3),(.1,1),(.7,0)],14),k+.1,-15,.4,small=-12,name='sale volando');corte(h,-.2,14,-20);pasos(h+.1,pal('en paz.')+.3,.15,-17,.2,.7,'se van');cebra_v(pal('en paz.')+.3,-18,-.2,1.1)
# 3 crecio entre leones
l=pal('entre leones.');a=pal('Aprendió')-.12;e=pal('en cualquiera.');corte(cor('c'),.2,20,-20);noche(cor('c'),a,-32,3);rugido(l-.25,-13,-.4,1.1,'leones',1);rugido(l+.2,-14,.4,1.,'',2);[lat(l+.2+.4*i,-12-i) for i in range(2)];corte(a,-.2,22,-21);roce(a+.2,.4,-19,400,2600,.4,23,'una zanahoria');mal(e,-17,'no confía')
# 4 no es mala, se cuida
o=pal('Se cuida.');corte(cor('d'),.2,26,-20);mal(pal('No es mala.')+.4,-15,'no es mala');corte(o-.12,-.2,28,-20);clon(o,-12,1.2,0,'escudo');acorde(o+.05,cor('e')-o-.1,-18,(60,64,67,72),29,2800)
# 5 te dicen dificil
d=pal('te dicen difícil.');t_=pal('Que tienes')-.12;z=pal('Que nadie')-.12;w=pal('nadie te aguanta.');corte(cor('e'),.2,34,-21);pop(d-.1,-15,1.,'difícil');pop(d+.3,-15,1.15);corte(t_,-.2,36,-21);pop(t_+.3,-15,.8,'qué carácter');corte(z,.2,38,-21);pasos(z+.1,w+.7,.16,-16,.1,.7,'se van');vacio(w,cor('f'),-30);triste(w+.4,.9,-20)
# 6 no naciste para que te manden
b=pal('Nada más…')-.12;x=pal('no naciste');y=pal('que te manden.');corte(cor('f'),.2,44,-20);mal(pal('No eres difícil.')+.5,-15,'no eres difícil');corte(b,-.2,46,-20);acorde(x-.1,cor('g')-x,-18,(60,64,67,71,76),47,3000);A(tomar('q_mordida',0,.35,.7),y-.15,-12,0,small=-9,name='se rompe el lazo');golpe(y-.1,-13);cebra_v(y+.35,-15,.2,1.05,'libre')
# 7 a esa persona
u=pal('esa persona…');j=pal('de nadie.');corte(cor('g'),0,52,-22);envia(cor('g')+.35,u+.4);notif(pal('que no se deja')+.1,-15);cebra_v(j,-21,.1,1.1);lat(j+.6,-13)
redoble()
if __name__=='__main__':mezclar()
