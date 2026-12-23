"""python baja_brian.py respuesta.json : guarda cada toma en brian/<video>.mp3, elegida porque su texto es IGUAL al guion"""
import json,sys,subprocess
from guiones import G
J=json.loads(open(sys.argv[1]).read());L={g['generation_id']:g['fallback_download_url'] for g in J['generation_links']};E={'\n\n'.join(f[1] for f in v):k for k,v in G.items()}
P=[]
for m in J['media']:
    v=E[m['prompt'].strip()];assert m['voice']['name'].startswith('Brian');P.append((v,m['duration_secs'],subprocess.Popen(['curl','-sSf','-m','60','-o',f'brian/{v}.mp3',L[m['generation_id']]])))
print([(v,d,p.wait()) for v,d,p in P])
