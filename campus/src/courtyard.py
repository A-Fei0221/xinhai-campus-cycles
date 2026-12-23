"""The six glazed school galleries and three open-air sunken courts."""
from details import *
import lessons
H=3.58
F=4.104
# Each wing has five 9.2 m bays along the central light well.
X0=29.28
L=46.2
X1=X0+L
P=L/5.
I=9.89
O=21.63
C=.5*(X0+X1)
RISE=4*F
GZ=.148
def window_kit():
 # Thin red, brown and sandy bricks laid in offset diagonal bands.
 from PIL import Image
 N=512
 y,x=(np.indices((N,N))+.5)/N
 rng=np.random.default_rng(193058)
 j=y*36.;i=x*9+(j.astype(int)%2)*.5
 u=(np.floor(i)-.5*(j.astype(int)%2)).astype(float)
 v=np.floor(j);a=u.astype(int)%9;b=v.astype(int)%36
 lines=np.minimum(.5-abs(j%1-.5),4*(.5-abs(i%1-.5)))
 # Repeated diagonal slip courses are still visible at a distance
 strata=(u+v*.5)%3
 colors=np.array([[157,75,54],[174,88,60],[187,110,81],[206,132,94],[194,103,70],[165,76,49]])
 color=colors[np.mod(np.floor(strata*2+.15).astype(int),6)].astype(float)
 color+=rng.standard_normal((36,9,1))[b,a]*10+rng.standard_normal((36,9,3))[b,a]*3
 grain=rng.normal(size=x.shape)
 inside=np.clip((lines-.018)*14+grain*.07,0.,1.)[...,None]
 col=color*inside+np.array([152,112,88])*(1-inside)
 col*=((1.+.033*grain)*(1.-.159*np.exp(-lines*12.)))[...,None]
 Image.fromarray(np.clip(col,0,255).astype('uint8')).save(base/'xhbricks.jpg',quality=95,subsampling=0)

def school_palette():
 if not (base/'xhbricks.jpg').is_file():window_kit()
 material('新海红面砖','f9f1ea','xhbricks.jpg',2.29,2.33,rough=.84)
 material('教室浅砖','fdf4f0','xhbricks.jpg',2.52,2.48)
 material('走廊透玻','81969e',rough=.149,metal=.05,kind=11)
 material('梯间透玻','54828c',rough=.129,metal=.14,kind=11)
 material('玻璃雨篷','397683',rough=.112,metal=.17,kind=11)
 material('走廊明顶','dfdfd9',rough=.66,kind=12)
 material('日光灯管','f1f8fc',rough=.45,kind=13)
 material('灯下白墙','dadce2',rough=.79,kind=14)
 material('灯下地坪','a3abb2',rough=.46,kind=14)
 material('教室灯光','d9edf8',rough=.48,kind=15)
 material('教室黄光','f6e3c5',rough=.48,kind=15)
 material('走廊框','636767',rough=.33,metal=.45,kind=5)
 material('装饰瓷','f3efe6',rough=.38)
 material('黑板绿','2a514c',rough=.69)
 material('课桌面','caa57f',rough=.53)
 material('教室蓝','356372',rough=.44)
 material('蓝灰门','627c81',rough=.35)
 material('晚自习帘','83999e','curtain.jpg',1.73,2.46,rough=.82,kind=14)
 material('水刷石','8c8d88','granite.jpg',3.,3.)
 material('绿化石','b3b5af','granite.jpg',2.4,2.4)
 material('普爱石','d3c5ac','rock.jpg',1.59,1.73)
 material('矮墙面','d1cfbe','paving.jpg',5.4,4.81)
 material('院内铺装','929497','paving.jpg',6.48,6.88)
 material('影壁压顶','efe1d3',rough=.73)
 material('影壁凹线','a19486',rough=.765)
 material('门厅平台','bab6af','granite.jpg',5.,4.,rough=.69)
 material('展板紫','591b70')
 material('银白窗框','cfd0c5',rough=.35,metal=.32,kind=5)
BR='新海红面砖'
WH='瓷白'
FR='走廊框'

def light_row(lv,name,b):
 # The uploaded view has a dark third floor between two lit floors.
 if name=='登高' and b==-1:return lv in [0,1,3]
 if name=='修远':return lv in ([0,1,3] if b<0 else [0,2])
 if name=='凌云':return lv in ([0,1,3] if b<0 else [0,1,3])
 return lv in (1,2)

def cutout(shape,y,thk,m,rear=None):
 # A vertical wall with true punched apertures.
 for poly in polys(shape):
  v,ids,border=tri(poly)
  if not ids:continue
  face([(x,y,z) for x,z in v],m,ns=[(0,-1,0)]*len(v),idx=ids)
  face([(x,y+thk,z) for x,z in v],rear or m,ns=[(0,1,0)]*len(v),idx=ids[::-1])
  for edge in border:
   for i,(x,z) in enumerate(edge):
    a,c=edge[i-1];quad((a,y,c),(a,y+thk,c),(x,y+thk,z),(x,y,z),m)

