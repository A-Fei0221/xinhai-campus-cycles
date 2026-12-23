from geometry import *
import subprocess
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen

@functools.lru_cache(None)
def findfont(f):
 names={'brush':'Xingkai SC:style=Bold','kai':'STKaiti','bold':'Source Han Sans SC:style=Bold','latin':'Times New Roman'}
 # An open-source Kai / Noto CJK font can be selected on other platforms.
 alt=os.environ.get('XH_FONT_'+f.upper(),'')
 if alt:return alt,0
 file,idx=subprocess.check_output(['fc-match','-f','%{file}|%{index}',names[f]],text=True).split('|')
 return file,int(idx or 0)

class Curves(BasePen):
 def __init__(self,gs,em):
  super().__init__(gs);self.em=em;self.rings=[];self.pts=[]
 def _moveTo(self,p):self.pts=[p]
 def _lineTo(self,p):self.pts.append(p)
 def _qCurveToOne(self,m,e):
  a=self.pts[-1]
  for t in (.25,.5,.75,1):self.pts.append(tuple(a[i]*(1-t)**2+m[i]*2*(1-t)*t+e[i]*t*t for i in range(2)))
 def _curveToOne(self,b,c,d):
  a=self.pts[-1]
  for t in (.2,.4,.6,.8,1.):self.pts.append(tuple(a[i]*(1-t)**3+b[i]*3*t*(1-t)**2+c[i]*3*t*t*(1-t)+d[i]*t**3 for i in range(2)))
 def _closePath(self):
  if len(self.pts)>2:self.rings.append(Polygon([(a/self.em,b/self.em) for a,b in self.pts]).buffer(0))
  self.pts=[]
 def _endPath(self):self._closePath()

@functools.lru_cache(None)
def fontset(f):
 path,idx=findfont(f)
 font=TTFont(path,fontNumber=idx,lazy=True)
 return font.getGlyphSet(),font.getBestCmap(),font['head'].unitsPerEm

@functools.lru_cache(None)
def shape(ch,f):
 gs,cmap,em=fontset(f)
 glyph=gs[cmap[ord(ch)]]
 pen=Curves(gs,em);glyph.draw(pen)
 out=Polygon()
 for ring in pen.rings:out=out.symmetric_difference(ring)
 out=out.simplify(.003,preserve_topology=True)
 a,b,c,d=out.bounds
 return [tri(g) for g in polys(out)],(a+c)/2,(b+d)/2
def text3(s,x,y,z,h,m='金字',f='brush',step=1.07,depth=.034,vertical=False,r=0,shadow=None):
 if r:
  with frame(x,y,z,r):return text3(s,0,0,0,h,m,f,step,depth,vertical,shadow=shadow)
 for i,ch in enumerate(s):
  if ch==' ':continue
  parts2,mx,my=shape(ch,f)
  x0=x-mx*h+(0 if vertical else (i-(len(s)-1)*.5)*step*h)
  z0=z-my*h+(((len(s)-1)*.5-i)*step*h if vertical else 0)
  for pts,ids,loops in parts2:
   if not ids:continue
   p=[(x0+u*h,y-depth,z0+v*h) for u,v in pts]
   face(p,m,ns=[(0,-1,0)]*len(p),idx=ids)
   if depth<=.001:continue
   for l in loops:
    for j,(u,v) in enumerate(l):
     a,b=l[j-1]
     aa=(x0+a*h,y-depth,z0+b*h);bb=(x0+u*h,y-depth,z0+v*h)
     quad(aa,offset(aa,0,depth),offset(bb,0,depth),bb,shadow or m,.68)
