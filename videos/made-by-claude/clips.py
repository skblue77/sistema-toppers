"""Prepara los videos oficiales: recorte vertical, velocidad y desenfoque natural. Un JPG por cuadro del video final.
uso: python3 clips.py <carpeta con los originales> <carpeta de salida> [parte/total] [solo este nombre]"""
import sys,os,cv2,numpy as np
O,D=sys.argv[1:3];K,NP=map(int,(sys.argv[3] if len(sys.argv)>3 else '0/1').split('/'));SOLO=sys.argv[4] if len(sys.argv)>4 else ''
os.makedirs(D,exist_ok=True);W,H=1080,1920
# nombre, original, cuadro inicial, cuadro final, segundo inicial, segundo final, centro x (ini,fin), acercamiento, centro y, tono(contraste,brillo,saturacion)
R='fm52_55746b9b.webm';L='o56_56f152ed.mp4';B='o56_41839f58.mp4';P='o56_886fae76.mp4'
C=[('haz','mars_a62d1ae8.mp4',680,700,.4,1.55,(.34,.42),1.0,.5,(1.9,.2,1)),
('ruta','mars_ffb8be54.mp4',700,740,36,70,(.46,.46),1.0,.5,(1.2,.02,1.1)),
('cubo',R,800,820,.0,.90,(.42,.69),1.0,.5,(1.1,.02,1.1)),('brazos',R,820,840,1.0,1.93,(.47,.53),1.0,.5,(1.08,0,1.05)),('tapa',R,840,880,1.97,3.72,(.47,.52),1.0,.5,(1.08,.03,1.05)),('engrane',R,880,900,4.2,5.66,(.43,.43),1.0,.5,(1.12,.13,1.1)),('dibujo',R,900,940,5.8,6.8,(.33,.30),1.0,.5,(1.08,0,1.05)),('dibujado',R,940,960,6.95,7.6,(.29,.29),1.0,.5,(1.08,0,1.05)),
('globo',L,960,980,1.3,5.35,(.45,.45),1.14,0,(1.06,0,1.08)),('leche',L,980,1000,9.9,13.2,(.45,.45),1.12,.35,(1.06,0,1.05)),('fosforo',L,1000,1020,19.4,24.35,(.5,.55),1.1,.3,(1.06,0,1.05)),('maiz',L,1020,1040,28.0,31.2,(.45,.47),1.0,.5,(1.06,0,1.05)),
('b1',B,1040,1060,5.5,10.4,(.5,.5),1.0,.5,(1.08,0,1.08)),('b2',B,1060,1080,16.0,23.6,(.56,.5),1.0,.5,(1.08,0,1.08)),('b3',B,1080,1100,24.6,31.4,(.5,.42),1.0,.5,(1.08,0,1.08)),('b4',B,1100,1120,66.6,73.5,(.5,.5),1.0,.5,(1.08,0,1.08)),('b5',B,1120,1140,82.0,88.4,(.55,.5),1.0,.5,(1.08,0,1.08)),('b6',B,1140,1160,91.6,97.2,(.5,.5),1.0,.5,(1.08,0,1.08)),
('blender',P,1160,1200,2.0,14.6,(.37,.37),1.32,.44,(1.1,.01,1.1)),('alba',P,1200,1220,15.3,24.8,(.68,.68),1.0,.5,(1.05,0,1.06)),('arriba',P,1220,1240,26.4,35.4,(.44,.5),1.0,.5,(1.05,0,1.06)),('sol',P,1240,1260,37.1,41.4,(.45,.45),1.0,.5,(1.03,0,1.05)),('luna',P,1260,1280,45.2,53.2,(.60,.60),1.0,.5,(1.06,0,1.08))]
def lee(ruta,a,b):
    c=cv2.VideoCapture(ruta);f=c.get(cv2.CAP_PROP_FPS);ia,ib=int(a*f),int(np.ceil(b*f))+1;c.set(cv2.CAP_PROP_POS_FRAMES,ia);q=[]
    for i in range(ia,ib+1):
        ok,x=c.read()
        if not ok:break
        q.append(x)
    return q,f,ia
