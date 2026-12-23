"""Re-built around the roof courts visible in the 2026 school TV aerial.
Plan coordinates are metres in the common campus survey frame."""
from details import *
G='08  图书馆 · 天文圆顶'
W='图馆白墙'
C='图馆檐线'
T='图馆屋面'
F=4.157
H=3*F
cx,cy=124.58,56.102

# Setbacks around the lecture hall, east entrance and rear service court.
halls=[(83.49,14.6),(165.29,14.6),(165.29,47.21),(149.51,47.21),(149.51,68.69),(165.29,68.69),(165.29,114.625),(127.086,114.625),(127.086,86.01),(109.584,86.01),(111.75,79.84),(99.644,68.144),(99.644,47.516),(83.49,47.516)]
courts=[[(92.56,26.25),(105.44,26.25),(105.44,30.901),(101.32,30.901),(101.32,37.21),(92.56,37.21)],
 [(144,26.25),(157.59,26.25),(157.59,37.18),(149.71,37.18),(149.71,30.86),(144,30.86)],
 [(106.018,37.364),(121.68,37.364),(121.68,52.824),(106.018,52.824)],
 [(127.31,37.364),(143.033,37.364),(143.033,52.824),(127.31,52.824)],
 [(106.018,58.88),(121.68,58.88),(121.68,74.518),(111.676,74.518),(106.018,69.19)],
 [(127.31,58.88),(143.033,58.88),(143.033,79.823),(127.31,79.823)],
 [(132.05,86.092),(159.18,86.092),(159.18,102.576),(132.05,102.576)]]
aud=[(99.644,68.144),(111.75,79.84),(105.45,96.338),(81.911,96.338),(81.911,71.186),(89.501,68.144)]
def profile():
 material(W,'f6f5ef','tile.jpg',4.64,4.64,.663)
 material(C,'6e7679',rough=.51,metal=.23)
 material(T,'c8cacc','granite.jpg',11.2,11.2,.84)
 material('图馆天窗','a65e45','roof.jpg',2.42,2.51)
 material('图馆板顶','9fadb8',rough=.55,metal=.27)
 material('图馆窗框','333c42',rough=.36,metal=.32,kind=5)
 material('图馆银顶','b8c1c9',rough=.268,metal=.472,kind=5)
 material('明黄墙字','b88e46',rough=.455,metal=.2)
