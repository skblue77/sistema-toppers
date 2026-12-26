"""Efectos y mezcla de LA JIRAFA.  python jirafa_efectos.py carpeta_con_musica_y_voz salida"""
from tanda13 import *
def caida(t,d,g=-16,p=0,n=''):A(barrido(d,[(0,1500),(d,260)],.6,[(0,.2),(d*.2,1),(d,.7)],int(t*31)),t,g,p,small=-12,name=n)
# 1 nacen cayendose
n=pal('nacen cayéndose')-.12;golpe(0,-15,nombre='arranque');campo(0,n,-32,1);noche(0,n,-37,1);corte(n,.2,3,-20);caida(n+.05,cor('b')-n-.3,-14,0,'se cae');tono(n+.2,.9,880,330,-19,.3,'aaah')
# 2 mama de pie; casi dos metros
b=pal('Y el bebé')-.12;q=pal('cae…');z=pal('casi dos metros.');corte(cor('b'),.2,8,-20);campo(cor('b'),b,-32,3);sube(cor('b')+.1,1.,-19,180,620,9,0,'altísima');corte(b,-.2,10,-20);caida(q-.1,z-q+.42,-14,0,'cae');golpe(z+.35,-9,nombre='al suelo');roce(z+.36,.5,-14,200,1800,0,11,'polvo')
# 3 un golpe; en una hora ya se paro
g=pal('es un golpe.')-.12;h=pal('Y como en')-.12;y=pal('ya se paró.');corte(cor('c'),.2,14,-20);viento10(cor('c'),g,-29,3,'el mundo');pop(pal('del mundo…'),-16,.9,'¿?');corte(g,-.2,16,-20);golpe(g+.12,-9,nombre='¡pum!');cristal13(g+.45,5,-19,86,'estrellitas');corte(h,.2,18,-20);w=y-h
for i in range(int(w/.2)):tic(h+.1+.2*i,-18,1+.1*(i%2),.3*(-1)**i)
[(roce(h+.35+.87*i,.25,-18,300,1900,.2,20+i)) for i in range(int((w-.3)/.87))];sube(y-.3,.5,-15,220,1300,22,0,'se para');alegre(y+.15,-17)
# 4 temblando pero de pie
k=pal('Pero de pie.')-.12;corte(cor('d'),.2,24,-20);[madera(cor('d')+.15+.075*i,-19,.2*(-1)**i,1.5+.1*(i%2),'tiemblan las patas' if i==0 else '',i) for i in range(int((k-cor('d')-.15)/.075))];corte(k,-.2,26,-20);golpe(k+.35,-12,nombre='de pie');acorde(k+.3,cor('e')-k-.3,-17,(60,64,67,72),27,2800)
# 5 empezaste con un golpe; nadie te aviso; nadie te enseno a caer
o=pal('con un golpe.');a=pal('Nadie te avisó')-.12;c_=pal('Nadie te enseñó')-.12;L=cor('f')-c_;corte(cor('e'),.2,34,-21);A(tomar('q_puerta',0,.6,.9),cor('e')+.1,-15,-.3,small=-12,name='la puerta');caida(o-.35,.4,-16);golpe(o+.03,-10,nombre='golpe');madera(o+.12,-14,.4,.6);corte(a,-.2,36,-21);vacio(a,c_,-29);corte(c_,.2,38,-21);pasos(c_+.05,c_+L*.5,.17,-16,-.5,.1,'corre');pop(c_+L*.52,-15,.7,'tropieza');golpe(c_+L*.63,-10,nombre='se cae');cristal13(c_+L*.7,3,-20,86)
# 6 y mirate
m=pal('Y mírate…');s=pal('aquí sigues')-.12;corte(cor('f'),.2,44,-20);brilla(m+.1,-16,.2,'el espejo');corte(s,-.2,46,-20);acorde(s+.1,cor('g')-s-.1,-17,(60,64,67,71,76),47,3000);golpe(s+.4,-12);alegre(s+.45,-16,'de pie')
# 7 a esa persona
u=pal('esa persona…');j=pal('y se volvió a parar.');corte(cor('g'),0,52,-22);envia(cor('g')+.35,u+.4);notif(pal('que se cayó')+.1,-15);lat(j+.2,-12);lat(j+.9,-13)
redoble()
if __name__=='__main__':mezclar()
