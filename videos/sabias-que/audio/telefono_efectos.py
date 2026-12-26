"""Efectos y mezcla de EL TELEFONO.  python telefono_efectos.py carpeta_con_musica_y_voz salida"""
from tanda10 import *
def ring(t,g=-16,p=0,n='',d=.55):   # timbre viejo
    q=tt(d);y=(np.sin(TAU*1420*q)+.7*np.sin(TAU*1790*q)+.3*np.sin(TAU*2900*q))*(.5+.5*np.sign(np.sin(TAU*22*q)));A(norm(y)*env(d,[(0,0),(.01,1),(d-.12,.8),(d,0)]),t,g,p,small=-13,name=n)
def cuelga(t,g=-14,n=''):clon(t,g,1.5,0,n);A(modal([1420,1790],[.25,.2],[1,.6],.7,.2,3),t+.02,g-9)
# 1 un telefono sin linea para llamar a los que ya no estan
q=pal('sin línea');z=pal('a los que ya');golpe(0,-15,nombre='arranque');viento10(0,cor('b'),-31,1,'el jardín');ring(.45,-17,.1,'suena una vez');mal(q+.25,-17,'sin línea');acorde(z-.1,1.8,-19,(57,60,64,69),3,2400,'los que ya no están');lat(z+.2,-15)
# 2 lo puso en su jardin cuando murio su primo
a=pal('en su jardín');b=pal('cuando murió')-.12;corte(cor('b'),.2,5);amb('q_pajaros',cor('b'),b,-34,500,8000);sube(cor('b')+.1,.5,-21,300,900,6);golpe(a+.2,-12,nombre='pone la cabina');corte(b,-.2,8,-22);triste(b+.35,1.3,-19,'su primo');camp(b+1.1,69,-19,0,1.6)
# 3 nadie contesta; mas de treinta mil personas
c=pal('Nadie contesta');h=pal('han ido')-.12;m=pal('treinta mil');corte(cor('c'),.2,10,-20)
for i in range(3):pip(c+.15+.42*i,-20,.26,425,'nadie contesta' if i==0 else '',.1)
corte(h,.2,12,-21);pasos(h+.1,m,.2,-19,-.5,.4,'llega la gente',13);sube_num(m-.15,m+.75,16,-20,'treinta mil')
# 4 que el viento se llevara sus palabras
v=pal('que el viento');s_=pal('se llevara')-.12;corte(cor('d'),-.2,16,-21);viento10(v-.3,cor('e'),-23,17,'el viento');corte(s_,.2,18,-22);fila([s_+.35+.24*i for i in range(6)],(64,67,72,76,79,84),-20,'sus palabras');aire(s_+.6,1.1,-17,400,1900,.5,19)
# 5 el chat que no mandas
t1=pal('Escribes');t2=pal('no lo mandas');l=pal('Lo lees');corte(cor('e'),.2,22,-20);notif(cor('e')+.4,-19);corte(t1-.12,-.2,24,-22);teclas(t1,9,-15,.10,'escribes todo');toque(l,-20,.1);corte(t2-.12,.2,26,-22)
for i in range(9):A(tomar('q_control',.0,.06,1.1,700,7000,.002,.02),t2+.35+.08*i,-17+.4*i,.1,small=-14,name='lo borra' if i==0 else '')
triste(t2+1.0,.9,-20)
# 6 dilo en voz alta
d=pal('Dilo');o=pal('No es para')-.12;x=pal('es para soltarlo');corte(cor('f'),.2,30,-19);sube(d-.1,.5,-20,300,1500,31,0,'en voz alta');acorde(d+.1,1.1,-20,(60,64,67),32,2600);corte(o,-.2,34,-22);lat(o+.35,-15);corte(x-.12,.2,36,-20);viento10(x-.1,cor('g'),-24,37);amores(x+.15,5,-17,72,'lo suelta',.2);acorde(x+.1,cor('g')-x,-19,(60,64,67,72,76),38,3200)
# 7 a alguien que se quedo con algo por decir
u=pal('a alguien');k=pal('que se quedó')-.12;j=pal('con algo');corte(cor('g'),0,44,-22);envia(cor('g')+.35,u+.4);corte(k,.2,46,-22);notif(k+.15,-15);pop(j+.45,-15,1.1,'…oye');lat(j+.6,-15)
redoble()
if __name__=='__main__':mezclar()
