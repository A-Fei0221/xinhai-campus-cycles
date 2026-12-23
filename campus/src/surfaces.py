"""Original tiled material textures. Input dimensions are in metres."""
from geometry import *
from PIL import Image,ImageDraw,ImageFont
def palette():
 # 1 glazing, 2 bulbs, 3 water, 4 foliage, 5 alloy, 6 cloth, 7 grass, 8 skyline, 9 emissive
 for name,tint in {
  '雪白':'f1efe7','白墙':'e5e2d9','暖白':'ddd8cc','浅灰':'b9b8af','深灰':'535657','墨':'252d34','黑':'11191b',
  '球场蓝':'243c83','球场绿':'5c9b79','座蓝':'749fcb','膜白':'f9f8ed','褐土':'c7ad82','紫蓝':'4f3782','石膏':'faefdc','砾石':'9d9a8b','靛蓝':'14354c','紫':'7b2449','枣红':'842e2a','徽红':'9c213b','朱砂':'b13830','红':'cb3527','叶绿':'446958',
  '网白':'e0e1df','标线':'fffaf0','路黄':'ffcd62','蓝':'3170ad','黄':'f6ad37','红陶':'bf674e','花粉':'f5c0af','橘红':'ff6e27','松':'32656a','木色':'9e7751',
  '墨绿':'163b32','紫花':'c07b9a','金菊':'ffc523','深土':'413a31','隐缝':'595552',
  '灯罩':'e8eedc','肌肤':'ca9274','藏蓝':'25374b','车漆':'e0e7eb','轮胎':'20232a','灰蓝':'9aaebb','浅褐':'c7a083',
 }.items():material(name,tint)
 for key,color,rough,metal,kind in [
 ('铝框','bec2bf',.37,.4,5),('象牙铝','ecede8',.43,.26,5),('钢','9fa8a6',.32,.6,5),('亮钢','c2c8c3',.22,.7,5),
 ('深铝','343f46',.39,.45,5),('黑铁','293436',.38,.4,5),('古铜','775434',.38,.52,5),('金字','ffd27b',.29,.5,5),
 ('灯球','fbf1d5',.31,0,2),('暖灯','ffd68e',.19,0,2),('信息屏','492a28',.5,0,9),('屏字','ffb15d',.45,0,9),
 ('绿水','3e776b',.13,.06,3),('池水','447c83',.15,.08,3),('银顶','ecece1',.3,.38,5),('天际窗','7f919e',.47,0,8)]:
  material(key,color,rough=rough,metal=metal,kind=kind)
 for key,t,tex,sx,sy in [
 ('红砖','e1ecf3','brick',2.939,2.693),('绯瓦','eab5a1','brick',4,4),('暖砖','f7e8d8','brick',3.2,3.2),
 ('门红砖','fbd7c7','brick',2.4,2.4),('陶墙','ffffff','clay',3.6,3.6),('瓷白','f3f8ff','tile',2.95,2.66),
 ('灰瓷','cfcdc7','tile',3.6,3.6),('大理石','eee1ce','marble',3,3),('浮雕','ead4b5','marble',2.5,2.5),
 ('石板','e2e7ef','paving',6.4,6.4),('花岗岩','fff8f0','paving',4.8,4.8),('暖铺装','f5dfc4','paving',6.4,6.4),
 ('灰铺装','bbbebe','paving',5,5),('深石','919499','paving',5,5),('门台','ccae93','paving',4.8,4.8),
 ('门前铺装','e5e5e1','paving',9.6,9.6),('暗红石','94423c','marble',2.4,2.4),('广场砖','ffffff','stone',4.8,4.8),('步道','c5c4c5','stone',4.8,4.8),
 ('台阶','c3c4c6','granite',2.4,2.4),('浅石','f5f4e9','granite',2,2),('水泥','c2beb5','granite',3.2,3.2),
 ('山石','999183','rock',2.4,2.4),('太湖石','b3a999','rock',1.8,1.8),('青岩','696c63','rock',2.7,2.7),
 ('路面','ffffff','road',5,5),('柏油','c4c7cc','road',6,6),('楼顶','a4a19b','roof',7.2,7.2),
 ('白屋面','ebeee9','roof',8,8),('铜瓦','74635c','rib',4,4),('彩钢瓦','d05950','rib',4.2,4.2),('绿顶','8ba9a0','rib',5,5),
 ('树皮','6a5745','bark',1.8,3.4),('树皮灰','817365','bark',1.8,4),('木板','9e7152','wood',3,3),
 ('漆木','65412d','wood',2,2),('木深','4e3528','bark',1.5,3.5),('土壤','726044','rock',2.4,2.4),
 ('草坪','fafbeb','grass',4.2,4.2),('草甸','d0cdac','grass',5,5),('草深','91a986','grass',4.5,4.5),
 ('田径','7152ad','rubber',3,3),('跑道','7150ad','rubber',3,3),('内场','67964b','rubber',4,4),
 ('球场','609c98','rubber',3,3),('篮区','638398','rubber',3,3),('网球蓝','677899','rubber',3,3),
 ('篱绿','557532','bush',1.9,1.9),('篱黄','9da944','bush',1.9,1.9),('篱红','713d3b','bush',1.9,1.9),('篱深','31592f','bush',2,2),
 ('城市','cac7bf','city',16,19.2),('高楼','e5e6e0','city',18,19.2),('公寓','f0d3b9','block',17,18.6),
 ('远山','486456','terrain',160,160),('远景','889279','terrain',120,120),
 ]:
  material(key,t,tex+'.jpg',sx,sy,kind=(7 if tex=='grass' else 8 if tex in ('city','block') else 0))
 for key,t in [('明窗','516973'),('玻璃','324756'),('灰窗','42505a'),('暗窗','172534'),('廊窗','26343f'),('蓝幕墙','34637a'),('浅玻璃','7095a0'),('车窗','0f2639')]:
  material(key,t,'curtain.jpg',2.2,2.6,.2,.17,1)
 material('国旗','ffffff','flag.png',1,1,.8,0,6)
 material('新海校徽','ffffff','xinhai-emblem.jpg',1,1,.52,.05,10)
 material('校紫','8e1b70')
 material('孔板','a4a19c','screen.png',1.544,1.53,.58,.29,5,True)
 material('灰防晒','778089','rib.jpg',.72,2.8,.55,.24,5)
 for i in range(4):material('展板'+str(i),'ffffff','board'+str(i)+'.jpg')
 for name,tex in [('冠叶','leaves'),('纤叶','willow'),('针叶','cedar'),('野花','flowers'),('绿植','plant')]:
  material(name,'ffffff',tex+'.png',1,1,.9,0,4,True)
 material('球网','f5f0e2','net.png',.72,.72,.88,0,0,True)
 material('铁丝网','335358','net.png',.64,.64,.78,.15,0,True)

