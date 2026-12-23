const {chromium}=require('playwright-core')
const fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url')
const hash=x=>require('node:crypto').createHash('sha256').update(x).digest('hex')
const assert=require('node:assert/strict')
async function check(){
 const b=await chromium.launch({executablePath:process.env.EDGE_PATH||'/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',headless:true})
 try{
  const url=process.argv[2]||'../xinhai-campus-cycles/docs/model.html'
  const p=await b.newPage({viewport:{width:1230,height:825},acceptDownloads:true})
  p.on('pageerror',e=>console.log(e.message))
  await p.goto(/^https?:/.test(url)?url:pathToFileURL(path.resolve(url)).href)
  await p.screenshot({path:'test/model.jpg',quality:92})
  await p.click('#pack')
  await p.waitForFunction(()=>!document.querySelector('#save').hidden||!document.querySelector('#pack').disabled,null,{timeout:160000})
  console.log(await p.innerText('#state'))
  assert(await p.isVisible('#save'))
  const [file]=await Promise.all([p.waitForEvent('download'),p.click('#save')])
  const saved=hash(fs.readFileSync(await file.path()))
  const expected=hash(fs.readFileSync('build/xinhai.glb'))
  assert.equal(saved,expected)
  await file.delete()
  console.log('Identical GLB',saved)
 }finally{await b.close()}
}
check().catch(e=>{console.error(e);process.exitCode=1})
