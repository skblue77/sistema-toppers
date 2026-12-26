"""Efectos y mezcla de LA NARIZ.  python nariz_efectos.py carpeta_con_musica_y_voz salida"""
from tanda10 import *
def snif(t,g=-15,p=0,n='',s=0):   # olfateo
    for i in range(2):d=.16;A(norm(filt(rng(760+s+i).standard_normal(n_(d)),900,5200))*env(d,[(0,0),(.1,1),(d,0)]),t+.2*i,g,p,small=-13,name=n if i==0 else '')
# 1 siempre estas viendo tu nariz
q=pal('tu nariz');z=pal('y no te das');golpe(0,-15,nombre='arranque');snif(.4,-15,0,'olfatea');pop(q-.05,-14,.8,'tu nariz');A(B('q_boing'),q+.05,-19,.1,small=-13);mal(z+.35,-19,'no te das cuenta')
# 2 ahi esta, toda la vida
a=pal('Ahí está');e=pal('Enfrente');t_=pal('Toda la vida')-.12;corte(cor('b'),.2,5);pop(a+.1,-15,1.,'ahí está');snif(e+.2,-18,0,'',3);corte(t_,-.2,7,-21)
for i in range(4):hoja(t_+.2+.28*i,-17,.1*i,'toda la vida' if i==0 else '')
# 3 pero tu cerebro la borra
b=pal('la borra');s_=pal('Porque siempre')-.12;n=pal('Porque nunca')-.12;corte(cor('c'),.2,10,-20)
for i in range(4):roce(b-.1+.16*i,.15,-15,700,3800,.15*(-1)**i,11+i,'la borra' if i==0 else '')
corte(s_,-.2,16,-22)
for i in range(4):tic(s_+.2+.25*i,-17,1+.1*(i%2),.3)
corte(n,.2,18,-22);tono(n+.2,1.0,262,262,-24,.3,'no cambia')
# 4 ya la viste
v=pal('Ya la viste');w=pal('¿verdad?');corte(cor('d'),.2,20,-20);sube(cor('d'),.6,-20,300,1600,21);pop(v+.5,-14,.8,'¡ahí está!');camp(w,84,-17,.1,.8,'¿verdad?');snif(w+.35,-17,0,'',7)
# 5 asi tienes a alguien
g_=pal('Que te pregunta')-.12;h=pal('Que te espera')-.12;d=pal('viendo el teléfono');k=pal('a ver si te')-.12;corte(cor('e'),.2,24,-21);acorde(cor('e')+.2,1.2,-21,(60,64,67),25,2400,'alguien');corte(g_,-.2,26,-22);loz=[g_+.45,g_+.62];[toque(x,-16,.2,1.,'el plato' if i==0 else '',i) for i,x in enumerate(loz)];corte(h,.2,28,-22)
for i in range(6):tic(h+.2+.25*i,-19,1+.1*(i%2),-.3)
A(tomar('q_puerta',0,.5,1.),h+.9,-20,.4,small=-13,name='llegas tarde');corte(d-.4,-.2,30,-22);teclas(d+.1,6,-19,.13,'viendo el teléfono');corte(k,.2,32,-22);tono(k+.2,1.6,220,208,-24,.3);mal(pal('esa persona.')+.1,-18,'no escribió')
# 6 no es que no este: voltea
x=pal('No es que');y=pal('Es que ya')-.12;o=pal('Voltea')-.12;corte(cor('f'),.2,36,-21);triste(x+.5,1.,-20);corte(y,-.2,38,-22);roce(y+.3,.6,-19,600,3600,0,39,'se borra');corte(o,.2,40,-20);aire(o+.25,.4,-16,500,2600,.4,41,'voltea');acorde(o+.35,cor('g')-o-.35,-17,(60,64,67,72,76),42,3300,'siempre estuvo');amores(o+.45,4,-20,76)
# 7 a quien siempre ha estado
u=pal('a quien');j=pal('ha estado');corte(cor('g'),0,46,-22);envia(cor('g')+.35,u+.4);notif(j-.35,-15);lat(j+.1,-14);camp(j+.2,84,-18,0,.9)
redoble()
if __name__=='__main__':mezclar()
