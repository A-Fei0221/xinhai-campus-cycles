"""Classroom, corridor, stair and courtyard details inferred from school videos.
Objects are generated locally. No source video or student portraits are used.
"""
from details import *
from identity import font
import furniture, lessonart
from topics import BUILDINGS
G='24  教学楼内景 · 桌椅与教具'
P=9.24
F=4.104
Y=7.262
def original_prints():
 from PIL import Image,ImageDraw
 R=random.Random(85)
 # Locally typeset reading material. There is no name or schedule attached.
 im=Image.new('RGB',(384,512),'#f4f2e9');dr=ImageDraw.Draw(im)
 dr.text((192,33),'课 堂 笔 记',anchor='mm',font=font('kai',23),fill='#263d56')
 for j in range(18):
  y=65+j*24
  dr.line((15,y,369,y),fill='#91aab7',width=1)
  if j%6==0:dr.line((16,y-1,369,y-1),fill='#344f79',width=1)
  if j%6<4:
   for k in range(R.randint(6,15)):
    xx=38+18*k;yy=y+17
    dr.line([(xx+i*2,yy+R.randint(-8,2)) for i in range(7)],'#355172',width=1)
 dr.ellipse((83,312,174,403),outline='#ba404c',width=2)
 im.save(base/'notes.jpg',quality=95)
 im=Image.new('RGB',(768,512),'#f7f6f3');dr=ImageDraw.Draw(im)
 dr.rectangle((0,0,767,48),fill='#572655')
 dr.text((39,24),'新 海 园    XINHAI',anchor='lm',font=font('bold',21),fill='white')
 dr.text((732,23),'校 园 生 活',anchor='rm',font=font('bold',20),fill='#faf3ea')
 dr.text((40,89),'不 畏 艰 辛    担 当 在 行',anchor='lm',font=font('bold',22),fill='#323943')
 # Draw an illustrated running-track motif for the board in the user photograph.
 for j in range(3):
  for i in range(4):
   x=37+i*177;y=121+119*j
   dr.rectangle((x,y,x+159,y+98),fill=['#c4d8e6','#c8c3de','#dcd6ca'][(j+i)%3])
   dr.rectangle((x,y+70,x+159,y+98),fill='#78946b')
   for n in range(3):
    u=x+9+n*49
    dr.rectangle((u,y+25+n%2*11,u+42,y+73),fill='#a85b47' if (i+j)%2==0 else '#ae795c')
    for a in range(3):
     for b in range(2):
      xx=u+4+a*13;yy=y+39+b*16
      dr.rectangle((xx,yy,xx+10,yy+8),fill='#f5ebdc')
   for a in range(4):
    dr.line((x,y+82+a*4,x+159,y+77+a*4),fill='#795a89',width=3)
   for n in range(4):
    u=x+R.randint(8,138);dr.ellipse((u,y+45,u+14,y+75),fill='#366c48')
 dr.rectangle((0,490,767,511),fill='#5a2b67')
 im.save(base/'notice.jpg',quality=96,subsampling=0)
 # Original terrazzo and maple veneers
 rng=np.random.default_rng(193013)
 x,y=(np.indices((512,512))+.5)/512
 a=rng.standard_normal(x.shape)
 tile=np.clip(np.array([211,204,188])[None,None,:]+a[...,None]*5,0,255)
 im=Image.fromarray(tile.astype('uint8'));dr=ImageDraw.Draw(im)
 for _ in range(15270):
  u=R.randint(0,511);v=R.randint(0,511)
  r=R.uniform(.32,2.391)
  c=R.choice(['#6e6762','#c8bca6','#8b8182','#978878','#fcf7ee','#9c978b','#fffdf8','#afa9a3'])
  dr.polygon([(u+r*cos(i*1.257),v+r*R.uniform(.46,1.)*sin(i*1.257)) for i in range(5)],fill=c)
 im.save(base/'terrazzo.jpg',quality=96)
 v=np.sin(2*pi*(x*69+y*.07+np.sin(6*pi*y)*.31+np.sin(4*pi*x)*1.81))
 m=1+.026*v+.019*a+.032*np.sin(x*17*pi+np.sin(y*2*pi))+.026*np.sin(x*73*pi+np.sin(y*2*pi)*1.5)
 Image.fromarray(np.clip(np.array([218,169,116])*m[...,None],0,255).astype('uint8')).save(base/'maple.jpg',quality=95)
