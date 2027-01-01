# oye_mp4.py video.mp4 : reconoce el audio final en trozos de 8 s con 1 s de traslape
import sys,subprocess,numpy as np,sherpa_onnx as so
d='/home/user/obra/sherpa-onnx-nemo-fast-conformer-ctc-es-1424/';r=so.OfflineRecognizer.from_nemo_ctc(model=d+'model.onnx',tokens=d+'tokens.txt',num_threads=2)
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
print('dur',len(x)/16000)
for i in range(0,len(x),16000*8):
    y=np.concatenate([np.zeros(4000,np.float32),x[max(0,i-8000):i+16000*8+8000],np.zeros(4000,np.float32)]);s=r.create_stream();s.accept_waveform(16000,y);r.decode_stream(s);print(i//16000,s.result.text)
