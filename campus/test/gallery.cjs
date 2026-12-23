const {chromium}=require('playwright-core'),assert=require('node:assert/strict'),path=require('node:path')
const {pathToFileURL,fileURLToPath}=require('node:url'),fs=require('node:fs')
const src=process.argv[2]||'build/site/details.html'
const route=/^https?:/.test(src)?src:pathToFileURL(path.resolve(src)).href
;(async()=>{
 const b=await chromium.launch({executablePath:process.env.EDGE_PATH||'/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',headless:true})
 const ok=[]
 try{
  const p=await b.newPage({viewport:{width:1440,height:960}})
  const errors=[]
  p.on('pageerror',e=>errors.push(e.message))
  p.on('response',r=>{if(r.status()>=400)errors.push(r.status()+' '+r.url().slice(0,90))})
  p.on('requestfailed',r=>{if(r.failure().errorText!=='net::ERR_ABORTED')errors.push('request '+r.url().slice(0,100))})
  p.setDefaultTimeout(25000)
  const click=id=>p.locator(id).click()
  const key=k=>p.keyboard.press(k)
  const take=async id=>{
   await p.evaluate(async()=>{await document.fonts.ready;await Promise.all([...document.images].filter(img=>img.currentSrc&&img.complete).map(img=>img.decode()))})
   await p.screenshot({path:'test/gallery-'+id+'.jpg',quality:92})
  }
  await p.goto(route,{waitUntil:'load',timeout:100000})
  await p.waitForSelector('[data-id="uniform"]')
  await p.evaluate(()=>document.querySelector('[data-id="uniform"] img').decode())
  await take('desktop')
  assert.equal(await p.locator('.plate').count(),12)
  await click('[data-id="inscription"]');await p.evaluate(()=>document.getElementById('full').decode())
  await take('zoom');await key('ArrowRight')
  assert.equal(await p.innerText('#photoTitle'),'南门右侧闸机')
  await key('Escape')
  await click('[data-group="all"]')
  assert.equal(await p.locator('.plate').count(),76)
  const paths=await p.evaluate(async()=>{
   const plates=[...document.querySelectorAll('.plate img')]
   for(const e of plates)e.loading='eager'
   const errors=[]
   await Promise.all(plates.map(async e=>{try{await e.decode();if(e.naturalWidth!==1344||e.naturalHeight!==756)errors.push(e.alt)}catch{errors.push(e.alt)}}))
   const links=[]
   document.querySelector('.plate').click()
   for(let i=0;i<plates.length;i++){
    const e=document.getElementById('full')
    await e.decode()
    if(!e.naturalWidth||e.alt!==plates[i].alt)errors.push(e.alt)
    links.push([document.getElementById('open3d').href,document.getElementById('large').href])
    document.getElementById('next').click()
   }
   document.getElementById('close').click()
   return {links,errors}
  })
  assert.deepEqual(paths.errors,[])
  assert.equal(new Set(paths.links.map(([url])=>url)).size,76)
  for(const [url,large] of paths.links){
   assert(url.includes('#view-'))
   if(route.startsWith('file:')){
    assert(fs.existsSync(fileURLToPath(url)),url)
    assert(fs.existsSync(fileURLToPath(large)),large)
   }
  }
  ok.push(paths.links.length)
  await click('[data-group="picked"]')
  for(const [width,height] of [[390,844],[844,390],[320,658],[1024,760]]){
   await p.setViewportSize({width,height})
   await p.evaluate(()=>window.scrollTo(0,0))
   await take(width)
   assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth),width)
   await click('[data-id="uniform"]');await take('zoom'+width)
   assert(await p.isVisible('#open3d'))
   assert(await p.evaluate(()=>['open3d','close','prev','next','full'].every(id=>{const r=document.getElementById(id).getBoundingClientRect();return r.width>0&&r.left>=0&&r.right<=innerWidth+.2&&r.bottom<=innerHeight+.2})))
   await click('#close')
  }
  await p.goto(route+'#inscription')
  await p.waitForSelector('#lightbox[open]')
  assert.equal(await p.innerText('#photoTitle'),'同道鼎新')
  assert((await p.locator('#open3d').getAttribute('href')).includes('#view-inscription'))
  assert.deepEqual(errors,[])
  console.log('Gallery tested',route,ok[0],'images, deep links, dialog, layout')
 }finally{await b.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
