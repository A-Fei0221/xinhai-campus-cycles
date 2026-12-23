"""Twin return staircases inside the cross wing. Local +x points away from
the sunken court. |v| grows towards the classrooms, independently on each side.
"""
from details import *
from courtyard import F,H,X1,I,O,WH,BR,FR,RISE,glass_grid
from lessons import springplant
D=87.126-X1
A,B=3.98,8.28
M=-H+.49
levels=[M,0,F,F*2,F*3]
def colors():
 material('梯间铁艺','262b2d',rough=.298,metal=.521,kind=16)
 material('扶手漆','2d292c',rough=.241,metal=.392,kind=16)
 material('梯梁','edebe4',rough=.752,kind=16)
 material('防滑条','625c5b',rough=.67,kind=16)
 material('楼梯护墙','e1ddd0','tile.jpg',2.69,2.69,.57,0,16)
 material('楼梯腰线','974f40',rough=.62,kind=16)
 material('过道瓷砖','fffcf7','tile.jpg',3.13,3.13,.491,0,16)
 material('出口绿','1c8b63',rough=.34,kind=9)
 material('厅内红砖','f7ebe0','xhbricks.jpg',2.29,2.33,.723,0,16)
def diamond(p,q,steps=6,bar='梯间铁艺',h=1.028):
 # Lattice follows the pitch of each flight. The diamonds lock into two rails.
 for d in [.118,h-.111]:
  beam(offset(p,z=d),offset(q,z=d),.027,bar,.036)
 post(offset(p,z=h),offset(q,z=h),.045,'扶手漆',10)
 def pt(u,z=0):return offset(pair(p,q,u),z=z)
 for j in range(steps+1):
  a=j/steps
  w=.043 if j in (0,steps) else .027
  beam(pt(a,.031),pt(a,h-.022),w,bar)
  if j in (0,steps):
   pp=pt(a);box(pp[0],pp[1],pp[2]-.014,.083,.083,.088,bar)
   orb(*pt(a,h),.048,.048,.048,'扶手漆',8,4)
  if j==steps:continue
  b=(j+.5)/steps;c=(j+1)/steps
  for z in [.148,h-.145]:
   beam(pt(a,.5*h),pt(b,z),.017,bar,.023,endcaps=False)
   beam(pt(b,z),pt(c,.5*h),.017,bar,.023,endcaps=False)
  beam(pt(b,.146),pt(b,h-.143),.014,bar,.013,endcaps=False)

def flight(x,y1,y2,z,dz,w,n=12):
 # Each stringer follows the underside leaving a true hollow for the return.
 dy=(y2-y1)/n;rise=dz/n;th=.156
 xl=x-.5*w;xr=x+.5*w
 for j in range(n):
  y=y1+j*dy;a=y+dy;z1=z+j*rise;b=z1+rise
  quad((xl,y,z1),(xr,y,z1),(xr,y,b),(xl,y,b),'水磨石阶')
  box(x,y+dy/2,b-.023,w+.012,abs(dy)+.019,.023,'水磨石地面',faces=31)
  for off in [.096,.149]:plane(x,y+dy*off,b+.003,w-.081,.009,'防滑条')
  for k in [xl,xr]:
   quad((k,y,b),(k,a,b),(k,a,b-th),(k,y,z1-th),'梯梁')
 quad((xl,y1,z-th),(xl,y2,z+dz-th),(xr,y2,z+dz-th),(xr,y1,z-th),'梯梁')
 for k in [-1,1]:
  u=x+k*(.5*w-.036)
  beam((u,y1,z-.032),(u,y2,z+dz-.032),.109,'梯梁',.243)
  beam((u,y1,z+.113),(u,y2,z+dz+.113),.074,'踢脚',.063)
  diamond((u,y1,z+.095),(u,y2,z+dz+.095),8)
