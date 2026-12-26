"""Efectos y mezcla de LA CAMISETA.  python camiseta_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
huele=lambda t,g=-15,n='':A(tomar('q_respira',2.75,3.35,.9,200,7000,.05,.1),t,g,.05,small=-18,name=n)
tela=lambda t,g=-20,p=0,n='':A(B('q_tela',a=0,b=.5),t,g,p,small=-14,name=n)
# 1 oler la ropa calma
o=pal('oler la ropa');q=pal('te calma');golpe(0,-15,nombre='arranque');noche(0,q,-36,0,'noche');tela(o-.1,-19,0,'su sueter');huele(o+.25,-13,'lo huele');acorde(q-.1,1.4,-20,(60,64,67,71),1,2600,'te calma');amores(q+.05,4,-24)
# 2 96 parejas
n=pal('96');corte(cor('b'),.2,6);sube_num(cor('b')+.15,n+.35,14,-22,'96 parejas')
for i in range(10):pop(cor('b')+.15+.16*i,-23,.8+.05*i,'parejas' if i==0 else '')
# 3 la camiseta de su novio / la del extrano
k=pal('la camiseta');m=pal('de su novio');a=pal('A otras')-.12;x=pal('la de un extraño');corte(cor('c'),-.2,12);tela(k-.1,-18,.2,'camiseta');pop(m,-18,1.,'de su novio');camp(m+.05,83,-21,.2,.7);corte(a,.2,14);tela(a+.08,-19,.2);pop(x-.05,-18,.6,'de un extrano');tono(x+.02,.6,220,175,-23,.3)
# 4 estres baja / sube
b=pal('bajaba');e=pal('Con la del')-.12;s=pal('subía');corte(cor('d'),-.2,20);huele(cor('d')+.3,-15,'la huele');tono(b-.05,.8,620,250,-20,.3,'baja el estres');camp(b+.55,76,-20,0,.9);corte(e,.2,22);huele(e+.25,-16);tono(s-.15,.65,250,680,-19,.4,'sube el estres');lat(s,-13);lat(s+.42,-13);mal(s+.45,-24)
# 5 tu nariz sabe
q=pal('a quién');corte(cor('e'),.2,30);huele(cor('e')+.2,-14,'tu nariz');pop(q-.02,-18,.9,'a quien amas');lat(q+.05,-11,'latido');lat(q+.6,-12)
# 6 no lavaste, dormias
n=pal('Por eso no');d=pal('Por eso dormías')-.12;corte(cor('f'),-.2,36);cama('q_lavadora',cor('f'),d+.1,[(cor('f'),0),(cor('f')+.15,1),(n+.4,1),(d+.1,.2)],-27,80,6000,0,'lavadora');tela(n+.4,-19,-.1,'lo guarda');mal(n+.62,-22);corte(d,.2,38,-21);noche(d,cor('g'),-33,0,'noche');acorde(d+.1,1.3,-25,(52,59,64,67),39,1600,'dormias con el')
# 7 ya no huele a nada
h=pal('lo hueles');y=pal('y ya no')-.12;z=pal('a nada');corte(cor('g'),-.2,44)
for i in range(int((h-cor('g')-.1)/.1)):tic(cor('g')+.08+.1*i,-23,1+.02*i)
huele(h,-13,'lo hueles');corte(y,0,46,-24);tono(z-.1,1.2,330,165,-20,.3,'ya no huele a nada');A(B('q_apaga'),z,-19,0,small=-13)
# 8 llora
corte(cor('h'),.2,52,-22);lluvia(cor('h'),cor('i'),[(cor('h'),0),(cor('h')+.2,1),(cor('i')-.2,1),(cor('i'),0)],-29)
for i in range(3):A(B('q_goteo',a=0,b=.5),cor('h')+.45+.5*i,-22-i,(-1)**i*.3,small=-15,name='lagrimas' if i==0 else '')
# 9 dormir sin el
s=pal('sin él');corte(cor('i'),-.2,58,-22);noche(cor('i'),33.2,-34,0,'esa noche');acorde(s-.15,33.15-s,-18,(60,64,67,72,76),59,3400,'sin el');alegre(s,-20,'',(72,76,79,84));lat(s+.1,-14)
redoble()
if __name__=='__main__':mezclar()
