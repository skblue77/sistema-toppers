"""Efectos y mezcla de EL FLAMENCO.  python flamenco_efectos.py carpeta_con_musica_y_voz salida"""
from tanda9 import *
# 1 se queda sin color por cuidar a su cria
k=pal('sin color');q=pal('cuidar a su');olas(0,cor('b'),-31,0,'la laguna');golpe(0,-15,nombre='arranque');A(B('q_charco'),.35,-19,-.3,small=-13);fila([k-.05+.09*i for i in range(4)],(72,67,63,60),-18,'pierde el color');tono(k,.7,420,220,-22,.3);pop(q,-18,1.2,'la cría')
# 2 nacen grises; el rosa viene de lo que comen
c=pal('lo que comen');corte(cor('b'),.2,8);olas(cor('b'),cor('c'),-32,1)
for i in range(3):pop(cor('b')+.15+.18*i,-18,1.+.12*i,'grises' if i==0 else '')
for i in range(4):bur(c-.3+.2*i,-20,.2*(-1)**i,.1,.4,'come' if i==0 else '')
fila([c+.2+.1*i for i in range(4)],(60,64,67,72),-17,'se pone rosa')
# 3 le da una leche roja hecha con su propio color
r=pal('leche roja');corte(cor('c'),-.2,18);olas(cor('c'),cor('d'),-32,2)
for i in range(4):glup(r+.1+.32*i,-17-i*.6,.15,1.1+.06*i,'leche roja' if i==0 else '')
lat(r+1.2,-16)
# 4 los papas terminan casi blancos
b=pal('casi blancos');corte(cor('d'),.2,28,-21);tono(b-.3,1.,360,180,-21,.3,'se apaga');fila([b+.12*i for i in range(4)],(67,63,60,55),-20);vacio(b,cor('e'),-35)
# 5 tu tambien le diste tu color: tiempo, sueno, ganas
L=[pal('Tu tiempo'),pal('Tu sueño'),pal('Tus ganas')];n=pal('sin color',1);corte(cor('e'),0,38,-22)
for i,x in enumerate(L):roce(x,.25,-16,700,4200,.2,39+i,'se lo da' if i==0 else '');camp(x+.05,76-3*i,-19,.1,.8)
triste(n,.9,-21,'sin color')
# 6 pero al flamenco le regresa; tu come para ti
g=pal('le regresa');corte(cor('f'),.2,48);olas(cor('f'),cor('g'),-33,4);fila([g+.09*i for i in range(4)],(60,64,67,72),-16,'¡vuelve el rosa!');brilla(g+.3,-19);p=pal('para él');acorde(p-.2,cor('g')-p,-20,(60,64,67,72,76),51,3200);lat(p+.3,-15)
# 7 a esa persona
u=pal('a esa persona');corte(cor('g'),0,56,-22);envia(cor('g')+.35,u+.55);amores(u+1.2,5,-21,79)
redoble()
if __name__=='__main__':mezclar()
