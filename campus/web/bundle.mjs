import {build} from 'esbuild'
import fs from 'node:fs'
import zlib from 'node:zlib'
const preview=process.argv[2]==='preview';
const entry=preview?'preview':'tour'
const result=await build({entryPoints:['web/'+entry+'.js'],bundle:true,minify:true,format:'iife',write:false,target:'es2021',legalComments:'inline'})
const js=result.outputFiles[0].text.replaceAll('</script','<\\/script');
const template=fs.readFileSync('web/'+entry+'.html','utf8').replace('/*inside*/',fs.readFileSync('web/hall.css','utf8')).replace('<!--hall-->',fs.readFileSync('web/hall.html','utf8'));
const assets=preview?{}:JSON.parse(fs.readFileSync('build/thumbs.json','utf8'));
if(!preview&&fs.existsSync('build/lessons.json'))assets.curriculum=JSON.parse(fs.readFileSync('build/lessons.json','utf8'))
for(const asset of ['xinhai.glb','sky0.jpg','sky1.jpg','sky2.jpg','study-index.jpg',...(!preview?['xinhai-emblem.jpg']:[]),...(!preview&&fs.existsSync('assets/score.mp3')?['score.mp3','walk-score.mp3']:[])]){
 let d=fs.readFileSync((asset.endsWith('.glb')?'build/':'assets/')+asset)
 if(asset.endsWith('.glb'))d=zlib.gzipSync(d,{level:6})
 assets[asset]=d.toString('base64');
}
const license=fs.readFileSync('node_modules/three/LICENSE','utf8');
const str=template.replace('<!--app-->',()=>'<!--\n'+license+'\n-->\n<script>window.CAMPUS_DATA='+JSON.stringify(assets)+';<\/script><script>'+js+'<\/script>');
const file=process.argv[3]||'../outputs/新海高中·三维漫游.html';
fs.writeFileSync(file,str);
console.log(file,(Buffer.byteLength(str)/1e6).toFixed(2),'MB')
