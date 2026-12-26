"""Efectos y mezcla de EL CAIMAN.  python caiman_efectos.py carpeta_con_musica_y_voz salida"""
from tanda9 import *
pan_=lambda a,b,g=-34,s=0.,n='':(amb('q_selva',a,b,g,300,8000,s,n),noche(a,b,g-4,int(s)))
# 1 lloran de verdad mientras comen
l=pal('lloran de verdad');m=pal('mientras comen');pan_(0,cor('b'),n='el pantano');golpe(0,-15,nombre='arranque');gotas(l+.05,4,-17,0,.2,'llora');tono(l,.7,330,220,-23,.3)
for i in range(3):mord(m+.05+.36*i,-13-i,0,.85,'come' if i==0 else '')
# 2 un cientifico grabo a siete; a cinco se les salieron
s=pal('a siete');c=pal('A cinco')-.12;v=pal('se les salieron');corte(cor('b'),.2,8);pan_(cor('b'),c,-35,3.);A(B('q_camara'),cor('b')+.3,-18,-.4,small=-12,name='graba');pop(s,-17,1.,'siete');mord(s+.4,-17,.3,1.1);mord(s+.75,-18,.4,1.2);corte(c,-.2,10)
fila([c+.35+.14*i for i in range(5)],(60,62,64,67,72),-18,'cinco lloran');gotas(v+.2,5,-19,0,.17)
# 3 no es tristeza; parece que es el aire que soplan al morder
n=pal('no es tristeza');p=pal('Parece que')-.12;a=pal('el aire');k=pal('al morder');corte(cor('c'),.2,18,-21);pan_(cor('c'),cor('d'),-35,6.);mal(n+.1,-18,'no es tristeza');corte(p,.2,20,-22);roce(a+.05,.7,-15,500,4200,0,21,'el aire');sube(a+.1,.6,-22,400,1900,22);gotas(a+.6,3,-20);mord(k,-13,0,.8);mord(k+.38,-15,0,.85)
# 4 llora y sigue mordiendo
q=pal('sigue mordiendo');corte(cor('d'),-.2,28,-20);gotas(cor('d')+.35,3,-18)
for i in range(4):mord(q+.02+.28*i,-12-i*.8,.1*(-1)**i,.8+.03*i,'ñam' if i==0 else '')
crac(q+.15,-20,3)
# 5 a ti tambien te lloraron: ya voy a cambiar; y te volvieron a morder
t_=pal('te lloraron');y=pal('ya voy a');w=pal('Y te volvieron')-.12;x=pal('a morder');corte(cor('e'),0,38,-22);vacio(cor('e'),w,-34);gotas(t_,5,-18,.25,.2,'te lloraron');corte(pal('Te dijeron')-.12,.2,39,-23);pop(y,-18,.9,'ya voy a cambiar');amores(y+.5,2,-23,79);corte(w,-.2,40,-18);mord(x,-11,.2,.75,'otra vez');mord(x+.36,-13,.2,.8);crac(x+.1,-16,5);golpe(x,-14)
# 6 no mires las lagrimas; mira si ya solto
f=pal('No mires');z=pal('Mira…')-.12;o=pal('si ya soltó');corte(cor('f'),.2,48,-21);gotas(cor('f')+.2,3,-20);mal(f+.4,-19,'no');corte(z,.2,50,-21);tic(z+.3,-19,1.2);pop(o,-15,1.3,'¡soltó!');brilla(o+.1,-18);acorde(o,cor('g')-o,-19,(60,64,67,72,76),51,3200);lat(o+.45,-15)
# 7 a tu amigo, el que siempre perdona
u=pal('a tu amigo');e=pal('el que siempre')-.12;j=pal('siempre perdona');corte(cor('g'),0,56,-22);envia(cor('g')+.35,u+.4);corte(e,.2,58,-22);amores(e+.25,3,-21,79);tono(j+.35,.35,300,220,-21,.4,'…otra vez');gotas(j+.55,2,-22,.3)
redoble()
if __name__=='__main__':mezclar()
