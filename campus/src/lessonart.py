"""Printable class material with a shared UV layout, 1 sheet per classroom.
Top 1024x576 = screen, then two 512px squares of chalk, then a rear slate.
No photographs or referenced pages are embedded in these textures.
"""
from geometry import *
from identity import font
from letters import fontset
from PIL import Image,ImageDraw,ImageFilter
from topics import read,GRADES,BUILDINGS
import hashlib
W,T=1024,1408
ink='#193758'
brick='#bd5142'
teal='#307e87'
axis='#728397'
chalk='#e8eee2'
yellow='#f3d489'
peach='#f1afa2'
blue='#a3d3e8'
mint='#a4dfc1'
slate='#1b2829'
palette={'数学':'#254b74','物理':'#175b65','语文':'#893f3b','英语':'#245672','历史':'#794b33','化学':'#305954','地理':'#43595a'}
@functools.lru_cache(120)
def ft(f,n):return font(f,n)
def pieces(s,f):
 # Segments allow a missing scientific glyph to use a second typeface.
 spans=[]
 for char in s:
  name=next((name for name in (f,'kai','bold','latin') if ord(char) in fontset(name)[1]),None)
  if char=='ₙ':name='sub';char='n'
  if not name:raise ValueError(f'No font for {char} in {s}')
  if spans and spans[-1][0]==name:spans[-1][1]+=char
  else:spans.append([name,char])
 return spans
def line(dr,xy,s,n,c,style='kai',anchor='mm',width=None):
 x,y=xy;spans=pieces(s,style)
 def rows(n):
  vals=[]
  for f,t in spans:
   face=ft(f if f!='sub' else 'latin',n if f!='sub' else round(.65*n))
   vals.append((face,t,face.getlength(t),0 if f!='sub' else .251*n))
  return vals
 p=rows(n)
 total=sum(t[2] for t in p)
 if width and total>width:
  n=max(13,int(n*width/total))
  p=rows(n);total=sum(t[2] for t in p)
 if anchor=='mm':x-=total*.5
 if anchor=='rm':x-=total
 for f,t,w,dy in p:
  dr.text((round(x),round(y+dy)),t,anchor='lm',fill=c,font=f)
  x+=w
 return total
def arrow(dr,p,q,color=ink,w=4):
 dr.line((p,q),color,w)
 t=atan2(q[1]-p[1],q[0]-p[0])
 dr.polygon([q,(q[0]-w*3.46*cos(t+.49),q[1]-w*3.46*sin(t+.49)),(q[0]-w*3.46*cos(t-.49),q[1]-w*3.46*sin(t-.49))],color)
