"""Efectos y mezcla de EL PERRO.  python perro_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
esta_=lambda a,b,g=-33,s0=0.,n='':amb('q_ciudad',a,b,g,120,6000,s0,n)
ladra=lambda t,g=-17,p=0,n='',k='q_ladra':A(B(k),t,g,p,small=-14,name=n)
def tren(t,g=-14,n='',s0=0.,d=1.6):A(B('q_tren',a=s0,b=s0+d),t,g,.2,small=-12,name=n)
def unas(a,b,g=-22,p0=-.3,p1=.3,n='',s=0):   # patitas del perro
    k=int((b-a)/.10)
    for i in range(k):patita(a+.10*i,g,p0+(p1-p0)*i/max(1,k-1),i+s,n if i==0 else '')
# 1 mas de nueve anos
e=pal('esperó');n=pal('nueve años');v=pal('que no iba');esta_(0,cor('b'),-32,0.,'estacion');golpe(0,-15,nombre='arranque');ladra(.35,-17,0,'el perro');sube_num(e,n+.4,9,-21,'9 anos');triste(v,1.,-22,'no iba a volver')
# 2 todos los dias
r=pal('a recibir')-.12;d=pal('a su dueño');corte(cor('b'),.2,6);esta_(cor('b'),cor('c'),-33,1.);A(B('q_campana',a=0,b=.7),cor('b')+.15,-26,.3,small=-15,name='campana');unas(cor('b')+.1,r-.2,-20,-.5,.1,'va a la estacion');corte(r,-.2,8,-20);tren(r+.02,-15,'llega el tren',0.,1.6);ladra(d-.15,-15,-.2,'feliz','q_ladra2');ladra(d+.35,-16,-.2);amores(d+.05,4,-23)
# 3 el tren llego y el no venia
l=pal('el tren llegó');x=pal('y él no venía');m=pal('Había')-.12;corte(cor('c'),.2,14);esta_(cor('c'),m,-33,2.);tren(l-.35,-14,'el tren',0.,2.2);pasos(l+.35,x+.2,.33,-22,-.1,.7,'pasa la gente');tono(x+.1,1.1,330,175,-19,.3,'el no venia');lat(x+.6,-15);corte(m,0,18,-23);vacio(m,cor('d'),-31,(41,48,53),'su escritorio');A(modal([1980,3960],[.02,.01],[1,.4],.2,.5,3),m+.35,-26,.1)
i=0
while m+.2+.5*i<cor('d')-.1:tic(m+.2+.5*i,-24,.8);i+=1
# 4 volvio y al otro y al otro
b=pal('Y al otro',0)-.12;c=pal('Y al otro',1)-.12;corte(cor('d'),.2,26);esta_(cor('d'),b,-34,3.);pop(cor('d')+.12,-20,1.,'dia 2');ladra(pal('el perro')+.35,-20,0,'espera');corte(b,.2,28);lluvia(b,c+.05,[(b,0),(b+.12,1),(c-.1,1),(c+.05,0)],-23);pop(b+.12,-20,.9,'dia 365');A(B('q_trueno',a=0,b=1.5),b+.25,-22,-.2,small=-12,name='trueno lejos');corte(c,.2,30);cama('q_viento',c,cor('e')+.05,[(c,0),(c+.12,1),(cor('e')-.15,1),(cor('e')+.05,0)],-23,150,6000,0,'nieve');pop(c+.12,-20,.8,'dia 2190')
# 5 nadie podia explicarle
q=pal('explicarle');corte(cor('e'),-.2,36);esta_(cor('e'),cor('f'),-34,1.5);pop(cor('e')+.17,-20,.6,'le habla');tono(q-.05,.35,420,640,-21,.3,'no entiende');ladra(q+.45,-22,-.2)
# 6 a ti si; miras el telefono
w=pal('te lo explicaron');y=pal('Y aun así')-.12;corte(cor('f'),.2,42)
for i in range(3):notif(w-.24+.3*i,-17-i,.1*(-1)**i,3*i,'mensajes' if i==0 else '')
corte(y,-.2,44,-20);noche(y,cor('g'),-34,0,'noche');A(B('q_prende'),pal('miras')-.1,-20,.2,small=-14,name='miras el telefono');lat(pal('miras')+.4,-14)
# 7 tu si
s=pal('Tú sí')-.12;corte(cor('g'),.2,50,-20);noche(cor('g'),s,-32,1);corte(s,0,52,-21);acorde(s+.1,1.2,-22,(57,60,64,69),53,2200,'tu si');A(B('q_goteo',a=0,b=.5),s+1.1,-24,-.2,small=-15)
# 8 irte a casa
k=pal('irte a casa');corte(cor('h'),-.2,58);amb('q_pajaros',cor('h'),33.25,-29,400,9000,.5,'amanece');pasos(cor('h')+.2,33.1,.39,-20,-.2,.1,'caminan',40);unas(cor('h')+.3,33.0,-25,0,.3,'',60);acorde(k-.1,33.2-k,-18,(60,64,67,72,76),59,3400,'a casa');ladra(k+.35,-19,.2,'feliz','q_ladra2')
redoble()
if __name__=='__main__':mezclar()