def paperwork():
 from PIL import Image,ImageDraw
 colors=['#377b90','#e3a353','#8a534b','#888ca6']
 for i,t in enumerate(['数学','语文','英语','物理']):
  im=Image.new('RGB',(320,448),'#f0ede5');dr=ImageDraw.Draw(im)
  dr.rectangle((0,0,319,123),colors[i]);dr.rectangle((0,416,319,448),colors[i])
  dr.text((22,24),'普 通 高 中 课 程',font=font('bold',15),fill='white')
  dr.text((20,53),t,font=font('bold',51),fill='white')
  for j in range(9):
   x=93+17*j;y=239+38*sin(j*.95)
   dr.ellipse((x-66,y-64,x+66,y+64),outline=colors[i],width=4)
  dr.text((17,355),'课堂练习',font=font('kai',24),fill=colors[i])
  im.save(base/('cover%d.jpg'%i),quality=93)
def cover(x,y,z,w,d):
 quad((x-w/2,y-d/2,z),(x+w/2,y-d/2,z),(x+w/2,y+d/2,z),(x-w/2,y+d/2,z),'教材'+str(prng.randrange(4)),uv=[(1,1),(1,0),(0,0),(0,1)])
def palette():
 if not (base/'cover3.jpg').exists():paperwork()
 for k in range(4):material('教材'+str(k),'fffefd','cover%d.jpg'%k,1,1,.77,0,16)
 if not (base/'maple.jpg').exists():original_prints()
 for n,c in {'书米':'f5eac9','书海':'669fc3','书青':'4a958d','书枣':'b65e56','书本紫':'764876','书黄':'eeb664','练习册':'b9ccca','书黑':'313540',
  '纸':'f4f0e8','墨水':'272936','夹笔蓝':'335d8f','丝带红':'b92f29','黑板灰':'273237','课桌脚':'866744','讲台灰':'bab9aa','墨黑':'181b22',
  '门天蓝':'69acc1','白墙裙':'ede9df','踢脚':'826355','暗木':'885a3e','挂衣紫':'82369e','运动灰':'c6cbd3','靠垫':'383345','课室顶':'fcfbf8','钟壳':'1d2128',
  '开关板':'f5f4ef','板框':'727b79','电管':'cbcbc4','铰链':'847f74','棕帘':'b7aa99','窗台':'efede5','温白':'f2f0e7'}.items():material(n,c,rough=.68,kind=16)
 material('水磨石地面','fcf9ee','terrazzo.jpg',2.16,2.16,.386,0,17)
 material('水磨石阶','e1ded0','terrazzo.jpg',2.11,2.11,.581,0,17)
 material('浅枫木','fdf9f0','maple.jpg',1.17,1.78,.55,0,16)
 material('课本','fffefe','notes.jpg',.192,.273,.72,0,16)
 material('校园展板','fcf9f9','notice.jpg',2.34,1.56,.69,0,16)
 material('院口展板','fcf9f9','yard-album.jpg' if (base/'yard-album.jpg').is_file() else 'notice.jpg',3.2,1.54,.69,0,16)
 material('红色灯珠','ff2d22',rough=.37,kind=9)
 material('玻璃杯','62a8ab',rough=.31,metal=.09,kind=16)
 material('不锈钢杯','aaa7a1',rough=.33,metal=.64,kind=16)
 material('长帘','cecbc0','curtain.jpg',1.055,3.163,.72,0,16)
