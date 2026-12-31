"""python largo_letras.py t1.txt t2.txt separacion salida.js : reparte el guion en frases cortas (| separa, *resalta*) y les pone el tiempo de cada palabra segun el reconocimiento de voz"""
import sys,ast,re,json,unicodedata,difflib
G1="""Esto *ya no está vivo*|Es la cola de una *lagartija*|La soltó *para salvarse…*|y se sigue *moviendo sola*|Puede durar así *hasta media hora*|Y el que la atrapó|se queda *mirándola…*|convencido de que *todavía tiene algo*|*Tú* has hecho lo mismo con alguien
|Vas a conocer a *siete animales*|Cada uno cae en una *trampa distinta*|Y tú has caído *en casi todas*|El último te explica|por qué *sigues ahí…*|y es el que *nadie se espera*|Número siete. *El toro*
|Te dijeron que *odia el rojo*|*No es cierto*|Casi *ni lo distingue*|En una prueba, *ignoró al de rojo*|que estaba *quieto…*|y persiguió a *los que corrían*|No era el color|Era *el movimiento*
|Ahora piensa en *tu teléfono*|Ya estabas *tranquilo*|Ya *dormías bien*|Y de pronto… *un like*|*Una historia*|Un *«hola, ¿cómo has estado?»*|*No te buscaron*|Solo movieron *el trapito*|Y tú… *corriste*|Eso explica *por qué vuelves*|Pero no *por qué te quedas*|Número seis. *La paloma*
|Pusieron a unas palomas *frente a un botón*|A unas les daban comida *siempre*|A otras, solo *de vez en cuando*|Y un día, *dejaron de darles* a todas|¿Quiénes crees que *insistieron más?*|Las primeras *se rindieron*|Las otras *siguieron picando*|Y *picando*|Y *picando*|Porque quizás… *la siguiente sí*
|Si te hubieran tratado mal *todos los días*|ya *te habrías ido*|Pero un día *te ignoraba…*|y al otro te decía|que eras *lo mejor que le había pasado*|No te enganchó *el amor*|Te enganchó *no saber*|*cuándo iba a volver*|Número cinco. *Las hormigas*|que caminan *en círculo*
|Casi *no ven*|Cada una sigue *el olor* de la de adelante|Y si *pierden el camino*|empiezan a *seguirse entre ellas*|Hace más de *cien años*|un científico midió *uno de esos círculos*|*trescientos sesenta y cinco metros*|*Dos horas y media* por cada vuelta|Y siguieron *toda la noche*
|*Ninguna* se sale|¿Sabes *por qué?*|Porque todas creen que *van avanzando*|Revisas *su perfil*|Lees *el chat viejo*|Le cuentas la misma historia *a otro amigo*|Y sientes que *ya casi*|Pero llevas meses…|parado en *el mismo lugar*
|Hasta aquí, parece que los animales *son los tontos*|El que sigue… fue *más listo* que tú y que yo|Número cuatro. *El mono*|A unos monos les pagaban *con pepino*|y *todos contentos*|Hasta que uno vio que a la de al lado|*por hacer lo mismo…*|le daban *uvas*|Le ofrecieron *pepino otra vez*|Y hubo quien *lo aventó*
|Nadie le explicó *cuánto valía*|Lo entendió *solo*|Tú también *viste las uvas*|Viste cómo trataba *a otras personas*|*Con tiempo*|*Con ganas*|Y a ti, un *«luego te llamo»*|Pero en vez de *aventar el pepino…*|dijiste que *te gustaba*|¿Por qué un mono puede, *y tú no?*|Eso lo explica *un patito*"""
G2="""Número tres. *El patito*|Cuando nace, *se encariña*|con *lo primero* que ve moverse|Casi siempre *es su mamá*|Pero puede ser *una persona*|O *una pelota*|Un científico hizo la prueba *con unos gansos*|Nacieron, *lo vieron a él…*|y lo siguieron *a todos lados*
|Ahora acuérdate de *cuándo llegó* esa persona|¿Cómo *estabas tú?*|Quizá *solo*|Quizá saliendo de *otra historia*|A lo mejor *no era la persona correcta*|Era la que pasó…|cuando más necesitabas *seguir a alguien*|Y eso *cambia la pregunta*|Ya no es: *¿por qué se fue?*|Es: *¿qué me faltaba a mí…*|*cuando llegó?*|Número dos. *El que lo dejó todo*
|Hay una *babosa de mar*|que *se quita la cabeza…*|y *sigue viva*|La cabeza *se va caminando*|Atrás se queda *el cuerpo entero*|Con *el corazón* adentro|El cuerpo se sigue *moviendo solo*|*Días*|A veces, *meses*|Pero ella *ya no voltea*|Come un poquito|*Espera*|Y a algunas, en unas *tres semanas…*|les crece *otro cuerpo*|Con *corazón nuevo*
|Tú también *dejaste el corazón*|con alguien *que ya se fue*|Y llevas meses queriendo *ir a recogerlo*|*No regreses*|A ti también… *te va a crecer otro*|Y el *número uno*|El que *más tarda en soltar*|*No vuela*|No le crece *la cola*|No se quita *la cabeza*|Pero puede hacer algo|que el toro, la paloma y las hormigas *no pudieron*|*Darse cuenta*|Ese animal… *eres tú*
|El toro no sabe que *lo están provocando*|La paloma no sabe que *ya no hay comida*|La hormiga no sabe que *va en círculo*|*Tú sí*|Tú *ya lo sabías* antes de abrir este video|Por eso *te cuesta tanto*|No estás *confundido*|Estás *esperando…*|que *esta vez* sea diferente
|Así que hoy haz *una sola cosa*|No tienes que *olvidar a nadie*|Solo por hoy, *no piques el botón*|No corras detrás *del trapito*|Sal *un paso* del círculo|*Uno*|Al principio, la cola se va a *seguir moviendo*|Te va a llegar *un mensaje*|Vas a *soñar* con esa persona|Vas a *dudar*|Cuando pase, *acuérdate de la lagartija*|Que se mueva…|*no significa que esté viva*
|Dime en los comentarios *qué animal eres tú*|Y mañana, cuando te den ganas|de volver *a ese chat…*|vuelve mejor *a este video*"""
nz=lambda w:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',w.lower()).encode('ascii','ignore').decode())
def pal(f):
    s=open(f).read();i=s.index('[[');W=ast.literal_eval(s[i:s.index('\n',i)]);P=ast.literal_eval(s[s.index('pausas')+7:].strip());return W,P