def glazed(g,key,x,y,z,w,h,cols=5,white=True):
 if white:
  for a in [-1,1]:
   box(x+a*(w*.5+.077),y-.051,z-.148,.161,.194,h+.313,'窗台')
   box(x,y-.051,z+(h if a>0 else -.151),w+.155,.194,.155,'窗台')
 glass_grid(x,y,z,w,h,cols,FR,.055,.708,False,2)
 with subpart(g,key+' · 梯厅窗玻璃',tag='glass'):
  panel(x,y+.011,z,w,h,'走廊透玻')
def paneled_door(g,key,w=4.832,h=2.903):
 # Pair of glass doors folded to the sides, no blocking central panel.
 W=2.17
 for a in [-1,1]:
  for u in (a*W/2,a*w*.5):
   box(u,0,.001,.096,.145,h,'板框')
  for z in [.064,1.005,2.353]:
   box(a*(W+w)*.25,0,z-.037,(w-W)*.5,.093,.08,'板框')
  with subpart(g,key+' · 门扇与气窗玻璃',tag='glass'):
   panel(a*(W+w)*.25,0,.094,(w-W)*.5-.059,2.247,'走廊透玻')
  with frame(a*(W*.5-.042),.507,0,pi/2):
   for b in [-1,1]:box(b*.486,0,0,.059,.078,2.336,'板框')
   for z in [.052,1.036,2.261]:box(0,0,z-.044,1.03,.079,.09,'板框')
   with subpart(g,key+' · 门扇与气窗玻璃',tag='glass'):
    panel(0,.015,.072,.962,2.218,'走廊透玻')
   for b in (-1,1):
    post((.363,b*.117,.832),(.363,b*.117,1.384),.024,'铰链',10)
    for z in [.913,1.287]:box(.363,b*.064,z,.037,.118,.039,'铰链')
  box(a*w*.269,-.078,2.404,.039,.086,h-2.387,'板框')
 for z in [2.369,h-.034]:box(0,0,z-.052,w,.149,.104,'板框')
 with subpart(g,key+' · 门扇与气窗玻璃',tag='glass'):
  panel(0,.009,2.388,w-.059,h-2.406,'走廊透玻')
 box(0,.12,h-.168,.518,.064,.205,'出口绿')
 with frame(0,.156,h-.068,pi):
  text3('出口',0,-.003,0,.149,'纸','bold',1.39,.002)
def tile_line(y,w,z,h):
 box(0,y,z,w,.146,h,'温白')
 box(0,y-.064,z,w,.076,min(1.36,h),'楼梯护墙')
 box(0,y-.085,z,w,.081,.151,'踢脚')
 box(0,y-.092,z+1.32,w,.058,.056,'楼梯腰线')
def sinkroom():
 # Taps, a drip grate and two mugs on a water dispenser at the end of the hall.
 box(0,-.231,.024,1.451,.429,.069,'板框')
 box(0,-.24,.099,1.401,.442,.822,'讲台灰')
 box(0,-.238,.883,1.442,.48,.081,'铰链')
 box(0,-.091,.922,1.411,.176,.775,'电管')
 box(0,-.115,1.586,1.425,.251,.129,'板框')
 panel(0,-.248,1.593,.925,.104,'门天蓝')
 for k in [-1,0,1]:
  a=k*.448
  box(a,-.263,1.29,.112,.204,.064,'板框')
  cyl(a,-.311,1.221,.031,.129,'铰链',10)
  cyl(a,-.301,1.353,.018,.076,'书枣' if k<0 else '墨水',8)
  for i in range(9):box(a-.168+i*.042,-.354,.968,.016,.191,.006,'板框')
