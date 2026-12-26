"""Efectos y mezcla de LA RATA.  python rata_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
lab_=lambda a,b,g=-35,s0=0.,n='':amb('q_control',a,b,g,150,5000,s0,n)
def chi(t,g=-19,p=0,n='',k=1.,trist=0):   # chillidito de raton (hecho con codigo)
    for i,(d0,d) in enumerate(((0,.07),(.10,.06),(.18,.08))[:2 if trist else 3]):
        q=tt(d);f=k*(1900+260*i)*(1+(-.25 if trist else .3)*q/d);A(np.sin(TAU*np.cumsum(f)/SR)*env(d,[(0,0),(.01,1),(d*.6,.8),(d,0)]),t+d0,g-1.5*i,p,small=-15,name=n if i==0 else '')
def puerta(t,g=-14,p=.3,n='abre la jaula'):A(modal([830,1460,2350,3180],[.05,.04,.03,.02],[1,.7,.5,.3],.3,1.5,2),t,g-3,p,small=-13);tono(t+.03,.3,620,1150,g-8,.5,'',p);clon(t+.3,g,1.5,p,n)
patas=lambda a,b,g=-22,p0=-.4,p1=.2,s=0,n='':[patita(a+.085*i,g,p0+(p1-p0)*i*.085/max(.1,b-a),i+s,n if i==0 else '') for i in range(int((b-a)/.085))]
# 1 abre una jaula para sacar a su amiga
a=pal('abre');q=pal('para sacar');lab_(0,cor('b'),n='laboratorio');golpe(0,-15,nombre='arranque');chi(.25,-18,-.3,'la rata');patas(.4,a,-22,-.4,.1);puerta(a,-13);chi(q+.1,-18,.3,'sale su amiga',1.15);patas(q,q+.5,-22,.5,.1,9);amores(q+.4,5,-22,76)
# 2 nadie le enseno; dias; aprendio
d=pal('Tardó')-.12;p=pal('pero aprendió')-.12;b=pal('abrir la puerta');corte(cor('b'),.2,8);lab_(cor('b'),cor('c'),-36,1.)
for i in range(3):pop(cor('b')+.15+.15*i,-20,.9+.15*i,'no sabe como' if i==0 else '')
chi(cor('b')+.8,-22,.4,'',.9,1);corte(d,-.2,10,-22);sube_num(d+.05,p-.15,7,-21,'7 dias')
for i in range(5):A(modal([900,1700,2600],[.03,.02,.02],[1,.6,.4],.2,1.2,i),d+.15+.22*i,-22,.3,small=-15,name='lo intenta' if i==0 else '')
corte(p,0,12,-23);camp(p+.07,84,-18,0,.9,'idea');puerta(b,-12);acorde(b+.1,cor('c')-b,-20,(60,64,67,72),13,3000,'aprendio');chi(b+.4,-18,.3,'',1.15)
# 3 si habia un peluche
u=pal('peluche');n=pal('no la abría');corte(cor('c'),.2,18);lab_(cor('c'),cor('d'),-36,2.);A(B('q_boing',a=0,b=.4),u-.02,-20,.3,small=-14,name='peluche');mal(n+.15,-19,'no la abria');patas(n,n+.5,-23,0,-.5,30,'se va')
# 4 dos jaulas
k=pal('En una')-.12;o=pal('En la otra');corte(cor('d'),-.2,24);lab_(cor('d'),cor('e'),-36,.5)
for i in range(2):clon(cor('d')+.17+.25*i,-15,1.2+.2*i,-.4+.8*i,'dos jaulas' if i==0 else '')
corte(k,.2,26);chi(k+.4,-19,-.4,'su amiga',1.1,1);viaja(o-.1,.35,-22,500,1300,-.4,.5);camp(o+.27,81,-20,.4,.8,'chocolate')
# 5 abrio las dos; le dejo chocolate
s=pal('las dos');h=pal('y le dejó')-.12;y=pal('a ella');corte(cor('e'),.2,34);lab_(cor('e'),cor('f'),-36,1.);puerta(cor('e')+.1,-13,-.4,'una');patas(s-.4,s,-22,-.3,.3,40);puerta(s,-13,.4,'y la otra');corte(h,-.2,36,-20);chi(h+.2,-18,-.3);A(B('q_mordida',a=0,b=.4),y+.15,-20,.3,small=-15,name='come');acorde(h+.2,cor('f')-h-.2,-20,(60,64,67,71,74),37,2900,'comparten');amores(y,6,-21,79)
# 6 se comio el chocolate
e=pal('encerrado');z=pal('y se comió')-.12;corte(cor('f'),.2,44);vacio(cor('f'),cor('g'),-33,(41,48,53),'encerrado');clon(e-.05,-14,.6,-.2,'reja');triste(e+.05,.9,-23);corte(z,0,46,-23)
for i in range(4):A(B('q_mordida',a=0,b=.35),z+.25+.36*i,-15-i*.5,.3,small=-13,name='se lo come' if i==0 else '')
# 7 con quien te abre la puerta
w=pal('con quien te')-.12;x=pal('abre la puerta');corte(cor('g'),-.2,52,-22);vacio(cor('g'),x,-33,(45,52,57));lat(cor('g')+.3,-16);corte(w,0,54,-24);puerta(x-.05,-11,.2,'te abre la puerta');acorde(x+.05,33.15-x,-16,(60,64,67,72,76),55,3700,'');alegre(x+.1,-18);amores(x+.3,5,-21,79)
redoble()
if __name__=='__main__':mezclar()
