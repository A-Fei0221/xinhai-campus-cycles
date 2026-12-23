"""Brush-written, incised limestone. Each patch is clipped against the actual
triangle surface, not a vertical plane or a smoothed depth approximation."""
from geometry import *
from shapely import affinity
import shapely
from scipy.interpolate import PchipInterpolator
# Digitised gesture paths on a 100 by 100 em. A node is x, down, brush width.
# The last sweep of Jian and the descending stroke in Xing are conspicuously long.
strokes={
 '行':[
 [(44,2,1),(43,6,9),(37,13,11),(27,20,7),(12,29,.4)],
 [(40,21,1),(36,27,12),(27,32,14),(12,39,9),(3,42,.4)],
 [(27,34,10),(26,44,10),(25,56,10),(24,66,.9)],
 [(46,18,.5),(51,18,7),(66,15,6),(80,14,5),(88,15,.3)],
 [(33,34,.6),(42,33,8),(62,29,8),(81,27,5.4),(96,28,1)],
 [(62,29,4),(62,35,10),(60,50,6),(59,71,4.8),(60,91,4),(60,100,.2)]],
 '健':[
 [(22,3,.5),(22,12,6),(17,28,9),(7,44,.4)],
 [(14,26,4),(14,42,8),(13,64,6),(14,84,.4)],
 [(20,24,1),(30,18,6),(32,20,8),(25,40,5),(22,46,2)],
 [(21,46,2),(32,39,5),(34,42,5),(29,61,4),(18,83,.2)],
 [(36,15,.6),(51,12,6),(63,10,10),(61,22,10),(59,33,8)],
 [(32,29,.6),(45,24,6),(58,21,9),(76,18,.4)],
 [(37,39,.4),(49,33,6),(62,32,6),(67,32,.2)],
 [(36,50,.4),(43,45,6),(66,41,.4)],
 [(31,61,.3),(46,55,7),(61,48,.5)],
 [(47,2,.5),(50,9,10),(50,24,12),(48,47,7),(41,65,4),(34,71,.4)],
 [(18,57,.2),(29,62,6),(45,74,8.3),(67,88,8.8),(84,92,7),(99,97,.5)]],
 '普':[
 [(36,17,.3),(41,23,7),(40,30,.4)],
 [(78,3,2),(72,6,11),(66,15,10),(51,32,4),(45,37,.2)],
 [(24,42,.4),(34,39,7),(48,33,8),(71,27,5),(83,26,2)],
 [(43,37,6),(44,49,7),(43,61,5)],[(56,32,4),(56,41,8),(56,55,6)],
 [(27,51,.4),(35,53,6),(40,57,1)],[(72,39,.3),(70,43,7),(60,50,1)],
 [(4,79,.3),(13,73,4),(30,66,6),(50,60,6),(81,53,7),(97,54,.4)],
 [(42,67,1),(45,70,6),(44,96,4),(43,99,.1)],
 [(45,70,.3),(57,67,5),(68,67,6),(70,69,7),(70,95,6),(67,99,4)],
 [(44,84,.3),(52,81,5),(64,79,2)],[(43,96,.3),(53,93,5),(68,95,5)]],
 '爱':[
 [(68,2,.2),(64,7,9),(53,12,6),(33,19,4),(19,21,.3)],
 [(23,23,.3),(27,28,7),(30,34,.4)],[(38,20,.4),(43,24,8),(44,31,.4)],
 [(76,15,.3),(73,20,9),(55,33,2),(51,34,.3)],
 [(13,34,.3),(14,39,7),(10,50,.5)],
 [(13,39,2),(37,36,6),(65,32,6),(82,30,7),(88,32,8),(76,45,1)],
 [(18,54,.5),(29,51,5),(46,48,8),(77,46,1)],
 [(46,38,4),(42,48,10),(34,64,7),(20,80,4),(6,86,.4)],
 [(37,63,1),(60,58,6),(67,60,7),(55,78,7),(40,90,4),(24,97,.4)],
 [(34,66,.4),(45,73,6),(67,86,9),(86,90,7),(98,93,.3)]]}
