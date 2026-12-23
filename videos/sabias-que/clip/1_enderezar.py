# endereza la pantalla del video 4: sigue el borde curvo de arriba y el recto de abajo
import cv2,numpy as np,os
from scipy.ndimage import median_filter,gaussian_filter1d
N=len(os.listdir('cl'));X=np.array([25,60,100,150,200,250,300,350,400,450,500,535]);T=np.full((N,len(X)),np.nan);B=T.copy()
im=[cv2.imread('cl/%04d.jpg'%(i+1)) for i in range(N)]
cut=max(range(270,310),key=lambda i:np.abs(im[i].astype(float)-im[i-1]).mean());print('salto de encuadre en',cut,15+cut/30)
def busca(col,a,b,sg):
    d=(col[a+6:b+6]-col[a:b])*sg;k=int(np.argmax(d));return a+3+k if d[k]>12 else np.nan
for i,f in enumerate(im):
    g=cv2.GaussianBlur(f,(5,5),0).max(2).astype(float);s=i>=cut
    for j,x in enumerate(X):
        c=g[:,x-3:x+4].mean(1);T[i,j]=busca(c,(20 if s else 42),(60 if s else 92),1)
        e=(488 if s else 430)-(.118 if not s else .13)*(x-40) if not s else 484-(x-40)*.116
        a,b=int(e-14),min(int(e+14),450)
        if b-a>8:B[i,j]=busca(c,a,b,-1)
def ajusta(M,g,a,b):   # curva fija por tramo + corrimiento suave por cuadro
    med=np.nanmedian(M[a:b],0);ok=~np.isnan(med)&(np.isnan(M[a:b]).mean(0)<.8);p=np.polyfit(X[ok],med[ok],g);r=M[a:b]-np.polyval(p,X);d=np.nanmedian(np.where(np.abs(r)<8,r,np.nan),1)
    q=np.isnan(d);d[q]=np.interp(np.flatnonzero(q),np.flatnonzero(~q),d[~q]) if (~q).any() else 0;return p,gaussian_filter1d(median_filter(d,9,mode='nearest'),4,mode='nearest'),np.nanstd(r[np.abs(r)<8])
H=288*2;W=512*2;ou=[]
for a,b in((0,cut),(cut,N)):
    pt,dt,e1=ajusta(T,2,a,b);pb,db,e2=ajusta(B,1,a,b);print('tramo',a,b,'arriba',np.round(np.polyval(pt,[0,288,560]),1),'abajo',np.round(np.polyval(pb,[0,288,560]),1),'error',round(e1,2),round(e2,2),'deriva',dt.min(),dt.max())
    xr=(553 if a==0 else 566)
    for i in range(a,b):
        u,v=np.meshgrid(np.linspace(0,1,W),np.linspace(.018,.915,H));x=2+u*(xr-2);t=np.polyval(pt,x)+dt[i-a];bo=np.polyval(pb,x)+db[i-a];ou.append(cv2.remap(im[i],x.astype('float32'),(t+v*(bo-t)).astype('float32'),cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE))
os.makedirs('cr',exist_ok=True)
for i,o in enumerate(ou):cv2.imwrite('cr/%04d.png'%i,cv2.resize(o,(W//2,H//2),interpolation=cv2.INTER_AREA))
h=[cv2.resize(ou[i],(512,288)) for i in(20,45,60,75,100,150,200,230,270,300,330,365)];cv2.imwrite('cr.jpg',np.vstack([np.hstack(h[k:k+4]) for k in(0,4,8)]))
