// Continuous eye-level dolly. All segments, including stair turns and door
// thresholds, are traversed in 3D with no cut or teleport.
import {surface,clamp,height,look,lens,labelAt} from './lessonwalk.mjs'
const points=[],H=3.58,L=7.684,M=.49
const mix=(a,b,t)=>a+(b-a)*t
const blend=(a,b,t)=>a.map((x,i)=>mix(x,b[i],t))
const range=(x,y)=>Math.hypot(...x.slice(0,3).map((v,i)=>v-y[i]))
const ease=t=>{t=clamp(t);return t*t*(3-2*t)}
const way=(x,d,z,s,r=.251,label='')=>points.push([x,d,z,s,r,label])
const stair=(u,v,z,s=1.39,r=.24,label='')=>way(-75.48-u,336.25-v,z,s,r,label)
way(-57.75,319.098,L,.08,0,'教室后排')
way(-59.07,319.098,L,1.083)
way(-61.92,319.098,L,1.413)
way(-64.06,319.098,L+.172,.844,.512,'讲台')
way(-64.079,321.415,L+.173,1.226)
way(-64.088,322.442,L,.777,.408)
way(-65.065,322.87,L,.965,.367)
way(-65.082,324.876,L,1.102,.717,'走廊')
way(-68.342,324.997,L,2.17)
way(-73.459,324.997,L,2.516)
stair(.754,11.16,L,1.48,1.28,'楼梯口')
stair(.754,8.34,L,1.71)
for(const [k,a,b] of [[0,L,H],[1,H,M]]){
 const m=.5*(a+b)
 stair(.754,4.015,m,1.634,.153)
 stair(.754,2.741,m,1.124,.871)
 stair(2.464,2.741,m,1.099,.878,k?'半层转角':'折返楼梯')
 stair(2.464,4.004,m,1.638,.115)
 stair(2.464,8.278,b,1.612,.119)
 if(!k){
  stair(2.464,9.866,b,1.091,.846)
  stair(.754,9.866,b,1.068,.845,'一层平台')
  stair(.754,8.273,b,1.585,.112)
 }
}
stair(2.456,9.326,M,.983,.684)
stair(4.181,9.326,M,1.064,.948,'架空层')
stair(4.317,6.075,M,2.34)
stair(4.255,.011,M,1.398,1.643,'玻璃门厅')
stair(1.016,0,M,1.951)
stair(-2.421,0,M,1.777)
way(-71.437,336.246,M,1.21,.896,'门厅影壁')
way(-71.392,337.863,M,1.522,.145)
way(-71.384,338.531,M,1.528,.159)
way(-71.363,340.11,.482,1.499,.193)
way(-71.353,340.612,.171,1.416,.122,'凌云楼内院')
way(-71.316,341.916,.166,1.256,.862)
way(-68.035,341.807,.166,2.561)
way(-62.231,341.673,.166,3.885)
way(-46.336,341.394,.166,3.996)
way(-33.118,341.538,.166,3.682,.3,'院底通道')
way(-24.174,341.445,.151,3.251,.276,'校友桥下')
way(1.721,341.164,.151,4.026)
way(23.451,341.558,.151,3.6)
way(31.083,341.597,.166,3.387,.3,'修远楼内院')
way(41.743,341.597,.166,3.885)
way(56.203,341.556,.166,4.203)
way(67.706,341.498,.166,3.678)
way(73.192,341.575,.166,1.819,2.47,'院角')
way(73.213,346.69,.237,2.709,.462,'侧门通道')
way(73.214,355.314,.239,3.069)
way(73.146,361.637,.145,.813,2.41,'教学楼外')
way(77.838,362.576,.132,.058)
const knots=[],markers=[]
function add(a,label){
 const h=a.slice(0,4),last=knots.at(-1)
 if(last&&range(last,h)<.00001)return
 const t=last?last.t+range(h,last)*2/(last[3]+h[3]):0
 h.t=t;knots.push(h)
 if(label)markers.push({name:label,start:t})
}
add(points[0],points[0][5])
for(let i=1;i+1<points.length;i++){
 const a=points[i-1],b=points[i],c=points[i+1]
 const r=Math.min(b[4],.486*range(a,b),.486*range(c,b))
 const x=blend(b.slice(0,4),a,r/range(a,b))
 const y=blend(b.slice(0,4),c,r/range(c,b))
 x[3]=b[3];y[3]=b[3]
 for(let k=0;k<=24;k++){
  const t=k/24
  add(blend(blend(x,b,t),blend(b.slice(0,4),y,t),t),k===12?b[5]:'')
 }
}
add(points.at(-1))
const end=knots.at(-1).t
function get(t){
 let l=1,r=knots.length-1
 while(l<r){let k=(l+r)>>1;if(knots[k].t<t)l=k+1;else r=k}
 const a=knots[l-1],b=knots[l],k=clamp((t-a.t)/(b.t-a.t))
 const v=k*(a[3]+.5*k*(b[3]-a[3]))*2/(a[3]+b[3])
 const p=blend(a,b,v);p[3]=mix(a[3],b[3],k)
 return p
}
export const routeTime=115.5,walkMarks=markers.map((q,i)=>({...q,index:i,start:q.start*routeTime/end,end:(markers[i+1]?.start??end)*routeTime/end}))
const smooth=(t,f=.22)=>{
 const a=get(t-f),b=get(t),c=get(t+f)
 return b.map((x,i)=>a[i]*.22+x*.56+c[i]*.22)
}
export function guided(t){
 const second=t;t=Math.min(end-.012,t*end/routeTime)
 const p=smooth(t,.144)
 const a=smooth(t-.22),b=smooth(t+.485)
 const sp=p[3],dir=Math.atan2(b[0]-a[0],b[1]-a[1]),len=Math.hypot(b[0]-a[0],b[1]-a[1])
 const slope=(get(t+.64)[2]-get(t-.33)[2])/Math.max(len*1.3,.54)
 const walking=ease(sp/1.042),out=ease((t-routeTime+3.1)/3.1)
 const section=walkMarks.find(c=>c.end>second)||walkMarks.at(-1)
 // A restrained amount of shoulder motion; the gaze leads turns.
 let yaw=dir+(1-ease(t/4))*.02
 // Average the leading tangent on a circular domain. Narrow landings can
 // reverse walking direction in just a few metres.
 let offset=0,weight=0
 for(let i=-11;i<=11;i++){
  const u=t+i*.074
  if(u<=.21||u>end-.51)continue
  let l=get(u-.261),h=get(u+.534)
  let diff=Math.atan2(h[0]-l[0],h[1]-l[1])-dir
  let w=Math.exp(-.0164*i*i)
  offset+=w*Math.atan2(Math.sin(diff),Math.cos(diff));weight+=w
 }
 if(t>1.55&&t<end-1.387)yaw+=offset/(weight||1)

 let pitch=-.047+Math.atan(slope)*.662
 const room=ease((t-3.05)*.5)
 const yard=ease((p[0]+70)/7)*ease((70-p[0])/8)*(p[1]>336?1:0)
 const open=yard*ease((Math.abs(p[0])-25)/8)
 yaw+=open*.143+.029*yard*Math.cos(.61*t)
 pitch+=.124*open-.041*yard
 if(section.index===0)pitch=mix(-.038,pitch,room)
 pitch+=.008*Math.sin(t*.836)*walking
 yaw+=.0071*Math.sin(t*1.892+.81)
 let f=55.1+7.91*room+3.333*ease((sp-2)/2)
 const eye={p:p.slice(0,3),yaw,pitch,f}
 eye.p[2]+=.012*Math.sin(t*10.67)*walking
 const frame=lens(eye)
 return {eye,...frame,r:.0027*Math.sin(4.161*t)*walking,section}
}
export function walkParams(t,light=0){
 const {p,o,f,r}=guided(t);return [p,o,f,light,t,r,-1,1]
}
