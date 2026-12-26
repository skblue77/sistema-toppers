"""Efectos y mezcla de LA VENTANA (corto de 30 s).  python ventana_efectos.py carpeta_con_musica_y_voz salida"""
from tanda12 import *
A1,A2,A3,A4=PARTES(.18,.38,.6,.86)     # las mismas partes que motor/ventana.js
def pincel(t,g=-15,p=0,n='',s=0):roce(t,.26,g,700,4600,p,s+int(t*37),n)
# 1 Van Gogh pinto La noche estrellada cuando estaba internado
q=pal('La noche estrellada…');z=pal('estaba internado?')-.2;golpe(0,-15,nombre='arranque')
for i in range(int((z-.2)/.42)):pincel(.2+.42*i,-15,.2*(-1)**i,'pinta' if i==0 else '',i)
brilla(q+.1,-18,.3,'la noche estrellada');fila([q+.3+.12*i for i in range(4)],(67,72,76,79),-20);corte(z,.2,3,-20);A(tomar('q_puerta',0,.6,.75),z+.15,-14,0,small=-8,name='puerta de hierro');triste(z+.5,.9,-20)
# 2 lo que veia por su ventana
e=pal('por su ventana.');corte(cor('b'),.2,8,-20);noche(cor('b'),cor('c')-.05,-33,2);viento10(cor('b')+.3,cor('c')-.05,-28,3,'la noche se mueve');acorde(e-.2,cor('c')-e+.1,-19,(57,60,64,69),11,2400);brilla(e+.3,-19,-.2)
# 3 en negro
arranque_negro()
# 4 sin voz: dia 40 en la cama, se abre la ventana, pinta, y lo cuelga
corte(S4,.2,20,-20);vacio(S4,A1,-30,(38,45,50),'día 40');[tic(S4+.15+.5*i,-19,.8,.2*(-1)**i) for i in range(int((A1-S4-.1)/.5))];bur(S4+(A1-S4)*.6,-26)
corte(A1,-.2,22,-20);w=A2-A1;A(tomar('q_puerta',0,.5,1.15),A1+w*.16,-15,.2,small=-11,name='abre la ventana');viento10(A1+w*.2,A2+.1,-23,5,'entra la noche');fila([A1+w*(.3+.09*i) for i in range(6)],(60,64,67,71,74,79),-19)
corte(A2,.2,24,-20);w=A3-A2
for i in range(int(w/.3)):pincel(A2+.1+.3*i,-14,.3*(-1)**i,'pinta y pinta' if i==0 else '',50+i)
acorde(A2+w*.3,w*.7,-22,(60,64,67),25,2200)
corte(A3,-.2,28,-19);w=A4-A3;madera(A3+.12,-13,0,1.,'lo cuelga');acorde(A3+w*.12,w*.8,-16,(60,64,67,72,76),29,3000);pasos(A3+w*.2,A3+w*.42,.18,-17,.5,.1,'');brilla(A3+w*.45,-18,.2,'les gusta')
corte(A4,.2,34,-19);viento10(A4,CORTE-.05,-26,7);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
