"""Efectos y mezcla de EL LORO.  python loro_efectos.py carpeta_con_musica_y_voz salida"""
from tanda5 import *
lab_=lambda a,b,g=-35,s0=0.,n='':amb('q_control',a,b,g,150,5000,s0,n)
def hab(t,g=-20,p=0,n='',m=(6,8,7),paso=.13):   # el loro habla: graznidos cortos con tono (hechos con codigo)
    for i,k in enumerate(m):
        d=.09;q=tt(d);f=140*k*(1+.12*np.sin(np.pi*q/d));y=np.sign(np.sin(TAU*np.cumsum(f)/SR))*.5+.4*np.sin(TAU*np.cumsum(f*2.02)/SR);A(filt(y,700,4200)*(.7+.3*np.sin(TAU*62*q))*env(d,[(0,0),(.012,1),(d*.7,.8),(d,0)]),t+paso*i,g,p,small=-14,name=n if i==0 else '')
# 1 se despidio
d=pal('se despidió');s=pal('sin saber');lab_(0,cor('b'),n='laboratorio');golpe(0,-15,nombre='arranque');hab(.3,-19,0,'el loro');A(B('q_alas',a=0,b=.7),d-.1,-20,.1,small=-13,name='saluda');hab(d+.05,-18,0,'adios',(8,6));pop(d+.05,-19,1.);triste(s,1.2,-22,'la ultima vez')
# 2 Alex; colores formas contar
a=pal('Alex');c=pal('Sabía colores')-.12;f=pal('formas');k=pal('y contar');corte(cor('b'),.2,8);lab_(cor('b'),cor('c'),-36,1.);pop(a,-17,.8,'Alex');hab(a+.2,-20,0,'',(7,9));corte(c,.2,10)
for i in range(3):camp(c+.24+.09*i,(72,76,79)[i],-20,.1+.2*i,.5,'colores' if i==0 else '');pop(f+.1*i,-19,.8+.15*i,'formas' if i==0 else '',);camp(k+.16*i,(79,81,84)[i],-19,.1+.2*i,.5,'uno dos tres' if i==0 else '')
# 3 treinta anos
u=pal('durante');corte(cor('c'),-.2,18);lab_(cor('c'),cor('d'),-36,2.);hab(cor('c')+.3,-21,-.3);sube_num(cor('c')+.2,u+.9,30,-23,'30 anos');acorde(cor('c')+.1,cor('d')-cor('c')-.1,-24,(60,64,67,71),19,2300,'juntos');amores(u,4,-23)
# 4 una noche lo guardo
j=pal('en su jaula');l=pal('le dijo');corte(cor('d'),0,26,-22);noche(cor('d'),cor('f'),-34,0,'noche');A(B('q_prende'),cor('d')+.1,-22,.3,small=-15,name='lampara');clon(j+.1,-16,1.4,-.2,'cierra la jaula');sube(l-.3,.5,-26,200,900,27)
# 5 portate bien; te quiero; te veo manana
q=pal('Te quiero')-.12;v=pal('Te veo')-.12;pop(cor('e')+.12,-18,.9,'portate bien');pop(q+.1,-18,1.1,'te quiero');pop(v+.1,-18,.8,'te veo manana');acorde(cor('e')+.05,cor('f')-cor('e')-.1,-23,(53,57,60,64,69),29,1900,'se despide');lat(q+.15,-15);amores(q+.2,4,-24);A(B('q_apaga'),cor('f')-.4,-18,.3,small=-14,name='apagan la luz')
# 6 ya no desperto
x=pal('ya no despertó')-.12;corte(cor('f'),0,36,-24);amb('q_pajaros',cor('f'),x+.2,-34,400,8000,.5,'manana');pasos(cor('f')+.2,cor('f')+1.1,.3,-20,.6,.3,'llega ella',40);corte(x,0,38,-25);vacio(x,cor('g'),-32,(38,45,50),'silencio');triste(x+.15,1.4,-20,'no desperto');A(B('q_goteo',a=0,b=.5),x+1.3,-23,.2,small=-15,name='lagrima')
# 7 nadie te avisa
y=pal('cuál es')-.12;z=pal('la última vez',1);corte(cor('g'),.2,46);pop(cor('g')+.15,-20,.9,'nos vemos');pop(cor('g')+.45,-20,1.1);corte(y,0,48,-24);tono(y+.05,.5,300,180,-24,.3);A(B('q_puerta'),z-.1,-13,.3,small=-12,name='se cierra');golpe(z,-14);triste(z+.2,.9,-23)
# 8 diselo hoy
w=pal('díselo')-.12;corte(cor('h'),-.2,56);acorde(cor('h')+.1,w-cor('h'),-25,(53,57,60,65),57,1900,'');teclas(cor('h')+.35,5,-22,.13,'le escribes');corte(w,.2,58);pop(w+.1,-17,1.,'te quiero');acorde(w+.1,33.1-w,-16,(60,64,67,72,76),59,3700,'diselo hoy');alegre(w+.2,-19);amores(w+.35,5,-21,79);lat(w+.3,-13)
redoble()
if __name__=='__main__':mezclar()
