"""Moulded desk and backrest used in the Lingyun classrooms.
The paired chairs face +X, with a real hand opening through each back.
"""
from geometry import *

def seat_back():
 # Sketch the elevation, punch the handhold, then wrap both faces and the cut
 # edges around the same shallow parabola to give the shell some lumbar curve.
 shape=Polygon([(-.204,.63),(-.224,.77),(-.214,.797),(-.143,.836),(-.076,.835),(0,.813),(.076,.835),(.143,.836),(.214,.797),(.224,.77),(.204,.63),(.197,.593),(.149,.564),(.079,.569),(.028,.597),(0,.605),(-.028,.597),(-.079,.569),(-.149,.564),(-.197,.593)])
 outline=shape.buffer(.019,quad_segs=3).buffer(-.031,quad_segs=3).buffer(.012,quad_segs=3)
 grip=roundrect(0,.767,.132,.041,.02)
 vent=roundrect(0,.664,.017,.074,.008)
 outline=outline.difference(grip.union(vent))
 def at(u,h,side):
  return (-.668-.103*(h-.64)+.742*u*u+.012*side,u,h)
 # Chord boundaries keep the curve continuous at the lip of each opening.
 breaks=lin(-.235,.235,10)
 for a,b in zip(breaks,breaks[1:]):
  for chunk in polys(outline.intersection(rect(a,.49,b,.91))):
   pts,ids,_=tri(chunk)
   for side in (-1,1):
    normals=[unit((side,-1.484*u*side,.103*side)) for u,h in pts]
    face([at(u,h,side) for u,h in pts],'椅背灰',ns=normals,idx=ids if side==1 else ids[::-1])
 for loop in (outline.exterior,*outline.interiors):
  for (u,h),(v,j) in zip(loop.coords,list(loop.coords)[1:]):
   quad(at(u,h,-1),at(v,j,-1),at(v,j,1),at(u,h,1),'座面灰')
 for k in [-1,1]:
  for i in range(3):
   for j in range(3):
    u,v=[k*(.037+n*.045) for n in (j,j+1)]
    h=.64+i*.031
    beam(at(u,h,-1.248),at(v,h+.002,-1.225),.009,'灰背筋',.011,endcaps=False)
  for z in [.616,.735]:
   x,y,h=at(k*.164,z,-1.452)
   post((x+.009,y,h),(x-.008,y,h),.008,'铰链',8)
def studyset():
 # Injection-moulded desktop with a recessed pencil well on the teacher side.
 top=roundrect(0,0,.477,.677,.041)
 slot=roundrect(.191,0,.039,.347,.019)
 slab(top,.747,.025,'桌边灰',bottom=True)
 slab(top.buffer(-.004).difference(slot),.772,.014,'课台灰')
 slab(slot,.7723,0,'书斗灰')
 for s in (-1,1):
  y=s*.281
  # Steel legs, pin-adjusted sleeves and dark end caps.
  post((-.198,y,.037),(.191,y,.037),.023,'椅架白',8)
  for t in (-1,1):
   post((t*.167,y,.036),(t*.216,y,.036),.032,'橡胶脚',8)
   box(t*.194,y,.003,.044,.049,.016,'橡胶脚')
   x=t*.051
   post((x,y,.043),(x,y,.454),.02,'椅架白',8)
   post((x,y,.305),(x,y,.748),.024,'椅架白',8)
   post((x,y,.294),(x,y,.313),.026,'桌边灰',8)
   for i in range(4):
    post((x,y+s*.021,.343+i*.033),(x,y+s*.026,.343+i*.033),.0045,'板框',6)
  post((-.177,y,.731),(.187,y,.731),.018,'椅架白',8)
  post((.032,y,.27),(.032,y-s*.281,.27),.014,'椅架白',8)
  # Open-front tray, the shelf height matches the stack of exercise books.
  box(.021,.264*s,.564,.382,.018,.181,'书斗灰')
  box(.026,.272*s,.717,.384,.026,.012,'座面灰')
  post((.072,y,.687),(.072,s*.342,.659),.007,'铰链',6)
  post((.072,s*.342,.659),(.072,s*.353,.69),.007,'铰链',6)
 box(.209,0,.571,.023,.539,.175,'书斗灰')
 slab(roundrect(.019,0,.386,.551,.026),.551,.02,'书斗灰',bottom=True)
 box(-.176,0,.554,.011,.533,.023,'座面灰')
 # Chair shoes, bent white tubing and a shallow, rolled seat lip.
 for s in [-1,1]:
  y=s*.164
  pts=[(-.677,y,.044),(-.677,y,.406),(-.64,y,.432),(-.405,y,.432),(-.368,y,.398),(-.368,y,.04)]
  for a,b in zip(pts,pts[1:]):post(a,b,.016,'椅架白',8,caps=False)
  for x in [-.677,-.368]:
   cyl(x,y,.004,.022,.049,'橡胶脚',8)
  post((-.614,y,.423),(-.641,y,.787),.014,'椅架白',8)
  post((-.677,y,.214),(-.365,y,.214),.011,'椅架白',7)
 post((-.67,-.167,.268),(-.67,.167,.268),.011,'椅架白',7)
 seat=roundrect(-.515,0,.381,.423,.061)
 slab(seat,.431,.023,'椅背灰',bottom=True)
 slab(seat.buffer(-.004),.454,.009,'座面灰')
 seat_back()

key='凌云楼 · 灰色课桌与弧背椅'
def templates(group):
 for k,c in [('课台灰','c3c7c8'),('桌边灰','9fa6ad'),('书斗灰','59626a'),('椅架白','f2f2ef'),('椅背灰','565c64'),('座面灰','6f757a'),('灰背筋','61666b'),('橡胶脚','363c40')]:
  material(k,c,rough=.511,kind=16)
 # Share a single pair for all rows, including in the linked Blender mesh.
 with subpart(group,key,True,'seat'):
  for s in (-1,1):
   with frame(0,s*.353):studyset()
def place_rows(lv,j,b,Y):
 for i in range(6):
  for k,y in enumerate((-2.99,-1.09,1.09,2.99)):
   place(key,-3.055+i*.991,Y+y,name='凌云楼 · %s%dF · %s · 桌椅 %d-%d'%('南' if b>0 else '北',lv+1,chr(65+j),i+1,k+1))