BOOKS=['书米','书海','书青','书枣','书本紫','书黄','练习册','书黑']
def book(x,y,z,col,large=False,opened=False,r=0):
 with frame(x,y,z,r):
  w=.264 if large else .214;d=.379 if opened else (.191 if large else .143);h=.016 if large else .012
  box(0,0,.002,w,d,h,'书米' if not opened else '纸',faces=31)
  if opened:
   for j in [-1,1]:
    u=d*.25*j;ww=w/2;hh=d/4-.003
    quad((-ww,u-hh,h+.003),(ww,u-hh,h+.003),(ww,u+hh,h+.003),(-ww,u+hh,h+.003),'课本',uv=[(0,1),(0,0),(1,0),(1,1)])
   box(0,0,.012,w,.004,.011,'板框')
  else:
   box(0,0,h+.001,w+.006,d+.003,.003,col,faces=31)
   box(0,-d*.5,.001,w+.005,.006,h+.003,col,faces=15)
   cover(0,0,h+.0046,w,d)
def stack(x,y,z,n):
 for i in range(n):
  with frame(x+U(-.021,.023),y+U(-.01,.011),z,U(-.125,.125)):
   h=U(.021,.039)
   box(0,0,0,.27,.194,h-.003,'纸',faces=31)
   box(0,0,h-.004,.276,.199,.005,pick(BOOKS),faces=31)
   box(-.134,0,.002,.006,.195,h-.004,pick(BOOKS),faces=15)
   if i==n-1 and prng.random()<.651:cover(0,0,h+.0018,.27,.194)
   z+=h
def class_chair(premium=False):
 # A maple desk with separate side panels, shelf, lower stretcher and chair.
 slab(roundrect(0,0,.473,.681,.012),.749,.037,'浅枫木',bottom=True)
 if premium:
  for s in (-1,1):box(s*.237,0,.757,.006,.682,.022,'课桌脚')
 for s in (-1,1):
  box(0,.301*s,.557,.435,.026,.199,'浅枫木')
  for t in [-1,1]:
   box(t*.168,.301*s,.023,.047,.049,.538,'浅枫木',faces=15)
   if premium:box(t*.168,.301*s,.002,.053,.054,.044,'课桌脚',faces=31)
 box(0,0,.542,.423,.61,.023,'浅枫木')
 box(.18,0,.243,.043,.591,.167,'浅枫木',faces=63)
 box(.204,0,.552,.022,.618,.199,'浅枫木')
 box(-.511,0,.426,.384,.421,.036,'浅枫木')
 for s in (-1,1):
  box(-.653,.178*s,.009,.033,.041,.805,'课桌脚')
  box(-.376,.178*s,.008,.035,.042,.424,'课桌脚')
 if premium:box(-.642,0,.229,.042,.338,.034,'课桌脚')
 box(-.661,0,.674,.037,.411,.162,'浅枫木')
 if premium:
  box(-.651,0,.683,.021,.371,.072,'浅枫木')
  box(0,-.346,.637,.045,.082,.026,'板框')

def bottle(x,y):
 k=pick(['书海','不锈钢杯','玻璃杯','练习册','书枣'])
 h=U(.167,.268)
 cyl(x,y,.79,.042,h,k,10)
 cyl(x,y,.79+h,.043,.021,'不锈钢杯',12,.039)
 cyl(x,y,.811+h,.039,.024,k,10)
 cyl(x,y,.833+h,.029,.008,'书黑',10)
def pack_at_seat(t):
 # Lay a backpack against the chair back, with a top loop and a front pocket.
 m=pick(['靠垫','书本紫','蓝灰门','书黑'])
 with frame(-.552,.011,.469):
  box(0,0,0,.157,.324,.339,m)
  orb(0,0,.361,.084,.168,.114,m,9,5)
  box(.084,0,.036,.056,.252,.173,m)
  box(.118,0,.153,.008,.209,.016,'运动灰')
  box(.12,0,.098,.008,.067,.032,'书米')
  for j in [-1,1]:beam((-.018,j*.082,.406),(0,j*.042,.515),.013,'书黑')
  beam((0,-.044,.515),(0,.044,.515),.015,'书黑')
