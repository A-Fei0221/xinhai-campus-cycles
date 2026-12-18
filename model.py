from math import *
import random as R, numpy as np, pickle
from PIL import Image,ImageDraw,ImageFont
R.seed(53)
U=R.uniform
parts={}; instances={}
def group(name,x=0,y=0,a=0):
 global g,X,Y,C,S
 g=parts.setdefault(name,[]);X=x;Y=y;C=cos(a);S=sin(a)
def p(x,y,z):return (X+C*x-S*y,Y+S*x+C*y,z)
def face(c,*vs):g.append((c,[p(*v) for v in vs]))
def box(x,y,z,w,d,h,c,a=0):
 A=cos(a)*w/2;B=sin(a)*w/2;D=cos(a)*d/2;E=sin(a)*d/2
 v=[(x+i*A-j*E,y+i*B+j*D,k) for k in (z,z+h) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]
 for f in [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]:face(c,*(v[i] for i in f))
def tube(o,b,r,c,n=10,t=None):
 u=np.subtract(b,o);u=u/np.linalg.norm(u);v=np.cross(u,(0,0,1) if abs(u[2])<.9 else (1,0,0));v/=np.linalg.norm(v);w=np.cross(u,v)
 q=[cos(i*tau/n)*v+sin(i*tau/n)*w for i in range(n)]
 l=[o+r*j for j in q];h=[b+(r if t==None else t)*j for j in q]
 for i in range(n):face(c,l[i-1],l[i],h[i],h[i-1])
 face(c,*h);face(c,*l[::-1])
