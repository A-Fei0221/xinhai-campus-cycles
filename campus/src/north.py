"""The Cangwu Road entrance, Qiuzhi Square and the curved Shuncheng building."""
from details import *
from identity import badge
G='01  苍梧路 · 北门'
A='02  求知广场 · 行健'
B='03  顺成楼 · 综合楼'
def gate():
 import portal
 portal.create()
 for s in [-1,1]:
  luminaire(s*23.87,-3.262,3.71,4.17,.92,0)
  luminaire(s*1.784,65.977,.93,5.46,1.25,0)
  for x in [9.146,19.28,26.282,42.58,56.182,72.34]:
   y=51+sqrt(113.442**2-x*x)
   luminaire(s*x,y,4.09,10.26,1.6,0)
   luminaire(s*x,y-13.7,.42,4.98,.63,0)
  for y in [197.82,209.31,224.18,232.531,248.33]:
   luminaire(s*10.31,y,4.4,5.31,.66,0)
  for y in [248.89,274.06,318.39,339.39]:
   luminaire(s*25.818,y,4.4,9.32,.82,0)
 # road and lane markings north of the plaza
 part(G,'迎宾大道 · 分车绿岛')
 slab(roundrect(0,43.25,31,83.5,1.3),-.01,.075,'路面')
 slab(rect(-16.128,-2.469,16.128,1.625),.021,.039,'石板')
 for j in [-1.668,-.859,.872,1.607]:plane(0,j,.065,21.663,.095,'深石')
 for s in [-1,1]:
  for x in (2.7,14.95):plane(s*x,41.04,.076,.117,70.12,'标线')
  for j in range(9):plane(s*8.91,7+j*8,.077,.125,3.84,'标线')
  for a in (5.86,11.72):
   for y in (19,69):
    with frame(s*a,y,.082,pi if s==1 else 0):
     plane(0,-.52,0,.245,3.02,'标线')
     face([(-.56,.44,0),(.56,.44,0),(0,2.008,0)],'标线')
  for j in range(16):plane(s*(2.85+j*.773),81.01,.08,.394,3.39,'标线')
  plane(8.64*s,78.33,.079,12.12,.34,'标线')
  strip([(15.59*s,16 if s<0 else 0),(15.59*s,80)],.054,.244,'浅石',.125)
 slab(roundrect(0,57,4.62,40,1.87),.054,.215,'台阶','草坪')
 slab(roundrect(0,55.85,4.13,36.9,1.66),.267,.493,'篱绿')
 for s in [-1,1]:
  slab(roundrect(s*1.46,51.17,.84,24.34,.395),.762,.12,'篱黄')
  for j in range(4):orb(s*.836,41+j*5.95,.99,.92,1.27,.64,'篱深',10,5,noise=.14)
 for d in [15.4,38,61,79]:
  for side in [-1,1]:lamp(side*16.67,d,.123,1)
