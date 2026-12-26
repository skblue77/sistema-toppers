"""Efectos y mezcla de EL TITERE.  python titere_efectos.py carpeta_con_musica_y_voz salida"""
from tanda4 import *
def bosque(a,b,g=-34,s0=0.,n=''):cama('q_selva',a,b,[(a,0),(a+.2,1),(b-.2,1),(b,0)],g,300,8000,s0,n)
cuerda=lambda t,g=-20,k=1.,p=0,n='':A(modal(np.array([310,622,940,1260])*k,[.09,.06,.04,.03],[1,.5,.35,.2],.3,.4,int(t*71)),t,g,p,small=-14,name=n)
# 1 como titeres
m=pal('que maneja');bosque(0,cor('b'),n='bosque');golpe(0,-14,nombre='arranque');tono(.75,.7,196,147,-24,.4,'el hongo');sube(m-.35,.5,-22,300,1500,1,0,'baja la camara')
for i in range(6):cuerda(m+.1+.31*i,-20,1+.12*(i%3),-.3+.12*i,'hilos' if i==0 else '')
for i in range(7):patita(m+.2+.25*i,-24,-.2+.07*i,i,'patitas' if i==0 else '')
# 2 creian que en el cerebro
q=pal('que se metía');corte(cor('b'),-.2,6);bosque(cor('b'),cor('c'),-36,1.);let(ini('b')+.25,-19);viaja(q-.1,.7,-24,500,1400,.6,.1,'se mete');mal(pal('en su')+.2,-23,'creian')
# 3 intacto
i_=pal('estaba intacto');corte(cor('c'),.2,12);espacio(cor('c'),cor('d'),[(cor('c'),0),(cor('c')+.2,1),(cor('d')-.2,1),(cor('d'),0)],-34)
A(B('q_escaner'),cor('c')+.15,-23,0,small=-14,name='escaner');camp(i_,79,-17,0,.7,'intacto');camp(i_+.1,86,-20,.1,.8)
# 4 en los musculos
m=pal('en los');corte(cor('d'),-.2,18);espacio(cor('d'),cor('e'),[(cor('d'),0),(cor('d')+.2,1),(cor('e')-.2,1),(cor('e'),0)],-32,(38,45,50));roce(cor('d')+.1,.7,-24,1500,6500,0,20,'hebras');sube(m-.2,.5,-22,300,1700,2,0,'se acerca')
for i in range(4):pop(m-.02+.09*i,-20,.7+.08*i,'hongos en el musculo' if i==0 else '')
# 5 patas, subir, morder
b=pal('La hace')-.12;c=pal('La hace',1)-.12;d=pal('morder')-.05;corte(cor('e'),.2,24)
for i in range(int((b-cor('e'))/.14)):patita(cor('e')+.06+.14*i,-21,-.3+.05*i,i,'patas' if i==0 else '')
for i in range(3):cuerda(cor('e')+.1+.28*i,-19,1.1+.1*i)
corte(b,-.2,26);tono(b+.05,c-b-.1,220,480,-23,.3,'sube')
for i in range(int((c-b)/.11)):patita(b+.05+.11*i,-22,.1,i+9)
corte(c,.2,28);A(B('q_mordida'),d,-11,0,small=-12,name='muerde');golpe(d+.02,-15)
# 6 no puede parar
e=pal('se da cuenta');n=pal('y no puede');corte(cor('f'),0,34,-22);bosque(cor('f'),cor('g'),-37,2.);acorde(cor('f')+.1,cor('g')-cor('f')-.2,-27,(45,52,57,60),35,1400,'se da cuenta');lat(e,-14,'latido');lat(e+.9,-15);lat(n+.3,-14)
# 7 tu tambien
corte(cor('g'),-.2,40);grillos(cor('g'),cor('h'),[(cor('g'),0),(cor('g')+.2,1),(cor('h')-.2,1),(cor('h'),0)],-34,0,'noche');notif(cor('g')+.15,-22,.1,0,'telefono')
# 8 tu cabeza decia
n=pal('no le escribas');o=pal('Ten')-.12;corte(cor('h'),.2,46);A(B('q_boing',a=0,b=.5),cor('h')+.15,-23,0,small=-14,name='el cerebro');golpe(n,-15,nombre='no le escribas');mal(n+.05,-22);corte(o,0,48,-21)
for i,m_ in enumerate((72,76,79)):camp(o+.08+.08*i,m_,-20,0,.6,'orgullo' if i==0 else '')
# 9 tus dedos
p=pal('ya le estaban');corte(cor('i'),-.2,54)
for i in range(3):cuerda(cor('i')+.15+.33*i,-18,.9+.1*i,(-1)**i*.3,'hilos en los dedos' if i==0 else '')
for i in range(10):A(tomar('q_control',.0,.06,1.3,900,9000,.002,.02),p-.33+.10*i,-19,.1*(-1)**i,small=-15,name='escribe' if i==0 else '')
envia(p+1.,-17,.1,3,'enviado') if p+1.<33.0 else None
redoble()
if __name__=='__main__':mezclar()
