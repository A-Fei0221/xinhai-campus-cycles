import bpy,os,sys,pickle,math
from mathutils import Vector
import numpy as np
root=os.path.dirname(os.path.abspath(__file__))
os.chdir(root);sys.path.insert(0,root)
from shots import *
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene;s.name='新海园 · 朝晖 03'
s.render.engine='CYCLES'
s.cycles.samples=40;s.cycles.use_denoising=True;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.033
s.cycles.max_bounces=5;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=3;s.cycles.sample_clamp_indirect=4
s.cycles.use_auto_tile=False;s.render.use_persistent_data=True
s.render.resolution_percentage=100;s.render.resolution_x=3840;s.render.resolution_y=2160
s.render.fps=24;s.frame_start=1;s.frame_end=1440
s.eevee.use_gtao=True;s.eevee.gtao_distance=3;s.eevee.use_ssr=True
s.eevee.taa_render_samples=32;s.eevee.shadow_cube_size='2048';s.eevee.shadow_cascade_size='4096'
s.render.image_settings.file_format='FFMPEG';s.render.ffmpeg.format='MPEG4';s.render.ffmpeg.codec='H264';s.render.ffmpeg.constant_rate_factor='HIGH';s.render.filepath='//Campus_Cycles.mp4'
s.view_settings.view_transform='Filmic';s.view_settings.look='Medium High Contrast'
def collection(n):
 c=bpy.data.collections.new(n);s.collection.children.link(c);return c
def obj(n,d,c):
 o=bpy.data.objects.new(n,d);c.objects.link(o);return o
