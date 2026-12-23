"""Wenxuan pavilion, wisteria walk, the crooked timber bridge and the ecology garden."""
from details import *
from math import atan
G='11  怡园 · 文轩亭'
def smooth(coords,n=116):
 from scipy.interpolate import splprep,splev
 pts=np.array(coords+[coords[0]]).T
 sp,u=splprep(pts,k=3,s=.04,per=True)
 return Polygon(np.asarray(splev(np.linspace(0,1,n,endpoint=False),sp)).T).buffer(0)
pond=smooth([(135.68,146.117),(129,142),(123.05,144.9),(119.9,154.64),(123.99,162.85),(120.07,171.06),(115.22,185.99),(108.69,201.66),(112.98,205.39),(123.24,198.67),(130.89,185.05),(131.26,180.95),(130.89,169.38),(134.44,159.49),(136.68,152.59),(137.55,148.17)])
eco=smooth([(189,184),(199,184),(205,193),(204,212),(207,232),(206,259),(211,294),(204,306),(190,304),(188,286),(185,265),(186,254),(184,241),(180,229),(182,211),(182,197)])
X0,D0,R0=140.03,142.70,-pi/2-.45
def nameboard():
 # Three separate brush silhouettes, read from right to left.
 from inkstone import brush_shape
 wen=[
  [(35,6,2),(28,21,13),(23,33,7),(44,29,9),(68,25,9),(74,28,1)],
  [(9,48,1),(23,49,9),(63,40,10),(85,42,2)],
  [(65,36,3),(57,53,12),(32,75,9),(10,82,4),(3,81,1)],
  [(24,54,1),(36,58,7),(64,71,13),(93,80,9),(98,84,1)]]
 xuan=[
  [(31,2,1),(29,11,7),(8,29,3)],[(6,16,1),(30,14,7),(45,9,2)],
  [(13,26,3),(14,49,6),(17,55,1)],[(13,29,2),(41,23,6),(39,46,6),(35,50,1)],
  [(14,39,1),(34,35,5)],[(10,53,1),(41,46,6)],
  [(3,68,2),(26,58,7),(49,52,1)],[(28,18,1),(25,40,7),(26,79,5),(26,84,1)],
  [(56,17,1),(67,18,8),(89,15,5),(83,22,1)],
  [(48,51,2),(61,47,7),(87,42,8),(96,45,1)],
  [(67,25,1),(74,31,8),(73,76,8),(68,96,4),(65,98,1)]]
 ting=[
  [(39,2,1),(51,8,10),(48,12,1)],[(4,23,1),(30,18,5),(79,12,6),(88,14,1)],
  [(24,26,2),(31,43,6),(33,45,1)],[(26,29,2),(60,23,6),(54,39,5),(32,42,3)],
  [(14,47,1),(10,58,8),(5,64,1)],[(14,51,2),(46,46,6),(90,42,7),(97,46,4),(83,56,1)],
  [(21,65,1),(42,59,7),(73,56,6),(77,58,1)],[(47,60,1),(53,68,8),(53,88,6),(46,96,4),(36,87,1)]]
 for strokes,x,z,w,h in [(wen,.604,3.999,.344,.327),(xuan,.186,3.966,.352,.485),(ting,-.322,4.011,.302,.414)]:
  for poly in polys(brush_shape(strokes,x,z,w,h)):
   pts,ids,loops=tri(poly)
   face([(u,-2.319,v) for u,v in pts],'匾额青漆',idx=ids,ns=[(0,-1,0)]*len(pts))
   for loop in loops:
    for i,(u,v) in enumerate(loop):
     a,b=loop[i-1]
     quad((a,-2.319,b),(a,-2.295,b),(u,-2.295,v),(u,-2.319,v),'匾额青漆',.68)

