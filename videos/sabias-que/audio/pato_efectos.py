"""Efectos y mezcla de EL PATO (corto de 30 s).  python pato_efectos.py carpeta_con_musica_y_voz salida"""
from tanda19 import *
A1,A2,A3,A4=PARTES(.2,.42,.64,.87)     # las mismas partes que motor/pato.js
# 1 es mentira que el cuac no hace eco
m=pal('es mentira…')-.1;z=pal('que el cuac')-.1;golpe(0,-15,nombre='arranque');olas(0,cor('b'),-26,1,'el lago');campo(0,cor('b'),-29,.3);bur(.3,-17,.2,.1,.7);mal(m+.05,-15);[cuac(z+.05+.32*i,-11-i,0,1.-.03*i,'cuac' if i==0 else '') for i in range(3)]
# 2 si hace, pero muy suave
y=pal('que casi nadie')-.12;corte(cor('b'),-.2,8,-22);olas(cor('b'),cor('c')-.02,-27,2);w=y-cor('b');cuac(cor('b')+.12,-9,-.4,1.,'cuac');cuac(cor('b')+w*.52,-21,.5,.97,'el eco');cuac(cor('b')+w*.68,-26,-.3,.95,'');corte(y,.2,10,-21);cuac(y+.3,-25,.3,.95,'casi no se oye')
# 3 en negro
arranque_negro()
# 4 sin voz: da su sombrilla; pasa de mano en mano; le regresa
w=A1-S4;corte(S4,.2,20,-20);lluvia11(S4,A4,-20,2);aire(S4+w*.35,.3,-15,500,2400,.1,2,'le da la sombrilla');alegre(S4+w*.6,-17)
w=A2-A1;corte(A1,-.2,22,-21);hoja(A1+.05,-14,-.3,'pasa un mes');aire(A1+w*.4,.3,-15,500,2400,.1,3);alegre(A1+w*.6,-17,'',(74,77,81))
w=A3-A2;corte(A2,.2,24,-21);hoja(A2+.05,-14,-.3,'pasan los meses');aire(A2+w*.4,.3,-15,500,2400,.1,4);alegre(A2+w*.6,-16,'',(76,79,83))
w=A4-A3;corte(A3,-.2,28,-21);triste(A3+.05,w*.2,-20);pasos(A3,A3+w*.4,.17,-14,-.8,-.2,'vuelve');brilla(A3+w*.45,-13,0,'la misma sombrilla');acorde(A3+w*.4,w*.58,-14,(60,64,67,72,76),29,2800)
corte(A4,.2,34,-20);olas(A4,CORTE,-25,5);cuac(A4+.12,-12,0,.92,'');lat(A4+.65,-11);se_enoja(A4)
redoble()
if __name__=='__main__':mezclar()
