"""El llanto de la mama. No hay grabacion libre que se entienda como llanto suave, asi que se arma con una voz real de mujer
(CC0, freesound 252239, Reitanna) remodelada con WORLD (tono que cae, temblor, aire) + inspiraciones reales (CC0, ESC-50).
uso: python llanto.py voz.ogg  -> banco/llanto.flac   (el segundo 0 del archivo es el segundo 19.0 del video)"""
import sys,os,json,numpy as np,soundfile as sf,soxr,pyworld as pw
from sonidos import SR,esc,fade,norm,n_
AQUI=os.path.dirname(os.path.abspath(__file__));X=json.load(open(AQUI+'/tiempos.json'))['X'];T0=19.0;FP=5.
def voz(x,ev,dur,P,seed=0):  # ev: [(t,dur,Hz_ini,Hz_fin,fuerza)]
    f0,tm=pw.harvest(x,SR,f0_floor=90,f0_ceil=1100,frame_period=FP);f0=pw.stonemask(x,f0,tm,SR);SPE=pw.cheaptrick(x,f0,tm,SR);APE=pw.d4c(x,f0,tm,SR)
    r=np.random.default_rng(seed);n=int(dur*1000/FP);F=np.zeros(n);A=np.zeros(n);pos=np.zeros(n)
    for t,d,a,b,g in ev:
        i,j=int(t*1000/FP),min(n,int((t+d)*1000/FP));u=np.linspace(0,1,j-i);jit=np.cumsum(r.standard_normal(j-i))*.0025;w=2*np.pi*P['ftrem']*u*d
        F[i:j]=a*(b/a)**(u**P['curva'])*(1+P['trem']*np.sin(w+r.uniform(0,6.28)))*(1+jit-jit.mean())*(1+.05*np.exp(-u*d/.03))
        A[i:j]=np.maximum(0,np.minimum(1,u*d/P['ata'])*(1-u)**P['cae']*(1+P['trem']*2.5*np.sin(w+1.9)))*g;c=r.uniform(-.05,.05);pos[i:j]=np.interp(u,[0,1],[P['p0']+c,P['p1']+c])
    if P.get('lig'):   # sollozos ligados: la voz no se corta del todo entre un quejido y el siguiente
        for (t,d,a,b,g),(t2,_,a2,_,g2) in zip(ev,ev[1:]):
            i,j=int((t+d*.55)*1000/FP),int((t2+.02)*1000/FP)
            if (t2-t-d)<.16 and j>i+2:u=np.linspace(0,1,j-i);F[i:j]=F[i]*(F[j]/F[i])**(u**2);A[i:j]=np.maximum(A[i:j],P['lig']*(g*(1-u)+g2*u));pos[i:j]=pos[i]*(1-u)+pos[j]*u
        A=np.convolve(A,np.hanning(9)/np.hanning(9).sum(),'same')
    k=np.clip((pos*1000/FP).astype(int),0,len(SPE)-1);nb=SPE.shape[1];fx=np.arange(nb);q=fx/P['form'];hz=fx*SR/2/(nb-1)
    sp=np.stack([np.interp(q,fx,s) for s in SPE[k]]);ap=np.stack([np.interp(q,fx,s) for s in APE[k]]);ap=np.clip(ap+P['aire']*(.12+.88*np.clip(hz/3500,0,1))*(1-ap),0,1)
    sp=sp/sp.mean(1,keepdims=True)*(A[:,None]**2)*1e-2+1e-16;return norm(pw.synthesize(np.ascontiguousarray(F),np.ascontiguousarray(sp),np.ascontiguousarray(ap),SR,FP)[:int(dur*SR)])
def arma(ruta,P,seed=32):
    x,sr=sf.read(ruta);x=x if x.ndim==1 else x.mean(1);x=soxr.resample(x,sr,SR).astype(float);x/=np.abs(x).max();L=[q-T0 for q in X['llanto']]
    h0,c,k=P['hz'],P['cai'],P['dur']
    ev=[(L[0],.26*k,h0,h0*c,.7),(L[1],.25*k,h0*1.03,h0*c,1),(L[2],.42*k,h0*1.04,h0*c*.92,.8),(L[3],.26*k,h0*1.02,h0*c,.6),(L[4],.52*k,h0,h0*c*.85,.5),
        (2.98,.28*k,h0*.98,h0*c,.55),(3.30,.27*k,h0,h0*c,.6),(3.62,.60*k,h0*1.02,h0*c*.86,.55),(4.62,.30*k,h0*.96,h0*c,.42),(4.95,.62*k,h0*.98,h0*c*.85,.42)]
    y=voz(x,ev,6.,P,seed);g=norm(esc('3-112557-A-23',2.55,2.94,250));h=norm(esc('5-235593-A-23',3.89,4.30,250))
    for t,s,d,a in((.06,h,.2,.30*P['insp']),(1.16,g,.2,.22*P['insp']),(2.62,h,.30,.26*P['insp']),(4.30,h,.28,.20*P['insp'])):m=n_(t);s=fade(s[:n_(d)],.02,.08);y[m:m+len(s)]+=s*a
    return norm(y)
P0=dict(curva=1.344,trem=.019,ftrem=5.147,ata=.075,cae=1.044,p0=.89,p1=.709,form=1.118,aire=.381,hz=389.8,cai=.839,dur=.961,lig=.2,insp=1.512)   # elegidos con un clasificador de sonidos (YAMNet): 'llanto, gemido' y nada de 'risa'
if __name__=='__main__':os.makedirs(AQUI+'/banco',exist_ok=True);sf.write(AQUI+'/banco/llanto.flac',arma(sys.argv[1],P0)*.9,SR,subtype='PCM_16');print('banco/llanto.flac')
