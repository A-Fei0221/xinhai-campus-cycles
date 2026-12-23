"""Instanced, branched street trees, scholars' garden and understorey."""
from details import *
from garden import pond,eco,paths
TREES='16  绿化 · 行道树与庭院'
PARK='17  绿化 · 竹林与水岸'
DIST='18  绿化 · 校外林带'
ZONE='19  绿化 · 篱植与花境'
def leafcard(x,y,z,a,t,w,h,m='冠叶',brightness=1.,shade=.64,source=(0,0,5.8),tint=(1,1,1),roll=0):
 # Each tuft samples a radial normal, rather than the normal of its backing card.
 c,s=cos(a),sin(a)
 def p(i,j):
  u=i*w*cos(roll)-j*h*sin(roll);v=i*w*sin(roll)+j*h*cos(roll)
  return (x+u*c-v*sin(t)*s,y+u*s+v*sin(t)*c,z+v*cos(t))
 ps=[p(-.5,-.5),p(.5,-.5),p(.5,.5),p(-.5,.5)]
 ns=[];cols=[]
 for j,pt in enumerate(ps):
  u=unit(V(source,pt))
  ns.append(unit((u[0],u[1],u[2]+.35)))
  b=brightness*(shade if j<2 else 1.)
  cols.append([min(1,q*b) for q in tint])
 face(ps,m,[(0,1),(1,1),(1,0),(0,0)],cols,ns)
def trunk(height,bark,rad=.182,lean=.19,white=True):
 a=U(0,tau);p=cos(a)*lean;q=sin(a)*lean
 mid=(p*.189,q*.189,1.08);tip=(p,q,height)
 post((0,0,-.066),mid,rad*1.432,'灰瓷' if white else bark,9,rad)
 post(mid,tip,rad,bark,8,rad*.617,caps=False)
 return tip
def broadleaf(key,tall=False,willow=False):
 part(TREES,key,True,'trees')
 bark=pick(['树皮灰','树皮']);h=U(2.55,3.37)
 root=trunk(h,bark,U(.154,.225),U(.086,.29))
 tip=(root[0]-.16,root[1]+.237,6.74)
 post(root,tip,.142,bark,7,.036,caps=False)
 radius=2.029 if tall else U(2.887,3.498)
 if willow:radius=3.512
 bands=12 if not willow else 16
 crowns=[]
 for i in range(bands):
  a=i*2.4+U(-.32,.32)
  t=(i+.233)/bands;rad=radius*sqrt(max(.04,1.-(t-.25)**2*1.36))*U(.78,1.046)
  z=h+1.15+3.89*t+U(-.34,.34)
  if tall:z+=t*1.64
  if willow:z=h+1.59+2.81*t+U(-.34,.62)
  base=pair(root,tip,t*.819)
  mid=(base[0]*.669+cos(a)*rad*.493,base[1]*.669+sin(a)*rad*.493,mix(base[2],z,.62))
  post(base,mid,.096*(1.-.438*t),bark,6,.039,caps=False)
  for j in [-1,0,1]:
   r=rad*U(.779,1.049);th=a+j*U(.19,.551)
   end=(cos(th)*r,sin(th)*r,z+U(-.331,.751))
   post(mid,end,.041,bark,5,.009,caps=False)
   b=U(.78,1.12)*(.66+.445*t)
   for k in range(5):
    sx,sy,sz=U(-.74,.74),U(-.71,.71),U(-.619,.933)
    w=U(1.55,2.589)*(1 if not tall else .828)
    if k==0:sx,sy,sz=0,0,.18
    leafcard(end[0]+sx,end[1]+sy,end[2]+sz,U(-pi,pi),U(-1.37,1.37),w,w*U(.81,1.266),'冠叶',b,.575,(0,0,6 if not tall else 7),roll=U(-1.83,1.83))
   if willow and (t<.8 or j==1):
    for k in range(2):
     r2=r+U(.098,.93);L=U(2.53,4.948)
     if end[2]-L<.557:L=end[2]-.557
     leafcard(r2*cos(th),r2*sin(th),end[2]-L*.5,th+U(-1.6,1.6),U(-.157,.185),U(.68,1.352),1.16*L,'纤叶',U(.736,1.23),.93,(0,0,3.423),roll=U(-.106,.106))
  crowns.append((cos(a)*rad,sin(a)*rad,z))
 for i in range(32):
  a=U(0,tau);r=U(0,1.73);t=U(.1,1.)
  leafcard(cos(a)*r,sin(a)*r,4.63+(4.693 if tall else 3.719)*t,U(-pi,pi),U(-1.51,1.51),U(1.65,2.321),U(1.748,2.684),'冠叶',.35+.589*t,.61,source=(0,0,5.99),roll=U(-1.1,1.1))
