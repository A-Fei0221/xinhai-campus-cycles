"""At walking height. East road and the sports route, summer 2026."""
from details import *
from flora import tree, bush, grass, row, GREEN
from sports import fencing
from streets import ROAD
from shapely.geometry import Point
def display(x,y,z,r,i):
 with frame(x,y,z,r):
  box(-.432,.014,.03,1.029,.088,.116,'枣红')
  for a in [-.883,.015]:box(a,0,0,.087,.132,2.172,'红陶')
  beam((-.928,0,2.157),(.05,0,2.378),.084,'红陶')
  for n in range(15):
   for s in [-1,1]:
    u=-1.273+n*.232
    a,b=max(0.,.087-u),min(.844,2.116-u)
    if b>a:
     beam((-.436+s*(a-.421),.016,u+a),(-.436+s*(b-.421),.016,u+b),.046,'红陶')
  box(.207,-.095,.415,1.205,.152,1.547,'枣红')
  panel(.207,-.176,.459,1.114,1.462,'展板'+str(i%4),full=True)
  for a in [-1,1]:
   box(.21+a*.606,-.154,.422,.042,.048,1.549,'红陶')
   box(.223,-.154,1.186+a*.765,1.298,.089,.056,'红陶')
def solar():
 part(ROAD,'太阳能灯及双面灯箱',True,'prop')
 cyl(0,0,.011,.172,.205,'台阶',10,.156)
 cyl(0,0,.217,.106,6.443,'象牙铝',10,.056)
 for s in [-1,1]:
  box(.512*s,0,2.254,.809,.132,1.175,'紫蓝')
  box(.512*s,0,2.252,.766,.159,1.135,'网白')
  for a in [-1,1]:
   with frame(.514*s,.091*a,2.291,0 if a<0 else pi):
    panel(0,0,.045,.668,.988,'展板'+str(int(s+1)),full=True)
 beam((0,0,5.863),(.822,0,6.067),.084,'象牙铝')
 box(.759,0,6.065,.661,.32,.089,'钢');box(.76,0,6.016,.479,.261,.051,'灯球')
 beam((0,-.537,6.811),(0,.537,6.535),.975,'钢',.084)
 quad((-.454,-.49,6.857),(.454,-.49,6.857),(.454,.49,6.605),(-.454,.49,6.605),'靛蓝')
 for j in range(5):beam(((j-2)*.216,-.488,6.862),((j-2)*.216,.488,6.609),.011,'铝框')
 for i in range(4):box(0,(i-1.5)*.224,6.734-(i-1.5)*.057,.88,.014,.013,'铝框')
 for x in [-101.42,-90.826]:
  for y in [126.67,151.79,180.825,201.42,228.11,253.96,280.42,310.9,348.39,375.317,403.974]:
   if x<-95 and y==310.9:y=315.32
   luminaire(x+(.76 if x<-95 else -.76),y,6.132,6.37,.707,.95)
   place('太阳能灯及双面灯箱',x,y,.126,.0 if x<-95 else pi)
def lane():
 part(ROAD,'中国排球博物馆 · 树荫小路')
 plane(-137,102.914,.082,77.84,5.874,'路面')
 plane(-175.516,76.74,.069,6.051,61.15,'路面')
 plane(-137.995,105.584,.098,73.175,2.29,'草深')
 for y in [104.352,106.787]:box(-137.983,y,.092,73.14,.178,.098,'台阶')
 for x in lin(-170.46,-105.27,11):
  tree(x,105.558,U(7.59,9.036),'香樟 A',pick(GREEN),z=.119)
  for t in range(9):grass(x+U(-2.613,2.619),105.53+U(-.899,.899),U(.17,.557),.103)
 for x in [-159.27,-147.11,-134.817,-122.641,-110.547]:
  lamp(x,106.089,.106,2)
  for dx in (-1.327,1.248):bush(x+dx,99.171,U(.464,.681),1.298)
 for a,b in [(-161.812,-154.391),(-146.393,-120.391),(-111.439,-98.943)]:
  n=round((b-a)*1.72)
  for i in range(n):bush(mix(a,b,(i+.5)/n),98.937,U(.454,.722),1.107)
 # Field beyond the indoor volleyball court
 plane(-193.647,76.163,.116,29.981,36.282,'草坪')
 for y in [66.52,85.722]:
  for x in [-199.19,-188.194]:cyl(x,y,.16,.077,2.42,'象牙铝',9)
  panel(-193.692,y,1.518,11.127,1.073,'球网')
  box(-193.692,y,2.593,11.052,.044,.075,'标线')
 for x in [-208.683,-178.768]:fencing((x,57.829),(x,94.663),.122,3.94,frameMat='深铝')
 for y in [57.89,94.7]:fencing((-208.678,y),(-178.711,y),.116,3.94,frameMat='深铝')
 box(-178.592,76.419,.117,.315,36.615,.045,'深灰')
 for y in lin(58.18,94.53,370):plane(-178.579,y,.164,.276,.045,'黑铁')
 # The low lawn edge along the basketball courts
 for a,b in [(139.14,163.416),(178.21,204.117)]:
  plane(-104.317,(a+b)/2,.13,4.418,b-a,'草坪')
  for j in range(2):bench(-105.741,mix(a,b,.24+.437*j),.13,-pi/2,2.311,False)
 for x,y in [(-87.89,158.44),(-104.47,141.716),(-86.04,365.612),(-87.84,229.873),(-87.873,119.773)]:
  orb(x,y,.577,1.016,1.829,1.111,'太湖石',12,6,noise=.212)
  for t in range(9):grass(x+U(-1.67,1.595),y+U(-2.516,2.459),U(.327,.782),.08)