OUT=[];sep=float(sys.argv[3])
for G,f,off in((G1,sys.argv[1],0.),(G2,sys.argv[2],sep)):
    W,P=pal(f);fr=[x.strip() for x in G.replace('\n','').split('|')];A=[];
    for i,x in enumerate(fr):A+=[(nz(w),i) for w in x.replace('*','').split() if nz(w)]
    B=[nz(w) for _,w in W];sm=difflib.SequenceMatcher(None,[a for a,_ in A],B,autojunk=False);T=[None]*len(A)
    for tag,a0,a1,b0,b1 in sm.get_opcodes():
        for k in range(a1-a0):
            if b1>b0:T[a0+k]=W[min(b1-1,b0+int(k*(b1-b0)/(a1-a0)))][0]
    fin=float(open(f).read().split()[1]);known=[(i,t) for i,t in enumerate(T) if t is not None];
    import numpy as np
    T=[float(np.interp(i,[k for k,_ in known],[t for _,t in known])) if t is None else t for i,t in enumerate(T)]
    ini=[None]*len(fr)
    for (w,i),t in zip(A,T):
        if ini[i] is None:ini[i]=t
    if f==sys.argv[2]:ini[0]=0.05
    for i in range(len(fr)):
        a=ini[i];b=ini[i+1] if i+1<len(fr) else fin
        for p,q in P:   # termina con la pausa, y empieza cuando de verdad suena
            if p-.25<a<q and q-p>.3:a=min(q-.05,b-.3)
        for p,q in P:
            if q-p>.45 and a+.4<p<b:b=min(b,p+.35)
        OUT.append([round(a+off,2),round(b+off,2),fr[i]])
open(sys.argv[4],'w').write('const SUBL='+json.dumps(OUT,ensure_ascii=False)+';\n')
for o in OUT:print(o[0],o[1],o[2])