def cyl(x,y,z,r,h,c,n=32,t=None):tube((x,y,z),(x,y,z+h),r,c,n,t)
def orb(x,y,z,r,h,c,n=12,rough=0,half=False):
 for k in range(0 if half else -n//4,n//4+1):
  a=tau*k/n
  q=[(x+r*cos(a)*cos(i*tau/n)*U(1-rough,1+rough),y+r*cos(a)*sin(i*tau/n)*U(1-rough,1+rough),z+h*sin(a)*U(1-rough,1+rough)) for i in range(n)]
  if k>(0 if half else -n//4):
   for i in range(n):face(c,l[i-1],l[i],q[i],q[i-1])
  l=q
W='e4dfd2';B='a14d39';D='303840';G='405465';M='9caaae';K='c6b495';P='b5aba0';L='677438';F='43582a';Yel='edbf62'
group('01 北门')
for s in [-1,1]:
 x=s*10.5
 box(x,0,0,2,2,8,B);box(x,0,8,1.93,1.94,1.05,G)
 box(x+s*1.45,0,0,.58,3.77,9.11,W);box(x,0,9.1,3.5,3.8,.42,W)
 box(x-s*1.23,0,0,.49,2.52,7.4,W);box(x+s*2.76,0,0,.44,5,8,W)
 for i in range(4):box(x+s*1.06,-.25,i*2,.17,1.1,1.96,G)
 cyl(x,0,8,.48,.8,'705538',32,.27)
 box(s*20,0,0,5,6,3.5,G);box(s*20,0,3.5,5.6,6.6,.34,W)
 for j in range(17):box(s*(13.5+j*.24),0,0,.05,.08,2.2,D)
 for j in range(40):
  xx=s*(23+j*2.8);box(xx,0,0,.28,.5,2.24,W)
  for k in range(9):box(xx+s*k*.31,0,0,.045,.05,1.86,D)
  box(xx+s*1.4,0,1.63,2.8,.06,.075,D)
for r,y,c in [(.63,-1.06,W),(.54,-1.09,'873442')]:tube((-10.5,y+.06,5.9),(-10.5,y,5.9),r,c,48)
for i in range(3):box(-10.5,-1.1,5.72+i*.15,.84,.04,.06,W)
def sign(name,x,y,z,size):
 im=Image.new('L',(72,72*len(name)));dr=ImageDraw.Draw(im);ft=ImageFont.truetype('C:/Windows/Fonts/simkai.ttf',68)
 for i,ch in enumerate(name):dr.text((36,i*72+36),ch,255,font=ft,anchor='mm')
 for j,row in enumerate(np.array(im)>90):
  for a,b in np.where(np.diff(np.r_[False,row,False]))[0].reshape(-1,2):box(x+((a+b)/2-36)*size,y,z-j*size,(b-a)*size,.065,size*1.01,Yel)
sign('江苏省新海高级中学',10.5,-1.045,7.69,.0094)
def window(x,y,z,w=1.94,h=2.3):
 for side in [-1,1]:
  box(x+side*w/2,y-.11,z-.04,.095,.28,h+.14,'66594d')
 box(x,y-.12,z+h,w+.2,.33,.12,W)
 box(x,y-.127,z,w,.15,h,R.choice([G,G,'394d5b','52606a','304555']))
 box(x,y-.22,z-.06,w+.19,.32,.09,M);box(x,y-.22,z+h*.68,w,.06,.066,M);box(x,y-.22,z,.063,.06,h,M)
for s in [-1,1]:
 for k in range(4):box(s*(18+k*1.46),0,0,.36,6.7,4.9,W)
 for j in range(8):box(s*(17.7+j*.64),-3.07,0,.057,.12,3.56,M)
 box(s*20,-3.09,2.72,5.2,.12,.1,M)
# segmented arc around the ceremonial plaza
def pier(x,y,w,h,z=0,c=W):box(x,y,z,w,1.08,h,c)
def pane(x,y,z,w,h):
 box(x,y,z,w,.22,h,R.choice([G,'21343d','283946','344657']))
 for i in range(int(w/1.09)+1):box(x-w/2+i*w/max(1,int(w/1.09)),y-.267,z,.077,.133,h,M)
 for j in np.arange(z+.1,z+h,1.92):box(x,y-.249,j,w,.147,.096,M)
def parapet(w,d,h):
 for s in [-1,1]:
  box(0,d/2+s*(d/2-.1),h,w,.19,.34,M);box(s*(w/2-.1),d/2,h,.19,d,.32,M)
 box(0,d/2,h+.011,w-.25,d-.25,.093,'6a6866')
def roof(w,d,h):
 parapet(w,d,h)
 for j in range(-int(w//2)+4,int(w//2),9):
  box(j,d*.7,h+.1,2.9,2.3,1.04,M)
  for k in range(5): box(j,d*.7-1.19,h+.24+.16*k,2.69,.16,.071,D)
def truss(width,z,amp):
 for j in range(10):
  x=j*width/10-width/2;b=x+width/10
  def top(t):return z+1.4+amp*(1-(2*t/width)**2)
  tube((x,-1.06,z if j%2 else top(x)),(b,-1.06,z if j%2==0 else top(b)),.105,W,8)
  tube((x,-1.06,top(x)),(b,-1.06,top(b)),.14,W,8)
  if amp:box((x+b)/2,-.88,top((x+b)/2),b-x,.69,18.4-top((x+b)/2),W)
 box(0,-.85,z-.17,width,.9,.23,W)
def relief():
 for k in [-1,1]:
  box(k*4.5,-.96,2.6,.15,.21,11.8,'aaa79f')
 for i,c in enumerate([W,'c9c3b8','e8e3d9','b49d84']):box(0,-1.19-i*.12,2.61+i*.4,9.92-.8*i,.33,9.92-.8*i,c)
 def stone(i,j):
  a=i/100;b=j/100
  t=.008*sin(a*62+b*20)+.009*cos(a*70-b*31)+.007*sin(65*b+12*cos(a*41))+.09*max(0,min(1,(.011-(a-.66)**2-(b-.79)**2)*800))
  for k in range(3):t+=.134*min(1,max(0,(.71-k*.17+.087*sin(a*10+k*2.7)+.05*sin(a*28+k*2)-b)*32))
  if b<.21:t=.39+.038*sin(121*b+3*sin(a*9))
  return ((a-.5)*7.49,-1.84-t,3.83+b*7.49)
 v=[[stone(i,j) for i in range(101)] for j in range(101)]
 for j in range(100):
  for i in range(100):face('b9a38d',v[j][i],v[j][i+1],v[j+1][i+1],v[j+1][i])
def unit(w,h):
 box(0,8.5,0,w,16.45,h,B);roof(w,16.8,h)
 for j in range(-int(w*.5)+2,int(w*.5),4):
  for k in range(5):box(j,16.85,k*4+.9,2.32,.22,2,G)
 for k in range(5):
  box(0,-1.49,.117*k,w,4.2-.57*k,.12,'9e9a94')
 for k in range(5):
  for i in range(-int(w*.5)+1,int(w*.5),4):box(i,-.039,k*4+.39,3.99,.83,3.98,W)
def band(w,z,h):
 box(0,-.45,z,w,.94,h,W)
def topfloor(w,n):
 band(w,16.2,1.55);band(w,20.13,1.03)
 for i in range(n):
  x=-w/2+(i+.5)*w/n
  pane(x,-.63,17.72,2.18,2.44)
  for k in [-1,1]:pier(x+k*(w/n+2.18)/4,-.47,(w/n-2.18)/2,2.44,17.72)
  box(x,-.97,19.45,2.18,.09,.063,M)
  box(x,-.97,17.68,2.42,.32,.097,M)
group('02 正门大厅',0,152)
unit(33,24);topfloor(33,9)
box(0,-.14,21.14,34,.65,3.14,B)
for i in range(-5,6):window(i*2.87,-.52,21.21,2.22,1.93)
pane(0,-.58,.54,32.7,16.29)
for s in [-1,1]:
 cyl(s*14.93,-1.34,0,2.18,24.1,B,80)
 for x in (6.34,9.8):pier(x*s,-.88,1.65,16.92)
 for z in [4.5,8.55,12.5,16.1]:box(s*9.7,-.89,z,7.2,.85,1.62,W)
 for x in (3.43,5.16):box(s*x,-1.48,.45,.21,.67,8.56,'b69154')
 box(18*s,1,0,1.38,2.3,24,B);box(16*s,.65,22,5,1.71,2.18,B)
truss(11.67,13.3,1.67)
box(0,-1.47,7.33,11.8,.48,5.45,D);box(0,-1.76,7.53,11.43,.13,5.06,'165772')
for k in range(48):box(0,-1.845,7.56+.103*k,11.4,.026,.012,'283946')
for j in range(4):
 for i in range(48):
  xx=-5.6+i*.235;box(xx,-1.855,7.91+j*.22+.25*sin(xx*.73+j*.4),.24,.046,.056,'68a9b1')
im=Image.new('L',(740,72));ImageDraw.Draw(im).text((370,36),'江苏省新海高级中学',font=ImageFont.truetype('C:/Windows/Fonts/simkai.ttf',68),fill=255,anchor='mm')
for j,row in enumerate(np.array(im)>90):
 for a,b in np.where(np.diff(np.r_[False,row,False]))[0].reshape(-1,2):box(((a+b)/2-370)*.014,-1.88,10.92-j*.014,(b-a)*.014,.053,.0141,'e3ecf5')
for i in range(-2,3):box(i*1.19,-1.03,.6,1.17,.12,3.4,'696656');box(i*1.19,-1.122,.85,1.06,.062,2.99,'42433d')
for s in [-1,1]:
 x=s*16.5;y=152
 for i in range(2):
  a=-s*(.199+.293*i);w=28
  x+=s*14*cos(a);y+=s*14*sin(a)
  group('03 弧形双翼',x,y,a)
  unit(w,21.15);topfloor(w,8)
  pane(0,-.52,.59,27.9,15.84)
  for k in [-1,1]:
   pier(k*8.5,-.53,2.31,16.27)
   pier(k*12.99,-.53,2.11,16.27)
   for z in [4.5,8.55,12.56,16.04]:pier(k*10.78,-.53,2.6,1.68,z)
   box(k*3.54,-.81,.57,.32,.29,13.14,W)
  for z in [3.31,13.88]:box(0,-.86,z,15,.38,.34,W)
  truss(14.92,14.13,0);relief()
  if i:
   cyl(12.9*s,-1.18,0,2.27,21.81,B,72)
   box(17*s,7.45,0,8.85,17.17,21.23,B);box(16.57*s,-1.32,0,4.4,.58,21.32,W)
   for k in range(5):window(16.7*s,-1.69,.97+4.07*k,2.26,2.35)
   for k in range(5):box(21.47*s,8,1.4+4*k,.09,6,2.04,G)
  x+=s*14*cos(a);y+=s*14*sin(a)
# east hall
def block(w,d,h,mat=B,step=3.4):
 box(0,d/2,0,w,d,h,mat);parapet(w,d,h)
 for z in np.arange(.76,h-1,4):
  for side in [-1,1]:
   yy=0 if side<0 else d
   box(0,yy,z-.51,w+.29,.54,.51,W)
   for j in np.arange(-w/2+step/2,w/2-.2,step):
    box(j,yy,z,step-.31,.29,2.47,R.choice([G,'21343d','344657']))
    box(j,yy,z,.064,.43,2.47,M);box(j,yy,z+1.8,step-.3,.35,.068,M)
   for j in np.arange(2,d,4):box(side*w/2,j,z,.29,2.94,2.39,G)
 for j in np.arange(-w/2+.7,w/2-.28,step*3):box(j,d/2,0,.42,d+.92,h-.06,W)
group('04 体育艺术馆',-133,12)
block(72,57,12)
box(0,28.5,12,70,55,4,G)
for k in range(-36,37):
 z=17.56-1.54*(k/36)**2
 box(k,28.5,15.8,1,58,z-15.8,'b44639')
 box(k,28.5,z,.073,58,.071,'8d392e')
 for side in [-1,1]:box(k,28.5+27.58*side,12,.11,.26,4,M)
for s in [-1,1]:box(0,28.5+28.7*s,11.94,73,1.25,.68,W)
group('04 体育艺术馆',-89,46,pi/2);block(64,10,12,B,3.52)
group('04 体育艺术馆',-125,69);block(68,15,9)
# clock head above open belfry
for j in range(4):
 group('05 新海钟楼',-96,71,pi*j/2)
 box(0,-3.73,0,8,.63,21.76,B)
 box(3.9,-3.9,0,.76,.76,33.15,W)
 for k in [-2,-1,1,2]:
  box(k*1.19,-4.105,.18,.84,.24,21.2,G)
  box(k*1.19+.44,-4.27,0,.16,.28,21.9,W)
  for z in range(3,22,3):box(k*1.19,-4.26,z,.91,.16,.077,M)
 for z in [21.57,25.59,32.58]:box(0,-3.96,z,8.99,1.16,.51,W)
 for k in range(-2,3):box(k*1.27,-3.94,22,.31,.55,3.85,W)
 box(0,-3.89,26,7.75,.67,6.62,W);box(0,-4.28,26.4,5.67,.19,5.79,'79382f')
 tube((0,-4.32,29.3),(0,-4.49,29.3),2.51,D,72);tube((0,-4.47,29.3),(0,-4.54,29.3),2.38,W,72)
 for i in range(60):
  a=i*tau/60;r=1.98 if i%5==0 else 2.16
  tube((r*sin(a),-4.59,29.3+r*cos(a)),(2.29*sin(a),-4.59,29.3+2.29*cos(a)),.061 if i%5==0 else .026,D,6)
 for x,z in [(-1.34,1.02),(1.69,1.15)]:tube((0,-4.66,29.3),(x,-4.66,29.3+z),.092,D)
group('05 新海钟楼');box(-96,71,33.03,8.93,8.93,.23,M)
# west courtyard building
for j in range(3):
 group('06 科技楼',129,12+31*j);block(76,13,12,B,3.8)
for j in range(4):
 group('06 科技楼',97+j*21.25,24);block(11.8,51,11.853,W,3)
group('06 科技楼',99,72)
cyl(0,0,0,17,12,W,8);cyl(0,0,3,17.08,8.3,B,8);cyl(0,0,11.9,17.21,1.84,M,8,3.63)
for i in range(8):tube((17.22*cos(i*pi/4),17.22*sin(i*pi/4),12),(3.63*cos(i*pi/4),3.63*sin(i*pi/4),13.8),.12,W)
group('07 天文台',129,49)
box(0,0,10.67,18.8,18.8,1.547,'656563');box(0,0,12.25,15.45,15.45,.41,'68686b')
for k in [-1,1]:
 for j in range(4):box(k*8.14,j*4-6,12.26,.27,4,.53,W)
 for j in range(4):box(j*4-6,k*8.14,12.26,4,.27,.53,W)
for i in range(36):
 a=i*tau/36
 cyl(4.21*cos(a),4.21*sin(a),16,.049,8,M,6)
for j in range(24):
 a=j*tau/24
 for i in range(10):
  def cap(t):return 3.87*cos(a)*cos(t),3.87*sin(a)*cos(t),24.51+3.79*sin(t)
  tube(cap(i*pi/20),cap((i+1)*pi/20),.028,'858585',5)

cyl(0,0,11.96,4,12.04,B,64)
for z,r in [(16,5.73),(20.2,5.12),(24,4.68)]:
 cyl(0,0,z,r,.54,W,64)
 if z<24:cyl(0,0,z+.54,r-.76,3.42,G,64)
 for i in range(40):
  a=i*tau/40;cyl(r*.97*cos(a),r*.97*sin(a),z+.52,.037,.82,M,5)
  tube((r*.97*cos(a),r*.97*sin(a),z+1.34),(r*.97*cos(a+tau/40),r*.97*sin(a+tau/40),z+1.34),.046,M,5)
for i in range(12):
 a=i*tau/12
 tube((8.45*cos(a),8.45*sin(a),12.1),(3.91*cos(a),3.91*sin(a),24.55),.226,W,10,.12)
orb(0,0,24.51,3.86,3.78,'a9adb0',80,0,True)
for i in range(48):
 a=i*pi/48;b=a+pi/48
 for k in [-.56,.56]:tube((k,3.86*cos(a),24.51+3.86*sin(a)),(k,3.86*cos(b),24.51+3.86*sin(b)),.1,M,8)

group('16 屋面细部')
for x in [101,115,145,158]:
 for y in [18,81]:
  box(x,y,12.09,5.2,2.8,1.04,'928e88')
  for j in range(3):
   cyl(x-1.68+j*1.68,y,13.13,.73,.1,D,20)
   for k in range(-3,4):box(x-1.68+j*1.68+k*.165,y,13.24,.045,1.11,.04,M)
  for k in range(4):box(x,y-1.41,12.27+k*.196,5,.063,.092,D)
for y in (14,43.3,75.42):
 for k in range(3):tube((91,y+k*.24,12.51),(165,y+k*.24,12.51),.081,M,8)
for x in [-53,53]:
 for y in [186,238,291]:
  group('08 教学楼',x,y)
  block(54,14,20,B,3)
  for j in range(-21,22,6):
   for sy in [-.17,14.17]:box(j,sy,0,1.95,.34,19.97,B)
   for side in [-1,1]:
    for sy in [-.27,14.27]:box(j+side*1.03,sy,0,.19,.39,19.98,W)
   for z in range(1,20,4):
    box(j+.23,-.51,z,.94,.53,.61,'cbc8c1')
    tube((j+.38,-.78,z+.3),(j+.38,-.83,z+.3),.226,'736f69',12)
  for k in [-1,1]:
   for i in [-1,1]:box(k*24,7+i*7.42,0,.86,.78,19.97,W)
   box(k*26.47,7,0,1.38,14.45,20.14,B)
   box(k*27.26,7,0,.46,3.96,20.86,W)
   for i in range(5):box(k*27.56,7,.84+i*4,.16,2.57,2.48,G)
   for i in range(6):
    cyl(k*25.83,7,i*3.92,4.12,.4,W,36)
    if i<5:
     for a in range(-6,7):
      t=a*pi/21
      cyl(k*(25.83+3.96*cos(t)),7+3.96*sin(t),i*3.92+.36,.038,1.09,D,6)
      tube((k*(25.83+3.96*cos(t)),7+3.96*sin(t),i*3.92+1.43),(k*(25.83+3.96*cos(t+pi/21)),7+3.96*sin(t+pi/21),i*3.92+1.43),.052,M,6)
  if y!=291:
   for j in range(4):
    box(x*.42,33.3,j*4.36,5.87,42,.34,'b4aaa3')
    if j<3:
     for k in [-1,1]:
      box(x*.42+k*2.64,33.3,.34+j*4.36,.31,42,.81,B)
      box(x*.42+k*2.64,33.3,1.16+j*4.36,.31,42,.138,M)
      for t in range(8):box(x*.42+2.64*k,14+t*5.35,.34+j*4.36,.52,.63,4.02,W)
   box(x*.42,33.3,13.46,5.9,42,.138,'585551')
  for j in [-17,0,17]:
   box(j,8,20.1,6.4,4.5,1.46,'a09c95')
   box(j,8,21.56,6.61,4.7,.14,'666561')
   for k in range(7):box(j,5.67,20.26+.176*k,5.91,.16,.07,D)
for x in [121,160]:
 for y in [211,278]:
  group('08 教学楼',x,y,pi/2);block(55,15,20)
group('08 教学楼',5,326);block(94,26,16)
for k in range(-13,14):box(0,13+k,16,93,1.05,1+(13-abs(k))*.29,'ba4539')
group('09 校园地面')
box(0,0,-2.1,3400,3400,2,'747649')
box(-4,168,-.12,390,364,.12,'848248')
box(0,-23,-.09,990,46,.142,'road')
for i in range(-70,71):box(i*6,-19,.06,3,.14,.011,W)
for x in [-190,-82,83,179]:
 box(x,188,-.07,10,418,.126,'road')
for y in [93,172,227,319,367]:box(0,y,-.06,363,11,.129,'road')
for s in [-1,1]:
 box(s*48,31,0,67,54,.069,'b4aba2')
 for j in range(23):
  for k in [10,25,40,54]:box(s*(18+j*2.68),k,.071,.092,5,.006,W)
 for i in range(5):box(0,146.1+i*.62,.09+i*.126,48,4-i*.61,.13,P)
box(0,45,0,29,90,.081,'road')
box(0,92,0,159,20,.081,'road')
for j in [-1,1]:
 box(j*3.1,41,.082,.14,82,.01,'efede2')
 box(j*13,41,.082,.18,82,.01,'efede2')
 for y in [63,81,104]:
  for k in range(13):box(j*(.53+k*.98),y,.091,.49,4,.01,W)
 for k in range(17):box(18.3*j,84+k,.091,4,.51,.01,W)
box(0,39,.083,6,19,.27,P);box(0,39,.353,5.56,18.57,.45,'bc912c')
for j in range(1800):
 x=U(-2.74,2.74);y=U(29.81,48.24)
 face(R.choice(['d69529','e3bc46','dc9f15','bc7724']),(x-.12,y,.8),(x+.12,y+.12,.8),(x,y-.1,U(.94,1.12)))
box(0,131,0,153,58,.093,'pave')
cyl(0,92,.085,21,.017,'676465',112)
for r in [17,20.6]:cyl(0,92,.109-(r-17)*.003, r,.007,'777776',128)
for s in [-1,1]:
 for j in range(4):
  a=-s*(.34+j*.282);r=36
  group('10 广场花坛',-r*sin(a),92+r*cos(a),a)
  box(0,4,.096,4.3,27,.16,'988f81');box(0,4,.27,3.91,26.62,.54,'566022')
  for k in range(10):box(0,-7.7+2.6*k,.82,3.85,2.49,.06,'627126')
  for k in [-1,1]:box(k*2.33,5,.103,.23,31,.018,'746a5d')
  for h in range(2700):
   xx=U(-1.93,1.93);yy=U(-9.16,17.14);zz=U(.84,1.08)
   face(R.choice(['57602b','3b4920','82853d','707634']),(xx-.112,yy,.826),(xx+.14,yy+.16,.829),(xx,yy-.105,zz))
  if j==0:
   for k in range(4):box(0,5+k*3,.91,3.8,2.6,.03,'73672c')
 group('10 广场花坛')
 for j in range(7):
  box(s*48,105+j*1.14,.096,55,.32,.012,'796e66')
 for j in range(0):
  box(s*50,107+j*8,.103,45,2,.38,'aaa293')
  box(s*50,107+j*8,.48,44.52,1.53,.63,F)
group('11 旗台')
for side in [-1,1]:
 for j in range(16):
  u=side*(18+j*3.89)
  box(u,130,.102,.126,51,.009,'968c80')
 for j in range(12):box(side*38,103+4*j,.103,75,.113,.012,'89857d')
 for j in range(9):
  x=side*(21+j*6)
  box(x,56,.09,5.95,1.5,.51,F)
 for j in range(5):
  box(side*15,16+j*13,.08,1.42,12.84,.47,'536336')
for j in range(4):
 for a in range(60):
  t=a*tau/60
  box((9.41-.48*j)*cos(t),92+(9.41-.48*j)*sin(t),.12+j*.165,.053,.028,.127,'706860',t)

for i in range(5):cyl(0,92,.09+i*.165,9.4-i*.48,.17,P,80)
cyl(0,92,.9,.127,21,M,24,.074);orb(0,92,22,.21,.21,Yel)
group("17 国旗")
for i in range(32):
 def flag(u,v):return (u*4.3,92+.29*sin(u*10+v)*u+.54*u,21.8-v*2.8-.6*u+.13*sin(u*8+v))
 for j in range(10):face('c91c12',flag(i/32,j/10),flag((i+1)/32,j/10),flag((i+1)/32,(j+1)/10),flag(i/32,(j+1)/10))
for u,v,r in [(.17,.25,.144),(.33,.09,.044),(.394,.19,.044),(.394,.32,.044),(.33,.43,.044)]:
 for i in range(10):
  def star(j):
   a=j*pi/5;t=r*(.4 if j%2 else 1);x,y,z=flag(u+t*.65*sin(a),v-t*cos(a));return x,y-.044,z
  x,y,z=flag(u,v);face('ffdb38',(x,y-.05,z),star(i),star(i+1))

group('12 内广场')
box(0,245,-.01,54,143,.113,'pave')
cyl(0,224,.112,26,.055,'888480',96);cyl(0,224,.17,15,.07,'cec3ab',96)
for j in range(16):
 a=j*tau/16
 if j%4:box(20*cos(a),224+20*sin(a),.17,9,2.15,.51,F,a)
for j in range(16):
 a=j*pi/8
 face('76665b',(0,224,.247),(8*cos(a),224+8*sin(a),.247),(2*cos(a+.41),224+2*sin(a+.41),.247))
group('13 运动场')
def stadium(r,z,c):
 box(-137,249,z,2*r,85,.009,c)
 for y in [206.5,291.5]:cyl(-137,y,z,r,.008,c,96)
stadium(48,.08,'a94538')
for i in range(9):
 r=37+1.21*i
 for s in [-1,1]:
  box(-137+s*r,249,.102,.066,85,.005,W)
  for j in range(72):
   a=j*pi/72;b=a+pi/72
   def point(a,t):return (-137+t*cos(a),249+s*(42.5+t*sin(a)),.103)
   face(W,point(a,r),point(b,r),point(b,r+.065),point(a,r+.065))
for j in range(16):box(-137,249-49.22+6.56*j,.106,65,6.56,.022,['63823f','739343'][j%2])
for j in [-1,1]:
 box(-137+31*j,249,.13,.13,103,.02,W);box(-137,249+j*51,.13,62,.13,.02,W)
 box(-137,249+35*j,.13,39,.14,.02,W)
 for k in [-1,1]:
  box(-137+k*19.5,249+43*j,.13,.14,16,.02,W)
  cyl(-137+k*3.65,249+51*j,.131,.08,2.44,W)
 box(-137,249+j*51,2.56,7.45,.12,.13,W)
box(-137,249,.13,62,.14,.02,W);cyl(-137,249,.141,9.3,.01,W,64);cyl(-137,249,.155,9.14,.01,'698d43',64)
box(-136,122,.08,91,65,.047,'b5604d')
for x in [-168,-152,-136,-120,-104]:
 for y in [106,138]:
  box(x,y,.13,14.85,29.64,.02,'49867b')
  for j in [-1,1]:
   box(x+7*j,y,.16,.094,28,.01,W);box(x,y+14*j,.16,14,.093,.01,W)
   box(x,y+11*j,.16,4.9,6,.02,'a95644');cyl(x,y+12*j,0,.069,3.4,D)
   box(x,y+11.73*j,2.92,1.82,.06,1.12,W)
  box(x,y,.16,14,.083,.01,W)
for s in [-1,1]:
 for k in range(27):cyl(-136+s*45,k*2.5+89,.162,.082,4.8,D,6)
 for h in [1,2.9,4.86]:box(-136+s*45,121,h,.082,65,.086,M)
group('14 路灯')
for s in [-1,1]:
 for x,y in [(14,9),(14,26),(14,52),(14,73),(28,80),(51,81),(74,81),(40,100),(69,100)]:
  x*=s;cyl(x,y,.06,.18,.83,D);cyl(x,y,.87,.084,4.65,D)
  for k in [-1,0,1]:
   tube((x,y,4.48),(x+k*.56,y,5.55-abs(k)*.41),.052,D)
   orb(x+k*.56,y,5.72-abs(k)*.41,.225,.243,'edebe2',16)

R.seed(163)
# branch fans and elliptical leaf clusters
for j in range(9):
 n='Tree%02d'%j;group(n);instances[n]=[]
 bark=R.choice(['52483e','645446','473f35'])
 pal=[['576333','6a7838','839142','485730'],['36542d','506532','465c29','647735'],['908038','ac8e38','84702a','a45420'],['5f742c','55672b','77893b','394d21']][j%4 if j!=6 else 0]
 height=U(6.75,9.12) if j<6 else U(10,12.6)
 width=U(2.28,3.62) if j<6 else U(1.29,1.82)
 u=U(-.57,.57);v=U(-.41,.41)
 tube((0,0,0),(u,v,3.18),.223,bark,9,.151)
 tube((u,v,3.18),(u*.63,v*.64,height-.21),.16,bark,9,.022)
 for i in range(16):
  t=i/16;a=i*2.3999+U(-.4,.4)
  r=width*U(.65,1.07)*(1-t**2)**.69
  z=2.22+(height-3.12)*t
  root=(u*(1-.37*t),v*(1-.36*t),z)
  elbow=(root[0]+r*.49*cos(a),root[1]+r*.49*sin(a),z+U(.34,1.18))
  tube(root,elbow,.083*(1-.47*t),bark,6,.038)
  for k in range(4):
   yaw=a+U(-1.2,1.2)
   tip=(elbow[0]+r*U(.42,.8)*cos(yaw),elbow[1]+r*U(.42,.8)*sin(yaw),elbow[2]+U(.25,1.35))
   tube(elbow,tip,.041,bark,4,.017)
   for h in range(9):
    yy=U(0,tau);sz=U(.32,1.21)
    bx=tip[0]+sz*cos(yy);by=tip[1]+sz*sin(yy);bz=tip[2]+U(-.51,.88)
    tube(tip,(bx,by,bz),.016,bark,3,.005)
    c=R.choice(pal)
    for l in range(32):
     beta=U(0,tau);r1=U(.115,.576)
     x=bx+cos(beta)*r1;y=by+sin(beta)*r1;zz=bz+U(-.341,.323)
     e=U(.131,.298);ang=beta+U(-1.19,1.19);ca=cos(ang)*e;sa=sin(ang)*e
     h1=U(-.94,.74)*e;q=U(.19,.42)
     face(c,(x,y,zz),(x+.52*ca-sa*q,y+.52*sa+ca*q,zz+.51*h1+.023),(x+ca,y+sa,zz+h1),(x+.39*ca+sa*q,y+.39*sa-ca*q,zz+.37*h1-.014))
R.seed(47)
def tree(x,y,h):instances['Tree%02d'%R.choice([0,1,1,2,3,4,5,7,8])].append((x,y,0,h,U(0,tau)))
for s in [-1,1]:
 for j in range(28):
  tree(s*(25+j*5.48),U(1,5),U(.7,1.57))
  tree(s*(23+j*5.4),-7,U(.74,1.63))
 for j in range(9):
  tree(s*U(16.5,19.3),10+j*7,U(.73,1.29))
 for j in range(48):tree(s*U(21,77),U(60,78),U(.42,1.12))
 for j in range(42):tree(s*(77+U(-1,1)),107+j*5.7,U(.77,1.46))
 for j in range(58):tree(s*(171+U(0,4)),3+j*6.4,U(.9,1.64))
 for j in range(26):tree(s*U(33,74),U(151,168),U(.69,1.11))
 for j in range(16):tree(s*U(32,73),U(211,218),U(.81,1.21))
 for j in range(21):tree(s*U(12,78),U(349,362),U(1,1.67))
 for j in range(69):tree(s*U(192,237),U(-22,384),U(.92,1.67))
for j in range(75):tree(U(93,167),U(97,175),U(.66,1.4))
for j in range(20):tree(U(-176,-100),U(157,169),U(.58,.91))
group('20 树带与绿地')
for i in range(2):
 n='TreeUnder%d'%i;group(n);instances[n]=[]
 for j in range(620):
  a=U(0,tau);r=U(.17,1.06)
  x=r*cos(a);y=r*sin(a);z=U(.24,1.03)-.29*r*r
  face(R.choice(['445427','6a7838','51692e','718038']),(x,y,z),(x+.128,y+.044,z-.17),(x-.103,y+.22,z-.245))
for side in [-1,1]:
 for j in range(180):
  x=side*U(22,75);y=U(58.9,78)
  instances['TreeUnder%d'%(j%2)].append((x,y,.035,U(.8,1.86),U(0,tau)))
 for j in range(72):
  x=side*U(20,75);y=U(157,169)
  instances['TreeUnder%d'%(j%2)].append((x,y,.099,U(.64,1.68),U(0,tau)))
 for j in range(47):
  tree(side*U(84,88),U(115,325),U(.66,1.01))
group('15 城市及山脊')
for j in range(4):
 for k in range(96):
  x=U(214,365);y=U(-210,451)
  if j==1:x=-x
  if j==2:x,y=y,-x+120
  if j==3:x,y=y,x+165
  h=U(5,15)
  box(x,y,-.11,16,17,h,R.choice(['999486','616967','827764','77746f']))
  for z in np.arange(1,h-1.6,3.4):box(x,y,z,16.12,17.13,1.46,'444e55')
  box(x,y,h-.15,16.56,17.76,.36,'69686a')
  box(x,y,h,4,4,1.44,'777573')
  tree(x-10,y,U(1.6,2.9))
for i in range(78):
 x=U(-177,186);y=U(369,412);tree(x,y,U(1.06,2.37))
for a in range(450):
 t=a*tau/450
 def ridge(t,k):
  r=710+k*47
  z=-9+k*(20+10*cos(5*t)+4*sin(13*t)+1.2*sin(35*t)+.68*cos(119*t)+.28*sin(170*t))
  return cos(t)*r,139+sin(t)*r,z
 for k in range(5):face('536560',ridge(t,k),ridge(t+tau/450,k),ridge(t+tau/450,k+1),ridge(t,k+1))

for j in range(0):
 for i in range(72):
  a=tau*i/72
  orb((880+j*202)*cos(a),118+(880+j*202)*sin(a),-55,175,117+52*sin(a*4+j)+U(0,23),'556878',16,.082)
for j in range(4):
 n='TreeCity%d'%j;group(n);instances[n]=[]
 w=[32,25,42,48][j];h=[58,84,39,78][j];d=U(13,21);clad=['aaa5a0','8e8f91','afa592','b2aeac'][j]
 box(0,0,-.52,w,d,h,clad);box(0,0,h-.5,w+.86,d+.81,.65,'938f88')
 box(0,0,h,w*.44,d*.46,3.93,clad)
 for i in range(5):box(U(-w*.41,w*.41),U(-5,5),h,2.1,1.73,U(1,3),M)
 for side in [-1,1]:
  for k in range(2,int(h-2),3):
   for l in range(2,w-1,3):
    xx=l-w*.5;yy=side*d*.5
    box(xx,yy,k,2.26,.26,1.84,R.choice(['344657','263544','56636e']))
    if l%4==0:
     box(xx,yy+.51*side,k-.27,3.02,1.34,.23,M)
     box(xx,yy+1.08*side,k,2.91,.14,.71,'55626a')
   box(side*w*.5,0,k,.23,d*.58,1.76,'414a54')
  for x in [-.39,.14,.38]:box(w*x,d*.51*side,0,.75,.82,h,'b4aca0')
for i in range(94):
 a=tau*i/94+U(-.02,.02);r=U(373,632)
 instances['TreeCity%d'%R.randrange(4)].append((r*cos(a),130+r*sin(a),0,U(.68,1.11),R.choice([0,pi/2])+U(-.13,.13)))
# empty parking bays allow the gate to stay visible
for side in [-1,1]:
 for j in range(22):
  if j%6==0:continue
  for k in [10,40,54]:
   if U(0,1)>.35:continue
   group('18 停车区',side*(19.34+j*2.68),k,R.choice([0,pi])+U(-.056,.056))
   paint=R.choice(['deddd7','303333','4e565c','883b30','dbdcd9','9c9e9e'])
   box(0,0,.24,1.83,4.45,.58,paint);box(0,0,.82,1.76,4.24,.13,paint)
   box(0,.17,.92,1.65,2.54,.5,'263139');box(0,.21,1.42,1.62,2.24,.082,paint)
   for k0 in [-1,1]:
    box(k0*.79,.19,.94,.095,.133,.46,paint)
    box(k0*.58,-2.233,.63,.48,.044,.147,'e2e2d5');box(k0*.58,2.233,.63,.48,.044,.14,'922020')
    for yy in [-1.37,1.4]:
     tube((k0*.78,yy,.41),(k0*.96,yy,.41),.341,'242427',16)
     tube((k0*.96,yy,.41),(k0*.97,yy,.41),.198,M,16)
pickle.dump((parts,instances),open('geo.bin','wb'),protocol=4)
print(sum(map(len,parts.values())))
