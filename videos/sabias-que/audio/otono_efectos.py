"""Efectos y mezcla de EL AMARILLO DE LAS HOJAS.  python otono_efectos.py carpeta_con_musica_y_voz salida"""
from tanda16 import *
C=lambda k:cor(k)
# 1 el amarillo siempre estuvo ahi
a=pal('siempre estuvo ahí?')-.12;w=C('b')-a;golpe(0,-15,nombre='arranque');hojas16(.05,a,-19);viento10(0,a,-29,1);corte(a,.2,3,-20);campo(a,C('b'),-29,.4);aire(a+w*.25,.4,-16,400,2400,.2,4,'la lupa');brilla(a+w*.42,-14,0,'ahí estaba');golpe(a+w*.45,-13)
# 2 todo el ano; el verde lo tapaba
q=pal('Lo que pasa')-.12;z=pal('lo tapaba.') if any('lo tapaba.' in s[2] for s in SUBS) else q+.8;L=q-C('b');[camp(C('b')+L*i/4+.03,(72,76,79,84)[i],-13,-.3+.2*i,.8,'estaciones' if i==0 else '') for i in range(4)];corte(C('b'),.2,8,-21);corte(q,-.2,10,-20);roce(q+.1,max(.5,z-q-.05),-14,250,2600,0,6,'el verde lo tapa');golpe(z,-11);triste(z+.15,.7,-22)
# 3 llega el frio, el verde se va
v=pal('el verde se va.')-.12;w=C('d')-v;corte(C('c'),.2,14,-20);viento10(C('c'),v,-17,3,'viento frío',300,2200);[tic(C('c')+.3+.09*i,-19,1.3+.1*(i%3),.3*(-1)**i) for i in range(6)];corte(v,-.2,16,-20);roce(v+.05,w*.8,-15,500,5200,0,8,'se despega');[pop(v+w*(.12+.08*i),-18,1.1+.07*i) for i in range(7)]
# 4 no aparece: deja de esconderse
s=pal('solo deja')-.12;n=pal('no aparece…')-.1;corte(C('d'),.2,20,-20);cristal13(C('d')+.15,5,-18,79,'truco');mal(n+.05,-14,'no aparece');corte(s,-.2,22,-20);hojas16(s,C('e')-.05,-19,'pasos en hojas',4);alegre(s+.3*(C('e')-s),-14);lat(s+.6*(C('e')-s),-12)
# 5 llevas anos tapado
b=pal('Con lo que')-.12;d=pal('Con el qué')-.12;corte(C('e'),.2,34,-21);vacio(C('e'),b,-23,nombre='tapado');roce(C('e')+.2,.7,-18,200,1500,0,9);corte(b,-.2,36,-21);w=d-b;[toque(b+w*(.18+.12*i),-12,.4*(-1)**i,.6,'lo que esperan' if i==0 else '',i) for i in range(4)];corte(d,.2,38,-21);publico(d,C('f'),-22,5,'el qué dirán');pop(d+.1,-15,.9);pop(d+.45,-15,.8)
# 6 estas saliendo tu
k=pal('estás saliendo tú.')-.12;w=k-C('f');corte(C('f'),.2,44,-20);[crac13(C('f')+w*(.14+.18*i),-14+i,.2*(-1)**i,'se abre' if i==0 else '',i,4) for i in range(4)];sube(C('f')+.1,w-.12,-18,150,1300,5);corte(k,-.2,46,-20);golpe(k+.06,-8,nombre='sales tú');crac13(k+.06,-11,0,'',6,9);acorde(k+.1,C('g')-k-.15,-15,(60,64,67,72,76),45,3000);alegre(k+.3,-14);hojas16(k+.2,C('g')-.1,-21,'',7)
# 7 a esa persona
u=pal('esa persona…');j=pal('como es.');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(pal('que por fin')+.1,-15);lat(j-.3,-12);lat(j+.3,-13)
redoble()
if __name__=='__main__':mezclar()
