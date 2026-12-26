"""Efectos y mezcla de LOS LATIDOS.  python latidos_efectos.py carpeta_con_musica_y_voz salida"""
from tanda8 import *
def par(a,b,p1=.9,p2=.9,d=0,g=-15):   # dos corazones: p1,p2 = segundos por latido; d = desfase
    t=a;k=0
    while t<b-.2:late(t,g,-.45,1.);t+=p1
    t=a+d
    while t<b-.2:late(t,g-1,.45,1.18);t+=p2
# 1 se ponen de acuerdo
c=pal('los corazones');a=pal('se ponen de');golpe(0,-15,nombre='arranque');par(c-.1,a-.05,.62,.81,.2,-16);par(a,cor('b'),.72,.72,0,-13);camp(a+.05,79,-19,0,1.);camp(a+.1,84,-20,0,1.)
# 2 32 parejas, sin hablar, sin tocarse
n=pal('a 32 parejas');h=pal('Sin hablar')-.12;t_=pal('Sin tocarse');corte(cor('b'),.2,8);amb('q_control',cor('b'),cor('c'),-37,200,5000,0,'laboratorio');sube_num(n-.3,n+.55,14,-21,'32 parejas');corte(h,.2,10,-22);roce(h+.2,.2,-19,900,4000,-.2,11,'sin hablar');pop(h+.25,-20,.8);mal(t_+.1,-20,'sin tocarse');pop(t_+.05,-20,.7)
# 3 latian y respiraban al mismo ritmo
l=pal('latían');m=pal('al mismo');corte(cor('c'),.2,18);par(cor('c')+.2,l,.66,.85,.25,-17);par(l,cor('d')-.05,.78,.78,.0,-13);respi(l+.5,-20,-.3,1.,'respiran');respi(l+.5,-20,.3,1.);acorde(m,cor('d')-m,-21,(60,64,67,72),19,2800,'al mismo ritmo');brilla(m+.1,-20)
# 4 los cambiaron; ya no paso
x=pal('los cambiaron');k=pal('Cada quien')-.12;e=pal('con un extraño');y=pal('Y ya no pasó');corte(cor('d'),-.2,28);aire(x+.15,.35,-17,500,2400,-.4,29,'cambian de silla');aire(x+.35,.35,-17,500,2400,.4,30);clon(x+.7,-18,1.4,.2);corte(k,.2,31);pop(e,-19,.8,'¿y tú quién eres?');par(k+.3,cor('e')-.1,.6,.83,.3,-16);mal(y+.1,-18,'ya no pasó')
# 5 cuando se fue no sabias ni como respirar
f=pal('cuando se fue');s=pal('no sabías')-.12;r=pal('ni cómo');corte(cor('e'),0,38,-22);pasos(f-.2,s,.33,-20,.1,.7,'se va',39);A(B('q_puerta'),s-.35,-18,.5,small=-12);corte(s,.2,40,-23);vacio(s,cor('f'),-33);A(B('q_jadeo',a=0,b=1.2),r-.1,-18,0,small=-12,name='le falta el aire');late(r+.3,-14);late(r+.62,-15);late(r+1.25,-16)
# 6 dale tiempo de encontrar su ritmo
o=pal('a otro');d=pal('Dale tiempo')-.12;i_=pal('su ritmo');corte(cor('f'),.2,48,-22);late(cor('f')+.4,-15);late(cor('f')+1.0,-16);late(cor('f')+1.95,-17);triste(o,.6,-23);corte(d,-.2,50,-21)
for i in range(4):tic(d+.2+.25*i,-20,1+.1*(i%2))
for i in range(6):
    if d+.6+.62*i<cor('g')-.2:lat(d+.6+.62*i,-17+min(4,i*1.3))
acorde(i_-.1,cor('g')-i_,-19,(60,64,67,72),52,3000,'su ritmo')
# 7 a esa persona que todavia te acelera
p=pal('esa persona');z=pal('que todavía')-.12;corte(cor('g'),0,56,-22);envia(cor('g')+.35,p+.35);corte(z,.2,58,-22);t=z+.2;w=.62
while t<33.1:late(t,-14);t+=w;w=max(.27,w*.84)
sube(z+.3,33.1-z-.3,-23,300,2200,59,0,'se acelera');amores(z+.6,5,-22,79)
redoble()
if __name__=='__main__':mezclar()
