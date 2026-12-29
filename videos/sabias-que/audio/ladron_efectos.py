"""Efectos y mezcla de EL PINGUINO LADRON.  python ladron_efectos.py carpeta_con_musica_y_voz salida
Un sonido por escena y ninguno repetido en serie: el nido, los robos y el va y viene suenan una vez cada uno."""
from tanda22 import *
C=lambda k:cor(k)
S=lambda q,n=0:pal(q,n)
def pied(t,g=-14,p=0,s=0,n=''):A(modal([420+40*s,980+30*s,2100],[.035,.02,.012],[1,.6,.35],.12,1.2,s),t,g,p,small=-15,name=n);A(sub(.08,210,110,.01,.03,1.7,.5),t,g-3,p)
def hielo(a,b,s=0):viento10(a,b,-32,s,'viento de hielo',220,1000)
def silba(t,m,d,g=-19,p=.2,n=''):   # silbido de quien se hace el tonto
    q=tt(d);f=440*2**((m-69)/12)*(1+.012*np.sin(TAU*6*q));A(fade(np.sin(TAU*np.cumsum(f)/SR)+.06*rng(int(t*50)).standard_normal(len(q)),.03,.06),t,g,p,small=-14,name=n)
# 1 a: te regala una piedra / pero no es suya
r=S('te regala')-.12;z=S('pero no es suya')-.14
hielo(0,C('b'),1);acorde(r+.05,z-r,-19,(60,64,67,72,76),7,3000,'¡un regalo!');corte(z,.2,3,-22);golpe(z+.42,-12,nombre='NO ES SUYA')
# 2 b: el nido / el que tiene mas
q=S('Y el que tiene')-.14;w=S('conquista')-.12
corte(C('b'),-.2,8,-24);[pied(C('b')+.25+.36*i,-17,-.3+.3*i,i,'caen piedritas' if i==0 else '') for i in range(3)];pop(S('de piedritas')-.1,-18,.9,'SU NIDO');corte(q,.2,10,-25);lat(w+.4,-14,'se enamora')
# 3 c: una por una / se va / llega y se las roba
u=S('una por una')-.12;v=S('Y cuando se va')-.14;l=S('este llega')-.12;y=S('y se las roba')-.12
hielo(C('c'),v,12);pasos(C('c')+.1,u-.1,.3,-24,-.4,.1,'pasitos en la nieve',4);pied(u+(v-u)/3*.42,-14,.1,2,'la pone en el nido')
tono(v+.35,.5,196,165,-22,.4,'se asoma');corte(l,-.3,16,-22);pasos(l+.1,y-.1,.17,-23,-.4,0,'de puntitas',5);tono(y+.12,.16,520,980,-18,.2,'se la lleva')
# 4 d: va y viene / como si nada
f=S('Y se queda ah')-.14;k=S('como si nada')-.12;L=(f-C('d'))/4
[A(barrido(.3,[(0,500+200*(i%2)),(.16,2300),(.3,700)],.8,[(0,0),(.13,1),(.3,0)],20+i),C('d')+L*i+L*.12,-19,.35*(-1)**i,name='va y viene' if i==0 else '') for i in range(4)]
corte(f,.2,24,-25);pop(f+.62*(k-f),-17,.7,'¿?');[silba(k+a,m,d,-20,.25,'silba, como si nada' if i==0 else '') for i,(a,m,d) in enumerate([(.12,79,.16),(.32,76,.16),(.52,72,.34)])]
# 5 e (sube la cancion): las tuyas / lo mismo / a otra persona
p=S('piedras robadas')-.12;a1=S('El mismo apodo')-.14;o=S('que le dec')-.12;x=S('a otra persona')-.12
corte(C('e'),.2,30,-25);madera(p+.05,-18,.2,1.3,'la etiqueta');notif(a1+.1,-19,-.2,1,'mi vida');corte(o,.4,34,-23);golpe(x+.12,-15,nombre='IGUALITOS')
# 6 f: no era un detalle / era usado
s=S('Era usado')-.12;A(sub(.18,190,80,.02,.05,2.,.5),s+.13,-10,small=-14,name='¡USADO!');golpe(s+.13,-10,nombre='golpe del sello');roce(s+.15,.14,-18,700,4200,0,33)
# 7 g: envíaselo / una cancion repetida
b=S('a tu amigo…')-.08;h=S('al que le dedicaron')-.12;j=S('repetida')-.12
corte(C('g'),.2,40,-25);toque(b+.2,-17,.1,1.1,'enviar');notif(b+.42,-20,.3,2,'enviado');A(barrido(.42,[(0,2400),(.42,300)],.6,[(0,0),(.08,1),(.42,0)],41),j-.05,-18,0,name='se regresa la canción')
redoble()
if __name__=='__main__':mezclar(sube=C('e')-.2)
