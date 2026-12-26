"""python voz_libre.py ref|video [semilla]  : voz gratuita de la serie (Qwen3-TTS 1.7B, Apache 2.0).
La voz se creo con VoiceDesign a partir de una descripcion (no copia a ninguna persona); 'voz_serie.wav' es su muestra y Base la repite en cada video."""
import sys,os,time,torch,soundfile as sf,numpy as np
AQ=os.path.dirname(os.path.abspath(__file__));MOD=os.environ.get('QWEN','/home/user/obra/voz4')
sys.path.append(os.environ.get('GUIONES','/home/user/sistema-toppers/videos/sabias-que/audio'))
torch.set_num_threads(4)
from qwen_tts import Qwen3TTSModel
TXT="¿Sabías que hay arañas... que regalan paquetes vacíos? El macho atrapa un insecto, lo envuelve en seda... y se lo lleva a ella. Pero algunos no cazan nada. No era amor. Era un paquete bonito... sin nada adentro."
if __name__=='__main__':
    from guiones import G
    m=Qwen3TTSModel.from_pretrained(MOD+'/Base',device_map='cpu',dtype=torch.bfloat16,attn_implementation='sdpa');p=m.create_voice_clone_prompt(ref_audio=AQ+'/voz_serie.wav',ref_text=TXT)
    for a in sys.argv[1:]:
        v,_,s=a.partition(':')
        for s in (s or '1').split(','):
            torch.manual_seed(int(s));t=time.time();w,sr=m.generate_voice_clone(text=' '.join(f[1] for f in G[v]),language='Spanish',voice_clone_prompt=p,max_new_tokens=620);sf.write(f'{AQ}/t_{v}_{s}.wav',w[0],sr);print(v,s,round(len(w[0])/sr,1),'s; tarda',round(time.time()-t,1),flush=True)
