"""Efectos y mezcla de BEETHOVEN.  python beeth_efectos.py carpeta_con_musica_y_voz salida"""
from tanda16 import *
C=lambda k:cor(k)
# 1 tuvieron que darle la vuelta para que viera los aplausos
a=pal('tuvieron que')-.12;b=pal('para que viera')-.12;golpe(0,-15,nombre='arranque');[tecla_p(.12+.26*i,m,-17,0,1.3,'piano' if i==0 else '') for i,m in enumerate((60,64,67,72))];corte(a,.2,3,-20);aire(a+.6*(b-a),.55,-14,300,1900,.1,4,'le da la vuelta');roce(a+.3*(b-a),.2,-17,300,2400,-.2,5);corte(b,-.2,5,-20);aplausos(b,C('b')+.05,-13,'aplausos',1,80);publico(b,C('b'),-22,2);brilla(b+.2,-17)
# 2 estaba sordo; la novena
q=pal('Y acababan de tocar')-.12;n=pal('su Novena Sinfonía.')-.1;corte(C('b'),.2,8,-20);vacio(C('b'),q,-22,nombre='sordo');[tecla_p(C('b')+.25+.3*i,(72,67,64)[i],-24-4*i,.4-.3*i,.6) for i in range(3)];golpe(C('b')+.2,-12);corte(q,-.2,10,-20);orquesta(q+.02,C('c')-.05,-16);golpe(n,-11,nombre='la Novena')
# 3 la gente aplaudia y el de espaldas
s=pal('y él seguía')-.12;corte(C('c'),.2,14,-20);aplausos(C('c'),s,-12,'¡bravo!',3,95);publico(C('c'),s,-18,3);corte(s,-.2,16,-20);aplausos(s,C('d'),-27,'lejos, apagado',4,60);vacio(s,C('d'),-25);hoja(s+.6,-16,0,'la partitura')
# 4 una cantante lo tomo del brazo y lo volteo
t1=pal('lo tomó')-.12;t2=pal('y lo volteó.')-.12;w=C('e')-t2;corte(C('d'),.2,20,-20);pasos(C('d')+.05,t1-.1,.2,-16,-.7,-.2,'la cantante');corte(t1,-.2,22,-20);roce(t1+.3,.25,-13,300,2600,0,5,'del brazo');lat(t1+.5,-13);corte(t2,.2,24,-20);aire(t2+w*.18,.5,-13,300,1900,.1,6,'lo voltea');aplausos(t2+w*.25,C('e'),-12,'por fin los ve',5,95);acorde(t2+w*.28,w*.7,-16,(60,64,67,72,76),29,2900)
# 5 a ti tambien te estan aplaudiendo
j1=pal('Tu mamá.')-.12;j2=pal('Un amigo.')-.12;j3=pal('Alguien')-.12;z=pal('no te lo dice.')-.1;corte(C('e'),.2,34,-21);aplausos(C('e')+.2,j1,-24,'bajito',6,50);corte(j1,-.2,36,-21);loza(j1+.1,-24,.4);pop(j1+.14,-14,1.2,'¡es mi hijo!');corte(j2,.2,38,-21);publico(j2,j3,-29,6);pop(j2+.14,-14,1.,'es el mejor');corte(j3,-.2,40,-21);noche(j3,C('f'),-32,5);amores(j3+.2,4,-19);golpe(z,-13,nombre='nunca te lo dijo')
# 6 es que estas de espaldas
k=pal('es que estás')-.12;w=C('g')-k;corte(C('f'),.2,44,-20);vacio(C('f'),k,-22,nombre='solo');pop(C('f')+.17,-16,.8,'nadie me ve');corte(k,-.2,46,-20);sube(k+.05,w*.4,-17,200,1700,5,0,'se prende la luz');aplausos(k+w*.2,C('g'),-13,'todos aplauden',7,95);aire(k+w*.6,.5,-15,300,1900,.1,6,'date la vuelta');acorde(k+w*.5,w*.48,-16,(60,64,67,72,76),45,3000)
# 7 a esa persona
u=pal('esa persona…');j=pal('cuánto la admiran.');corte(C('g'),0,52,-22);envia(C('g')+.35,u+.4);notif(pal('que no sabe')+.1,-15);lat(j-.1,-12);lat(j+.5,-13)
redoble()
if __name__=='__main__':mezclar()