def fig(doc,k):
 # Draw on a clipped square with a shared axis scale for each exercise.
 im=Image.new('RGB',(360,326),'#f6f9f8');dr=ImageDraw.Draw(im)
 def lab(x,y,s,col=ink,size=22):line(dr,(x,y),s,size,col,'kai')
 def dot(p,c=brick,r=5):
  x,y=p;dr.ellipse((x-r,y-r,x+r,y+r),c)
 def stroke(a,c=teal,w=4):dr.line(a,c,w,joint='curve')
 def dotted(p,q,c=axis,n=11):
  for j in range(n):
   points=[(mix(p[0],q[0],f/n),mix(p[1],q[1],f/n)) for f in (j,j+.56)]
   stroke(points,c,2)
 if k=='sets':
  dr.ellipse((33,57,218,254),fill='#dee9ea',outline=teal,width=3)
  dr.ellipse((142,57,327,254),outline=brick,width=3)
  dr.ellipse((33,57,218,254),outline=teal,width=3)
  lab(87,39,'A',teal,26);lab(266,39,'B',brick,26)
  for x,y,t in [(89,156,'1'),(180,126,'2'),(180,190,'4'),(275,156,'3')]:lab(x,y,t,ink,28)
 elif k in ('track','force','throw','triangle','sector','vectors'):
  if k=='track':
   arrow(dr,(21,221),(337,221),axis,3)
   for i in range(7):stroke([(41+44*i,213),(41+44*i,229)],axis,2);lab(41+44*i,249,str(i))
   arrow(dr,(41,101),(305,101),teal);arrow(dr,(305,167),(217,167),brick)
   lab(176,71,'6 m',teal,29);lab(261,142,'2 m',brick,26)
  elif k=='force':
   stroke([(22,243),(331,243)],axis)
   dr.rectangle((46,175,151,242),fill='#d8e2e1',outline=ink,width=3)
   arrow(dr,(116,203),(204,51),brick);arrow(dr,(116,203),(315,203),teal)
   dr.arc((64,151,168,255),300,360,ink,3);lab(187,167,'60°')
   lab(235,45,'F',brick,28);lab(287,179,'s',teal,29)
  elif k=='throw':
   dr.rectangle((13,56,64,260),fill='#d6e3e4');stroke([(13,261),(342,261)],axis,3)
   stroke([(65+t*235,54+199*t*t) for t in lin(0,1,80)],teal)
   arrow(dr,(65,54),(196,54),brick);dot((65,54))
   dotted((300,54),(300,255));lab(146,29,'v₀',brick,24)
   arrow(dr,(306,109),(306,179),ink,3);lab(326,137,'g')
  elif k=='triangle':
   stroke([(43,235),(288,235),(288,93),(43,235)])
   stroke([(271,235),(271,218),(288,218)],axis,2)
   dr.arc((3,195,83,275),330,360,ink,2)
   lab(33,260,'A');lab(294,262,'B');lab(295,70,'C');lab(317,164,'3',brick)
   lab(134,210,'30°');lab(157,139,'b',teal,25)
  elif k=='sector':
   dr.ellipse((58,41,302,285),outline=axis,width=2)
   dr.pieslice((58,41,302,285),300,360,fill='#dceee9',outline=teal,width=3)
   dr.arc((58,41,302,285),300,360,brick,6);dot((180,163),ink,4)
   lab(161,177,'O');lab(239,186,'6 cm');lab(245,126,'π/3',teal)
  else:
   arrow(dr,(23,237),(339,237),axis,2);arrow(dr,(144,294),(144,18),axis,2)
   arrow(dr,(144,237),(298,160),teal);arrow(dr,(144,237),(67,83),brick)
   lab(303,139,'a',teal,27);lab(57,61,'b',brick,28);lab(128,257,'O')
 else:
  ranges={'parabola':(-1,5,-2.8,5.6),'speed':(-.7,5,-.7,7.75),'circle':(-4.8,4.8,-4.5,4.5),'ellipse':(-6.4,6.4,-6,6),
   'hyperbola':(-7,7,-7,7),'focus':(-3.5,7.5,-6,6),'tangent':(-2,4,-2.4,9),'sine':(-.14,1.,-1.37,1.37),
   'cubic':(-2.79,2.79,-3.35,3.35),'log':(-1.18,4,-2.35,2.55),'chord':(-2.72,2.72,-2.55,2.55),
   'volt':(-.65,7.18,-.55,3.86),'absolute':(-2.18,2.18,-.52,3.18),'binomial':(-.79,3.84,-.097,.55),'expected':(-.71,2.89,-.091,.63)}
  l,r,b,t=ranges[k]
  def pt(x,y):return (44+272*(x-l)/(r-l),285-255*(y-b)/(t-b))
  def label(x,y,s,dx=0,dy=0,c=ink):u,v=pt(x,y);lab(u+dx,v+dy,s,c)
  def curve(f,a=l,b=r,c=teal,n=141):stroke([pt(i,f(i)) for i in lin(a,b,n)],c)
  def ln(a,b,c=brick,w=3):stroke([pt(*a),pt(*b)],c,w)
  variant=k in ['binomial','expected']
  yname,xname={'volt':('U','I'),'speed':('v','t'),'sine':('x','t')}.get(k,('P','X') if variant else ('y','x'))
  if k=='speed':dr.polygon([pt(0,0),pt(0,2),pt(4,6),pt(4,0)],fill='#dbeae8')
  x0=-.451 if variant else 0
  arrow(dr,pt(x0,b),pt(x0,t),axis,2);arrow(dr,pt(l,0),pt(r,0),axis,2)
  label(x0,t,yname,-18,-2);label(r,0,xname,13,10)
  if not variant:label(0,0,'O',-15,15)
  if k=='parabola':
   curve(lambda x:(x-2)**2-1,-.44,4.46)
   dotted(pt(2,-2.1),pt(2,4.8));dot(pt(2,-1));label(2,-1,'A',6,21,brick)
   for x in (1,3):dot(pt(x,0),teal,3);label(x,0,str(x),0,17)
  elif k=='speed':
   ln((0,2),(4,6),teal,5);dot(pt(4,6));dotted(pt(4,0),pt(4,6));label(0,2,'2',-17,0);label(4,0,'4',0,17)
  elif k=='circle':
   dr.ellipse([pt(-3,3),pt(3,-3)],outline=teal,width=4)
   ln((-4,3),(4,3));dot(pt(0,3));label(0,3,'3',-19,-11)
  elif k in ('ellipse','chord'):
   a,c=(5,3) if k=='ellipse' else (2,1)
   dr.ellipse([pt(-a,c),pt(a,-c)],outline=teal,width=4)
   if k=='ellipse':
    for x in [-4,4]:dot(pt(x,0));label(x,0,'F₁' if x<0 else 'F₂',0,24,brick)
    label(5,0,'5',8,-14);label(0,3,'3',-14,-14)
   else:
    ln((0,1),(2,0));dot(pt(1,.5));label(1,.5,'M',-10,-39,brick)
  elif k=='hyperbola':
   for s in (-1,1):
    dotted(pt(-6.7,-5.025*s),pt(6.7,5.025*s),brick)
    stroke([pt(4*s*sqrt(1+(y/3)**2),y) for y in lin(-4.05,4.05,126)])
  elif k=='focus':
   stroke([pt(y*y/8,y) for y in lin(-5.9,5.9,170)])
   ln((-2,-5.3),(-2,5.3));dot(pt(2,0));label(2,0,'F',0,22,brick)
  elif k=='tangent':
   curve(lambda x:x*x,-1.85,2.87);ln((.6,-1.6),(3.13,8.52));dot(pt(2,4));label(2,4,'P',19,-11)
  elif k=='sine':
   curve(lambda x:sin(x*2*pi/.8),0,.964);dotted(pt(.2,0),pt(.2,1));dot(pt(.2,1));label(.2,0,'0.2',0,19)
  elif k=='cubic':
   curve(lambda x:x**3-3*x,-2.1,2.1)
   for x in [-1,1]:dot(pt(x,-2*x));dotted(pt(x,-2*x),pt(x,0));label(x,0,str(x),-2,18 if x<0 else -18)
  elif k=='log':
   from math import log
   curve(log,.112,3.92);ln((-.75,-1.75),(3.35,2.35));dot(pt(1,0));label(1,0,'1',6,17)
  elif k=='volt':
   ln((0,3),(6,0),teal,4);dot(pt(0,3));dot(pt(6,0));label(0,3,'3',-15,0);label(6,0,'6',0,17)
  elif k=='absolute':
   curve(lambda x:abs(x*x-1),-2.,2.);ln((-1.94,.57),(1.94,.57));label(1.99,.57,'a',11,-4,brick)
  elif variant:
   for x,p in enumerate([.064,.288,.432,.216] if k=='binomial' else [.2,.5,.3]):
    dr.rectangle([pt(x-.151,p),pt(x+.151,0)],fill=teal if x!=2 else brick)
    label(x,0,str(x),0,17)
    if k=='expected':label(x,p,str(p),12,-16)
 doc.paste(im,(619,171))