def scholarstone():
 # Signed distance field for the pierced 6.2m limestone with sloped strata.
 from skimage.measure import marching_cubes
 import scipy.ndimage as ndi
 n=65;step=.062
 x,y,z=np.mgrid[-2.85:2.85:step,-2.1:2.1:step,-.6:7.25:step]
 def e(a,b,c,s,t,u,sl=0):
  return (np.sqrt(((x-a-sl*(z-c))/s)**2+((y-b)/t)**2+((z-c)/u)**2)-1)*min(s,t,u)
 def smooth(a,b,k=.23):
  return np.minimum(a,b)-np.maximum(k-np.abs(a-b),0)**2/(4*k)
 v=e(.04,0,.03,1.54,1.134,.69)
 for spec in [(-.211,0,1.16,1.238,.91,1.521,-.23),(-.4,.03,2.49,1.1,.89,1.27,-.26),
  (-.85,.012,3.86,.85,.85,1.85,.15),(-.49,-.141,4.73,.784,.67,.972,-.27),(-1.168,.074,5.116,.396,.423,.663,-.52),
  (.41,.07,4.34,.956,.86,.84),(.73,.211,5.027,.446,.485,1.337,-.096),(.715,.153,5.622,.389,.414,.812,-.081),(.606,.199,6.122,.236,.247,.405,-.147),
  (1.21,.09,4.5,.45,.53,.94,-.009),(1.29,.07,3.141,.46,.49,1.79,-.135),
  (.82,.016,2.96,.66,.51,.56),(-1.36,.1,3.121,.85,.61,.36,.64),
  (-1.51,-.059,4.14,.59,.512,.474,.72),(-.48,-.42,2.79,1.0,.616,.61,-.54),
  (.36,.04,1.553,.61,.655,.93,-.62)]:
  v=smooth(v,e(*spec))
 for spec in [(.41,-.08,3.583,.457,1.7,.445,.147),(.87,0,2.16,.34,1.44,.58,-.47),
  (.02,-.027,4.58,.21,1.82,.155),(-1.075,-.63,1.68,.47,.46,.215,.5),(.57,-.49,5.47,.245,.268,.361),(1.018,.008,6.325,.145,.269,.185,-.467),
  (-1.42,-.467,3.394,.28,.399,.188),(-.57,.773,1.65,.655,.46,.664,.52)]:
  v=-smooth(-v,e(*spec),.124)
 rng=np.random.default_rng(72)
 for freq,amp in [(7,.1),(16,.072),(32,.043),(52,.016)]:
  noise=rng.normal(size=(freq,freq,freq*2))
  v+=ndi.map_coordinates(noise,[(x+2.95)*freq/6,(y+2.16)*freq/6,(z-.47*x+.69)*freq/5],mode='reflect',order=1)*amp
 v=np.maximum(v,-z)
 labels,count=ndi.label(v<0)
 keep=1+np.bincount(labels.ravel())[1:].argmax()
 v[(labels!=0)&(labels!=keep)]=.08
 p,idx,norm,_=marching_cubes(v,0,spacing=(step,)*3)
 p+=np.array([-2.85,-2.1,-.6]);norm=-norm
 height_scale=6.2/p[:,2].max();p[:,2]*=height_scale
 u=p[idx[0]];test=np.cross(u[1]-u[0],u[2]-u[0]).dot(norm[idx[0][0]])
 if test<0:idx=idx[:,::-1]
 shades=np.clip(.755+.21*norm[:,2]+.093*np.sin(4*p[:,2]-p[:,0]*2),.4,1)
 from inkstone import inscribe,creepers
 material('行健石刻','9b1820',rough=.79)
 inscribe(p,idx,norm,shades,[(x*.6+y*.31,-z*.6) for x,y,z in p],'太湖石','行健石刻',
          [('行',-.606,4.502,.593,.833),('健',-.619,3.027,.788,.823)])
 creepers(v,step,height_scale)
def stoneplaza():
 part(A,'求知广场 · 环路与铺地')
 slab(cpoly(0,109,25.7,112),.01,.066,'路面')
 slab(rect(-95.92,84.5,96.5,105.4),.003,.066,'路面')
 for s in [-1,1]:
  for i in range(15):plane(25.62*s,87.66+1.068*i,.095,3.89,.552,'标线')
  plane(28.38*s,94.68,.088,.344,18.49,'标线')
  for j in range(10):plane((31.359+j*6.5)*s,94.39,.081,3.474,.14,'路黄')
  strip([(27.8*s,105.4),(70*s,105.4)],.071,.23,'浅石',.166)
 for i in range(58):
  a=pi*.11+tau*i/58
  if sin(a)>.13 or abs(cos(a))>.97:ring(0,109,.087,23.45,23.605,'标线',a,a+.055,n=4)
 # Two offset radii, with the wider steps facing Shuncheng.
 part(A,'求知广场 · 同心弧形升旗台')
 for i in range(4):
  r=13.186-i*.371
  base=unary_union([sector(0,109,0,r,-.071,pi+.071,64),cpoly(0,109,8.175,96)])
  slab(base,.079+i*.156,.156,'台阶','浅石')
 for side in (-1,1):
  with frame(0,109,0,pi/2+side*.677):
   box(11.971,0,.086,2.493,1.895,.613,'台阶')
   box(11.971,0,.696,2.539,1.924,.061,'浅石')
 cyl(0,109,.701,8.106,.158,'浅石',100)
 plane(0,109,.862,3.551,3.461,'花岗岩')
 ring(0,109,.865,7.977,8.061,'台阶',n=96)
 for i in range(5):
  r=9.03+i*.624
  ring(0,109,.705,r,r+.013,'台阶',.06,pi-.06,n=82)
 for i in range(5):
  box(0,99.238+.392*i,.08+.156*i,1.964,.408,.156,'台阶')
  box(0,99.059+.392*i,.219+.156*i,1.982,.071,.018,'浅石')
 for a in [-1,1]:
  box(3.668*a,105.91,.86,.108,5.816,.011,'门台')
 flagpole(0,109,.865,22.19,4.946)
 for side in [-1,1]:
  box(0,109+side*1.273,.858,2.679,.131,.107,'铝框')
  luminaire(side*1.479,109.41,1.067,5.93,1.178,0)
 # Lettered north stone is planted at the far end of the avenue median.
 bed=roundrect(0,67.373,5.052,13.885,1.49)
 slab(bed,.091,.174,'浅石','草坪')
 slab(bed.buffer(-.176),.269,.501,'篱绿')
 for side in [-1,1]:
  for j in range(12):orb(side*2.114,62.345+.89*j,.727,.328,.413,.151,'篱黄',8,4,noise=.084)
 part(A,'同道鼎新 · 石座铭牌')
 with frame(0,68.473,.751):
  box(0,0,.001,4.24,3.16,.234,'门台')
  box(0,0,.231,3.94,2.89,.475,'暗红石')
  box(0,0,.708,4.04,2.992,.072,'暗红石')
  from inkstone import tablet
  tablet()
  part(A,'行健石 · 太湖石与题刻')
  with frame(0,0,.778):
   scholarstone()

