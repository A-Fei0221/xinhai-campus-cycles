const core=require('./shots.cjs')
const fs=require('node:fs')
core(async p=>{
 const {chapters,params}=await import('../web/timeline.mjs')
 const thumbs=[]
 for(let s of chapters){
  const args=params(s.start+s.duration*.462)
  const jpeg=await p.evaluate(a=>{
   render(...a)
   const c=document.createElement('canvas');c.width=320;c.height=180
   const ctx=c.getContext('2d');ctx.imageSmoothingQuality='high';ctx.drawImage(app.r.domElement,0,0,320,180)
   return c.toDataURL('image/jpeg',.822)
  },args)
  thumbs.push(jpeg)
 }
 const hi=await p.evaluate(a=>{
  app.resize(1648,927)
  render(...a)
  return app.r.domElement.toDataURL('image/jpeg',.91)
 },params(chapters[0].duration*.44))
 fs.writeFileSync('build/overview.jpg',Buffer.from(hi.split(',')[1],'base64'))
 const plan=await p.evaluate(()=>{
  app.resize(1488,1488)
  app.showPeople=false
  render([3,209,1350],[3,208.997,0],Math.atan(241/1350)*360/Math.PI,0,4)
  return app.r.domElement.toDataURL('image/jpeg',.913)
 })
 fs.writeFileSync('build/thumbs.json',JSON.stringify({thumbs,plan}))
 fs.writeFileSync('test/plan.jpg',Buffer.from(plan.split(',')[1],'base64'))
 console.log('thumbs',thumbs.length,'map',plan.length)
},{width:768,height:432}).catch(e=>{console.error(e);process.exitCode=1})
