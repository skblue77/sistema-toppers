"""Efectos y mezcla de EL ARBOL.  python arbol_efectos.py carpeta_con_musica_y_voz salida"""
from tanda4 import *
def campo(a,b,g=-34,s0=0.,n=''):cama('q_carricero',a,b,[(a,0),(a+.2,1),(b-.2,1),(b,0)],g,900,9000,s0,n)
mad=lambda t,g=-16,k=1.,p=0,n='':A(modal(np.array([240,520,890,1430])*k,[.05,.035,.022,.014],[1,.6,.4,.25],.2,.6,int(t*61)),t,g,p,small=-13,name=n)
# 1
n=pal('nunca');campo(0,cor('b'),n='campo');golpe(0,-15,nombre='arranque');acorde(.1,1.3,-26,(60,64,67),1,2200);A(B('q_cinta',a=0,b=.6),n+.05,-20,.2,small=-14,name='se despega la curita');tono(n+.2,.8,392,247,-23,.3,'no se cura')
# 2 la rama
r=pal('una rama');q=pal('esa herida')-.12;p=pal('para siempre');corte(cor('b'),.2,8)
i=0
while cor('b')+.12+.17*i<r-.05:roce(cor('b')+.12+.17*i,.15,-18,700,5200,.2,i,'serrucho' if i==0 else '');i+=1
crac(r,-15,2,'se rompe');golpe(r+.55,-15,nombre='cae la rama');corte(q,-.2,14)
u=(cor('c')-q)/4
for i in range(4):let(q+u*i+.04,-20,'pasan las estaciones' if i==0 else '')
cama('q_ventisca',q+2*u,q+3*u,[(q+2*u,0),(q+2*u+.1,1),(q+3*u-.1,1),(q+3*u,0)],-28,200,6000,0,'invierno')
# 3 no la borran, la encierran
e=pal('La encierran')-.12;corte(cor('c'),.2,20)
for i in range(4):roce(cor('c')+.08+.2*i,.17,-20,1200,6000,(-1)**i*.2,20+i,'borrador' if i==0 else '')
mal(pal('borran')-.08,-17,'no');corte(e,0,24);clon(e+.5,-12,nombre='se cierra');let(e+.62,-17,'candado')
# 4 pared
a=pal('una pared');z=pal('para que no');corte(cor('d'),-.2,30);cama('q_moscas',cor('d'),z,[(cor('d'),0),(cor('d')+.2,1),(z-.2,1),(z,0)],-28,200,3000,.3,'la plaga')
k=(z-.05-(a-.35))/13
for i in range(13):mad(a-.35+k*i,-17,.8+.03*i,-.1,'ladrillos' if i==0 else '')
for i in range(3):golpe(z+.15+.39*i,-18,nombre='no pasa' if i==0 else '')
camp(z+.35,79,-20,.2,.7)
# 5 madera nueva
m=pal('hacen crecer');w=pal('madera nueva');corte(cor('e'),.2,38);campo(cor('e'),cor('f'),-36,1.);sube(m-.1,cor('f')-m-.1,-22,250,1700,39,0,'crece')
for i in range(5):camp(m+.24*i,(67,71,74,79,83)[i],-22,-.3+.15*i,.8,'anillos nuevos' if i==0 else '')
# 6 enorme; todas sus heridas
g=pal('enorme');d=pal('por dentro',1)-.35;l=pal('lleva');corte(cor('f'),-.2,44);campo(cor('f'),d,-34,2.);acorde(g-.1,1.3,-22,(48,55,60,64,67),45,2400,'enorme');corte(d,0,46,-22);espacio(d,cor('g'),[(d,0),(d+.3,1),(cor('g')-.2,1),(cor('g'),0)],-31)
for i in range(7):lat(l-.15+.10*i,-20) if i in(0,4) else camp(l-.15+.10*i,(76,72,69,67,64,60,57)[i],-24,-.3+.1*i,.7,'sus heridas' if i==1 else '')
# 7 ya superala
y=pal('ya supérala');corte(cor('g'),.2,54)
for i,o in enumerate((0,.22,.42,.6)):pop(y-.25+o,-17-i*.7,1+.12*i,'ya superala' if i==0 else '')
tono(y+.4,.8,330,220,-24,.3)
# 8 no tienes que borrarla
b=pal('que borrarla');corte(cor('h'),0,60,-23);lat(cor('h')+.15,-15,'latido');lat(cor('h')+.95,-16);tono(b+.1,.5,520,240,-25,.2,'suelta el borrador');mad(b+.55,-22,1.4,.4)
# 9 sigue creciendo
s=pal('sigue creciendo');corte(cor('i'),0,64,-23);sube(cor('i')+.1,1.4,-23,220,1500,65);acorde(s-.3,33.2-s+.2,-19,(48,55,60,64,67,72,76),67,3200,'sigue creciendo')
for i in range(5):camp(s+.13*i,(72,76,79,84,88)[i],-24,-.3+.15*i,.8)
redoble()
if __name__=='__main__':mezclar()
