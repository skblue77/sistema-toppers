"""python arma_brian.py video : de brian/<video>.mp3 (ElevenLabs, voz Brian, todo el guion en una toma) saca cada frase, la pone
con pausas naturales, hace el reloj MAPA que lleva los dibujos y efectos (clavados en tiempos.json) a su palabra y escribe mus/<video>/voz.wav y motor/voz_<video>.js"""
import soundfile as sf,numpy as np,subprocess,json,sys,re,unicodedata,difflib,os,sherpa_onnx as so
from scipy.signal import resample_poly
from guiones import G,CORTOS
AQ=os.path.dirname(os.path.abspath(__file__));SR=48000;N=int(45.667*SR);FINVOZ=33.1;vid=sys.argv[1];g=G[vid];TI=json.load(open(AQ+'/tiempos.json')).get(vid);NUEVO=TI is None   # los de la tercera tanda no tienen tiempos viejos: sus escenas se escriben con los de la voz
PED=json.load(open(AQ+'/pedidos.json')).get(vid,{}) if os.path.exists(AQ+'/pedidos.json') else {}
NUM={'*27 v':'*veintisiete v','*21…':'*veintiuna…','*190 A':'*ciento noventa A','*por 1832':'*por mil ochocientos treinta y dos','2021':'dos mil veintiuno','2038':'dos mil treinta y ocho','El 1 de e':'El primero de e','445':'cuatrocientos cuarenta y cinco','*108':'*ciento ocho','*107':'*ciento siete',' 107':' ciento siete','*31 de':'*treinta y uno de','*28 de':'*veintiocho de','de 4 kil':'de cuatro kil','*940 m':'*novecientos cuarenta m','a *60 k':'a *sesenta k','*de 2016':'*de dos mil dieciséis','*61 s':'*sesenta y un s','tarda 3 s':'tarda tres s','*de 12 a':'*de doce a','*14 a':'*catorce a','1100':'mil cien','*a 669 n':'*a seiscientos sesenta y nueve n','365':'trescientos sesenta y cinco','1869':'mil ochocientos sesenta y nueve','1977':'mil novecientos setenta y siete','62':'sesenta y dos','53':'cincuenta y tres','47':'cuarenta y siete','*4 c':'*cuatro c','*25 ':'*veinticinco ','96':'noventa y seis','*18 h':'*dieciocho h','*90 d':'*noventa d','*15 a':'*quince a','*13 m':'*trece m','*20 a':'*veinte a','*45 t':'*cuarenta y cinco t','*3 s':'*tres s','WD-40':'doble u de cuarenta',' 40':' cuarenta',' *39':' *treinta y nueve',' 39':' treinta y nueve','*22 a':'*veintidós a',' 000':' mil',' 150':' ciento cincuenta','Saint-Germain':'Saint Germain','*54 a':'*cincuenta y cuatro a','*50 a':'*cincuenta a','*75 a':'*setenta y cinco a','*más de 70 a':'*más de setenta a','Hedy Lamarr':'Jedi Lamar','*18 a':'*dieciocho a','*vivió 55':'*vivió cincuenta y cinco','*21 a':'*veintiún a','*a los 21':'*a los veintiuno','Freddie Mercury':'Fredi Mércuri','Frida Kahlo':'Frida Calo','Stephen Hawking':'Stiven Jóquin','Marie Curie':'Marí Curí','Daddy Yankee':'Dadi Yanqui'}   # como se escribe -> como se dice
REF={('nido','i'):2.0,('nido','v'):1.15,('planta','h'):1.2,('planta','g'):1.15}   # frases que Brian dijo muy bajito
n1=lambda s:re.sub(r'[^a-z0-9]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn'))
o=f'mus/{vid}';os.makedirs(o,exist_ok=True)
FTE=f'libre/{vid}.wav' if os.path.exists(f'libre/{vid}.wav') else f'brian/{vid}.mp3'   # libre: voz gratuita (voz_libre.py)
subprocess.run(['ffmpeg','-v','error','-y','-i',FTE,'-ac','1','-ar',str(SR),o+'/toma.wav'],check=True);x,_=sf.read(o+'/toma.wav')
d='sherpa-onnx-nemo-fast-conformer-ctc-es-1424/';r=so.OfflineRecognizer.from_nemo_ctc(model=d+'model.onnx',tokens=d+'tokens.txt',num_threads=2)
s=r.create_stream();s.accept_waveform(16000,np.r_[np.zeros(3200),resample_poly(x,1,3),np.zeros(6400)].astype('float32'));r.decode_stream(s);w=[]
for z,t in zip(s.result.tokens,s.result.timestamps):
    if z.startswith(('▁',' ')) or not w:w.append([z.strip('▁ '),t-.2])
    else:w[-1][0]+=z
