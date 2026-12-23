// Unit-scale previews of real scene meshes, grouped on the plaza for QA only.
const core=require('./shots.cjs'),fs=require('fs')
core(async page=>{
 let result=await page.evaluate(()=>{
  const people=app.model.people
  const layout=['紫色翻领短袖','紫身灰袖 · 短发','浅灰肩风衣','紫身灰袖 · 马尾']
  const jpg=()=>document.querySelector('canvas').toDataURL('image/jpeg',.97).split(',')[1]
  const preview=(yaw,back=false,near=false)=>{
   for(const m of people){
    const j=layout.indexOf(m.name)
    if(j<0){m.visible=false;continue}
    m.visible=true;m.count=1;m.userData.actors=m.userData.actors.slice(0,1)
    const actor=m.userData.actors[0]
    actor.extras.motion=[2,(back?1:-1)*(j-1.5)*.809+7.48,88.61,yaw+(j-1.5)*.091,0,0,.175,j*.65]
    actor.translation=[0,.084,0];actor.scale=j==3?[.954,.954,.954]:[1,1,1]
   }
   render([7.48,88.61+(back?-1:1)*4.33,near?1.28:1.043],[7.48,88.61,near?1.251:.953],near?18:25.8,0,1)
   return jpg()
  }
  return {names:people.map(p=>p.name),front:preview(-.038),back:preview(0,true),side:preview(.9821),close:preview(.151,false,true)}
 })
 console.log(result.names)
 for(let key of ['front','back','side','close'])fs.writeFileSync('test/kit-'+key+'.jpg',Buffer.from(result[key],'base64'))
},{width:1920,height:1080,taps:16,samples:4,near:3072}).catch(e=>{console.error(e);process.exitCode=1})
