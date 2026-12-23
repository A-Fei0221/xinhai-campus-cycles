import fs from 'node:fs'
import path from 'node:path'
import {sections,studies} from './studies.mjs'
const standalone=process.argv.includes('--standalone')
const delivery=standalone&&process.argv.includes('--delivery')
const folder='build/site'
const dataURL=(file,type)=>'data:image/'+type+';base64,'+fs.readFileSync(file).toString('base64')
const views=studies.map(({id,section,name,note},i)=>{
 const src='album/'+id+'.webp'
 const file=path.join(folder,src)
 if(!fs.existsSync(file))throw Error('Missing '+file+'. Run node test/studies.mjs first.')
 return {id,section,name,note,no:String(i+1).padStart(2,'0'),src:standalone?dataURL(file,'webp'):src}
})
const info={views,sections,standalone,delivery,tour:delivery?'新海高中·三维漫游.html':standalone?'test.html':'index.html'}
const html=fs.readFileSync('web/album.html','utf8')
 .replace('/*crest*/',()=>dataURL('assets/xinhai-emblem.jpg','jpeg'))
 .replace('/*dataset*/',()=>JSON.stringify(info).replaceAll('<','\\u003c'))
 .replaceAll('TOUR_PATH',info.tour)
 .replaceAll('MODEL_PATH',delivery?'新海高中·校园模型.glb':standalone?'xinhai.glb':'model.html')
 .replace('/*cover*/',()=>standalone?'':'src="album/evening.webp"')
const target=standalone?'build/新海高中·模型图册.html':path.join(folder,'details.html')
fs.writeFileSync(target,html)
console.log('Saved',target,views.length,'views',(Buffer.byteLength(html)/1e6).toFixed(2),'MB')
