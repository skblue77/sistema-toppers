"""Efectos y mezcla de EL PAPELITO.  python papelito_efectos.py carpeta_con_musica_y_voz salida"""
from tanda13 import *
def despega(t,g=-14,p=0,n='',k=1.):A(barrido(.26,[(0,700*k),(.2,3400*k),(.26,3800*k)],.8,[(0,.2),(.17,1),(.26,0)],int(t*37)),t,g,p,small=-11,name=n);pop(t+.22,g-1,1.3*k)
def pegado(t,g=-13,p=0,n=''):A(sub(.07,300,170,.01,.025,1.6,.4),t,g,p,small=-11,name=n);roce(t+.01,.12,g-4,700,4200,p,3)
# 1 nacio de un pegamento que casi no pegaba
n=pal('nació de')-.12;z=pal('que casi no pegaba?');golpe(0,-15,nombre='arranque');hoja(.2,-16,.1,'papelito');[pop(.35+.12*i,-18,1.1+.1*i) for i in range(3)];corte(n,.2,3,-20);A(tomar('q_globo',0,.4,1.1),n+.2,-18,-.3,small=-13,name='pegamento');despega(z+.05,-14,.2,'se despega');roce(z+.35,.5,-18,500,3000,.3,5);mal(z+.85,-16)
# 2 un cientifico; se pegaba y se despegaba
a=pal('Se pegaba…')-.12;q=pal('Se pegaba…');y=pal('y se despegaba.');corte(cor('b'),.2,8,-20);bur(cor('b')+.15,-17,.2,.1,.8,'burbujea');bur(cor('b')+.8,-19,.3,.2,.7);corte(a,-.2,10,-20);pegado(q,-11,0,'se pega');despega(y,-12,.1,'se despega')
# 3 pasaron anos
s=pal('sin que supieran')-.12;v=pal('para qué servía.');corte(cor('c'),.2,14,-20);[tic(cor('c')+.1+.16*i,-17-.1*i,1+.1*(i%2),.3*(-1)**i) for i in range(int((s-cor('c')-.1)/.16))];sube_num(cor('c')+.15,s-.1,6,-20,'pasan los años');corte(s,-.2,16,-20);[pop(v-.1+.12*i,-16,.9+.15*i,'¿para qué?' if i==0 else '') for i in range(3)]
# 4 al companero se le caian
c_=pal('a un compañero…');d=pal('se le caían')-.12;w=pal('de su libro.');corte(cor('d'),.2,24,-20);acorde(cor('d')+.1,d-cor('d')-.2,-19,(55,60,64,67),25,2200,'el coro');hoja(c_,-17,.1,'el libro');corte(d,-.2,26,-20);[hoja(d+.2+.17*i,-17-.4*i,.3*(-1)**i,'se le caen' if i==0 else '') for i in range(6)];pegado(w+.15,-11,.1,'¡aquí!');pegado(w+.33,-13,-.1);alegre(w+.3,-16,'¡aquí!')
# 5 no sirves, eres poquito, no encajas
e=pal('que no sirves.');p=pal('Que eres')-.12;k=pal('Que no encajas')-.12;corte(cor('e'),.2,34,-21);triste(cor('e')+.3,.9,-20);clon(e,-14,.7,0,'no sirve');corte(p,-.2,36,-21);tono(p+.3,.7,520,190,-18,.2,'se hace chiquito');corte(k,.2,38,-21)
for i in range(int((cor('f')-k-.12)/.4167)):madera(k+.12+.4167*(i+.5),-13,.2,.8,'no encaja' if i==0 else '',i)
# 6 no te han puesto donde te necesitan
r=pal('no sirvas…');h=pal('es que no te')-.12;m=pal('donde te necesitan.');corte(cor('f'),.2,44,-20);mal(r+.35,-14,'no es que no sirvas');corte(h,-.2,46,-20);pasos(m-.45,m,.12,-16,-.6,0,'llega');acorde(m,cor('g')-m,-17,(60,64,67,71,76),47,3000);alegre(m+.05,-16,'gracias');risas(m+.3,-20,'')
# 7 a tu amigo
u=pal('tu amigo…');j=pal('no sirve para nada.');corte(cor('g'),0,52,-22);envia(cor('g')+.35,u+.4);notif(pal('el que cree')+.1,-15);lat(j+.2,-12);lat(j+.9,-13)
redoble()
if __name__=='__main__':mezclar()
