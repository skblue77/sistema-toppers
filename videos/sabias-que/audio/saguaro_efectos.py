"""Efectos y mezcla de EL SAGUARO.  python saguaro_efectos.py carpeta_con_musica_y_voz salida"""
from tanda11 import *
# 1 setenta años en sacar su primer brazo
r=pal('que puede tardar')-.12;q=pal('su primer brazo?');golpe(0,-15,nombre='arranque');viento10(0,r,-26,1,'el desierto');cig(.2,r,-30,1.,.3,'chicharras');pop(pal('un cactus'),-15,.9,'un cactus');corte(r,.2,3,-20)
for i in range(int((q-r-.2)/.16)):tic(r+.1+.16*i,-16,1+.12*(i%2),.3*(-1)**i)
sube_num(r+.1,q-.1,12,-21,'pasan los años');A(B('q_boing'),q,-13,.2,small=-11,name='le sale un brazo');alegre(q+.15,-18)
# 2 a los ocho años es mas chiquito que tu dedo
s=pal('saguaro.');o=pal('A los')-.12;c_=pal('más chiquito');corte(cor('b'),.2,8,-20);clon(s,-14,1.1,0,'saguaro');corte(o,-.2,10,-21);tono(c_-.2,.5,700,1300,-20,.2,'chiquito');pop(c_+.15,-16,1.6)
# 3 su primera flor a los treinta y cinco
f=pal('primera flor…');z=pal('treinta y cinco.');corte(cor('c'),.2,14,-20);campo(cor('c'),cor('d'),-35,1.);sube(f-.2,.6,-20,300,2400,15,0,'florece');acorde(f+.2,1.8,-18,(60,64,67,72,76),16,3200,'su primera flor');brilla(f+.35,-19);pop(z,-15,1.2,'35 años')
# 4 nadie le dice que va tarde
t_=pal('que va tarde')-.12;v=pal('que va tarde.');corte(cor('d'),.2,20,-21);viento10(cor('d'),cor('e'),-27,4,'silencio en el desierto');mal(v+.2,-17,'va tarde')
# 5 a ti si: casa, pareja, a tu edad
a=pal('A ti sí.');h=pal('Que ya deberías')-.12;p=pal('Que ya deberías',1)-.12;d=pal('Que a tu edad')-.12;y=pal('los demás');corte(cor('e'),.2,24,-20);golpe(a,-14,nombre='a ti sí')
corte(h,-.2,26,-21);pop(pal('tener casa'),-15,.9,'casa');mal(pal('tener casa')+.25,-20);corte(p,.2,28,-21);pop(pal('tener pareja'),-15,1.,'pareja');mal(pal('tener pareja')+.25,-19);corte(d,-.2,30,-21)
for i in range(8):tic(d+.1+.17*i,-16+.4*i,1+.1*(i%2),.3*(-1)**i,)
tono(y,.9,330,196,-20,.25,'los demás ya')
# 6 vive mas de cien años; va a su tiempo
n=pal('No va tarde.')-.12;m=pal('a su tiempo.');x=pal('más de cien años.');corte(cor('f'),.2,36,-20);sube_num(cor('f')+.3,x+.4,12,-20,'más de cien');golpe(x+.45,-16);corte(n,-.2,38,-20);clon(n+.2,-14,1.1,0,'no va tarde');campo(n,cor('g'),-34,3.);acorde(m-.1,cor('g')-m,-17,(60,64,67,72,76),40,3300,'a su tiempo');brilla(m+.2,-18,.2)
# 7 a tu amigo que siente que va atrasado
u=pal('a tu amigo…');j=pal('va atrasado.');corte(cor('g'),0,46,-22);envia(cor('g')+.35,u+.4);notif(pal('el que siente')+.1,-15);lat(j+.2,-14);camp(j+.3,84,-18,0,.9)
redoble()
if __name__=='__main__':mezclar()
