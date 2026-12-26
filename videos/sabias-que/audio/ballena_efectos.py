"""Efectos y mezcla de LA BALLENA.  python ballena_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
mar_=lambda a,b,g=-30,s0=0.,n='':amb('q_agua',a,b,g,60,5000,s0,n)
def canto(t,d,m,g,n='',grave=0,pan=0):   # canto de ballena hecho con codigo: nota que se desliza y tiembla
    q=tt(d);f=nota(m)*(1+.05*np.sin(TAU*.55*q/d*2))*(1+.018*np.sin(TAU*5.2*q))*np.interp(q,[0,d*.3,d*.7,d],[.92,1.06,1.0,.86]);p=TAU*np.cumsum(f)/SR
    y=np.sin(p)+.35*np.sin(2*p)+.12*np.sin(3*p)
    if grave:y=y*(1+.5*np.sin(TAU*11*q))+.5*np.sin(p*.5)
    A(norm(y)*env(d,[(0,0),(d*.2,1),(d*.75,.9),(d,0)]),t,g,pan,small=-8,big=-9,name=n)
# 1 canta como ninguna otra
q=pal('que canta');n=pal('como ninguna');mar_(0,cor('b'),n='bajo el agua');golpe(0,-15,nombre='arranque');bur(.2,-22,.2);canto(q-.05,1.0,69,-17,'ella canta');canto(n+.25,1.0,74,-18,pan=.1);pop(n,-20,1.)
# 2 grave / agudo
g=pal('cantan muy');e=pal('Ella')-.12;a=pal('mucho más');corte(cor('b'),.2,6);mar_(cor('b'),cor('c'),-31,1.);canto(g-.05,min(1.3,e-g),40,-12,'las demas: grave',1,-.3);canto(g+.2,min(1.1,max(.5,e-g-.2)),43,-15,'',1,.3);corte(e,-.2,8);canto(a-.1,1.2,76,-16,'ella: agudo',0,.1)
# 3 doce anos una sola voz
d=pal('por doce');s=pal('una sola voz');corte(cor('c'),.2,14,-20);amb('q_control',cor('c'),cor('d'),-34,200,6000,0,'aparatos');sube_num(cor('c')+.12,d+.7,12,-22,'12 anos')
t=d+.95
canto(t,min(1.,s-t+.2),74,-21,'en el aparato')if s-t>.3 else None
canto(s,1.0,74,-19,'una sola voz');pip(s-.02,-22)
# 4 la mas sola del mundo
m=pal('más sola');corte(cor('d'),-.2,22,-22);hoja(cor('d')+.05,-15,0,'periodico');A(B('q_firma',a=0,b=.5),cor('d')+.35,-26,.2,small=-15);golpe(m,-14,nombre='mas sola');acorde(m,1.3,-22,(52,55,59,64),22,1500,'triste')
# 5 el resto; si la oyen
r=pal('cuenta el resto');o=pal('Las otras')-.12;y=pal('sí la oyen');corte(cor('e'),0,30,-24);hoja(r-.2,-13,0,'da la vuelta a la pagina');corte(o,.2,32);mar_(o,cor('f'),-30,.5);canto(o+.1,1.1,74,-17,'ella canta',0,-.4)
for i in range(4):camp(y-.03+.07*i,(76,79,83,88)[i],-20,.1+.2*i,.6,'si la oyen' if i==0 else '')
canto(y+.25,1.1,45,-15,'le contestan',1,.4)
# 6 nunca estuvo rota
v=pal('Nunca estuvo');c=pal('Solo canta');corte(cor('f'),-.2,38);mar_(cor('f'),cor('g'),-31,1.5);pop(v+.1,-19,.7,'rota');roce(v+.55,.2,-18,1500,7000,0,39,'tachado');canto(c,1.2,74,-16,'canta diferente');alegre(c+.1,-21,'',(71,76,79,83))
# 7 demasiado intenso
x=pal('eres demasiado');corte(cor('g'),.2,46);acorde(cor('g')+.1,1.5,-27,(45,52,57,60),47,1300,'te dijeron');pop(x-.03,-18,.7,'demasiado intenso');mal(x+.1,-23);pop(x+.56,-19,.6,'bajale');tono(x+.6,.8,300,180,-24,.3)
# 8 no bajes la voz
b=pal('No bajes');corte(cor('h'),-.2,52);tono(b+.15,.55,260,780,-18,.35,'sube el volumen');acorde(b+.55,1.,-18,(64,68,71,76),53,3600,'no bajes la voz');golpe(b+.6,-15)
# 9 alguien te oye
y=pal('ya te está');corte(cor('i'),.2,58);noche(cor('i'),33.2,-33,0,'noche');canto(cor('i')+.35,.9,69,-21,'tu voz viaja',0,-.3);camp(y-.05,79,-19,.4,.9,'alguien te oye');camp(y+.1,84,-19,.4,.9);acorde(y,33.15-y,-18,(60,64,67,72,76),59,3400,'');lat(y+.1,-13,'latido')
redoble()
if __name__=='__main__':mezclar()
