"""Cutout branchlets and foliage. All leaf silhouettes are generated procedurally."""
from geometry import *
from PIL import Image, ImageDraw
def foliage():
 prng.seed(61042)
 def setup():return Image.new('RGBA',(1024,1024),(0,0,0,0))
 def color(rgb,k):
  return tuple(min(255,int(max(0,v*k))) for v in rgb)+(255,)
 def save(im,name):
  from scipy import ndimage as nd
  a=np.array(im.resize((512,512),Image.Resampling.LANCZOS))
  mask=a[:,:,3]<24
  ids=tuple(nd.distance_transform_edt(mask,return_distances=False,return_indices=True))
  a[mask,:3]=a[ids][mask,:3]
  Image.fromarray(a).save(base/(name+'.png'))
 def leaf(x,y,r,ang,s,cl,serrated=False):
  a=cos(ang);b=sin(ang);u=r*s*(1+U(-.18,.18));w=.24*r*U(-.3,.3)
  def p(t,d=0):return (x+a*t*r-b*(d+w*t*t),y+b*t*r+a*(d+w*t*t))
  n=6 if serrated else 4
  j=[0,.49,.9,1,.88,.59,0] if serrated else [0,.854,1,.755,0]
  for v in [-1,1]:
   pts=[p(i/n,v*u*j[i]*U(.8,1.181)) for i in range(n+1)]
   dr.polygon(pts+[p(.5)],fill=color(cl,1 if v<0 else .84))
  if r>55:dr.line([p(.02),p(.59)],width=1,fill=color(cl,1.18))
 im=setup();dr=ImageDraw.Draw(im)
 # Each tuft has smaller branches and blue shadow leaves underneath.
 for j in range(17):
  th=-pi/2+U(-1.31,1.31);R=U(236,419)
  cx=512+R*cos(th);cy=603+R*sin(th)
  dr.line([(496,774),(mix(496,cx,.417),mix(774,cy,.58)),(cx,cy)],fill=(85,69,37,255),width=4)
  for k in range(9):
   a=tau*k/9+U(-.33,.33)
   dx=U(51,139)*cos(a);dy=U(51,132)*sin(a)
   x=cx+dx;y=cy+dy
   dr.line([(cx,cy),(x,y)],fill=(86,74,42,255),width=2)
   for i in range(9):
    ang=a+i*2.4+U(-.68,.68)
    X=x+U(-54,54);Y=y+U(-54,54)
    if hypot(X-512,Y-487)>434:continue
    col=color(pick([(103,144,51),(114,153,56),(124,152,53),(95,133,53),(145,168,78)]),U(.57,1.18)*(1.09-.31*(Y/1024)))
    leaf(X,Y,U(41,97),ang,U(.19,.391),col[:3],True)
 # The crown's lower fork meets the actual branch.
 for j in range(18):
  for k in range(17):
   x=512+U(-215,215);y=U(447,837)
   leaf(x,y,U(49,104),U(-pi,pi),U(.213,.315),color((109,141,51),U(.61,1.09))[:3])
 save(im,'leaves')
 im=setup();dr=ImageDraw.Draw(im)
 for j in range(16):
  x0=U(115,894);dx=U(-127,127);phase=U(0,tau)
  n=round(U(17,37))
  pts=[(x0+dx*sin(2.4*t+phase)*t,54+860*t*n/37) for t in lin(0,1,n)]
  dr.line(pts,fill=(126,128,54,255),width=2)
  for i,(x,y) in enumerate(pts):
   for s in [-1,1]:
    leaf(x,y,U(48,110),pi/2+s*U(.18,.79),U(.048,.088),color((127,161,56),U(.65,1.22))[:3])
 save(im,'willow')
 im=setup();dr=ImageDraw.Draw(im)
 for j in range(13):
  a=U(-2.715,-.454)
  x0=512+U(-36,36);y0=847+U(-104,104)
  for i in range(36):
   x=x0+cos(a)*i*13.78;y=y0+sin(a)*i*17.5
   for s in [-1,1]:
    b=a+U(.54,1.11)*s
    for k in range(12):
     u=x+cos(b)*k*(14-i*.24);v=y+sin(b)*k*(15-i*.278)
     if 11<u<1013:
      leaf(u,v,U(31,83),b+U(-1.03,1.03),.133,color((77,121,64),U(.52,1.49))[:3])
 save(im,'cedar')
 im=setup();dr=ImageDraw.Draw(im)
 for i in range(163):
  x=512+U(-362,362)
  pts=[(x,930+U(-38,61)),(x+U(-91,91),575),(x+U(-272,272),U(48,633))]
  d=U(.6,1.2)
  dr.polygon([pts[0],(pts[1][0]-U(7,29),pts[1][1]),pts[2],(pts[1][0]+U(7,29),pts[1][1]),(x+46,pts[0][1])],fill=color((109,147,47),d))
 save(im,'plant')
 for i in range(50):
  x=U(86,943);y=U(119,579);r=U(23,66)
  dr.line([(x+U(-39,39),902),(x,y)],width=4,fill=(78,117,37,255))
  for j in range(9):leaf(x,y,r,j*tau/9,.318,color(pick([(255,242,193),(255,212,39),(255,238,156)]),U(.78,1.29))[:3])
  dr.ellipse((x-r*.28,y-r*.28,x+r*.28,y+r*.28),fill=(220,102,21,255))
 save(im,'flowers')
if __name__=='__main__':foliage()
