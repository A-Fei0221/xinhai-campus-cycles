import bpy,os,numpy as np,pickle
s=bpy.context.scene;s.frame_set(1);dg=bpy.context.evaluated_depsgraph_get()
batches={}
for o in s.objects:
 if o.type!='MESH' or o.hide_render:continue
 key=o.data.name
 mat=np.array(o.matrix_world,dtype='f4')
 if key not in batches:
  flag=key.startswith('17')
  m=o.data if flag else o.evaluated_get(dg).data
  m.calc_loop_triangles()
  vertices=np.empty(len(m.vertices)*3,'f4');m.vertices.foreach_get('co',vertices)
  triangles=np.empty(len(m.loop_triangles)*3,'i4');m.loop_triangles.foreach_get('vertices',triangles)
  batches[key]=(vertices.reshape(-1,3),triangles.reshape(-1,3),[])
 batches[key][2].append(mat)
print('GEOMETRY',len(batches),sum(len(v[1])*len(v[2]) for v in batches.values()))
with open('evaluated.bin','wb') as f:pickle.dump(batches,f,protocol=4)