def glass_grid(x,y,z,w,h,n,frame=FR,th=.059,rows=.643,sill=True,det=1):
 # Slim anodised mullions, transom and operable inner frames.
 if sill:
  box(x,y-.029,z-.057,w+.07,.186,.071,'银白窗框',faces=51)
 for u in lin(x-.5*w,x+.5*w,n):
  if det>0:box(u,y,z-.01,th,.102,h+.02,frame,faces=15)
  else:panel(u,y-.08,z,th,h,frame)
 for off in [0,h*rows,h]:
  box(x,y-.016,z+off-.033,w+.042,.099,.069 if off!=h*rows else .099,frame)
 if det>1:
  for j in range(n):
   if j%4 not in [0,3]:continue
   dx=x-w*.5+w*(j+.5)/n
   for q in [-1,1]:
    box(dx+q*(w/n/2-.087),y+.019,z+.068,.028,.058,h*rows-.161,frame,faces=15)
   for zz in (.101,h*rows-.108):box(dx,y+.017,z+zz,w/n-.156,.071,.034,frame,faces=53)
   if j%4==0:box(dx+w/n*.5-.133,y+.127,z+.685,.028,.045,.157,frame)

def corridor(g,tag,name,b):
 # In these coordinates y=0 is the open court, y>0 looks into classrooms.
 for lv in range(4):
  z=lv*F;lit=light_row(lv,name,b);upper=lv==3
  back='灯下白墙' if lit else '暖白'
  deck='灯下地坪' if lit else '台阶'
  ceil='走廊明顶' if lit else '浅灰'
  part(g,tag+' · 窗内走廊')
  box(0,1.31,z-.253,L,2.918,.24,'白墙')
  plane(0,1.423,z-.002,L,2.734,'水磨石地面')
  box(0,1.492,z+F-.359,L,2.516,.102,ceil)
  # Broad header and a thin shadow line halfway across the brick spandrel.
  box(0,.076,z-.483,L+.012,.312,.477,BR)
  box(0,.111,z+.053,L+.012,.379,1.132 if upper else .967,BR)
  box(0,.028,z-.012,L,.127,.073,'深灰')
  box(0,.273,z+.003,L,.113,1.179 if upper else 1.014,'白墙裙')
  box(0,.332,z+.002,L,.048,.157,'踢脚')
  box(0,.208,z+(1.142 if upper else .977),L,.369,.044,'窗台')
  box(0,.111,z+3.608,L,.353,.122,BR)
  box(0,.202,z+3.612,L,.188,.176,'温白')
  for i in range(10):
   u=-L*.5+(i+.5)*P*.5
   box(u,-.047,z+.014,P*.5-.082,.073,.049,'银白窗框')
  wid=P-1.771
  if upper:
   for j in range(6):
    a=(j-2.5)*P
    x=a if j not in (0,5) else a+(.429 if j==0 else -.429)
    w=1.769 if j not in (0,5) else .926
    box(x,.106,z+1.182,w,.373,2.483,BR)
    for k in range(3):
     box(x,-.099,z+1.433+k*.729,.426,.071,.49,'装饰瓷')
   for j in range(5):
    cx=(j-2)*P
    glass_grid(cx,.044,z+1.201,wid,2.375,8,FR,.057,.627,True,2)
    with subpart(g,tag+' · 连廊外玻璃',tag='glass'):
     panel(cx,.065,z+1.201,wid,2.375,'走廊透玻')
  else:
   for j in range(5):
    cx=(j-2)*P
    glass_grid(cx,.044,z+1.017,P-.014,2.594,10,FR,.051,.669,True,2)
    with subpart(g,tag+' · 连廊外玻璃',tag='glass'):
     panel(cx,.057,z+1.017,P,2.594,'走廊透玻')
  for j in range(11):
   x=(j-5)*P*.5
   box(x,-.136,z+3.577,.301,.399,.466,WH)
   box(x,1.47,z+3.407,.315,2.526,.339,ceil)