C=51.
R=115.
H=3.58
def relief(i):
 # Limestone panels suspended off the facades. Four shallow relief studies.
 for y,w,m in [(0.,10.17,'瓷白'),(-.22,9.5,'门台'),(-.34,8.18,'大理石'),(-.44,7.89,'浮雕')]:
  box(0,y,0-w/2,w,.27,w,m)
 for x in [-4.14,4.14]:
  for y in [-1,1]:cyl(x,-.309,y*4.132,.097,.11,'古铜',7)
 def line(points,b=.105,t=.912,depth=-.686):
  for (a,c),(d,f) in zip(points,points[1:]):beam((a,depth,c),(d,depth,f),b,'浮雕',b*.91,t,endcaps=False)
 def oval(x,z,rx,rz,t=0):
  line([(x+rx*cos(a)*cos(t)-rz*sin(a)*sin(t),z+rx*cos(a)*sin(t)+rz*sin(a)*cos(t)) for a in lin(0,tau,30)],.131,.965)
 for j in range(5):
  line([(a,-2.16-j*.21+.14*sin(a*2.9+j*.627)) for a in lin(-3.48,3.48,22)],.079,.782)
 if i==0:
  oval(1.79,2.19,.75,.75)
  for j in range(3):
   line([(-3.62,-1-j*.41),(-2.12,.735-j*.4),(-1.6,.34-j*.395),(-.526,1.922-j*.58),(1.,.04-j*.52),(1.57,.642-j*.52),(3.58,-.85-j*.47)],.166,1)
 elif i==1:
  for j in [-1,1]:
   for n in range(4):line([(a*j,1.74-n*.69+.56*sin(a*1.14)-.15*a) for a in lin(0,3.27,10)],.143)
   line([(0,1.74),(0,-1.33),(j*3.28,-1.425),(j*3.28,.943)])
  for i in range(3):line([(-1.35+i*.98,2.376),(-.91+i*.98,2.184),(-.6+i*.98,2.54)],.119)
 elif i==2:
  for t in [0,1.05,2.1]:oval(0,.676,2.81,.913,t)
  orb(0,-.65,.686,.366,.165,.366,'浅石',10,6)
  for a in [.07,2.133,4.25]:orb(2.799*cos(a),-.736,.676+2.78*sin(a),.251,.194,.251,'门台',10,6)
 else:
  line([(-3.31,-.641),(-2.04,-1.57),(1.516,-1.57),(3.18,-.769),(-3.31,-.641)],.17)
  line([(0,-.72),(0,3.19),(-2.56,.044),(2.13,.18),(.46,2.642),(.46,-.592)],.17)
  for j in range(3):line([(-.411,2.32-j*.593),(-1.827+j*.436,.357),(-.391,.357)],.12)