def arc_hall(g,tag):
 # Recessed four-light central windows framed by broad, solid brick piers.
 with frame(-2.647,0,0,-pi/2):
  # +local Y goes into the lobby, +local X towards -v.
  for a in [-1,1]:
   box(a*4.246,1.137,M,.328,2.691,RISE-M+.384,BR)
   box(a*4.019,1.214,M+.097,.139,2.643,RISE-M-.118,'白墙裙')
   box(a*3.316,-.013,M,1.817,.358,-M-.141,BR)
   box(a*3.316,.164,M,1.817,.082,-M-.264,'楼梯护墙')
   box(a*4.28,-.089,M,.319,.24,RISE-M+.388,BR)
  box(0,-.033,-.487,8.436,.383,.526,BR)
  with frame(0,-.053,M):paneled_door(g,tag,h=2.633)
  for k in range(4):
   z=k*F
   box(0,-.036,z-.104,8.448,.366,1.212,BR)
   box(0,.141,z,8.272,.056,1.123,'白墙裙')
   box(0,-.036,z+3.557,8.528,.366,.49,BR)
   glazed(g,tag,0,-.086,z+1.125,4.086,2.436,4)
   for a in [-1,1]:
    box(a*4.019,.122,z+.121,.241,.37,F,'梯梁')
    box(a*3.12,-.036,z+1.075,2.114,.366,2.489,BR)
    box(a*3.076,.145,z+1.078,2.076,.058,2.523,'白墙裙')
   box(0,.108,z+1.068,4.216,.385,.083,'窗台')
  # Purple banners. The small text is interpreted from the school's mottos.
  material('庭院竖幅紫','532471',rough=.817)
  for sign,words in [(-1,'弘毅笃学切问日新'),(1,'正德厚生精业求是')]:
   a=sign*3.212
   for z in (.53,15.907):
    post((a-.529,-.311,z),(a+.529,-.311,z),.036,'铝框',10)
    for k in [-1,1]:box(a+.446*k,-.257,z-.044,.031,.178,.044,'亮钢')
   # A small camber catches light on the edges, keeping the lettering separate.
   for u,v,d1,d2 in [(-.447,-.329,-.305,-.34),(-.329,.329,-.34,-.34),(.329,.447,-.34,-.305)]:
    quad((a+u,d1,.565),(a+v,d2,.565),(a+v,d2,15.873),(a+u,d1,15.873),'庭院竖幅紫')
   for k in [-1,1]:
    panel(a+.36*k,-.339,.677,.009,15.118,'雪白')
    text3(words[0:4] if k<0 else words[4:],a,-.355,8.42-k*3.052,.545,'雪白','kai',2.347,.003,True)
   for q in (-1,1):
    panel(a,-.346,8.425+q*6.692,.44,.021,'雪白')
  box(0,-.064,RISE-.345,8.711,.57,.622,BR)
  # Low gable and coping
  top=RISE+.274
  for d in [-.34,3.661]: face([(-4.393,d,top),(4.393,d,top),(0,d,top+1.016)],BR)
  box(0,1.569,top-.561,8.717,4.113,.564,BR)
  for a in (-1,1):
   beam((0,1.529,top+1.056),(a*4.641,1.529,top+.006),4.462,'彩钢瓦',.169)
 # Corner window opening between projection and outer longitudinal wings
 for a in (-1,1):
  with frame(-.259,a*7.145,0,-pi/2):
   for k in [-1,1]:
    box(k*2.603,0,M,.359,.306,RISE-M+.328,BR)
   box(0,0,M,5.543,.301,-M-.14,BR)
   window(0,-.201,M+1.134,2.39,1.165,2,1,'暗窗','象牙铝',True,1)
   for j in range(4):
    z=j*F
    box(0,0,z-.171,5.549,.336,1.269,BR)
    box(0,.171,z-.161,5.472,.066,1.251,'楼梯护墙')
    box(0,0,z+3.509,5.549,.336,.451,BR)
    glazed(g,tag,0,-.126,z+1.113,4.839,2.396,5)
   box(0,-.012,RISE-.256,5.607,.346,.823,BR)


