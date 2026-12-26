"""Efectos y mezcla de EL CARTERO (Cheval).  python cartero_efectos.py carpeta_con_musica_y_voz salida"""
from tanda14 import *
def piedra14(t,g=-13,p=0,k=1.,n='',s=0):madera(t,g,p,.5*k,n,s);golpe(t,g-4,-14,f=90*k)
# 1 se tropezo con una piedra; un palacio
a=pal('se tropezó con')-.12;b=pal('y construyó')-.12;golpe(0,-15,nombre='arranque');campo(0,b,-32,0.25);pasos(.15,a,.3,-16,-.2,.1,'camina');corte(a,.2,3,-20);d=(b-a);tono(a+d*.3,.3,620,240,-16,.3,'tropieza');golpe(a+d*.52,-9,nombre='se cae');[hoja(a+d*.55+.12*i,-17,.3*(-1)**i,'cartas' if i==0 else '') for i in range(3)];corte(b,-.2,5,-20);acorde(b+.1,cor('b')-b-.05,-17,(60,64,67,72,76),7,3000);brilla(b+.5,-16,0,'el palacio')
# 2 en Francia; la piedra rara; se la llevo
r=pal('La piedra era')-.12;q=pal('tan rara…');l=pal('que se la llevó')-.12;corte(cor('b'),.2,8,-20);campo(cor('b'),r,-32,0.5);corte(r,-.2,10,-20);piedra14(r+.15,-12,0,1.,'la piedra');cristal13(q,5,-18,80,'qué rara');corte(l,.2,12,-20);pasos(l+.05,cor('c'),.3,-16,-.3,.3,'se la lleva');lat(l+.5,-14)
# 3 trajo mas; y mas; 33 anos
m=pal('Y más.')-.05;y=pal('Treinta y tres')-.12;corte(cor('c'),.2,14,-20);pasos(cor('c')+.05,y,.3,-18,-.3,.3);[madera(cor('c')+.25+.27*i,-19,.3,1.7+.1*(i%2),'carretilla' if i==0 else '',i) for i in range(int((y-cor('c')-.3)/.27))];[piedra14(m+.4+.09*i,-14,.3,1+.1*i,'más piedras' if i==0 else '',i) for i in range(4)];corte(y,-.2,16,-20);L=cor('d')-y-.2;[piedra14(y+.1+L*i/11,-14,.3*(-1)**i,1+.06*i,'construye' if i==0 else '',i) for i in range(11)];sube_num(y+.1,y+L,14,-21,'33 años')
# 4 loco; hoy viajan para verlo
o=pal('que estaba loco.');h=pal('Hoy la gente')-.12;corte(cor('d'),.2,20,-20);risas(cor('d')+.35,-16,'se burlan',.4);pop(o,-14,.9,'está loco');corte(h,-.2,22,-20);publico(h+.05,cor('e')-.05,-26,3,'visitantes');acorde(h+.15,cor('e')-h-.2,-18,(60,64,67,72,76),23,3000);[tic(h+.7+.3*i,-15,1.6,.4*(-1)**i) for i in range(4)]
# 5 te tropezaste: con alguien, con un trabajo, contigo
c1=pal('Con alguien.')-.12;c2=pal('Con un trabajo.')-.12;c3=pal('Contigo.')-.12
for i,(x,y_)in enumerate(((cor('e'),c1),(c1,c2),(c2,c3))):
    corte(x,.2*(-1)**i,34+2*i,-21);w=(y_-x)*.32;tono(x+w*.5,.22,600,250,-18,.3);golpe(x+w+(y_-x)*.12,-11,nombre='se cae' if i==0 else '');triste(x+w+.35,.5,-22)
corte(c3,-.2,40,-21);vacio(c3,cor('f'),-28);lat(c3+.25,-13)
# 6 tambien sirve para construir
k=pal('también sirve')-.12;corte(cor('f'),.2,44,-20);piedra14(cor('f')+.4,-15,.3);corte(k,-.2,46,-20);L=cor('g')-k-.1;[piedra14(k+.1+L*.8*i/7,-13,-.3+.1*i,1+.12*i,'construye' if i==0 else '',i) for i in range(7)];acorde(k+.1,L,-18,(60,64,67,71,76),47,3000);alegre(k+L*.8,-16)
# 7 a tu amigo
u=pal('tu amigo…');z=pal('y sigue.');corte(cor('g'),0,52,-22);envia(cor('g')+.35,u+.4);notif(pal('el que')+.1,-15);lat(z+.05,-12);lat(z+.65,-13)
redoble()
if __name__=='__main__':mezclar()
