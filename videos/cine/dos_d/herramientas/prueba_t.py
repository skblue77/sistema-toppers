"""prueba_t.py carpeta tema : tiempos de mentira (letras/14 s) para ver las escenas antes de tener la voz"""
import sys,json,re,unicodedata as U
D,T=sys.argv[1:3];n=lambda s:re.sub(r'[^a-z0-9ñ]','',''.join(c for c in U.normalize('NFD',s.lower()) if U.category(c)!='Mn'))
t=0;e=[];nm=[];su=[];pa=[]
for l in open(D+'/frases.txt').read().split('\n'):
    if not l.strip():continue
    if l[0]=='@':
        if nm:t+=.35
        nm.append(l[1:]);e.append(round(t,2));continue
    a=t
    for w in re.sub(r'[*«»]','',l).split():pa.append([round(t,2),n(w)]);t+=.13+len(n(w))*.055
    su.append([round(a,2),round(t,2),l])
import os
if os.path.exists(D+'/une.json'):
    for A,L in json.load(open(D+'/une.json')).get('mudas',[]):
        i=nm.index(A)+1;t0=e[i];tot=sum(q for _,q in L);e=[x+tot if k>=i else x for k,x in enumerate(e)];pa=[[x+tot if x>=t0 else x,w] for x,w in pa];su=[[x+tot if x>=t0 else x,y+tot if x>=t0 else y,z] for x,y,z in su];t+=tot
        for m,(n_,q) in enumerate(L):nm.insert(i+m,n_);e.insert(i+m,t0);t0+=q
json.dump(dict(pal=pa,esc=e,nom=nm,fin=round(t+1.2,2),subs=su),open(f'/home/user/sistema-toppers/videos/cine/dos_d/tiempos/{T}.json','w'),ensure_ascii=False)
print(round(t+1.2,2),' '.join(f'{a}:{b}' for a,b in zip(nm,e)))