def pavilion():
 part(G,'文轩亭 · 浅灰石阶')
 lintel=material('文轩亭木枋','654537','wood.jpg',2.332,1.64,.74)
 ebony=material('文轩亭匾额','251f21','wood.jpg',1.267,2.487,.67)
 clay=material('青砖柱础','484a4b','granite.jpg',5.18,4.9,.821)
 roof=material('暗棕瓦片','55463e','wood.jpg',2.102,1.78,.734)
 material('匾额青漆','19594c',rough=.51,kind=9)
 material('木柱黑漆','272531',rough=.63)
 with frame(X0,D0,.101,R0):
  box(0,0,-.101,7.083,6.928,.214,'台阶')
  box(0,0,.114,5.978,5.743,.197,'深石')
  for j in range(7):
   for k in range(6):
    box((j-3)*.856,(k-2.5)*.961,.31,.852,.957,.027,'灰铺装',U(.927,1))

  # Two broad risers in the reference, separated by a stone nosing.
  for i in range(7):
   box((i-3)*.856,-3.081,.114,.851,.414,.045,'灰铺装')
   box((i-3)*.856,-2.885,.159,.851,.082,.148,'灰铺装')
  part(G,'文轩亭 · 柱础与梁架')
  for s in (-1,1):
   for t in (-1,1):
    x,y=s*2.033,t*2.014
    h=2 if s<0 and t<0 else 3 if t<0 else 5
    box(x,y,.338,.525,.517,4.123,lintel)
    box(x,y,.34,.572,.57,h*.146,'灰瓷')
    for layer in range(h):
     for angle in range(4):
      with frame(x,y,.341+layer*.146,angle*pi/2):
       off=.187 if (layer+angle)%2 else .382
       for a,b in [(-.29,off-.292),(off-.285,.29)]:
        box(.5*(a+b),-.282,0,b-a,.029,.138,clay,U(.8,1))
    box(x,y,.34+h*.146,.608,.599,.034,clay)
    if t<0:
     bottom=.34+h*.146+.035
     box(x,y-.283,bottom,.514,.094,4.194-bottom,'木柱黑漆')
    box(x,y,4.121,.582,.549,.188,lintel)
    for axis in [0 if s<0 else pi,pi*.5 if t<0 else -pi*.5]:
     with frame(x,y,4.202,axis):
      box(.519,0,.037,1.784,.138,.077,lintel)
      beam((.086,0,-.456),(.926,0,.092),.098,lintel,.121)
   box(0,2.014*s,3.986,4.414,.316,.322,lintel)
   box(2.033*s,0,3.986,.316,4.435,.322,lintel)
   box(0,2.014*s,4.315,6.619,.295,.205,lintel)
   box(2.033*s,0,4.315,.299,6.619,.205,lintel)
  for j in range(5):box(1.764+j*.113,0,.817,.11,3.465,.075,'木板')
  box(2.031,0,.338,.213,.321,.491,lintel)
  box(2.001,0,.751,.137,3.528,.083,lintel)
  for y in [-1.592,0,1.592]:
   box(1.991,y,.75,.558,.107,.073,lintel)
   for x in (1.794,2.197):cyl(x,y,.892,.012,.004,'古铜',8)
  box(0,2.012,4.106,3.763,.236,.118,'木深')
  for s in [-1,1]:
   for t in [-1,1]:
    cyl(1.873*s,1.869*t,3.98,.115,.058,'古铜',12)
    cyl(1.873*s,1.869*t,3.96,.077,.027,'灯球',12)
    luminaire(1.873*s,1.869*t,3.925,3.579,1.266,.675)
  luminaire(0,0,3.832,5.55,.98,0)
  part(G,'文轩亭 · 四坡板瓦与椽木')
  # Low four-sided roof. Every course ends at the diagonal hip.
  for j in range(4):
   with frame(r=j*pi/2):
    box(0,-3.563,4.232,7.15,.116,.201,lintel)
    box(0,-3.619,4.434,7.255,.068,.047,ebony)
    face([(-3.61,-3.61,4.451),(0,0,5.134),(3.61,-3.61,4.451)],lintel)
    for u in lin(-3.36,3.36,25):
     inner=max(.12,abs(u)+.027)
     beam((u,-3.516,4.384),(u,-inner,5.058-inner*.188),.073,lintel,.128)
    for k in range(21):
     a=3.675-.175*k;b=max(.004,a-.175)
     z=4.5+k*.032
     quad((-a,-a,z),(a,-a,z),(b,-b,z+.044),(-b,-b,z+.044),roof,U(.84,1.04))
     box(0,-a,z-.01,2*a,.022,.024,ebony)
    beam((-3.675,-3.675,4.509),(0,0,5.193),.083,ebony,.063)
  box(0,0,5.158,.165,.165,.061,ebony)
  part(G,'文轩亭 · 金字楹联与木匾')
  for sign,text in [(-1,'育四方英才万载根基新中誉九州'),(1,'教三代学子百年摇篮桃李满天下')]:
   text3(text,(2.033-.058)*sign,-2.351,2.497,.219 if sign<0 else .205,'金字','brush',1.117,.008,True)
   text3('贺新海高中八十周年校庆' if sign>0 else '二〇一〇年十月',sign*2.201,-2.351,3.025 if sign>0 else 2.423,.101,'金字','kai',1.24,.004,True)
   box(sign*2.199,-2.358,1.196,.061,.011,.082,'朱砂')
  box(0,-2.191,3.559,1.958,.169,.781,ebony)
  box(0,-2.281,3.592,1.862,.031,.716,ebony)
  nameboard()
  box(-.717,-2.299,3.662,.084,.019,.083,'朱砂')
  for s in (-1,1):box(.723*s,-2.193,4.3,.069,.089,.185,ebony)
  part(G,'文轩亭 · 悬钟')
  # Eave chain, scalloped bronze bell mouth and clapper.
  bronze=material('亭钟旧铜','534236',rough=.49,metal=.52)
  with frame(-2.662,-2.183):
   box(0,0,4.281,.145,.257,.064,'黑铁')
   for j in range(13):
    with frame(0,0,3.404+j*.069,pi*.5*(j%2)):
     ringpts=[(.031*cos(a),0,.054*sin(a)) for a in lin(0,tau,11)]
     for a,b in zip(ringpts,ringpts[1:]):post(a,b,.008,'黑铁',6,caps=False)
   cyl(0,0,3.32,.053,.12,'古铜',10)
   for z,r,b,h in [(2.726,.224,.184,.147),(2.874,.184,.156,.265),(3.139,.156,.102,.093),(3.232,.101,.032,.071)]:
    cyl(0,0,z,r,h,bronze,32,b)
   for z,r in [(2.741,.233),(2.79,.217),(3.13,.169),(3.166,.16)]:
    cyl(0,0,z,r,.019,'黑铁',24)
   for j in range(16):
    with frame(r=j*pi/8):
     orb(.174,0,2.988,.009,.013,.012,bronze,6,4)
     beam((.186,0,2.88),(.159,0,3.116),.007,bronze)
   cyl(0,0,2.6,.014,.288,'古铜',8)
   orb(0,0,2.611,.045,.043,.052,'黑铁')
   for a in lin(0,tau,12)[:-1]:orb(.217*cos(a),.217*sin(a),2.704,.056,.056,.043,bronze,8,5)
  # Small path and low marker in the opening beyond the bench.
  for j in range(4):
   box(0,3.365+j*.612,.075-j*.022,2.10,.606,.059,'灰铺装')
  orb(.743,6.117,.263,.449,.357,.391,'青岩',9,6,noise=.11)
  post((.398,5.821,.171),(1.002,5.821,.73),.126,'浅石',10)
  for j in range(5):
   orb(.594+.056*j,5.696,.356+.052*j,.023,.009,.024,'朱砂',6,4)
  orb(.962,5.687,.695,.067,.014,.037,'匾额青漆',8,5)
  # Low brick room glimpsed beyond the pavilion in the shoreline photograph.
  part(G,'亭后 · 红砖小屋')
  with frame(-7.13,11.08,0,-.32):
   box(0,0,-.101,7.42,5.864,.313,'灰瓷')
   box(0,0,.212,7.287,5.755,3.816,'新海红面砖')
   box(0,0,4.037,7.446,5.882,.122,'门台')
   box(0,0,4.151,7.232,5.711,.049,'楼顶')
   for x in [-3.56,.99,3.56]:box(x,-2.91,.239,.078,.072,3.804,'浅石')
   box(0,-2.919,.207,7.29,.103,.569,'灰瓷')
   window(-.843,-2.898,1.014,3.413,1.968,3,2,'廊窗','象牙铝',True,2)
   with frame(3.673,0,0,pi/2):
    panel(.142,-.017,.213,1.545,2.731,ebony)
    for s in (-1,1):box(.142+.775*s,-.031,.221,.057,.079,2.721,'象牙铝')
    box(.142,-.025,2.944,1.621,.089,.062,'象牙铝')
    box(.142,-.183,2.996,1.883,.697,.077,'门台')
    panel(.142,-.025,2.31,1.455,.571,'灰窗')
    box(.142,-.049,.213,.023,.049,2.716,'象牙铝')
    box(.141,-.517,.042,1.955,.998,.15,'灰铺装')


