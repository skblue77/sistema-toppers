"""Efectos y mezcla de MODRIC.  python modric_efectos.py carpeta_con_musica_y_voz salida"""
from tanda15 import *
# 1 lo rechazaron de nino por flaquito
a=pal('lo rechazaron')-.12;b=pal('por flaquito?')-.12;golpe(0,-15,nombre='arranque');campo(0,a,-29,.3);[pelota(.2+.57*i,-13,.2,'balón' if i==0 else '') for i in range(max(2,int((a-.3)/.57)))];corte(a,.2,3,-20);silbato(a+.1,.35,-19,.2);golpe(a+.45,-9,nombre='rechazado');corte(b,-.2,5,-20);tono(b+.05,.4,500,220,-16,.3,'flaquito');triste(b+.5,.9,-20)
# 2 la guerra; un hotel con refugiados
h=pal('Creció')-.12;q=pal('con otros refugiados.')-.1;corte(cor('b'),.2,8,-20);trueno13(cor('b')+.05,-13,'la guerra');temblor13(cor('b')+.1,h-.05,-22,'',3);pasos(cor('b')+.1,h-.05,.18,-16,.4,-.3,'huyen');corte(h,-.2,10,-20);[pelota(h+.2+.52*i,-14,.2,'juega' if i==0 else '') for i in range(max(2,int((cor('c')-h-.3)/.52)))];risas(q+.1,-18)
# 3 se probo en un equipo grande; muy debil
y=pal('Y le dijeron que')-.12;d=pal('era muy débil.')-.1;corte(cor('c'),.2,14,-20);publico(cor('c'),y,-25,1,'estadio');pasos(cor('c')+.05,y-.05,.24,-16,-.6,-.1,'entra');silbato(cor('c')+.3,.3,-21,.3,'');corte(y,-.2,16,-20);toque(y+.15,-15,.2,1.2,'anota',2);golpe(d+.05,-10,nombre='muy débil');mal(d+.15,-17)
# 4 anos despues, el Balon de Oro
g_=pal('le dieron')-.12;corte(cor('d'),.2,20,-20);pasos(cor('d')+.05,g_-.05,.14,-14,-.3,.3,'corre');sube(cor('d')+.1,g_-cor('d')-.15,-17,200,1300,5);corte(g_,-.2,22,-20);golpe(g_+.1,-10);publico(g_,cor('e')-.05,-17,2,'lo aplauden');acorde(g_+.1,cor('e')-g_-.15,-16,(60,64,67,72,76),23,3000);brilla(g_+.45,-14,0,'Balón de Oro')
# 5 a ti tambien te midieron por fuera
j1=pal('Muy bajito.')-.12;j2=pal('Muy callado.')-.12;j3=pal('Muy poquito.')-.12;corte(cor('e'),.2,34,-21);roce(cor('e')+.2*(j1-cor('e')),.35,-15,500,3600,.3,4,'lo miden');toque(cor('e')+.6*(j1-cor('e')),-12,.1,1.1,'',2);corte(j1,-.2,36,-21);golpe(j1+.1,-13);corte(j2,.2,38,-21);[pop(j2+.12+.16*i,-17,.8+.1*(i%3),'bla bla' if i==0 else '') for i in range(max(2,int((j3-j2-.2)/.16)))];corte(j3,-.2,40,-21);tono(j3+.1,.7,600,170,-15,.3,'se encoge');vacio(j3,cor('f')-.05,-26)
# 6 te vieron el tamano, pero no las ganas
k=pal('pero no las ganas.')-.12;corte(cor('f'),.2,44,-20);lat(cor('f')+.3,-11,'por dentro');lat(cor('f')+1.0,-11);corte(k,-.2,46,-20);golpe(k+.1,-9,nombre='las ganas');roce(k+.1,.7,-11,200,3200,0,6,'fuego');roce(k+.6,max(.5,cor('g')-k-.8),-19,300,2600,0,9);acorde(k+.2,cor('g')-k-.25,-16,(57,64,69,73,76),45,3000);alegre(k+.4,-16)
# 7 a tu amigo
u=pal('tu amigo…');j=pal('de último.');corte(cor('g'),0,52,-22);envia(cor('g')+.35,u+.4);notif(pal('al que siempre')+.1,-15);lat(j-.1,-12);lat(j+.5,-13)
redoble()
if __name__=='__main__':mezclar()