def ink(ch,cx,cz,w,h):
 return brush_shape(strokes[ch],cx,cz,w,h)

def brush_shape(paths,cx,cz,w,h):
 shapes=[]
 for points in paths:
  a=np.asarray(points)
  t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(a[:,:2],axis=0),axis=1))]
  row=PchipInterpolator(t,a)(np.linspace(0,t[-1],max(8,int(t[-1]/2))))
  ends=[Point(x,-z).buffer(r*.5,quad_segs=4) for x,z,r in row]
  shapes.extend(unary_union([p,q]).convex_hull for p,q in zip(ends,ends[1:]))
 p=unary_union(shapes).buffer(.29).buffer(-.29).simplify(.275)
 x0,z0,x1,z1=p.bounds
 p=affinity.translate(p,-.5*(x0+x1),-.5*(z0+z1))
 return affinity.translate(affinity.scale(p,w/(x1-x0),h/(z1-z0),origin=(0,0)),cx,cz)

def inscribe(pts,idx,norm,shades,uv,material0,paint,spec):
 pattern=unary_union([ink(*g) for g in spec])
 rim=pattern.buffer(-.0075,quad_segs=2).simplify(.00061)
 pos=pts[idx]
 fn=np.cross(pos[:,1]-pos[:,0],pos[:,2]-pos[:,0])
 x0,z0,x1,z1=pattern.bounds
 lo=pos.min(axis=1);hi=pos.max(axis=1)
 mask=(lo[:,0]<x1)&(hi[:,0]>x0)&(lo[:,2]<z1)&(hi[:,2]>z0)&(fn[:,1]<-1.e-8)&(lo[:,1]<-.258)
 candidates=np.flatnonzero(mask)
 shapes=shapely.polygons(pos[candidates][:,:,[0,2]])
 touched=shapely.intersects(pattern,shapes)
 cuts=candidates[touched]
 shapes=shapes[touched]
 retained=np.ones(len(idx),dtype=bool);retained[cuts]=False
 uv=np.asarray(uv)
 face(pts.tolist(),material0,uv=uv.tolist(),ns=norm.tolist(),idx=idx[retained].flatten().tolist(),tint=np.repeat(shades[:,None],3,axis=1).tolist())
 # Subdivide only the impacted triangles. The barycentric lift uses identical
 # intersections for the stone, bevel and ink, including steeply sloping faces.
 area=0
 for i,p in zip(cuts,shapes):
  ids=idx[i];a=pts[ids].astype(float)
  P=np.linalg.inv(np.c_[a[:,[0,2]],np.ones(3)])
  overlap=p.intersection(pattern);area+=overlap.area
  for region,band in [(p.difference(pattern),0),(overlap.difference(rim),1),(overlap.intersection(rim),2)]:
   for poly in polys(region):
    q,indices,_=tri(poly)
    if not indices:continue
    w=np.c_[q,np.ones(len(q))]@P
    points=w@a
    normal=w@norm[ids]
    normal/=np.maximum(1e-9,np.linalg.norm(normal,axis=1,keepdims=True))
    if band==1:
     depth=np.clip(shapely.distance(shapely.points(q),pattern.boundary)/.0075,0,1)
     points[:,1]+=.011*depth
    elif band==2:points[:,1]+=.011
    tint=np.repeat((w@shades[ids])[:,None],3,axis=1).tolist() if band==0 else (.64 if band==1 else 1.)
    face(points.tolist(),material0 if not band else paint,uv=(w@uv[ids]).tolist(),tint=tint,ns=normal.tolist(),idx=indices)
 print(paint,'contact area',round(area/pattern.area,4),'triangles',len(cuts), flush=True)
 return area/pattern.area