def classrooms(g,tag,name,b,s):
 # Aligned classroom elevations, cross walls and a few visible interior fittings.
 D=O-I
 near=-b*s
 part(g,tag+' · 红砖山墙')
 with frame(near*L/2,0,0,near*pi/2):
  for lv in range(4):
   z=lv*F
   w=rect(2.544,-.28, D, F-.25).difference(rect(5.563,1.186,7.363,3.629))
   with frame(z=z):
    if near==1:cutout(w,-.131,.25,BR)
    else:
     from shapely.affinity import scale
     cutout(scale(w,-1,1,origin=(0,0)),-.131,.25,BR)
   window(near*6.463,-.103,z+1.186,1.784,2.426,2,2,'灰窗','银白窗框',True,1)
  box(near*(D+2.544)/2,-.05,RISE-.25,D-2.544,.16,1.06,BR)
  box(near*D,-.128,0,.347,.352,RISE+.826,WH)
 for lv in range(4):
  z=lv*F;lit=light_row(lv,name,b)
  back='灯下白墙' if lit else '白墙'
  glow='日光灯管' if lit else '暖白'
  ceil='走廊明顶' if lit else '浅灰'
  part(g,tag+' · 课室与顶板')
  box(0,7.271,z-.247,L,9.031,.24,'台阶')
  plane(0,7.214,z-.002,L,8.981,'水磨石地面')
  box(0,7.255,z+F-.387,L,9.074,.142,ceil)
  for j in range(6):
   if j-2.5==near*2.5:continue
   box((j-2.5)*P,7.351,z,.216,8.889,F-.247,back)
  for j in range(5):
   x=(j-2)*P
   with frame(x,0,z):
    lessons.room(j,lv,name,b,lit)
  # Exterior classroom facade faces away from the courtyard
  part(g,tag+' · 五开间外窗')
  with frame(0,D,z,pi):
   box(0,.121,-.545,L,.281,1.412,BR)
   if lv==3:box(0,.078,F-.577,L,.336,1.265,BR)
   for j in range(6):
    u=(j-2.5)*P
    box(u,.121,.85,1.124,.269,2.73,back)
    box(u,-.139,-.263,1.204,.354,F,WH)
    box(u,-.239,.893,.638,.222,2.394,BR)
    cyl(u-.381,-.402,-.247,.067,F,'暖白',9)
    cyl(u+.381,-.402,-.247,.067,F,'暖白',9)
    for k in (-1,1):
     if j==0 and k<0 or j==5 and k>0:continue
     ac(u+.508*k,-.451,.063,True)
    if lv==3:
     box(u,-.099,3.54,1.292,.535,1.496,WH)
     panel(u,-.379,3.853,.438,.518,BR)
     box(u,-.075,5.045,1.383,.618,.064,'铝框')
   for j in range(5):
    x=(j-2)*P
    for k in (-1,1):
     xx=x+k*2.013
     glass_grid(xx,.018,.884,3.835,2.637,4,'银白窗框',.072,.739,True,1)
     with subpart(g,tag+' · 班级外玻璃',tag='glass'):
      panel(xx,.038,.872,3.864,2.661,'梯间透玻')
     # Curtains stand behind the window and leave an irregular open centre.
     amount=pick([.188,.237,.381,.419,.67,1.02])
     for side in [-1,1]:
      aa=xx+(1.846-amount*.5)*side
      lessons.curtain(xx,3.797,0,amount,side)
     box(xx,.316,3.547,3.836,.067,.054,'铝框')
    box(x,-.083,.809,.219,.304,2.774,'装饰瓷')
    box(x,-.087,.78,8.162,.229,.116,'银白窗框')
 part(g,tag+' · 平屋面')
 box(0,D/2,RISE-.41,L+.317,D,.386,BR)
 plane(0,D/2,RISE-.021,L,D,'楼顶')
 parapet(0,D/2,RISE-.212,L+.233,D+.115,BR,.909,.191,'铝框')
 for j in range(5):
  x=(j-2)*P
  box(x,6.176,RISE-.014,3.241,1.846,.087,'水泥')
  for c in [-1.176,1.176]:
   cyl(x+c,6.114,RISE+.076,.165,.376,'铝框',10)
   cyl(x+c,6.114,RISE+.462,.239,.092,'暗红石',10)
  box(x,3.362,RISE+.143,P-.031,.14,.141,'钢')

def open_base(g,tag,s,b):
 # Airy bike store and a row of white posts extend all the way down to the court.
 part(g,tag+' · 自行车架空层与白柱')
 d=O-I
 box(0,d/2,-H+GZ,L,d,.081,'水泥')
 box(0,d/2,-.454,L,d,.149,'浅灰')
 for j in range(11):
  u=(j-5)*P*.5
  for k in [0.076,5.771,d-.198]:
   box(u,k,-H+GZ,.427,.489,H-GZ-.347,WH)
   box(u,k,-H+GZ,.449,.498,.411,'水刷石')
   box(u,k,-.528,.713,.703,.194,'白墙')
  box(u,-.138,-.647,.302,.446,.571,WH)
 for j in range(10):
  u=(j-4.5)*P*.5
  for k in [0,d-.09]:
   if j in (0,9) and k==0:continue
   if k!=0 and j==(9 if b*s>0 else 0):continue
   box(u,k,-H+GZ,P*.5-.391,.286,1.59,BR)
   box(u,k,-H+GZ+1.56,P*.5-.379,.318,.062,'教室浅砖')
  if j%2==0:
   box(u,2.745,-.498,1.233,.262,.101,'白墙')
   if j==4:box(u,2.745,-.544,1.177,.192,.076,'灯罩')
  if j in (1,4,8):
   box(u,d-.11,-H+GZ+1.641,P*.5-.414,.183,1.339,'暗窗')
 for i in range(5):box((i-2)*P,5.66,-1.202,.226,11.26,.603,'水泥')
 # The wall below the exposed end supports the raised path to the stairs.
 box(-s*b*(L/2-.16),d/2,-H+.08,.326,d,H-.376,BR)


