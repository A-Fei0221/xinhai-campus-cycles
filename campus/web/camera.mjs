import {chapters,duration,at} from './timeline.mjs'
import fs from 'node:fs'
// Both sides of cuts are keyed one frame apart. The three-frame interval
// elsewhere keeps the motion accurate and the curves friendly to edit.
const fps=30,count=Math.round(duration*fps)
const marks=chapters.map(s=>({name:s.landmark,frame:1+Math.round(fps*s.start),light:s.light}))
const keys=[]
for(let i=0;i<count;i++){
 if(i%3!==0 && i!==count-1 && !marks.some(m=>m.frame===i+1||m.frame===i+2))continue
 const {p,o,f,r}=at(i/fps);keys.push({frame:i+1,p,o,f,r})
}
fs.mkdirSync('build',{recursive:true})
fs.writeFileSync('build/camera.json',JSON.stringify({fps,count,marks,keys}))
console.log(count,'frames',marks.length,'shots',keys.length,'camera keys')

import {onRoute} from './life.js'
if(fs.existsSync('build/xinhai.glb')){
 const buf=fs.readFileSync('build/xinhai.glb')
 const gltf=JSON.parse(buf.subarray(20,20+buf.readUInt32LE(12)))
 const actors={}
 for(const [i,node] of gltf.nodes.entries()){
  const m=node.extras?.motion;if(!m)continue
  const frames=actors[i]=[],tau=Math.PI*2
  let prev=0
  for(let j=0;j<=count+3;j+=4){
   const [x,y,r]=onRoute(m,j/fps)
   const rz=prev=r-Math.round((r-prev)/tau)*tau
   const f=[j+1,+x.toFixed(5),+y.toFixed(5),+rz.toFixed(6)]
   const a=frames.at(-2),b=frames.at(-1)
   if(a&&b&&f.slice(1).every((v,k)=>Math.abs(b[k+1]-a[k+1]-(b[0]-a[0])/(f[0]-a[0])*(v-a[k+1]))<.00005))frames.pop()
   frames.push(f)
  }
 }
 fs.writeFileSync('build/actors.json',JSON.stringify(actors))
 console.log(Object.keys(actors).length,'actor routes')
}
