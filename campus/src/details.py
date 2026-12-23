"""Individual facade components, vertical circulation, fittings and lights."""
from geometry import *
from letters import text3

def window(x,y,z,w,h,cols=3,rows=1,mat=None,frameMat='象牙铝',sill=True,detail=1):
 # Front normal -Y. Raised surround, narrow head vent, separate sashes.
 if mat==None:mat=pick(['玻璃','明窗','暗窗','玻璃','灰窗','廊窗'])
 b=.065 if detail else .055
 light=U(.66,1)
 panel(x,y-.027,z,w,h,'墨',.65)
 panel(x,y-.05,z+b*.75,w-b*1.4,h-b*1.5,mat,light)
 for a in range(cols+1):
  xx=x+w*(a/cols-.5)
  if detail>1 or a in (0,cols) and detail:
   box(xx,y-.067,z,b,.104,h,frameMat,faces=11)
  else:panel(xx,y-.081,z,b,h,frameMat)
 for level in [0.,1.]+([.729] if rows==2 else ([.36,.72] if rows==3 else [])):
  zz=z+level*h-b/2
  if detail>1:box(x,y-.073,zz,w+.043,.117,b,frameMat,faces=49)
  else:panel(x,y-.091,zz,w+.04,b,frameMat)
 if sill:box(x,y-.099,z-.093,w+.21,.235,.112,'灰瓷',faces=59)
 if detail>=2:
  for i in range(cols):
   if prng.random()<.17:
    panel(x+w*((i+.5)/cols-.5),y-.061,z+h*.12,w/cols*.91,h*.60,pick(['明窗','浅玻璃','灰窗']),U(.58,.86))
def wall_windows(y,x1,x2,z0,w,h,pitch,floors,dist,mat='玻璃',cols=3,rows=2,frameMat='象牙铝',sill=True,detail=1):
 for a in range(floors):
  for x in lin(x1,x2,max(1,round((x2-x1)/pitch))):
   window(x,y,z0+a*dist,w,h,cols,rows,mat,frameMat,sill,detail)
def ac(x,y,z,detailed=True):
 box(x,y-.265,z,.94,.46,.64,'暖白',faces=63)
 panel(x+.37,y-.508,z+.05,.14,.5,'浅灰')
 panel(x+.368,y-.512,z+.41,.134,.055,'蓝')
 if detailed:
  post((x-.105,y-.497,z+.319),(x-.105,y-.519,z+.319),.258,'深灰',10)
  for j in range(-3,4):panel(x-.105,y-.531,z+.315+j*.061,sqrt(.248**2-(j*.061)**2)*2,.022,'铝框')
  for s in [-1,1]:box(x+.31*s,y-.263,z-.05,.045,.52,.054,'钢')
 else:panel(x-.105,y-.501,z+.07,.54,.5,'深灰')
def entry(x,y,z,w,h,n=4):
 box(x,y+.04,z,w+.29,.23,h+.18,'浅石')
 window(x,y-.095,z+.068,w,h,n,2,'玻璃','铝框',False,2)
 for i in range(n):
  xx=x-w/2+(i+.5)*w/n
  box(xx,y-.226,z+.13,w/n-.06,.043,.13,'铝框')
  box(xx,y-.225,z+1.055,w/n-.06,.055,.088,'铝框')
  box(xx+(.5*w/n-.1)*(1 if i%2==0 else -1),y-.283,z+.69,.033,.042,.78,'亮钢')
def parapet(x,y,z,w,d,m='瓷白',h=.81,t=.24,cap='铝框'):
 for s in [-1,1]:
  for a,b,c,e in [(x,y+(d-t)*.5*s,w,t),(x+(w-t)*.5*s,y,t,d-2*t)]:
   box(a,b,z,c,e,h,m,faces=15);box(a,b,z+h,c+.074,e+.074,.075,cap,faces=31)
def roof(x,y,z,w,d,m='瓷白',details=1,flat='楼顶',h=.8):
 box(x,y,z-.19,w+.24,d+.24,.19,m,faces=47)
 plane(x,y,z+.003,w,d,flat)
 parapet(x,y,z,w+.16,d+.16,m,h)
 if not details:return
 n=max(2,round(w/10))
 for i in range(n):
  a=x+(i+.5-n/2)*w/n
  b=y+d*.17
  if i%3==1:
   box(a,b,z,min(w/n*.75,6.),min(5,d*.35),2.15,m)
   box(a,b,z+2.15,min(w/n*.75,6.)+.34,min(5,d*.35)+.32,.22,'浅灰')
   panel(a,b-min(5,d*.35)/2-.021,z+.07,1.18,1.94,'深灰')
   box(a,b,z+2.37,1.2,.9,.4,'铝框')
  else:
   box(a,b,z,2.7,1.55,.21,'水泥')
   box(a,b,z+.21,2.45,1.28,.98,'铝框')
   for j in [-.57,.57]:
    cyl(a+j,b,z+1.19,.49,.08,'深灰',10)
    cyl(a+j,b,z+1.27,.15,.035,'浅灰',8)
   for j in range(4):panel(a,b-.651,z+.33+j*.2,2.34,.13,'深灰')
  box(a,y-d*.26,z,.22,.26,U(.55,1.1),'铝框')
 box(x,y+d*.34,z+.2,w*.9,.22,.2,'钢')
