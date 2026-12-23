"""Metre-scale construction tools for the Xinhai campus.
x points to the right when standing at the north gate, d towards the south,
z up. Every primitive is built into an editable part before scene assembly.
"""
from math import sin,cos,tau,pi,sqrt,atan2,hypot,floor,ceil,radians,exp,acos
from array import array
import os, random, functools, json, struct, pathlib, shutil, time
from contextlib import contextmanager
import numpy as np
from shapely.geometry import Polygon,MultiPolygon,Point,LineString,box as rect
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
from shapely import make_valid
import mapbox_earcut as earcut
from pathlib import Path

root=Path(__file__).resolve().parents[1]
base=root/'assets'
build=root/'build'
for p in (base,build):p.mkdir(exist_ok=True)
prng=random.Random(193058)
U=prng.uniform
pick=prng.choice
D=pi/180
def mix(a,b,t):return a+(b-a)*t
def lin(a,b,n):return [a+(b-a)*(i/n) for i in range(n+1)]
def V(a,b):return (b[0]-a[0],b[1]-a[1],b[2]-a[2])
def length(a):return sqrt(a[0]*a[0]+a[1]*a[1]+a[2]*a[2])
def unit(a):
 d=length(a) or 1.
 return (a[0]/d,a[1]/d,a[2]/d)
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def pair(a,b,t):return (mix(a[0],b[0],t),mix(a[1],b[1],t),mix(a[2],b[2],t))
def offset(p,x=0,y=0,z=0):return p[0]+x,p[1]+y,p[2]+z
def circle(x,y,r,n=64,a=0.,b=tau,ry=None):
 if ry==None:ry=r
 return [(x+r*cos(t),y+ry*sin(t)) for t in lin(a,b,n)]
def roundrect(x,y,w,d,r=0):
 if r<.001:return rect(x-w/2,y-d/2,x+w/2,y+d/2)
 r=min(r,min(w,d)*.499)
 return rect(x-w/2+r,y-d/2+r,x+w/2-r,y+d/2-r).buffer(r,quad_segs=6)
def sector(x,y,ri,ro,a,b,n=36):
 pts=circle(x,y,ro,n,a,b)
 pts+=circle(x,y,ri,n,b,a) if ri>0 else [(x,y)]
 return Polygon(pts)
def cpoly(x,y,r,n=64):
 return Polygon(circle(x,y,r,n)[:-1])
def polys(obj):
 if obj.is_empty:return
 if isinstance(obj,Polygon):
  if obj.area>1e-9:yield orient(obj,sign=1.0)
 elif hasattr(obj,'geoms'):
  for g in obj.geoms:yield from polys(g)
def outlines(poly):
 return [list(p.coords)[:-1] for p in [poly.exterior,*poly.interiors]]
def tri(poly):
 loops=outlines(poly)
 pts=np.asarray([q for l in loops for q in l],dtype=np.float64)
 ids=earcut.triangulate_float64(pts,np.cumsum([len(l) for l in loops],dtype=np.uint32)).tolist()
 return pts.tolist(),ids,loops

class Bucket:
 __slots__=('p','n','uv','col','faces')
 def __init__(self):
  self.p=array('f');self.n=array('f');self.uv=array('f');self.col=array('f');self.faces=array('I')
 def data(self,pts,ns,uvs,indices,tint):
  k=len(self.p)//3
  self.p.extend(x for p in pts for x in p)
  self.n.extend(x for p in ns for x in p)
  self.uv.extend(x for p in uvs for x in p)
  if isinstance(tint,(int,float)): self.col.extend([tint,tint,tint]*len(pts))
  elif isinstance(tint[0],(tuple,list,np.ndarray)):self.col.extend(x for c in tint for x in c)
  else:self.col.extend(list(tint)*len(pts))
  self.faces.extend(k+i for i in indices)
def rgba(s):
 if isinstance(s,str):return tuple(int(s[i:i+2],16)/255. for i in (0,2,4))
 return tuple(s)
def linear(s):return tuple(v/12.92 if v<.04045 else ((v+.055)/1.055)**2.4 for v in rgba(s))
M={}
def material(key,color,texture='',sx=1.,sy=None,rough=.81,metal=0,kind=0,mask=False):
 M[key]=dict(color=linear(color),tex=texture,sx=sx,sy=sy or sx,rough=rough,metal=metal,kind=kind,mask=mask)
 return key
lights=[]
def luminaire(x,y,z,radius=5.6,intensity=.8,glow=1.,tone=0):
 lights.append([*world(x,y,z),radius,intensity,glow,tone])
parts={}
nodes=[]
meta={}
_cur=None
_xf=(0.,0.,0.,1.,0.)
@contextmanager
def frame(x=0,y=0,z=0,r=0):
 global _xf
 old=_xf
 ox,oy,oz,c,s=old
 a,b=cos(r),sin(r)
 _xf=(ox+x*c-y*s,oy+x*s+y*c,oz+z,c*a-s*b,s*a+c*b)
 try:yield
 finally:_xf=old
