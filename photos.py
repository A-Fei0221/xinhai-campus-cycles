import bpy,sys,time,os
s=bpy.context.scene
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=98
draft='draft' in sys.argv
s.render.resolution_percentage=19 if draft else 100
s.cycles.use_adaptive_sampling=False;s.cycles.samples=2 if draft else 4;s.cycles.max_bounces=2;s.cycles.diffuse_bounces=1;s.cycles.glossy_bounces=2
s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.use_auto_tile=False
s.render.use_persistent_data=True
os.makedirs('cycles',exist_ok=True)
for f in ([90,270,450,630,810,990,1170,1350] if draft else [180*j+i for j in range(8) for i in (0,90,179)]):
 out=os.path.abspath('cycles/'+('p' if draft else 'c')+('%04d.jpg'%f))
 if not draft and os.path.exists(out):continue
 s.frame_set(f+1)
 s.render.filepath=out
 now=time.time()
 bpy.ops.render.render(write_still=True)
 print('FRAME_DONE',f,round(time.time()-now,1),flush=True)