W=[];FW=[];CW=[]                       # palabras del guion, su frase y su subtitulo
for i,(k,tx,su) in enumerate(g):
    s_=su
    for c,y in NUM.items():s_=s_.replace(c,y)
    assert [n1(z) for z in tx.split()]==[n1(z) for z in s_.replace('*','').replace('|',' ').split()],(vid,k,'subtitulo distinto de la voz')
    for c,y in NUM.items():su=su.replace(c,y)
    for j,c in enumerate(su.replace('*','').split('|')):
        for z in c.split():W.append(n1(z));FW.append(i);CW.append(j)
H=[n1(z[0]) for z in w];sm=difflib.SequenceMatcher(None,W,H,autojunk=False);T=[None]*len(W)
for i,j,m in sm.get_matching_blocks():
    for h in range(m):T[i+h]=w[j+h][1]
ok=sum(t is not None for t in T)/len(W);dis=[(' '.join(W[a:b]),' '.join(H[c:e])) for q,a,b,c,e in sm.get_opcodes() if q!='equal'];print(f'== {vid}: {ok*100:.0f}% de las palabras reconocidas; distinto: {dis}');assert ok>.75,'esta toma no es de este guion'
e=np.sqrt(np.convolve(x**2,np.ones(480)/480,'same'))[::240];dt=240/SR;umb=max(.004,np.percentile(e,95)*.035);hab=e>umb      # hay voz?
p=[0]
for z in W:p.append(p[-1]+len(z)+1.2)
kn=[(p[i],T[i]) for i in range(len(W)) if T[i] is not None];T=[float(np.interp(p[i],*zip(*kn))) for i in range(len(W))]
def huecos(a,b,mn):   # silencios entre a y b
    L=[];i=int(a/dt);j=min(int(b/dt),len(hab));s0=None
    for q in range(i,j+1):
        c=q<j and not hab[q]
        if c and s0 is None:s0=q
        if not c and s0 is not None:
            if (q-s0)*dt>=mn:L.append((s0*dt,q*dt))
            s0=None
    return L
cor=[max(0,np.argmax(hab)*dt-.03)]
for i in range(1,len(W)):
    if FW[i]!=FW[i-1]:h=max(huecos(T[i-1]+.05,T[i]+.25,.02),key=lambda z:z[1]-z[0]);cor.append(h)
fin=(len(hab)-np.argmax(hab[::-1]))*dt;V=np.zeros(N);SUB=[];FR={};KS=[f[0] for f in g]
def trozos(i):
    a=cor[i] if i==0 else cor[i][1]-.03;b=min(cor[i+1][0]+.10,(cor[i+1][0]+cor[i+1][1])/2) if i+1<len(g) else fin+.10;tr=[];q=a
    for h0,h1 in huecos(a+.1,b-.1,.20):tr.append((q,h0+.04));q=h1-.03
    return tr+[(q,b)]
# una sola velocidad para todo el guion: la minima que deja respirar entre frases
TR=[trozos(i) for i in range(len(g))];lon=[sum(z[1]-z[0] for z in t) for t in TR];HI=[[min(float(os.environ.get("DENTRO",.30)),max(.12,t[m][0]-t[m-1][1]+.04)) for m in range(1,len(t))] for t in TR]
if vid in CORTOS:FINVOZ=.2+sum(lon)+sum(map(sum,HI))+float(os.environ.get('PAUSA',.62))*(len(g)-1)   # en los cortos la voz ocupa lo suyo y el resto se actua sin hablar
TOT=FINVOZ-.2
AIRE=float(os.environ.get('AIRE',.30));te=1.
while TOT-sum(lon)/te-sum(map(sum,HI))/te<AIRE*(len(g)-1) and te<1.6:te+=.005
te=te if te>1.01 else 1.;libre=TOT-sum(lon)/te-sum(map(sum,HI))/te
if os.environ.get('SOLO'):print('frases',{k:round(l+sum(h),2) for k,l,h in zip(KS,lon,HI)},'total',round(sum(lon)+sum(map(sum,HI)),1));print(vid,'velocidad necesaria',round(te,3));sys.exit()
gv=[0.]*(len(KS)-1) if NUEVO else [TI[KS[i+1]][0]-TI[k][1] for i,k in enumerate(KS[:-1])];pe=np.array([.35+z for z in gv]);gv=libre*pe/pe.sum();XS=x
if te>1:   # se estira la toma entera de una vez con el motor fino de Rubber Band 3
    subprocess.run(['rubberband','-q','-3',f'-T{te:.4f}',o+'/toma.wav',o+'/toma_t.wav'],check=True);XS,_=sf.read(o+'/toma_t.wav')
