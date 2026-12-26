"""Efectos y mezcla de LA CIGARRA.  python cigarra_efectos.py carpeta_con_musica_y_voz salida"""
from tanda8 import *
tierra=lambda a,b,g=-33,n='':vacio(a,b,g,(33,40,45),n)
# 1 esperan 17 años bajo la tierra
c=pal('hay cigarras');n=pal('17 años');b=pal('bajo la tierra');golpe(0,-15,nombre='arranque');noche(0,b,-33);cig(c,c+.6,-23,1.,.2,'cigarra',1);sube_num(n-.35,n+.6,17,-21,'17 años');corte(b-.1,0,4,-19);tierra(b,cor('b'),-29,'bajo la tierra');roce(b,.4,-19,150,1200,0,5)
# 2 solas, a oscuras, tomando jugo de raices
o=pal('A oscuras');j=pal('Tomando')-.12;corte(cor('b'),.2,8,-22);tierra(cor('b'),cor('c'));pop(cor('b')+.15,-19,.7,'sola');A(B('q_apaga'),o,-15,0,small=-12,name='a oscuras');corte(j,.2,10,-23)
for i in range(5):glup(j+.35+.33*i,-19,.1*(-1)**i,1.1+.05*i,'toma jugo' if i==0 else '')
# 3 salen todas juntas, les nacen alas y cantan
s=pal('salen todas');a=pal('Les nacen')-.12;q=pal('y cantan');corte(cor('c'),-.2,18);noche(cor('c'),a,-34,2);sube(cor('c')+.2,s-cor('c')-.1,-23,200,1400,19)
for i in range(9):roce(s-.05+.11*i,.1,-19,300,2600,.4*(-1)**i,20+i,'salen de la tierra' if i==0 else '');pop(s+.02+.11*i,-22,.8+.06*i)
corte(a,.2,22);A(B('q_alas',a=0,b=.7),a+.3,-17,.1,small=-12,name='alas');brilla(a+.35,-20);
for i in range(3):cig(q-.02+.1*i,cor('d')+.1,-21-i*1.5,1+.07*i,-.4+.4*i,'¡cantan!' if i==0 else '',30+i)
# 4 cantan para encontrar pareja; les quedan unas semanas
p=pal('encontrar pareja');k=pal('Porque les')-.12;w=pal('unas semanas');corte(cor('d'),.2,28);cig(cor('d')+.15,p-.05,-23,1.,-.3,'la llama',34);A(tomar('q_alas',0,.35),p+.05,-20,.3,small=-13);amores(p+.2,3,-20,79,'pareja');corte(k,.2,30);hoja(k+.4,-16,.2,'calendario');hoja(w-.05,-16,.2);hoja(w+.3,-17,.2);triste(w+.45,.7,-23)
# 5 tu llevas años guardandote algo
g_=pal('guardándote');e=pal('Esperando')-.12;m=pal('el momento');corte(cor('e'),0,38,-22);vacio(cor('e'),cor('f'),-34);lat(cor('e')+.4,-16);clon(g_+.2,-17,1.5,0,'se lo guarda');lat(g_+.8,-17);corte(e,.2,40,-23)
for i in range(int((cor('f')-e-.3)/.4)):tic(e+.2+.4*i,-18,1+.12*(i%2),.2*(-1)**i)
pop(m,-20,.9,'el momento perfecto')
# 6 la cigarra tambien espero; pero no se quedo callada
t_=pal('Pero cuando')-.12;z=pal('no se quedó');corte(cor('f'),.2,48,-22);tierra(cor('f'),t_,-32);tic(cor('f')+.4,-20,.9);tic(cor('f')+.8,-20,1.);corte(t_,-.2,50,-19);roce(t_+.2,.3,-18,300,2600,0,51,'sale');A(B('q_alas',a=0,b=.5),t_+.45,-19,.1,small=-13);golpe(z,-14)
for i in range(3):cig(z+.05*i,cor('g')-.05,-19-i*1.5,1+.07*i,.4-.4*i,'¡canta!' if i==0 else '',52+i)
acorde(z,cor('g')-z,-20,(60,64,67,72),55,3000)
# 7 si ya pensaste en alguien, mandaselo
h=pal('ya pensaste');y=pal('en alguien')-.12;x=pal('mándaselo');corte(cor('g'),0,56,-22);noche(cor('g'),33.2,-35,4);pop(h,-19,.9,'piensa');pop(h+.2,-19,1.1);corte(y,.2,58,-22);amores(y+.25,3,-22,79);envia(x,x+.65)
redoble()
if __name__=='__main__':mezclar()
