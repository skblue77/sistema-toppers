"""Efectos y mezcla de EL PEZ GLOBO.  python globo_efectos.py carpeta_con_musica_y_voz salida"""
from tanda9 import *
def surco(a,b,paso=.2,g=-18,s=0,n=''):   # las aletas abren la arena
    t=a;i=0
    while t<b:roce(t,.16,g,450,3400,.3*np.sin(i*.7),s+i,n if i==0 else '');t+=paso;i+=1
# 1 hace dibujos en la arena para enamorar
k=pal('que hace dibujos');q=pal('para enamorar');fondo_mar(0,cor('b'),-31,0,'bajo el agua');golpe(0,-15,nombre='arranque');bur(.35,-18,.3,.1,.8,'burbujas');bur(1.0,-21,-.2,.2,.6);corte(k-.15,.2,3,-20);surco(k,q-.05,.19,-17,1,'dibuja en la arena');camp(q,84,-18,0,1.,'listo');amores(q+.1,3,-20,79)
# 2 mide doce centimetros; hace un circulo de dos metros
d=pal('doce');h=pal('Y hace')-.12;m=pal('dos metros');corte(cor('b'),.2,8,-21);fondo_mar(cor('b'),cor('c'),-32,2);roce(d-.1,.25,-17,1200,7000,0,9,'la regla');tic(d+.15,-18,1.2);corte(h,-.2,10,-18);tono(h+.05,.6,420,170,-20,.4,'enorme');golpe(h+.5,-14);sube(m-.1,.4,-21,500,2200,11);camp(m+.25,79,-19,.3,.9,'dos metros')
# 3 tarda mas de una semana, nadando, solo con sus aletas
n=pal('Nadando')-.12;a=pal('sus aletas');corte(cor('c'),.2,18,-21);fondo_mar(cor('c'),cor('d'),-32,4);L=n-cor('c')-.15
for i in range(9):A(B('q_pagina',a=0,b=.18),cor('c')+.05+L*i/9,-21,.1*(-1)**i,small=-14,name='pasan los días' if i==0 else '')
surco(cor('c')+.1,n,.22,-21,20);corte(n,.2,20,-21);surco(n+.1,cor('d')-.1,.13,-16,40,'aletea en la arena');bur(a,-21,.3,.1,.6);pop(a+.05,-18,1.1)
# 4 llega ella, lo revisa y decide si se queda
l=pal('llega ella');r=pal('lo revisa');y=pal('y decide')-.12;s=pal('si se queda');corte(cor('d'),-.2,28,-21);fondo_mar(cor('d'),cor('e'),-32,6);bur(l-.1,-19,.5,.1,.7,'llega ella');viaja(l-.1,.7,-22,500,1500,.7,.2);tic(r,-19,1.1);tic(r+.35,-20,1.2);tono(r,.6,260,330,-23,.4,'lo revisa');corte(y,.2,30,-22)
for i in range(4):tic(y+.2+.22*i,-19,1.+.1*(i%2))
lat(s-.35,-16,'decide');alegre(s+.2,-17,'se queda');amores(s+.35,3,-20,79);acorde(s+.2,cor('e')-s-.2,-21,(60,64,67,72),31,3000)
# 5 hiciste algo asi de grande, con todo; ni volteo
g=pal('así de grande');c=pal('Con todo')-.12;e=pal('Y esa persona')-.12;v=pal('ni volteó');corte(cor('e'),0,38,-21);A(B('q_pagina'),g-.2,-16,0,small=-12,name='el cartel');alegre(g-.05,-18,'así de grande');amores(g+.2,4,-22,79);corte(c,-.2,40,-19);lat(c+.15,-12,'con todo');brilla(c+.2,-19);corte(e,.2,42,-22);pasos(e+.1,cor('f')-.15,.36,-17,.1,.8,'pasa de largo',43);triste(v,1.1,-20,'ni volteó');mal(v+.1,-23)
# 6 no estaba feo; no era para ella; haz otro
w=pal('No estaba feo');x=pal('No era para')-.12;z=pal('Haz otro')-.12;corte(cor('f'),.2,48,-21);fondo_mar(cor('f'),cor('g'),-32,8);brilla(w+.3,-17,0,'hermoso');corte(x,.2,50,-22);viaja(x+.15,.8,-22,1300,500,.2,.8,'se va');bur(x+.3,-21,.5,.1,.6);corte(z,-.2,52,-19);surco(z+.15,cor('g')-.15,.14,-16,80,'haz otro');fila([z+.2+.16*i for i in range(6)],(60,62,64,67,69,72),-19);acorde(z+.2,cor('g')-z-.2,-20,(60,64,67,72,76),53,3200)
# 7 a tu amigo, el que siempre da todo
u=pal('a tu amigo');o=pal('el que siempre')-.12;j=pal('siempre da todo');corte(cor('g'),0,56,-22);envia(cor('g')+.35,u+.4);corte(o,.2,58,-22);lat(j,-13,'da todo');brilla(j+.15,-19);amores(j+.3,4,-21,79)
redoble()
if __name__=='__main__':mezclar()