def paginate(s,n,face,maxw):
 # Break long Chinese statements at punctuation, keep variables and the
 # corresponding numbers together. Always shrink a lone unbroken expression.
 def measure(t):
  return sum(ft('latin' if f=='sub' else f,n).getlength(a) for f,a in pieces(t,face))
 if measure(s)<=maxw:return [s]
 opts=[i+1 for i,c in enumerate(s[:-1]) if c in '。，、？；！' or c==' ' and all(u not in s for u in ('=','+','×','/','−','∩','∪','→','≠')) and s[i+1] not in '。，、？！）']
 if not opts:return [s]
 i=min(opts,key=lambda j:abs(j-len(s)/2)+(0 if s[j-1] in '。，？！' else 4))
 if min(i,len(s)-i)<3:return [s]
 return [s[:i].strip(),s[i:].strip()]
def screen(im,d):
 subject=d['subject'];theme=palette[subject]
 dr=ImageDraw.Draw(im);given=d['given'];q=d['prompt'];gd=d['building']
 title=d['title'];diagram=d['figure'];side=bool(diagram)
 stage=[('课堂探究','随堂练习','一起思考'),('例题分析','课堂探究','随堂练习'),('一轮复习','专题训练','错题整理')][gd][d['id']%3]
 dr.rectangle((0,0,1023,575),'#f6f9f8')
 dr.rectangle((0,0,1023,13),theme)
 dr.line((47,150,975,150),'#b0c5cf',3)
 line(dr,(54,91),title,54,theme,'bold','lm',636)
 line(dr,(969,92),GRADES[gd]+subject+'  /  '+stage,26,theme,'kai','rm',311)
 if side:fig(im,diagram)
 wide=513 if side else 905
 n=47 if side else 54
 a=paginate(given,n,'kai',wide);b=paginate(q,39,'kai',wide)
 if side:
  for j,t in enumerate(a):line(dr,(62,256+(j-(len(a)-1)*.5)*62),t,n,ink,'kai','lm',wide)
  for j,t in enumerate(b):line(dr,(62,412+(j-(len(b)-1)*.5)*52),t,39,'#284c7e','kai','lm',wide)
  dr.line((60,337,131,337),brick,5)
 else:
  if subject in ('英语','语文'):
   dr.line((68,208,68,319),theme,6)
   for j,t in enumerate(a):
    line(dr,(96,263+(j-(len(a)-1)*.5)*67),t,n,ink,'latin' if subject=='英语' and t.isascii() else 'kai','lm',880)
  else:
   for j,t in enumerate(a):line(dr,(512,258+(j-(len(a)-1)*.5)*65),t,n,ink,'kai','mm',wide)
  for j,t in enumerate(b):line(dr,(512,416+(j-(len(b)-1)*.5)*53),t,41,'#24426c','kai','mm',wide)
 dr.line((48,526,975,526),'#bfd2d8',2)
 dr.rectangle((0,565,1023,575),theme)