def conifer(key,cedar=True,skirt=0):
 part(TREES,key,True,'trees')
 trunk(1.8,'树皮',.17,.0)
 post((0,0,1.67),(0,0,10.12),.151,'树皮',7,.025)
 a0=U(0,tau)
 for l in range(skirt,12):
  z=1.816+l*.728
  R=(3.477 if cedar else 2.114)*(1-l/12.43)+.246
  n=9 if l<9 else 5
  for j in range(n):
   a=tau*j/n+a0+l*1.2
   r=R*U(.744,1.133)
   p=(cos(a)*r,sin(a)*r,z+(-.535 if cedar else .452))
   if l<7 and j%2==0:post((0,0,z+.173),p,.039,'树皮',5,.011,caps=False)
   for k in range(2):
    leafcard(p[0]*.746,p[1]*.746,p[2]+U(-.23,.455),a+pi*.5+U(-.353,.35),U(.55,1.47) if k==0 else U(-.59,.59),max(.935,R*.997),max(1.49,r*1.139),'针叶' if cedar else '冠叶',U(.581,.847)+l*.021,.546,(0,0,z-.12),roll=U(-.325,.325))
def shrub(key,flowers=False):
 part(ZONE,key,True,'plant')
 for j in range(18 if not flowers else 7):
  a=j*2.4;r=sqrt(j/18)*(.81 if not flowers else 1.111)
  leafcard(cos(a)*r,sin(a)*r,.323+(.536 if not flowers else .137)*(1-r),a+1.617,U(-.685,.461),U(.81,1.228),U(.748,1.31),'冠叶' if not flowers else '野花',U(.56,1.063) if not flowers else 1,.451,(0,0,.225),roll=U(-.55,.55) if not flowers else 0)
def bamboo():
 part(ZONE,'金镶玉竹 · 竹丛',True,'plant')
 for j in range(10):
  x,y=U(-1.16,1.16),U(-1.23,1.23);h=U(4.472,7.965)
  p=(x,y,0);q=(x*1.428,y*1.671,h)
  post(p,q,.037,'篱黄',5,.014,caps=False)
  for k in range(7):
   u,v,z=pair(p,q,U(.369,1.))
   a=U(0,tau);r=U(.172,.78)
   leafcard(u+r*cos(a),v+r*sin(a),z,a+1.53,U(-.997,.441),U(.68,1.233),U(.781,1.38),'纤叶',U(.58,.965),.613,(x,y,2.404),roll=U(-1.353,1.353))
def prototypes():
 broadleaf('香樟 A');broadleaf('香樟 B');broadleaf('榉树',True)
 broadleaf('垂柳',willow=True);conifer('雪松');conifer('水杉',False)
 shrub('小叶黄杨');shrub('秋菊',True);bamboo()
 part(ZONE,'萱草 · 草丛',True,'plant')
 for i in range(5):leafcard(U(-.26,.26),U(-.26,.26),.356,i*1.239,U(-.214,.21),1.3,1.,'绿植',U(.75,1.091),.54,(0,0,.061))
GREEN=[(.856,.933,.983),(.923,.961,.851),(.971,.953,.972),(.778,.851,.86),(.683,.776,.893),(.971,1.019,1.029),(1.16,1.091,.912)]
WARM=[(1.38,.923,.582),(1.51,.622,.492),(1.32,.854,.53),(1.588,1.054,.638)]
GOLD=(1.623,1.02,.683)
def tree(x,y,h=9,key=None,tint=None,g=TREES,z=.025):
 if not key:key=pick(['香樟 A','香樟 B','榉树'])
 if tint==None:
  if key=='垂柳':tint=(1.12,1.051,.97)
  elif key in ('水杉','榉树') and U(0,1)<.41:tint=pick(WARM)
  else:tint=pick(GREEN)
 v=h/(10.684 if key in ('水杉','雪松','榉树') else 9.451)
 width=v*U(.879,1.116)
 place(key,x,y,z,U(-pi,pi),(width,width,v),tint,group=g)
def bush(x,y,r=1.4,z=.061,tint=None):
 place('小叶黄杨',x,y,z,U(0,tau),(r,r*U(.742,1.173),r*U(.56,.941)),tint or pick(GREEN))