def sidehalls(g,tag,sg):
 edge=12.692
 # A partition at either end supports the two galleries. Courtyard glass has
 # its own wall thickness, slab openings are cut around both flights.
 part(g,tag+' · 东西两端的边厅')
 for a in (-1,1):
  box(.128,a*9.818,M,.684,.414,RISE-M,WH)
  box((D-.5)/2+.45,a*17.251,M,D-.141,8.918,RISE-M+.066,BR)
  box(.18,a*17.251,M,.341,8.955,RISE-M+.046,'梯梁')
  box(.129,a*11.31,M,.297,2.973,-M+.024,'厅内红砖')
  for k,z in enumerate(levels):
   h=levels[k+1]-z if k<len(levels)-1 else F
   with frame(D/2,a*edge,z,0 if a>0 else pi):
    tile_line(0,D,z=0,h=h)
    with frame(3.107,-.124,.01):sinkroom()
    # Floor plaque, cabinet, small notice frame
    box(-3.001,-.11,1.295,.671,.09,.887,'窗台')
    panel(-3.001,-.166,1.335,.596,.816,'楼梯腰线')
    if k:text3(str(k),-3.001,-.177,1.733,.564,'温白','bold',1,.016)
    else:
     panel(-3.001,-.17,1.335,.596,.816,'出口绿')
     text3('出口',-3.001,-.177,1.733,.238,'温白','bold',1.076,.016)
    box(-.945,-.139,.331,.94,.151,1.356,'丝带红')
    panel(-.945,-.225,.428,.807,1.145,'白墙裙')
    for u in [-1,1]:
     cyl(-.953+.207*u,-.276,.487,.09,.621,'丝带红',12)
     cyl(-.953+.207*u,-.276,1.107,.058,.07,'铰链',12)
     box(-.953+.207*u,-.278,1.167,.122,.045,.063,'墨黑')
    box(1.041,-.121,1.228,1.211,.122,.835,'板框')
    panel(1.041,-.189,1.258,1.164,.776,'校园展板',full=True)
   with frame(6.614,a*9.686,z):
    box(0,0,0,.534,.538,h,'梯梁')
    box(0,0,.008,.553,.558,1.422,'楼梯护墙')
    box(0,0,1.418,.564,.57,.061,'楼梯腰线')
    box(0,0,.004,.58,.593,.15,'踢脚')
   # The rear bay reads as a resting area, with a window seat and notice walls.
   with frame(7.676,a*5.766,z,pi/2):
    for r in [-1,1]:
     box(r*1.091,0,0,.117,.511,.411,'板框')
    for u in range(5):box(0,-.209+u*.108,.413,2.961,.091,.047,'浅枫木')
    if k==0 or k==2:springplant(-1.774,0,.002,1.896)
 # The rear facade, dark window backs and inner jambs.
 box(D-.089,0,M,.177,25.561,RISE-M+.143,BR)
 for z in levels:
  with frame(D-.219,0,z,-pi/2):
   tile_line(.016,25.432,0,F if z>=0 else -M)
   for i in range(-2,3):
    u=i*4.336
    box(u,-.126,.822,3.527,.213,2.424,'温白')
    window(u,-.227,.931,3.356,2.215,4,2,'灰窗','走廊框',True,2)
  for a in (-1,1):
   for y in [3.271,9.956]:
    with frame(5.087,y*a,z):
     box(0,0,.004,.422,.422,3.238 if z<0 else 3.883,'梯梁')
     box(0,0,0,.433,.431,1.33,'楼梯护墙')
     box(0,0,1.315,.444,.452,.046,'楼梯腰线')
     box(0,0,0,.458,.458,.136,'踢脚')
 # Landing labels and hanging luminaires
 for k,z in enumerate(levels):
  h=levels[k+1]-z if k<len(levels)-1 else F
  for a in [-1,1]:
   for u,v in [(1.771,10.583),(4.322,6.287),(8.541,9.86),(8.541,2.919)]:
    box(u,a*v,z+h-.342,1.286,.239,.097,'电管')
    box(u,a*v,z+h-.366,1.213,.174,.033,'日光灯管')
   box(5.649,a*9.513,z+h-.411,11.543,.327,.18,'梯梁')
  box(-.12,0,z+h-.338,1.329,.241,.117,'电管')
  box(-.12,0,z+h-.364,1.216,.137,.037,'日光灯管')

