"""Efectos y mezcla de LA BICICLETA.  python bici_efectos.py carpeta_con_musica_y_voz salida"""
from tanda12 import *
# 1 empezo a boxear porque le robaron la bicicleta
m=pal('Muhammad')-.12;p_=pal('porque')-.12;r=pal('le robaron');golpe(0,-15,nombre='arranque');timbre(.12,-14,.1);corte(m,.2,3,-20);publico(m,p_,-23,1,'la arena');[guantazo(m+.12+.35*i,-14+(i%3),.2*(-1)**i,'golpes' if i==0 else '') for i in range(int((p_-m-.2)/.35))];corte(p_,-.2,6,-20);A(barrido(.8,[(0,300),(.8,1500)],1.1,[(0,.2),(.3,1),(.8,0)],7),r-.05,-14,.4,small=-10,name='se la roban');cadena_b(r-.1,r+.9,22,-19,.4);triste(r+.8,1.,-20)
# 2 doce años, el policia, le iba a pegar al ladron
d=pal('doce años.');f=pal('Fue con')-.12;y=pal('y le dijo')-.12;g_=pal('le iba a pegar');corte(cor('b'),.2,10,-21);pop(d,-15,1.1,'12 años');corte(f,-.2,12,-21);pasos(f+.05,f+.6,.15,-16,-.4,-.1,'llega con el policía');corte(y,.2,14,-20);A(barrido(.6,[(0,180),(.5,900),(.6,900)],1.,[(0,.1),(.5,1),(.6,0)],15),g_-.5,-17,name='enojo');golpe(g_,-13);[guantazo(g_+.25+.52*i,-17,.2) for i in range(3)]
# 3 el policia entrenaba boxeadores
b=pal('primero…');a=pal('aprende a pelear.');corte(cor('c'),.2,18,-21);[guantazo(cor('c')+.15+.62*i,-13,.3,'costal' if i==0 else '') for i in range(int((b-cor('c'))/.62))];pop(b,-16,.9);corte(a-.12,-.2,20,-20);guantazo(a+.35,-10,-.2,'se pone los guantes');guantazo(a+.42,-11,.2);campana_b(a+.7,2,-17)
# 4 casi diez años despues, campeon del mundo
k=pal('campeón del mundo.');s=pal('ya era')-.12;corte(cor('d'),.2,24,-20);w=s-cor('d')
for i in range(6):pop(cor('d')+.1+(w-.25)/6*i,-17,.9+.09*i,'pasan los años' if i==0 else '');guantazo(cor('d')+.2+(w-.25)/6*i,-15,.2*(-1)**i)
corte(s,-.2,26,-19);campana_b(s+.05,3,-13);publico(k-.4,cor('e')-.05,-17,3,'la gente grita');acorde(k-.05,cor('e')-k,-17,(60,64,67,72,76),27,3000,'campeón del mundo')
# 5 a ti tambien te quitaron algo
q=pal('te quitaron algo.');t_=[pal(x)-.12 for x in('Un trabajo.','Un plan.','Una persona.','Y sentiste')];e=pal('era el final.');corte(cor('e'),.2,34,-21);A(barrido(.6,[(0,400),(.6,1500)],1.1,[(0,.2),(.2,1),(.6,0)],31),q+.05,-15,.3,small=-11,name='te lo quitan')
for i in range(3):corte(t_[i],.2*(-1)**i,36+i,-21);pop(t_[i]+.1,-16,1.-.1*i);A(barrido(.4,[(0,400),(.4,1600)],1.1,[(0,.2),(.15,1),(.4,0)],40+i),t_[i]+(t_[i+1]-t_[i])*.45,-15,.4,small=-12)
corte(t_[3],.2,40,-22);vacio(t_[3],cor('f'),-29);golpe(e,-13,nombre='el final');gotas(e+.2,3,-19)
# 6 a lo mejor era tu bicicleta
z=pal('tu bicicleta.');corte(cor('f'),.2,44,-21);brilla(cor('f')+.3,-20,.3,'una luz');corte(pal('era tu')-.12,-.2,46,-20);cadena_b(z-.35,z+.35,18,-20,.3);timbre(z+.25,-14,.2,'timbre');acorde(z,cor('g')-z-.05,-17,(60,64,67,72,76),48,3000);guantazo(z+.5,-14,-.2,'el guante')
# 7 a tu amigo
u=pal('tu amigo…');j=pal('quitar algo.');corte(cor('g'),0,52,-22);envia(cor('g')+.35,u+.4);notif(pal('al que le')+.1,-15);timbre(j+.1,-20,.2,'');lat(j+.6,-13)
redoble()
if __name__=='__main__':mezclar()