def truss(w,h,y,z,n):
 box(0,y,z,w,.396,.249,'瓷白')
 box(0,y,z+h,w,.396,.249,'瓷白')
 for i in range(n):
  a=-w/2+i*w/n
  beam((a,y,z+(.1 if i%2 else h+.1)),(a+w/n,y,z+(h+.1 if i%2 else .1)),.264,'瓷白',.217)
def fanlight(width,y,z):
 w=width*.5;h=2.62
 box(0,y,z,width,.542,.272,'瓷白')
 for j in range(10):
  x=w*(j*.2-1);u=x+w*.2
  a=z+h*(1.-(x/w)**2);b=z+h*(1.-(u/w)**2)
  beam((x,y,a),(u,y,b),.305,'瓷白',.253)
  if j%2:
   beam((x,y,a),(x*.57,y,z+.16),.201,'瓷白',.188)
   beam((x,y,a),(x*.57+(-1 if x<0 else 1)*1.21,y,z+.159),.167,'瓷白',.17)
  quad((x,y+.06,a),(u,y+.06,b),(u,y+.06,z+2.94),(x,y+.06,z+2.94),'瓷白')
def central():
 part(B,'顺成 · 中央通廊及六层主楼')
 with frame(0,165.06):
  # Centre has a through passage at plaza level
  box(0,10.79,.04,34.36,26.67,H-.04,'水泥')
  box(0,25.157,H-.341,34.417,3.989,.348,'台阶')
  for xx in [-16.4,-11.14,-5.51,0,5.51,11.14,16.4]:
   box(xx,26.52,.091,.615,.597,H-.269,'瓷白')
   box(xx,26.52,.083,.63,.61,1.498,'深灰')
  plane(0,11.96,H+.004,33.75,30.54,'石板')
  for s in [-1,1]:
   box(s*10.783,14.52,H,12.334,24.35,4.277,'红砖')
   box(s*11.193,14.52,H+4.25,11.514,24.35,4.213,'红砖')
   with frame(4.592*s,13.801,H,(-pi/2 if s>0 else pi/2)):
    for j in range(4):window((j-1.5)*5,0,1.08,3.11,2.16,3,2,'暗窗')
  box(0,15.74,H+8.46,33.56,21.91,12.718,'红砖')
  box(0,4.11,H+8.46,30.43,3.39,12.6,'暖砖')
  roof(0,14.51,24.746,33.81,24.49,'红砖',1,h=.67)
  # steel columns framing the central red panel and the bridge below
  for s in [-1,1]:
   box(s*5.03,2.316,H,.85,.814,8.562,'瓷白')
   for i in range(4):window(9.81*s,2.309,H+1.05+i*4.149,6.429,2.47,5,2,'廊窗','铝框')
   for k in range(5):box(s*4.338,4.9+k*5.122,H,.45,.51,4.13,'瓷白')
   cyl(15.75*s,1.597,H,3.115,21.85,'红砖',48)
   cyl(15.75*s,1.597,H+21.844,3.192,.139,'铝框',48)
   with frame(0,0,0):
    box(17.21*s,3.208,H+20.19,10.08,1.45,1.387,'红砖')
    box(21.587*s,3.28,H+16.891,1.357,1.44,3.42,'红砖')
  for i in range(-3,4):window(i*4.187,2.303,21.263,2.848,2.55,3,2,'灰窗','铝框',True,2)
  part(B,'拱顶 · 白色门廊及桁架')
  for s in (-1,1):
   box(s*6.507,0,H,1.497,1.487,17.553,'瓷白')
   box(s*11.99,0,H,1.98,1.487,17.553,'瓷白')
   box(s*10.524,0,H,.981,1.473,17.542,'瓷白')
   for k in [0,1,2,3]:
    box(s*8.645,0,H+k*4.294,2.814,1.478,1.188,'瓷白')
    box(s*8.645,0,H+k*4.294+3.57,2.818,1.478,.771,'瓷白')
    window(s*8.645,-.48,H+k*4.294+1.148,2.818,2.448,3,2,'暗窗','铝框',True,2)
   for k in [-1,0,1]:
    plane(s*9.56,k*.422,H+.015,5.29,.129,'浅灰')
   # white piers with small linings
   box(s*6.38,-.82,H+.21,.626,.123,2.497,'大理石')
   box(s*6.38,-.914,H+2.865,.61,.246,.212,'灯球')
  box(0,-.01,H+16.541,28.37,1.49,1.023,'瓷白')
  for x in [-5.704,-2.132,2.132,5.704]:
   box(x,-.011,H+13.53,1.352,1.496,3.56,'瓷白')
  for x in [-3.713,0.,3.713]:
   window(x,-.383,H+13.98,2.519,2.58,3,2,'暗窗','铝框',False,2)
  box(0,-.01,H+13.39,12.23,1.48,.65,'瓷白')
  fanlight(11.65,-.622,H+10.843)
  window(0,2.335,H+4.727,9.24,4.01,8,2,'玻璃','铝框',True,2)
  box(0,.979,H+4.38,10.16,2.97,.296,'瓷白')
  box(0,-.68,H+5.231,11.16,.367,4.79,'深铝')
  material('顺成屏','192e57',rough=.41,kind=9)
  panel(0,-.872,H+5.381,10.76,4.491,'顺成屏')
  for k,c in enumerate(['紫蓝','蓝','银顶']):
   for j in range(25):
    def q(i):return (i*.43-5.374,-.879-.002*k,H+5.51+k*.081+.147*sin(i*.209+k*.31)+.017*i)
    beam(q(j),q(j+1),.02,c,.082,endcaps=False)
  text3('江苏省新海高级中学',0,-.895,H+8.273,.724,'屏字','bold',1.244,.012)
  text3('普 爱   行 健',0,-.895,H+6.683,.65,'屏字','kai',1.306,.009)
  part(B,'顺成 · 南立面与校徽')
  from courtyard import school_palette
  school_palette()
  with frame(0,26.72,H,pi):
   for s in [-1,1]:
    box(10.69*s,-.006,0,12.579,.776,4.218,'瓷白')
    box(10.318*s,0,4.2,12.366,.992,16.989,'新海红面砖')
    entry(10.416*s,-.404,.035,7.13,3.384,6)
    for j in range(4):
     for x in [6.12,10.26,14.25]:window(s*x,-.52,5.076+j*4.052,2.81,2.294,3,2,pick(['廊窗','暗窗','玻璃','灰窗']),'走廊框',detail=2)
    cyl(s*5.792,-2.21,0,.446,8.336,'瓷白',16)
   box(0,-.991,4.085,13.94,4.425,.531,'瓷白')
   window(0,-.408,4.664,10.359,3.427,8,2,'玻璃','铝框',True,2)
   box(0,-.551,6.758,8.59,.389,14.763,'灰防晒')
   panel(0,-1.98,5.23,8.71,16.867,'孔板')
   for side in [-1,1]:
    panel(side*4.36,-1.32,5.235,1.379,16.866,'孔板',r=side*pi/2)
    for off in [-2.017,-1.453,-.677]:box(side*4.34,off,5.231,.068,.066,16.863,'深铝')
    for zz in (5.231,7.009,8.811,10.556,12.377,14.22,16.125,18.106,19.917,22.097):box(side*4.384,-1.348,zz,.054,1.471,.059,'深铝')
   for level in range(4):
    z=5.068+4.048*level
    window(0,-.834,z,7.975,2.31,5,2,'明窗','铝框',True,1)
   for j in range(2):box(0,-1.376,5.227+j*16.862,8.788,1.512,.083,'钢')
   for x in lin(-4.339,4.339,8):box(x,-2.014,5.205,.051,.124,16.961,'铝框')
   for zz in (5.231,7.009,8.811,10.556,12.377,14.22,16.125,18.106,19.917,22.097):box(0,-2.031,zz,8.711,.117,.053,'铝框')
   part(B,'顺成楼 · 铜金色盾徽浮雕',tag='brass')
   from identity import bronze_badge
   bronze_badge(0,-2.353,17.933,3.135,.226)
