"""Efectos y mezcla de LA VACA.  python vaca_efectos.py carpeta_con_musica_y_voz salida"""
from tanda10 import *
def cencerro(t,g=-18,p=0,k=1.,n=''):A(modal(np.array([560,845,1420,2100])*k,[.16,.12,.07,.04],[1,.8,.4,.2],.5,.5,int(t*53)),t,g,p,small=-12,name=n)
def campo_(a,b,g=-35,s=0.):amb('q_pajaros',a,b,g,500,8000,s)
# 1 tienen mejor amiga
q=pal('que tienen');z=pal('mejor amiga');golpe(0,-15,nombre='arranque');campo_(0,cor('b'));cencerro(.4,-17,-.3,1.,'cencerro');muu(.95,-13,-.1,.9,'muuu');cencerro(q+.1,-18,.3,1.1);amores(z+.05,4,-19,76,'mejor amiga')
# 2 las separaron media hora: con su amiga o con cualquiera
m=pal('media hora');a=pal('A unas')-.12;b=pal('A otras')-.12;c=pal('con cualquiera');corte(cor('b'),.2,5);A(tomar('q_puerta',0,.6,1.),cor('b')+.45,-15,.2,small=-11,name='las separan')
for i in range(5):tic(m+.05+.14*i,-17,1+.1*(i%2),.3)
corte(a,-.2,7,-21);amores(a+.5,3,-20,76,'con su amiga');corte(b,.2,9,-21);muu(c+.05,-16,.3,.6);mal(c+.4,-18,'con cualquiera')
# 3 el corazon les latia mas despacio
h=pal('el corazón les')-.12;d=pal('más despacio');corte(cor('c'),.2,12,-20);corte(h,-.2,14,-22)
for i,t in enumerate((h+.2,h+.6,h+1.05,h+1.6,h+2.3)):late(t,-10-.7*i,0,1-.04*i)
tono(d,1.1,330,247,-22,.3,'más despacio')
# 4 no arreglo nada; estaba ahi
n=pal('No arregló nada');e=pal('Nada más')-.12;x=pal('estaba ahí');corte(cor('d'),.2,18,-21);mal(n+.5,-19,'no arregló nada');corte(e,-.2,20,-21);campo_(e,cor('e'),-35,3.);cencerro(x-.1,-19,.3);acorde(x-.05,cor('e')-x,-19,(60,64,67,72),21,2800,'estaba ahí')
# 5 tu tambien tienes a alguien asi
c1=pal('No te da')-.12;c2=pal('No te resuelve')-.12;l=pal('Llega')-.12;f=pal('y te trae comida');corte(cor('e'),.2,24,-21);pop(cor('e')+.7,-16,1.1);corte(c1,-.2,26,-22);A(tomar('q_lapiz',0,.35,1.),c1+.6,-17,.2,small=-12,name='tacha');corte(c2,.2,28,-22);A(tomar('q_lapiz',0,.35,1.1),c2+.7,-17,-.2,small=-12);corte(l,-.2,30,-20)
for i in range(3):madera(l+.1+.13*i,-13,.3,1.4,'toca la puerta' if i==0 else '',i)
A(tomar('q_puerta',0,.5,1.),l+.55,-18,.3,small=-13);roce(f+.1,.3,-17,900,5000,.2,31,'la bolsa de comida');alegre(f+.35,-18);mord(f+1.0,-15,.1)
# 6 y el corazon se te baja solito
y=pal('se te baja');corte(cor('f'),.2,34,-20)
for i,t in enumerate((cor('f')+.2,cor('f')+.6,cor('f')+1.1,cor('f')+1.75,cor('f')+2.5)):late(t,-10-.8*i,0,1-.04*i)
acorde(y,cor('g')-y,-19,(60,64,67,72,76),35,2800,'solito')
# 7 mandaselo y dile: eres mi vaca
u=pal('a tu mejor amistad');w=pal('Y dile')-.12;j=pal('eres mi vaca');corte(cor('g'),0,44,-22);envia(cor('g')+.35,u+.5);corte(w,.2,46,-22);notif(w+.15,-15);muu(j+.35,-12,0,.6,'muuu')
redoble()
if __name__=='__main__':mezclar()