def jacket():
 with frame(-.664,0,.761):
  # A purple sweatshirt with grey raglan sleeves and a soft grey hood.
  orb(0,0,.048,.104,.247,.081,'挂衣紫',12,5)
  orb(-.021,.012,.096,.113,.165,.071,'运动灰',tint=.93)
  orb(-.083,.002,.017,.066,.132,.121,'运动灰',10,6)
  for s in (-1,1):
   post((.016,s*.192,.064),(-.018,s*.24,-.276),.097,'运动灰',8,.067)
   post((-.055,s*.211,-.368),(-.057,s*.211,-.396),.069,'运动灰',8,.06,tint=.79)
   post((-.018,s*.24,-.276),(-.056,s*.213,-.375),.068,'运动灰',8,.073)
  for a in range(8):
   def pt(j,b):
    return (-.042-.041*b+.021*cos(2.29*j)+.022*b*b,(j-4)*.055*(1+b*.13),.074-b*(.474+.036*sin(.841*j)))
   quad(pt(a,0),pt(a+1,0),pt(a+1,1),pt(a,1),'挂衣紫',.86+.093*cos(a*2.23))
def desk_tops(variant,rich):
 if rich:
  box(-.016,0,.573,.34,.537,.059,'纸')
  for a in range(4):
   box(-.196,0,.564+.022*a,.026,.536,.013,pick(BOOKS))
 n=prng.randrange(2,8) if rich else 1
 if variant==6 or variant==14:
  box(.119,.173,.786,.182,.317,.012,'板框')
  for k in [-1,1]:box(.137,.173+k*.153,.788,.173,.009,.157,'板框')
  for i in range(8):
   h=U(.216,.291);a=.043+.037*i
   box(.121,a,.799,.159,.032,h,pick(BOOKS))
   box(.038,a,.814,.007,.022,h*.46,'纸')
   box(.119,a,.799+h,.147,.027,.002,'纸')
 elif variant%4!=0:stack(.056,.201,.789,n)
 if variant%3:
  book(-.014,-.078,.788,pick(BOOKS),True,True,U(-.15,.15))
  beam((-.054,-.228,.819),(.058,-.169,.819),.009,pick(['夹笔蓝','书枣','书黑']))
 else:
  book(.064,-.121,.788,pick(BOOKS),True,False,U(-.27,.23))
 if variant in (0,4,6,12):bottle(.169,-.267)
 if variant in (0,5,9):pack_at_seat(variant)
 if variant in (2,11):jacket()
 if variant in (3,5,7,9):box(.175,-.013,.798,.072,.185,.043,pick(BOOKS))


def clock(x,y,z):
 # Four seven-segment digits, for the moment before lunch in the reference.
 with frame(x,y,z):
  box(0,0,-.173,.724,.084,.346,'钟壳')
  box(0,-.045,-.141,.677,.015,.282,'墨黑')
  for a,num in zip([-.229,-.105,.105,.229],'1139'):
   for i in {'1':[1,2],'3':[0,1,2,3,6],'9':[0,1,2,3,5,6]}[num]:
    xx,zz,w,h=[(0,.103,.088,.017),(.044,.052,.016,.089),(.044,-.052,.016,.089),(0,-.103,.088,.017),(-.044,-.052,.016,.089),(-.044,.052,.016,.089),(0,0,.088,.017)][i]
    panel(a+xx,-.054,zz-h*.5,w,h,'红色灯珠')
  for k in [-1,1]:panel(0,-.054,k*.039-.009,.017,.018,'红色灯珠')

def springplant(x,y,z,sc=1):
 with frame(x,y,z):
  cyl(0,0,0,.11*sc,.192*sc,'纸',12,.137*sc)
  cyl(0,0,.191*sc,.129*sc,.012*sc,'暗木',12)
  for i in range(17):
   a=2.39996*i
   d=U(.155,.348)*sc
   h=U(.162,.49)*sc
   def p(t,k=0):
    r=d*t
    return r*cos(a)-k*sin(a)*sc,r*sin(a)+k*cos(a)*sc,.201*sc+(1.-(1.-1.57*t)**2)*h
   c=pick(['篱深','篱绿','篱绿'])
   for j in [-1,1]:
    quad(p(0),p(.35,.047*j),p(.71,.037*j),p(.53),c)
    face([p(.53),p(.71,.037*j),p(1)],c)
