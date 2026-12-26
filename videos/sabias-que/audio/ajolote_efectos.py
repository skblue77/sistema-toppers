"""Efectos y mezcla de EL AJOLOTE.  python ajolote_efectos.py carpeta_con_musica_y_voz salida"""
from tanda8 import *
agua=lambda a,b,g=-31,s=0.,n='':amb('q_agua',a,b,g,80,2600,s,n)
def crece(t,d=.7,g=-19,n='',s=0):tono(t,d,220,660,g,.35,n);sube(t,d,g-5,600,2600,s);camp(t+d,79,g,0,.8)
# 1 le vuelve a crecer un pedazo del corazon
v=pal('le vuelve');c=pal('un pedazo');agua(0,cor('b'),n='bajo el agua');golpe(0,-15,nombre='arranque');bur(.25,-19,-.2,nombre='burbujas');lat(v-.35,-16);crece(v+.05,max(.4,c-v),-18,'le vuelve a crecer',3);lat(c+.35,-12);pop(c+.3,-18,1.1)
# 2 pierde una pata, le sale otra; repone el corazon
p=pal('pierde');o=pal('le sale otra');l=pal('Si se lastima')-.12;h=pal('el corazón…');r=pal('lo repone');corte(cor('b'),.2,8);agua(cor('b'),cor('c'),-32,3.);pop(p+.15,-16,.7,'pierde la pata');tono(p+.2,.4,420,210,-21,.3);crece(o,.45,-18,'le sale otra',9);bur(o+.5,-22,.3);corte(l,-.2,10);golpe(l+.45,-14);mal(l+.5,-21,'se lastima');lat(h,-16);crece(r-.1,.6,-17,'lo repone',11);lat(r+.6,-12);lat(r+1.35,-13)
# 3 ni una cicatriz
q=pal('ni una');corte(cor('c'),.2,18);agua(cor('c'),cor('d'),-33,6.);roce(q-.15,.35,-18,1200,6000,-.2,4,'busca la cicatriz');tic(q+.1,-20,1.3);brilla(q+.5,-18,.1,'nada')
# 4 solo en mexico; casi ya no quedan
m=pal('en México');k=pal('Y en libertad')-.12;z=pal('casi ya no');corte(cor('d'),-.2,28);amb('q_pajaros',cor('d'),k,-34,300,8000,0,'los canales');amb('q_olas',cor('d'),k,-37,100,2000);pop(m-.05,-16,1.,'México');alegre(m,-22);A(B('q_goteo'),m+.7,-22,.3,small=-13);corte(k,.2,30,-20);agua(k,cor('e'),-32,9.)
for i in range(6):pop(k+.35+(z+.5-k-.35)*i/5,-19-i*.6,1.1-.12*i,'van quedando menos' if i==0 else '')
triste(z+.6,.9,-22)
# 5 te arrancaron un pedazo
a=pal('te arrancaron');y=pal('Y creíste')-.12;w=pal('te ibas a quedar');corte(cor('e'),0,38,-22);vacio(cor('e'),cor('f'),-34);A(B('q_tela',a=0,b=.5),a+.05,-14,.1,small=-11,name='arranca');golpe(a+.12,-13);lat(a+.7,-16);corte(y,.2,40,-23);respi(y+.2,-21,-.1);tic(w,-22,.8);triste(w+.2,.9,-23)
# 6 dale tiempo; tambien se repone
t_=pal('El corazón…')-.12;s=pal('se repone');corte(cor('f'),.2,48,-22)
for i in range(int((t_-cor('f'))/.25)):tic(cor('f')+.12+.25*i,-21,1+.1*(i%2),.2*(-1)**i)
lat(t_+.15,-14);crece(s-.25,.6,-17,'se repone',49);lat(s+.5,-12);acorde(s+.3,cor('g')-s-.35,-20,(60,64,67,72),49,3000,'')
# 7 mandaselo a esa persona que hoy anda rota
e=pal('esa persona');x=pal('que hoy anda')-.12;corte(cor('g'),0,56,-22);envia(cor('g')+.35,e+.35);corte(x,.2,58,-22);agua(x,33.2,-33,2.);lat(x+.5,-15);amores(x+.7,5,-20,79,'un abrazo');lat(x+1.2,-15)
redoble()
if __name__=='__main__':mezclar()
