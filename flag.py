import bpy, numpy as np
s=bpy.context.scene
o=next(o for o in s.objects if o.name.startswith('17'))
sk=o.data.shape_keys.key_blocks
verts=np.array([[v.co[:] for v in k.data] for k in sk])
np.save('shapes.npy',verts)
print(verts[:, -1,:])
for i in [0,180,227,270,359]:
 s.frame_set(i+1);q=o.evaluated_get(bpy.context.evaluated_depsgraph_get())
 print(i,[k.value for k in sk],q.data.vertices[-1].co[:])
