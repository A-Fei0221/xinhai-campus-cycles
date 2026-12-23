const {chromium}=require('playwright-core');
const esbuild=require('esbuild');
const fs=require('fs');
const http=require('node:http'),path=require('path');
function serve(){
 const types={'.html':'text/html; charset=UTF-8','.glb':'model/gltf-binary','.js':'application/javascript','.jpg':'image/jpeg','.png':'image/png','.json':'application/json','.mp3':'audio/mpeg'};
 const server=http.createServer((req,res)=>{
  const f=decodeURIComponent(new URL(req.url,'http://127.0.0.1').pathname).slice(1);
  if(/[\\]/.test(f)||f.includes('..')||!(/^(build|assets)\//.test(f)||f==='index.html')||!fs.existsSync(f)||!fs.statSync(f).isFile()){
   res.writeHead(404);res.end();return
  }
  res.writeHead(200,{'content-type':types[path.extname(f)]||'application/octet-stream','content-length':fs.statSync(f).size});
  fs.createReadStream(f).pipe(res);
 });
 return new Promise((ok,no)=>{server.once('error',no);server.listen(0,'127.0.0.1',()=>ok(server))})
}
const core=async(callback,{width=1440,height=810,far=4096,near=2048,taps=12,samples=4,post=1,page='index.html'}={})=>{
 esbuild.buildSync({entryPoints:['web/test.js'],bundle:true,outfile:'build/test.js'});
 const b=await chromium.launch({executablePath:process.env.EDGE_PATH||'/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',headless:true,args:['--enable-webgl','--ignore-gpu-blocklist','--use-angle=metal','--enable-gpu','--disable-background-timer-throttling']});
 const server=await serve();
 try{
  const p=await b.newPage({viewport:{width,height}});
  p.on('pageerror',e=>console.log('ERROR',e.message,e.stack));p.on('console',msg=>{if(msg.type()!='log')console.log(msg.text().slice(0,4500))});
  const base=page.startsWith('file:')?page:'http://127.0.0.1:'+server.address().port+'/'+page;
  p.on('crash',()=>console.log('Browser renderer failed'));
  p.on('requestfailed',req=>console.log('failed',req.url().slice(0,170),req.failure()?.errorText));
  await p.goto(base+'?w='+width+'&h='+height+'&far='+far+'&near='+near+'&taps='+taps+'&samples='+samples+'&post='+post,{waitUntil:'load',timeout:100000});
  console.log('init',await p.evaluate(()=>window.ready));await callback(p)
 }finally{server.close();await b.close()}
};
module.exports=core;
if(require.main===module){
let shots=[['north',[0,48,8.4],[0,161,11.15],36],['gate',[3,-29,4],[0,6,5.43],39],['mon',[5.1,88,3.6],[0,110,5.78],34],['front',[22.5,74,7.81],[0,159,10.11],46],['wall',[-51,114,8.9],[-12,157,12.55],48,1],['fromair',[-68,13,100],[0,114,2],49],['back',[34,255,17],[2,173,10],43]]
if(process.argv[2])shots=JSON.parse(process.argv[2]);
core(async p=>{for(const [name,...args]of shots){
 let r=await p.evaluate(args=>[window.render(...args),document.querySelector('canvas').toDataURL('image/jpeg',.965).split(',')[1]],args);
 fs.writeFileSync('test/'+name+'.jpg',Buffer.from(r[1],'base64'));console.log(name,r[0])
} },JSON.parse(process.argv[3]||'{}')).catch(e=>{console.error(e);process.exitCode=1})
}
