"""Efectos y mezcla de LA BABOSA SIN CUERPO.  python babosa_efectos.py carpeta_con_musica_y_voz salida
Un sonido por escena: el tapon cuando se quita la cabeza, el corazon que se queda latiendo, los dias que pasan y el cuerpo que crece."""
from tanda22 import *
C=lambda k:cor(k)
S=lambda q,n=0:pal(q,n)
def fondo_mar(a,b,g=-32,s=0,n=''):   # bajo el agua: ruido grave que respira
    d=b-a;x=norm(filt(rng(700+s).standard_normal(n_(d)),60,520));q=tt(d)[:len(x)];A(fade(x*(.7+.3*np.sin(TAU*.35*q+s)),.25,.25),a,g,name=n)
def burb(t,g=-20,p=0,n='',s=0,m=4):   # unas burbujas
    r=rng(900+s)
    for i in range(m):
        d=.06+.03*r.random();q=tt(d);f=np.linspace(420+260*r.random(),900+500*r.random(),len(q));A(fade(np.sin(TAU*np.cumsum(f)/SR)*np.exp(-q/.03),.003,.02),t+.075*i+.03*r.random(),g-i,p,small=-16,name=n if i==0 else '')
# 1 a: se quita la cabeza / y sigue viva
z=S('que se quita')-.14;v=S('y sigue viva')-.12
fondo_mar(0,C('b'),-31,0,'bajo el agua');burb(.25,-19,-.2,'burbujas',1);tono(z+.05,.24,150,420,-20,.4,'tira');pop(z+.31,-10,.75,'¡POP! se quita la cabeza');corte(v,.2,3,-24);pop(v+.14,-17,1.3,'¡Hola!')
# 2 b: se va caminando / el cuerpo y su corazon
d=S('Y deja atrás')-.14;h=S('el corazón adentro')-.12
fondo_mar(C('b'),C('c'),-32,3);A(barrido(.5,[(0,300),(.25,900),(.5,380)],.6,[(0,0),(.2,1),(.5,0)],12),C('b')+.35,-22,-.1,name='se arrastra');corte(d,-.2,14,-25);lat(d+.55,-14,'su corazón, solo');lat(h+.25,-12)
# 3 c: se mueve solo / dias, meses / ya no voltea
i_=S('Días.')-.12;e=S('Pero ella')-.14;w=S('ya no voltea')-.1
corte(C('c'),.2,20,-24);tono(C('c')+.5,.7,190,130,-23,.5,'se retuerce solo');[toque(i_+.12+j*(e-i_-.3)/4,-20,-.1+.1*j,.8+.08*j,'pasan los días' if j==0 else '',j) for j in range(4)];fondo_mar(e,C('d'),-31,6);triste(w-.2,1.,-22) if 'triste' in globals() else tono(w,.8,330,262,-22,.3,'ya no voltea')
# 4 d: come / tres semanas / corazon nuevo
a=S('Y a algunas')-.14;k=S('les crece')-.12;n_v=S('corazón nuevo')-.14
corte(C('d'),.2,26,-24);roce(C('d')+.25,.12,-19,900,4200,-.2,31,'muerde el alga');burb(C('d')+1.0,-21,.2,'',5,3);corte(a,.2,28,-26);crece(k-.9,max(.8,n_v-k+.6),-20,0,'le crece el cuerpo',4);acorde(n_v+.18,max(.9,C('e')-n_v-.3),-17,(57,64,69,73,76),33,2800,'corazón nuevo');lat(n_v+.3,-12)
# 5 e (sube la cancion): dejaste el corazon / con alguien que ya se fue
q=S('dejaste el')-.1;y=S('con alguien que')-.12
corte(C('e'),.2,40,-25);golpe(q+.02,-15,nombre='el hueco');pasos(y+.1,C('f')-.35,.42,-22,.1,.5,'se va',7)
# 6 f: no regreses / te va a crecer otro
r=S('No regreses')+.02;g2=S('A ti también')-.14;u=S('te va a crecer')-.05
madera(r+.05,-15,.3,.5,'NO REGRESES',8);corte(g2,-.2,44,-25);acorde(u,max(1.,C('g')-u-.2),-18,(55,59,62,67,71),47,2600,'te crece otro')
# 7 g: envíaselo
m=S('a ese amigo…')-.08;o=S('empezando de cero')-.1
corte(C('g'),.2,50,-25);toque(m+.2,-17,.1,1.1,'enviar');notif(m+.42,-20,.3,2,'enviado');pop(o+.05,-17,.8,'DÍA 1')
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2)
