# pasa los pesos .pth a ONNX sin torch (red SRVGGNetCompact) y mezcla el modelo normal con el que quita ruido
import zipfile,pickle,numpy as np,onnx,sys
from onnx import helper as h,numpy_helper as nh,TensorProto as TP
def lee(f):
    z=zipfile.ZipFile(f);r=[n for n in z.namelist() if n.endswith('data.pkl')][0];base=r[:-8]
    class U(pickle.Unpickler):
        def find_class(s,m,n):
            if n=='_rebuild_tensor_v2':return lambda st,off,size,stride,*a:np.lib.stride_tricks.as_strided(st[off:],size,[q*4 for q in stride]).copy()
            if n=='FloatStorage':return 'f'
            if n=='OrderedDict':import collections;return collections.OrderedDict
            raise Exception((m,n))
        def persistent_load(s,p):return np.frombuffer(z.read(base+'data/'+p[2]),np.float32)
    d=U(z.open(r)).load();return d.get('params_ema',d.get('params',d))
a,b=lee('sr/g.pth'),lee('sr/w.pth');k=float(sys.argv[1]);W={q:a[q]*k+b[q]*(1-k) for q in a}
ini=[];no=[];x='in';ks=sorted({int(q.split('.')[1]) for q in W})
for i in ks:
    w=W[f'body.{i}.weight']
    if w.ndim==4:
        ini+=[nh.from_array(w,f'w{i}'),nh.from_array(W[f'body.{i}.bias'],f'b{i}')];no.append(h.make_node('Conv',[x,f'w{i}',f'b{i}'],[f'x{i}'],pads=[1]*4))
    else:ini.append(nh.from_array(w.reshape(-1,1,1),f's{i}'));no.append(h.make_node('PRelu',[x,f's{i}'],[f'x{i}']))
    x=f'x{i}'
ini.append(nh.from_array(np.array([1,1,4,4],np.float32),'sc'))
no+=[h.make_node('DepthToSpace',[x],['ps'],blocksize=4,mode='CRD'),h.make_node('Resize',['in','','sc'],['up'],mode='nearest',nearest_mode='floor',coordinate_transformation_mode='asymmetric'),h.make_node('Add',['ps','up'],['out'])]
v=lambda n:h.make_tensor_value_info(n,TP.FLOAT,[1,3,None,None])
m=h.make_model(h.make_graph(no,'g',[v('in')],[v('out')],ini),opset_imports=[h.make_opsetid('',16)]);m.ir_version=8;onnx.checker.check_model(m);onnx.save(m,'sr/m.onnx');print('ok',len(ks))
