"""Efectos y mezcla de MÁGICO GONZÁLEZ.  python magico_efectos.py carpeta_con_musica_y_voz salida"""
from tanda16 import *
C=lambda k:cor(k)
# 1 dejo plantado al Paris
a=pal('dejó plantado…')-.12;golpe(0,-15,nombre='arranque');olas(0,a,-27,1,'playa');gaviota(.4,-23,.3);[pelota(.2+.57*i,-12,.2,'dominadas' if i==0 else '') for i in range(max(2,int((a-.3)/.57)))];corte(a,.2,3,-20);[tic(a+.15+.4*i,-15,.9,.2) for i in range(max(2,int((C('b')-a-.2)/.4)))];pop(a+.42,-14,.9,'¿y Mágico?')
# 2 estaba hablado; el dia de la firma no llego
q=pal('el día de la firma…')-.12;n=pal('no llegó.')-.12;corte(C('b'),.2,8,-20);toque(C('b')+.25,-13,0,.5,'trato hecho');hoja(C('b')+.1,-17,.1,'contrato');camp(C('b')+.38,84,-14,.2,.7);corte(q,-.2,10,-20);[tic(q+.08+.2*i,-13,.8+.15*(i%2),0) for i in range(max(3,int((n-q-.1)/.2)))];arruga(q+.2,-20,-.3,'el calendario',2,3);corte(n,.2,12,-20);golpe(n+.06,-8,nombre='no llegó');viento10(n+.1,C('c'),-22,4,'la silla vacía');cig(n+.4,C('c')-.1,-27,.8)
# 3 al Cadiz; todavia lo adoran
b=pal('todavía lo adoran.')-.12;corte(C('c'),.2,14,-20);olas(C('c'),b,-27,2);gaviota(C('c')+.4,-21,.4,'');pasos(C('c')+.05,C('c')+.7*(b-C('c')),.21,-15,-.6,-.1,'llega');corte(b,-.2,16,-20);publico(b,C('d')-.05,-15,3,'lo adoran');aplausos(b,C('d')-.05,-18,'',5,60);[golpe(b+.12+.36*i,-15) for i in range(max(2,int((C('d')-b-.2)/.36)))];alegre(b+.25,-15)
# 4 no era un trabajo; por divertirse
s=pal('Que solo jugaba')-.12;x=pal('no era un trabajo.')-.1;corte(C('d'),.2,20,-20);teclas(C('d')+.1,6,-20,.13,'oficina');mal(x+.05,-13,'no era un trabajo');golpe(x+.05,-12);corte(s,-.2,22,-20);olas(s,C('e'),-28,3);[pelota(s+.12+.67*i,-11,.3*(-1)**i,'juegan' if i==0 else '') for i in range(max(2,int((C('e')-s-.2)/.67)))];risas(s+.5,-15);risas(s+1.7,-17,'',-.2)
# 5 te dicen que te conformas; que te falta ambicion
y=pal('te falta ambición.')-.12;corte(C('e'),.2,34,-21);[pop(C('e')+.22+.17*i,-17,.8+.1*(i%3),'le dicen' if i==0 else '') for i in range(max(3,int((y-C('e')-.4)/.17)))];corte(y,-.2,36,-21);[madera(y+.12+.16*i,-14-i*.3,.3,1+.12*i,'la escalera' if i==0 else '',i) for i in range(6)];respi(y+.6,-18,0,.8)
# 6 algunos quieren ser felices
k=pal('algunos quieren')-.12;corte(C('f'),.2,44,-20);viento10(C('f'),k,-18,5,'en la cima, solo',300,2000);camp(C('f')+.5,79,-17,0,1.2);corte(k,-.2,46,-20);campo(k,C('g'),-27,.7);ladra(k+.35,-16,-.4,1.2,'perrito',2);risas(k+.4,-14);pelota(k+.75,-14,.2);acorde(k+.1,C('g')-k-.15,-16,(60,64,67,72,76),45,2900);alegre(k+.3,-16)
# 7 a tu amigo
u=pal('tu amigo…');j=pal('con poquito.');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(pal('es feliz')+.05,-15);lat(j-.2,-12);lat(j+.4,-13)
redoble()
if __name__=='__main__':mezclar()