def corta(x,cx,z,cy):
    h,w=x.shape[:2];ch=h/z;cw=ch*W/H
    if cw>w:cw=w;ch=cw*H/W
    x0=min(max(cx*w-cw/2,0),w-cw);y0=min(max(cy*h-ch/2,0),h-ch);k=W/cw;M=np.float32([[k,0,-x0*k],[0,k,-y0*k]]);return cv2.warpAffine(x,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT)
# los robots van arriba (se ve la escena completa) y debajo queda su reflejo, donde va el texto
ALTO=1210
def arriba(x,cx,z,cy):
    h,w=x.shape[:2];ch=h/z;cw=ch*W/ALTO;x0=min(max(cx*w-cw/2,0),w-cw);y0=min(max(cy*h-ch/2,0),h-ch);k=W/cw;g=cv2.warpAffine(x,np.float32([[k,0,-x0*k],[0,k,-y0*k]]),(W,ALTO),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT)
    r=cv2.GaussianBlur(g[::-1][:H-ALTO],(0,0),9)*np.linspace(.62,.12,H-ALTO,dtype=np.float32)[:,None,None];o=np.vstack([g,r]);j=slice(ALTO-14,ALTO+14);o[j]=cv2.GaussianBlur(o,(1,0) if 0 else (3,29),0)[j];return o
T=[c for c in C if not SOLO or c[0]in SOLO.split(',')]
for nm,src,fa,fb,sa,sb,cx,z,cy,(co,br,sa2) in T[K::NP]:
    q,fps,ia=lee(os.path.join(O,src),sa,sb);n=fb-fa;v=(sb-sa)/n
    for i in range(n):
        s=(sa+(sb-sa)*i/max(1,n-1))*fps-ia;a=v*fps*.62;ks=[s] if a<1.3 else np.linspace(s-a/2,s+a/2,min(12,int(np.ceil(a))+1));ac=0   # obturador: mezcla los cuadros que se salta
        for k in ks:
            k=min(max(k,0),len(q)-1);j=int(k);u=k-j if a>=1.3 else round(k-j);g=q[j].astype(np.float32)
            if u and j+1<len(q):g=g*(1-u)+q[j+1].astype(np.float32)*u
            ac=ac+g
        x=(arriba if src==R else corta)(ac/len(ks),cx[0]+(cx[1]-cx[0])*i/n,z,cy);x=x+(x-cv2.GaussianBlur(x,(0,0),2.4))*.85;x=x/255;y=x.mean(2,keepdims=True);x=(y+(x-y)*sa2-.5)*co+.5+br+(co-1)*.12;cv2.imwrite(f'{D}/{fa+i:04d}.jpg',np.clip(x*255,0,255).astype(np.uint8),[1,95])
    print(nm,n,f'x{v*30:.1f}',flush=True)

# el original de Blender pasa a gris un instante al cambiar de vista: se ve como un parpadeo, asi que ese cuadro se tapa con sus vecinos
if any(c[0]=='blender' for c in T[K::NP]):
    v=[cv2.imread(f'{D}/{k:04d}.jpg').astype(np.float32) for k in(1186,1188)];cv2.imwrite(f'{D}/1187.jpg',(v[0]*.5+v[1]*.5).astype(np.uint8),[1,95])
# fotos fijas del rover en Marte (NASA/JPL-Caltech), recortadas en vertical
if K==0 and(not SOLO or'fotos'in SOLO):
    I=os.path.join(O,'..','img')
    for nm,src,cx,z,cy in[('m1','mars_1b6f4cbc.png',.62,1.0,.5),('m2','mars_952adc07.png',.5,1.0,.5),('m3','mars_8e89b75f.png',.36,1.0,.5),('m4','mars_c3fbb0f5.png',.55,1.0,.5),('m5','mars_fc64ef1e.png',.6,1.0,.5),('m6','mars_d7586935.png',.42,1.0,.5)]:
        x=corta(cv2.imread(os.path.join(I,src)).astype(np.float32),cx,z,cy);x=x+(x-cv2.GaussianBlur(x,(0,0),2))*.7;x=x/255*np.float32([.93,.98,1.08]);x=(x-.45)*1.18+.47;cv2.imwrite(f'{D}/{nm}.jpg',np.clip(x*255,0,255).astype(np.uint8),[1,95])
