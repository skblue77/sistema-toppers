"""Los dos relojes de LAST PLACE (ver ../motor/tiempos.mjs): `guion` es el tiempo en que estan animadas las escenas; `video` es el que se oye.
vid(g) pasa del guion al video y gui(t) del video al guion."""
import os,json,numpy as np
Z=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tiempos.json')));_W=np.array(Z['W']);_t=np.arange(len(_W))/120.
_a=np.array([p for L in Z['ANCLAS'] for p in L]);_T=np.concatenate([_t,_a[:,1]]);_G=np.concatenate([_W,_a[:,0]]);_o=np.lexsort((_T,_G));_T,_G=np.maximum.accumulate(_T[_o]),_G[_o]
_u=np.concatenate([[True],np.diff(_G)>1e-7]);_T,_G=_T[_u],_G[_u];_v=np.concatenate([[True],np.diff(_T)>1e-7]);_T,_G=_T[_v],_G[_v]
vid=lambda g:np.interp(g,_G,_T)+np.minimum(g,0)+np.maximum(np.asarray(g)-_G[-1],0)
gui=lambda t:np.interp(t,_T,_G)+np.minimum(t,0)+np.maximum(np.asarray(t)-_T[-1],0)
dv=lambda a,b:float(vid(b)-vid(a))        # cuanto dura en el video lo que en el guion va de a a b
ant=lambda t,d:float(gui(vid(t)-d))       # el instante del guion que cae d segundos reales antes de t
FIN=Z['FIN'];PULSO=Z['PULSO'];P=lambda n:Z['G0']+PULSO*n;V=lambda n:Z['V0']+PULSO*n
