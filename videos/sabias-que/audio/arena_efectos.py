"""Efectos y mezcla de LAS ARENAS MOVEDIZAS.  python arena_efectos.py carpeta_con_musica_y_voz salida"""
from tanda4 import *
def selva(a,b,g=-35,s0=0.,n=''):cama('q_selva',a,b,[(a,0),(a+.2,1),(b-.2,1),(b,0)],g,300,8000,s0,n)
lodo=lambda t,g=-18,p=0,k=1.,n='':(A(B('q_charco',a=0,b=.6),t,g,p,small=-14,name=n),glup(t+.05,g-2,p,.7*k))
# 1
n=pal('nunca');selva(0,cor('b'),n='selva');golpe(0,-15,nombre='arranque')
for i in range(int((n-.2)/.42)):lodo(.15+.42*i,-20,(-1)**i*.2,1-.03*i,'se hunde' if i==0 else '')
tono(.3,n-.4,330,150,-24,.3);pop(n+.15,-17,1.2,'eh?')
# 2
f=pal('flota');q=pal('Te quedas')-.12;k=pal('a la cintura');corte(cor('b'),.2,8);A(B('q_burbujas'),cor('b')+.15,-22,0,small=-14,name='flota');sube(f-.1,.5,-22,400,1700,9);camp(f,79,-21,0,.6);lodo(k-.1,-19,0,.9,'hasta la cintura');let(k,-18)
# 3 se desespera
d=pal('te desesperas');b=pal('bajas');corte(cor('c'),-.2,16);selva(cor('c'),cor('d'),-36,1.)
i=0
while d+.17*i<cor('d')-.1:lodo(d+.17*i,-19,(-1)**i*.35,1.1-.02*i,'chapotea' if i==0 else '');i+=1
cama('q_jadeo',d,cor('d'),[(d,0),(d+.1,1),(cor('d')-.1,1),(cor('d'),0)],-23,250,7000,.2,'desesperado');tono(b,.9,300,120,-20,.3,'baja')
# 4 lo jalan
l=pal('te lastiman')-.05;corte(cor('d'),.2,24)
for i in range(3):A(B('q_puerta',a=0,b=.5),cor('d')+.25+.75*i,-25,.2,small=-14,name='la cuerda' if i==0 else '') if cor('d')+.25+.75*i<l-.2 else None
golpe(l,-12,nombre='ay');crac(l+.02,-19,3)
# 5 despacio
m=pal('Moviendo');corte(cor('e'),0,32,-22);acorde(cor('e')+.05,cor('f')-cor('e')-.1,-25,(55,59,62,67),33,1900,'despacio')
i=0
while m+.42*i<cor('f')-.3:A(B('q_burbujas',a=.1,b=.8),m+.42*i,-20,(-1)**i*.25,small=-14,name='entra agua' if i==0 else '');i+=1
# 6 con ella
c1=pal('Llamabas')-.12;c2=pal('Rogabas')-.12;c3=pal('Explicabas')-.12;corte(cor('f'),-.2,38);selva(cor('f'),cor('g'),-38,2.);lodo(ini('f')+.3,-21);corte(c1,.2,40)
for i in range(2):A(norm(np.sin(TAU*425*tt(.28)))*env(.28,[(0,0),(.02,1),(.25,1),(.28,0)]),c1+.12+.42*i,-24,.2,small=-14,name='llamando' if i==0 else '')
corte(c2,-.2,42);tono(c2+.1,.6,392,294,-24,.3,'por favor');corte(c3,.2,44)
for i in range(9):A(tomar('q_control',.0,.06,1.3,900,9000,.002,.02),c3+.08+.10*i,-21,.1*(-1)**i,small=-15,name='escribe y escribe' if i==0 else '')
# 7 mas hondo
a=ini('g');lodo(a,-17,0,.8);lodo(a+.5,-17,0,.7);lodo(a+1.,-17,0,.6);tono(a,1.3,260,75,-19,.3,'mas hondo');lat(fin('g')-.2,-14,'latido')
# 8 respira
r=pal('Respira');acorde(cor('h')+.2,cor('i')-cor('h')-.1,-24,(57,60,64,69),53,2000,'calma');A(tomar('q_respira',.8,1.35,.8,200,7000,.05,.1),r-.05,-15,0,small=-18,name='respira');A(tomar('q_respira',2.75,3.35,.8,200,7000,.05,.12),r+.7,-18,0,small=-18)
# 9 sale
p=pal('Una pierna');q=pal('y luego');z=pal('De aquí')-.12;corte(cor('i'),.2,60,-21);lodo(p+.05,-17,-.2,1.2,'una pierna');camp(p+.25,76,-20,-.2,.6);lodo(q+.05,-17,.2,1.3,'la otra');camp(q+.25,79,-20,.2,.6);corte(z,0,62,-23);acorde(z,33.1-z,-19,(60,64,67,72,76),63,3200,'salio')
for i in range(4):pasito(z+.12+.38*i,-19-i,0,i,'camina' if i==0 else '')
redoble()
if __name__=='__main__':mezclar()