def remember(dr,x,y,t,n,c,R,w,emphasis=False):
 # Approximated variations in the baseline of individual chalk marks.
 face='kai'
 lines=paginate(t,n,face,w)
 maxlen=0
 for i,text in enumerate(lines):
  yy=y+(i-(len(lines)-1)*.5)*(n+8)
  dw=line(dr,(x+R.randrange(-4,5),yy+R.randrange(-3,4)),text,n,c,face,'lm',w)
  if emphasis and i==len(lines)-1:
   pts=[(x-3+dw*j/13,yy+n*.67+R.uniform(-1.6,1.6)-j*.21) for j in range(14)]
   dr.line(pts,peach,3)
  maxlen=max(dw,maxlen)
 return maxlen
def blackboard(im,d):
 R=random.Random(1900+d['id'])
 def rgb(col):return np.array(rgba(col))*255
 baseclr=['1d2c2c','1f2c2d','202a2b','212d30'][d['id']%4]
 arr=np.zeros((T-576,W,3),np.float32)+rgb(baseclr)
 # Chalk dust wiped along the two sliding boards.
 overlay=Image.new('L',(W,T-576),130);mask=ImageDraw.Draw(overlay)
 for _ in range(47):
  x=R.randint(0,W);y=R.randint(0,T-576)
  mask.line((x,y,x+R.randint(-350,350),y+R.randint(-57,84)),R.randint(60,188),width=R.randrange(13,56))
 arr+=.071*(np.array(overlay.filter(ImageFilter.GaussianBlur(9))).astype(float)[:,:,None]-130)
 im.paste(Image.fromarray(np.uint8(arr)),(0,576))
 dr=ImageDraw.Draw(im)
 words={'语文':[('初读','细读'),('释义','赏析'),('原文','理解')],'英语':[('Read','Check'),('Think','Try it')],'历史':[('史料','认识'),('背景','影响')],'地理':[('条件','分析'),('读题','解释')],'化学':[('条件','推理'),('分析','结果')],'数学':[('思路','解'),('分析','推导'),('关键','结论')],'物理':[('分析','求解'),('已知','解'),('思路','结果')]}
 names=R.choice(words[d['subject']])
 for i,side in enumerate(['left','right']):
  x=512*i+36
  title=names[i]
  col=R.choice([yellow,mint,blue]) if i==0 else yellow
  w=line(dr,(x,649+R.random()*6),title,52,col,'brush' if d['subject']!='英语' else 'kai','lm',331)
  dr.line([(x,690),(x+w*.43,687),(x+w+6,688)],col,3)
  for j,t in enumerate(d[side]):
   clr=chalk if j==0 else R.choice([yellow,chalk,blue,mint]) if i==0 else yellow
   remember(dr,x+R.randrange(0,9),[778,941][j]+R.randrange(-7,12),t,42 if i==0 else 44,clr,R,424,i==j==1)
  if i==0:
   dr.line((449,905,469,905,469,926),mint,3)
   dr.line((463,920,469,926,475,920),mint,3)
 # The rear notice board is intentionally informal, with hand-drawn borders
 # and a question for classmates to discuss instead of another projected slide.
 title=['再想一步','课间一问','小组讨论','思考园地','今天的追问','延伸练习'][d['id']%6]
 ink2=R.choice([mint,yellow,blue])
 for j in range(30):
  x=54+j*31
  dr.line((x,1376+R.uniform(-1,1),x+R.randint(13,26),1376+R.uniform(-1,1)),ink2,3)
 def star(x,y,r):
  points=[(x+cos(i*tau/5-pi/2)*r,y+sin(i*tau/5-pi/2)*r) for i in (0,2,4,1,3,0)]
  dr.line(points,ink2,3,joint='curve')
 if d['id']%2:
  line(dr,(510,1173),title,55,ink2,'brush')
  for u in [-1,1]:
   star(510+u*202,1170,17)
   dr.line((510+u*244,1171,510+u*365,1169),ink2,2)
  line(dr,(510,1290),d['follow'],41,chalk,'kai','mm',916)
 else:
  line(dr,(60,1167),title,53,ink2,'brush','lm')
  line(dr,(969,1169),d['title'],32,chalk,'kai','rm',533)
  star(69,1282,16)
  line(dr,(114,1281),d['follow'],39,chalk,'kai','lm',854)
 # Sparse powder and pinholes on the strokes, without noisy dark pixels.
 a=np.array(im.crop((0,576,W,T)),dtype=np.float32)
 rng=np.random.default_rng(730+d['id'])
 m=(a[:,:,0]>84)
 a[m]*=rng.uniform(.792,1.091,(m.sum(),1)).astype(np.float32)
 im.paste(Image.fromarray(np.clip(a,0,255).astype('uint8')),(0,576))
