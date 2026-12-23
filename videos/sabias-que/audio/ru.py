"""Dos reconocedores de voz para comprobar que cada frase se entiende. T(audio, frecuencia) -> [whisper, nemo]"""
import numpy as np,sherpa_onnx as so,glob
from scipy.signal import resample_poly
from math import gcd
D='sherpa-onnx-whisper-small/';g=lambda p:sorted(glob.glob(D+p))[0]
w=so.OfflineRecognizer.from_whisper(encoder=g('*encoder.int8.onnx'),decoder=g('*decoder.int8.onnx'),tokens=g('*tokens.txt'),language='es',num_threads=2)
d='sherpa-onnx-nemo-fast-conformer-ctc-es-1424/';r=so.OfflineRecognizer.from_nemo_ctc(model=d+'model.onnx',tokens=d+'tokens.txt',num_threads=2)
def T(x,sr):
    x=x if x.ndim==1 else x.mean(1);k=gcd(16000,sr);q=np.r_[np.zeros(4000),resample_poly(x,16000//k,sr//k),np.zeros(6000)].astype('float32');o=[]
    for e in(w,r):s=e.create_stream();s.accept_waveform(16000,q);e.decode_stream(s);o.append(s.result.text)
    return o
