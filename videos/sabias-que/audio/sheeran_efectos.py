"""Efectos y mezcla de ED SHEERAN.  python sheeran_efectos.py carpeta_con_musica_y_voz salida"""
from tanda15 import *
# 1 era tartamudo y lo ayudo un disco de rap
a=pal('era tartamudo…')-.12;b=pal('y lo ayudó')-.12;golpe(0,-15,nombre='arranque');publico(0,a,-24,1,'concierto');rasga(.15,(55,59,62,67,71),-16,0,'guitarra');rasga(.75,(52,55,59,64,67),-17,0);corte(a,.2,3,-20);[pop(a+.15+.2*i,-15,.9,'ho… ho… ho…' if i==0 else '') for i in range(3)];corte(b,-.2,5,-20);roce(b+.05,.3,-14,1800,9000,0,3,'disco');ritmo(b+.3,cor('b')-.05,92,-14)
# 2 sabia que decir pero no le salian
p=pal('pero las palabras')-.12;q=pal('sabía qué decir…')-.1;corte(cor('b'),.2,8,-20);brilla(q,-17,.3,'sabe la respuesta');corte(p,-.2,10,-20);[pop(p+.12+.17*i,-16,.8+.08*(i%4),'se enredan' if i==0 else '') for i in range(max(3,int((cor('c')-p-.5)/.17)))];mal(cor('c')-.55,-18)
# 3 su papa le regalo un disco; se lo aprendio todo
d=pal('su papá')-.1;t_=pal('Y se lo aprendió')-.12;corte(cor('c'),.2,14,-20);clon(cor('c')+.15,-14,1.,0,'9 años');roce(d+.1,.3,-15,900,5200,.1,4,'le da el disco');brilla(d+.4,-16);alegre(d+.5,-18);corte(t_,-.2,16,-20);ritmo(t_+.1,cor('d')-.1,92,-16,'lo repite');[tic(t_+.2+(cor('d')-t_-.5)*i/8,-17,1+.05*i) for i in range(9)];pop(t_+.75,-15,1.1,'todo')
# 4 rapeando se le quito
s_=pal('se le quitó.')-.12;corte(cor('d'),.2,20,-20);ritmo(cor('d')+.05,s_,96,-12,'rapea');corte(s_,-.2,22,-20);golpe(s_+.05,-11);publico(s_,cor('e')-.05,-18,2,'el público');acorde(s_+.1,cor('e')-s_-.15,-17,(60,64,67,72,76),23,3000);alegre(s_+.2,-16)
# 5 a ti tambien te da pena algo
v=pal('Tu voz.')-.12;c_=pal('Tu cuerpo.')-.12;f=pal('Tu forma')-.12;corte(cor('e'),.2,34,-21);vacio(cor('e'),cor('f')-.05,-27);roce(cor('e')+.15,.25,-16,300,2400,0,8,'se tapa');corte(v,-.2,36,-21);golpe(v+.25,-13,nombre='tu voz');corte(c_,.2,38,-21);cristal13(c_+.1,3,-19,76,'espejo');corte(f,-.2,40,-21);toque(f+.15,-13,0,.8,'caja',2);triste(f+.5,1.1,-20)
# 6 eso raro que escondes es lo mejor que tienes
k=pal('a lo mejor')-.12;z=pal('es lo mejor')-.1;corte(cor('f'),.2,44,-20);[brilla(cor('f')+.3+.5*i,-20,0,'algo brilla' if i==0 else '') for i in range(2)];corte(k,-.2,46,-20);sube(k+.1,max(.3,z-k),-18,200,1400,7,0,'se abre');golpe(z+.05,-11);acorde(z+.05,cor('g')-z-.1,-16,(60,64,67,72,76),45,3000);risas(z+.4,-19);brilla(z+.25,-15)
# 7 a tu amigo
u=pal('tu amigo…');j=pal('ser como es.');corte(cor('g'),0,52,-22);envia(cor('g')+.35,u+.4);notif(pal('al que le da')+.1,-15);lat(j-.1,-12);lat(j+.5,-13)
redoble()
if __name__=='__main__':mezclar()
