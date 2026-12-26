"""Efectos y mezcla de EL BURRO.  python burro_efectos.py carpeta_con_musica_y_voz salida"""
from tanda14 import *
# 1 el burro no es terco
n=pal('no es terco?')-.12;golpe(0,-15,nombre='arranque');campo(0,n,-31,0.25);rebuzno(.3,-15,.1,m=1);corte(n,.2,3,-20);pop(n+.05,-14,.8,'terco');roce(n+.45,.22,-14,700,4200,0,5,'tachado');mal(n+.5,-17)
# 2 el caballo corre; el burro se queda quieto
q=pal('corre.')-.1;b=pal('El burro, muchas')-.12;k=pal('se queda quieto.');corte(cor('b'),.2,8,-20);campo(cor('b'),b,-32,0.5);pop(cor('b')+.3,-13,.7,'¡bu!');relincho(cor('b')+.45,-15,0);galope(q+.05,b,-13);corte(b,-.2,10,-20);campo(b,k,-32,0.75);clon(k,-13,.7,0,'quieto');vacio(k+.1,cor('c')-.05,-28)
# 3 esta viendo si es seguro
e=pal('Está viendo…')-.12;s=pal('si es seguro.');corte(cor('c'),.2,14,-20);campo(cor('c'),cor('d')-.05,-32,1.0);pop(cor('c')+.35,-15,1.,'no es eso');corte(e,-.2,16,-20);burbu=[bolita(e+.15+.12*i,-17,1+.15*i,.3) for i in range(3)];[tic(e+.6+.22*i,-18,1.2,.2*(-1)**i) for i in range(max(1,int((s-e-.6)/.22)))];pip(s,-14,.12,880,'seguro');pip(s+.13,-14,.2,1175)
# 4 si lo jalan se asusta mas
m=pal('se asusta más.')-.12;corte(cor('d'),.2,20,-20);pop(cor('d')+.2,-14,.9,'¡camina!');[madera(cor('d')+.3+.28*i,-16,.1,.55+.05*i,'jala la soga' if i==0 else '',i) for i in range(int((m-cor('d')-.3)/.28))];corte(m,-.2,22,-19);rebuzno(m+.05,-14,0,1.08,'se asusta');lat(m+.3,-11);lat(m+.7,-11);vacio(m,cor('e')-.05,-26)
# 5 dificil, frio, orgulloso; ya no confias
f=pal('Frío.')-.12;o=pal('Orgulloso.')-.12;p=pal('Porque ya no')-.12;z=pal('a la primera.');corte(cor('e'),.2,34,-21);publico(cor('e'),f,-32,3,'gente');pop(pal('difícil.')-.05,-14,.8,'difícil');corte(f,-.2,36,-21);nieve12(f,o,-21,2,'frío');pop(f+.1,-15,1.1);corte(o,.2,38,-21);pop(o+.1,-14,.9,'orgulloso');corte(p,-.2,40,-21);amores(p+.3,4,-20);pasos(z-.3,z+.2,.16,-16,-.2,-.5,'da un paso atrás');triste(z,.8,-21)
# 6 ya te lastimaron una vez
h=pal('es que ya te')-.12;corte(cor('f'),.2,44,-20);crac(cor('f')+.25,-13,4,'se rompe el letrero');acorde(cor('f')+.4,h-cor('f')-.4,-20,(60,64,67),45,2600);corte(h,-.2,46,-20);acorde(h+.1,cor('g')-h-.1,-18,(57,64,69,73,76),47,2900);toque(h+.4,-15,0,1.,'curita',1);lat(h+.7,-12);lat(h+1.3,-13)
# 7 a esa persona
u=pal('esa persona…');j=pal('confiar.');corte(cor('g'),0,52,-22);envia(cor('g')+.35,u+.4);notif(pal('a la que')+.1,-15);lat(j+.05,-12);lat(j+.65,-13)
redoble()
if __name__=='__main__':mezclar()