def railshelf(x,y,z,w,h,back=False):
 with frame(x,y,z,pi if back else 0):
  # A low bank of wooden shelves, books and cabinets.
  for a in [-1,1]:box(a*(w/2-.018),0,0,.034,.378,h,'浅枫木')
  box(0,.168,0,w-.069,.033,h,'课桌脚')
  for k in range(4):box(0,0,k*(h-.04)/3,w,.377,.039,'浅枫木')
  box(0,-.018,0,.035,.344,h-.031,'浅枫木')
  for j in [-1,1]:
   box(.249*w*j,-.189,.032,w*.5-.047,.021,(h-.06)*.325,'浅枫木')
   box(.089*j,-.217,h*.208,.095,.041,.028,'板框')
   for k in (1,2):
    top=.04+k*(h-.04)/3
    for i in range(8):
     a=.059+i*(w*.5-.124)/8
     d=U(.122,.266)
     box(j*a,-.014,top,.053,.253,d,pick(BOOKS))
     panel(j*a,-.141,top+d*.774,.041,.027,'纸')
def boardwall():
 with frame(4.483,Y,0,-pi/2):
  box(0,0,.841,5.816,.094,1.641,'板框')
  box(0,-.064,.897,5.736,.058,1.541,'黑板灰')
  for x in [-2.814,-1.322,1.322,2.814]:
   box(x,-.117,.893,.036,.061,1.562,'铰链')
  # Sliding slate and a white presentation board on the centre rail.
  for x in (-2.077,2.077):
   box(x,-.131,.919,1.46,.028,1.497,'黑板灰')
  box(0,-.131,.89,2.641,.085,1.572,'钟壳')
  box(0,-.176,.907,2.613,.028,1.543,'墨黑')
  box(0,-.163,.832,5.896,.211,.054,'板框')
  for i in range(6):
   box(.207+i*.072,-.206,.888,.053,.012,.014,'纸' if i<4 else '书黄')
  box(-1.763,-.189,.889,.161,.087,.061,'书海')
  box(-1.763,-.19,.94,.157,.086,.016,'板框')
  # A framed flag, red characters and wall-mounted speakers.
  box(0,-.037,2.985,.821,.064,.574,'暗木')
  panel(0,-.076,3.013,.758,.504,'悬挂国旗',full=True)
  clock(0,-.084,2.736)
  for k,phrase in [(-1,'弘毅笃学'),(1,'切问日新')]:
   text3(phrase,k*1.899,-.033,3.17,.406,'丝带红','bold',1.44,.026)
   a=k*3.423
   box(a,-.118,2.698,.32,.282,.519,'墨水')
   for h,r in [(2.852,.118),(3.09,.061)]:
    post((a,-.261,h),(a,-.279,h),r,'板框',18)
    post((a,-.278,h),(a,-.29,h),r*.89,'墨黑',16)
    post((a,-.289,h),(a,-.299,h),r*.457,'书黑',16)
   # Wall-mounted notice sheet, sockets and cable channel.
   box(k*3.713,-.009,1.163,.396,.044,.593,'板框')
   panel(k*3.713,-.034,1.184,.35,.549,'纸')
   panel(k*3.713,-.037,1.652,.306,.049,'丝带红')
   for j in range(10):panel(k*3.713,-.037,1.23+.041*j,.314 if j%3 else .232,.011,'板框')
   box(k*3.17,-.002,.169,.036,.049,2.526,'电管')
   box(k*3.171,-.031,1.053,.164,.072,.102,'白墙裙')
  # Podium, controls and enamel footplates
  box(0,-1.184,.006,5.867,2.323,.131,'踢脚')
  box(0,-1.19,.134,5.923,2.339,.047,'浅枫木')
  box(0,-2.358,.14,5.935,.025,.048,'板框')
  with frame(0,-1.412,.183):
   box(0,0,.006,1.671,.676,.131,'板框')
   box(0,0,.082,1.543,.615,.893,'讲台灰')
   box(0,0,.954,1.813,.732,.096,'暗木')
   box(0,-.313,.437,1.211,.029,.369,'电管')
   for k in range(8):
    box(0,-.331,.492+.036*k,1.022,.022,.009,'板框')
   for k in (-1,1):
    box(.719*k,-.314,.088,.11,.088,.861,'板框')
    box(.844*k,.071,1.036,.042,.537,.071,'暗木')
   book(-.127,.016,1.055,'纸',True,True,pi/2-.05)
   stack(.52,-.112,1.054,2)
   cyl(-.622,-.108,1.052,.064,.143,'温白',17)
   cyl(-.622,-.108,1.191,.054,.008,'暗木',17)
   post((-.525,.061,1.046),(-.504,.183,1.348),.014,'书黑')
   post((-.504,.183,1.348),(-.48,.285,1.375),.028,'墨黑')
  railshelf(-3.566,-.246,.015,1.065,1.143)
  springplant(-3.822,-.259,1.165,.813)
  # Three slim dedicated board lights facing the slate.
  for k in [-1,0,1]:
   box(k*1.813,-.621,3.493,1.527,.196,.077,'电管')
   for a in [-1,1]:box(k*1.813+a*.56,-.625,3.568,.021,.025,.139,'板框',faces=15)
 with frame(-4.48,Y,0,pi/2):
  box(0,-.014,.983,4.345,.096,1.437,'板框')
  box(0,-.077,1.025,4.237,.062,1.336,'黑板灰')
  box(0,-.15,.942,4.367,.166,.045,'板框')
  box(3.211,-.038,1.071,1.632,.071,1.125,'板框')
  panel(3.211,-.077,1.091,1.579,1.075,'校园展板',full=True)
  box(-2.999,-.041,1.937,1.591,.078,.084,'暗木')
  for i in range(6):box(-3.634+i*.253,-.117,1.951,.029,.108,.049,'铰链')
  railshelf(1.437,-.243,.006,1.782,.952)
  railshelf(-.356,-.243,.006,1.782,.952)
  springplant(2.076,-.278,.963,.92)
  stack(1.289,-.256,.964,4)
  for sign,phrase in [(-1,'正德 厚生'),(1,'精业 求是')]:
   text3(phrase,sign*2.286,-.018,3.113,.382,'丝带红','bold',1.32,.023)
  # High-mounted air conditioner with adjustable louvres
  box(0,-.144,2.921,1.432,.338,.424,'开关板')
  box(0,-.316,2.93,1.32,.039,.136,'踢脚')
  for j in range(3):box(0,-.339,2.96+.039*j,1.309,.043,.02,'电管')
  for a in [-1,1]:box(2.42*a,-.049,.204,.116,.076,.123,'开关板')


