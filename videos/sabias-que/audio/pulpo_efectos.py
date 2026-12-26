"""Efectos y mezcla de EL PULPO.  python pulpo_efectos.py carpeta_con_musica_y_voz salida"""
from tanda4 import *
def mar(a,b,g=-31,s0=0.,n=''):
    cama('q_burbujas',a,b,[(a,0),(a+.2,1),(b-.2,1),(b,0)],g-5,200,2500,s0,n);A(filt(rng(int(a*10)).standard_normal(n_(b-a)),40,240)*env(b-a,[(0,0),(.3,1),(b-a-.3,1),(b-a,0)])*.3,a,g+2,name='fondo del mar' if a<1 else '')
glu=lambda t,g=-19,p=0,n='':A(B('q_burbujas',a=.1,b=.8),t,g,p,small=-14,name=n)
# 1
h=pal('cuidó');a=pal('cuatro');mar(0,cor('b'),n='burbujas');golpe(0,-14,nombre='arranque');acorde(.1,1.4,-26,(57,60,64,69),1,2200,'la pulpo');let(h,-21)
for i in range(int((fin('a')-.05-a+.1)/.12)):tic(a-.1+.12*i,-25,1.+.02*i)
camp(fin('a')-.05,81,-21,.3,.8,'53 meses')
# 2 baja a lo oscuro
q=pal('abrazada');corte(cor('b'),0,6);mar(cor('b'),cor('c'),-29,1.5);tono(ini('b'),q-ini('b')+.2,420,90,-23,.0,'baja');glu(ini('b')+.4,-21,.3);acorde(q,1.2,-27,(53,57,60),7,1500,'el abrazo')
# 3 dieciocho visitas
s=pal('Siempre');corte(cor('c'),.2,12);mar(cor('c'),cor('d'),-31,.5);A(B('q_zumbido'),cor('c')+.05,-27,0,small=-14,name='submarino')
dt=max(.03,(s-.25-cor('c')-.2)/17.5)
for i in range(18):pip(cor('c')+.2+dt*i,-25,.05,900+16*i,'cuenta de visitas' if i==0 else '',-.3+.035*i)
camp(s,76,-20,-.1,.8,'siempre ahi');glu(s+.3,-22,-.4)
# 4 no come
k=pal('Le acercaban')-.12;n=pal('y no la');corte(cor('d'),-.2,20);mar(cor('d'),k,-31,2.);vidrio(ini('d')+.18,-24);corte(k,.2,22);mar(k,cor('e'),-31,1.)
for i in range(3):A(B('q_control'),k+.05+.2*i,-26,-.4,small=-14,name='brazo del submarino' if i==0 else '')
for i in range(4):patita(k+.4+.09*i,-22,-.4,i,'cangrejo' if i==0 else '')
pop(n+.05,-18,.8,'no');sube(n,.4,-25,900,400,3,-.4,'se lo llevan')
# 5 palida, chiquita, nublada
c=pal('chiquita')-.35;o=pal('nublaron')-.1;corte(cor('e'),0,28);mar(cor('e'),cor('f'),-31,2.5);tono(ini('e')+.2,.7,520,330,-23,.3,'palida');tono(c,.6,440,250,-23,.3,'chiquita');A(barrido(.8,[(0,2200),(.8,300)],.8,[(0,0),(.3,1),(.8,0)],31),o,-24,name='se nublan')
# 6 cuidaba una vida
v=pal('cuidaba');corte(cor('f'),0,34,-22);mar(cor('f'),cor('g'),-33,.8);acorde(v-.05,1.6,-22,(60,64,67,71,76),35,2800,'una vida');lat(v+.1,-15,'latido');lat(v+.85,-17)
# 7 tu tambien
d=pal('De dormir')-.12;r=pal('De reír')-.12;corte(cor('g'),-.2,40);cama('q_moscas',cor('g'),d,[(cor('g'),0),(cor('g')+.2,1),(d-.1,1),(d,0)],-32,300,6000,.5,'plato servido');corte(d,.2,42);grillos(d,r,[(d,0),(d+.2,1),(r-.1,1),(r,0)],-33,0,'grillos');tic(d+.1,-19,1.);tic(pal('De dormir')+.45,-19,.9);corte(r,-.2,44);tono(r+.1,.8,392,262,-24,.3,'ya no rie')
# 8 abrazado a algo vacio
v=pal('vacío');corte(cor('h'),0,50);mar(cor('h'),33.2,-31,1.2);lat(ini('h')+.05,-15);lat(ini('h')+.95,-17);tono(v-.5,.9,330,140,-21,.3,'vacio');glu(v-.35,-21,.1)
redoble()
if __name__=='__main__':mezclar()