def heart(g,name,s,yc):
 colors()
 tag=name+' · 楼梯厅'
 with frame(X1*s,yc,H,pi if s<0 else 0):
  part(g,tag+' · 玻璃门厅及转角窗')
  arc_hall(g,tag)
  sidehalls(g,tag,s)
  part(g,tag+' · 楼板与楼梯井')
  base=unary_union([rect(-.109,-9.755,D,9.755),rect(.0,-12.758,D,12.758),rect(-2.693,-4.319,.091,4.319)])
  slab(base,M-.467,.225,'梯梁','水泥')
  void=unary_union([rect(-.081,1.927,3.307,B),rect(-.081,-B,3.307,-1.927)])
  for k,z in enumerate(levels):
   slab(base.difference(void) if k>0 else base,z-.247,.246,'梯梁','水磨石地面',bottom=True)
   for a in [-1,1]:
    box(5.782,10.339*a,z+.001,11.541,.081,.004,'踢脚')
    box(5.782,12.276*a,z+.001,11.541,.081,.004,'踢脚')
    box(3.721,a*5.777,z+.001,.094,9.127,.004,'踢脚')
    if k>0:
     # Guardrails at atrium-level openings, including the exposed lobby edge
     diamond((3.396,1.891*a,z),(3.396,8.254*a,z),11)
     diamond((-.109,1.867*a,z),(3.395,1.867*a,z),6)
     diamond((-.113,1.877*a,z),(-.113,4.119*a,z),4)
  slab(base,4*F-.244,.207,'梯梁','楼顶',bottom=True)
  part(g,tag+' · 折返梯与菱形铁艺')
  for k,z in enumerate(levels[:-1]):
   h=levels[k+1]-z
   n=12 if k else 10
   for sg in [-1,1]:
    # Looking down the first flight, the court windows are to one side.
    flight(2.463,B*sg,A*sg,z,h/2,1.567,n)
    flight(.753,A*sg,B*sg,z+h/2,h/2,1.551,n)
    box(1.606,2.958*sg,z+h/2-.201,3.359,2.052,.202,'梯梁')
    plane(1.607,2.961*sg,z+.5*h+.003,3.361,2.032,'水磨石地面')
    diamond((3.243,1.941*sg,z+h/2),(3.243,A*sg,z+h/2),4)
    diamond((.008,1.941*sg,z+h/2),(.008,A*sg,z+h/2),4)
    diamond((.013,1.987*sg,z+h/2),(3.245,1.987*sg,z+h/2),6)
    box(1.581,3.029*sg,z+h/2-.241,1.323,.262,.074,'电管')
    box(1.581,3.029*sg,z+h/2-.258,1.241,.185,.035,'日光灯管')
    post((1.491,A*sg,z+h/2+1.13),(1.707,A*sg,z+h/2+1.13),.048,'扶手漆',10)
    if k<3:post((1.491,B*sg,z+h+1.123),(1.707,B*sg,z+h+1.123),.048,'扶手漆',10)
  # Brick piers alongside the opening and red-brown accents at the entrance
  for sg in [-1,1]:
   box(-1.414,3.957*sg,M,2.463,.257,RISE-M-.173,'厅内红砖')
   box(3.717,1.846*sg,M,.587,.417,RISE-M,'温白')
   for z in levels:
    box(3.717,1.846*sg,z,.617,.426,1.326,'楼梯护墙')
    box(3.717,1.846*sg,z+1.314,.627,.431,.051,'楼梯腰线')
    box(3.717,1.846*sg,z,.658,.456,.129,'踢脚')
   box(-2.141,2.119*sg,M,.723,.339,-M-.257,'厅内红砖')
