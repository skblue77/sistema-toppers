"""Efectos y mezcla de LA TORRE (Pisa).  python pisa_efectos.py carpeta_con_musica_y_voz salida"""
from tanda13 import *
# 1 lo que la enchueco tambien la salvo
n=pal('también la salvó')-.12;golpe(0,-15,nombre='arranque');campo(0,n,-32,1);sube(.5,1.0,-17,300,140,1,0,'se ladea');[madera(.6+.22*i,-17,.1,.5+.05*i,'cruje' if i==0 else '',i) for i in range(4)];corte(n,.2,3,-20);jalea(n+.15,-13,0,'suelo blandito');alegre(n+.45,-17)
# 2 suelo muy blando; se ladea antes de terminarla
s=pal('un suelo muy blando.');l=pal('Y se empezó')-.12;z=pal('antes de');corte(cor('b'),.2,8,-20);[madera(cor('b')+.2+.24*i,-15,.3*(-1)**i,1+.1*(i%2),'construyen' if i==0 else '',i) for i in range(int((s-cor('b')-.2)/.24))];jalea(s,-11,0,'blandito');jalea(s+.5,-16,0,'',.85);corte(l,-.2,10,-20);sube(l+.3,.9,-15,420,170,11,0,'se ladea');jalea(l+.5,-15,0,'',.8);[madera(l+.35+.2*i,-15,.1,.5+.04*i,'',i) for i in range(4)];mal(z,-15,'sin terminar')
# 3 los terremotos y no se cayo
q=pal('los terremotos.');c4=pal('Por lo menos');y=pal('y no se cayó')-.12;corte(cor('c'),.2,14,-20);temblor13(q-.2,y+.1,-12,'terremoto',1);[golpe(c4+.3*i,-13,nombre='cuatro' if i==0 else '') for i in range(4)];loza(c4+.7,-15,.4,'se cae la casa',3);corte(y,-.2,16,-19);acorde(y+.1,cor('d')-y-.1,-18,(60,64,67,72),17,2800);alegre(y+.25,-17,'de pie')
# 4 el suelo la protegio
b=pal('suelo blandito…');p=pal('la protegió.');corte(cor('d'),.2,20,-20);temblor13(cor('d')+.05,p,-21,'',3);jalea(b,-12,0,'la abraza');jalea(b+.55,-14);acorde(p-.05,cor('e')-p,-18,(57,64,69,73),21,2700);amores(p+.1,5,-19)
# 5 muy sensible, todo te afecta, lloras por todo
m=pal('muy sensible.');t_=pal('Que todo te')-.12;h=pal('Que lloras')-.12;corte(cor('e'),.2,34,-21);pop(m-.15,-15,1.,'qué sensible');pop(m+.35,-15,1.2);corte(t_,-.2,36,-21);[golpe(t_+.35+.22*i,-17,nombre='le pega' if i==0 else '') for i in range(4)];lat(t_+1.0,-13);corte(h,.2,38,-21);gotas(h+.2,5,-17,-.2,.2,'llora');notif(h+.55,-19,.4)
# 6 te hace tambalear; te mantiene de pie
w=pal('tambalear…');x=pal('es lo que te mantiene')-.12;d=pal('de pie.');corte(cor('f'),.2,44,-20);viento10(cor('f')+.1,x,-21,8,'viento');tono(w-.1,.6,330,230,-19,.3,'tambalea');tono(w+.45,.5,250,360,-20,.3);corte(x,-.2,46,-20);acorde(x+.1,cor('g')-x-.1,-18,(60,64,67,71,76),47,3000);golpe(d,-12,nombre='de pie');alegre(d+.1,-17)
# 7 a esa persona
u=pal('esa persona…');j=pal('el corazón blandito.');corte(cor('g'),0,52,-22);envia(cor('g')+.35,u+.4);notif(pal('que tiene')+.1,-15);lat(j+.1,-12);lat(j+.8,-13)
redoble()
if __name__=='__main__':mezclar()
