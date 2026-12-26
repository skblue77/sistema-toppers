"""Efectos y mezcla de EL CAMELLO.  python camello_efectos.py carpeta_con_musica_y_voz salida"""
from tanda9 import *
desierto=lambda a,b,g=-33,s=0.,n='':amb('q_viento',a,b,g,120,3000,s,n)
def bat(ts,g=-18,sube_=1,n=''):   # barras de la bateria
    for i,t in enumerate(ts):A(modal(np.array([520,1040])*(1+.18*(i if sube_ else len(ts)-i)),[.07,.04],[1,.4],.05,.2,i),t,g,.4,small=-13,name=n if i==0 else '')
def caja(t,g=-13,p=0,k=1.,n=''):A(modal(np.array([190,340,560])*k,[.05,.03,.02],[1,.7,.4],.3,.7,int(t*41)),t,g,p,small=-10,name=n);A(sub(.18,120*k,60*k,.02,.06,2.,.5),t,g-3,p)
# 1 la joroba no guarda agua
j=pal('la joroba');n=pal('no guarda agua');desierto(0,cor('b'),n='el desierto');golpe(0,-15,nombre='arranque');A(B('q_goteo'),j-.02,-15,0,small=-11,name='¿agua?');pop(j,-18,1.2);mal(n+.2,-16,'no');roce(n+.2,.2,-17,900,6000,0,2)
# 2 guarda grasa: su reserva para cuando no hay nada
g=pal('grasa');r=pal('su reserva');c=pal('para cuando')-.12;y=pal('no hay nada');corte(cor('b'),.2,8,-21);desierto(cor('b'),cor('c'),-34,.6);glup(g-.05,-16,0,.8,'grasa');bat([r-.05+.14*i for i in range(4)],-17,1,'su reserva');corte(c,-.2,10,-21);pasos(c+.1,cor('c')-.1,.42,-20,-.3,.3,'camina',11);aire(y,1.2,-19,200,900,.2,12,'no hay nada')
# 3 si pasa mucho sin comer, la joroba se le cae de lado
s=pal('sin comer');k=pal('se le cae');corte(cor('c'),.2,18,-22);desierto(cor('c'),cor('d'),-34,.3);bat([cor('c')+.4+.4*i for i in range(4)],-19,0,'se acaba');tono(s,.7,180,130,-20,.6,'tiene hambre');corte(pal('la joroba',1)-.12,-.2,20,-23);tono(k,.5,420,150,-17,.3,'se cae');A(tomar('q_boing',0,.5,.75),k+.42,-15,0,small=-11,name='¡plop!');golpe(k+.45,-15);triste(k+.8,.8,-22)
# 4 come, descansa, y se le vuelve a parar
q=pal('descansa');v=pal('vuelve a parar');corte(cor('d'),.2,28,-21);desierto(cor('d'),cor('e'),-36,.9)
for i in range(3):mord(cor('d')+.25+.27*i,-17,.2,1.15,'come' if i==0 else '')
respi(q,-18,.1,1.2,'descansa');corte(pal('y se le')-.12,-.2,30,-20);tono(v-.15,.5,180,520,-17,.3,'se para');A(tomar('q_boing',0,.5,1.2),v+.3,-16,0,small=-12,name='¡arriba!');alegre(v+.35,-17);brilla(v+.4,-20)
# 5 andas con la reserva; ayudas a todos; yo puedo; hasta que ya no
a=pal('Ayudas a todos');d=pal('Dices')-.12;p=pal('yo puedo');h=pal('Hasta que un')-.12;o=pal('ya no',0);corte(cor('e'),0,38,-22);bat([cor('e')+.4+.25*i for i in range(3)],-20,0,'baja');amores(a,4,-20,76,'ayudas a todos');bat([a+.3,a+.7],-19,0);corte(d,.2,40,-20)
for i in range(4):caja(d+.02+.14*i,-13,.1*(-1)**i,1.+.08*i,'una cosa más' if i==0 else '')
pop(p,-17,.9,'yo puedo');tono(h+.1,max(.3,o-h-.1),150,210,-21,.7,'se tambalea')
for i in range(5):caja(o+.02+.13*i,-11-i*.8,.3*(-1)**i,.9-.05*i,'¡se cae todo!' if i==0 else '')
golpe(o,-12);corte(h,-.2,42,-23);bat([o+.75,o+1.],-19,0,'batería en cero')
# 6 no estas roto: estas vacio. Come. Duerme. Descansa
z=pal('No estás roto');w=pal('Estás vacío')-.12;e=pal('Come.')-.12;u=pal('Duerme');x=pal('Descansa');corte(cor('f'),.2,48,-22);crac(z-.02,-19,5);mal(z+.4,-19,'roto no');corte(w,.2,50,-22);bat([w+.3],-17,0,'vacío');tic(w+.6,-20,.7);corte(e,-.2,52,-19);mord(e+.18,-16,-.1,1.1,'come');bat([e+.3],-17,1);corte(u-.12,.2,53,-21);noche(u-.1,max(u+1.1,x-.1),-34,2);respi(u+.05,-19,-.1,1.,'duerme');bat([u+.25],-17,1);corte(x-.12,.2,54,-21);acorde(x-.05,cor('g')-x,-18,(60,64,67,72,76),55,3000,'descansa');bat([x+.2,x+.35],-17,1);camp(x+.5,84,-18,.3,1.)
# 7 a esa persona que nunca descansa
b=pal('a esa persona');f=pal('que nunca')-.12;i_=pal('nunca descansa');corte(cor('g'),0,56,-22);envia(cor('g')+.35,b+.4);corte(f,.2,58,-22);respi(f+.15,-20,0,.8,'cansancio');pop(i_+.35,-16,1.2,'¿ya comiste?');bat([i_+.5,i_+.62],-19,1);amores(i_+.6,2,-23,79)
redoble()
if __name__=='__main__':mezclar()