def generate(d,file):
 im=Image.new('RGB',(W,T),'#f7f9f9')
 screen(im,d)
 blackboard(im,d)
 im.save(file,quality=88,subsampling=2,optimize=True)
def workbooks():
 rows=read()
 digest=hashlib.sha256(Path(__file__).read_bytes()+json.dumps(rows,ensure_ascii=False).encode()).hexdigest()
 stamp=build/'lesson.sha256'
 cached=stamp.exists() and stamp.read_text()==digest
 for r in rows:
  path=base/('study%03d.jpg'%r['id'])
  if not path.is_file() or not cached:generate(r,path)
 if not cached or not (base/'study-index.jpg').is_file():
  # A small contact sheet keeps the boards visible through corridor doors
  # while the room's full material is still decoding on low-memory phones.
  low=Image.new('RGB',(128*12,176*10))
  for r in rows:
   index=r['id']
   with Image.open(base/('study%03d.jpg'%index)) as im:
    im.draft('RGB',(128,176))
    low.paste(im.resize((128,176),Image.Resampling.LANCZOS),(128*(index%12),176*(index//12)))
  low.save(base/'study-index.jpg',quality=86,subsampling=2,optimize=True)
 stamp.write_text(digest)
 data=[{k:v for k,v in a.items() if k in ('id','building','floor','wing','bay','subject','title','given','prompt','left','right','follow')} for a in rows]
 (build/'lessons.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')))
 return rows
if __name__=='__main__':
 arr=workbooks()
 print(len(arr),'individual lessons',sum(x.stat().st_size for x in base.glob('study???.jpg'))/1e6,'MB')
