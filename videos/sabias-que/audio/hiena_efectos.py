"""Efectos y mezcla de LA HIENA.  python hiena_efectos.py carpeta_con_musica_y_voz salida"""
from tanda11 import *
# 1 la hiena no se rie porque este contenta
r=pal('no se ríe…')-.12;q=pal('esté contenta?');golpe(0,-15,nombre='arranque');noche(0,cor('b'),-34,1,'la sabana de noche');jiji(.35,-14,0,'risa de hiena');jiji(1.2,-17,.3,'',1.15);corte(r,.2,3,-20);mal(r+.25,-16,'no se ríe');triste(q,1.,-20,'no está contenta')
# 2 pelea por comida y no le toca nada
u=pal('Ese ruidito');k=pal('cuando pelea')-.12;n=pal('no le toca nada.');corte(cor('b'),.2,8,-20);jiji(u+.15,-14,.1,'ese ruidito',1.05);corte(k,-.2,10,-21)
for i in range(2):A(norm(filt(np.sign(np.sin(TAU*np.cumsum(88+16*np.sin(TAU*6*tt(.45)))/SR))+.6*rng(11+i).standard_normal(n_(.45)),70,1100))*env(.45,[(0,0),(.06,1),(.35,.8),(.45,0)]),k+.15+.5*i,-17,-.3+.6*i,small=-13,name='gruñen' if i==0 else '')
mord(k+.75,-14,.3,.8);jiji(n-.05,-15,-.2,'',.9);triste(n+.4,.8,-21,'no le toca nada')
# 3 entre menos manda, mas se rie
g_=pal('en su grupo…');z=pal('más se ríe.');corte(cor('c'),.2,14,-20);[pop(cor('c')+.2+.22*i,-16-.6*i,.8+.2*i,'del que manda al que no' if i==0 else '') for i in range(4)];jiji(z-.05,-13,.3,'más se ríe',1.2);jiji(z+.7,-15,.2,'',1.25)
# 4 suena a risa, pero es frustracion
o=pal('Pero es')-.12;f=pal('pura frustración.');corte(cor('d'),.2,20,-20);jiji(cor('d')+.2,-15,0);alegre(cor('d')+.3,-22,'suena a risa');corte(o,-.2,22,-20);A(barrido(.8,[(0,150),(.7,900),(.8,900)],1.,[(0,.1),(.65,1),(.8,0)],23),f-.3,-16,name='frustración');golpe(f+.5,-14)
# 5 tu tambien te ries asi
e=pal('Escribes')-.12;s=pal('la cara seria.');d=pal('Dices:')-.12;y=pal('Y sí pasa.')-.12;corte(cor('e'),.2,28,-21);A(tomar('q_risa',0,1.1,1.,150,7000,.02,.3),cor('e')+.25,-20,.2,small=-12,name='te ríes');corte(e,-.2,30,-21);teclas(e+.15,11,-17,.1,'jajaja');mal(s+.05,-19,'cara seria');corte(d,.2,32,-21);pop(pal('no pasa nada.'),-15,1.2,'no pasa nada');corte(y,-.2,34,-20);golpe(y+.12,-13,nombre='sí pasa');tono(y+.2,1.,220,196,-22,.3);gotas(y+.5,3,-18,0)
# 6 no siempre tienes que ser el que hace reir
b=pal('tienes que ser…');h=pal('el que')-.12;corte(cor('f'),.2,40,-20);roce(b,.5,-18,500,3000,0,41,'se quita la nariz roja');pop(b+.35,-16,.8);corte(h,-.2,42,-21);acorde(h+.1,cor('g')-h-.1,-17,(60,64,67,72),43,2900,'te abrazan');lat(h+.5,-13)
# 7 a esa persona que todo lo vuelve chiste
u=pal('a esa persona…');j=pal('lo vuelve chiste.');corte(cor('g'),0,46,-22);envia(cor('g')+.35,u+.4);notif(pal('que todo')+.1,-15);A(tomar('q_risa',0,.5,1.1,150,7000,.02,.2),j,-22,-.2,small=-13);lat(j+.6,-13)
redoble()
if __name__=='__main__':mezclar()