def shell():
 part(G,'图书馆 · 内外七处采光庭院')
 shape=orient(Polygon(halls,courts),sign=1.)
 assert shape.is_valid
 slab(shape,.061,H-.042,W,T,bottom=True)
 slab(shape.buffer(.041,join_style=2),H,.098,C,T)
 parapet=shape.difference(shape.buffer(-.227,join_style=2))
 slab(parapet,H+.094,.613,W,C)
 slab(shape.buffer(.047,join_style=2).difference(shape.buffer(-.273,join_style=2)),H+.705,.068,C)
 # The library has long, dark mullioned windows set in white horizontal walls.
 # Only the recessed faces and projecting ends have brick.
 for loopId,loop in enumerate([shape.exterior,*shape.interiors]):
  pts=list(loop.coords)
  for a,b in zip(pts,pts[1:]):
   dx=b[0]-a[0];dy=b[1]-a[1];l=hypot(dx,dy)
   x0,y0=pair2(a,b)
   if loopId==0 and y0>68 and x0<112 and x0>99 and dy!=0:continue
   with frame(x0,y0,0,atan2(dy,dx)):
    brick=loopId==0 and ((abs(x0-83.49)<.1) or (y0<14.8 and l>40) or (x0>165 and y0>65))
    if brick:
     box(0,-.059,.09,l,.139,H+.604,'新海红面砖')
    box(0,-.044,.075,l,.123,.296,'深石')
    n=max(1,round(l/(5.614 if loopId==0 else 5.31)))
    bay=l/n
    for j in range(n):
     x=(j-(n-1)*.5)*bay
     for k in range(3):
      if loopId==0 and abs(x0-99.64)<.1:continue
      if brick and (j in (0,n-1) or (y0<14.8 and j%4==0)):continue
      h=2.182 if not brick else 1.963
      w=bay-(.684 if not brick else 1.222)
      window(x,-.153 if brick else -.026,1.012+k*F,w,h,5 if w>4 else 4,2,'灰窗' if (k+j)%5==0 else '暗窗','图馆窗框',False,1)
      if loopId==0:box(x,-.146,.924+k*F,w+.164,.355,.092,'灰瓷')
    if not loopId:
     box(0,-.109,H+.589,l+.17,.256,.116,C)
 # The inner gardens are on the ground, visible through the openings.
 for i,outline in enumerate(courts):
  p=Polygon(outline)
  slab(p,.068,.087,'浅石','广场砖')
  garden=p.buffer(-1.57,join_style=2)
  slab(garden,.147,.275,'台阶','草坪')
  x,y=tuple(garden.representative_point().coords[0])
  for q in [-1,1]:
   slab(roundrect(x+q*1.64,y,1.36,2.7,1.994),.43,.664,'篱绿')
  for u in (-2.12,2.12):box(x,y+u,.481,3.861,.444,.388,'深石')
 part(G,'图书馆 · 屋面构筑物和西廊')
 for x,y,w,d in [(109.69,61.8,5.733,5.93),(151.87,20.42,12.063,5.946),(134.941,108.67,8.871,4.25)]:
  z=H+.118
  if x<112:z=H-3.454
  box(x,y,.161,w,d,z-.168,W)
  box(x,y,z-.055,w+.161,d+.155,.134,'白墙')
  box(x,y,z+.076,w+.129,d+.167,.139,'图馆天窗')
  for j in range(1,8):box(x-w*.487+j*w/8,y,z+.214,.047,d+.167,.039,'暗红石')
 for x,y,w,d in [(133.33,19,9.51,3.31),(116.33,21,7.953,4.065),(161.328,33.561,2.733,4.327),(127.84,75.08,1.884,5.737)]:
  box(x,y,H+.097,w,d,.671,W)
  box(x,y,H+.768,w+.114,d+.113,.099,'灰瓷')
 for k in range(7):box(153.118+k*1.896,57.87,3.821,.101,21.514,.134,'钢')
 box(158.261,57.893,3.813,15.71,21.47,.102,'蓝幕墙')
 for y in [48.081,54.403,61.176,67.884]:
  box(165.276,y,.073,.262,.26,3.761,'钢')
  box(158.261,y,3.737,15.787,.206,.084,'钢')
