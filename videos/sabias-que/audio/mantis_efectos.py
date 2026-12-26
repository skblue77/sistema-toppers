"""Efectos y mezcla de LA MANTIS.  python mantis_efectos.py carpeta_con_musica_y_voz salida"""
from tanda8 import *
pasto=lambda a,b,g=-34,s=0,n='':noche(a,b,g,s,n)
muerde=lambda t,g=-15,p=0,n='':A(B('q_mordida',a=0,b=.45),t,g,p,small=-12,name=n)
def pun(t,g=-22,p=0,n='',s=0):A(modal(np.array([900,1500]),[.02,.012],[1,.5],.06,.5,s),t,g,p,small=-13,name=n)   # patita de puntillas
# 1 no siempre se come a su pareja
s=pal('no siempre');c=pal('se come');pasto(0,cor('b'),-33,0,'el pasto');golpe(0,-15,nombre='arranque');tono(.35,.6,140,110,-19,.6,'la mantis');mal(s+.05,-18,'no siempre');muerde(c+.1,-14,.2,'ñam');pop(c+.55,-19,.8)
# 2 todos creen que siempre pasa; una de cada cuatro
t_=pal('Todos creen');u=pal('Pero es como')-.12;q=pal('una de cada');corte(cor('b'),.2,8)
for i in range(4):pop(t_+.15+.18*i,-19,.85+.07*i,'todos creen' if i==0 else '')
corte(u,.2,10)
for i in range(4):hoja(u+.2+.16*i,-17,-.3+.2*i,'cuatro cartas' if i==0 else '')
golpe(q,-14);muerde(q+.1,-16,-.3,'una');alegre(q+.5,-20,'las otras tres no')
# 3 el lo sabe, se acerca despacito
l=pal('él lo sabe');d=pal('despacito');v=pal('A veces')-.12;h=pal('más de una');corte(cor('c'),-.2,18,-22);pasto(cor('c'),cor('d'),-35,3);glup(l+.1,-17,-.2,1.,'traga saliva');lat(l+.45,-15)
for i in range(6):pun(d-.35+.3*i,-19,-.4+.08*i,'de puntillas' if i==0 else '',19+i)
corte(v,.2,20,-23)
for i in range(int((cor('d')-v-.2)/.22)):tic(v+.15+.22*i,-19,1+.12*(i%2),.3*(-1)**i)
camp(h+.2,76,-18,0,1.2,'más de una hora')
# 4 va con miedo, pero va
m=pal('con miedo');p=pal('Pero va')-.12;corte(cor('d'),.2,28,-22);pasto(cor('d'),cor('e'),-35,5)
for i in range(7):pun(m-.05+.07*i,-20,-.1+.05*(-1)**i,'tiembla' if i==0 else '',29+i)
lat(m+.2,-14);corte(p,-.2,30,-19);pasos(p+.1,cor('e')-.1,.2,-16,-.3,.3,'pero va',31);acorde(p+.15,cor('e')-p-.2,-20,(60,64,67,72),32,3000)
# 5 a ti ya te toco esa vez; te comieron vivo
e=pal('esa vez');k=pal('Te comieron')-.12;corte(cor('e'),0,38,-22);vacio(cor('e'),cor('f'),-34);hoja(e-.1,-16,0,'tu carta');mal(e+.15,-20);corte(k,.2,40,-20);golpe(k+.2,-13);muerde(k+.2,-13,-.1,'te comieron');muerde(k+.6,-15,.2);triste(k+1.,.7,-22)
# 6 crees que siempre va a ser asi; pero fue una vez
y=pal('crees que');f=pal('Pero fue')-.12;x=pal('No todas');corte(cor('f'),.2,48,-22)
for i in range(5):pop(y+.1+.2*i,-19,.75+.03*i,'siempre, siempre' if i==0 else '')
tono(y+.5,.7,200,130,-22,.5);corte(f,-.2,50,-20)
for i in range(4):hoja(f+.25+.13*i,-17,-.3+.2*i,'se voltean' if i==0 else '')
golpe(x,-14);alegre(x,-17,'no todas');acorde(x,cor('g')-x,-19,(60,64,67,72,76),51,3400)
# 7 a tu amigo, el que ya no se quiere enamorar
n=pal('a tu amigo');z=pal('el que ya')-.12;o=pal('enamorar');corte(cor('g'),0,56,-22);envia(cor('g')+.35,n+.4);corte(z,.2,58,-22);clon(z+.35,-17,1.3,0,'se cierra');lat(o-.1,-15);amores(o+.1,5,-20,79,'enamorar')
redoble()
if __name__=='__main__':mezclar()