mats={}
def material(key):
 if key in mats:return mats[key]
 code={'water':'325d59','pave':'bcb2a2','road':'53565b'}.get(key,key)
 col=tuple((int(code[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
 m=bpy.data.materials.new({'water':'文兴湖 / 水','pave':'花岗岩铺地','road':'道路','a14d39':'赤陶砖','e4dfd2':'暖白石材','405465':'灰蓝镀膜玻璃','9caaae':'铝合金','edbf62':'校名 · 金属字'}.get(key,'色板 '+code));mats[key]=m
 m.diffuse_color=col;m.use_nodes=True
 nt=m.node_tree;n=nt.nodes;b=n.get('Principled BSDF');b.inputs['Base Color'].default_value=col
 b.inputs['Roughness'].default_value=.71
 if key in ('405465','394d5b','52606a','304555','283946','21343d','9caaae','edbf62','d2d7d9'):
  b.inputs['Metallic'].default_value=.65;b.inputs['Roughness'].default_value=.24
 if key in ('water','road','pave','a14d39','e4dfd2','798346','ad916e'):
  if key=='water':b.inputs['Roughness'].default_value=.15;b.inputs['Metallic'].default_value=.48
  coord=n.new('ShaderNodeTexCoord');coord.location=(-970,80)
  tex=n.new('ShaderNodeTexNoise');tex.location=(-705,80)
  tex.inputs['Scale'].default_value={'water':1.8,'road':24,'798346':.9}.get(key,10)
  tex.inputs['Detail'].default_value=4
  nt.links.new(coord.outputs['Object'],tex.inputs['Vector'])
  bump=n.new('ShaderNodeBump');bump.location=(-290,-210);bump.inputs['Strength'].default_value=.24;bump.inputs['Distance'].default_value=.085 if key=='water' else .017
  nt.links.new(tex.outputs['Fac'],bump.inputs['Height']);nt.links.new(bump.outputs['Normal'],b.inputs['Normal'])
  ramp=n.new('ShaderNodeValToRGB');ramp.location=(-426,136);ramp.color_ramp.elements[0].color=tuple(v*.66 for v in col[:3])+(1,);ramp.color_ramp.elements[1].color=col
  nt.links.new(tex.outputs['Fac'],ramp.inputs[0]);nt.links.new(ramp.outputs[0],b.inputs['Base Color'])
 # pack and map scanned surfaces in object space
 source=None
 if key in ('a14d39','79382f'):source='brick_wall_02.jpg'
 if key in ('e4dfd2','b9a38d','c9c3b8','6a6866','road'):source='rough_plaster_03.jpg'
 if key in ('pave','b4aba2'):source='pavement_04.jpg'
 if key in ('747649','848248','63823f','739343','566022'):source='grass_path_2.jpg'
 if source:
  co=n.new('ShaderNodeTexCoord');co.location=(-1480,-570)
  mp=n.new('ShaderNodeMapping');mp.location=(-1290,-570)
  mp.inputs['Scale'].default_value=({'brick_wall_02.jpg':.433,'rough_plaster_03.jpg':.298,'pavement_04.jpg':.153,'grass_path_2.jpg':.072}[source],)*3
  nt.links.new(co.outputs['Object'],mp.inputs[0])
  im=n.new('ShaderNodeTexImage');im.image=bpy.data.images.load(os.path.abspath(source),check_existing=True);im.projection='BOX';im.projection_blend=.18;im.location=(-1030,-570)
  nt.links.new(mp.outputs[0],im.inputs[0])
  ramp=n.new('ShaderNodeValToRGB');ramp.location=(-695,-570)
  ramp.color_ramp.elements[0].color=tuple(v*(.46 if source.startswith('brick') else .69) for v in col[:3])+(1,)
  ramp.color_ramp.elements[1].color=tuple(v*1.28 for v in col[:3])+(1,)
  ramp.color_ramp.elements[1].position=.59 if source.startswith('brick') else .32
  nt.links.new(im.outputs[0],ramp.inputs[0]);nt.links.new(ramp.outputs[0],b.inputs['Base Color'])
  bm=n.new('ShaderNodeBump');bm.location=(-266,-527);bm.inputs['Distance'].default_value=.025;bm.inputs['Strength'].default_value=.34
  nt.links.new(im.outputs[0],bm.inputs['Height']);nt.links.new(bm.outputs[0],b.inputs['Normal'])
 # local weathering and interior-reflective insulated glazing
 def node(kind,x,y):
  u=n.new('ShaderNode'+kind);u.location=(x,y);return u
 def link(a,t):nt.links.new(a,t)
 def calc(op,x,y):
  m0=node('Math',-554,-922);m0.operation=op
  for i,f in enumerate([x,y]):
   if isinstance(f,(int,float)):m0.inputs[i].default_value=f
   else:link(f,m0.inputs[i])
  return m0.outputs[0]
 def ramp_color(src,stops):
  q=node('ValToRGB',-365,376)
  for i,(x,c0) in enumerate(stops):
   el=q.color_ramp.elements[i] if i<2 else q.color_ramp.elements.new(x)
   el.position=x;el.color=(*c0,1)
  link(src,q.inputs[0]);return q.outputs[0]
 def mapped_image(path,sc):
  tc=node('TexCoord',-1570,-871)
  mp=node('Mapping',-1330,-872);mp.inputs['Scale'].default_value=sc;link(tc.outputs['Object'],mp.inputs[0])
  im=node('TexImage',-975,-868);im.image=bpy.data.images.load(os.path.abspath(path),check_existing=True);im.projection='BOX';im.projection_blend=.08;link(mp.outputs[0],im.inputs[0])
  return im.outputs[0]
 def multiply(a,v,f):
  z=node('MixRGB',-281,512);z.blend_type='MULTIPLY';z.inputs[0].default_value=f
  if isinstance(a,tuple):z.inputs[1].default_value=a
  else:link(a,z.inputs[1])
  link(v,z.inputs[2]);return z.outputs[0]
 if key in ('405465','394d5b','52606a','304555','344657','263544','56636e','283946','21343d','444e55','414a54','263139'):
  b.inputs['Base Color'].default_value=(.112,.169,.192,1)
  b.inputs['Roughness'].default_value=.066;b.inputs['Metallic'].default_value=.86
  b.inputs['Specular'].default_value=.62;b.inputs['Clearcoat'].default_value=.91;b.inputs['Clearcoat Roughness'].default_value=.054
  tc=node('TexCoord',-1080,256);wave=node('TexNoise',-751,311)
  wave.inputs['Scale'].default_value=.78;wave.inputs['Detail'].default_value=1.3
  link(tc.outputs['Object'],wave.inputs[0])
  bump=node('Bump',-278,57);bump.inputs['Strength'].default_value=.28;bump.inputs['Distance'].default_value=.023
  link(wave.outputs[0],bump.inputs['Height']);link(bump.outputs[0],b.inputs['Normal'])
  variation=node('TexVoronoi',-680,-205);variation.inputs['Scale'].default_value=.39
  variation.inputs['Randomness'].default_value=0.;link(tc.outputs['Object'],variation.inputs[0])
  link(ramp_color(variation.outputs['Color'],[(.17,(.05,.075,.091)),(.83,(.245,.288,.311))]),b.inputs['Base Color'])
 if key in ('e4dfd2','a14d39','b9a38d','c9c3b8','b5aba0','aaa79f','79382f','6a6866'):
  initial=b.inputs['Base Color'].links[0].from_socket if b.inputs['Base Color'].is_linked else col
  drips=mapped_image('concrete_wall_003.jpg',(.286,.286,.061))
  grain=mapped_image('dirty_concrete.jpg',(.082,.082,.068))
  sep=node('SeparateXYZ',-912,-1120);link(node('NewGeometry',-1143,-1060).outputs['Position'],sep.inputs[0])
  h0=sep.outputs[2]
  damp=calc('MULTIPLY',calc('MAXIMUM',0.,calc('SUBTRACT',1.,calc('MULTIPLY',h0,.63))),.42)
  streak=ramp_color(drips,[(.04,(.33,.304,.283)),(.19,(.724,.715,.677)),(.54,(1.,1.,.986))])
  base=multiply(initial,streak,.37)
  mottled=multiply(base,ramp_color(grain,[(.024,(.455,.419,.36)),(.42,(1.1,1.08,1.072))]),.32)
  link(multiply(mottled,calc('SUBTRACT',1.,damp),1.),b.inputs['Base Color'])
  b.inputs['Roughness'].default_value=.773
 if key in ('road','pave','b4aba2','6a6866','798346','848248','747649','63823f','739343','a94538'):
  tc=node('TexCoord',-1680,494);noise=node('TexNoise',-1120,445);noise.inputs['Scale'].default_value=.083;noise.inputs['Detail'].default_value=6.
  link(tc.outputs['Object'],noise.inputs[0])
  col0=b.inputs[0].links[0].from_socket if b.inputs[0].is_linked else col
  surf=multiply(col0,ramp_color(noise.outputs[0],[(.215,(.43,.405,.375)),(.754,(1.22,1.19,1.18))]),.59)
  if key=='pave':
   tile=node('TexBrick',-884,611);link(tc.outputs['Object'],tile.inputs[0]);tile.inputs['Scale'].default_value=1.;tile.inputs['Mortar Size'].default_value=.006;tile.inputs['Brick Width'].default_value=1.08;tile.inputs['Row Height'].default_value=.55
   tile.inputs['Color1'].default_value=(.98,.954,.9,1);tile.inputs['Color2'].default_value=(.71,.69,.675,1);tile.inputs['Mortar'].default_value=(.18,.17,.166,1);tile.offset=0.
   surf=multiply(surf,tile.outputs[0],.72)
  link(surf,b.inputs[0])
 if key in ('576333','6a7838','839142','485730','36542d','506532','465c29','647735','908038','ac8e38','84702a','a45420','5f742c','55672b','77893b','394d21','51692e','718038','445427','57602b','3b4920','82853d','707634'):
  leaf=node('BsdfTranslucent',55,-302);leaf.inputs[0].default_value=tuple(min(c0*1.74,1) for c0 in col[:3])+(1,)
  b.inputs['Roughness'].default_value=.49;b.inputs['Specular'].default_value=.28
  info=node('ObjectInfo',-841,238);var=ramp_color(info.outputs['Random'],[(0.,(.52,.68,.59)),(1.,(1.24,1.13,.81))])
  link(multiply(col,var,1.),b.inputs['Base Color'])
  mix=node('MixShader',334,30);mix.inputs[0].default_value=.34
  link(b.outputs[0],mix.inputs[1]);link(leaf.outputs[0],mix.inputs[2]);link(mix.outputs[0],n.get('Material Output').inputs[0]);n.get('Material Output').location=(641,0)
 if key in ('a9adb0','9caaae','858585'):
  b.inputs['Metallic'].default_value=.84;b.inputs['Roughness'].default_value=.298
 return m


class GeometryReader(pickle.Unpickler):
 def find_class(self,module,name):
  return super().find_class(module.replace('numpy._core','numpy.core'),name)
parts,inst=GeometryReader(open('geo.bin','rb')).load()
trees=collection('19 树木 · 共享网格');city=collection('21 城市街区')
for name,faces in parts.items():
 print(name,len(faces),flush=True)
 c=city if 'City' in name else trees if name in inst else collection(name)
 me=bpy.data.meshes.new(name)
 vert={};indices=[];colors={};ids=[]
 for color,points in faces:
  face=tuple(dict.fromkeys(vert.setdefault(tuple(p),len(vert)) for p in points))
  if len(face)<3:continue
  indices.append(face);ids.append(colors.setdefault(color,len(colors)))
 me.from_pydata(list(vert),[],indices)
 for k in colors:me.materials.append(material(k))
 me.polygons.foreach_set('material_index',np.array(ids,dtype=np.int32))
 me.validate();me.update()
 if name in inst:
  for x,y,z,scale,a in inst[name]:
   o=obj(name,me,c);o.location=(x,y,z);o.rotation_euler.z=a;o.scale=(scale,)*3
 else:
  o=obj(name,me,c)
  if name.startswith(('02','03','07')):
   for pol in me.polygons:
    if me.materials[pol.material_index] in [mats.get('a9adb0')]:pol.use_smooth=True
  if name.startswith('17'):
   base=o.shape_key_add(name='旗面')
   for j,fr in enumerate([4.1,4.1,6.3,6.3]):
    key=o.shape_key_add(name='风 '+str(j+1));key.slider_min=-1
    for vert in key.data:
     x,y,z=vert.co;u=x/4.3
     if j==0:vert.co.y+=u*.32*math.sin(8*u);vert.co.z+=u*.13*math.cos(7*u)
     if j==1:vert.co.y-=u*.32*math.cos(8*u);vert.co.z+=u*.13*math.sin(7*u)
     if j==2:vert.co.y+=u*.17*math.sin(z*2+11*u)
     if j==3:vert.co.y-=u*.17*math.cos(z*2+11*u)
    for f in range(1440):
     key.value=(math.sin if j%2 else math.cos)(fr*f/24);key.keyframe_insert('value',frame=f+1)
  if name[:2] in ['01','02','03','04','06','10']:
   mod=o.modifiers.new('边缘倒角','BEVEL');mod.width=.021;mod.segments=2;mod.limit_method='ANGLE';mod.angle_limit=.68
del parts
c=collection('00 镜头与阳光')
world=s.world=bpy.data.worlds.new('晴空');world.use_nodes=True
nt=world.node_tree;bg=nt.nodes.get('Background')
sky=nt.nodes.new('ShaderNodeTexEnvironment');sky.image=bpy.data.images.load(os.path.abspath('kloppenheim_06_puresky.hdr'));sky.location=(-410,0)
tc=nt.nodes.new('ShaderNodeTexCoord');tc.location=(-1010,0)
rot=nt.nodes.new('ShaderNodeMapping');rot.location=(-788,0);rot.inputs['Rotation'].default_value=Vector((-.93,-.314,.365)).rotation_difference(Vector((.754,-.65,.083))).to_euler()
nt.links.new(tc.outputs['Generated'],rot.inputs[0]);nt.links.new(rot.outputs[0],sky.inputs[0])
nt.links.new(sky.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.47
sun=obj('午后日光',bpy.data.lights.new('太阳','SUN'),c);sun.data.energy=5.72;sun.data.color=(1,.786,.548);sun.data.angle=.019;sun.location=(-65,-54,83)
sun.rotation_euler=Vector((.93,.314,-.365)).to_track_quat('-Z','Y').to_euler();sun.data.shadow_cascade_max_distance=260
for i,(name,*_) in enumerate(shots):
 cam=obj('%02d  '%(i+1)+name,bpy.data.cameras.new(name),c)
 cam.data.clip_start=.36;cam.data.clip_end=1800;cam.data.sensor_width=36
 marker=s.timeline_markers.new(name,frame=i*180+1);marker.camera=cam
 if i==0:s.camera=cam
 for f in range(i*180,(i+1)*180):
  eye,aim,l=camera(f);cam.location=eye;cam.data.lens=l;cam.rotation_euler=(Vector(aim)-Vector(eye)).to_track_quat('-Z','Y').to_euler()
  cam.keyframe_insert(data_path='location',frame=f+1);cam.keyframe_insert(data_path='rotation_euler',frame=f+1)
 for fc in cam.animation_data.action.fcurves:
  for kp in fc.keyframe_points:kp.interpolation='LINEAR'
s.frame_set(271)
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  sp=area.spaces.active;sp.clip_end=2200;sp.clip_start=.18;sp.overlay.show_overlays=False;sp.shading.color_type='MATERIAL';sp.shading.show_cavity=True;sp.region_3d.view_perspective='CAMERA';sp.region_3d.view_camera_zoom=9
txt=bpy.data.texts.new('说明 · README')
txt.write('新海园 · 朝晖 / 03。正 Y 向南。八台摄影机随时间线切换。已打包 Poly Haven 天空及材质。根据两段航拍推定外观，不含室内，非测绘模型。工程内可调整机位和国旗形态键。本工程使用 Cycles。成片以 Cycles 计算多个机位的光照和反射，并按三维深度重投影生成中间帧。可在本工程直接渲染完整动画。')
s.view_layers[0].use_pass_mist=True
s.world.mist_settings.start=65;s.world.mist_settings.depth=686;s.world.mist_settings.falloff='LINEAR'
s.use_nodes=True;ct=s.node_tree;ct.nodes.clear()
rl=ct.nodes.new('CompositorNodeRLayers');rl.location=(-580,220)
fog=ct.nodes.new('CompositorNodeMixRGB');fog.location=(-50,210)
mult=ct.nodes.new('CompositorNodeMath');mult.operation='MULTIPLY';mult.location=(-323,-125);mult.inputs[1].default_value=.61
fog.inputs[2].default_value=(.331,.423,.526,1)
result=ct.nodes.new('CompositorNodeComposite');result.location=(260,210)
ct.links.new(rl.outputs['Mist'],mult.inputs[0]);ct.links.new(mult.outputs[0],fog.inputs[0]);ct.links.new(rl.outputs['Image'],fog.inputs[1]);ct.links.new(fog.outputs[0],result.inputs[0])
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(root,'Xinhai-Cycles.blend'),compress=True)

