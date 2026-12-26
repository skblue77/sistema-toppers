"""Efectos y mezcla de LA VIBRACION.  python vibra_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
def bzz(t,d=.5,g=-13,p=0,n='',f=148):   # vibracion de telefono (hecha con codigo)
    q=tt(d);y=np.sign(np.sin(TAU*f*q))*.5+np.sin(TAU*f*q)+.4*np.sin(TAU*f*3*q)+.25*filt(rng(9).standard_normal(len(q)),800,4000);A(norm(filt(y,90,4200))*(.75+.25*np.sin(TAU*24*q))*env(d,[(0,0),(.02,1),(d-.04,1),(d,0)]),t,g,p,small=-14,name=n)
# 1 vibra y no vibro
v=pal('tu teléfono');n=pal('y no vibró');noche(0,v-.1,-35,0,'noche');golpe(0,-15,nombre='arranque');corte(v-.12,.2,3);bzz(v,min(.55,n-v-.35),-12,0,'vibra');bzz(v+.75,max(.15,min(.5,n-v-.85)),-12)if n-v>1.1 else None
roce(n-.1,.35,-21,800,5000,0,4,'lo saca');mal(n+.2,-18,'no vibro')
# 2 nueve de cada diez
k=pal('nueve');corte(cor('b'),.2,10)
for i in range(9):bzz(cor('b')+.30+(k+.75-cor('b')-.3)*i/9,.09,-21,-.4+.1*i,'uno por uno' if i==0 else '',148+6*i)
camp(k+.75,79,-18,0,.9,'9 de 10')
# 3 lo sacas, nada, lo guardas, otra vez
h=pal('No hay');g=pal('Lo guardas')-.12;o=pal('Y otra vez');corte(cor('c'),-.2,16);roce(cor('c')+.05,.35,-19,800,5000,.1,17,'lo sacas');A(B('q_prende'),cor('c')+.4,-20,.1,small=-14);mal(h+.1,-20,'nada');corte(g,0,18,-24);roce(g+.05,.35,-20,700,4500,.1,19,'lo guardas');i=0
while o+.385*i<cor('d')-.25:roce(o+.385*i,.16,-20,900,5500,.1*(-1)**i,20+i,'otra vez' if i==0 else '');i+=1
# 4 tu piel se lo inventa
m=pal('ese mensaje');p=pal('que tu piel')-.12;s=pal('se lo inventa');corte(cor('d'),.2,26);noche(cor('d'),p,-34,0,'esperas');notif(m-.08,-19,.3,0,'ese mensaje');corte(p,.2,28);tono(p+.15,.5,240,300,-24,.3,'tu piel');bzz(s,min(.8,cor('e')-s-.15),-12,0,'se lo inventa');A(B('q_boing',a=0,b=.4),s-.03,-22,0,small=-15)
# 5 la estas esperando
e=pal('La estás');corte(cor('e'),-.2,34,-20);noche(cor('e'),cor('f'),-32,0,'noche');acorde(cor('e')+.1,e-cor('e'),-26,(53,57,60,65),35,1700,'no estas loco');triste(e+.05,1.2,-21,'la estas esperando')
# 6 ella
t_=pal('ha tocado');corte(cor('f'),.2,40);A(B('q_risa'),cor('f')+.2,-17,.3,small=-10,name='ella se rie');A(B('q_risa',a=0,b=.9),cor('f')+1.3,-21,.3,small=-12);acorde(cor('f')+.1,t_-cor('f'),-26,(60,64,67,71),41,2400,'fiesta');sube(t_-.2,.5,-23,300,1300,2);pop(t_+.2,-18,.7,'sin tocar')
# 7 boca abajo
b=pal('boca abajo');corte(cor('g'),-.2,46,-20);aire(b+.1,.4,-19,400,2200,0,47,'le da la vuelta');clon(b+.24,-15,.6,0,'boca abajo');A(sub(.3,120,50,.04,.1,2.,.4),b+.25,-10);acorde(b+.45,cor('h')-b-.5,-26,(57,60,64,69),48,2000,'paz')
# 8 va a vibrar de verdad
w=pal('va a vibrar');corte(cor('h'),0,52,-23);sube(cor('h')+.05,w-cor('h')-.05,-22,250,1800,53,0,'un dia');bzz(w,.42,-10,0,'vibra de verdad');bzz(w+.6,.42,-10);alegre(w+.05,-18,'',(72,76,79,84))
# 9 no vas a querer que sea ella
q=pal('que sea ella');corte(cor('i'),.2,58);amb('q_pajaros',cor('i'),33.25,-33,400,9000,1.,'manana');notif(cor('i')+.33,-16,.2,0,'tus amigos');pop(q,-20,.6,'ella');roce(q+.3,.35,-20,1500,7000,-.3,59,'la quitas');acorde(q,33.2-q,-18,(60,64,67,72,76),60,3500,'');alegre(q+.45,-19)
redoble()
if __name__=='__main__':mezclar()