def footbridge(ps,w=2.46,z=.687,chains=True):
 for i,(p,q) in enumerate(zip(ps,ps[1:])):
  dx=q[0]-p[0];dy=q[1]-p[1];l=hypot(dx,dy)
  with frame(*p,z,atan2(dy,dx)):
   box(l*.5,0,-.302,l+.276,w-.129,.188,'木深')
   for s in [-1,1]:box(l/2,w*.451*s,-.313,l+.243,.211,.345,'木深')
   npanel=round(l/.241)
   for j in range(npanel):
    box((j+.5)*l/npanel,0,0,l/npanel-.012,w,.094,'木板',U(.79,1))
   for t in [-1,1]:
    n=round(l/2.519)
    for j in range(n+1):
     if j==n and i!=len(ps)-2:continue
     x=j*l/n
     box(x,t*w*.391,-z,.194,.184,z,'漆木')
     if not chains:continue
     y=t*w*.427
     box(x,y,.08,.158,.157,.821,'木深')
     box(x,y,.899,.191,.192,.053,'漆木')
     if j==n:continue
     for h in [.592,.796]:
      pts=[(x+f*l/n,y,h-.167*sin(f*pi)) for f in lin(0,1,8)]
      for a,b in zip(pts,pts[1:]):post(a,b,.017,'黑铁',5,caps=False)
 for x,y in ps[1:-1]:
  box(x,y,z-.143,w+.088,w+.088,.238,'漆木')
  for i in range(11):box(x+(i-5)*w/11,y,z+.096,w/11-.008,w,.063,'木板')
 for x,y in (ps[0],ps[-1]):box(x,y,z-.463,w+.17,w+.17,.485,'木板')
