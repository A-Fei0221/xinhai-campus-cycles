"""Create the linked, editable Blender scene from the same design used in WebGL.
Run in Blender's background mode. Arguments after -- are optional.
"""
import bpy, sys, json, struct, math, os, time, argparse
from array import array
from pathlib import Path
import numpy as np
from mathutils import Vector, Quaternion, Euler
root=Path(__file__).resolve().parents[1]
build=root/'build'
assets=root/'assets'
sys.path.insert(0,str(root/'src'))
import puppets
rigged=(build/'actors.json').exists() and (build/'camera.json').exists()
start=time.monotonic()
def log(*a):print('%.1f s'%(time.monotonic()-start),*a,flush=True)
parser=argparse.ArgumentParser()
parser.add_argument('--out',type=Path,default=build/'xinhai.blend')
parser.add_argument('--reuse',type=Path)
parser.add_argument('--indoor',action='store_true')
parser.add_argument('--still',type=Path)
parser.add_argument('--frame',type=int,default=1)
parser.add_argument('--size',type=int,default=1600)
parser.add_argument('--samples',type=int,default=12)
parser.add_argument('--view',type=float,nargs=7)
parser.add_argument('--probe',nargs='+',type=int)
parser.add_argument('--audit',action='store_true')
opt=parser.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
timeline=json.loads((build/'camera.json').read_text()) if (build/'camera.json').exists() else None
def animate(subject,name,values):
 if not timeline:
  setattr(subject,name,values[0]);return
 state=-1
 for m in timeline['marks']:
  mode=m.get('light',0)
  if mode==state:continue
  if state>=0:subject.keyframe_insert(data_path=name,frame=m['frame']-1)
  setattr(subject,name,values[mode]);subject.keyframe_insert(data_path=name,frame=m['frame'])
  state=mode
def gpu():
 p=bpy.context.preferences.addons['cycles'].preferences
 for back in ['METAL','OPTIX','CUDA','HIP','ONEAPI']:
  try:
   p.compute_device_type=back;p.get_devices()
   got=[d for d in p.devices if d.type==back]
   if got:
    for dev in p.devices:dev.use=dev.type==back
    S.cycles.device='GPU'
    log('Device',got[0].name)
    return
  except Exception:pass
 S.cycles.device='CPU'
def node(t,kind,x,y,title=''):
 n=t.nodes.new(kind);n.location=(x,y)
 if title:n.label=title
 return n
def texfile(name):
 if name in images:return images[name]
 file=assets/name
 im=bpy.data.images.load(str(file),check_existing=True)
 im.name=name;im.pack();im.filepath='//textures/'+name
 images[name]=im
 return im
def connect(t,p,q):t.links.new(p,q)
def mul(t,a,b,x,y,label):
 n=node(t,'ShaderNodeMixRGB',x,y,label);n.blend_type='MULTIPLY';n.inputs[0].default_value=1.
 for sock,v in zip((n.inputs[1],n.inputs[2]),(a,b)):
  if isinstance(v,tuple):sock.default_value=v
  else:connect(t,v,sock)
 return n.outputs[0]
