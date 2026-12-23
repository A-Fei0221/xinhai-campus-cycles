import {readFileSync} from 'node:fs'
import {onRoute} from '../web/life.js'
import {at,chapters} from '../web/timeline.mjs'
const data=readFileSync('build/xinhai.glb')
const h=JSON.parse(data.subarray(20,20+data.readUInt32LE(12)))
const actors=h.nodes.filter(n=>n.extras?.motion)
for (let s of chapters){
 let m=1000,report
 for(let step=0;step<=s.duration*30-1;step++){
  const t=s.start+step/30
  const {p,o}=at(t)
  for(const i in actors){
   const n=actors[i],[x,d]=onRoute(n.extras.motion,t),y=n.translation[1]
   const fwd=(x-p[0])*(o[0]-p[0])+(d-p[1])*(o[1]-p[1])
   if(fwd<0)continue
   const dist=Math.hypot(x-p[0],d-p[1],y+1.45-p[2])
   if(dist<m) {m=dist;report=[t.toFixed(2),i,n.name,x.toFixed(1),d.toFixed(1)]}
  }
 }
 if(m<15)console.log(s.index+1,s.name,m.toFixed(1),report)
}