def railing(p,q,h=1.04,m='黑铁',step=1.8,detail=0,th=.054):
 l=length(V(p,q));n=max(1,round(l/step))
 for i in range(n+1):
  a=pair(p,q,i/n);beam(a,offset(a,z=h),th*1.4,m,endcaps=False)
 for k in ([.14,.89,1] if detail else [.31,.66,1]):
  beam(offset(p,z=h*k),offset(q,z=h*k),th*(1.45 if k==1 else .76),m,endcaps=False)
 if detail:
  for i in range(n*detail):
   a=pair(p,q,(i+.5)/(n*detail))
   panel_th=th*.51
   beam(offset(a,z=h*.14),offset(a,z=h*.89),panel_th,m,endcaps=False)
def stairs(x,y,z,w,d,h,n,m='台阶',edge='浅石',sides=0):
 # Flights rise into +Y.
 if n<=0:return
 for i in range(n):
  f=y+i*d/n;zz=z+h*i/n;g=f+d/n
  quad((x-w*.5,f,zz),(x+w*.5,f,zz),(x+w*.5,f,zz+h/n),(x-w*.5,f,zz+h/n),m,.8)
  plane(x,(f+g)*.5,zz+h/n,w,d/n,m,.99)
  if edge:plane(x,f+.025,zz+h/n+.003,w,.05,edge)
  for s in [-1,1]:
   u=x+s*w*.5
   p=[(u,f,z),(u,g,z),(u,g,zz+h/n),(u,f,zz+h/n)]
   face(p if s>0 else p[::-1],m)
 if sides:
  for s in [-1,1]:
   v=x+s*(w*.5+sides/2)
   beam((v,y,z+.09),(v,y+d,z+h+.09),sides,'浅石',.22)
def bench(x,y,z=0,r=0,w=2.15,back=True):
 with frame(x,y,z,r):
  for s in [-1,1]:box(s*w*.35,0,0,.17,.53,.413,'深灰')
  for j in range(5):box(0,j*.109-.218,.411,w,.1,.062,'木板')
  if back:
   for s in [-1,1]:beam((s*w*.35,.21,.26),(s*w*.35,.32,.932),.049,'黑铁')
   for j in range(3):box(0,.214+j*.023,.57+.126*j,w,.056,.112,'木板')
def lamp(x,y,z=0,kind=0,r=0):
 with frame(x,y,z,r):
  h=(4.2,7.9,5.2,2.6,12)[kind]
  if kind==4:
   for k in [-3.,3.]:luminaire(0,k,h+.148,10.3,.56,1.13)
  else:
   luminaire(0,0,h-(.29 if kind==3 else .03),[5.33,8.77,6.36,3.35][kind],.68,.864)
  a='黑铁' if kind in (0,3) else '钢'
  cyl(0,0,0,.165,.18,a,8,.15);cyl(0,0,.175,.112,h-.175,a,8,.058)
  if kind==0:
   for s in (-1,1):
    beam((0,0,h-.6),(s*.49,0,h-.56),.073,a);cyl(s*.49,0,h-.58,.043,.18,a,7)
    cyl(s*.49,0,h-.43,.106,.071,a,8);orb(s*.49,0,h-.202,.187,.187,.193,'灯球',9,5)
   cyl(0,0,h-.1,.12,.12,a,8);orb(0,0,h+.194,.23,.23,.242,'灯球')
  if kind in (1,2):
   cyl(0,0,h-.35,.115,.28,a,10,.37);cyl(0,0,h-.07,.39,.13,'灯球',12,.67);cyl(0,0,h+.06,.71,.095,a,12,.5)
  if kind==3:
   cyl(0,0,h-.56,.22,.5,'灯球',8);cyl(0,0,h-.06,.33,.175,a,8,.05)
  if kind==4:
   for s in [-1,1]:
    beam((0,0,h-.65),(0,3*s,h+.24),.104,'钢')
    box(0,3*s,h+.19,.51,1.31,.14,'钢');box(0,3*s,h+.139,.45,1.23,.057,'暖灯')
def planter(x,y,z,r=.64,plant=True):
 cyl(x,y,z,r*.69,r*.16,'深灰',12)
 cyl(x,y,z+r*.16,r*.61,r*.81,'暗红石',16,r*.98)
 cyl(x,y,z+r*.96,r*1.02,r*.13,'陶墙',16)
 cyl(x,y,z+r*1.09,r*.9,.02,'土壤',16)
 if plant:
  for i in range(3):
   orb(x,y,z+r*(1.3+i*.405),r*(1.09-i*.215),r*(1.02-i*.212),r*.39,'篱深',9,5,noise=.16)
def flagpole(x,y,z,height=16.8,w=3.9):
 box(x,y,z,2.1,2.1,.31,'深灰')
 box(x,y,z+.31,1.69,1.69,.21,'浅石')
 cyl(x,y,z+.52,.162,height-.52,'亮钢',16,.071)
 orb(x,y,z+height+.04,.125,.125,.125,'金字',12,7)
 cyl(x-.19,y,z+.52,.012,height-.82,'铝框',5)
 # Cloth is already draped in the model. Its fly can move in Three.js.
 with frame(x,y,z+height-.21,pi-.12):
  def p(u,v):
   return (.086+u*w*.91, .24*sin(u*8.2-v*1.6)*u**.66+.105*sin(u*15+v*1.2)*u,.112*sin(u*8.-v)*u-w*v*2/3-.24*u*u)
  for i in range(40):
   for j in range(12):
    a=i/40;b=(i+1)/40;c=j/12;d=(j+1)/12
    uv=[(a,d),(b,d),(b,c),(a,c)]
    face([p(u,v) for u,v in uv],'国旗',uv=uv)
