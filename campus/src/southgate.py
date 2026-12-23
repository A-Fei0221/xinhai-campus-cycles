"""South entrance as seen from the street in the school TV's June footage.
The two open lanes and the central sign are deliberately independent.
"""
from details import *
from identity import badge
G='14  南门 · 围墙'
def light_ball(x,y,z):
 box(x,y+.191,z-.197,.509,.277,.409,'深铝')
 box(x,y+.043,z-.199,.42,.083,.4,'古铜')
 orb(x,y-.035,z,.204,.185,.204,'灯球',18,10)
 luminaire(x,y-.233,z,3.156,.742,.16)
def gatehouse(s):
 # Coordinates here look north, as in the June aerial approach.
 with frame(8.439*s,0,0):
  box(0,0,.079,2.871,3.781,.156,'深石')
  # Curved glass wrap with a white apron and a white fascia above.
  for h,d,mat in [(.19,.704,'瓷白'),(.882,1.264,'车窗'),(2.14,1.044,'瓷白')]:
   slab(roundrect(0,.026,3.313,3.689,.733),h,d,mat,mat)
  for d in (-1.081,-.14,.831,1.162):
   for x in (-1.657,1.657):box(x,d,.89,.042,.057,1.264,'深铝')
  for a in (-1,1):
   for d in (-1.12,1.161):
    for t in (0.407,1.07):
     box(a*(.927+.735*cos(t)),d+(-1 if d<0 else 1)*.743*sin(t),.885,.042,.043,1.241,'钢')
  slab(roundrect(0,.026,3.386,3.731,.756),.083,.113,'暗红石')
  slab(roundrect(0,.026,3.374,3.75,.773),3.165,.074,'浅石','楼顶')
  for side in [-1,1]:
   with frame(0,side*1.877,0,0 if side<0 else pi):
    box(0,0,.085,2.037,.435,5.388,'新海红面砖')
    box(0,.019,5.461,2.171,.519,.111,'瓷白')
    box(0,.014,5.568,2.187,.532,.035,'灰瓷')
    box(0,-.211,.092,2.064,.061,.194,'暗红石')
    if side<0:
     light_ball(-s*.784,-.416,4.862)
     window(s*.139,-.232,.764,.924,1.146,2,1,'灰窗','象牙铝',True,2)
     for x in (-.37,.323):
      box(x,-.24,2.281,.624,.035,.357,'深铝')
      panel(x,-.262,2.295,.58,.313,'钢',.946)
     box(-s*.68,-.249,1.218,.499,.075,.681,'深铝')
     panel(-s*.68,-.292,1.243,.46,.626,'网白')
     for j in range(5):panel(-s*.68,-.295,1.351+j*.082,.328,.017,'蓝灰门')
    else:light_ball(-s*.784,-.416,4.858)
  box(-s*1.023,.009,4.648,.187,3.996,.351,'瓷白')
  box(s*.913,.031,4.644,.168,3.994,.361,'瓷白')
  for j in range(7):box(0,(j-3)*.504,4.71,1.981,.136,.217,'浅石')
  box(-s*1.878,-.016,1.967,.551,3.298,.123,'深石')
  for d in [-1.322,0,1.322]:
   box(-s*1.759,d,2.071,.211,.044,.271,'铝框')
   box(-s*1.708,d,1.02,.109,.114,.11,'钢')
  for d in [-1.14,1.14]:box(-s*1.903,d,1.937,.23,.566,.032,'暖灯')
def leaf(x1,x2,amount):
 # A pleated electric gate, open by varying amounts as seen from the street.
 n=12;w=(x2-x1)*amount/n
 with frame(x1,-.071,.0):
  for i in range(n+1):
   x=w*i
   for z in [.245,1.354]:box(x,0,z,.043,.522,.051,'铝框')
   for s in (-1,1):
    box(x,.223*s,.169,.047,.052,1.206,'亮钢')
    if i<n:
     beam((x,s*.184,.261),(x+w,s*.184,1.283),.032,'亮钢',.033)
     beam((x,s*.148,1.283),(x+w,s*.148,.261),.031,'钢',.031)
     post((x+w/2,.136*s,.766),(x+w/2,.208*s,.766),.026,'黑铁',7)
    if i%2==0:post((x,.176*s,.174),(x,.272*s,.174),.093,'轮胎',8)
  u=n*w+.136*(1 if w>0 else -1)
  box(u,0,.143,.238,.569,1.265,'深铝')
  box(u,-.289,.96,.17,.014,.225,'车窗')
  box(u,0,1.406,.251,.602,.053,'铝框')
  for y in [-.219,.218]:box((x2-x1)/2,y,.079,abs(x2-x1),.021,.006,'深铝')
