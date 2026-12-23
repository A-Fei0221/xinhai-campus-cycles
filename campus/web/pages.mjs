// A static Pages build. Only the current scene loads on first visit.
// Chunks are smaller than the full scene, retry individually and work on file://.
import fs from 'node:fs'
import path from 'node:path'
import {createHash} from 'node:crypto'
import {build} from 'esbuild'
import {gzipSync} from 'node:zlib'
const out=path.resolve(process.argv[2]||'build/site')
fs.mkdirSync(out,{recursive:true})
const digest=b=>createHash('sha256').update(b).digest('hex')
const read=f=>fs.readFileSync(f,'utf8')
const data=JSON.parse(read('build/thumbs.json'))
if(fs.existsSync('build/lessons.json'))data.curriculum=JSON.parse(read('build/lessons.json'))
for(const a of ['sky0.jpg','sky1.jpg','sky2.jpg','study-index.jpg','xinhai-emblem.jpg'])data[a]=fs.readFileSync('assets/'+a).toString('base64')
data.audio={}
for(const a of ['score.mp3','walk-score.mp3']){
 const bytes=fs.readFileSync('assets/'+a)
 data.audio[a]=a+'?v='+digest(bytes).slice(0,12)
 fs.writeFileSync(path.join(out,a),bytes)
}
const script=(await build({entryPoints:['web/tour.js'],bundle:true,minify:true,format:'iife',write:false,target:'es2021',legalComments:'inline'})).outputFiles[0].text
const tmpl=read('web/tour.html').replace('/*inside*/',()=>read('web/hall.css')).replace('<!--hall-->',()=>read('web/hall.html'))
const manifest={files:[],model:digest(fs.readFileSync('build/xinhai.glb'))}
const put=(name,s)=>{
 const url=name+'.js?v='+digest(s).slice(0,12)
 fs.writeFileSync(path.join(out,name+'.js'),s)
 return url
}
manifest.app=put('tour','/*!\n'+read('node_modules/three/LICENSE')+'\n*/\n'+script)
const save=(s,name)=>{
 const size=2*1024*1024
 for(let i=0;i<s.length;i+=size){
  const idx=manifest.files.length, n=String(i/size).padStart(2,'0')
  const content='window.xhParts['+idx+']='+JSON.stringify(s.slice(i,i+size))+';\n'
  manifest.files.push([put('xh-'+name+n,content),name])
 }
}
save(JSON.stringify(data),'tour')
save(gzipSync(fs.readFileSync('build/xinhai.glb'),{level:8}).toString('base64'),'scene')
fs.writeFileSync(path.join(out,'campus.json'),JSON.stringify(manifest,null,1)+'\n')
const boot=read('web/start.js').replace('/*manifest*/',()=>JSON.stringify(manifest))
const html=tmpl.replace('<!--app-->',()=>'<script>'+boot+'</script>').replace('<button id="retry"', '<a style="display:block;color:#dfd4f8;font-size:13px;text-decoration:underline;text-underline-offset:4px;padding:14px 10px 4px" href="details.html">先看校园图册</a><a style="display:block;color:#dfd4f8;font-size:12px;text-underline-offset:4px;padding:8px" href="lite.html">打开轻量版</a><button id="retry"')
fs.writeFileSync(path.join(out,'index.html'),html)
console.log(out,manifest.files.length,'parts',manifest.model)
// Direct model download reuses the exact same scene bytes. No second GLB.
const size=fs.statSync('build/xinhai.glb').size
const modelHTML=read('web/model.html')
 .replace('/*splash*/',()=>fs.existsSync('build/overview.jpg')?'data:image/jpeg;base64,'+fs.readFileSync('build/overview.jpg').toString('base64'):data.thumbs[0])
 .replace('/*logo*/',()=>'data:image/jpeg;base64,'+data['xinhai-emblem.jpg'])
 .replace('/*manifest*/',()=>JSON.stringify(manifest))
 .replace('/*bytes*/',()=>String(size))
 .replace('/*MB*/',()=>(size/1e6).toFixed(1))
fs.writeFileSync(path.join(out,'model.html'),modelHTML)

// A fresh checkout already supplies stills for this exact GLB. They are kept
// separate from the initial WebGL payload, and can be regenerated with npm run album.
const albumSource=path.resolve('../docs')
const released=path.join(albumSource,'campus.json')
if(albumSource!==out&&fs.existsSync(released)&&JSON.parse(read(released)).model===manifest.model){
 for(const f of ['album','details.html']){
  const from=path.join(albumSource,f)
  if(fs.existsSync(from))fs.cpSync(from,path.join(out,f),{recursive:true,force:false})
 }
}
