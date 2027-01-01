"""python corto_ritmo.py frases.txt palabras.json fin salida.json : tiempos de un corto.
frases.txt: una linea por subtitulo (*asi* lo que va en color); '@nombre [+-seg]' empieza una escena en la frase que sigue. palabras.json: [[segundo,palabra],...] de la voz ya unida.
salida: {"esc":[inicios],"nom":[nombres],"fin":s,"subs":[[desde,hasta,texto]],"pal":[...]}"""
import sys,re,json,unicodedata,difflib
lim=lambda s:re.sub(r'[^a-z0-9ñ]','',''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('ñ','#')) if not unicodedata.combining(c)).replace('#','ñ'))
L=[l.strip() for l in open(sys.argv[1]) if l.strip()];W=json.load(open(sys.argv[2]));FIN=float(sys.argv[3])
F=[];E=[];pend=None
for l in L:
    if l[0]=='@':p=l[1:].split();pend=(p[0],float(p[1]) if len(p)>1 else -.12);E.append([pend[0],len(F),pend[1]])
    else:F.append(l)
pal=[(i,lim(w)) for i,f in enumerate(F) for w in f.replace('*','').split() if lim(w)];a=[w for _,w in pal];b=[lim(w) for _,w in W]
T=[None]*len(a);m=difflib.SequenceMatcher(None,a,b,autojunk=False);bien=0
for o,i,j,k,l in m.get_opcodes():
    if o=='equal':
        for d in range(j-i):T[i+d]=W[k+d][0];bien+=1
    elif o=='replace':
        for d in range(j-i):T[i+d]=W[min(l-1,k+round(d*(l-k)/(j-i)))][0]
for i,t in enumerate(T):
    if t is None:
        q=[(x,T[x]) for x in range(len(T)) if T[x] is not None];p=[z for z in q if z[0]<i][-1:] or q[:1];n=[z for z in q if z[0]>i][:1] or q[-1:]
        (x0,t0),(x1,t1)=p[0],n[0];T[i]=t0+(t1-t0)*(i-x0)/max(1,x1-x0)
S=[]
for i,f in enumerate(F):
    k=[x for x,(z,_) in enumerate(pal) if z==i];ini=T[k[0]];u=T[k[-1]]+.10+.065*len(a[k[-1]]);S.append([max(0,ini-.06),u+.22,f])
for i in range(len(S)-1):
    h=S[i+1][0]-S[i][1];S[i][1]=S[i+1][0] if h<.45 else S[i][1]+.1
S[-1][1]=min(S[-1][1]+.3,FIN-.1)
esc=[0. if z==0 else round(max(0,T[next(x for x,(q,_) in enumerate(pal) if q==i)]+d),3) for z,(n,i,d) in enumerate(E)]
pal_=[[round(t,3),w] for t,w in zip(T,a)];X={}
for q in sys.argv[5:]:   # marca=palabra[:cual][+seg]  p. ej. luz2=encendio:0+.1
    n,v=q.split('=');v,_,o=v.partition('+');w,_,c=v.partition(':');X[n]=round([t for t,z in pal_ if z==w][int(c or 0)]+float(o or 0),3)
print(X)
json.dump(dict(**X,pal=pal_,esc=esc,nom=[e[0] for e in E],fin=FIN,subs=[[round(x,3),round(y,3),t] for x,y,t in S]),open(sys.argv[4],'w'),ensure_ascii=False)
print(f'{bien} de {len(a)} palabras calzan');[print(f'{t:6.2f} {n}') for t,(n,_,_) in zip(esc,E)];[print(f'   {x:6.2f}-{y:6.2f} {t}') for x,y,t in S]
