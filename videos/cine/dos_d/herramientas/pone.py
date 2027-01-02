"""pone.py carpeta tema : une la voz (corto_une), saca tiempos (corto_ritmo) y mete las escenas mudas de une.json["mudas"] = [[despues_de_escena,[[nombre,dura],...]],...]"""
import sys,json,subprocess as sp,soundfile as sf
D,T=sys.argv[1:3];U='/home/user/sistema-toppers/videos/cine/';R='/mnt/project-files/material-serie/voz-gratis/voz_dos.wav'
r=sp.run(['python3',U+'corto_une.py',D,R],capture_output=True,text=True);print(r.stdout[:1500] if r.returncode==0 else r.stderr[-900:])
F=round(sf.info(D+'/voz.wav').duration,2);r=sp.run(['python3',U+'corto_ritmo.py',D+'/frases.txt',D+'/palabras.json',str(F),D+'/tiempos.json'],capture_output=True,text=True);print('\n'.join(l for l in (r.stdout or r.stderr[-900:]).split('\n') if not l.startswith('   ')))
j=json.load(open(D+'/tiempos.json'));u=json.load(open(D+'/une.json'))
for a,L in u.get('mudas',[]):   # las mudas empiezan cuando acaba la ultima letra de la escena a
    i=j['nom'].index(a);n=j['nom'][i+1];fe=j['esc'][i+1];t=max(y for x,y,_ in j['subs'] if x<fe)+.05;tot=sum(q for _,q in L);k=(fe-t)/tot;print('mudas desde',round(t,2),'hasta',fe,'factor',round(k,2));E=[];N=[]
    for s,q in L:E.append(round(t,3));N.append(s);t+=q*k
    j['esc'][i+1:i+1]=E;j['nom'][i+1:i+1]=N
json.dump(j,open(D+'/tiempos.json','w'),ensure_ascii=False);json.dump(j,open(U+f'dos_d/tiempos/{T}.json','w'),ensure_ascii=False);print('dura',F,[(n,e) for n,e in zip(j['nom'],j['esc'])])
