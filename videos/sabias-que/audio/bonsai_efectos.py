"""Efectos y mezcla de EL BONSAI.  python bonsai_efectos.py carpeta_con_musica_y_voz salida"""
from tanda15 import *
# 1 no es un arbol enano
a=pal('no es un árbol')-.12;golpe(0,-15,nombre='arranque');campo(0,a,-29,.3);[cuerda(.15+.28*i,m,-18,0,1.2,'jardín' if i==0 else '') for i,m in enumerate((64,67,69,74))];corte(a,.2,3,-20);pop(a+.1,-15,1.,'árbol enano');golpe(a+.67,-11,nombre='no')
# 2 es un arbol normal, como los de tu calle
c_=pal('Como los')-.12;corte(cor('b'),.2,8,-20);crac13(cor('b')+.2,-13,0,'se rompe la maceta',2,6);crece(cor('b')+.25,.9,-15,0,'crece');corte(c_,-.2,10,-20);campo(c_,cor('c')-.05,-27,.6);pasos(c_+.05,cor('c')-.05,.26,-19,-.2,.2,'calle');pio(c_+.3,-20,.4,'pajaritos')
# 3 maceta chiquita, ramas y raices
m_=pal('una maceta')-.1;r=pal('y le cortan')-.12;z=pal('y las raíces.')-.12;corte(cor('c'),.2,14,-20);tono(m_,.35,500,200,-15,.3,'chiquita');toque(m_+.3,-13,0,.8,'',2);corte(r,-.2,16,-20);tijera(r+.42*(z-r),-10,.2);hoja(r+.62*(z-r),-15,.2,'cae la rama');corte(z,.2,18,-20);tijera(z+.5*(cor('d')-z),-10,-.2,'raíces');gotas(z+.66*(cor('d')-z),3,-20)
# 4 por eso no crece; no lo dejan
p=pal('No es que no pueda…')-.12;l=pal('es que no lo dejan.')-.12;corte(cor('d'),.2,20,-20);[tic(cor('d')+.12+(p-cor('d')-.3)*i/10,-16,1+.03*i) for i in range(11)];corte(p,-.2,22,-20);sube(p+.1,l-p-.2,-15,180,1100,5,0,'empuja');temblor13(p+.2,l-.1,-24,'',2);corte(l,.2,24,-20);golpe(l+.3*(cor('e')-l),-9,nombre='no lo dejan');tijera(l+.55*(cor('e')-l),-15,.4,'');tijera(l+.8*(cor('e')-l),-15,.4,'')
# 5 a ti tambien te dijeron
s_=pal('no sueñes')-.12;e=pal('Eso no es para')-.12;h=pal('Quédate ahí.')-.12;corte(cor('e'),.2,34,-21);brilla(cor('e')+.2,-17,.3,'un sueño');acorde(cor('e')+.2,s_-cor('e')-.25,-20,(60,64,67,72),21,2600);corte(s_,-.2,36,-21);tijera(s_+.42*(e-s_),-9,.2,'le cortan el sueño');triste(s_+.55*(e-s_),.9,-20);corte(e,.2,38,-20);golpe(e+.42*(h-e),-10,nombre='portazo');corte(h,-.2,40,-21);toque(h+.1,-12,0,.7,'maceta',3);vacio(h,cor('f')-.05,-26)
# 6 no eres chiquito: te tienen en una maceta
k=pal('es que te tienen')-.12;q=pal('en una maceta.')-.05;corte(cor('f'),.2,44,-20);sube(cor('f')+.2,k-cor('f')-.3,-20,120,600,7,0,'su sombra');corte(k,-.2,46,-20);temblor13(k+.1,q+.1,-21,'se raja',2);crac13(q+.1,-9,0,'se rompe la maceta',4,8);golpe(q+.12,-10);acorde(q+.2,cor('g')-q-.25,-16,(60,64,67,72,76),45,3000);alegre(q+.35,-16)
# 7 a tu amigo
u=pal('tu amigo…');j=pal('donde está.');corte(cor('g'),0,52,-22);envia(cor('g')+.35,u+.4);notif(pal('el que ya no cabe')+.1,-15);lat(j-.1,-12);lat(j+.5,-13)
redoble()
if __name__=='__main__':mezclar()
