"""Efectos y mezcla de LO PENDIENTE.  python pendiente_efectos.py carpeta_con_musica_y_voz salida"""
from tanda8 import *
def pieza(t,g=-16,p=0,k=1.,n=''):A(modal(np.array([700,1250,2100])*k,[.035,.02,.012],[1,.6,.3],.12,.7,int(t*31)),t,g,p,small=-12,name=n)   # pieza de rompecabezas
def campa(t,g=-15,n=''):   # campanilla de escritorio
    A(modal(np.array([2100,4350,6900]),[.5,.3,.15],[1,.5,.25],1.2,.3,7),t,g,.2,small=-11,name=n)
# 1 le cuesta dejar algo a medias
m=pal('a tu mente');c=pal('le cuesta');a=pal('a medias',0);golpe(0,-15,nombre='arranque')
for i in range(3):pieza(.25+.22*i,-17,.15*(-1)**i,1+.06*i,'arma el corazón' if i==0 else '')
glup(m+.05,-17,0,1.1,'tu mente');tono(c,.5,260,360,-20,.5,'le cuesta');mal(a+.1,-19,'falta una');pop(a+.1,-19,.7)
# 2 los interrumpian justo a la mitad
i_=pal('Los interrumpían');j=pal('justo');corte(cor('b'),.2,8)
for i in range(int((i_-cor('b')-.3)/.3)):pieza(cor('b')+.3+.3*i,-18,.15*(-1)**i,1+.04*i,'arman' if i==0 else '')
campa(i_+.02,-14,'¡alto!');pop(i_+.1,-16,1.1);campa(i_+.4,-17);sube_num(j,j+.7,7,-22,'50 %');mal(j+.8,-19)
# 3 regresaban solitos a terminar
r=pal('regresaban');t_=pal('a terminar');corte(cor('c'),.2,18);pasos(cor('c')+.3,r-.3,.3,-19,.1,.7,'el doctor se va',19);pop(r,-19,.9,'psst');pasos(r+.05,t_-.1,.2,-20,-.4,0,'de puntillas',25)
for i in range(4):pieza(t_-.05+.17*i,-16,.1*(-1)**i,1+.07*i,'termina' if i==0 else '')
camp(t_+.65,84,-17,.1,1.)
# 4 nadie se los pedia
corte(cor('d'),-.2,28);alegre(cor('d')+.25,-17,'¡listo!');brilla(cor('d')+.5,-19);pop(cor('d')+.5,-18,1.)
# 5 por eso vuelves a ese chat, a esa cancion, a esa platica
h=pal('a ese chat');s=pal('A esa canción')-.12;q=pal('A esa plática')-.12;n=pal('que nunca tuvieron');corte(cor('e'),0,38,-22);noche(cor('e'),s,-34)
for i in range(3):pop(h-.35+.3*i,-19,.9+.08*i,'el chat' if i==0 else '')
corte(s,.2,40,-22);A(B('q_casete',a=0,b=.4),s+.1,-18,0,small=-13,name='esa canción')
for i,k in enumerate((67,64,60,64,67,72)):camp(s+.3+.2*i,k,-19,-.2+.08*i,.9)
corte(q,.2,42,-23);vacio(q,cor('f'),-33);pop(q+.35,-19,.8,'tenía que decirte');triste(n+.2,1.,-22,'nunca pasó')
# 6 se quedo a medias; ponle tu el punto final
z=pal('no lo superes');e=pal('Es que se')-.12;d=pal('a medias',1);p=pal('Ponle tú')-.12;f=pal('el punto');corte(cor('f'),.2,48,-22);mal(z,-20);corte(e,.2,50,-22);pieza(e+.3,-17);pieza(d,-16,.1,.8,'a medias');lat(d+.3,-16);corte(p,-.2,52,-20);A(B('q_lapiz',a=0,b=.6),p+.25,-18,.1,small=-12,name='el plumón');golpe(f+.1,-12);tic(f+.08,-13,.9);acorde(f+.1,cor('g')-f-.15,-18,(60,64,67,72),53,3400,'punto final');brilla(f+.2,-19)
# 7 a quien dejo algo a medias contigo
u=pal('a quien');b=pal('a medias',2)-.12;corte(cor('g'),0,56,-22);envia(cor('g')+.35,u+.6);corte(b,.2,58,-22);pieza(b+.55,-14,0,1.1,'la última pieza');brilla(b+.6,-18);amores(b+.7,5,-21,79)
redoble()
if __name__=='__main__':mezclar()
