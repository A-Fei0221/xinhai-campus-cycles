import sys,os,time,glob,pickle,subprocess as sp
import numpy as np,moderngl as gl,cv2,imageio_ffmpeg
from shots import camera
from pathlib import Path
os.chdir(Path(__file__).parent)
ff=imageio_ffmpeg.get_ffmpeg_exe()
ctx=gl.create_standalone_context()
W,H=3840,2160
def normalize(a):return a/np.linalg.norm(a)
def pose(f):
 eye,aim,l=camera(f);z=normalize(np.subtract(eye,aim));x=normalize(np.cross([0,0,1],z));y=np.cross(z,x)
 m=np.eye(4);m[:3,:3]=[x,y,z];m[:3,3]=-m[:3,:3]@eye
 return np.array([[l/18,0,0,0],[0,l/18*W/H,0,0],[0,0,-1.000400080016,-.72014402881],[0,0,-1,0]])@m,m,eye,l
def pack(m):return m.T.astype('f4').tobytes()
shapes=np.load('shapes.npy')
def wind(f):
 t=f/24
 return (shapes[0]+np.tensordot([np.cos(4.1*t),np.sin(4.1*t),np.cos(6.3*t),np.sin(6.3*t)],shapes[1:]-shapes[0],axes=1)).astype('f4')
z=ctx.program(vertex_shader=Path('z.vert').read_text(),fragment_shader='#version 330\nvoid main(){}')
pr=ctx.program(vertex_shader='#version 330\nvoid main(){gl_Position=vec4(gl_VertexID==1?3:-1,gl_VertexID==2?3:-1,0,1);}',fragment_shader=Path('project.frag').read_text())
quad=ctx.vertex_array(pr,[])
batches=pickle.load(open('evaluated.bin','rb'))
arr=[]
for k,(vert,idx,mat) in batches.items():
 if not idx.size:continue
 mat=np.array(mat,'f4')
 vb=ctx.buffer(vert.tobytes());ib=ctx.buffer(idx.tobytes());buf=ctx.buffer(mat.transpose(0,2,1).copy())
 vao=ctx.vertex_array(z,[(vb,'3f','vertex'),(buf,'16f/i','transform')],ib)
 center=(vert.max(0)+vert.min(0))*.5;r=np.linalg.norm(vert-center,axis=1).max()
 ctr=(mat[:,:3,:3]@center)+mat[:,:3,3];rad=r*np.linalg.norm(mat[:,:3,0],axis=1)
 if k.startswith('17'):
  flag_buffer=vb;flag_index=ib
 arr.append((k,vao,buf,mat,ctr,rad))
del batches
def depth():
 t=ctx.depth_texture((W,H));t.compare_func='';t.repeat_x=t.repeat_y=False;t.filter=gl.NEAREST,gl.NEAREST
 return t,ctx.framebuffer(depth_attachment=t)
ds=[depth() for _ in range(4)]
ims=[ctx.texture((W,H),3) for i in range(3)]
for t in ims:t.repeat_x=t.repeat_y=False
output=ctx.framebuffer([ctx.texture((W,H),4)])
fp=ctx.program(vertex_shader="""#version 330
in vec3 v,a,b,c;
uniform mat4 clip,m0,m1,m2;
out vec4 r0,r1,r2;
void main(){
 gl_Position=clip*vec4(v,1.);
 r0=m0*vec4(a,1.);r1=m1*vec4(b,1.);r2=m2*vec4(c,1.);
}""",fragment_shader="""#version 330
uniform sampler2D color0,color1,color2,depth;
uniform float u;
in vec4 r0,r1,r2;
out vec4 frag;
vec3 get(sampler2D t,vec4 q){return texture(t,.5+.5*q.xy/q.w).rgb;}
void main(){
 if(gl_FragCoord.z>texelFetch(depth,ivec2(gl_FragCoord.xy),0).r+.000001)discard;
 vec3 rgb=u<1.?mix(get(color0,r0),get(color1,r1),u):mix(get(color1,r1),get(color2,r2),u-1.);
 vec2 st=gl_FragCoord.xy/vec2(textureSize(depth,0));
 frag=vec4((rgb*1.044-.018)*(1.026-.167*dot(st-.5,st-.5)),1);
}""")
fp['depth']=0
anchor_buf=[ctx.buffer(reserve=flag_buffer.size) for _ in range(3)]
flag_vao=ctx.vertex_array(fp,[(flag_buffer,'3f','v')]+[(buf,'3f',k) for buf,k in zip(anchor_buf,'abc')],flag_index)
def depth_pass(f,index):
 vp,m,e,l=pose(f)
 z['clip'].write(pack(vp));pass
 fb=ds[index][1];fb.use();fb.clear();ctx.enable(gl.DEPTH_TEST)
 for k,vao,buf,mat,ctr,r in arr:
  if k.startswith('17'):flag_buffer.write(wind(f))
  if len(mat)==1:vao.render();continue
  x,y,d=((ctr-e)@m[:3,:3].T).T
  visible=(d<r)&(abs(x)<-d*18/l+1.42*r)&(abs(y)<-d*18/l*H/W+1.28*r)
  if visible.any():buf.write(mat[visible].transpose(0,2,1).copy());vao.render(instances=int(visible.sum()))
 return vp,e
