"""Campus signs, typography and the fitted shield face."""
from geometry import *
from PIL import Image,ImageDraw,ImageFont
from letters import findfont

def font(f,n):
 path,index=findfont(f)
 return ImageFont.truetype(path,n,index=index)
def badge(x,y,z,w,depth=.10,r=0):
 # The original unmodified purple-and-white emblem is mapped onto a solid
 # shield, following the curved outer stroke at the original 640px scale.
 def curve(a,b,c,d,n=16):
  return [tuple((1-t)**3*a[k]+3*(1-t)**2*t*b[k]+3*(1-t)*t*t*c[k]+t**3*d[k] for k in [0,1]) for t in lin(0,1,n)[:-1]]
 pts=curve((94,118),(262,33),(382,33),(553,118),40)
 # upper curve has its summit at pixel 54
 pts+=curve((553,118),(552,186),(551,268),(550,354),6)
 pts+=curve((550,354),(545,491),(455,584),(324,628),28)
 pts+=curve((324,628),(184,584),(106,485),(98,354),28)
 pts+=curve((98,354),(97,275),(96,185),(94,118),6)
 with frame(x,y,z,r):
  def ring3(d,sc):return [((u-323.5)*w*sc/464,d,(341-v)*w*sc/464) for u,v in pts]
  face0=ring3(0,1.);rim=ring3(.012*w,1.016);rear=ring3(depth,1.016)
  uv=[(u/640,v/640) for u,v in pts]
  idx=[j for i in range(1,len(pts)-1) for j in (0,i+1,i)]
  face(face0,'新海校徽',uv=uv,idx=idx,ns=[(0,-1,0)]*len(pts))
  face(rear,'校紫',idx=idx[::-1],ns=[(0,1,0)]*len(pts))
  for i in range(len(pts)):
   quad(face0[i-1],face0[i],rim[i],rim[i-1],'校紫')
   quad(rim[i-1],rim[i],rear[i],rear[i-1],'深铝')
def grille():
 im=Image.new('RGBA',(512,512),(247,247,247,0));dr=ImageDraw.Draw(im)
 for i in range(16):
  dr.line((32*i+1,0,32*i+1,511),fill=(234,236,237,255),width=9)
  dr.line((0,32*i+1,511,32*i+1),fill=(219,221,225,255),width=9)
 im.save(base/'screen.png')
def signage():
 for i,s in enumerate(('南京理工大学','南京大学','东南大学','河海大学')):
  im=Image.new('RGB',(512,720),'#f7f6ec');dr=ImageDraw.Draw(im)
  c=['#482968','#533266','#2b5b71','#143474'][i]
  dr.rectangle((0,0,511,74),c);dr.rectangle((0,0,110,719),c)
  dr.text((308,39),'高 校 风 采',fill='white',font=font('bold',30),anchor='mm')
  for j,ch in enumerate(s):dr.text((57,116+j*55),ch,fill='white',font=font('brush',50),anchor='mm')
  for j in range(4):
   y=107+j*146
   dr.rounded_rectangle((128,y,279,y+22),10,c)
   for k in range(5):
    width=303 if k<4 else 184
    for z in range(width//14):
     dr.rectangle((129+z*15,y+35+18*k,142+z*15,y+42+18*k),('#838896' if (z+k)%4 else '#b2b3b7'))
   if j==2:
    dr.rectangle((287,y-16,495,y+123),'#a8c2db')
    for k in range(6):
     x=291+k*34;u=abs(k-2)
     dr.rectangle((x,y+5+15*u,x+29,y+113),('#c9bdae' if k%2 else '#bf876b'))
     for e in range(2):dr.rectangle((x+3,y+51+e*28,x+26,y+66+e*28),c)
  dr.rectangle((0,694,511,719),c)
  im.save(base/('board'+str(i)+'.jpg'),quality=94)
if __name__=='__main__':grille();signage()

def bronze_badge(x,y,z,w,depth=.21):
 # Build a solid casting from contour coordinates, without projecting a decal.
 # Use the dark strokes of the reference as the outline of each raised face.
 from skimage.measure import find_contours
 from shapely import affinity
 img=np.asarray(Image.open(base/'xinhai-emblem.jpg'))
 lines=find_contours(img[:,:,1],176.)
 g=[]
 for a in lines:
  if np.min(a[:,1])<83:continue
  loop=Polygon([(u-323.5,341-v) for v,u in a]).buffer(0)
  if loop.area>1.1:g.append(loop.simplify(.274,preserve_topology=True))
 g.sort(key=lambda a:-a.area)
 assert len(g)>35 and g[0].area>150000
 # Use controlled insets for the hammered field and polished rim.
 k=w/464.
 scale=lambda q:affinity.scale(q,k,k,origin=(0,0))
 contour=scale(g[0])
 mark=g[0]
 for poly in g[1:]:mark=mark.symmetric_difference(poly)
 strokes=scale(mark).buffer(0)
 material('顺成楼 · 铜金','da9f60',rough=.294,metal=.783,kind=18)
 material('顺成楼 · 暗铜','68545a',rough=.501,metal=.663,kind=18)
 material('顺成楼 · 鎏金边','efb867',rough=.25,metal=.816,kind=18)
 material('顺成楼 · 铜侧','3f2d32',rough=.454,metal=.53,kind=18)
 def relief(shape,yp,yq,m,edge,closed=False):
  for poly in polys(shape):
   pts,idx,border=tri(poly)
   if not idx:continue
   face([(u,yp,v) for u,v in pts],m,ns=[(0,-1,0)]*len(pts),idx=idx)
   if closed:face([(u,yq,v) for u,v in pts],edge,ns=[(0,1,0)]*len(pts),idx=idx[::-1])
   for loop in border:
    for i,(a,b) in enumerate(loop):
     c,d=loop[i-1];quad((c,yp,d),(c,yq,d),(a,yq,b),(a,yp,b),edge)
 with frame(x,y,z):
  # Satin light-brass band and darker relief lettering. The emblem in
  # the centre reverses the metal and patina of the outer band.
  field=scale(g[2])
  relief(contour.buffer(.022),.013,depth,'顺成楼 · 铜金','顺成楼 · 铜侧',True)
  relief(strokes.difference(field.buffer(.002)),-.026,.016,'顺成楼 · 暗铜','顺成楼 · 铜侧')
  relief(field,-.012,.023,'顺成楼 · 暗铜','顺成楼 · 铜侧')
  relief(field.difference(strokes),-.057,-.009,'顺成楼 · 鎏金边','顺成楼 · 铜侧')
  relief(contour.buffer(.011).difference(contour.buffer(-.014)),-.045,.016,'顺成楼 · 铜侧','顺成楼 · 暗铜')
  relief(contour.buffer(-.088).difference(contour.buffer(-.099)),-.018,.015,'顺成楼 · 鎏金边','顺成楼 · 铜金')
  for u in (-1.,1.):
   for v in (-.51,.51):
    post((u,depth-.022,v),(u,depth+.211,v),.06,'钢',10)
