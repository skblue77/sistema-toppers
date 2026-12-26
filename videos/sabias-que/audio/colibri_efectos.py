"""Efectos y mezcla de EL COLIBRI.  python colibri_efectos.py carpeta_con_musica_y_voz salida"""
from tanda9 import *
jardin=lambda a,b,g=-34,s=0.,n='':amb('q_selva',a,b,g,900,9000,s,n)
def latidos(a,b,p0,p1,g=-15,k=1.):   # latidos que cambian de paso
    t=a
    while t<b-.1:late(t,g,0,k);t+=p0+(p1-p0)*(t-a)/max(.1,b-a)
# 1 en la noche casi se apagan
n=pal('que en la noche');q=pal('casi se apagan');jardin(0,n-.2,-34,0.,'el jardín');golpe(0,-15,nombre='arranque');aleteo9(.05,n-.15,46,-18,0,0,'aletea');camp(.6,88,-22,.3,.5);corte(n-.25,.2,3,-21);noche(n-.2,cor('b'),-33,1,'la noche');A(B('q_apaga'),q+.25,-13,-.3,small=-10,name='se apaga');tono(q+.25,.8,420,120,-20,.3)
# 2 de dia 1200 latidos; de noche hasta 40
m=pal('mil doscientas');d=pal('De noche…')-.12;h=pal('hasta cuarenta');corte(cor('b'),-.2,8,-20);jardin(cor('b'),d,-35,3.);aleteo9(cor('b')+.05,d-.05,46,-21,-.1,2);t=cor('b')+.15
while t<d-.1:A(sub(.07,120,80,.01,.025,1.8,.5),t,-17,0,name='el corazón' if t<cor('b')+.2 else '');t+=.085
sube_num(m-.2,m+.55,16,-22,'1200');corte(d,.2,10,-23);noche(d,cor('c'),-34,3);latidos(d+.15,h+.3,.16,.7,-14);late(h+.75,-14);late(h+1.6,-16);tono(d+.1,max(.6,h-d+.3),500,110,-22,.3,'baja a 40')
# 3 se enfria tanto que parece que ya no esta
e=pal('Se enfría');p=pal('que parece')-.12;y=pal('ya no está');corte(cor('c'),0,18,-23);amb('q_ventisca',cor('c'),cor('d'),-33,300,6000,0,'el frío')
for i in range(5):camp(e+.1+.17*i,91-3*i,-21,-.3+.15*i,.8,'se enfría' if i==0 else '')
corte(p,.2,20,-25);late(p+.4,-17);vacio(y-.2,cor('d'),-32,(38,45,50),'¿sigue ahí?')
# 4 en la manana tiembla y vuelve a volar
r=pal('tiembla');v=pal('y vuelve')-.12;w=pal('vuelve a volar');corte(cor('d'),.2,28,-22);acorde(cor('d')+.1,v-cor('d'),-22,(57,60,64,69),29,2200,'amanece');aleteo9(r-.05,v-.02,28,-16,0,30,'tiembla');latidos(r,v,.5,.18,-15);corte(v,-.2,30,-18);jardin(v,cor('e'),-34,6.);aleteo9(v+.02,cor('e')-.05,46,-18,.1,32,'¡a volar!');acorde(v+.05,cor('e')-v,-18,(60,64,67,72,76),31,3600);brilla(w+.1,-18)
# 5 noches asi: no sientes nada, te apagas
s=pal('Que no sientes')-.12;a=pal('Que te apagas')-.12;corte(cor('e'),0,38,-23);noche(cor('e'),s,-34,5);respi(cor('e')+.5,-19,-.1,1.2,'suspira');corte(s,.2,40,-24);vacio(s,cor('f'),-34)
for i in range(3):pop(s+.1+.16*i,-20,.8-.08*i,'cero' if i==0 else '')
corte(a,.2,42,-25);A(B('q_apaga'),a+.45,-12,.3,small=-10,name='te apagas');tono(a+.4,.9,300,90,-20,.3);late(a+1.1,-18)
# 6 pero no se acabo; nada mas es de noche
k=pal('no se acabó');z=pal('Nada más')-.12;x=pal('es de noche');latidos(cor('f')+.25,z,.95,.8,-13);acorde(k-.05,z-k+.3,-22,(57,60,64),49,2000,'sigue latiendo');corte(z,-.2,50,-22);noche(z,x+.4,-34,7);acorde(x-.1,cor('g')-x,-18,(60,64,67,72,76),51,3300,'va a amanecer');camp(x+.4,88,-20,.3,.9);camp(x+.65,91,-21,.35,.9)
# 7 a esa persona que hoy anda apagada
u=pal('a esa persona');o=pal('que hoy')-.12;i_=pal('hoy anda apagada');corte(cor('g'),0,56,-22);envia(cor('g')+.35,u+.4);corte(o,.2,58,-23);noche(o,33.2,-36,8);pop(o+.5,-17,1.2,'le llegó');A(B('q_prende'),i_+.4,-17,0,small=-12,name='se prende');lat(i_+.5,-16);amores(i_+.55,2,-22,79)
redoble()
if __name__=='__main__':mezclar()
