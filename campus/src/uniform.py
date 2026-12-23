"""Xinhai PE kit modelled in garment panels. +y is the wearer's front.
The stripe is a strip of the trouser surface, so it bends with each leg.
Proportions are adapted from the 2026 hike and the everyday stairwell clips.
"""
from geometry import *
styles=[ # top, ponytail, bag, books
 ('hood',False,'书包灰',False),('shell',True,'雾蓝',False),
 ('polo',False,'',False),('hood',True,'',True),
 ('polo',False,'',False),('polo',True,'',False),
 ('hood',False,'',False),('polo',True,'',False),
 ('shell',False,'',False),('hood',True,'',False)]
names=['灰袖外套 · 通学','拼肩风衣 · 通学','紫色翻领短袖','灰袖外套 · 抱书','田径 · 短发','田径 · 马尾',
       '紫身灰袖 · 短发','紫色翻领 · 马尾','浅灰肩风衣','紫身灰袖 · 马尾']
def palette():
 for name,color in {
 '校服浅灰裤':'c9cbd1','校服紫侧条':'67327e','校服罗纹':'63257f','外套灰帽':'c6cbd3','外套帽里':'9192a4',
 '运动紫':'82369e','紫色翻领':'76308e','短袖紫':'872eac','袖口灰':'b0b3bf','服装暗线':'4c245c','白绣线':'f5f1f6',
 '夏装白':'f2f1ef','鞋底':'b7b6b3','肤暖':'daa681','肤影':'be896b','发色':'231f25','发梢':'302930',
 '书包黑':'232a35','书包灰':'454457','雾蓝':'8191a5','书包米':'d2bb9d','鞋饰':'908298'}.items():
  material(name,color,rough=.896,kind=19)

def cloth(layers,m,n=12,angle=0,wrinkle=.0):
 # Build an elliptical loft. Seam boundaries are shared by the adjacent colours.
 rings=[];normals=[]
 for k,(z,x,y,w,d) in enumerate(layers):
  ring=[];ns=[]
  l=layers[max(k-1,0)];r=layers[min(k+1,len(layers)-1)]
  for j in range(n):
   t=angle+j*tau/n;u,v=cos(t),sin(t)
   crease=wrinkle*(.69*cos(6*t+k*.426)+.27*cos(8*t-k*.6))
   delta=((l[3]-r[3])*u*u+(l[4]-r[4])*v*v+(l[1]-r[1])*u+(l[2]-r[2])*v)/(r[0]-l[0])
   ring.append((x+(w+crease)*u,y+(d+crease)*v,z))
   ns.append(unit((u*d/w,v,delta)))
  rings.append(ring);normals.append(ns)
 for k in range(1,len(rings)):
  for j in range(n):
   j1=(j+1)%n
   a,b,c,d=rings[k-1][j],rings[k-1][j1],rings[k][j1],rings[k][j]
   nm=m(k-1,j) if callable(m) else m
   tint=1.+.022*sin(j*2.727+k)
   quad(a,b,c,d,nm,tint,ns=(normals[k-1][j],normals[k-1][j1],normals[k][j1],normals[k][j]))
 return rings

def hood():
 # Folded drop hood, with a rolled edge tucked round the shoulders.
 cloth([(1.187,0,-.121,.028,.024),(1.207,0,-.126,.077,.033),
        (1.26,0,-.122,.129,.047),(1.354,0,-.086,.151,.082),
        (1.401,0,-.062,.144,.083),(1.428,0,-.045,.104,.076),
        (1.446,0,-.035,.089,.068)],'外套灰帽',16,wrinkle=.006)
 for s in (-1,1):
  seam=[(s*.018,.094,1.34),(s*.063,.092,1.378),(s*.118,.034,1.412),
        (s*.131,-.073,1.412),(s*.115,-.133,1.363),(s*.067,-.165,1.327),(0,-.169,1.305)]
  for p,q in zip(seam,seam[1:]):post(p,q,.017,'外套灰帽',7,caps=False)
  post((s*.041,.129,1.36),(s*.055,.142,1.252),.0025,'服装暗线',5)
  cyl(s*.055,.143,1.249,.004,.01,'白绣线',6)
 seam=[(0,-.104,1.445),(0,-.149,1.41),(0,-.17,1.345),(0,-.166,1.234),(0,-.144,1.195)]
 for p,q in zip(seam,seam[1:]):post(p,q,.0024,'袖口灰',5,caps=False)
