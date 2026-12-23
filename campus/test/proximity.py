"""Trace a small grid through the entire camera track. Offline geometry QA."""
import json,struct,sys
from pathlib import Path
from math import sin,cos,tan,radians,atan2
import numpy as np
from embreex.rtcore_scene import EmbreeScene
from embreex.mesh_construction import TriangleMesh
def glb(file):
 data=file.read_bytes()
 length=struct.unpack_from('<I',data,12)[0];header=json.loads(data[20:20+length])
 def read(i):
  a=header['accessors'][i];b=header['bufferViews'][a['bufferView']]
  arr=np.frombuffer(data,dtype={5126:'<f4',5123:'<u2',5125:'<u4'}[a['componentType']],offset=28+length+b['byteOffset'],count=a['count']*(3 if a['type']=='VEC3' else 1))
  return arr.reshape(-1,3)
 return header,read
def scene():
 h,rd=glb(Path('build/xinhai.glb'));s=EmbreeScene();cache={};treeParts=[]
 for i,m in enumerate(h['meshes']):
  if m['extras']['tag'] in ('people','hill','distant','skyline'):continue
  points=[];faces=[];n=0
  for prim in m['primitives']:
   a=rd(prim['attributes']['POSITION'])
   points.append(a);faces.append(rd(prim['indices']).astype('i')+n);n+=len(a)
  cache[i]=(np.concatenate(points),np.concatenate(faces))
 v=[];f=[];k=0
 for node in h['nodes']:
  if node.get('mesh') not in cache:continue
  p,t=cache[node['mesh']]
  pos=p*node['scale'];c=node['rotation']
  a=2*atan2(c[1],c[3])
  R=np.array([[cos(a),0.,-sin(a)],[0.,1.,0.],[sin(a),0.,cos(a)]])
  v.append((pos@R+node['translation']).astype('f'))
  f.append(t+k);k+=len(p)
 treeParts.append(TriangleMesh(s,np.concatenate(v),np.concatenate(f)))
 return s,treeParts
def normal(p):return p/np.linalg.norm(p,axis=-1,keepdims=True)
s,g=scene()
j=json.loads(Path(sys.argv[1] if len(sys.argv)>1 else 'build/camera.json').read_text())
for l,mark in enumerate(j['marks']):
 nxt=j['marks'][l+1]['frame'] if l+1<len(j['marks']) else j['count']+1
 keys=[x for x in j['keys'] if mark['frame']<=x['frame']<nxt]
 frames=np.array([k['frame'] for k in keys])
 p=np.array([[x[0],x[2],-x[1]] for x in (k['p'] for k in keys)])
 o=np.array([[x[0],x[2],-x[1]] for x in (k['o'] for k in keys)])
 f=np.tan(np.deg2rad([k['f'] for k in keys])*.5)[:,None]
 z=normal(o-p);x=normal(np.cross(z,[0,1,0]));y=normal(np.cross(x,z))
 eye=[];dirs=[]
 for jx in np.linspace(-1.77,1.77,11):
  for jy in np.linspace(-1,1,7):
   eye.append(p);dirs.append(normal(z+f*(jx*x+jy*y)))
 allhits=s.run(np.concatenate(eye).astype('f'),np.concatenate(dirs).astype('f'),query='DISTANCE')
 grid=allhits.reshape(-1,len(keys))
 nearest=np.min(grid,axis=0);mid=grid[len(grid)//2]
 near=np.clip((p[:,1]-2.1)*.045,.23,12.)
 near=np.where((np.abs(p[:,0])<94)&(p[:,2]<-229)&(p[:,2]>-369)&(p[:,1]<22),.059,near)
 print('%02d %-12s %d samples. min %.2f m, central %.2f m, clip margin %.2f m. frame %d'%(l+1,mark['name'],len(keys),nearest.min(),mid.min(),(nearest-near).min(),frames[np.argmin(nearest)]))
 if nearest.min()<1:print(' review',frames[nearest<1][:10])
