"""Efectos y mezcla de EL PROPOSITO AL REVES (los propositos de ano nuevo).  python propos_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
C=lambda k:cor(k)
# 1 gimnasio, ahorrar, dormir; al tercer dia, la libreta a la basura; sus historias
w1=pal('ir al gimnasio')-.1;w2=pal('ahorrar')-.1;w3=pal('dormir')-.1;a=pal('y al tercer día')-.14;h=pal('vas a ver')-.14;d=h-a
golpe(0,-13,nombre='ESTE AÑO SÍ');camp(.12,79,-15,0,.8,'con todo');[metal19(x,-17,.3,'las pesas' if i==0 else '') for i,x in enumerate([.45+.785*i for i in range(max(1,int((w2-.4)/.785)))])];pop(w1+.02,-15,.9,'gimnasio ✓')
corte(w2,.2,2,-22);pop(w2+.02,-14,1.,'ahorrar ✓');[monedita(w2+.3+.294*i,-15,.3,88+2*i,'a la alcancía' if i==0 else '') for i in range(max(1,int((w3-w2-.3)/.294)))]
corte(w3,.2,3,-22);pop(w3+.02,-14,1.1,'dormir ✓');ronca(w3+.3,-16,.3,'zzz')
corte(a,-.2,4,-21);[hoja(a+d*(.02+.27*i),-14,-.3,'2 de enero' if i==1 else ('3 de enero' if i==2 else '')) for i in (1,2)];[lapiz(a+d*(.02+.27*i)+.06,a+d*(.02+.27*i)+.22,-15,'los tacha' if i==0 else '',i) for i in range(3)];toque(a+.12,-13,.1,.45,'al bote de basura');mal(a+d*.62,-15,'se rindió')
corte(h,.2,6,-22);noche(h,C('b'),-30,1,'2:47 de la mañana');toque(h+.35,-15,.3,1.1,'pasa la historia');toque(h+.35+(C('b')-h)*.43,-15,.3,1.2,'');gente22(h+.35+(C('b')-h)*.43,C('b')-.05,-24,'su fiesta',2);triste(pal('sus historias')+.05,.9,-19)
# 2 ganas 100 %; Suecia, mas de mil personas; un ano entero
s=pal('En Suecia')-.14;m=pal('más de mil')-.1;y=pal('un año entero')-.14
corte(C('b'),.2,8,-20);sube(C('b')+.05,.7,-15,300,2600,3,0,'las ganas al 100 %');golpe(C('b')+.75,-10,nombre='100 %');brilla(C('b')+.8,-16,.1,'')
corte(s,-.2,10,-22);viento10(s,y,-25,4,'Suecia nevada');pop(s+.12,-14,.9,'Suecia');publico(s,y,-23,5,'la gente');pasos(s+.1,y,.3,-19,-.3,.3,'pasan con sus listas',6);sube_num(m,m+.75,14,-16,'cuentan a la gente');golpe(m+.75,-10,nombre='+1000')
corte(y,.2,12,-21);[toque(y+(C('c')-y)*i/12,-14,-.4+.07*i,.8+.04*i,'los doce meses' if i==0 else '',i) for i in range(12)];pasos(y+.03,C('c')-.05,.19,-17,-.1,.1,'caminan todo el año',7)
# 3 dejar algo: peor / empezar algo: mejor
p=pal('les fue peor')-.1;e2=pal('A los que querían',1)-.14;b=pal('les fue mejor')-.1
corte(C('c'),-.2,14,-21);pop(pal('dejar algo')-.05,-14,.8,'dejar algo');pasos(C('c')+.1,p,.21,-15,.0,.3,'jala con todo',8);tono(C('c')+.25,max(.4,p-C('c')-.35),150,430,-21,.3,'la liga se estira',.1);pellizco(p,-11,.2,1.,'¡la liga la regresa!');golpe(p+.16,-10,nombre='47 %');mal(p+.28,-14,'peor')
corte(e2,.2,16,-22);campo(e2,C('d'),-27);pio(e2+.2,-19,-.4,'pajaritos');[gotas(e2+.35+.62*i,4,-15,.2,.14,'riega' if i==0 else '') for i in range(max(1,int((b-e2-.3)/.62)))];pop(pal('empezar algo')-.05,-14,1.1,'empezar algo');brota(b-.65,6,-14,'crece el árbol');golpe(b+.05,-11,nombre='59 %');acorde(b+.05,C('d')-b-.1,-13,(60,64,67,72,76),42,2900);alegre(b+.25,-17,'mejor')
# 4 no mas dulces; voy a comer fruta
x=pal('no más dulces')-.05;f=pal('Di: voy')-.02
corte(C('d'),.2,20,-21);[bip(C('d')+.12+.16*i,-20,.4*(-1)**i,'dulces por todos lados' if i==0 else '') for i in range(3)];pop(x,-14,.9,'no más dulces');lapiz(x+.42,x+.66,-13,'tachado',9);mal(x+.6,-15,'así no')
corte(f-.12,-.2,22,-22);pop(f,-14,1.1,'voy a comer fruta');alegre(f+.05,-18);mord(f+.6,-11,0,1.,'muerde la manzana');brilla(f+.5,-15,.3,'así sí');mord(f+1.05,-15,0,1.1)
# 5 por eso no te funciona; no le escribo
g=pal('este año no le')-.14;n=pal('no te funciona')-.1
corte(C('e'),.2,30,-22);lapiz(C('e')+.08,g-.05,-14,'escribe en el pizarrón',11);[pop(n+.12*i,-16,.8+.1*i,'corazones' if i==0 else '') for i in range(4)]
corte(g,-.2,32,-22);noche(g,C('f'),-31,3);[pop(g+(.05 if i==0 else .07+.28*i),-13-.6*i,.75+.1*i,'y piensa en ella' if i==0 else '') for i in range(5)];[lat(g+.5+.62*i,-12,'su corazón' if i==0 else '') for i in range(max(1,int((C('f')-g-.45)/.62)))];triste(pal('no le escribo')+.35,.9,-19)
# 6 a esa hora le escribe a alguien que si le contesta
z=pal('a esa hora')-.08;i_=pal('le voy a escribir')-.14;k=pal('a alguien')-.14;E=C('g')-k
corte(C('f'),.2,40,-22);tictac(C('f')+.05,z,.25,-15,0,'se acerca la hora');suena_reloj(z,2,.3,-14,'las once');golpe(z+.02,-13,nombre='la hora de siempre')
u=k-i_;corte(i_,-.2,42,-22);roce(i_+u*.2,.24,-15,900,4200,.3,5,'cambia de persona');toque(i_+u*.44,-12,.2,1.1,'elige a su amigo');teclas(i_+u*.56,7,-15,u*.4/7,'escribe')
corte(k,.2,44,-22);envia(k+.02,k+.2);notif(k+E*.3-.04,-12,-.2,0,'¡siempre!');pop(k+E*.3,-14,1.1);notif(k+E*.52-.04,-13,.3,3,'mamá también');pop(k+E*.52,-15,1.2);acorde(k+E*.55,E*.45,-14,(60,64,67,72,76),43,2800);amores(k+E*.6,4,-19)
# 7 a esa persona que siempre te contesta
o=pal('a esa persona…');r=pal('siempre te contesta')+.45
corte(C('g'),0,56,-22);envia(C('g')+.35,o+.4);notif(pal('que siempre')+.05,-15);pop(r,-14,1.1,'¡aquí estoy!');lat(r+.2,-12);lat(r+.8,-13)
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2)
