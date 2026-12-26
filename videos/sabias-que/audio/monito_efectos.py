"""Efectos y mezcla de EL MONITO.  python monito_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
metal=lambda t,g=-19,p=0,k=1.,n='':A(modal(np.array([740,1320,2150,3300])*k,[.10,.07,.05,.03],[1,.6,.4,.25],.35,.5,int(t*83)),t,g,p,small=-13,name=n)
tela=lambda t,g=-19,p=0,n='':A(B('q_tela',a=0,b=.5),t,g,p,small=-14,name=n)
def chilla(t,g=-20,k=1.,n='',p=0):q=tt(.18);f=np.interp(q,[0,.06,.12,.18],[620,980,820,700])*k;A(norm(np.sin(TAU*np.cumsum(f)/SR)+.3*np.sin(TAU*2*np.cumsum(f)/SR))*env(.18,[(0,0),(.03,1),(.13,.8),(.18,0)]),t,g,p,small=-14,name=n)
# 1 prefirio un abrazo
q=pal('prefirió');a=pal('un abrazo');d=pal('antes que');golpe(0,-15,nombre='arranque');chilla(.35,-20,1.,'monito');chilla(.62,-21,1.15);pop(q-.25,-19,.8,'biberon');pasos(q-.05,a+.15,.13,-21,0,.3,'corre');tela(a+.1,-17,.3,'la abraza');amores(a+.25,4,-23);mal(d+.32,-20,'antes que la comida')
# 2 dos mamas falsas
m=pal('dos mamás');l=pal('Una de alambre')-.12;c=pal('con leche');t_=pal('Otra de tela')-.12;s=pal('sin nada');corte(cor('b'),.2,8);metal(m-.1,-17,-.3,.8,'mama de alambre');tela(m+.12,-18,.3,'mama de tela');corte(l,-.2,10,-20);metal(l+.12,-18);metal(l+.3,-21,0,1.2);pop(c,-18,1.,'con leche');glup(c+.3,-20)
A(B('q_goteo',a=0,b=.5),c+.55,-22,-.2,small=-15);corte(t_,.2,12,-20);tela(t_+.12,-17,0,'de tela');pop(s,-18,.6,'sin nada');tono(s+.05,.6,220,165,-23,.3)
# 3 come y corre
r=pal('Y corría')-.12;w=pal('a la de tela');corte(cor('c'),-.2,20);t=cor('c')+.25;i=0
while t<r-.1:glup(t,-18,-.1,1.1+.1*(i%2),'toma leche' if i==0 else '');t+=.21;i+=1
corte(r,.2,22);pasos(r+.05,w+.1,.12,-19,-.4,.4,'corre de vuelta',9);tela(w+.12,-16,.3,'a la de tela');chilla(w+.3,-22,1.1,'',.3);amores(w+.3,3,-24)
# 4 dieciocho horas
h=pal('hasta 18');corte(cor('d'),-.2,28)
for i in range(int((h+.6-cor('d'))/.12)):tic(cor('d')+.1+.12*i,-21,1.1)
camp(h+.6,79,-17,0,1.,'18 horas');acorde(cor('d')+.1,cor('e')-cor('d')-.2,-28,(52,59,64),29,1500,'pasan las horas')
# 5 nunca lo abrazo
n=pal('lo abrazó');corte(cor('e'),0,34,-23);vacio(cor('e'),cor('f'),-32,(40,47,52));lat(cor('e')+.3,-15,'latido');tono(n-.15,1.1,330,175,-20,.3,'nunca lo abrazo');chilla(n+.35,-23,.75,'triste')
# 6 tu tambien
b=pal('Abrazando')-.12;x=pal('que no te abrazaba');corte(cor('f'),.2,40);noche(cor('f'),cor('g'),-34,0,'noche');corte(b,0,42,-23);tela(b+.1,-18,0,'la abrazas');notif(x-.05,-22,.4,0,'ella ve el telefono');triste(x+.15,1.1,-22,'no te abraza')
# 7 tenias frio
f=pal('Tenías');corte(cor('g'),-.2,48,-21);acorde(cor('g')+.1,1.,-26,(53,57,60,65),49,1700,'no eras tonto');cama('q_viento',f-.3,cor('h')+.1,[(f-.3,0),(f+.1,1),(cor('h')-.2,1),(cor('h')+.1,0)],-22,150,6000,0,'frio')
for i in range(8):tic(f+.1+.075*i,-24,1.8)
# 8 un abrazo de verdad
v=pal('de verdad');p=pal('también te aprieta');corte(cor('h'),.2,54);pasos(v-.35,v+.15,.16,-20,.5,.1,'llega',30);tela(v+.15,-16,0,'te abraza');acorde(v+.1,p-v+.2,-22,(60,64,67,72),55,2600,'');tela(p,-17,0,'te aprieta');acorde(p,33.15-p,-17,(60,64,67,72,76),56,3600,'a ti tambien');lat(p+.1,-12,'latido');lat(p+.8,-12);alegre(p+.05,-21)
redoble()
if __name__=='__main__':mezclar()