def partition():
 # Two real door apertures open on to the gallery. The door leaves lie inside.
 box(0,2.841,.003,5.621,.222,.922,'白墙裙')
 box(0,2.844,3.11,P,.226,.64,'温白')
 box(0,2.824,.895,5.705,.339,.065,'窗台')
 for a in [-1,1]:
  box(0,2.842+a*.113,.001,5.61,.056,.127,'踢脚')
  box(a*4.341,2.84,0,.559,.215,3.133,'温白')
  box(a*2.661,2.847,.069,.27,.257,3.156,'温白')
  box(a*2.66,2.663,1.11,.138,.08,.196,'电管')
  for e in (-1,1):box(a*2.66+e*.032,2.622,1.161,.043,.011,.065,'开关板')
  # Painted jambs and glass fanlights
  u=a*3.446
  for p in [-1,1]:box(u+p*.625,2.825,0,.081,.26,3.133,'门天蓝')
  for h in [2.535,3.106]:box(u,2.827,h-.038,1.294,.252,.079,'门天蓝')
  box(u,2.833,2.54,.056,.09,.566,'门天蓝')
  for r in [-1,1]:
   box(u+r*.625,2.68,0,.124,.049,2.632,'门天蓝')
  box(u,2.677,2.529,1.395,.059,.115,'门天蓝')
  box(u+a*.878,2.703,1.05,.332,.059,.492,'板框')
  panel(u+a*.878,2.672,1.068,.311,.451,'纸')
  for e in range(7):panel(u+a*.878,2.669,1.106+.047*e,.223,.017,'书枣' if e==6 else '门天蓝')
  with frame(a*4.047,3.536,.013,pi/2):
   box(0,0,.002,1.154,.068,1.091,'门天蓝')
   for k in [-1,1]:
    box(.535*k,0,1.08,.086,.064,1.394,'门天蓝')
    for off in [-1,1]:box(.428*k,.037*off,.164,.022,.014,.768,'蓝灰门')
   box(0,0,1.09,.049,.062,1.374,'门天蓝')
   box(0,0,2.391,1.154,.069,.081,'门天蓝')
   box(0,0,.051,1.154,.076,.105,'蓝灰门')
   for off in [-1,1]:
    box(.486,.048*off,.779,.065,.041,.26,'铰链')
    box(.435,.086*off,.942,.17,.037,.031,'板框')
  # Electrical panel outside, silver ventilation slot and card window
  box(a*1.977,2.69,1.235,.429,.073,.583,'板框')
  panel(a*1.977,2.65,1.248,.396,.552,'纸')
  panel(a*1.977,2.643,1.683,.348,.078,'门天蓝')
  for j in range(9):panel(a*1.977,2.642,1.292+j*.04,.348 if j%3 else .251,.013,'板框')
 for i in range(7):
  u=(i-3)*.838
  box(u,2.812,.959,.057,.097,2.128,'板框')
 for h in [.972,2.56,3.093]:box(0,2.817,h-.037,5.119,.104,.077,'板框')
 for a in (-1,1):
  u=a*1.244
  box(u,2.828,1.009,.055,.132,1.53,'铰链')
  box(u,2.916,1.446,.024,.046,.156,'墨黑')
