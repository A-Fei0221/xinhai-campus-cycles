"""Everyday details. The traffic, students and their paths are illustrative."""
from details import *
PARKED='21  车棚与停放的车辆'
LIFE='22  校园生活 · 人物'
import uniform
ACTORS=uniform.names
def car(name,col,touring=False):
 part(PARKED,name,True,'car')
 # Cross sections from the front fascia to the boot. Positive Y faces rear.
 material(name+'漆',col,rough=.224,metal=.37,kind=5);paint=name+'漆'
 shape=[(-2.218,.71,.65,.09),(-2.112,.837,.716,.08),(-1.809,.894,.786,.065),(-1.318,.911,.84,.06),(-.955,.901,.914,.047),(-.313,.883,1.387,.036),(.06,.879,1.44,.025),(.825,.881,1.421,.046),(1.493,.901,1.031,.067),(1.852,.89,.97,.046),(2.152,.826,.933,.072),(2.21,.751,.867,.092)]
 if touring:
  shape[5:10]=[(-.41,.883,1.482,.03),(.06,.911,1.564,.022),(1.38,.903,1.526,.046),(1.79,.906,1.463,.061),(2.122,.899,1.052,.069)]
 def slice(row):
  y,w,h,k=row
  side=[(w*.912,y,.236),(w*.984,y,.364),(w,y,min(h-.112,.788)),(w-.065,y,min(h-.051,.912)),(w*.801,y,h-.016),(w*.591,y,h)]
  return side+[(-x,b,z) for x,b,z in side[::-1]]
 rows=list(map(slice,shape))
 for i,(a,b) in enumerate(zip(rows,rows[1:])):
  for j in range(12):
   p=(j+1)%12
   window=(i in ([4,5,6,7,8] if touring else [4,5,6,7]) and (j in [3,7] or (i in (4,8 if touring else 7) and j in (4,5,6))))
   mat='车玻璃' if window else '轮胎' if j==11 else paint
   quad(a[j],b[j],b[p],a[p],mat,tint=(.82 if j in (1,9) else 1))
 for j in range(5):
  quad(rows[0][j],rows[0][j+1],rows[0][-2-j],rows[0][-1-j],paint)
  quad(rows[-1][-1-j],rows[-1][-2-j],rows[-1][j+1],rows[-1][j],paint)
 for side in [-1,1]:
  u=lambda x:x*side
  for d in [-1.328,1.372]:
   p=lambda x:(u(x),d,.324)
   post(p(.722),p(.936),.324,'轮胎',16);post(p(.937),p(.951),.221,'钢',16)
   post(p(.952),p(.956),.161,'深铝',10)
   for k in range(5):
    r=tau*k/5
    beam(p(.959),(u(.959),d+.191*cos(r),.324+.191*sin(r)),.04,'铝框',.026,endcaps=False)
  beam((u(.831),.117,.881),(u(.717),.083,1.419+(.144 if touring else 0)),.067,'轮胎')
  for k in [4,7 if not touring else 8]:
   start=rows[k][3];end=rows[k+1][4]
   if k!=4:start,end=rows[k][4],rows[k+1][3]
   beam((u(start[0]),*start[1:]),(u(end[0]),*end[1:]),.063,paint)
  for d in [-.153,.94]:box(u(.89),d,.774,.027,.161,.027,'钢')
  beam((u(.79),-.763,.939),(u(.963),-.74,.955),.04,'深铝')
  orb(u(.956),-.738,.98,.121,.057,.069,paint,7,4)
  box(u(.514),-2.21,.525,.371,.055,.093,'象牙铝')
  box(u(.563),2.202,.694,.351,.073,.123,'红')
 box(0,-2.229,.379,.811,.027,.171,'黑')
 for d in [-2.248,2.217]:box(0,d,.441,.411,.024,.144,pick(['靛蓝','松']))
def parking():
 material('车玻璃','1b3140',rough=.115,metal=.26,kind=5)
 cars=[('栀白小轿车','eeeae3'),('海蓝小轿车','224666'),('银灰小轿车','939da1'),('枣红小轿车','963d37'),('炭黑旅行车','343d44'),('月白旅行车','e1e5e4')]
 for i,(key,col) in enumerate(cars):car(key,col,i>=4)
 weights=[0,0,0,0,0,1,2,2,3,4,4,4,5,5]
 for side in [-1,1]:
  for i,yy in enumerate([-29.48,-17.119,-8.06,3.761,12.874]):
   for j in range(16):
    if U(0,1)>[.37,.63,.57,.52,.31][i]:continue
    x=side*(47.2+j*2.786-19.983)+U(-.145,.158)
    y=43.347+yy-U(.12,.32)
    r=pick([0,0,pi])+U(-.04,.04)
    place(cars[pick(weights)][0],x,y,.071,r,U(.936,1.023))
 # Parked along the far curb, away from crossings
 for i in range(-15,16):
  if abs(i)<4 or U(0,1)>.53:continue
  place(cars[pick(weights)][0],i*8.15,-39.891,-.043,-pi/2+U(-.038,.039),U(.956,1.046))