def crest(shirt):
 # White-edged shield on the left breast. GlTF image coordinates follow the
 # actual purple and white badge, including the four stars and ears of wheat.
 cx=-.083;cz=1.282
 points=[(-.5,.379),(0,.481),(.5,.379),(.49,-.102),(.341,-.317),(0,-.5),
         (-.341,-.317),(-.49,-.102)]
 uv=[(.15,.187),(.504,.085),(.862,.187),(.855,.574),(.76,.789),(.503,.976),(.251,.789),(.16,.574)]
 for w,off,mat in [(.065,.004,'白绣线'),(.0595,.0053,'新海校徽')]:
  ps=[];ns=[]
  for a,b in points:
   x=cx-a*w;z=cz+b*w*1.249
   y=.133-.16*max(0,z-1.27)-.09*max(0,1.27-z)
   y=y*sqrt(max(.01,1-(x/.199)**2))+off
   ps.append((x,y,z));ns.append(unit((x*4.,1.,.064)))
  face(ps,mat,uv,ns=ns,idx=[v for j in range(1,7) for v in (0,j+1,j)])
def top(kind):
 shirt='短袖紫' if kind=='polo' else '运动紫'
 a=kind=='shell'
 def paneltype(j,k):
  if a and (j>=5 or (j<4 and k in (0,7,8,15))):return '外套灰帽'
  if j==0 and kind!='polo':return '校服罗纹'
  return shirt
 body=[(.824,0,-.002,.211,.158),(.851,0,0,.211,.161),(.905,0,0,.213,.159),
 (.999,0,-.001,.198,.143),(1.102,0,-.003,.18,.121),(1.262,0,0,.2,.133),
 (1.315,0,0,.212,.125),(1.364,0,-.004,.212,.113),(1.414,0,-.008,.105,.082),(1.423,0,-.004,.049,.052)]
 if kind=='polo':
  body=[(z+.032 if z<.95 else z,x,y,w,d) for z,x,y,w,d in body]
 if a:
  # Distinct pale upper yoke leaves the crest on the purple section.
  body[5]=(1.318,0,0,.207,.129);body[6]=(1.337,0,0,.211,.123)
 rings=cloth(body,paneltype,16,wrinkle=.0027)
 face(rings[0][::-1],shirt,idx=[v for j in range(1,15) for v in (0,j,j+1)],tint=.54)
 cyl(0,-.001,1.399,.056,.109,'肤暖',10)
 if kind=='polo':
  cyl(0,0,1.391,.082,.046,'紫色翻领',14,.071)
  for s in [-1,1]:
   p=[(s*.003,.103,1.395),(s*.059,.091,1.43),(s*.108,.072,1.398),(s*.061,.131,1.325)]
   quad(*p,'紫色翻领');quad(*p[::-1],'紫色翻领')
   post((s*.057,.131,1.325),(s*.105,.072,1.399),.002,'校服罗纹',5)
  for z,y in [(1.357,.123),(1.318,.132)]:
   orb(0,y,z,.0045,.004,.0045,'白绣线',6,4)
  beam((0,.099,1.403),(0,.139,1.282),.013,'紫色翻领',.007)
  # Small woven back mark below the polo collar.
  for j in range(3):
   x=(j-1)*.019
   beam((x-.008,-.126,1.351),(x+.003,-.121,1.364),.004,'白绣线',.004)
   beam((x-.002,-.125,1.353),(x+.008,-.122,1.36),.004,'白绣线',.003)
 else:
  cyl(0,0,1.404,.092,.041,'外套灰帽',12,.078)
  hood()
  for p,q in zip(rings[:-2],rings[1:-1]):post(offset(p[4],y=.001),offset(q[4],y=.001),.004,'服装暗线',6,caps=False)
  box(0,.131,1.325,.008,.007,.028,'铝框')
  for s in [-1,1]:
   for p,q in [((s*.109,.116,.919),(s*.132,.087,1.001)),((s*.132,.087,1.001),(s*.148,.072,1.077))]:
    post(p,q,.0055,'校服罗纹',6)
  box(.094,-.144,.882,.056,.006,.008,'运动灰')
 crest(shirt)
