"""Efectos y mezcla de LA CAJA.  python caja_efectos.py carpeta_con_musica_y_voz salida"""
from tanda10 import *
def dinero(t,g=-15,p=0,n=''):A(B('q_monedas',a=0,b=.6),t,g,p,small=-12,name=n)
# 1 quieres mas algo solo porque lo armaste
q=pal('quieres más');z=pal('tú lo armaste');golpe(0,-15,nombre='arranque');martilla([.35,.6,.85],-13,.2,'martillo');amores(q+.4,3,-20,76);martilla([z+.05,z+.3,z+.55],-13,.2);pop(z+.75,-15,1.1,'la armaste')
# 2 a unas para armar, a otras ya hecha
a=pal('para armar');b=pal('A otras')-.12;h=pal('ya hecha');corte(cor('b'),.2,5)
for i in range(5):madera(cor('b')+.5+.13*i,-15,-.3+.15*i,1.+.1*i,'las piezas' if i==0 else '',i)
martilla([a+.05,a+.32],-14,-.2);corte(b,-.2,7,-21);pop(h-.05,-15,1.2,'ya hecha');camp(h,79,-19,.2,.7)
# 3 pagaban mucho mas por la misma caja
p=pal('pagaban mucho más');y=pal('Y era')-.12;corte(cor('c'),.2,10,-20);dinero(p,-14,-.2,'pagan más');sube_num(p-.1,p+.8,12,-20,'63 por ciento más');corte(y,-.2,12,-21);pop(y+.35,-16,1.);pop(y+.55,-16,1.);mal(y+1.0,-20,'la misma caja')
# 4 el efecto ikea
e=pal('el efecto IKEA');corte(cor('d'),.2,16,-20);pop(e-.03,-14,1.1,'letrero');alegre(e+.1,-18);martilla([e+.7],-15)
# 5 esa relacion la armaste tu
s_=pal('Esa relación')-.12;g_=pal('Tú pusiste')-.12;j=pal('Tú juntabas')-.12;corte(cor('e'),.2,20,-21);roce(cor('e')+.6,.5,-18,300,2400,-.1,21,'no la suelta');corte(s_,-.2,22,-22);martilla([s_+.5,s_+.8,s_+1.1],-13,-.2,'la armas solo');corte(g_,.2,24,-22);sube(g_+.3,.7,-20,300,1700,25,0,'las ganas');lat(g_+.9,-14);corte(j,-.2,26,-22)
for i in range(5):madera(j+.3+.22*i,-15,.3-.15*i,1.1-.05*i,'juntas las piezas' if i==0 else '',10+i)
triste(j+1.4,.9,-21)
# 6 no quiere decir que valga
c=pal('no quiere decir')-.12;v=pal('que valga');corte(cor('f'),.2,30,-21);A(B('q_jadeo',a=0,b=.9),cor('f')+.4,-20,0,small=-14,name='cuesta');corte(c,-.2,32,-21);mal(c+.5,-18);golpe(v,-12,nombre='no vale')
for i in range(4):madera(v+.06+.09*i,-14,-.2+.15*i,.8+.1*i,'se cae' if i==0 else '',20+i)
acorde(v+.4,cor('g')-v-.4,-19,(60,64,67,72,76),33,3000,'suelta')
# 7 a tu amigo que sigue armando solo
u=pal('a tu amigo');k=pal('el que sigue')-.12;corte(cor('g'),0,44,-22);envia(cor('g')+.35,u+.4);corte(k,.2,46,-22);martilla([k+.25,k+.5],-17,-.3);notif(k+.75,-15);martilla([k+1.2],-19,-.3,'deja el martillo');lat(k+1.45,-15)
redoble()
if __name__=='__main__':mezclar()
