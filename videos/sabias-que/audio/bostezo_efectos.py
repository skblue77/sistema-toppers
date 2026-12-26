"""Efectos y mezcla de EL BOSTEZO.  python bostezo_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
def boz(t,d=1.6,g=-17,p=0,k=1.,nm='',s=0):   # bostezo (hecho con codigo): toma aire y suelta la voz
    a=d*.42;A(barrido(a,[(0,500*k),(a,1900*k)],1.1,[(0,0),(a*.8,1),(a,0)],s),t,g-5,p,small=-13,name=nm)
    b=d-a;q=tt(b);u=q/b;f=k*np.interp(u,[0,.15,.5,1],[215,245,190,120])*(1+.012*np.sin(TAU*5*q));x=np.zeros(len(q));ph=TAU*np.cumsum(f)/SR
    for h in range(1,14):x+=np.sin(h*ph)/h**1.1
    y=.8*filt(x,500*k,1100*k)+.5*filt(x,120,480)+.10*filt(rng(s).standard_normal(len(q)),700,3500);A(norm(y)*env(b,[(0,0),(b*.15,1),(b*.5,.7),(b,0)]),t+a,g,p,small=-10,big=-16)
ola_=lambda t,p0=-.4,p1=.4,g=-22,n='':viaja(t,.6,g,520,820,p0,p1,n)
# 1 se pega mas entre los que se quieren
p=pal('se pega');q=pal('se quieren');noche(0,cor('b'),-36,0,'cuarto');golpe(0,-15,nombre='arranque');boz(.35,1.8,-15,-.3,1.,'el primer bostezo',2);ola_(p-.3,n='se pega');boz(p+.3,1.6,-17,.35,1.45,'ella también',3);acorde(q-.05,cor('b')-q,-20,(60,64,67,72),4,2700,'se quieren');lat(q+.05,-14);amores(q+.2,3,-22,79)
# 2 observaron un año entero; a quien se le pegaba
a=pal('un año');c=pal('Quién')-.12;k=pal('se le pegaba');corte(cor('b'),.2,8);amb('q_pajaros',cor('b'),c,-35,300,8000,.5,'en el parque');boz(cor('b')+.6,1.2,-21,.1,1.05,'',4)
for i in range(4):A(B('q_lapiz',a=.5*i,b=.5*i+.3),cor('b')+.25+.42*i,-21,-.3,small=-14,name='anotan' if i==0 else '')
hoja(a-.05,-16,.3,'pasan los meses');sube_num(a,a+.7,12,-23);corte(c,-.2,10);amb('q_tren',c,cor('c'),-33,60,1400,0,'en el metro')
for i in range(4):boz(c+.05+.42*i,1.15,-20,-.5+.33*i,(1.4,1.,1.5,.9)[i],'uno, otro y otro' if i==0 else '',10+i);ola_(c+.5+.42*i,-.4+.3*i,-.1+.3*i,-24)
# 3 extraño poco, amigo mas, familia todavia mas
d=pal('Con un amigo')-.12;f=pal('Con tu familia')-.12
for t0,j,w,m in((cor('c'),0,'poco',72),(d,1,'más',76),(f,2,'todavía más',79)):
    s_=pal(('poco','más','todavía más')[j],1 if j==1 else 0);corte(t0,.2*(-1)**j,18+j);boz(t0+.05,1.1,-21+1.5*j,.2,(1.,.95,1.3)[j],'',20+j);sube(s_-.35,.45,-23+j,300,900+500*j,23+j);camp(s_,m,-19,.1,.9,w)
acorde(pal('todavía más'),cor('d')-pal('todavía más'),-20,(60,64,67,72,76),24,3000,'familia');amores(pal('todavía más')+.15,3,-23)
# 4 a lo mejor ya bostezaste
y=pal('ya bostezaste');o=pal('de oírme');corte(cor('d'),0,28,-23);noche(cor('d'),cor('e'),-35,1,'noche');boz(y-.4,2.4,-15,0,.95,'bosteza hacia ti',29);pop(y+.7,-18,1.,'¿tú también?');lat(o,-16)
# 5 antes se le pegaba todo
r=pal('Tu risa')-.12;u=pal('Tu sueño')-.12;v=pal('Tus canciones')-.12;corte(cor('e'),-.2,38);acorde(cor('e')+.1,r-cor('e')-.1,-22,(60,64,67,71),39,2600,'antes');amores(cor('e')+.3,4,-23,76);corte(r,.2,40,-20);A(B('q_risa',a=0,b=1.3),r+.12,-17,.35,small=-12,name='tu risa');A(tomar('q_risa',0,1.1,.68),r+.02,-20,-.35,small=-12)
corte(u,-.2,42,-22);A(B('q_respira',a=0,b=1.1),u+.1,-18,-.3,small=-14,name='tu sueño');A(B('q_respira',a=1.5,b=2.5),u+.45,-20,.3,small=-14);acorde(u+.1,max(.5,v-u),-24,(53,57,60,64),43,1700,'');corte(v,.2,44,-20)
for i,m in enumerate((72,76,79,76,81,79,84)):camp(v+.12+.14*i,m,-19,-.3 if i<3 else .3,.5,'tus canciones' if i==0 else '')
# 6 el dia que ya no se le pega nada
z=pal('se le pega nada');corte(cor('f'),0,48,-23);A(tomar('q_risa',0,1.,.68),cor('f')+.15,-20,-.3,small=-12,name='te ríes solo');teclas(cor('f')+.6,6,-24,.16,'está en su teléfono');tono(z+.05,1.,330,170,-21,.4,'nada');mal(z+.5,-22)
# 7 ya se fue, aunque siga ahi sentado
x=pal('Aunque')-.12;w=pal('sentado');vacio(cor('g'),33.2,-30,(38,45,50),'ya se fue');triste(cor('g')+.15,1.2,-19);pasos(cor('g')+.2,x+.2,.36,-22,.3,.8,'se va',56);corte(x,0,58,-26);boz(x+.15,1.5,-18,-.25,1.,'bostezas tú solo',59);golpe(w,-15);lat(w+.25,-14);triste(w+.4,.9,-22)
redoble()
if __name__=='__main__':mezclar()
