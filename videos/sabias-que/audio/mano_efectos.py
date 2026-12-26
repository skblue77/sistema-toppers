"""Efectos y mezcla de LA MANO.  python mano_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
def punza(t,g=-18,n='',p=.3):   # punzada de dolor (hecha con codigo)
    for i in range(3):
        d=.16;q=tt(d);y=np.sign(np.sin(TAU*np.cumsum(1450*np.exp(-q*5)+90)/SR))*np.exp(-q*22);A(norm(filt(y,200,5200)),t+.19*i,g-2*i,p,small=-14,big=-10,name=n if i==0 else '')
def tembl(a,b,g=-24,n=''):   # apretar: temblor grave
    q=tt(b-a);A(norm(filt(rng(7).standard_normal(len(q)),60,420)*(.55+.45*np.sin(TAU*13*q)))*env(b-a,[(0,0),(.2,1),(b-a-.1,1),(b-a,0)]),a,g,0,small=-20,big=-12,name=n)
# 1 te duele una mano que ya no tienes
d=pal('te puede');q=pal('que ya no');vacio(0,cor('b'),-31,(43,50,55),'cuarto');golpe(0,-15,nombre='arranque');lat(.2,-17);punza(d+.05,-16,'le duele');punza(pal('una mano')-.02,-19);sube(q-.5,.5,-22,300,3200,3);camp(q,88,-20,.3,1.2,'ya no esta');tono(q,.7,900,350,-21,.3)
# 2 a la mayoria; el cerebro lo sigue sintiendo
m=pal('la mayoría');e=pal('El cerebro')-.12;s=pal('lo sigue');corte(cor('b'),.2,10)
for i in range(8):pop(m+.06*i,-20,.8+.07*i,'la mayoria' if i==0 else '',)
acorde(m+.2,e-m-.2,-25,(53,57,60,64),11,1900,'');corte(e,-.2,14,-22);clon(e+.1,-22,.6,-.3)
for i in range(int((cor('c')-e-.2)/.18)):tic(e+.15+.18*i,-22,1.4+.1*(i%3),-.4+.8*((i*.18*.9)%1))
camp(e+.15,84,-24,-.3,.5,'mensajes del cerebro');pop(s,-18,1.,'aqui sigue');lat(s+.1,-16)
# 3 el puno apretado, las unas
p=pal('puño apretado');t2=pal('Tanto')-.12;u=pal('se le enterraban');corte(cor('c'),.2,20);vacio(cor('c'),cor('e'),-31,(38,44,50),'de noche');tembl(p-.2,t2,-20,'aprieta');punza(p+.1,-18);corte(t2,0,22,-22);tembl(t2,cor('d')-.1,-17,'aprieta mas');A(B('q_mordida',a=0,b=.4),u,-15,0,small=-12,name='las unas');punza(u+.03,-15);golpe(u,-14)
# 4 no lo podia abrir, no habia mano
n=pal('no había mano');corte(cor('d'),-.2,28)
for i in range(3):tembl(cor('d')+.15+.45*i,cor('d')+.5+.45*i,-19-i,'no puede' if i==0 else '')
aire(n-.1,.8,-19,1800,300,.3,29,'se desvanece');triste(n+.15,1.2,-21,'no hay nada')
# 5 el espejo
h=pal('un espejo');v=pal('Vio')-.12;w=pal('su otra mano');a=pal('La abrió');k=a-.12;x=pal('dejó de doler');corte(cor('e'),.2,36);pop(cor('e')+.15,-21,.8,'el doctor');viaja(h-.35,.55,-18,400,900,.8,0,'trae el espejo');clon(h+.2,-16,1.5,0,'espejo');camp(h+.22,91,-21,0,.8);corte(v,0,38,-24);sube(v+.05,w-v,-23,400,3500,39);camp(w,79,-18,.4,1.2,'ahi esta');camp(w+.1,86,-20,.4,1.);corte(k,.2,40,-24)
for i in range(4):pop(a+.1+.12*i,-19,.9+.13*i,'abre los dedos' if i==0 else '')
acorde(x-.1,cor('f')-x-.1,-18,(60,64,67,71,76),41,3000,'deja de doler');A(B('q_respira',a=0,b=1.2),x+.3,-22,0,small=-14,name='descansa')
# 6 te duele alguien
y=pal('que ya no está');corte(cor('f'),.2,46);acorde(cor('f')+.1,y-cor('f'),-24,(53,57,60,64),47,1800,'los dos');lat(pal('alguien'),-14);aire(y-.1,.9,-19,1800,300,.4,48,'se desvanece');triste(y+.2,1.1,-21);punza(y+.55,-20,'',-.3)
# 7 meses con el puno cerrado; abrelo
c=pal('con el puño');b=pal('Ábrelo');corte(cor('g'),-.2,54);sube_num(cor('g')+.05,c-.2,7,-21,'meses');tembl(c-.1,b-.15,-18,'cerrado');lat(c,-13);lat(c+.6,-14)
for i in range(4):pop(b+.08*i,-18,.9+.14*i,'se abre' if i==0 else '')
acorde(b,33.2-b,-15,(60,64,67,72,76),55,3700,'lo suelta');sube(b+.2,1.2,-24,400,4200,56);alegre(b+.35,-18);amores(b+.45,4,-22,79)
redoble()
if __name__=='__main__':mezclar()