def setup(j):
 for i,k in enumerate((0,90,179)):
  f=j*180+k
  im=cv2.imread('cycles/c%04d.jpg'%f);assert im.shape==(H,W,3)
  ims[i].write(im[::-1,:,::-1].tobytes())
  vp,e=depth_pass(f,i)
  fp['m%d'%i].write(pack(vp));fp['color%d'%i]=i+1;anchor_buf[i].write(wind(f))
  pr['m%d'%i].write(pack(vp));pr['color%d'%i]=i+1;pr['z%d'%i]=i+4
 pr['viewDepth']=0;pr['px'].value=(1/W,1/H)
lens=ctx.program(vertex_shader='#version 330\nvoid main(){gl_Position=vec4(gl_VertexID==1?3:-1,gl_VertexID==2?3:-1,0,1);}',fragment_shader="""#version 330
uniform sampler2D picture,zbuf;
uniform mat4 velocity;
out vec4 rgb;
void main(){
 vec2 st=gl_FragCoord.xy/vec2(textureSize(picture,0));
 float depth=texture(zbuf,st).r;
 vec4 later=velocity*vec4(vec3(st,depth)*2.-1.,1.);
 vec2 shift=clamp((later.xy/later.w*.5+.5-st)*.21,vec2(-.0018),vec2(.0018));
 vec3 film=texture(picture,st).rgb*.24;
 film+=.218*(texture(picture,st+shift*.5).rgb+texture(picture,st-shift*.5).rgb);
 film+=.162*(texture(picture,st+shift).rgb+texture(picture,st-shift).rgb);
 rgb=vec4(film,1);
}""")
lens['picture']=0;lens['zbuf']=1
output.color_attachments[0].repeat_x=output.color_attachments[0].repeat_y=False
final=ctx.framebuffer([ctx.texture((W,H),4)])
lq=ctx.vertex_array(lens,[])
def make_frame(f):
 vp,eye=depth_pass(f,3)
 output.use();ctx.disable(gl.DEPTH_TEST)
 ds[3][0].use(0)
 for i in range(3):ims[i].use(i+1);ds[i][0].use(i+4)
 pr['eye'].value=eye;pr['back'].write(pack(np.linalg.inv(vp)));pr['moment'].value=f%180;pr['startFrame'].value=(f//180)*180
 quad.render(vertices=3)
 fp['clip'].write(pack(vp));fp['u'].value=(f%180)/90 if f%180<90 else 1+(f%180-90)/89
 flag_vao.render()
 final.use();output.color_attachments[0].use(0);ds[3][0].use(1)
 lens['velocity'].write(pack(pose(f+1 if f%180!=179 else f-1)[0]@np.linalg.inv(vp)))
 lq.render(vertices=3)
 return final.read(components=4,alignment=1)
def segment(j,test):
 setup(j)
 now=time.time();target='S%02d.mp4'%j
 if not test:
  writer=sp.Popen([ff,'-nostdin','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','3840x2160','-r','24','-i','-','-vf','vflip,scale=out_color_matrix=bt709','-c:v','libx264','-threads','4','-preset','veryfast','-crf','15','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709','working.mp4'],stdin=sp.PIPE)
 for k in ([0,26,47,69,90,133,179] if test else range(180)):
  data=make_frame(j*180+k)
  if not test:writer.stdin.write(data)
  if k in (0,26,47,69,90,133,179):
   a=np.frombuffer(data,np.uint8).reshape(H,W,4)[::-1,:,2::-1]
   cv2.imwrite('inspect/%02d-%03d.jpg'%(j,k),a,[1,97])
 if not test:
  writer.stdin.close();assert writer.wait()==0;os.replace('working.mp4',target)
 print('SHOT',j,'seconds',time.time()-now,flush=True)
os.makedirs('inspect',exist_ok=True)
if 'test' in sys.argv:segment(int(sys.argv[-1]),True)
else:
 for j in range(8):
  if os.path.isfile('S%02d.mp4'%j):continue
  p=Path('cycles/c%04d.jpg'%(j*180+179))
  while not p.exists() or time.time()-p.stat().st_mtime<1.5:time.sleep(3)
  segment(j,False)
 Path('shots.txt').write_text(''.join("file 'S%02d.mp4'\n"%j for j in range(8)))
 sp.run([ff,'-v','error','-y','-f','concat','-safe','0','-i','shots.txt','-c','copy','-movflags','+faststart','Xinhai-V3-Silent.mp4'],check=True)
 sp.run([ff,'-v','error','-y','-i','Xinhai-V3-Silent.mp4','-i','Daylight.wav','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart','Xinhai-V3.mp4'],check=True)