def spiral_tower(g,tag,s,b,name,yc):
 part(g,tag+' · 弧形梯间')
 # A semi-circular landing projects into the light well. The return facade
 # only spans the straight part behind the glass, leaving the half-round visible.
 r=2.853;cx=X0-.711;cy=I+.694
 with frame(s*cx,yc+b*cy,H,pi if b==1 else 0):
  o=-b*s
  box(-o*.619,-2.651,-H+GZ,5.271,5.479,H-GZ-.071,WH)
  box(-o*.472,-3.984,0,3.768,1.871,RISE-.35,'浅石')
  box(o*1.736,-3.492,-.17,2.256,1.039,RISE-.12,BR)
  # Full-height end wall with a real circular opening and a white metal rim.
  with frame(-o*(r-.07),-2.484,0,-o*pi/2):
   center=RISE-1.988
   shape=rect(-2.414,-.029,2.414,RISE-.311).difference(cpoly(0,center,.628,40))
   cutout(shape,-.094,.363,BR,'暖白')
   for k in [-1,1]:box(k*2.247,-.005,.017,.421,.643,RISE-.177,WH)
   box(0,-.014,RISE-.581,4.978,.663,.432,WH)
   box(0,-.026,RISE-.152,5.081,.704,.056,'铝框')
   for i in range(40):
    a,b0=i*tau/40,(i+1)*tau/40
    def pt(t,v,d):return v*cos(t),d,center+v*sin(t)
    for c,d in [(-.188,-.071),(.245,.313)]:
     quad(pt(a,.544,c),pt(a,.701,c),pt(b0,.701,c),pt(b0,.544,c),'装饰瓷')
     quad(pt(a,.7,c),pt(a,.7,d),pt(b0,.7,d),pt(b0,.7,c),'银白窗框')
    quad(pt(a,.545,.319),pt(a,.545,-.188),pt(b0,.545,-.188),pt(b0,.545,.319),'装饰瓷')
   if b==-1:
    text3(name,.023,-.172,RISE-5.474,1.682,'金字','brush',1.514,.102,True,shadow='古铜')
  # Sloping stair flights, intermediate landings and handrails, visible through glass.
  for lv in range(4):
   z=lv*F
   plate=unary_union([rect(-r,-4.829,r,0),sector(0,0,0,r,0,pi,32)]).buffer(.004)
   core=rect(-1.726,-3.821,1.731,.595)
   slab(plate.difference(core) if lv>0 else plate,z-.201,.204,'白墙','台阶',bottom=True)
   box(-o*1.064,-4.657,z,.951,.434,F,'浅石')
   box(0,-4.292,z+.005,1.639,.18,2.862,'蓝灰门')
   panel(0,-4.187,z+1.13,1.223,1.423,'廊窗',r=pi)
   for k in [-1,1]:
    box(k*2.69,-.192,z,.347,.42,F-.081,'瓷白')
   if lv<3:
    stairs(-.889,-3.621,z+.004,1.55,4.196,F*.5,12,'台阶','浅灰')
    with frame(.894,.575,z+F*.5,pi):
     stairs(0,0,.004,1.55,4.196,F*.5,12,'台阶','浅灰')
    box(0,1.167,z+F*.5-.173,3.372,1.218,.176,'台阶')
    railing((-.111,-3.621,z+.102),(-.111,.573,z+F*.5+.116),.967,'深铝',1.497,4,.039)
    railing((.123,.573,z+F*.5+.115),(.123,-3.621,z+F+.093),.967,'深铝',1.497,4,.039)
    railing((-1.644,1.714,z+F*.5),(1.644,1.714,z+F*.5),.971,'深铝',1.54,5,.039)
   if lv in [0,3]:box(0,.423,z+3.577,1.193,.241,.068,'日光灯管')
   # Ribbon spandrel with a thin dark recess at slab height
   ring(0,0,z-.39,r-.343,r+.056,'瓷白',0,pi,40,h=.453)
   ring(0,0,z+.063,r-.203,r-.021,'深灰',0,pi,40,h=.092)
   ring(0,0,z+.155,r-.329,r+.039,'瓷白',0,pi,40,h=1.036)
   ring(0,0,z+1.19,r-.371,r+.06,'银白窗框',0,pi,40,h=.047)
   tall=F-1.612 if lv<3 else F-1.143
   for j in range(10):
    a=pi*j/10;v=pi*(j+1)/10
    p=((r-.082)*cos(a),(r-.082)*sin(a));q=((r-.082)*cos(v),(r-.082)*sin(v))
    with frame((p[0]+q[0])/2,(p[1]+q[1])/2,z+1.224,atan2(q[1]-p[1],q[0]-p[0])):
     w=hypot(q[0]-p[0],q[1]-p[1])
     with subpart(g,tag+' · 弧梯窗玻璃',tag='glass'):
      panel(0,0,0,w,tall,'梯间透玻')
     box(w/2,-.004,0,.063,.118,tall,'银白窗框')
     box(0,-.005,tall-.071,w,.132,.067,'银白窗框')
     if lv==3:box(0,-.003,tall*.638,w,.115,.039,'银白窗框')
  z=RISE+.023
  # Light blue cantilever over steel radial members.
  roofshape=unary_union([sector(0,0,0,r+.435,0,pi,40),rect(-r-.435,-5.231,r+.435,.017)])
  with subpart(g,tag+' · 弧梯雨篷玻璃',tag='glass'):
   slab(roofshape,z+.14,.051,'玻璃雨篷',bottom=True)
  for i in range(17):
   a=i*pi/16;u=(r+.33)*cos(a);v=(r+.33)*sin(a)
   beam((0,0,z+.06),(u,v,z+.06),.058,'深铝',.119)
   if i%2==0:beam((u*.78,v*.78,z-.342),(u,v,z+.062),.04,'钢')
  ring(0,0,z+.036,r+.244,r+.334,'走廊框',0,pi,40,h=.101)
  for i in [-1,1]:
   box(i*(r+.291),-2.611,z+.019,.071,5.247,.125,'深铝')
  for i in range(7):box(0,-5.201+i*.856,z+.059,6.26,.047,.07,'深铝')

