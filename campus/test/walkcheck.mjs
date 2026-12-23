import {guided,routeTime,walkMarks} from '../web/bell.mjs'
import {surface,spot,blocks,spaces,walkStep} from '../web/lessonwalk.mjs'
import {onRoute} from '../web/life.js'
import fs from 'node:fs'
const data=fs.readFileSync('build/xinhai.glb')
const h=JSON.parse(data.subarray(20,20+data.readUInt32LE(12)))
const actors=h.nodes.filter(n=>n.extras?.motion)
const fps=30,count=Math.round(routeTime*fps)
const keys=[],err=[]
let max=0,q=0,peak='',actorD=Infinity,actorT,prev,obs=0,minGround=1
for(let j=0;j<count;j++){
 const t=j/fps,r=guided(t),p=r.eye.p
 let z=surface(...p)
 if(z===null||Math.abs(z-p[2])>.223){obs++;if(err.length<4)err.push([j,...p,z])}
 if(prev){
  const yaw=Math.abs(Math.atan2(Math.sin(r.eye.yaw-prev.eye.yaw),Math.cos(r.eye.yaw-prev.eye.yaw)))*fps*180/Math.PI
  if(max<yaw){max=yaw;peak=t}
  q=Math.max(q,Math.abs(r.eye.pitch-prev.eye.pitch)*fps*180/Math.PI)
 }
 prev=r
 for(const n of actors){
  const [x,d]=onRoute(n.extras.motion,t)
  const dist=Math.hypot(x-p[0],d-p[1],n.translation[1]-p[2])
  if(dist<actorD){actorD=dist;actorT=[t,x,d]}
 }
 keys.push({frame:j+1,p:r.p,o:r.o,f:r.f,r:r.r})
}
console.log({maxYaw:max,peak,maxPitch:q,actorD,actorT,mismatched:obs,err})
if(obs)throw Error("Walk is off the surface")
for(const i in blocks)for(let k=1;k<=4;k++)for(let id=0;id<spaces.length;id++){
 const [p]=spot(+i,k,id)
 const z=surface(...p)
 if(z===null||Math.abs(z-p[2])>.23)throw Error(['Inaccessible',i,k,spaces[id],p,z].join(' '))
}
const marks=walkMarks.map(k=>({frame:Math.round(k.start*fps)+1,name:k.name,light:0}))
fs.writeFileSync('build/bell.json',JSON.stringify({fps,count,marks,keys}))
