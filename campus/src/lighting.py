"""Offline ambient accessibility on the architectural mesh.
Cosine-weighted rays, distance weighting and vertex inset reduce noise in
deep galleries and under overhangs. Offline textures are fully self-contained.
"""
from geometry import *
def prepare():
 from embreex.rtcore_scene import EmbreeScene
 from embreex.mesh_construction import TriangleMesh
 s=EmbreeScene()
 for key,bucket in parts.items():
  if meta[key]['tag'] in ('indoors','seat','lesson','shell','detail','skyline','plant','trees','prop','car','people','hill','distant'):continue
  for mat,buf in bucket.items():
   if M[mat]['mask'] or M[mat]['kind'] in (2,4,6,11):continue
   p=np.frombuffer(buf.p,dtype=np.float32).reshape(-1,3)
   idx=np.frombuffer(buf.faces,dtype=np.int32).reshape(-1,3)
   if len(idx):TriangleMesh(s,p,idx)
 return s
def bake(count=28):
 scene=prepare()
 start=time.time()
 def sampler(k):
  for i in range(k):
   h=(i+.5)/k; phi=i*2.3999632297;r=sqrt(1-h*h)
   yield np.asarray([[cos(phi)*r,sin(phi)*r,h]],dtype='f')
 for key,bucket in parts.items():
  if meta[key]['tag'] in ('indoors','seat','lesson','shell','detail','skyline','plant','trees','prop','car','people','hill','distant'):continue
  for mat,buf in bucket.items():
   if M[mat]['kind'] in (2,3,4,6,7,8,9,11,12,13,14,15,16,17,18) or mat in ['路面','标线','路黄','白屋面','柏油','台阶','石板','楼顶','浅石','花岗岩','广场砖','深石','灰铺装','暖铺装','步道','草甸','跑道','田径','球场','内场','篮区','网球蓝','球网','水泥','铁丝网']:continue
   v=np.frombuffer(buf.p,dtype='f').reshape(-1,3);n=np.frombuffer(buf.n,dtype='f').reshape(-1,3)
   idx=np.frombuffer(buf.faces,dtype='I').reshape(-1,3)
   if len(idx)<1:continue
   # Inset rays a few cm to sample inside each face, rather than the exact edge.
   centers=v[idx].mean(axis=1)
   off=np.zeros_like(v)
   for i in range(3):off[idx[:,i]]+=centers-v[idx[:,i]]
   size=np.linalg.norm(off,axis=1)[:,None]
   pts=v+n*.021+off*np.minimum(.17,.145/(size+1.e-5))
   fw=np.zeros(len(pts),dtype='f');sumw=np.zeros_like(fw)
   for direction in sampler(count):
    weight=np.maximum(0,np.sum(n*direction,axis=1))
    m=weight>.01
    if not m.any():continue
    res=scene.run(pts[m],direction,dists=15.,query='DISTANCE')
    fw[m]+=weight[m]*np.clip(1./(1.+.45*res)-.129,0.,1.)
    sumw+=weight
   shade=1.-.864*fw/np.maximum(sumw,1.5)
   shade=np.maximum(.34,shade)
   # Avoid spanning an entire wall with a shadow cast on a small corner.
   long=size[:,0]>4.4
   shade[long]=.30+.7*shade[long]
   np.frombuffer(buf.col,dtype='f').reshape(-1,3)[:]*=shade[:,None]
 print('Ambient light: %.2fs'%(time.time()-start))
