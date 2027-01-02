#!/bin/bash
# revisa_uno.sh tema SALIDA : revisor, oido (whisper) contra el guion y hoja de cuadros reales
cd /home/user/obra/ene; V=listos/$2.mp4
python3 -I /mnt/project-files/proyecto-pc/revisa.py $V 2>&1 | grep -v "^$"
ffmpeg -v error -y -i $V -ac 1 -ar 16000 /tmp/oye_$1.wav
/home/user/obra/sep/v/bin/python - $1 <<'P'
import sys,json,difflib,re,wave,numpy as np
from faster_whisper import WhisperModel
t=sys.argv[1];w=wave.open(f'/tmp/oye_{t}.wav');x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
import glob,os
n=os.environ.get('WM','small')
m=WhisperModel(n,compute_type='int8',cpu_threads=2)
s=' '.join(a.text for a in m.transcribe(x,language='es',beam_size=5)[0])
import unicodedata as U;L=lambda z:re.findall(r'[a-z0-9]+',''.join(c for c in U.normalize('NFD',z.lower()) if not U.combining(c)))
g=' '.join(a for _,a in json.load(open(f'/home/user/sistema-toppers/videos/cine/dos_d/tiempos/{t}.json'))['pal'])
A,B=L(g),L(s);r=difflib.SequenceMatcher(None,A,B)
print('OIDO',round(r.ratio(),3),[(A[a:b],B[c:d]) for o,a,b,c,d in r.get_opcodes() if o!='equal'])
P
ffmpeg -v error -y -i $V -vf "fps=24/$(ffprobe -v error -show_entries format=duration -of csv=p=0 $V),scale=220:-2,tile=12x2" -frames:v 1 /tmp/hoja_$1.jpg