def arcpart(t,r=R):
 return frame(r*sin(t),C+r*cos(t),0,-t)
def wings():
 for s in [-1,1]:
  wing='东翼' if s<0 else '西翼'
  a0=.14;a1=.7;stm=(a1-a0)/14;pitch=stm*R
  def wingband(ri,ro,z,h,m,a=a0,b=a1,n=32,top=None):
   a,b=(pi/2-s*b,pi/2-s*a) if s>0 else (pi/2-s*a,pi/2-s*b)
   slab(sector(0,C,ri,ro,a,b,n),z,h,m,top,bottom=True)
  part(B,wing+' · 弧形砖楼和廊道')
  wingband(R+3.91,R+21.53,.035,20.65,'红砖',.116,a1,50)
  wingband(R+3.74,R+21.66,20.681,.209,'瓷白',.115,a1,42,'楼顶')
  for ri in (R+3.74,R+21.384):
   wingband(ri,ri+.259,20.891,.812,'红砖',.115,a1)
   wingband(ri-.034,ri+.298,21.699,.082,'铝框',.115,a1)
  wingband(R-.484,R+4.14,.09,H-.09,'台阶',a0-.04,a1,44,'石板')
  for level in range(1,4):
   wingband(R+.195,R+4.093,H+level*4.371-.283,.274,'暖白',a0-.012,a1,n=38)
   wingband(R+.959,R+1.139,H+level*4.371,.944,'红砖',a0-.012,a1,n=38)
   wingband(R+.916,R+1.189,H+level*4.371+.942,.085,'铝框',a0-.012,a1,n=38)
  wingband(R-.517,R+4.034,20.857,.27,'瓷白',a0-.011,a1,n=41)
  part(B,wing+' · 南北窗列')
  for j in range(14):
   a=s*(a0+(j+.5)*stm)
   with arcpart(a):
    for lv in range(4):
     window(0,3.718,H+.912+lv*4.313,3.121,2.336,3,2,pick(['廊窗','暗窗','灰窗']),'铝框',True,0)
    with frame(0,21.574,0,pi):
     for lv in range(5):
      window(0,-.035,.928+4.137*lv,3.451,2.44,3,2,None,'铝框',True,0)
      if (j%3==2 or j==6) and lv!=0:ac(-2.215,-.012,1.632+4.137*lv,False)
     if j in [1,5,11]:entry(0,-.153,.11,3.809,3.28,3)
     if j in [3,7,10]:
      cyl(-2.392,-.09,.092,.081,20.761,'浅灰',7)
    if j in [2,5,8,11]:
     box(0,14.09,20.89,4.391,5.64,2.175,'红砖')
     box(0,14.09,23.065,4.68,5.91,.22,'白墙')
     window(0,11.217,21.275,2.267,1.417,3,1,'玻璃')
    if j not in [1,12]:
     with frame(0,7.514,20.90):
      box(0,0,0,3.417,1.529,.286,'铝框')
      for i in [-1,0,1]:
       box(i*1.09,0,.295,1.04,1.384,.073,'蓝幕墙')
       cyl(i*1.09,1.015,.0,.077,.911,'钢',6)
      post((-1.687,1.02,.884),(1.687,1.02,.884),.198,'亮钢',10)
  part(B,wing+' · 白色外廊与楼梯')
  # high ribbon of square windows and deep red recessed sun panels, matching front photographs
  for j in range(14):
   a=s*(a0+stm*(j+.5))
   with arcpart(a):
    z=H+13.006
    w=pitch+.036
    box(0,.018,z,w,1.106,.866,'瓷白')
    box(0,.019,z+3.145,w,1.11,1.37,'瓷白')
    for q in [-1,1]:box(q*(w/4+.586),.017,z+.866,w*.5-1.171,1.1,2.28,'瓷白')
    if j in [2,4,5,7,8,10,12]:
     box(0,.32,z+.83,2.363,.382,2.335,'红砖')
     box(0,.25,z+.827,2.347,.58,.066,'浅灰')
    else:window(0,-.294,z+.828,2.35,2.306,3,2,'明窗','铝框',True,1)
    if j in [1,5,9,13]:
     box(0,.031,H,w,1.214,13.014,'瓷白')
     for k in range(3):window(0,-.615,H+.889+4.32*k,2.39,2.25,3,2,None,'铝框',True,2)
    if j in [0,10,12]:
     for q in [-1,1]:box(q*w*.5,0,H,.792,1.244,13.029,'瓷白')
     # Stairs visible through tall double-height cuts
     if j!=0:
      for k in range(3):
       for i in range(12):box(s*(i*.296-1.773),1.872,H+k*4.359+i*.181,.329,1.38,.184,'水泥')
       beam((-s*1.91,1.141,H+.04+k*4.359),(s*1.912,1.14,H+2.18+k*4.359),.201,'瓷白',.184)
  for j in [11]:
   with arcpart(s*(a0+(j+.5)*stm)):cyl(0,.806,H,2.603,17.628,'红砖',42);cyl(0,.806,H+17.627,2.644,.066,'铝框',42)
  with arcpart(s*a1):
   with frame(0,12.433,0,pi/2*s):
    box(0,-.015,.145,18.029,.481,21.484,'红砖')
    for j in range(5):
     for u in [5.56,-5.56]:window(u,-.265,1.125+j*4.028,2.649,2.376,3,2)
    box(0,-.394,.12,4.69,.742,21.033,'瓷白')
    window(0,-.811,.485,3.889,20.363,4,3,'蓝幕墙','铝框',False,2)
    for j in range(10):box(0,-.899,j*2.+.73,4.16,.175,.122,'象牙铝')
  for i,j in enumerate([3,7]):
   part(B,wing+' · 悬挂石雕 '+str(i+1))
   with arcpart(s*(a0+stm*(j+.5))):
    for q in [-1,1]:
     box(q*6.722,-.27,H,.591,1.149,13.09,'瓷白')
     box(q*2.97,-.52,H+.069,.389,.368,11.91,'瓷白')
    truss(13.638,1.747,-.422,H+11.152,8)
    box(0,-.471,H+2.751,13.822,.491,.338,'瓷白')
    with frame(0,-.889,H+6.112):relief(2*i+(1 if s>0 else 0))