def wicket():
 part(G,'南门 · 右侧值班室旁单通道闸机')
 # Two sides of one passage, directly beside the right guard booth.
 for x in [5.282,6.445]:
  box(x,.047,.079,.191,1.279,.846,'钢')
  box(x,.047,.922,.218,1.283,.098,'深铝')
  box(x,-.257,1.019,.131,.164,.221,'板框')
  panel(x,-.349,1.055,.103,.139,'车窗')
  box(x,-.599,.799,.129,.017,.028,'出口绿')
 for x in [5.609,6.117]:box(x,.047,.286,.446,.041,.557,'浅玻璃')
def make():
 part(G,'南门 · 红色校名牌')
 with frame(0,418.54,0,pi):
  plane(0,-2.152,.076,44.812,13.11,'路面')
  plane(0,-7.783,.062,54.171,5.12,'灰铺装')
  # Burgundy freestanding nameboard, left shield and interrupted white line.
  box(0,.191,.075,4.963,1.438,.092,'深石')
  box(0,.191,.158,4.916,1.383,.503,'暗红石')
  box(0,.194,.663,4.958,1.428,.075,'瓷白')
  box(0,.195,.739,4.943,1.419,.994,'暗红石')
  box(0,.19,1.732,4.97,1.439,.039,'暗红石')
  for j in range(-3,4):box(j*.615,.195,1.773,.013,1.446,.007,'铝框')
  badge(-2.048,-.544,1.277,.309,.033)
  from inscription import title,smallscript
  title(.083,-.518,1.212,.375,.409,False,.031)
  smallscript(2.124,-.518,1.203,.103)
  wicket()
  part(G,'南门 · 四组可伸缩门')
  leaf(-2.517,-6.529,.308)
  leaf(2.517,5.089,.421)
  for s in [-1,1]:
   part(G,'南门 · 四组可伸缩门')
   leaf(s*15.34,s*10.268,.389)
   part(G,('西侧' if s<0 else '东侧')+' · 南门值班室')
   gatehouse(s)
   part(G,'南门 · 错落红砖墙与球灯')
   for j,(x,w,h) in enumerate([(16.589,2.089,5.297),(18.34,1.792,4.085),(19.891,1.593,2.86),(21.29,1.257,1.891)]):
    y=-j*.643
    box(x*s,y,.076,w,1.08,h,'新海红面砖',1 if j%2==0 else .939)
    box(x*s,y,.085,w+.014,1.125,.174,'暗红石')
    box(x*s,y,h+.076,w+.099,1.141,.091,'瓷白')
    box(x*s,y,h+.167,w+.15,1.16,.035,'灰瓷')
    light_ball((x-.616)*s,y-.76,h-.391)
    if not j:
     box(s*(x-.527),y-.562,1.72,.368,.026,.531,'象牙铝')
     panel(s*(x-.527),y-.583,1.789,.272,.302,'门天蓝')
   for k in [1,-1]:
    luminaire(s*8.432,k*2.611,2.983,4.011,.88,0)
   for j in range(5):
    plane((16.534+j*.784)*s,5.406,.087,.425,3.437,'标线')
  # Crossing continues out to the street, separated from the gate apron.
  for j in range(-15,16):
   plane(0,-22.618+j*.794,.012,10.627,.417,'标线')
  for a in [-1,1]:
   x=11.743*a
   for yy in (-12.48,-19.005):plane(x,yy,.089,10.804,.114,'路黄')
   for xx in [-5.347,5.347]:plane(x+xx,-15.746,.088,.116,6.56,'路黄')
   for k in (-1,1):beam((x-5.38,-15.74+k*3.206,.084),(x+5.38,-15.74-k*3.206,.084),.118,'路黄',.008)
 part(G,'普爱石两侧 · 校园长廊')
 for s in [-1,1]:
  for k in range(10):
   with frame(s*18.678,370.713+3.748*k,.106,-s*pi/2):
    box(0,0,.527,3.748,.187,1.81,'深铝')
    for u in [-1.845,1.845]:
     box(u,0,0,.092,.201,2.39,'钢')
     box(u,0,.047,.123,.23,.115,'深石')
    panel(0,-.1,.612,3.536,1.681,'院口展板' if k%2==0 else '校园展板',full=True)
    box(0,0,2.344,3.772,.673,.107,'浅灰')
    box(0,-.319,2.307,3.746,.046,.043,'暖白')
