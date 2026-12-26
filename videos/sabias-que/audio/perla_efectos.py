"""Efectos y mezcla de LA PERLA.  python perla_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
mar_=lambda a,b,g=-30,s0=0.,n='':amb('q_agua',a,b,g,60,5000,s0,n)
# 1 empieza con algo que lastima
q=pal('empieza');l=pal('que lastima');mar_(0,cor('b'),n='bajo el agua');golpe(0,-15,nombre='arranque');bur(.1,-20,.3,nombre='burbujas')
for i,m in enumerate((84,88,91)):camp(.9+.1*i,m,-22,0,.7,'perla' if i==0 else '')
sube(q-.15,.6,-22,300,1600,1,0,'se acerca');tono(q+.3,.8,180,130,-23,.4,'el bicho');pop(l,-18,.8,'aqui adentro')
# 2 no es arena, es un bicho
g=pal('un grano');b=pal('Es un bicho')-.12;m=pal('que se metió');corte(cor('b'),.2,6);mar_(cor('b'),b,-31,1.);A(B('q_piedritas',a=0,b=.4),cor('b')+.15,-22,0,small=-14,name='grano de arena');mal(g+.27,-19,'no es arena')
corte(b,-.2,8);mar_(b,cor('c'),-30,2.)
for i in range(6):glup(b+.12+.13*i,-22,.5-.1*i,1.2,'el bicho nada' if i==0 else '')
aire(m+.25,.5,-17,500,2400,.2,9,'se mete');clon(m+.42,-14,.8,0,'se cierra');A(B('q_boing',a=0,b=.4),m+.45,-22,.1,small=-15,name='auch')
# 3 no lo puede sacar, no tiene manos
n=pal('no lo puede');t_=pal('No tiene')-.12;corte(cor('c'),.2,14);mar_(cor('c'),cor('d'),-31)
i=0
while n+.55*i<t_-.2:A(tomar('q_globo',.1,.35,.8,200,5000,.03,.08),n+.55*i,-21,0,small=-14,name='hace fuerza' if i==0 else '');i+=1
corte(t_,-.2,16,-21);pop(t_+.02,-19,.8,'piensa en manos');mal(t_+.45,-19,'no tiene manos')
# 4 lo cubre: capas
c=pal('lo cubre');corte(cor('d'),.2,22);roce(c-.1,.8,-23,700,5000,0,21,'lo cubre');T_=[pal('Una capa'),pal('Y otra',0),pal('Y otra',1)];a=pal('Por años');corte(T_[0]-.12,0,24,-23);vacio(T_[0]-.12,cor('e'),-33,(45,52,57))
for i,t in enumerate(T_):glup(t+.02,-17,0,.7,'capa' if i==0 else '');camp(t+.05,72+4*i,-18,-.2+.2*i,.9)
for i in range(5):camp(a+(cor('e')-.15-a)*i/5,79+2*i,-22,-.3+.15*i,.6,'pasan los anos' if i==0 else '')
# 5 brilla
r=pal('brilla')-.12;corte(cor('e'),-.2,30,-22);sube(cor('e')+.1,r-cor('e')-.1,-21,200,2600,31,0,'crece');golpe(r,-12,nombre='brilla');acorde(r,1.4,-18,(64,68,71,76,83),31,4200,'perla')
for i,m in enumerate((88,95,100,95)):camp(r+.12+.12*i,m,-22,-.3+.2*i,.8)
# 6 se te metio alguien
a=pal('alguien');p=pal('que no pudiste');corte(cor('f'),.2,38);noche(cor('f'),cor('g'),-35,0,'noche');sube(a-.2,.5,-24,300,1300,2);lat(a+.1,-12,'latido')
i=0
while p+.5*i<cor('g')-.3:lat(p+.5*i,-14);i+=1
# 7 cada dia una capa
v=pal('que te levantaste');f=pal('fue una');corte(cor('g'),-.2,44)
for i in range(int((f-cor('g'))/.12)):tic(cor('g')+.1+.12*i,-23,1+.02*i)
A(B('q_tela',a=0,b=.5),v-.2,-20,-.2,small=-14,name='se levanta')
for i in range(4):glup(f+.02+.14*i,-19,0,.7+.05*i,'una capa' if i==0 else '');camp(f+.05+.14*i,72+4*i,-20,0,.8)
# 8 todavia no lo ves
corte(cor('h'),.2,52,-21);vacio(cor('h'),cor('i'),-31,(45,52,57),'espejo')
for i in range(2):camp(cor('h')+.5+.7*i,88,-25,.3,1.,'algo brilla' if i==0 else '')
# 9 brillando
b=pal('brillando');corte(cor('i'),-.2,58,-21);sube(cor('i')+.1,b-cor('i')-.1,-23,250,1800,59);acorde(b-.05,33.1-b,-18,(64,68,71,76,83),61,4200,'brillando');alegre(b,-20,'',(76,80,83,88));lat(b,-13)
redoble()
if __name__=='__main__':mezclar()