def pane():
 panel(0,2.804,.971,5.032,2.135,'走廊透玻')
 for a in (-1,1):
  panel(a*3.446,2.824,2.543,1.218,.551,'走廊透玻')
  panel(a*4.047,3.536,1.086,1.076,1.341,'走廊透玻',r=pi/2)
def beams():
 for k in (-1,1):
  box(k*4.466,7.279,.005,.089,8.629,.139,'踢脚')
  box(k*4.353,7.262,3.57,.364,8.555,.178,'课室顶')
  box(k*2.282,1.463,3.57,1.33,.223,.078,'电管')
  box(k*2.282,1.463,3.61,1.267,.201,.144,'课室顶')
 for v in [5.019,7.253,9.551]:
  for u in [-2.718,-.163,2.392]:
   box(u,v,3.301,1.574,.219,.071,'电管',faces=47)
   for k in [-1,1]:
    box(u+.581*k,v,3.366,.017,.023,.411,'板框',faces=15)
    box(u+.727*k,v,3.234,.047,.217,.069,'电管')
   box(u,v,3.68,2.552,.065,.049,'电管')
 box(0,11.418,.006,9.137,.132,.127,'踢脚')
 box(0,11.474,.117,9.118,.087,.734,'白墙裙')
 box(0,11.509,.836,9.125,.396,.051,'窗台')
 box(0,11.472,3.513,9.117,.157,.236,'温白')
 box(0,11.229,3.572,9.124,.156,.077,'电管')
 # Window-sill exercise books and a tiny plant on the corridor ledge.
 springplant(-.947,2.677,.971,.671)
def lights(lit):
 lamp='日光灯管' if lit else '温白'
 for v in [5.019,7.253,9.551]:
  for u in [-2.718,-.163,2.392]:
   for k in [-1,1]:box(u,v+k*.052,3.258,1.405,.047,.048,lamp)
 for k in [-1,1]:
  box(k*2.282,1.465,3.531,1.243,.178,.041,lamp)
 for k in [-1,0,1]:box(3.862,Y+k*1.813,3.46,.161,1.416,.043,lamp)