def backpack(bag):
 for s in [-1,1]:
  points=[(.134*s,-.151,1.271),(.132*s,-.075,1.382),(.139*s,.017,1.402),(.14*s,.091,1.345),(.145*s,.101,1.267),(.157*s,.076,1.132),(.165*s,-.079,1.063),(.128*s,-.176,1.05)]
  for p,q in zip(points,points[1:]):beam(p,q,.035,bag,.017)
  box(.149*s,.094,1.204,.035,.012,.028,'铝框')
 cloth([(.934,0,-.176,.112,.066),(.981,0,-.184,.159,.099),(1.224,0,-.178,.156,.096),(1.302,0,-.166,.129,.084),(1.333,0,-.161,.032,.045)],bag,12)
 orb(0,-.258,1.08,.134,.055,.096,bag,10,5,tint=.81)
 orb(0,-.165,.951,.134,.077,.043,bag,8,4,tint=.82)
 box(.024,-.31,1.082,.064,.012,.021,'书包米')
 beam((-.092,-.254,1.222),(.093,-.255,1.222),.006,'铝框')

def head(i,longhair):
 # Simplified original heads. No student photos, names or portraits.
 h=.118+(.004 if i%3 else 0.)
 cloth([(1.441,0,.042,.041,.038),(1.472,0,.019,.071,.078),
        (1.519,0,.011,.088,.095),(1.56,0,.008,.095,.101),
        (1.624,0,.004,.089,.096),(1.665,0,0,.037,.049)],'肤暖',14)
 orb(0,.038,1.456,.046,.051,.021,'肤暖',10,4)
 orb(0,-.01,1.605,.102,.119,.108,'发色',14,8,low=-.287,noise=.032)
 orb(0,-.046,1.569,.098,.083,.118 if longhair else .087,'发色',12,7)
 orb(.019,.084,1.619,.079,.043,.041,'发梢',11,6)
 orb(-.049,.069,1.637,.052,.049,.051,'发色',10,5)
 orb(.001,.108,1.531,.012,.013,.016,'肤暖',8,5)
 post((-.015,.101,1.502),(.015,.101,1.502),.0018,'肤影',5)
 for s in (-1,1):
  orb(.089*s,.002,1.539,.016,.016,.024,'肤暖',8,4)
  orb(.09*s,-.023,1.581,.014,.053,.05,'发色',8,5)
  orb(.034*s,.103,1.555,.005,.003,.0045,'发色',8,4)
  post((s*.018,.108,1.572),(s*.048,.097,1.574),.0025,'发梢',5)
 if longhair:
  z=1.535+(.04 if i in (5,9) else .0)
  orb(0,-.117,z,.055,.055,.057,'发色',9,5)
  post((0,-.13,z),(-.016,-.201,z-.128),.044,'发色',9,.039)
  post((-.016,-.201,z-.128),(.011,-.217,z-.279),.04,'发色',9,.021)
  orb(0,-.153,z-.045,.049,.027,.022,'校服罗纹',8,4)
 if i in [0,3,7]:
  for s in [-1,1]:
   for p,q in zip([(.009,.113,1.573),(.065,.103,1.572),(.062,.106,1.542),(.014,.112,1.539),(.009,.113,1.573)],
                  [(.065,.103,1.572),(.062,.106,1.542),(.014,.112,1.539),(.009,.113,1.573),(.007,.113,1.572)]):
    post((p[0]*s,*p[1:]),(q[0]*s,*q[1:]),.0016,'墨',5)
   post((s*.065,.103,1.572),(s*.098,.005,1.561),.0017,'墨',5)
  beam((-.013,.113,1.565),(.013,.113,1.565),.003,'墨')

