"""Efectos y mezcla de LA CABRA.  python cabra_efectos.py carpeta_con_musica_y_voz salida"""
from tanda10 import *
def tumba(t,g=-11,n=''):   # se cae tiesa de lado
    A(modal([240,520,980],[.05,.03,.02],[1,.6,.3],.2,.6,3),t-.02,g-4);golpe(t,g,nombre=n);humo_(t+.03)
def humo_(t):roce(t,.35,-21,200,1600,0,9)
def campo_(a,b,g=-35,s=0.):amb('q_pajaros',a,b,g,500,8000,s)
# 1 se caen del susto pero no se desmayan
q=pal('se caen del susto');z=pal('no se desmayan');golpe(0,-15,nombre='arranque');campo_(0,cor('b'));balido(.5,-14,-.1,1.,'beee');A(B('q_boing'),q+.02,-17,0,small=-12);tumba(q+.5,-10,'se cae');pop(z,-15,1.3,'ojos abiertos');pop(z+.14,-16,1.5)
# 2 algo las asusta, se ponen tiesas y se van de lado
a=pal('Algo');b=pal('se ponen')-.12;l=pal('se van de lado');corte(cor('b'),.2,5);campo_(cor('b'),cor('c'),-36,2.);A(B('q_boing'),a+.2,-12,.4,small=-10,name='sale el susto');balido(a+.4,-13,-.2,.7,'¡beee!',1);corte(b,-.2,7,-21)
for i in range(6):madera(b+.2+.05*i,-20+.6*i,0,1.6,'se ponen tiesas' if i==0 else '',i)
tumba(l+.42,-10,'de lado')
# 3 despiertas, lo ven todo, no se pueden mover
d=pal('despiertas');v=pal('Lo ven todo');m=pal('no se pueden mover');corte(cor('c'),.2,10,-20);pop(d,-15,1.3,'despierta');camp(d+.1,79,-19,.2,.8);corte(v-.12,-.2,12,-22);aleteo9(v,v+.9,34,-22,.3,13,'pasa una mariposa');mal(m+.1,-17,'no se puede mover');tono(m+.2,.8,196,190,-23,.2)
# 4 a los pocos segundos se paran y siguen comiendo
c=pal('pocos segundos');p=pal('se paran');k=pal('siguen comiendo');corte(cor('d'),.2,16,-20)
for i in range(3):camp(c-.1+.38*i,72+2*i,-15,.2,.4,'tres, dos, uno' if i==0 else '')
corte(p-.12,-.2,18,-21);sube(p-.05,.5,-18,300,1700,19,0,'se para');balido(p+.45,-15,0,.8,'',2)
for i in range(4):A(tomar('q_mordida',0,.3,1.1+.1*(i%2)),k+.1+.24*i,-15,.1,small=-12,name='come' if i==0 else '')
# 5 a ti tambien: tenemos que hablar
h=pal('tenemos que hablar');s_=pal('Y te quedaste')-.12;n=pal('sin decir nada');corte(cor('e'),.2,22,-20);amb('q_ciudad',cor('e'),s_,-37,120,4000);corte(pal('Te dijo')-.12,-.2,24,-22);A(sub(.9,90,38,.02,.3,2.2,.4),h-.02,-7,name='tenemos que hablar');lat(h+.5,-11);corte(s_,.2,26,-23);vacio(s_,cor('f'),-32,(38,45,50));pasos(s_+.3,n+.7,.36,-18,-.1,.7,'se va',27);lat(n,-13);lat(n+.75,-14)
# 6 fue el susto; ya te puedes parar
i_=pal('no te importara');f=pal('el susto');r=pal('puedes parar');corte(cor('f'),.2,30,-20);A(tomar('q_lapiz',0,.35,1.),i_+.3,-17,.2,small=-12,name='tacha');corte(pal('Fue')-.12,-.2,32,-22);pop(f,-16,.9,'fue el susto');balido(f+.35,-19,.4,.7,'',3);corte(r-.5,.2,34,-20);sube(r-.1,.6,-18,300,2200,35,0,'se para');alegre(r+.35,-17);acorde(r+.3,cor('g')-r-.3,-18,(60,64,67,72,76),36,3300)
# 7 a tu amigo que se quedo congelado
u=pal('a tu amigo');w=pal('el que')-.12;j=pal('congelado');corte(cor('g'),0,42,-22);envia(cor('g')+.35,u+.4);corte(w,.2,44,-22);A(B('q_hielo'),w+.25,-17,.1,small=-12,name='congelado');A(B('q_hielo2'),j+.55,-15,0,small=-11,name='se rompe el hielo');pop(j+.7,-16,1.2)
redoble()
if __name__=='__main__':mezclar()
