"""Efectos y mezcla de EL GIRASOL.  python girasol_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
dia=lambda a,b,g=-32,s0=0.,n='':amb('q_pajaros',a,b,g,400,9000,s0,n)
def abejas(a,b,g=-24,n='',p0=-.4,p1=.4):   # abejas que zumban (hecho con codigo)
    for i,(f,p) in enumerate(((205,p0),(231,p1),(248,0))):
        q=tt(b-a);y=np.sign(np.sin(TAU*np.cumsum(f*(1+.03*np.sin(TAU*(1.1+.3*i)*q+i)))/SR))*.6;A(norm(filt(y,180,3500))*(.7+.3*np.sin(TAU*.8*q+i))*env(b-a,[(0,0),(.15,1),(b-a-.15,1),(b-a,0)]),a,g-2*i,p,small=-14,big=-18,name=n if i==0 else '')
# 1 dejan de perseguir al sol
d=pal('dejan');dia(0,cor('b'),n='campo');golpe(0,-15,nombre='arranque');amores(.15,5,-22,74,'enamorado del sol');sube(.2,1.2,-26,300,1200,1,nombre='el sol pasa');corte(d-.05,0,3,-19);tono(d,.5,520,300,-20,.3,'deja de seguirlo');pop(d+.1,-19,.9)
# 2 de jovenes lo siguen; de noche lo esperan
n=pal('Y en la noche')-.12;e=pal('se voltean');corte(cor('b'),.2,8);dia(cor('b'),n,-33,1.);viaja(cor('b')+.1,n-cor('b')-.2,-22,300,1500,-.7,.7,'siguen al sol');pop(cor('b')+.17,-20,.8);corte(n,0,10,-24);noche(n,cor('c'),-31,0,'noche');roce(e-.15,.6,-19,400,3000,.2,11,'se voltean');acorde(e,1.2,-27,(52,55,59,62),12,1500,'lo esperan')
# 3 maduran, quietos, al amanecer
m=pal('maduran');q=pal('y se quedan')-.12;a=pal('mirando al');corte(cor('c'),.2,16);dia(cor('c'),cor('d'),-33,2.);sube(m-.1,.7,-20,250,1900,17,0,'crece');alegre(m+.25,-20,'maduro');corte(q,0,18,-24);tic(q+.1,-22,.7);acorde(a-.2,cor('d')-a+.1,-21,(55,59,62,67,71),19,2800,'amanece')
# 4 las abejas; cinco veces mas
b=pal('Que las abejas');v=pal('van a ellos');c=pal('Cinco veces')-.12;corte(cor('d'),-.2,26);dia(cor('d'),cor('e'),-34,.5);pop(cor('d')+.1,-20,1.,'sabes que');abejas(b-.15,c,-21,'llegan las abejas');amores(v,4,-23,79);corte(c,.2,28);pop(c+.17,-18,.9)
for i in range(5):camp(c+.22+.08*i,(72,74,76,79,84)[i],-21,-.4,.5,'cinco veces' if i==0 else '')
abejas(c+.1,cor('e'),-25,'',-.6,-.3);triste(pal('que a los que'),.9,-24)
# 5 tu tambien girabas
g=pal('por alguien');corte(cor('e'),.2,36);acorde(cor('e')+.1,g-cor('e'),-27,(50,57,60,65),37,1700,'tu tambien')
for i in range(3):viaja(cor('e')+.15+.75*i,.7,-22,500,1300,-.6*(-1)**i,.6*(-1)**i,'girabas' if i==0 else '')
lat(g+.05,-14);amores(g+.1,3,-23,76)
# 6 no lo persigas
p=pal('Ya no lo');corte(cor('f'),-.2,44)
for i in range(4):pasito(cor('f')+.1+.17*i,-17-i,-.3,i,'corre' if i==0 else '')
tono(p+.35,.4,420,180,-19,.4,'se frena');mal(p+.4,-19,'ya no lo persigas')
# 7 deja que lo bueno te encuentre
l=pal('en tu lugar');s=pal('y deja que')-.12;x=pal('te encuentre');corte(cor('g'),.2,52,-20);dia(cor('g'),33.25,-32,1.5);acorde(cor('g')+.1,s-cor('g'),-23,(57,60,64,69),53,2300,'te quedas');pop(l,-18,.9,'tu lugar');sube(s,x-s,-20,300,2600,54);abejas(s+.1,33.2,-28);pasos(s+.1,x,.3,-19,-.7,-.2,'llegan',60);pasos(s+.2,x+.1,.3,-20,.7,.2,'',70);acorde(x-.05,33.2-x,-16,(60,64,67,72,76),55,3700,'te encuentra');alegre(x,-18);amores(x+.1,5,-21,79)
redoble()
if __name__=='__main__':mezclar()
