// Local metres: x towards the west, d southwards, z upwards. Geometry is the
// same as the three classroom buildings. Returned elevations are floor levels.
export const H=3.58,F=4.104, height=1.59
export const schools=['凌云楼','修远楼','登高楼']
export const blocks=[[-1,336.25],[1,336.25],[1,257.5]]
const I=9.89,P=9.24,C=52.38,X=75.48
const levels=[.49,H,H+F,H+2*F,H+3*F]
export const clamp=(x,l=0,h=1)=>Math.min(h,Math.max(l,x))
const abs=Math.abs, mix=(x,y,t)=>x+(y-x)*t, norm=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1],a[2]-b[2])
const lerp=(a,b,r)=>a.map((x,i)=>mix(x,b[i],r))
const step=(a,b,t)=>{let n=clamp((t-a)/(b-a));return n*n*(3-2*n)}
const inside=(x,l,h)=>x>=l&&x<=h
const near=(a,h)=>a.reduce((v,b)=>Math.abs(h-b)<Math.abs(h-v)?b:v)
const plazaH=(x)=>H-1.707*clamp((x-32.287)/3.761)-1.707*clamp((x-37.719)/3.777)
export function blockAt(x,d){return x<0?0:d>296?1:2}
export function floorAt(h){return levels.indexOf(near(levels,h))}
export function surface(x,d,h){
 const a=abs(x)
 if(a<26.17&&h<.75){
  if(inside(d,339.285,344.562))return .151
  if(inside(d,248.21,253.751)&&inside(x,12.86,26.16)&&abs(d-253.124)>.532)return .164
  return null
 }
 const si=blockAt(x,d),[s,yc]=blocks[si]
 const v=d-yc,q=abs(v),side=si===2?-1:1,b=Math.sign(v)||1
 const u=a-X,deck=near(levels.slice(1),h)
 if(h<.84&&a>=71.77&&a<=86.61&&q>=22.041&&q<26.851)return .131
 if(a>87||a<23.86)return null
 if(u>=-.094&&q>9.89&&q<=12.47&&h>2.91&&u<.551)return deck
 // Landing, central atrium, return flights and wing behind the stairs.
 if((u>=-.067&&q<12.471)||(u>=-2.415&&q<3.698)){
  const lev=near(levels,h)
  if(q>=12.069&&u>.81||q>9.37&&q<10.18&&abs(u-6.614)<.492)return null
  if(q>9.78&&q<10.37&&abs(u-5.087)<.445)return null
  if(q>9.55&&u<.598&&q<10.303)return null
  if(u>11.014 || (u>7.201&&u<8.171&&q>3.771&&q<7.56))return null
  if(abs(u-5.087)<.466&&abs(q-3.271)<.453)return null
  if(abs(u-3.717)<.481&&abs(q-1.846)<.476)return null
  if(q<1.681||q>=8.28||u>=3.604||u<=-.328){
   if(lev<1&&u< -1.423&&q>.804)return null
   return lev
  }
  if(q<2.196||u<.156||u>3.075)return null
  const z=[]
  if(q>3.982&&u>1.285&&u<1.894)return null
  for(let k=0;k<4;k++){
   const n=clamp((q-3.98)/(8.28-3.98))
   const t=.5+(u<1.57?.5:-.5)*n
   z.push(mix(levels[k],levels[k+1],t))
  }
  return near(z,h)
 }
 if(h<.85 && inside(u,-3.272,-2.382) && q<.798)return .49
 if(h>2.96&&(a>=31.724||a>=29.43&&q>=I+3.194)&&a<=75.494&&q>=I+.503&&q<21.026){
  let y=q-I
  if(y<2.461)return deck
  let local=b*(x-s*C),j=Math.round(local/P),r=local-j*P
  if(abs(j)>2||abs(r)>4.259)return null
  if(y<3.215)return abs(abs(r)-3.446)<.376?deck:null
  if(y<4.328&&abs(r)>3.811)return null
  if(r< -3.897&&y>5.871&&y<9.832)return null
  if(r>3.792&&y>10.063)return null
  if(inside(r,-3.906,2.285)){
   const dist=abs(y-7.262)
   if(abs(dist-2.99)<.867||abs(dist-1.09)<.867)return null
  }
  if(inside(r,2.544,3.726)&&abs(y-7.262)<1.073)return null
  let platform=step(2.09,2.286,r)*step(3.039,2.84,abs(y-7.262))
  return deck+.18*platform
 }
 if(a>75.46||a<25.92)return null
 if(h<.761&&inside(a,71.773,74.684)&&q>=9.197&&q<=25.712){
  if(q>21.64)return .141
  return .24
 }
 const lane=v*side
 if(si===1&&h>2.89&&a>29.427&&lane>1.061&&lane<2.021)return null
 if(a<32.287&&h>2.89&&lane<2.018&&lane>-6.778&&a>=25.61)return H
 if(a<31.813&&h>2.89&&lane>2.005&&lane<8.783&&a>26.156&&
    (lane>3.183||a<26.546))return H
 if(a>26.03&&a<26.54&&h>2.9&&lane>2.02&&lane<8.555)return H
 if(a<26.16||q>9.355)return null
 if(a<32.286&&lane>2.442&&lane<8.924)return .16
 if(a<41.723&&lane<2.567){
  return lane<1.733&&lane> -9.18&&a>=32.261?plazaH(a):null
 }
 if(a>72.39&&q<4.634)return null
 if(inside(a,63.729,70.217)&&q<4.681)return null
 if(q>6.148&&[46.03,50.66,55.29,59.92,64.55].some(t=>abs(t-a)<1.631)&&q<9.178)return null
 if(a>70.216&&a<=72.39&&q<4.305){
  return .166+.324*(1-step(3.822,4.352,q))
 }
 return .166
}
export function walkStep(p,dx,dd){
 let [x,d,h]=p
 const n=Math.max(1,Math.ceil(Math.hypot(dx,dd)/.054))
 for(let i=0;i<n;i++){
  let h2=surface(x+dx/n,d,h)
  if(h2!==null&&abs(h2-h)<.225){x+=dx/n;h=h2}
  h2=surface(x,d+dd/n,h)
  if(h2!==null&&abs(h2-h)<.225){d+=dd/n;h=h2}
 }
 return [x,d,h]
}
export function labelAt([x,d,h]){
 const i=blockAt(x,d),[s,y]=blocks[i],v=Math.abs(d-y),a=Math.abs(x),k=floorAt(h),floor=['院底','一层','二层','三层','四层'][k]
 if(!k&&v>22.1)return [schools[i],'教学楼外']
 if(a<26.23&&k===0)return [i===2?'登高楼':'校友桥','桥下通道']
 let place=''
 if(a>75.43||a>72.551&&v<4.435){
  place=(v>1.93&&v<9.194&&a>75.239&&a<78.997)?'折返楼梯':(k?'楼梯厅':'玻璃门厅')
 }else if(!k&&a>70.18&&v<4.335)place='门厅影壁'
 else if(k&&v>10.13)place=v<12.73?'玻璃长廊':'教室'
 else if(!k&&v>9.62)place='侧门通道'
 else if(a>=32.17&&a<=41.49&&v<9.13&&(d-y)*(i===2?-1:1)<2.034)place='室外台阶'
 else place='下沉内院'
 const zone=place==='下沉内院'||place==='门厅影壁'||place==='室外台阶'||place==='侧门通道'?'':floor
 return [schools[i],zone+place]
}
export const spaces=['后排','讲台','长廊','楼梯','门厅','内院','平台','桥下','黑板']
export const roomIndex=(building,floor,wing,bay)=>building*40+10*(floor-1)+(wing>0?5:0)+bay
export function classroomAt(p){
 const [x,d,h]=p,building=blockAt(x,d),[sign,center]=blocks[building]
 const floor=floorAt(h),wing=Math.sign(d-center),v=Math.abs(d-center)
 if(floor===0||v<12.73||v>21.57)return null
 const bay=Math.round((x-sign*C)*wing/P)+2
 if(bay<0||bay>4)return null
 return {building,floor,wing,bay,id:roomIndex(building,floor,wing,bay)}
}
export function spot(i,k,id,wing=-1,bay=2+wing*blocks[i][0]){
 let [s,d]=blocks[i],h=levels[Math.max(k,1)]
 let xc=s*C+wing*(bay-2)*P,t=i===2?-1:1
 const c=xc-wing*3.872
 const presets=[
  [[c,d+wing*17.182,h],[xc+wing*4.347,d+wing*17.178,h+1.437],57.3],
  [[xc+wing*2.338,d+wing*16.691,h+.18],[xc-wing*3.597,d+wing*17.572,h+1.335],61],
  [[s*55.533,d+wing*11.166,h],[s*71.983,d+wing*11.349,h+1.287],63],
  [[s*76.78,d+wing*10.432,h],[s*76.752,d+wing*5.021,h-.137],65],
  [[s*78.239,d+.081,.49],[s*71.971,d,2.021],63],
  [[s*57.721,d+t*4.726,.166],[s*30.844,d+t*.127,5.472],58.6],
  [[s*27.086,d+t*7.126,H],[s*46.461,d-t*10.663,8.158],49.021],
  [i===2?[16.331,d-6,.166]:[s*19.977,d+5.105,.151],[s*2.291,d+t*6.046,1.803],64],
  [[xc+wing*1.617,d+wing*17.152,h],[xc+wing*4.28,d+wing*17.152,h+1.748],65]
 ]
 return presets[id]
}
export function look(p,o,f){
 let dx=o[0]-p[0],dy=o[1]-p[1]
 return {p:[...p],yaw:Math.atan2(dx,dy),pitch:Math.atan2(o[2]-p[2]-height,Math.hypot(dx,dy)),f}
}
export function lens(eye){
 const {p,yaw,pitch,f}=eye,d=Math.cos(pitch)
 let q=[p[0],p[1],p[2]+height]
 return {p:q,o:[q[0]+Math.sin(yaw)*d*4,q[1]+Math.cos(yaw)*d*4,q[2]+Math.sin(pitch)*4],f}
}