def student(i,group,joint):
 key=names[i]
 part(group,key,True,'people')
 kind,longhair,bag,book=styles[i]
 shirt='短袖紫' if kind=='polo' else '运动紫'
 pants='校服浅灰裤'
 sleeve= '外套灰帽' if kind=='hood' else shirt
 cuff='袖口灰' if kind=='hood' else '校服罗纹'
 with joint(key,1):
  orb(0,0,.88,.161,.103,.091,pants,12,6)
  top(kind)
  head(i,longhair)
  if bag:backpack(bag)
 for s,k in [(-1,0),(1,1)]:
  x=s*.09
  # A single purple woven tape on the outside of each grey leg. Stripe is
  # cut from the same indexed loft rather than floating next to the cloth.
  def trouser(level,j):return '校服紫侧条' if j==0 else pants
  seam=(pi if s<0 else 0)-pi/16
  with joint(key,2+k*2):
   cloth([(.446,x,.005,.074,.08),(.497,x,.006,.079,.081),(.52,x,.004,.077,.084),
    (.555,x,.002,.077,.089),(.805,x,0,.088,.104),(.902,x,0,.077,.088)],trouser,16,seam,.002)
   orb(x,0,.471,.075,.079,.075,pants,10,5)
  with joint(key,3+k*2):
   cloth([(.081,x,0,.061,.064),(.1,x,0,.064,.067),(.138,x,.002,.073,.073),
    (.153,x,-.004,.067,.071),(.178,x,-.007,.072,.074),(.198,x,-.009,.065,.072),
    (.328,x,-.013,.077,.082),(.441,x,.002,.073,.078),(.486,x,.004,.076,.079)],trouser,16,seam,.0028)
  with joint(key,10+k):
   cyl(x,0,.061,.049,.076,'夏装白',10)
   orb(x,.053,.061,.065,.131,.051,'夏装白',12,6)
   orb(x,.052,.031,.068,.137,.032,'鞋底',12,5)
   orb(x,.052,.043,.068,.136,.025,'夏装白',12,5)
   beam((s*.149,.068,.058),(s*.143,-.016,.083),.013,'鞋饰',.006)
   for j in range(3):
    beam((x-.028,.081+j*.017,.109-j*.005),(x+.028,.081+j*.017,.109-j*.005),.0046,'鞋底',.004)
  x=s*.209
  with joint(key,6+k*2):
   shoulder='外套灰帽' if kind=='shell' else sleeve
   orb(x*.885,0,1.328,.071,.081,.062,shoulder,10,6)
   cloth([(1.163,x*1.081,.002,.074,.079),(1.191,x*1.073,.002,.073,.078),
          (1.32,x*.97,.001,.076,.079),(1.344,x*.916,0,.072,.073),(1.378,x*.775,0,.052,.041)],
         (lambda j,q: shoulder if j>=2 else sleeve),12,wrinkle=.0021)
   skin='肤暖' if kind=='polo' else sleeve
   if kind=='polo':
    post((x*1.081,0,1.157),(x*1.081,0,1.174),.075,'紫色翻领',12,.074)
    cloth([(1.038,x*1.12,0,.049,.05),(1.098,x*1.101,0,.05,.053),(1.202,x*1.064,0,.056,.058)],skin)
   else:
    cloth([(1.036,x*1.12,0,.064,.065),(1.08,x*1.1,0,.069,.073),(1.13,x*1.092,0,.065,.07),(1.17,x*1.078,0,.073,.078)],sleeve,12,wrinkle=.002)
   orb(x*1.12,0,1.046,.05 if kind=='polo' else .066,.056 if kind=='polo' else .071,.056,skin,9,5)
  with joint(key,7+k*2):
   if kind=='polo':
    cloth([(.816,x*1.111,.026,.028,.028),(.893,x*1.11,.018,.036,.037),(.994,x*1.12,.008,.048,.051),(1.057,x*1.12,0,.049,.052)],'肤暖')
   else:
    cloth([(.818,x*1.111,.024,.042,.044),(.845,x*1.111,.022,.047,.049),(.872,x*1.11,.02,.06,.062),
     (.893,x*1.11,.017,.055,.061),(.97,x*1.113,.011,.063,.069),(1.058,x*1.12,0,.064,.067)],
     lambda j,q:cuff if j==0 else sleeve,12,wrinkle=.0025)
   orb(x*1.111,.037,.774,.032,.041,.064,'肤暖',8,5)
   orb(x*1.103,.073,.786,.025,.017,.036,'肤暖',6,5)
   if book and s<0:
    box(x*1.224,.037,.708,.048,.196,.262,'藏蓝')
    box(x*1.224,.047,.713,.038,.198,.251,'夏装白')
    box(x*1.224-.025,.041,.878,.002,.085,.042,'运动灰')