def grass(x,y,r=1,z=.105,tint=None,f=False):
 place('秋菊' if f else '萱草 · 草丛',x,y,z,U(0,tau),(r,r*U(.817,1.152),r*U(.64,1.05)),tint or (1.,1.,1.))
def row(a,b,n,h0,h1,key=None,shake=.16,g=TREES,z=.024,tint=None):
 for i in range(n):
  t=i/max(1,n-1)
  x=mix(a[0],b[0],t)+U(-shake,shake);y=mix(a[1],b[1],t)+U(-shake,shake)
  if a[0]==-102.935 and 307<y<313.5:y=305.81
  tree(x,y,U(h0,h1),key,tint,g,z)
def copse(x,y,w,d,n,h=(6,12),avoid=None,g=TREES):
 positions=[]
 for i in range(8*n):
  a=x+U(-w*.5,w*.5);b=y+U(-d*.5,d*.5)
  if avoid and avoid(a,b):continue
  height=U(*h)
  if any(hypot(xx-a,yy-b)<(hh+height)*.196 for xx,yy,hh in positions):continue
  positions.append((a,b,height))
  key=pick(['榉树','香樟 A','香樟 B','香樟 B','榉树','雪松','水杉'])
  tree(a,b,height,key,g=g)
  if i%3==0:bush(a+U(-1.6,1.6),b+U(-1.4,1.4),U(.873,2.493))
  if len(positions)>=n:break
def entrance():
 for s in [-1,1]:
  # North gate and parking gardens
  row((s*34.014,3.588),(s*72.294,3.588),7,6.64,9.133,'香樟 B',.41,z=.162)
  for y in [11.22,29.94,51.76,68.036,76.136]:
   pos0=len(nodes)
   tree(s*18.574,y,U(7.386,9.61),'香樟 A',pick(GREEN),z=.189)
   for i in range(9):bush(s*U(16.71,19.263),y+U(-2.96,2.944),U(.439,.871),z=.25)
   if s<0 and y<12:del nodes[pos0:]
  for y in [31.12,51.238]:
   row((28.716*s,y),(65.614*s,y),6,5.82,7.462,'榉树',.35,z=.162)
  copse(44*s,70.522,35.44,16.589,28,(6.994,13.14))
  for x in [30,38.5,47.51,56.48]:tree(s*x,80.29,U(8.,11.3),'香樟 B')
  row((s*74.487,8.147),(s*74.523,78.67),9,6.216,8.963,'榉树',.5)
  for x in lin(22.378,68.326,22):
   bush(s*x,U(78.588,81.441),U(1.1,2.264),.242)
  for j in range(4):
   for k in range(11):
    xx=U(27.581,62.07)
    grass(s*xx,65.55+j*3.36,U(.41,1.71),.219,tint=pick(GREEN))
  # radial gardens and rhythm of the white globe lamps
  for k in range(6):
   x=s*(31.764+10.199*k)
   tree(x,109.715,U(6.37,8.36),'香樟 A',pick(GREEN),z=.1)
  for a in [.274,.509,.693]:
   for r in [68.821,75.913]:
    tree(s*r*sin(a),51+r*cos(a),U(4.63,6.518),'榉树',pick(GREEN),z=.474)
   for j in range(44):
    rr=U(66.227,82.466);u=U(-1.281,1.287)
    grass(s*(rr*sin(a)+u*cos(a)),51+rr*cos(a)-u*sin(a),U(.34,.717),.881, (1,.942,.851) if j%4 else (1,.39,.569),True)
  copse(71.986*s,119.626,20.036,13.537,11,(6.87,11.382))
  row((s*89,113.65),(s*89.019,151.281),6,8.43,12.06,'香樟 B')
  for y in lin(8.653,76.313,19):
   bush(s*77.026,y,U(.557,1.033),.176)
  for i in range(12):
   x=U(56.68,74.79)
   bush(s*x,121.46+U(-5.36,4.617),U(1.0,2.428))
  for i in range(22):
   a=U(.06,pi-.06);r=U(5.17,6.843)
   grass(s*(44.86+r*cos(a)),76.14+(-1 if s>0 else 1)*r*sin(a),U(.414,.782),.852,(1.,.859,.75) if i%3 else (.99,.33,.596),True)
 for k in range(24):
  a=U(0,tau);r=U(.29,.646)
  grass(r*cos(a),72.857+r*sin(a),U(.322,.637),.713,(1,.759,.536),True)
 # Keep the lettering and the oblique dedication tablet unobstructed.
 for j in range(42):
  x=U(-1.78,1.78);y=U(40.06,60.49)
  grass(x,y,U(.24,.551),.788,f=True)
