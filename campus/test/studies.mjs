// Export the static views from the same scene and uniforms as the live tour.
// Run after restoring the model. No phone screenshots or source photos needed.
import {studies} from '../web/studies.mjs'
import core from './shots.cjs'
import {spawnSync} from 'node:child_process'
import {mkdirSync,readFileSync,writeFileSync,existsSync} from 'node:fs'
import path from 'node:path'

const args=process.argv.slice(2)
const from=args.find(a=>a.startsWith('--from='))?.slice(7)
const source=from||'build/views'
const dir='build/site/album'
mkdirSync(source,{recursive:true})
mkdirSync(dir,{recursive:true})
const input=s=>path.join(source,from?'新海高中·'+s.name+'.jpg':s.id+'.jpg')
const stale=studies.filter(s=>!existsSync(input(s))||(!from&&args.includes('--refresh')))
if(stale.length&&from)throw Error('没有找到 '+input(stale[0]))

if(stale.length)await core(async page=>{
 for(const s of stale) {
  const bytes=await page.evaluate(async s=>{
   const undo=s.yaw==null?null:presentKit(app.model.people,s.yaw,s.eye[1]<88.61)
   try{
    if(s.room!=null)await app.model.book.touch(s.room)
    render(s.eye,s.aim,s.fov,s.light,s.time,s.roll,s.shot)
    return document.querySelector('canvas').toDataURL('image/jpeg',.972).split(',')[1]
   }finally{undo?.()}
  },s)
  writeFileSync(input(s),Buffer.from(bytes,'base64'))
  console.log('Rendered',s.id,s.name)
 }
},{width:2560,height:1440,near:3072,taps:16,samples:4})

let total=0
for(const s of studies){
 const dest=path.join(dir,s.id+'.webp')
 const r=spawnSync(process.env.FFMPEG_PATH||'ffmpeg',
  ['-v','error','-y','-threads','1','-i',input(s),'-vf','scale=1344:-2:flags=lanczos,format=yuv420p',
   '-frames:v','1','-threads','1','-c:v','libwebp','-q:v','83','-compression_level','5',dest])
 if(r.status!==0)throw r.error||Error(String(r.stderr))
 total+=readFileSync(dest).length
}
console.log(studies.length,'views',Number((total/1e6).toFixed(2)),'MB')