def mat(m):
 q=m['pbrMetallicRoughness'];name=m['name'];kind=m['extras']['kind']
 material=bpy.data.materials.new(name)
 material.use_nodes=True
 c=tuple(q['baseColorFactor']);material.diffuse_color=c
 material.roughness=q['roughnessFactor'];material.metallic=q['metallicFactor']
 t=material.node_tree;t.nodes.clear()
 bs=node(t,'ShaderNodeBsdfPrincipled',170,230,'表面');out=node(t,'ShaderNodeOutputMaterial',512,230)
 bs.inputs['Metallic'].default_value=q['metallicFactor']
 bs.inputs['Roughness'].default_value=q['roughnessFactor']
 if name in ('标线','路黄'):
  # Markings represent paint directly on the substrate.
  path=node(t,'ShaderNodeLightPath',163,-327)
  tr=node(t,'ShaderNodeBsdfTransparent',406,-196)
  mix=node(t,'ShaderNodeMixShader',684,178,'贴地标线')
  out.location.x=913
  connect(t,path.outputs['Is Shadow Ray'],mix.inputs[0])
  connect(t,bs.outputs[0],mix.inputs[1]);connect(t,tr.outputs[0],mix.inputs[2]);connect(t,mix.outputs[0],out.inputs[0])
 else:connect(t,bs.outputs[0],out.inputs[0])
 vc=node(t,'ShaderNodeVertexColor',-1100,295,'顶点光照');vc.layer_name='Shade'
 col=mul(t,vc.outputs[0],c,-870,270,'基础色')
 if kind==4:
  ob=node(t,'ShaderNodeObjectInfo',-864,-18,'每棵树的色彩')
  col=mul(t,col,ob.outputs['Color'],-631,258,'叶色')
 if 'baseColorTexture' in q:
  file=head['images'][head['textures'][q['baseColorTexture']['index']]['source']]['name']
  texture=node(t,'ShaderNodeTexImage',-655,-60,'内嵌贴图');texture.image=texfile(file)
  col=mul(t,col,texture.outputs[0],-319,237,'纹理')
  if m.get('alphaMode')=='MASK':
   a=node(t,'ShaderNodeMath',-299,-42,'裁切');a.operation='GREATER_THAN';a.inputs[1].default_value=.37
   connect(t,texture.outputs['Alpha'],a.inputs[0]);connect(t,a.outputs[0],bs.inputs['Alpha'])
   if hasattr(material,'surface_render_method'):material.surface_render_method='DITHERED'
  if kind in (0,16,17) and file in ('maple.jpg','terrazzo.jpg','xhbricks.jpg','granite.jpg','tile.jpg','paving.jpg','brick.jpg','rib.jpg','bark.jpg','road.jpg','wood.jpg','stone.jpg','rock.jpg','marble.jpg'):
   bmp=node(t,'ShaderNodeBump',-93,-243,'细微凹凸')
   bmp.inputs['Distance'].default_value=.019 if file in ['rock.jpg','bark.jpg'] else .006
   bmp.inputs['Strength'].default_value=.41 if file in ['rock.jpg','brick.jpg','wood.jpg'] else .19
   connect(t,texture.outputs[0],bmp.inputs['Height']);connect(t,bmp.outputs[0],bs.inputs['Normal'])
 if name in ('跑道','田径','内场','新海校徽','门红砖'):
  sat=node(t,'ShaderNodeHueSaturation',-76,551,'色彩还原')
  sat.inputs['Saturation'].default_value=1.078 if name!='新海校徽' else 1.054
  sat.inputs['Value'].default_value=.768 if name in ('跑道','田径') else .836
  connect(t,col,sat.inputs['Color']);col=sat.outputs['Color']
  bs.inputs['Specular IOR Level'].default_value=.18
 if kind==18:
  # Cast-metal grain, with a shallow bevel around each raised contour.
  geom=node(t,'ShaderNodeTexCoord',-1322,-156)
  grain=node(t,'ShaderNodeVectorMath',-1115,-156,'拉丝方向');grain.operation='MULTIPLY'
  connect(t,geom.outputs['Object'],grain.inputs[0]);grain.inputs[1].default_value=(6.59,3.7,.85)
  tx=node(t,'ShaderNodeTexNoise',-872,-163,'铜面纹理')
  tx.inputs['Scale'].default_value=13.9;tx.inputs['Detail'].default_value=4.47;tx.inputs['Roughness'].default_value=.687
  connect(t,grain.outputs[0],tx.inputs[0])
  var=node(t,'ShaderNodeMapRange',-607,-85,'光泽变化')
  var.inputs['To Min'].default_value=.672;var.inputs['To Max'].default_value=1.255
  connect(t,tx.outputs[0],var.inputs[0])
  col=mul(t,col,var.outputs[0],-361,185,'金属色泽')
  bevel=node(t,'ShaderNodeBevel',-516,-361,'笔画倒角');bevel.samples=4;bevel.inputs['Radius'].default_value=.0041
  bump=node(t,'ShaderNodeBump',-185,-207,'锻造细纹')
  bump.inputs['Strength'].default_value=.218;bump.inputs['Distance'].default_value=.0021
  connect(t,bevel.outputs[0],bump.inputs['Normal']);connect(t,tx.outputs[0],bump.inputs['Height'])
  connect(t,bump.outputs[0],bs.inputs['Normal'])
 connect(t,col,bs.inputs['Base Color'])
 if kind in (2,9,10):
  connect(t,col,bs.inputs['Emission Color'])
  bs.inputs['Emission Strength'].default_value={2:1.1,9:.62,10:.05}[kind]
  if kind==2:animate(bs.inputs['Emission Strength'],'default_value',(1.1,1.35,4.2))
  if kind==10:
   bs.inputs['Specular IOR Level'].default_value=.09
   bs.inputs['Metallic'].default_value=0.
 if kind==1:
  night=node(t,'ShaderNodeVertexColor',-642,-427,'晚自习 · 窗光')
  night.layer_name='Dusk'
  glow=mul(t,night.outputs[0],texture.outputs[0],-353,-539,'暖光')
  connect(t,glow,bs.inputs['Emission Color'])
  animate(bs.inputs['Emission Strength'],'default_value',(0.,.081,1.821))
  bs.inputs['Coat Weight'].default_value=.57
  bs.inputs['Coat Roughness'].default_value=.21
 if kind==4:
  bs.inputs['Emission Strength'].default_value=.056
  connect(t,col,bs.inputs['Emission Color'])
  bs.inputs['Specular IOR Level'].default_value=.16
 if kind==11:
  # Thin, two-sided glazing. The lit room, its fittings and the stairs are real meshes.
  bs.inputs['Alpha'].default_value=c[3]
  bs.inputs['Coat Weight'].default_value=.724
  bs.inputs['Coat Roughness'].default_value=.143
  if hasattr(material,'surface_render_method'):material.surface_render_method='DITHERED'
 if kind in (12,13,14,15,16,17,18):
  connect(t,col,bs.inputs['Emission Color'])
  animate(bs.inputs['Emission Strength'],'default_value',{18:(.217,.227,.469),16:(.126,.168,.418),17:(.104,.142,.334),12:(.12,.26,1.161),13:(.1,1.51,5.63),14:(.073,.142,.904),15:(.094,.847,1.561)}[kind])
 if kind==16 and name.startswith(('凌云楼 · ','修远楼 · ','登高楼 · ')):
  bs.inputs['Specular IOR Level'].default_value=.08
 if kind in (16,17):
  # Dim third-storey fittings, following the irregularly lit galleries.
  co=node(t,'ShaderNodeNewGeometry',-1376,771,'世界标高')
  ax=node(t,'ShaderNodeSeparateXYZ',-1162,773);connect(t,co.outputs['Position'],ax.inputs[0])
  f=node(t,'ShaderNodeMath',-935,789,'三层');f.operation='COMPARE'
  connect(t,ax.outputs[2],f.inputs[0]);f.inputs[1].default_value=13.792;f.inputs[2].default_value=2.033
  u=node(t,'ShaderNodeMath',-707,787,'晚间窗列');u.operation='MULTIPLY'
  connect(t,f.outputs[0],u.inputs[0]);animate(u.inputs[1],'default_value',(0.,0.,.977))
  dark=node(t,'ShaderNodeMixRGB',-391,685,'夜间熄灯')
  connect(t,u.outputs[0],dark.inputs[0]);connect(t,col,dark.inputs[1]);dark.inputs[2].default_value=(0,0,0,1)
  connect(t,dark.outputs[0],bs.inputs['Emission Color'])
 if kind==3:
  bs.inputs['IOR'].default_value=1.334
  bs.inputs['Roughness'].default_value=.106
  tc=node(t,'ShaderNodeTexCoord',-1154,-128)
  n=node(t,'ShaderNodeTexNoise',-903,-103,'微波');n.inputs['Scale'].default_value=2.42;n.inputs['Detail'].default_value=3.1
  b=node(t,'ShaderNodeBump',-463,-41);b.inputs['Distance'].default_value=.088;b.inputs['Strength'].default_value=.337
  connect(t,tc.outputs['Object'],n.inputs['Vector']);connect(t,n.outputs[0],b.inputs['Height']);connect(t,b.outputs[0],bs.inputs['Normal'])
 return material
