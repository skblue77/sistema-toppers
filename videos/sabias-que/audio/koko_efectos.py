"""Efectos y mezcla de KOKO.  python koko_efectos.py carpeta_con_musica_y_voz salida"""
from tanda20 import *
C=lambda k:cor(k)
# 1 adopto un gatito; cuando lo perdio
a=pal('y cuando lo perdió,')-.14;golpe(0,-15,nombre='arranque');campo(0,a,-27,.2);gorila(.15,-14,-.1);maulla(pal('adoptó'),-15,.2);amores(pal('adoptó')+.3,4,-19,76);corte(a,.2,3,-21);triste(a+.2,.9,-19);gorila(a+.9,-15,0,'triste',1,.9,1);gotas(a+.6,3,-17,0,.3,'llora')
# 2 Koko; las senas
b=pal('Le habían')-.14;corte(C('b'),-.2,8,-21);campo(C('b'),b,-28,.4);gorila(C('b')+.25,-13,.1,'saluda',3,1.1);brilla(pal('Koko'),-14,.2);corte(b,.2,10,-21);[roce(b+.25+.62*i,.18,-15,500,2800,.3*(-1)**i,i,'señas' if i==0 else '') for i in range(max(2,int((C('c')-b-.3)/.62)))]
# 3 cumpleanos; escoge al que no tiene cola
d=pal('Y escogió')-.14;corte(C('c'),.2,14,-21);acorde(C('c')+.05,d-C('c')-.1,-18,(60,64,67,72),41,2400);maulla(C('c')+.5,-16,-.3,1.1,'gatitos');maulla(C('c')+1.0,-17,.3,1.25,'');gorila(C('c')+1.4,-15,0,'',2,1.1);corte(d,-.2,16,-21);maulla(pal('al que no')-.05,-12,0,1.15,'el elegido');brilla(pal('no tenía cola.'),-13,.2,'sin cola')
# 4 lo cargaba como a un bebe; el carro
e=pal('Hasta que')-.14;f=pal('un carro')-.1;corte(C('d'),.2,22,-22);noche(C('d'),e,-26,3);ronron(C('d')+.1,e-.1,-14,0,2,'ronronea');acorde(C('d')+.1,e-C('d')-.2,-20,(57,60,64),42,1600);corte(e,-.2,24,-22);noche(e,f+.6,-25,4);maulla(e+.35,-17,0,1.1,'');auto20(f,.8,-13,.3,'un carro');vacio(f+.8,C('e'),-23,(36,43,48),'silencio');camp(f+1.05,64,-17,0,1.4,'su collar')
# 5 las senas: gato, llorar, perdon, Koko, amor
g=pal('Y ella')-.14;corte(C('e'),.2,32,-21);pop(C('e')+.35,-14,.9,'¿y tu gatito?');triste(C('e')+.7,.8,-21);corte(g,-.2,34,-22);[(roce(pal(q)-.08,.24,-13,500,2800,.2*(-1)**i,20+i,'seña' if i==0 else ''),piano([pal(q)-.05],[m],-16,'')) for i,(q,m) in enumerate((('gato,',69),('llorar,',65),('perdón…',64),('Koko, amor.',60)))];gotas(pal('llorar,')+.1,2,-17,0,.3);acorde(pal('Koko, amor.'),C('f')-pal('Koko, amor.')-.1,-15,(48,55,60,64,67),44,2300);lat(pal('Koko, amor.')+.1,-11);lat(pal('Koko, amor.')+.9,-12)
# 6 nunca es solo un gato
h=pal('Nunca es')-.14;corte(C('f'),.2,42,-22);noche(C('f'),h,-26,6);maulla(C('f')+.7,-22,.2,1.,'lo recuerda',.6,1);triste(C('f')+.4,.8,-20);w=(C('g')-.05-h)/3;[(corte(h+i*w,.2*(-1)**i,44+i,-21),camp(h+i*w+.05,[60,64,67][i],-14,0,.9)) for i in range(3)];maulla(h+.15,-15,.2,1.1,'');risas(h+w*1.1,-16,'juegan');ronron(h+w*2.05,C('g'),-15,.1,5);acorde(h+.05,C('g')-h-.1,-17,(60,64,67,72),45,2300)
# 7 a tu amigo que extrana a su mascota
u=pal('a tu amigo…');z=pal('a su mascota.');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(pal('al que todavía')+.05,-15);lat(z-.1,-12);lat(z+.6,-13)
redoble()
if __name__=='__main__':mezclar()