lessons_by_id={}
def boards():
 # Each board is a physical mesh with its own textbook sheet packed into glTF.
 # The first 576 px belong to the projector, the next 512 to the side slates.
 for topic in lessonart.workbooks():
  idx=topic['id'];name=BUILDINGS[topic['building']]
  key='%s楼 · %s%d%s · %s · %s'%(name,'南' if topic['wing']>0 else '北',topic['floor'],chr(65+topic['bay']),topic['subject'],topic['title'])
  lessons_by_id[idx]=key
  m=material(key,'ffffff','study%03d.jpg'%idx,1,1,.89,0,16)
  def crop(x,y,z,w,h,x0,y0,x1,y1):
   u,v=(x0+4)/1024,(x1-4)/1024
   a,b=(y0+5)/1408,(y1-5)/1408
   quad((x-w/2,y,z),(x+w/2,y,z),(x+w/2,y,z+h),(x-w/2,y,z+h),m,uv=[(u,b),(v,b),(v,a),(u,a)])
  with subpart(G,key,True,'lesson'):
   with frame(4.483,Y,0,-pi/2):
    crop(0,-.203,.979,2.481,1.398,0,0,1024,576)
    crop(-2.077,-.151,.96,1.411,1.416,0,576,512,1088)
    crop(2.077,-.151,.96,1.411,1.416,512,576,1024,1088)
   with frame(-4.48,Y,0,pi/2):
    crop(0,-.121,1.042,4.201,1.302,0,1088,1024,1408)
def templates():
 furniture.templates(G)
 boards()
 material('悬挂国旗','fafafb','flag.png',1,1,.66,0,16)
 for lp in (True,False):
  with subpart(G,'亮灯 · 日光管' if lp else '熄灯 · 日光管',True,'indoors'):lights(lp)
 with subpart(G,'室内 · 门窗玻璃',True,'glass'):pane()
 with subpart(G,'室内 · 前后双开门与吊灯',True,'shell'):
  partition()
  beams()
 with subpart(G,'教室 · 讲台与黑板',True,'indoors'):boardwall()
 for v in [-1,0,1]:
  key='教室 · 六排课桌椅' if v<0 else '教室 · 课本与校服 '+str(v+1)
  with subpart(G,key,True,('indoors' if v<0 else 'detail')):
   for i in range(6):
    for j in range(4):
     for k in [-1,1]:
      x=-3.055+i*.991
      y=Y+[-2.99,-1.09,1.09,2.99][j]+k*.353
      with frame(x,y):
       if v<0:class_chair(True)
       else:
        t=prng.randrange(19)
        if t!=18:desk_tops(t,True)
def room(j,lv,name,b,lit):
 idx=BUILDINGS.index(name)*40+10*lv+(5 if b>0 else 0)+j
 place(lessons_by_id[idx])
 if name=='凌云':furniture.place_rows(lv,j,b,Y)
 for key in ['室内 · 门窗玻璃','室内 · 前后双开门与吊灯','教室 · 讲台与黑板','教室 · 六排课桌椅','亮灯 · 日光管' if lit else '熄灯 · 日光管','教室 · 课本与校服 '+str(1+(j+lv+b)%2)]:
  if name=='凌云' and key=='教室 · 六排课桌椅':continue
  place(key,name='%s楼 · %s%dF · %s · %s'%(name,'南' if b>0 else '北',lv+1,chr(65+j),key))
def curtain(xx,width,z,amount,side):
 # Pleats and a slightly rippled bottom edge, tucked behind the aluminium frame.
 x=xx+(width*.5-.5*amount-.036)*side
 count=max(7,int(amount*22))
 def p(i,u):
  a=i/count-.5;y=.474+cos(i*1.641)*.048+sin(i*.783)*.011
  return (x+a*amount*(1-.08*u),y+u*.016,z+.503+.048*sin(.564*i)+u*(3.041-.048*sin(.564*i)))
 for i in range(count):
  quad(p(i,0),p(i,1),p(i+1,1),p(i+1,0),'长帘',.916+.071*cos(i*1.641),uv=[(i*.154,1),(i*.154,0),((i+1)*.154,0),((i+1)*.154,1)])
