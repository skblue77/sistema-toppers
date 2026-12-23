import onnxruntime as ort,cv2,numpy as np,sys,time,os
o=ort.SessionOptions();o.intra_op_num_threads=int(sys.argv[4]);s=ort.InferenceSession('sr/m.onnx',o,providers=['CPUExecutionProvider'])
a,b,p=map(int,sys.argv[1:4]);os.makedirs('hr',exist_ok=True)
for i in range(a,b,p):
    if os.path.exists(f'hr/{i:04d}.jpg'):continue
    t=time.time();x=cv2.imread(f'cr/{i:04d}.png')
    f=x.astype(np.float32);w=np.ones(f.shape[:2]+(1,),np.float32);ac=f.copy()   # promedio temporal solo donde casi no cambia
    for j in(i-1,i+1):
        q=cv2.imread(f'cr/{j:04d}.png') if 0<=j<374 else None
        if q is None:continue
        q=q.astype(np.float32);d=cv2.GaussianBlur(np.abs(q-f).mean(2),(0,0),5);k=np.exp(-(d/6)**2)[...,None];ac+=q*k;w+=k
    f=cv2.bilateralFilter(ac/w,7,14,5);f=cv2.resize(f,(400,225),interpolation=cv2.INTER_AREA)
    y=s.run(None,{'in':(f[:,:,::-1]/255).transpose(2,0,1)[None].astype(np.float32)})[0][0].transpose(1,2,0)[:,:,::-1]
    y=cv2.resize(np.clip(y,0,1)*255,(1080,608),interpolation=cv2.INTER_AREA);cv2.imwrite(f'hr/{i:04d}.jpg',y,[cv2.IMWRITE_JPEG_QUALITY,97])
    if i<a+2*p:print(i,round(time.time()-t,2),flush=True)
