from details import *
from letters import shape
S='10  东区 · 体育场与球场'
fieldX=-162.8
fieldY=323.15
def fencing(p,q,z=0,h=3.7,m='铁丝网',frameMat='球场蓝',spacing=3):
 dx=q[0]-p[0];dy=q[1]-p[1]
 length=hypot(dx,dy);n=max(1,round(length/spacing))
 with frame(*p,z,atan2(dy,dx)):
  panel(length/2,0,.16,length,h-.21,m)
  for j in range(n+1):cyl(length*j/n,0,.047,.048,h,frameMat,6)
  for k in (.152,h-.1):box(length/2,0,k,length,.061,.071,frameMat)
def line(a,b,w=.12,m='标线',z=.195):strip([a,b],z,w,m)
def tracknum(a,x,y,h=1.04,r=0):
 with frame(x,y,.161,r):
  t,mx,my=shape(str(a),'bold')
  for pts,idx,loops in t:face([((x-mx)*h*.84,(y-my)*h,0.) for x,y in pts],'标线',ns=[(0,0,1)]*len(pts),idx=idx)
def track():
 part(S,'田径场 · 紫色跑道与分道线')
 l=42.195;r=36.5;W=1.22
 with frame(fieldX,fieldY):
  bed=LineString([(0,-l),(0,l)]).buffer(r+8*W+1.04,quad_segs=44)
  slab(bed,.029,.119,'田径')
  slab(roundrect(0,0,94.993,170.371,1.976),.01,.104,'田径')
  for j in range(8):
   rr=r+W*j
   for s in [-1,1]:
    with frame(r=pi if s==-1 else 0):
     ring(0,l,.153,rr,rr+W,'跑道',0,pi,86,tint=.975+.025*(j%2))
     plane(rr+W/2,0,.153,W,l*2,'跑道',.975+.025*(j%2))
     if j==7:ring(0,l,.16,rr+W-.047,rr+W+.046,'标线',0,pi,86)
     # Staggered 400 m starts; one additional lap margin per lane
     angle=(j*W*tau)/(rr+.3)
     if j:
      line(((rr+.04)*cos(angle),l+(rr+.04)*sin(angle)),((rr+W-.04)*cos(angle),l+(rr+W-.04)*sin(angle)),.104,z=.161)
     for d in [-22.2,-15.3,20.1,37.2]:
      line((rr+.061,d),(rr+.499,d+.19),.129,'路黄',.16)
     if j==0:
      for t in lin(0,pi,14):
       line(((rr+.24)*cos(t),l+(rr+.24)*sin(t)),((rr+.24)*cos(t),l+(rr+.24)*sin(t)+.17),.095,'路黄',.159)
  # The west sprint extension
  plane(r+4*W,-5.7,.156,8*W,127.719,'跑道',.99)
  for j in range(9):
   rr=r+W*j
   for side in [-1,1]:
    a=0 if side>0 else pi
    ring(0,side*l,.159,rr-.043,rr+.043,'标线',a,a+pi,96)
    ln=(-69.59,58.16) if side==1 else (-l,l)
    line((side*rr,ln[0]),(side*rr,ln[1]),.089,z=.159)
   if j<8:
    tracknum(j+1,rr+.592,38.961,1.23)
    tracknum(j+1,rr+.592,-61.167,1.23)
    tracknum(j+1,-rr-.615,-40.23,1.221,pi)
  for start in [40.67,-59.33,-19.33]:
   line((r,start),(r+8*W,start),.121,z=.16)
  line((-r,-l),(-r-8*W,-l),.124,z=.16)
  for s in [-1,1]:
   # Throwing sector and long jump
   with frame(r=0 if s==1 else pi):
    # The new colour carries across both semicircular ends.
    ring(0,l,.152,.001,36.463,'田径',0,pi,90,tint=1.015)
    for side in [-1,1]:
     line((side*33.125,58.17),(side*26.302,58.17),.061,z=.179)
     for u in range(5):line((side*(12.05+u*1.27),58.17),(side*(12.05+u*1.27),58.495),.067,'路黄',z=.178)
    for k in [-1,1]:
     box(k*39.627,72.533,.151,2.879,7.431,.157,'台阶')
     box(k*39.627,72.533,.304,2.416,7.057,.036,'褐土')
    ring(0,62.787,.17,1.02,1.165,'标线',n=36)
    for u in [-1,1]:line((u*1.084,63.29),(u*11.727,73.741),.102,z=.169)
  part(S,'足球场 · 草皮与白线')
  half=34.;end=52.5
  plane(0,0,.167,69.54,108.38,'草深')
  for i in range(18):
   plane(0,-end+(i+.5)*105/18,.188,68.17,105/18+.001,'内场',(.665,.713,.636) if i%2 else 1.)
  for side in [-1,1]:
   with frame(r=pi if side<0 else 0):
    line((-half,-end),(half,-end))
    line((half,-end),(half,end))
    for w,d in [(40.32,16.5),(18.32,5.5)]:
     for s in [-1,1]:line((s*w/2,-end),(s*w/2,-end+d))
     line((-w/2,-end+d),(w/2,-end+d))
    cyl(0,-41.5,.194,.166,.007,'标线',14)
    ang=acos(5.5/9.15)
    ring(0,-41.5,.198,9.085,9.209,'标线',pi/2-ang,pi/2+ang,42)
    for s in [-1,1]:
     ring(half*s,-end,.198,.954,1.072,'标线',0 if s<0 else pi*.5,pi*.5 if s<0 else pi,16)
     cyl(half*s,-end,.199,.028,1.568,'标线',7)
     face([(half*s,-end,1.753),(half*s+.605,-end,1.535),(half*s,-end,1.27)],'路黄')
    # Goal posts, rear stanchions and a draped net
    for s in [-1,1]:
     x=3.66*s
     cyl(x,-end,.19,.064,2.44,'象牙铝',10)
     post((x,-end,2.636),(x,-end-1.119,2.521),.04,'象牙铝')
     post((x,-end-1.119,2.521),(x,-end-2.05,.217),.041,'铝框')
     post((x,-end-2.05,.223),(x,-end,.223),.041,'象牙铝')
     quad((x,-end,.218),(x,-end,2.623),(x,-end-1.116,2.53),(x,-end-2.05,.218),'球网')
    post((-3.666,-end,2.632),(3.666,-end,2.632),.064,'象牙铝',10)
    post((-3.666,-end-2.05,.221),(3.666,-end-2.05,.221),.033,'铝框')
    quad((-3.66,-end,2.628),(3.66,-end,2.628),(3.66,-end-1.12,2.513),(-3.66,-end-1.12,2.513),'球网')
    quad((-3.66,-end-1.12,2.514),(3.66,-end-1.12,2.514),(3.66,-end-2.05,.203),(-3.66,-end-2.05,.203),'球网')
  ring(0,0,.202,9.091,9.209,'标线',n=70)
  line((-34,0),(34,0));cyl(0,0,.199,.191,.004,'标线',16)