def pair2(a,b):return ((a[0]+b[0])*.5,(a[1]+b[1])*.5)
def observatory():
 part(G,'天文台 · 白色圆形楼梯塔')
 with frame(cx,cy):
  cyl(0,0,.127,5.78,H+.028,'新海红面砖',48)
  for k in range(3):
   for j in range(16):
    with frame(r=tau*(j+.5)/16):
     window(0,-5.672,1.32+k*F,1.504,2.15,2,1,'暗窗','深铝',False,1)
  cyl(0,0,H+.107,4.58,.18,C,48)
  cyl(0,0,H+.254,4.358,7.614,W,48)
  for z in (H+2.324,H+5.731):
   cyl(0,0,z-.099,4.391,1.717,'图馆窗框',48)
   for j in range(32):
    with frame(r=tau*j/32):
     panel(0,-4.397,z, .806,1.463,'暗窗',U(.57,.99))
     if j%4==0:box(.43,-4.313,z-.169,.482,.313,1.803,W)
     else:box(.43,-4.385,z-.058,.061,.064,1.554,C)
  # A brick drum under a segmented silver dome. Slender radial braces
  # are open to the sky all the way down to the surrounding roofs.
  cyl(0,0,20.093,6.623,.68,W,48,6.531)
  cyl(0,0,20.775,6.495,.104,C,48)
  cyl(0,0,20.877,4.39,3.648,'新海红面砖',36,4.27)
  for j in range(8):
   with frame(r=tau*j/8):
    box(0,-4.368,21.156,1.208,.116,2.929,W)
    window(0,-4.481,21.419,.709,2.441,1,1,'车窗','钢',False,1)
  part(G,'天文台 · 放射斜撑及环梁')
  for k in range(16):
   t=tau*(k+.5)/16
   with frame(r=t):
    beam((0,-6.383,20.197),(0,-4.653,24.96),.315,W,.443)
    if k%4 in (1,2):
     beam((0,-9.677,12.573),(0,-6.221,20.312),.389,W,.497)
     beam((0,-13.016,4.031),(0,-9.677,12.656),.364,W,.434)
     box(0,-13.164,.152,.427,.499,4.216,W)
     box(0,-13.163,.159,.609,.708,.581,'深石')
    else:
     beam((0,-9.876,12.416),(0,-6.301,20.281),.353,W,.42)
     box(0,-9.898,H+.108,.556,.561,.296,'灰瓷')
  cyl(0,0,24.557,4.993,.44,W,52)
  cyl(0,0,24.986,4.754,.289,'深铝',52)
  cyl(0,0,25.262,4.396,.118,W,52)
  part(G,'天文台 · 银色半球和观测舱门')
  cyl(0,0,25.369,3.846,.516,'图馆银顶',56)
  orb(0,0,25.863,3.843,3.843,3.903,'图馆银顶',56,16,low=0)
  for j in range(28):
   with frame(r=tau*j/28):
    p=[(3.857*cos(a),0,25.856+3.914*sin(a)) for a in lin(0,1.556,11)]
    for a,b in zip(p,p[1:]):beam(a,b,.042,'铝框',.028,endcaps=False)
  with frame(r=-.948):
   for side in (-1,1):
    p=[(side*.546,-3.851*cos(a),25.854+3.894*sin(a)) for a in lin(0,2.713,32)]
    for a,b in zip(p,p[1:]):beam(a,b,.12,'深铝',.132)
   for a,b in zip(lin(.0,2.719,32),lin(.0,2.719,32)[1:]):
    y,z=-3.88*cos(a),25.85+3.914*sin(a);v,w=-3.873*cos(b),25.85+3.914*sin(b)
    quad((-.511,y,z),(.511,y,z),(.511,v,w),(-.511,v,w),'银顶')

def auditorium():
 part(G,'报告厅 · 折面红砖与立缝金属屋面')
 foot=orient(Polygon(aud),1.)
 slab(foot,.065,10.416,'新海红面砖','楼顶')
 shell=foot.buffer(.418,join_style=2)
 slab(shell,10.454,.397,W,T,bottom=True)
 slab(shell.difference(foot.buffer(-.02,join_style=2)),10.847,1.384,W,C)
 slab(shell.buffer(.076,join_style=2).difference(foot.buffer(-.067,join_style=2)),12.231,.068,C)
 # Light grey raised seams across the gently inclined roof.
 for j in range(32):
  x=82.076+.947*j
  v=foot.intersection(LineString([(x,63),(x,98)]))
  if v.length>.2:
   x0,y1,x2,y2=v.bounds
   box(x,(y1+y2)/2,10.849,.056,y2-y1,.062,'图馆板顶')
 for i,(a,b) in enumerate(zip(aud,aud[1:]+[aud[0]])):
  x,y=pair2(a,b);l=hypot(a[0]-b[0],a[1]-b[1])
  with frame(x,y,0,atan2(b[1]-a[1],b[0]-a[0])):
   if y>95 or x<83 or y<69:
    box(0,-.046,.067,l+.015,.134,.72,'深石')
    for j in range(3):
     u=l/2-.156-.363*j
     box(u,-.149,.461,.074,.287,9.992,'瓷白')
    if y>95:
     box(0,-.195,1.386,11.418,.211,4.17,'门红砖')
     for j in range(9):box((j-4)*1.089,-.36,1.816,.399,.18,3.119,'陶墙')
    if x<83:
     box(0,-.136,.111,16.32,.149,8.982,'陶墙')
     for j in range(2):box(0,-.186,1.07+j*6.881,17.63,.168,.119,'象牙铝')
     box(0,-.253,4.369,14.971,.124,.084,'暗红石')