def rockery(shape,count=155):
 slab(shape.buffer(.429),-.041,.144,'土壤','绿水')
 bank=shape.buffer(.862).difference(shape.buffer(-.022))
 slab(bank,.038,.192,'水泥','土壤')
 path=shape.exterior
 for j in range(count):
  a=path.interpolate(j/count,normalized=True)
  if shape is pond and (abs(a.y-175.44)<1.92 or abs(a.y-164.416)<1.498):continue
  r=U(.417,.949);b=U(.25,.519)
  with frame(a.x+U(-.31,.31),a.y+U(-.36,.36),0,U(0,tau)):
   if shape is pond and a.x>134.05 and a.y<148.61:b*=.52;r*=.838
   orb(0,0,.169,r,r*U(.623,1.26),b,pick(['山石','青岩','太湖石','山石']),8,5,U(.61,1.),noise=.21)
   if j%7==0:orb(.371,-.14,.454,r*.618,r*.524,b*.883,'青岩',8,5,noise=.257)
def lily(x,y,n):
 for j in range(n):
  xx=x+U(-1.8,1.8);yy=y+U(-1.36,1.36);r=U(.12,.361)
  if not pond.contains(Point(xx,yy).buffer(r+.11)):continue
  t=U(0,tau)
  with frame(xx,yy,.128+U(0,.014),t):
   slab(sector(0,0,0,r,.213,6.158,13),0,0,'篱绿',tint=U(.681,1.))
   if j%3==0:
    for a in range(8):
     with frame(r=tau*a/8):
      face([(.033,-.032,.014),(.134,.002,.109),(.023,.028,.023)],'花粉' if a%2==0 else '雪白')
    orb(0,0,.061,.04,.041,.034,'金菊',6,3)
