"""Efectos y mezcla de EL AGUILA.  python aguila_efectos.py carpeta_con_musica_y_voz salida"""
from tanda11 import *
# 1 es mentira que se arranca el pico
q=pal('es mentira…');r=pal('que el águila')-.12;p=pal('se arranca el pico');z=pal('volver a nacer?');golpe(0,-15,nombre='arranque');viento10(0,r,-27,1,'la montaña');chillido(.35,-17,.2,'grito de águila');clon(q,-13,1.,0,'es mentira');mal(q+.1,-18);corte(r,.2,3,-20);[pico_(p+.1+.3*i,-13,.9,.1,'golpea el pico' if i==0 else '') for i in range(3)];brilla(z,-20,0,'volver a nacer');mal(z+.25,-17)
# 2 seguro viste el video
v=pal('viste el video.');a=pal('Que')-.12;m=pal('a una montaña…');s=pal('y se rompe')-.12;corte(cor('b'),.2,8,-20);tic(v-.1,-15,1.2);A(tomar('q_proyector',0,1.,1.),v,-23,0,small=-14,name='el video');corte(a,-.2,10,-21);[aletazo(a+.2+.4*i,-17,-.3+.2*i,'vuela a la montaña' if i==0 else '',i) for i in range(4)];viento10(a,cor('c'),-26,3);corte(s,.2,12,-20)
for i in range(4):
    if s+.14+.417*i<cor('c')-.1:pico_(s+.14+.417*i,-12+.3*i,.85,.1,'se rompe' if i==0 else '')
# 3 si hiciera eso se muere
d=pal('se muere.');w=pal('Sin pico')-.12;n=pal('no puede comer.');corte(cor('c'),.2,18,-20);tono(d,1.1,294,147,-19,.25,'se muere');golpe(d+.05,-13);corte(w,-.2,20,-21);A(B('q_chapuzon'),w+.25,-19,.3,small=-13,name='el pez');mal(n+.1,-16,'no puede comer')
# 4 cambia sus plumas poco a poco
c_=pal('cambiar sus plumas,');o=pal('poco a poco.');y=pal('Y sigue')-.12;corte(cor('d'),.2,26,-20);campo(cor('d'),y,-35,1.);[hoja(c_+.2+.45*i,-18,.2*(-1)**i,'cae una pluma' if i==0 else '') for i in range(3)];pop(o+.35,-16,1.3,'sale la nueva');brilla(o+.4,-19);corte(y,-.2,28,-20);viento10(y,cor('e'),-25,4);[aletazo(y+.15+.38*i,-16,-.2+.2*i,'sigue volando' if i==0 else '',10+i) for i in range(4)];chillido(y+.5,-18,.3);acorde(y+.2,cor('e')-y-.1,-18,(60,64,67,72,76),30,3300)
# 5 a ti tambien te dijeron que tenias que romperte
e=pal('te dijeron…');b=pal('que para')-.12;x=pal('que romperte.');corte(cor('e'),.2,34,-21);[pop(e+.05+.18*i,-17,1.+.12*i,'te dijeron' if i==0 else '') for i in range(3)];corte(b,-.2,36,-21);A(B('q_golpebox'),x+.05,-14,0,small=-11,name='romperte');crac(x+.12,-14,5);lat(x+.7,-14)
# 6 no: una pluma a la vez
f=pal('Una pluma');g_=pal('es cambiar.');corte(cor('f'),.2,40,-20);clon(pal('No.'),-12,.9,0,'no');golpe(pal('No.'),-13);corte(f-.12,-.2,42,-21);fila([f+.1+.24*i for i in range(6)],(60,64,67,72,76,79),-18,'una por una');acorde(g_,cor('g')-g_,-17,(60,64,67,72,76),44,3300,'también es cambiar')
# 7 a esa persona que esta empezando de nuevo
u=pal('a esa persona…');j=pal('empezando de nuevo.');corte(cor('g'),0,46,-22);envia(cor('g')+.35,u+.4);notif(pal('que está')+.1,-15);lat(j+.3,-14);camp(j+.4,84,-18,0,.9)
redoble()
if __name__=='__main__':mezclar()
