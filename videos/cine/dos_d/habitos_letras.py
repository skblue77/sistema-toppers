"""python habitos_letras.py salida.js t1.txt desplaza1 frases1.txt [t2.txt desplaza2 frases2.txt ...] : (las que empiezan con ~ se oyen pero no se escriben) reparte el guion en frases cortas (| separa, *resalta*) y les pone el tiempo de cada palabra segun el reconocimiento de voz"""
import sys,ast,re,json,unicodedata,difflib
V=sys.argv[2:];TR=[(open(V[i+2]).read().strip().replace('\n','|'),V[i],float(V[i+1])) for i in range(0,len(V),3)]
nz=lambda w:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',w.lower()).encode('ascii','ignore').decode())
def pal(f):
    s=open(f).read();i=s.index('[[');W=ast.literal_eval(s[i:s.index('\n',i)]);P=ast.literal_eval(s[s.index('pausas')+7:].strip());return W,P
OUT=[]
for G,f,off in TR:
    W,P=pal(f);fr=[x.strip() for x in G.split('|')];A=[];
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
    for i in range(len(fr)):
        a=ini[i];b=ini[i+1] if i+1<len(fr) else fin
        for p,q in P:   # termina con la pausa, y empieza cuando de verdad suena
            if p-.25<a<q and q-p>.3:a=min(q-.05,b-.3)
        for p,q in P:
            if q-p>.45 and a+.4<p<b:b=min(b,p+.35)
        if fr[i][0]=='~' or re.match(r'Número siete$|La alarma \*al rev',fr[i]):continue
        OUT.append([round(a+off,2),round(b+off,2),fr[i]])
open(sys.argv[1],'w').write('const SUBL='+json.dumps(OUT,ensure_ascii=False)+';\n')
for o in OUT:print(o[0],o[1],o[2])