def vines():
 part(G,'怡园 · 紫藤花架及长椅')
 with frame(156.82,176.216,0,-.015):
  plane(0,0,.127,6.879,35.46,'石板')
  for s in [-1,1]:
   for j in range(9):
    y=(j-4)*3.94
    box(1.982*s,y,.131,.583,.577,.466,'深石')
    box(1.982*s,y,.594,.29,.288,2.811,'木深')
    box(1.982*s,y,3.284,.586,.483,.183,'漆木')
    if j%2:bench(s*1.832,y+1.836,.146,s*(-pi/2),3.09,False)
   box(1.983*s,0,3.316,.286,32.94,.213,'漆木')
  for j in range(39):
   box(0,(j-19)*.854,3.514,5.363,.159,.141,'漆木')
  for i in range(67):
   x=U(-2.46,2.46);y=U(-16.284,16.284)
   orb(x,y,3.701,U(.484,1.185),U(.372,1.88),U(.224,.455),'篱深',8,4,noise=.21)
   if i%2==0:orb(x,y,3.367,.126,.124,.388,'紫花',6,4,noise=.26)
# The little bridge turns twice in each direction. Rail curves follow the two
# edges of the path, so the chain and posts never cross a walkable corner.
bridge=[(115.55,175.36),(120.34,175.36),(120.34,178.27),(126.82,178.27),(126.82,175.5),(133.52,175.5)]
def chain(p,q,h):
 dx,dy=q[0]-p[0],q[1]-p[1]
 length=hypot(dx,dy)
 sag=.119*length
 with frame(*p,h,atan2(dy,dx)):
  count=round(length/.091)
  for j in range(count):
   t=(j+.5)/count
   z=-4*sag*t*(1-t)
   slope=atan(4*sag*(2*t-1)/length)
   # Alternating, interlocking oval links
   def at(a):
    u=.059*cos(a);v=.024*sin(a)
    return (t*length+u*cos(slope)-(0 if j%2 else v*sin(slope)),v if j%2 else 0,z+u*sin(slope)+(0 if j%2 else v*cos(slope)))
   pts=[at(i*pi/5) for i in range(11)]
   for a,b in zip(pts,pts[1:]):post(a,b,.009,'锚链铁',5,caps=False)
def crookwalk():
 part(G,'怡园 · 木曲桥与铁链')
 path=LineString(bridge);w=2.014;z=.531
 weather=material('旧桥面','948781','wood.jpg',2.724,1.64,.72)
 mahogany=material('旧桥墩','44322d','wood.jpg',.88,.58,.652)
 material('锚链铁','242023',rough=.362,metal=.617,kind=5)
 deck=path.buffer(w/2,join_style='mitre',cap_style='flat')
 slab(deck,.301,.13,mahogany)
 for (x,y),(u,v) in zip(bridge,bridge[1:]):
  # The horizontal runs own the square at each turn.
  if abs(y-v)<.01:
   a=x-(w*.5 if x!=bridge[0][0] else 0)
   b=u+(w*.5 if u!=bridge[-1][0] else 0)
   n=round((b-a)/.158)
   for j in range(n):box(a+(b-a)*(j+.5)/n,y,z-.102,(b-a)/n-.01,w,.102,weather,U(.748,1.15))
  else:
   a=min(y,v)+w/2;b=max(y,v)-w/2
   n=max(1,round((b-a)/.158))
   for j in range(n):box(x,a+(b-a)*(j+.5)/n,z-.102,w,(b-a)/n-.01,.102,weather,U(.748,1.15))
 for edge in [-1,1]:
  rail=list(path.offset_curve(edge*(w*.5-.198),join_style='mitre').coords)
  for i,(a,b) in enumerate(zip(rail,rail[1:])):
   n=max(1,round(hypot(a[0]-b[0],a[1]-b[1])/2.154))
   pts=[(mix(a[0],b[0],j/n),mix(a[1],b[1],j/n)) for j in range(n+1)]
   for x,y in (pts if not i else pts[1:]):
    box(x,y,-.039,.178,.174,z+.087,mahogany)
    box(x,y,z-.012,.154,.154,.779,mahogany)
    box(x,y,z+.769,.18,.18,.048,mahogany)
    for t in [-1,1]:orb(x+t*.081,y,z+.629,.012,.025,.026,'锚链铁',7,4)
   for a,b in zip(pts,pts[1:]):chain(a,b,z+.632)
 for s,(x,y) in [(-1,bridge[0]),(1,bridge[-1])]:
  for k in range(2):box(x+s*(k+.5)*.335,y,.102,w*.169,w,.283-.136*k,weather)
 for j in range(10):
  x=122.145+j*1.349
  box(x,164.346+sin(j*.61)*.791,.109,1.088,1.476,.217,'台阶',r=U(-.079,.081))
