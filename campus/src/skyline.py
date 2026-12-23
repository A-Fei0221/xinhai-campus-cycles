"""A removable, lower-detail city and hill context beyond the school grounds."""
from details import *
from flora import tree,row,leafcard,DIST,GREEN
CITY='20  城市背景 · 示意体块'
def tower(x,y,w,d,h,s=0,z=-.377):
 with frame(x,y,z,U(-.012,.012)):
  col=pick([(.912,.93,.915),(.952,.948,.945),(.758,.788,.807),(.801,.766,.728),(1.,.996,.997)])
  mat=['城市','高楼','公寓'][s]
  box(0,0,0,w,d,h,mat,col,faces=31)
  box(0,0,h,w+.241,d+.248,.657,'浅灰')
  box(.12*w,.04*d,h+.657,w*.384,d*.418,U(1.5,3.826),'浅灰')
  if h>30:
   for j in [-1,1]:
    box(w*.399*j,0,.31,1.031,d+.669,h+.727,'暖白',col)
    box(0,0,h-.325,w+.749,d+.795,.471,'白墙',col)
    box(-w*.258,j*d*.531,0,w*.244,d*.102,h+1.201,'城市',col)
   if s==1:
    for k in range(4):
     box((k-1.5)*w*.271,0,h+.317,.712,d+.522,3.988,'铝框')
    box(0,0,h+4.299,w*.981,d+.542,.375,'浅灰')
def hills():
 part(CITY,'港城远山 · 三重山脊',tag='hill')
 for j in range(3):
  n=261;layers=9;points=[];norms=[];uvs=[];cols=[];indices=[]
  for k in range(layers):
   t=k/(layers-1)
   for i in range(n):
    a=tau*i/(n-1)
    m=sin(5*a+.41*j)+.82*cos(3*a-6)+.72*cos(13*a+.71*j)+.31*sin(a*22-1)+.212*cos(a*43+1.17*j)
    h=(.208+.829*max(.0,-cos(a-.66))+.79*max(.0,cos(a+1.592)))*(.756+.184*m)*[152.,229.,345.][j]
    r=684+193*j+t*(361+121*j)+cos(a*9+5*j+t*3)*31
    z=-5.074+h*(t**1.34)+U(-.027,.027)*h
    x=r*cos(a);y=209+r*sin(a)
    points.append((x,y,z));norms.append(unit((-.39*cos(a)+.12*sin(33*a),-.41*sin(a),1.)))
    uvs.append((x*.006,y*.006))
    tint=.711+.247*t
    cols.append((.83*tint,.931*tint,tint))
    if k and i:
     t0=k*n+i;indices.extend((t0-n-1,t0-1,t0,t0-n-1,t0,t0-n))
  face(points,'远山',uvs,cols,norms,indices)
def plantbank():
 # A distant, cheaper crown for the skyline, viewed behind the perimeter trees.
 part(DIST,'远树 · 林带',True,'distant')
 post((0,0,-.51),(0,0,5.18),.19,'树皮',5,.139)
 for j in range(26):
  a=j*2.4;h=5.483+U(-1.52,2.22);r=U(.75,2.81)
  leafcard(cos(a)*r,sin(a)*r,h,a+1.72,U(-1.144,1.126),U(3.211,4.737),U(3.421,5.11),brightness=U(.485,.875),source=(0,0,5.866),roll=U(-1.17,1.119))
 def forest(x,y,w,d,n,h,corr=0):
  for i in range(n):
   a,b=(i+.5)/n,U(-.5,.5)
   xx=x+w*(U(-.5,.5) if corr!=1 else a-.5);yy=y+d*(b if corr!=2 else a-.5)
   v=U(h*.678,h*1.22)/9.85
   place('远树 · 林带',xx,yy,-.34,U(0,tau),(v,v,v*U(.781,1.337)),pick(GREEN))
 for s in [-1,1]:
  for y in [-9.559,-24.112]:
   row((s*37.2,y),(s*220.1,y),25,7.552,10.887,'香樟 A',.74,DIST)
  row((s*30.911,425.736),(s*218.736,425.635),26,8.232,12.813,'榉树',.673,DIST)
  for i in [0,1]:
   forest(s*196.21,-83.1-i*8.76,361.424,6.282,55,10.411,1)
   forest(s*207.13,463.73+i*11.264,388.434,8.254,60,9.213,1)
  for j in [0,1,2]:
   forest(s*(264.21+16.617*j),202,12.451,505,92,11.189,2)
  forest(s*581.217,152,490,904,358,13.949)
  forest(s*218.11,-249.61,456.21,242.69,238,10.47)
  forest(s*233.221,621.814,469.81,230.428,236,14.66)
 forest(-142.332,498.31,111,74,46,8.514)
