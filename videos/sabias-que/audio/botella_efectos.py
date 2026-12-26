"""Efectos y mezcla de LA BOTELLA.  python botella_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
campo_=lambda a,b,g=-35,n='':amb('q_moscas',a,b,g,300,7000,0.,n)
# 1 se enamoro
k=pal('se enamoró');b=pal('de una botella');campo_(0,cor('b'),n='campo');golpe(0,-15,nombre='arranque');lat(k,-13,'latido');lat(k+.75,-14);amores(k+.05,5,-22,76,'se enamora');sube(b-.25,.5,-24,300,1400,1,0,'se ve la botella');vidrio(b+.15,-19,.8,1,.3,'vidrio')
# 2 cafe, brillaba, hembra gigante
c=pal('Era café')+.1;r=pal('Brillaba');h=pal('hembra');corte(cor('b'),.2,6);pop(c,-18,.9,'cafe');pop(r,-18,1.1)
for i,m in enumerate((88,91,95,100)):camp(r+.05+.09*i,m,-22,-.3+.2*i,.6,'brilla' if i==0 else '')
corte(pal('Parecía')-.12,-.2,8);golpe(h-.08,-15,nombre='gigante');acorde(h-.05,1.2,-22,(64,68,71,76),9,2800,'hembra gigante');pop(h-.02,-19,.7)
# 3 se sube y no se suelta
v=pal('al vidrio');n=pal('no se soltaba');q=pal('que quitar');s=pal('Los científicos')-.12;corte(cor('c'),.2,14)
for i in range(8):patita(cor('c')+.1+.08*i,-21,-.4+.07*i,i,'patas' if i==0 else '')
vidrio(cor('c')+.75,-17,.75,3,.1,'se pega al vidrio');lat(n,-14);amores(n+.1,3,-24)
corte(s,-.2,18);A(tomar('q_globo',.1,.6,1.,300,6000,.03,.1),q-.35,-20,0,small=-14,name='lo jalan');A(B('q_boing',a=0,b=.5),q+.15,-19,.1,small=-14,name='no se suelta')
# 4 hormigas
y=pal('Y él');corte(cor('d'),.2,24);amb('q_hormigas',cor('d'),cor('e'),-26,300,9000,0,'hormigas')
for i in range(int((cor('e')-cor('d'))/.12)):patita(cor('d')+.05+.12*i,-26,-.4+.03*i,i+20)
lat(y,-14,'y el ahi');lat(y+.8,-15)
# 5 nunca supo
u=pal('nunca supo');x=pal('que él');corte(cor('e'),-.2,30,-20);noche(cor('e'),cor('f'),-33,0,'atardece');pop(u-.08,-19,.7,'no piensa nada')
for i in range(3):camp(x-.05+.18*i,79-3*i,-23,.1,.4);crac(x+.32+.18*i,-24+i,i,'corazones que chocan' if i==0 else '')
# 6 tu tambien
s=pal('que solo');corte(cor('f'),.2,36);acorde(cor('f')+.1,s-cor('f')-.1,-27,(52,57,60,64),35,1500,'tu tambien')
for i,m in enumerate((86,91,95,98)):camp(s+.08*i,m,-22,.3-.15*i,.7,'solo brillaba' if i==0 else '')
# 7 le hablabas, la cuidabas, nada
a=pal('La cuidabas')-.12;o=pal('Y del otro')-.12;z=pal('nada');corte(cor('g'),-.2,42)
for i in range(3):pop(cor('g')+.12+.22*i,-18,1+.1*i,'le hablas' if i==0 else '')
corte(a,.2,44);lluvia(a,o+.05,[(a,0),(a+.12,1),(o-.1,1),(o+.05,0)],-25);corte(o,-.2,46,-21);vacio(o,cor('h'),-34);roce(z-.05,.4,-19,600,5000,0,48,'humo');vidrio(z+.02,-15,.7,5,.2,'era una botella');mal(z+.25,-23)
# 8 no estabas loco
corte(cor('h'),0,52,-23);acorde(cor('h')+.1,1.2,-25,(53,57,60,65),51,1800,'consuelo');A(B('q_goteo',a=0,b=.5),cor('h')+1.2,-24,-.2,small=-15,name='lagrima')
# 9 te puede querer
p=pal('te puede');l=pal('lo que brilla');corte(cor('i'),.2,58)
for i,m in enumerate((88,93,97)):camp(l+.09*i,m,-24,.3,.5,'brilla' if i==0 else '')
for i in range(8):patita(p-.45+.09*i,-22,-.6+.06*i,i+40,'llega otra' if i==0 else '')
alegre(p+.05,-19,'te puede querer',(67,71,76,79));lat(p+.1,-13,'latido')
redoble()
if __name__=='__main__':mezclar()
