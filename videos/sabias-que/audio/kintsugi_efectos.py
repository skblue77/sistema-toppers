"""Efectos y mezcla de LA TAZA DE ORO.  python kintsugi_efectos.py carpeta_con_musica_y_voz salida"""
from tanda8 import *
taller=lambda a,b,g=-34,n='':amb('q_pajaros',a,b,g,500,7000,2.,n)
def pinta(t,d=.6,g=-19,p=0,s=0,n=''):roce(t,d,g,700,4200,p,s,n);brilla(t+d*.8,g-1,p)
# 1 en Japon las tazas rotas se arreglan con oro
j=pal('en Japón');r=pal('las tazas');o=pal('con oro');taller(0,cor('b'));golpe(0,-15,nombre='arranque');toque(.35,-17,-.1,1.,'taza');camp(j,81,-20,-.2,1.2,'Japón');loza(r+.1,-13,0,'se rompe',2);acorde(o-.1,cor('b')-o,-21,(60,64,67,71),3,3400);pinta(o-.15,.5,-17,.1,4,'oro')
# 2 no esconden la grieta, la pintan de dorado
e=pal('No esconden');g_=pal('la grieta');p=pal('La pintan')-.12;v=pal('se vea más');corte(cor('b'),.2,8);taller(cor('b'),cor('c'));pop(e+.15,-18,.9);toque(g_,-19,.2,1.2,'la grieta',9);corte(p,-.2,10);pinta(p+.2,1.1,-16,0,11,'el pincel de oro');brilla(v,-17,.1,'brilla');brilla(v+.45,-20,-.2,'',91)
# 3 las rompia a proposito
d=pal('que las rompía');a=pal('a propósito');s=pal('Solo para')-.12;k=pal('arreglarlas');corte(cor('c'),.2,18);taller(cor('c'),cor('d'));pop(cor('c')+.4,-20,.8,'mira a los lados');aire(d+.1,.3,-18,500,1800,.1,19);loza(d+.3,-12,.1,'la rompe',20);pop(a+.1,-18,1.1,'¡a propósito!');corte(s,.2,22);pinta(k-.3,.6,-17,.1,23,'la arregla')
# 4 les gustaba mas que nueva
q=pal('y arreglada');m=pal('más que nueva');corte(cor('d'),-.2,28);toque(cor('d')+.35,-18,-.3,1.1,'la rota',29);brilla(q,-19,-.3);toque(q+.5,-18,.3,.9,'la nueva',30);tono(m,.35,300,560,-19,.3,'la balanza');alegre(m+.3,-18,'gana')
# 5 tu escondes por donde te rompieron
w=pal('te rompieron');y=pal('Y dices')-.12;z=pal('ya no soy');corte(cor('e'),0,38,-22);vacio(cor('e'),cor('f'),-34);A(B('q_tela',a=0,b=.6),cor('e')+.25,-17,0,small=-12,name='se tapa');loza(w+.05,-17,0,'la grieta',39);lat(w+.6,-16);corte(y,.2,40,-23);pop(z-.05,-19,.8,'ya no soy el de antes');triste(z+.5,1.,-22)
# 6 y que bueno: por ahi brillas
b=pal('Y qué bueno');h=pal('Porque por ahí')-.12;x=pal('brillas');corte(cor('f'),.2,48);pop(b+.1,-16,1.1,'¡qué bueno!');corte(h,-.2,50,-21);sube(h+.1,max(.4,x-h-.1),-21,400,3200,51);golpe(x,-14);brilla(x,-15,0,'brillas');acorde(x,cor('g')-x,-17,(60,64,67,72,76),52,3800)
# 7 a quien te ayudo a juntar los pedazos
u=pal('a quien');f=pal('a juntar')-.12;corte(cor('g'),0,56,-22);envia(cor('g')+.35,u+.55);corte(f,.2,58,-22)
for i in range(4):toque(f+.3+.2*i,-19+i*.5,.3*(-1)**i,1+.1*i,'junta los pedazos' if i==0 else '',60+i)
pinta(f+1.1,.35,-18,0,66);amores(f+1.4,4,-21,79)
redoble()
if __name__=='__main__':mezclar()
