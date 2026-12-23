"""Four-storey school blocks, twin stairs and the stepped campus forum."""
from details import *
from identity import badge
H=3.58
F=4.104
GH='04  校友桥 · 求实广场'
COURSES=[('登高',1,257.5),('修远',1,336.25),('凌云',-1,336.25)]
import courtyard as ct
def forum():
 cy=295.64
 part(GH,'校友桥 · 高架平台')
 # Raised spine continues the main building's through-hall
 deck=unary_union([rect(-11.62,191.38,11.62,357.74),rect(3.6,235.01,32.34,278.98),rect(5.419,313.981,32.341,358.713),rect(-32.341,313.981,-5.419,358.713),sector(0,cy,21.56,48.69,-pi*.507,1.038*pi,108)])
 apron=cpoly(0,cy,21.747,144)
 deck=deck.difference(unary_union([apron,sector(0,cy,0,65,1.031*pi,1.442*pi,32)]))
 # Subtract the light wells from the elevated plaza, including the portion
 # where the original circular apron overlaps the wings in plan.
 for name,sg,center in COURSES:
  deck=deck.difference(ct.court_void(sg,center))
 # Full walls at the sunken court, open arches below the raised walk
 slab(deck,H-.448,.448,'瓷白','广场砖',bottom=True)
 support=deck.intersection(rect(-80,234.96,80,361)).buffer(-.129)
 support=support.difference(rect(-57,310.11,57,361)).difference(rect(11.58,234.8,33.11,266.45))
 slab(support,.122,H-.568,'瓷白','水泥')
 part(GH,'教学区 · 桥下连通廊')
 ct.undercroft(GH,deck)
 part(GH,'校友桥 · 高架平台')
 for side in [-1,1]:
  for yy in range(196,233,6):
   box(10.751*side,yy,.075,.627,.629,H-.535,'瓷白');box(10.751*side,yy,.08,.635,.637,1.526,'深灰')
   box(10.751*side,yy,.073,.865,.874,.383,'台阶')
  for i,j in [(192.76,234.94),(355.87,357.89)]:
   railing((11.527*side,i,H),(11.527*side,j,H),1.07,'黑铁',1.728,9)
  for j in range(8):
   xx=10.54*side;yy=195.802+j*5.5
   planter(xx,yy,H,.576)
  for i in range(5):box(10.224*side,199.1+6.1*i,.185,.25,5.51,.255,'钢')
  box(11.52*side,212.021,2.856,.267,40.613,.303,'瓷白')
  box(11.608*side,212.01,3.192,.198,40.633,.202,'铝框')
  for k in (2.41,8.17):plane(side*k,216.287,H+.007,.167,48.23,'深石')
 for i in range(6):
  box(0,196.46+i*6.631,2.741,21.89,.378,.4,'水泥')
  for j in [-1,0,1]:box(j*6.9,196.329+i*6.631,2.611,1.623,.34,.137,'灯球')
 # West exit and railings
 for j in range(18):
  a=(j-9)*.04;b=(j-8)*.04
  r=48.436
  if -3<=j-9<3:continue
  railing((r*cos(a),cy+r*sin(a),H),(r*cos(b),cy+r*sin(b),H),1.07,'黑铁',1.928,8)
 for j in range(21):
  ring(0,cy,.149+j*(H-.149)/21,48.281+(20-j)*.371,48.694+(20-j)*.371,'台阶',-.122,.122,12,h=(H-.149)/21)
 for a in [-.122,.122]:
  railing((48.521*cos(a),cy+48.521*sin(a),H),(56.21*cos(a),cy+56.21*sin(a),.27))
 plane(72.186,cy,.142,39.11,13.76,'广场砖')
 # The practice court has a paved approach from the side and no blind end
 for a in [pi-.151,pi-.32]:
  railing((48.451*cos(a),cy+48.451*sin(a),H),(48.451*cos(a+.163),cy+48.451*sin(a+.163),H),1.043,'黑铁',1.46,6)
 with frame(-48.652,299.671,0,-pi/2):
  stairs(0,-8.443,.146,7.083,9.221,H-.146,22,sides=.25)
  for sign in [-1,1]:railing((sign*3.642,-8.448,.281),(sign*3.642,.738,H+.103),1.09,'黑铁',1.642,7)
 part(GH,'求实广场 · 下沉剧场')
 # A radial opening faces the eastern gardens.
 cyl(0,cy,.027,14.15,.148,'广场砖',106)
 for r in (6.61,12.715,13.74):ring(0,cy,.183,r-.093,r+.093,'深石',n=96)
 for i in range(16):
  a=i*tau/16
  strip(circle(0,cy,6.77,1,a,a)[:1]+[(13.62*cos(a),cy+13.62*sin(a))],.182,.073,'灰铺装')
 for i in range(8):
  a=i*pi/4
  t=(0,cy,.186);v=(6.56*cos(a),cy+6.56*sin(a),.186)
  p=(1.59*cos(a+pi/8),cy+1.59*sin(a+pi/8),.186);q=(1.59*cos(a-pi/8),cy+1.59*sin(a-pi/8),.186)
  face([t,v,p],'深灰');face([q,v,t],'灰铺装')
 for j in range(22):
  ri=13.994+.31*j+(.947 if j>=11 else 0)
  inc=(H-.175)/22;z=.175+inc*j
  w=.311+(.947 if j==10 else 0)
  ring(0,cy,z,ri,ri+w,'台阶',-pi*.557,pi*1.031,n=104,h=inc)
  ring(0,cy,z+inc+.002,ri,ri+.05,'浅石',-pi*.557,pi*1.031,n=104)
 # Raked garden beds on the amphitheatre stairs
 for a in [-.516,-.337,-.117,.106,.325,.54,.77,1.001]:
  with frame(0,cy,0,a*pi):
   for s in [-1,1]:
    beam((14.28,1.121*s,.493),(21.817,1.414*s,H+.218),.214,'门台',.499)
   for k in range(6):
    a,b=14.186+1.271*k,14.186+1.271*(k+1)
    z1,z2=.777+.562*k,.777+.562*(k+1)
    r1,r2=1.091+.047*k,1.091+.047*(k+1)
    mat='篱绿' if abs(a-14.186)>.001 else '篱深'
    quad((a,-r1,z1),(b,-r2,z2),(b,r2,z2),(a,r1,z1),mat)
    for sign in (-1,1):
     quad((a,sign*r1,z1-.511),(b,sign*r2,z2-.511),(b,sign*r2,z2),(a,sign*r1,z1),mat)
    if k==0:box(a,0,.19,.145,r1*2,.578,mat)
    if k==5:box(b,0,H-.06,.145,r2*2,.555,mat)
   box(21.778,0,H-.493,.311,2.946,.686,'门台')
 for a in [-.438,-.216,0,.237,.49,.697,.953]:
  with frame(0,cy,0,a*pi):
   for r in [25.8,36.66]:
    if r>32.1 and abs(cos(a*pi))>.66:continue
    box(r,0,H,.987,8.786,.411,'台阶')
    box(r,0,H+.417,1.187,8.967,.104,'浅石')

 part(GH,'校友桥 · 校史墙与铭文')
 for a in [1.031,1.443]:
  with frame(0,cy,0,a*pi):
   for j in range(22):
    x=13.994+.31*j+(.947 if j>=11 else 0)
    wid=.312+(.947 if j==10 else 0)
    box(x+wid*.5,0,.129,wid,.208,.139+(H-.175)*(j+1)/22,'台阶')
   box(22.092,0,.132,1.451,.57,H-.116,'浅石')
  with frame(0,cy,0,a*pi):
   pos=33.65 if a==1.031 else 35.217
   sg=-1 if a==1.031 else 1
   with frame(pos,0,0,pi if sg<0 else 0):
    box(0,0,.153,25.09,.644,H-.11,'瓷白')
    box(0,-.329,.14,25.024,.191,.385,'深石')
    box(0,-.344,3.339,25.137,.158,.247,'暖白')
    for j in range(9):
     box((j-4)*3.052,-.397,.521,.024,.1,2.823,'浅灰')
    railing((-12.564,-.019,H),(12.547,-.019,H),1.137,'黑铁',1.68,9)
    if sg>0:
     text3('新海中学校友桥',3.964,-.414,2.597,.84,'枣红','brush',1.164,.032)
     text3('一九三〇   普爱 行健',4.021,-.421,1.465,.391,'深灰','kai',1.43,.017)
     for j in range(4):
      t=1.21+j*.243
      for x in range(16):
       x1=-10+.57*x; x2=x1+.57
       beam((x1,-.467,t+.576*sin(pi*x/16)),(x2,-.467,t+.576*sin(pi*(x+1)/16)),.11,'浅灰')
    else:
     box(0,-.345,.84,22.412,.247,2.11,'暗红石')
     for k in range(32):
      h=U(.29,1.4);x=-10.1+.643*k
      box(x,-.543,1.032,.55,.22,h,'绯瓦')
      for j in range(2):box(x-.159+.34*j,-.658,1.213,.109,.038,h*.75,'门红砖')
     text3('普爱',-4.656,-.694,1.935,1.191,'金字',step=1.212)
     text3('行健',5.148,-.694,1.935,1.191,'金字',step=1.212)
 # Eastern exit links the forum to the track, north stair connects to the bridge
 slab(Polygon([(-4,288),(-4,303.84),(-96.6,305.871),(-96.6,287.844),(-48,285.165),(-48,237.922),(-7,237.922)]),.023,.115,'石板')
 for s in [-1,1]:
  railing((s*12.25,358.45,H),(s*28,358.45,H),1.063,'黑铁',1.626,6)
  with frame(13.31*s,354.231,0,pi/2 if s<0 else -pi/2):bench(0,0,H,0,3.28)
 for x,y,r in [(-31.36,276.45,0),(-22.21,263.5,.2),(-43.1,276,0),(-55.136,289.258,0)]:
  lamp(x,y,.159,1,r)
 part(GH,'南广场 · 折返台阶')
 with frame(0,368.58,0,pi):
  for s in [-1,1]:
   stairs(6.126*s,0,.151,10.77,10.927,H-.151,22,sides=.33)
   railing((11.795*s,0,.261),(11.795*s,10.927,H+.19),1.079,'黑铁',1.421)
   for xx in (1.029,6.138):
    railing((s*xx,0,.261),(s*xx,10.927,H+.19),1.069,'黑铁',1.426,7)
   for j in range(2):
    box(6.18*s,10.78+1.881*j,H-.24,1.486,.198,.22,'台阶')
  beam((0,.109,.437),(0,10.818,H+.18),1.423,'篱绿',.465)
  for i in range(18):box(0,.424+i*.607,.149,1.457,.621,.441+i*.176,'台阶')
 for name,s,yc in COURSES:
  if s>0 and yc<290:
   railing((11.66,235.26,H),(17.37,235.26,H),1.078,'黑铁',1.63,8)
   railing((24.241,235.26,H),(28.1,235.26,H),1.078,'黑铁',1.63,8)
   with frame(20.81,224.768,.135):stairs(0,0,0,6.43,10.252,H-.135,21,sides=.266)
 for i in range(9):
  for x in [-4,4]:plane(x,201.506+i*5.041,H+.009,6.47,.096,'灰铺装')
def make():
 import lessons
 ct.school_palette();lessons.palette();lessons.templates()
 forum()
 import limestone;limestone.make()
 for i,(a,b,c) in enumerate(COURSES):ct.schoolhouse(a,b,c,i)
