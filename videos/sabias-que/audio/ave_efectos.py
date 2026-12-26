"""Efectos y mezcla de EL ULTIMO PAJARO.  python ave_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
sel=lambda a,b,g=-34,s0=0.,n='':amb('q_selva',a,b,g,300,8000,s0,n)
def flauta(t,m,d=.34,g=-15,p=0,n='',al=0):   # nota de flauta del pajaro (hecha con codigo)
    q=tt(d);f=nota(m)*(1+.035*np.interp(q,[0,d*.25,d],[-1,0,.4]))*(1+.008*np.sin(TAU*7*q));h=TAU*np.cumsum(f)/SR
    A(norm(np.sin(h)+.18*np.sin(2*h)+.05*np.sin(3*h))*env(d,[(0,0),(.03,1),(d*.7,.8),(d,0)]),t,g,p,small=-9,big=-9,name=n)
def el_(t,g=-14,n='',p=-.2):   # la parte de el: tres notas
    for i,(m,x) in enumerate(((83,0),(88,.24),(85,.46))):flauta(t+x,m,.30,g-.5*i,p,n if i==0 else '')
def ella(t,g=-15,n='',p=.3):   # la respuesta de ella
    for i,(m,x) in enumerate(((90,0),(86,.24),(91,.46))):flauta(t+x,m,.28,g-.5*i,p,n if i==0 else '')
# 1 el ultimo sigue cantando
u=pal('el último');s=pal('seguía');a=pal('a su pareja');sel(0,cor('b'),n='selva');golpe(0,-15,nombre='arranque');A(B('q_canto',a=0,b=.95),.1,-21,.3,small=-10,name='pajaro de verdad');pop(u,-19,.7,'el ultimo');el_(s,-14,'canta');el_(s+1.15,-16);pop(a-.02,-21,1.1,'piensa en ella')
# 2 dos, huracan, uno
h=pal('un huracán');v=pal('Vino')-.12;q=pal('y quedó')-.12;corte(cor('b'),.2,6);sel(cor('b'),v,-34,1.);el_(cor('b')+.2,-18);ella(cor('b')+.85,-18)if v-cor('b')>1.3 else None
corte(v,.2,8,-15);cama('q_viento',v,q+.2,[(v,0),(v+.2,1),(q-.05,1),(q+.2,0)],-15,120,7000,0,'huracan');lluvia(v,q+.1,[(v,0),(v+.2,1),(q-.05,1),(q+.1,0)],-21);A(B('q_trueno',a=0,b=2.2),v+.15,-14,0,small=-10,name='trueno');A(B('q_alas',a=0,b=.7),h+.1,-18,.4,small=-13,name='ella sale volando');corte(q,0,12,-24);noche(q,cor('c'),-34,0,'silencio');tono(q+.15,1.2,330,196,-21,.3,'quedo uno')
# 3 cancion para dos
e=pal('Él cantaba');y=pal('y ella');corte(cor('c'),-.2,18);sel(cor('c'),cor('d'),-35,2.);hoja(cor('c')+.05,-19,0,'partitura');el_(e+.05,-14,'la parte de el');ella(y+.05,-14,'la parte de ella');el_(y+.85,-16)if cor('d')-y>1.6 else None
# 4 lo grabaron
g=pal('lo grabaron');c=pal('Cantaba')-.12;p=pal('y se callaba');corte(cor('d'),.2,26);sel(cor('d'),c,-35,3.);A(B('q_prende'),g-.03,-15,-.2,small=-12,name='graba');cama('q_casete',g,cor('e'),[(g,0),(g+.1,1),(cor('e')-.2,1),(cor('e'),0)],-34,400,6000,.2,'cinta');el_(g+.25,-20)if c-g>1.0 else None
corte(c,-.2,28,-20);sel(c,cor('e'),-36,1.);el_(c+.12,-13,'canta su parte')
for i in range(3):tic(p+.1+.24*i,-22,.7,.2)
# 5 el espacio, a ella
x=pal('el espacio');z=pal('a ella');corte(cor('e'),0,34,-24);sel(cor('e'),cor('f'),-36,2.);acorde(x-.05,1.4,-26,(52,59,64),35,1400,'el espacio');camp(z,83,-22,.3,1.,'a ella')
# 6 nadie contesto
corte(cor('f'),0,40,-24);noche(cor('f'),cor('g'),-31,0,'nadie contesta')
for i in range(3):camp(cor('f')+.4+.35*i,76-3*i,-26,.2,.5)
# 7 tu tambien le escribes
w=pal('le escribes');k=pal('y le dejas')-.12;corte(cor('g'),.2,46)
for i in range(3):envia(w-.35+.32*i,-17-i,.1,i,'le escribes' if i==0 else '')
corte(k,0,48,-23)
i=0
while k+.2+.33*i<cor('h')-.2:tic(k+.2+.33*i,-21,.8,.1);i+=1
# 8 el era el ultimo, tu no
r=pal('era el último');n=pal('Tú no')-.12;corte(cor('h'),-.2,52,-20);noche(cor('h'),n,-33,1);flauta(r+.15,83,.6,-20,0,'se apaga');corte(n,.2,54,-19);acorde(n+.05,1.3,-21,(57,60,64,69,72),55,2600,'tu no')
for i in range(9):tic(n+.1+.07*i,-23,1.+.06*i,(-1)**i*.4)
# 9 alguien mas se sabe tu cancion
s=pal('se sabe');corte(cor('i'),.2,60,-20);amb('q_ciudad',cor('i'),33.25,-33,120,6000,0,'ciudad');el_(cor('i')+.15,-15,'tu cancion');ella(s-.05,-14,'alguien responde');acorde(s+.05,33.15-s,-19,(64,68,71,76),61,3400,'');lat(s+.3,-14)
redoble()
if __name__=='__main__':mezclar()