def world(x,y,z=0):
 ox,oy,oz,c,s=_xf
 return (ox+x*c-y*s,oy+x*s+y*c,oz+z)
def trans(p):
 ox,oy,oz,c,s=_xf
 return [(ox+x*c-y*s,oy+x*s+y*c,oz+z) for x,y,z in p]
def rotate(p):
 c,s=_xf[3:]
 return [(x*c-y*s,x*s+y*c,z) for x,y,z in p]
def place(id,x=0,y=0,z=0,r=0,scale=1,tint=1,group=None,name=None):
 ox,oy,oz=world(x,y,z)
 if isinstance(scale,(float,int)):scale=(scale,)*3
 if isinstance(tint,(float,int)):tint=(tint,)*3
 nodes.append(dict(id=id,name=name or id,group=group or meta[id]['group'],p=(ox,oy,oz),r=r+atan2(_xf[4],_xf[3]),s=scale,c=tint))
def part(group,key,template=False,tag=''):
 global _cur
 if key not in parts:
  parts[key]={}
  meta[key]=dict(group=group,tag=tag)
  if not template:nodes.append(dict(id=key,name=key,group=group,p=(0,0,0),r=0.,s=(1.,1.,1.),c=(1.,1.,1.)))
 _cur=parts[key]
@contextmanager
def subpart(group,key,template=False,tag=''):
 global _cur
 old=_cur;part(group,key,template,tag)
 try:yield
 finally:_cur=old
def bucket(m):
 if m not in _cur:
  if m not in M:raise KeyError('undefined material '+m)
  _cur[m]=Bucket()
 return _cur[m]
Q=(0,1,2,0,2,3)
T=(0,1,2)
def face(p,m,uv=None,tint=1,ns=None,idx=None,local=False):
 if m is None:return
 mat=M[m];n=len(p)
 if ns==None:
  nn=unit(cross(V(p[0],p[1]),V(p[0],p[-1])))
  if nn==(0.,0.,0.):return
  ns=[nn]*n
 if uv==None:
  a,b,c=ns[0]
  ax,ay=1/mat['sx'],1/mat['sy']
  if abs(c)>.73: uv=[(x*ax,y*ay) for x,y,z in p]
  elif abs(a)>abs(b):uv=[(y*ax*(1 if a>0 else -1),-z*ay) for x,y,z in p]
  else:uv=[(x*ax*(1 if b<0 else -1),-z*ay) for x,y,z in p]
 if not local:p,ns=trans(p),rotate(ns)
 bucket(m).data(p,ns,uv,idx if idx!=None else (Q if n==4 else T),tint)
def quad(a,b,c,d,m,tint=1,uv=None,ns=None):face((a,b,c,d),m,uv=uv,tint=tint,ns=ns)
def plane(x,y,z,w,d,m,tint=1,r=0):
 if r:
  with frame(x,y,z,r):return plane(0,0,0,w,d,m,tint)
 u=x-w*.5;v=x+w*.5;l=y-d*.5;h=y+d*.5
 quad((u,l,z),(v,l,z),(v,h,z),(u,h,z),m,tint)
def panel(x,y,z,w,h,m,tint=1,r=0,full=False):
 if r:
  with frame(x,y,z,r):return panel(0,0,0,w,h,m,tint,full=full)
 quad((x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h),m,tint,[(0,1),(1,1),(1,0),(0,0)] if full else None)
def box(x,y,z,w,d,h,m,tint=1,r=0,faces=63):
 if r:
  with frame(x,y,z,r):return box(0,0,0,w,d,h,m,tint,faces=faces)
 if min(w,d,h)<1e-5:return
 a=x-w*.5;b=x+w*.5;c=y-d*.5;e=y+d*.5;f=z+h
 p0,p1,p2,p3=(a,c,z),(b,c,z),(b,e,z),(a,e,z)
 p4,p5,p6,p7=(a,c,f),(b,c,f),(b,e,f),(a,e,f)
 if faces&1:quad(p0,p1,p5,p4,m,tint)
 if faces&2:quad(p1,p2,p6,p5,m,tint)
 if faces&4:quad(p2,p3,p7,p6,m,tint)
 if faces&8:quad(p3,p0,p4,p7,m,tint)
 if faces&16:quad(p4,p5,p6,p7,m,tint)
 if faces&32:quad(p3,p2,p1,p0,m,tint)