def spine():
 for s in [-1,1]:
  for y1,y2 in [(114.822,201.821),(228.127,284.37),(302.315,357.041),(372.39,406.128)]:
   row((s*102.935,y1),(s*102.935,y2),max(3,int((y2-y1)/7.1)+1),8.977,11.983,'榉树',.47)
   if s<0:row((s*89.263,y1),(s*89.263,y2),max(3,int((y2-y1)/8.53)+1),8.337,11.133,'香樟 A',.351)
  for a,b in [(20,42),(55,84)]:
   row((a*s,207),(b*s,207),int((b-a)/6.11)+1,7.606,10.233,'香樟 A',.465)
   row((a*s,221.286),(b*s,221.286),int((b-a)/6.837)+1,7.46,10.246,'香樟 B',.51)
  row((s*15.523,197),(s*15.523,229.847),6,6.381,8.771,'雪松',.52)
  def avoid(x,y):
   x=abs(x)
   return (hypot(x,y-51)<138.1 or abs(y-(196-.316*x))<2.19 or abs(x-49)<2.15 or (y>206))
  copse(52.25*s,188.686,72.167,37.686,56,(5.823,11.729),avoid)
  for i in range(22):
   x=s*U(17.368,66.874);y=U(193.426,204.221)
   if not avoid(x,y):bush(x,y,U(1.043,2.332))
  for b in [0,1]:
   def exc(x,y):
    x=abs(x)
    return (abs(x-[47.27,80.44][b])<2.64 or abs(y-388.871)<4.97 or abs(x-80)<2.6 or abs(x-47)<2.27 or y<371)
   copse((36.484 if b==0 else 67.674)*s,389.188,28.453,39.936,34,(6.718,12.359),exc)
  row((s*21.124,372.796),(s*21.124,405.111),6,5.92,8.949,'香樟 A',.386)
  row((s*31,417.223),(s*89.651,417.223),10,9.14,12.697,'水杉',.465)
  for k in lin(25.856,86.27,24):bush(s*k,406.877,U(1.34,2.589))
  for x in [35,46,59,74]:
   for y in [304.177,284.847] if s>0 else [305.411]:
    if hypot(x,295.64-y)<50.34:continue
    tree(s*x,y,U(6.384,9.668))
 for s in [-1,1]:
  for y in ([257.5,336.25] if s>0 else [336.25]):
   for b in [-1,1]:
    for x in [46.03,50.66,55.29,59.92,64.55]:
     for a in range(4):
      u=s*(x+sin(1.57*a)*.666);v=y+b*(7.739+cos(1.57*a)*.612)
      bush(u,v,.568,1.127,(.667,.821,.628))
 for x,y,n,h,w in [(-35.764,233.615,13,16.091,23.3),(-57.618,235.29,12,13.322,17.61),(-80.195,234.845,13,13.924,17.44),(-75.676,277.617,17,14.713,20.406),(-45.682,245.36,6,10.281,9.871),(-81.128,258.961,4,8.047,11.16)]:
  copse(x,y,w,h,n,(5.56,10.896))
 for j in range(26):
  grass(U(-55,-36.161),U(227.964,232.31),U(.6,1.1))
 for x in lin(23.012,33.218,5):
  for y in (222.915,226.018,228.69):place('金镶玉竹 · 竹丛',x,y,0,U(-pi,pi),U(.764,1.281))
 for x in [-209.43,-199.476,-188.47,-176.051]:
  row((x,220.453),(x+4.13,225.09),3,5.841,9.074,'香樟 A',.713)
 row((-215.337,4.201),(-215.334,413.521),57,8.93,14.638,'水杉',1.216)
 row((-207.578,416.533),(-110.216,416.793),15,7.145,10.411,'香樟 B',.74)
 row((-206.653,2.471),(-86.334,2.421),18,8.738,12.636,'榉树',.634)
 row((95.482,4.971),(222.245,4.936),21,8.83,12.138,'榉树',.937)
 copse(-193.87,47.737,36.93,78.61,56,(6.847,13.77))
 row((-197.284,136.261),(-197.284,209.066),11,6.886,9.636,'香樟 A',.615)
 row((-208.474,137.91),(-208.474,205.756),10,8.62,11.86,'雪松',.84)
 row((170.427,129.287),(170.447,412.764),41,7.443,10.638,'香樟 A',.537)
 row((108.662,300.564),(165.93,300.944),10,8.81,11.483,'香樟 B',.92)
 row((111.164,416.767),(218.32,416.686),18,7.941,10.983,'榉树',.826)
 for j in range(14):
  bush(-2.97+j*.455,386.764,.644,.639,(.974,.691,.44))
 for x,y in [(112.741,43.412),(136.341,42.178),(137.603,68.367),(113.974,65.196),(145.512,92.992)]:
  tree(x,y,7.461,'榉树',z=.619)