def crosswing(g,name,s,yc):
 # The red, narrow north-south wing is visible across the rear of the light well.
 from stairwell import heart
 heart(g,name,s,yc)
 part(g,name+' · 横楼与端墙')
 D=87.126-X1
 with frame(s*(X1+D/2),yc,H,s*pi/2):

  for j in [-1,1]:
   with frame(j*O,0,0,j*pi/2):
    box(0,-.096,-H+.126,D+.091,.177,H+RISE+.759,BR)
    box(0,-.181,RISE-F+.173,3.941,.193,4.829,WH)
    for lv in range(4):
     zz=lv*F
     box(0,-.171,zz+1.09,1.973,.278,2.167,'象牙铝')
     window(0,-.337,zz+1.185,1.718,1.96,2,2,None,'银白窗框',False,1)
    for dx in [-1.426,-.475,.475,1.426]:
     panel(dx,-.291,RISE-.147,.478,.471,BR)
    for dx in [-D*.5+.107,D*.5-.107]:box(dx,-.178,-H+.116,.269,.194,RISE+H+.562,WH)
    window(0,-.231,-H+.654,2.128,1.818,2,1,'暗窗','银白窗框',True,1)
  roof(0,0,RISE-.047,O*2+.061,D+.038,BR,0,'楼顶',.649)
  for u in (-1,1):
   for j in range(4):
    x=u*(5.942+4.347*j)
    box(x,-.23,RISE+.081,.29,.29,.671,'钢')
  if s>0:
   for j in range(9):
    x=(j-4)*4.493
    if j%2==1:box(x-2.248,-D/2-.127,-H,.316,.291,RISE+H+.41,WH)
    for lv in range(4):
     window(x,-D/2-.035,lv*F+.987,3.363,2.471,4,2,None,'银白窗框',True,1)
    if abs(j-4)>=1:window(x,-D/2-.035,-H+.574,3.247,2.182,3,1,'暗窗','铝框',True,0)
   entry(0,-D/2-.074,-H+.223,5.037,2.865)
   box(0,-D/2-.868,-.204,6.851,2.759,.227,'浅玻璃')
   for j in [-1,1]:box(3.07*j,-D/2-1.618,-H,.222,.26,H,'铝框')
  else:
   with frame(0,-D/2+4.437):lingyun(g)


def lingyun(g):
   part(g,'凌云 · 曲面玻璃窗和东门')
   for sign in [-1,1]:
    box(15.426*sign,-4.921,-H,9.616,1.073,F*4+H+.75,BR)
    for lv in range(5):
     for k in [14.119,16.702]:
      window(k*sign,-5.474,-H+lv*4.021+1.035,1.931,1.842,2,1,'灰窗','象牙铝',True,1)
    box(10.397*sign,-4.693,-H,.716,.66,F*4+H+.74,BR)
    for lv in range(4): ac(10.419*sign,-5.116,lv*F+.82)
    box(sign*16.24,-4.795,F*4+.527,9.98,2.14,.411,BR)
    box(sign*14.108,-6.248,-H+.16,5.375,1.256,.681,BR)
    box(sign*14.108,-6.281,-H+.84,5.151,1.242,.531,'篱深')
   box(0,-4.722,-H,20.289,.549,H+.315,BR)
   with frame(0,-5.034,-H):
    box(0,-.023,.367,14.491,.221,3.004,'瓷白')
    entry(0,-.187,.523,13.532,2.683,10)
    for k in [-2,-1,0,1,2]:box(k*2.688,-.541,.485,.211,.124,2.663,'红陶')
    stairs(0,-2.061,.105,16.53,1.503,.427,4)
   # Curved red spandrels and continuous strip windows
   for k in range(17):
    a,b=18.9*(k/17-.5),18.9*((k+1)/17-.5)
    y1=-6.702+.016*a*a;y2=-6.702+.016*b*b
    with frame((a+b)*.5,(y1+y2)*.5,.103,atan2(y2-y1,b-a)):
     wid=hypot(b-a,y2-y1)
     box(0,1.182,-.106,wid+.03,2.409,4*F+.678,BR)
     for j in range(4):
      z=j*F
      window(0,-.046,z+.944,wid+.015,2.537,1,1,'灰窗','铝框',False,1)
     box(0,0,4*F+.546,wid+.021,.31,.128,'铝框')

