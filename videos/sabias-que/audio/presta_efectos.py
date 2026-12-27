"""Efectos y mezcla de HOY NO PRESTES NADA (28 de diciembre, los Santos Inocentes).  python presta_efectos.py carpeta_con_musica_y_voz salida"""
from tanda22 import *
C=lambda k:cor(k)
def boing(t,g=-13,p=0,k=1.,n='boing'):
    """resorte: tono que cae y se bambolea"""
    d=.5;q=tt(d);f=(150+190*np.exp(-q/.09))*k*(1+.16*np.sin(TAU*(17-9*q)*q)*np.exp(-q/.28));h=np.cumsum(f)/SR
    A(norm(fade((np.sin(TAU*h)+.35*np.sin(TAU*2*h)+.14*np.sin(TAU*3*h))*np.exp(-q/.16),.003,.05)),t,g,p,small=-12,name=n)
def silfer(t,d=.45,g=-15,p=0,sube=1,n='silbato de feria'):
    """silbato de embolo: se desliza hacia arriba o hacia abajo"""
    q=tt(d);u=q/d;u=u if sube else 1-u;f=620*2**(1.25*u**1.3)*(1+.012*np.sin(TAU*6.5*q));h=np.cumsum(f)/SR
    y=np.sin(TAU*h)+.12*np.sin(TAU*2*h)+.05*norm(filt(rng(int(t*53)).standard_normal(len(q)),900,3000));A(norm(y)*env(d,[(0,0),(.03,1),(d*.8,.8),(d,0)]),t,g,p,small=-13,name=n)
def circo(a,b,g=-19,n='tambor de circo',plat=1,s=0):
    """redoble suave de caja que crece; al final, un platillo chico"""
    d=b-a;y=np.zeros(n_(d)+n_(.1));r=rng(2200+s);x=0.
    while x<d-.02:
        i=int(x*SR);m=n_(.07);z=norm(filt(r.standard_normal(m),700,5200))*np.exp(-tt(.07)[:m]/.018)+.6*np.sin(TAU*190*tt(.07)[:m])*np.exp(-tt(.07)[:m]/.02);e=(.35+.65*(x/d)**1.5)*r.uniform(.75,1.);y[i:i+m]+=z[:len(y[i:i+m])]*e;x+=.042*r.uniform(.93,1.07)
    A(norm(y),a,g,.1,small=-14,name=n)
    if plat:A(norm(filt(r.standard_normal(n_(.8)),3500,11000))*env(.8,[(0,0),(.004,1),(.12,.4),(.8,0)]),b,g+1,.1,small=-13)
def arrullo(t,g=-15,p=0,k=1.,n='arrullo',triste_=0):
    """cu-cuuu-cu de paloma: soplo redondo y grave que ronronea"""
    for t0,d,f0,f1,v in[(0,.2,430,500,.7),(.25,.42,520,470,1.),(.72,.22,440,400,.6)]:
        d_=d*(1.25 if triste_ else 1);q=tt(d_);f=np.interp(q/d_,[0,.35,1],[f0,f1+30,f1*(.86 if triste_ else .97)])*k;h=np.cumsum(f)/SR
        y=(np.sin(TAU*h)+.22*np.sin(TAU*2*h)+.06*np.sin(TAU*3*h))*(1-.35*(.5+.5*np.sin(TAU*27*q)));A(fade(y*env(d_,[(0,0),(d_*.25,1),(d_*.7,.85),(d_,0)]),.01,.03),t+t0*(1.2 if triste_ else 1),g+20*np.log10(v),p,small=-13,name=n if t0==0 else '')
def coplita(t,g=-17,n='la cancioncita',paso=.17,p=.1):
    """tonadita burlona de flauta de juguete (melodia propia)"""
    for i,m in enumerate((72,76,79,76,72,74,71,72)):
        d=paso*1.05;q=tt(d);f=440*2**((m-69)/12)*(1+.006*np.sin(TAU*6*q));h=np.cumsum(f)/SR;A((np.sin(TAU*h)+.18*np.sin(TAU*3*h))*env(d,[(0,0),(.015,1),(d*.7,.7),(d,0)]),t+i*paso,g,p*(-1)**i,small=-14,name=n if i==0 else '')
def sirena(a,b,g=-21,n='alarma'):
    """alarma de juguete: dos notas redondas que se turnan"""
    for i,t in enumerate(np.arange(a,b-.12,.24)):tono(t,.22,880 if i%2 else 660,870 if i%2 else 655,g,.25,n if i==0 else '',.25*(-1)**i)