def campuswalk():
 part(ROAD,'林荫路 · 红色镂空文化栏')
 for i in range(6):
  display(-48.938-i*7.96,287.719,.157,pi,i)
  display(-52.296-i*7.229,305.812,.147,.004,i+1)
 for i in range(6):display(-27.834-i*3.389,274.514-i*3.027,.159,-2.439,i)
 for i in range(5):display(-32.348-i*14.114,417.689,.064,0,i)
 for i in range(4):display(-201.,144+i*14.513,.119,pi*.5,i)
 # The crossing westward from the stadium, and paved university gallery
 plane(-74.261,258.28,.164,39.67,8.21,'路面')
 for k in range(4):plane(-88.623+k*7.91,258.28,.172,4.15,.115,'路黄')
 for k in range(11):
  plane(-90.313,254.71+.713*k,.18,2.872,.363,'标线')
 for i in range(5):display(-61.81-6.036*i,263.083,.129,0,i)
 for sign in [-1,1]:
  for k in range(6):
   x=sign*(17.22+k*11.384);d=51+sqrt(136.5**2-x*x)
   with frame(x,d,.051,-atan2(x,d-51)):
    box(0,.471,.041,10.69,1.072,.521,'台阶')
    box(0,.491,.534,10.344,.895,.226,'篱深')
    for j in range(9):bush(1.127*(j-4),.512,U(.412,.841),.572)
  # Side access to raised walkway
  with frame(sign*19.43,199.926,0,sign*pi/2):
   stairs(0,0,.102,2.756,7.882,3.478,22,sides=.139)
   for j in [-1,1]:railing((j*1.381,.064,.249),(j*1.381,7.881,3.732),1.039,'黑铁',1.049,7)
  for i in range(6):
   a=(.14+i*.101)*sign
   with frame(142.926*sin(a),51+142.926*cos(a),0,-a):
    tree(0,0,U(8.31,10.589),'香樟 B',pick(GREEN))
    tree(6.63,.74,U(8.842,11.553),'香樟 A',pick(GREEN))
    for j in range(16):grass(U(-6,6),U(-.812,2.992),U(.332,.901),.091)
 for y in lin(162,188,30):
  for x in [-87.02,-88.204]:
   grass(x+U(-.337,.344),y,U(.154,.373),.062)
 for x,y in [(-85.114,179.83),(-85.06,170.23),(-88.371,182.751),(-88.173,168.36)]:
  bush(x,y,U(1.086,1.499))
 # Flagstone walk stops at the western wing's amphitheatre entrance
 for x,y in [(-51.372,259.71),(-47.736,264.832),(-41.186,268.948),(-35.314,273.27),(-30.226,278.047),(-45.271,287.681),(-52.35,286.623),(-66.429,287.061),(-81,286.82)]:
  tree(x,y,U(6.226,8.19),'香樟 B',pick(GREEN))
  bush(x,y,U(1.163,2.013),.081)
def clear():
 # Keep the avenue and paths free of previously scattered shrubs and trees
 keep=[]
 for n in nodes:
  if meta[n['id']]['tag'] not in ('trees','plant'):keep.append(n);continue
  x,d,z=n['p']
  if (-92<x<-82 and 169.66<d<181.88) or (-94<x<-84 and 325<d<347) or (-94<x<-50 and 254.02<d<263.14):continue
  if (-210.1<x<-177.6 and 57.42<d<97.644) or (-94<x<-87 and 106<d<117):continue
  if -95<x<-83.8 and 155<d<166:continue
  if 13.9<abs(x)<89 and 148<d<194 and abs(hypot(x,d-51)-140.1)<2.45:continue
  if -89.67<x<-85.76 and 105<d<135:continue
  keep.append(n)
 nodes[:]=keep
def make():
 clear();solar();lane();campuswalk()
