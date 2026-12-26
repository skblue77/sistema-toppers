"""Efectos y mezcla de LA SERPIENTE.  python serpiente_efectos.py carpeta_con_musica_y_voz salida"""
from tanda10 import *
def sss(t,d=.5,g=-19,p=0,s=0,n=''):A(norm(filt(rng(700+s).standard_normal(n_(d)),3800,9500))*env(d,[(0,0),(.06,1),(d*.6,.8),(d,0)]),t,g,p,small=-14,name=n)
# 1 casi ciega antes de cambiar de piel
q=pal('casi ciega');z=pal('antes de');golpe(0,-15,nombre='arranque');viento10(0,cor('b'),-33,1);sss(.35,.6,-18,.2,1,'la serpiente');tono(q-.05,1.,330,220,-21,.3,'se queda casi ciega');roce(z,.6,-19,500,3600,0,2,'la piel');corte(cor('b'),.2,3)
# 2 azules, no ve, se esconde
a=pal('azules');b=pal('No ve bien')-.12;e=pal('Y se esconde')-.12;camp(a,79,-18,-.2,1.,'azules');camp(a+.14,86,-20,.2,1.);corte(b,-.2,5,-21);tono(b+.1,.6,262,247,-23,.2,'borroso');corte(e,.2,7,-21);roce(e+.2,.5,-17,250,2200,-.2,8,'se esconde');golpe(e+.75,-18)
# 3 de malas, sin hambre, parece enferma
m=pal('de malas');h=pal('hambre');x=pal('Parece enferma');corte(cor('c'),.2,9);sss(m-.08,.45,-14,.2,10,'de malas');golpe(m,-15);corte(h-.5,-.2,11,-21);mal(h+.15,-18,'no tiene hambre');corte(x-.12,.2,13,-22);triste(x+.1,1.,-20,'parece enferma')
# 4 no esta enferma: esta cambiando
n=pal('Pero no');c_=pal('Está cambiando');corte(cor('d'),.2,15);A(tomar('q_lapiz',0,.35,1.),n+.3,-17,.2,small=-12,name='tacha');pop(n+.5,-16,1.1);sube(c_-.15,.8,-19,300,2600,16,0,'está cambiando');roce(c_+.1,.6,-19,600,4200,0,17);acorde(c_+.45,1.3,-19,(60,64,67,72),18,3000)
# 5 tu tambien
v=pal('No ves claro')-.12;w=pal('No quieres')-.12;y=pal('Y piensas')-.12;u=pal('está mal contigo');corte(cor('e'),.2,20,-21);lat(cor('e')+.6,-15);corte(v,-.2,22,-22);tono(v+.1,.6,262,247,-23,.2,'borroso');corte(w,.2,24,-22);A(tomar('q_puerta',0,.6,1.),w+.35,-16,.2,small=-11,name='cierra la puerta');corte(y,-.2,26,-22);vacio(y,cor('f'),-33,(38,45,50));triste(u,1.,-20,'algo está mal')
# 6 esperate unos dias; deja lo viejo atras
r=pal('A ella')-.12;o=pal('lo viejo');corte(cor('f'),.2,30,-20)
for i in range(4):hoja(cor('f')+.25+.27*i,-17,.1*i,'pasan los días' if i==0 else '')
corte(r,-.2,34,-21);sube(r+.2,.8,-21,400,2800,35);fila([pal('los ojos…')-.1,pal('los ojos…')+.06,pal('los ojos…')+.22],(64,67,72),-18,'se le aclaran los ojos');corte(o-.55,.2,36,-21);roce(o-.3,1.0,-16,400,3400,-.2,37,'deja la piel vieja');alegre(o+.3,-18);acorde(o,cor('g')-o,-20,(60,64,67,72,76),38,3300)
# 7 a esa persona que anda perdida
p=pal('a esa persona');k=pal('que anda')-.12;j=pal('bien perdida');corte(cor('g'),0,44,-22);envia(cor('g')+.35,p+.4);corte(k,.2,46,-22);notif(k+.15,-15);sss(k+.5,.35,-20,.3,47);pop(j+.5,-17,1.2);lat(j+.6,-15)
redoble()
if __name__=='__main__':mezclar()