def flowersign(x,y,r):
 with frame(x,y,0,r):
  box(0,0,.176,.082,.065,.624,'象牙铝')
  for i in range(6):
   a=i*pi/3
   orb(.147*cos(a),0,.878+.147*sin(a),.128,.024,.134,'象牙铝',10,5)
   orb(.143*cos(a),-.019,.878+.143*sin(a),.112,.019,.117,'校紫',10,5)
  orb(0,-.026,.876,.206,.022,.212,'校紫',12,6)
  for s in [-1,1]:
   beam((0,-.057,.528),(.211*s,-.061,.663),.082,'象牙铝',.073)
   beam((0,-.097,.541),(.209*s,-.101,.661),.052,'叶绿',.052)
  text3('爱护花草',0,-.059,.875,.071,'雪白','bold',1.129,.003)
paths=[[(100.2,119.64),(119.27,134.48),(137.46,138.33),(144.83,140.38),(152.66,146.499),(156.78,152.56),(156.6,159)],
 [(119.27,134.48),(105.88,141.32),(101,141.4)],[(117.82,155.48),(105.8,159.4),(100,165.327)],
 [(115.43,175.36),(110.674,175.36),(100,174.94)],[(133.11,175.5),(147.28,175.5),(156.47,175.5)],
 [(121.32,204.33),(146.52,205.143),(167,205.098),(174.28,213.46)],
 [(156.81,193.3),(152.79,199.83),(146.52,205.143)],
 [(116.79,207.26),(119.954,212.592),(109.33,214.111)],
 [(161,115.681),(162.643,145.02),(156.78,152.56),(139.01,153.629)],
 [(141.824,139.72),(146.88,134.55),(161.03,130.83)]]
def make():
 part(G,'怡园 · 驳岸与水面')
 rockery(pond,174)
 for x,y in [(126.3,144.9),(125.88,160.12),(127,187),(128.64,168.63),(133.17,156.62),(121.88,173),(114.88,193)]:lily(x,y,19)
 loop=pond.buffer(4.282,quad_segs=3).difference(pond.buffer(1.839,quad_segs=3))
 slab(loop,.011,.119,'台阶','步道')
 from shapely.ops import unary_union
 trails=unary_union([LineString(p).buffer(1.168,quad_segs=5) for p in paths]).difference(pond.buffer(.971))
 slab(trails,.011,.098,'台阶','步道')
 for x,y in [(119,139.5),(113,172.22),(158.821,144.82),(152.82,177.281),(142.88,203.181),(128.24,198.332),(104.19,140.77)]:lamp(x,y,.132,3)
 for x,y,r in [(135.26,158.671,-.91),(119.72,153.46,1.16),(131.381,173.711,-1.3),(114.36,185.14,1.549)]:flowersign(x,y,r)
 crookwalk();pavilion();vines()

 part(G,'生态园 · 西侧渠塘和田园')
 rockery(eco,164)
 slab(eco.buffer(4.557,quad_segs=3).difference(eco.buffer(2.41,quad_segs=3)),.023,.082,'台阶','步道')
 footbridge([(178.371,205.73),(192.498,205.73),(192.498,210.311),(208.29,210.311)],2.016,.572,False)
 footbridge([(183.17,269.66),(210.11,269.66)],2.23,.573,False)
 for x in [184,195,206,217]:
  for y in [335,362,389]:
   slab(roundrect(x,y,9.046,24.44,.733),.054,.13,'门台','土壤')
   for j in range(5):box(x+(j-2)*1.71,y,.187,1.516,24.039,.43,pick(['篱绿','篱绿','篱深','篱黄']))
 for a in range(6):
  pos=182.79+a*6.539
  cyl(pos,317.986,.092,.358,.788,'山石',12)
  cyl(pos,317.986,.88,.865,.255,'浅灰',18)
