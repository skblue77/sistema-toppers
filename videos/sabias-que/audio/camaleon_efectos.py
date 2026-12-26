"""Efectos y mezcla de EL CAMALEON.  python camaleon_efectos.py carpeta_con_musica_y_voz salida"""
from tanda8 import *
selva=lambda a,b,g=-34,s=0.,n='':amb('q_selva',a,b,g,300,8000,s,n)
def tinte(t,m=(60,64,67,72),g=-19,n='',up=1):   # cambio de color
    for i,k in enumerate(m if up else m[::-1]):camp(t+.06*i,k+12,g,-.3+.2*i,.8,n if i==0 else '')
    sube(t,.4,g-5,500 if up else 2200,2400 if up else 400,int(t*3))
# 1 casi nunca cambia de color para esconderse
c=pal('casi nunca');k=pal('cambia de');e=pal('para esconderse');selva(0,cor('b'),n='la selva');golpe(0,-15,nombre='arranque');A(tomar('q_boing',0,.3,1.3),.4,-20,-.2,small=-13);mal(c+.05,-18,'casi nunca');tinte(k,(60,63,67,70),-20,'cambia de color');pop(e,-17,.8,'no es camuflaje')
# 2 cambia para decir como se siente
d=pal('para decir');s=pal('cómo se siente');corte(cor('b'),.2,8);selva(cor('b'),cor('c'),-35,3.);tinte(cor('b')+.2,(60,64,67,72),-19);pop(d,-17,1.1,'dice');lat(s,-14,'lo que siente');amores(s+.2,3,-21,79)
# 3 si quiere pelear se enciende; si se rinde se pone oscuro
p=pal('quiere pelear');a=pal('se enciende');r=pal('Si se rinde')-.12;o=pal('se pone oscuro');corte(cor('c'),-.2,18);tono(p,.5,150,120,-19,.6,'retador');golpe(p+.05,-15);tinte(a-.05,(64,67,71,76),-16,'¡se enciende!');brilla(a+.2,-19);corte(r,.2,20,-21);tinte(o-.35,(55,58,62,65),-20,'se apaga',0);triste(o,.8,-22,'me rindo')
# 4 si alguien le gusta se llena de colores
g_=pal('le gusta');l=pal('se llena');corte(cor('d'),.2,28);selva(cor('d'),cor('e'),-35,6.);lat(g_,-14,'le gusta');amores(g_+.15,3,-20,79)
for i in range(3):tinte(l+.22*i,(60+2*i,64+2*i,67+2*i,72+2*i),-18-i,'de colores' if i==0 else '')
acorde(l,cor('e')-l,-20,(60,64,67,71,74),31,3400)
# 5 tu haces lo contrario
h=pal('lo contrario');n=pal('Por dentro')-.12;q=pal('te estás apagando');f=pal('Y por fuera')-.12;y=pal('carita feliz');t_=pal('Todo bien');corte(cor('e'),0,38,-22);pop(h,-18,.8,'al revés');corte(n,.2,40,-23);vacio(n,f,-32);tono(q,.8,400,130,-20,.3,'se apaga');lat(q+.3,-17);corte(f,-.2,41,-21);pop(y,-16,1.2,'carita feliz');alegre(y+.05,-20);pop(t_,-18,1.,'todo bien');mal(t_+.45,-24)
# 6 nadie va a adivinar tu color: dilo
v=pal('tu color');x=pal('Dilo');corte(cor('f'),.2,48,-22);vacio(cor('f'),x,-34)
for i in range(4):pop(cor('f')+.3+.25*i,-20,.8+.08*(i%2),'¿qué color?' if i==0 else '')
tic(v+.2,-20,.8);corte(x-.05,-.2,50,-19);golpe(x+.02,-13);tinte(x+.03,(60,64,67,72),-15,'¡dilo!');acorde(x,cor('g')-x,-18,(60,64,67,72,76),51,3600)
# 7 a esa persona que siempre dice que esta bien
u=pal('esa persona');z=pal('que siempre')-.12;b=pal('está bien');corte(cor('g'),0,56,-22);envia(cor('g')+.35,u+.35);corte(z,.2,58,-22);pop(z+.3,-18,1.,'estoy bien');lat(b,-15);tinte(b+.15,(60,64,67,72),-19,'un abrazo');amores(b+.4,4,-22,79)
redoble()
if __name__=='__main__':mezclar()