def tablet():
 # Low granite dedication tablet leaning back on the stone's north plinth.
 a=.501;c=cos(a);s=sin(a)
 def v(x,z,off=0):return (x,-2.426+s*z-c*off,.008+c*z+s*off)
 def band(l,h,r,t,m,o=.0):
  quad(v(l,h,o),v(r,h,o),v(r,t,o),v(l,t,o),m)
 for x in (-1.545,1.545):
  face([v(x,0),v(x,.856),(x,-1.547,.748),(x,-1.547,.008)] if x<0 else [(x,-1.547,.008),(x,-1.547,.748),v(x,.856),v(x,0)],'暗红石')
 quad(v(-1.545,.856),v(1.545,.856),(1.545,-1.544,.759),(-1.545,-1.544,.759),'暗红石')
 band(-1.545,0,1.545,.856,'暗红石')
 for x in [-1.514,1.482]:band(x,.021,x+.032,.834,'象牙铝',.003)
 for h in [.018,.812]:band(-1.51,h,1.51,h+.023,'象牙铝',.004)
 engraved(v)
# The low plaque under Xingjian has its own angular, seal-like forms.
# Approximate control points were measured in a rectified 97 by 20 grid.
# In particular Tong sits lower, Dao has a separated three-dot radical and
# Ding has separate feet. Do not substitute the typeface of the gate here.
dedication={
 '同':[
 [(8.61,6.96,.5),(9.91,7.22,1.92),(14,7.07,1.52),(20.75,7.24,1.53),(22.68,6.83,2.02),(23.61,6.46,.2)],
 [(9.44,7.24,1.),(10.69,8.14,1.87),(10.51,11.01,1.25),(10.11,13.47,1.49),(8.84,15.14,1.85),(6.91,15.32,2.04),(6.13,14.84,.15)],
 [(21.43,7.65,1.76),(21.33,9.14,1.66),(21.,12.31,1.43),(21.19,14.45,1.82),(20.84,15.15,.13)],
 [(12.18,9.74,.14),(13.46,9.4,1.11),(17.67,9.49,1.34),(18.43,9.46,.13)],
 [(13.33,11.3,.22),(13.68,11.88,1.11),(13.44,14.32,1.39),(13.11,14.68,.38)],
 [(13.71,11.33,.37),(15,11.31,.95),(17.83,11.31,1.36),(17.58,13.77,1.21),(16.88,14.23,1.27),(13.61,14.24,1.31)]],
 '道':[
 [(31.42,5.11,.17),(32.33,6.03,1.58),(32.44,6.78,1.81),(31.59,7.14,.52)],
 [(31.15,9.61,.04),(31.54,9.85,1.21),(31.98,10.61,.25)],
 [(30.16,14.81,.09),(31.41,14.61,1.83),(32.39,14.12,.84)],
 [(35.28,3.31,.1),(35.71,4.69,1.7),(36.56,5.92,.97)],[(41.14,2.71,.21),(40.99,3.81,1.91),(39.61,5.31,1.51),(38.16,6.37,1.02)],
 [(34.21,7.14,.14),(35.38,6.31,1.66),(38.41,5.82,1.55),(41.55,5.87,1.22),(42.3,5.76,.21)],
 [(38.42,6.48,1.12),(37.91,7.74,1.37),(35.89,9.54,.88)],
 [(35.78,8.83,1.26),(35.73,11.77,1.59),(35.07,14.31,1.51)],
 [(35.86,8.64,.87),(37.62,8.33,1.32),(40.54,8.29,1.36),(40.86,9.61,1.25),(40.38,13.44,1.44),(40.01,14.04,.21)],
 [(35.67,10.37,.42),(37.57,10.06,.98),(40.18,10.13,.75)],[(35.44,12.01,.51),(38.69,11.92,.98),(40.51,12.12,.23)],
 [(34.34,13.89,.35),(36.41,13.59,1.08),(40.03,13.59,.79)],
 [(33.74,14.41,.24),(35.58,14.58,1.63),(39.54,15.31,1.6),(42.16,15.11,1.69),(44.999,14.041,.11)]],
 '鼎':[
 [(58.67,5.48,.44),(59.46,6.29,1.68),(59.61,9.54,1.34)],
 [(58.61,5.34,.26),(60.36,4.87,1.41),(64.46,4.79,1.4),(66.2,5.11,1.11),(65.61,8.76,1.59),(65.24,9.76,.65)],
 [(59.69,6.74,.62),(62.47,6.54,1.09),(65.64,6.63,.91)],
 [(59.61,8.21,.62),(62.3,8.16,1.02),(65.44,8.27,.61)],
 [(59.4,9.71,.41),(62.61,9.65,1.33),(65.42,9.67,1.1)],
 [(56.73,7.86,.11),(57.12,9.66,1.27),(56.98,10.94,1.49),(60.03,10.97,1.26)],
 [(60.66,9.71,1.37),(60.74,13.19,1.29),(60.51,15.51,1.11),(60.14,16.72,.2)],
 [(54.97,12.82,.15),(56.63,12.75,1.42),(60.28,12.61,1.1)],[(57.32,12.83,1.1),(57.26,14.62,1.62),(56.17,16.41,.87),(54.79,17.11,.25)],
 [(63.08,9.57,1.46),(62.84,13.03,1.59),(62.85,16.21,1.28),(62.68,17.17,.33)],
 [(63.12,10.96,1.12),(66.77,10.97,1.21),(67.51,9.37,1.37),(67.48,8.54,.25)],
 [(63.14,12.93,.81),(65.77,12.88,1.21),(67.72,12.82,.21)],
 [(65.39,13.12,1.17),(65.71,14.84,1.63),(66.4,15.73,1.46),(68.58,15.85,.46)]],
 '新':[
 [(79.52,5.48,.14),(80.44,5.7,1.86),(82.34,5.45,1.21),(83.01,5.27,.19)],
 [(77.12,7.98,.21),(78.57,7.79,1.52),(82.83,7.58,1.18),(84.14,7.44,.31)],
 [(78.48,7.79,.69),(79.15,9.16,1.11),(79.14,9.83,.17)],[(82.47,7.74,.63),(82.21,8.63,1.31),(80.99,9.97,.64)],
 [(76.07,10.46,.14),(77.34,10.19,1.54),(80.49,10.26,1.47),(83.49,10.03,.73)],
 [(76.23,12.72,.15),(77.93,12.41,1.37),(82.47,12.32,.75)],
 [(80.14,10.47,1.61),(80.18,13.04,1.1),(80.12,15.29,1.48),(79.03,15.24,.3)],
 [(78.49,12.92,.73),(77.38,14.46,1.31),(75.92,15.13,.19)],[(81.26,13.19,.17),(82.27,13.79,1.11),(82.76,14.62,.3)],
 [(89.2,6.14,.07),(88.61,6.9,1.7),(86.99,7.58,1.43),(84.18,8.073,.27)],
 [(84.71,7.91,.84),(84.78,10.13,1.42),(84.48,12.87,1.41),(82.49,15.74,.13)],
 [(84.88,11.08,.89),(87.11,10.88,1.42),(90.73,10.91,1.19),(91.44,11.28,.06)],
 [(87.78,10.99,1.42),(87.61,14.33,1.3),(87.53,16.37,.5)]]}
