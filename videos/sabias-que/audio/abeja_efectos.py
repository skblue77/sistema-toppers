"""Efectos y mezcla de LA ABEJA.  python abeja_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
def zumba(a,b,g=-20,p0=-.5,p1=.3,k=1.,nm='',cae=0,s=0):   # abeja (hecha con codigo): alas a unos 230 golpes por segundo
    d=b-a;q=tt(d);f=k*232*(1+.05*np.sin(TAU*1.9*q)+.02*np.sin(TAU*7.3*q))*(np.interp(q,[0,d*.6,d],[1,.95,.45]) if cae else 1);ph=TAU*np.cumsum(f)/SR;x=np.zeros(len(q))
    for h in range(1,12):x+=np.sin(h*ph+h)/h**.8
    y=norm(filt(x,180,4200))*(.8+.2*np.sin(TAU*11*q))*env(d,[(0,0),(min(.15,d*.2),1),(d*.85,.9),(d,0)]);w=np.linspace(p0,p1,len(y));A(np.stack([y*np.minimum(1,1-w*.75),y*np.minimum(1,1+w*.75)],1),a,g,small=-13,name=nm)
jar=lambda a,b,g=-35,s0=0.,n='':amb('q_pajaros',a,b,g,300,8000,s0%2,n)
def pica(t,g=-12,n=''):A(modal(np.array([2400,3900,6100]),[.03,.02,.012],[1,.6,.4],.15,.7,3),t,g,.05,small=-10,name=n);A(sub(.16,420,120,.01,.05,1.8,.4),t,g+1)
# 1 picarte le cuesta la vida
p=pal('picarte');q=pal('le cuesta');v=pal('la vida');jar(0,cor('b'),n='jardín');golpe(0,-15,nombre='arranque');zumba(.05,p,-17,-.7,.1,1.,'llega la abeja');sube(p-.4,.42,-18,300,1900,4);pica(p,-10,'¡pica!');golpe(p+.02,-12);corte(q-.05,.2,5,-21);vacio(q,cor('b'),-31,(38,45,50),'');triste(v-.1,1.,-19,'le cuesta la vida');lat(q+.1,-14)
# 2 ganchitos; se atora; ya no sale
g=pal('ganchitos');s=pal('Se atora')-.12;y=pal('ya no sale');corte(cor('b'),.2,8);camp(pal('Su aguijón')+.12,72,-19,0,.8,'su aguijón')
for i in range(5):A(modal(np.array([3000,4700,7000])*(1+.05*i),[.03,.02,.01],[1,.6,.3],.1,.5,8+i),g+.02+.09*i,-19,-.2+.1*i,small=-12,name='ganchitos' if i==0 else '')
corte(s,-.2,10,-21);pica(s+.3,-13,'se clava')
for i in range(3):roce(y+.02+.38*i,.2,-15,300,2600,.1*(-1)**i,11+i,'jala y no sale' if i==0 else '');glup(y+.12+.38*i,-18,.1,.7)
# 3 se quiere ir; deja un pedazo
i_=pal('se quiere ir');d=pal('deja ahí')-.12;corte(cor('c'),.2,18);jar(cor('c'),cor('d'),-36,1.);zumba(cor('c')+.05,d,-16,.1,.3,1.18,'jala con fuerza',0,19);sube(i_,d-i_,-20,200,1300,20);corte(d,.2,20,-22);A(B('q_cinta',a=0,b=.6),d-.08,-13,.1,small=-10,name='se arranca');golpe(d,-13);zumba(d+.1,cor('d'),-20,.2,.8,.92,'se va herida',1,21);triste(d+.4,1.,-20,'un pedazo de ella')
# 4 a ti un rato; a ella todo
r=pal('te arde');m=pal('A ella')-.12;t_=pal('le costó');corte(cor('d'),-.2,28);jar(cor('d'),m,-35,0.);roce(cor('d')+.2,.3,-20,2500,8000,-.2,29,'arde');pop(r,-18,.8,'un rato')
for j in range(int((m-r)/.22)):tic(r+.1+.22*j,-20,1.,.3)
corte(m,0,30,-24);noche(m,cor('e'),-35,1,'se hace de noche');zumba(m+.05,t_+.2,-19,.2,0,.8,'cae',1,31);patita(t_+.22,-15,0,31,'cae en la flor');acorde(t_+.2,cor('e')-t_-.2,-21,(45,52,57,60),32,1500,'todo');lat(t_+.3,-15);triste(t_+.6,1.1,-22)
# 5 le quieres picar; ese mensaje; lo que mas le duele
k=pal('picar.');h=pal('Mandarle')-.12;c=pal('Decirle')-.12;x=pal('lo que más');corte(cor('e'),.2,38);zumba(k-.2,h,-18,0,0,1.,'te zumba por dentro',0,39);pop(k,-17,.8);corte(h,-.2,40,-22);teclas(h+.1,12,-18,.115,'escribes');corte(c,.2,42,-22);teclas(c+.05,4,-20,.13);sube(x-.1,cor('f')-x,-19,120,1500,43,0,'el dedo se acerca');pop(x,-18,.7,'lo que más duele');lat(x+.2,-14);lat(x+.85,-14)
# 6 le va a arder un rato
u=pal('un rato',1);corte(cor('f'),0,48,-23);noche(cor('f'),cor('g'),-36,0,'su cuarto');notif(cor('f')+.12,-18,.3,1,'le llega');roce(cor('f')+.4,.25,-22,2500,8000,-.1,49)
for j in range(6):tic(u+.02+.12*j,-20,1.+.04*j,.3)
camp(u+.4,76,-20,.2,.9,'se le pasa')
# 7 el pedazo que se queda va a ser tuyo
o=pal('que se queda');z=pal('va a ser')-.12;w=pal('tuyo');corte(cor('g'),-.2,56,-22);acorde(cor('g')+.1,z-cor('g'),-24,(41,48,53,57),57,1500,'');A(B('q_cinta',a=0,b=.6),o-.15,-17,-.2,small=-12,name='se te arranca');viaja(o-.05,.7,-20,700,300,-.4,.5,'se va con el mensaje');crac(o+.1,-16,58);corte(z,0,58,-24);golpe(w,-12);triste(w+.05,1.2,-18,'tuyo');lat(w+.35,-13)
redoble()
if __name__=='__main__':mezclar()
