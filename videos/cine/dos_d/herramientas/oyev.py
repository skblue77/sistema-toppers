import sys,glob,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
for g in sys.argv[1:]:
    for f in sorted(glob.glob(g)):
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
        s,_=m.transcribe(x,language='es',beam_size=3);print(f.split('/')[-1][:-4],round(len(x)/16000,1),' '.join(z.text for z in s),flush=True)