def make():
 hills()
 part(CITY,'远街 · 住区天际线',tag='skyline')
 # Ring of low streets and residential silhouettes
 for s in [-1,1]:
  for x in range(3):
   xx=s*(363+x*157)
   box(xx,206,-.559,18.81,1181,.084,'柏油',faces=16)
   for j in range(5):
    yy=j*169-146
    box(xx+61.63*s,yy,-.588,106.221,146.249,.116,'远景',faces=16)
    for k in range(3):
     tower(xx+47*s,yy+k*44.119-42.136,U(41.,68.),U(14.,28.),U(15.9,42.9) if x==0 else U(37,87),pick([0,1,2,2]))
  for y in [-428,765]:
   for j in range(8):
    tower(s*(38.81+j*87.768),y+U(-32.2,31.44),U(28.33,58),U(19,34),U(44.82,89.658),pick([0,2,2]))
 for k in [-239,611,824]:
  box(0,k,-.602,1588,21.449,.131,'柏油',faces=16)
 for x,y,w,d in [(0,-147,487,121),(0,533,432,132),(-306,199,63,428),(302,191,68,426)]:
  box(x,y,-.602,w,d,.194,'草深',faces=16)
 part(CITY,'南侧 · 行政中心背景',tag='skyline')
 with frame(-105.224,561.284):
  # broad glazed tower and arc-shaped low wings in the axial view
  box(0,0,-.37,48.724,35.645,77.614,'高楼')
  for s in [-1,1]:
   box(23.412*s,0,-.377,4.321,36.848,78.721,'浅灰')
   for j in range(18):box(0,18.257*s,4.026*j+1.149,50.306,1.342,.352,'白墙')
  box(0,0,77.26,32.827,27.535,3.755,'铝框')
  for x in lin(-22.,22.,9):box(x,0,76.877,.753,32.721,6.817,'白墙')
  box(0,0,83.697,51.972,37.6,1.266,'白墙')
  for s in [-1,1]:
   for j in range(4):
    with frame(s*(33.08+j*18.381),-j*j*1.463,-.4,-s*.116*j):
     box(0,0,0,19.6,34.634,17.76,'城市')
     box(0,0,17.758,20.631,37.67,.934,'白墙')
  for r in [28,50,68]:
   ring(0,-51.249,-.182,r-2.57,r,'步道',pi,2*pi,n=74)
 for x,y,w,d,h in [(71,524,48,23,63),(143,521,47,28,75),(204,553,42,25,48),(11,661,51,35,59),(-46,687,27,21,36),(-224,608,35,24,75),(-306,522,30,29,54)]:
  tower(x,y,w,d,h,1)
 for j in range(12):tower((j-5.5)*45.976,687.677,29.142,19.836,U(57,94),2)
 part(CITY,'苍梧路北侧 · 远景建筑',tag='skyline')
 for i in range(7):
  x=(i-3)*76.817+11.533
  if i==1:
   tower(x,-164,29,24,61,1)
   cyl(x,-164,61,15.54,6.222,'红砖',8,.65,phase=pi/8)
  else:tower(x,-137.611+U(-21,12),57.174,27.17,U(16.47,28.31),0)
  tower(x,-194.872,58.42,24.24,U(19.683,34.64),0)
 for i in range(-5,6):
  h=U(37,89)
  for j in [-1,1]:tower(i*103.68+23.681*j,-328.8+U(-20,20),35.48,24.579,h,2)
 plantbank()
