// Re-create the self-contained Three.js + glTF assets from the exact Pages
// build in this checkout. Parse the wrappers as data, never execute them.
import fs from 'node:fs'
import path from 'node:path'
import {gunzipSync} from 'node:zlib'
import {createHash} from 'node:crypto'
import assert from 'node:assert/strict'
const src=process.argv[2]||'../docs'
const read=s=>fs.readFileSync(path.join(src,s))
const hash=b=>createHash('sha256').update(b).digest('hex')
const verified=url=>{
 const [name,short]=url.split('?v=')
 assert.match(name,/^[a-z0-9-]+\.(mp3|js)$/)
 const buf=read(name)
 assert.equal(hash(buf).slice(0,12),short,name+' has changed')
 return buf
}
const {files,model}=JSON.parse(read('campus.json'))
const parts=files.map(([url],i)=>{
 const s=verified(url).toString().trimEnd(),prefix='window.xhParts['+i+']='
 assert.ok(s.startsWith(prefix)&&s.endsWith(';'))
 return JSON.parse(s.slice(prefix.length,-1))
})
const join=k=>parts.filter((_,i)=>files[i][1]===k).join('')
const glb=gunzipSync(Buffer.from(join('scene'),'base64'))
assert.equal(hash(glb),model)
const meta=JSON.parse(join('tour'))
for(const dir of ['assets','build','test'])fs.mkdirSync(dir,{recursive:true})
fs.writeFileSync('build/xinhai.glb',glb)
if(fs.existsSync(path.join(src,'model.html'))){
 const image=read('model.html').toString().match(/url\('data:image\/jpeg;base64,([a-zA-Z0-9+/=]+)'\)/)
 if(image)fs.writeFileSync('build/overview.jpg',Buffer.from(image[1],'base64'))
}
const {plan,thumbs,curriculum}=meta
fs.writeFileSync('build/thumbs.json',JSON.stringify({plan,thumbs}))
if(curriculum)fs.writeFileSync('build/lessons.json',JSON.stringify(curriculum))
for(const key of ['score.mp3','walk-score.mp3'])fs.writeFileSync('assets/'+key,verified(meta.audio[key]))
for(const key of ['sky0.jpg','sky1.jpg','sky2.jpg','study-index.jpg','xinhai-emblem.jpg'])fs.writeFileSync('assets/'+key,Buffer.from(meta[key],'base64'))
const end=20+glb.readUInt32LE(12),head=JSON.parse(glb.subarray(20,end))
for(const image of head.images){
 assert.match(image.name,/^[a-zA-Z0-9_-]+\.(jpg|png)$/)
 const {byteOffset=0,byteLength}=head.bufferViews[image.bufferView]
 const i=end+8+byteOffset
 fs.writeFileSync('assets/'+image.name,glb.subarray(i,i+byteLength))
}
console.log('Checked GLB',model,head.images.length,'textures,',thumbs.length,'cameras')