def court_void(s,y):
 # Opening for the double staircase. At the side a short balcony covers
 # the through passage, with its own beam over the undercroft.
 return rect(min(32.266*s,75.65*s),y-I+.02,max(32.266*s,75.65*s),y+I-.02)

def undercroft(g,deck):
 for s in (-1,1):
  for x in [3.232,10.741,17.923,25.279]:
   for d in [317.921,324.563,331.178,337.835,346.134,352.21,358.178]:
    if not deck.contains(Point(s*x,d)):continue
    box(s*x,d,.098,.535,.559,H-.455,'白墙')
    box(s*x,d,.101,.556,.58,1.282,'水刷石')
    box(s*x,d,H-.688,.967,.968,.249,WH)
    if x in (3.232,17.923):
     box(s*x+1.63*s,d+.556,H-.563,1.412,.22,.113,'灯球')
     if d not in (317.921,352.21):luminaire(s*x+1.614*s,d+.55,H-.65,4.967,.285,0,1)
 for d in [317.921,324.563,331.178,337.835,346.134,352.21,358.178]:
  for u in [-1,1]:
   if not deck.contains(Point(u*13,d)):continue
   x=12.633 if d<357.7 else 18.823
   w=25.764 if d<357.7 else 13.533
   box(u*x,d,H-.784,w,.266,.339,'白墙')
 for s in [-1,1]:
  for x in [3.232,10.74,17.924,25.276]:
   box(x*s,337.943,H-.682,.292,39.229,.244,'白墙')
  for xx in [6.681,14.329]:
   for d in [320.564,327.58,334.561]:
    slab(roundrect(s*xx,d,5.276,3.994,.237),.083,.145,'台阶','水泥')
  for d in [339.186,344.694]:
   box(s*13.038,d,.131,26.076,.269,.028,'深铝')
   for i in range(109):plane(s*(i+.5)*26.076/109,d,.162,.029,.256,'铝框')
 plane(0,339.188,.113,57.693,38.438,'院内铺装')
 plane(0,341.937,.148,54.916,5.193,'路面')
 for x in [12.237,18.749,25.387]:
  for d in [235.515,241.659,247.833,253.124,260.011,266.087]:
   if deck.contains(Point(x,d)):
    box(x,d,.089,.51,.512,3.104,WH)
    box(x,d,.084,.526,.528,1.649,'水刷石')
    box(x,d,2.937,.816,.791,.223,'装饰瓷')
  box(x,250.952,H-.752,.287,31.082,.312,'浅石')
 plane(17.42,249.184,.166,18.45,19.314,'院内铺装')
def iron(p,q,h=1.073,step=1.57):
 railing(p,q,h,'黑铁',step,10,.049)
 n=max(1,round(length(V(p,q))/step))
 for i in range(n+1):
  u=pair(p,q,i/n)
  box(u[0],u[1],u[2]+h-.075,.087,.087,.112,'深铝')
  box(u[0],u[1],u[2],.113,.113,.114,'深铝')

