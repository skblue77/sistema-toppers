"""Efectos y mezcla de EL LOBO.  python lobo_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
def aulla(t,d=1.8,g=-16,p=0,n='',k=1.,lejos=0):   # aullido (hecho con codigo): sube, se sostiene y cae
    q=tt(d);u=q/d;f=k*np.interp(u,[0,.12,.3,.7,.88,1],[300,430,560,545,450,330])*(1+.012*np.sin(TAU*5.3*q)*np.clip((u-.25)*4,0,1));ph=TAU*np.cumsum(f)/SR
    y=np.sin(ph)+.42*np.sin(2*ph)+.20*np.sin(3*ph)+.07*np.sin(4*ph)+.05*filt(rng(7).standard_normal(len(q)),500,2500)
    e=env(d,[(0,0),(d*.12,.7),(d*.35,1),(d*.75,.85),(d,0)]);y=norm(filt(y,220,1500 if lejos else 3200)*e)
    A(y,t,g,p,small=-8,big=-9,name=n)
    for i,(h,v) in enumerate(((.21,-9),(.43,-14),(.70,-19))):A(filt(y,250,1300),t+h,g+v,-p+.3*(-1)**i,small=-12)
bosq=lambda a,b,g=-34,s0=0.,n='':noche(a,b,g,s0,n)
def lad(t,g=-18,p=0,n=''):A(B('q_ladra',a=0,b=.45),t,g,p,small=-12,name=n)
# 1 le aulla mas al que mas quiere
a=pal('le aúlla');m=pal('al que');bosq(0,cor('b'),n='bosque de noche');golpe(0,-15,nombre='arranque');aulla(a-.05,min(2.6,cor('b')-a-.1),-15,-.15,'aulla');pop(m,-19,.9,'piensa en el');lat(m+.25,-14)
# 2 sacaban a uno; los demas aullando
o=pal('y los demás')-.12;q=pal('se quedaban');corte(cor('b'),.2,8);amb('q_selva',cor('b'),o,-34,300,8000,0,'de dia');pasos(cor('b')+.1,o,.28,-19,-.4,.4,'lo sacan',20);A(B('q_jadeo',a=0,b=1.),cor('b')+.3,-24,.2,small=-15,name='contento');corte(o,0,10,-23);bosq(o,cor('c'),-35,2.)
for i,(h,k,p) in enumerate(((-.25,1.,-.5),(-.12,.84,0),(0,1.16,.5))):aulla(q+h,min(1.7,cor('c')-q-h),-17-i,p,'los demas aullan' if i==0 else '',k)
# 3 creyeron que era estres; no era eso
e=pal('estrés');h=pal('Les midieron')-.12;n=pal('y no era eso');corte(cor('c'),-.2,18);amb('q_selva',cor('c'),h,-35,300,8000,2.);aulla(cor('c')+.1,1.2,-22,-.4,'',.95,1);pop(e-.3,-18,.8,'estres?');corte(h,.2,20);amb('q_control',h,cor('d'),-36,150,5000,0,'laboratorio')
for i in range(4):glup(h+.2+.22*i,-20,-.4+.25*i,1.+.15*i,'los tubos' if i==0 else '')
pop(h+.2,-21,1.);mal(n+.1,-17,'no era eso')
# 4 a su mejor amigo; para que volviera
j=pal('a su mejor');k=pal('Quizá')-.12;v=pal('volviera');corte(cor('d'),.2,28);bosq(cor('d'),cor('e'),-35,4.);aulla(cor('d')+.15,1.3,-21,-.3,'');aulla(j-.1,min(1.9,k-j),-16,.2,'mas fuerte');sube(j,.6,-22,300,2600,29);camp(j+.3,79,-19,.4,.9,'su mejor amigo');lat(j+.35,-14);corte(k,0,30,-24);aulla(k+.1,max(.8,v-k-.3),-19,-.3,'lo llama',1.05)
for i in range(6):patita(v-.35+.11*i,-17,.7-.08*i,60+i,'viene corriendo' if i==0 else '')
lad(v+.35,-19,.2,'volvio');acorde(v+.3,cor('e')-v-.3,-19,(60,64,67,72,76),31,3000,'');amores(v+.35,4,-22,79)
# 5 estados, indirectas, canciones
s=pal('Con estados');i_=pal('Con indirectas');c=pal('Con canciones');corte(cor('e'),-.2,40,-21);bosq(cor('e'),cor('f'),-36,1.);aulla(cor('e')+.35,min(1.5,s-cor('e')-.3),-20,-.2,'tu tambien',.7)
for t0,nm in((s,'estado'),(i_,'indirecta'),(c,'cancion')):notif(t0,-18,.3,0,nm);pop(t0+.02,-21,1.)
for i,mm in enumerate((72,76,79,76,81)):camp(c+.12+.13*i,mm,-22,.3,.4,'canta' if i==0 else '')
# 6 vuelve
x=pal('vuelve');corte(cor('f'),.2,48);acorde(cor('f')+.1,x-cor('f'),-25,(53,57,60,65),49,1700,'solo');sube(x-.6,.6,-21,200,2600,50);pasos(x-.35,x+.25,.13,-17,.7,.2,'llegan corriendo',50);acorde(x,cor('g')-x-.05,-16,(60,64,67,72,76),51,3700,'tu manada');alegre(x+.1,-18);amores(x+.2,4,-22,79)
# 7 no es que no te oyo
y=pal('no es que')-.12;z=pal('no te oyó');corte(cor('g'),0,56,-25);vacio(cor('g'),33.2,-31,(43,50,55),'esperas');A(B('q_respira',a=0,b=1.),cor('g')+.2,-24,-.2,small=-15,name='suspira');corte(y,.2,58,-26)
for i in range(3):notif(y+.1+.22*i,-22,.3,i%2,'tus mensajes' if i==0 else '')
pop(z+.05,-17,.7,'visto');golpe(z,-14);triste(z+.2,1.3,-20,'si te oyo');lat(z+.3,-14)
redoble()
if __name__=='__main__':mezclar()