def beam(p,q,w,m,depth=None,tint=1,endcaps=True):
 a=unit(V(p,q));b=unit(cross(a,(0,0,1) if abs(a[2])<.999 else (0,1,0)));c=cross(a,b)
 def pt(p,u,v):return tuple(p[i]+b[i]*u*w*.5+c[i]*v*(depth or w)*.5 for i in range(3))
 ps=[pt(p,u,v) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 qs=[pt(q,u,v) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 for j in range(4):quad(ps[j-1],ps[j],qs[j],qs[j-1],m,tint)
 if endcaps:
  face(ps[::-1],m,tint=tint);face(qs,m,tint=tint)
def post(p,q,r,m,n=8,r2=None,tint=1,caps=True,phase=0):
 if r2==None:r2=r
 a=unit(V(p,q));b=unit(cross(a,(0,0,1) if abs(a[2])<.999 else (0,-1,0)));c=cross(a,b)
 nn=[tuple(b[i]*cos(t)+c[i]*sin(t) for i in range(3)) for t in lin(phase,phase+tau,n)]
 l=length(V(p,q));ps=[];qs=[];ns=[]
 for v in nn:
  ps.append(tuple(p[j]+v[j]*r for j in range(3)))
  qs.append(tuple(q[j]+v[j]*r2 for j in range(3)))
  ns.append(unit(tuple(v[j]*l+a[j]*(r-r2) for j in range(3))))
 uv=[(i*r*tau/n/M[m]['sx'],0.) for i in range(n+1)]+[(i*r*tau/n/M[m]['sx'],-l/M[m]['sy']) for i in range(n+1)]
 idx=[k for i in range(n) for k in (i,i+1,i+2+n,i,i+2+n,i+1+n)]
 face(ps+qs,m,tint=tint,uv=uv,ns=ns+ns,idx=idx)
 if caps:
  ids=[k for j in range(2,n) for k in (0,j-1,j)]
  if r2>1e-4:face(qs[:-1],m,idx=ids,tint=tint)
  face(ps[:n][::-1],m,idx=ids,tint=tint)
def cyl(x,y,z,r,h,m,n=24,r2=None,tint=1,caps=True,phase=0):
 post((x,y,z),(x,y,z+h),r,m,n,r2,tint,caps,phase)
def orb(x,y,z,rx,ry,rz,m,n=10,k=6,tint=1,low=-pi*.5,high=pi*.5,noise=0):
 ps=[];ns=[];uv=[];idx=[]
 for i,a in enumerate(lin(low,high,k)):
  for j,b in enumerate(lin(0,tau,n)):
   u,v,h=cos(a)*cos(b),cos(a)*sin(b),sin(a)
   q=1+noise*(.55*sin(3*b+z)*cos(a*4)+.45*sin(x+a*6)*sin(5*b)*cos(a))
   ps.append((x+rx*u*q,y+ry*v*q,z+rz*h*q));ns.append(unit((u/rx,v/ry,h/rz)))
   uv.append((j/n*tau*rx/M[m]['sx'],-a*rz/M[m]['sy']))
   if i and j:
    l=i*(n+1)+j
    if i!=1 or low>-.49999*pi:idx.extend((l-n-2,l-n-1,l))
    if i!=k or high<.49999*pi:idx.extend((l-n-2,l,l-1))
 face(ps,m,uv,tint,ns,idx)
def slab(shape,z,h,m,top=None,tint=1,bottom=False):
 if not isinstance(shape,(Polygon,MultiPolygon)) and not hasattr(shape,'geoms'):shape=Polygon(shape)
 if not shape.is_valid:shape=make_valid(shape)
 for poly in polys(shape):
  pts,idx,loops=tri(poly)
  if not idx:continue
  face([(x,y,z+h) for x,y in pts],top or m,tint=tint,ns=[(0.,0.,1.)]*len(pts),idx=idx)
  if h<.000001:continue
  for loop in loops:
   for i,(a,b) in enumerate(loop):
    c,d=loop[i-1]
    quad((c,d,z),(a,b,z),(a,b,z+h),(c,d,z+h),m,tint)
  if bottom:face([(x,y,z) for x,y in pts],m,tint=tint,ns=[(0.,0.,-1.)]*len(pts),idx=idx[::-1])
def ring(x,y,z,ri,ro,m,a=0,b=tau,n=64,h=0,tint=1):
 p=circle(x,y,ri,n,a,b);q=circle(x,y,ro,n,a,b)
 for j in range(n):
  v,w=p[j];s,t=q[j];c,d=q[j+1];i,l=p[j+1]
  quad((v,w,z+h),(s,t,z+h),(c,d,z+h),(i,l,z+h),m,tint)
  if h:
   quad((s,t,z),(c,d,z),(c,d,z+h),(s,t,z+h),m,tint)
   quad((i,l,z),(v,w,z),(v,w,z+h),(i,l,z+h),m,tint)
 if h and abs(b-a-tau)>.001:
  for v,w in [(p[0],q[0]),(q[-1],p[-1])]:
   quad((*v,z),(*w,z),(*w,z+h),(*v,z+h),m,tint)
def strip(ps,z,w,m,h=0,tint=1):
 for a,b in zip(ps,ps[1:]):
  dx=b[0]-a[0];dy=b[1]-a[1];l=hypot(dx,dy)
  if l<.0001:continue
  with frame(a[0]+dx*.5,a[1]+dy*.5,z,atan2(dy,dx)):
   if h:box(0,0,0,l+.006,w,h,m,tint,faces=31)
   else:plane(0,0,0,l+.002,w,m,tint)
def profile(xs,m,tint=1):
 for a,b,c,d in xs:box(a,b,0,c,d,1,m,tint)
