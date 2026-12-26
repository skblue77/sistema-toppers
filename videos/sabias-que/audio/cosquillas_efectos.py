"""Efectos y mezcla de LAS COSQUILLAS.  python cosquillas_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
def cosq(a,b,g=-21,p=0,nm='',s=0):   # dedos sobre la ropa
    n=int((b-a)/.075)
    for i in range(n):roce(a+.075*i,.055,g-(i%3),900,5200,p+.15*(-1)**i,s+i,nm if i==0 else '')
risa=lambda t,g=-16,p=.3,k=1.,b=1.5,n='':A(tomar('q_risa',0,b,k),t,g,p,small=-12,name=n)
# 1 no te puedes hacer cosquillas tu solo
q=pal('cosquillas');s=pal('tú solo');acorde(.05,s-.1,-25,(60,64,67),3,2300,'');golpe(0,-15,nombre='arranque');cosq(.45,s-.05,-18,0,'se hace cosquillas',4);pop(q,-19,1.1);tono(s,.5,420,250,-19,.4,'nada');pop(s+.05,-17,.7,'¿?');tic(s+.5,-20,.8)
# 2 intentalo; no pasa nada
n=pal('No pasa nada')-.12;corte(cor('b'),.2,8);pop(cor('b')+.12,-17,1.1,'¡inténtalo!');cosq(cor('b')+.25,n,-17,0,'inténtalo',9);pop(pal('la panza')-.05,-19,1.);pop(pal('el cuello'),-19,1.15);corte(n,-.2,10,-21);cosq(n+.05,cor('c')-.15,-21,0,'',30);mal(n+.3,-19,'nada');tic(n+.55,-20,.8);tic(n+.62,-22,.8)
# 3 tu cerebro ya sabe; le avisa a tu piel; se acaba la sorpresa
y=pal('ya sabe');d=pal('a dónde');a=pal('Le avisa');c=pal('y se acaba')-.12;z=pal('la sorpresa');corte(cor('c'),.2,18);amb('q_control',cor('c'),c,-36,200,5000,0,'el cerebro trabaja');glup(cor('c')+.15,-17,0,1.1,'tu cerebro');camp(y,79,-19,0,.8,'ya sabe')
for i in range(7):pip(d-.15+.15*i,-24,.04,700+90*i,'el plan' if i==0 else '',-.3+.1*i)
corte(a-.12,-.2,20,-22);pop(a+.05,-18,1.1,'ya voy yo');viaja(a,.7,-19,500,1300,-.4,.4,'el aviso');pop(a+.75,-18,.8,'ah, ok');corte(c,.2,22,-22);A(B('q_globo'),z-.1,-14,.1,small=-11,name='se desinfla la sorpresa');tono(z+.1,1.,520,150,-20,.4)
# 4 para que te de risa tiene que venir de alguien mas
r=pal('te dé risa');t_=pal('tiene que venir')-.12;m=pal('de alguien');corte(cor('d'),-.2,28);amb('q_pajaros',cor('d'),cor('e'),-36,300,8000,0,'');cosq(cor('d')+.15,r+.1,-21,0,'',50);mal(r+.05,-20,'solo no se puede');corte(t_,.2,30);pasos(t_,m,.17,-19,.7,.3,'llega ella',30);cosq(m-.15,cor('e')-.1,-18,.1,'cosquillas de verdad',60);risa(m,-14,-.2,.74,1.4,'¡se ríe!');risa(m+.35,-18,.35,1.05,1.3);acorde(m,cor('e')-m,-20,(60,64,67,72,76),31,3300,'');alegre(m+.05,-20)
# 5 tu casi todo lo haces solo
h=pal('lo haces');k=pal('Comes')-.12;l=pal('Duermes')-.12;u=pal('Te curas')-.12;corte(cor('e'),0,38,-23);acorde(cor('e')+.1,k-cor('e'),-24,(53,57,60,65),39,1700,'solo');pop(h+.1,-19,.8,'solo');corte(k,.2,40,-22);A(B('q_mordida',a=0,b=.6),k+.2,-18,0,small=-13,name='comes');A(modal(np.array([2600,4100,6100]),[.2,.14,.08],[1,.5,.3],.6,.4,41),k+.55,-23,.2,small=-12);corte(l,-.2,42,-22);A(B('q_respira',a=0,b=1.1),l+.1,-17,-.1,small=-14,name='duermes');noche(l,u,-34,0,'');corte(u,.2,44,-22);A(B('q_cinta',a=0,b=.5),u+.15,-18,0,small=-12,name='la curita');lat(u+.6,-15)
# 6 esta bien, eres fuerte
f=pal('Eres fuerte')-.12;corte(cor('f'),.2,48,-23);A(B('q_respira',a=0,b=1.),cor('f')+.1,-21,0,small=-14,name='respira');corte(f,-.2,50,-19);A(B('q_tela',a=0,b=.7),f+.05,-17,.1,small=-12,name='la capa');acorde(f+.1,cor('g')-f-.15,-18,(55,60,64,67,72),51,3300,'eres fuerte');golpe(f+.1,-14)
# 7 hasta tu risa necesita a alguien
x=pal('hasta tu risa');w=pal('necesita')-.12;o=pal('a alguien');corte(cor('g'),0,56,-24);noche(cor('g'),w,-36,1,'');risa(x+.1,-21,-.3,.74,.7,'te ríes solo');tono(x+.85,.5,300,190,-24,.3);corte(w,.2,58,-22);pasos(w,o,.2,-19,.6,.2,'viene alguien',58);cosq(o,33.1,-19,.1,'',90);risa(o+.02,-14,-.2,.74,1.3,'¡ja ja!');risa(o+.25,-17,.35,1.05,1.1);acorde(o,33.2-o,-16,(60,64,67,72,76),59,3700,'a alguien');amores(o+.1,5,-21,79)
redoble()
if __name__=='__main__':mezclar()