def engraved(v):
 for ch,brush in dedication.items():
  stamps=[]
  for points in brush:
   a=np.asarray(points)
   t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(a[:,:2],axis=0),axis=1))]
   row=PchipInterpolator(t,a)(np.linspace(0,t[-1],max(9,int(t[-1]*5))))
   ends=[Point(-1.505+x*.02499,.693-.03286*y).buffer(r*.01347,quad_segs=5) for x,y,r in row]
   stamps.extend(unary_union([a,b]).convex_hull for a,b in zip(ends,ends[1:]))
  g=unary_union(stamps).buffer(.00241).buffer(-.00241).simplify(.00078)
  for region in polys(g):
   p,ind,rings=tri(region)
   face([v(x,z,.0078) for x,z in p],'金字',idx=ind,ns=[(0,-cos(.501),sin(.501))]*len(p))
   for ring in rings:
    for k,a in enumerate(ring):
     b=ring[k-1]
     quad(v(*a,.0078),v(*a,-.001),v(*b,-.001),v(*b,.0078),'古铜')
 # The donors' cohort is documented. Do not invent a particular day or month.
 from letters import shape
 for j,line in enumerate(('新海中学','八八届高中','毕业生敬赠')):
  for k,ch in enumerate(line):
   curves,mx,my=shape(ch,'kai')
   for q,ind,_ in curves:
    face([v(.906+k*.095+(x-mx)*.084,.491-j*.111+(z-my)*.08,.006) for x,z in q],'金字',idx=ind,ns=[(0,-cos(.501),sin(.501))]*len(q))


