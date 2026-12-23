# color del clip: quita el tinte violeta de la camara (la luz vuelve a ser blanca y calida) y lo pone a 1080 de ancho
import cv2,numpy as np,sys,os
def sm(a,b,x):k=np.clip((x-a)/(b-a),0,1);return k*k*(3-2*k)
def color(x):
    x=x.astype(np.float32)/255;B,G,R=x[...,0],x[...,1],x[...,2];m=np.minimum(R,B);w=sm(.30,.74,m);G2=G+w*(m-G)*.86;B2=B*(1-.10*w)-np.clip(R-np.maximum(G,.0),0,1)*np.clip(B-G,0,1)*.42*(1-w);R2=R+w*(1-R)*.6
    y=np.stack([B2,G2,R2],-1);y=np.clip(y,0,1);k=1.10+.10*w[...,None];y=1-(1-np.clip(y*k,0,1))**1.0;return np.clip((y-.018)/.982,0,1)
if __name__=='__main__':
    if sys.argv[1]=='ver':
        L=[int(q) for q in sys.argv[2].split(',')];h=[]
        for i in L:x=cv2.imread(f'hr/{i:04d}.jpg');h.append(np.vstack([cv2.resize(x,(480,270)),cv2.resize((color(x)*255).astype('uint8'),(480,270))]))
        cv2.imwrite('col.jpg',np.hstack(h))
    else:
        a,b=int(sys.argv[1]),int(sys.argv[2]);os.makedirs('fin',exist_ok=True)
        for i in range(a,b):
            x=color(cv2.imread(f'hr/{i:04d}.jpg'));cv2.imwrite(f'fin/{i:04d}.jpg',np.clip(x*255+np.random.default_rng(i).normal(0,.6,x.shape[:2])[...,None],0,255).astype('uint8'),[cv2.IMWRITE_JPEG_QUALITY,96])