S1b=pal('ni un lápiz')-.12;S2b=pal('Hay lugares')-.14;S3b=pal('que te dejaste')-.1;S4b=pal('El día en que')-.14;S5b=pal('La tuya')-.14;S6b=pal('Y ni inocente')-.14;S7b=pal('el más inocente')-.14
# 1 el amigo que pide; billete, cargador y lapiz
b=pal('Ni dinero')-.04;g_=pal('ni el cargador')-.04;golpe(0,-13,nombre='arranque');silfer(.12,.4,-16,.3,1,'estira la mano');boing(.75,-15,-.3,1.1,'abraza sus cosas');jiji(1.45,-19,.4,'el amigo sospechoso',.9,4)
pop(b,-14,.8,'billete');dinero(b+.02,-18,-.3,'');mal(b+.3,-13,'tachado');pop(g_,-14,1.,'cargador');mal(g_+.42,-13,'tachado')
corte(S1b,.2,3,-21);sirena(S1b+.1,C('b')-.1,-21);clon(S1b+.12,-14,1.3,0,'candado');brilla(S1b+.3,-19,0,'el lápiz en su vitrina');mal(pal('ni un lápiz')+.62,-12,'ni el lápiz')
# 2 ¿que dia es?; se lleva todo; la casa vacia
w=pal('¿Sabes qué día')+.3;r=pal('lo que prestas hoy')-.1;v=pal('ya no te lo')-.04;corte(C('b'),.2,8,-21);boing(C('b')+.12,-14,0,.9,'el calendario tapado');pop(w,-14,1.1,'¿hoy?');jiji(w+.2,-18,.4,'se ríe',1.1,4)
corte(S2b,-.2,10,-22);pop(S2b+.05,-15,.8,'mañana te lo traigo');jiji(S2b+.5,-20,.2,'',.95,3);silfer(r-.05,.34,-17,0,1,'se echa todo encima');timbre(r+.3,-20,0,'la bicicleta');corredores(r+.32,v+.12,-16,'se va corriendo',-.2,.8,.12);aire(v-.05,.5,-18,500,2600,.7,5,'desaparece');golpe(v+.05,-12,nombre='casa vacía');noche(v+.3,C('c'),-27,2,'grillos');boing(v+.95,-17,0,.7,'¿cuál mañana?')
# 3 la palomita canta; el monigote en la espalda
q=pal('inocente palomita')-.08;z=pal('que te dejaste')+.42;corte(C('c'),.2,14,-21);[aletazo(C('c')+.05+.16*i,-15,.2*(-1)**i,'aletea' if i==0 else '',i) for i in range(3)];arrullo(C('c')+.35,-14,0,1.,'arrullo');coplita(q,-16);publico(C('c'),S3b,-26,4,'la bola de amigos')
corte(S3b,-.2,16,-22);circo(S3b+.05,z,-19);silfer(z-.28,.3,-16,0,0,'se voltea');guantazo(z+.02,-11,0,'monigote pegado');risas(z+.12,-14,'¡inocente!',.2);jiji(z+.35,-17,-.5,'',1.1,6);aletazo(z+.2,-17,.6,'',5)
# 4 28 de diciembre; todos te quieren ver la cara
x=pal('28 de diciembre')+.2;y=pal('te quieren ver')-.1;corte(C('d'),.2,20,-21);circo(C('d')+.02,x,-18,'redoble',1,3);rompe(x,-13,0,'se despega');golpe(x+.42,-10,nombre='28');alegre(x+.45,-19,'santos inocentes');[aletazo(x+.2+.15*i,-17,.4,'',i+3) for i in range(4)]
corte(S4b,-.2,22,-21);[boing(S4b+d,-15,p,k,'llegan todos' if i==0 else '') for i,(d,p,k) in enumerate([(.08,-.5,1.2),(.22,.5,1.),(.36,-.7,.85),(.5,.7,1.1)])];publico(S4b+.2,C('e'),-23,6,'el montón');foto(y-.05,-14,.4,'foto');silfer(y+.15,.6,-16,-.2,1,'la lupa');foto(y+.75,-15,-.4,'');risas(y+.85,-17,'risas')
# 5 la broma de hoy dura un dia; la tuya, meses
h=pal('dura un día')-.06;m=pal('duró meses')-.1;corte(C('e'),.2,30,-22);campo(C('e'),S5b,-27);risas(C('e')+.12,-19,'se ríen juntos',.2);tono(C('e')+.15,1.5,330,520,-25,.2,'cruza el sol');camp(h,79,-14,.1,.9,'un día');camp(h+.02,72,-16,.1,.9)
corte(S5b,-.2,32,-22);vacio(S5b,C('f'),-29,(45,52,57),'cambia el tono');T_=[S5b+.12+(i+1)/8*(m+.75-S5b) for i in range(8)];[hoja(t,-15,.4*(-1)**i,'se van los meses' if i==0 else '') for i,t in enumerate(T_)];let(m+.35,-14,'baja la máscara');triste(m+.45,.8,-19)
# 6 le prestaste el corazon; sin devolver; la palomita
k=pal('Le prestaste')+.42;o=pal('Y ni inocente')+.4;j=pal('te dijo')-.12;corte(C('f'),.2,40,-22);lat(C('f')+.2,-11,'su corazón');acorde(C('f')+.2,S6b-C('f')-.3,-19,(57,60,64,69),44,2300,'lo entrega');hoja(k,-16,.1,'el recibo');lat(k+.45,-13)
corte(S6b,-.2,42,-22);viento10(S6b,C('g'),-25,7,'la noche');[patita(S6b+.12+.14*i,-19,.6-.05*i,i,'llega la palomita' if i==0 else '') for i in range(6)];golpe(o+.05,-10,nombre='SIN DEVOLVER');arrullo(j-.55,-16,.2,.86,'arrullo triste',1);aletazo(j,-15,.1,'lo tapa con el ala',7);gotas(o+.5,2,-22,-.2)
# 7 a tu amigo, el mas inocente
u=pal('a tu amigo…')+.12;l=S7b+.45;corte(C('g'),0,56,-22);envia(u+.05,S7b+.3);notif(S7b+.12,-14);pop(l+.1,-15,.9,'¡qué risa!');risas(l+.1,-17,'se ríe',-.3);boing(l+.45,-16,.4,.95,'el monigote en el espejo');arrullo(l+.55,-19,.4,1.15,'la palomita se ríe')
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2)