def creepers(field,step,scale):
 # Vertical runners cling to the first depth crossing in each limestone column.
 # Side shoots and miniature blades grow from the runners. No detached shrubs.
 from scipy.ndimage import map_coordinates
 material('石上细藤','69422d',rough=.9)
 material('薜荔','697339',rough=.87)
 rng=random.Random(412)
 U=rng.uniform
 hit=np.argmax(field<0,axis=1)
 i,j=np.indices(hit.shape)
 h0=field[i,np.maximum(0,hit-1),j]
 h1=field[i,hit,j]
 depth=np.where(hit>0,-2.1+(hit-1+h0/np.maximum(h0-h1,1.e-6))*step,1.)
 paths=[(-1.122,-.628,.045,2.63),(-.813,-1.672,.251,3.142),(-1.373,-1.37,.044,4.391),
        (-.362,-1.042,.086,2.233),(-.729,-1.53,.024,4.251),(-.913,-1.197,.167,4.934),
        (.24,-.052,.067,2.373),(-.211,.211,.089,1.982)]
 for n,(a,b,start,end) in enumerate(paths):
  zs=np.linspace(start,end,int((end-start)/.052))
  xs=a+(b-a)*(zs-start)/(end-start)+.084*np.sin(zs*7.342+n*2.6)+.034*np.sin(zs*17.33+n)
  xs=np.where(zs>2.429,np.minimum(-1.093,xs),xs)
  ys=map_coordinates(depth,[(xs+2.85)/step,(zs/scale+.6)/step],order=1,mode='nearest')
  last=None
  for k,(x,y,z) in enumerate(zip(xs,ys,zs)):
   if y>.18:last=None;continue
   p=(x,y-.009,z)
   if last and length(V(last,p))<.304:
    post(last,p,.008,'石上细藤',5,.006,caps=False)
    if rng.random()<(.79 if x<-1.22 or z<1.289 else .31):
     lateral=U(-.144,.118)
     tip=(x+lateral,y-U(.025,.082),z+U(-.096,.113))
     post(p,tip,.004,'石上细藤',4,.0011,caps=False)
     for m in range(3):
      r=U(.024,.058);t=U(0,tau)
      c=cos(t)*r;s=sin(t)*r
      u=(tip[0]+c*.48,tip[1]-.011,tip[2]+s*.48)
      v=(tip[0]+2*c,tip[1]-.034,tip[2]+2*s-.045)
      e=(tip[0]+c-s*.716,tip[1]-.024,tip[2]+s+c*.716)
      f=(tip[0]+c+s*.683,tip[1]-.021,tip[2]+s-c*.683)
      shade=(U(.58,1.09),U(.36,1.12),.693)
      face([u,f,v,e],'薜荔',tint=shade)
      face([e,v,f,u],'薜荔',tint=shade)
   last=p
