# junta.py vieja nueva destino "orden" "pausas" [tomas] : orden = lista de viejos y nuevos (n0,n1..) ; copia los pedazos numerados y escribe une.json
import sys,json,shutil,os
v,n,d,o,g=sys.argv[1:6];U=json.load(open(v+'/une.json'));os.makedirs(d+'/p2',exist_ok=True)
for i,x in enumerate(o.split(',')):
    f=f'{n}/p2/{int(x[1:]):02d}_1.wav' if x[0]=='n' else f'{v}/p2/{int(x):02d}_{U.get("toma",{}).get(x,1)}.wav';shutil.copy(f,f'{d}/p2/{i:02d}_1.wav')
G=[float(z) for z in g.split(',')];assert len(G)==len(o.split(','));J=dict(g=G,fin=U['fin']);
if 'm0' in U:J['m0']=U['m0']
json.dump(J,open(d+'/une.json','w'))