def textures():
 from scipy.ndimage import map_coordinates,gaussian_filter
 rng=np.random.default_rng(5830)
 N=512
 y,x=(np.indices((N,N))+.5)/N
 R=rng.uniform
 def noise(i,j=None):
  j=j or i
  a=rng.standard_normal((j,i))
  return map_coordinates(a,[y*j,x*i],order=3,mode='grid-wrap')
 def fb(n=3,l=6,p=.62):return sum(noise(n*2**a)*p**a for a in range(l))
 def write(key,c,v=1):
  a=np.clip(np.array(c)*np.array(v)[...,None],0,255).astype('uint8')
  Image.fromarray(a).save(base/(key+'.jpg'),quality=94,subsampling=0)
 def block(w,h,d=0):
  i=y*h;j=x*w+np.floor(i)%2*d
  return np.minimum(np.abs((i%1)-.5)*-1+.5,(.5-np.abs(j%1-.5))*h/w)/h,(j%w).astype(int),(i%h).astype(int)
 f=fb();s=rng.standard_normal((N,N))
 for id,w,h,t,shift,gap,var,gr,delta in [
  ('brick',12,36,[183,91,66],.5,.002,.098,[168,128,109],.28),('clay',8,18,[181,82,59],.5,.0015,.06,[130,72,57],.25),
  ('tile',12,24,[235,233,222],0,.0009,.009,[181,178,169],.16),
  ('paving',8,12,[207,200,187],0,.0015,.04,[108,107,102],.10),
  ('stone',8,8,[210,200,184],.5,.0015,.05,[112,107,103],.11),
  ('roof',6,6,[227,225,218],0,.002,.05,[122,120,111],.07)]:
  dis,ix,iy=block(w,h,shift)
  vals=1+rng.standard_normal((h,w))[iy,ix]*var+fb(4)*.017+s*.044
  col=np.array(t)*vals[...,None];col[:,:,1:]+=rng.standard_normal((h,w,2))[iy,ix]*var*57
  mask=np.clip(.5+(dis-gap+s*.00023)*490,0,1)[...,None]
  c=col*mask+np.array(gr)*(1+s*.075)[...,None]*(1-mask)
  write(id,c,1-delta*.6*np.exp(-dis*260))
 write('granite',[243,242,240],.968+.09*s+.03*noise(196)+.015*f)
 write('marble',[250,250,248],.971+.019*f+.02*s-.056*np.exp(-np.abs(noise(5)+f*.3)*9))
 write('road',[88,91,91],1+f*.045+.05*noise(48)+.14*s+.05*(s>1.4))
 write('rock',[236,230,222],.98+.08*f+.075*fb(12,5,.79)+.07*s)
 write('rubber',[244,244,242],.972+.03*f+.082*s)
 write('rib',[246,245,241],.975-.15*np.exp(-np.abs((x*16)%1-.5)*35)+.02*s+.024*f)
 write('grass',[112,140,70],1+.075*f+.038*noise(32)+.09*noise(64,120)+.155*s)
 write('bush',[229,239,203],.89+.17*noise(28,39)+.09*noise(82,128)+.09*f+.14*s)
 write('terrain',[240,239,215],.91+.064*fb(4,7,.85)+.1*s)
 write('bark',[238,220,196],.93+.13*noise(42,4)+.05*noise(130,10)+.075*s+.065*f)
 write('wood',[239,226,209],.91+.064*noise(4,45)+.028*noise(8,167)+.033*s+.034*f-.13*np.exp(-abs((y*14)%1-.5)*35))
 write('curtain',[233,237,244],.77+.16*noise(22,2)+.077*noise(39,1)+.03*s+.06*noise(5,2))
 for k in ('block','city'):
  f=(y*6)%1;g=(x*8)%1;ii=np.floor(y*6).astype(int);jj=np.floor(x*8).astype(int)
  a=R(.68,1.19,(6,8))[ii,jj]
  w=(f>.2)&(f<.83)&(g>.12)&(g<.88) if k=='block' else (f>.09)&(f<.88)&(g>.04)&(g<.97)
  w=w&(abs(g-.55)>.02)
  col=np.where(w[:,:,None],np.array([99,121,133])*a[:,:,None],np.array([235,234,228]))
  write(k,col,.99-.1*(f<.084)+s*.018)
 im=Image.new('RGBA',(128,128),(255,255,255,0));dr=ImageDraw.Draw(im)
 for i in range(8):
  dr.line((16*i,0,16*i,128),fill='white',width=2);dr.line((0,16*i,128,16*i),fill='white',width=2)
 im.save(base/'net.png')
def insignia():
 def star(draw,x,y,r,a,color):
  draw.polygon([(x+cos(a+t*pi/5)*r*(1 if t%2==0 else .382),y+sin(a+t*pi/5)*r*(1 if t%2==0 else .382)) for t in range(10)],fill=color)
 im=Image.new('RGB',(1200,800),(233,23,31));dr=ImageDraw.Draw(im)
 star(dr,200,200,120,-pi/2,'#ffde00')
 for i,j in [(10,2),(12,4),(12,7),(10,9)]:star(dr,i*40,j*40,40,atan2(5-j,5-i),'#ffde00')
 im.resize((768,512),Image.Resampling.LANCZOS).save(base/'flag.png')
if __name__=='__main__':textures();insignia()