t0=.2;ANC=[(0,0)];GL=np.sqrt(np.mean(np.concatenate([x[int(a*SR):int(b*SR)] for t in TR for a,b in t])**2))
for i,(k,tx,su) in enumerate(g):
    tr=TR[i];pos=[t0]
    for m in range(1,len(tr)):pos.append(pos[-1]+(tr[m-1][1]-tr[m-1][0]+HI[i][m-1])/te)
    dur=[(z[1]-z[0])/te for z in tr];y=[]
    for (q0,q1),z in zip(tr,pos):u=XS[int(q0/te*SR):int(q1/te*SR)].copy();f=min(240,len(u)//4);u[:f]*=np.linspace(0,1,f);u[-f*8:]*=np.cos(np.linspace(0,np.pi/2,len(u[-f*8:])));y.append((u,z))
    rm=np.sqrt(np.mean(np.concatenate([u for u,_ in y])**2));gan=.08/GL*(GL/rm)**.7*REF.get((vid,k),1)
    for u,z in y:j=int(z*SR);V[j:j+len(u)]+=u[:N-j]*gan
    def mapa(t):m=max(q for q in range(len(tr)) if q==0 or t>=tr[q][0]-.06);return pos[m]+max(0,t-tr[m][0])/te
    fi=float(pos[-1]+dur[-1]-.05);FR[k]=[round(float(t0),2),round(fi,2)];ref=[];idx=[q for q in range(len(W)) if FW[q]==i];vi=[None]*(su.count('|')+1) if NUEVO else PED.get(k,[t for t,_ in TI[k][2]]);assert len(vi)==su.count('|')+1
    for c,txt in enumerate(su.split('|')):
        z=mapa(T[next(q for q in idx if CW[q]==c)]) if c else t0;SUB.append([round(max(t0,z-(.04 if c else 0)),2),txt]);ref.append((txt.replace('*',''),round(z,2)))
        if vi[c] is not None:ANC.append((z,vi[c]))
    if not NUEVO:ANC.append((fi,TI[k][1]))
    print(f'{k} {FR[k]}  '+' | '.join(f'{a} @{b}' for a,b in ref));t0+=sum(dur)+sum(HI[i])/te+(gv[i] if i<len(gv) else 0)
# reloj de los dibujos y efectos: hora nueva -> hora vieja, sin saltos ni frenazos
from scipy.interpolate import PchipInterpolator
L=[(0,0)]
for a,b in ANC[1:]:
    if a>=32.6:continue
    if a-L[-1][0]<.28 or b-L[-1][1]<.28:continue
    L.append((a,b))
L.append((33.15,33.15));q=1
while q<len(L)-1:   # saca los puntos que harian correr o frenar mucho la imagen
    p=(L[q][1]-L[q-1][1])/(L[q][0]-L[q-1][0]);r2=(L[q+1][1]-L[q][1])/(L[q+1][0]-L[q][0])
    if min(p,r2)<.48 or max(p,r2)>1.6:L.pop(q);q=max(1,q-1)
    else:q+=1
P_=PchipInterpolator(*zip(*L));ts=np.arange(0,33.2,.05);MAPA=[[round(float(a),3),round(float(P_(a)),4)] for a in ts];MAPA.append([60.,60.]);pend=np.diff([b for _,b in MAPA[:-1]])/.05
er=[abs(float(P_(a))-b) for a,b in ANC[1:] if a<32.6]
print(f'velocidad x{te:.3f}, pausa media {libre/(len(g)-1):.2f}'+('' if NUEVO else f'; reloj x{pend.min():.2f} a x{pend.max():.2f}; dibujo-voz: peor {max(er):.2f}, medio {np.mean(er):.2f}'))
fr=sorted(FR.values())
for i,s_ in enumerate(SUB):
    nx=SUB[i+1][0] if i+1<len(SUB) else 33.3;f=next(b for a,b in fr[::-1] if a-.01<=s_[0]);s_.insert(1,round(min(nx,max(f+.32,s_[0]+.5)),2))
sf.write(o+'/voz_seca.wav',V,SR,subtype='FLOAT')
subprocess.run(['ffmpeg','-v','error','-y','-i',o+'/voz_seca.wav','-af','highpass=f=55,acompressor=threshold=-20dB:ratio=1.7:attack=15:release=220:knee=6:makeup=1.5','-c:a','pcm_f32le',o+'/voz.wav'],check=True)
_n=int(len(V)/SR*30)+1;_v=np.asarray(V,float).reshape(len(V),-1).mean(1);_e=np.array([np.sqrt(np.mean(_v[max(0,int((i/30-.022)*SR)):int((i/30+.03)*SR)]**2)+1e-12) for i in range(_n)]);_e=np.clip(_e/(np.percentile(_e[_e>.004],88) if (_e>.004).any() else 1),0,1)**.8;_e[_e<.12]=0;_e=np.convolve(np.pad(_e,1),[.22,.56,.22],'valid')     # HABLA: cuanto se abre la boca en cada cuadro, para los personajes que hablan a camara (habla(t) en comun.js)
open(AQ+f'/../motor/voz_{vid}.js','w').write('// lo escribe audio/arma_brian.py\nconst SUB='+json.dumps(SUB,ensure_ascii=False)+'.map(([a,b,txt])=>({a,b,txt}));\nconst FR='+json.dumps(FR)+';\nconst HABLA='+json.dumps([round(float(q),2) for q in _e])+';\n'+('' if NUEVO else '// reloj: [hora del video, hora con que se dibujo la escena]\nconst MAPA='+json.dumps(MAPA)+';\n'))
