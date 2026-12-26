"""Efectos y mezcla de LA HUELLA (corto de 30 s).  python huella_efectos.py carpeta_con_musica_y_voz salida"""
from tanda12 import *
A1,A2,A3,A4=PARTES(.2,.42,.62,.86)     # las mismas partes que motor/huella.js
# 1 las pisadas de la luna siguen ahi
q=pal('en la luna…');z=pal('siguen ahí?');golpe(0,-15,nombre='arranque');vacio(0,cor('b'),-29,(38,45,50),'silencio de la luna')
[A(sub(.2,95,52,.03,.07,1.8,.5),t,-14,.15*(-1)**i,small=-10,name='pasos en la luna' if i==0 else '') for i,t in enumerate(np.arange(.25,z-.2,.62))];brilla(q+.1,-20,.3,'la Tierra');corte(z-.1,.2,3,-20);fila([z,z+.14,z+.28],(64,67,72),-18,'siguen ahí')
# 2 no hay viento que las borre
e=pal('las borre.');corte(cor('b'),.2,8,-20);viento10(cor('b')+.1,cor('c')-.1,-24,2,'viento en la playa');roce(e-.25,.6,-17,400,3200,.1,9,'el viento la borra');vacio(e+.2,cor('c')-.05,-30)
# 3 en negro
arranque_negro()
# 4 sin voz: esa persona pasa y deja la marca, no se borra tallando, abre la ventana y llega gente
corte(S4,.2,20,-20);pasos(S4+.1,A1-.1,.3,-16,-.1,.5,'pasa por tu vida');lat(S4+(A1-S4)*.6,-13);triste(S4+(A1-S4)*.7,.7,-22)
corte(A1,-.2,22,-21);w=A2-A1
for i in range(int(w/.35)):roce(A1+.1+.35*i,.28,-17-.2*(i%2),900,5200,.25*(-1)**i,30+i,'talla y talla' if i==0 else '')
gotas(A1+w*.6,3,-19,-.1)
corte(A2,.2,24,-20);w=A3-A2;A(tomar('q_puerta',0,.5,1.1),A2+w*.35,-15,.2,small=-12,name='abre la ventana');viento10(A2+w*.35,A3+.2,-25,5,'aire nuevo');campo(A2+w*.4,A4,-33,3);respi(A2+w*.55,-16,0,1.,'respira')
corte(A3,-.2,28,-20);w=A4-A3;pasos(A3+.05,A3+w*.55,.16,-16,.5,-.2,'llegan tus amigos');fila([A3+w*.35+.13*i for i in range(5)],(60,64,67,72,76),-18,'huellas nuevas');[pop(A3+w*(.15+.1*i),-19,.9+.1*i,'') for i in range(7)]
corte(A4,.2,34,-19);vacio(A4,CORTE-.05,-29);golpe(A4+.15,-15);lat(A4+.6,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
