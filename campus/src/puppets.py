"""Blender counterpart of web/life.js. Rigidly weighted limb bones, editable
root paths, two gait cycles and two quiet gestures and no runtime scripts or drivers."""
import bpy,json
from math import sin,cos,atan2,acos,hypot,pi,tau,ceil,floor
from pathlib import Path
import numpy as np
NAMES=['重心','躯干','左大腿','左小腿','右大腿','右小腿','左上臂','左前臂','右上臂','右前臂','左足','右足']
J=[(0,0,0),(0,0,.909),(-.09,0,.909),(-.09,0,.471),(.09,0,.909),(.09,0,.471),(-.20,0,1.327),(-.229,0,1.046),(.20,0,1.327),(.229,0,1.046),(-.09,0,.09),(.09,0,.09)]
PARENT=[-1,0,0,2,0,4,1,6,1,8,3,5]
weights={}
def collect(mesh,count):
 a=np.zeros(count,dtype='i')
 start=0
 for p,n in mesh:
  for i,j,k in p['extras']['joints']:a[start+i:start+j]=k
  start+=n
 assert a.min()>0
 return a
def clamp(x,a=0.,b=1.):return min(max(x,a),b)
def smooth(a,b,t):
 f=clamp((t-a)/(b-a));return f*f*(3-2*f)
def gait(t,run):
 phase=tau*t
 if run>1:
  res={1:-.058+.031*sin(phase),2:-.109,3:0,4:.109,5:0,10:.109,11:-.109}
  for i in (0,1):
   speaking=run==3 and i==0
   res[6+2*i]=(.426+.24*sin(phase) if speaking else .052)-.126+.045*sin(phase+(1.83 if i else 0))
   res[7+2*i]=1.041+.298*cos(phase) if speaking else .21
  return -.0045,res
 bob=-.053-.081*cos(2*phase-2.24) if run else -.047-.032*cos(2*phase-.71)
 res={1:-.044-.165*run+.018*sin(2*phase)}
 for i in (0,1):
  s=(t+.5*i)%1.
  stance=.352 if run else .555
  ll=2.28 if run else 1.266
  extent=stance*ll
  u=max(0.,(s-stance)/(1.-stance))
  lift=sin(pi*u);y=.09;x=.5*extent-s*ll
  if s>=stance:
   swing=u*u*(3.-2.*u)
   x=(swing-.5)*extent-ll*(1.-stance)*sin(u*tau)/tau
   y+=lift*(.108+run*.193)*(.88+.43*cos(u*pi))
  heel=smooth(stance-.18,stance,s)*(1.-smooth(stance,.94,s))
  y+=(.052+run*.086)*heel
  z=.909+bob-y
  l=clamp(hypot(x,z),.2,.8187);a=.438;b=.381
  thigh=atan2(x,z)+acos(clamp((l*l+a*a-b*b)/(2*a*l),-1,1))
  knee=-acos(clamp((l*l-a*a-b*b)/(2*a*b),-1,1))
  foot=-(.36+.38*run)*heel-.19*lift+.127*(1.-smooth(.0,.115,s))
  res[2+i*2]=thigh;res[3+i*2]=knee;res[10+i]=foot-thigh-knee
  res[6+i*2]=(-.45 if run else -.14)-(.348+run*.271)*cos(tau*s+.071)
  res[7+i*2]=1.27 if run else .311
 return bob,res
def curves(ac):
 if hasattr(ac,'fcurves'):return ac.fcurves
 return ac.layers[0].strips[0].channelbags[0].fcurves
def linear(ac):
 for c in curves(ac):
  for k in c.keyframe_points:k.interpolation='LINEAR'
def setup(collection,build):
 global actions,armature,ref,paths,timeline
 paths=json.loads((build/'actors.json').read_text())
 timeline=json.loads((build/'camera.json').read_text())
 armature=bpy.data.armatures.new('学生 · 动作骨架')
 armature.display_type='STICK';actions=[]
 ref=bpy.data.objects.new('动作参考',armature);collection.objects.link(ref)
 bpy.context.view_layer.objects.active=ref;ref.select_set(True)
 bpy.ops.object.mode_set(mode='EDIT')
 for i,name in enumerate(NAMES):
  b=armature.edit_bones.new(name);x,y,z=J[i]
  b.head=(x,y,z);b.tail=(x,y+.117,z)
  if i:b.parent=armature.edit_bones[NAMES[PARENT[i]]]
 bpy.ops.object.mode_set(mode='OBJECT')
 for run in [0,1,2,3]:
  ref.animation_data_clear()
  for j in range(61):
   lift,ang=gait(j/60,run)
   b=ref.pose.bones[NAMES[0]];b.location[2]=lift;b.keyframe_insert('location',index=2,frame=j)
   for k,a in ang.items():
    bone=ref.pose.bones[NAMES[k]];bone.rotation_mode='XYZ';bone.rotation_euler.x=a;bone.keyframe_insert('rotation_euler',index=0,frame=j)
  ac=ref.animation_data.action;ac.name=['步行 · 步态周期','跑步 · 步态周期','窗边 · 休息','窗边 · 交谈'][run];linear(ac)
  ac.use_fake_user=True;actions.append(ac)
 ref.animation_data_clear()
 ref.select_set(False)
def finish():
 bpy.data.objects.remove(ref,do_unlink=True)
def animate(i,c,obj,node):
 run,_,_,_,_,_,speed,phase=node['extras']['motion']
 rate=timeline['fps'];scale=node['scale'][0]
 pivot=bpy.data.objects.new('路径 · '+obj.name,None);c.objects.link(pivot)
 pivot.empty_display_type='PLAIN_AXES';pivot.empty_display_size=.19
 pivot.scale=(scale,)*3
 for frame,x,y,r in paths[str(i)]:
  pivot.location=(x,y,node['translation'][1]);pivot.rotation_euler[2]=r
  pivot.keyframe_insert('location',frame=frame)
  pivot.keyframe_insert('rotation_euler',index=2,frame=frame)
 ac=pivot.animation_data.action;ac.name='行进 · '+obj.name;linear(ac)
 rig=ref.copy();rig.name='动作 · '+obj.name;c.objects.link(rig);rig.parent=pivot
 if rig.pose is None:bpy.context.view_layer.update()
 for pb in rig.pose.bones:pb.rotation_mode='XYZ'
 obj.parent=rig;obj.location=(0,0,0);obj.scale=(1,1,1);obj.rotation_euler=(0,0,0)
 if not obj.vertex_groups:
  for k in range(1,len(NAMES)):
   v=obj.vertex_groups.new(name=NAMES[k])
   v.add(weights[obj.data.name][k],1.,'REPLACE')
 mod=obj.modifiers.new('步态','ARMATURE');mod.object=rig
 ad=rig.animation_data_create();tr=ad.nla_tracks.new();tr.name='步态'
 period=rate*(1 if run>1 else scale*(2.28 if run else 1.266))/speed
 start=1-round(period*phase/tau)
 strip=tr.strips.new('动作循环',start,actions[run])
 if hasattr(strip,'action_slot') and not strip.action_slot:strip.action_slot=actions[run].slots[0]
 strip.scale=period/60.
 strip.repeat=ceil((timeline['count']+period)/period)+1
