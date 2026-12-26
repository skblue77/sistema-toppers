"""Efectos y mezcla de CHOPIN.  python chopin_efectos.py carpeta_con_musica_y_voz salida"""
from tanda15 import *
def nana(t,ms,paso=.26,g=-17,n=''):
    """notas de piano propias (no es una pieza de Chopin)"""
    [tecla_p(t+paso*i,m,g,.2*(-1)**i,1.6,n if i==0 else '') for i,m in enumerate(ms)]
# 1 su corazon no esta enterrado con el
a=pal('no está enterrado')-.12;golpe(0,-16,nombre='arranque');nana(.1,(57,64,69,72,76,72,69)[:max(3,int((a-.2)/.3))],.3,-15,'piano');corte(a,.2,3,-20);noche(a,cor('b')-.05,-29,1,'noche');viaja14(a+.12,.45,-17,-.2,.4,3,'sale el frasco');loza(a+.5*(cor('b')-a),-14,.3,'frasco');lat(a+.6*(cor('b')-a),-9,'late');lat(a+.6*(cor('b')-a)+.65,-11)
# 2 su cuerpo en Paris; su corazon en su tierra
s_=pal('Su corazón…')-.12;q=pal('en su tierra.')-.1;corte(cor('b'),.2,8,-20);campana_b(cor('b')+.15,1,-20,0,'campana');triste(cor('b')+.3,1.,-21);corte(s_,-.2,10,-20);viaja14(s_+.1,max(.4,(cor('c')-s_)*.55),-16,-.5,.5,4,'viaja');lat(q+.15,-9);acorde(q+.1,cor('c')-q-.15,-18,(60,64,67,72),7,2700)
# 3 se fue a los veinte y nunca pudo volver
v=pal('los veinte años,')-.05;n=pal('y nunca pudo')-.12;corte(cor('c'),.2,14,-20);pasos(cor('c')+.05,n-.05,.27,-15,-.2,.4,'se va con su maleta');clon(v+.05,-15,1.,0,'20 años');corte(n,-.2,16,-20);lluvia11(n,cor('d')-.05,-29);[tic(n+.15+(cor('d')-n-.3)*i/8,-17,1-.02*i) for i in range(9)];nana(n+.3,(69,65,62,57),.34,-18)
# 4 pidio que llevaran su corazon; su hermana lo llevo
l=pal('llevaran su')-.12;h=pal('Y su hermana')-.12;corte(cor('d'),.2,20,-20);respi(cor('d')+.2,-16,-.3,1.2,'respira');respi(cor('d')+1.4,-17,-.3,1.1);corte(l,-.2,22,-21);pop(l+.05,-15,.9,'lo que pide');lat(l+.3,-9);lat(l+.95,-11);corte(h,.2,24,-20);pasos(h+.05,cor('e')-.05,.28,-16,-.4,.3,'camina');noche(h,cor('e')-.05,-30,2);acorde(h+.2,cor('e')-h-.25,-18,(57,60,64,69,72),25,2500)
# 5 tu te fuiste lejos, o alguien de tu casa
c_=pal('O alguien de tu')-.12;corte(cor('e'),.2,34,-21);avion15(cor('e')+.1,c_-.05,-18,-.3,.6);pasos(cor('e')+.05,cor('e')+(c_-cor('e'))*.5,.26,-18,-.4,-.1);corte(c_,-.2,36,-21);loza(c_+.15,-17,-.2,'la mesa');vacio(c_,cor('f')-.05,-26);triste(c_+.5,1.2,-19)
# 6 uno se puede ir, pero el corazon se queda
p=pal('pero el corazón')-.12;z=pal('con los suyos.')-.1;corte(cor('f'),.2,44,-20);avion15(cor('f')+.05,p-.05,-17,-.6,.5,'');corte(p,-.2,46,-20);tono(p+.1,.6,900,320,-16,.2,'salta del avión');toque(z-.05,-12,0,.8,'cae en casa',3);acorde(z,cor('g')-z-.05,-16,(60,64,67,72,76),45,3000);lat(z+.15,-9);lat(z+.8,-10);amores(z+.3,5,-19)
# 7 a esa persona
u=pal('esa persona…');j=pal('que extraña')-.12;corte(cor('g'),0,52,-22);envia(cor('g')+.35,u+.4);notif(j+.22,-15);lat(j+.8,-12);lat(j+1.45,-13)
redoble()
if __name__=='__main__':mezclar()
