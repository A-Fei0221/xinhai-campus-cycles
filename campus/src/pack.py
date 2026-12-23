"""Write standard, self-contained glTF 2.0, preserving named, linked objects."""
from geometry import *
import gzip
def save(filename='xinhai.glb'):
 f=build/filename
 js={'asset':{'version':'2.0','generator':'Xinhai / Cangwu 58 — procedural campus'},'scene':0,'scenes':[{'name':'江苏省新海高级中学 · 苍梧路','nodes':[]}],
 'nodes':[],'meshes':[],'materials':[],'textures':[],'images':[],'bufferViews':[],'accessors':[],'buffers':[{}],'samplers':[{'magFilter':9729,'minFilter':9987,'wrapS':10497,'wrapT':10497}]}
 js['scenes'][0]['extras']={'lights':lights}
 body=bytearray();mats={};imgs={};meshids={};grps={};stats={}
 def put(data):
  l=len(body)
  body.extend(data);n=len(body)-l
  i=len(js['bufferViews']);js['bufferViews'].append(dict(buffer=0,byteOffset=l,byteLength=n));body.extend(b'\0'*(-n%4));return i
 def arr(a,typ,c=5126,bounds=False):
  k={'SCALAR':1,'VEC2':2,'VEC3':3}[typ]
  a=a.reshape(-1,k).astype({5126:'<f4',5125:'<u4',5123:'<u2',5121:'u1'}[c],copy=False)
  node=dict(bufferView=put(a.tobytes()),componentType=c,count=len(a),type=typ)
  js['bufferViews'][node['bufferView']]['target']=34963 if typ=='SCALAR' else 34962
  if bounds:
   node['min']=a.min(axis=0).tolist();node['max']=a.max(axis=0).tolist()
  if c==5121:node['normalized']=True
  i=len(js['accessors']);js['accessors'].append(node);return i
 def matid(key):
  if key in mats:return mats[key]
  m=M[key];t=m['tex']
  pbr=dict(baseColorFactor=[*m['color'],1.],metallicFactor=m['metal'],roughnessFactor=m['rough'])
  if t:
   if t not in imgs:
    idx=len(js['images']);imgs[t]=idx
    js['images'].append(dict(name=t,bufferView=put((base/t).read_bytes()),mimeType=('image/png' if t.endswith('png') else 'image/jpeg')))
    js['textures'].append(dict(sampler=0,source=idx))
   pbr['baseColorTexture']=dict(index=imgs[t])
  mat=dict(name=key,pbrMetallicRoughness=pbr,extras={'kind':m['kind']})
  if m['mask']:mat.update(alphaMode='MASK',alphaCutoff=.38,doubleSided=True)
  if m['kind']==6:mat.update(doubleSided=True)
  if m['kind']==11:
   pbr['baseColorFactor'][3]={'走廊透玻':.194,'梯间透玻':.339,'玻璃雨篷':.61}.get(key,.19)
   mat.update(doubleSided=True,alphaMode='BLEND')
  if m['kind'] in (2,9):mat.update(emissiveFactor=[v*.64 for v in m['color']])
  idx=len(js['materials']);mats[key]=idx;js['materials'].append(mat);return idx
 def v3(a):
  v=np.frombuffer(a,dtype='<f4').reshape(-1,3)[:,[0,2,1]].copy();v[:,2]*=-1
  return v
 def ff(a):return np.frombuffer(a,dtype='<f4')
 for objid,buckets in parts.items():
  if not buckets:continue
  prim=[];cnt=0
  for m,buf in buckets.items():
   if not len(buf.faces):continue
   p=v3(buf.p);n=v3(buf.n);uv=ff(buf.uv);col=ff(buf.col);idx=np.frombuffer(buf.faces,dtype='<u4')
   assert len(p)==len(n)==len(uv)//2==len(col)//3 and idx.max()<len(p) and len(idx)%3==0,(m,objid)
   assert np.all(np.isfinite(p)),objid
   # Preserve hard corners, drop collapsed pole triangles.
   ln=np.linalg.norm(n,axis=1)
   if np.any(ln<.5):n[ln<.5,:]=(0.,1.,0.)
   a=dict(POSITION=arr(p,'VEC3',bounds=True),NORMAL=arr(n,'VEC3'))
   if M[m]['tex']:a['TEXCOORD_0']=arr(uv,'VEC2')
   if col.min()<.999:
    a['COLOR_0']=arr(np.clip(np.round(col*255)/255,0,1),'VEC3')
   prim.append(dict(attributes=a,indices=arr(idx,'SCALAR',5123 if len(p)<=65535 else 5125),material=matid(m)))
   if m in meta[objid].get('joints',{}):prim[-1]['extras']={'joints':meta[objid]['joints'][m]}
   cnt+=len(idx)//3
  if not prim:continue
  meshids[objid]=len(js['meshes']);js['meshes'].append(dict(name=objid,primitives=prim,extras={'tag':meta[objid]['tag']}))
  stats[objid]=cnt
 def add(n):
  i=len(js['nodes']);js['nodes'].append(n);return i
 gcounts={}
 for node in nodes:
  name=node['id']
  if name not in meshids:continue
  g=node['group']
  if g not in grps:
   grps[g]=add(dict(name=g,children=[]))
   js['scenes'][0]['nodes'].append(grps[g])
  r=node['r'];x,y,z=node['p'];sx,sy,sz=node['s']
  a=dict(name=node['name'],mesh=meshids[name],translation=[x,z,-y],rotation=[0,sin(.5*r),0,cos(.5*r)],scale=[sx,sz,sy],extras=dict(tint=node['c']))
  if 'motion' in node:a['extras']['motion']=node['motion']
  js['nodes'][grps[g]]['children'].append(add(a))
  gcounts[g]=gcounts.get(g,0)+stats[name]
 head=json.dumps(js,ensure_ascii=False,separators=(',',':'),allow_nan=False)
 js['buffers'][0]['byteLength']=len(body)
 head=json.dumps(js,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
 head+=b' '*(-len(head)%4)
 with f.open('wb') as fp:
  fp.write(struct.pack('<4s4I',b'glTF',2,28+len(head)+len(body),len(head),0x4E4F534A))
  fp.write(head);fp.write(struct.pack('<II',len(body),0x004E4942));fp.write(body)
 print('Campus',f.name,round(len(body)/1e6,2),'MB |',len(grps),'collections',len(js['meshes']),'unique mesh parts',len(js['nodes']),'nodes',len(mats),'materials',flush=True)
 print('Triangles',sum(stats.values()),'stored /',sum(gcounts.values()),'placed',flush=True)
 (build/'stats.json').write_text(json.dumps(dict(total=sum(gcounts.values()),groups=gcounts,objects=stats),ensure_ascii=False,indent=2))
 return f
