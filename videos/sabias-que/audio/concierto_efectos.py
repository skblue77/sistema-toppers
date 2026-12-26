"""Efectos y mezcla de EL ULTIMO CONCIERTO (corto de 30 s).  python concierto_efectos.py carpeta_con_musica_y_voz salida"""
from tanda11 import *
A1,A2,A3,A4=PARTES(.24,.48,.68,.84)     # las mismas partes que motor/concierto.js
Am=(45,52,57,60,64);C_=(48,55,60,64,67);F_=(41,53,57,60,65);G_=(43,50,55,59,67)
# 1 se fue cuatro meses despues
q=pal('cuatro meses');z=pal('su esposa?');golpe(0,-15,nombre='arranque');rasga(.1,Am,-17,0,'guitarra');rasga(.7,F_,-18);rasga(1.25,C_,-18);corte(q-.12,.2,3,-20)
for i in range(4):hoja(q+.05+.26*i,-16,.1*i,'cuatro meses' if i==0 else '')
triste(z+.1,1.,-20,'su esposa')
# 2 en su ultimo concierto hablaba de ella
h=pal('hablaba de ella.');corte(cor('b'),.2,8,-21);rasga(cor('b')+.15,Am,-18);rasga(cor('b')+.8,G_,-19);acorde(h-.2,1.9,-20,(60,64,67,72),11,2500,'habla de ella');amores(h,3,-22,76)
# 3 en negro
arranque_negro()
# 4 sin voz: bailan en 1968, bailan 35 años despues, una silla vacia, y el toca para ella
corte(S4,.2,20,-20);w=(A1-S4)/4;[rasga(S4+.08+w*i,(C_,G_,Am,F_)[i],-17,0,'bailan' if i==0 else '') for i in range(4)];amores(S4+.3,4,-21,76)
corte(A1,-.2,24,-20);hoja(A1+.1,-16,0,'35 años después');w=(A2-A1)/3;[rasga(A1+.12+w*i,(C_,Am,F_)[i],-19,0,'',.05) for i in range(3)]
corte(A2,.2,26,-20);vacio(A2,A3,-31,(38,45,50),'la silla vacía');cuerda(A2+.35,57,-17,0,1.4);cuerda(A2+1.0,52,-18,0,1.3);gotas(A2+.6,3,-18,-.2)
corte(A3,-.2,30,-20);rasga(A3+.08,F_,-17);rasga(A3+.55,C_,-17);acorde(A3+.1,A4-A3,-20,(60,64,67,72,76),31,3000,'toca para ella');brilla(A3+.5,-20,.3)
corte(A4,.2,34,-19);rasga(A4+.06,Am,-16);lat(A4+.55,-11);lat(A4+1.1,-10);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
