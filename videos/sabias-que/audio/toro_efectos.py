"""Efectos y mezcla de EL TORO.  python toro_efectos.py carpeta_con_musica_y_voz salida"""
from tanda9 import *
def tela(t,g=-15,p=.3,k=1.,n=''):A(tomar('q_tela',0,.35,k),t,g,p,small=-12,name=n)
def bufa(t,g=-14,p=-.2,d=.4,n='',s=0):A(norm(filt(rng(990+s).standard_normal(n_(d)),160,2200))*env(d,[(0,0),(.03,1),(d*.4,.5),(d,0)]),t,g,p,small=-11,name=n);A(sub(.3,110,70,.05,.12,2.,.5),t,g-4,p)
def galope(a,b,g=-15,c=.36,p0=-.4,p1=.3,s=0,n=''):
    t=a;i=0
    while t<b-.1:
        for j,d in enumerate((0,.07,.15)):A(sub(.14,120-12*j,60,.02,.05,2.,.5),t+d,g-1.2*(j==1),lerp_(p0,p1,(t-a)/max(.1,b-a)),name=n if i==0 and j==0 else '');roce(t+d,.06,g-9,500,3000,0,s+i*3+j)
        t+=c;i+=1
lerp_=lambda a,b,u:a+(b-a)*u
def multitud(a,b,g=-34,s=0,n=''):   # publico lejano, hecho con ruido
    d=b-a;q=tt(d);A(norm(filt(rng(995+s).standard_normal(n_(d)),300,1700)*(.7+.3*np.sin(TAU*.7*q+s)*np.sin(TAU*.31*q)))*env(d,[(0,0),(min(.3,d*.3),1),(d*.85,1),(d,0)]),a,g,0,small=-15,name=n)
# 1 no le enoja el color rojo
n=pal('no le enoja');c=pal('color rojo');multitud(0,cor('b'),n='la plaza');golpe(0,-15,nombre='arranque');bufa(.35,-14,n='resopla');roce(.8,.25,-17,300,1800,-.2,1);roce(1.15,.25,-18,300,1800,-.2,2);pop(n+.1,-17,.8,'me da igual');camp(c,79,-20,.2,.8)
# 2 ni lo distingue; lo prende que se lo mueven
d=pal('lo distingue');l=pal('Lo que')-.12;m=pal('se lo mueven');corte(cor('b'),.2,8,-21);fila([d-.15+.12*i for i in range(3)],(67,63,60),-19,'sin rojo');corte(l,-.2,10);multitud(l,cor('c'),-34,2)
for i in range(6):tela(m-.1+.24*i,-15,.35,1.+.05*(i%2),'lo mueven' if i==0 else '')
bufa(m+.25,-13,-.2,.45,s=3);roce(m+.7,.2,-16,300,1800,-.2,4);golpe(m+.1,-15)
# 3 ignoro al de rojo quieto; persiguio a los que corrian
i_=pal('ignoró');q=pal('que estaba');p=pal('Y persiguió')-.12;r=pal('a los que');corte(cor('c'),.2,18);multitud(cor('c'),cor('d'),-34,4)
t=cor('c')+.4
while t<q+.6:A(sub(.16,110,58,.02,.06,2.,.5),t,-17,-.4+.5*(t-cor('c'))/3,name='pasa de largo' if t<cor('c')+.5 else '');t+=.42
pop(q+.4,-18,.8,'ni caso');corte(p,-.3,20,-15);galope(p+.1,cor('d')-.1,-13,.33,-.5,.1,30,'¡corre!');bufa(p+.3,-14,-.3,.35,s=5);sube(p+.2,1.2,-22,500,2600,23)
# 4 no era el color, era el movimiento
x=pal('No era');y=pal('Era el')-.12;z=pal('movimiento');corte(cor('d'),.2,28,-20);mal(x+.35,-17,'no era el color');corte(y,-.2,30,-18)
for i in range(5):tela(z-.15+.22*i,-14,.3*(-1)**i,1.+.06*i,'el movimiento' if i==0 else '')
acorde(z-.1,cor('e')-z+.1,-20,(60,63,67,70),31,2600)
# 5 ya estas tranquilo y te mueven el trapito
a=pal('Ya estás tranquilo');b=pal('y te mueven')-.12;k=pal('el trapito');L=[pal('Un like'),pal('Una historia'),pal('Un hola')];corte(cor('e'),0,38,-22)
for i,h in enumerate((72,76,79,76,72)):camp(a-.4+.28*i,h,-21,-.2+.1*i,.9,'en paz' if i==0 else '')
corte(b,.2,40,-20)
for i in range(3):tela(k+.2*i,-15,.35,1.05,'el trapito' if i==0 else '')
for i,h in enumerate(L):pop(h,-15,1.+.15*i,'notificación' if i==0 else '');camp(h+.04,84+2*i,-19,.3,.6);tela(h+.18,-19,.35,1.1)
lat(L[2]+.35,-14)
# 6 y ahi vas corriendo; la proxima, quedate quieto
v=pal('La próxima')-.12;w=pal('quédate quieto');corte(cor('f'),-.3,48,-16);galope(cor('f')+.1,v-.05,-14,.33,-.4,.4,50,'ahí vas');sube(cor('f')+.2,1.,-22,500,2500,49);corte(v,.2,52,-21);roce(v+.05,.4,-17,400,2600,-.1,53,'frena');tela(v+.5,-20,.4);tela(v+.9,-21,.4);pop(w,-17,1.1);acorde(w,cor('g')-w,-19,(60,64,67,72),51,2900,'quieto');respi(w+.4,-19,-.1,1.)
# 7 a tu amigo, el que siempre cae
u=pal('a tu amigo');e=pal('el que siempre')-.12;j=pal('siempre cae');corte(cor('g'),0,56,-22);envia(cor('g')+.35,u+.4);corte(e,.2,58,-22);amores(e+.2,4,-21,79);tono(j+.25,.4,420,220,-20,.4,'cayó');pop(j+.35,-19,.8)
redoble()
if __name__=='__main__':mezclar()