def attr(i):
 a=head['accessors'][i];v=head['bufferViews'][a['bufferView']]
 d=np.dtype({5126:'<f4',5121:'u1',5123:'<u2',5125:'<u4'}[a['componentType']])
 return np.frombuffer(data,dtype=d,count=v['byteLength']//d.itemsize,offset=base+v['byteOffset']).reshape(a['count'],-1)
def xyz(a):
 return np.ascontiguousarray(a[:,[0,2,1]]*np.array([1.,-1.,1.],dtype='f'))
def mesh_of(mesh):
 pos=[];normal=[];uv=[];cc=[];tri=[];slots=[];ids=[];off=0;nightcols=[];hasglass=False
 for m,p in enumerate(mesh['primitives']):
  a=p['attributes'];q=attr(a['POSITION']);pos.append(xyz(q));normal.append(xyz(attr(a['NORMAL'])))
  if 'TEXCOORD_0' in a:uv.append(attr(a['TEXCOORD_0']))
  else:
   # Give untextured materials editable planar UVs, including edge-on faces.
   axes=np.abs(normal[-1]).argmax(axis=1)
   u=np.where(axes==0,-q[:,2],q[:,0]);v=np.where(axes==2,q[:,2],-q[:,1])
   uv.append(np.stack((u,v),axis=-1))
  cc.append(attr(a['COLOR_0']) if 'COLOR_0' in a else np.ones_like(q))
  glass=head['materials'][p['material']]
  nn=np.zeros((len(q),4),dtype='f');nn[:,3]=1
  if glass['extras']['kind']==1:
   hasglass=True
   if glass['name'] not in ('浅玻璃','车窗'):
    for u in range(0,len(q)-3,4):
     x,y,d=(q[u]+q[u+2])*.5
     shade=(math.sin(round(x*.137+d*.123)*7.92+round(y*.243)*.752+math.floor(d*.025)*.72)*8376.98)%1.
     if shade>.436:nn[u:u+4,:3]=np.array([1.,.572+.192*shade,.293+.114*shade])*(.472+.521*shade)
  nightcols.append(nn)
  arr=attr(p['indices']).reshape(-1,3).astype('i')+off
  tri.append(arr);ids.append(np.full(len(arr),m,dtype='i'))
  slots.append(materials[p['material']]);off+=len(q)
 pts=np.concatenate(pos);ns=np.concatenate(normal);uvs=np.concatenate(uv);uvs[:,1]=1.-uvs[:,1];cols=np.concatenate(cc)
 f=np.concatenate(tri);mats=np.concatenate(ids)
 origin=(pts.min(0)+pts.max(0))/2;origin[2]=pts[:,2].min()
 # Merge duplicate vertices along edges. UV seams, tint and split normals
 # stay on face corners. Large facades become individually selectable quads.
 if rigged and mesh['extras']['tag']=='people':
  origin=np.zeros(3)
  bones=puppets.collect(zip(mesh['primitives'],map(len,pos)),len(pts))
  out,ix=np.unique(np.column_stack((np.round(pts,6),bones)),axis=0,return_inverse=True)
  verts=out[:,:3]
  puppets.weights[mesh['name']]={j:np.where(out[:,3]==j)[0].tolist() for j in range(1,12)}
 else:
  verts,ix=np.unique(np.round(pts-origin,5),axis=0,return_inverse=True)
 ix=ix.ravel().astype('i');vf=ix[f]
 ok=(vf[:,0]!=vf[:,1])&(vf[:,1]!=vf[:,2])&(vf[:,0]!=vf[:,2])
 f=f[ok];mats=mats[ok]
 a,b=f[:-1],f[1:]
 can=(a[:,0]==b[:,0])&(a[:,2]==b[:,1])&(a[:,1]==a[:,0]+1)&(a[:,2]==a[:,1]+1)&(b[:,2]==a[:,2]+1)
 qid=np.where(can)[0]
 if len(qid):
  aa,bb,dd,ee=[pts[f[qid+t,k]] for t,k in ((0,0),(0,1),(0,2),(1,2))]
  nn=np.cross(bb-aa,dd-aa)
  ok=(np.abs(np.einsum('ij,ij->i',nn,ee-aa))<.000032*np.maximum(1.e-9,np.linalg.norm(nn,axis=1)))&(ix[f[qid,1]]!=ix[f[qid+1,2]])&(np.einsum('ij,ij->i',nn,np.cross(dd-aa,ee-aa))>0.)
  qid=qid[ok];qid=qid[np.r_[True,np.diff(qid)>1]] if len(qid) else qid
 tag=np.full(len(f),3,dtype=np.int32);tag[qid]=4;tag[qid+1]=0
 chosen=np.ones((len(f),3),bool);chosen[qid+1,:2]=False
 loops=f[chosen];midx=mats[tag>0]
 starts=np.cumsum(tag[tag>0],dtype='i');starts-=tag[tag>0]
 counts=tag[tag>0];keys=np.full((len(starts),4),-1,dtype='i')
 use=counts[:,None]>np.arange(4)
 keys[use]=ix[loops]
 _,unique=np.unique(np.sort(keys,axis=1),axis=0,return_index=True)
 if len(unique)<len(keys):
  unique=np.sort(unique)
  midx=midx[unique].copy();indices=starts[unique,None]+np.arange(4)
  loops=loops[indices[use[unique]]];counts=counts[unique]
  starts=np.cumsum(counts,dtype='i')-counts
 name=mesh['name'];m=bpy.data.meshes.new(name)
 for mat_ in slots:m.materials.append(mat_)
 m.vertices.add(len(verts));m.vertices.foreach_set('co',np.ascontiguousarray(verts,dtype='f').ravel())
 m.loops.add(len(loops));m.loops.foreach_set('vertex_index',ix[loops])
 m.polygons.add(len(starts));m.polygons.foreach_set('loop_start',starts);m.polygons.foreach_set('material_index',midx)
 m.update(calc_edges=True,calc_edges_loose=True)
 if m.validate(verbose=False,clean_customdata=False) and len(m.loops)!=len(loops):raise RuntimeError('Mesh validation: '+name)
 layer=m.uv_layers.new(name='UVMap',do_init=False);layer.uv.foreach_set('vector',np.ascontiguousarray(uvs[loops],dtype='f').ravel())
 rgba=np.ones((len(loops),4),dtype='f');rgba[:,:3]=cols[loops]
 v=m.color_attributes.new(name='Shade',type='BYTE_COLOR',domain='CORNER');v.data.foreach_set('color',rgba.ravel())
 if hasglass:
  vc=m.color_attributes.new(name='Dusk',type='BYTE_COLOR',domain='CORNER')
  vc.data.foreach_set('color',np.ascontiguousarray(np.concatenate(nightcols)[loops],dtype='f').ravel())
 m.polygons.foreach_set('use_smooth',np.ones(len(m.polygons),dtype=bool))
 if hasattr(m,'normals_split_custom_set'):m.normals_split_custom_set(ns[loops].tolist())
 else:m.polygons.foreach_set('use_smooth',np.zeros(len(m.polygons),dtype=bool))
 m.update()
 return m,Vector(origin.tolist())
def assemble():
 global data,head,base,images,materials
 data=(build/'xinhai.glb').read_bytes()
 n=struct.unpack_from('<I',data,12)[0];head=json.loads(data[20:n+20]);base=n+28
 images={};materials=[mat(m) for m in head['materials']]
 log(len(materials),'materials')
 parts=[mesh_of(m) for m in head['meshes']]
 log(len(parts),'different mesh parts')
 for gi in sorted(head['scenes'][0]['nodes'],key=lambda i:head['nodes'][i]['name']):
  g=head['nodes'][gi]
  c=bpy.data.collections.new(g['name']);S.collection.children.link(c)
  k=int(g['name'][:2]);c.color_tag='COLOR_%02d'%(3 if k<5 else 2 if k<8 else 5 if k<13 else 8 if k<16 else 4 if k<20 else 6)
  rootObj=None
  if k<=12:
   rootObj=bpy.data.objects.new(g['name']+' · 总控',None);c.objects.link(rootObj)
   rootObj.empty_display_size=1.344;rootObj.empty_display_type='PLAIN_AXES'
   org=[parts[head['nodes'][cid]['mesh']][1] for cid in g['children']]
   pt=sum(org,Vector())/len(org)
   rootObj.location=(pt.x,pt.y,0)
  if rigged and k==22:puppets.setup(c,build)
  for i in g['children']:
   a=head['nodes'][i];m,origin=parts[a['mesh']]
   obj=bpy.data.objects.new(a['name'],m);c.objects.link(obj)
   x,z,d=a['translation'];sx,sz,sd=a['scale'];q=a['rotation'];rot=2*math.atan2(q[1],q[3])
   obj.rotation_euler[2]=rot;obj.scale=(sx,sd,sz)
   baseline=Vector((x,-d,z))+Euler((0.,0.,rot)).to_matrix()@Vector((sx*origin.x,sd*origin.y,sz*origin.z))
   if rootObj:
    obj.parent=rootObj;obj.location=baseline-rootObj.location
   else:obj.location=baseline
   if rigged and a['extras'].get('motion'):puppets.animate(i,c,obj,a)
   obj.color=[*[min(1.0,cc**2.2) for cc in a['extras']['tint']],1]
   if head['meshes'][a['mesh']]['extras']['tag'] in ('trees','plant','distant'):obj.show_all_edges=False
  if rigged and k==22:puppets.finish()
 log(len(bpy.data.objects),'linked objects')
def daylight_map(desc,i):
 # A checkout already has all three log-encoded upper hemispheres.
 # When the original panoramas are present they retain their full dynamic range.
 hdr=desc['key']+'.hdr'
 source=root/'refs'/hdr
 if source.is_file():
  img=bpy.data.images.load(str(source));img.pack();img.filepath='//textures/'+hdr
  return img
 small=bpy.data.images.load(str(assets/('sky%d.jpg'%i)))
 small.colorspace_settings.name='Non-Color'
 width,height=small.size
 samples=np.empty(width*height*4,dtype='f')
 small.pixels.foreach_get(samples)
 bpy.data.images.remove(small)
 samples=samples.reshape(height,width,4)
 # The web panorama is projected from the horizon to the zenith.
 rgb=(np.exp2(samples[:,:,:3]*7.)-1.)*(desc['scale']/6.)
 pix=np.ones((2*height,width,4),dtype='f')
 pix[height:,:,:3]=rgb
 ground=np.asarray([.053,.054,.064])*(.91 if i==0 else .412)
 fade=np.linspace(0.,1.,height,dtype='f')[:,None,None]**11
 pix[:height,:,:3]=np.clip(rgb[:1],0,.96)*fade+ground*(1.-fade)
 img=bpy.data.images.new(desc['key']+'.exr',width=width,height=2*height,alpha=False,float_buffer=True)
 img.pixels.foreach_set(pix.ravel());img.update()
 path=build/(desc['key']+'.exr')
 img.file_format='OPEN_EXR';img.filepath_raw=str(path);img.save()
 bpy.data.images.remove(img)
 img=bpy.data.images.load(str(path))
 img.pack();img.filepath='//textures/'+path.name
 return img
def world():
 w=bpy.data.worlds.new('苍梧路 · 一日');S.world=w
 w.use_nodes=True;t=w.node_tree;t.nodes.clear()
 co=node(t,'ShaderNodeTexCoord',-1322,184)
 mp=node(t,'ShaderNodeMapping',-1112,184,'太阳方向')
 animate(mp.inputs['Rotation'],'default_value',[(0,0,-.031),(0,0,-.936),(0,0,-1.035)])
 connect(t,co.outputs['Generated'],mp.inputs['Vector'])
 blends=[]
 for i,desc in enumerate(json.loads((assets/'skies.json').read_text())):
  tx=node(t,'ShaderNodeTexEnvironment',-815,339-i*329,'天空 · '+['晴日','黄昏','蓝调'][i])
  tx.image=daylight_map(desc,i)
  connect(t,mp.outputs[0],tx.inputs[0])
  blends.append(mul(t,tx.outputs[0],[(1.,1.,1.,1.),(.761,.627,.509,1.),(.072,.116,.244,1.)][i],-467,339-i*329,'时段色温'))
 day=node(t,'ShaderNodeMixRGB',-164,214,'晴日与夕阳');ng=node(t,'ShaderNodeMixRGB',84,82,'暮色与晚灯')
 for j in (1,2):connect(t,blends[j-1],day.inputs[j])
 connect(t,day.outputs[0],ng.inputs[1]);connect(t,blends[2],ng.inputs[2])
 animate(day.inputs[0],'default_value',[0.,1.,1.]);animate(ng.inputs[0],'default_value',[0.,0.,1.])
 bg=node(t,'ShaderNodeBackground',355,136);out=node(t,'ShaderNodeOutputWorld',593,127)
 animate(bg.inputs['Strength'],'default_value',[1.1,.84,.791])
 lum=node(t,'ShaderNodeLightPath',132,-353)
 cut=node(t,'ShaderNodeMath',342,-211,'夜间天空');cut.operation='MULTIPLY'
 connect(t,lum.outputs['Is Camera Ray'],cut.inputs[0])
 if timeline:
  for k,m in enumerate(timeline['marks']):
   q=.989 if '修远楼 · 晚自习' in m['name'] else .446 if m['light']==2 else 0.
   if k and q==cut.inputs[1].default_value:continue
   if k:cut.inputs[1].keyframe_insert(data_path='default_value',frame=m['frame']-1)
   cut.inputs[1].default_value=q;cut.inputs[1].keyframe_insert(data_path='default_value',frame=m['frame'])
 else:cut.inputs[1].default_value=0.
 mix=node(t,'ShaderNodeMixRGB',567,122,'天空背景')
 bg.location.x=806;out.location.x=1041
 connect(t,cut.outputs[0],mix.inputs[0]);connect(t,ng.outputs[0],mix.inputs[1]);mix.inputs[2].default_value=(.00018,.00026,.00044,1.)
 connect(t,mix.outputs[0],bg.inputs[0]);connect(t,bg.outputs[0],out.inputs['Surface'])
 light=bpy.data.lights.new('太阳 · 东升西落','SUN');light.angle=math.radians(2.52)
 animate(light,'energy',[4.06,3.12,.079])
 animate(light,'color',[(1.,.914,.788),(1.,.566,.294),(.386,.522,1.)])
 l=bpy.data.objects.new(light.name,light);l.location=(80,-51,73);studio.objects.link(l)
 animate(l,'rotation_euler',[Vector(d).to_track_quat('-Z','Y').to_euler() for d in [(-.8,.51,-.73),(-.945,-.236,-.309),(-.74,-.32,-.48)]])
 nlights=bpy.data.collections.new('23  傍晚 · 灯光');nlights.color_tag='COLOR_03';S.collection.children.link(nlights)
 templates={}
 for x,y,z,r,p,glow,tone in head['scenes'][0]['extras']['lights']:
  ident=(r,p,tone)
  if ident not in templates:
   bulb=bpy.data.lights.new('球场照明' if tone else '庭院灯','POINT')
   bulb.color=(.832,.901,1.) if tone else (1.,.63,.318)
   bulb.shadow_soft_size=max(.182,r*.076)
   power=round(14.95*p*r*r)
   animate(bulb,'energy',[0.,power*.013,power])
   templates[ident]=bulb
  l=bpy.data.objects.new('灯光 · '+templates[ident].name,templates[ident])
  l.location=(x,y,z);nlights.objects.link(l)

def indoor_lights():
 # Area lights are placed directly underneath the fluorescent fittings.
 # This collection belongs to both scenes and is independent of outdoor light.
 c=bpy.data.collections.new('26  教学楼 · 桥下与楼梯间照明')
 S.collection.children.link(c);c.color_tag='COLOR_03'
 lamps={}
 def panel(name,x,d,z,w,b,power,color=(.879,.95,1.)):
  key=name,power
  if key not in lamps:
   lamp=bpy.data.lights.new(name,'AREA')
   lamp.energy=power
   lamp.shape='RECTANGLE';lamp.size=w;lamp.size_y=b
   lamp.color=color
   lamps[key]=lamp
  ob=bpy.data.objects.new(name,lamps[key]);ob.location=(x,d,z);c.objects.link(ob)
 for sign in [-1,1]:
  for x in (3.232,17.923):
   for d in (317.921,324.563,331.178,337.835,346.134):
    panel('桥下 · 吸顶灯',sign*(x+1.63),d+.55,2.859,1.35,.34,62)
  for x in (8.4,14.4,21.244):
   panel('架空层 · 漫射天光',sign*x,341.827,2.661,4.15,3.14,47)
  for d in [339.937,344.221]:
   panel('桥洞口 · 顶灯',27.61*sign,d,2.742,1.16,.179,52)
 for sign,d in [(-1,336.25),(1,336.25),(1,257.5)]:
  for k in [-1,1]:
   for y in (12.604,17.785,21.143):
    panel('侧门 · 灯管',73.187*sign,d+y*k,2.881,1.05,.24,23)
   for z in (3.58,7.684,11.788,15.892,19.996):
    for v in (5.932,10.972):
     panel('折返梯 · 天光',80.383*sign,d+v*k,z-.506,1.26,.42,26)
  for z in (3.58,7.684,11.788,15.892,19.996):
   panel('门厅 · 顶灯',78.537*sign,d,z-.503,1.33,.397,33)
  for side in (-1,1):
   for k in (0,1,3):
    if d>290 and side==1 and sign==1 and k>0:continue
    for x in (33.9,43.14,52.38,61.62,70.86):
     panel('长廊 · 灯管',x*sign,d+side*11.356,3.58+k*4.104+3.368,1.212,.217,14)
     panel('课室 · 漫反射',x*sign,d+side*17.182,3.58+k*4.104+3.281,4.165,3.828,37)


def pose(cam,eye,target,fov,roll=0):
 e=Vector(eye);d=Vector(target)-e
 cam.location=e;cam.rotation_mode='QUATERNION';cam.rotation_quaternion=d.to_track_quat('-Z','Y')@Quaternion((0,0,1),roll)
 cam.data.lens=36./(2.*(16./9.)*math.tan(math.radians(fov)*.5))
def make_lens(name,collection):
 data=bpy.data.cameras.new(name)
 data.sensor_width=36.;data.sensor_fit='HORIZONTAL';data.clip_start=.059;data.clip_end=3500.
 data.display_size=.283
 cam=bpy.data.objects.new(name,data)
 collection.objects.link(cam)
 return cam
def read_camera(j,scene,cam,tag):
 scene.camera=cam;scene.frame_end=j['count'];scene.render.fps=j['fps']
 scene.render.fps_base=1.
 data=cam.data
 prev=None
 for f in j['keys']:
  pose(cam,f['p'],f['o'],f['f'],f['r'])
  if prev and cam.rotation_quaternion.dot(prev)<0:cam.rotation_quaternion.negate()
  prev=cam.rotation_quaternion.copy()
  for p in ['location','rotation_quaternion']:cam.keyframe_insert(data_path=p,frame=f['frame'])
  data.keyframe_insert(data_path='lens',frame=f['frame'])
 for obj in (cam,data):
  ac=obj.animation_data.action;ac.name=tag+(' · 运镜' if obj==cam else ' · 焦距')
  puppets.linear(ac)
 for i,m in enumerate(j['marks']):scene.timeline_markers.new('%02d  %s'%(i+1,m['name']),frame=m['frame'])
 scene.frame_set(1)
def soundtrack(scene,name,label):
 path=assets/(name+'.mp3')
 if not path.is_file():return
 seq=scene.sequence_editor_create()
 strips=seq.strips if hasattr(seq,'strips') else seq.sequences
 q=strips.new_sound(label,str(path),channel=1,frame_start=1)
 q.frame_final_duration=scene.frame_end
 q.volume=.814
 q.sound.pack()
 if not q.sound.packed_file:raise RuntimeError('Could not pack '+name)
 q.sound.filepath='//audio/'+name+'.mp3'
 q.sound.name=label
 # Show the 3D camera images in the render, with only audio in the sequencer.
 scene.render.use_sequencer=False
 scene.sync_mode='AUDIO_SYNC'
def cameras():
 file=build/'camera.json'
 cam=make_lens('01  苍梧路 58 号 · 全校运镜',studio)
 S.camera=cam
 if not file.exists():
  pose(cam,[-70,-103,72],[0,138,5],38);return
 j=json.loads(file.read_text())
 read_camera(j,S,cam,'全校')
 # Create a second, independent timeline. Link all model collections so an
 # edit to a classroom is immediately reflected in both films.
 if (build/'bell.json').is_file():
  bell=json.loads((build/'bell.json').read_text())
  room=S.copy();room.name='02  下课以后 · 教学楼'
  room.collection.children.unlink(studio)
  room.collection.children.unlink(next(c for c in room.collection.children if c.name.startswith('23 ')))
  rs=bpy.data.collections.new('00  教学楼 · 导览')
  room.collection.children.link(rs);rs.color_tag='COLOR_05'
  room.timeline_markers.clear()
  room.render.filepath='//frames/下课-'
  sun=next(o for o in studio.objects if o.type=='LIGHT')
  light=sun.copy();light.data=sun.data.copy()
  light.animation_data_clear();light.data.animation_data_clear()
  rs.objects.link(light);light.name='太阳 · 午后'
  room.world=S.world.copy();room.world.name='苍梧路 · 晴日'
  room.world.node_tree.animation_data_clear()
  cam2=make_lens('02  教学楼 · 下课路线',rs)
  read_camera(bell,room,cam2,'下课')
  soundtrack(room,'walk-score','下课以后 · 第一人称配乐')
  room['运镜']='教室后排至修远楼外，全程一镜到底，30 fps'
  room.use_fake_user=True
 soundtrack(S,'score','放学以后 · 校园配乐')
 S['运镜']='全校 %d 镜，30 fps'%len(j['marks'])
 # Fixed bookmarks for inspection and easy alternate renders.
 still=bpy.data.collections.new('25  固定机位 · 校园特写');S.collection.children.link(still)
 for name,p,t,f in [
  ('苍梧路北门',[0,-28.55,2.57],[0,1.1,6.727],44.4),
  ('北门盾徽',[-10.766,-5.972,6.148],[-11.61,-2.025,6.606],36),
  ('顺成楼铜金校徽',[-1.812,200.942,20.519],[0,194.129,21.563],40.634),
  ('紫色田径场',[-202,393,36],[-124,303,8],44),
  ('下沉内院',[-29.22,338.011,13.49],[-58.27,335.01,6.323],57),
  ('后排看黑板',[-57.611,318.924,9.337],[-65.96,319.073,9.169],49.3),
  ('教室靠窗座位',[-58.112,315.651,9.088],[-65.621,319.966,9.227],51.7),
  ('玻璃长廊',[-55.52,325.095,9.214],[-69.602,325.542,9.122],55.9),
  ('折返楼梯',[-77.364,325.386,9.32],[-76.312,330.824,7.686],64),
  ('晚自习 · 照片视角',[27.062,343.374,5.584],[46.53,325.553,7.853],47.693)
 ]:
  pose(make_lens('机位 · '+name,still),p,t,f)
 S.frame_set(1)


def scene():
 global studio
 studio=bpy.data.collections.new('00  导览 · 摄影机和日光');S.collection.children.link(studio);studio.color_tag='COLOR_05'
 S.name='01  新海高中 · 苍梧路 58 号'
 S.render.engine='CYCLES';S.cycles.samples=96;S.cycles.use_denoising=True
 S.cycles.preview_samples=16;S.cycles.max_bounces=5;S.cycles.diffuse_bounces=2;S.cycles.glossy_bounces=3
 S.cycles.transparent_max_bounces=32;S.cycles.sample_clamp_indirect=5.0;S.cycles.use_adaptive_sampling=True
 S.render.resolution_x=2560;S.render.resolution_y=1440;S.render.resolution_percentage=100
 S.render.fps=30;S.render.film_transparent=False
 S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGB'
 S.render.filepath='//frames/新海-'
 S.view_settings.view_transform='AgX';S.view_settings.exposure=.18
 try:S.view_settings.look='AgX - Medium High Contrast'
 except Exception:pass
 world();indoor_lights();cameras()
 for screen in bpy.data.screens:
  for area in screen.areas:
   if area.type!='VIEW_3D':continue
   space=area.spaces.active
   space.clip_start=.059;space.clip_end=4500
   space.shading.type='SOLID';space.shading.color_type='TEXTURE';space.shading.light='STUDIO'
   space.shading.show_object_outline=False
   space.overlay.show_overlays=False
   space.region_3d.view_location=(0.,170.,3.8);space.region_3d.view_distance=258.
   space.region_3d.view_rotation=S.camera.rotation_quaternion
   space.region_3d.view_perspective='CAMERA'
 bpy.context.view_layer.objects.active=S.camera
 bpy.context.view_layer.update()
 readme=bpy.data.texts.new('00 阅读我 · 校园工程')
 readme.write('江苏省新海高级中学  /  苍梧路本部\n\n每单位一米。X 向西、Y 向南、Z 向上，北门居中。\n在时间轴按空格播放，按小键盘 0 进出相机，F12 渲染当前帧。\n工程以中文命名，主体建筑可选各集合的总控整体移动。重复树木与物件共享网格。\n可在大纲视图隐藏 18 和 20 号集合以单独查看校内建筑。\n所有材质、贴图和天空均已打包。建议在渲染预览中查看草木透明效果。\n这是参照公开图像和校园视频制作的艺术复原，建筑尺寸及背景细节有估算。\n')
 readme.write('切换右上方场景，01 为校园全景，02 为下课路线，两个场景共享建筑和人物。\n第 24 组为教学楼内景，25 组为固定相机。在大纲视图选中相机后按 Ctrl + 小键盘 0 切换。\n两段原创配乐放在各自场景的序列编辑器内。\n')
 readme.write('教学楼内景位于第 24 组。凌云楼为高一，修远楼为高二，登高楼为高三。120 间教室的黑板可用大纲视图搜索楼名与学科定位。南北与 A 至 E 表示场景位置。教学内容为分年级编写的示例。\n')
 readme.write('与 Three.js 共用机位与人物路径。第 22 组可编辑人物路线和步态。晴日、夕阳、蓝调均使用关键帧。网页与影片另有动态水面和风。\n环境光照素材来自 Poly Haven，Kloofendal 48d、Kloppenheim 06、Qwantani Dusk 1，CC0。\n')
 return S
if opt.reuse:
 bpy.ops.wm.open_mainfile(filepath=str(opt.reuse.resolve()))
 S=bpy.context.scene
else:
 assemble();scene()
 bpy.context.preferences.filepaths.save_version=0
 opt.out.parent.mkdir(exist_ok=True,parents=True)
 bpy.ops.wm.save_as_mainfile(filepath=str(opt.out.resolve()),compress=True,relative_remap=False)
 log('Saved',opt.out.name)
if opt.indoor:
 S=next(sc for sc in bpy.data.scenes if sc.name.startswith('02 '))
 bpy.context.window.scene=S
if opt.audit:
 print('TIMELINES',[(sc.name,sc.frame_end,len(sc.timeline_markers),sc.camera.name,len(sc.objects)) for sc in bpy.data.scenes])
 print('SOUNDS',[(s.name, bool(s.packed_file)) for s in bpy.data.sounds])
 print('CAMERAS',len(bpy.data.cameras),'ARMATURES',len([ob for ob in bpy.data.objects if ob.type=='ARMATURE']))
 print('SCENE',len(bpy.data.collections),len(bpy.data.objects),len(bpy.data.materials),len(bpy.data.images),S.frame_end,len(S.timeline_markers))
 print('Textures missing',[(im.name,im.filepath) for im in bpy.data.images if im.source=='FILE' and not im.packed_file])
 print('Mesh issues',[m.name for m in bpy.data.meshes if not m.uv_layers or not m.color_attributes or not m.has_custom_normals])
if opt.still:
 S.frame_set(opt.frame)
 if opt.view:
  S.camera.animation_data_clear();S.camera.data.animation_data_clear()
  pose(S.camera,opt.view[:3],opt.view[3:6],opt.view[-1])
 gpu();S.cycles.samples=opt.samples;S.render.resolution_x=opt.size;S.render.resolution_y=round(opt.size*9/16)
 S.render.filepath=str(opt.still.resolve())
 bpy.ops.render.render(write_still=True)
 log('Rendered',opt.still.name)

if opt.probe:
 gpu();S.cycles.samples=opt.samples;S.render.resolution_x=opt.size;S.render.resolution_y=round(opt.size*9/16)
 for i in opt.probe:
  S.frame_set(i)
  S.render.filepath=str((root/'test'/('bl%d.png'%i)).resolve())
  bpy.ops.render.render(write_still=True)
  log('Frame',i,'camera',list(round(v,3) for v in S.camera.location))
