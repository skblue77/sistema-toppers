"""Efectos y mezcla de EL SILENCIO.  python silencio_efectos.py carpeta_con_musica_y_voz salida"""
from tanda4 import *
def lats(a,b,g=-14,n=''):   # el mismo ritmo que el dibujo: 1.15 latidos por segundo
    k=int(np.ceil(a*1.15))
    while k/1.15<b:A(sub(.26,92,46,.02,.08,2.,.5),k/1.15,g,0,name=n);A(sub(.22,78,42,.02,.07,2.,.5),k/1.15+.19,g-4);n='';k+=1
# 1 tan callado
q=pal('tan callado');o=pal('que oyes');cama('q_ciudad',0,q+.1,[(0,1),(q-.25,1),(q+.1,0)],-27,120,6000,0,'ruido de afuera');golpe(0,-15,nombre='arranque');clon(q-.05,-15,nombre='se cierra');lats(o-.1,cor('b'),-11,'tu corazon')
# 2 se comen el sonido
s=pal('se comen');corte(cor('b'),.2,6)
for i in range(6):
    t=cor('b')+.08+.2*i
    if t<cor('c')-.4:camp(t,(76,79,84,81,88,83)[i],-22,(-1)**i*.4,.35,'notas' if i==0 else '');glup(t+.5,-20,(-1)**i*.4,.8,'se las comen' if i==0 else '')
# 3 respiracion, huesos
r=pal('respiración');h=pal('Tus huesos')-.12;corte(cor('c'),-.2,14,-22);A(tomar('q_respira',.8,1.35,.9,200,7000,.05,.1),cor('c')+.35,-15,.1,small=-20,name='respira');A(tomar('q_respira',2.75,3.35,.9,200,7000,.05,.1),r+.1,-14,.1,small=-20);A(tomar('q_respira',4.3,4.95,.9,200,7000,.05,.1),r+.75,-17,.1,small=-20) if r+1.3<h else None
corte(h,.2,16,-22);i=0
while h+.30+.604*i<cor('d')-.1:crac(h+.30+.604*i,-18,i,'huesos' if i==0 else '');i+=1
# 4 piden salir
corte(cor('d'),-.2,22);i=0
while cor('d')+.1+.242*i<cor('e')-.1:A(sub(.10,180,95,.006,.035,1.7,.5),cor('d')+.1+.242*i,-14,.3,small=-12,name='toca la puerta' if i==0 else '');i+=1
for i in range(5):tic(cor('d')+.15+.29*i,-20,1.)
cama('q_jadeo',cor('d'),cor('e'),[(cor('d'),0),(cor('d')+.1,1),(cor('e')-.1,1),(cor('e'),0)],-24,250,7000,.2,'asustado')
# 5 se apaga el ruido; contigo
a=pal('se apaga');b=pal('te quedas')-.12;corte(cor('e'),.2,28);cama('q_ciudad',cor('e'),a+.3,[(cor('e'),0),(cor('e')+.1,1),(a,1),(a+.3,0)],-22,120,6000,1.,'todo suena')
for i in range(4):A(B('q_apaga'),a+.09*i,-17-i,-.4+.27*i,small=-12,name='se apagan' if i==0 else '')
corte(b,0,30,-24);acorde(b+.1,1.3,-26,(52,59,64),31,1500,'tu contigo');let(b+.22,-20);let(b+.52,-21)
# 6 las noches
s=pal('desde que');corte(cor('f'),-.2,36);grillos(cor('f'),cor('g'),[(cor('f'),0),(cor('f')+.2,1),(cor('g')-.2,1),(cor('g'),0)],-32,0,'noche');tono(s,1.,330,196,-24,.3,'ella ya no esta',.3)
# 7 risa, pasos, telefono
p=pal('Ni sus')-.12;t_=pal('Ni tu')-.12;corte(cor('g'),.2,42,-21)
for i in range(4):camp(cor('g')+.2+.17*i,88-3*i,-23-2*i,-.2+.1*i,.4,'risa que se va' if i==0 else '')
corte(p,-.2,44,-21)
for i in range(6):pasito(p+.15+.13*i,-15-2.2*i,0,i,'pasos que se van' if i==0 else '')
corte(t_,.2,46,-21);A(B('q_apaga'),t_+.2,-18,0,small=-12,name='telefono callado')
# 8 escucha
corte(cor('h'),0,50,-25);acorde(cor('h')+.05,cor('i')-cor('h')+.4,-28,(57,64,69),51,1800,'escucha')
# 9 eres tu, y sigues aqui
z=pal('Y sigues')-.12;lats(cor('i')-.1,32.9,-10,'tu corazon');acorde(z,33.1-z,-20,(60,64,67,72,76),53,3200,'sigues aqui')
for i in range(4):camp(z+.1+.15*i,(72,76,79,84)[i],-24,-.3+.2*i,.8)
redoble()
if __name__=='__main__':mezclar()