def forecourt():
 part(A,'求知广场 · 放射大阶梯')
 # Ring fan narrows to the front of the axial plaza
 frame_outline=sector(0,C,26.26,120.2,.84,pi-.84,104).intersection(rect(-82,105.365,82,185))
 slab(frame_outline.difference(cpoly(0,109,25.7,112)),.021,.118,'台阶','石板')
 for i in range(23):
  r=86.66+10.74*i/23;h=(H-.141)/23
  a=.836;b=pi-a
  ring(0,C,.14+h*i,r,r+.475,'台阶',a,b,n=92,h=h)
  ring(0,C,.142+h*(i+1),r+.386,r+.476,'浅石',a,b,n=92)
 slab(sector(0,C,97.393,115.667,.834,pi-.834,100),.126,H-.127,'台阶','石板')
 for ang in [0,.217,-.217,.451,-.451,.645,-.645]:
  w=2.761 if ang==0 else .56
  with frame(0,C,0,-ang):
   for j in range(11):
    if ang:
     box(0,87.273+j*.973,.138+j*.312,w,1.19,.47,'浅石')
    else:
     box(0,87.192+j*.977,.139,w,1.012,.185+(j+1)*.313,'门台')
     box(0,87.192+j*.977,.319+(j+1)*.313,w-.28,1.012,.29,'篱绿')
  if ang==.217:
   for rad in [82.69,84.78,85.72,101.4,106.72,111.034]:
    ring(0,C,.143 if rad<86 else H+.004,rad,rad+.142,'深石',.835,pi-.835,84)
 for s in [-1,1]:
  for a in [.274,.509,.693]:
   with frame(0,C,0,-a*s):
    slab(roundrect(0,74.35,3.572,18.52,1.25),.136,.202,'台阶','草坪')
    slab(roundrect(0,74.352,3.191,18.14,1.04),.338,.538,'篱绿')
    for k in range(8):
     box(0,66.783+k*2.114,.879,2.831,1.928,.147,'篱黄' if k%2 else '篱红')
    lamp(0,81.729,.781,0)
   with arcpart(a*s,103.817):
    box(0,0,H,13.73,2.78,.366,'门台')
    box(0,.03,H+.366,13.41,2.512,.499,'篱绿')
    for x in [-5.871,-1.77,1.77,5.871]:orb(x,.194,H+.794,1.19,1.034,.948,'篱深',10,6,noise=.09)
   with arcpart(a*s,110.894):
    for x in [-4.09,4.089]:planter(x,0,H,.654)
  for i in range(5):bench(s*(16.64+11.232*i),112.11,.139,pi)
def make():
 gate();stoneplaza();central();wings();forecourt()
