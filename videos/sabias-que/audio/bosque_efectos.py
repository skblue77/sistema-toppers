"""Efectos y mezcla de EL BOSQUE (corto de 30 s).  python bosque_efectos.py carpeta_con_musica_y_voz salida"""
from tanda14 import *
A1,A2,A3,A4=PARTES(.2,.44,.64,.87)     # las mismas partes que motor/bosque.js
# 1 un senor, mas de cuarenta anos, sembrando
q=pal('más de cuarenta')-.1;z=pal('sembrando')-.12;golpe(0,-15,nombre='arranque');campo(0,z,-32);viento10(0,z,-33,1);[roce(.3+.3*i,.12,-18,500,3000,.1,i,'escarba' if i==0 else '') for i in range(int((q-.3)/.3))];sube_num(q+.1,q+1.0,10,-19,'cuarenta años');corte(z,.2,3,-20);[crece(z+.12*k,.7,-19-k,.3*(k-1),'salen los árboles' if k==0 else '',k) for k in range(3)];acorde(z+.1,cor('b')-z-.05,-19,(60,64,67,72),5,2800)
# 2 pura arena; ahora viven elefantes
e=pal('Ahora ahí')-.12;h=pal('elefantes.')-.05;corte(cor('b'),.2,8,-20);viento10(cor('b')+.05,e,-21,3,'viento en la arena');corte(e,-.2,10,-20);campo(e,cor('c'),-30,0.5);golpe(h,-13,nombre='pisada');trompa(h+.08,-12,.1);alegre(h+.4,-19)
# 3 en negro
arranque_negro()
# 4 sin voz: siembra, le dicen «¿eso?», riega dias y dias, crece, todos a la sombra
corte(S4,.2,20,-20);w=A1-S4;[roce(S4+w*(.12+.12*i),.12,-17,500,3000,.1,i+5,'siembra' if i==0 else '') for i in range(3)];pop(S4+w*.35,-15,1.,'¿eso?');jiji(S4+w*.5,-18,.4,'se ríe')
corte(A1,-.2,22,-21);w=A2-A1;[gotas(A1+.1+w*i/6,2,-20,.1,.09,'riega' if i==0 else '') for i in range(6)];sube_num(A1+.1,A2-.15,14,-20,'días')
corte(A2,.2,24,-20);w=A3-A2;crece(A2+w*.05,w*.75,-15,0,'crece el árbol',4);acorde(A2+w*.2,w*.8,-18,(60,64,67,72,76),29,3000);brilla(A2+w*.75,-18)
corte(A3,-.2,28,-20);campo(A3,A4,-28,1.0);risas(A3+(A4-A3)*.2,-20);amores(A3+(A4-A3)*.4,5,-21)
corte(A4,.2,34,-19);vacio(A4,CORTE-.05,-30);golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
