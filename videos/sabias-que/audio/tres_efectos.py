"""Efectos y mezcla de EL PULPO DE TRES CORAZONES.  python tres_efectos.py carpeta_con_musica_y_voz salida"""
from tanda18 import *
C=lambda k:cor(k)
# 1 tres corazones, y uno se le para cuando nada
q=pal('tres corazones…')-.12;a=pal('y uno se le para')-.12;golpe(0,-15,nombre='arranque');fondo_mar(0,C('b'),-26,1,'el mar');bur(.2,-16,-.3,.1,.8,'burbujas');[lat(q+.15+.18*i,-11,'tres corazones' if i==0 else '') for i in range(3)];alegre(q+.6,-17);corte(a,.2,4,-20);viaja(a+.05,max(.6,C('b')-a-.2),-16,300,1400,-.5,.6,'nada');mal(a+.3,-13,'uno se para');triste(a+.8,.8,-20)
# 2 el que lleva la sangre a todo el cuerpo
b=pal('le lleva la sangre')-.12;corte(C('b'),.2,8,-21);latidos(C('b')+.05,C('c'),.72,-8,'bombea');sube(b,.7,-17,260,1500,9,0,'la sangre');[bolita(b+.1+.12*i,-18,.8+.05*i,.6*(-1)**i) for i in range(10)]
# 3 se cansa rapido; prefiere ir caminando
d=pal('casi siempre')-.12;corte(C('c'),.2,14,-21);fondo_mar(C('c'),C('d'),-28,2);respi(C('c')+.15,-12,0,.6,'uf');respi(C('c')+.85,-14,0,.6);gotas(C('c')+.5,3,-17,.2,.25);corte(d,-.2,16,-20);n=max(5,int((C('d')-d-.2)/.17));[jalea(d+.08+.17*i,-16-(i%2),-.5+i/n,'camina' if i==0 else '',1.25+.15*(i%2)) for i in range(n)];silbido(d+.3,-19,.2,'contento')
# 4 no es flojera: cuida su corazon
e=pal('cuidando')-.25;corte(C('d'),.2,20,-21);pop(C('d')+.12,-15,.7,'flojo');mal(C('d')+.5,-13,'¡no!');golpe(C('d')+.5,-12);corte(e,-.2,22,-21);abrazo(e+.05,-15);latidos(e+.15,C('e'),.75,-10,'lo cuida');acorde(e+.1,max(.9,C('e')-e-.15),-16,(60,64,67,71),23,2600)
# 5 tu tambien andas corriendo
k1=pal('El trabajo.')-.1;k2=pal('La escuela.')-.1;k3=pal('Los pendientes.')-.1;corte(C('e'),.2,34,-20);corredores(C('e')+.02,C('f')-.05,-16,'corre',-.2,.2,.21);respi(C('e')+.4,-16,0,.4);respi(C('e')+.9,-17,0,.4)
for i,t in enumerate((k1,k2,k3)):corte(t,.2*(-1)**i,36+i,-20);golpe(t+.08,-11+.8*i,nombre='le cae otra' if i==0 else '');madera(t+.1,-13,0,.8-.1*i,'',i)
tictac(k3+.15,C('f')-.05,.2,-17)
# 6 descansar no es rendirse
h=pal('es que')-.15;corte(C('f'),-.2,44,-22);campo(C('f'),h,-25,.5);pio(C('f')+.3,-17,.4,'pajarito');ronca(C('f')+.6,-17,-.2,'descansa',1.);chirrido(C('f')+.15,-24,.3,.6,'',2);corte(h,.2,46,-21);latidos(h+.05,C('g'),.74,-8,'tu corazón');acorde(h+.05,C('g')-h-.1,-14,(60,64,67,72,76),47,2900);brilla(h+.6,-16)
# 7 a ese amigo
u=pal('ese amigo…');z=pal('que nunca descansa.');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(z+.08,-15);lat(z+.5,-12);lat(z+1.1,-13)
redoble()
if __name__=='__main__':mezclar()
