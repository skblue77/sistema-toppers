"""python habitos_ritmo.py guia.txt nueva.txt fin_nueva salida.js : casa las palabras de la voz de guia con las de la voz nueva (las dos ya completas, reconocidas con tiempos.py)
y escribe RIT=[[segundo nuevo, segundo de guia],...]. Con eso el video y los sonidos se estiran solos y no hay que mover escena por escena."""
import sys,ast,re,json,unicodedata,difflib
import numpy as np
nz=lambda w:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',w.lower()).encode('ascii','ignore').decode())
def pal(f):s=open(f).read();i=s.index('[[');return [(nz(w),t) for t,w in ast.literal_eval(s[i:s.index('\n',i)]) if nz(w)]
def casa(g,n,fin,paso=1.2,FG=347.0):
    A,B=pal(g),pal(n);sm=difflib.SequenceMatcher(None,[w for w,_ in A],[w for w,_ in B],autojunk=False);P=[]
    for a,b,k in sm.get_matching_blocks():
        for i in range(k):
            if k>=2 or len(A[a+i][0])>6:P.append((B[b+i][1],A[a+i][1]))
    P.sort();Q=[(0.,0.)]
    for v,t in P:   # anclas separadas, siempre hacia adelante y sin saltos raros de velocidad
        dv,dt=v-Q[-1][0],t-Q[-1][1]
        if dv>=paso and dt>=.5 and .45<dt/dv<2.2:Q.append((v,t))
    uv,ut=Q[-1];Q.append((fin,max(FG,ut+.5)) if fin>uv else (uv+2,FG));return Q,len(P)/max(1,len(A))
if __name__=='__main__':
    Q,c=casa(sys.argv[1],sys.argv[2],float(sys.argv[3]));open(sys.argv[4],'w').write('globalThis.RIT='+json.dumps([[round(a,3),round(b,3)] for a,b in Q])+';\n')
    r=[(b[1]-a[1])/(b[0]-a[0]) for a,b in zip(Q,Q[1:])];print(len(Q),'anclas; palabras casadas',f'{c:.0%}','; velocidad',f'{min(r):.2f} a {max(r):.2f}')