def sunken(g,name,s,yc):
 part(g,name+' · 下沉内院与大台阶')
 t=-1 if yc<290 else 1
 slab(rect(min(25.971*s,75.852*s),yc-I,max(25.971*s,75.852*s),yc+I),.091,.075,'水刷石','院内铺装')
 for b in (-1,1):
  a=yc+b*9.549
  box(52.477*s,a,.162,44.954,.163,.007,'深灰')
  for x in [46.03,50.66,55.29,59.92,64.55]:
   part(g,name+' · 修剪球丛')
   q=yc+b*7.739
   box(x*s,q,.165,2.411,2.145,.439,'绿化石')
   box(x*s,q,.566,2.456,2.198,.071,'台阶')
   box(x*s,q,.637,2.384,2.133,.035,'土壤')
   orb(x*s,q,1.202,1.456,1.23,.996,'篱深',16,9,noise=.079)
   orb(x*s,q,1.31,1.433,1.224,.931,'篱绿',16,8,noise=.074,tint=.856)
 # Broad, two-part exterior descent, offset to one side of the opening.
 part(g,name+' · 花岗石台阶与栏杆')
 top=32.287;mid=36.048;end=41.496
 d0=yc-3.827*t;w=11.783
 rise=(H-.166)/2
 with frame(0,d0,0,s*pi/2):
  stairs(0,-end,.166,w,3.777,rise,11,'台阶','浅石',.185)
  box(0,-(end-4.671),.163,w,1.807,rise,'台阶')
  stairs(0,-mid,.166+rise,w,mid-top,rise,11,'台阶','浅石',.167)
  box(0,-(mid+top)*.5,.16,w,mid-top,rise+.006,'台阶')
  for k in (-1,1):
   u=k*(w*.5+.093)
   box(u,-(end-4.671),.16,.217,1.856,rise+.137,'浅石')
   for i in range(2):
    a,b=[(top,mid),(end-3.777,end)][i]
    h=H-i*rise
    beam((u,-a,h+.074),(u,-b,h-rise+.074),.208,'台阶',.186)
  u=s*t*(w*.5+.132)
  for a,c,h,j in [(top,mid,H,H-rise),(mid,end-3.777,H-rise,H-rise),(end-3.777,end,H-rise,.166)]:
   iron((u,-a,h+.174),(u,-c,j+.174),1.015,1.245)
  for k in [-2.291,2.291]:
   for x in [1,2,3]:plane(k,-top+.271*x,H+.003,.09,.211,'浅灰')
 # The viewing terrace extends from the upper plaza over the portal.
 # Its return railing is at the open edge of the well, not across the exit.
 q=yc+t*2.32
 box(32.189*s,yc+t*5.997,H-.576,.359,7.485,.787,'浅石')
 box(32.189*s,yc+t*5.997,H+.173,.412,7.485,.054,'台阶')
 iron((s*32.189,q,H+.219),(s*32.189,yc+t*9.63,H+.219),1.013)
 box(s*32.213,q,H,.493,.528,1.226,WH)
 box(s*32.213,q,H+1.197,.571,.589,.103,'浅石')
 box(s*32.201,yc+t*9.56,H-.241,.361,.402,1.354,WH)
 box(s*32.201,yc+t*9.56,H+1.123,.491,.474,.081,'浅石')
 box(29.68*s,q,H-.382,5.342,.365,.547,'浅石')
 box(29.68*s,q,H+.162,5.376,.396,.067,'台阶')
 iron((s*27.01,q,H+.219),(s*32.25,q,H+.219))
 box(31.961*s,yc+t*5.934,H-1.025,.485,7.75,.579,'瓷白')
 box(31.961*s,yc+t*9.39,.159,.451,.49,H-.89,'瓷白')
 for a in [29.15,31.93]:
  box(a*s,yc+t*5.748,H-.734,.297,7.77,.289,'白墙')
 for y in [3.687,7.971]:
  box(28.929*s,yc+t*y,H-.714,6.038,.282,.27,'白墙')
  box(27.61*s,yc+t*y,H-.777,1.213,.172,.067,'电管')
  box(27.61*s,yc+t*y,H-.802,1.16,.145,.025,'日光灯管')
 # The album board and low granite plinth at the head of the steps.
 part(g,name+' · 教学楼校园生活展板')
 with frame(s*28.898,yc+t*2.687,H,pi if t==1 else 0):
  box(0,-.013,.002,2.643,.352,.128,'水刷石')
  box(0,-.012,.126,2.662,.378,.029,'浅石')
  for k in (-1,1):box(k*1.083,.075,.123,.061,.067,1.19,'铰链')
  box(0,0,.179,2.605,.064,1.245,'银白窗框')
  panel(0,-.044,.193,2.568,1.216,'院口展板',full=True)
  panel(0,.044,.193,2.568,1.216,'院口展板',r=pi,full=True)
  for k in (-1,1):box(1.305*k,-.021,.173,.027,.094,1.257,'铰链')
 # A narrow bed behind the guard rail. Its coping continues the stair cheek.
 if name=='修远':
  st=prng.getstate()
  part(g,name+' · 扶梯边的常绿灌木')
  x=30.886*s;y=yc+t*1.676
  box(x,y,H-.032,2.416,.835,.373,'水刷石')
  box(x,y,H+.313,2.491,.882,.055,'台阶')
  plane(x,y,H+.369,2.307,.731,'土壤')
  for m in range(6):
   u=x+(m-2.5)*.388*s;z=H+U(.55,.782)
   orb(u,y,z,.383,.326,.377,'篱深',10,7,noise=.106)
   for k in range(45):
    r=U(0,tau);h=U(-.54,1);a=cos(r)*sqrt(1-h*h);b=sin(r)*sqrt(1-h*h)
    orb(u+.352*a,y+.309*b,z+.36*h,.071,.063,.158,pick(['篱深','篱绿']),5,3,noise=.217,tint=U(.58,1.02))
  prng.setstate(st)
 part(g,name+' · 池底铺地')
 for a in (-1,1):
  # Two usable portals through each bicycle arcade to the outside path.
  with frame(73.187*s,yc+I*a,.149,pi if a<0 else 0):
   plane(0,6.969,.093,3.556,13.862,'院内铺装')
   for u in (-1,1):
    box(u*1.824,5.596,.091,.133,11.567,.057,'台阶')
    box(u*1.767,5.923,.136,.056,11.496,.064,'深灰')
   for d in (2.221,7.974,11.496):
    box(0,d,2.818,1.132,.194,.101,'电管')
    box(0,d,2.792,1.051,.171,.037,'日光灯管')
   box(0,.227,2.343,.661,.104,.274,'出口绿')
   text3('出口',0,.169,2.475,.188,'温白','bold',1.348,.017)
   for u in (-.211,.211):box(u,.22,2.61,.027,.022,.421,'走廊框')
 for u in range(11):
  for a in [-1,1]:
   plane(s*(41.868+u*2.218),yc+a*4.883,.178,.044,9.364,'水刷石')
 for d in (-6.116,-3.064,0,3.064,6.116):
  plane(s*52.784,yc+d,.177,21.994,.043,'水刷石')
 # Stone cheek walls flank the exit stairs below the railings.
 box(32.08*s,d0,.15,.357,w+.462,H-.566,'水刷石')
 for x in [27.139,31.914]:
  box(s*x,yc+1.884*t,.148,.451,.456,H-.395,'白墙')
  box(s*x,yc+1.884*t,.14,.462,.477,1.114,'水刷石')
 # Low rectangular red court, brick bench sides and an accessible path around it.
 part(g,name+' · 内院红砖矮墙与后门')
 with frame(s*66.973,yc,.17):
  box(0,0,0,5.82,8.504,.577,'暗红石')
  plane(0,0,.579,5.826,8.501,'红陶',.812)
  for a in [-1,1]:
   box(a*2.911,0,0,.235,8.916,.786,BR)
   box(0,a*4.302,0,5.764,.287,.786,BR)
   box(a*2.911,0,.786,.272,8.922,.034,'教室浅砖')
   box(0,a*4.306,.786,5.763,.321,.034,'教室浅砖')
 # The entry screen is independent of the sunken court return walls.
 # Short slits on either side let light through below a single stone coping.
 part(g,name+' · 门厅前红砖影壁')
 with frame(s*69.891,yc,0,0 if s==1 else pi):
  box(0,0,.974,.298,8.728,.485,BR)
  box(.001,0,1.459,.299,5.872,.572,BR)
  for a in (-1,1):
   box(0,4.186*a,1.455,.299,.364,.592,'影壁压顶')
   box(0,4.013*a,1.464,.321,.078,.565,'影壁压顶')
   box(0,3.469*a,1.459,.334,1.105,.037,'影壁压顶')
  box(0,0,2.027,.394,8.947,.052,'影壁凹线')
  box(0,0,2.079,.424,8.945,.458,'影壁压顶')
  box(0,0,2.537,.406,8.92,.019,'影壁凹线')
  box(0,0,2.556,.441,9.01,.135,'影壁压顶')
  box(0,0,2.691,.49,9.089,.054,'影壁压顶')
  box(0,0,2.745,.467,9.073,.015,'台阶')
  for a in (-1,1):
   for u in (-3.16,-1.9,-.63,.63,1.9,3.16):
    box(a*.212,u,2.087,.004,.007,.447,'影壁凹线',.89)
  # The continuous landing is level with the door. Turn to either side
  # before stepping onto the lower courtyard paving.
  box(1.53,0,.157,2.824,7.82,.331,'门厅平台')
  for a in (-1,1):
   box(1.54,a*4.085,.158,2.792,.354,.167,'门厅平台')
   for v,z in [(3.909,.488),(4.263,.325)]:
    box(1.54,a*v,z-.047,2.8,.034,.047,'台阶')
    for delta in [.029,.061,.093]:box(1.54,a*(v-delta),z,2.755,.012,.002,'防滑条')
  for u in [.781,1.507,2.232]:
   box(u,0,.488,.009,7.8,.002,'影壁凹线')
  for k in range(-5,6):
   box(1.53,k*.718,.488,2.795,.008,.002,'影壁凹线')
  box(2.876,0,.488,.439,2.211,.008,'水磨石地面')
 for x in [40.636,56.684]:
  for a in [-1,1]:
   cyl(x*s,yc+3.983*a,.164,.327,.011,'深灰',20)
   cyl(x*s,yc+3.983*a,.175,.293,.013,'水刷石',20)
def schoolhouse(name,s,yc,idx):
 g='0'+str(idx+5)+'  '+name+'楼 · 教学组团'
 for b in [-1,1]:
  tag=name+' · '+('北' if b<0 else '南')+'楼'
  with frame(s*C,yc+b*I,H,pi if b<0 else 0):
   corridor(g,tag,name,b)
   classrooms(g,tag,name,b,s)
   open_base(g,tag,s,b)
  spiral_tower(g,tag,s,b,name,yc)
 crosswing(g,name,s,yc)
 sunken(g,name,s,yc)
