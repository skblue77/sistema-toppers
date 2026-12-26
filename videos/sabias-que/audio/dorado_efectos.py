"""Efectos y mezcla de EL PEZ DORADO.  python dorado_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
pec=lambda a,b,g=-30,s0=0.,n='':amb('q_burbujas',a,b,g,120,3200,s0,n)   # pecera
def nada(t,g=-20,p=0,k=1.,n='',s=0):A(barrido(.3,[(0,260*k),(.18,900*k),(.3,350*k)],.8,[(0,0),(.12,1),(.3,0)],s),t,g,p,small=-12,name=n)
# 1 es mentira que olvida en 3 segundos
m=pal('es mentira');o=pal('olvida');pec(0,cor('b'),n='la pecera');golpe(0,-15,nombre='arranque');nada(.3,-18,-.2,1.,'nada',2);mal(m+.02,-16,'mentira');pop(m,-17,.8)
for i in range(3):tic(o+.05+.42*i,-17,1+.08*i,.3);pop(o+.05+.42*i,-22,.8+.12*i,'uno dos tres' if i==0 else '')
roce(o+1.25,.18,-14,700,5000,.3,4,'tachado');golpe(o+1.27,-15)
# 2 que palanca le daba comida; se la aprendio
p=pal('qué palanca');c=pal('le daba comida');y=pal('y se la')-.12;corte(cor('b'),.2,8);pec(cor('b'),cor('c'),-31,3.);pop(cor('b')+.25,-19,.8,'cuál?');nada(p,-18,0,1.,'nada',9);clon(c-.05,-14,1.2,.3,'empuja la palanca')
for i in range(6):A(B('q_piedritas',a=0,b=.12),c+.2+.09*i,-22,.1*(-1)**i,small=-15,name='cae la comida' if i==0 else '')
bur(c+.4,-21,.1);corte(y,.2,10);clon(y+.15,-16,1.3,.3);camp(y+.42,84,-17,.1,1.,'se la aprendió');alegre(y+.45,-19)
# 3 semanas, meses, otros peces
w=pal('por semanas');h=pal('Por meses');f=pal('Hasta de')-.12;corte(cor('c'),-.2,18);pec(cor('c'),cor('d'),-32,6.);pop(cor('c')+.2,-20,1.,'la palanca');hoja(w-.05,-15,.2,'calendario')
for i in range(12):tic(w+.12+.07*i,-23,1+.02*i,.3)
hoja(h-.05,-14,.2,'pasa el mes');sube_num(h+.05,f-.05,18,-23,'los días');corte(f,.2,20);nada(f+.1,-19,-.4,1.,'',21);nada(f+.2,-19,.4,1.15,'',22);pop(f+.7,-17,1.1,'¡eres tú!');amores(f+.75,4,-22,79)
# 4 da vueltas y no dice nada; todos creen
v=pal('da vueltas');n=pal('y no dice');t_=pal('todos creen')-.12;q=pal('que ya olvidó');corte(cor('d'),0,28,-22);pec(cor('d'),cor('e'),-31,9.)
for i in range(4):nada(v+.55*i,-20-i*.6,.6*(-1)**i,.8,'da vueltas' if i==0 else '',29+i)
for i in range(3):A(B('q_burbujas',a=2+.3*i,b=2.2+.3*i),n+.3*i,-21,-.2+.2*i,small=-14,name='no dice nada' if i==0 else '')
corte(t_,.2,34);pop(t_+.27,-19,.8,'ya se le olvidó');pop(q+.05,-19,.95,'ni se acuerda');triste(q+.35,.9,-23)
# 5 ya lo supere; dando vueltas
s=pal('ya lo superé');a=pal('Y también')-.12;d=pal('dando vueltas');corte(cor('e'),-.2,38);amb('q_pajaros',cor('e'),a,-35,300,8000,1.,'de día');pop(s-.05,-16,1.,'ya lo superé');alegre(s,-21);corte(a,0,40,-22);pec(a,cor('f'),-29,12.,'adentro de la pecera');pasos(a+.1,cor('f')-.1,.27,-20,-.5,.5,'camina en círculo',41);tono(d,.8,400,260,-23,.3,'mareo');pop(a+.27,-21,1.1,'ella');u=pal('su perfil');pop(u-.05,-17,1.,'su perfil')
for i in range(5):tic(u+.2+.2*i,-20,1.2)
# 6 nadie olvida en 3 segundos
k=pal('en 3 segundos',1);corte(cor('f'),.2,48,-21);vacio(cor('f'),cor('g'),-33,(41,48,53),'')
for i in range(3):tic(cor('f')+.2+(k+.75-cor('f')-.2)*i/3,-17,1+.08*i,.1)
lat(cor('f')+.4,-15);lat(cor('f')+1.25,-15);camp(k+.78,76,-18,.2,1.2,'sigue ahí');triste(k+.9,.8,-24)
# 7 aprendiste a nadar en silencio
x=pal('a nadar');z=pal('en silencio');corte(cor('g'),0,56,-24);amb('q_agua',cor('g'),33.25,-30,50,1400,2.,'bajo el agua');nada(x-.1,-18,-.2,.7,'nada',57);nada(x+.4,-20,.1,.7,'',58);bur(cor('g')+.3,-20,.3);sube(z-.5,.5,-24,900,200,59);acorde(z-.1,33.2-z,-19,(45,52,57,60,64),60,1600,'en silencio');bur(z+.3,-22,-.2);lat(z+.35,-14)
redoble()
if __name__=='__main__':mezclar()
