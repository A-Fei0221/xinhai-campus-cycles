"""The lower, wider Pu'ai scholarship stone faces the southern entrance."""
from geometry import *
from inkstone import inscribe
def puai():
 from skimage.measure import marching_cubes
 import scipy.ndimage as ndi
 step=.067
 x,y,z=np.mgrid[-3.47:3.47:step,-1.97:1.97:step,-.42:5.95:step]
 def e(a,b,c,d,h,k,t=0):
  return (np.sqrt(((x-a-t*(z-c))/d)**2+((y-b)/h)**2+((z-c)/k)**2)-1)*min(d,h,k)
 def join(a,b,k=.153):return np.minimum(a,b)-np.maximum(k-np.abs(a-b),0)**2/(4*k)
 v=e(.031,-.018,.237,1.682,.963,.688)
 for q in [(-.37,0,.73,1.182,.881,1.169,.45),(.805,.008,.883,1.187,.93,1.333,-.21),(-1.191,.003,1.823,1.432,.902,.712,.31),(-1.986,0,1.731,.562,.718,.524,.085),
           (.14,0,2.267,1.348,.959,1.259,.21),(.201,-.029,3.094,.955,.679,.991,.139),(.469,-.385,4.058,.631,.602,.976,-.427),(.215,-.443,4.745,.397,.462,.644,-.519),
           (-.259,.042,4.23,.329,.381,.786,-.116),(1.088,.016,3.594,.522,.603,.926,-.354),(1.589,-.024,3.093,.631,.514,.774,-.609),
           (1.966,-.017,2.286,.519,.641,.864,-.648),(2.131,.052,1.514,.416,.523,.748,.472),(-.929,.016,.789,.447,.471,.696,-.322)]:
  v=join(v,e(*q))
 for spec in [(.416,-.826,3.354,.657,.268,.137,-.351),(-.427,-.462,3.116,.182,.444,.416,.47),(-1.664,0,1.288,.361,1.68,.403,-.197),
              (-.933,-.703,2.237,.167,.239,.419,-.339),(.471,-.224,1.097,.55,1.686,.412,.598),(1.571,.04,1.291,.171,1.571,.611,.135),
              (.237,-.282,4.964,.128,.6,.331,-.051),(1.162,-.461,2.687,.116,.312,.875,-.784),(-.249,-.633,3.026,.413,.366,.119,.351)]:
  v=-join(-v,e(*spec),.061)
 rng=np.random.default_rng(141)
 for freq,amp in [(7,.069),(15,.056),(27,.044),(56,.027)]:
  noise=rng.normal(size=(freq,freq,freq*2))
  v+=ndi.map_coordinates(noise,[(x+3.47)*freq/7,(y+1.97)*freq/5,(z+.662*x+.61)*freq/4],mode='reflect',order=1)*amp
 v=np.maximum(v,-z)
 labels,n=ndi.label(v<0);keep=1+np.bincount(labels.ravel())[1:].argmax()
 v[(labels!=0)&(labels!=keep)]=.073
 pts,idx,norm,_=marching_cubes(v,0,spacing=(step,)*3)
 pts+=np.array([-3.47,-1.97,-.42]);norm=-norm
 u=pts[idx[0]]
 if np.cross(u[1]-u[0],u[2]-u[0]).dot(norm[idx[0,0]])<0:idx=idx[:,::-1]
 shades=np.clip(.77+.166*norm[:,2]+.075*np.sin(4*pts[:,2]+2*pts[:,0]),.44,1.)
 material('普爱朱砂','d4211d',rough=.715,kind=9)
 inscribe(pts,idx,norm,shades,[(x*.51+y*.42,-z*.539) for x,y,z in pts],'普爱石','普爱朱砂',
          [('普',.369,4.086,.574,.841),('爱',.00,2.634,.629,.685)])
def make():
 part('04  校友桥 · 求实广场','普爱石 · 太湖石题字')
 with frame(0,383.11,.226,pi):
  slab(roundrect(0,0,5.925,3.964,.218),0,.221,'水刷石')
  slab(roundrect(0,0,5.355,3.774,.13),.214,.337,'门台')
  with frame(z=.536):puai()
  for i in range(15):
   for k in [-1,1]:
    orb(-3.053+i*.431,3.57*k,.504,.405,.361,.362,'篱黄' if i%4==0 else '篱绿',8,4,noise=.054)