def eastern():
 # East-facing recess between the auditorium and projecting north wing.
 part(G,'人文中心 · 东侧凹廊与玻璃前厅')
 with frame(99.644,57.754,0,-pi/2):
  for k in range(3):
   window(0,-.097,k*F+.368,19.404,3.687,13,2,'暗窗','图馆窗框',False,1)
   box(0,-.243,4.05+k*F,20.436,.673,.336,W)
  box(0,-.339,10.635,20.372,.555,2.436,W)
  text3('人文中心',0,-.653,11.768,1.259,'明黄墙字','brush',2.086,.062)
  entry(0,-.325,.369,9.38,3.328,8)
  box(0,-4.536,6.128,20.495,8.987,.487,'浅石')
  box(0,-4.534,6.607,20.626,9.272,.181,C)
  for x in [-9.694,-3.851,3.851,9.694]:
   box(x,-8.413,.323,.506,.521,5.811,W)
   box(x,-8.414,.141,.608,.59,.35,'深石')
  for j in range(20):box((j-9.5)*.993,-9.05,6.137,.207,.188,.466,'钢')
  for i in range(11):box(0,-8.628+i*.735,6.793,20.126,.064,.028,'浅石')
  box(0,-4.632,.068,19.619,9.84,.302,'石板')
  stairs(0,-10.741,.056,19.574,1.249,.312,2)
  for j in [-1,0,1]:luminaire(j*6,-6,5.921,6.146,.932,.052)
 slab(roundrect(86.248,56.313,5.264,16.142,.34),.075,.264,'深石','草坪')
 for k in range(8):box(86.241,49.44+1.975*k,.338,4.825,1.964,.723,'篱绿')
def library_entrance():
 part(G,'图书馆 · 南侧阅览入口和题字')
 with frame(127.086,101.851,0,-pi/2):
  # As seen from the avenue in the old and new elevations.
  box(-.33,-.16,3.637,11.426,.316,3.549,W)
  box(-.33,-1.592,3.637,11.426,3.656,3.12,W)
  for j in [-5.697,5.056]:box(j,-1.526,.034,.746,3.55,3.643,W)
  box(-.326,-3.077,.063,.493,.458,3.871,W)
  box(-.326,-3.443,6.653,11.493,.226,.135,C)
  for x in [-2.859,2.205]:entry(x,-.196,.159,4.601,3.31,4)
  box(-.364,-1.746,.062,11.57,3.541,.093,'台阶')
  text3('图书馆',-.33,-3.468,5.411,1.179,'古铜','brush',1.616,.086)
  text3('LIBRARY',-.33,-3.468,4.335,.31,'深铝','latin',1.699,.038)
  for j in [-3.174,2.531]:luminaire(j,-1.928,3.498,5.021,.845,0)
  box(5.78,-.179,11.275,25.941,.34,1.719,W)
  text3('百年中国语文人研究院',5.88,-.39,12.164,1.116,'墨','brush',1.874,.069)
 # Curved pale wall continues around to the lecture hall.
 with frame(114.239,94.294,0,pi):
  box(.44,.386,3.339,18.46,3.212,2.958,W)
  for j in [-8.172,5.333,9.38]:box(j,.536,.074,.476,3.513,3.354,W)
  box(.482,-1.219,6.272,18.522,.099,.128,'灰瓷')
  for j in range(14):
   u=(j-6.5)*1.096
   beam((u-.22,-1.261,4.631),(u+.205,-1.261,5.262),.083,'深铝',.047)
   beam((u+.205,-1.261,4.631),(u-.22,-1.261,5.262),.083,'深铝',.047)
  box(-1.217,2.112,.069,11.342,.188,3.276,'新海红面砖')
  entry(-.737,1.946,.158,5.622,3.099,6)
  for x in [-4.861,2.304]:luminaire(x,-.27,3.141,4.884,.955,.086)
  slab(roundrect(10.746,-2.524,5.868,1.047,.207),.077,.276,'暗红石','土壤')
  for i in range(18):
   for y in [-2.343,-2.698]:orb(8.056+i*.311,y,.468,.217,.221,.211,'金菊',6,4,noise=.17)
def make():
 profile();shell();auditorium();eastern();library_entrance();observatory()
