"""Efectos y mezcla de LA ORUGA.  python oruga_efectos.py carpeta_con_musica_y_voz salida"""
from tanda4 import *
def noche(a,b,g=-34,n=''):grillos(a,b,[(a,0),(a+.2,1),(b-.2,1),(b,0)],g,0,n)
ala=lambda t,g=-22,p=0,n='':A(B('q_polilla',a=0,b=.6),t,g,p,small=-14,name=n)
bur=lambda t,g=-21,p=0,n='':A(B('q_burbujas',a=.1,b=.8),t,g,p,small=-14,name=n)
# 1
r=pal('recuerda');noche(0,cor('b'),n='noche');golpe(0,-15,nombre='arranque');ala(.1,-20,0,'alas');ala(.9,-22);camp(r,76,-21,.1,.8,'el recuerdo');pop(r+.02,-21,.9)
# 2 leccion y huida
h=pal('a huir')-.14;corte(cor('b'),.2,6)
A(B('q_lapiz',a=.1,b=.9),cor('b')+.15,-24,-.3,small=-14,name='pizarra')
for i in range(7):patita(cor('b')+.4+.22*i,-27,-.3+.08*i,i,'oruguitas' if i==0 else '')
corte(h,-.2,10);A(B('q_corcho'),h+.1,-20,-.3,small=-14,name='frasco');bur(h+.2,-22,-.3,'el olor');mal(h+.5,-20,'puaj')
for i in range(int((cor('c')-h-.4)/.09)):patita(h+.4+.09*i,-23,min(.7,.05*i),i+20)
# 3 capullo
e=pal('en su');y=pal('Y casi todo')-.12;corte(cor('c'),.2,18);noche(cor('c'),cor('d'),-37);A(B('q_tela'),cor('c')+.15,-20,0,small=-14,name='se envuelve');roce(cor('c')+.6,.4,-24,900,4500,0,20);pop(e+.02,-18,.7,'capullo')
corte(y,0,22,-23);A(barrido(cor('d')-y-.05,[(0,200),(cor('d')-y-.05,1500)],1.,[(0,0),((cor('d')-y)*.8,1),(cor('d')-y-.05,0)],23),y,-23,name='se transforma')
for i in range(5):bur(y+.2+.33*i,-26,(-1)**i*.3)
# 4 alas, ojos, vida
a=pal('con alas');o=pal('Con otros')-.12;v=pal('Con otra')-.12;crac(a-.2,-17,2,'se abre');acorde(a-.1,1.1,-20,(60,64,67,72,76),25,3000,'alas');ala(a+.05,-18);ala(a+.5,-19);corte(o,.2,28);camp(o+.1,83,-23,0,.6,'ojos nuevos');camp(o+.22,88,-25,.1,.6);corte(v,-.2,30);viaja(v,cor('e')-v,-25,400,1600,-.6,.6,'vuela')
for i in range(3):ala(v+.1+.35*i,-20,-.4+.3*i)
# 5 el mismo olor
q=pal('el mismo');m=pal('y la mayoría')+.15;corte(cor('e'),.2,34)
for i in range(4):ala(cor('e')+.1+.4*i,-25,-.5+.33*i)
bur(q-.3,-21,0,'el mismo olor');mal(q+.2,-23);viaja(m,.9,-19,600,2400,0,.6,'huyen')
for i in range(6):ala(m+.03+.08*i,-19-i*.5,-.7+.28*i)
# 6 cambiaste
c=pal('Otro corte')-.12;d=pal('Otra ciudad')-.12;corte(cor('f'),-.2,42);let(cor('f')+.2,-22,'espejo');corte(c,.2,44)
for i in range(3):
    for j in(0,.07):A(modal(np.array([2900,4700,7300]),[.02,.013,.008],[1,.6,.4],.10,.6,int(700+i*7+j*100)),c+.12+.24*i+j,-21,.4,small=-14,name='tijeras' if i+j==0 else '')
corte(d,-.2,46);cama('q_ciudad',d,cor('g')+.2,[(d,0),(d+.1,1),(cor('g')-.1,.8),(cor('g')+.2,.6)],-27,120,6000,0,'ciudad')
for i in range(int((cor('g')-d)/.39)):pasito(d+.1+.39*i,-22,-.1+.1*i,i)
# 7 su perfume
p=pal('con su');corte(cor('g'),.2,50);cama('q_ciudad',cor('g'),cor('h'),[(cor('g'),.7),(p-.3,.6),(p+.3,.12),(cor('h'),0)],-28,120,6000,2.)
for i in range(5):pasito(pal('pasa alguien')-.3+.39*i,-20,-.6+.3*i,i+9,'ella pasa' if i==0 else '')
acorde(p-.1,1.4,-22,(57,60,64,69,72),51,2600,'su perfume');lat(p+.35,-14,'latido')
# 8 sanado
s=pal('no hayas');corte(cor('h'),0,56,-22);lat(cor('h')+.2,-16);camp(s+.35,79,-19,0,.8,'sanado')
# 9 con alas
r=pal('la recuerdas');a=pal('pero con');corte(cor('i'),.2,60,-21);camp(r-.05,76,-22,.3,.8);acorde(a-.05,33.1-a,-19,(60,64,67,72,76,79),61,3400,'con alas');ala(a,-18);ala(a+.4,-18);viaja(a,.9,-24,400,1700,0,0)
redoble()
if __name__=='__main__':mezclar()
