"""Efectos y mezcla de EL PUNTO CIEGO.  python ciego_efectos.py carpeta_con_musica_y_voz salida"""
from tanda8 import *
def parpa(t,g=-20,n=''):roce(t,.07,g,600,3000,0,int(t*7),n);tic(t+.05,g-1,.7)
# 1 en cada ojo hay un punto donde no ves nada
o=pal('en cada ojo');p=pal('un punto');n=pal('no ves nada');golpe(0,-15,nombre='arranque');parpa(.35,-18,'parpadea');parpa(o,-19);tic(p-.05,-16,1.1);pop(p,-17,.8,'un punto');A(B('q_apaga'),n-.05,-15,0,small=-12,name='nada');tono(n+.1,.6,300,120,-20,.3)
# 2 por ahi sale el nervio
v=pal('el nervio');c=pal('al cerebro');j=pal('Y justo ahí')-.12;e=pal('estás ciego');corte(cor('b'),.2,8);amb('q_control',cor('b'),j,-36,200,5000,0,'el cerebro trabaja')
for i in range(8):pip(v+.1+(c+.2-v)*i/8,-23,.05,600+120*i,'viaja la señal' if i==0 else '',-.4+.1*i)
glup(c+.3,-17,.3,1.1,'cerebro');corte(j,.2,10,-21);vacio(j,cor('c'),-32);mal(e+.05,-18,'ciego');pop(e,-18,.7)
# 3 el cerebro rellena el hueco
u=pal('nunca lo notas');t_=pal('Tu cerebro')-.12;r=pal('rellena el');x=pal('espera ver');corte(cor('c'),-.2,18);amb('q_pajaros',cor('c'),t_,-34,300,8000,1.,'un día normal');parpa(u+.1,-20);tono(u+.4,.4,400,560,-22,.3,'ni cuenta te das');corte(t_,.2,20);glup(t_+.25,-17,-.2,1.2,'tu cerebro')
for i in range(6):roce(r-.05+.14*i,.12,-18,900,4800,.15*(-1)**i,21+i,'lo rellena' if i==0 else '')
A(B('q_lapiz'),r,-20,.1,small=-13);pop(x,-18,1.1,'lo que espera');camp(x+.25,84,-18,.1,.9)
# 4 te lo inventas
q=pal('un pedacito');i_=pal('te lo inventas');corte(cor('d'),.2,28);tic(q,-17,1.2);pop(q+.05,-19,.9,'un pedacito');pop(i_,-15,1.1,'¡inventado!');mal(i_+.15,-20)
# 5 asi viste a esa persona
a=pal('Así viste');s=pal('No te escribía')-.12;d=pal('y tú pensabas');k=pal('está ocupada');corte(cor('e'),0,38,-22);acorde(cor('e')+.1,s-cor('e'),-24,(57,60,64),39,1800);amores(a+.5,3,-23,79);corte(s,.2,40,-23);noche(s,cor('f'),-35)
for i in range(int((d-s-.2)/.33)):tic(s+.2+.33*i,-19,1+.1*(i%2),.2)
roce(d+.1,.4,-20,900,4500,.1,41,'rellena');pop(k,-18,.95,'está ocupada')
# 6 no era cariño; eras tu
z=pal('Eras tú')-.12;l=pal('rellenando');corte(cor('f'),.2,48,-20);mal(cor('f')+.25,-18,'no era cariño');triste(cor('f')+.55,.6,-22);corte(z,-.2,50);golpe(z+.15,-14);pop(z+.12,-17,.9,'eras tú')
for i in range(6):roce(l+.13*i,.11,-19,900,4800,.15*(-1)**i,51+i,'rellena' if i==0 else '')
lat(l+.9,-16)
# 7 a tu amigo, el que todavia rellena
m=pal('a tu amigo');y=pal('el que todavía')-.12;corte(cor('g'),0,56,-22);envia(cor('g')+.35,m+.4);corte(y,.2,58,-22);A(B('q_lapiz'),y+.3,-18,.1,small=-12,name='todavía rellena');pop(y+.9,-18,1.);amores(y+1.,3,-22,79)
redoble()
if __name__=='__main__':mezclar()
