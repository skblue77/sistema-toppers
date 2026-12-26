"""Efectos y mezcla de LA MEDUSA.  python medusa_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
mar_=lambda a,b,g=-30,s0=0.,n='':amb('q_agua',a,b,g,60,5000,s0,n)
# 1 volver a empezar
q=pal('volver');mar_(0,cor('b'),n='bajo el agua');golpe(0,-15,nombre='arranque');bur(.15,-20,.2,nombre='burbujas')
for i in range(3):glup(.3+.65*i,-23,.1*(-1)**i,.7,'la medusa nada' if i==0 else '')
A(B('q_casete'),q-.1,-22,0,small=-14,name='vuelve a empezar');viaja(q-.1,1.,-22,400,1700,-.5,.5,'da la vuelta');camp(q+.35,83,-20,0,.9)
# 2 la lastiman, hambre, no se muere
l=pal('la lastiman');h=pal('o pasa');n=pal('no se muere');corte(cor('b'),.2,6);mar_(cor('b'),cor('c'),-31,1.);aire(l,.45,-15,300,1800,-.4,7,'viene el pez');A(B('q_mordida'),l,-12,-.2,small=-12,name='muerde');golpe(l+.02,-15);mal(l+.1,-24)
corte(h-.12,-.2,8,-20);pop(h-.04,-19,.8,'tiene hambre');glup(h+.35,-20,0,.6);corte(n-.12,.2,10);clon(n-.08,-15,.7,0,'lapida');mal(n+.34,-19,'no se muere');camp(n+.45,79,-19,0,.9)
# 3 se encoge, se hunde, se acabo
e=ini('c');u=pal('Se hunde');a=pal('Parece que');corte(cor('c'),-.2,16);tono(e,.8,520,240,-22,.3,'se encoge');mar_(cor('c'),cor('d'),-29,2.);tono(u-.05,a-u+.3,260,90,-20,.4,'se hunde')
for i in range(3):bur(u+.1+.4*i,-23-i,(-1)**i*.3)
vacio(a-.1,cor('d'),-29,(33,40,45),'todo oscuro');A(sub(.8,80,34,.08,.3,2.,.4),a+.1,-13,name='fondo')
# 4 como un bebe
v=pal('vuelve a ser');b=pal('como un');corte(cor('d'),0,24,-23);vacio(cor('d'),v,-31,(40,47,52));lat(cor('d')+.35,-17,'todavia late');lat(cor('d')+1.35,-16);sube(v-.1,b-v+.05,-22,250,1500,25,0,'cambia');pop(b-.03,-17,.9,'como un bebe');alegre(b+.02,-20,'',(72,76,79,84));glup(b+.6,-21,0,1.4,'chupon')
# 5 medusas nuevas
n=pal('nacen');corte(cor('e'),0,30,-22);mar_(cor('e'),cor('f'),-31,.5)
for i in range(7):glup(n+.06+.09*i,-19-.4*i,-.4+.13*i,1.+.08*i,'nacen medusas' if i==0 else '');camp(n+.12+.1*i,(72,76,79,84,88,91,96)[i],-22,-.4+.13*i,.6)
# 6 tu tambien
e=pal('te encogiste');c_=pal('Tú',1)-.12;f=pal('tocaste')+.35;corte(cor('f'),.2,38);noche(cor('f'),c_,-34,0,'noche');roce(e-.2,.5,-22,500,3500,0,38,'te encoges');corte(c_,-.2,40);mar_(c_,cor('g'),-29,1.5);tono(c_+.1,f-c_-.05,300,100,-21,.4,'te hundes');A(sub(.7,90,36,.07,.25,2.,.4),f,-10,name='tocas fondo');bur(f+.1,-21,0)
# 7 fin
x=pal('que era');corte(cor('g'),0,46,-23);cama('q_proyector',cor('g'),cor('h')+.8,[(cor('g'),0),(cor('g')+.2,1),(cor('h')+.6,1),(cor('h')+.8,0)],-31,200,7000,.5,'proyector');clon(x-.08,-15,.7,0,'fin')
# 8 el principio otra vez
k=pal('No era');p=pal('Era el principio');o=pal('otra vez');mal(k+.14,-18,'no era el final');aire(p+.1,.4,-17,400,2600,0,52,'da la vuelta');acorde(p+.12,1.1,-20,(64,67,71,76),53,3000,'principio');golpe(o-.1,-13,nombre='otra vez');mar_(o-.1,33.3,-28,1.);acorde(o-.05,33.15-o,-18,(64,68,71,76,83),54,4200,'hacia la luz');bur(o,-20,.2)
for i in range(4):camp(o+.12*i,(76,80,83,88)[i],-21,-.3+.2*i,.8)
redoble()
if __name__=='__main__':mezclar()