def bike(name,mat):
 part(PARKED,name,True,'prop')
 for s in [-1,1]:
  y=s*.52
  def p(t,x=0,r=.322):return (x,y+sin(t)*r,.325+cos(t)*r)
  for i in range(20):
   a=tau*i/20;b=tau*(i+1)/20
   post(p(a),p(b),.021,'轮胎',5,caps=False)
   if i%2==0:beam((0,y,.325),p(a),.006,'钢',endcaps=False)
  post((-.071,y,.325),(.071,y,.325),.031,'钢',6)
  for k in [-1,1]:
   post((.061*k,y,.325),(.016*k,.442 if s>0 else -.19,.748),.014,mat,5)
   if s<0:post((.056*k,y,.325),(.018*k,-.072,.321),.016,mat,5)
 for a,b,c,d in [(-.072,.32,.438,.737),(-.19,.706,.437,.754),(-.072,.312,-.23,.837),(.44,.739,.402,.945)]:
  post((0,a,b),(0,c,d),.024,mat,6)
 post((-.254,.398,.943),(.254,.398,.943),.015,'钢',6)
 for k in [-1,1]:
  post((.242*k,.398,.942),(.242*k,.281,.963),.021,'轮胎',6)
  post((0,-.072,.321),(.114*k,-.072,.321+.147*k),.016,'铝框',5)
  box(.11*k,-.072,.301+.147*k,.095,.067,.034,'轮胎')
 post((-.102,-.072,.312),(.102,-.072,.312),.092,'深铝',10)
 orb(0,-.224,.842,.092,.144,.037,'轮胎',7,4)
 post((-.035,-.15,.312),(-.14,-.263,.003),.012,'深铝',6)
 box(0,-.684,.631,.071,.04,.069,'红')
def garage():
 names=['自行车 · 钢蓝','自行车 · 银灰','自行车 · 青碧']
 for name,m in zip(names,['蓝','钢','松']):bike(name,m)
 for side in [-1,1]:
  for y in [199.12,205.15,224.92,231.02]:
   for j in range(7):
    if U(0,1)>.81:continue
    place(pick(names),8.994*side,y+(j-3)*.763,.048,(-pi/2 if side>0 else pi/2)+U(-.17,.17),U(.932,1.058))
 part(PARKED,'车棚 · 水磨石地坪')
 for y in [202.443,227.773]:
  plane(0,y,.041,21.294,14.145,'水泥')
  for side in [-1,1]:
   for i in range(16):plane(8.94*side,y+(i-7.5)*.836,.048,2.18,.032,'标线')
def make():
 parking();garage();store_bikes();add_people()

