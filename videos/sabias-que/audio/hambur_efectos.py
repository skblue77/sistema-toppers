"""Efectos y mezcla de LAS HAMBURGUESAS.  python hambur_efectos.py carpeta_con_musica_y_voz salida"""
from tanda11 import *
# 1 al futbolista le regalaban hamburguesas de niño
r=pal('le regalaban')-.12;n=pal('era niño');golpe(0,-15,nombre='arranque');publico(0,r,-22,1,'el estadio');aire(.45,.35,-15,600,2600,0,2,'salta');pelota(1.0,-11,0,'patea');silbido(1.25,-20,.4,'pito');corte(r,.2,3,-20);roce(r+.15,.3,-18,800,5000,.2,4,'la bolsa de papel');alegre(r+.35,-18,'hamburguesas');sube(n-.2,.5,-20,300,1500,5);pop(n+.1,-15,1.3,'era niño')
# 2 lejos de su familia, con hambre, pedia las que sobraban
h=pal('De noche,')-.12;p=pal('y pedía')-.12;x=pal('con hambre');s=pal('las que sobraban.');corte(cor('b'),.2,8,-20);triste(pal('lejos')+.2,1.,-20,'lejos de casa');corte(h,-.2,10,-21);noche(h,cor('c'),-34,2)
for i in range(2):A(norm(filt(np.sin(TAU*np.cumsum(62+22*np.sin(TAU*5*tt(.5)))/SR)*(1+.5*np.sin(TAU*17*tt(.5))),45,500))*env(.5,[(0,0),(.1,1),(.35,.8),(.5,0)]),x+.05+.6*i,-14,0,small=-12,name='le ruge la panza' if i==0 else '')
corte(p,.2,12,-21);pop(s,-16,1.,'¿le sobró una?')
# 3 unas muchachas siempre le daban
d=pal('siempre le daban');corte(cor('c'),.2,16,-20);A(modal(np.array([1560,2340,3900]),[.35,.2,.1],[1,.6,.3],.3,.4,17),cor('c')+.15,-18,.3,small=-12,name='campanita del local');roce(d-.05,.3,-17,800,5000,.1,18,'le dan la bolsa');alegre(d+.2,-17,'siempre le daban');mord(d+.75,-14,-.2,1.,'come');amores(d+.5,3,-20,76)
# 4 ya famoso las mando a buscar, y encontro a una
m=pal('mandó a buscar.');e=pal('Y a una,')-.12;w=pal('la encontró.');corte(cor('d'),.2,22,-20);publico(cor('d'),e,-28,3,'el estadio')
for i in range(3):A(B('q_camara'),cor('d')+.35+.3*i,-17,.3*(-1)**i,small=-13,name='fotos' if i==0 else '')
notif(m,-15,.2,0,'se busca');corte(e,-.2,24,-21);sube(w-.45,.5,-19,300,2000,25);acorde(w,cor('e')-w,-17,(60,64,67,72,76),26,3200,'la encontró');brilla(w+.1,-18)
# 5 tu tambien tuviste a alguien asi
y=pal('Te ayudó')-.12;z=pal('Y nunca')-.12;k=pal('te lo cobró.');corte(cor('e'),.2,30,-21);acorde(pal('tuviste a alguien'),1.3,-20,(60,64,67),31,2400,'alguien así');corte(y,-.2,32,-22);[tic(y+.2+.18*i,-18,.8+.1*i,.1) for i in range(3)];roce(pal('no tenías nada.')-.1,.4,-18,600,3600,.2,34,'te da la mano');corte(z,.2,36,-22);A(tomar('q_monedas',0,.6,1.),z+.3,-18,.2,small=-12,name='la cuenta');clon(k,-13,1.,0,'no te cobró')
# 6 buscalo, dale las gracias
g_=pal('Dale')-.12;t_=pal('que sea tarde.');b=pal('Búscalo.');corte(cor('f'),.2,40,-20);teclas(b+.1,4,-18,.1,'lo busca');pip(b+.75,-18,.3,440,'llama');corte(g_,-.2,42,-21);pop(pal('las gracias…'),-15,1.,'gracias');acorde(pal('las gracias…')+.1,1.6,-18,(60,64,67,72),43,2900);tono(t_,.7,262,247,-22,.25);lat(t_+.2,-13)
# 7 a esa persona que te dio la mano
u=pal('a esa persona…');j=pal('te dio la mano');corte(cor('g'),0,46,-22);envia(cor('g')+.35,u+.4);notif(j-.2,-15);lat(j+.3,-14);camp(j+.4,84,-18,0,.9)
redoble()
if __name__=='__main__':mezclar()