def seats():
 # Rows of bent independent seat shells share three linked meshes.
 for stand,mat,count in [('海蓝','座蓝',25),('月白','象牙铝',25),('钴蓝','蓝',25),
                         ('海蓝短','座蓝',11),('月白短','象牙铝',11),('钴蓝短','蓝',11)]:
  part(S,'看台排椅 · '+stand,True,'prop')
  for j in range(count):
   y=(j-(count-1)*.5)*.528
   profile=[(-.249,.145,.188),(-.201,.177,.246),(.066,.144,.243),(.143,.2,.239),(.194,.399,.222),(.214,.456,.198)]
   def vertex(p,side,delta=0):return (p[0],y+side*p[2],p[1]+delta)
   for a,b in zip(profile,profile[1:]):
    u,v=vertex(a,-1),vertex(a,1);t,w=vertex(b,-1),vertex(b,1)
    bu,bv=vertex(a,-1,-.033),vertex(a,1,-.033);bt,bw=vertex(b,-1,-.033),vertex(b,1,-.033)
    quad(u,t,w,v,mat);quad(bv,bw,bt,bu,mat,.7)
    quad(u,bu,bt,t,mat,.83);quad(w,bw,bv,v,mat,.83)
   for i in (0,-1):
    a=profile[i]
    v=[vertex(a,k,d) for k,d in [(-1,0),(1,0),(1,-.033),(-1,-.033)]]
    face(v if i==0 else v[::-1],mat)
  box(0,0,.024,.204,count*.528-.039,.094,'深铝',faces=31)
  for j in range(count//4+1):box(0,(j-count//4*.5)*2.031,-.013,.303,.106,.084,'黑铁',faces=31)
def grandstand():
 seats()
 part(S,'西看台 · 入口与主席台')
 with frame(fieldX,fieldY):
  # North is on the right when looking west from the track.
  north,south=-16.00,-9.65
  runs=[(-71.805,north),(south,71.805)]
  for j in range(10):
   for a,b in runs:
    box(48.63+.864*j,(a+b)/2,.365*j+.125,.914,b-a,.366,'瓷白')
    box(48.59+.864*j,(a+b)/2,.127+.365*(j+1),.856,b-a,.056,'台阶')
   if j>0:
    for sec in [-4,-3,-2,-1,1,2,3,4]:
     y=sec*15.829
     if sec==1 and j<6:continue
     row='钴蓝' if j in (1,8) else '月白' if j%3==0 else '海蓝'
     if sec==-1:row+='短';y=-19.57
     place('看台排椅 · '+row,48.594+.864*j,y,.184+.365*(j+1))
  for j in range(8):
   y=(j-3.5)*15.829
   for k in range(10):box(48.245+.864*k,y,.128+.365*k,.462,1.825,.19,'浅石')
   railing((48.54,y,.497),(56.425,y,3.815),.98,'钢')
  for i in range(29):
   y=(i-14)*5.09
   if north<y<south:continue
   box(56.82,y,.103,.316,.318,3.616,'钢')
   beam((48.48,y,.21),(56.89,y,3.562),.182,'钢')
   if i%2 and not y<north<y+5.09:beam((56.801,y,.317),(56.801,y+5.09,3.355),.126,'钢')
  for s in [-1,1]:
   railing((48.604,s*71.59,.588),(56.851,s*71.59,3.918),.989,'钢')
   if s<0:continue
   box(51.61,12.334*s,.172,1.526,6.415,2.536,'瓷白')
   with frame(50.81,12.37*s,.196,-pi/2):entry(0,0,0,5.792,2.53,4)
  box(50.266,.0,.17,6.068,15.244,2.545,'红砖')
  box(50.266,.0,2.716,6.233,15.37,.219,'浅石')
  with frame(47.173,0,1.438,-pi/2):
   text3('普爱  行健',0,-.07,0,1.24,'金字','brush',1.48,.055)
  for u in [-6.31,0,6.31]:luminaire(48.362,u,7.56,6.51,1.057,.96)
  for i in [-1,1]:
   cyl(52.165,7.286*i,2.899,.171,4.71,'象牙铝',10)
   cyl(48.12,7.286*i,2.898,.14,4.902,'象牙铝',10)
   railing((47.337,7.411*i,2.948),(52.754,7.411*i,2.948),.949,'钢')
  # Three adjacent tensile membrane peaks at the central tribune
  box(54.35,0,3.58,.22,18.36,4.135,'藏蓝')
  for side in [-1,1]:
   for j in [-1,1]:beam((52.18,side*7.28,3.03),(52.18,side*7.28+1.84*j,7.795),.107,'象牙铝')
  for t in range(4):
   y=(t-1.5)*6.181
   for x in [46.549,55.964]:
    if x>50:cyl(x,y,.179,.109,7.719,'象牙铝',8)
    box(x,y+3.09 if t<3 else y,7.722,.159,6.182 if t<3 else .17,.18,'象牙铝')
   box(51.257,y,7.643,9.58,.142,.194,'象牙铝')
   if t==3:continue
   y+=3.0905
   cyl(51.257,y,9.456,.06,1.59,'钢',8)
   def vertex(i,j):
    u=i/7.-1;v=j/7.-1
    return (51.257+4.79*u,y+3.09*v,7.867+2.03*(1-abs(u)**.77)*(1-abs(v)**.77))
   for i in range(14):
    for j in range(14):quad(vertex(i,j),vertex(i+1,j),vertex(i+1,j+1),vertex(i,j+1),'膜白')
   for i in [0,14]:
    for j in [0,14]:post(vertex(i,j),(51.257,y,10.956),.021,'钢',5)
  for a,b in runs:railing((56.84,a+.04,3.94),(56.84,b-.04,3.94),.96,'铝框')
  part(S,'西看台 · 主席台北侧通道')
  mid=(north+south)/2
  # Slight fall from rubber apron to the paved campus walk.
  def height(x):return .151-.107*(x-47.42)/(62.11-47.42)
  for a,b in [(north,north+.28),(north+.28,south-.28),(south-.28,south)]:
   quad((47.42,a,height(47.42)),(62.11,a,height(62.11)),(62.11,b,height(62.11)),(47.42,b,height(47.42)),'步道' if a>north and b<south else '深石')
  for y,side in [(north,-1),(south,1)]:
   # Finish the exposed edges of the ramp and sidewalk.
   quad((56.86,y,.03),(59.42,y,.03),(59.42,y,height(59.42)),(56.86,y,height(56.86)),'深石')
   box(60.745,y+side*.032,.032,2.65,.064,.09,'台阶')
   # Closed stepped ends to the bleachers with sloping handrails.
   for j in range(10):
    x=48.63+.864*j
    box(x,y,.039,.864,.176,.47+.365*j,'瓷白')
    box(x,y,.509+.365*j,.865,.216,.041,'浅石')
   railing((48.53,y,.546),(56.68,y,3.99),1.02,'钢',1.3,6)
   box(56.79,y+side*.105,.065,.293,.292,3.75,'钢')
   for x in (47.95,57.36):
    box(x,y,.08,.41,.41,.55,'深石')
    box(x,y,.63,.436,.436,.061,'台阶')
  # Narrow transverse surface drain, outside the lane markings.
  box(47.74,mid,.129,.238,south-north,.024,'深铝')
  for j in range(79):box(47.74,north+.055+j*.08,.153,.218,.043,.007,'钢')

  # Lighting gantries
  for side in [-1,1]:
   for y in [-65.32,-24.19,24.19,65.32]:
    x=-48.96 if side<0 else 57.479
    with frame(x,y,.137,-side*pi/2):
     cyl(0,0,0,.392,.486,'钢',10)
     cyl(0,0,.485,.222,19.48,'钢',10,.099)
     luminaire(0,-.267,19.027,21.26,1.24,3.47,1)
     box(0,0,18.42,3.973,.24,1.64,'深灰')
     for i in range(6):
      for j in range(2):box((i-2.5)*.641,-.156,18.545+j*.753,.533,.19,.619,'灯球')
  fencing((-48.68,-83.555),(-48.68,80.45),.14,3.7)
  for s in [-1,1]:fencing((-33.7,s*87.731),(33.7,s*87.731),.14,4.913)
  for y in [-75.97,76.744]:
   x=10.66 if y>0 else -9.17
   with frame(x,y,.182,0 if y>0 else pi):
    for u in [-5,5]:cyl(u,0,0,.162,5.392,'深铝',10)
    box(0,0,2.536,12.536,.664,4.339,'深铝')
    panel(0,-.345,2.819,11.966,3.781,'墨')
    text3('新海高中',0,-.364,5.374,.816,'浅石','brush',1.431,.027)
    text3('00  :  00',0,-.362,3.879,.85,'屏字','latin',1.123,.028)
def hoops():
 box(0,14.858,.185,1.004,1.135,.48,'球场绿')
 box(0,14.698,.462,.286,.297,2.592,'球场绿')
 beam((0,14.643,2.944),(0,12.819,3.676),.171,'球场绿',.184)
 for s in [-1,1]:beam((0,14.664,2.136),(.677*s,12.823,3.272),.074,'球场绿')
 box(0,12.803,2.938,1.821,.086,1.071,'浅玻璃')
 for s in [-1,1]:panel(s*.854,12.748,2.982,.04,.98,'标线')
 for s in [3.93,2.97]:panel(0,12.742,s,1.76,.049,'标线')
 for s in [-.29,.29]:panel(s,12.741,3.227,.041,.458,'标线')
 for z in [3.221,3.671]:panel(0,12.738,z,.633,.04,'标线')
 box(0,12.671,3.195,.135,.186,.075,'朱砂')
 ring(0,12.413,3.211,.212,.247,'红',n=16,h=.036)
 for j in range(12):
  a=j*pi/6;b=(j+1)*pi/6
  p=lambda a,r,z:(r*cos(a),12.413+r*sin(a),z)
  quad(p(a,.231,3.216),p(b,.23,3.216),p(b,.123,2.806),p(a,.122,2.806),'球网')
def courts():
 part(S,'八片篮球场 · 块面及弧线')
 slab(roundrect(-148.988,172.291,82.266,67.921,.6),.037,.101,'篮区')
 for a in range(4):
  for b in range(2):
   with frame(-178.755+a*19.843,156.244+b*32.061):
    plane(0,0,.158,16.556,29.671,'球场',U(.863,1))
    for s in [-1,1]:
     with frame(r=(pi if s<0 else 0)):
      plane(0,11.053,.189,4.91,5.744,'篮区')
      for i in [-1,1]:
       line((2.45*i,14),(2.45*i,8.14),.085,z=.213)
       line((6.61*i,14),(6.61*i,11.122),.085,z=.159)
      line((-2.45,8.14),(2.45,8.14),.09,z=.219)
      ring(0,8.14,.223,1.764,1.846,'标线',n=34)
      ring(0,12.408,.22,6.709,6.79,'标线',pi+.192,tau-.192,42)
      line((-7.5,14),(7.5,14),.107,z=.22)
      line((-7.5,14),(-7.5,-14),.107,z=.22)
      hoops()
    line((-7.5,0),(7.5,0),.107,z=.22)
    ring(0,0,.22,1.772,1.866,'标线',n=32)
 # The eight basketball courts are open to the bordering paths.
 part(S,'排球与网球场')
 for i in range(5):
  with frame(-166.91+i*13.368,119.685):
   w,d=(9,18)
   plane(0,0,.112,13.218,24.959,'篮区')
   plane(0,0,.132,w,d,'网球蓝' if i%2 else '球场')
   for s in (-1,1):
    plane(0,9*s,.143,w,.104,'标线')
    plane(4.5*s,0,.143,.118,d,'标线')
    plane(0,3*s,.143,w,.094,'标线')
    cyl(s*5.2,0,.133,.06,2.557,'象牙铝',7)
   panel(0,0,1.539,10.454,1.11,'铁丝网')
   box(0,0,2.648,10.446,.06,.064,'象牙铝')
 for y in [106.98,132.599]:fencing((-173.87,y),(-105.46,y),.124)
 for x in [-173.87,-105.46]:fencing((x,106.98),(x,132.599),.124)
 for x in [-188.77,-204.219]:
  with frame(x,113.596):
   plane(0,0,.104,15.124,31.885,'球场')
   plane(0,0,.127,10.99,23.826,'网球蓝')
   for s in [-1,1]:
    plane(0,s*11.891,.132,10.993,.089,'标线')
    plane(0,s*6.414,.132,8.21,.089,'标线')
    for a in [4.11,5.49]:plane(s*a,0,.132,.083,23.784,'标线')
    cyl(6.258*s,0,.131,.068,1.088,'钢',8)
   plane(0,0,.132,.084,12.822,'标线')
   panel(0,0,.164,12.493,.91,'铁丝网')
   box(0,0,1.06,12.445,.04,.051,'标线')
 for x in [-212.05,-181.057]:fencing((x,96.85),(x,129.991),.124,4.919)
def make():
 track();grandstand();courts()