@contextmanager
def joint(key,i):
 # Each glTF mesh has a normal static pose. Optional bone ranges are used in
 # the web tour so motion does not require a draw call per bone or person.
 counts={m:len(a.p)//3 for m,a in parts[key].items()}
 yield
 for m,a in parts[key].items():
  start=counts.get(m,0)
  if len(a.p)//3>start:meta[key].setdefault('joints',{}).setdefault(m,[]).append([start,len(a.p)//3,i])
def add_people():
 uniform.palette()
 poseIndex=0
 for i in range(len(ACTORS)):uniform.student(i,LIFE,joint)
 def person(index,pos,r,route):
  nonlocal poseIndex
  poseIndex+=1
  # Keep the mixed purple-and-grey kit while varying the silhouettes.
  if index<4:
   index=[[0,6,8,6,0,8],[9,1,7,9,1,7],[2,6,2,7,8,2],[3,9,7,3,8,9]][index][(poseIndex//2+index)%6]
  scale=U(.934,.987) if uniform.styles[index][1] else U(.978,1.049)
  place(ACTORS[index],*pos,r,scale)
  nodes[-1]['motion']=route+[U(0,tau)]
 def walk(a,b,z,start,speed,count=1):
  dx=b[0]-a[0];dy=b[1]-a[1];l=hypot(dx,dy)
  for i in range(count):
   n=(i-.5*(count-1))*.874
   u=(dy*n/l,-dx*n/l)
   p=(a[0]+u[0],a[1]+u[1]);q=(b[0]+u[0],b[1]+u[1])
   t=start+U(-.26,.26)
   u=t if a[1]!=103.25 else t-68.2
   pos=(p[0]+t*dx/l,p[1]+t*dy/l,z)
   if u<0:
    u+=2*l+tau*.349
    pos=(q[0]-(u-l-.349*pi)*dx/l-.698*dy/l,q[1]-(u-l-.349*pi)*dy/l+.698*dx/l,z)
   person(prng.randrange(4),pos,atan2(-dx,dy)+(pi if t!=u else 0),[0,*p,*q,u,speed])
 # Paths avoid stairs, doorways and planting. Pairs have different gait phases.
 for a,b,z,f,v,count in [
  ((-13.39,7),(-13.39,86),.067,34,1.15,2),((13.08,91),(13.08,4),.067,56,1.22,1),
  ((-82.01,91.37),(-22.6,91.37),.075,21,1.11,2),((21.82,98.612),(80.12,98.612),.075,12,1.19,2),
  ((-151.2,103.25),(-102,103.25),.086,20,1.09,2),
  ((-92.84,118),(-92.84,201),.048,61,1.16,2),((-99.724,202),(-99.724,118),.048,22,1.18,1),
  ((-92.81,224),(-92.81,398),.048,94,1.23,1),((-99.03,399),(-99.03,227),.048,107,1.14,2),
  ((93.51,402),(93.51,226),.048,74,1.13,2),((99.67,223),(99.67,398),.048,21,1.26,1),
  ((-5.13,195),(-5.13,254),3.59,37,1.22,2),((5.12,260),(5.12,195),3.59,51,1.13,2),
  ((2.1,197),(2.1,262),3.59,17,1.02,1),
  ((23.27,284.831),(23.27,311.521),3.593,7,1.177,2),
  ((6.043,323.34),(6.043,351.74),3.593,21,1.153,1),
  ((-7.2,347.5),(-7.2,322.187),3.593,5,1.23,2),
  ((-85.64,293.58),(-59.92,293.58),.153,16,1.168,2),
  ((-124.25,216.421),(-32.36,216.421),.048,23,1.17,2),
  ((76.177,211.66),(31.29,211.66),.049,23,1.218,1),
  ((-66.23,213.82),(75.21,213.82),.06,50,1.19,1),
  ((-19,114.061),(-19,88.826),.078,7,1.02,1),
  ((-18.35,-9.91),(-46.18,-9.91),.02,15,1.08,2),
 ]:walk(a,b,z,f,v,count)
 for a,b,z,t,v in [
  ((-70.135,347.21),(-34.116,347.21),3.58,18,1.191),
  ((-69.426,347.186),(-33.214,347.186),7.684,6,1.084),
  ((34.977,324.323),(71.101,324.323),3.58,16.38,1.039),
  ((35.564,324.355),(71.101,324.355),3.58,18.597,1.026),
  ((35.761,346.997),(70.113,346.997),3.58,10,1.093),
  ((35.216,324.297),(69.232,324.297),3.58,23,1.025),
  ((35.136,324.298),(69.172,324.298),7.684,3,1.158),
  ((34.519,245.979),(69.182,245.979),7.684,8,1.139),
  ((-32.276,324.691),(-49.21,324.691),3.58,15,1.068),
  ((-33.117,347.998),(-68.341,347.998),15.892,19,1.116),
  ((-60.113,334.12),(-44.103,334.12),.167,6,1.189),
  ((46.427,333.285),(62.584,333.285),.167,14,1.123),
  ((-19.89,342.415),(20.441,342.415),.147,8,1.143)
 ]:walk(a,b,z,t,v)
 # Runners follow lane centrelines. Their speed and stride differ slightly.
 for i,(lane,offset0,speed) in enumerate([(1,145,2.945),(2,145,2.971),(2,243,2.883),(0,73,3.116),(1,76.24,3.011),(1,282,3.004),(2,285,3.161)]):
  r=36.5+(lane+.5)*1.22
  d0=(offset0-139*speed)%(168.78+tau*r);d=d0;l=84.39;cx=-162.8;cy=323.15
  if d<l:x,y,a=r,d-l/2,0
  elif d<l+pi*r:
   a=(d-l)/r;x,y=r*cos(a),l/2+r*sin(a)
  elif d<2*l+pi*r:x,y,a=-r,1.5*l+pi*r-d,pi
  else:
   a=(d-2*l-pi*r)/r+pi;x,y=r*cos(a),-l/2+r*sin(a)
  person(4+i%2,(cx+x,cy+y,.156),a,[1,cx,cy,r,42.195,d0,speed])

 # Quiet clusters on the window side of the gallery. Keep the inside
 # passage and the exit doors free. 2 and 3 are two in-place gestures.
 def pause(x,d,z,heading,style=2,actor=0):
  a=pi*heading/180.
  person(actor,(x,d,z),a,[style,x,d,a,0.,0.,U(.20,.36)])
 def pair(x,d,z):
  pause(x,d,z,U(-107,-55),2,2)
  pause(x+U(.786,1.027),d+U(-.076,.076),z,U(61,112),3,0)
 for u in [34.37,39.86,45.25,52.76,56.93,64.76,66.78,72.131]:
  pair(u,325.66+U(-.092,.061),3.58)
 for u in [36.42,41.541,49.71,59.77,62.34,70.641]:
  pause(u,325.587,3.58,U(-66,66),2,2)
 for u in [38.13,51.08,62.416]:
  pair(u,325.644,7.684)
 pause(52.834,325.558,7.684,51.,2,0)
 for x in [38.21,47.703,61.63]:
  pair(x,246.916,3.58)
 for x in (-61.43,-49.11,-36.831):
  pair(x,346.778,7.684)
 for x in (-53.18,-57.32):
  pause(x,325.689,3.58,32,3,2)


def scooter(name,col):
 part(PARKED,name,True,'prop')
 for j in [-1,1]:
  def axle(x):return (x,j*.552,.233)
  post(axle(-.059),axle(.059),.236,'轮胎',14)
  for k in [-1,1]:
   post(axle(.06*k),axle(.068*k),.157,'深铝',12)
   post(axle(.068*k),axle(.073*k),.097,'钢',9)
   post(axle(.071*k),(.08*k,j*.384,.573),.027,'钢',6)
  for i in range(-2,2):
   def guard(t,x):return (x,j*.552+.267*sin(t*.531),.231+.271*cos(t*.531))
   quad(guard(i,-.091),guard(i,.091),guard(i+1,.091),guard(i+1,-.091),col)
 box(0,-.016,.239,.344,.819,.085,'轮胎')
 box(0,-.032,.321,.332,.797,.048,col)
 orb(0,-.329,.517,.21,.367,.232,col,9,5)
 orb(0,-.309,.732,.212,.342,.074,'轮胎',10,5)
 box(0,-.639,.554,.226,.05,.087,'红')
 box(0,-.652,.461,.161,.037,.091,'书黄')
 post((0,.329,.272),(0,.438,.927),.073,'深铝',8)
 orb(0,.413,.573,.183,.111,.273,col,9,5)
 post((-.325,.411,.988),(.325,.411,.988),.018,'钢',7)
 for a in (-1,1):
  post((a*.228,.411,.989),(a*.333,.395,.987),.029,'轮胎',7)
  post((a*.176,.415,.984),(a*.238,.474,1.148),.009,'铝框',6)
  orb(a*.253,.476,1.161,.061,.028,.039,'深铝',7,4)
  orb(a*.241,.448,1.164,.055,.011,.031,'钢',7,4)
 orb(0,.431,.96,.211,.107,.091,col,8,5)
 orb(0,.508,.954,.143,.071,.066,'象牙铝',8,4)
 box(0,.602,.681,.312,.249,.181,'轮胎')
 box(0,.614,.853,.319,.263,.034,'黑铁')
 post((0,.008,.27),(.231,-.118,.002),.02,'深铝',6)
 if col!='门红砖':
  orb(0,-.679,.888,.233,.139,.169,col,8,5)
  box(0,-.667,.911,.438,.257,.042,'深铝')
def store_bikes():
 types=['电动车 · 珍珠白','电动车 · 蓝灰','电动车 · 枣红','电动车 · 黑色']
 for name,c in zip(types,['白墙','教室蓝','门红砖','深铝']):scooter(name,c)
 alltypes=types+['自行车 · 钢蓝','自行车 · 银灰','自行车 · 青碧']
 part(PARKED,'架空层车位线')
 state=prng.getstate()
 for a in (-1,1):
  for u in (6.681,14.329):
   for d in (320.564,327.58,334.561):
    for s in [-1,1]:
     for i in range(6):
      x=a*u+(i-2.5)*.816
      if U(0,1)<.175:continue
      place(pick(alltypes),x+U(-.047,.047),d+s*.91,.231,pi if s==1 else 0,U(.937,1.052))
  for d in (337.72,346.181,352.057):
   for x in (6.979,14.234,21.797):
    for j in range(7):
     u=a*x+(j-3)*.871
     plane(u-.436,d,.122,.034,2.18,'台阶')
     if U(0,1)<.095:continue
     place(pick(alltypes+types),u,d+U(-.103,.118),.125,U(-.126,.127)+(pi if d>340 else 0),U(.939,1.04))
  for yc in ([257.5,336.25] if a>0 else [336.25]):
   for x in [35.8,40.64,45.6,50.05,54.799,59.56,64.05,68.782]:
    for b in [-1,1]:
     for i in range(4):
      if U(0,1)<.242:continue
      place(pick(alltypes),a*x+(i-1.5)*.767,yc+b*(11.674+U(-.186,.156)),.23,(pi if b<0 else 0)+U(-.17,.17),U(.91,1.041))
 prng.setstate(state)
