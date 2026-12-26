"""python frase.py video claves semillas : graba solo unas frases (para corregir una sin repetir todo)"""
import sys;from voz_libre import *
from guiones import G
v,ks,ss_=sys.argv[1:4];m=Qwen3TTSModel.from_pretrained(MOD+'/Base',device_map='cpu',dtype=torch.bfloat16,attn_implementation='sdpa');p=m.create_voice_clone_prompt(ref_audio=AQ+'/voz_serie.wav',ref_text=TXT)
for s in ss_.split(','):
    torch.manual_seed(int(s));t=time.time();w,sr=m.generate_voice_clone(text=' '.join(f[1] for f in G[v] if f[0] in ks),language='Spanish',voice_clone_prompt=p,max_new_tokens=200);sf.write(f'{AQ}/f_{v}_{ks}_{s}.wav',w[0],sr);print(v,ks,s,round(len(w[0])/sr,1),round(time.time()-t,1),flush=True)