def wetland():
 from shapely.ops import unary_union
 trails=unary_union([LineString(p).buffer(1.618) for p in paths])
 for x,y in [(130.22,140.856),(121.18,145.619),(138.416,154.611),(119.36,156.443),(132.11,168.527),(119.46,169.87),(130.44,187.81),(115.13,205.93)]:
  tree(x,y,U(7.82,11.264)*(.737 if y<148 else .912),'垂柳',g=PARK,z=.169)
 for x,y,k in [(139.388,150.547,'榉树'),(129.11,132.55,'香樟 B'),(143.13,134.34,'榉树'),(144.689,149.148,'榉树'),(137.21,136.21,'香樟 A'),(132.49,135.02,'榉树'),(157.422,137.942,'榉树'),(115.369,142.416,'香樟 A'),(151.473,171.864,'榉树'),(137.037,181.284,'香樟 B'),(132.691,199.836,'榉树')]:
  tree(x,y,U(6.18,9.827),k,pick(WARM) if k=='榉树' else pick(GREEN),PARK)
 for x in [104.412,146.824,165.173]:
  for y in lin(125.37,201.254,12):
   if x==146.824 and 136<y<146:continue
   if not trails.contains(Point(x,y)):tree(x+U(-.367,.362),y+U(-.242,.274),U(9.868,13.462),'水杉',g=PARK)
 for x1,x2,y in [(115,130,121.388),(146,167,122.691),(129,168,209.569)]:
  row((x1,y),(x2,y),int((x2-x1)/4.9)+1,8.64,12.82,'水杉',1.046,PARK)
 for i in range(128):
  x=U(105.374,167.4);y=U(123.83,207.31)
  if 133<x<159 and 134<y<150.5 or 152<x<161.18 and 157<y<195:continue
  if pond.distance(Point(x,y))>5.23 and not trails.contains(Point(x,y)):
   if i%3==0:tree(x,y,U(6.23,9.849),g=PARK)
   else:bush(x,y,U(1.3,2.532))
 for shape,n in [(pond,420),(eco,265)]:
  path=shape.buffer(1.177).exterior
  for i in range(n):
   q=path.interpolate(i/n,normalized=True)
   x=q.x+U(-.562,.551);y=q.y+U(-.493,.453)
   if (133.65<x<144 and y<148.42) or (114.42<x<135.6 and (174.11<y<176.82 or 162.73<y<165.98)) or trails.contains(Point(x,y)) or LineString([(115.3,175.44),(134.1,175.44)]).distance(Point(x,y))<1.74:continue
   if i%14==2:bush(x,y,U(.532,1.411),.149)
   else:grass(x,y,U(.241,1.142),.162,pick([(1.,1.,1.),(.93,.89,.673),(.86,.863,.911)]),i%8==3)
 row((222.233,5.25),(222.233,411.37),60,8.915,12.642,'水杉',1.283,PARK)
 row((213.86,8.711),(213.844,303.368),42,7.119,11.087,'香樟 B',1.784,PARK)
 copse(191.303,93.7,39.196,158.651,93,(6.9,12.1),g=PARK)
 for x,y in [(184.4,188.99),(204.51,197.563),(182.158,216.775),(187.41,255.048),(207.38,273.581),(189.271,299.174)]:tree(x,y,10.72,'垂柳',g=PARK)
 for i in range(144):
  x=pick([184,195,206,217])
  grass(x+U(-4.02,4.),U(325.114,397.318),U(.967,1.671),.396,f=True)
 # Whitewashed trunks and low flowers visible through the pavilion.
 from garden import X0,D0,R0
 conifer('亭后水杉',False,4)
 with frame(X0,D0,0,R0):
  for x,y in [(-2.51,8.04),(-.98,9.73),(2.12,10.48),(3.48,8.21)]:
   place('亭后水杉',x,y,.04,U(0,tau),(.68,.68,U(.94,1.14)),GOLD,group=PARK)
  for j in range(32):grass(U(.54,5.18),U(13.55,14.9),U(.62,.95),.08,f=True)
def make():
 prototypes();entrance();spine();wetland()
