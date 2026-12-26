"""Efectos y mezcla de EL CABALLITO.  python caballito_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
mar_=lambda a,b,g=-31,s0=0.,n='':amb('q_agua',a,b,g,60,5000,s0,n)
def vals(t,d,g=-20,m=(72,76,79),paso=.17,n=''):   # cajita de musica en tres tiempos
    i=0
    while i*paso<d:camp(t+i*paso,m[i%3]+(12 if i%6==0 else 0),g-(0 if i%3==0 else 4),.25*(-1)**i,.6,n if i==0 else '');i+=1
# 1 se dan los buenos dias bailando
d=pal('se dan');b=pal('bailando');mar_(0,cor('b'),n='bajo el agua');golpe(0,-15,nombre='arranque');bur(.2,-22,.2);pop(d,-18,1.1,'buenos dias');vals(b-.05,cor('b')-b,-20,n='bailan');amores(b+.1,5,-23)
# 2 ella llega; cambian de color; bailan
l=pal('ella llega');c=pal('Cambian')-.12;e=pal('enganchan');y=pal('y bailan');corte(cor('b'),.2,8);mar_(cor('b'),cor('c'),-32,1.);camp(cor('b')+.12,79,-20,.4,.9,'amanece');viaja(l-.25,.7,-19,1300,500,.7,.2,'llega ella');glup(l+.1,-20,.4,.8);pop(l+.5,-18,1.,'hola');corte(c,-.2,10,-22)
for i in range(8):camp(c+.1+(e-c-.15)*i/8,72+i*2,-24,-.4+.1*i,.4,'cambian de color' if i==0 else '')
clon(e+.05,-20,1.3,0,'enganchan sus colas');lat(e+.1,-15);vals(y-.05,cor('c')-y,-19,(74,77,81),.16,'bailan');acorde(y,cor('c')-y,-24,(62,65,69,74),12,2600,'')
# 3 lo lastimaron; ya no podia
h=pal('lo lastimaron');k=pal('Ya no podía')-.12;v=pal('cuidar bebés');corte(cor('c'),.2,18);mar_(cor('c'),cor('d'),-30,2.);sube(h-.7,.7,-19,80,900,19,.4,'algo viene');A(B('q_mordida'),h,-11,.1,small=-11,name='lo muerden');golpe(h+.03,-14);triste(h+.3,.8,-22);corte(k,-.2,20,-23);A(B('q_cinta'),k+.1,-22,0,small=-15,name='curita');pop(v-.05,-20,1.2,'bebes');mal(v+.45,-19,'ya no')
# 4 y ella llego
u=pal('Y al otro',0)-.12;w=pal('Y al otro…')-.12;s=pal('hasta que')
for i,q in enumerate((cor('d'),u,w)):corte(q,.2,28+i);pop(q+.05,-19,.8+.1*i,('dia 2','dia 3','')[i]);viaja(q+.05,.55,-20,1300,600,.7,.2,'y llega' if i==0 else '');lat(q+.5,-17)
mar_(cor('d'),cor('e'),-32,.5)
for i in range(9):tic(w+.12+(s-w-.1)*i/9,-22,.9+.05*i)
acorde(s,cor('e')-s,-19,(60,64,67,72,76),33,3300,'sano');camp(s+.36,84,-19,0,.9);vals(s+.1,cor('e')-s-.1,-23)
# 5 esperando un buenos dias
b2=pal('buenos días',1);n=pal('que nunca');corte(cor('e'),0,40,-24);noche(cor('e'),cor('f'),-35,0,'cuarto');A(B('q_prende'),cor('e')+.15,-21,.4,small=-15,name='telefono');pop(b2,-20,.7,'buenos dias?')
i=0
while cor('e')+.3+.5*i<n-.1:tic(cor('e')+.3+.5*i,-24,.8,.3);i+=1
triste(n,1.1,-21,'nunca llega')
# 6 no pides mucho
m=pal('mucho');corte(cor('f'),.2,46);acorde(cor('f')+.1,m-cor('f')+.3,-26,(53,57,60,65),47,1800,'');pop(cor('f')+.27,-20,1.,'buenos dias');camp(m,79,-20,0,.8,'es poquito')
# 7 a quien no es
q=pal('a quien no es');corte(cor('g'),-.2,54,-21);pop(cor('g')+.2,-19,.9,'me quieres?');teclas(cor('g')+.4,6,-23,.12,'ella en su telefono');mal(q+.05,-17,'no es aqui');acorde(q,33.15-q,-18,(57,60,64,69,72),55,2700,'');lat(q+.1,-13)
redoble()
if __name__=='__main__':mezclar()
