"""Paved courts, paths and streets following the north-gate coordinate system."""
from details import *
from identity import badge
from sports import fencing
ROAD='13  校内路网 · 铺地'
EDGE='14  南门 · 围墙'
OUT='15  苍梧路 · 周边街景'
def walkway(ps,w,m='步道',h=.104,r=.214):
 l=LineString(ps).buffer(w/2,quad_segs=5,cap_style='flat',join_style='round')
 if r>0:l=l.buffer(r,quad_segs=4).buffer(-r,quad_segs=4)
 slab(l,.011,h-.011,'台阶',m)
def avenue(x,y1,y2,w,lamps=True,two=True):
 l=y2-y1
 with frame(x,(y1+y2)/2):
  plane(0,0,.043,w,l,'路面')
  if two:
   for j in range(int(l//9)):plane(0,-l/2+j*9+3.653,.062,.117,4.621,'路黄')
  for s in [-1,1]:
   plane((w/2-.323)*s,0,.059,.093,l,'标线')
   # Interrupt both the curb and sidewalk at the stadium approach.
   spans=[(0,l)]
   if x==-96.159 and s<0 and y1<310.325<y2:
    spans=[((307.15-y2)/2,307.15-y1),((313.5-y1)/2,y2-313.5)]
   for yc,span in spans:
    box((w/2+.097)*s,yc,.038,.224,span,.135,'台阶')
    plane((w/2+1.449)*s,yc,.122,2.472,span,'步道')
   if lamps and x!=-96.159:
    for j in range(int(l//25)):
     if s>0 or not two:
      lamp(s*(w*.5+.676),-l*.5+(j+.5)*25,.133,2)
def zebra(x,y,w,r=0):
 with frame(x,y,.091,r):
  n=int(w/.72)
  for i in range(n):plane((i-(n-1)*.5)*.72,0,0,.392,2.973,'标线')
  for s in [-1,1]:plane(s*w*.254,s*2.41,0,w*.482,.203,'标线')
def parking(x,y,s=1):
 with frame(x,y):
  slab(roundrect(0,0,57.98,75.413,2.7),.011,.05,'台阶','灰铺装')
  for i,yy in enumerate([-29.48,-17.119,-8.06,3.761,12.874]):
   for j in range(17):plane(s*(j*2.786-21.376),yy,.082,.084,5.383,'标线')
   for j in range(16):
    xx=s*(j*2.786-19.983)
    box(xx,yy+2.116,.064,1.747,.132,.176,'深灰')
    for k in [-.538,.538]:plane(xx+k,yy+2.116,.246,.487,.137,'路黄')
   plane(.917*s,yy+2.72,.079,44.637,.104,'标线')
  for z,yy in enumerate([-36.084,-12.64,8.292,34.668]):
   for a in [-1,1]:
    xx=a*11.824
    slab(roundrect(xx,yy,20.066,2.852,.976),.062,.175,'台阶','草坪')
    slab(roundrect(xx,yy,19.47,2.291,.888),.237,.342,'篱绿')
    if yy<-25:lamp(a*20.191,yy,.292,0)
  for xx in [-25.055*s,25.057*s]:plane(xx,-7.069,.075,4.477,54.11,'路面')
  for yy in [-23.48,-2.143,19.212]:plane(0,yy,.074,50.334,5.59,'路面')
  for j in range(3):
   slab(roundrect(-s*25.095,-31.914+j*22.26,6.85,8.67,2.68),.086,.12,'台阶','草坪')
def greenIsland(x,y,w,d,c='篱绿',r=1.25):
 shape=roundrect(x,y,w,d,r)
 slab(shape,.061,.167,'浅石','草坪')
 if c:
  slab(shape.buffer(-.276,quad_segs=4).difference(shape.buffer(-1.23,quad_segs=4)),.229,.483,c)
def landscape():
 part(ROAD,'本部 · 草地基底与前场铺地')
 # A continuous ground, with cut-outs for the two water bodies
 plane(3,209.67,-.011,449.95,426.76,'草坪')
 plane(0,2.7,.019,158.71,15.491,'广场砖')
 plane(0,-8.437,.017,60.402,22.187,'灰铺装')
 slab(Polygon([(-31.235,-37.938),(31.235,-37.938),(24.724,-2.39),(-24.724,-2.39)]),-.019,.063,'台阶','门前铺装')
 for a in [-1,1]:
  strip([(a*28,-37.31),(a*23.66,-16.64),(a*23.662,-4.28)],.052,.348,'深石')
  for xx in [18.17,22.817]:
   strip([(a*xx,-37.28),(a*xx,-4.403)],.053,.175,'台阶')
  for j in [7.77,14.46]:plane(a*j,-18.867,.055,.096,32.03,'台阶')
  parking(47.2*a,43.347,a)
  for y in [5.435,19.98,41.193,62.545,80.374]:
   plane(18.738*a,y,.086,6.111,5.338,'路面')
  # Graceful tree islands either side of the last part of the approach
  greenIsland(44.32*a,70.531,38.882,20.48,'篱深',5.357)
  greenIsland(20.1*a,71.634,6.966,17.361,'篱绿',2.782)
  for y in ([11.69,30.55,51.89] if a>0 else [30.55,51.89]):greenIsland(17.87*a,y,4.094,10.765,'篱绿',1.954)
  for yy in [17.895,39.39,61.732]:lamp(72.715*a,yy,.078,1)
  for j in range(3):
   greenIsland((32.41+j*17.325)*a,3.89,15.37,5.09,'篱绿',2.016)
 # Library and fieldhouse plazas
 plane(124.711,60.139,.031,95.652,116.423,'石板')
 plane(-124.218,54.315,.029,98.268,104.183,'广场砖')
 plane(-187.814,78.615,.011,41.781,43.062,'灰铺装')
 plane(-158.064,153.411,.048,112.112,114.773,'步道')
 for s in [-1,1]:
  for k in range(15):
   box(s*76.88,8.373+k*4.619,.049,1.84,4.23,.156,'浅石')
   box(s*76.88,8.373+k*4.619,.204,1.527,4.02,.36,'篱绿')
 # Arcing plaza wings turn into tree-lined lawns
 for side in [-1,1]:
  plane(62.5*side,108.371,.073,58.55,5.521,'步道')
  for j in range(6):
   pos=side*(32.16+j*10.526)
   orb(pos,109.161,.543,1.768,1.951,1.212,'篱深',9,6,noise=.183)
  for j in [2,4]:lamp(side*(37.764+j*8.76),106.46,.174,0)
  slab(Polygon([(side*x,y) for x,y in [(46.124,112.28),(86.61,112.28),(86.61,135.382),(73.71,136.682)]]),.016,.082,'台阶','草坪')
  walkway([(87*side,108.97),(84.65*side,121.38),(79.7*side,133.997),(75.58*side,141.87)],4.35)
 part(ROAD,'校内环路 · 主干道')
 for sign in [-1,1]:
  x=96.159*sign
  avenue(x,106.01,209.515,9.087)
  avenue(x,219.353,413.201,9.062)
  if sign>0:avenue(174.122,216.826,410.419,6.244,True,False)
  for y in [110.146,206.388,223.152,293.477,369.943,408.913]:zebra(x,y,8.685)
  plane(96.15*sign,103.354,.091,9.061,9.62,'路面')
  plane(88.06*sign,103.417,.091,18.085,9.514,'路面')
 with frame(0,214.35,0,-pi/2):
  for a,b in [(-212.53,-101.37),(-91.43,91.4),(101.29,178.233)]:
   avenue(0,a,b,9.614,False)
  for x in [-96.411,96]:plane(0,x,.059,10.167,10.404,'路面')
  for y in [-104.221,-87.806,87.981,105.169]:zebra(0,y,8.746)
 for x in [-43.122,-65.013,-82.04,43.226,65.021,82.376,121.126,151.306]:lamp(x,208.337,.129,2)
 # Behind the administrative block
 for s in [-1,1]:
  points=[(s*140.35*sin(t),51+140.35*cos(t)) for t in lin(.094,.648,18)]
  walkway(points+[(91.858*s,162.754)],4.045,'路面',.137)
  # Covered road below the bridge
  plane(13.391*s,192.224,.151,8.822,6.721,'路面')
  walkway([(s*39.617,186.998),(s*48.926,200.022),(s*48.926,209.998)],2.976)
  plane(15.164*s,200.433,.056,6.982,18.19,'石板')
  plane(15.84*s,224.384,.056,8.246,19.111,'石板')
  box(13.53*s,201.997,.073,1.497,13.31,.347,'篱绿')
 # Access paths and paved apron along the high school wings
 part(ROAD,'南区 · 教学外廊和宿舍步道')
 for x,y in [(56.755,257.5),(56.755,336.25),(-56.755,336.25)]:
  plane(x,y,.081,68.47,54.256,'石板')
 for y in [230.2,282.014,311.826,362.77]:
  plane(64.67,y,.099,51.356,4.61,'步道')
 plane(69.831,295.416,.021,40,21.482,'草坪')
 for x in [-53.11,-80.45,47.25,80.36]:
  plane(x,386.873,.094,3.747,43.559,'步道')
 for sign in [-1,1]:
  walkway([(sign*22,390),(sign*40.23,381.273),(sign*66.843,392.857),(sign*90.77,389.892)],2.968)
  walkway([(sign*19.717,363.21),(sign*38.19,363.21),(sign*51.889,368.315),(sign*91.74,368.315)],4.323)
  if sign>0:walkway([(sign*82.874,227.21),(sign*60.32,221.01),(sign*27.877,227.51)],2.724)
 walkway([(-15.92,224.39),(-34,238.64),(-60.28,261.33),(-87.91,250.03),(-91.75,250.03)],5.48)
 walkway([(-91.741,220.38),(-60.28,261.33),(-60.28,292.977)],4.327)
 walkway([(-22,262.58),(-52.59,256.62),(-64.19,233.02),(-67.51,219.55)],2.973)
 for y in [258.917,347.37,-1]:
  if y>0:walkway([(91.79,y),(78.9,y)],3.121)
 for y,d in [(242.21,47.621),(281.27,23.162),(322.49,23.983),(372.576,72.58)]:
  plane(135.176,y,.081,67.596,d,'步道')
 plane(136.753,302.921,.021,62.89,10.239,'草坪')
 for y in [241.238,270.64,291.643,312.087,336.586,364.801,395.145]:
  plane(135.53,y,.104,65.151,4.248,'灰铺装')
 for x in [-214.176,-103.421]:
  plane(x,306.424,.028,3.947,192.128,'步道')
 for d in (224.396,412.92):plane(-155.169,d,.043,106.324,5.766,'步道')
 plane(-114.78,323.15,.032,3.202,160.402,'步道')
 plane(-105.661,323.14,.037,3.078,158.466,'步道')
 with frame(0,413.589):
  plane(0,0,.038,199.054,8.161,'路面')
  for k in range(-12,13):plane(k*7.844,0,.052,3.949,.122,'路黄')
 plane(0,389.96,.061,37.815,53.09,'路面')
 plane(0,365.46,.11,41.675,7.271,'广场砖')
 greenIsland(0,383.11,8.637,8.912,'篱绿',2.45)
 for x in [-14.42,14.42]:plane(x,397.71,.083,.144,15.881,'标线')
 zebra(0,412.76,31.26)
def wall(x,y,l,r=0):
 with frame(x,y,0,r):
  n=max(1,round(l/4.19))
  box(l/2,0,.035,l,.401,.596,'瓷白')
  box(l/2,0,.631,l,.487,.068,'台阶')
  for i in range(n+1):
   u=l*i/n
   box(u,0,.608,.423,.481,1.851,'红砖')
   box(u,0,2.459,.523,.573,.114,'瓷白')
   if i%4==1:
    box(u,0,2.573,.388,.378,.289,'灯罩')
    box(u,0,2.862,.484,.479,.112,'深铝')
  for z in [.72,2.016,2.24]:box(l/2,0,z,l,.059,.073,'黑铁',faces=53)
  for i in range(n*18):
   a=(i+.45)*l/(n*18)
   panel(a,0,.709,.048,1.603,'黑铁')
def boundary():
 import southgate
 southgate.make()
 part(EDGE,'校界 · 围墙与灯柱')
 for x,y,length1,a in [(-218.049,0,184.152,0),(33.187,0,192.038,0),(-218.066,0,420,pi/2),(225.364,0,420,pi/2),(-218,420,195.691,0),(22.39,420,202.391,0)]:
  wall(x,y,length1,a)
 part(OUT,'苍梧路 · 林荫道与过街线')
 # The bands outside campus are context, kept separate in the model
 plane(0,210,-.65,2639,2477,'远景')
 for y,w in [(-55,35),(441,25)]:
  with frame(0,y):
   plane(0,0,-.039,1144,w,'柏油')
   for side in [-1,1]:
    strip([(-529,side*.169),(510,side*.169)],-.019,.148,'路黄')
    for k in range(1,4):
     for j in range(-36,37):plane(j*10.683,side*k*w/8,-.005,5.198,.119,'标线')
    plane(0,side*w*.481,-.01,1024,.147,'标线')
    plane(0,side*(w/2+3.317),.008,1024,6.666,'步道')
    plane(0,side*(w/2+10.227),-.048,1024,7.182,'草深')
    for i in range(-10,11):
     if abs(i*30.115+20.524*side)>23:lamp(i*30.115+20.524*side,side*(w/2+.532),.021,4,pi/2)
   for x in ([-246.51,217.721] if y>0 else [0,244.88,-254.71]):
    zebra(x,0,w,pi/2)
  if y<0:
   plane(0,-16.71,-.046,542,34.11,'草深')
   for side in (-1,1):
    box(side*140.462,-27.363,-.016,213.141,4.181,.639,'篱深')
    plane(side*140.014,-5.229,.013,211.457,6.228,'步道')
    for u in range(12):lamp(side*(38.926+u*17.056),-8.276,.037,0)
  else:
   plane(0,425.556,-.064,528,10.773,'步道')
 for x,width in [(244,23),(-257,18)]:
  plane(x,196,-.072,width,1096,'柏油')
  for s in [-1,1]:
   plane(x+s*.166,196,-.035,.159,1096,'路黄')
   plane(x+s*(width*.5+2.325),196,-.052,4.65,1096,'步道')
   for j in range(-15,60):plane(x+s*(width*.245),j*9.869,-.029,.107,4.673,'标线')
 # Linear canal along the campus side of Cangwu Road
 for s in [-1,1]:
  plane(s*127.746,-17.206,.016,199.378,10.619,'绿水')
  for y in [-22.637,-11.81]:box(127.677*s,y,-.059,199.357,.621,.557,'水泥')
  with frame(111.511*s,-28.481,-.011):
   box(0,0,.07,17.061,2.816,.29,'台阶')
   box(0,0,3.15,16.255,2.63,.162,'铝框')
   for x in lin(-7.76,7.76,7):box(x,1.11,.139,.086,.147,3.036,'钢')
   for j in range(7):box((j-3)*2.218,1.131,.735,2.07,.11,2.076,'浅玻璃')
   for x in [-5.578,0,5.58]:bench(x,0,.358)
def anniversary():
 part(ROAD,'东侧林荫道 · 1930 与 2026')
 with frame(-87.62,175.767,.019,-pi/2):
  for side in [-1,1]:
   box(side*2.43,.056,0,3.422,.259,.119,'钢')
   number='1930' if side<0 else '2026'
   text3(number,side*2.479,.134,.685,1.51,'雪白','bold',.569,.245,shadow='紫蓝')
   text3(number,side*2.479,.144,.685,1.503,'白墙','bold',.569,.002,r=0)
   for j in range(3):
    x=side*(1.649+.874*j)
    beam((x,.153,.707),(x,.72,.04),.038,'钢')
  badge(0,-.211,.874,1.296,.233)
  for k in [-.236,.236]:box(k,.092,.03,.068,.091,.836,'钢')
def make():
 landscape();boundary();anniversary()
