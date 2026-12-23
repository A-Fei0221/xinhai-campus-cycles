"""Schools signs, converted into extruded outlines for the architecture.
The school's published calligraphy uses two rows. The 3D letters are separate
outlines to permit either a horizontal plate or a vertical gate inscription.
"""
from geometry import *
from letters import shape

@functools.lru_cache(None)
def contours():
 return json.loads((base/'campus-letters.json').read_text('utf-8'))
@functools.lru_cache(None)
def drawn(ch):
 glyph=contours().get(ch)
 if not glyph:return shape(ch,'brush')
 polys2=[Polygon(ext,holes) for ext,holes in glyph]
 return [tri(p) for poly in polys2 for p in polys(poly.buffer(0))],0.,0.
def letter(ch,x,y,z,h,d,mat='金字',side='古铜',sx=1.):
 for a,t,rings in drawn(ch)[0]:
  def pt(u,v):return x+u*h*sx,y-d,z+v*h
  face([pt(*v) for v in a],mat,ns=[(0,-1,0)]*len(a),idx=t)
  for loop in rings:
   for j,p in enumerate(loop):
    q=pt(*loop[j-1]);r=pt(*p)
    quad(q,offset(q,0,d+.004),offset(r,0,d+.004),r,side,.78)
def title(x,y,z,h,spacing,vertical=False,depth=.02):
 for j,c in enumerate('江苏省新海高级中学'):
  u=(j-4)*spacing
  letter(c,x+(0 if vertical else u),y,z+(-u if vertical else 0),h,depth)
def smallscript(x,y,z,h=.095):
 for i,c in enumerate('何振梁题'):
  letter(c,x,y,z+(1.5-i)*h*1.37,h,.012)
def build_letters():
 # Trace only the ink paths into 2D polygonal construction curves. Crops and
 # photographs are never copied into the finished sign material.
 from skimage.measure import find_contours
 from PIL import Image
 from scipy.ndimage import gaussian_filter
 from shapely.affinity import translate,scale
 raw=np.asarray(Image.open(root/'refs/bk20.jpg').convert('L'),dtype=float)
 gs={}
 for name,x0,x1,y0,y1,h in [('江苏省', [72,131,200],[130,199,271],32,106,64.),('新海高级中学',[19,84,148,212,287,343],[83,146,207,283,338,399],109,196,64.),('何振梁题',[238,274,304,347],[274,304,341,397],199,243,31.)]:
  for i,c in enumerate(name):
   a=np.pad(raw[y0:y1,x0[i]:x1[i]],3,constant_values=255)
   strokes=find_contours(gaussian_filter(a,.41),151)
   p=Polygon()
   for path in strokes:
    oil=Polygon([(x,-y) for y,x in path]).buffer(0)
    if oil.area>1.02:p=p.symmetric_difference(oil)
   p=p.simplify(.237)
   ax,ay,bx,by=p.bounds
   p=scale(translate(p,-.5*(ax+bx),-.5*(ay+by)),1/h,1/h,origin=(0,0))
   gs[c]=[ [q[0],q[1:]] for g in polys(p) for q in [outlines(g)] ]
 (base/'campus-letters.json').write_text(json.dumps(gs,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
if __name__=='__main__':build_letters()
