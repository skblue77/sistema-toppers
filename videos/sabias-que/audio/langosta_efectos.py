"""Efectos y mezcla de LA LANGOSTA.  python langosta_efectos.py carpeta_con_musica_y_voz salida"""
from tanda13 import *
# 1 crece, su caparazon no
n=pal('pero su caparazón')-.12;q=pal('la langosta crece…');e=pal('su caparazón no?');golpe(0,-15,nombre='arranque');fondo_mar(0,cor('b'),-31,1,'bajo el agua');bur(.2,-20,.2,.1,.8,'burbujas');sube(q-.1,1.1,-16,220,900,2,0,'crece');corte(n,.2,3,-20);crac13(e-.05,-14,0,'no crece',1,4)
# 2 le aprieta; se lo quita completo
a=pal('en que le aprieta.');s=pal('Y se lo tiene')-.12;c_=pal('completo.');corte(cor('b'),.2,8,-20);fondo_mar(cor('b'),cor('c'),-31,2);[crac13(a-.1+.36*i,-15-i,.2*(-1)**i,'le aprieta' if i==0 else '',i,4) for i in range(int((s-a)/.36)+1)];corte(s,-.2,10,-20);crac13(s+.45,-12,0,'se abre',5,10);roce(s+.6,.6,-15,400,2600,.3,12,'se lo quita');A(tomar('q_globo',0,.4,.8),c_,-15,.2,small=-11,name='plop')
# 3 blandita; peligro; se esconde; se pone duro
b=pal('blandita.');p=pal('Cualquiera')-.12;h=pal('Así que')-.12;w=pal('se esconde…');d=pal('mientras se le')-.12;v=pal('el nuevo.');corte(cor('c'),.2,14,-20);fondo_mar(cor('c'),cor('d'),-31,3);jalea(b,-12,0,'blandita',1.25);jalea(b+.45,-15,.1,'',1.3);corte(p,-.2,16,-20);tono(p+.1,h-p-.2,82,98,-15,.5,'peligro');[lat(p+.3+.5*i,-12) for i in range(int((h-p-.3)/.5))];corte(h,.2,18,-20);roce(w-.3,.5,-17,300,1900,.4,19,'se esconde');vacio(w,d,-32);corte(d,-.2,20,-20);sube(d+.2,v-d,-19,250,1300,21);clon(v,-13,1.3,0,'nuevo y duro');cristal13(v+.1,4,-19)
# 4 sale mas grande
g=pal('más grande.');corte(cor('d'),.2,24,-20);bur(cor('d')+.1,-17,0,.1,.8,'burbujas');sube(g-.35,.6,-14,180,1500,25,0,'crece');golpe(g,-12);acorde(g,cor('e')-g-.05,-17,(60,64,67,72),26,2800);alegre(g+.1,-17,'más grande')
# 5 algo te aprieta
o=pal('algo te aprieta.');t1=pal('El trabajo.')-.12;t2=pal('La relación.')-.12;t3=pal('La vida que')-.12;corte(cor('e'),.2,34,-21);roce(o-.1,.6,-16,250,1700,0,35,'aprieta')
for i,(x,y) in enumerate([(t1,t2),(t2,t3),(t3,cor('f'))]):corte(x,.2*(-1)**i,36+i,-20);clon(x+.3,-14,.8-.1*i,0,['el trabajo','la relación','la vida que tenías'][i]);madera(x+.55,-18,.2,.6)
[tic(t1+.1+.18*i,-18,1.1,.3*(-1)**i) for i in range(int((t2-t1-.1)/.18))];notif(t2+.2,-17)
# 6 no te estas rompiendo; ya no cabes
r=pal('rompiendo…');k=pal('es que ya no')-.12;m=pal('ya no cabes');corte(cor('f'),.2,44,-20);crac13(r-.1,-14,0,'se rompe',3,8);mal(r+.35,-14,'no');corte(k,-.2,46,-20);A(tomar('q_mordida',0,.35,.6),m,-10,0,small=-8,name='sale de la caja');golpe(m+.05,-11);crac13(m+.03,-13,.2,'',7,10);acorde(m+.1,cor('g')-m-.1,-17,(60,64,67,71,76),47,3000);alegre(m+.35,-17)
# 7 a tu amigo
u=pal('tu amigo…');j=pal('escondido del mundo.');corte(cor('g'),0,52,-22);envia(cor('g')+.35,u+.4);notif(pal('el que anda')+.1,-15);lat(j+.2,-12);lat(j+.9,-13)
redoble()
if __name__=='__main__':mezclar()
